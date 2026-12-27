import {
  ChangeDetectionStrategy,
  Component,
  computed,
  input,
  model,
  output,
  inject,
} from '@angular/core';
import type { AnswerInputDto, FigureDto, PublicResponse } from '@mmp/contracts';
import {
  GapFill,
  Matching,
  MathInput,
  MultipleChoice,
  type OptionFeedback,
  type PlotPoint,
  I18n,
  TranslatePipe,
} from '@mmp/ui';
import { FigureView } from './figure-view';

type Feedback = Readonly<Record<string, Exclude<OptionFeedback, null>>> | null;

/** Eingabe passend zum Antwortformat. Wird im Üben und in der Prüfungssimulation genutzt. */
@Component({
  selector: 'mmp-response-input',
  imports: [TranslatePipe, MultipleChoice, GapFill, Matching, MathInput, FigureView],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @let r = response();
    @switch (r.kind) {
      @case ('multiple_choice') {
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
          [label]="r.unit ? ('ui.yourAnswerIn' | t: { unit: r.unit }) : ('ui.yourAnswer' | t)"
          [hint]="'response.mathHint' | t"
          [disabled]="disabled()"
          [value]="latex()"
          (valueChange)="value.set({ kind: 'math_input', latex: $event })"
          (submitted)="submitted.emit()"
        />
      }
      @case ('open') {
        <label class="block">
          <span class="mb-1 block font-medium">{{ 'ui.yourAnswer' | t }}</span>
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
            @switch (r.mode) {
              @case ('line') {
                {{ 'response.placeLine' | t }}
              }
              @case ('interval') {
                {{ 'response.placeInterval' | t }}
              }
              @default {
                {{ 'response.placePoints' | t: { count: r.points } }}
              }
            }
            {{ 'response.dragHint' | t }}
          </p>
          <mmp-figure-view
            [figure]="fig"
            [interactive]="!disabled()"
            [handles]="placedPoints()"
            [mode]="r.mode"
            [snap]="r.snap ?? 0.1"
            [snapY]="r.snapY"
            [solution]="solution()"
            [anchor]="r.from ?? null"
            (pointPicked)="place($event, r.points)"
            (handleMoved)="move($event.index, $event.point)"
          />
          <div class="mt-2 flex flex-wrap items-center gap-x-3 gap-y-2 text-sm">
            <span aria-live="polite">
              @switch (r.mode) {
                @case ('interval') {
                  @if (intervalText(); as iv) {
                    {{ 'response.markedInterval' | t }}
                    <span class="me-2 tabular-nums whitespace-nowrap">{{ iv }}</span>
                  } @else {
                    {{ 'response.placed' | t }} {{ 'response.noPoint' | t }}
                  }
                }
                @default {
                  {{ 'response.placed' | t }}
                  @for (p of placedPoints(); track $index) {
                    <span class="me-2 tabular-nums whitespace-nowrap"
                      >({{ fmt(p.x) }} | {{ fmt(p.y) }})</span
                    >
                  } @empty {
                    {{ 'response.noPoint' | t }}
                  }
                }
              }
            </span>
            @if (!disabled() && placedPoints().length > 0) {
              <span class="ms-auto flex gap-2">
                <button
                  type="button"
                  class="rounded-md border border-border-strong px-2.5 py-1 hover:bg-surface-muted"
                  (click)="undo()"
                >
                  {{ 'response.undo' | t }}
                </button>
                <button
                  type="button"
                  class="rounded-md border border-border-strong px-2.5 py-1 hover:bg-surface-muted"
                  (click)="clear()"
                >
                  {{ 'response.clear' | t }}
                </button>
              </span>
            }
          </div>
          @if (solution()) {
            <p class="mt-1 flex items-center gap-2 text-sm text-fg-muted">
              <span class="inline-block h-0.5 w-5 bg-success"></span>
              {{ 'response.solutionShown' | t }}
            </p>
          }
        }
      }
    }
  `,
  host: { class: 'block' },
})
export class ResponseInput {
  protected readonly i18n = inject(I18n);
  readonly response = input.required<PublicResponse>();
  /** Abbildungen der Teilaufgabe – die erste Funktionsabbildung dient als Zeichenfläche */
  readonly figures = input<readonly FigureDto[]>([]);
  readonly disabled = input(false);
  readonly feedback = input<Feedback>(null);
  readonly value = model<AnswerInputDto | null>(null);
  readonly submitted = output<void>();
  /** Konstruktion: richtige Lösung nach der Abgabe einzeichnen */
  readonly reveal = input<{ readonly target: readonly PlotPoint[] } | null>(null);
  protected readonly solution = computed(() => this.reveal()?.target ?? null);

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
    return v?.kind === 'construction' ? v.points.map(({ x, y }) => ({ x, y })) : [];
  });

  protected place(point: PlotPoint, max: number): void {
    const current = this.placedPoints();
    const next = [...current, { x: point.x, y: point.y }].slice(-max);
    this.value.set({ kind: 'construction', points: next });
  }

  protected move(index: number, point: PlotPoint): void {
    const next = this.placedPoints().map((p, i) => (i === index ? { x: point.x, y: point.y } : p));
    this.value.set({ kind: 'construction', points: next });
  }

  protected undo(): void {
    const next = this.placedPoints().slice(0, -1);
    this.value.set(next.length ? { kind: 'construction', points: next } : null);
  }

  protected clear(): void {
    this.value.set(null);
  }

  protected readonly intervalText = computed(() => {
    const pts = this.placedPoints();
    if (pts.length === 0) return null;
    const xs = pts.map((p) => p.x).sort((a, b) => a - b);
    return xs.length === 1
      ? `a = ${this.fmt(xs[0]!)}`
      : `[${this.fmt(xs[0]!)}; ${this.fmt(xs[1]!)}]`;
  });

  protected fmt(n: number): string {
    return this.i18n.number(n, { maximumFractionDigits: 2 });
  }
}
