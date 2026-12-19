import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import type { SchoolType } from '@mmp/domain';
import { Button, Card, FormField, Input, ToastService } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';
import { schoolTypeOptions } from './school-options';

@Component({
  selector: 'mmp-onboarding-page',
  imports: [ReactiveFormsModule, Button, Card, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="mx-auto max-w-xl">
      <h1 class="text-2xl font-bold tracking-tight">Dein Profil</h1>
      <p class="mt-2 text-fg-muted">
        Wir bereiten dich gezielt auf die Zentralmatura vor. Dafür brauchen wir nur deinen Schultyp.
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
          <p class="-mt-2 text-sm text-fg-muted">
            @if (isBhs()) {
              Du bekommst Aufgaben der Angewandten Mathematik (BHS) – Teil A und den Teil B deines
              Schultyps.
            } @else if (schoolType()) {
              Du bekommst Aufgaben der AHS-Zentralmatura (Typ 1 und Typ 2).
            }
          </p>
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
    </div>
  `,
})
export class OnboardingPage {
  protected readonly auth = inject(AuthService);
  private readonly api = inject(MeApi);
  private readonly router = inject(Router);
  private readonly toast = inject(ToastService);
  private readonly fb = inject(NonNullableFormBuilder);
  protected readonly schoolTypes = schoolTypeOptions;
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly editing = signal(false);

  private readonly profile = this.auth.me()?.profile;
  protected readonly form = this.fb.group({
    schoolType: this.fb.control<SchoolType | ''>(
      this.profile?.schoolType ?? '',
      Validators.required,
    ),
    maturaDate: this.fb.control<string>(this.profile?.maturaDate ?? ''),
    targetGrade: this.fb.control<number | null>(this.profile?.goals.targetGrade ?? null),
  });

  protected readonly schoolType = toSignal(this.form.controls.schoolType.valueChanges, {
    initialValue: this.form.controls.schoolType.value,
  });
  protected readonly isBhs = computed(() => !!this.schoolType() && this.schoolType() !== 'AHS');

  protected async save(): Promise<void> {
    if (this.form.invalid) return this.error.set('Bitte wähle deinen Schultyp.');
    const v = this.form.getRawValue();
    this.busy.set(true);
    try {
      const me = await this.api.updateProfile({
        schoolType: v.schoolType || null,
        maturaDate: v.maturaDate || null,
        goals: v.targetGrade ? { targetGrade: v.targetGrade } : {},
      });
      this.auth.setMe(me);
      this.error.set(null);
      this.editing.set(false);
      this.toast.show('Profil gespeichert.', 'success');
      await this.router.navigateByUrl('/');
    } catch (e) {
      this.error.set(problemMessage(e));
    } finally {
      this.busy.set(false);
    }
  }
}
