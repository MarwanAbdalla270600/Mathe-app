import { sql } from 'drizzle-orm';
import {
  index,
  integer,
  jsonb,
  primaryKey,
  smallint,
  text,
  uniqueIndex,
  uuid,
} from 'drizzle-orm/pg-core';
import { auditColumns, id } from './_columns.js';
import { content } from './contexts.js';

/**
 * Aufgaben aus dem Content-Repository (YAML). `document` enthält das vollständige,
 * validierte Aufgaben-Dokument – die übrigen Spalten sind Projektionen für Filter und Suche.
 * Die Quelle der Wahrheit bleibt das Git-Repository (ADR-0007).
 */
export const tasks = content.table(
  'tasks',
  {
    id: id(),
    /** Stabile, sprechende ID aus der YAML-Datei, z. B. `ag-zahlenmengen-01` */
    slug: text().notNull(),
    version: integer().notNull(),
    status: text().notNull(),
    title: text().notNull(),
    format: text().notNull(),
    schoolTypes: text().array().notNull(),
    schoolGrade: smallint().notNull(),
    difficulty: smallint().notNull(),
    estimatedMinutes: smallint().notNull(),
    tags: text()
      .array()
      .notNull()
      .default(sql`'{}'::text[]`),
    /** Alle Grundkompetenzen über alle Teilaufgaben (für Filter) */
    competenceCodes: text().array().notNull(),
    /** Herkunft und Lizenz – Pflicht für jede Aufgabe (Urheberrecht) */
    licenseSource: text().notNull(),
    licenseName: text().notNull(),
    attribution: text().notNull(),
    sourceUrl: text(),
    document: jsonb().notNull(),
    /** SHA-256 des Dokuments – Import ist idempotent */
    contentHash: text().notNull(),
    ...auditColumns(),
  },
  (t) => [
    uniqueIndex('tasks_slug_uq').on(t.slug),
    index('tasks_competences_gin').using('gin', t.competenceCodes),
    index('tasks_status_idx').on(t.status),
  ],
);

/** Jede importierte Fassung bleibt erhalten: Antworten verweisen auf (Aufgabe, Version). */
export const taskRevisions = content.table(
  'task_revisions',
  {
    taskId: uuid()
      .notNull()
      .references(() => tasks.id, { onDelete: 'cascade' }),
    version: integer().notNull(),
    document: jsonb().notNull(),
    contentHash: text().notNull(),
    createdAt: auditColumns().createdAt,
  },
  (t) => [primaryKey({ columns: [t.taskId, t.version] })],
);
