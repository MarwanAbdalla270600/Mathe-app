import type { MiddlewareHandler } from 'hono';
import type { AppEnv } from '../../../shared/http/app-env.js';
import { problem } from '../../../shared/http/problem-details.js';
import type { ProfileService } from '../application/profile-service.js';

/**
 * Lernfunktionen (Antworten speichern, Fortschritt) erst nach abgeschlossenem Onboarding und –
 * bei unter 14-Jährigen – nach Zustimmung der Erziehungsberechtigten (ADR-0015).
 */
export const requireLearningAccess =
  (profiles: ProfileService): MiddlewareHandler<AppEnv> =>
  async (c, next) => {
    const user = c.get('user');
    if (!user) return problem(c, 401, 'nicht-angemeldet', 'Bitte melde dich an.');
    const me = await profiles.getMe(user.id);
    if (!me?.onboarded)
      return problem(c, 403, 'profil-unvollstaendig', 'Bitte vervollständige zuerst dein Profil.');
    if (me.role === 'student' && me.guardianConsent === 'required') {
      return problem(
        c,
        403,
        'zustimmung-ausstehend',
        'Die Zustimmung deiner Erziehungsberechtigten fehlt noch.',
      );
    }
    return next();
  };
