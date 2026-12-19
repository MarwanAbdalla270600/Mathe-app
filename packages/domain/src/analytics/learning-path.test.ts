import { describe, expect, it } from 'vitest';
import {
  isPassLevel,
  learningStage,
  levelForStage,
  levelOfTask,
  pathOrder,
} from './learning-path.js';

describe('Lernpfad', () => {
  it('ordnet Aufgaben einem Niveau zu', () => {
    expect(levelOfTask({ format: 'AHS_TYP_1', difficulty: 1 })).toBe('basis');
    expect(levelOfTask({ format: 'BHS_TEIL_A', difficulty: 2 })).toBe('basis');
    expect(levelOfTask({ format: 'AHS_TYP_1', difficulty: 3 })).toBe('matura');
    expect(levelOfTask({ format: 'AHS_TYP_2', difficulty: 1 })).toBe('anwenden');
    expect(levelOfTask({ format: 'BHS_TEIL_B', difficulty: 4 })).toBe('anwenden');
  });

  it('leitet die Stufe aus dem Kompetenzstand ab', () => {
    expect(learningStage({ mastery: null, evidence: 0 })).toBe('verstehen');
    expect(learningStage({ mastery: 0.3, evidence: 1 })).toBe('grundlagen');
    expect(learningStage({ mastery: 0.6, evidence: 2 })).toBe('matura');
    expect(learningStage({ mastery: 0.8, evidence: 2 })).toBe('anwenden');
    expect(learningStage({ mastery: 0.95, evidence: 1 })).toBe('anwenden');
    expect(learningStage({ mastery: 0.95, evidence: 4 })).toBe('sicher');
  });

  it('übt in jeder Stufe auf dem passenden Niveau', () => {
    expect(levelForStage('verstehen')).toBe('basis');
    expect(levelForStage('grundlagen')).toBe('basis');
    expect(levelForStage('matura')).toBe('matura');
    expect(levelForStage('anwenden')).toBe('anwenden');
    expect(isPassLevel('matura')).toBe(false);
    expect(isPassLevel('anwenden')).toBe(true);
  });

  it('stellt Voraussetzungen vor die Kompetenzen, die darauf aufbauen', () => {
    const order = pathOrder([
      { code: 'B', requires: ['A'] },
      { code: 'C', requires: [] },
      { code: 'A', requires: ['X'] },
      { code: 'D', requires: ['B', 'C'] },
    ]).map((c) => c.code);
    expect(order).toEqual(['A', 'B', 'C', 'D']);
  });

  it('bricht bei zirkulären Voraussetzungen nicht ab', () => {
    const order = pathOrder([
      { code: 'A', requires: ['B'] },
      { code: 'B', requires: ['A'] },
    ]).map((c) => c.code);
    expect(order.sort()).toEqual(['A', 'B']);
  });
});
