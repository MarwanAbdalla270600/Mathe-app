import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { Button, FormField, Input, TranslatePipe } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-forgot-password-page',
  imports: [TranslatePipe, ReactiveFormsModule, RouterLink, AuthLayout, Button, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <mmp-auth-layout [heading]="'title.forgot' | t" [lead]="'auth.forgot.lead' | t">
      @if (sent()) {
        <p role="status">
          {{ 'auth.forgot.sent' | t }}
        </p>
      } @else {
        <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error()! | t }}
            </p>
          }
          <mmp-form-field [label]="'auth.email' | t">
            <input mmpInput type="email" formControlName="email" autocomplete="email" required />
          </mmp-form-field>
          <button mmpButton type="submit" [loading]="busy()" [block]="true">
            {{ 'auth.forgot.send' | t }}
          </button>
        </form>
      }
      <p authFooter>
        <a routerLink="/anmelden" class="text-primary underline">{{ 'auth.backToLogin' | t }}</a>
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
    if (this.form.invalid) return this.error.set('auth.err.email');
    this.busy.set(true);
    const error = await this.auth.requestPasswordReset(this.form.getRawValue().email.trim());
    this.busy.set(false);
    // Aus Datenschutzgründen verraten wir nicht, ob ein Konto existiert.
    if (error === 'auth.err.TOO_MANY_REQUESTS') this.error.set(error);
    else this.sent.set(true);
  }
}
