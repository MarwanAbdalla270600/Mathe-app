import {
  boolean,
  index,
  integer,
  jsonb,
  smallint,
  text,
  timestamp,
  uuid,
} from 'drizzle-orm/pg-core';
import { auditColumns, id } from './_columns.js';
import { assessment } from './contexts.js';
import { users } from './identity.js';

/** Notenschlüssel als versionierte Daten (ADR-0014) – aus `packages/content/exams/grading`. */
export const gradingSchemes = assessment.table('grading_schemes', {
  id: text().primaryKey(),
  exam: text().notNull(),
  label: text().notNull(),
  validFromYear: smallint().notNull(),
  official: boolean().notNull(),
  document: jsonb().notNull(),
  ...auditColumns(),
});

/** Baupläne für Simulationen – aus `packages/content/exams/blueprints`. */
export const blueprints = assessment.table('blueprints', {
  id: text().primaryKey(),
  exam: text().notNull(),
  title: text().notNull(),
  document: jsonb().notNull(),
  sortOrder: smallint().notNull().default(0),
  ...auditColumns(),
});

export const simulations = assessment.table(
  'simulations',
  {
    id: id(),
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    blueprintId: text()
      .notNull()
      .references(() => blueprints.id),
    /** Mit diesem Schlüssel wurde bewertet – Ergebnisse bleiben reproduzierbar */
    gradingSchemeId: text()
      .notNull()
      .references(() => gradingSchemes.id),
    /** in_progress | submitted | expired */
    status: text().notNull().default('in_progress'),
    startedAt: timestamp({ withTimezone: true }).notNull(),
    deadline: timestamp({ withTimezone: true }).notNull(),
    submittedAt: timestamp({ withTimezone: true }),
    /** [{ taskId, version, part }] in Prüfungsreihenfolge */
    items: jsonb().notNull(),
    /** Eigene Klausur: tatsächlich gewählter Bauplan (Themen, Anzahl, Dauer) */
    customBlueprint: jsonb(),
    /** Zwischenstand: { "taskId/subtaskId": AnswerInput } */
    answers: jsonb().notNull().default({}),
    /** Optimistisches Sperren beim Zwischenspeichern von mehreren Geräten */
    revision: integer().notNull().default(0),
    result: jsonb(),
    ...auditColumns(),
  },
  (t) => [index('simulations_user_idx').on(t.userId, t.startedAt)],
);
