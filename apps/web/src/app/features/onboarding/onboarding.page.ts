import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import type { SchoolType } from '@mmp/domain';
import { Button, Card, FormField, Input, ToastService, TranslatePipe } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';
import { schoolTypeOptions } from './school-options';

@Component({
  selector: 'mmp-onboarding-page',
  imports: [TranslatePipe, ReactiveFormsModule, Button, Card, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="mx-auto max-w-xl">
      <h1 class="text-2xl font-bold tracking-tight">{{ 'onboarding.heading' | t }}</h1>
      <p class="mt-2 text-fg-muted">
        {{ 'onboarding.lead' | t }}
      </p>

      @if (!auth.isOnboarded() || editing()) {
        <form [formGroup]="form" (ngSubmit)="save()" class="mt-6 grid gap-4" novalidate>
          @if (error()) {
            <p class="rounded-md bg-danger-soft p-3 text-sm text-danger" role="alert">
              {{ error()! | t }}
            </p>
          }
          <mmp-form-field [label]="'profile.schoolType' | t">
            <select mmpInput formControlName="schoolType" required>
              <option value="" disabled>{{ 'ui.pleaseChoose' | t }}</option>
              @for (o of schoolTypes; track o.value) {
                <option [value]="o.value">{{ o.label | t }}</option>
              }
            </select>
          </mmp-form-field>
          <p class="-mt-2 text-sm text-fg-muted">
            @if (isBhs()) {
              {{ 'onboarding.bhs' | t }}
            } @else if (schoolType()) {
              {{ 'onboarding.ahs' | t }}
            }
          </p>
          <mmp-form-field
            [label]="'profile.maturaDate' | t"
            [optional]="true"
            [hint]="'onboarding.maturaHint' | t"
          >
            <input mmpInput type="date" formControlName="maturaDate" />
          </mmp-form-field>
          <mmp-form-field [label]="'profile.targetGrade' | t" [optional]="true">
            <select mmpInput formControlName="targetGrade">
              <option [ngValue]="null">{{ 'profile.noTarget' | t }}</option>
              <option [ngValue]="1">1 – {{ 'grade.1' | t }}</option>
              <option [ngValue]="2">2 – {{ 'grade.2' | t }}</option>
              <option [ngValue]="3">3 – {{ 'grade.3' | t }}</option>
              <option [ngValue]="4">4 – {{ 'profile.grade4pass' | t }}</option>
            </select>
          </mmp-form-field>
          <button mmpButton type="submit" [loading]="busy()">{{ 'onboarding.save' | t }}</button>
        </form>
      } @else {
        <mmp-card class="mt-6" [heading]="'onboarding.savedHeading' | t">
          <p>{{ 'onboarding.saved' | t }}</p>
          <button
            mmpButton
            variant="secondary"
            class="mt-3"
            type="button"
            (click)="editing.set(true)"
          >
            {{ 'onboarding.edit' | t }}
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
    if (this.form.invalid) return this.error.set('onboarding.err');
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
      this.toast.show('toast.profileSaved', 'success');
      await this.router.navigateByUrl('/');
    } catch (e) {
      this.error.set(problemMessage(e));
    } finally {
      this.busy.set(false);
    }
  }
}
