import { ChangeDetectionStrategy, Component, inject, input, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { Button, FormField, Input } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-reset-password-page',
  imports: [ReactiveFormsModule, RouterLink, AuthLayout, Button, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-auth-layout heading="Neues Passwort festlegen">
      @if (!token() || error() === 'INVALID') {
        <p role="alert">Der Link ist ungültig oder abgelaufen.</p>
        <a routerLink="/passwort-vergessen" class="mt-3 inline-block text-primary underline"
          >Neuen Link anfordern</a
        >
      } @else if (done()) {
        <p role="status">
          Dein Passwort wurde geändert. Aus Sicherheitsgründen wurdest du auf allen Geräten
          abgemeldet.
        </p>
        <a routerLink="/anmelden" mmpButton class="mt-4">Jetzt anmelden</a>
      } @else {
        <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error() }}
            </p>
          }
          <mmp-form-field label="Neues Passwort" hint="Mindestens 10 Zeichen.">
            <input
              mmpInput
              type="password"
              formControlName="password"
              autocomplete="new-password"
              required
            />
          </mmp-form-field>
          <button mmpButton type="submit" [loading]="busy()" [block]="true">
            Passwort speichern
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
    if (this.form.invalid)
      return this.error.set('Das Passwort muss mindestens 10 Zeichen lang sein.');
    this.busy.set(true);
    const error = await this.auth.resetPassword(this.token()!, this.form.getRawValue().password);
    this.busy.set(false);
    if (error) this.error.set(error.includes('ungültig') ? 'INVALID' : error);
    else this.done.set(true);
  }
}
