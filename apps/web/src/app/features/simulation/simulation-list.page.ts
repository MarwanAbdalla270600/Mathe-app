import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  resource,
  signal,
} from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import type { BlueprintDto } from '@mmp/contracts';
import { AUSTRIAN_GRADE_LABELS, type AustrianGrade } from '@mmp/domain';
import { Badge, Button, Card, Dialog, EmptyState, Skeleton } from '@mmp/ui';
import { AssessmentApi } from '../../core/api/assessment-api';
import { problemMessage } from '../../core/api/problem';
import { CustomExam, type CustomExamRequest } from './custom-exam';

/** Übersicht: verfügbare Simulationen und eigener Verlauf. */
@Component({
  selector: 'mmp-simulation-list-page',
  imports: [Badge, Button, Card, CustomExam, Dialog, EmptyState, Skeleton, RouterLink],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <h1 class="text-2xl font-bold tracking-tight">Prüfungssimulation</h1>
    <p class="mt-2 max-w-prose text-fg-muted">
      Teste dich unter Prüfungsbedingungen: feste Zeit, keine Hinweise, Bewertung erst nach der
      Abgabe. Deine Antworten werden laufend gespeichert – du kannst auf einem anderen Gerät
      weitermachen.
    </p>

    @if (error()) {
      <p class="mt-4 text-danger" role="alert">{{ error() }}</p>
    }

    <div class="mt-6 grid gap-4 md:grid-cols-3">
      @for (b of fixed(); track b.id) {
        <mmp-card [heading]="b.title" [level]="2">
          <p class="text-sm text-fg-muted">{{ b.description }}</p>
          <ul class="mt-2 text-sm">
            @for (p of b.parts; track p.id) {
              <li>{{ p.label }}: {{ p.count }} Aufgaben</li>
            }
          </ul>
          <button
            mmpButton
            class="mt-4"
            (click)="confirm.set({ blueprint: b, minutes: b.durationMinutes })"
          >
            Starten
          </button>
        </mmp-card>
      } @empty {
        @if (blueprints.isLoading()) {
          <mmp-skeleton height="10rem" /><mmp-skeleton height="10rem" /><mmp-skeleton
            height="10rem"
          />
        }
      }
    </div>

    @for (b of custom(); track b.id) {
      <div class="mt-6">
        <mmp-custom-exam [blueprint]="b" (start)="confirm.set($event)" />
      </div>
    }

    <h2 class="mt-10 text-xl font-semibold">Bisherige Simulationen</h2>
    @if (history.value(); as list) {
      @if (list.length) {
        <table class="mt-3 w-full text-left text-sm">
          <caption class="sr-only">
            Bisherige Simulationen
          </caption>
          <thead class="border-b border-border text-fg-muted">
            <tr>
              <th class="py-2">Datum</th>
              <th>Simulation</th>
              <th>Ergebnis</th>
              <th><span class="sr-only">Aktion</span></th>
            </tr>
          </thead>
          <tbody>
            @for (s of list; track s.id) {
              <tr class="border-b border-border">
                <td class="py-2">{{ date(s.startedAt) }}</td>
                <td>{{ s.title }}</td>
                <td>
                  @if (s.grade) {
                    <mmp-badge [tone]="s.grade === 5 ? 'danger' : 'success'"
                      >{{ s.grade }} – {{ label(s.grade) }}</mmp-badge
                    >
                    <span class="ml-2 text-fg-muted">{{ pct(s.share) }}</span>
                  } @else {
                    <mmp-badge tone="warning">läuft</mmp-badge>
                  }
                </td>
                <td class="text-right">
                  <a
                    class="font-medium text-primary underline"
                    [routerLink]="['/simulation', s.id]"
                  >
                    {{ s.status === 'in_progress' ? 'Fortsetzen' : 'Ansehen' }}
                  </a>
                </td>
              </tr>
            }
          </tbody>
        </table>
      } @else {
        <mmp-empty-state class="mt-3" heading="Noch keine Simulation"
          >Starte deine erste Simulation oben.</mmp-empty-state
        >
      }
    }

    <mmp-dialog
      [heading]="'„' + (confirm()?.blueprint?.title ?? '') + '“ starten?'"
      [open]="!!confirm()"
      (closed)="confirm.set(null)"
    >
      <p>
        Die Zeit ({{ confirm()?.minutes }} Minuten) läuft ab dem Start und lässt sich nicht anhalten
        – genau wie bei der Matura. Erlaubt sind deine Formelsammlung und die üblichen Hilfsmittel.
      </p>
      <div class="mt-4 flex justify-end gap-2">
        <button mmpButton variant="ghost" (click)="confirm.set(null)">Abbrechen</button>
        <button mmpButton [loading]="busy()" (click)="start()">Jetzt starten</button>
      </div>
    </mmp-dialog>
  `,
})
export class SimulationListPage {
  private readonly api = inject(AssessmentApi);
  private readonly router = inject(Router);
  protected readonly blueprints = resource({ loader: () => this.api.blueprints() });
  protected readonly history = resource({ loader: () => this.api.list() });
  protected readonly fixed = computed(() =>
    (this.blueprints.value() ?? []).filter((b) => !b.custom),
  );
  protected readonly custom = computed(() =>
    (this.blueprints.value() ?? []).filter((b) => b.custom),
  );
  protected readonly confirm = signal<
    { blueprint: BlueprintDto; minutes: number } | CustomExamRequest | null
  >(null);
  protected readonly busy = signal(false);
  protected readonly error = signal<string | null>(null);

  protected async start(): Promise<void> {
    const c = this.confirm();
    if (!c) return;
    this.busy.set(true);
    try {
      const sim = await this.api.start(
        c.blueprint.id,
        'topics' in c ? { topics: c.topics, counts: c.counts } : undefined,
      );
      this.confirm.set(null);
      await this.router.navigate(['/simulation', sim.id]);
    } catch (e) {
      this.confirm.set(null);
      this.error.set(problemMessage(e, 'Die Simulation konnte nicht gestartet werden.'));
    } finally {
      this.busy.set(false);
    }
  }

  protected label(g: number): string {
    return AUSTRIAN_GRADE_LABELS[g as AustrianGrade];
  }
  protected pct(x: number | null): string {
    return x === null ? '' : `${Math.round(x * 100)} %`;
  }
  protected date(iso: string): string {
    return new Date(iso).toLocaleString('de-AT', { dateStyle: 'medium', timeStyle: 'short' });
  }
}
