import { type Permission, hasPermission, isRole } from '@mmp/domain';
import type { MiddlewareHandler } from 'hono';
import type { AppEnv, AuthUser } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import type { Auth } from '../infrastructure/auth.js';

/** Lädt die Session (falls vorhanden) und stellt `c.var.user` bereit. */
export const sessionMiddleware =
  (auth: Pick<Auth, 'api'>): MiddlewareHandler<AppEnv> =>
  async (c, next) => {
    const result = await auth.api.getSession({ headers: c.req.raw.headers });
    const u = result?.user as (AuthUser & { role?: unknown }) | undefined;
    c.set(
      'user',
      u
        ? {
            id: u.id,
            email: u.email,
            name: u.name,
            emailVerified: u.emailVerified,
            role: isRole(u.role) ? u.role : 'student',
          }
        : null,
    );
    return next();
  };

/** Nur angemeldete Konten mit bestätigter E-Mail-Adresse. */
export const requireAuth: MiddlewareHandler<AppEnv> = async (c, next) => {
  const user = c.get('user');
  if (!user) return problem(c, 401, 'nicht-angemeldet', 'Bitte melde dich an.');
  if (!user.emailVerified)
    return problem(
      c,
      403,
      'email-nicht-bestaetigt',
      'Bitte bestätige zuerst deine E-Mail-Adresse.',
    );
  return next();
};

export const requirePermission =
  (permission: Permission): MiddlewareHandler<AppEnv> =>
  async (c, next) => {
    const user = c.get('user');
    if (!user) return problem(c, 401, 'nicht-angemeldet', 'Bitte melde dich an.');
    if (!hasPermission(user.role, permission))
      return problem(c, 403, 'keine-berechtigung', 'Dafür fehlt dir die Berechtigung.');
    return next();
  };
