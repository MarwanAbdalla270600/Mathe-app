import { serve } from '@hono/node-server';
import { createApp } from './app.js';
import { loadEnv } from './config/env.js';
import { createContainer } from './container.js';
import { createLogger } from './shared/logging/logger.js';

const env = loadEnv();
const logger = createLogger(env);
const container = createContainer(env, logger);

container.outboxDispatcher.start();
container.reminderJob.start();

const app = createApp({
  env,
  logger,
  auth: container.auth,
  modules: container.routes,
  health: {
    version: process.env['npm_package_version'] ?? '0.0.0',
    startedAt: new Date(),
    checks: { database: () => container.database.ping() },
  },
});

const server = serve({ fetch: app.fetch, port: env.API_PORT }, ({ port }) => {
  logger.info(`API läuft auf http://localhost:${port} – OpenAPI-Doku: /docs`);
});

const shutdown = (signal: string) => {
  logger.info({ signal }, 'Fahre herunter …');
  container.outboxDispatcher.stop();
  container.reminderJob.stop();
  server.close(async () => {
    await container.database.close();
    process.exit(0);
  });
};
process.on('SIGINT', () => shutdown('SIGINT'));
process.on('SIGTERM', () => shutdown('SIGTERM'));
