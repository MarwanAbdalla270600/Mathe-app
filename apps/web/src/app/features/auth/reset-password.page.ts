import { ChangeDetectionStrategy, Component, inject, input, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { Button, FormField, Input, TranslatePipe } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-reset-password-page',
  imports: [TranslatePipe, ReactiveFormsModule, RouterLink, AuthLayout, Button, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-auth-layout [heading]="'auth.reset.heading' | t">
      @if (!token() || error() === 'INVALID') {
        <p role="alert">{{ 'auth.reset.invalid' | t }}</p>
        <a routerLink="/passwort-vergessen" class="mt-3 inline-block text-primary underline">{{
          'auth.reset.requestNew' | t
        }}</a>
      } @else if (done()) {
        <p role="status">
          {{ 'auth.reset.done' | t }}
        </p>
        <a routerLink="/anmelden" mmpButton class="mt-4">{{ 'auth.reset.signIn' | t }}</a>
      } @else {
        <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error()! | t }}
            </p>
          }
          <mmp-form-field [label]="'auth.reset.password' | t" [hint]="'auth.reset.hint' | t">
            <input
              mmpInput
              type="password"
              formControlName="password"
              autocomplete="new-password"
              required
            />
          </mmp-form-field>
          <button mmpButton type="submit" [loading]="busy()" [block]="true">
            {{ 'auth.reset.save' | t }}
          </button>
        </form>
      }
    </mmp-auth-layout>
  `,
})
export class ResetPasswordPage {
  readonly token = input<string>();
  private readonly auth = inject(AuthService);
  protected readonly form = inject(NonNullableFormBuilder).group({
    password: ['', [Validators.required, Validators.minLength(10)]],
  });
  protected readonly busy = signal(false);
  protected readonly done = signal(false);
  protected readonly error = signal<string | null>(null);

  protected async submit(): Promise<void> {
    if (this.form.invalid) return this.error.set('auth.err.passwordLength');
    this.busy.set(true);
    const error = await this.auth.resetPassword(this.token()!, this.form.getRawValue().password);
    this.busy.set(false);
    if (error) this.error.set(error === 'auth.err.INVALID_TOKEN' ? 'INVALID' : error);
    else this.done.set(true);
  }
}
