import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Button } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

/** Ziel des Bestätigungslinks (Better Auth leitet nach der Prüfung hierher weiter). */
@Component({
  selector: 'mmp-email-verified-page',
  imports: [RouterLink, AuthLayout, Button],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (error()) {
      <mmp-auth-layout heading="Link ungültig">
        <p role="alert">
          Der Bestätigungslink ist ungültig oder abgelaufen. Melde dich an – wir schicken dir dann
          automatisch einen neuen.
        </p>
        <a routerLink="/anmelden" mmpButton class="mt-4">Zur Anmeldung</a>
      </mmp-auth-layout>
    } @else {
      <mmp-auth-layout heading="E-Mail bestätigt 🎉">
        <p role="status">
          Danke! Dein Konto ist aktiv. Jetzt noch kurz dein Profil einrichten, dann kann's losgehen.
        </p>
        <a
          [routerLink]="auth.isAuthenticated() ? '/profil/einrichten' : '/anmelden'"
          mmpButton
          class="mt-4"
          >Weiter</a
        >
      </mmp-auth-layout>
    }
  `,
})
export class EmailVerifiedPage {
  readonly error = input<string>();
  protected readonly auth = inject(AuthService);

  constructor() {
    void this.auth.refresh();
  }
}
