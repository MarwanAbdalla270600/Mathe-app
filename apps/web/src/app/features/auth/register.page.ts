import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { Button, Choice, FormField, Input } from '@mmp/ui';
import { AuthService } from '../../core/auth/auth.service';
import { AuthLayout } from './auth-layout';

@Component({
  selector: 'mmp-register-page',
  imports: [ReactiveFormsModule, RouterLink, AuthLayout, Button, Choice, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (sentTo(); as email) {
      <mmp-auth-layout heading="Fast geschafft!" lead="Bitte bestätige deine E-Mail-Adresse.">
        <p>
          Wir haben einen Bestätigungslink an <strong>{{ email }}</strong> geschickt. Klicke darauf,
          um dein Konto zu aktivieren.
        </p>
        <p class="mt-3 text-sm text-fg-muted">
          Keine E-Mail bekommen? Schau im Spam-Ordner nach oder
        </p>
        <button
          mmpButton
          variant="secondary"
          class="mt-2"
          type="button"
          (click)="resend(email)"
          [loading]="busy()"
        >
          Link erneut senden
        </button>
        @if (info()) {
          <p class="mt-3 text-sm text-success" role="status">{{ info() }}</p>
        }
      </mmp-auth-layout>
    } @else {
      <mmp-auth-layout
        heading="Konto erstellen"
        lead="Kostenlos, ohne Werbung, Daten bleiben in der EU."
      >
        <form [formGroup]="form" (ngSubmit)="submit()" class="grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error() }}
            </p>
          }
          <mmp-form-field label="Vorname oder Spitzname" hint="So sprechen wir dich in der App an.">
            <input mmpInput formControlName="name" autocomplete="given-name" required />
          </mmp-form-field>
          <mmp-form-field label="E-Mail-Adresse">
            <input mmpInput type="email" formControlName="email" autocomplete="email" required />
          </mmp-form-field>
          <mmp-form-field
            label="Passwort"
            hint="Mindestens 10 Zeichen. Ein Satz aus mehreren Wörtern ist sicher und leicht zu merken."
          >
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
              Ich akzeptiere die
              <a routerLink="/nutzungsbedingungen" target="_blank" class="text-primary underline"
                >Nutzungsbedingungen</a
              >
              und habe die
              <a routerLink="/datenschutz" target="_blank" class="text-primary underline"
                >Datenschutzerklärung</a
              >
              gelesen. Wenn ich jünger als 14 bin, frage ich im nächsten Schritt meine Eltern um
              Zustimmung.
            </span>
          </label>
          <button mmpButton type="submit" [loading]="busy()" [block]="true">Konto erstellen</button>
        </form>
        <p authFooter>
          Schon registriert? <a routerLink="/anmelden" class="text-primary underline">Anmelden</a>
        </p>
      </mmp-auth-layout>
    }
  `,
})
export class RegisterPage {
  private readonly auth = inject(AuthService);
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
          ? 'Bitte akzeptiere die Nutzungsbedingungen.'
          : v.password.length < 10
            ? 'Das Passwort muss mindestens 10 Zeichen lang sein.'
            : 'Bitte fülle alle Felder korrekt aus.',
      );
      return;
    }
    this.busy.set(true);
    const error = await this.auth.signUp(v.name.trim(), v.email.trim(), v.password);
    this.busy.set(false);
    this.error.set(error);
    if (!error) this.sentTo.set(v.email.trim());
  }

  protected async resend(email: string): Promise<void> {
    this.busy.set(true);
    const error = await this.auth.resendVerification(email);
    this.busy.set(false);
    this.info.set(error ?? 'Neuer Link ist unterwegs.');
  }
}
