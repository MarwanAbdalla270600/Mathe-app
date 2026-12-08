import { inject } from '@angular/core';
import { type CanActivateFn, Router } from '@angular/router';
import type { Permission } from '@mmp/domain';
import { AuthService } from './auth.service';

/** Nur angemeldet; sonst zur Anmeldung mit Rücksprung. */
export const authGuard: CanActivateFn = async (_route, state) => {
  const auth = inject(AuthService);
  await auth.ensureLoaded();
  return (
    auth.isAuthenticated() ||
    inject(Router).createUrlTree(['/anmelden'], { queryParams: { weiter: state.url } })
  );
};

/** Lernbereiche: angemeldet, Profil vollständig und (unter 14) Zustimmung erteilt. */
export const learnerGuard: CanActivateFn = async (_route, state) => {
  const auth = inject(AuthService);
  const router = inject(Router);
  await auth.ensureLoaded();
  if (!auth.isAuthenticated())
    return router.createUrlTree(['/anmelden'], { queryParams: { weiter: state.url } });
  if (!auth.isOnboarded() || auth.needsGuardianConsent())
    return router.createUrlTree(['/profil/einrichten']);
  return true;
};

/** Seiten nur für nicht angemeldete Personen (Login, Registrierung). */
export const guestGuard: CanActivateFn = async () => {
  const auth = inject(AuthService);
  await auth.ensureLoaded();
  return !auth.isAuthenticated() || inject(Router).createUrlTree(['/']);
};

export const permissionGuard =
  (permission: Permission): CanActivateFn =>
  async () => {
    const auth = inject(AuthService);
    await auth.ensureLoaded();
    return auth.can(permission) || inject(Router).createUrlTree(['/']);
  };
