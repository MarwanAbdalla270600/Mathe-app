import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  input,
  resource,
  signal,
} from '@angular/core';
import { DatePipe, PercentPipe } from '@angular/common';
import { Router, RouterLink } from '@angular/router';
import type { CompetenceDto } from '@mmp/contracts';
import { maturaExamFor } from '@mmp/domain';
import { Badge, Button, Card, FormField, Input, Skeleton, ToastService } from '@mmp/ui';
import { ClassroomApi } from '../../core/api/classroom-api';
import { type ExamCode, CurriculumApi } from '../../core/api/curriculum-api';
import { problemMessage } from '../../core/api/problem';
import { AuthService } from '../../core/auth/auth.service';

/** Klassenansicht der Lehrkraft: Mitglieder, Aufträge und anonymisierte Kompetenz-Durchschnitte. */
@Component({
  selector: 'mmp-class-detail-page',
  imports: [DatePipe, PercentPipe, RouterLink, Badge, Button, Card, FormField, Input, Skeleton],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <a routerLink="/klassen" class="text-sm underline">← Alle Klassen</a>
    @if (detail.value(); as c) {
      <div class="mt-2 flex flex-wrap items-center justify-between gap-3">
        <h1 class="text-2xl font-bold tracking-tight">
          {{ c.name }} <span class="text-fg-muted">{{ c.schoolYear }}</span>
        </h1>
        <div class="flex items-center gap-2">
          <span class="text-sm">Beitrittscode</span>
          <span
            class="rounded-md bg-surface-muted px-3 py-1 font-mono text-lg"
            aria-live="polite"
            >{{ c.joinCode }}</span
          >
          <button mmpButton variant="secondary" size="sm" (click)="newCode()">Neuer Code</button>
        </div>
      </div>

      <div class="mt-6 grid gap-6 lg:grid-cols-2">
        <mmp-card heading="Mitglieder ({{ c.members.length }})">
          @if (c.members.length) {
            <table class="w-full text-left text-sm">
              <caption class="sr-only">
                Mitglieder der Klasse mit Aktivität
              </caption>
              <thead class="text-fg-muted">
                <tr>
                  <th scope="col" class="py-1">Name</th>
                  <th scope="col">Zuletzt aktiv</th>
                  <th scope="col">Antworten (7 Tage)</th>
                  <th scope="col">Aufträge</th>
                  <th scope="col"><span class="sr-only">Aktionen</span></th>
                </tr>
              </thead>
              <tbody>
                @for (m of c.members; track m.id) {
                  <tr class="border-t border-border">
                    <td class="py-2">{{ m.name }}</td>
                    <td>{{ m.lastActiveDay ? (m.lastActiveDay | date: 'shortDate') : '–' }}</td>
                    <td>{{ m.answers7d }}</td>
                    <td>{{ m.assignmentsDone }}</td>
                    <td>
                      <button mmpButton variant="ghost" size="sm" (click)="remove(m.id, m.name)">
                        Entfernen<span class="sr-only"> {{ m.name }}</span>
                      </button>
                    </td>
                  </tr>
                }
              </tbody>
            </table>
          } @else {
            <p class="text-fg-muted">Noch niemand beigetreten. Gib den Beitrittscode weiter.</p>
          }
        </mmp-card>

        <mmp-card heading="Neuer Auftrag">
          <form class="space-y-3" (submit)="$event.preventDefault(); assign()">
            <mmp-form-field label="Titel">
              <input
                mmpInput
                required
                maxlength="120"
                [value]="title()"
                (input)="title.set($any($event.target).value)"
              />
            </mmp-form-field>
            <mmp-form-field
              label="Grundkompetenzen"
              hint="Mehrfachauswahl mit Strg/⌘ (höchstens 10)"
            >
              <select mmpInput multiple size="6" (change)="pickCompetences($any($event.target))">
                @for (k of competences.value() ?? []; track k.code) {
                  <option [value]="k.code">{{ k.code }} – {{ k.description }}</option>
                }
              </select>
            </mmp-form-field>
            <div class="grid grid-cols-2 gap-3">
              <mmp-form-field label="Anzahl Aufgaben">
                <input
                  mmpInput
                  type="number"
                  min="1"
                  max="20"
                  [value]="taskCount()"
                  (change)="taskCount.set($any($event.target).valueAsNumber)"
                />
              </mmp-form-field>
              <mmp-form-field label="Fällig am" [optional]="true">
                <input
                  mmpInput
                  type="date"
                  [value]="dueDate()"
                  (change)="dueDate.set($any($event.target).value)"
                />
              </mmp-form-field>
            </div>
            <button mmpButton type="submit" [loading]="busy()" [disabled]="!selected().length">
              Auftrag erteilen
            </button>
          </form>
        </mmp-card>
      </div>

      <mmp-card class="mt-6" heading="Aufträge">
        <ul class="space-y-2">
          @for (a of c.assignments; track a.id) {
            <li
              class="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-border p-3"
            >
              <div>
                <p class="font-medium">{{ a.title }}</p>
                <p class="text-sm text-fg-muted">
                  {{ a.competences.join(', ') }} · {{ a.taskCount }} Aufgaben
                  @if (a.dueAt) {
                    · fällig {{ a.dueAt | date: 'shortDate' }}
                  }
                </p>
              </div>
              <div class="flex items-center gap-2">
                <mmp-badge tone="primary"
                  >{{ a.doneCount }} von {{ c.members.length }} erledigt</mmp-badge
                >
                <button mmpButton variant="ghost" size="sm" (click)="unassign(a.id, a.title)">
                  Löschen<span class="sr-only"> {{ a.title }}</span>
                </button>
              </div>
            </li>
          } @empty {
            <li class="text-fg-muted">Noch keine Aufträge.</li>
          }
        </ul>
      </mmp-card>

      <mmp-card class="mt-6" heading="Kompetenzen der Klasse (anonymisiert)">
        <p class="mb-3 text-sm text-fg-muted">
          Durchschnittliche geschätzte Beherrschung. Werte werden nur angezeigt, wenn mindestens
          {{ c.minGroupSize }} Personen zu einer Kompetenz beigetragen haben.
        </p>
        <table class="w-full text-left text-sm">
          <caption class="sr-only">
            Klassendurchschnitt pro Grundkompetenz
          </caption>
          <thead class="text-fg-muted">
            <tr>
              <th scope="col" class="py-1">Kompetenz</th>
              <th scope="col">Durchschnitt</th>
              <th scope="col">Beitragende</th>
            </tr>
          </thead>
          <tbody>
            @for (k of shownAverages(); track k.code) {
              <tr class="border-t border-border">
                <td class="py-2">
                  <span class="font-mono">{{ k.code }}</span> {{ k.description }}
                </td>
                <td>{{ k.average === null ? 'zu wenige Daten' : (k.average | percent) }}</td>
                <td>{{ k.contributors }}</td>
              </tr>
            }
          </tbody>
        </table>
      </mmp-card>

      <button mmpButton variant="secondary" class="mt-6" (click)="archive()">
        Klasse archivieren
      </button>
    } @else if (detail.error()) {
      <p class="mt-4 text-danger" role="alert">Klasse nicht gefunden.</p>
    } @else {
      <mmp-skeleton class="mt-4" height="20rem" />
    }
  `,
})
export class ClassDetailPage {
  readonly id = input.required<string>();
  private readonly api = inject(ClassroomApi);
  private readonly curriculum = inject(CurriculumApi);
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);
  private readonly toast = inject(ToastService);

  protected readonly busy = signal(false);
  protected readonly title = signal('');
  protected readonly selected = signal<string[]>([]);
  protected readonly taskCount = signal(5);
  protected readonly dueDate = signal('');

  protected readonly detail = resource({
    params: () => this.id(),
    loader: ({ params }) => this.api.detail(params),
  });
  protected readonly competences = resource({
    loader: async (): Promise<CompetenceDto[]> => {
      const p = this.auth.me()?.profile;
      const exam = (p?.schoolType ? maturaExamFor(p.schoolType) : 'AHS_MATHEMATIK') as ExamCode;
      const cat = await this.curriculum.catalog(exam);
      return cat.areas.flatMap((a) => a.chapters.flatMap((ch) => ch.competences));
    },
  });
  /** Zuerst Kompetenzen mit Werten, dann der Rest */
  protected readonly shownAverages = computed(() =>
    [...(this.detail.value()?.competenceAverages ?? [])]
      .filter((k) => k.contributors > 0)
      .sort((a, b) => b.contributors - a.contributors),
  );

  protected pickCompetences(select: HTMLSelectElement): void {
    this.selected.set([...select.selectedOptions].map((o) => o.value).slice(0, 10));
  }

  protected assign(): Promise<void> {
    return this.run(async () => {
      const due = this.dueDate();
      await this.api.assign(this.id(), {
        title: this.title(),
        competences: this.selected(),
        taskCount: this.taskCount(),
        dueAt: due ? new Date(`${due}T23:59:00`).toISOString() : null,
      });
      this.title.set('');
      this.detail.reload();
      this.toast.show('Auftrag erteilt.', 'success');
    });
  }

  protected newCode(): Promise<void> {
    return this.run(async () => {
      await this.api.newCode(this.id());
      this.detail.reload();
      this.toast.show('Neuer Beitrittscode erzeugt. Der alte gilt nicht mehr.', 'success');
    });
  }

  protected remove(studentId: string, name: string): Promise<void> {
    if (!confirm(`${name} aus der Klasse entfernen?`)) return Promise.resolve();
    return this.run(async () => {
      await this.api.removeMember(this.id(), studentId);
      this.detail.reload();
    });
  }

  protected unassign(id: string, title: string): Promise<void> {
    if (!confirm(`Auftrag „${title}“ löschen?`)) return Promise.resolve();
    return this.run(async () => {
      await this.api.unassign(id);
      this.detail.reload();
    });
  }

  protected archive(): Promise<void> {
    if (!confirm('Klasse archivieren? Schüler:innen sehen sie danach nicht mehr.'))
      return Promise.resolve();
    return this.run(async () => {
      await this.api.archive(this.id());
      await this.router.navigateByUrl('/klassen');
    });
  }

  private async run(fn: () => Promise<void>): Promise<void> {
    this.busy.set(true);
    try {
      await fn();
    } catch (e) {
      this.toast.show(problemMessage(e), 'error');
    } finally {
      this.busy.set(false);
    }
  }
}
