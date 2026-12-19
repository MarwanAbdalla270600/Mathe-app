import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { DatePipe } from '@angular/common';
import { Router, RouterLink } from '@angular/router';
import { ACCOUNT_DELETION_PHRASE, ROLE_LABELS, SCHOOL_TYPE_LABELS, classLabel } from '@mmp/domain';
import { Badge, Button, Card, Dialog, FormField, Input, ToastService } from '@mmp/ui';
import { MeApi } from '../../core/api/me-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';
import { type ThemePreference, ThemeService } from '../../core/theme/theme.service';

@Component({
  selector: 'mmp-profile-page',
  imports: [DatePipe, RouterLink, Badge, Button, Card, Dialog, FormField, Input],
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

        <mmp-card heading="Meine Daten" class="lg:col-span-2">
          <p class="max-w-prose text-sm text-fg-muted">
            Du kannst jederzeit alle Daten herunterladen, die wir zu deinem Konto speichern (Art. 15
            und 20 DSGVO), oder dein Konto mit allen Lerndaten endgültig löschen (Art. 17 DSGVO).
            Mehr dazu in der
            <a routerLink="/datenschutz" class="underline">Datenschutzerklärung</a>.
          </p>
          <div class="mt-4 flex flex-wrap gap-3">
            <button mmpButton variant="secondary" [loading]="busy()" (click)="downloadData()">
              Meine Daten herunterladen
            </button>
            <button mmpButton variant="danger" (click)="deleteOpen.set(true)">Konto löschen</button>
          </div>
        </mmp-card>
      </div>

      <mmp-dialog heading="Konto endgültig löschen?" [(open)]="deleteOpen">
        <p>
          Dein Konto, dein Lernfortschritt, alle Übungen, Simulationen und Klassenmitgliedschaften
          werden sofort und unwiderruflich gelöscht.
          @if (me.role === 'teacher') {
            Deine Klassen und Aufträge werden ebenfalls gelöscht.
          }
        </p>
        <form
          id="delete-form"
          class="mt-4 space-y-3"
          (submit)="$event.preventDefault(); deleteAccount()"
        >
          <mmp-form-field [label]="'Zur Bestätigung „' + phrase + '“ eingeben'">
            <input
              mmpInput
              autocomplete="off"
              [value]="confirmText()"
              (input)="confirmText.set($any($event.target).value)"
            />
          </mmp-form-field>
          <mmp-form-field
            label="Passwort"
            hint="Nur nötig, wenn du dich mit E-Mail und Passwort anmeldest."
            [optional]="true"
            [error]="deleteError()"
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
          <button mmpButton variant="ghost" (click)="deleteOpen.set(false)">Abbrechen</button>
          <button
            mmpButton
            variant="danger"
            type="submit"
            form="delete-form"
            [loading]="busy()"
            [disabled]="confirmText().trim() !== phrase"
          >
            Endgültig löschen
          </button>
        </div>
      </mmp-dialog>
    }
  `,
})
export class ProfilePage {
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
      this.toast.show('Dein Konto wurde gelöscht.', 'success');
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
