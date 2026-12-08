import { ChangeDetectionStrategy, Component, computed, input, model, output } from '@angular/core';
import type { AnswerInputDto, FigureDto, PublicResponse } from '@mmp/contracts';
import {
  GapFill,
  Matching,
  MathInput,
  MultipleChoice,
  type OptionFeedback,
  type PlotPoint,
} from '@mmp/ui';
import { FigureView } from './figure-view';

type Feedback = Readonly<Record<string, Exclude<OptionFeedback, null>>> | null;

/** Eingabe passend zum Antwortformat. Wird im Üben und in der Prüfungssimulation genutzt. */
@Component({
  selector: 'mmp-response-input',
  imports: [MultipleChoice, GapFill, Matching, MathInput, FigureView],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @let r = response();
    @switch (r.kind) {
      @case ('multiple_choice') {
        <p class="mb-2 text-sm text-fg-muted">
          {{
            r.select === 1
              ? 'Kreuze die zutreffende Antwort an.'
              : 'Kreuze die ' + r.select + ' zutreffenden Antworten an.'
          }}
        </p>
        <mmp-multiple-choice
          [options]="r.options"
          [select]="r.select"
          [disabled]="disabled()"
          [feedback]="feedback()"
          [selected]="mcSelected()"
          (selectedChange)="value.set({ kind: 'multiple_choice', selected: [...$event] })"
        />
      }
      @case ('gap_fill') {
        <mmp-gap-fill
          [gaps]="r.gaps"
          [disabled]="disabled()"
          [feedback]="feedback()"
          [selected]="gapSelected()"
          (selectedChange)="value.set({ kind: 'gap_fill', selected: { ...$event } })"
        />
      }
      @case ('matching') {
        <mmp-matching
          [left]="r.left"
          [right]="r.right"
          [disabled]="disabled()"
          [feedback]="feedback()"
          [value]="matchingValue()"
          (valueChange)="value.set({ kind: 'matching', assignment: { ...$event } })"
        />
      }
      @case ('math_input') {
        <mmp-math-input
          [label]="'Deine Antwort' + (r.unit ? ' (in ' + r.unit + ')' : '')"
          hint="Dezimalzahlen mit Komma oder Punkt; Brüche, Wurzeln und Potenzen sind möglich."
          [disabled]="disabled()"
          [value]="latex()"
          (valueChange)="value.set({ kind: 'math_input', latex: $event })"
          (submitted)="submitted.emit()"
        />
      }
      @case ('open') {
        <label class="block">
          <span class="mb-1 block font-medium">Deine Antwort</span>
          <textarea
            rows="5"
            class="block w-full rounded-md border border-border-strong bg-surface px-3 py-2"
            [disabled]="disabled()"
            [value]="openText()"
            (input)="value.set({ kind: 'open', text: $any($event.target).value })"
          ></textarea>
        </label>
      }
      @case ('construction') {
        @if (canvas(); as fig) {
          <p class="mb-2 text-sm text-fg-muted">
            Setze {{ r.points === 1 ? 'den Punkt' : r.points + ' Punkte' }} durch Klicken oder mit
            den Pfeiltasten und der Eingabetaste.
          </p>
          <mmp-figure-view
            [figure]="fig"
            [interactive]="!disabled()"
            [extraPoints]="placedPoints()"
            (pointPicked)="place($event, r.points)"
          />
          <p class="mt-2 text-sm" aria-live="polite">
            Gesetzt:
            @for (p of placedPoints(); track $index) {
              <span class="font-mono">({{ fmt(p.x) }} | {{ fmt(p.y) }})</span>
            } @empty {
              noch kein Punkt
            }
          </p>
        }
      }
    }
  `,
  host: { class: 'block' },
})
export class ResponseInput {
  readonly response = input.required<PublicResponse>();
  /** Abbildungen der Teilaufgabe – die erste Funktionsabbildung dient als Zeichenfläche */
  readonly figures = input<readonly FigureDto[]>([]);
  readonly disabled = input(false);
  readonly feedback = input<Feedback>(null);
  readonly value = model<AnswerInputDto | null>(null);
  readonly submitted = output<void>();

  protected readonly canvas = computed(
    () => this.figures().find((f) => f.kind === 'function') ?? null,
  );

  private readonly v = computed(() => this.value());
  protected readonly mcSelected = computed(() => {
    const v = this.v();
    return v?.kind === 'multiple_choice' ? v.selected : [];
  });
  protected readonly gapSelected = computed(() => {
    const v = this.v();
    return v?.kind === 'gap_fill' ? v.selected : {};
  });
  protected readonly matchingValue = computed(() => {
    const v = this.v();
    return v?.kind === 'matching' ? v.assignment : {};
  });
  protected readonly latex = computed(() => {
    const v = this.v();
    return v?.kind === 'math_input' ? v.latex : '';
  });
  protected readonly openText = computed(() => {
    const v = this.v();
    return v?.kind === 'open' ? v.text : '';
  });
  protected readonly placedPoints = computed<PlotPoint[]>(() => {
    const v = this.v();
    return v?.kind === 'construction' ? v.points.map((p) => ({ ...p, label: 'P' })) : [];
  });

  protected place(point: PlotPoint, max: number): void {
    const current = this.placedPoints().map(({ x, y }) => ({ x, y }));
    const next = [...current, { x: point.x, y: point.y }].slice(-max);
    this.value.set({ kind: 'construction', points: next });
  }

  protected fmt(n: number): string {
    return n.toLocaleString('de-AT', { maximumFractionDigits: 2 });
  }
}
