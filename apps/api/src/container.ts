import { legalRoutes } from './modules/system/legal.routes.js';
import { createDatabase } from '@mmp/db';
import { verify as verifyArgon2 } from '@node-rs/argon2';
import type { Env } from './config/env.js';
import {
  AssessmentService,
  assessmentRoutes,
  createDrizzleAssessmentRepository,
} from './modules/assessment/index.js';
import {
  AnalyticsService,
  analyticsRoutes,
  scopeOf,
  createAnalyticsProjector,
  createDrizzleAnalyticsReadModel,
} from './modules/analytics/index.js';
import { coachingRoutes, createAnthropicTutor, disabledTutor } from './modules/coaching/index.js';
import {
  EngagementService,
  createBadgeConsumer,
  createDrizzleEngagementRepository,
  createReminderJob,
  engagementRoutes,
  FeedbackService,
  createDrizzleFeedbackRepository,
  feedbackRoutes,
} from './modules/engagement/index.js';
import {
  contentRoutes,
  editorRoutes,
  createDrizzleTaskRepository,
} from './modules/content/index.js';
import { createDrizzleCurriculumRepository, curriculumRoutes } from './modules/curriculum/index.js';
import {
  ProfileService,
  createAuth,
  createDrizzleIdentityRepository,
  identityRoutes,
  adminRoutes,
  UserAdminService,
  createDrizzleUserAdminRepository,
} from './modules/identity/index.js';
import {
  PracticeService,
  createDrizzlePracticeRepository,
  mathEquivalenceChecker,
  practiceRoutes,
} from './modules/practice/index.js';
import { createOutboxDispatcher } from './shared/events/outbox-dispatcher.js';
import { systemClock } from './shared/clock.js';
import type { Logger } from './shared/logging/logger.js';
import {
  PrivacyService,
  createDrizzlePrivacyRepository,
  privacyRoutes,
} from './modules/privacy/index.js';
import { createSmtpMailer, type Mailer } from './shared/mail/mailer.js';

/**
 * Composition Root: verdrahtet Adapter und Use Cases explizit (kein DI-Container).
 * Wird von API, Worker und Skripten (Seed) gemeinsam genutzt.
 */
export const createContainer = (env: Env, logger: Logger, overrides: { mailer?: Mailer } = {}) => {
  const database = createDatabase(env.DATABASE_URL);
  const { db } = database;
  const clock = systemClock;
  const mailer =
    overrides.mailer ??
    createSmtpMailer(
      {
        host: env.SMTP_HOST,
        port: env.SMTP_PORT,
        user: env.SMTP_USER,
        password: env.SMTP_PASSWORD,
        from: env.MAIL_FROM,
      },
      logger,
    );

  const auth = createAuth(db, mailer, {
    secret: env.AUTH_SECRET,
    baseUrl: env.WEB_PUBLIC_URL,
    trustedOrigins: env.CORS_ORIGINS,
    production: env.NODE_ENV === 'production',
    requireEmailVerification: env.AUTH_REQUIRE_EMAIL_VERIFICATION,
    google:
      env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET
        ? { clientId: env.GOOGLE_CLIENT_ID, clientSecret: env.GOOGLE_CLIENT_SECRET }
        : undefined,
    microsoft:
      env.MICROSOFT_CLIENT_ID && env.MICROSOFT_CLIENT_SECRET
        ? { clientId: env.MICROSOFT_CLIENT_ID, clientSecret: env.MICROSOFT_CLIENT_SECRET }
        : undefined,
  });

  const profiles = new ProfileService(createDrizzleIdentityRepository(db), clock);
  const curriculum = createDrizzleCurriculumRepository(db);
  const taskRepository = createDrizzleTaskRepository(db, env.CONTENT_VISIBLE_STATUSES);
  const analyticsRead = createDrizzleAnalyticsReadModel(db);
  const analytics = new AnalyticsService(analyticsRead, curriculum, clock);
  const engagement = new EngagementService(createDrizzleEngagementRepository(db), clock);
  const totalAreasFor = async (userId: string) => {
    const { exam, cluster } = await scopeOf(profiles, userId);
    const catalog = await analytics.competencesOf(exam, cluster);
    return new Set(catalog.map((c) => c.area)).size;
  };
  const practice = new PracticeService(
    createDrizzlePracticeRepository(db),
    taskRepository,
    mathEquivalenceChecker,
    clock,
    analytics,
  );
  const assessment = new AssessmentService(
    createDrizzleAssessmentRepository(db),
    taskRepository,
    mathEquivalenceChecker,
    clock,
  );

  const tutor =
    env.AI_TUTOR_ENABLED && env.ANTHROPIC_API_KEY
      ? createAnthropicTutor({ apiKey: env.ANTHROPIC_API_KEY, model: env.AI_TUTOR_MODEL })
      : disabledTutor;
  // Reihenfolge zählt: Engagement liest die frisch abgeleiteten Analytics-Daten
  const outboxDispatcher = createOutboxDispatcher(
    db,
    [createAnalyticsProjector(db), createBadgeConsumer(engagement, totalAreasFor)],
    logger,
  );
  const privacy = new PrivacyService(
    createDrizzlePrivacyRepository(db),
    (hash, password) => verifyArgon2(hash, password).catch(() => false),
    mailer,
    clock,
    logger,
  );
  const reminderJob = createReminderJob({ db, mailer, clock, logger, webUrl: env.WEB_PUBLIC_URL });

  return {
    database,
    db,
    clock,
    mailer,
    auth,
    profiles,
    curriculum,
    taskRepository,
    practice,
    assessment,
    analytics,
    outboxDispatcher,
    reminderJob,
    engagement,
    routes: [
      identityRoutes(profiles, [
        ...(env.GOOGLE_CLIENT_ID ? (['google'] as const) : []),
        ...(env.MICROSOFT_CLIENT_ID ? (['microsoft'] as const) : []),
      ]),
      adminRoutes(new UserAdminService(createDrizzleUserAdminRepository(db))),
      legalRoutes({
        operator: env.LEGAL_OPERATOR,
        address: env.LEGAL_ADDRESS,
        email: env.LEGAL_EMAIL,
        uid: env.LEGAL_UID,
        hosting: env.LEGAL_HOSTING,
      }),
      curriculumRoutes(curriculum),
      contentRoutes(
        taskRepository,
        mathEquivalenceChecker,
        async (id) => (await profiles.getMe(id))?.profile.schoolType ?? null,
      ),
      practiceRoutes(practice, profiles),
      assessmentRoutes(assessment, profiles),
      analyticsRoutes(analytics, profiles),
      privacyRoutes(privacy),
      engagementRoutes(engagement, profiles, totalAreasFor),
      feedbackRoutes(new FeedbackService(createDrizzleFeedbackRepository(db))),
      editorRoutes(taskRepository, () => analyticsRead.taskStatistics()),
      coachingRoutes({
        analytics,
        read: analyticsRead,
        profiles,
        tasks: taskRepository,
        tutor,
        clock,
        logger,
      }),
    ],
  };
};

export type Container = ReturnType<typeof createContainer>;
