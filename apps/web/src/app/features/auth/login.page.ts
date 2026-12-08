import { ChangeDetectionStrategy, Component, inject, input, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { Button, FormField, Input } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-login-page',
  imports: [ReactiveFormsModule, RouterLink, AuthLayout, Button, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-auth-layout heading="Anmelden" lead="Schön, dass du wieder da bist.">
      <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
        @if (error()) {
          <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
            {{ error() }}
          </p>
        }
        <mmp-form-field label="E-Mail-Adresse">
          <input mmpInput type="email" formControlName="email" autocomplete="email" required />
        </mmp-form-field>
        <mmp-form-field label="Passwort">
          <input
            mmpInput
            type="password"
            formControlName="password"
            autocomplete="current-password"
            required
          />
        </mmp-form-field>
        <a routerLink="/passwort-vergessen" class="-mt-2 text-sm text-primary underline"
          >Passwort vergessen?</a
        >
        <button mmpButton type="submit" [loading]="busy()" [block]="true">Anmelden</button>
      </form>
      @if (providers().length) {
        <div class="mt-5 grid gap-2 border-t border-border pt-5">
          @for (p of providers(); track p) {
            <button
              mmpButton
              variant="secondary"
              [block]="true"
              type="button"
              (click)="auth.signInWithProvider(p)"
            >
              Mit {{ p === 'google' ? 'Google' : 'Microsoft (Schulkonto)' }} anmelden
            </button>
          }
        </div>
      }
      <p authFooter>
        Noch kein Konto?
        <a routerLink="/registrieren" class="text-primary underline">Kostenlos registrieren</a>
      </p>
    </mmp-auth-layout>
  `,
})
export class LoginPage {
  readonly weiter = input<string>();
  protected readonly auth = inject(AuthService);
  private readonly router = inject(Router);
  protected readonly form = inject(NonNullableFormBuilder).group({
    email: ['', [Validators.required, Validators.email]],
    password: ['', Validators.required],
  });
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly providers = signal<('google' | 'microsoft')[]>([]);

  constructor() {
    inject(MeApi)
      .providers()
      .then((p) =>
        this.providers.set(
          p.filter((x): x is 'google' | 'microsoft' => x === 'google' || x === 'microsoft'),
        ),
      )
      .catch(() => undefined);
  }

  protected async submit(): Promise<void> {
    if (this.form.invalid) {
      this.error.set('Bitte gib deine E-Mail-Adresse und dein Passwort ein.');
      return;
    }
    this.busy.set(true);
    const { email, password } = this.form.getRawValue();
    const error = await this.auth.signIn(email, password);
    this.busy.set(false);
    this.error.set(error);
    if (!error) {
      const target = this.weiter()?.startsWith('/') ? this.weiter()! : '/';
      await this.router.navigateByUrl(this.auth.isOnboarded() ? target : '/profil/einrichten');
    }
  }
}
