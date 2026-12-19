import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import { DeleteAccountSchema, ProblemDetailsSchema } from '@mmp/contracts';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import { requireAuth } from '../../identity/index.js';
import type { PrivacyService } from '../application/privacy-service.js';

const tags = ['Datenschutz'];
const problemJson = (description: string) => ({
  description,
  content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
});

const exportRoute = createRoute({
  method: 'get',
  path: '/api/v1/me/export',
  tags,
  summary: 'Alle eigenen Daten als JSON herunterladen (Art. 15 und 20 DSGVO)',
  responses: {
    200: {
      description: 'Export',
      content: { 'application/json': { schema: z.record(z.string(), z.unknown()) } },
    },
  },
});
const deleteRoute = createRoute({
  method: 'post',
  path: '/api/v1/me/delete',
  tags,
  summary: 'Konto und alle Lerndaten endgültig löschen (Art. 17 DSGVO)',
  request: { body: { content: { 'application/json': { schema: DeleteAccountSchema } } } },
  responses: {
    204: { description: 'Gelöscht' },
    403: problemJson('Passwort falsch'),
    404: problemJson('Konto nicht gefunden'),
  },
});

export const privacyRoutes = (privacy: PrivacyService) => {
  const app = new OpenAPIHono<AppEnv>();
  app.use('/api/v1/me/export', requireAuth);
  app.use('/api/v1/me/delete', requireAuth);
  return app
    .openapi(exportRoute, async (c) => {
      const data = await privacy.exportData(c.get('user')!.id);
      c.header('Cache-Control', 'private, no-store');
      c.header(
        'Content-Disposition',
        `attachment; filename="mathematurapilot-daten-${data.exportedAt.slice(0, 10)}.json"`,
      );
      return c.json(data, 200);
    })
    .openapi(deleteRoute, async (c) => {
      const res = await privacy.deleteAccount(c.get('user')!.id, c.req.valid('json').password);
      if (res.ok) return c.body(null, 204);
      return res.error.code === 'passwort-falsch'
        ? problem(c, 403, res.error.code, res.error.message)
        : problem(c, 404, res.error.code, res.error.message);
    });
};
