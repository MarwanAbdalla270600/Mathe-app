import type { MiddlewareHandler } from 'hono';
import type { AppEnv } from './app-env.js';
import { problem } from './problem-details.js';

export interface RateLimitRule {
  readonly name: string;
  readonly method?: string;
  /** Exakter Pfad oder Präfix mit abschließendem `*` */
  readonly path: string;
  readonly windowMs: number;
  readonly max: number;
}

/** Standardregeln: teure oder ratbare Endpunkte streng, alles andere großzügig. */
export const DEFAULT_RATE_LIMITS: readonly RateLimitRule[] = [
  { name: 'tutor', method: 'POST', path: '/api/v1/coaching/tutor', windowMs: 3_600_000, max: 30 },
  { name: 'konto-loeschen', method: 'POST', path: '/api/v1/me/delete', windowMs: 900_000, max: 5 },
  { name: 'datenexport', method: 'GET', path: '/api/v1/me/export', windowMs: 3_600_000, max: 10 },
  {
    name: 'klassencode',
    method: 'POST',
    path: '/api/v1/classroom/my-classes',
    windowMs: 600_000,
    max: 10,
  },
  {
    name: 'elternmail',
    method: 'POST',
    path: '/api/v1/me/guardian-consent',
    windowMs: 3_600_000,
    max: 5,
  },
  { name: 'api', path: '/api/v1/*', windowMs: 60_000, max: 300 },
];

const matches = (rule: RateLimitRule, method: string, path: string) =>
  (!rule.method || rule.method === method) &&
  (rule.path.endsWith('*') ? path.startsWith(rule.path.slice(0, -1)) : path === rule.path);

/**
 * Fester Zeitfenster-Zähler im Speicher, pro Person (angemeldet) bzw. Client-Adresse.
 * Reicht für eine Instanz; bei mehreren Instanzen einen gemeinsamen Speicher verwenden
 * (siehe docs/deployment.md). Login und Registrierung begrenzt Better Auth selbst.
 */
export const rateLimit = (
  rules: readonly RateLimitRule[] = DEFAULT_RATE_LIMITS,
  now: () => number = Date.now,
): MiddlewareHandler<AppEnv> => {
  const counters = new Map<string, { count: number; resetAt: number }>();
  return async (c, next) => {
    const rule = rules.find((r) => matches(r, c.req.method, c.req.path));
    if (!rule) return next();
    const client =
      c.get('user')?.id ??
      // X-Real-IP setzt der Reverse Proxy (nginx) selbst; X-Forwarded-For wäre vom Client fälschbar
      c.req.header('x-real-ip') ??
      'anonym';
    const key = `${rule.name}:${client}`;
    const t = now();
    if (counters.size > 50_000)
      for (const [k, v] of counters) if (v.resetAt <= t) counters.delete(k);
    let entry = counters.get(key);
    if (!entry || entry.resetAt <= t) {
      entry = { count: 0, resetAt: t + rule.windowMs };
      counters.set(key, entry);
    }
    entry.count++;
    c.header('RateLimit-Limit', String(rule.max));
    c.header('RateLimit-Remaining', String(Math.max(0, rule.max - entry.count)));
    if (entry.count > rule.max) {
      const retry = Math.ceil((entry.resetAt - t) / 1000);
      c.header('Retry-After', String(retry));
      return problem(
        c,
        429,
        'zu-viele-anfragen',
        `Zu viele Anfragen. Bitte versuche es in ${retry < 120 ? `${retry} Sekunden` : `${Math.ceil(retry / 60)} Minuten`} erneut.`,
      );
    }
    return next();
  };
};
