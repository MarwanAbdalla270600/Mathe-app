import {
  index,
  jsonb,
  primaryKey,
  smallint,
  text,
  timestamp,
  uniqueIndex,
  uuid,
} from 'drizzle-orm/pg-core';
import { auditColumns, id } from './_columns.js';
import { curriculum } from './contexts.js';

export const catalogs = curriculum.table(
  'catalogs',
  {
    id: id(),
    /** AHS_MATHEMATIK | BHS_ANGEWANDTE_MATHEMATIK */
    exam: text().notNull(),
    version: text().notNull(),
    title: text().notNull(),
    sourceUrl: text(),
    publishedAt: timestamp({ withTimezone: true }),
    ...auditColumns(),
  },
  (t) => [uniqueIndex('catalogs_exam_version_uq').on(t.exam, t.version)],
);

export const contentAreas = curriculum.table(
  'content_areas',
  {
    id: id(),
    catalogId: uuid()
      .notNull()
      .references(() => catalogs.id, { onDelete: 'cascade' }),
    code: text().notNull(),
    name: text().notNull(),
    sortOrder: smallint().notNull(),
  },
  (t) => [uniqueIndex('content_areas_catalog_code_uq').on(t.catalogId, t.code)],
);

export const chapters = curriculum.table(
  'chapters',
  {
    id: id(),
    contentAreaId: uuid()
      .notNull()
      .references(() => contentAreas.id, { onDelete: 'cascade' }),
    code: text().notNull(),
    title: text().notNull(),
    sortOrder: smallint().notNull(),
  },
  (t) => [uniqueIndex('chapters_area_code_uq').on(t.contentAreaId, t.code)],
);

export const competences = curriculum.table(
  'competences',
  {
    id: id(),
    chapterId: uuid()
      .notNull()
      .references(() => chapters.id, { onDelete: 'cascade' }),
    /** Kanonischer Code, z. B. „AG 2.1“, „A3 2.1“, „B-HTL 1.1“ */
    code: text().notNull().unique(),
    description: text().notNull(),
    minGrade: smallint().notNull(),
    maxGrade: smallint().notNull(),
    /** Für BHS Teil B: Cluster (HTL, HAK, HUM, BAFEP), sonst null */
    cluster: text(),
    sortOrder: smallint().notNull(),
    ...auditColumns(),
  },
  (t) => [index('competences_chapter_idx').on(t.chapterId)],
);

export const prerequisites = curriculum.table(
  'prerequisites',
  {
    competenceId: uuid()
      .notNull()
      .references(() => competences.id, { onDelete: 'cascade' }),
    requiresCompetenceId: uuid()
      .notNull()
      .references(() => competences.id, { onDelete: 'cascade' }),
  },
  (t) => [primaryKey({ columns: [t.competenceId, t.requiresCompetenceId] })],
);

/** Lernmodule je Kapitel (Theorie und Musterbeispiele, ADR-0022) */
export const theory = curriculum.table(
  'theory',
  {
    exam: text().notNull(),
    /** Kapitel-Code, z. B. „AG 2“ */
    chapter: text().notNull(),
    title: text().notNull(),
    document: jsonb().notNull(),
    ...auditColumns(),
  },
  (t) => [primaryKey({ columns: [t.exam, t.chapter] })],
);
