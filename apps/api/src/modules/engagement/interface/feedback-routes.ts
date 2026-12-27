import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  CreateFeedbackSchema,
  FeedbackSchema,
  ProblemDetailsSchema,
  UpdateFeedbackSchema,
} from '@mmp/contracts';
import { requireAuth, requirePermission } from '../../identity/index.js';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import type { FeedbackService } from '../application/feedback-service.js';

const problemJson = (description: string) => ({
  description,
  content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
});
const Params = z.object({ id: z.uuid() });

const submitRoute = createRoute({
  method: 'post',
  path: '/api/v1/feedback',
  tags: ['Feedback'],
  summary: 'Rückmeldung zur App absenden',
  request: {
    body: { content: { 'application/json': { schema: CreateFeedbackSchema } }, required: true },
  },
  responses: { 204: { description: 'Gespeichert' }, 401: problemJson('Nicht angemeldet') },
});
const listRoute = createRoute({
  method: 'get',
  path: '/api/v1/admin/feedback',
  tags: ['Administration'],
  summary: 'Alle Rückmeldungen (neueste zuerst)',
  responses: {
    200: {
      description: 'Rückmeldungen',
      content: { 'application/json': { schema: z.array(FeedbackSchema) } },
    },
  },
});
const updateRoute = createRoute({
  method: 'patch',
  path: '/api/v1/admin/feedback/{id}',
  tags: ['Administration'],
  summary: 'Rückmeldung als erledigt bzw. neu markieren',
  request: {
    params: Params,
    body: { content: { 'application/json': { schema: UpdateFeedbackSchema } }, required: true },
  },
  responses: { 204: { description: 'Geändert' }, 404: problemJson('Nicht gefunden') },
});
const deleteRoute = createRoute({
  method: 'delete',
  path: '/api/v1/admin/feedback/{id}',
  tags: ['Administration'],
  summary: 'Rückmeldung löschen',
  request: { params: Params },
  responses: { 204: { description: 'Gelöscht' }, 404: problemJson('Nicht gefunden') },
});

export const feedbackRoutes = (service: FeedbackService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/feedback', requireAuth);
  app.use('/api/v1/admin/feedback', requireAuth, requirePermission('users:manage'));
  app.use('/api/v1/admin/feedback/*', requireAuth, requirePermission('users:manage'));
  const missing = (c: Parameters<typeof problem>[0]) =>
    problem(c, 404, 'nicht-gefunden', 'Diese Rückmeldung gibt es nicht.');
  return app
    .openapi(submitRoute, async (c) => {
      await service.submit(
        c.get('user')!.id,
        c.req.valid('json'),
        c.req.header('user-agent') ?? null,
      );
      return c.body(null, 204);
    })
    .openapi(listRoute, async (c) => c.json(await service.list(), 200))
    .openapi(updateRoute, async (c) =>
      (await service.setStatus(c.req.valid('param').id, c.req.valid('json').status))
        ? c.body(null, 204)
        : missing(c),
    )
    .openapi(deleteRoute, async (c) =>
      (await service.delete(c.req.valid('param').id)) ? c.body(null, 204) : missing(c),
    );
};
