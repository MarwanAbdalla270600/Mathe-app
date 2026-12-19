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

const COLORS = [
  'var(--color-primary)',
  'var(--color-area-fa)',
  'var(--color-area-ws)',
  'var(--color-area-an)',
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
          [xRange]="f.xRange"
          [yRange]="f.yRange"
          [yLabel]="f.yLabel ?? 'y'"
          [description]="f.description"
          [caption]="f.caption"
          [interactive]="interactive()"
          (pointPicked)="pointPicked.emit($event)"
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

  protected readonly plotFunctions = computed<PlotFunction[]>(() => {
    const f = this.figure();
    if (f.kind !== 'function') return [];
    return f.functions.map((fn, i) => ({
      fn: interpolate(fn.samples ?? [], f.xRange),
      label: fn.label,
      dashed: fn.dashed ?? false,
      fill: fn.fill,
      color: COLORS[i % COLORS.length]!,
    }));
  });

  protected readonly allPoints = computed<PlotPoint[]>(() => {
    const f = this.figure();
    return [...(f.kind === 'function' ? f.points : []), ...this.extraPoints()];
  });
}
