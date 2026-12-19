import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  EditorTaskDetailSchema,
  EditorTaskSummarySchema,
  ProblemDetailsSchema,
} from '@mmp/contracts';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import { requireAuth, requirePermission } from '../../identity/index.js';
import type { StoredTask, TaskRepository } from '../application/ports.js';
import { randomSeed } from '@mmp/content';
import { instantiate, toTaskSummary } from '../application/task-mapper.js';

/** Port: Nutzungsstatistik pro Aufgabe (Adapter: Analytics). */
export type TaskStatistics = () => Promise<Map<string, { answers: number; beta: number }>>;

const tags = ['Redaktion'];
const listRoute = createRoute({
  method: 'get',
  path: '/api/v1/editor/tasks',
  tags,
  summary: 'Alle Aufgaben mit Status, Lizenz und Nutzungsstatistik',
  responses: {
    200: {
      description: 'Aufgaben',
      content: { 'application/json': { schema: z.array(EditorTaskSummarySchema) } },
    },
  },
});
const detailRoute = createRoute({
  method: 'get',
  path: '/api/v1/editor/tasks/{id}',
  tags,
  summary: 'Vollständiges Aufgaben-Dokument inkl. Lösung (Review)',
  request: {
    params: z.object({ id: z.uuid() }),
    query: z.object({ variant: z.coerce.number().int().min(0).max(4294967295).optional() }),
  },
  responses: {
    200: {
      description: 'Aufgabe',
      content: { 'application/json': { schema: EditorTaskDetailSchema } },
    },
    404: {
      description: 'Nicht gefunden',
      content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
    },
  },
});

/**
 * Redaktionsansicht: Prüfen und Freigeben passiert im Git-Repository (ADR-0007) –
 * hier sehen Redakteur:innen Vorschau, Herkunft und wie die Aufgabe tatsächlich funktioniert.
 */
export const editorRoutes = (repo: TaskRepository, statistics: TaskStatistics) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/editor/*', requireAuth, requirePermission('content:review'));
  const summarize = (t: StoredTask, stats: Map<string, { answers: number; beta: number }>) => {
    const s = stats.get(t.id);
    return {
      ...toTaskSummary(t),
      licenseSource: t.document.license.source,
      reviewers: t.document.reviewers,
      answers: s?.answers ?? 0,
      estimatedSolveRate: s && s.answers > 0 ? 1 / (1 + Math.exp(s.beta)) : null,
    };
  };
  return app
    .openapi(listRoute, async (c) => {
      const stats = await statistics();
      return c.json(
        (await repo.listAll()).map((t) => summarize(t, stats)),
        200,
      );
    })
    .openapi(detailRoute, async (c) => {
      const t = (await repo.findByIds([c.req.valid('param').id]))[0];
      if (!t) return problem(c, 404, 'nicht-gefunden', 'Aufgabe nicht gefunden.');
      const variant = c.req.valid('query').variant ?? randomSeed();
      return c.json(
        {
          summary: summarize(t, await statistics()),
          document: instantiate(t, variant) as unknown as Record<string, unknown>,
          variant,
          parameters: t.document.parameters as Record<string, unknown>,
          constraints: t.document.constraints,
        },
        200,
      );
    });
};
