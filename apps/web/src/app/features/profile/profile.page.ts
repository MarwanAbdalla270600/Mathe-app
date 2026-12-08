import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { DatePipe } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ROLE_LABELS, SCHOOL_TYPE_LABELS, classLabel } from '@mmp/domain';
import { Badge, Button, Card, FormField, Input, ToastService } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';
import { type ThemePreference, ThemeService } from '../../core/theme/theme.service';

@Component({
  selector: 'mmp-profile-page',
  imports: [DatePipe, RouterLink, Badge, Button, Card, FormField, Input],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (auth.me(); as me) {
      <h1 class="text-2xl font-bold tracking-tight">Profil und Einstellungen</h1>
      <div class="mt-6 grid gap-6 lg:grid-cols-2">
        <mmp-card heading="Konto">
          <dl class="grid grid-cols-[auto_1fr] gap-x-4 gap-y-2 text-sm">
            <dt class="text-fg-muted">Name</dt>
            <dd>{{ me.name }}</dd>
            <dt class="text-fg-muted">E-Mail</dt>
            <dd>{{ me.email }}</dd>
            <dt class="text-fg-muted">Rolle</dt>
            <dd>
              <mmp-badge tone="primary">{{ roleLabel() }}</mmp-badge>
            </dd>
            <dt class="text-fg-muted">Schule</dt>
            <dd>{{ schoolLabel() }}</dd>
            <dt class="text-fg-muted">Maturatermin</dt>
            <dd>{{ me.profile.maturaDate ? (me.profile.maturaDate | date: 'longDate') : '–' }}</dd>
          </dl>
          <a routerLink="/profil/einrichten" mmpButton variant="secondary" size="sm" class="mt-4"
            >Profil bearbeiten</a
          >
        </mmp-card>

        <mmp-card heading="Darstellung und Erinnerungen">
          <fieldset>
            <legend class="mb-2 text-sm font-medium">Farbschema</legend>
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
                  {{ t.label }}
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
            Lern-Erinnerungen per E-Mail (höchstens eine pro Tag, nur abends, wenn deine Serie sonst
            reißen würde)
          </label>
          @if (me.role === 'student') {
            <mmp-form-field
              class="mt-4 max-w-48"
              label="Tagesziel"
              hint="Teilaufgaben pro Tag (1–100)"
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
      </div>
    }
  `,
})
export class ProfilePage {
  protected readonly auth = inject(AuthService);
  protected readonly theme = inject(ThemeService);
  private readonly api = inject(MeApi);
  private readonly toast = inject(ToastService);
  protected readonly busy = signal(false);
  protected readonly themes: { value: ThemePreference; label: string }[] = [
    { value: 'system', label: 'System' },
    { value: 'light', label: 'Hell' },
    { value: 'dark', label: 'Dunkel' },
  ];
  protected readonly roleLabel = computed(() =>
    this.auth.me() ? ROLE_LABELS[this.auth.me()!.role] : '',
  );
  protected readonly schoolLabel = computed(() => {
    const p = this.auth.me()?.profile;
    return p?.schoolType && p.schoolGrade
      ? `${SCHOOL_TYPE_LABELS[p.schoolType]}, ${classLabel(p.schoolType, p.schoolGrade)}`
      : '–';
  });

  protected async setTheme(value: ThemePreference): Promise<void> {
    this.theme.set(value);
    await this.save({ settings: { theme: value } });
  }

  protected async toggleReminders(on: boolean): Promise<void> {
    await this.save({ settings: { emailReminders: on } });
    this.toast.show(on ? 'Erinnerungen aktiviert.' : 'Erinnerungen deaktiviert.', 'success');
  }

  protected async setDailyGoal(value: number): Promise<void> {
    if (!Number.isInteger(value) || value < 1 || value > 100) {
      this.toast.show('Bitte eine ganze Zahl zwischen 1 und 100 eingeben.', 'error');
      return;
    }
    const goals = { ...this.auth.me()!.profile.goals, dailyGoal: value };
    await this.save({ goals });
    this.toast.show(`Tagesziel: ${value} Teilaufgaben.`, 'success');
  }

  private async save(patch: Parameters<MeApi['updateProfile']>[0]): Promise<void> {
    try {
      this.auth.setMe(await this.api.updateProfile(patch));
    } catch (e) {
      this.toast.show(problemMessage(e), 'error');
    }
  }
}
