import { Hono } from 'hono';
import { describe, expect, it } from 'vitest';
import type { AppEnv } from './app-env.js';
import { rateLimit } from './rate-limit.js';

const build = (now: () => number) => {
  const app = new Hono<AppEnv>();
  app.use('*', async (c, next) => {
    c.set('user', c.req.header('x-user') ? ({ id: c.req.header('x-user') } as never) : null);
    await next();
  });
  app.use(
    '*',
    rateLimit(
      [
        { name: 'streng', method: 'POST', path: '/api/v1/teuer', windowMs: 1000, max: 2 },
        { name: 'api', path: '/api/v1/*', windowMs: 1000, max: 100 },
      ],
      now,
    ),
  );
  app.all('*', (c) => c.text('ok'));
  return app;
};

describe('rateLimit', () => {
  it('begrenzt pro Person und Regel, mit Retry-After', async () => {
    let t = 0;
    const app = build(() => t);
    const post = (user: string) =>
      app.request('/api/v1/teuer', { method: 'POST', headers: { 'x-user': user } });
    expect((await post('a')).status).toBe(200);
    expect((await post('a')).status).toBe(200);
    const blocked = await post('a');
    expect(blocked.status).toBe(429);
    expect(blocked.headers.get('retry-after')).toBe('1');
    expect((await post('b')).status).toBe(200);
    // GET fällt unter die allgemeine Regel
    expect((await app.request('/api/v1/teuer', { headers: { 'x-user': 'a' } })).status).toBe(200);
    t = 1000;
    expect((await post('a')).status).toBe(200);
  });

  it('ignoriert Pfade ohne Regel', async () => {
    const app = build(() => 0);
    for (let i = 0; i < 5; i++) expect((await app.request('/health')).status).toBe(200);
  });
});
