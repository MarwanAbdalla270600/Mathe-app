import {
  ChangeDetectionStrategy,
  Component,
  Directive,
  computed,
  inject,
  input,
} from '@angular/core';
import { cx, uniqueId } from '../util/cx';
import { TranslatePipe } from '../i18n/i18n';

/**
 * Formularfeld mit Label, Hinweis und Fehlermeldung. Verknüpft das enthaltene
 * `mmpInput`-Element automatisch per `id`, `aria-describedby` und `aria-invalid`.
 */
@Component({
  selector: 'mmp-form-field',
  imports: [TranslatePipe],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <label [for]="controlId" class="mb-1 block text-sm font-medium text-fg">
      {{ label() }}
      @if (optional()) {
        <span class="font-normal text-fg-muted">({{ 'ui.optional' | t }})</span>
      }
    </label>
    <ng-content />
    @if (error()) {
      <p [id]="errorId" class="mt-1 text-sm text-danger" role="alert">{{ error() }}</p>
    } @else if (hint()) {
      <p [id]="hintId" class="mt-1 text-sm text-fg-muted">{{ hint() }}</p>
    }
  `,
  host: { class: 'block' },
})
export class FormField {
  readonly label = input.required<string>();
  readonly hint = input<string>();
  readonly error = input<string | null>();
  readonly optional = input(false);

  readonly controlId = uniqueId('mmp-field');
  readonly hintId = `${this.controlId}-hint`;
  readonly errorId = `${this.controlId}-error`;

  readonly describedBy = computed(() =>
    this.error() ? this.errorId : this.hint() ? this.hintId : null,
  );
}

/** Textfeld, Textbereich oder Auswahlliste im Stil des Design-Systems. */
@Directive({
  selector: 'input[mmpInput], textarea[mmpInput], select[mmpInput]',
  host: {
    '[id]': 'field?.controlId',
    '[attr.aria-describedby]': 'field?.describedBy()',
    '[attr.aria-invalid]': 'field?.error() ? true : null',
    '[class]': 'classes()',
  },
})
export class Input {
  protected readonly field = inject(FormField, { optional: true });
  protected readonly classes = computed(() =>
    cx(
      'block w-full rounded-md border bg-surface px-3 py-2 text-base text-fg placeholder:text-fg-subtle',
      'disabled:cursor-not-allowed disabled:bg-surface-muted',
      this.field?.error() ? 'border-danger' : 'border-border-strong',
    ),
  );
}

/** Checkbox bzw. Radio-Button (nativ, damit Tastatur und Screenreader ohne Zusatzaufwand funktionieren). */
@Directive({
  selector: 'input[type=checkbox][mmpCheckbox], input[type=radio][mmpRadio]',
  host: {
    class:
      'size-5 shrink-0 accent-[var(--color-primary)] cursor-pointer disabled:cursor-not-allowed',
  },
})
export class Choice {}
