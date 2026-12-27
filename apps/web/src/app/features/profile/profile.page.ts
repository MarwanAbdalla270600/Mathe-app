import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { DatePipe } from '@angular/common';
import { Router, RouterLink } from '@angular/router';
import { ACCOUNT_DELETION_PHRASE } from '@mmp/domain';
import {
  Badge,
  Button,
  Card,
  Dialog,
  FormField,
  Input,
  ToastService,
  I18n,
  TranslatePipe,
} from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';
import { type ThemePreference, ThemeService } from '../../core/theme/theme.service';

@Component({
  selector: 'mmp-profile-page',
  imports: [TranslatePipe, DatePipe, RouterLink, Badge, Button, Card, Dialog, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (auth.me(); as me) {
      <h1 class="text-2xl font-bold tracking-tight">{{ 'profile.heading' | t }}</h1>
      <div class="mt-6 grid gap-6 lg:grid-cols-2">
        <mmp-card [heading]="'profile.account' | t">
          <dl class="grid grid-cols-[auto_minmax(0,1fr)] gap-x-4 gap-y-2 text-sm">
            <dt class="text-fg-muted">{{ 'profile.name' | t }}</dt>
            <dd>{{ me.name }}</dd>
            <dt class="text-fg-muted">{{ 'profile.email' | t }}</dt>
            <dd class="break-all">{{ me.email }}</dd>
            <dt class="text-fg-muted">{{ 'profile.role' | t }}</dt>
            <dd>
              <mmp-badge tone="primary">{{ roleLabel() | t }}</mmp-badge>
            </dd>
            <dt class="text-fg-muted">{{ 'profile.school' | t }}</dt>
            <dd>{{ schoolLabel() | t }}</dd>
            <dt class="text-fg-muted">{{ 'profile.maturaDateShort' | t }}</dt>
            <dd>
              {{
                me.profile.maturaDate
                  ? (me.profile.maturaDate | date: 'longDate' : undefined : i18n.locale())
                  : '–'
              }}
            </dd>
          </dl>
          <a routerLink="/profil/einrichten" mmpButton variant="secondary" size="sm" class="mt-4">{{
            'onboarding.edit' | t
          }}</a>
        </mmp-card>

        <mmp-card [heading]="'profile.display' | t">
          <fieldset>
            <legend class="mb-2 text-sm font-medium">{{ 'shell.theme' | t }}</legend>
            <div class="flex gap-4">
              @for (t of themes; track t.value) {
                <label class="flex items-center gap-2 text-sm">
                  <input
                    type="radio"
                    name="theme"
                    [checked]="theme.preference() === t.value"
                    (change)="setTheme(t.value)"
                    class="size-5 accent-[var(--color-primary)]"
                  />
                  {{ t.label | t }}
                </label>
              }
            </div>
          </fieldset>
          <label class="mt-4 flex items-center gap-2 text-sm">
            <input
              type="checkbox"
              class="size-5 accent-[var(--color-primary)]"
              [checked]="me.profile.settings.emailReminders ?? false"
              (change)="toggleReminders($any($event.target).checked)"
            />
            {{ 'profile.reminders' | t }}
          </label>
          @if (me.role === 'student') {
            <mmp-form-field
              class="mt-4 max-w-48"
              [label]="'profile.dailyGoal' | t"
              [hint]="'profile.dailyGoalHint' | t"
            >
              <input
                mmpInput
                type="number"
                min="1"
                max="100"
                [value]="me.profile.goals.dailyGoal ?? 5"
                (change)="setDailyGoal($any($event.target).valueAsNumber)"
              />
            </mmp-form-field>
          }
        </mmp-card>

        <mmp-card [heading]="'profile.data' | t" class="lg:col-span-2">
          <p class="max-w-prose text-sm text-fg-muted">
            {{ 'profile.dataText' | t }}
            <a routerLink="/datenschutz" class="underline">{{ 'auth.register.privacy' | t }}</a>.
          </p>
          <div class="mt-4 flex flex-wrap gap-3">
            <button mmpButton variant="secondary" [loading]="busy()" (click)="downloadData()">
              {{ 'profile.download' | t }}
            </button>
            <button mmpButton variant="danger" (click)="deleteOpen.set(true)">
              {{ 'profile.delete' | t }}
            </button>
          </div>
        </mmp-card>
      </div>

      <mmp-dialog [heading]="'profile.deleteHeading' | t" [(open)]="deleteOpen">
        <p>
          {{ 'profile.deleteText' | t }}
        </p>
        <form
          id="delete-form"
          class="mt-4 space-y-3"
          (submit)="$event.preventDefault(); deleteAccount()"
        >
          <mmp-form-field [label]="'profile.deleteConfirm' | t: { phrase: phrase }">
            <input
              mmpInput
              autocomplete="off"
              [value]="confirmText()"
              (input)="confirmText.set($any($event.target).value)"
            />
          </mmp-form-field>
          <mmp-form-field
            [label]="'auth.password' | t"
            [hint]="'profile.deletePasswordHint' | t"
            [optional]="true"
            [error]="deleteError() ? (deleteError()! | t) : null"
          >
            <input
              mmpInput
              type="password"
              autocomplete="current-password"
              [value]="password()"
              (input)="password.set($any($event.target).value)"
            />
          </mmp-form-field>
        </form>
        <div dialogActions class="flex gap-2">
          <button mmpButton variant="ghost" (click)="deleteOpen.set(false)">
            {{ 'common.cancel' | t }}
          </button>
          <button
            mmpButton
            variant="danger"
            type="submit"
            form="delete-form"
            [loading]="busy()"
            [disabled]="confirmText().trim() !== phrase"
          >
            {{ 'profile.deleteFinal' | t }}
          </button>
        </div>
      </mmp-dialog>
    }
  `,
})
export class ProfilePage {
  protected readonly i18n = inject(I18n);
  protected readonly auth = inject(AuthService);
  protected readonly theme = inject(ThemeService);
  private readonly api = inject(MeApi);
  private readonly toast = inject(ToastService);
  protected readonly busy = signal(false);
  private readonly router = inject(Router);
  protected readonly phrase = ACCOUNT_DELETION_PHRASE;
  protected readonly deleteOpen = signal(false);
  protected readonly confirmText = signal('');
  protected readonly password = signal('');
  protected readonly deleteError = signal<string | null>(null);
  protected readonly themes: { value: ThemePreference; label: string }[] = [
    { value: 'system', label: 'shell.themeSystem' },
    { value: 'light', label: 'shell.themeLight' },
    { value: 'dark', label: 'shell.themeDark' },
  ];
  protected readonly roleLabel = computed(() =>
    this.auth.me() ? `role.${this.auth.me()!.role}` : '',
  );
  protected readonly schoolLabel = computed(() => {
    const p = this.auth.me()?.profile;
    return p?.schoolType ? `schoolType.${p.schoolType}` : '–';
  });

  protected async setTheme(value: ThemePreference): Promise<void> {
    this.theme.set(value);
    await this.save({ settings: { theme: value } });
  }

  protected async toggleReminders(on: boolean): Promise<void> {
    await this.save({ settings: { emailReminders: on } });
    this.toast.show(on ? 'toast.remindersOn' : 'toast.remindersOff', 'success');
  }

  protected async setDailyGoal(value: number): Promise<void> {
    if (!Number.isInteger(value) || value < 1 || value > 100) {
      this.toast.show('toast.dailyGoalInvalid', 'error');
      return;
    }
    const goals = { ...this.auth.me()!.profile.goals, dailyGoal: value };
    await this.save({ goals });
    this.toast.show(this.i18n.t('toast.dailyGoal', { value }), 'success');
  }

  protected async downloadData(): Promise<void> {
    this.busy.set(true);
    try {
      const blob = await this.api.exportData();
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `mathematurapilot-daten-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
      URL.revokeObjectURL(url);
    } catch (e) {
      this.toast.show(problemMessage(e), 'error');
    } finally {
      this.busy.set(false);
    }
  }

  protected async deleteAccount(): Promise<void> {
    if (this.confirmText().trim() !== this.phrase) return;
    this.busy.set(true);
    this.deleteError.set(null);
    try {
      await this.api.deleteAccount({
        confirmation: this.phrase,
        password: this.password() || undefined,
      });
      this.deleteOpen.set(false);
      await this.auth.signOut().catch(() => undefined);
      this.toast.show('toast.accountDeleted', 'success');
      await this.router.navigateByUrl('/');
    } catch (e) {
      this.deleteError.set(problemMessage(e));
    } finally {
      this.busy.set(false);
    }
  }

  private async save(patch: Parameters<MeApi['updateProfile']>[0]): Promise<void> {
    try {
      this.auth.setMe(await this.api.updateProfile(patch));
    } catch (e) {
      this.toast.show(problemMessage(e), 'error');
    }
  }
}
