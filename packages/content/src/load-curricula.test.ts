import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { flattenCurriculum } from './curriculum-schema.js';
import { loadCurricula } from './load-curricula.js';

describe('Kompetenzkataloge', () => {
  it('lädt den AHS-Katalog vollständig und konsistent', async () => {
    const curricula = await loadCurricula(fileURLToPath(new URL('../curriculum', import.meta.url)));
    const ahs = curricula.find((c) => c.exam === 'AHS_MATHEMATIK');
    expect(ahs?.areas.map((a) => a.code)).toEqual(['AG', 'FA', 'AN', 'WS']);
    expect(flattenCurriculum(ahs!).length).toBeGreaterThan(60);
  });
});
