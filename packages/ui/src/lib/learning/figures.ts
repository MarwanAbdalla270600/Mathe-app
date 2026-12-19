import { ChangeDetectionStrategy, Component, computed, inject, input } from '@angular/core';
import { I18n } from '../i18n/i18n';
import { MathFormula } from './math-render';

/** Position einer Beschriftung relativ zu ihrem Ankerpunkt */
export type LabelPos = 'n' | 'ne' | 'e' | 'se' | 's' | 'sw' | 'w' | 'nw' | 'c';

const TONES = [
  'var(--color-fg)',
  'var(--color-area-ag)',
  'var(--color-area-fa)',
  'var(--color-area-an)',
  'var(--color-area-ws)',
];
const tone = (t: number | undefined) => TONES[t ?? 0] ?? TONES[0]!;

/** Verschiebung der Beschriftung (CSS-Transform) je Position */
const ANCHOR: Record<LabelPos, string> = {
  n: 'translate(-50%, calc(-100% - 6px))',
  ne: 'translate(6px, calc(-100% - 4px))',
  e: 'translate(8px, -50%)',
  se: 'translate(6px, 4px)',
  s: 'translate(-50%, 6px)',
  sw: 'translate(calc(-100% - 6px), 4px)',
  w: 'translate(calc(-100% - 8px), -50%)',
  nw: 'translate(calc(-100% - 6px), calc(-100% - 4px))',
  c: 'translate(-50%, -50%)',
};

/**
 * Beschriftung mit KaTeX an einem SVG-Punkt. foreignObject hat Größe 0 und `overflow: visible`,
 * der Inhalt wird per Transform am Punkt verankert.
 */
