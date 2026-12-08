import { OpenAPIHono } from '@hono/zod-openapi';
import { swaggerUI } from '@hono/swagger-ui';
import { cors } from 'hono/cors';
import { requestId, type RequestIdVariables } from 'hono/request-id';
import { secureHeaders } from 'hono/secure-headers';
import type { Env } from './config/env.js';
import { healthRoutes, type HealthDependencies } from './modules/system/health.routes.js';
import type { Logger } from './shared/logging/logger.js';
import {
  createErrorHandler,
  notFoundHandler,
  validationProblem,
} from './shared/http/problem-details.js';

export interface AppDependencies {
  readonly env: Pick<Env, 'CORS_ORIGINS' | 'NODE_ENV'>;
  readonly logger: Logger;
  readonly health: HealthDependencies;
}

/**
 * Komposition der HTTP-Schicht. Jeder Bounded Context liefert ab Schritt 4
 * seine Routen als eigenes Sub-App-Modul unter `/api/v1/<context>`.
 */
export const createApp = (deps: AppDependencies) => {
  const app = new OpenAPIHono<{ Variables: RequestIdVariables }>({
    defaultHook: (result, c) => (result.success ? undefined : validationProblem(c, result.error)),
  });

  app.use('*', requestId());
  app.use('*', secureHeaders());
  app.use('/api/*', cors({ origin: [...deps.env.CORS_ORIGINS], credentials: true }));
  app.use('*', async (c, next) => {
    const started = performance.now();
    await next();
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

  app.route('/', healthRoutes(deps.health));

  app.doc31('/openapi.json', {
    openapi: '3.1.0',
    info: {
      title: 'MatheMaturaPilot API',
      version: deps.health.version,
      description: 'API der Lernplattform für die österreichische Mathematik-Matura.',
    },
  });
  app.get('/docs', swaggerUI({ url: '/openapi.json' }));

  app.notFound(notFoundHandler);
  app.onError(createErrorHandler(deps.logger));
  return app;
};
