import { createRoute, OpenAPIHono, z } from '@hono/zod-openapi';
import {
  ConfirmGuardianConsentSchema,
  MeSchema,
  ProblemDetailsSchema,
  RequestGuardianConsentSchema,
  UpdateProfileSchema,
} from '@mmp/contracts';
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
  summary: 'Eigenes Konto inkl. Profil und Zustimmungsstatus',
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
  summary: 'Profil aktualisieren (Schultyp, Schulstufe, Maturatermin …)',
  middleware: [requireAuth] as const,
  request: {
    body: { content: { 'application/json': { schema: UpdateProfileSchema } }, required: true },
  },
  responses: {
    200: { description: 'Aktualisiert', content: { 'application/json': { schema: MeSchema } } },
    422: problemResponse('Ungültige Angaben'),
  },
});

const requestGuardian = createRoute({
  method: 'post',
  path: '/api/v1/me/guardian-consent',
  tags: ['Identity'],
  summary: 'Zustimmung der Erziehungsberechtigten anfordern (unter 14 Jahren)',
  middleware: [requireAuth] as const,
  request: {
    body: {
      content: { 'application/json': { schema: RequestGuardianConsentSchema } },
      required: true,
    },
  },
  responses: {
    202: { description: 'E-Mail versendet' },
    409: problemResponse('Nicht nötig'),
    422: problemResponse('Ungültig'),
  },
});

const confirmGuardian = createRoute({
  method: 'post',
  path: '/api/v1/guardian-consent/confirm',
  tags: ['Identity'],
  summary: 'Zustimmung bestätigen (Link aus der E-Mail an die Erziehungsberechtigten)',
  request: {
    body: {
      content: { 'application/json': { schema: ConfirmGuardianConsentSchema } },
      required: true,
    },
  },
  responses: {
    200: {
      description: 'Bestätigt',
      content: { 'application/json': { schema: z.object({ childName: z.string() }) } },
    },
    410: problemResponse('Link ungültig oder abgelaufen'),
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
    })
    .openapi(requestGuardian, async (c) => {
      const result = await service.requestGuardianConsent(
        c.get('user')!.id,
        c.req.valid('json').guardianEmail,
      );
      if (!result.ok) {
        return result.error.code === 'NOT_REQUIRED'
          ? problem(c, 409, 'zustimmung-nicht-noetig', result.error.message)
          : problem(c, 422, 'zustimmung-ungueltig', result.error.message);
      }
      return c.body(null, 202);
    })
    .openapi(confirmGuardian, async (c) => {
      const result = await service.confirmGuardianConsent(c.req.valid('json').token);
      if (!result.ok) return problem(c, 410, 'link-abgelaufen', result.error.message);
      return c.json(result.value, 200);
    });
