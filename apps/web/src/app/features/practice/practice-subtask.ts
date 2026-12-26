import { HttpErrorResponse } from '@angular/common/http';
import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  input,
  output,
  signal,
} from '@angular/core';
import type { AnswerInputDto, AnswerResultDto, LearnerTaskDto } from '@mmp/contracts';
import {
  Button,
  HintBox,
  MarkdownMath,
  MathFormula,
  SolutionSteps,
  ToastService,
  TranslatePipe,
} from '@mmp/ui';
import { PracticeApi } from '../../core/api/practice-api';
import { problemMessage } from '../../core/api/problem';
import { TutorBox } from './tutor-box';
import { AnswerQueueService } from '../../core/offline/answer-queue.service';
import { FigureView, figureLayout, isChoiceGraph } from '../../shared/task/figure-view';
import { ResponseInput } from '../../shared/task/response-input';

type Subtask = LearnerTaskDto['subtasks'][number];

const STATUS_TEXT: Record<string, { text: string; tone: string }> = {
  correct: { text: 'status.correct', tone: 'border-success bg-success-soft text-success' },
  partially_correct: {
    text: 'status.partial',
    tone: 'border-warning bg-warning-soft text-warning',
  },
  incorrect: { text: 'status.incorrect', tone: 'border-danger bg-danger-soft text-danger' },
  skipped: {
    text: 'status.skipped',
    tone: 'border-border bg-surface-muted text-fg',
  },
};

