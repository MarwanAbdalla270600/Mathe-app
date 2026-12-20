import {
  ChangeDetectionStrategy,
  Component,
  type ElementRef,
  effect,
  input,
  model,
  output,
  viewChild,
} from '@angular/core';
import { uniqueId } from '../util/cx';

/**
 * Modaler Dialog auf Basis des nativen `<dialog>` (Fokusfalle, Esc und Inert-Hintergrund vom Browser).
 * Für Bestätigungen kritischer Aktionen (Prüfung abgeben, Konto löschen) immer einen Dialog verwenden.
 */
@Component({
  selector: 'mmp-dialog',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <!-- Klick auf den Hintergrund ist eine Maus-Abkürzung; Tastatur schließt über Esc (nativ). -->
    <!-- eslint-disable-next-line @angular-eslint/template/click-events-have-key-events, @angular-eslint/template/interactive-supports-focus -->
    <dialog
      #dialog
      [attr.aria-labelledby]="id"
      (close)="onClose()"
      (click)="onBackdrop($event)"
      class="m-auto rounded-xl border border-border bg-surface p-0 text-fg shadow-[var(--shadow-raised)] backdrop:bg-black/50"
      [class]="wide() ? 'w-[min(64rem,calc(100vw-2rem))]' : 'w-[min(32rem,calc(100vw-2rem))]'"
    >
      <div class="p-5">
        <h2 [id]="id" class="text-lg font-semibold">{{ heading() }}</h2>
        <div class="mt-3 text-fg-muted"><ng-content /></div>
        <div class="mt-5 flex flex-wrap justify-end gap-2">
          <ng-content select="[dialogActions]" />
        </div>
      </div>
    </dialog>
  `,
})
export class Dialog {
  readonly heading = input.required<string>();
  /** Breiter Dialog, z. B. für eingebettete Dokumente */
  readonly wide = input(false);
  readonly open = model(false);
  readonly closed = output<void>();
  protected readonly id = uniqueId('mmp-dialog');
  private readonly dialog = viewChild.required<ElementRef<HTMLDialogElement>>('dialog');

  constructor() {
    effect(() => {
      const el = this.dialog().nativeElement;
      if (this.open() && !el.open) el.showModal();
      if (!this.open() && el.open) el.close();
    });
  }

  protected onClose(): void {
    this.open.set(false);
    this.closed.emit();
  }

  protected onBackdrop(event: MouseEvent): void {
    if (event.target === this.dialog().nativeElement) this.open.set(false);
  }
}
