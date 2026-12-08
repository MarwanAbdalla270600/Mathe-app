import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import yaml from 'js-yaml';
import {
  type Curriculum,
  CurriculumSchema,
  flattenCurriculum,
  validateCurriculum,
} from './curriculum-schema.js';

/** Lädt alle Kataloge aus `curriculum/*.yaml` und validiert sie gemeinsam (Voraussetzungen dürfen katalogübergreifend sein). */
export const loadCurricula = async (dir: string): Promise<Curriculum[]> => {
  const files = (await readdir(dir)).filter((f) => f.endsWith('.yaml')).sort();
  const curricula = await Promise.all(
    files.map(async (f) => {
      const parsed = CurriculumSchema.safeParse(yaml.load(await readFile(join(dir, f), 'utf8')));
      if (!parsed.success)
        throw new Error(
          `${f}: ${parsed.error.issues.map((i) => `${i.path.join('.')}: ${i.message}`).join('; ')}`,
        );
      return parsed.data;
    }),
  );
  const allCodes = new Set(curricula.flatMap((c) => flattenCurriculum(c).map((x) => x.code)));
  const errors = curricula.flatMap((c) =>
    validateCurriculum(c, allCodes).map((e) => `${c.exam}: ${e}`),
  );
  if (errors.length) throw new Error(`Ungültige Kataloge:\n${errors.join('\n')}`);
  return curricula;
};
