import {
  date,
  doublePrecision,
  integer,
  jsonb,
  primaryKey,
  real,
  text,
  timestamp,
  uuid,
} from 'drizzle-orm/pg-core';
import { analytics } from './contexts.js';
import { users } from './identity.js';

/** Beherrschung pro Person und Grundkompetenz (abgeleiteter Zustand, jederzeit neu berechenbar). */
export const competenceMastery = analytics.table(
  'competence_mastery',
  {
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    competenceCode: text().notNull(),
    theta: doublePrecision().notNull().default(0),
    evidence: doublePrecision().notNull().default(0),
    attempts: integer().notNull().default(0),
    correct: integer().notNull().default(0),
    lastAnsweredAt: timestamp({ withTimezone: true }),
    /** FSRS-Karte (ts-fsrs) für die Wiederholungsplanung */
    card: jsonb(),
    due: timestamp({ withTimezone: true }),
    updatedAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
  },
  (t) => [primaryKey({ columns: [t.userId, t.competenceCode] })],
);

/** Kalibrierte Schwierigkeit β pro Teilaufgabe (aus allen Antworten). */
export const subtaskDifficulty = analytics.table(
  'subtask_difficulty',
  {
    taskId: uuid().notNull(),
    subtaskId: text().notNull(),
    beta: real().notNull(),
    answers: integer().notNull().default(0),
  },
  (t) => [primaryKey({ columns: [t.taskId, t.subtaskId] })],
);

/** Aktivität pro Tag (Europe/Vienna) für Verlauf, Streaks und Wochenziele. */
export const dailyActivity = analytics.table(
  'daily_activity',
  {
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    day: date({ mode: 'string' }).notNull(),
    answers: integer().notNull().default(0),
    correct: integer().notNull().default(0),
    points: real().notNull().default(0),
    durationMs: integer().notNull().default(0),
  },
  (t) => [primaryKey({ columns: [t.userId, t.day] })],
);

/** Idempotenz der Event-Konsumenten (At-least-once-Zustellung, ADR-0010). */
export const processedEvents = analytics.table(
  'processed_events',
  {
    consumer: text().notNull(),
    eventId: uuid().notNull(),
    processedAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
  },
  (t) => [primaryKey({ columns: [t.consumer, t.eventId] })],
);

/** Ergebnisse von Prüfungssimulationen (aus Events) – fließen zu 30 % in die Bereitschaft ein. */
export const simulationResults = analytics.table('simulation_results', {
  simulationId: uuid().primaryKey(),
  userId: uuid()
    .notNull()
    .references(() => users.id, { onDelete: 'cascade' }),
  share: real().notNull(),
  grade: integer().notNull(),
  gradedAt: timestamp({ withTimezone: true }).notNull(),
});
