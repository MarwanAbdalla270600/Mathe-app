import type { TaskTemplate } from '@mmp/content';
import { type Database, tasks } from '@mmp/db';
import { and, arrayContains, arrayOverlaps, eq, inArray, sql, type SQL } from 'drizzle-orm';
import type { StoredTask, TaskFilter, TaskRepository } from '../application/ports.js';

const columns = {
  id: tasks.id,
  slug: tasks.slug,
  version: tasks.version,
  contentHash: tasks.contentHash,
  status: tasks.status,
  competenceCodes: tasks.competenceCodes,
  document: tasks.document,
};

interface Row {
  id: string;
  slug: string;
  version: number;
  contentHash: string | null;
  status: string;
  competenceCodes: string[];
  document: unknown;
}
// Ältere Importe haben noch keine Parameter (vor ADR-0020)
const toStored = (r: Row): StoredTask => ({
  ...r,
  contentHash: r.contentHash ?? undefined,
  document: {
    parameters: {},
    constraints: [],
    level: 'matura',
    ...(r.document as Partial<TaskTemplate>),
  } as TaskTemplate,
});

/**
 * @param visibleStatuses Welche Status Lernende sehen (Produktion: nur `published`,
 *   Entwicklung zusätzlich `review`, damit die noch nicht freigegebenen Aufgaben testbar sind).
 */
export const createDrizzleTaskRepository = (
  db: Database,
  visibleStatuses: readonly string[],
): TaskRepository => {
  const visible = inArray(tasks.status, [...visibleStatuses]);
  return {
    async list(filter: TaskFilter) {
      const where: SQL[] = [visible];
      if (filter.competence) where.push(arrayContains(tasks.competenceCodes, [filter.competence]));
      if (filter.competences)
        where.push(arrayOverlaps(tasks.competenceCodes, [...filter.competences]));
      if (filter.area)
        where.push(
          sql`exists (select 1 from unnest(${tasks.competenceCodes}) c where c like ${`${filter.area} %`})`,
        );
      if (filter.format) where.push(eq(tasks.format, filter.format));
      if (filter.topics?.length)
        where.push(
          sql`(${tasks.document}->'topics') ?| array[${sql.join(
            filter.topics.map((t) => sql`${t}`),
            sql`, `,
          )}]::text[]`,
        );
      if (filter.schoolType) where.push(arrayContains(tasks.schoolTypes, [filter.schoolType]));
      if (filter.ids) where.push(inArray(tasks.id, [...filter.ids]));
      if (filter.examOnly)
        where.push(sql`coalesce(${tasks.document}->>'level', 'matura') <> 'basis'`);
      const rows = await db
        .select(columns)
        .from(tasks)
        .where(and(...where))
        .orderBy(tasks.schoolGrade, tasks.slug);
      return rows.map(toStored);
    },
    async findById(id) {
      const [row] = await db
        .select(columns)
        .from(tasks)
        .where(and(visible, eq(tasks.id, id)));
      return row ? toStored(row) : null;
    },
    async findByIds(ids) {
      if (ids.length === 0) return [];
      // Für bereits gestartete Sitzungen auch zurückgezogene Aufgaben laden
      const rows = await db
        .select(columns)
        .from(tasks)
        .where(inArray(tasks.id, [...ids]));
      return rows.map(toStored);
    },
    async listAll() {
      const rows = await db.select(columns).from(tasks).orderBy(tasks.slug);
      return rows.map(toStored);
    },
  };
};
