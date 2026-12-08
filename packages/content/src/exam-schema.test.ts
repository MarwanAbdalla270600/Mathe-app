import { describe, expect, it } from 'vitest';
import { loadExams } from './exam-schema.js';
import { EXAMS_DIR } from './paths.js';

describe('Prüfungs-Baupläne und Notenschlüssel', () => {
  it('sind gültig und verweisen auf existierende Notenschlüssel', async () => {
    const { blueprints, schemes } = await loadExams(EXAMS_DIR);
    expect(blueprints.length).toBeGreaterThanOrEqual(3);
    expect(schemes.every((s) => !s.official)).toBe(true); // bis offizielle Werte eingetragen sind
  });
});
