import { ChangeDetectionStrategy, Component, computed, input } from '@angular/core';
import { cx } from '../util/cx';

export type BadgeTone = 'neutral' | 'primary' | 'success' | 'warning' | 'danger';
const TONES: Record<BadgeTone, string> = {
  neutral: 'bg-surface-muted text-fg-muted',
  primary: 'bg-primary-soft text-primary',
  success: 'bg-success-soft text-success',
  warning: 'bg-warning-soft text-warning',
  danger: 'bg-danger-soft text-danger',
};

@Component({
  selector: 'mmp-badge',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: '<ng-content />',
  host: { '[class]': 'classes()' },
})
export class Badge {
  readonly tone = input<BadgeTone>('neutral');
  protected readonly classes = computed(() =>
    cx(
      'inline-flex items-center gap-1 rounded-full px-2.5 py-0.5 text-xs font-medium',
      TONES[this.tone()],
    ),
  );
}

export type AreaCode = 'AG' | 'FA' | 'AN' | 'WS' | 'BHS' | 'SEK1';

/** Kennzeichnung eines Inhaltsbereichs: Farbe **und** Kürzel (Farbe allein trägt keine Information). */
@Component({
  selector: 'mmp-area-badge',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `{{ text() ?? code() }}`,
  host: {
    class: 'inline-flex items-center rounded px-2 py-0.5 text-xs font-semibold text-white',
    '[style.background-color]': '"var(--color-area-" + code().toLowerCase() + ")"',
    '[attr.title]': 'label()',
  },
})
export class AreaBadge {
  /** Bereichsfamilie – bestimmt die Farbe */
  readonly code = input.required<AreaCode>();
  /** Angezeigtes Kürzel, falls genauer als die Familie (z. B. „A3“ oder „S1-G“) */
  readonly text = input<string>();
  readonly label = input<string>();
}
