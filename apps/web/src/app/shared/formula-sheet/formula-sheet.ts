import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { DomSanitizer } from '@angular/platform-browser';
import { Button, Dialog, TranslatePipe } from '@mmp/ui';

/** Offizielle Formelsammlung (BMBWF, Stand 1. Dezember 2022) – unverändert als PDF ausgeliefert. */
export const FORMULA_SHEET_URL = '/formelsammlung/srdp-formelsammlung-mathematik-2022-12-01.pdf';
export const FORMULA_SHEET_SOURCE = 'https://www.matura.gv.at/srdp/mathematik';

/** Knopf, der jederzeit die offizielle Formelsammlung zeigt (eingebettet oder in neuem Tab). */
@Component({
  selector: 'mmp-formula-sheet',
  imports: [TranslatePipe, Button, Dialog],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <button
      type="button"
      class="inline-flex h-9 min-w-9 shrink-0 items-center justify-center gap-1.5 rounded-md px-2 text-sm font-medium text-fg-muted hover:bg-surface-muted hover:text-fg sm:px-3"
      [attr.title]="'formula.open' | t"
      (click)="open.set(true)"
    >
      <span aria-hidden="true" class="font-serif text-base leading-none">Σ</span>
      <span class="sr-only whitespace-nowrap xl:not-sr-only">{{ 'formula.button' | t }}</span>
    </button>
    <mmp-dialog [heading]="'formula.heading' | t" [wide]="true" [(open)]="open">
      @if (open()) {
        <iframe
          [src]="frameUrl"
          [title]="'formula.heading' | t"
          class="h-[70dvh] w-full rounded-md border border-border bg-white"
        ></iframe>
      }
      <p class="mt-2 text-xs">
        {{ 'formula.source' | t }}
        <a [href]="source" target="_blank" rel="noopener" class="underline">matura.gv.at</a>
      </p>
      <ng-container dialogActions>
        <a mmpButton variant="secondary" [href]="url" target="_blank" rel="noopener">
          {{ 'formula.newTab' | t }}
        </a>
        <button mmpButton (click)="open.set(false)">{{ 'formula.close' | t }}</button>
      </ng-container>
    </mmp-dialog>
  `,
})
export class FormulaSheet {
  protected readonly open = signal(false);
  protected readonly url = FORMULA_SHEET_URL;
  // Fester, eigener Pfad – keine Nutzereingabe
  protected readonly frameUrl =
    inject(DomSanitizer).bypassSecurityTrustResourceUrl(FORMULA_SHEET_URL);
  protected readonly source = FORMULA_SHEET_SOURCE;
}
