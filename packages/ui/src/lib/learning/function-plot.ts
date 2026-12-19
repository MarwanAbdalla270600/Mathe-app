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
        class="w-full max-w-xl touch-none select-none rounded-md border border-border bg-surface"
        role="img"
        [attr.aria-label]="description()"
        [attr.tabindex]="interactive() ? 0 : null"
        (click)="onClick($event)"
        (keydown)="onKey($event)"
        [class.cursor-crosshair]="interactive()"
      >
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
        <text [attr.x]="width - pad + 4" [attr.y]="axisY() + 4" class="fill-fg text-[11px] italic">
          x
        </text>
        <text [attr.x]="axisX() + 4" [attr.y]="pad - 6" class="fill-fg text-[11px] italic">
          {{ yLabel() }}
        </text>

        @for (a of areas(); track $index) {
          <path [attr.d]="a.d" [attr.fill]="a.color" fill-opacity="0.22" stroke="none" />
        }
        @for (p of paths(); track p.label) {
          <path
            [attr.d]="p.d"
            fill="none"
            [attr.stroke]="p.color"
            stroke-width="2.2"
            [attr.stroke-dasharray]="p.dashed ? '6 4' : null"
          />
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
        @if (interactive()) {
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
      @if (interactive()) {
        <p class="mt-1 text-xs text-fg-muted" aria-live="polite">
          {{ 'ui.plot.keyboard' | t: { x: fmt(cursor().x), y: fmt(cursor().y) } }}
        </p>
      }
      @if (functions().length > 1 || caption()) {
        <figcaption class="mt-2 flex flex-wrap gap-4 text-sm text-fg-muted">
          @for (p of paths(); track p.label) {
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
  readonly xRange = input<readonly [number, number]>([-5, 5]);
  readonly yRange = input<readonly [number, number]>([-5, 5]);
  readonly description = input.required<string>();
  readonly caption = input<string>();
  readonly yLabel = input('f(x)');
  readonly interactive = input(false);
  readonly pointPicked = output<PlotPoint>();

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
    const step = this.step();
    const { x, y } = this.cursor();
    const moves: Record<string, [number, number]> = {
      ArrowLeft: [-step, 0],
      ArrowRight: [step, 0],
      ArrowUp: [0, step],
      ArrowDown: [0, -step],
    };
    const move = moves[event.key];
    if (move) {
      event.preventDefault();
      this.cursor.set({ x: Number((x + move[0]).toFixed(6)), y: Number((y + move[1]).toFixed(6)) });
    } else if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      this.pointPicked.emit(this.cursor());
    }
  }
  readonly step = input(0.5);

  protected onClick(event: MouseEvent): void {
    if (!this.interactive()) return;
    const svg = event.currentTarget as SVGSVGElement;
    const rect = svg.getBoundingClientRect();
    const extra = this.extraLeft();
    const px = ((event.clientX - rect.left) / rect.width) * (W + extra) - extra;
    const py = ((event.clientY - rect.top) / rect.height) * H;
    const [xa, xb] = this.xRange();
    const [ya, yb] = this.yRange();
    const x = xa + ((px - PAD) / (W - 2 * PAD)) * (xb - xa);
    const y = ya + ((H - PAD - py) / (H - 2 * PAD)) * (yb - ya);
    this.pointPicked.emit({ x: Math.round(x * 10) / 10, y: Math.round(y * 10) / 10 });
  }
}
