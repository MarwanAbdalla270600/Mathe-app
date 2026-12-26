import { ChangeDetectionStrategy, Component, computed, inject, input, signal } from '@angular/core';
import type {
  AnswerInputDto,
  CheckResultDto,
  LearnerTaskDto,
  TaskSolutionDto,
} from '@mmp/contracts';
import { Button, HintBox, MarkdownMath, SolutionSteps, ToastService, TranslatePipe } from '@mmp/ui';
import { PoolApi } from '../../core/api/pool-api';
import { problemMessage } from '../../core/api/problem';
import {
  constructionText,
  FigureView,
  figureLayout,
  isChoiceGraph,
} from '../../shared/task/figure-view';
import { ResponseInput } from '../../shared/task/response-input';

type Subtask = LearnerTaskDto['subtasks'][number];
type Solution = TaskSolutionDto['subtasks'][number];
type Feedback = Record<string, 'correct' | 'incorrect' | 'missed'>;

const STATUS: Record<string, { text: string; tone: string }> = {
  correct: { text: 'status.correct', tone: 'border-success bg-success-soft text-success' },
  partially_correct: {
    text: 'status.partial',
    tone: 'border-warning bg-warning-soft text-warning',
  },
  incorrect: { text: 'status.incorrect', tone: 'border-danger bg-danger-soft text-danger' },
};

/**
 * Teilaufgabe im Aufgabenpool: frei ausprobieren, prüfen, Hinweise aufdecken, Lösung ein- und
 * ausblenden. Nichts davon wird gespeichert.
 */
