import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  CheckAnswerSchema,
  CheckResultDtoSchema,
  LearnerTaskDtoSchema,
  ProblemDetailsSchema,
  TaskListQuerySchema,
  TaskPoolEntryDtoSchema,
  TaskSolutionDtoSchema,
  TaskSummaryDtoSchema,
  VariantQuerySchema,
} from '@mmp/contracts';
import { randomSeed } from '@mmp/content';
import { type EquivalenceChecker, evaluateAnswer, hasPermission } from '@mmp/domain';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import { requireAuth } from '../../identity/index.js';
import type { TaskRepository } from '../application/ports.js';
import {
  instantiate,
  toLearnerTask,
  toPoolEntry,
  toSolutionDto,
  toTaskSummary,
} from '../application/task-mapper.js';

const tags = ['Content'];
const notFound = {
  404: {
    description: 'Nicht gefunden',
    content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
  },
};
const Params = z.object({ id: z.uuid() });

const listRoute = createRoute({
  method: 'get',
  path: '/api/v1/content/tasks',
  tags,
  summary: 'Aufgaben nach Kompetenz, Inhaltsbereich oder Format',
  request: { query: TaskListQuerySchema },
  responses: {
    200: {
      description: 'Aufgaben',
      content: { 'application/json': { schema: z.array(TaskSummaryDtoSchema) } },
    },
  },
});

const poolRoute = createRoute({
  method: 'get',
  path: '/api/v1/content/pool',
  tags,
  summary: 'Aufgabenpool: alle Aufgaben für den eigenen Schultyp mit Such- und Filterdaten',
  responses: {
    200: {
      description: 'Aufgaben',
      content: { 'application/json': { schema: z.array(TaskPoolEntryDtoSchema) } },
    },
  },
});

const getRoute = createRoute({
  method: 'get',
  path: '/api/v1/content/tasks/{id}',
  tags,
  summary: 'Eine Aufgabe (ohne Lösungen) – zufällige oder bestimmte Variante',
  request: { params: Params, query: VariantQuerySchema },
  responses: {
    200: {
      description: 'Aufgabe',
      content: { 'application/json': { schema: LearnerTaskDtoSchema } },
    },
    ...notFound,
  },
});

const solutionRoute = createRoute({
  method: 'get',
  path: '/api/v1/content/tasks/{id}/solutions',
  tags,
  summary: 'Lösungen einer Variante (Aufgabenpool: Lösung ein- und ausblenden)',
  request: {
    params: Params,
    query: z.object({ variant: VariantQuerySchema.shape.variant.unwrap() }),
  },
  responses: {
    200: {
      description: 'Lösungen',
      content: { 'application/json': { schema: TaskSolutionDtoSchema } },
    },
    ...notFound,
  },
});

const checkRoute = createRoute({
  method: 'post',
  path: '/api/v1/content/tasks/{id}/check',
  tags,
  summary: 'Antwort prüfen, ohne sie zu speichern (Aufgabenpool)',
  request: {
    params: Params,
    body: { content: { 'application/json': { schema: CheckAnswerSchema } }, required: true },
  },
  responses: {
    200: {
      description: 'Auswertung',
      content: { 'application/json': { schema: CheckResultDtoSchema } },
    },
    ...notFound,
  },
});

/** Schultyp der angemeldeten Person (null = keiner gewählt, z. B. Redaktion) */
type SchoolTypeOf = (userId: string) => Promise<string | null>;

export const contentRoutes = (
  repo: TaskRepository,
  checker: EquivalenceChecker,
  schoolTypeOf: SchoolTypeOf = () => Promise.resolve(null),
) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/content/*', requireAuth);
  return app
    .openapi(listRoute, async (c) => {
      const tasks = await repo.list(c.req.valid('query'));
      return c.json(tasks.map(toTaskSummary), 200);
    })
    .openapi(poolRoute, async (c) => {
      // Nur Aufgaben, die zur eigenen Matura kommen können (Schultyp aus dem Profil);
      // Redaktion und Administration sehen den gesamten Pool aller Schultypen
      const user = c.get('user')!;
      const schoolType = hasPermission(user.role, 'content:read-drafts')
        ? undefined
        : ((await schoolTypeOf(user.id)) ?? undefined);
      const tasks = await repo.list({ schoolType });
      return c.json(tasks.map(toPoolEntry), 200);
    })
    .openapi(getRoute, async (c) => {
      const task = await repo.findById(c.req.valid('param').id);
      if (!task) return problem(c, 404, 'nicht-gefunden', 'Aufgabe nicht gefunden.');
      return c.json(toLearnerTask(task, c.req.valid('query').variant ?? randomSeed()), 200);
    })
    .openapi(solutionRoute, async (c) => {
      const task = await repo.findById(c.req.valid('param').id);
      if (!task) return problem(c, 404, 'nicht-gefunden', 'Aufgabe nicht gefunden.');
      return c.json(toSolutionDto(task, c.req.valid('query').variant), 200);
    })
    .openapi(checkRoute, async (c) => {
      const task = await repo.findById(c.req.valid('param').id);
      const { variant, subtaskId, response } = c.req.valid('json');
      const subtask = task && instantiate(task, variant).subtasks.find((s) => s.id === subtaskId);
      if (!subtask) return problem(c, 404, 'nicht-gefunden', 'Teilaufgabe nicht gefunden.');
      const e = evaluateAnswer(
        subtask.response,
        response,
        subtask.points,
        subtask.typicalMistakes,
        checker,
      );
      return c.json(
        {
          status: e.status,
          score: e.score,
          maxScore: e.maxScore,
          optionFeedback: { ...e.optionFeedback },
          mistake: e.mistake ? { description: e.mistake.description, hint: e.mistake.hint } : null,
          message: e.message,
        },
        200,
      );
    });
};
