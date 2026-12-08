import {
  ChangeDetectionStrategy,
  Component,
  TemplateRef,
  contentChildren,
  input,
  model,
  viewChild,
} from '@angular/core';
import { NgTemplateOutlet } from '@angular/common';
import { uniqueId } from '../util/cx';

@Component({
  selector: 'mmp-tab',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: '<ng-template><ng-content /></ng-template>',
})
export class Tab {
  readonly label = input.required<string>();
  readonly content = viewChild.required(TemplateRef);
}

/** Registerkarten nach WAI-ARIA-Muster: Pfeiltasten wechseln, Pos1/Ende springen. */
@Component({
  selector: 'mmp-tabs',
  imports: [NgTemplateOutlet],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <!-- Tastatur-Ereignisse der fokussierbaren Tabs werden am Container gebündelt. -->
    <!-- eslint-disable-next-line @angular-eslint/template/interactive-supports-focus -->
    <div
      role="tablist"
      [attr.aria-label]="label()"
      class="flex gap-1 border-b border-border"
      (keydown)="onKey($event)"
    >
      @for (tab of tabs(); track $index) {
        <button
          type="button"
          role="tab"
          [id]="id + '-tab-' + $index"
          [attr.aria-selected]="$index === selected()"
          [attr.aria-controls]="id + '-panel-' + $index"
          [tabIndex]="$index === selected() ? 0 : -1"
          (click)="selected.set($index)"
          class="-mb-px border-b-2 px-4 py-2 text-sm font-medium transition-colors"
          [class]="
            $index === selected()
              ? 'border-primary text-primary'
              : 'border-transparent text-fg-muted hover:text-fg'
          "
        >
          {{ tab.label() }}
        </button>
      }
    </div>
    @for (tab of tabs(); track $index) {
      @if ($index === selected()) {
        <div
          role="tabpanel"
          [id]="id + '-panel-' + $index"
          [attr.aria-labelledby]="id + '-tab-' + $index"
          tabindex="0"
          class="pt-4"
        >
          <ng-container [ngTemplateOutlet]="tab.content()" />
        </div>
      }
    }
  `,
})
export class Tabs {
  readonly label = input.required<string>();
  readonly selected = model(0);
  protected readonly tabs = contentChildren(Tab);
  protected readonly id = uniqueId('mmp-tabs');

  protected onKey(event: KeyboardEvent): void {
    const count = this.tabs().length;
    const moves: Record<string, number> = { ArrowRight: 1, ArrowLeft: -1 };
    let next: number | null = null;
    if (event.key in moves) next = (this.selected() + (moves[event.key] ?? 0) + count) % count;
    if (event.key === 'Home') next = 0;
    if (event.key === 'End') next = count - 1;
    if (next === null) return;
    event.preventDefault();
    this.selected.set(next);
    (event.currentTarget as HTMLElement).querySelectorAll<HTMLElement>('[role=tab]')[next]?.focus();
  }
}
