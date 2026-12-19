import type { AnswerInput, AnswerRecorded, DomainEvent } from '@mmp/domain';

export interface AttemptRecord {
  readonly id: string;
  readonly userId: string;
  readonly sessionId: string | null;
  readonly taskId: string;
  readonly taskVersion: number;
  /** Seed der angezeigten Aufgabenvariante */
  readonly variant: number;
  readonly subtaskId: string;
  readonly competenceCodes: readonly string[];
  readonly response: AnswerInput | null;
  readonly status: 'correct' | 'partially_correct' | 'incorrect';
  readonly score: number;
  readonly maxScore: number;
  readonly hintsUsed: number;
  readonly solutionViewed: boolean;
  readonly durationMs: number | null;
  readonly answeredAt: Date;
  readonly origin: 'online' | 'offline_sync' | 'exam';
}

export interface SessionRecord {
  readonly id: string;
  readonly userId: string;
  readonly mode: string;
  readonly filter: Record<string, unknown>;
  readonly taskIds: readonly string[];
  readonly status: 'active' | 'completed' | 'abandoned';
  readonly startedAt: Date;
  readonly completedAt: Date | null;
}

export interface PracticeRepository {
  findAttempt(id: string): Promise<AttemptRecord | null>;
  /**
   * Speichert die Antwort und das Event atomar (Transactional Outbox).
   * @returns `false`, wenn eine Antwort mit dieser ID schon existiert (idempotent)
   */
  recordAttempt(attempt: AttemptRecord, event: AnswerRecorded): Promise<boolean>;
  createSession(
    session: Omit<SessionRecord, 'id' | 'status' | 'completedAt'>,
  ): Promise<SessionRecord>;
  findSession(id: string, userId: string): Promise<SessionRecord | null>;
  sessionAttempts(sessionId: string): Promise<AttemptRecord[]>;
  /** Abschluss inkl. Event `practice.session_completed` (Transactional Outbox) */
  completeSession(id: string, at: Date, event: DomainEvent): Promise<void>;
  /** Letzter Antwortzeitpunkt je Aufgabe für eine Person */
  lastAnsweredByTask(userId: string): Promise<Map<string, Date>>;
}
