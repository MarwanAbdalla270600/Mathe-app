import { ChangeDetectionStrategy, Component, computed, input, model, inject } from '@angular/core';
import { markdownToPlainText } from './markdown';
import { MarkdownMath } from './math-render';
import {
  type ChoiceOption,
  type OptionFeedback,
  feedbackClass,
  feedbackLabel,
} from './answer-feedback';
import { uniqueId } from '../util/cx';
import { TranslatePipe, I18n } from '../i18n/i18n';

/**
 * Multiple Choice im SRDP-Format („1 aus 6“ = Radio-Buttons, „2 aus 5“ = Checkboxen).
 * Bei `select > 1` lassen sich nicht mehr als `select` Optionen ankreuzen.
 */
@Component({
  selector: 'mmp-multiple-choice',
  imports: [TranslatePipe, MarkdownMath],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <fieldset>
      <!-- Die sichtbare Arbeitsanweisung steht im Aufgabentext; hier nur für Screenreader -->
      <legend class="sr-only">
        {{
          select() === 1
            ? 'Kreuzen Sie die zutreffende Aussage an.'
            : 'Kreuzen Sie die ' + selectWord() + ' zutreffenden Aussagen an.'
        }}
        {{ 'ui.mc.selected' | t: { count: selected().length, total: select() } }}
      </legend>
      <ul class="space-y-2">
        @for (option of options(); track option.id) {
          @let fb = feedback()?.[option.id] ?? null;
          <li>
            <label
              class="flex cursor-pointer items-start gap-3 rounded-md border p-3 transition-colors"
              [class]="optionClass(fb)"
            >
              <input
                [type]="select() === 1 ? 'radio' : 'checkbox'"
                [name]="name"
                [checked]="selected().includes(option.id)"
                [disabled]="
                  disabled() ||
                  (!selected().includes(option.id) && select() > 1 && selected().length >= select())
                "
                [attr.aria-label]="optionLabel(option.text, fb)"
                (change)="toggle(option.id)"
                class="mt-1 size-5 shrink-0 accent-[var(--color-primary)]"
              />
              <mmp-markdown [content]="option.text" class="flex-1" />
              @if (fb) {
                <span class="text-sm font-medium">{{ label(fb) | t }}</span>
              }
            </label>
          </li>
        }
      </ul>
    </fieldset>
  `,
})
export class MultipleChoice {
  protected readonly i18n = inject(I18n);
  readonly options = input.required<readonly ChoiceOption[]>();
  readonly select = input(1);
  readonly disabled = input(false);
  readonly feedback = input<Readonly<Record<string, OptionFeedback>> | null>(null);
  readonly selected = model<readonly string[]>([]);

  protected readonly name = uniqueId('mmp-mc');
  protected readonly selectWord = computed(
    () => ['', 'eine', 'beiden', 'drei', 'vier'][this.select()] ?? String(this.select()),
  );
  protected readonly optionClass = feedbackClass;
  protected readonly label = feedbackLabel;

  /** Zugänglicher Name: Klartext der Option (MathML zählt in Chrome nicht zum Namen) plus Rückmeldung */
  protected optionLabel(text: string, fb: OptionFeedback | null): string {
    const plain = markdownToPlainText(text);
    return fb ? `${plain} – ${this.i18n.t(feedbackLabel(fb))}` : plain;
  }

  protected toggle(id: string): void {
    if (this.select() === 1) return this.selected.set([id]);
    const current = this.selected();
    this.selected.set(current.includes(id) ? current.filter((x) => x !== id) : [...current, id]);
  }
}
