import type {
  AnswerResultDto,
  PracticeSessionDto,
  SessionSummaryDto,
  StartSession,
  SubmitAnswer,
} from '@mmp/contracts';
import {
  type AnswerRecorded,
  type DomainError,
  type EquivalenceChecker,
  type Evaluation,
  domainError,
  err,
  evaluateAnswer,
  type LearningLevel,
  levelOfTask,
  ok,
  type Result,
  selectTasks,
} from '@mmp/domain';
import type { Clock } from '../../../shared/clock.js';
import { variantSeed } from '@mmp/content';
import {
  instantiate,
  revealSolution,
  type StoredTask,
  type TaskRepository,
  toLearnerTask,
} from '../../content/index.js';
import type { AttemptRecord, PracticeRepository, SessionRecord } from './ports.js';

export type PracticeError = DomainError<
  | 'aufgabe-nicht-gefunden'
  | 'teilaufgabe-nicht-gefunden'
  | 'sitzung-nicht-gefunden'
  | 'keine-aufgaben'
  | 'antwort-gehoert-anderem-konto'
>;

/** Offline-Zeitstempel sind plausibel, wenn sie nicht in der Zukunft und höchstens 7 Tage alt sind (ADR-0011). */
const MAX_OFFLINE_AGE_MS = 7 * 24 * 3600 * 1000;

/** Port: fällige Wiederholungen (Adapter: Analytics, FSRS pro Kompetenz). */
export interface ReviewSource {
  dueCompetences(userId: string): Promise<string[]>;
}

/**
 * Aufgaben für ein Niveau des Lernpfads (ADR-0022). Fehlt ein Niveau, weichen wir auf das
 * Nachbarniveau aus, damit Basis und Matura nie leer bleiben: für „basis“ die leichtesten
 * Aufgaben auf Matura-Niveau, für „matura“ die schwersten Basis-Aufgaben, notfalls Textaufgaben.
 */
export const byLevel = (tasks: readonly StoredTask[], level: LearningLevel): StoredTask[] => {
  const of = (t: StoredTask) => levelOfTask(t.document);
  const exact = tasks.filter((t) => of(t) === level);
  if (exact.length || level === 'anwenden') return exact;
  const other = tasks.filter((t) => of(t) === (level === 'basis' ? 'matura' : 'basis'));
  // Nur Textaufgaben zum Thema: lieber diese als eine leere Sitzung.
  if (!other.length) return tasks.filter((t) => of(t) === 'anwenden');
  const d = other.map((t) => t.document.difficulty);
  const target = level === 'basis' ? Math.min(...d) : Math.max(...d);
  return other.filter((t) => t.document.difficulty === target);
};

export class PracticeService {
  constructor(
    private readonly repo: PracticeRepository,
    private readonly tasks: TaskRepository,
    private readonly checker: EquivalenceChecker,
    private readonly clock: Clock,
    private readonly reviews: ReviewSource = { dueCompetences: () => Promise.resolve([]) },
  ) {}

  async startSession(
    userId: string,
    schoolType: string | null,
    input: StartSession,
  ): Promise<Result<PracticeSessionDto, PracticeError>> {
    let chosen;
    if (input.mode === 'task' && input.taskId) {
      const task = await this.tasks.findById(input.taskId);
      chosen = task ? [task] : [];
    } else {
      const due = input.mode === 'review' ? await this.reviews.dueCompetences(userId) : undefined;
      if (due && due.length === 0)
        return err(
          domainError('keine-aufgaben', 'Gerade ist nichts zur Wiederholung fällig – super!'),
        );
      const candidates = await this.tasks.list({
        competences: due?.slice(0, 10),
        competence: input.competence,
        area: input.area,
        format: input.format,
        topics: input.topics,
        schoolType: schoolType ?? undefined,
      });
      const pool = input.level ? byLevel(candidates, input.level) : candidates;
      if (input.level && pool.length === 0)
        return err(
          domainError(
            'keine-aufgaben',
            input.level === 'anwenden'
              ? 'Zu diesem Thema gibt es noch keine Textaufgaben – übe auf Matura-Niveau weiter.'
              : 'Für dieses Niveau gibt es noch keine Aufgaben.',
          ),
        );
      chosen = selectTasks(pool, await this.repo.lastAnsweredByTask(userId), input.count);
    }
    if (chosen.length === 0)
      return err(domainError('keine-aufgaben', 'Für diese Auswahl gibt es noch keine Aufgaben.'));

    const session = await this.repo.createSession({
      userId,
      mode: input.mode,
      filter: {
        competence: input.competence,
        area: input.area,
        format: input.format,
        level: input.level,
        topics: input.topics,
      },
      taskIds: chosen.map((t) => t.id),
      startedAt: this.clock.now(),
    });
    return ok(
      this.toSessionDto(
        session,
        chosen.map((t) => toLearnerTask(t, variantSeed(session.id, t.id))),
        [],
      ),
    );
  }

