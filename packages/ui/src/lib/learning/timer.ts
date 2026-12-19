import {
  ChangeDetectionStrategy,
  Component,
  DestroyRef,
  computed,
  inject,
  input,
  output,
  signal,
} from '@angular/core';
import { TranslatePipe, I18n } from '../i18n/i18n';

const ANNOUNCE_AT_MINUTES = [30, 10, 5, 1];

/**
 * Prüfungs-Timer. Maßgeblich ist die **Serverzeit** (`deadline`); der Timer zeigt nur an.
 * Kündigt verbleibende Zeit an festen Schwellen per Screenreader an – nicht jede Sekunde.
 */
@Component({
  selector: 'mmp-timer',
  imports: [TranslatePipe],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <span class="text-xs text-fg-muted">{{ 'ui.timer.remaining' | t }}</span>
    <span
      class="font-mono text-lg font-semibold tabular-nums"
      [class.text-danger]="critical()"
      [class.text-warning]="warning() && !critical()"
      aria-hidden="true"
    >
      {{ display() }}
    </span>
    <span class="sr-only" aria-live="assertive">{{ announcement() }}</span>
  `,
  host: {
    class: 'inline-flex flex-col items-end',
    role: 'timer',
    '[attr.aria-label]': 'i18n.t("ui.timer.remaining") + " " + display()',
  },
})
export class Timer {
  protected readonly i18n = inject(I18n);
  readonly deadline = input.required<Date>();
  /** Für pausierte Simulationen: eingefrorene Restzeit in Sekunden */
  readonly pausedRemainingSeconds = input<number | null>(null);
  readonly expired = output<void>();

  private readonly now = signal(Date.now());
  private readonly announced = new Set<number>();
  protected readonly announcement = signal('');

  protected readonly remaining = computed(() => {
    const paused = this.pausedRemainingSeconds();
    if (paused !== null) return paused;
    return Math.max(0, Math.round((this.deadline().getTime() - this.now()) / 1000));
  });
  protected readonly warning = computed(() => this.remaining() <= 10 * 60);
  protected readonly critical = computed(() => this.remaining() <= 60);
  protected readonly display = computed(() => {
    const s = this.remaining();
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    const sec = s % 60;
    const pad = (n: number) => String(n).padStart(2, '0');
    return h > 0 ? `${h}:${pad(m)}:${pad(sec)}` : `${pad(m)}:${pad(sec)}`;
  });

  constructor() {
    const id = setInterval(() => {
      this.now.set(Date.now());
      const minutes = Math.ceil(this.remaining() / 60);
      for (const at of ANNOUNCE_AT_MINUTES) {
        if (minutes === at && !this.announced.has(at)) {
          this.announced.add(at);
          this.announcement.set(this.i18n.t('ui.timer.announce', { count: at }));
        }
      }
      if (this.remaining() === 0 && this.pausedRemainingSeconds() === null) {
        clearInterval(id);
        this.expired.emit();
      }
    }, 1000);
    inject(DestroyRef).onDestroy(() => clearInterval(id));
  }
}
