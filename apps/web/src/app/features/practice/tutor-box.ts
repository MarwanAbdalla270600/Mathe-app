import { ChangeDetectionStrategy, Component, inject, input, signal } from '@angular/core';
import { Button, MarkdownMath, TranslatePipe } from '@mmp/ui';
import { AnalyticsApi } from '../../core/api/analytics-api';

let enabledCache: Promise<boolean> | null = null;

/** Optionaler KI-Tutor: erscheint nur, wenn er serverseitig aktiviert ist. */
@Component({
  selector: 'mmp-tutor-box',
  imports: [TranslatePipe, Button, MarkdownMath],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (enabled()) {
      <details class="rounded-md border border-border p-3 text-sm">
        <summary class="cursor-pointer font-medium">{{ 'tutor.ask' | t }}</summary>
        <label class="mt-2 block">
          <span class="sr-only">{{ 'tutor.question' | t }}</span>
          <textarea
            rows="2"
            maxlength="800"
            class="block w-full rounded-md border border-border-strong bg-surface px-2 py-1"
            [placeholder]="'tutor.placeholder' | t"
            [value]="question()"
            (input)="question.set($any($event.target).value)"
          ></textarea>
        </label>
        <button
          mmpButton
          size="sm"
          class="mt-2"
          [loading]="busy()"
          [disabled]="question().trim().length < 3"
          (click)="ask()"
        >
          {{ 'tutor.send' | t }}
        </button>
        @if (answer(); as a) {
          <div class="mt-3 rounded-md bg-surface-muted p-3" aria-live="polite">
            <mmp-markdown [content]="a | t" />
            <p class="mt-2 text-xs text-fg-muted">{{ disclaimer() }}</p>
          </div>
        }
      </details>
    }
  `,
})
export class TutorBox {
  readonly taskId = input.required<string>();
  readonly subtaskId = input.required<string>();
  /** Variante der Aufgabe – der Tutor soll dieselben Zahlen sehen */
  readonly variant = input(0);
  private readonly api = inject(AnalyticsApi);
  protected readonly enabled = signal(false);
  protected readonly question = signal('');
  protected readonly answer = signal<string | null>(null);
  protected readonly disclaimer = signal('');
  protected readonly busy = signal(false);

  constructor() {
    enabledCache ??= this.api.tutorEnabled().catch(() => false);
    void enabledCache.then((e) => this.enabled.set(e));
  }

  protected async ask(): Promise<void> {
    this.busy.set(true);
    try {
      const r = await this.api.askTutor({
        taskId: this.taskId(),
        subtaskId: this.subtaskId(),
        variant: this.variant(),
        question: this.question(),
      });
      this.answer.set(r.answer);
      this.disclaimer.set(r.disclaimer);
    } catch {
      this.answer.set('tutor.unavailable');
    } finally {
      this.busy.set(false);
    }
  }
}
