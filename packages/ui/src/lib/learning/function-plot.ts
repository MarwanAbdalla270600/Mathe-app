import {
  ChangeDetectionStrategy,
  Component,
  computed,
  inject,
  input,
  output,
  signal,
} from '@angular/core';
import { I18n, TranslatePipe } from '../i18n/i18n';

export interface PlotFunction {
  readonly fn: (x: number) => number;
  readonly label: string;
  readonly color?: string;
  readonly dashed?: boolean;
  /** Fläche zwischen Graph und x-Achse von … bis schraffieren */
  readonly fill?: readonly [number, number] | undefined;
}

export interface PlotPoint {
  readonly x: number;
  readonly y: number;
  readonly label?: string;
}

/** Was die gesetzten Punkte bedeuten: einzelne Punkte, Gerade durch zwei Punkte, Bereich auf der x-Achse. */
export type PlotMode = 'points' | 'line' | 'interval';

/** Pfeil (Vektor) von `from` nach `to` */
export interface PlotArrow {
  readonly from: readonly [number, number];
  readonly to: readonly [number, number];
  readonly label?: string | undefined;
}

export interface PlotSegment {
  readonly from: readonly [number, number];
  readonly to: readonly [number, number];
  readonly dashed?: boolean | undefined;
}

let plotIds = 0;

const W = 480;
const H = 320;
const PAD = 28;

const niceStep = (range: number): number => {
  const raw = range / 10;
  const pow = 10 ** Math.floor(Math.log10(raw));
  const n = raw / pow;
  return (n < 1.5 ? 1 : n < 3.5 ? 2 : n < 7.5 ? 5 : 10) * pow;
};

/**
 * Funktionsgraph als SVG (kein Canvas → skaliert scharf, Text bleibt zugänglich).
 * Mit `interactive` werden Klicks in Koordinaten umgerechnet (für Konstruktionsaufgaben).
 * Pflicht: `description` als Textalternative mit der mathematisch relevanten Information.
 */
