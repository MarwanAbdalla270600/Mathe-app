import {
  CUSTOM_ELEMENTS_SCHEMA,
  ChangeDetectionStrategy,
  Component,
  type ElementRef,
  afterNextRender,
  effect,
  input,
  model,
  output,
  signal,
  viewChild,
} from '@angular/core';
import { uniqueId } from '../util/cx';
import { TranslatePipe } from '../i18n/i18n';

interface MathfieldLike extends HTMLElement {
  value: string;
  readOnly: boolean;
  mathVirtualKeyboardPolicy: string;
}

let mathliveLoaded: Promise<void> | null = null;
/** MathLive (~800 kB) wird erst geladen, wenn eine Formel-Eingabe angezeigt wird. */
const loadMathlive = (fontsDirectory: string): Promise<void> =>
  (mathliveLoaded ??= import('mathlive').then(({ MathfieldElement }) => {
    MathfieldElement.fontsDirectory = fontsDirectory;
    MathfieldElement.soundsDirectory = null;
    MathfieldElement.decimalSeparator = ',';
  }));

/**
 * Formel-Eingabe mit MathLive. Liefert LaTeX. Virtuelle Mathe-Tastatur auf Touch-Geräten.
 * Bis MathLive geladen ist (oder falls es fehlschlägt), steht ein normales Textfeld zur Verfügung.
 */
@Component({
  selector: 'mmp-math-input',
  imports: [TranslatePipe],
  changeDetection: ChangeDetectionStrategy.OnPush,
  schemas: [CUSTOM_ELEMENTS_SCHEMA],
  template: `
    <label [id]="labelId" [for]="fallbackId" class="mb-1 block text-sm font-medium">{{
      label() | t
    }}</label>
    @if (ready()) {
      <math-field
        #field
        [attr.aria-labelledby]="labelId"
        (input)="onInput($event)"
        (keydown.enter)="submitted.emit()"
        class="block w-full rounded-md border border-border-strong bg-surface px-2 py-1.5 text-lg text-fg"
        style="--caret-color: var(--color-primary); --selection-background-color: var(--color-primary-soft)"
      ></math-field>
    } @else {
      <input
        [id]="fallbackId"
        type="text"
        inputmode="decimal"
        autocomplete="off"
        [value]="value()"
        [disabled]="disabled()"
        (input)="value.set($any($event.target).value)"
        (keydown.enter)="submitted.emit()"
        class="block w-full rounded-md border border-border-strong bg-surface px-3 py-2 font-mono text-fg"
      />
    }
    @if (hint()) {
      <p class="mt-1 text-sm text-fg-muted">{{ hint() }}</p>
    }
  `,
  host: { class: 'block' },
})
export class MathInput {
  readonly label = input('ui.yourAnswer');
  readonly hint = input<string>();
  readonly disabled = input(false);
  readonly fontsDirectory = input('/mathlive/fonts');
  readonly value = model('');
  readonly submitted = output<void>();

  protected readonly ready = signal(false);
  protected readonly labelId = uniqueId('mmp-math-label');
  protected readonly fallbackId = uniqueId('mmp-math-input');
  private readonly field = viewChild<ElementRef<MathfieldLike>>('field');

  constructor() {
    afterNextRender(() => {
      loadMathlive(this.fontsDirectory()).then(
        () => this.ready.set(true),
        () => this.ready.set(false),
      );
    });
    effect(() => {
      const el = this.field()?.nativeElement;
      if (!el) return;
      el.readOnly = this.disabled();
      el.mathVirtualKeyboardPolicy = 'auto';
      if (el.value !== this.value()) el.value = this.value();
    });
  }

  protected onInput(event: Event): void {
    this.value.set((event.target as MathfieldLike).value);
  }
}
