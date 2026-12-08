import { ChangeDetectionStrategy, Component, input } from '@angular/core';

/** Fläche zum Gruppieren von Inhalten. `heading` erzeugt eine echte Überschrift (Ebene über `level`). */
@Component({
  selector: 'mmp-card',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (heading()) {
      <div class="mb-3 flex items-start justify-between gap-3">
        <div [attr.role]="'heading'" [attr.aria-level]="level()" class="text-lg font-semibold">
          {{ heading() }}
        </div>
        <ng-content select="[cardActions]" />
      </div>
    }
    <ng-content />
  `,
  host: {
    class:
      'block rounded-lg border border-border bg-surface p-4 shadow-[var(--shadow-card)] sm:p-5',
  },
})
export class Card {
  readonly heading = input<string>();
  readonly level = input(2);
}
