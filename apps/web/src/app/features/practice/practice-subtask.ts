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
import { Button, HintBox, MarkdownMath, MathFormula, SolutionSteps, ToastService } from '@mmp/ui';
import { PracticeApi } from '../../core/api/practice-api';
import { problemMessage } from '../../core/api/problem';
import { TutorBox } from './tutor-box';
import { AnswerQueueService } from '../../core/offline/answer-queue.service';
import { FigureView } from '../../shared/task/figure-view';
import { ResponseInput } from '../../shared/task/response-input';

type Subtask = LearnerTaskDto['subtasks'][number];

const STATUS_TEXT: Record<string, { text: string; tone: string }> = {
  correct: { text: 'Richtig!', tone: 'border-success bg-success-soft text-success' },
  partially_correct: {
    text: 'Teilweise richtig.',
    tone: 'border-warning bg-warning-soft text-warning',
  },
  incorrect: { text: 'Noch nicht richtig.', tone: 'border-danger bg-danger-soft text-danger' },
  skipped: {
    text: 'Kein Problem – sieh dir den Lösungsweg an.',
    tone: 'border-border bg-surface-muted text-fg',
  },
};

/** Eine Teilaufgabe im Übungsmodus: Antwort, gestufte Hinweise, sofortiges Feedback, Lösungsweg. */
@Component({
  selector: 'mmp-practice-subtask',
  imports: [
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
      <h2 [id]="'st-' + s.id" class="sr-only">Teilaufgabe {{ s.label }}</h2>
      <mmp-markdown [content]="s.prompt" />
      @for (f of s.figures; track $index) {
        @if (s.response.kind !== 'construction' || f.kind !== 'function') {
          <mmp-figure-view [figure]="f" />
        }
      }

      <mmp-response-input
        [response]="s.response"
        [figures]="s.figures"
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
          Du bist offline. Deine Antwort ist gespeichert und wird ausgewertet, sobald wieder eine
          Verbindung besteht.
        </p>
      }

      @if (selfAssessing()) {
        <div
          class="rounded-md border border-border bg-surface-muted p-4"
          role="group"
          aria-labelledby="self-label"
        >
          <p id="self-label" class="font-semibold">Vergleiche mit der Musterantwort</p>
          <mmp-markdown class="mt-2 block" [content]="result()!.sampleAnswer ?? ''" />
          <p class="mt-3 text-sm">Wie gut passt deine Antwort?</p>
          <div class="mt-2 flex flex-wrap gap-2">
            <button mmpButton size="sm" variant="secondary" (click)="assess('correct')">
              Passt
            </button>
            <button mmpButton size="sm" variant="secondary" (click)="assess('partial')">
              Teilweise
            </button>
            <button mmpButton size="sm" variant="secondary" (click)="assess('incorrect')">
              Passt nicht
            </button>
          </div>
        </div>
      }

      @if (final(); as r) {
        <div class="rounded-md border p-4" [class]="statusTone()" role="status" aria-live="polite">
          <p class="font-semibold">{{ statusText() }}</p>
          @if (r.mistake) {
            <p class="mt-1 text-sm">
              <span class="font-medium">Typischer Fehler:</span> {{ r.mistake.description }}
            </p>
            <mmp-markdown class="mt-1 block text-sm" [content]="r.mistake.hint" />
          }
          @if (r.status !== 'correct' && r.correctAnswer) {
            <p class="mt-2 text-sm">Richtige Antwort: <mmp-math [tex]="r.correctAnswer" /></p>
          }
        </div>
        @if (r.solution) {
          <mmp-solution-steps [solution]="r.solution" [stepwise]="r.status !== 'correct'" />
        }
        @if (r.scoring) {
          <details class="text-sm text-fg-muted">
            <summary class="cursor-pointer">Bewertungsschlüssel</summary>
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
            Antwort prüfen
          </button>
          <button mmpButton variant="ghost" [disabled]="locked()" (click)="giveUp()">
            Lösung anzeigen
          </button>
        </div>
      }
    </section>
  `,
  host: { class: 'block' },
})
export class PracticeSubtask {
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
        this.toast.show(
          problemMessage(
            error,
            'Die Antwort konnte nicht ausgewertet werden. Bitte versuche es erneut.',
          ),
          'error',
        );
        this.attemptId = crypto.randomUUID();
      }
    } finally {
      this.busy.set(false);
    }
  }
}
