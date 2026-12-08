import type { MiddlewareHandler } from 'hono';
import { problem } from './problem-details.js';

const SAFE = new Set(['GET', 'HEAD', 'OPTIONS']);

/**
 * CSRF-Schutz für zustandsändernde API-Aufrufe: Der Browser muss eine vertrauenswürdige
 * Herkunft mitsenden (Origin bzw. Sec-Fetch-Site: same-origin). Ergänzt SameSite=Lax-Cookies.
 */
export const originCheck =
  (trusted: readonly string[]): MiddlewareHandler =>
  async (c, next) => {
    if (SAFE.has(c.req.method)) return next();
    const origin = c.req.header('origin');
    const fetchSite = c.req.header('sec-fetch-site');
    const ok = origin
      ? trusted.includes(origin)
      : fetchSite === undefined || fetchSite === 'same-origin' || fetchSite === 'none';
    if (!ok)
      return problem(
        c,
        403,
        'herkunft-ungueltig',
        'Anfrage von einer nicht vertrauenswürdigen Herkunft.',
      );
    return next();
  };
