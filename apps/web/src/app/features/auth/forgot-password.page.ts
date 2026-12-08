import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { Button, FormField, Input } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-forgot-password-page',
  imports: [ReactiveFormsModule, RouterLink, AuthLayout, Button, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-auth-layout
      heading="Passwort vergessen"
      lead="Wir schicken dir einen Link, mit dem du ein neues Passwort festlegen kannst."
    >
      @if (sent()) {
        <p role="status">
          Wenn ein Konto mit dieser Adresse existiert, ist der Link jetzt unterwegs. Er ist eine
          Stunde gültig.
        </p>
      } @else {
        <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error() }}
            </p>
          }
          <mmp-form-field label="E-Mail-Adresse">
            <input mmpInput type="email" formControlName="email" autocomplete="email" required />
          </mmp-form-field>
          <button mmpButton type="submit" [loading]="busy()" [block]="true">Link senden</button>
        </form>
      }
      <p authFooter>
        <a routerLink="/anmelden" class="text-primary underline">Zurück zur Anmeldung</a>
      </p>
    </mmp-auth-layout>
  `,
})
export class ForgotPasswordPage {
  private readonly auth = inject(AuthService);
  protected readonly form = inject(NonNullableFormBuilder).group({
    email: ['', [Validators.required, Validators.email]],
  });
  protected readonly busy = signal(false);
  protected readonly sent = signal(false);
  protected readonly error = signal<string | null>(null);

  protected async submit(): Promise<void> {
    if (this.form.invalid) return this.error.set('Bitte gib eine gültige E-Mail-Adresse ein.');
    this.busy.set(true);
    const error = await this.auth.requestPasswordReset(this.form.getRawValue().email.trim());
    this.busy.set(false);
    // Aus Datenschutzgründen verraten wir nicht, ob ein Konto existiert.
    if (error && error.includes('Zu viele')) this.error.set(error);
    else this.sent.set(true);
  }
}
