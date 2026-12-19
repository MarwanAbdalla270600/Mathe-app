import { readdir, readFile } from 'node:fs/promises';
import { join, relative } from 'node:path';
import yaml from 'js-yaml';
import { z } from 'zod';
import { LicenseSchema } from './task-schema.js';

const Markdown = z.string().min(1);

/**
 * Lernmodul zu einem Kapitel (ADR-0022): Kernideen je Grundkompetenz, Musterbeispiele mit
 * Lösungsweg und typische Fehler. So lernt man ein Thema auch ohne Vorwissen, bevor man übt.
 */
export const TheorySchema = z.object({
  /** Kapitel-Code aus dem Katalog, z. B. „AG 2“ */
  chapter: z.string().min(1),
  exam: z.enum(['AHS_MATHEMATIK', 'BHS_ANGEWANDTE_MATHEMATIK']),
  title: z.string().min(1),
  /** Worum geht es und wofür braucht man es? */
  intro: Markdown,
  sections: z
    .array(
      z.object({
        /** Grundkompetenzen, die dieser Abschnitt erklärt */
        competences: z.array(z.string().min(1)).min(1),
        heading: z.string().min(1),
        body: Markdown,
        /** Wichtigste Formel bzw. Merksatz (LaTeX oder Text) */
        keyFact: z.string().optional(),
      }),
    )
    .min(1),
  examples: z
    .array(
      z.object({
        competences: z.array(z.string().min(1)).min(1),
        title: z.string().min(1),
        problem: Markdown,
        steps: z.array(Markdown).min(1),
        result: Markdown,
      }),
    )
    .min(1),
  pitfalls: z.array(Markdown).default([]),
  license: LicenseSchema,
});

export type Theory = z.infer<typeof TheorySchema>;

export const THEORY_DIR_NAME = 'theory';

/** Lädt alle Lernmodule (rekursiv) und meldet Schemafehler sowie doppelte Kapitel. */
export const loadTheory = async (dir: string): Promise<Theory[]> => {
  const out: Theory[] = [];
  const seen = new Map<string, string>();
  const walk = async (d: string): Promise<void> => {
    for (const entry of (await readdir(d, { withFileTypes: true })).sort((a, b) =>
      a.name.localeCompare(b.name),
    )) {
      const path = join(d, entry.name);
      if (entry.isDirectory()) await walk(path);
      else if (entry.name.endsWith('.yaml')) {
        const rel = relative(dir, path);
        const parsed = TheorySchema.safeParse(yaml.load(await readFile(path, 'utf8')));
        if (!parsed.success)
          throw new Error(
            `${rel}: ${parsed.error.issues.map((i) => `${i.path.join('.')}: ${i.message}`).join('; ')}`,
          );
        const key = `${parsed.data.exam}/${parsed.data.chapter}`;
        if (seen.has(key)) throw new Error(`${rel}: Kapitel ${key} schon in ${seen.get(key)}`);
        seen.set(key, rel);
        out.push(parsed.data);
      }
    }
  };
  await walk(dir);
  return out;
};
