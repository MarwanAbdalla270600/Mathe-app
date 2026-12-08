import type { DomainEvent } from '../shared-kernel/index.js';

/** Eine bewertete Antwort wurde gespeichert (Practice → Analytics, Engagement, Content-Statistik). */
export type AnswerRecorded = DomainEvent<
  'practice.answer_recorded',
  {
    readonly attemptId: string;
    readonly userId: string;
    readonly taskId: string;
    readonly subtaskId: string;
    readonly competenceCodes: readonly string[];
    /** Redaktionelle Schwierigkeit 1–5 – Startwert für β im Kompetenzmodell */
    readonly difficulty: number;
    readonly score: number;
    readonly maxScore: number;
    readonly hintsUsed: number;
    readonly solutionViewed: boolean;
    readonly durationMs: number | null;
    readonly answeredAt: string;
    /** online | offline_sync | exam */
    readonly origin: string;
  }
>;
