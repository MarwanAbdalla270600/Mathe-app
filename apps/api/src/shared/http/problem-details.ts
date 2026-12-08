import type { ProblemDetails } from '@mmp/contracts';
import type { Context } from 'hono';
import { HTTPException } from 'hono/http-exception';
import type { ContentfulStatusCode } from 'hono/utils/http-status';
import type { ZodError } from 'zod';
import type { Logger } from '../logging/logger.js';

const PROBLEM_BASE = 'https://mathematurapilot.at/probleme';

export const problem = (
  c: Context,
  status: ContentfulStatusCode,
  slug: string,
  title: string,
  extra: Partial<Omit<ProblemDetails, 'status' | 'title' | 'type'>> = {},
) => {
  const body: ProblemDetails = {
    type: `${PROBLEM_BASE}/${slug}`,
    title,
    status,
    instance: c.req.path,
    ...extra,
  };
  return c.body(JSON.stringify(body), status, { 'Content-Type': 'application/problem+json' });
};

export const validationProblem = (c: Context, error: ZodError) =>
  problem(c, 422, 'validierung', 'Die Anfrage enthält ungültige Daten.', {
    errors: error.issues.map((i) => ({ path: i.path.join('.'), message: i.message })),
  });

/** Zentrale Fehlerbehandlung: alle Fehler werden als RFC-9457-Problem-Details ausgeliefert. */
export const createErrorHandler = (logger: Logger) => (error: Error, c: Context) => {
  if (error instanceof HTTPException) {
    return problem(c, error.status as ContentfulStatusCode, 'http', error.message || 'Fehler');
  }
  logger.error({ err: error, path: c.req.path }, 'Unbehandelter Fehler');
  return problem(c, 500, 'intern', 'Interner Serverfehler', {
    detail: 'Es ist ein unerwarteter Fehler aufgetreten. Bitte versuche es später erneut.',
  });
};

export const notFoundHandler = (c: Context) =>
  problem(c, 404, 'nicht-gefunden', 'Ressource nicht gefunden');
