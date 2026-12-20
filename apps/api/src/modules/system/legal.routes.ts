import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import type { AppEnv } from '../../shared/http/app-env.js';

/** Betreiberangaben für Impressum und Datenschutzerklärung – kommen aus der Umgebung. */
export interface LegalInfo {
  readonly operator?: string;
  readonly address?: string;
  readonly email?: string;
  readonly uid?: string;
  readonly hosting?: string;
}

const LegalInfoSchema = z
  .object({
    operator: z.string().optional(),
    address: z.string().optional(),
    email: z.string().optional(),
    uid: z.string().optional(),
    hosting: z.string().optional(),
  })
  .openapi('LegalInfo');

const legalRoute = createRoute({
  method: 'get',
  path: '/api/v1/legal',
  tags: ['System'],
  summary: 'Betreiberangaben für Impressum und Datenschutzerklärung',
  responses: {
    200: { description: 'Angaben', content: { 'application/json': { schema: LegalInfoSchema } } },
  },
});

export const legalRoutes = (info: LegalInfo) =>
  new OpenAPIHono<AppEnv>().openapi(legalRoute, (c) => {
    c.header('Cache-Control', 'public, max-age=3600');
    return c.json(info, 200);
  });
