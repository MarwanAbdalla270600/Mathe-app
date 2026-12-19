import { ChangeDetectionStrategy, Component, input, model } from '@angular/core';
import { markdownToPlainText } from './markdown';
import { MarkdownMath } from './math-render';
import { type ChoiceOption, type OptionFeedback, feedbackClass } from './answer-feedback';
import { uniqueId } from '../util/cx';
import { TranslatePipe } from '../i18n/i18n';

export interface Gap {
  readonly id: string;
  readonly options: readonly ChoiceOption[];
}

/**
 * Lückentext (SRDP „Satzergänzung“): Der Satz steht in der Aufgabenstellung mit (1) und (2);
 * pro Lücke wird genau eine Option gewählt.
 */
@Component({
  selector: 'mmp-gap-fill',
  imports: [TranslatePipe, MarkdownMath],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="grid gap-4 sm:grid-cols-2">
      @for (gap of gaps(); track gap.id; let gi = $index) {
        <fieldset class="rounded-md border border-border p-3">
          <legend class="px-1 text-sm font-semibold">{{ 'ui.gap' | t: { n: gi + 1 } }}</legend>
          <div class="space-y-2">
            @for (option of gap.options; track option.id) {
              @let fb = feedback()?.[gap.id + ':' + option.id] ?? null;
              <label
                class="flex cursor-pointer items-start gap-3 rounded-md border p-2"
                [class]="optionClass(fb)"
              >
                <input
                  type="radio"
                  [name]="name + '-' + gap.id"
                  [checked]="selected()[gap.id] === option.id"
                  [disabled]="disabled()"
                  [attr.aria-label]="plain(option.text)"
                  (change)="choose(gap.id, option.id)"
                  class="mt-1 size-5 shrink-0 accent-[var(--color-primary)]"
                />
                <mmp-markdown [content]="option.text" />
              </label>
            }
          </div>
        </fieldset>
      }
    </div>
  `,
})
export class GapFill {
  /** Klartext als zugänglicher Name (MathML zählt in Chrome nicht zum Namen) */
  protected readonly plain = markdownToPlainText;
  readonly gaps = input.required<readonly Gap[]>();
  readonly disabled = input(false);
  /** Schlüssel `gapId:optionId` */
  readonly feedback = input<Readonly<Record<string, OptionFeedback>> | null>(null);
  readonly selected = model<Readonly<Record<string, string>>>({});
  protected readonly name = uniqueId('mmp-gap');
  protected readonly optionClass = feedbackClass;

  protected choose(gapId: string, optionId: string): void {
    this.selected.set({ ...this.selected(), [gapId]: optionId });
  }
}
