import { CURRICULUM_DIR, loadCurricula } from '@mmp/content';
import {
  type Database,
  catalogs,
  chapters,
  competences,
  contentAreas,
  prerequisites,
} from '@mmp/db';
import { sql } from 'drizzle-orm';

/**
 * Spielt alle Kompetenzkataloge idempotent ein. Kompetenzen sind über ihren Code stabil,
 * weil andere Contexts nur Codes (nicht IDs) speichern.
 */
export const seedCurriculum = async (db: Database): Promise<number> => {
  const curricula = await loadCurricula(CURRICULUM_DIR);
  let count = 0;
  await db.transaction(async (tx) => {
    const idByCode = new Map<string, string>();
    const pending: { code: string; requires: string[] }[] = [];
    for (const c of curricula) {
      const [catalog] = await tx
        .insert(catalogs)
        .values({
          exam: c.exam,
          version: c.version,
          title: c.title,
          sourceUrl: c.sourceUrl ?? null,
          publishedAt: new Date(),
        })
        .onConflictDoUpdate({
          target: [catalogs.exam, catalogs.version],
          set: { title: c.title, sourceUrl: c.sourceUrl ?? null },
        })
        .returning();
      for (const [ai, area] of c.areas.entries()) {
        const [a] = await tx
          .insert(contentAreas)
          .values({ catalogId: catalog!.id, code: area.code, name: area.name, sortOrder: ai })
          .onConflictDoUpdate({
            target: [contentAreas.catalogId, contentAreas.code],
            set: { name: area.name, sortOrder: ai },
          })
          .returning();
        for (const [ci, chapter] of area.chapters.entries()) {
          const [ch] = await tx
            .insert(chapters)
            .values({
              contentAreaId: a!.id,
              code: chapter.code,
              title: chapter.title,
              sortOrder: ci,
            })
            .onConflictDoUpdate({
              target: [chapters.contentAreaId, chapters.code],
              set: { title: chapter.title, sortOrder: ci },
            })
            .returning();
          for (const [ki, comp] of chapter.competences.entries()) {
            const values = {
              chapterId: ch!.id,
              code: comp.code,
              description: comp.description,
              minGrade: comp.grades[0],
              maxGrade: comp.grades[1],
              cluster: comp.cluster ?? null,
              sortOrder: ki,
            };
            const [k] = await tx
              .insert(competences)
              .values(values)
              .onConflictDoUpdate({ target: competences.code, set: values })
              .returning();
            idByCode.set(comp.code, k!.id);
            pending.push({ code: comp.code, requires: comp.requires });
            count++;
          }
        }
      }
    }
    await tx.execute(sql`delete from curriculum.prerequisites`);
    const rows = pending.flatMap((p) =>
      p.requires.map((r) => ({
        competenceId: idByCode.get(p.code)!,
        requiresCompetenceId: idByCode.get(r)!,
      })),
    );
    if (rows.length) await tx.insert(prerequisites).values(rows);
  });
  return count;
};
