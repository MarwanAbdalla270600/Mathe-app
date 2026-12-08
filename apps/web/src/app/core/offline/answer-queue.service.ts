import { Injectable, inject, signal } from '@angular/core';
import type { SubmitAnswer } from '@mmp/contracts';
import { PracticeApi } from '../api/practice-api';

const STORAGE_KEY = 'mmp.answer-outbox.v1';

/**
 * Offline-Outbox (ADR-0011): Antworten ohne Verbindung werden lokal gespeichert und bei
 * wiederhergestellter Verbindung gesammelt gesendet. Die vom Client erzeugte Antwort-ID macht
 * doppeltes Senden harmlos.
 */
@Injectable({ providedIn: 'root' })
export class AnswerQueueService {
  private readonly api = inject(PracticeApi);
  readonly pending = signal<SubmitAnswer[]>(this.read());
  private syncing = false;

  constructor() {
    if (typeof window !== 'undefined') {
      window.addEventListener('online', () => void this.flush());
      if (navigator.onLine) void this.flush();
    }
  }

  enqueue(answer: SubmitAnswer): void {
    this.write([...this.pending().filter((a) => a.id !== answer.id), answer]);
  }

  async flush(): Promise<number> {
    if (this.syncing || this.pending().length === 0) return 0;
    this.syncing = true;
    try {
      const batch = this.pending().slice(0, 200);
      const { results } = await this.api.sync(batch);
      // Auch fachlich abgelehnte Antworten (z. B. zurückgezogene Aufgabe) nicht endlos wiederholen
      const done = new Set(results.map((r) => r.id));
      this.write(this.pending().filter((a) => !done.has(a.id)));
      return results.filter((r) => r.stored).length;
    } catch {
      return 0;
    } finally {
      this.syncing = false;
    }
  }

  private read(): SubmitAnswer[] {
    try {
      return JSON.parse(localStorage.getItem(STORAGE_KEY) ?? '[]') as SubmitAnswer[];
    } catch {
      return [];
    }
  }

  private write(list: SubmitAnswer[]): void {
    this.pending.set(list);
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
    } catch {
      /* Speicher voll oder deaktiviert – Antworten bleiben im Arbeitsspeicher */
    }
  }
}
