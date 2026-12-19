import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import { MeSchema, ProblemDetailsSchema, UpdateProfileSchema } from '@mmp/contracts';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import type { ProfileService } from '../application/profile-service.js';
import { requireAuth } from './auth-middleware.js';

const problemResponse = (description: string) => ({
  description,
  content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
});

const getMe = createRoute({
  method: 'get',
  path: '/api/v1/me',
  tags: ['Identity'],
  summary: 'Eigenes Konto inkl. Profil',
  middleware: [requireAuth] as const,
  responses: {
    200: { description: 'Konto', content: { 'application/json': { schema: MeSchema } } },
    401: problemResponse('Nicht angemeldet'),
  },
});

const updateProfile = createRoute({
  method: 'patch',
  path: '/api/v1/me/profile',
  tags: ['Identity'],
  summary: 'Profil aktualisieren (Schultyp, Maturatermin, Ziele …)',
  middleware: [requireAuth] as const,
  request: {
    body: { content: { 'application/json': { schema: UpdateProfileSchema } }, required: true },
  },
  responses: {
    200: { description: 'Aktualisiert', content: { 'application/json': { schema: MeSchema } } },
    422: problemResponse('Ungültige Angaben'),
  },
});

const providersRoute = createRoute({
  method: 'get',
  path: '/api/v1/auth/providers',
  tags: ['Identity'],
  summary: 'Konfigurierte externe Login-Anbieter',
  responses: {
    200: {
      description: 'Anbieter',
      content: { 'application/json': { schema: z.array(z.enum(['google', 'microsoft'])) } },
    },
  },
});

export const identityRoutes = (
  service: ProfileService,
  providers: readonly ('google' | 'microsoft')[] = [],
) =>
  new OpenAPIHono<AppEnv>()
    .openapi(providersRoute, (c) => c.json([...providers], 200))
    .openapi(getMe, async (c) => {
      const me = await service.getMe(c.get('user')!.id);
      if (!me) return problem(c, 401, 'nicht-angemeldet', 'Konto nicht gefunden.');
      return c.json(me, 200);
    })
    .openapi(updateProfile, async (c) => {
      const result = await service.updateProfile(c.get('user')!.id, c.req.valid('json'));
      if (!result.ok) return problem(c, 422, 'profil-ungueltig', result.error.message);
      return c.json(result.value, 200);
    });
