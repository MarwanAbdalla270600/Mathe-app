import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import type { SchoolType } from '@mmp/domain';
import { Button, Card, FormField, Input, ToastService } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';
import { BHS_CLUSTERS, gradeOptions, schoolTypeOptions } from './school-options';

@Component({
  selector: 'mmp-onboarding-page',
  imports: [ReactiveFormsModule, Button, Card, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="mx-auto max-w-xl">
      <h1 class="text-2xl font-bold tracking-tight">Dein Profil</h1>
      <p class="mt-2 text-fg-muted">
        Damit wir dir die passenden Aufgaben und einen Lernplan bis zur Matura vorschlagen können.
      </p>

      @if (!auth.isOnboarded() || editing()) {
        <form [formGroup]="form" (ngSubmit)="save()" class="mt-6 grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error() }}
            </p>
          }
          <mmp-form-field label="Schultyp">
            <select mmpInput formControlName="schoolType" required>
              <option value="" disabled>Bitte wählen</option>
              @for (o of schoolTypes; track o.value) {
                <option [value]="o.value">{{ o.label }}</option>
              }
            </select>
          </mmp-form-field>
          <mmp-form-field
            label="Schulstufe"
            hint="Die 12. Schulstufe ist in der AHS die 8. Klasse (Maturaklasse)."
          >
            <select mmpInput formControlName="schoolGrade" required>
              <option [ngValue]="null" disabled>Bitte wählen</option>
              @for (o of grades(); track o.value) {
                <option [ngValue]="o.value">{{ o.label }}</option>
              }
            </select>
          </mmp-form-field>
          @if (isBhs()) {
            <mmp-form-field
              label="Cluster für Teil B"
              hint="Bestimmt die schultypspezifischen Aufgaben der Angewandten Mathematik."
            >
              <select mmpInput formControlName="bhsCluster">
                @for (c of clusters; track c.value) {
                  <option [value]="c.value">{{ c.label }}</option>
                }
              </select>
            </mmp-form-field>
          }
          <mmp-form-field
            label="Geburtsjahr"
            hint="Nur das Jahr – wir brauchen es wegen der Zustimmung der Eltern unter 14 Jahren."
          >
            <input
              mmpInput
              type="number"
              inputmode="numeric"
              formControlName="birthYear"
              [min]="currentYear - 80"
              [max]="currentYear - 9"
              required
            />
          </mmp-form-field>
          <mmp-form-field
            label="Geplanter Maturatermin"
            [optional]="true"
            hint="Daraus erstellen wir deinen Wochenplan."
          >
            <input mmpInput type="date" formControlName="maturaDate" />
          </mmp-form-field>
          <mmp-form-field label="Zielnote" [optional]="true">
            <select mmpInput formControlName="targetGrade">
              <option [ngValue]="null">Keine Angabe</option>
              <option [ngValue]="1">1 – Sehr gut</option>
              <option [ngValue]="2">2 – Gut</option>
              <option [ngValue]="3">3 – Befriedigend</option>
              <option [ngValue]="4">4 – Genügend (einfach bestehen)</option>
            </select>
          </mmp-form-field>
          <button mmpButton type="submit" [loading]="busy()">Speichern und weiter</button>
        </form>
      } @else {
        <mmp-card class="mt-6" heading="Profil gespeichert">
          <p>Super, dein Profil ist vollständig.</p>
          <button
            mmpButton
            variant="secondary"
            class="mt-3"
            type="button"
            (click)="editing.set(true)"
          >
            Profil bearbeiten
          </button>
        </mmp-card>
      }

      @if (auth.isOnboarded() && auth.needsGuardianConsent()) {
        <mmp-card class="mt-6" heading="Zustimmung deiner Eltern">
          <p class="text-fg-muted">
            Weil du jünger als 14 bist, brauchen wir nach österreichischem Recht die Zustimmung
            eines Elternteils, bevor wir deinen Lernfortschritt speichern dürfen.
          </p>
          @if (auth.me()?.guardianRequestPending) {
            <p class="mt-3 rounded-md bg-warning-soft p-3 text-sm text-warning" role="status">
              Die Anfrage ist unterwegs. Sobald sie bestätigt ist, kannst du loslegen.
            </p>
          }
          <form
            [formGroup]="guardianForm"
            (ngSubmit)="requestGuardian()"
            class="mt-4 grid gap-3"
            novalidate
          >
            <mmp-form-field label="E-Mail-Adresse eines Elternteils">
              <input
                mmpInput
                type="email"
                formControlName="guardianEmail"
                autocomplete="off"
                required
              />
            </mmp-form-field>
            <button mmpButton type="submit" [loading]="busy()">
              {{ auth.me()?.guardianRequestPending ? 'Erneut senden' : 'Anfrage senden' }}
            </button>
          </form>
        </mmp-card>
      }
    </div>
  `,
})
export class OnboardingPage {
  protected readonly auth = inject(AuthService);
  private readonly api = inject(MeApi);
  private readonly router = inject(Router);
  private readonly toast = inject(ToastService);
  private readonly fb = inject(NonNullableFormBuilder);
  protected readonly currentYear = new Date().getFullYear();
  protected readonly schoolTypes = schoolTypeOptions;
  protected readonly clusters = BHS_CLUSTERS;
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly editing = signal(false);

  private readonly profile = this.auth.me()?.profile;
  protected readonly form = this.fb.group({
    schoolType: this.fb.control<SchoolType | ''>(
      this.profile?.schoolType ?? '',
      Validators.required,
    ),
    schoolGrade: this.fb.control<number | null>(
      this.profile?.schoolGrade ?? null,
      Validators.required,
    ),
    bhsCluster: this.fb.control<string>(this.profile?.bhsCluster ?? 'HTL'),
    birthYear: this.fb.control<number | null>(this.profile?.birthYear ?? null, [
      Validators.required,
      Validators.min(this.currentYear - 80),
      Validators.max(this.currentYear - 9),
    ]),
    maturaDate: this.fb.control<string>(this.profile?.maturaDate ?? ''),
    targetGrade: this.fb.control<number | null>(this.profile?.goals.targetGrade ?? null),
  });
  protected readonly guardianForm = this.fb.group({
    guardianEmail: ['', [Validators.required, Validators.email]],
  });

  private readonly schoolType = toSignal(this.form.controls.schoolType.valueChanges, {
    initialValue: this.form.controls.schoolType.value,
  });
  protected readonly isBhs = computed(() => !!this.schoolType() && this.schoolType() !== 'AHS');
  protected readonly grades = computed(() => gradeOptions(this.schoolType() || null));

  protected async save(): Promise<void> {
    if (this.form.invalid)
      return this.error.set('Bitte fülle Schultyp, Schulstufe und Geburtsjahr aus.');
    const v = this.form.getRawValue();
    this.busy.set(true);
    try {
      const me = await this.api.updateProfile({
        schoolType: v.schoolType || null,
        schoolGrade: v.schoolGrade,
        bhsCluster: this.isBhs() ? v.bhsCluster : null,
        birthYear: v.birthYear,
        maturaDate: v.maturaDate || null,
        goals: v.targetGrade ? { targetGrade: v.targetGrade } : {},
      });
      this.auth.setMe(me);
      this.error.set(null);
      this.editing.set(false);
      if (!this.auth.needsGuardianConsent()) {
        this.toast.show('Profil gespeichert.', 'success');
        await this.router.navigateByUrl('/');
      }
    } catch (e) {
      this.error.set(problemMessage(e));
    } finally {
      this.busy.set(false);
    }
  }

  protected async requestGuardian(): Promise<void> {
    if (this.guardianForm.invalid)
      return this.toast.show('Bitte gib eine gültige E-Mail-Adresse ein.', 'error');
    this.busy.set(true);
    try {
      await this.api.requestGuardianConsent(this.guardianForm.getRawValue().guardianEmail);
      await this.auth.refresh();
      this.toast.show('Anfrage gesendet.', 'success');
    } catch (e) {
      this.toast.show(problemMessage(e), 'error');
    } finally {
      this.busy.set(false);
    }
  }
}
