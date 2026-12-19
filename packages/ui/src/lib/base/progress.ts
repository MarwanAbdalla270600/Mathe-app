import { ChangeDetectionStrategy, Component, computed, input } from '@angular/core';
import { TranslatePipe } from '../i18n/i18n';

/** Fortschrittsbalken (0–1). `label` ist Pflicht, damit Screenreader wissen, *was* fortschreitet. */
@Component({
  selector: 'mmp-progress-bar',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="flex items-baseline justify-between text-sm">
      <span [class.sr-only]="hideLabel()">{{ label() }}</span>
      @if (showValue()) {
        <span class="tabular-nums text-fg-muted">{{ percent() }} %</span>
      }
    </div>
    <div
      role="progressbar"
      [attr.aria-label]="label()"
      aria-valuemin="0"
      aria-valuemax="100"
      [attr.aria-valuenow]="percent()"
      class="mt-1 h-2 overflow-hidden rounded-full bg-surface-muted"
    >
      <div
        class="h-full rounded-full transition-[width] duration-500"
        [style.width.%]="percent()"
        [style.background-color]="color()"
      ></div>
    </div>
  `,
  host: { class: 'block' },
})
export class ProgressBar {
  /** Anteil von 0 bis 1 (nicht Prozent) */
  readonly value = input.required<number>();
  readonly label = input.required<string>();
  readonly hideLabel = input(false);
  readonly showValue = input(true);
  readonly color = input('var(--color-primary)');
  protected readonly percent = computed(() =>
    Math.round(Math.min(1, Math.max(0, this.value())) * 100),
  );
}

/** Kreisförmige Fortschrittsanzeige, z. B. für die Matura-Bereitschaft. */
@Component({
  selector: 'mmp-progress-ring',
  imports: [TranslatePipe],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <svg
      [attr.width]="size()"
      [attr.height]="size()"
      viewBox="0 0 100 100"
      role="img"
      [attr.aria-label]="label() + ': ' + ('ui.percent' | t: { value: percent() })"
    >
      <circle
        cx="50"
        cy="50"
        r="42"
        fill="none"
        stroke="var(--color-surface-muted)"
        stroke-width="10"
      />
      <circle
        cx="50"
        cy="50"
        r="42"
        fill="none"
        [attr.stroke]="color()"
        stroke-width="10"
        stroke-linecap="round"
        [attr.stroke-dasharray]="circumference"
        [attr.stroke-dashoffset]="offset()"
        transform="rotate(-90 50 50)"
        class="transition-[stroke-dashoffset] duration-700"
      />
      <text
        x="50"
        y="50"
        text-anchor="middle"
        dominant-baseline="central"
        class="fill-fg text-[1.4rem] font-semibold"
      >
        {{ percent() }}%
      </text>
    </svg>
  `,
  host: { class: 'inline-block' },
})
export class ProgressRing {
  /** Anteil von 0 bis 1 (nicht Prozent) */
  readonly value = input.required<number>();
  readonly label = input.required<string>();
  readonly size = input(120);
  readonly color = input('var(--color-primary)');
  protected readonly circumference = 2 * Math.PI * 42;
  protected readonly percent = computed(() =>
    Math.round(Math.min(1, Math.max(0, this.value())) * 100),
  );
  protected readonly offset = computed(() => this.circumference * (1 - this.percent() / 100));
}
