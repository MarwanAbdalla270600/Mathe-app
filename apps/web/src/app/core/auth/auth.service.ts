import { HttpErrorResponse } from '@angular/common/http';
import { Injectable, computed, inject, signal } from '@angular/core';
import type { Me } from '@mmp/contracts';
import { hasPermission, type Permission } from '@mmp/domain';
import { createAuthClient } from 'better-auth/client';
import { MeApi } from '../api/me-api';

const ERROR_MESSAGES: Record<string, string> = {
  INVALID_EMAIL_OR_PASSWORD: 'E-Mail-Adresse oder Passwort ist falsch.',
  EMAIL_NOT_VERIFIED:
    'Bitte bestätige zuerst deine E-Mail-Adresse. Wir haben dir einen neuen Link geschickt.',
  USER_ALREADY_EXISTS:
    'Mit dieser E-Mail-Adresse gibt es schon ein Konto. Melde dich an oder setze dein Passwort zurück.',
  USER_ALREADY_EXISTS_USE_ANOTHER_EMAIL: 'Mit dieser E-Mail-Adresse gibt es schon ein Konto.',
  PASSWORD_TOO_SHORT: 'Das Passwort muss mindestens 10 Zeichen lang sein.',
  PASSWORD_TOO_LONG: 'Das Passwort ist zu lang.',
  INVALID_TOKEN: 'Der Link ist ungültig oder abgelaufen. Bitte fordere einen neuen an.',
  TOO_MANY_REQUESTS: 'Zu viele Versuche. Bitte warte kurz und versuche es dann erneut.',
};

export const authErrorMessage = (
  error: { code?: string | undefined; status?: number; message?: string | undefined } | null,
): string =>
  (error?.status === 429 ? ERROR_MESSAGES['TOO_MANY_REQUESTS'] : undefined) ??
  (error?.code ? ERROR_MESSAGES[error.code] : undefined) ??
  'Das hat leider nicht geklappt. Bitte versuche es noch einmal.';

/**
 * Sitzungszustand der App. Die Session selbst liegt in einem HttpOnly-Cookie;
 * hier halten wir nur das geladene Konto (`/api/v1/me`) als Signal.
 */
@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly meApi = inject(MeApi);
  readonly client = createAuthClient({
    baseURL: typeof window === 'undefined' ? 'http://localhost' : window.location.origin,
  });

  private readonly state = signal<{
    status: 'unknown' | 'anonymous' | 'authenticated';
    me: Me | null;
  }>({ status: 'unknown', me: null });
  readonly me = computed(() => this.state().me);
  readonly status = computed(() => this.state().status);
  readonly isAuthenticated = computed(() => this.state().status === 'authenticated');
  readonly isOnboarded = computed(() => this.me()?.onboarded ?? false);
  readonly needsGuardianConsent = computed(
    () => this.me()?.role === 'student' && this.me()?.guardianConsent === 'required',
  );
  private loading: Promise<void> | null = null;

  can(permission: Permission): boolean {
    const me = this.me();
    return me ? hasPermission(me.role, permission) : false;
  }

  /** Lädt das Konto einmalig (Guards warten darauf). */
  ensureLoaded(): Promise<void> {
    return this.state().status !== 'unknown'
      ? Promise.resolve()
      : (this.loading ??= this.refresh());
  }

  async refresh(): Promise<void> {
    try {
      this.state.set({ status: 'authenticated', me: await this.meApi.load() });
    } catch (error) {
      if (error instanceof HttpErrorResponse && (error.status === 401 || error.status === 403)) {
        this.state.set({ status: 'anonymous', me: null });
      } else {
        this.state.set({ status: 'anonymous', me: null });
      }
    } finally {
      this.loading = null;
    }
  }

  setMe(me: Me): void {
    this.state.set({ status: 'authenticated', me });
  }

  async signIn(email: string, password: string): Promise<string | null> {
    // Ohne callbackURL: Better Auth würde sonst nach erfolgreicher Anmeldung dorthin umleiten
    const { error } = await this.client.signIn.email({ email, password });
    if (error) return authErrorMessage(error);
    await this.refresh();
    return null;
  }

  async signUp(name: string, email: string, password: string): Promise<string | null> {
    const { error } = await this.client.signUp.email({
      name,
      email,
      password,
      callbackURL: '/email-bestaetigt',
    });
    return error ? authErrorMessage(error) : null;
  }

  async signInWithProvider(provider: 'google' | 'microsoft'): Promise<void> {
    await this.client.signIn.social({ provider, callbackURL: `${window.location.origin}/` });
  }

  async signOut(): Promise<void> {
    await this.client.signOut();
    this.state.set({ status: 'anonymous', me: null });
  }

  async requestPasswordReset(email: string): Promise<string | null> {
    const { error } = await this.client.requestPasswordReset({
      email,
      redirectTo: `${window.location.origin}/passwort-zuruecksetzen`,
    });
    return error ? authErrorMessage(error) : null;
  }

  async resetPassword(token: string, newPassword: string): Promise<string | null> {
    const { error } = await this.client.resetPassword({ token, newPassword });
    return error ? authErrorMessage(error) : null;
  }

  async resendVerification(email: string): Promise<string | null> {
    const { error } = await this.client.sendVerificationEmail({
      email,
      callbackURL: '/email-bestaetigt',
    });
    return error ? authErrorMessage(error) : null;
  }
}