  async getSession(
    userId: string,
    sessionId: string,
  ): Promise<Result<PracticeSessionDto, PracticeError>> {
    const session = await this.repo.findSession(sessionId, userId);
    if (!session)
      return err(domainError('sitzung-nicht-gefunden', 'Übungseinheit nicht gefunden.'));
    const tasks = await this.tasks.findByIds(session.taskIds);
    const ordered = session.taskIds.flatMap((id) => tasks.filter((t) => t.id === id));
    return ok(
      this.toSessionDto(
        session,
        ordered.map((t) => toLearnerTask(t, variantSeed(session.id, t.id))),
        await this.repo.sessionAttempts(session.id),
      ),
    );
  }

  async completeSession(
    userId: string,
    sessionId: string,
  ): Promise<Result<SessionSummaryDto, PracticeError>> {
    const session = await this.repo.findSession(sessionId, userId);
    if (!session)
      return err(domainError('sitzung-nicht-gefunden', 'Übungseinheit nicht gefunden.'));
    const attempts = await this.repo.sessionAttempts(session.id);
    if (session.status === 'active') {
      const now = this.clock.now();
      await this.repo.completeSession(session.id, now, {
        type: 'practice.session_completed',
        occurredAt: now,
        payload: {
          sessionId: session.id,
          userId,
          answered: attempts.length,
          score: attempts.reduce((s, a) => s + a.score, 0),
          maxScore: attempts.reduce((s, a) => s + a.maxScore, 0),
          completedAt: now.toISOString(),
        },
      });
    }
    const byCompetence = new Map<string, { score: number; maxScore: number }>();
    for (const a of attempts) {
      for (const code of a.competenceCodes) {
        const entry = byCompetence.get(code) ?? { score: 0, maxScore: 0 };
        entry.score += a.score / a.competenceCodes.length;
        entry.maxScore += a.maxScore / a.competenceCodes.length;
        byCompetence.set(code, entry);
      }
    }
    return ok({
      sessionId: session.id,
      answered: attempts.length,
      correct: attempts.filter((a) => a.status === 'correct').length,
      score: attempts.reduce((s, a) => s + a.score, 0),
      maxScore: attempts.reduce((s, a) => s + a.maxScore, 0),
      hintsUsed: attempts.reduce((s, a) => s + a.hintsUsed, 0),
      durationMs: attempts.reduce((s, a) => s + (a.durationMs ?? 0), 0),
      byCompetence: [...byCompetence].map(([code, v]) => ({
        code,
        score: round(v.score),
        maxScore: round(v.maxScore),
      })),
    });
  }

