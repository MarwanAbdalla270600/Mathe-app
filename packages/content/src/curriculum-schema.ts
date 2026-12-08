import { z } from 'zod';

export const CurriculumCompetenceSchema = z.object({
  code: z.string().min(1),
  grades: z.tuple([z.number().int().min(5).max(13), z.number().int().min(5).max(13)]),
  description: z.string().min(1),
  requires: z.array(z.string()).default([]),
  cluster: z.string().optional(),
});

export const CurriculumSchema = z.object({
  exam: z.enum(['AHS_MATHEMATIK', 'BHS_ANGEWANDTE_MATHEMATIK', 'SEK1']),
  version: z.string().min(1),
  title: z.string().min(1),
  sourceUrl: z.url().optional(),
  areas: z
    .array(
      z.object({
        code: z.string().min(1),
        name: z.string().min(1),
        chapters: z
          .array(
            z.object({
              code: z.string().min(1),
              title: z.string().min(1),
              competences: z.array(CurriculumCompetenceSchema).min(1),
            }),
          )
          .min(1),
      }),
    )
    .min(1),
});

export type Curriculum = z.infer<typeof CurriculumSchema>;
export type CurriculumCompetence = z.infer<typeof CurriculumCompetenceSchema>;

/** Alle Kompetenzen eines Katalogs als flache Liste (mit Bereich und Kapitel). */
export const flattenCurriculum = (c: Curriculum) =>
  c.areas.flatMap((area) =>
    area.chapters.flatMap((chapter) =>
      chapter.competences.map((competence) => ({
        area: area.code,
        chapter: chapter.code,
        ...competence,
      })),
    ),
  );

/** Prüft Eindeutigkeit der Codes und dass alle Voraussetzungen existieren (auch katalogübergreifend über `known`). */
export const validateCurriculum = (
  c: Curriculum,
  known: ReadonlySet<string> = new Set(),
): string[] => {
  const errors: string[] = [];
  const codes = new Set<string>();
  for (const comp of flattenCurriculum(c)) {
    if (codes.has(comp.code)) errors.push(`Doppelter Code ${comp.code}`);
    codes.add(comp.code);
    if (comp.grades[0] > comp.grades[1]) errors.push(`${comp.code}: Schulstufen-Bereich ungültig`);
  }
  for (const comp of flattenCurriculum(c)) {
    for (const r of comp.requires)
      if (!codes.has(r) && !known.has(r)) errors.push(`${comp.code}: Voraussetzung ${r} unbekannt`);
  }
  return errors;
};
