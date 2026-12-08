import { ChangeDetectionStrategy, Component, input } from '@angular/core';

/** Platzhalter während des Ladens. Für Screenreader gibt es stattdessen einen Lade-Status am Container. */
@Component({
  selector: 'mmp-skeleton',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: '',
  host: {
    class: 'block animate-pulse rounded-md bg-surface-muted',
    'aria-hidden': 'true',
    '[style.height]': 'height()',
    '[style.width]': 'width()',
  },
})
export class Skeleton {
  readonly height = input('1rem');
  readonly width = input('100%');
}

/** Leerer Zustand mit Erklärung und nächster sinnvoller Aktion. */
@Component({
  selector: 'mmp-empty-state',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div
      class="mx-auto mb-3 flex size-12 items-center justify-center rounded-full bg-primary-soft text-2xl text-primary"
      aria-hidden="true"
    >
      {{ icon() }}
    </div>
    <p class="text-lg font-semibold">{{ heading() }}</p>
    <p class="mx-auto mt-1 max-w-prose text-fg-muted"><ng-content /></p>
    <div class="mt-4 flex justify-center gap-2"><ng-content select="[emptyActions]" /></div>
  `,
  host: { class: 'block rounded-lg border border-dashed border-border-strong p-8 text-center' },
})
export class EmptyState {
  readonly heading = input.required<string>();
  readonly icon = input('∑');
}
