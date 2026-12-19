import { fileURLToPath } from 'node:url';
import { parseCompetenceCode } from '@mmp/domain';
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

describe('BHS- und Unterstufen-Katalog', () => {
  it('BHS: Teil A (A1–A5) und ein Teil-B-Bereich je Cluster, Codes gültig', async () => {
    const curricula = await loadCurricula(fileURLToPath(new URL('../curriculum', import.meta.url)));
    const bhs = curricula.find((c) => c.exam === 'BHS_ANGEWANDTE_MATHEMATIK')!;
    expect(bhs.areas.map((a) => a.code)).toEqual([
      'A1',
      'A2',
      'A3',
      'A4',
      'A5',
      'B-HTL',
      'B-HAK',
      'B-HUM',
      'B-BAFEP',
    ]);
    for (const c of flattenCurriculum(bhs)) {
      expect(parseCompetenceCode(c.code).ok, c.code).toBe(true);
      expect(Boolean(c.cluster), c.code).toBe(c.area.startsWith('B-'));
    }
  });

  it('Unterstufe: Schulstufen 5–8', async () => {
    const curricula = await loadCurricula(fileURLToPath(new URL('../curriculum', import.meta.url)));
    const sek1 = curricula.find((c) => c.exam === 'SEK1')!;
    for (const c of flattenCurriculum(sek1)) {
      expect(parseCompetenceCode(c.code).ok, c.code).toBe(true);
      expect(c.grades[1], c.code).toBeLessThanOrEqual(8);
    }
  });
});
