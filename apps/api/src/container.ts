import { createDatabase } from '@mmp/db';
import type { Env } from './config/env.js';
import {
  AssessmentService,
  assessmentRoutes,
  createDrizzleAssessmentRepository,
} from './modules/assessment/index.js';
import { contentRoutes, createDrizzleTaskRepository } from './modules/content/index.js';
import { createDrizzleCurriculumRepository, curriculumRoutes } from './modules/curriculum/index.js';
import {
  ProfileService,
  createAuth,
  createDrizzleIdentityRepository,
  identityRoutes,
} from './modules/identity/index.js';
import {
  PracticeService,
  createDrizzlePracticeRepository,
  mathEquivalenceChecker,
  practiceRoutes,
} from './modules/practice/index.js';
import { systemClock } from './shared/clock.js';
import type { Logger } from './shared/logging/logger.js';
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
    google:
      env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET
        ? { clientId: env.GOOGLE_CLIENT_ID, clientSecret: env.GOOGLE_CLIENT_SECRET }
        : undefined,
    microsoft:
      env.MICROSOFT_CLIENT_ID && env.MICROSOFT_CLIENT_SECRET
        ? { clientId: env.MICROSOFT_CLIENT_ID, clientSecret: env.MICROSOFT_CLIENT_SECRET }
        : undefined,
  });

  const profiles = new ProfileService(
    createDrizzleIdentityRepository(db),
    mailer,
    clock,
    env.WEB_PUBLIC_URL,
  );
  const curriculum = createDrizzleCurriculumRepository(db);
  const taskRepository = createDrizzleTaskRepository(db, env.CONTENT_VISIBLE_STATUSES);
  const practice = new PracticeService(
    createDrizzlePracticeRepository(db),
    taskRepository,
    mathEquivalenceChecker,
    clock,
  );
  const assessment = new AssessmentService(
    createDrizzleAssessmentRepository(db),
    taskRepository,
    mathEquivalenceChecker,
    clock,
  );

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
    routes: [
      identityRoutes(profiles, [
        ...(env.GOOGLE_CLIENT_ID ? (['google'] as const) : []),
        ...(env.MICROSOFT_CLIENT_ID ? (['microsoft'] as const) : []),
      ]),
      curriculumRoutes(curriculum),
      contentRoutes(taskRepository),
      practiceRoutes(practice, profiles),
      assessmentRoutes(assessment, profiles),
    ],
  };
};

export type Container = ReturnType<typeof createContainer>;
