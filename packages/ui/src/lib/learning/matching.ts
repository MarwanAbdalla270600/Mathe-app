import { ChangeDetectionStrategy, Component, input, model } from '@angular/core';
import { MarkdownMath } from './math-render';
import type { ChoiceOption, OptionFeedback } from './answer-feedback';
import { uniqueId } from '../util/cx';
import { TranslatePipe } from '../i18n/i18n';

/**
 * Zuordnungsaufgabe: Jedem Element links wird ein Element rechts zugeordnet.
 * Bewusst mit Auswahllisten statt Drag & Drop umgesetzt – vollständig per Tastatur und Screenreader bedienbar.
 */
@Component({
  selector: 'mmp-matching',
  imports: [TranslatePipe, MarkdownMath],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div class="grid gap-6 md:grid-cols-2">
      <ol class="space-y-3">
        @for (item of left(); track item.id; let i = $index) {
          @let fb = feedback()?.[item.id] ?? null;
          <li
            class="rounded-md border p-3"
            [class]="
              fb === 'correct'
                ? 'border-success bg-success-soft'
                : fb === 'incorrect'
                  ? 'border-danger bg-danger-soft'
                  : 'border-border'
            "
          >
            <div class="flex items-start gap-2">
              <span class="font-semibold">{{ i + 1 }}.</span>
              <mmp-markdown [content]="item.text" class="flex-1" />
            </div>
            <label [for]="id + '-' + item.id" class="sr-only">{{
              'ui.matching.for' | t: { n: i + 1 }
            }}</label>
            <select
              [id]="id + '-' + item.id"
              [disabled]="disabled()"
              (change)="assign(item.id, $any($event.target).value)"
              class="mt-2 w-full rounded-md border border-border-strong bg-surface px-2 py-1.5"
            >
              <option value="" [selected]="!value()[item.id]">
                – {{ 'ui.pleaseChoose' | t }} –
              </option>
              @for (target of right(); track target.id; let j = $index) {
                <option [value]="target.id" [selected]="value()[item.id] === target.id">
                  {{ letter(j) }}
                </option>
              }
            </select>
          </li>
        }
      </ol>
      <ul class="space-y-3" [attr.aria-label]="'ui.matching.options' | t">
        @for (target of right(); track target.id; let j = $index) {
          <li class="flex items-start gap-2 rounded-md bg-surface-muted p-3">
            <span class="font-semibold">{{ letter(j) }}</span>
            <mmp-markdown [content]="target.text" class="flex-1" />
          </li>
        }
      </ul>
    </div>
  `,
})
export class Matching {
  readonly left = input.required<readonly ChoiceOption[]>();
  readonly right = input.required<readonly ChoiceOption[]>();
  readonly disabled = input(false);
  readonly feedback = input<Readonly<Record<string, OptionFeedback>> | null>(null);
  readonly value = model<Readonly<Record<string, string>>>({});
  protected readonly id = uniqueId('mmp-match');

  /** Anzeige-Buchstabe nach Position: Die Kennungen rechts sind gemischt, angezeigt wird immer A, B, C … */
  protected letter(index: number): string {
    return String.fromCharCode(65 + index);
  }

  protected assign(leftId: string, rightId: string): void {
    const rest = Object.fromEntries(Object.entries(this.value()).filter(([key]) => key !== leftId));
    this.value.set(rightId ? { ...rest, [leftId]: rightId } : rest);
  }
}
