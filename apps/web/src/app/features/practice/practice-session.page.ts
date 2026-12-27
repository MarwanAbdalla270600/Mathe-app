import {
  ChangeDetectionStrategy,
  Component,
  computed,
  effect,
  inject,
  input,
  signal,
} from '@angular/core';
import { RouterLink } from '@angular/router';
import type { AnswerResultDto, PracticeSessionDto, SessionSummaryDto } from '@mmp/contracts';
import {
  Badge,
  Button,
  Card,
  MarkdownMath,
  ProgressBar,
  ProgressRing,
  Skeleton,
  TaskCard,
  I18n,
  TranslatePipe,
} from '@mmp/ui';
import { PracticeApi } from '../../core/api/practice-api';
import { FigureView } from '../../shared/task/figure-view';
import { areaOf } from './area';
import { PracticeSubtask } from './practice-subtask';
import { FeedbackContextService } from '../../core/feedback/feedback-context.service';

/** Ablauf einer Übungseinheit: Aufgabe für Aufgabe, am Ende eine Zusammenfassung. */
@Component({
  selector: 'mmp-practice-session-page',
  imports: [
    TranslatePipe,
    Badge,
    Button,
    Card,
    MarkdownMath,
    ProgressBar,
    ProgressRing,
    Skeleton,
    TaskCard,
    FigureView,
    PracticeSubtask,
    RouterLink,
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (session(); as s) {
      @if (summary(); as sum) {
        <h1 class="text-2xl font-bold tracking-tight">{{ 'session.done' | t }}</h1>
        <div class="mt-6 grid gap-6 md:grid-cols-[auto_1fr]">
          <mmp-progress-ring
            [value]="sum.maxScore ? sum.score / sum.maxScore : 0"
            [label]="'session.points' | t"
          />
          <mmp-card [heading]="'session.summary' | t">
            <p>
              {{ 'session.correct' | t: { correct: sum.correct, answered: sum.answered } }} ·
              {{ 'session.score' | t: { score: fmt(sum.score), max: fmt(sum.maxScore) } }}
            </p>
            <p class="mt-1 text-sm text-fg-muted">
              {{ 'session.stats' | t: { hints: sum.hintsUsed, min: minutes(sum.durationMs) } }}
            </p>
            <ul class="mt-4 space-y-2">
              @for (c of sum.byCompetence; track c.code) {
                <li class="flex items-center gap-3">
                  <mmp-badge class="w-20 shrink-0">{{ c.code }}</mmp-badge>
                  <mmp-progress-bar
                    class="flex-1"
                    [value]="c.maxScore ? c.score / c.maxScore : 0"
                    [label]="c.code"
                    [hideLabel]="true"
                  />
                </li>
              }
            </ul>
          </mmp-card>
        </div>
        <div class="mt-6 flex flex-wrap gap-3">
          <a mmpButton routerLink="/ueben">{{ 'session.continue' | t }}</a>
          <a mmpButton variant="secondary" routerLink="/">{{ 'session.toOverview' | t }}</a>
        </div>
      } @else if (current()) {
        <!-- Eigener Block je Aufgabe (Schlüssel aus Aufgabe und Variante): Teilaufgaben-IDs wie
             „a“ wiederholen sich, ohne den Block blieben Antwort und Rückmeldung stehen. -->
        @for (task of currentTasks(); track task.id + '/' + task.variant) {
          <div class="mb-4 flex items-center gap-4">
            <mmp-progress-bar
              class="flex-1"
              [value]="index() / s.tasks.length"
              [label]="'session.taskOf' | t: { n: index() + 1, total: s.tasks.length }"
            />
          </div>
          <mmp-task-card
            [heading]="task.title"
            [area]="areaOf(task.competenceCodes[0])"
            [competences]="task.competenceCodes"
            [difficulty]="task.difficulty"
            [minutes]="task.estimatedMinutes"
            [aids]="task.aids"
          >
            @if (task.context) {
              <mmp-markdown class="mb-4 block" [content]="task.context" />
            }
            @for (f of task.contextFigures; track $index) {
              <mmp-figure-view class="mb-4" [figure]="f" />
            }
            <div class="space-y-8">
              @for (st of task.subtasks; track st.id) {
                <div>
                  @if (task.subtasks.length > 1) {
                    <p class="mb-2 font-semibold">{{ st.label }})</p>
                  }
                  @if (answeredBefore().has(task.id + '/' + st.id)) {
                    <p class="text-sm text-fg-muted">{{ 'session.answered' | t }}</p>
                  } @else {
                    <mmp-practice-subtask
                      [task]="task"
                      [subtask]="st"
                      [sessionId]="s.id"
                      (answered)="onAnswered(task.id, st.id, $event)"
                    />
                  }
                </div>
              }
            </div>
            <p class="mt-6 text-xs text-fg-muted">
              {{
                'task.source'
                  | t: { attribution: task.license.attribution, license: task.license.license }
              }}
            </p>
            <div taskActions class="flex w-full justify-end gap-2">
              <button mmpButton [variant]="taskDone() ? 'primary' : 'ghost'" (click)="next()">
                {{
                  (index() + 1 < s.tasks.length
                    ? taskDone()
                      ? 'session.next'
                      : 'session.skip'
                    : 'session.finish'
                  ) | t
                }}
              </button>
            </div>
          </mmp-task-card>
        }
      }
    } @else if (error()) {
      <p class="text-danger" role="alert">{{ 'session.loadError' | t }}</p>
      <a mmpButton class="mt-4" routerLink="/ueben">{{ 'session.new' | t }}</a>
    } @else {
      <div aria-busy="true" class="space-y-3">
        <mmp-skeleton height="2rem" /><mmp-skeleton height="20rem" />
      </div>
    }
  `,
})
export class PracticeSessionPage {
  protected readonly i18n = inject(I18n);
  /** Routen-Parameter `:id` */
  readonly id = input.required<string>();

  private readonly api = inject(PracticeApi);
  protected readonly areaOf = areaOf;
  protected readonly session = signal<PracticeSessionDto | null>(null);
  protected readonly error = signal(false);
  protected readonly index = signal(0);
  protected readonly done = signal(new Set<string>());
  /** Beim Laden bereits beantwortet (z. B. nach Neuladen); gerade Beantwortetes zeigt weiter die Rückmeldung */
  protected readonly answeredBefore = signal(new Set<string>());
  protected readonly summary = signal<SessionSummaryDto | null>(null);

  protected readonly current = computed(() => this.session()?.tasks[this.index()] ?? null);
  protected readonly currentTasks = computed(() => {
    const t = this.current();
    return t ? [t] : [];
  });
  protected readonly taskDone = computed(() => {
    const t = this.current();
    return !!t && t.subtasks.every((st) => this.done().has(`${t.id}/${st.id}`));
  });

  constructor() {
    inject(FeedbackContextService).track(() => {
      const t = this.current();
      return t ? { taskId: t.id, variant: t.variant, title: t.title } : null;
    });
    effect(() => {
      const id = this.id();
      this.api.session(id).then(
        (s) => {
          const done = new Set(s.attempts.map((a) => `${a.taskId}/${a.subtaskId}`));
          this.done.set(done);
          this.answeredBefore.set(new Set(done));
          this.session.set(s);
          if (s.status !== 'active') void this.finish();
          const firstOpen = s.tasks.findIndex((t) =>
            t.subtasks.some((st) => !done.has(`${t.id}/${st.id}`)),
          );
          this.index.set(firstOpen < 0 ? 0 : firstOpen);
        },
        () => this.error.set(true),
      );
    });
  }

  protected onAnswered(taskId: string, subtaskId: string, _result: AnswerResultDto): void {
    this.done.update((d) => new Set(d).add(`${taskId}/${subtaskId}`));
  }

  protected next(): void {
    const s = this.session();
    if (!s) return;
    if (this.index() + 1 < s.tasks.length) {
      this.index.update((i) => i + 1);
      globalThis.scrollTo?.({ top: 0, behavior: 'smooth' });
    } else void this.finish();
  }

  private async finish(): Promise<void> {
    const s = this.session();
    if (s) this.summary.set(await this.api.complete(s.id));
  }

  protected fmt(n: number): string {
    return this.i18n.number(n, { maximumFractionDigits: 1 });
  }
  protected minutes(ms: number): string {
    return Math.max(1, Math.round(ms / 60000)).toString();
  }
}
