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