@Component({
  // SVG-Gruppen (<g>) brauchen einen Attribut-Selektor; Elemente sind im SVG nicht erlaubt.
  // eslint-disable-next-line @angular-eslint/component-selector
  selector: '[mmpSvgLabel]',
  imports: [MathFormula],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <svg:foreignObject [attr.x]="x()" [attr.y]="y()" width="1" height="1" overflow="visible">
      <div
        xmlns="http://www.w3.org/1999/xhtml"
        class="pointer-events-none inline-block whitespace-nowrap text-[13px] leading-tight"
        [style.transform]="anchor()"
        [style.color]="color()"
        [class.rounded]="boxed()"
        [class.bg-surface]="boxed()"
        [class.px-0.5]="boxed()"
      >
        <mmp-math [tex]="tex()" />
      </div>
    </svg:foreignObject>
  `,
})
export class SvgLabel {
  readonly x = input.required<number>();
  readonly y = input.required<number>();
  readonly tex = input.required<string>();
  readonly pos = input<LabelPos>('c');
  readonly color = input('var(--color-fg)');
  /** Hintergrund hinter der Beschriftung (lesbar über Linien) */
  readonly boxed = input(false);
  protected readonly anchor = computed(() => ANCHOR[this.pos()]);
}

/* ------------------------------------------------------------------ Baumdiagramm */

export interface TreeNode {
  readonly label?: string | undefined;
  readonly edge?: string | undefined;
  readonly children?: readonly TreeNode[] | undefined;
}

interface PlacedNode {
  x: number;
  y: number;
  label?: string | undefined;
  edge?: string | undefined;
  parent?: { x: number; y: number };
}

const TREE_LEVEL = 92;
const TREE_LEAF = 92;
const NODE_W = 76;
const NODE_H = 28;

/** Baumdiagramm von oben nach unten; Breite ergibt sich aus der Zahl der Blätter. */
@Component({
  selector: 'mmp-tree-diagram',
  imports: [SvgLabel],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <figure>
      <svg
        [attr.viewBox]="'0 0 ' + layout().width + ' ' + layout().height"
        class="w-full rounded-md border border-border bg-surface"
        [style.max-width.px]="layout().width * 1.25"
        role="img"
        [attr.aria-label]="description()"
      >
        <g aria-hidden="true">
          @for (n of layout().nodes; track $index) {
            @if (n.parent) {
              <line
                [attr.x1]="n.parent.x"
                [attr.y1]="n.parent.y + (n.parent.y > 20 ? nodeH / 2 : 0)"
                [attr.x2]="n.x"
                [attr.y2]="n.y - nodeH / 2"
                stroke="var(--color-fg-muted)"
                stroke-width="1.3"
              />
              @if (n.edge) {
                <g
                  mmpSvgLabel
                  [x]="(n.parent.x + n.x) / 2"
                  [y]="(n.parent.y + n.y) / 2"
                  [tex]="n.edge"
                  [pos]="n.x < n.parent.x ? 'nw' : n.x > n.parent.x ? 'ne' : 'c'"
                  [boxed]="n.x === n.parent.x"
                ></g>
              }
            }
          }
          @for (n of layout().nodes; track $index) {
            @if (n.label) {
              <rect
                [attr.x]="n.x - boxW(n.label) / 2"
                [attr.y]="n.y - nodeH / 2"
                [attr.width]="boxW(n.label)"
                [attr.height]="nodeH"
                rx="4"
                fill="var(--color-surface)"
                stroke="var(--color-border-strong)"
              />
              @if (isMath(n.label)) {
                <g mmpSvgLabel [x]="n.x" [y]="n.y" [tex]="n.label.slice(1, -1)" pos="c"></g>
              } @else {
                <text
                  [attr.x]="n.x"
                  [attr.y]="n.y + 4.5"
                  text-anchor="middle"
                  class="fill-fg text-[13px]"
                >
                  {{ n.label }}
                </text>
              }
            } @else if (n.parent) {
              <circle [attr.cx]="n.x" [attr.cy]="n.y" r="3" fill="var(--color-fg-muted)" />
            }
          }
        </g>
      </svg>
      @if (caption()) {
        <figcaption class="mt-1 text-sm text-fg-muted">{{ caption() }}</figcaption>
      }
    </figure>
  `,
})
export class TreeDiagram {
  readonly root = input.required<TreeNode>();
  readonly description = input.required<string>();
  readonly caption = input<string>();
  protected readonly nodeH = NODE_H;
  /** Breite eines Knotens aus seiner Beschriftung */
  protected boxW = (label: string | undefined): number =>
    !label || this.isMath(label)
      ? NODE_W
      : Math.min(220, Math.max(NODE_W, Math.round(label.length * 7.2 + 16)));
  /** Knotenbeschriftung in `$…$` wird als Formel gesetzt (z. B. `$\\overline{S}$`) */
  protected isMath = (label: string): boolean =>
    label.length > 2 && label.startsWith('$') && label.endsWith('$');

  protected readonly layout = computed(() => {
    const nodes: PlacedNode[] = [];
    let widest = 0;
    const leaves = (n: TreeNode): void => {
      if (!n.children?.length) widest = Math.max(widest, this.boxW(n.label));
      else n.children.forEach(leaves);
    };
    leaves(this.root());
    const leafW = Math.max(TREE_LEAF, widest + 16);
    let leaf = 0;
    let depth = 0;
    const place = (n: TreeNode, level: number, parent?: PlacedNode): PlacedNode => {
      depth = Math.max(depth, level);
      const me: PlacedNode = { x: 0, y: 24 + level * TREE_LEVEL, label: n.label, edge: n.edge };
      if (parent) me.parent = parent;
      nodes.push(me);
      const kids = n.children ?? [];
      if (kids.length === 0) me.x = leafW / 2 + leaf++ * leafW;
      else {
        const xs = kids.map((k) => place(k, level + 1, me).x);
        me.x = (Math.min(...xs) + Math.max(...xs)) / 2;
      }
      return me;
    };
    place(this.root(), 0);
    // Wurzel ohne Beschriftung: kleiner Startpunkt etwas höher
    const root = nodes[0]!;
    if (!root.label) root.y = 10;
    // Kinder wurden vor dem Elternknoten platziert – parent-Referenzen zeigen auf dieselben Objekte
    return {
      nodes,
      width: Math.max(leaf * leafW, 2 * leafW),
      height: 24 + depth * TREE_LEVEL + NODE_H,
    };
  });
}

