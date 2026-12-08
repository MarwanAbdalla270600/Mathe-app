import { EXAMS_DIR, loadExams } from '@mmp/content';
import { type Database, blueprints, gradingSchemes } from '@mmp/db';

/** Notenschlüssel und Baupläne idempotent einspielen (Daten, kein Code – ADR-0014). */
export const seedExams = async (db: Database) => {
  const { blueprints: bps, schemes } = await loadExams(EXAMS_DIR);
  await db.transaction(async (tx) => {
    for (const s of schemes) {
      const values = {
        id: s.id,
        exam: s.exam,
        label: s.label,
        validFromYear: s.validFromYear,
        official: s.official,
        document: s,
      };
      await tx
        .insert(gradingSchemes)
        .values(values)
        .onConflictDoUpdate({ target: gradingSchemes.id, set: values });
    }
    for (const b of bps) {
      const values = {
        id: b.id,
        exam: b.exam,
        title: b.title,
        document: b,
        sortOrder: b.sortOrder,
      };
      await tx
        .insert(blueprints)
        .values(values)
        .onConflictDoUpdate({ target: blueprints.id, set: values });
    }
  });
  return { blueprints: bps.length, schemes: schemes.length };
};
