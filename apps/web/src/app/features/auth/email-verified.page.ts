import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Button, TranslatePipe } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

/** Ziel des Bestätigungslinks (Better Auth leitet nach der Prüfung hierher weiter). */
@Component({
  selector: 'mmp-email-verified-page',
  imports: [TranslatePipe, RouterLink, AuthLayout, Button],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (error()) {
      <mmp-auth-layout [heading]="'auth.verified.invalidHeading' | t">
        <p role="alert">
          {{ 'auth.verified.invalid' | t }}
        </p>
        <a routerLink="/anmelden" mmpButton class="mt-4">{{ 'auth.toLogin' | t }}</a>
      </mmp-auth-layout>
    } @else {
      <mmp-auth-layout [heading]="'auth.verified.heading' | t">
        <p role="status">
          {{ 'auth.verified.text' | t }}
        </p>
        <a
          [routerLink]="auth.isAuthenticated() ? '/profil/einrichten' : '/anmelden'"
          mmpButton
          class="mt-4"
          >{{ 'common.continue' | t }}</a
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