/** Eine Teilaufgabe im Übungsmodus: Antwort, gestufte Hinweise, sofortiges Feedback, Lösungsweg. */
@Component({
  selector: 'mmp-practice-subtask',
  imports: [
    TranslatePipe,
    TutorBox,
    Button,
    HintBox,
    MarkdownMath,
    MathFormula,
    SolutionSteps,
    FigureView,
    ResponseInput,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @let s = subtask();
    <section class="space-y-4" [attr.aria-labelledby]="'st-' + s.id">
      <h2 [id]="'st-' + s.id" class="sr-only">{{ 'subtask.label' | t: { label: s.label } }}</h2>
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
        [reveal]="final()?.correctConstruction ?? null"
        [disabled]="locked()"
        [feedback]="result()?.optionFeedback ?? null"
        [(value)]="value"
        (submitted)="submit()"
      />

      @if (result()?.message; as msg) {
        <p class="text-sm text-warning" role="status">{{ msg }}</p>
      }

      @if (queued()) {
        <p class="rounded-md border border-border bg-surface-muted p-3 text-sm" role="status">
          {{ 'subtask.offline' | t }}
        </p>
      }

      @if (selfAssessing()) {
        <div
          class="rounded-md border border-border bg-surface-muted p-4"
          role="group"
          aria-labelledby="self-label"
        >
          <p id="self-label" class="font-semibold">{{ 'subtask.compare' | t }}</p>
          <mmp-markdown class="mt-2 block" [content]="result()!.sampleAnswer ?? ''" />
          <p class="mt-3 text-sm">{{ 'subtask.howGood' | t }}</p>
          <div class="mt-2 flex flex-wrap gap-2">
            <button mmpButton size="sm" variant="secondary" (click)="assess('correct')">
              {{ 'subtask.match' | t }}
            </button>
            <button mmpButton size="sm" variant="secondary" (click)="assess('partial')">
              {{ 'subtask.partly' | t }}
            </button>
            <button mmpButton size="sm" variant="secondary" (click)="assess('incorrect')">
              {{ 'subtask.noMatch' | t }}
            </button>
          </div>
        </div>
      }

      @if (final(); as r) {
        <div class="rounded-md border p-4" [class]="statusTone()" role="status" aria-live="polite">
          <p class="font-semibold">{{ statusText() | t }}</p>
          @if (r.mistake) {
            <p class="mt-1 text-sm">
              <span class="font-medium">{{ 'subtask.mistake' | t }}</span>
              {{ r.mistake.description }}
            </p>
            <mmp-markdown class="mt-1 block text-sm" [content]="r.mistake.hint" />
          }
          @if (r.status !== 'correct' && r.correctAnswer) {
            <p class="mt-2 text-sm">
              {{ 'subtask.correctAnswer' | t }} <mmp-math [tex]="r.correctAnswer" />
            </p>
          }
        </div>
        @if (r.solution) {
          <mmp-solution-steps [solution]="r.solution" [stepwise]="r.status !== 'correct'" />
        }
        @if (r.scoring) {
          <details class="text-sm text-fg-muted">
            <summary class="cursor-pointer">{{ 'subtask.scoring' | t }}</summary>
            <mmp-markdown class="mt-1 block" [content]="r.scoring" />
          </details>
        }
      } @else {
        @if (s.hints.length) {
          <mmp-hint-box [hints]="s.hints" [disabled]="locked()" [(revealed)]="hintsUsed" />
        }
        <mmp-tutor-box [taskId]="task().id" [subtaskId]="subtask().id" [variant]="task().variant" />
        <div class="flex flex-wrap gap-2">
          <button mmpButton [loading]="busy()" [disabled]="!value() || locked()" (click)="submit()">
            {{ 'subtask.check' | t }}
          </button>
          <button mmpButton variant="ghost" [disabled]="locked()" (click)="giveUp()">
            {{ 'subtask.showSolution' | t }}
          </button>
        </div>
      }
    </section>
  `,
  host: { class: 'block' },
})
export class PracticeSubtask {
  protected readonly figureLayout = figureLayout;
  protected readonly isChoiceGraph = isChoiceGraph;
  readonly task = input.required<LearnerTaskDto>();
  readonly subtask = input.required<Subtask>();
  readonly sessionId = input<string | null>(null);
  readonly answered = output<AnswerResultDto>();

  private readonly api = inject(PracticeApi);
  private readonly queue = inject(AnswerQueueService);
  private readonly toast = inject(ToastService);

  protected readonly value = signal<AnswerInputDto | null>(null);
  protected readonly hintsUsed = signal(0);
  protected readonly result = signal<AnswerResultDto | null>(null);
  protected readonly busy = signal(false);
  protected readonly queued = signal(false);
  private attemptId = crypto.randomUUID();
  private readonly startedAt = Date.now();

  protected readonly final = computed(() => {
    const r = this.result();
    return r?.stored ? r : null;
  });
  protected readonly selfAssessing = computed(() => this.result()?.status === 'self_assessed');
  protected readonly locked = computed(
    () => this.busy() || !!this.final() || this.queued() || this.selfAssessing(),
  );
  protected readonly statusText = computed(
    () => STATUS_TEXT[this.final()?.status ?? '']?.text ?? '',
  );
  protected readonly statusTone = computed(
    () => STATUS_TEXT[this.final()?.status ?? '']?.tone ?? '',
  );

  protected submit(): void {
    const v = this.value();
    if (v && !this.locked()) void this.send(v);
  }

  protected giveUp(): void {
    void this.send(null);
  }

  protected assess(selfAssessment: 'correct' | 'partial' | 'incorrect'): void {
    const v = this.value();
    if (v?.kind === 'open') void this.send({ ...v, selfAssessment });
  }

  private async send(response: AnswerInputDto | null): Promise<void> {
    const payload = {
      id: this.attemptId,
      sessionId: this.sessionId(),
      taskId: this.task().id,
      subtaskId: this.subtask().id,
      variant: this.task().variant,
      response,
      hintsUsed: this.hintsUsed(),
      durationMs: Date.now() - this.startedAt,
      answeredAt: new Date().toISOString(),
    };
    this.busy.set(true);
    try {
      const result = await this.api.answer(payload);
      this.result.set(result);
      if (result.stored) this.answered.emit(result);
    } catch (error) {
      // Offline oder Server (kurz) nicht erreichbar, etwa beim Neustart: später nachsenden
      if (error instanceof HttpErrorResponse && (error.status === 0 || error.status >= 502)) {
        this.queue.enqueue(payload);
        this.queued.set(true);
      } else {
        console.error('Antwort konnte nicht ausgewertet werden', error);
        this.toast.show(problemMessage(error, 'subtask.error'), 'error');
        this.attemptId = crypto.randomUUID();
      }
    } finally {
      this.busy.set(false);
    }
  }
}
