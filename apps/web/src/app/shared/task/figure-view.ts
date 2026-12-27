import { ChangeDetectionStrategy, Component, computed, input, output } from '@angular/core';
import type { FigureDto } from '@mmp/contracts';
import {
  BarChart,
  BoxPlot,
  Histogram,
  DataTable,
  Diagram,
  FunctionPlot,
  type PlotFunction,
  type PlotMode,
  type PlotPoint,
  TreeDiagram,
} from '@mmp/ui';

/** Lineare Interpolation zwischen den vom Server berechneten Stützstellen. */
export const interpolate =
  (samples: readonly (number | null)[], [from, to]: readonly [number, number]) =>
  (x: number): number => {
    if (samples.length < 2) return Number.NaN;
    const t = ((x - from) / (to - from)) * (samples.length - 1);
    const i = Math.floor(t);
    if (i < 0 || i >= samples.length) return Number.NaN;
    const a = samples[i];
    if (t === i) return a ?? Number.NaN;
    const b = samples[i + 1];
    if (a === null || a === undefined || b === null || b === undefined) return Number.NaN;
    return a + (b - a) * (t - i);
  };

/** Mehrere Funktionsgraphen (z. B. „Welcher Graph passt?“) nebeneinander statt untereinander. */
export const figureLayout = (figures: readonly FigureDto[]): string =>
  figures.filter(isChoiceGraph).length >= 2 ? 'grid gap-3 sm:grid-cols-2' : 'block space-y-4';

/** Auswahlgraph („Graph 1“ …) – steht im Raster; alle anderen Abbildungen nehmen die volle Breite ein. */
export const isChoiceGraph = (f: FigureDto): boolean =>
  f.kind === 'function' && /^Graph \d+$/.test(f.caption ?? '');

/** Lösung einer Konstruktionsaufgabe in Worten (LaTeX in $…$), z. B. für Ergebnislisten. */
export const constructionText = (
  reveal:
    | {
        readonly mode: 'points' | 'line' | 'interval';
        readonly target: readonly { x: number; y: number }[];
      }
    | null
    | undefined,
): string | null => {
  if (!reveal?.target.length) return null;
  const n = (v: number) => String(Math.round(v * 1000) / 1000).replace('.', '{,}');
  const pt = (p: { x: number; y: number }) => `(${n(p.x)} \\mid ${n(p.y)})`;
  if (reveal.mode === 'interval') {
    const [a, b] = reveal.target.map((p) => p.x).sort((u, v) => u - v);
    return `Bereich von $x = ${n(a!)}$ bis $x = ${n(b!)}$`;
  }
  if (reveal.mode === 'line') return `Gerade durch $${reveal.target.map(pt).join('$ und $')}$`;
  return reveal.target.map((p) => `$${pt(p)}$`).join(', ');
};

const COLORS = [
  'var(--color-primary)',
  'var(--color-area-an)',
  'var(--color-area-ws)',
  'var(--color-area-fa)',
];

/** Rendert eine Abbildung aus dem Aufgaben-Dokument (Graph, Tabelle, Diagramm, Baum, Boxplot, Zeichnung). */
@Component({
  selector: 'mmp-figure-view',
  imports: [FunctionPlot, BarChart, DataTable, TreeDiagram, BoxPlot, Histogram, Diagram],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @let f = figure();
    @switch (f.kind) {
      @case ('function') {
        <mmp-function-plot
          [functions]="plotFunctions()"
          [points]="allPoints()"
          [arrows]="f.arrows ?? []"
          [segments]="f.segments ?? []"
          [xRange]="f.xRange"
          [yRange]="f.yRange"
          [yLabel]="f.yLabel ?? 'y'"
          [xLabel]="f.xLabel ?? 'x'"
          [description]="f.description"
          [caption]="f.caption"
          [interactive]="interactive()"
          [handles]="handles()"
          [mode]="mode()"
          [snap]="snap()"
          [snapY]="snapY()"
          [solution]="solution()"
          [anchor]="anchor()"
          (pointPicked)="pointPicked.emit($event)"
          (handleMoved)="handleMoved.emit($event)"
        />
      }
      @case ('table') {
        <mmp-data-table [columns]="f.columns" [rows]="f.rows" [caption]="f.caption" />
      }
      @case ('bars') {
        <mmp-bar-chart [data]="f.data" [description]="f.description" [caption]="f.caption" />
      }
      @case ('tree') {
        <mmp-tree-diagram [root]="f.root" [description]="f.description" [caption]="f.caption" />
      }
      @case ('boxplot') {
        <mmp-box-plot
          [boxes]="f.boxes"
          [range]="f.range"
          [step]="f.step"
          [unit]="f.unit"
          [description]="f.description"
          [caption]="f.caption"
        />
      }
      @case ('histogram') {
        <mmp-histogram
          [classes]="f.classes"
          [xLabel]="f.xLabel"
          [yLabel]="f.yLabel"
          [yMax]="f.yMax"
          [description]="f.description"
          [caption]="f.caption"
        />
      }
      @case ('diagram') {
        <mmp-diagram
          [elements]="f.elements"
          [xRange]="f.xRange"
          [yRange]="f.yRange"
          [axes]="f.axes ?? false"
          [xLabel]="f.xLabel ?? 'x'"
          [yLabel]="f.yLabel ?? 'y'"
          [description]="f.description"
          [caption]="f.caption"
        />
      }
    }
  `,
  host: { class: 'block' },
})
export class FigureView {
  readonly figure = input.required<FigureDto>();
  /** Für Konstruktionsaufgaben: Punkte setzen */
  readonly interactive = input(false);
  readonly extraPoints = input<readonly PlotPoint[]>([]);
  readonly pointPicked = output<PlotPoint>();
  /** Konstruktion: verschiebbare Punkte, Deutung, Raster und Lösung nach der Abgabe */
  readonly handles = input<readonly PlotPoint[]>([]);
  readonly mode = input<PlotMode>('points');
  readonly snap = input(0.1);
  readonly snapY = input<number | undefined>(undefined);
  readonly solution = input<readonly PlotPoint[] | null>(null);
  readonly anchor = input<PlotPoint | null>(null);
  readonly handleMoved = output<{ index: number; point: PlotPoint }>();

  protected readonly plotFunctions = computed<PlotFunction[]>(() => {
    const f = this.figure();
    if (f.kind !== 'function') return [];
    // Abschnittsweise Funktionen (gleiche Beschriftung) in derselben Farbe
    const labels = [...new Set(f.functions.map((fn) => fn.label))];
    // Im Zeichenfeld gehört Blau den eigenen Eintragungen – gegebene Graphen in anderen Farben
    const palette = this.interactive() ? COLORS.slice(1) : COLORS;
    return f.functions.map((fn) => ({
      fn: interpolate(fn.samples ?? [], f.xRange),
      label: fn.label,
      dashed: fn.dashed ?? false,
      fill: fn.fill,
      color: palette[labels.indexOf(fn.label) % palette.length]!,
    }));
  });

  protected readonly allPoints = computed<PlotPoint[]>(() => {
    const f = this.figure();
    return [...(f.kind === 'function' ? f.points : []), ...this.extraPoints()];
  });
}
