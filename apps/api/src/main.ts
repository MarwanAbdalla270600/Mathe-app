import { serve } from '@hono/node-server';
import { createDatabase } from '@mmp/db';
import { createApp } from './app.js';
import { loadEnv } from './config/env.js';
import { createLogger } from './shared/logging/logger.js';

const env = loadEnv();
const logger = createLogger(env);
const database = createDatabase(env.DATABASE_URL);

const app = createApp({
  env,
  logger,
  health: {
    version: process.env['npm_package_version'] ?? '0.0.0',
    startedAt: new Date(),
    checks: { database: () => database.ping() },
  },
});

const server = serve({ fetch: app.fetch, port: env.API_PORT }, ({ port }) => {
  logger.info(`API läuft auf http://localhost:${port} – OpenAPI-Doku: /docs`);
});

const shutdown = (signal: string) => {
  logger.info({ signal }, 'Fahre herunter …');
  server.close(async () => {
    await database.close();
    process.exit(0);
  });
};
process.on('SIGINT', () => shutdown('SIGINT'));
process.on('SIGTERM', () => shutdown('SIGTERM'));
