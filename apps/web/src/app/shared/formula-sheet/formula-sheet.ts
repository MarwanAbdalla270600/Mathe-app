import { ChangeDetectionStrategy, Component, signal } from '@angular/core';
import { Button, Dialog, TranslatePipe } from '@mmp/ui';

/** Offizielle Formelsammlung (BMBWF, Stand 1. Dezember 2022) – unverändert als PDF ausgeliefert. */
export const FORMULA_SHEET_URL = '/formelsammlung/srdp-formelsammlung-mathematik-2022-12-01.pdf';
export const FORMULA_SHEET_PAGES = 24;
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
        <!-- Seiten als Bilder: PDFs in iframes zeigen Android gar nicht und iOS nur Seite 1 -->
        <div
          class="h-[70dvh] space-y-3 overflow-y-auto rounded-md border border-border bg-surface-muted p-2 outline-none focus-visible:ring-2 focus-visible:ring-primary"
          tabindex="0"
          [attr.aria-label]="'formula.heading' | t"
        >
          @for (n of pages; track n) {
            <img
              [src]="pageUrl(n)"
              [alt]="('formula.heading' | t) + ' – ' + n + '/' + pages.length"
              width="1191"
              height="1684"
              loading="lazy"
              decoding="async"
              class="mx-auto block h-auto w-full max-w-3xl bg-white shadow-sm"
            />
          }
        </div>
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
  /** Seitenbilder (WebP, 2-fach gerendert aus dem PDF mit PyMuPDF) unter /formelsammlung/seiten/ */
  protected readonly pages = Array.from({ length: FORMULA_SHEET_PAGES }, (_, i) => i + 1);
  protected pageUrl(n: number): string {
    return `/formelsammlung/seiten/s${n}.webp`;
  }
  protected readonly source = FORMULA_SHEET_SOURCE;
}
