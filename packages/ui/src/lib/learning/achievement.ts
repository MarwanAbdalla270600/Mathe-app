import { ChangeDetectionStrategy, Component, input } from '@angular/core';

/** Abzeichen – dezent; noch nicht erreichte Abzeichen erscheinen ausgegraut mit Ziel. */
@Component({
  selector: 'mmp-achievement',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div
      class="flex size-12 shrink-0 items-center justify-center rounded-full text-2xl"
      [class]="earned() ? 'bg-primary-soft' : 'bg-surface-muted grayscale opacity-60'"
      aria-hidden="true"
    >
      {{ icon() }}
    </div>
    <div>
      <p class="font-semibold">{{ heading() }}</p>
      <p class="text-sm text-fg-muted">{{ description() }}</p>
      <p class="sr-only">{{ earned() ? 'Erreicht' : 'Noch nicht erreicht' }}</p>
    </div>
  `,
  host: { class: 'flex items-center gap-3' },
})
export class Achievement {
  readonly heading = input.required<string>();
  readonly description = input.required<string>();
  readonly icon = input('🏅');
  readonly earned = input(false);
}
