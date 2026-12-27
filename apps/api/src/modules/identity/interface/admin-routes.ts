import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import { AdminUserSchema, ProblemDetailsSchema, UpdateAdminUserSchema } from '@mmp/contracts';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import type { UserAdminService } from '../application/user-admin-service.js';
import { requireAuth, requirePermission } from './auth-middleware.js';

const tags = ['Administration'];
const problemJson = (description: string) => ({
  description,
  content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
});
const Params = z.object({ id: z.uuid() });

const listRoute = createRoute({
  method: 'get',
  path: '/api/v1/admin/users',
  tags,
  summary: 'Alle Konten (Kontoverwaltung)',
  responses: {
    200: {
      description: 'Konten',
      content: { 'application/json': { schema: z.array(AdminUserSchema) } },
    },
  },
});
const updateRoute = createRoute({
  method: 'patch',
  path: '/api/v1/admin/users/{id}',
  tags,
  summary: 'Rolle ändern oder E-Mail-Adresse als bestätigt markieren',
  request: {
    params: Params,
    body: { content: { 'application/json': { schema: UpdateAdminUserSchema } }, required: true },
  },
  responses: {
    200: { description: 'Konto', content: { 'application/json': { schema: AdminUserSchema } } },
    404: problemJson('Nicht gefunden'),
    409: problemJson('Schutzregel verletzt'),
  },
});
const deleteRoute = createRoute({
  method: 'delete',
  path: '/api/v1/admin/users/{id}',
  tags,
  summary: 'Konto samt Lerndaten endgültig löschen',
  request: { params: Params },
  responses: {
    204: { description: 'Gelöscht' },
    404: problemJson('Nicht gefunden'),
    409: problemJson('Schutzregel verletzt'),
  },
});

const fail = (code: string) =>
  code === 'NOT_FOUND'
    ? ({ status: 404, type: 'nicht-gefunden' } as const)
    : ({ status: 409, type: 'nicht-erlaubt' } as const);

export const adminRoutes = (service: UserAdminService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/admin/*', requireAuth, requirePermission('users:manage'));
  return app
    .openapi(listRoute, async (c) => c.json(await service.list(), 200))
    .openapi(updateRoute, async (c) => {
      const r = await service.update(
        c.get('user')!.id,
        c.req.valid('param').id,
        c.req.valid('json'),
      );
      if (!r.ok) {
        const f = fail(r.error.code);
        return problem(c, f.status, f.type, r.error.message);
      }
      return c.json(r.value, 200);
    })
    .openapi(deleteRoute, async (c) => {
      const r = await service.delete(c.get('user')!.id, c.req.valid('param').id);
      if (!r.ok) {
        const f = fail(r.error.code);
        return problem(c, f.status, f.type, r.error.message);
      }
      return c.body(null, 204);
    });
};
