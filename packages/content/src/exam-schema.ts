import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import yaml from 'js-yaml';
import { z } from 'zod';

const Exam = z.enum(['AHS_MATHEMATIK', 'BHS_ANGEWANDTE_MATHEMATIK', 'SEK1']);
const Format = z.enum(['AHS_TYP_1', 'AHS_TYP_2', 'BHS_TEIL_A', 'BHS_TEIL_B', 'SEK1']);

/** Bauplan einer Prüfungssimulation: welche Teile, wie viele Aufgaben, wie lange. */
export const BlueprintSchema = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  exam: Exam,
  title: z.string().min(1),
  description: z.string().min(1),
  durationMinutes: z.number().int().positive().max(300),
  gradingSchemeId: z.string(),
  /** Nur für diese Schultypen anbieten (leer = alle der Prüfung) */
  schoolTypes: z.array(z.string()).default([]),
  /** Für BHS Teil B: Cluster */
  cluster: z.string().optional(),
  parts: z
    .array(
      z.object({
        id: z.string().min(1),
        label: z.string().min(1),
        format: Format,
        count: z.number().int().positive(),
        /** Aufgaben gleichmäßig auf diese Inhaltsbereiche (Kompetenz-Präfixe) verteilen */
        areas: z.array(z.string()).default([]),
      }),
    )
    .min(1),
  sortOrder: z.number().int().default(0),
});

export const GradingSchemeSchema = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  exam: Exam,
  label: z.string().min(1),
  validFromYear: z.number().int().min(2015).max(2100),
  official: z.boolean(),
  source: z.string().min(1),
  thresholds: z
    .array(
      z.object({
        grade: z.union([z.literal(1), z.literal(2), z.literal(3), z.literal(4)]),
        minShare: z.number().gt(0).lte(1),
      }),
    )
    .length(4),
  passRule: z
    .object({
      part: z.string(),
      minShare: z.number().gt(0).lte(1),
      creditFrom: z.string().optional(),
    })
    .optional(),
});

export type Blueprint = z.infer<typeof BlueprintSchema>;
export type GradingSchemeDocument = z.infer<typeof GradingSchemeSchema>;

const loadDir = async <T>(dir: string, schema: z.ZodType<T>): Promise<T[]> => {
  const files = (await readdir(dir)).filter((f) => f.endsWith('.yaml')).sort();
  return Promise.all(
    files.map(async (f) => {
      const parsed = schema.safeParse(yaml.load(await readFile(join(dir, f), 'utf8')));
      if (!parsed.success)
        throw new Error(
          `${f}: ${parsed.error.issues.map((i) => `${i.path.join('.')}: ${i.message}`).join('; ')}`,
        );
      return parsed.data;
    }),
  );
};

/** Lädt Baupläne und Notenschlüssel und prüft die Verweise zwischen ihnen. */
export const loadExams = async (examsDir: string) => {
  const blueprints = await loadDir(join(examsDir, 'blueprints'), BlueprintSchema);
  const schemes = await loadDir(join(examsDir, 'grading'), GradingSchemeSchema);
  const schemeIds = new Set(schemes.map((s) => s.id));
  for (const b of blueprints) {
    if (!schemeIds.has(b.gradingSchemeId))
      throw new Error(`${b.id}: Notenschlüssel „${b.gradingSchemeId}“ fehlt`);
    const scheme = schemes.find((s) => s.id === b.gradingSchemeId)!;
    if (scheme.passRule && !b.parts.some((p) => p.id === scheme.passRule!.part))
      throw new Error(
        `${b.id}: Teil „${scheme.passRule.part}“ aus dem Notenschlüssel fehlt im Bauplan`,
      );
  }
  return { blueprints, schemes };
};
