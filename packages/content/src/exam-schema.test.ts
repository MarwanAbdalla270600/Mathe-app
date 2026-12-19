import { describe, expect, it } from 'vitest';
import { loadExams } from './exam-schema.js';
import { EXAMS_DIR } from './paths.js';

describe('Prüfungs-Baupläne und Notenschlüssel', () => {
  it('sind gültig und verweisen auf existierende Notenschlüssel', async () => {
    const { blueprints, schemes } = await loadExams(EXAMS_DIR);
    expect(blueprints.length).toBeGreaterThanOrEqual(3);
    expect(schemes.every((s) => !s.official)).toBe(true); // bis offizielle Werte eingetragen sind
  });

  it('eigene Klausuren haben Zeit und Höchstzahl je Teil, feste Baupläne keine leeren Teile', async () => {
    const { blueprints } = await loadExams(EXAMS_DIR);
    const custom = blueprints.filter((b) => b.custom);
    expect(custom.map((b) => b.exam).sort()).toEqual([
      'AHS_MATHEMATIK',
      'BHS_ANGEWANDTE_MATHEMATIK',
    ]);
    for (const b of custom)
      for (const p of b.parts) {
        expect(p.minutesPerTask, `${b.id}/${p.id}`).toBeGreaterThan(0);
        expect(p.maxCount, `${b.id}/${p.id}`).toBeGreaterThanOrEqual(p.count);
      }
    for (const b of blueprints.filter((x) => !x.custom))
      expect(
        b.parts.every((p) => p.count > 0),
        b.id,
      ).toBe(true);
  });
});
