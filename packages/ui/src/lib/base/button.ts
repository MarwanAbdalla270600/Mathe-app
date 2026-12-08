import { ChangeDetectionStrategy, Component, computed, input } from '@angular/core';
import { cx } from '../util/cx';

export type ButtonVariant = 'primary' | 'secondary' | 'ghost' | 'danger';
export type ButtonSize = 'sm' | 'md' | 'lg';

const VARIANTS: Record<ButtonVariant, string> = {
  primary: 'bg-primary text-primary-fg hover:bg-primary-hover',
  secondary: 'bg-surface text-fg border border-border-strong hover:bg-surface-muted',
  ghost: 'text-primary hover:bg-primary-soft',
  danger: 'bg-danger text-white hover:opacity-90',
};
const SIZES: Record<ButtonSize, string> = {
  sm: 'h-8 px-3 text-sm gap-1.5',
  md: 'h-10 px-4 text-base gap-2',
  lg: 'h-12 px-6 text-lg gap-2',
};

/**
 * Schaltfläche. Immer auf einem nativen `<button>` oder `<a>` verwenden – nie auf `<div>`.
 * Während `loading` bleibt der Button fokussierbar, ist aber `aria-disabled`.
 */
@Component({
  // Attribut-Selektor, damit das native <button>/<a> erhalten bleibt (Barrierefreiheit).
  // eslint-disable-next-line @angular-eslint/component-selector
  selector: 'button[mmpButton], a[mmpButton]',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @if (loading()) {
      <span
        class="size-4 animate-spin rounded-full border-2 border-current border-t-transparent"
        aria-hidden="true"
      ></span>
    }
    <ng-content />
  `,
  host: {
    '[class]': 'classes()',
    '[attr.aria-disabled]': 'loading() || null',
    '[attr.aria-busy]': 'loading() || null',
  },
})
export class Button {
  readonly variant = input<ButtonVariant>('primary');
  readonly size = input<ButtonSize>('md');
  readonly loading = input(false);
  readonly block = input(false);

  protected readonly classes = computed(() =>
    cx(
      'inline-flex items-center justify-center rounded-md font-medium transition-colors duration-[--duration-fast]',
      'disabled:cursor-not-allowed disabled:opacity-50 aria-disabled:cursor-wait',
      VARIANTS[this.variant()],
      SIZES[this.size()],
      this.block() && 'w-full',
    ),
  );
}
