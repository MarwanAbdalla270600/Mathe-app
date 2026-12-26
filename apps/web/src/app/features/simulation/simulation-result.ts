import { ChangeDetectionStrategy, Component, computed, input, output, inject } from '@angular/core';
import { RouterLink } from '@angular/router';
import type { SimulationDto, SimulationItemResult } from '@mmp/contracts';
import {
  Badge,
  Button,
  Card,
  MarkdownMath,
  MathFormula,
  ProgressBar,
  ProgressRing,
  I18n,
  TranslatePipe,
} from '@mmp/ui';
import { ResponseInput } from '../../shared/task/response-input';
import type { SelfAssessment } from '../../core/api/assessment-api';
import { constructionText } from '../../shared/task/figure-view';

const STATUS: Record<
  SimulationItemResult['status'],
  { label: string; tone: 'success' | 'warning' | 'danger' | 'neutral' }
> = {
  correct: { label: 'simResult.correct', tone: 'success' },
  partially_correct: { label: 'simResult.partial', tone: 'warning' },
  incorrect: { label: 'simResult.incorrect', tone: 'danger' },
  unanswered: { label: 'simResult.unanswered', tone: 'neutral' },
  needs_self_assessment: { label: 'simResult.selfAssess', tone: 'warning' },
};

/** Ergebnis einer Simulation: Note mit Begründung, Teile, Bereiche, Aufgaben-Review. */
@Component({
  selector: 'mmp-simulation-result',
  imports: [
    TranslatePipe,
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
    <h1 class="text-2xl font-bold tracking-tight">
      {{ 'simResult.heading' | t: { title: s.blueprint.title } }}
    </h1>
    @if (s.status === 'expired') {
      <p class="mt-1 text-sm text-fg-muted">
        {{ 'simResult.expired' | t }}
      </p>
    }

    <div class="mt-6 grid gap-6 md:grid-cols-[auto_1fr]">
      <div class="flex flex-col items-center gap-2">
        <mmp-progress-ring [value]="r.share" [label]="'simResult.points' | t" />
        <p class="text-center">
          <span class="block text-sm text-fg-muted">{{ 'simResult.expectedGrade' | t }}</span>
          <span class="text-3xl font-bold">{{ r.grade }}</span>
          <span class="block font-medium">{{ 'grade.' + r.grade | t }}</span>
        </p>
      </div>
      <mmp-card [heading]="'simResult.how' | t">
        <ul class="list-disc space-y-1 pl-5 text-sm">
          @for (e of r.explanation; track $index) {
            <li>{{ e }}</li>
          }
        </ul>
        @if (!r.scheme.official) {
          <p class="mt-3 rounded-md border border-warning bg-warning-soft p-2 text-sm text-warning">
            {{ 'simResult.scheme' | t: { label: r.scheme.label } }}
            <strong>{{ 'simResult.notOfficial' | t }}</strong> – {{ 'simResult.orientation' | t }}
          </p>
        }
        @if (r.provisional) {
          <p class="mt-3 rounded-md border border-border bg-surface-muted p-2 text-sm">
            {{ 'simResult.provisional' | t }}
          </p>
        }
        @if (r.compensationExamPossible) {
          <p class="mt-3 rounded-md border border-border bg-surface-muted p-2 text-sm">
            {{ 'simResult.compensation' | t }}
          </p>
        }
        @if (r.previous; as p) {
          <p class="mt-3 text-sm">
            {{ 'simResult.last' | t: { grade: p.grade, share: pct(p.share) } }}
            @if (r.share > p.share) {
              –
              <strong class="text-success">{{
                'simResult.better' | t: { diff: pct(r.share - p.share) }
              }}</strong>
            } @else if (r.share < p.share) {
              – {{ 'simResult.worse' | t: { diff: pct(p.share - r.share) } }}
            }
          </p>
        }
      </mmp-card>
    </div>

    <div class="mt-6 grid gap-4 md:grid-cols-2">
      <mmp-card [heading]="'simResult.byPart' | t">
        @for (p of r.parts; track p.id) {
          <mmp-progress-bar
            class="mb-3 block"
            [value]="p.max ? p.points / p.max : 0"
            [label]="p.label + ': ' + fmt(p.points) + ' / ' + fmt(p.max)"
          />
        }
      </mmp-card>
      <mmp-card [heading]="'practice.byArea' | t">
        @for (a of r.byArea; track a.area) {
          <mmp-progress-bar
            class="mb-3 block"
            [value]="a.max ? a.points / a.max : 0"
            [label]="a.area + ': ' + fmt(a.points) + ' / ' + fmt(a.max)"
          />
        }
      </mmp-card>
    </div>

    <h2 class="mt-8 text-xl font-semibold">{{ 'simResult.details' | t }}</h2>
    <ol class="mt-3 space-y-3">
      @for (item of r.items; track item.key; let i = $index) {
        @let st = subtaskOf(item);
        <li class="rounded-xl border border-border bg-surface">
          <details>
            <summary class="flex cursor-pointer flex-wrap items-center gap-3 p-3">
              <span class="font-medium">{{ i + 1 }}. {{ titleOf(item) }}</span>
              <mmp-badge>{{ item.competences.join(', ') }}</mmp-badge>
              <mmp-badge class="ml-auto" [tone]="status(item).tone"
                >{{ status(item).label | t }} · {{ fmt(item.score) }}/{{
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
                  <strong>{{ 'subtask.mistake' | t }}</strong> {{ item.mistake.description }}
                </p>
              }
              @if (item.correctAnswer) {
                <p class="text-sm">
                  {{ 'subtask.correctAnswer' | t }} <mmp-math [tex]="item.correctAnswer" />
                </p>
              }
              @if (constructionText(item.correctConstruction); as cons) {
                <div class="text-sm">
                  {{ 'subtask.correctAnswer' | t }} <mmp-markdown class="inline" [content]="cons" />
                </div>
              }
              @if (item.sampleAnswer) {
                <div class="rounded-md bg-surface-muted p-3 text-sm">
                  <p class="font-semibold">{{ 'simResult.sample' | t }}</p>
                  <mmp-markdown [content]="item.sampleAnswer" />
                  @if (s.answers[item.key]) {
                    <div
                      class="mt-2 flex flex-wrap gap-2"
                      role="group"
                      [attr.aria-label]="'simResult.selfAria' | t: { n: i + 1 }"
                    >
                      @for (o of selfOptions; track o.value) {
                        <button
                          mmpButton
                          size="sm"
                          [variant]="item.selfAssessment === o.value ? 'primary' : 'secondary'"
                          [attr.aria-pressed]="item.selfAssessment === o.value"
                          (click)="selfAssess.emit({ key: item.key, value: o.value })"
                        >
                          {{ o.label | t }}
                        </button>
                      }
                    </div>
                  }
                </div>
              }
              <div class="rounded-md border border-border p-3">
                <p class="mb-1 font-semibold">{{ 'simResult.solution' | t }}</p>
                <mmp-markdown [content]="item.solution" />
              </div>
            </div>
          </details>
        </li>
      }
    </ol>

    <div class="mt-8 flex flex-wrap gap-3">
      <a mmpButton routerLink="/simulation">{{ 'simResult.new' | t }}</a>
      <a mmpButton variant="secondary" routerLink="/ueben">{{ 'simResult.practiceWeak' | t }}</a>
    </div>
  `,
})
export class SimulationResult {
  protected readonly constructionText = constructionText;
  protected readonly i18n = inject(I18n);
  readonly simulation = input.required<SimulationDto>();
  readonly selfAssess = output<{ key: string; value: SelfAssessment }>();

  protected readonly selfOptions: { value: SelfAssessment; label: string }[] = [
    { value: 'correct', label: 'subtask.match' },
    { value: 'partial', label: 'subtask.partly' },
    { value: 'incorrect', label: 'subtask.noMatch' },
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
    return this.i18n.number(n, { maximumFractionDigits: 1 });
  }
}