/* ------------------------------------------------------------------ Boxplot */

export interface BoxPlotBox {
  readonly label?: string | undefined;
  readonly min: number;
  readonly q1: number;
  readonly median: number;
  readonly q3: number;
  readonly max: number;
}

const BP_W = 480;
const BP_ROW = 56;
const BP_LEFT = 64;
const BP_RIGHT = 20;

/** Horizontale Boxplots auf gemeinsamer Achse. */
@Component({
  selector: 'mmp-box-plot',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <figure>
      <svg
        [attr.viewBox]="'0 0 ' + width + ' ' + height()"
        class="w-full max-w-xl rounded-md border border-border bg-surface"
        role="img"
        [attr.aria-label]="description()"
      >
        <g aria-hidden="true">
          @for (t of ticks(); track t) {
            <line
              [attr.x1]="sx(t)"
              [attr.x2]="sx(t)"
              y1="8"
              [attr.y2]="axisY()"
              stroke="var(--color-border)"
              stroke-width="0.6"
            />
            <text
              [attr.x]="sx(t)"
              [attr.y]="axisY() + 16"
              text-anchor="middle"
              class="fill-fg-muted text-[10px]"
            >
              {{ fmt(t) }}
            </text>
          }
          <line
            [attr.x1]="left"
            [attr.x2]="width - right"
            [attr.y1]="axisY()"
            [attr.y2]="axisY()"
            stroke="var(--color-fg-muted)"
          />
          @if (unit()) {
            <text
              [attr.x]="width - right"
              [attr.y]="axisY() + 30"
              text-anchor="end"
              class="fill-fg-muted text-[10px]"
            >
              {{ unit() }}
            </text>
          }
          @for (b of boxes(); track $index; let i = $index) {
            @let cy = 8 + i * row + row / 2;
            @if (b.label) {
              <text
                [attr.x]="left - 8"
                [attr.y]="cy + 4"
                text-anchor="end"
                class="fill-fg text-[11px]"
              >
                {{ b.label }}
              </text>
            }
            <line
              [attr.x1]="sx(b.min)"
              [attr.x2]="sx(b.q1)"
              [attr.y1]="cy"
              [attr.y2]="cy"
              stroke="var(--color-fg)"
            />
            <line
              [attr.x1]="sx(b.q3)"
              [attr.x2]="sx(b.max)"
              [attr.y1]="cy"
              [attr.y2]="cy"
              stroke="var(--color-fg)"
            />
            <line
              [attr.x1]="sx(b.min)"
              [attr.x2]="sx(b.min)"
              [attr.y1]="cy - 9"
              [attr.y2]="cy + 9"
              stroke="var(--color-fg)"
            />
            <line
              [attr.x1]="sx(b.max)"
              [attr.x2]="sx(b.max)"
              [attr.y1]="cy - 9"
              [attr.y2]="cy + 9"
              stroke="var(--color-fg)"
            />
            <rect
              [attr.x]="sx(b.q1)"
              [attr.y]="cy - 15"
              [attr.width]="sx(b.q3) - sx(b.q1)"
              height="30"
              fill="var(--color-primary-soft)"
              stroke="var(--color-primary)"
            />
            <line
              [attr.x1]="sx(b.median)"
              [attr.x2]="sx(b.median)"
              [attr.y1]="cy - 15"
              [attr.y2]="cy + 15"
              stroke="var(--color-primary)"
              stroke-width="2.4"
            />
          }
        </g>
      </svg>
      @if (caption()) {
        <figcaption class="mt-1 text-sm text-fg-muted">{{ caption() }}</figcaption>
      }
    </figure>
  `,
})
export class BoxPlot {
  readonly boxes = input.required<readonly BoxPlotBox[]>();
  readonly range = input.required<readonly [number, number]>();
  readonly step = input<number>();
  readonly unit = input<string>();
  readonly description = input.required<string>();
  readonly caption = input<string>();
  private readonly i18n = inject(I18n);

  protected readonly width = BP_W;
  protected readonly left = BP_LEFT;
  protected readonly right = BP_RIGHT;
  protected readonly row = BP_ROW;
  protected readonly axisY = computed(() => 8 + this.boxes().length * BP_ROW + 4);
  protected readonly height = computed(() => this.axisY() + (this.unit() ? 38 : 26));
  protected sx = (v: number): number => {
    const [a, b] = this.range();
    return BP_LEFT + ((v - a) / (b - a)) * (BP_W - BP_LEFT - BP_RIGHT);
  };
  protected readonly ticks = computed(() => {
    const [a, b] = this.range();
    const step = this.step() ?? niceStep(b - a);
    const out: number[] = [];
    for (let t = Math.ceil(a / step) * step; t <= b + 1e-9; t += step)
      out.push(Number(t.toFixed(10)));
    return out;
  });
  protected fmt = (n: number): string => this.i18n.number(n, { maximumFractionDigits: 3 });
}

/* ------------------------------------------------------------------ Histogramm */

export interface HistogramClass {
  readonly from: number;
  readonly to: number;
  /** Höhe des Rechtecks (je nach Aufgabe Häufigkeit oder Häufigkeitsdichte) */
  readonly height: number;
}

const HG_W = 480;
const HG_H = 260;
const HG_LEFT = 48;
const HG_RIGHT = 16;
const HG_TOP = 14;
const HG_BOTTOM = 40;

/** Histogramm mit beliebigen (auch ungleich breiten) Klassen. */
@Component({
  selector: 'mmp-histogram',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <figure>
      <svg
        [attr.viewBox]="'0 0 ' + width + ' ' + height"
        class="w-full max-w-xl rounded-md border border-border bg-surface"
        role="img"
        [attr.aria-label]="description()"
      >
        <g aria-hidden="true">
          @for (t of yTicks(); track t) {
            <line
              [attr.x1]="left"
              [attr.x2]="width - right"
              [attr.y1]="sy(t)"
              [attr.y2]="sy(t)"
              stroke="var(--color-border)"
              stroke-width="0.6"
            />
            <text
              [attr.x]="left - 6"
              [attr.y]="sy(t) + 3"
              text-anchor="end"
              class="fill-fg-muted text-[10px]"
            >
              {{ fmt(t) }}
            </text>
          }
          @for (c of classes(); track $index) {
            <rect
              [attr.x]="sx(c.from)"
              [attr.y]="sy(c.height)"
              [attr.width]="sx(c.to) - sx(c.from)"
              [attr.height]="sy(0) - sy(c.height)"
              fill="var(--color-primary-soft)"
              stroke="var(--color-primary)"
              stroke-width="1.4"
            />
          }
          @for (t of xTicks(); track t) {
            <line
              [attr.x1]="sx(t)"
              [attr.x2]="sx(t)"
              [attr.y1]="sy(0)"
              [attr.y2]="sy(0) + 4"
              stroke="var(--color-fg-muted)"
            />
            <text
              [attr.x]="sx(t)"
              [attr.y]="sy(0) + 16"
              text-anchor="middle"
              class="fill-fg-muted text-[10px]"
            >
              {{ fmt(t) }}
            </text>
          }
          <line
            [attr.x1]="left"
            [attr.x2]="width - right"
            [attr.y1]="sy(0)"
            [attr.y2]="sy(0)"
            stroke="var(--color-fg-muted)"
          />
          <line
            [attr.x1]="left"
            [attr.x2]="left"
            [attr.y1]="top"
            [attr.y2]="sy(0)"
            stroke="var(--color-fg-muted)"
          />
          @if (xLabel()) {
            <text
              [attr.x]="width - right"
              [attr.y]="height - 6"
              text-anchor="end"
              class="fill-fg-muted text-[10px]"
            >
              {{ xLabel() }}
            </text>
          }
          @if (yLabel()) {
            <text [attr.x]="left + 4" [attr.y]="top + 8" class="fill-fg-muted text-[10px]">
              {{ yLabel() }}
            </text>
          }
        </g>
      </svg>
      @if (caption()) {
        <figcaption class="mt-1 text-sm text-fg-muted">{{ caption() }}</figcaption>
      }
    </figure>
  `,
})
export class Histogram {
  readonly classes = input.required<readonly HistogramClass[]>();
  readonly xLabel = input<string>();
  readonly yLabel = input<string>();
  /** Obergrenze der y-Achse (sonst etwas über dem höchsten Rechteck) */
  readonly yMax = input<number>();
  readonly description = input.required<string>();
  readonly caption = input<string>();
  private readonly i18n = inject(I18n);