@Component({
  selector: 'mmp-function-plot',
  imports: [TranslatePipe],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <figure>
      <svg
        [attr.viewBox]="-extraLeft() + ' 0 ' + (width + extraLeft()) + ' ' + height"
        class="w-full max-w-xl select-none rounded-md border border-border bg-surface"
        [class.touch-none]="interactive()"
        role="img"
        [attr.aria-label]="description()"
        [attr.tabindex]="interactive() ? 0 : null"
        (pointerdown)="onPointerDown($event)"
        (pointermove)="onPointerMove($event)"
        (pointerup)="onPointerUp($event)"
        (pointercancel)="dragging.set(null)"
        (keydown)="onKey($event)"
        (focus)="focused.set($any($event.target).matches(':focus-visible'))"
        (blur)="focused.set(false)"
        [class.cursor-crosshair]="interactive() && dragging() === null"
        [class.cursor-grabbing]="dragging() !== null"
      >
        <defs>
          <clipPath [attr.id]="clipId">
            <rect
              [attr.x]="pad"
              [attr.y]="pad"
              [attr.width]="width - 2 * pad"
              [attr.height]="height - 2 * pad"
            />
          </clipPath>
        </defs>
        @for (t of xTicks(); track t) {
          <line
            [attr.x1]="sx(t)"
            [attr.x2]="sx(t)"
            [attr.y1]="pad"
            [attr.y2]="height - pad"
            stroke="var(--color-border)"
            stroke-width="0.5"
          />
          @if (t !== 0) {
            <text
              [attr.x]="sx(t)"
              [attr.y]="axisY() + 12"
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
            stroke-width="0.5"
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
          [attr.y2]="height - pad"
          stroke="var(--color-fg-muted)"
          stroke-width="1.2"
        />
        @if (xLabel().length > 1) {
          <text
            [attr.x]="width - pad"
            [attr.y]="axisY() - 6"
            text-anchor="end"
            class="fill-fg text-[11px] italic"
          >
            {{ xLabel() }}
          </text>
        } @else {
          <text
            [attr.x]="width - pad + 4"
            [attr.y]="axisY() + 4"
            class="fill-fg text-[11px] italic"
          >
            {{ xLabel() }}
          </text>
        }
        <text [attr.x]="axisX() + 4" [attr.y]="pad - 6" class="fill-fg text-[11px] italic">
          {{ yLabel() }}
        </text>

        @for (a of areas(); track $index) {
          <path [attr.d]="a.d" [attr.fill]="a.color" fill-opacity="0.22" stroke="none" />
        }
        @for (p of paths(); track $index) {
          <path
            [attr.d]="p.d"
            fill="none"
            [attr.stroke]="p.color"
            stroke-width="2.2"
            [attr.stroke-dasharray]="p.dashed ? '6 4' : null"
          />
        }
        <g [attr.clip-path]="'url(#' + clipId + ')'">
          @for (o of overlays(); track $index) {
            @for (b of o.bands; track $index) {
              <path [attr.d]="b.d" [attr.fill]="o.color" fill-opacity="0.12" stroke="none" />
              <line
                [attr.x1]="b.from"
                [attr.x2]="b.to"
                [attr.y1]="axisY()"
                [attr.y2]="axisY()"
                [attr.stroke]="o.color"
                stroke-width="5"
                stroke-linecap="round"
                stroke-opacity="0.8"
              />
              @for (x of b.edges; track $index) {
                <line
                  [attr.x1]="sx(x)"
                  [attr.x2]="sx(x)"
                  [attr.y1]="pad"
                  [attr.y2]="height - pad"
                  [attr.stroke]="o.color"
                  stroke-width="1.6"
                  stroke-dasharray="5 3"
                />
              }
            }
            @for (l of o.lines; track $index) {
              <line
                [attr.x1]="l.x1"
                [attr.y1]="l.y1"
                [attr.x2]="l.x2"
                [attr.y2]="l.y2"
                [attr.stroke]="o.color"
                stroke-width="2.4"
                [attr.stroke-dasharray]="o.dashed ? '7 4' : null"
              />
            }
          }
        </g>
        @for (g of segments(); track $index) {
          <line
            [attr.x1]="sx(g.from[0])"
            [attr.y1]="sy(g.from[1])"
            [attr.x2]="sx(g.to[0])"
            [attr.y2]="sy(g.to[1])"
            stroke="var(--color-fg)"
            stroke-width="2"
            stroke-linecap="round"
            [attr.stroke-dasharray]="g.dashed ? '6 4' : null"
          />
        }
        @for (a of arrowView(); track $index) {
          <line
            [attr.x1]="a.x1"
            [attr.y1]="a.y1"
            [attr.x2]="a.bx"
            [attr.y2]="a.by"
            [attr.stroke]="a.color"
            stroke-width="2"
          />
          <polygon [attr.points]="a.head" [attr.fill]="a.color" />
          @if (a.label) {
            <text
              [attr.x]="a.lx"
              [attr.y]="a.ly"
              text-anchor="middle"
              dominant-baseline="middle"
              class="fill-fg text-[12px] font-semibold italic"
            >
              {{ a.label }}
            </text>
          }
        }
        @for (pt of points(); track $index) {
          <circle
            [attr.cx]="sx(pt.x)"
            [attr.cy]="sy(pt.y)"
            r="4.5"
            fill="var(--color-primary)"
            stroke="var(--color-surface)"
            stroke-width="1.5"
          />
          @if (pt.label) {
            <text [attr.x]="sx(pt.x) + 7" [attr.y]="sy(pt.y) - 7" class="fill-fg text-[10px]">
              {{ pt.label }}
            </text>
          }
        }
        @for (pt of solutionPoints(); track $index) {
          <circle
            [attr.cx]="sx(pt.x)"
            [attr.cy]="sy(pt.y)"
            r="7"
            fill="none"
            stroke="var(--color-success)"
            stroke-width="2.5"
          />
        }
        @for (h of handleView(); track $index) {
          <circle
            [attr.cx]="sx(h.x)"
            [attr.cy]="sy(h.y)"
            r="7"
            fill="var(--color-primary)"
            fill-opacity="0.9"
            stroke="var(--color-surface)"
            stroke-width="2"
          />
          <text
            [attr.x]="sx(h.x) + 9"
            [attr.y]="sy(h.y) - 9"
            class="fill-fg text-[11px] font-semibold"
          >
            {{ h.label }}
          </text>
        }
        @if (interactive() && focused()) {
          <circle
            [attr.cx]="sx(cursor().x)"
            [attr.cy]="sy(cursor().y)"
            r="6"
            fill="none"
            stroke="var(--color-focus)"
            stroke-width="2"
            stroke-dasharray="3 2"
          />
        }
      </svg>
      <!-- Tastaturhinweis nur bei Tastaturfokus – am Handy stört er -->
      @if (interactive() && focused()) {
        <p class="mt-1 text-xs text-fg-muted" aria-live="polite">
          {{ 'ui.plot.keyboard' | t: { x: fmt(cursor().x), y: fmt(cursor().y) } }}
        </p>
      }
      @if (legend().length > 1 || caption()) {
        <figcaption class="mt-2 flex flex-wrap gap-4 text-sm text-fg-muted">
          @for (p of legend().length > 1 ? legend() : []; track p.label) {
            <span class="inline-flex items-center gap-1.5">
              <span class="inline-block h-0.5 w-5" [style.background-color]="p.color"></span
              >{{ p.label }}
            </span>
          }
          @if (caption()) {
            <span>{{ caption() }}</span>
          }
        </figcaption>
      }
    </figure>
  `,
})
export class FunctionPlot {
  readonly functions = input<readonly PlotFunction[]>([]);
  readonly points = input<readonly PlotPoint[]>([]);
  readonly arrows = input<readonly PlotArrow[]>([]);
  /** Strecken (Dreiecke, Polygonzüge) */
  readonly segments = input<readonly PlotSegment[]>([]);
  /** Vektor einzeichnen: Pfeile von diesem Punkt zu den Griffen bzw. zur Lösung */
  readonly anchor = input<PlotPoint | null>(null);
  readonly xRange = input<readonly [number, number]>([-5, 5]);
  readonly yRange = input<readonly [number, number]>([-5, 5]);
  readonly description = input.required<string>();
  readonly caption = input<string>();
  readonly yLabel = input('f(x)');
  readonly xLabel = input('x');
  readonly interactive = input(false);
  readonly pointPicked = output<PlotPoint>();
  /** Von Lernenden gesetzte Punkte – lassen sich mit Maus/Finger verschieben */
  readonly handles = input<readonly PlotPoint[]>([]);
  readonly handleMoved = output<{ index: number; point: PlotPoint }>();
  /** Deutung der Punkte (Gerade, Intervall) für Griffe und Lösung */
  readonly mode = input<PlotMode>('points');
  /** Richtige Lösung nach der Abgabe (grün eingezeichnet) */
  readonly solution = input<readonly PlotPoint[] | null>(null);
  /** Raster, auf das Punkte einrasten */
  readonly snap = input(0.1);
  /** Eigenes Raster für y (verschieden skalierte Achsen) */
  readonly snapY = input<number | undefined>(undefined);

  protected readonly clipId = `mmp-plot-clip-${++plotIds}`;
  protected readonly dragging = signal<number | null>(null);
  /** Tastatur-Cursor nur zeigen, wenn die Zeichenfläche den Fokus hat */
  protected readonly focused = signal(false);
  private downAt: { x: number; y: number } | null = null;

  protected readonly width = W;
  protected readonly height = H;
  protected readonly pad = PAD;
  private static readonly palette = [
    'var(--color-area-ag)',
    'var(--color-area-an)',
    'var(--color-area-fa)',
    'var(--color-area-ws)',
  ];

  protected sx = (x: number): number => {
    const [a, b] = this.xRange();
    return PAD + ((x - a) / (b - a)) * (W - 2 * PAD);
  };
  protected sy = (y: number): number => {
    const [a, b] = this.yRange();
    return H - PAD - ((y - a) / (b - a)) * (H - 2 * PAD);
  };
  protected readonly axisX = computed(() =>
    this.sx(Math.min(Math.max(0, this.xRange()[0]), this.xRange()[1])),
  );
  protected readonly axisY = computed(() =>
    this.sy(Math.min(Math.max(0, this.yRange()[0]), this.yRange()[1])),
  );

  private ticks(range: readonly [number, number]): number[] {
    const step = niceStep(range[1] - range[0]);
    const out: number[] = [];
    for (let t = Math.ceil(range[0] / step) * step; t <= range[1] + 1e-9; t += step)
      out.push(Number(t.toFixed(10)));
    return out;
  }
  protected readonly xTicks = computed(() => this.ticks(this.xRange()));
  protected readonly yTicks = computed(() => this.ticks(this.yRange()));
  /** Zusätzlicher Platz links, wenn lange y-Beschriftungen links der y-Achse stehen */
  protected readonly extraLeft = computed(() => {
    const longest = Math.max(0, ...this.yTicks().map((t) => this.fmt(t).length));
    return Math.max(0, Math.ceil(longest * 5.2 + 6 - (this.axisX() - 0)));
  });
  private readonly i18n = inject(I18n);
  protected fmt = (n: number): string => this.i18n.number(n, { maximumFractionDigits: 3 });

  protected readonly paths = computed(() => {
    const [a, b] = this.xRange();
    const [ymin, ymax] = this.yRange();
    const margin = (ymax - ymin) * 2;
    const samples = 400;
    return this.functions().map((f, i) => {
      let d = '';
      let pen = false;
      for (let k = 0; k <= samples; k++) {
        const x = a + ((b - a) * k) / samples;
        const y = f.fn(x);
        if (!Number.isFinite(y) || y < ymin - margin || y > ymax + margin) {
          pen = false;
          continue;
        }
        d += `${pen ? 'L' : 'M'}${this.sx(x).toFixed(2)},${this.sy(y).toFixed(2)}`;
        pen = true;
      }
      return {
        d,
        label: f.label,
        color: f.color ?? FunctionPlot.palette[i % 4] ?? 'currentColor',
        dashed: f.dashed ?? false,
      };
    });
  });

  /** Legende: abschnittsweise Funktionen (gleiche Beschriftung) nur einmal */
  protected readonly legend = computed(() => {
    const seen = new Set<string>();
    return this.paths().filter((p) => !seen.has(p.label) && seen.add(p.label));
  });

  /** Schraffierte Flächen zwischen Graph und x-Achse (z. B. Wahrscheinlichkeit als Fläche) */
  protected readonly areas = computed(() =>
    this.functions().flatMap((f, i) => {
      if (!f.fill) return [];
      const [from, to] = f.fill[0] <= f.fill[1] ? f.fill : [f.fill[1], f.fill[0]];
      const [xa, xb] = this.xRange();
      const a = Math.max(from, xa);
      const b = Math.min(to, xb);
      if (!(b > a)) return [];
      const [ymin, ymax] = this.yRange();
      const clamp = (y: number) => Math.min(Math.max(y, ymin), ymax);
      const base = this.sy(clamp(0));
      const n = 200;
      let d = `M${this.sx(a).toFixed(2)},${base.toFixed(2)}`;
      for (let k = 0; k <= n; k++) {
        const x = a + ((b - a) * k) / n;
        const y = f.fn(x);
        d += `L${this.sx(x).toFixed(2)},${this.sy(Number.isFinite(y) ? clamp(y) : 0).toFixed(2)}`;
      }
      d += `L${this.sx(b).toFixed(2)},${base.toFixed(2)}Z`;
      return [{ d, color: f.color ?? FunctionPlot.palette[i % 4] ?? 'currentColor' }];
    }),
  );

  /** Tastatur-Alternative zum Klicken: Cursor per Pfeiltasten im Raster bewegen, Enter setzt den Punkt. */
  protected readonly cursor = signal<PlotPoint>({ x: 0, y: 0 });
  protected onKey(event: KeyboardEvent): void {
    if (!this.interactive()) return;
    const step = Math.max(this.step(), this.snap());
    const { x, y } = this.cursor();
    const moves: Record<string, [number, number]> = {
      ArrowLeft: [-step, 0],
      ArrowRight: [step, 0],
      ArrowUp: [0, Math.max(step, this.snapY() ?? 0)],
      ArrowDown: [0, -Math.max(step, this.snapY() ?? 0)],
    };
    const move = moves[event.key];
    if (move) {
      event.preventDefault();
      this.cursor.set({ x: Number((x + move[0]).toFixed(6)), y: Number((y + move[1]).toFixed(6)) });
    } else if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      this.pointPicked.emit(this.snapPoint(this.cursor()));
    }
  }
  readonly step = input(0.5);

  /** Bildschirmposition → Koordinaten (ungerundet) */
  private toWorld(event: PointerEvent): PlotPoint {
    const svg = event.currentTarget as SVGSVGElement;
    const rect = svg.getBoundingClientRect();
    const extra = this.extraLeft();
    const px = ((event.clientX - rect.left) / rect.width) * (W + extra) - extra;
    const py = ((event.clientY - rect.top) / rect.height) * H;
    const [xa, xb] = this.xRange();
    const [ya, yb] = this.yRange();
    return {
      x: xa + ((px - PAD) / (W - 2 * PAD)) * (xb - xa),
      y: ya + ((H - PAD - py) / (H - 2 * PAD)) * (yb - ya),
    };
  }

  /** Auf das Raster einrasten und in den sichtbaren Bereich legen; Intervalle liegen auf der x-Achse */
  private snapPoint(p: PlotPoint): PlotPoint {
    const step = this.snap() > 0 ? this.snap() : 0.1;
    const stepY = this.snapY() ?? step;
    const round = (v: number, s: number) => Number((Math.round(v / s) * s).toFixed(6));
    const clamp = (v: number, [a, b]: readonly [number, number]) => Math.min(Math.max(v, a), b);
    const x = clamp(round(p.x, step), this.xRange());
    const y =
      this.mode() === 'interval' ? this.baseline() : clamp(round(p.y, stepY), this.yRange());
    return { x, y };
  }

  /** Höhe, auf der Intervallgrenzen liegen (x-Achse, falls sichtbar) */
  private baseline(): number {
    const [a, b] = this.yRange();
    return Math.min(Math.max(0, a), b);
  }

  private hitHandle(event: PointerEvent): number | null {
    const svg = event.currentTarget as SVGSVGElement;
    const rect = svg.getBoundingClientRect();
    const scale = (W + this.extraLeft()) / rect.width;
    // Fingerbreite: ~22 CSS-Pixel um den Griff
    const radius = 22 * scale;
    const p = this.toWorld(event);
    let best: number | null = null;
    let bestD = Infinity;
    this.handles().forEach((h, i) => {
      const d = Math.hypot(this.sx(h.x) - this.sx(p.x), this.sy(h.y) - this.sy(p.y));
      if (d < radius && d < bestD) {
        best = i;
        bestD = d;
      }
    });
    return best;
  }

  protected onPointerDown(event: PointerEvent): void {
    if (!this.interactive()) return;
    const hit = this.hitHandle(event);
    this.downAt = { x: event.clientX, y: event.clientY };
    if (hit !== null) {
      this.dragging.set(hit);
      (event.currentTarget as SVGSVGElement).setPointerCapture?.(event.pointerId);
      event.preventDefault();
    }
  }

  protected onPointerMove(event: PointerEvent): void {
    const index = this.dragging();
    if (index === null) return;
    const point = this.snapPoint(this.toWorld(event));
    const current = this.handles()[index];
    if (current && current.x === point.x && current.y === point.y) return;
    this.handleMoved.emit({ index, point });
  }

  protected onPointerUp(event: PointerEvent): void {
    if (!this.interactive()) return;
    const wasDragging = this.dragging() !== null;
    this.dragging.set(null);
    const start = this.downAt;
    this.downAt = null;
    if (wasDragging || !start) return;
    // Nur kurzes Tippen setzt einen neuen Punkt (kein Wischen)
    if (Math.hypot(event.clientX - start.x, event.clientY - start.y) > 12) return;
    const point = this.snapPoint(this.toWorld(event));
    this.cursor.set(point);
    this.pointPicked.emit(point);
  }

  /** Pfeile mit Spitze; Beschriftung seitlich der Pfeilmitte */
  protected readonly arrowView = computed(() => {
    const anchor = this.anchor();
    const all: (PlotArrow & { color: string })[] = this.arrows().map((a) => ({
      ...a,
      color: 'var(--color-fg)',
    }));
    if (anchor) {
      const from = [anchor.x, anchor.y] as const;
      for (const h of this.handles())
        all.push({ from, to: [h.x, h.y], color: 'var(--color-primary)' });
      for (const p of this.solution() ?? [])
        all.push({ from, to: [p.x, p.y], color: 'var(--color-success)' });
    }
    return all.map((a) => {
      const x1 = this.sx(a.from[0]);
      const y1 = this.sy(a.from[1]);
      const x2 = this.sx(a.to[0]);
      const y2 = this.sy(a.to[1]);
      const len = Math.hypot(x2 - x1, y2 - y1) || 1;
      const ux = (x2 - x1) / len;
      const uy = (y2 - y1) / len;
      const s = 9;
      const bx = x2 - ux * s;
      const by = y2 - uy * s;
      const head = `${x2},${y2} ${bx - uy * s * 0.45},${by + ux * s * 0.45} ${bx + uy * s * 0.45},${by - ux * s * 0.45}`;
      return {
        x1,
        y1,
        bx,
        by,
        head,
        label: a.label,
        color: a.color,
        lx: (x1 + x2) / 2 - uy * 11,
        ly: (y1 + y2) / 2 + ux * 11,
      };
    });
  });

  /** Griffe mit Beschriftung je nach Modus */
  protected readonly handleView = computed(() => {
    const mode = this.mode();
    // Buchstaben, die schon gegebene Punkte tragen (z. B. P im Einheitskreis), nicht doppelt vergeben
    const taken = new Set(this.points().map((p) => p.label));
    const free = [...'PQRSTUVW'].filter((c) => !taken.has(c));
    const names = mode === 'line' ? free.slice(0, 2) : mode === 'interval' ? ['a', 'b'] : [];
    const single = free[0] ?? 'P';
    return this.handles().map((h, i) => ({
      ...h,
      label:
        h.label ??
        names[i] ??
        (this.anchor() ? '' : this.handles().length > 1 ? `${single}${i + 1}` : single),
    }));
  });

  protected readonly solutionPoints = computed(() =>
    this.mode() === 'points' ? (this.solution() ?? []) : [],
  );

  /** Gerade bzw. Bereich zu den Griffen (Lernende) und zur Lösung (grün) */
  protected readonly overlays = computed(() => {
    const out: {
      color: string;
      dashed: boolean;
      lines: { x1: number; y1: number; x2: number; y2: number }[];
      bands: { d: string; edges: number[]; from: number; to: number }[];
    }[] = [];
    const build = (pts: readonly PlotPoint[], color: string, dashed: boolean) => {
      const mode = this.mode();
      if (pts.length < 2 || mode === 'points') return;
      const [p, q] = pts.slice(-2) as [PlotPoint, PlotPoint];
      if (mode === 'line') {
        const line = this.extend(p, q);
        out.push({ color, dashed, lines: line ? [line] : [], bands: [] });
      } else {
        out.push({ color, dashed, lines: [], bands: [this.band(p.x, q.x)] });
      }
    };
    build(this.handles(), 'var(--color-primary)', false);
    const sol = this.solution();
    if (sol) build(sol, 'var(--color-success)', true);
    return out;
  });

  /** Gerade durch p und q bis an den Rand der Zeichenfläche verlängern (in SVG-Koordinaten) */
  private extend(p: PlotPoint, q: PlotPoint) {
    const [x1, y1, x2, y2] = [this.sx(p.x), this.sy(p.y), this.sx(q.x), this.sy(q.y)];
    const dx = x2 - x1;
    const dy = y2 - y1;
    const len = Math.hypot(dx, dy);
    if (len < 1e-6) return null;
    const k = ((W + H) * 2) / len;
    return { x1: x1 - dx * k, y1: y1 - dy * k, x2: x2 + dx * k, y2: y2 + dy * k };
  }

  /** Bereich zwischen zwei x-Werten: heller Streifen über die ganze Höhe (Markierung auf der x-Achse) */
  private band(u: number, v: number) {
    const [a, b] = u <= v ? [u, v] : [v, u];
    const d = `M${this.sx(a)},${PAD}L${this.sx(b)},${PAD}L${this.sx(b)},${H - PAD}L${this.sx(a)},${H - PAD}Z`;
    return { d, edges: [a, b], from: this.sx(a), to: this.sx(b) };
  }
}
