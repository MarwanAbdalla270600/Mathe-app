import { ChangeDetectionStrategy, Component, computed, inject, input } from '@angular/core';
import { DomSanitizer, type SafeHtml } from '@angular/platform-browser';
import { renderMarkdownWithMath, renderTex } from './markdown';

/** Fließtext mit Formeln (Aufgabenstellungen, Erklärungen, Lösungswege). */
@Component({
  selector: 'mmp-markdown',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: '',
  host: { class: 'mmp-prose block', '[innerHTML]': 'html()' },
})
export class MarkdownMath {
  readonly content = input.required<string>();
  private readonly sanitizer = inject(DomSanitizer);
  protected readonly html = computed<SafeHtml>(() =>
    this.sanitizer.bypassSecurityTrustHtml(renderMarkdownWithMath(this.content())),
  );
}

/** Einzelne Formel. */
@Component({
  selector: 'mmp-math',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: '',
  host: { '[innerHTML]': 'html()', '[class.block]': 'display()' },
})
export class MathFormula {
  readonly tex = input.required<string>();
  readonly display = input(false);
  private readonly sanitizer = inject(DomSanitizer);
  protected readonly html = computed<SafeHtml>(() =>
    this.sanitizer.bypassSecurityTrustHtml(renderTex(this.tex(), this.display())),
  );
}
