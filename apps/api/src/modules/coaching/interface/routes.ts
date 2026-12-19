import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  LearningPathSchema,
  ProblemDetailsSchema,
  RecommendationSchema,
  StudyPlanSchema,
  TutorAnswerSchema,
  TutorRequestSchema,
} from '@mmp/contracts';
import type { Clock } from '../../../shared/clock.js';
import type { AppEnv } from '../../../shared/http/app-env.js';
import type { Logger } from '../../../shared/logging/logger.js';
import { problem } from '../../../shared/http/problem-details.js';
import { type AnalyticsReadModel, type AnalyticsService, scopeOf } from '../../analytics/index.js';
import { instantiate, type TaskRepository } from '../../content/index.js';
import { type ProfileService, requireAuth, requireLearningAccess } from '../../identity/index.js';
import { buildLearningPath } from '../application/learning-path.js';
import { buildStudyPlan, recommend } from '../application/recommend.js';
import type { TutorPort } from '../application/tutor.js';

const problemContent = { 'application/problem+json': { schema: ProblemDetailsSchema } };
const tags = ['Coaching'];

const recRoute = createRoute({
  method: 'get',
  path: '/api/v1/coaching/recommendations',
  tags,
  summary: 'Nächste Schritte mit Begründung',
  responses: {
    200: {
      description: 'Empfehlungen',
      content: { 'application/json': { schema: z.array(RecommendationSchema) } },
    },
  },
});
const pathRoute = createRoute({
  method: 'get',
  path: '/api/v1/coaching/path',
  tags,
  summary: 'Lernpfad: Stufe je Grundkompetenz und der nächste Schritt (ADR-0022)',
  responses: {
    200: {
      description: 'Lernpfad',
      content: { 'application/json': { schema: LearningPathSchema } },
    },
  },
});
const planRoute = createRoute({
  method: 'get',
  path: '/api/v1/coaching/plan',
  tags,
  summary: 'Lernplan bis zur Matura',
  responses: {
    200: { description: 'Lernplan', content: { 'application/json': { schema: StudyPlanSchema } } },
  },
});
const tutorStatusRoute = createRoute({
  method: 'get',
  path: '/api/v1/coaching/tutor',
  tags,
  summary: 'Ist der KI-Tutor aktiviert?',
  responses: {
    200: {
      description: 'Status',
      content: { 'application/json': { schema: z.object({ enabled: z.boolean() }) } },
    },
  },
});
const tutorRoute = createRoute({
  method: 'post',
  path: '/api/v1/coaching/tutor',
  tags,
  summary: 'KI-Tutor fragen (optional, standardmäßig deaktiviert)',
  request: {
    body: { content: { 'application/json': { schema: TutorRequestSchema } }, required: true },
  },
  responses: {
    200: { description: 'Antwort', content: { 'application/json': { schema: TutorAnswerSchema } } },
    404: { description: 'Aufgabe nicht gefunden', content: problemContent },
    502: { description: 'Tutor nicht erreichbar', content: problemContent },
    503: { description: 'Deaktiviert', content: problemContent },
  },
});

export const coachingRoutes = (deps: {
  analytics: AnalyticsService;
  read: AnalyticsReadModel;
  profiles: ProfileService;
  tasks: TaskRepository;
  tutor: TutorPort;
  clock: Clock;
  logger: Logger;
}) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/coaching/*', requireAuth, requireLearningAccess(deps.profiles));

  const context = async (userId: string) => {
    const me = await deps.profiles.getMe(userId);
    const { exam, cluster } = await scopeOf(deps.profiles, userId);
    const catalog = await deps.analytics.competencesOf(exam, cluster);
    const progress = deps.analytics.progress(catalog, await deps.read.mastery(userId));
    return { me, catalog, progress, exam };
  };

  return app
    .openapi(pathRoute, async (c) => {
      const { exam, catalog, progress } = await context(c.get('user')!.id);
      return c.json(buildLearningPath(exam, catalog, progress), 200);
    })
    .openapi(recRoute, async (c) => {
      const userId = c.get('user')!.id;
      const { catalog, progress } = await context(userId);
      return c.json(
        recommend({
          progress,
          catalog,
          lastSimulationAt: await deps.read.lastSimulationAt(userId),
          now: deps.clock.now(),
        }),
        200,
      );
    })
    .openapi(planRoute, async (c) => {
      const { me, catalog, progress } = await context(c.get('user')!.id);
      return c.json(
        buildStudyPlan({
          progress,
          catalog,
          maturaDate: me?.profile.maturaDate ?? null,
          weeklyMinutes: me?.profile.goals.weeklyMinutes ?? null,
          now: deps.clock.now(),
        }),
        200,
      );
    })
    .openapi(tutorStatusRoute, (c) => c.json({ enabled: deps.tutor.enabled }, 200))
    .openapi(tutorRoute, async (c) => {
      if (!deps.tutor.enabled)
        return problem(
          c,
          503,
          'tutor-deaktiviert',
          'Der KI-Tutor ist auf dieser Plattform nicht aktiviert.',
        );
      const { taskId, subtaskId, variant, question } = c.req.valid('json');
      const stored = await deps.tasks.findById(taskId);
      // Der Tutor sieht dieselbe Variante (dieselben Zahlen) wie die lernende Person
      const task = stored ? instantiate(stored, variant ?? 0) : null;
      const sub = task?.subtasks.find((s) => s.id === subtaskId);
      if (!task || !sub) return problem(c, 404, 'nicht-gefunden', 'Aufgabe nicht gefunden.');
      try {
        const answer = await deps.tutor.explain({
          prompt: [task.context, sub.prompt].filter(Boolean).join('\n\n'),
          hints: sub.hints,
          question,
        });
        return c.json(
          {
            answer,
            disclaimer: 'Antwort einer KI – kann Fehler enthalten. Prüfe sie mit dem Lösungsweg.',
          },
          200,
        );
      } catch (error) {
        deps.logger.warn({ err: error }, 'KI-Tutor nicht erreichbar');
        return problem(c, 502, 'tutor-fehler', 'Der KI-Tutor ist gerade nicht erreichbar.');
      }
    });
};