  protected readonly width = HG_W;
  protected readonly height = HG_H;
  protected readonly left = HG_LEFT;
  protected readonly right = HG_RIGHT;
  protected readonly top = HG_TOP;
  private readonly xRange = computed((): [number, number] => {
    const c = this.classes();
    return [Math.min(...c.map((k) => k.from)), Math.max(...c.map((k) => k.to))];
  });
  private readonly top_ = computed(() => {
    const max = Math.max(...this.classes().map((k) => k.height));
    return this.yMax() ?? max + niceStep(max * 1.2) * 2;
  });
  protected sx = (v: number): number => {
    const [a, b] = this.xRange();
    return HG_LEFT + ((v - a) / (b - a)) * (HG_W - HG_LEFT - HG_RIGHT);
  };
  protected sy = (v: number): number =>
    HG_H - HG_BOTTOM - (v / this.top_()) * (HG_H - HG_BOTTOM - HG_TOP);
  /** Klassengrenzen als x-Beschriftung */
  protected readonly xTicks = computed(() => [
    ...new Set(this.classes().flatMap((k) => [k.from, k.to])),
  ]);
  protected readonly yTicks = computed(() => {
    const top = this.top_();
    const step = niceStep(top * 2);
    const out: number[] = [];
    for (let t = 0; t <= top + 1e-9; t += step) out.push(Number(t.toFixed(10)));
    return out;
  });
  protected fmt = (n: number): string => this.i18n.number(n, { maximumFractionDigits: 3 });
}

