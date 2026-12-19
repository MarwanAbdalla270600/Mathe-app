import { ChangeDetectionStrategy, Component, computed, input, inject } from '@angular/core';
import { AreaBadge, type AreaCode, Badge } from '../base/badge';
import { TranslatePipe, I18n } from '../i18n/i18n';

const AID_LABELS: Record<string, string> = {
  FORMELSAMMLUNG: 'ui.aids.FORMELSAMMLUNG',
  GEOGEBRA: 'ui.aids.GEOGEBRA',
  TI_NSPIRE: 'ui.aids.TI_NSPIRE',
  TABELLENKALKULATION: 'ui.aids.TABELLENKALKULATION',
  TASCHENRECHNER: 'ui.aids.TASCHENRECHNER',
};

/** Rahmen einer Aufgabe: Kopf mit Bereich, Grundkompetenzen, Niveau, Zeit und Hilfsmitteln. */
@Component({
  selector: 'mmp-task-card',
  imports: [TranslatePipe, AreaBadge, Badge],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <header class="flex flex-wrap items-center gap-2 border-b border-border pb-3">
      <mmp-area-badge [code]="area()" />
      @for (c of competences(); track c) {
        <mmp-badge tone="neutral">{{ c }}</mmp-badge>
      }
      <span class="ml-auto flex items-center gap-3 text-sm text-fg-muted">
        <span role="img" [attr.aria-label]="'ui.difficulty' | t: { n: difficulty() }">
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
      <p class="mt-1 text-sm text-fg-muted">{{ 'ui.aids.allowed' | t: { list: aidLabels() } }}</p>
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
  protected readonly i18n = inject(I18n);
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
      .map((a) => (AID_LABELS[a] ? this.i18n.t(AID_LABELS[a]) : a))
      .join(', '),
  );
}
