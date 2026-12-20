import {
  bigint,
  boolean,
  index,
  integer,
  jsonb,
  numeric,
  smallint,
  text,
  timestamp,
  uuid,
} from 'drizzle-orm/pg-core';
import { auditColumns, id } from './_columns.js';
import { practice } from './contexts.js';
import { users } from './identity.js';
import { tasks } from './content.js';

/** Eine Übungseinheit, z. B. „5 Aufgaben zu AG 2.1“ oder „Wiederholung fälliger Kompetenzen“. */
export const practiceSessions = practice.table(
  'sessions',
  {
    id: id(),
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    /** competence | area | mixed | review | assignment */
    mode: text().notNull(),
    filter: jsonb().notNull().default({}),
    /** Geplante Reihenfolge der Aufgaben (content.tasks.id) */
    taskIds: uuid().array().notNull(),
    /** active | completed | abandoned */
    status: text().notNull().default('active'),
    startedAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
    completedAt: timestamp({ withTimezone: true }),
    ...auditColumns(),
  },
  (t) => [index('sessions_user_idx').on(t.userId, t.startedAt)],
);

/**
 * Eine bewertete Antwort auf eine Teilaufgabe. Die ID erzeugt der Client (UUID v4/v7):
 * Wiederholtes Senden – z. B. nach einem Offline-Sync – ist dadurch idempotent.
 */
export const practiceAttempts = practice.table(
  'attempts',
  {
    id: uuid().primaryKey(),
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    sessionId: uuid().references(() => practiceSessions.id, { onDelete: 'set null' }),
    taskId: uuid()
      .notNull()
      .references(() => tasks.id, { onDelete: 'restrict' }),
    taskVersion: integer().notNull(),
    /** Seed der Aufgabenvariante (ADR-0020) – nötig, um die Antwort erneut auszuwerten */
    variant: bigint({ mode: 'number' }).notNull().default(0),
    subtaskId: text().notNull(),
    competenceCodes: text().array().notNull(),
    /** null = ohne Antwort aufgelöst („Lösung anzeigen“) */
    response: jsonb(),
    /** correct | partially_correct | incorrect | self_assessed */
    status: text().notNull(),
    score: numeric({ precision: 5, scale: 2, mode: 'number' }).notNull(),
    maxScore: numeric({ precision: 5, scale: 2, mode: 'number' }).notNull(),
    hintsUsed: smallint().notNull().default(0),
    solutionViewed: boolean().notNull().default(false),
    durationMs: integer(),
    /** Zeitpunkt laut Client (offline beantwortet) */
    answeredAt: timestamp({ withTimezone: true }).notNull(),
    receivedAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
    /** online | offline_sync | exam */
    origin: text().notNull().default('online'),
  },
  (t) => [
    index('attempts_user_time_idx').on(t.userId, t.answeredAt),
    index('attempts_user_task_idx').on(t.userId, t.taskId),
    index('attempts_session_idx').on(t.sessionId),
  ],
);