/** „Schöne“ Rasterweite für etwa zehn Teilstriche */
export const niceStep = (range: number): number => {
  const raw = range / 10;
  const pow = 10 ** Math.floor(Math.log10(raw));
  const n = raw / pow;
  return (n < 1.5 ? 1 : n < 3.5 ? 2 : n < 7.5 ? 5 : 10) * pow;
};

/* ------------------------------------------------------------------ Zeichnung */

type Pt = readonly [number, number];
interface Styled {
  readonly tone?: number | undefined;
  readonly dashed?: boolean | undefined;
}
export type DiagramElement =
  | (Styled & { type: 'point'; at: Pt; label?: string | undefined; pos?: LabelPos | undefined })
  | (Styled & {
      type: 'segment';
      from: Pt;
      to: Pt;
      label?: string | undefined;
      pos?: LabelPos | undefined;
      arrow?: boolean | undefined;
    })
  | (Styled & { type: 'polygon'; points: readonly Pt[]; fill?: boolean | undefined })
  | (Styled & { type: 'circle'; center: Pt; r: number; fill?: boolean | undefined })
  | (Styled & {
      type: 'angle';
      at: Pt;
      from: Pt;
      to: Pt;
      label?: string | undefined;
      right?: boolean | undefined;
    })
  | (Styled & { type: 'text'; at: Pt; text: string; pos?: LabelPos | undefined });

