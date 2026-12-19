import { z } from 'zod';

export const CompetenceDtoSchema = z
  .object({
    code: z.string(),
    description: z.string(),
    minGrade: z.number().int(),
    maxGrade: z.number().int(),
    cluster: z.string().nullable(),
    requires: z.array(z.string()),
  })
  .meta({ id: 'Competence' });

export const CatalogDtoSchema = z
  .object({
    exam: z.string(),
    version: z.string(),
    title: z.string(),
    sourceUrl: z.string().nullable(),
    areas: z.array(
      z.object({
        code: z.string(),
        name: z.string(),
        chapters: z.array(
          z.object({
            code: z.string(),
            title: z.string(),
            competences: z.array(CompetenceDtoSchema),
          }),
        ),
      }),
    ),
  })
  .meta({ id: 'Catalog' });

export type CompetenceDto = z.infer<typeof CompetenceDtoSchema>;
export type CatalogDto = z.infer<typeof CatalogDtoSchema>;

/** Lernmodul eines Kapitels (ADR-0022) */
export const TheoryDtoSchema = z
  .object({
    chapter: z.string(),
    exam: z.string(),
    title: z.string(),
    intro: z.string(),
    sections: z.array(
      z.object({
        competences: z.array(z.string()),
        heading: z.string(),
        body: z.string(),
        keyFact: z.string().optional(),
      }),
    ),
    examples: z.array(
      z.object({
        competences: z.array(z.string()),
        title: z.string(),
        problem: z.string(),
        steps: z.array(z.string()),
        result: z.string(),
      }),
    ),
    pitfalls: z.array(z.string()),
    license: z.object({
      source: z.string(),
      license: z.string(),
      attribution: z.string(),
      url: z.string().optional(),
    }),
  })
  .meta({ id: 'Theory' });

export type TheoryDto = z.infer<typeof TheoryDtoSchema>;
