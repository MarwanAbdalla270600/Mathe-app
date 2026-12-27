import { DestroyRef, Injectable, effect, inject, signal } from '@angular/core';

export interface FeedbackTaskContext {
  readonly taskId: string;
  readonly variant: number;
  readonly title: string;
}

/**
 * Welche Aufgabe gerade zu sehen ist – damit eine Rückmeldung („Fehler in der Aufgabe“)
 * automatisch Aufgabe und Variante mitschickt.
 */
@Injectable({ providedIn: 'root' })
export class FeedbackContextService {
  readonly task = signal<FeedbackTaskContext | null>(null);

  /** In einer Seite (Injektionskontext) aufrufen: hält den Kontext aktuell und räumt beim Verlassen auf. */
  track(source: () => FeedbackTaskContext | null): void {
    effect(() => this.task.set(source()));
    inject(DestroyRef).onDestroy(() => this.task.set(null));
  }
}
