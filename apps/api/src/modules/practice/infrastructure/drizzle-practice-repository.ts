import type { AnswerInput } from '@mmp/domain';
import { type Database, outbox, practiceAttempts, practiceSessions } from '@mmp/db';
import { and, asc, eq, max } from 'drizzle-orm';
import { randomUUID } from 'node:crypto';
import type { AttemptRecord, PracticeRepository, SessionRecord } from '../application/ports.js';

type AttemptRow = typeof practiceAttempts.$inferSelect;
type SessionRow = typeof practiceSessions.$inferSelect;

const toAttempt = (r: AttemptRow): AttemptRecord => ({
  id: r.id,
  userId: r.userId,
  sessionId: r.sessionId,
  taskId: r.taskId,
  taskVersion: r.taskVersion,
  variant: r.variant,
  subtaskId: r.subtaskId,
  competenceCodes: r.competenceCodes,
  response: r.response as AnswerInput | null,
  status: r.status as AttemptRecord['status'],
  score: r.score,
  maxScore: r.maxScore,
  hintsUsed: r.hintsUsed,
  solutionViewed: r.solutionViewed,
  durationMs: r.durationMs,
  answeredAt: r.answeredAt,
  origin: r.origin as AttemptRecord['origin'],
});

const toSession = (r: SessionRow): SessionRecord => ({
  id: r.id,
  userId: r.userId,
  mode: r.mode,
  filter: r.filter as Record<string, unknown>,
  taskIds: r.taskIds,
  status: r.status as SessionRecord['status'],
  startedAt: r.startedAt,
  completedAt: r.completedAt,
});

export const createDrizzlePracticeRepository = (db: Database): PracticeRepository => ({
  async findAttempt(id) {
    const [row] = await db.select().from(practiceAttempts).where(eq(practiceAttempts.id, id));
    return row ? toAttempt(row) : null;
  },

  async recordAttempt(a, event) {
    return db.transaction(async (tx) => {
      const inserted = await tx
        .insert(practiceAttempts)
        .values({ ...a, competenceCodes: [...a.competenceCodes], response: a.response ?? null })
        .onConflictDoNothing({ target: practiceAttempts.id })
        .returning({ id: practiceAttempts.id });
      if (inserted.length === 0) return false;
      await tx.insert(outbox).values({
        eventId: randomUUID(),
        type: event.type,
        aggregateId: a.id,
        payload: event.payload,
        occurredAt: event.occurredAt,
      });
      return true;
    });
  },

  async createSession(s) {
    const [row] = await db
      .insert(practiceSessions)
      .values({
        userId: s.userId,
        mode: s.mode,
        filter: s.filter,
        taskIds: [...s.taskIds],
        startedAt: s.startedAt,
      })
      .returning();
    return toSession(row!);
  },

  async findSession(id, userId) {
    const [row] = await db
      .select()
      .from(practiceSessions)
      .where(and(eq(practiceSessions.id, id), eq(practiceSessions.userId, userId)));
    return row ? toSession(row) : null;
  },

  async sessionAttempts(sessionId) {
    const rows = await db
      .select()
      .from(practiceAttempts)
      .where(eq(practiceAttempts.sessionId, sessionId))
      .orderBy(asc(practiceAttempts.answeredAt));
    return rows.map(toAttempt);
  },

  async completeSession(id, at, event) {
    await db.transaction(async (tx) => {
      const updated = await tx
        .update(practiceSessions)
        .set({ status: 'completed', completedAt: at })
        .where(and(eq(practiceSessions.id, id), eq(practiceSessions.status, 'active')))
        .returning({ id: practiceSessions.id });
      if (updated.length === 0) return;
      await tx.insert(outbox).values({
        eventId: randomUUID(),
        type: event.type,
        aggregateId: id,
        payload: event.payload,
        occurredAt: event.occurredAt,
      });
    });
  },

  async lastAnsweredByTask(userId) {
    const rows = await db
      .select({ taskId: practiceAttempts.taskId, last: max(practiceAttempts.answeredAt) })
      .from(practiceAttempts)
      .where(eq(practiceAttempts.userId, userId))
      .groupBy(practiceAttempts.taskId);
    return new Map(rows.filter((r) => r.last).map((r) => [r.taskId, r.last!]));
  },
});
