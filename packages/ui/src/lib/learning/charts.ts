import { ChangeDetectionStrategy, Component, computed, input, inject } from '@angular/core';
import { I18n } from '../i18n/i18n';

export interface BarDatum {
  readonly label: string;
  readonly value: number;
}

/** Säulendiagramm (z. B. Häufigkeitsverteilungen, Binomialverteilung). */
@Component({
  selector: 'mmp-bar-chart',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <figure>
      <svg
        [attr.viewBox]="'0 0 ' + w + ' ' + h"
        class="w-full max-w-xl"
        role="img"
        [attr.aria-label]="description()"
      >
        <line
          x1="32"
          [attr.x2]="w - 8"
          [attr.y1]="h - 24"
          [attr.y2]="h - 24"
          stroke="var(--color-fg-muted)"
        />
        @for (bar of bars(); track bar.label) {
          <rect
            [attr.x]="bar.x"
            [attr.y]="bar.y"
            [attr.width]="bar.width"
            [attr.height]="bar.height"
            [attr.fill]="color()"
            rx="2"
          />
          <text
            [attr.x]="bar.x + bar.width / 2"
            [attr.y]="h - 10"
            text-anchor="middle"
            class="fill-fg-muted text-[10px]"
          >
            {{ bar.label }}
          </text>
        }
        @for (t of ticks(); track t.value) {
          <text x="28" [attr.y]="t.y + 3" text-anchor="end" class="fill-fg-muted text-[9px]">
            {{ t.text }}
          </text>
          <line
            x1="32"
            [attr.x2]="w - 8"
            [attr.y1]="t.y"
            [attr.y2]="t.y"
            stroke="var(--color-border)"
            stroke-width="0.5"
          />
        }
      </svg>
      @if (caption()) {
        <figcaption class="mt-1 text-sm text-fg-muted">{{ caption() }}</figcaption>
      }
    </figure>
  `,
})
export class BarChart {
  private readonly i18n = inject(I18n);
  readonly data = input.required<readonly BarDatum[]>();
  readonly description = input.required<string>();
  readonly caption = input<string>();
  readonly color = input('var(--color-area-ws)');
  protected readonly w = 480;
  protected readonly h = 240;

  private readonly max = computed(() => Math.max(1e-9, ...this.data().map((d) => d.value)));
  protected readonly bars = computed(() => {
    const n = this.data().length;
    const slot = (this.w - 40) / Math.max(1, n);
    return this.data().map((d, i) => {
      const height = (d.value / this.max()) * (this.h - 40);
      return {
        label: d.label,
        x: 34 + i * slot + slot * 0.15,
        width: slot * 0.7,
        y: this.h - 24 - height,
        height,
      };
    });
  });
  protected readonly ticks = computed(() =>
    [0, 0.5, 1].map((f) => ({
      value: f,
      y: this.h - 24 - f * (this.h - 40),
      text: this.i18n.number(this.max() * f, { maximumFractionDigits: 3 }),
    })),
  );
}

export interface SeriesPoint {
  readonly date: string;
  readonly value: number;
}

/** Liniendiagramm für Verläufe (Fortschritt, Punkte in Simulationen). Werte 0–1. */
@Component({
  selector: 'mmp-progress-chart',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <svg
      [attr.viewBox]="'0 0 ' + w + ' ' + h"
      class="w-full"
      role="img"
      [attr.aria-label]="description()"
    >
      @for (g of [0, 0.25, 0.5, 0.75, 1]; track g) {
        <line
          x1="30"
          [attr.x2]="w - 6"
          [attr.y1]="y(g)"
          [attr.y2]="y(g)"
          stroke="var(--color-border)"
          stroke-width="0.5"
        />
        <text x="26" [attr.y]="y(g) + 3" text-anchor="end" class="fill-fg-muted text-[9px]">
          {{ g * 100 }}%
        </text>
      }
      <path
        [attr.d]="path()"
        fill="none"
        stroke="var(--color-primary)"
        stroke-width="2.5"
        stroke-linejoin="round"
      />
      @for (p of coords(); track $index) {
        <circle [attr.cx]="p.x" [attr.cy]="p.y" r="3" fill="var(--color-primary)">
          <title>{{ p.title }}</title>
        </circle>
      }
    </svg>
  `,
  host: { class: 'block' },
})
export class ProgressChart {
  private readonly i18n = inject(I18n);
  readonly series = input.required<readonly SeriesPoint[]>();
  readonly description = input.required<string>();
  protected readonly w = 480;
  protected readonly h = 180;
  protected y = (v: number): number => 10 + (1 - v) * (this.h - 30);
  protected readonly coords = computed(() => {
    const s = this.series();
    const step = s.length > 1 ? (this.w - 40) / (s.length - 1) : 0;
    return s.map((p, i) => ({
      x: 34 + i * step,
      y: this.y(Math.max(0, Math.min(1, p.value))),
      title: `${this.i18n.date(p.date)}: ${Math.round(p.value * 100)} %`,
    }));
  });
  protected readonly path = computed(() =>
    this.coords()
      .map((p, i) => `${i ? 'L' : 'M'}${p.x.toFixed(1)},${p.y.toFixed(1)}`)
      .join(''),
  );
}

/** Wertetabelle (z. B. für Funktionen oder Häufigkeiten). Zahlen rechtsbündig, Dezimalkomma. */
@Component({
  selector: 'mmp-data-table',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="overflow-x-auto">
      <table class="border-collapse text-sm">
        @if (caption()) {
          <caption class="mb-1 text-left text-fg-muted">
            {{
              caption()
            }}
          </caption>
        }
        <thead>
          <tr>
            @for (c of columns(); track c) {
              <th
                scope="col"
                class="border border-border bg-surface-muted px-3 py-1.5 text-right font-semibold"
              >
                {{ c }}
              </th>
            }
          </tr>
        </thead>
        <tbody>
          @for (row of rows(); track $index) {
            <tr>
              @for (cell of row; track $index) {
                <td class="border border-border px-3 py-1.5 text-right tabular-nums">
                  {{ format(cell) }}
                </td>
              }
            </tr>
          }
        </tbody>
      </table>
    </div>
  `,
})
export class DataTable {
  private readonly i18n = inject(I18n);
  readonly columns = input.required<readonly string[]>();
  readonly rows = input.required<readonly (readonly (string | number)[])[]>();
  readonly caption = input<string>();
  protected format = (v: string | number): string =>
    typeof v === 'number' ? v.toLocaleString(this.i18n.locale(), { maximumFractionDigits: 4 }) : v;
}
