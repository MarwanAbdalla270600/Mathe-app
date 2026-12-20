import { DOCUMENT, Injectable, effect, inject, signal } from '@angular/core';

/** Bausteine der Übersicht, die man ein- und ausblenden und umsortieren kann. */
export type WidgetId = 'next' | 'stats' | 'recommendations' | 'areas' | 'activity' | 'badges';

export const ALL_WIDGETS: readonly WidgetId[] = [
  'next',
  'stats',
  'recommendations',
  'areas',
  'activity',
  'badges',
];

interface Layout {
  readonly order: readonly WidgetId[];
  readonly hidden: readonly WidgetId[];
}

const KEY = 'mmp-dashboard-layout-v1';
const DEFAULT: Layout = { order: ALL_WIDGETS, hidden: ['badges'] };

/** Anordnung der Übersicht, gespeichert im Browser (kein Konto-Feld nötig). */
@Injectable({ providedIn: 'root' })
export class DashboardLayout {
  private readonly storage = inject(DOCUMENT).defaultView?.localStorage;
  readonly layout = signal<Layout>(this.load());

  constructor() {
    effect(() => this.storage?.setItem(KEY, JSON.stringify(this.layout())));
  }

  isVisible(id: WidgetId): boolean {
    return !this.layout().hidden.includes(id);
  }

  toggle(id: WidgetId): void {
    this.layout.update((l) => ({
      ...l,
      hidden: l.hidden.includes(id) ? l.hidden.filter((h) => h !== id) : [...l.hidden, id],
    }));
  }

  move(id: WidgetId, delta: -1 | 1): void {
    this.layout.update((l) => {
      const order = [...l.order];
      const i = order.indexOf(id);
      const j = i + delta;
      if (i < 0 || j < 0 || j >= order.length) return l;
      [order[i], order[j]] = [order[j]!, order[i]!];
      return { ...l, order };
    });
  }

  reset(): void {
    this.layout.set(DEFAULT);
  }

  private load(): Layout {
    try {
      const raw = JSON.parse(this.storage?.getItem(KEY) ?? 'null') as Partial<Layout> | null;
      if (!raw) return DEFAULT;
      const known = (xs: unknown): WidgetId[] =>
        Array.isArray(xs) ? xs.filter((x): x is WidgetId => ALL_WIDGETS.includes(x)) : [];
      const order = known(raw.order);
      // Neue Bausteine aus späteren Versionen hinten anhängen
      for (const w of ALL_WIDGETS) if (!order.includes(w)) order.push(w);
      return { order, hidden: known(raw.hidden) };
    } catch {
      return DEFAULT;
    }
  }
}
