import type { CompetenceProgress } from '@mmp/contracts';
import { describe, expect, it } from 'vitest';
import type { CatalogCompetence } from '../../analytics/index.js';
import { buildLearningPath } from './learning-path.js';

const comp = (code: string, requires: string[] = []): CatalogCompetence => ({
  code,
  description: code,
  area: code.split(' ')[0]!,
  chapter: code.split('.')[0]!,
  minGrade: 9,
  requires,
});
const prog = (code: string, mastery: number | null, evidence = 2): CompetenceProgress => ({
  code,
  description: code,
  area: code.split(' ')[0]!,
  mastery,
  evidence,
  attempts: 3,
  correct: 2,
  due: null,
  uncertain: false,
});

const catalog = [comp('AG 2.2', ['AG 2.1']), comp('AG 2.1'), comp('FA 1.1')];

describe('Lernpfad', () => {
  it('beginnt ohne Vorwissen mit der ersten Voraussetzung', () => {
    const path = buildLearningPath('AHS_MATHEMATIK', catalog, []);
    expect(path.phase).toBe('breite');
    expect(path.next).toMatchObject({ competence: 'AG 2.1', stage: 'verstehen', level: 'basis' });
    expect(path.areas[0]!.competences.map((c) => c.code)).toEqual(['AG 2.1', 'AG 2.2']);
  });

  it('sperrt Kompetenzen, deren Voraussetzungen noch nicht sitzen', () => {
    const path = buildLearningPath('AHS_MATHEMATIK', catalog, [prog('AG 2.1', 0.3)]);
    expect(path.areas[0]!.competences.find((c) => c.code === 'AG 2.2')!.locked).toBe(true);
    expect(path.next).toMatchObject({ competence: 'AG 2.1', stage: 'grundlagen' });
  });

  it('macht laufende Kompetenzen vor neuen fertig', () => {
    const path = buildLearningPath('AHS_MATHEMATIK', catalog, [
      prog('AG 2.1', 0.8),
      prog('FA 1.1', 0.6),
    ]);
    expect(path.next).toMatchObject({ competence: 'FA 1.1', stage: 'matura', level: 'matura' });
  });

  it('wechselt nach der Breite in die Tiefe (Textaufgaben)', () => {
    const path = buildLearningPath('AHS_MATHEMATIK', catalog, [
      prog('AG 2.1', 0.95, 5),
      prog('AG 2.2', 0.8),
      prog('FA 1.1', 0.85),
    ]);
    expect(path.phase).toBe('tiefe');
    expect(path.passCoverage).toBe(1);
    expect(path.next).toMatchObject({ competence: 'AG 2.2', level: 'anwenden' });
  });
});
