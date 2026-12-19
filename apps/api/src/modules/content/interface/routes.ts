import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  LearnerTaskDtoSchema,
  ProblemDetailsSchema,
  TaskListQuerySchema,
  TaskSummaryDtoSchema,
} from '@mmp/contracts';
import { randomSeed } from '@mmp/content';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import { requireAuth } from '../../identity/index.js';
import type { TaskRepository } from '../application/ports.js';
import { toLearnerTask, toTaskSummary } from '../application/task-mapper.js';

const listRoute = createRoute({
  method: 'get',
  path: '/api/v1/content/tasks',
  tags: ['Content'],
  summary: 'Aufgaben nach Kompetenz, Inhaltsbereich oder Format',
  request: { query: TaskListQuerySchema },
  responses: {
    200: {
      description: 'Aufgaben',
      content: { 'application/json': { schema: z.array(TaskSummaryDtoSchema) } },
    },
  },
});

const getRoute = createRoute({
  method: 'get',
  path: '/api/v1/content/tasks/{id}',
  tags: ['Content'],
  summary: 'Eine Aufgabe (ohne Lösungen)',
  request: { params: z.object({ id: z.uuid() }) },
  responses: {
    200: {
      description: 'Aufgabe',
      content: { 'application/json': { schema: LearnerTaskDtoSchema } },
    },
    404: {
      description: 'Nicht gefunden',
      content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
    },
  },
});

export const contentRoutes = (repo: TaskRepository) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/content/*', requireAuth);
  return app
    .openapi(listRoute, async (c) => {
      const tasks = await repo.list(c.req.valid('query'));
      return c.json(tasks.map(toTaskSummary), 200);
    })
    .openapi(getRoute, async (c) => {
      const task = await repo.findById(c.req.valid('param').id);
      if (!task) return problem(c, 404, 'nicht-gefunden', 'Aufgabe nicht gefunden.');
      return c.json(toLearnerTask(task, randomSeed()), 200);
    });
};
