import { OpenAPIHono } from '@hono/zod-openapi';
import { swaggerUI } from '@hono/swagger-ui';
import { cors } from 'hono/cors';
import { requestId } from 'hono/request-id';
import { secureHeaders } from 'hono/secure-headers';
import type { Env } from './config/env.js';
import { type Auth, sessionMiddleware } from './modules/identity/index.js';
import { healthRoutes, type HealthDependencies } from './modules/system/health.routes.js';
import type { AppEnv } from './shared/http/app-env.js';
import { rateLimit } from './shared/http/rate-limit.js';
import { originCheck } from './shared/http/origin-check.js';
import {
  createErrorHandler,
  notFoundHandler,
  validationProblem,
} from './shared/http/problem-details.js';
import type { Logger } from './shared/logging/logger.js';

export interface AppDependencies {
  readonly env: Pick<Env, 'CORS_ORIGINS' | 'NODE_ENV'>;
  readonly logger: Logger;
  readonly health: HealthDependencies;
  readonly auth: Pick<Auth, 'api' | 'handler'>;
  /** Routen der Bounded Contexts (je ein OpenAPIHono-Modul) */
  readonly modules: readonly OpenAPIHono<AppEnv>[];
}

/** Komposition der HTTP-Schicht: Querschnitt (Sicherheit, Logging, Fehler) + Module der Bounded Contexts. */
export const createApp = (deps: AppDependencies) => {
  const app = new OpenAPIHono<AppEnv>({
    defaultHook: (result, c) => (result.success ? undefined : validationProblem(c, result.error)),
  });

  app.use('*', requestId());
  app.use(
    '*',
    secureHeaders({
      contentSecurityPolicy: undefined, // CSP setzt der Webserver der SPA; die API liefert nur JSON (Swagger UI braucht Inline-Skripte).
      referrerPolicy: 'strict-origin-when-cross-origin',
    }),
  );
  app.use('/api/*', cors({ origin: [...deps.env.CORS_ORIGINS], credentials: true }));
  app.use('/api/*', originCheck(deps.env.CORS_ORIGINS));
  app.use('*', async (c, next) => {
    const started = performance.now();
    await next();
    if (c.req.path.startsWith('/health')) return;
    deps.logger.info(
      {
        reqId: c.get('requestId'),
        method: c.req.method,
        path: c.req.path,
        status: c.res.status,
        ms: Math.round(performance.now() - started),
      },
      'request',
    );
  });

  app.on(['GET', 'POST'], '/api/auth/*', (c) => deps.auth.handler(c.req.raw));
  // Personenbezogene, sich ändernde Antworten nie aus dem Browser-Cache zeigen
  // (Routen mit eigenem Cache-Control, z. B. Lehrplan, behalten ihren Wert)
  app.use('/api/v1/*', async (c, next) => {
    await next();
    if (c.req.method === 'GET' && !c.res.headers.has('Cache-Control'))
      c.res.headers.set('Cache-Control', 'private, no-cache');
  });
  app.use('/api/v1/*', sessionMiddleware(deps.auth));
  app.use('/api/v1/*', rateLimit());

  app.route('/', healthRoutes(deps.health));
  for (const module of deps.modules) app.route('/', module);

  app.doc31('/openapi.json', {
    openapi: '3.1.0',
    info: {
      title: 'MatheMaturaPilot API',
      version: deps.health.version,
      description:
        'API der Lernplattform für die österreichische Mathematik-Matura. Authentifizierung über Session-Cookies (`/api/auth/*`, Better Auth). Fehler nach RFC 9457.',
    },
  });
  app.get('/docs', swaggerUI({ url: '/openapi.json' }));

  app.notFound(notFoundHandler);
  app.onError(createErrorHandler(deps.logger));
  return app;
};
