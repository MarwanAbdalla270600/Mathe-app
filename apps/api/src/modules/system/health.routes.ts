import { createRoute, OpenAPIHono } from '@hono/zod-openapi';
import { HealthResponseSchema, ProblemDetailsSchema } from '@mmp/contracts';

export interface HealthDependencies {
  readonly version: string;
  readonly startedAt: Date;
  /** Benannte Bereitschafts-Checks, z. B. `{ database: () => db.ping() }` */
  readonly checks: Readonly<Record<string, () => Promise<boolean>>>;
}

const liveRoute = createRoute({
  method: 'get',
  path: '/health/live',
  tags: ['System'],
  summary: 'Liveness: Prozess läuft',
  responses: { 200: { description: 'Prozess läuft' } },
});

const readyRoute = createRoute({
  method: 'get',
  path: '/health/ready',
  tags: ['System'],
  summary: 'Readiness: Abhängigkeiten (z. B. Datenbank) erreichbar',
  responses: {
    200: {
      description: 'Bereit',
      content: { 'application/json': { schema: HealthResponseSchema } },
    },
    503: {
      description: 'Nicht bereit',
      content: { 'application/json': { schema: HealthResponseSchema } },
    },
    500: {
      description: 'Fehler',
      content: { 'application/problem+json': { schema: ProblemDetailsSchema } },
    },
  },
});

export const healthRoutes = (deps: HealthDependencies) =>
  new OpenAPIHono()
    .openapi(liveRoute, (c) => c.body(null, 200))
    .openapi(readyRoute, async (c) => {
      const entries = await Promise.all(
        Object.entries(deps.checks).map(
          async ([name, check]) => [name, (await check()) ? 'ok' : 'down'] as const,
        ),
      );
      const checks = Object.fromEntries(entries);
      const healthy = entries.every(([, s]) => s === 'ok');
      const body = {
        status: healthy ? ('ok' as const) : ('down' as const),
        version: deps.version,
        uptimeSeconds: Math.round((Date.now() - deps.startedAt.getTime()) / 1000),
        checks,
      };
      return healthy ? c.json(body, 200) : c.json(body, 503);
    });
