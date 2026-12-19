import { HttpErrorResponse } from '@angular/common/http';
import { ChangeDetectionStrategy, Component, computed, inject, input, signal } from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import type { StartSession } from '@mmp/contracts';
import {
  AHS_CONTENT_AREAS,
  AHS_CONTENT_AREA_LABELS,
  BHS_A_AREAS,
  BHS_A_AREA_LABELS,
  SEK1_AREAS,
  SEK1_AREA_LABELS,
  maturaExamFor,
} from '@mmp/domain';
import { AreaBadge, Button, Card } from '@mmp/ui';
import { PracticeApi } from '../../core/api/practice-api';
import { AuthService } from '../../core/auth/auth.service';
import { areaOf } from './area';

interface AreaChoice {
  readonly code: string;
  readonly name: string;
}

const AHS_AREAS: readonly AreaChoice[] = AHS_CONTENT_AREAS.map((code) => ({
  code,
  name: AHS_CONTENT_AREA_LABELS[code],
}));
const BHS_A: readonly AreaChoice[] = BHS_A_AREAS.map((code) => ({
  code,
  name: `Teil A – ${BHS_A_AREA_LABELS[code]}`,
}));
const SEK1: readonly AreaChoice[] = SEK1_AREAS.map((code) => ({
  code,
  name: SEK1_AREA_LABELS[code],
}));

/** Einstieg ins Üben: gezielt (Kompetenz), nach Inhaltsbereich, gemischt oder im Typ-2-Format. */
@Component({
  selector: 'mmp-practice-start-page',
  imports: [AreaBadge, Button, Card, RouterLink],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">Üben</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      Du bekommst Aufgaben im Matura-Format mit sofortiger Rückmeldung, gestuften Hinweisen und
      Lösungsweg. Aufgaben, die du länger nicht gesehen hast, kommen zuerst.
    </p>

    <fieldset class="mt-6">
      <legend class="font-medium">Anzahl der Aufgaben</legend>
      <div class="mt-2 flex gap-2">
        @for (n of counts; track n) {
          <button
            type="button"
            class="rounded-full border px-3 py-1 text-sm"
            [class]="
              count() === n
                ? 'border-primary bg-primary-soft text-primary'
                : 'border-border text-fg-muted'
            "
            [attr.aria-pressed]="count() === n"
            (click)="count.set(n)"
          >
            {{ n }}
          </button>
        }
      </div>
    </fieldset>

    @if (error()) {
      <p class="mt-4 text-danger" role="alert">{{ error() }}</p>
    }

    @if (kompetenz()) {
      <mmp-card class="mt-6" [heading]="'Gezielt üben: ' + kompetenz()">
        <p class="text-fg-muted">Aufgaben, die genau diese Grundkompetenz prüfen.</p>
        <button
          mmpButton
          class="mt-3"
          [loading]="busy()"
          (click)="start({ mode: 'competence', competence: kompetenz() })"
        >
          Los geht's
        </button>
      </mmp-card>
    }

    <h2 class="mt-8 text-xl font-semibold">Nach Inhaltsbereich</h2>
    <div class="mt-3 grid gap-3 sm:grid-cols-2">
      @for (a of areas(); track a.code) {
        <button
          type="button"
          class="flex items-center gap-3 rounded-xl border border-border bg-surface p-4 text-left shadow-[var(--shadow-card)] hover:border-primary"
          [disabled]="busy()"
          (click)="start({ mode: 'area', area: a.code })"
        >
          <mmp-area-badge [code]="areaOf(a.code)" [text]="a.code" />
          <span class="font-medium">{{ a.name }}</span>
        </button>
      }
    </div>

    <h2 class="mt-8 text-xl font-semibold">Grundlagen auffrischen (Unterstufe)</h2>
    <p class="mt-1 text-sm text-fg-muted">
      Kurze Aufgaben aus der 5. bis 8. Schulstufe – ideal, wenn bei einem Thema Grundlagen fehlen.
    </p>
    <div class="mt-3 grid gap-3 sm:grid-cols-2">
      @for (a of sek1; track a.code) {
        <button
          type="button"
          class="flex items-center gap-3 rounded-xl border border-border bg-surface p-4 text-left shadow-[var(--shadow-card)] hover:border-primary"
          [disabled]="busy()"
          (click)="start({ mode: 'area', area: a.code })"
        >
          <mmp-area-badge code="SEK1" [text]="a.code" />
          <span class="font-medium">{{ a.name }}</span>
        </button>
      }
    </div>

    <h2 class="mt-8 text-xl font-semibold">Weitere Möglichkeiten</h2>
    <div class="mt-3 flex flex-wrap gap-3">
      <button mmpButton variant="secondary" [loading]="busy()" (click)="start({ mode: 'mixed' })">
        Gemischt üben
      </button>
      @if (isAhs()) {
        <button
          mmpButton
          variant="secondary"
          [loading]="busy()"
          (click)="start({ mode: 'mixed', format: 'AHS_TYP_2' })"
        >
          Typ-2-Aufgaben (Kontext)
        </button>
      }
      <a mmpButton variant="ghost" routerLink="/lernen">Kompetenz im Lehrplan wählen</a>
    </div>
  `,
})
export class PracticeStartPage {
  /** Query-Parameter `?kompetenz=AG 2.1` (Component Input Binding) */
  readonly kompetenz = input<string>();

  private readonly api = inject(PracticeApi);
  private readonly router = inject(Router);
  private readonly auth = inject(AuthService);

  protected readonly counts = [3, 5, 10] as const;
  protected readonly count = signal<number>(5);
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly areaOf = areaOf;

  private readonly exam = computed(() => {
    const p = this.auth.me()?.profile;
    return p?.schoolType ? maturaExamFor(p.schoolType) : 'AHS_MATHEMATIK';
  });
  protected readonly sek1 = SEK1;
  protected readonly areas = computed<readonly AreaChoice[]>(() => {
    if (this.exam() !== 'BHS_ANGEWANDTE_MATHEMATIK') return AHS_AREAS;
    const p = this.auth.me()?.profile;
    const cluster = p?.bhsCluster ?? p?.schoolType ?? 'HTL';
    return [...BHS_A, { code: `B-${cluster}`, name: `Teil B – Cluster ${cluster}` }];
  });
  protected readonly isAhs = computed(() => this.exam() === 'AHS_MATHEMATIK');

  protected async start(input: Partial<StartSession>): Promise<void> {
    this.busy.set(true);
    this.error.set(null);
    try {
      const session = await this.api.start({ ...input, count: this.count() });
      await this.router.navigate(['/ueben/sitzung', session.id]);
    } catch (e) {
      this.error.set(
        e instanceof HttpErrorResponse && e.status === 404
          ? (e.error?.title ?? 'Für diese Auswahl gibt es noch keine Aufgaben.')
          : 'Die Übung konnte nicht gestartet werden. Bitte versuche es erneut.',
      );
    } finally {
      this.busy.set(false);
    }
  }
}