const DG_W = 480;
const DG_PAD = 24;

/**
 * Zeichnung in Weltkoordinaten (gleicher Maßstab in x und y): Geometrie, Vektoren,
 * Venn-Diagramme, Zahlengeraden. Mit `axes` als Koordinatensystem mit Gitter.
 */
@Component({
  selector: 'mmp-diagram',
  imports: [SvgLabel],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <figure>
      <svg
        [attr.viewBox]="'0 0 ' + width + ' ' + height()"
        class="w-full max-w-xl rounded-md border border-border bg-surface"
        role="img"
        [attr.aria-label]="description()"
      >
        <defs>
          @for (c of arrowColors(); track c.id) {
            <marker
              [attr.id]="c.id"
              viewBox="0 0 10 10"
              refX="9"
              refY="5"
              markerWidth="7"
              markerHeight="7"
              orient="auto-start-reverse"
            >
              <path d="M0,0 L10,5 L0,10 z" [attr.fill]="c.color" />
            </marker>
          }
        </defs>
        <g aria-hidden="true">
          @if (axes()) {
            @for (t of xTicks(); track t) {
              <line
                [attr.x1]="sx(t)"
                [attr.x2]="sx(t)"
                [attr.y1]="pad"
                [attr.y2]="height() - pad"
                stroke="var(--color-border)"
                stroke-width="0.6"
              />
              @if (t !== 0) {
                <text
                  [attr.x]="sx(t)"
                  [attr.y]="axisY() + 13"
                  text-anchor="middle"
                  class="fill-fg-muted text-[9px]"
                >
                  {{ fmt(t) }}
                </text>
              }
            }
            @for (t of yTicks(); track t) {
              <line
                [attr.x1]="pad"
                [attr.x2]="width - pad"
                [attr.y1]="sy(t)"
                [attr.y2]="sy(t)"
                stroke="var(--color-border)"
                stroke-width="0.6"
              />
              @if (t !== 0) {
                <text
                  [attr.x]="axisX() - 4"
                  [attr.y]="sy(t) + 3"
                  text-anchor="end"
                  class="fill-fg-muted text-[9px]"
                >
                  {{ fmt(t) }}
                </text>
              }
            }
            <line
              [attr.x1]="pad"
              [attr.x2]="width - pad"
              [attr.y1]="axisY()"
              [attr.y2]="axisY()"
              stroke="var(--color-fg-muted)"
              stroke-width="1.2"
            />
            <line
              [attr.x1]="axisX()"
              [attr.x2]="axisX()"
              [attr.y1]="pad"
              [attr.y2]="height() - pad"
              stroke="var(--color-fg-muted)"
              stroke-width="1.2"
            />
            <text
              [attr.x]="width - pad + 4"
              [attr.y]="axisY() + 4"
              class="fill-fg text-[11px] italic"
            >
              {{ xLabel() }}
            </text>
            <text [attr.x]="axisX() + 4" [attr.y]="pad - 6" class="fill-fg text-[11px] italic">
              {{ yLabel() }}
            </text>
          }

          @for (e of elements(); track $index) {
            @switch (e.type) {
              @case ('polygon') {
                <polygon
                  [attr.points]="polyPoints(e.points)"
                  [attr.fill]="e.fill ? color(e.tone, true) : 'none'"
                  [attr.fill-opacity]="e.fill ? 0.18 : null"
                  [attr.stroke]="color(e.tone)"
                  stroke-width="1.8"
                  stroke-linejoin="round"
                  [attr.stroke-dasharray]="e.dashed ? '6 4' : null"
                />
              }
              @case ('circle') {
                <circle
                  [attr.cx]="sx(e.center[0])"
                  [attr.cy]="sy(e.center[1])"
                  [attr.r]="e.r * scale()"
                  [attr.fill]="e.fill ? color(e.tone, true) : 'none'"
                  [attr.fill-opacity]="e.fill ? 0.15 : null"
                  [attr.stroke]="color(e.tone)"
                  stroke-width="1.8"
                  [attr.stroke-dasharray]="e.dashed ? '6 4' : null"
                />
              }
              @case ('segment') {
                <line
                  [attr.x1]="sx(e.from[0])"
                  [attr.y1]="sy(e.from[1])"
                  [attr.x2]="sx(e.to[0])"
                  [attr.y2]="sy(e.to[1])"
                  [attr.stroke]="color(e.tone)"
                  stroke-width="2"
                  [attr.stroke-dasharray]="e.dashed ? '6 4' : null"
                  [attr.marker-end]="e.arrow ? 'url(#' + arrowId(e.tone) + ')' : null"
                />
                @if (e.label) {
                  <g
                    mmpSvgLabel
                    [x]="(sx(e.from[0]) + sx(e.to[0])) / 2"
                    [y]="(sy(e.from[1]) + sy(e.to[1])) / 2"
                    [tex]="e.label"
                    [pos]="e.pos ?? 'n'"
                    [color]="color(e.tone)"
                    [boxed]="true"
                  ></g>
                }
              }
              @case ('angle') {
                <path
                  [attr.d]="anglePath(e.at, e.from, e.to, e.right ?? false)"
                  fill="none"
                  [attr.stroke]="color(e.tone)"
                  stroke-width="1.4"
                />
                @if (e.label) {
                  <g
                    mmpSvgLabel
                    [x]="angleLabelAt(e.at, e.from, e.to)[0]"
                    [y]="angleLabelAt(e.at, e.from, e.to)[1]"
                    [tex]="e.label"
                    [color]="color(e.tone)"
                  ></g>
                }
              }
              @case ('point') {
                <circle
                  [attr.cx]="sx(e.at[0])"
                  [attr.cy]="sy(e.at[1])"
                  r="3.5"
                  [attr.fill]="color(e.tone)"
                />
                @if (e.label) {
                  <g
                    mmpSvgLabel
                    [x]="sx(e.at[0])"
                    [y]="sy(e.at[1])"
                    [tex]="e.label"
                    [pos]="e.pos ?? 'ne'"
                    [color]="color(e.tone)"
                  ></g>
                }
              }
              @case ('text') {
                <g
                  mmpSvgLabel
                  [x]="sx(e.at[0])"
                  [y]="sy(e.at[1])"
                  [tex]="e.text"
                  [pos]="e.pos ?? 'c'"
                  [color]="color(e.tone)"
                ></g>
              }
            }
          }
        </g>
      </svg>
      @if (caption()) {
        <figcaption class="mt-1 text-sm text-fg-muted">{{ caption() }}</figcaption>
      }
    </figure>
  `,
})
export class Diagram {
  readonly elements = input.required<readonly DiagramElement[]>();
  readonly xRange = input.required<readonly [number, number]>();
  readonly yRange = input.required<readonly [number, number]>();
  readonly axes = input(false);
  readonly xLabel = input('x');
  readonly yLabel = input('y');
  readonly description = input.required<string>();
  readonly caption = input<string>();
  private readonly i18n = inject(I18n);

  protected readonly width = DG_W;
  protected readonly pad = DG_PAD;
  /** Pixel je Einheit – gleich in x und y, damit Winkel und Kreise stimmen */
  protected readonly scale = computed(() => {
    const [a, b] = this.xRange();
    return (DG_W - 2 * DG_PAD) / (b - a);
  });
  protected readonly height = computed(() => {
    const [c, d] = this.yRange();
    return Math.round((d - c) * this.scale() + 2 * DG_PAD);
  });
  protected sx = (x: number): number => DG_PAD + (x - this.xRange()[0]) * this.scale();
  protected sy = (y: number): number =>
    this.height() - DG_PAD - (y - this.yRange()[0]) * this.scale();
  protected readonly axisX = computed(() =>
    this.sx(Math.min(Math.max(0, this.xRange()[0]), this.xRange()[1])),
  );
  protected readonly axisY = computed(() =>
    this.sy(Math.min(Math.max(0, this.yRange()[0]), this.yRange()[1])),
  );
  private ticksFor(r: readonly [number, number]): number[] {
    const step = 2 * niceStep(Math.max(r[1] - r[0], this.xRange()[1] - this.xRange()[0]));
    const out: number[] = [];
    for (let t = Math.ceil(r[0] / step) * step; t <= r[1] + 1e-9; t += step)
      out.push(Number(t.toFixed(10)));
    return out;
  }
  protected readonly xTicks = computed(() => this.ticksFor(this.xRange()));
  protected readonly yTicks = computed(() => this.ticksFor(this.yRange()));
  protected fmt = (n: number): string => this.i18n.number(n, { maximumFractionDigits: 3 });

  protected color(t: number | undefined, fill = false): string {
    return fill && (t ?? 0) === 0 ? 'var(--color-primary)' : tone(t);
  }
  protected arrowId = (t: number | undefined) => `mmp-arrow-${t ?? 0}`;
  protected readonly arrowColors = computed(() =>
    [
      ...new Set(
        this.elements()
          .filter((e) => e.type === 'segment' && e.arrow)
          .map((e) => e.tone ?? 0),
      ),
    ].map((t) => ({ id: this.arrowId(t), color: tone(t) })),
  );
  protected polyPoints(pts: readonly Pt[]): string {
    return pts.map(([x, y]) => `${this.sx(x).toFixed(2)},${this.sy(y).toFixed(2)}`).join(' ');
  }

  /** Winkelbogen am Scheitel (Bildschirmkoordinaten), rechter Winkel als kleines Quadrat */
  protected anglePath(at: Pt, from: Pt, to: Pt, right: boolean): string {
    const [cx, cy] = [this.sx(at[0]), this.sy(at[1])];
    const a1 = Math.atan2(this.sy(from[1]) - cy, this.sx(from[0]) - cx);
    const a2 = Math.atan2(this.sy(to[1]) - cy, this.sx(to[0]) - cx);
    const r = 20;
    if (right) {
      const p1 = [cx + 13 * Math.cos(a1), cy + 13 * Math.sin(a1)];
      const p2 = [cx + 13 * Math.cos(a2), cy + 13 * Math.sin(a2)];
      const m = [p1[0]! + p2[0]! - cx, p1[1]! + p2[1]! - cy];
      return `M${p1[0]},${p1[1]} L${m[0]},${m[1]} L${p2[0]},${p2[1]}`;
    }
    // Im Bildschirm (y nach unten) läuft „gegen den Uhrzeigersinn“ mit abnehmendem Winkel
    let sweep = a1 - a2;
    while (sweep < 0) sweep += 2 * Math.PI;
    const large = sweep > Math.PI ? 1 : 0;
    const s = [cx + r * Math.cos(a1), cy + r * Math.sin(a1)];
    const e = [cx + r * Math.cos(a2), cy + r * Math.sin(a2)];
    return `M${s[0]},${s[1]} A${r},${r} 0 ${large} 0 ${e[0]},${e[1]}`;
  }
  protected angleLabelAt(at: Pt, from: Pt, to: Pt): [number, number] {
    const [cx, cy] = [this.sx(at[0]), this.sy(at[1])];
    const a1 = Math.atan2(this.sy(from[1]) - cy, this.sx(from[0]) - cx);
    let sweep = a1 - Math.atan2(this.sy(to[1]) - cy, this.sx(to[0]) - cx);
    while (sweep < 0) sweep += 2 * Math.PI;
    const mid = a1 - sweep / 2;
    return [cx + 34 * Math.cos(mid), cy + 34 * Math.sin(mid)];
  }
}