@Component({
  selector: 'mmp-pool-subtask',
  imports: [TranslatePipe, Button, HintBox, MarkdownMath, SolutionSteps, FigureView, ResponseInput],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @let s = subtask();
    <section class="space-y-4" [attr.aria-labelledby]="'pst-' + s.id">
      <h2 [id]="'pst-' + s.id" class="sr-only">{{ 'subtask.label' | t: { label: s.label } }}</h2>
      <mmp-markdown [content]="s.prompt" />
      <div [class]="figureLayout(s.figures)">
        @for (f of s.figures; track $index) {
          @if (s.response.kind !== 'construction' || f.kind !== 'function') {
            <div [class]="isChoiceGraph(f) ? '' : 'sm:col-span-2'">
              <mmp-figure-view [figure]="f" />
            </div>
          }
        }
      </div>

      <mmp-response-input
        [response]="s.response"
        [figures]="s.figures"
        [reveal]="solution()?.correctConstruction ?? null"
        [disabled]="busy()"
        [feedback]="feedback()"
        [(value)]="value"
        (submitted)="check()"
      />

      @if (result(); as r) {
        @if (r.message) {
          <p class="text-sm text-warning" role="status">{{ r.message }}</p>
        } @else if (status(); as st) {
          <div class="rounded-md border p-3" [class]="st.tone" role="status" aria-live="polite">
            <p class="font-semibold">{{ st.text | t }}</p>
            @if (r.mistake) {
              <p class="mt-1 text-sm">
                <span class="font-medium">{{ 'subtask.mistake' | t }}</span>
                {{ r.mistake.description }}
              </p>
              <mmp-markdown class="mt-1 block text-sm" [content]="r.mistake.hint" />
            }
          </div>
        }
      }

      @if (s.hints.length) {
        <mmp-hint-box [hints]="s.hints" [(revealed)]="hintsUsed" />
      }

      <div class="flex flex-wrap gap-2">
        <button mmpButton [loading]="busy()" [disabled]="!value()" (click)="check()">
          {{ 'subtask.check' | t }}
        </button>
        <button mmpButton variant="ghost" [disabled]="!value() && !result()" (click)="clear()">
          {{ 'poolTask.clear' | t }}
        </button>
      </div>

      @if (solution(); as sol) {
        <div class="space-y-3 rounded-md border border-primary/40 bg-primary-soft/40 p-4">
          <p class="font-semibold">{{ 'poolTask.solution' | t }}</p>
          @if (correctText().length) {
            <div class="text-sm">
              <span class="font-medium">{{ 'subtask.correctAnswer' | t }}</span>
              <ul class="mt-1 space-y-1">
                @for (line of correctText(); track $index) {
                  <li><mmp-markdown [content]="line" /></li>
                }
              </ul>
            </div>
          }
          @if (sol.solution) {
            <mmp-solution-steps [solution]="sol.solution" [stepwise]="false" />
          }
          @if (sol.scoring) {
            <details class="text-sm text-fg-muted">
              <summary class="cursor-pointer">{{ 'subtask.scoring' | t }}</summary>
              <mmp-markdown class="mt-1 block" [content]="sol.scoring" />
            </details>
          }
        </div>
      }
    </section>
  `,
  host: { class: 'block' },
})
export class PoolSubtask {
  protected readonly figureLayout = figureLayout;
  protected readonly isChoiceGraph = isChoiceGraph;
  readonly task = input.required<LearnerTaskDto>();
  readonly subtask = input.required<Subtask>();
  /** Lösung, wenn eingeblendet */
  readonly solution = input<Solution | null>(null);

  private readonly api = inject(PoolApi);
  private readonly toast = inject(ToastService);

  protected readonly value = signal<AnswerInputDto | null>(null);
  protected readonly hintsUsed = signal(0);
  protected readonly result = signal<CheckResultDto | null>(null);
  protected readonly busy = signal(false);

  protected readonly status = computed(() => STATUS[this.result()?.status ?? ''] ?? null);

  /** Rückmeldung je Option: nach dem Prüfen die Auswertung, sonst bei eingeblendeter Lösung die richtigen Optionen. */
  protected readonly feedback = computed<Feedback | null>(() => {
    const r = this.result();
    if (r && !r.message) return r.optionFeedback;
    const sol = this.solution();
    if (!sol?.correctOptions) return null;
    const kind = this.subtask().response.kind;
    if (kind === 'matching') return null;
    return Object.fromEntries(sol.correctOptions.map((k) => [k, 'correct' as const]));
  });

  /** Richtige Antwort in Worten (Optionstexte statt Kennungen). */
  protected readonly correctText = computed<string[]>(() => {
    const sol = this.solution();
    if (!sol) return [];
    const r = this.subtask().response;
    if (sol.correctAnswer) return [`$${sol.correctAnswer}$`];
    if (sol.sampleAnswer) return [sol.sampleAnswer];
    const cons = constructionText(sol.correctConstruction);
    if (cons) return [cons];
    const pairs = (sol.correctOptions ?? []).map((k) => k.split(':') as [string, string]);
    switch (r.kind) {
      case 'multiple_choice':
        return r.options.filter((o) => sol.correctOptions?.includes(o.id)).map((o) => o.text);
      case 'gap_fill':
        return pairs.map(([gap, opt], i) => {
          const g = r.gaps.find((x) => x.id === gap);
          return `(${i + 1}) ${g?.options.find((o) => o.id === opt)?.text ?? opt}`;
        });
      case 'matching':
        return pairs.map(([left, right]) => {
          const l = r.left.find((x) => x.id === left)?.text ?? left;
          const rr = r.right.find((x) => x.id === right)?.text ?? right;
          return `${l} → ${rr}`;
        });
      default:
        return [];
    }
  });

  protected async check(): Promise<void> {
    const response = this.value();
    if (!response || this.busy()) return;
    this.busy.set(true);
    try {
      this.result.set(
        await this.api.check(this.task().id, {
          variant: this.task().variant,
          subtaskId: this.subtask().id,
          response,
        }),
      );
    } catch (error) {
      this.toast.show(problemMessage(error, 'subtask.error'), 'error');
    } finally {
      this.busy.set(false);
    }
  }

  protected clear(): void {
    this.value.set(null);
    this.result.set(null);
  }
}
