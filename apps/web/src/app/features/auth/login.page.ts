import { ChangeDetectionStrategy, Component, inject, input, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { Button, FormField, Input, TranslatePipe } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-login-page',
  imports: [TranslatePipe, ReactiveFormsModule, RouterLink, AuthLayout, Button, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-auth-layout [heading]="'auth.login.heading' | t" [lead]="'auth.login.lead' | t">
      <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
        @if (error()) {
          <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
            {{ error()! | t }}
          </p>
        }
        <mmp-form-field [label]="'auth.email' | t">
          <input mmpInput type="email" formControlName="email" autocomplete="email" required />
        </mmp-form-field>
        <mmp-form-field [label]="'auth.password' | t">
          <input
            mmpInput
            type="password"
            formControlName="password"
            autocomplete="current-password"
            required
          />
        </mmp-form-field>
        <a routerLink="/passwort-vergessen" class="-mt-2 text-sm text-primary underline">{{
          'auth.login.forgot' | t
        }}</a>
        <button mmpButton type="submit" [loading]="busy()" [block]="true">
          {{ 'auth.login.submit' | t }}
        </button>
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
              {{ (p === 'google' ? 'auth.login.google' : 'auth.login.microsoft') | t }}
            </button>
          }
        </div>
      }
      <p authFooter>
        {{ 'auth.login.noAccount' | t }}
        <a routerLink="/registrieren" class="text-primary underline">{{
          'auth.login.register' | t
        }}</a>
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
      this.error.set('auth.err.loginMissing');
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
