import { ChangeDetectionStrategy, Component, computed, input, output } from '@angular/core';
import { RouterLink } from '@angular/router';
import type { SimulationDto, SimulationItemResult } from '@mmp/contracts';
import { Badge, Button, Card, MarkdownMath, MathFormula, ProgressBar, ProgressRing } from '@mmp/ui';
import { ResponseInput } from '../../shared/task/response-input';
import type { SelfAssessment } from '../../core/api/assessment-api';

const STATUS: Record<
  SimulationItemResult['status'],
  { label: string; tone: 'success' | 'warning' | 'danger' | 'neutral' }
> = {
  correct: { label: 'richtig', tone: 'success' },
  partially_correct: { label: 'teilweise', tone: 'warning' },
  incorrect: { label: 'falsch', tone: 'danger' },
  unanswered: { label: 'nicht beantwortet', tone: 'neutral' },
  needs_self_assessment: { label: 'selbst einschätzen', tone: 'warning' },
};

/** Ergebnis einer Simulation: Note mit Begründung, Teile, Bereiche, Aufgaben-Review. */
@Component({
  selector: 'mmp-simulation-result',
  imports: [
    Badge,
    Button,
    Card,
    MarkdownMath,
    MathFormula,
    ProgressBar,
    ProgressRing,
    ResponseInput,
    RouterLink,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @let s = simulation();
    @let r = s.result!;
    <h1 class="text-2xl font-bold tracking-tight">Ergebnis: {{ s.blueprint.title }}</h1>
    @if (s.status === 'expired') {
      <p class="mt-1 text-sm text-fg-muted">
        Die Zeit ist abgelaufen – bewertet wurde dein letzter gespeicherter Stand.
      </p>
    }

    <div class="mt-6 grid gap-6 md:grid-cols-[auto_1fr]">
      <div class="flex flex-col items-center gap-2">
        <mmp-progress-ring [value]="100 * r.share" label="erreichte Punkte" />
        <p class="text-center">
          <span class="block text-sm text-fg-muted">Voraussichtliche Note</span>
          <span class="text-3xl font-bold">{{ r.grade }}</span>
          <span class="block font-medium">{{ r.gradeLabel }}</span>
        </p>
      </div>
      <mmp-card heading="So kommt die Note zustande">
        <ul class="list-disc space-y-1 pl-5 text-sm">
          @for (e of r.explanation; track $index) {
            <li>{{ e }}</li>
          }
        </ul>
        @if (!r.scheme.official) {
          <p class="mt-3 rounded-md border border-warning bg-warning-soft p-2 text-sm text-warning">
            Bewertet nach „{{ r.scheme.label }}“. Das sind
            <strong>keine offiziellen Punktegrenzen</strong> – die Note ist eine Orientierung, keine
            Prognose.
          </p>
        }
        @if (r.provisional) {
          <p class="mt-3 rounded-md border border-border bg-surface-muted p-2 text-sm">
            Die Note ist vorläufig: Schätze unten deine offenen Antworten selbst ein.
          </p>
        }
        @if (r.compensationExamPossible) {
          <p class="mt-3 rounded-md border border-border bg-surface-muted p-2 text-sm">
            Bei einem „Nicht genügend“ in der schriftlichen Klausur kannst du bei der echten Matura
            zur
            <strong>Kompensationsprüfung</strong> (mündlich) antreten. Übe gezielt die Bereiche mit
            den wenigsten Punkten.
          </p>
        }
        @if (r.previous; as p) {
          <p class="mt-3 text-sm">
            Letztes Mal: Note {{ p.grade }} mit {{ pct(p.share) }}
            @if (r.share > p.share) {
              – <strong class="text-success">Verbesserung um {{ pct(r.share - p.share) }}</strong>
            } @else if (r.share < p.share) {
              – {{ pct(p.share - r.share) }} weniger
            }
          </p>
        }
      </mmp-card>
    </div>

    <div class="mt-6 grid gap-4 md:grid-cols-2">
      <mmp-card heading="Nach Teilen">
        @for (p of r.parts; track p.id) {
          <mmp-progress-bar
            class="mb-3 block"
            [value]="p.max ? (100 * p.points) / p.max : 0"
            [label]="p.label + ': ' + fmt(p.points) + ' / ' + fmt(p.max)"
          />
        }
      </mmp-card>
      <mmp-card heading="Nach Inhaltsbereich">
        @for (a of r.byArea; track a.area) {
          <mmp-progress-bar
            class="mb-3 block"
            [value]="a.max ? (100 * a.points) / a.max : 0"
            [label]="a.area + ': ' + fmt(a.points) + ' / ' + fmt(a.max)"
          />
        }
      </mmp-card>
    </div>

    <h2 class="mt-8 text-xl font-semibold">Aufgaben im Detail</h2>
    <ol class="mt-3 space-y-3">
      @for (item of r.items; track item.key; let i = $index) {
        @let st = subtaskOf(item);
        <li class="rounded-xl border border-border bg-surface">
          <details>
            <summary class="flex cursor-pointer flex-wrap items-center gap-3 p-3">
              <span class="font-medium">{{ i + 1 }}. {{ titleOf(item) }}</span>
              <mmp-badge>{{ item.competences.join(', ') }}</mmp-badge>
              <mmp-badge class="ml-auto" [tone]="status(item).tone"
                >{{ status(item).label }} · {{ fmt(item.score) }}/{{
                  fmt(item.maxScore)
                }}</mmp-badge
              >
            </summary>
            <div class="space-y-3 border-t border-border p-4">
              @if (st) {
                <mmp-markdown [content]="st.prompt" />
                <mmp-response-input
                  [response]="st.response"
                  [figures]="st.figures"
                  [disabled]="true"
                  [feedback]="item.optionFeedback"
                  [value]="s.answers[item.key] ?? null"
                />
              }
              @if (item.mistake) {
                <p class="text-sm">
                  <strong>Typischer Fehler:</strong> {{ item.mistake.description }}
                </p>
              }
              @if (item.correctAnswer) {
                <p class="text-sm">Richtige Antwort: <mmp-math [tex]="item.correctAnswer" /></p>
              }
              @if (item.sampleAnswer) {
                <div class="rounded-md bg-surface-muted p-3 text-sm">
                  <p class="font-semibold">Musterantwort</p>
                  <mmp-markdown [content]="item.sampleAnswer" />
                  @if (s.answers[item.key]) {
                    <div
                      class="mt-2 flex flex-wrap gap-2"
                      role="group"
                      [attr.aria-label]="'Selbsteinschätzung Aufgabe ' + (i + 1)"
                    >
                      @for (o of selfOptions; track o.value) {
                        <button
                          mmpButton
                          size="sm"
                          [variant]="item.selfAssessment === o.value ? 'primary' : 'secondary'"
                          [attr.aria-pressed]="item.selfAssessment === o.value"
                          (click)="selfAssess.emit({ key: item.key, value: o.value })"
                        >
                          {{ o.label }}
                        </button>
                      }
                    </div>
                  }
                </div>
              }
              <div class="rounded-md border border-border p-3">
                <p class="mb-1 font-semibold">Lösungsweg</p>
                <mmp-markdown [content]="item.solution" />
              </div>
            </div>
          </details>
        </li>
      }
    </ol>

    <div class="mt-8 flex flex-wrap gap-3">
      <a mmpButton routerLink="/simulation">Neue Simulation</a>
      <a mmpButton variant="secondary" routerLink="/ueben">Schwächen üben</a>
    </div>
  `,
})
export class SimulationResult {
  readonly simulation = input.required<SimulationDto>();
  readonly selfAssess = output<{ key: string; value: SelfAssessment }>();

  protected readonly selfOptions: { value: SelfAssessment; label: string }[] = [
    { value: 'correct', label: 'Passt' },
    { value: 'partial', label: 'Teilweise' },
    { value: 'incorrect', label: 'Passt nicht' },
  ];

  private readonly tasks = computed(
    () => new Map(this.simulation().items.map((i) => [i.task.id, i.task])),
  );
  protected subtaskOf(item: SimulationItemResult) {
    return (
      this.tasks()
        .get(item.taskId)
        ?.subtasks.find((s) => s.id === item.subtaskId) ?? null
    );
  }
  protected titleOf(item: SimulationItemResult): string {
    const t = this.tasks().get(item.taskId);
    return t ? (t.subtasks.length > 1 ? `${t.title} ${item.subtaskId})` : t.title) : '';
  }
  protected status(item: SimulationItemResult) {
    return STATUS[item.status];
  }
  protected pct(x: number): string {
    return `${Math.round(x * 100)} %`;
  }
  protected fmt(n: number): string {
    return n.toLocaleString('de-AT', { maximumFractionDigits: 1 });
  }
}
