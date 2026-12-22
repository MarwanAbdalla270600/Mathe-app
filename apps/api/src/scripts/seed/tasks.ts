import { TASKS_DIR, loadTasks } from '@mmp/content';
import { type Database, taskRevisions, tasks } from '@mmp/db';
import { createHash } from 'node:crypto';
import { and, ne, notInArray, sql } from 'drizzle-orm';

/**
 * Importiert alle gültigen Aufgaben aus dem Content-Repository (idempotent über den Inhalts-Hash).
 * Entwürfe (`draft`) werden nicht importiert. Jede neue Fassung wird als Revision aufbewahrt,
 * damit gespeicherte Antworten nachvollziehbar bleiben.
 */
export const seedTasks = async (
  db: Database,
): Promise<{ imported: number; skipped: number; errors: number }> => {
  const { tasks: loaded, errors } = await loadTasks(TASKS_DIR);
  for (const e of errors)
    console.warn(`✗ ${e.file}: ${e.issues.map((i) => `${i.path} ${i.message}`).join('; ')}`);
  let imported = 0;
  let skipped = 0;
  await db.transaction(async (tx) => {
    for (const task of loaded) {
      if (task.status === 'draft') {
        skipped++;
        continue;
      }
      const document = { ...task };
      delete document.$schema;
      const hash = createHash('sha256').update(JSON.stringify(document)).digest('hex');
      const values = {
        slug: task.id,
        version: task.version,
        status: task.status,
        title: task.title,
        format: task.format,
        schoolTypes: [...task.schoolTypes],
        schoolGrade: task.schoolGrade,
        difficulty: task.difficulty,
        estimatedMinutes: Math.round(task.estimatedMinutes),
        tags: task.tags,
        competenceCodes: [...new Set(task.subtasks.flatMap((s) => s.competences))],
        licenseSource: task.license.source,
        licenseName: task.license.license,
        attribution: task.license.attribution,
        sourceUrl: task.license.url ?? null,
        document,
        contentHash: hash,
      };
      const [row] = await tx
        .insert(tasks)
        .values(values)
        .onConflictDoUpdate({
          target: tasks.slug,
          set: { ...values, updatedAt: new Date() },
          setWhere: sql`${tasks.contentHash} <> excluded.content_hash`,
        })
        .returning({ id: tasks.id });
      if (!row) continue; // unverändert
      await tx
        .insert(taskRevisions)
        .values({ taskId: row.id, version: task.version, document, contentHash: hash })
        .onConflictDoUpdate({
          target: [taskRevisions.taskId, taskRevisions.version],
          set: { document, contentHash: hash },
        });
      imported++;
    }
    // Aus dem Repository entfernte Aufgaben zurückziehen (Antworten verweisen weiter auf sie)
    const slugs = loaded.filter((t) => t.status !== 'draft').map((t) => t.id);
    await tx
      .update(tasks)
      .set({ status: 'retired', updatedAt: new Date() })
      .where(and(ne(tasks.status, 'retired'), notInArray(tasks.slug, slugs)));
  });
  return { imported, skipped, errors: errors.length };
};
