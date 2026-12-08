import { pino } from 'pino';
import { describe, expect, it } from 'vitest';
import { createApp } from './app.js';

const build = (dbUp: boolean) =>
  createApp({
    env: { CORS_ORIGINS: ['http://localhost:4200'], NODE_ENV: 'test' },
    logger: pino({ level: 'silent' }),
    health: { version: 'test', startedAt: new Date(), checks: { database: async () => dbUp } },
    auth: {
      api: { getSession: async () => null } as never,
      handler: async () => new Response(null, { status: 204 }),
    },
    modules: [],
  });

describe('API-Grundgerüst', () => {
  it('meldet Liveness', async () => {
    const res = await build(true).request('/health/live');
    expect(res.status).toBe(200);
  });

  it('meldet Readiness inkl. Datenbank-Check', async () => {
    const res = await build(true).request('/health/ready');
    expect(res.status).toBe(200);
    expect(await res.json()).toMatchObject({ status: 'ok', checks: { database: 'ok' } });
  });

  it('liefert 503, wenn die Datenbank nicht erreichbar ist', async () => {
    const res = await build(false).request('/health/ready');
    expect(res.status).toBe(503);
  });

  it('antwortet auf unbekannte Pfade mit Problem Details (RFC 9457)', async () => {
    const res = await build(true).request('/gibt-es-nicht');
    expect(res.status).toBe(404);
    expect(res.headers.get('content-type')).toContain('application/problem+json');
    expect(await res.json()).toMatchObject({ status: 404, instance: '/gibt-es-nicht' });
  });

  it('lehnt zustandsändernde Anfragen fremder Herkunft ab (CSRF)', async () => {
    const res = await build(true).request('/api/v1/me/profile', {
      method: 'PATCH',
      headers: { origin: 'https://evil.example' },
    });
    expect(res.status).toBe(403);
  });

  it('veröffentlicht ein OpenAPI-Dokument', async () => {
    const res = await build(true).request('/openapi.json');
    const doc = (await res.json()) as { paths: Record<string, unknown> };
    expect(Object.keys(doc.paths)).toContain('/health/ready');
  });
});
