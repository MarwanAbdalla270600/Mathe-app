import { Directive, ElementRef, type OnDestroy, Renderer2, inject, input } from '@angular/core';
import { uniqueId } from '../util/cx';

/**
 * Ergänzender Kurztext bei Hover **und** Tastaturfokus. Nie für unverzichtbare Informationen
 * verwenden (auf Touch-Geräten nicht zuverlässig sichtbar).
 */
@Directive({
  selector: '[mmpTooltip]',
  host: {
    '(mouseenter)': 'show()',
    '(focusin)': 'show()',
    '(mouseleave)': 'hide()',
    '(focusout)': 'hide()',
    '(keydown.escape)': 'hide()',
    '[attr.aria-describedby]': 'id',
  },
})
export class Tooltip implements OnDestroy {
  readonly mmpTooltip = input.required<string>();
  protected readonly id = uniqueId('mmp-tooltip');
  private readonly host = inject<ElementRef<HTMLElement>>(ElementRef);
  private readonly renderer = inject(Renderer2);
  private el: HTMLElement | null = null;

  protected show(): void {
    if (this.el) return;
    const el = this.renderer.createElement('div') as HTMLElement;
    el.id = this.id;
    el.setAttribute('role', 'tooltip');
    el.textContent = this.mmpTooltip();
    el.className =
      'fixed z-50 max-w-xs rounded-md bg-ink-900 px-2 py-1 text-xs text-white shadow-[var(--shadow-raised)] animate-fade-in pointer-events-none';
    document.body.appendChild(el);
    const rect = this.host.nativeElement.getBoundingClientRect();
    el.style.left = `${Math.max(8, rect.left + rect.width / 2 - el.offsetWidth / 2)}px`;
    el.style.top = `${rect.top - el.offsetHeight - 6}px`;
    this.el = el;
  }

  protected hide(): void {
    this.el?.remove();
    this.el = null;
  }

  ngOnDestroy(): void {
    this.hide();
  }
}