  /**
   * Bewertet eine Antwort autoritativ und speichert sie idempotent.
   * `invalid` (unvollständige Eingabe) und `self_assessed` (offene Antwort vor der Selbsteinschätzung)
   * werden nicht gespeichert – die Person kann ihre Antwort noch ändern.
   */
  async submitAnswer(
    userId: string,
    input: SubmitAnswer,
    origin: AttemptRecord['origin'] = 'online',
  ): Promise<Result<AnswerResultDto, PracticeError>> {
    const existing = await this.repo.findAttempt(input.id);
    if (existing && existing.userId !== userId)
      return err(
        domainError('antwort-gehoert-anderem-konto', 'Diese Antwort-ID wird bereits verwendet.'),
      );

    const task = existing
      ? (await this.tasks.findByIds([existing.taskId]))[0]
      : await this.tasks.findById(input.taskId);
    if (!task) return err(domainError('aufgabe-nicht-gefunden', 'Aufgabe nicht gefunden.'));
    // Ausgewertet wird genau die Variante, die angezeigt wurde (ADR-0020)
    const variant =
      existing?.variant ??
      input.variant ??
      (input.sessionId ? variantSeed(input.sessionId, task.id) : 0);
    const subtask = instantiate(task, variant).subtasks.find((s) => s.id === input.subtaskId);
    if (!subtask)
      return err(domainError('teilaufgabe-nicht-gefunden', 'Teilaufgabe nicht gefunden.'));
    const reveal = revealSolution(subtask);

    // Bereits gespeichert (z. B. doppelt gesendet): gespeichertes Ergebnis zurückgeben
    if (existing) {
      const evaluation = existing.response
        ? evaluateAnswer(
            subtask.response,
            existing.response,
            subtask.points,
            subtask.typicalMistakes,
            this.checker,
          )
        : null;
      return ok({
        ...this.toResult(
          input.id,
          evaluation,
          existing.status,
          existing.score,
          subtask.points,
          true,
        ),
        ...reveal,
      });
    }

    const giveUp = input.response === null;
    const evaluation = giveUp
      ? null
      : evaluateAnswer(
          subtask.response,
          input.response!,
          subtask.points,
          subtask.typicalMistakes,
          this.checker,
        );

    if (evaluation && (evaluation.status === 'invalid' || evaluation.status === 'self_assessed')) {
      const withSample =
        evaluation.status === 'self_assessed'
          ? { ...emptyReveal, sampleAnswer: reveal.sampleAnswer, solution: reveal.solution }
          : emptyReveal;
      return ok({
        ...this.toResult(input.id, evaluation, evaluation.status, 0, subtask.points, false),
        ...withSample,
      });
    }

    const status: AttemptRecord['status'] = evaluation
      ? (evaluation.status as AttemptRecord['status'])
      : 'incorrect';
    const score = evaluation?.score ?? 0;
    const now = this.clock.now();
    const answeredAt = plausibleTimestamp(input.answeredAt, now);
    const attempt: AttemptRecord = {
      id: input.id,
      userId,
      sessionId: input.sessionId ?? null,
      taskId: task.id,
      taskVersion: task.version,
      variant,
      subtaskId: subtask.id,
      competenceCodes: subtask.competences,
      response: input.response,
      status,
      score,
      maxScore: subtask.points,
      hintsUsed: input.hintsUsed,
      solutionViewed: giveUp,
      durationMs: input.durationMs ?? null,
      answeredAt,
      origin,
    };
    const event: AnswerRecorded = {
      type: 'practice.answer_recorded',
      occurredAt: now,
      payload: {
        attemptId: attempt.id,
        userId,
        taskId: task.id,
        subtaskId: subtask.id,
        competenceCodes: subtask.competences,
        difficulty: task.document.difficulty,
        score,
        maxScore: subtask.points,
        hintsUsed: input.hintsUsed,
        solutionViewed: giveUp,
        durationMs: attempt.durationMs,
        answeredAt: answeredAt.toISOString(),
        origin,
      },
    };
    await this.repo.recordAttempt(attempt, event);
    return ok({
      ...this.toResult(
        input.id,
        evaluation,
        giveUp ? 'skipped' : status,
        score,
        subtask.points,
        true,
      ),
      ...reveal,
    });
  }

  /** Offline gesammelte Antworten (ADR-0011): jede einzeln, Fehler brechen den Batch nicht ab. */
  async syncAnswers(userId: string, answers: readonly SubmitAnswer[]) {
    const results = [];
    for (const answer of answers) {
      const result = await this.submitAnswer(userId, answer, 'offline_sync');
      results.push(
        result.ok
          ? { id: answer.id, status: result.value.status, stored: result.value.stored, error: null }
          : {
              id: answer.id,
              status: 'invalid' as const,
              stored: false,
              error: result.error.message,
            },
      );
    }
    return { results };
  }

  private toResult(
    attemptId: string,
    evaluation: Evaluation | null,
    status: AnswerResultDto['status'],
    score: number,
    maxScore: number,
    stored: boolean,
  ): Omit<AnswerResultDto, keyof typeof emptyReveal> {
    return {
      attemptId,
      status,
      stored,
      score,
      maxScore,
      optionFeedback: { ...(evaluation?.optionFeedback ?? {}) },
      mistake: evaluation?.mistake
        ? { description: evaluation.mistake.description, hint: evaluation.mistake.hint }
        : null,
      message: evaluation?.message ?? null,
    };
  }

  private toSessionDto(
    session: SessionRecord,
    tasks: PracticeSessionDto['tasks'],
    attempts: AttemptRecord[],
  ): PracticeSessionDto {
    return {
      id: session.id,
      mode: session.mode,
      status: session.status,
      startedAt: session.startedAt.toISOString(),
      completedAt: session.completedAt?.toISOString() ?? null,
      tasks,
      attempts: attempts.map((a) => ({
        id: a.id,
        taskId: a.taskId,
        subtaskId: a.subtaskId,
        status: a.status,
        score: a.score,
        maxScore: a.maxScore,
        hintsUsed: a.hintsUsed,
      })),
    };
  }
}

const emptyReveal = {
  solution: null,
  scoring: null,
  correctAnswer: null,
  correctOptions: null,
  sampleAnswer: null,
  correctConstruction: null,
} as const;

const round = (n: number) => Math.round(n * 100) / 100;

const plausibleTimestamp = (raw: string | undefined, now: Date): Date => {
  if (!raw) return now;
  const t = new Date(raw);
  const age = now.getTime() - t.getTime();
  return Number.isNaN(t.getTime()) || age < 0 || age > MAX_OFFLINE_AGE_MS ? now : t;
};
