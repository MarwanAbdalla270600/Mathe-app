import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { Button, Choice, FormField, Input, TranslatePipe } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-register-page',
  imports: [
    TranslatePipe,
    ReactiveFormsModule,
    RouterLink,
    AuthLayout,
    Button,
    Choice,
    FormField,
    Input,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (sentTo(); as email) {
      <mmp-auth-layout [heading]="'auth.register.almost' | t" [lead]="'auth.register.confirm' | t">
        <p>
          {{ 'auth.register.sentA' | t }} <strong>{{ email }}</strong>
          {{ 'auth.register.sentB' | t }}
        </p>
        <p class="mt-3 text-sm text-fg-muted">
          {{ 'auth.register.noMail' | t }}
        </p>
        <button
          mmpButton
          variant="secondary"
          class="mt-2"
          type="button"
          (click)="resend(email)"
          [loading]="busy()"
        >
          {{ 'auth.register.resend' | t }}
        </button>
        @if (info()) {
          <p class="mt-3 text-sm text-success" role="status">{{ info()! | t }}</p>
        }
      </mmp-auth-layout>
    } @else {
      <mmp-auth-layout [heading]="'auth.register.heading' | t" [lead]="'auth.register.lead' | t">
        <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error()! | t }}
            </p>
          }
          <mmp-form-field [label]="'auth.register.name' | t" [hint]="'auth.register.nameHint' | t">
            <input mmpInput formControlName="name" autocomplete="given-name" required />
          </mmp-form-field>
          <mmp-form-field [label]="'auth.email' | t">
            <input mmpInput type="email" formControlName="email" autocomplete="email" required />
          </mmp-form-field>
          <mmp-form-field [label]="'auth.password' | t" [hint]="'auth.register.passwordHint' | t">
            <input
              mmpInput
              type="password"
              formControlName="password"
              autocomplete="new-password"
              required
              minlength="10"
            />
          </mmp-form-field>
          <label class="flex items-start gap-3 text-sm">
            <input type="checkbox" mmpCheckbox formControlName="accept" class="mt-0.5" />
            <span>
              {{ 'auth.register.acceptA' | t }}
              <a routerLink="/nutzungsbedingungen" target="_blank" class="text-primary underline">{{
                'title.terms' | t
              }}</a>
              {{ 'auth.register.acceptB' | t }}
              <a routerLink="/datenschutz" target="_blank" class="text-primary underline">{{
                'auth.register.privacy' | t
              }}</a>{{ 'auth.register.acceptC' | t }}
            </span>
          </label>
          <button mmpButton type="submit" [loading]="busy()" [block]="true">
            {{ 'auth.register.heading' | t }}
          </button>
        </form>
        <p authFooter>
          {{ 'auth.register.already' | t }}
          <a routerLink="/anmelden" class="text-primary underline">{{ 'auth.login.submit' | t }}</a>
        </p>
      </mmp-auth-layout>
    }
  `,
})
export class RegisterPage {
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);
  protected readonly form = inject(NonNullableFormBuilder).group({
    name: ['', [Validators.required, Validators.maxLength(80)]],
    email: ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required, Validators.minLength(10)]],
    accept: [false, Validators.requiredTrue],
  });
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly info = signal<string | null>(null);
  protected readonly sentTo = signal<string | null>(null);

  protected async submit(): Promise<void> {
    const v = this.form.getRawValue();
    if (this.form.invalid) {
      this.error.set(
        !v.accept
          ? 'auth.err.accept'
          : v.password.length < 10
            ? 'auth.err.passwordLength'
            : 'auth.err.fields',
      );
      return;
    }
    this.busy.set(true);
    const error = await this.auth.signUp(v.name.trim(), v.email.trim(), v.password);
    this.error.set(error);
    if (!error) {
      // Ohne Bestätigungspflicht (Testinstanz) ist man direkt angemeldet
      await this.auth.refresh();
      if (this.auth.isAuthenticated()) await this.router.navigateByUrl('/profil/einrichten');
      else this.sentTo.set(v.email.trim());
    }
    this.busy.set(false);
  }

  protected async resend(email: string): Promise<void> {
    this.busy.set(true);
    const error = await this.auth.resendVerification(email);
    this.busy.set(false);
    this.info.set(error ?? 'auth.register.resent');
  }
}
