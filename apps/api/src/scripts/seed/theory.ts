import { THEORY_DIR, loadTheory } from '@mmp/content';
import { type Database, theory } from '@mmp/db';

/** Lernmodule idempotent einspielen (ADR-0022). */
export const seedTheory = async (db: Database): Promise<number> => {
  const modules = await loadTheory(THEORY_DIR);
  await db.transaction(async (tx) => {
    for (const m of modules) {
      const values = { exam: m.exam, chapter: m.chapter, title: m.title, document: m };
      await tx
        .insert(theory)
        .values(values)
        .onConflictDoUpdate({
          target: [theory.exam, theory.chapter],
          set: { title: m.title, document: m, updatedAt: new Date() },
        });
    }
  });
  return modules.length;
};
