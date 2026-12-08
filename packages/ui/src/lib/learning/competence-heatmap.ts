import { ChangeDetectionStrategy, Component, computed, input, output } from '@angular/core';
import type { AreaCode } from '../base/badge';

export interface HeatmapCell {
  readonly code: string;
  readonly area: AreaCode;
  readonly description: string;
  /** Beherrschung 0–1, `null` = noch nicht geübt */
  readonly mastery: number | null;
}

const level = (m: number | null): { label: string; bg: string; fg: string } =>
  m === null
    ? { label: 'noch nicht geübt', bg: 'var(--color-surface-muted)', fg: 'var(--color-fg-muted)' }
    : m < 0.4
      ? { label: 'Schwäche', bg: 'var(--color-danger-soft)', fg: 'var(--color-danger)' }
      : m < 0.7
        ? { label: 'im Aufbau', bg: 'var(--color-warning-soft)', fg: 'var(--color-warning)' }
        : { label: 'sicher', bg: 'var(--color-success-soft)', fg: 'var(--color-success)' };

/**
 * Kompetenz-Heatmap: eine Kachel pro Grundkompetenz, gruppiert nach Inhaltsbereich.
 * Zustand wird über Farbe **und** Symbol/Text vermittelt (nicht nur Farbe).
 */
@Component({
  selector: 'mmp-competence-heatmap',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="mb-3 flex flex-wrap gap-3 text-xs text-fg-muted" aria-hidden="true">
      <span
        ><span class="mr-1 inline-block size-3 rounded-sm bg-danger-soft align-middle"></span>✗
        Schwäche</span
      >
      <span
        ><span class="mr-1 inline-block size-3 rounded-sm bg-warning-soft align-middle"></span>◐ im
        Aufbau</span
      >
      <span
        ><span class="mr-1 inline-block size-3 rounded-sm bg-success-soft align-middle"></span>✓
        sicher</span
      >
      <span
        ><span class="mr-1 inline-block size-3 rounded-sm bg-surface-muted align-middle"></span>○
        noch nicht geübt</span
      >
    </div>
    @for (group of groups(); track group.area) {
      <section class="mb-4">
        <h3
          class="mb-2 text-sm font-semibold"
          [style.color]="'var(--color-area-' + group.area.toLowerCase() + ')'"
        >
          {{ group.area }}
        </h3>
        <ul class="grid grid-cols-[repeat(auto-fill,minmax(4.5rem,1fr))] gap-1.5">
          @for (cell of group.cells; track cell.code) {
            @let lv = levelOf(cell.mastery);
            <li>
              <button
                type="button"
                class="flex h-14 w-full flex-col items-center justify-center rounded-md border border-transparent text-xs font-medium hover:border-border-strong"
                [style.background-color]="lv.bg"
                [style.color]="lv.fg"
                [attr.aria-label]="
                  cell.code +
                  ': ' +
                  cell.description +
                  ' – ' +
                  lv.label +
                  (cell.mastery !== null ? ' (' + pct(cell.mastery) + ' %)' : '')
                "
                (click)="selectCompetence.emit(cell.code)"
              >
                <span>{{ cell.code }}</span>
                <span aria-hidden="true"
                  >{{ symbol(cell.mastery)
                  }}{{ cell.mastery !== null ? ' ' + pct(cell.mastery) + '%' : '' }}</span
                >
              </button>
            </li>
          }
        </ul>
      </section>
    }
  `,
  host: { class: 'block' },
})
export class CompetenceHeatmap {
  readonly cells = input.required<readonly HeatmapCell[]>();
  readonly selectCompetence = output<string>();
  protected readonly levelOf = level;
  protected pct = (m: number): number => Math.round(m * 100);
  protected symbol = (m: number | null): string =>
    m === null ? '○' : m < 0.4 ? '✗' : m < 0.7 ? '◐' : '✓';
  protected readonly groups = computed(() => {
    const map = new Map<AreaCode, HeatmapCell[]>();
    for (const c of this.cells()) map.set(c.area, [...(map.get(c.area) ?? []), c]);
    return [...map.entries()].map(([area, cells]) => ({ area, cells }));
  });
}
