import {
  ChangeDetectionStrategy,
  Component,
  computed,
  input,
  linkedSignal,
  model,
} from '@angular/core';
import { solutionSteps } from './markdown';
import { MarkdownMath } from './math-render';
import { TranslatePipe } from '../i18n/i18n';

/**
 * Gestufte Hilfen: Hinweis 1 → Hinweis 2 → Lösungsweg. Jede Stufe wird bewusst angefordert,
 * weil benutzte Hinweise in die Kompetenzschätzung einfließen.
 */
@Component({
  selector: 'mmp-hint-box',
  imports: [TranslatePipe, MarkdownMath],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @for (hint of visible(); track $index) {
      <div
        class="mb-2 animate-slide-up rounded-md border-l-4 border-warning bg-warning-soft p-3"
        role="note"
      >
        <p class="mb-1 text-sm font-semibold text-warning">
          {{ 'ui.hints.hint' | t: { n: $index + 1 } }}
        </p>
        <mmp-markdown [content]="hint" />
      </div>
    }
    @if (revealed() < hints().length) {
      <button
        type="button"
        class="text-sm font-medium text-primary underline underline-offset-2"
        (click)="revealed.set(revealed() + 1)"
        [disabled]="disabled()"
      >
        {{ (revealed() === 0 ? 'ui.hints.first' : 'ui.hints.next') | t }}
      </button>
    }
  `,
  host: { class: 'block', 'aria-live': 'polite' },
})
export class HintBox {
  readonly hints = input.required<readonly string[]>();
  readonly disabled = input(false);
  readonly revealed = model(0);
  protected readonly visible = computed(() => this.hints().slice(0, this.revealed()));
}

/** Lösungsweg Schritt für Schritt aufdecken (Absätze bzw. abgesetzte Formeln = Schritte). */
@Component({
  selector: 'mmp-solution-steps',
  imports: [TranslatePipe, MarkdownMath],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="rounded-md border border-border bg-surface-muted p-4">
      <p class="mb-2 font-semibold">{{ 'ui.solution.title' | t }}</p>
      <ol class="space-y-2">
        @for (step of steps().slice(0, shown()); track $index) {
          <li class="animate-fade-in"><mmp-markdown [content]="step" /></li>
        }
      </ol>
      <div class="mt-3 flex gap-3 text-sm">
        @if (shown() < steps().length) {
          <button
            type="button"
            class="font-medium text-primary underline"
            (click)="shown.set(shown() + 1)"
          >
            {{ 'ui.solution.nextStep' | t }}
          </button>
          <button type="button" class="text-fg-muted underline" (click)="shown.set(steps().length)">
            {{ 'ui.solution.showAll' | t }}
          </button>
        }
      </div>
    </div>
  `,
  host: { class: 'block' },
})
export class SolutionSteps {
  readonly solution = input.required<string>();
  readonly stepwise = input(true);
  protected readonly steps = computed(() => solutionSteps(this.solution()));
  /** Bei richtiger Antwort sofort alles, sonst Schritt für Schritt; neu bei anderem Lösungsweg. */
  protected readonly shown = linkedSignal(() =>
    this.stepwise() ? Math.min(1, this.steps().length) : this.steps().length,
  );
}
