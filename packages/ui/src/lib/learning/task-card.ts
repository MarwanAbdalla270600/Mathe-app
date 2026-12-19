import { ChangeDetectionStrategy, Component, computed, input } from '@angular/core';
import { AreaBadge, type AreaCode, Badge } from '../base/badge';

const AID_LABELS: Record<string, string> = {
  FORMELSAMMLUNG: 'Formelsammlung',
  GEOGEBRA: 'GeoGebra',
  TI_NSPIRE: 'TI-Nspire',
  TABELLENKALKULATION: 'Tabellenkalkulation',
  TASCHENRECHNER: 'Taschenrechner',
};

/** Rahmen einer Aufgabe: Kopf mit Bereich, Grundkompetenzen, Niveau, Zeit und Hilfsmitteln. */
@Component({
  selector: 'mmp-task-card',
  imports: [AreaBadge, Badge],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <header class="flex flex-wrap items-center gap-2 border-b border-border pb-3">
      <mmp-area-badge [code]="area()" />
      @for (c of competences(); track c) {
        <mmp-badge tone="neutral">{{ c }}</mmp-badge>
      }
      <span class="ml-auto flex items-center gap-3 text-sm text-fg-muted">
        <span role="img" [attr.aria-label]="'Schwierigkeit ' + difficulty() + ' von 5'">
          <span aria-hidden="true">{{ dots() }}</span>
        </span>
        <span>≈ {{ minutes() }} min</span>
      </span>
    </header>
    <div
      [attr.role]="'heading'"
      [attr.aria-level]="headingLevel()"
      class="mt-3 text-lg font-semibold"
    >
      {{ heading() }}
    </div>
    @if (aids().length) {
      <p class="mt-1 text-sm text-fg-muted">Erlaubte Hilfsmittel: {{ aidLabels() }}</p>
    }
    <div class="mt-4"><ng-content /></div>
    <footer class="mt-4 flex flex-wrap items-center gap-2">
      <ng-content select="[taskActions]" />
    </footer>
  `,
  host: {
    class:
      'block rounded-xl border border-border bg-surface p-4 shadow-[var(--shadow-card)] sm:p-6',
  },
})
export class TaskCard {
  readonly heading = input.required<string>();
  readonly area = input.required<AreaCode>();
  readonly competences = input<readonly string[]>([]);
  readonly difficulty = input(1);
  readonly minutes = input(5);
  readonly aids = input<readonly string[]>([]);
  readonly headingLevel = input(1);
  protected readonly dots = computed(
    () => '●'.repeat(this.difficulty()) + '○'.repeat(5 - this.difficulty()),
  );
  protected readonly aidLabels = computed(() =>
    this.aids()
      .map((a) => AID_LABELS[a] ?? a)
      .join(', '),
  );
}
