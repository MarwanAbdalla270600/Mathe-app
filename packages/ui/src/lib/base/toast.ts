import { ChangeDetectionStrategy, Component, Injectable, inject, signal } from '@angular/core';
import { TranslatePipe } from '../i18n/i18n';

export type ToastTone = 'info' | 'success' | 'error';
export interface Toast {
  readonly id: number;
  readonly message: string;
  readonly tone: ToastTone;
}

/** Kurze, nicht blockierende Rückmeldungen. Wichtige Fehler gehören zusätzlich in den Seiteninhalt. */
@Injectable({ providedIn: 'root' })
export class ToastService {
  private nextId = 1;
  readonly toasts = signal<readonly Toast[]>([]);

  show(message: string, tone: ToastTone = 'info', durationMs = 5000): void {
    const toast = { id: this.nextId++, message, tone };
    this.toasts.update((list) => [...list, toast]);
    setTimeout(() => this.dismiss(toast.id), durationMs);
  }

  dismiss(id: number): void {
    this.toasts.update((list) => list.filter((t) => t.id !== id));
  }
}

/** Einmal im App-Root platzieren. Wird per `aria-live` vorgelesen. */
@Component({
  selector: 'mmp-toast-host',
  imports: [TranslatePipe],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <div
      aria-live="polite"
      class="pointer-events-none fixed inset-x-0 bottom-4 z-50 flex flex-col items-center gap-2 px-4"
    >
      @for (toast of service.toasts(); track toast.id) {
        <div
          class="pointer-events-auto flex w-full max-w-md animate-slide-up items-start gap-3 rounded-lg border px-4 py-3 shadow-[var(--shadow-raised)]"
          [class]="
            toast.tone === 'error'
              ? 'border-danger bg-danger-soft text-danger'
              : toast.tone === 'success'
                ? 'border-success bg-success-soft text-success'
                : 'border-border bg-surface-raised text-fg'
          "
          [attr.role]="toast.tone === 'error' ? 'alert' : 'status'"
        >
          <p class="flex-1 text-sm">{{ toast.message | t }}</p>
          <button type="button" class="text-sm underline" (click)="service.dismiss(toast.id)">
            {{ 'ui.close' | t }}
          </button>
        </div>
      }
    </div>
  `,
})
export class ToastHost {
  protected readonly service = inject(ToastService);
}
