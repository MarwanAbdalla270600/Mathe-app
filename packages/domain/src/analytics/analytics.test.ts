import { describe, expect, it } from 'vitest';
import { INITIAL_MASTERY, initialBeta, masteryProbability, updateMastery } from './mastery.js';
import { computeReadiness } from './readiness.js';
import { reviewGradeFor } from './review.js';

const obs = (score: number, extra: Partial<Parameters<typeof updateMastery>[1]> = {}) => ({
  score,
  hintsUsed: 0,
  beta: 0,
  weight: 1,
  share: 1,
  ...extra,
});

describe('Kompetenzmodell', () => {
  it('steigt bei richtigen und sinkt bei falschen Antworten', () => {
    const up = updateMastery(INITIAL_MASTERY, obs(1)).state;
    const down = updateMastery(INITIAL_MASTERY, obs(0)).state;
    expect(masteryProbability(up)).toBeGreaterThan(0.5);
    expect(masteryProbability(down)).toBeLessThan(0.5);
  });

  it('wertet Hinweise ab und Simulationen höher', () => {
    const plain = updateMastery(INITIAL_MASTERY, obs(1)).state.theta;
    const hinted = updateMastery(INITIAL_MASTERY, obs(1, { hintsUsed: 2 })).state.theta;
    const exam = updateMastery(INITIAL_MASTERY, obs(1, { weight: 1.5 })).state.theta;
    expect(hinted).toBeLessThan(plain);
    expect(exam).toBeGreaterThan(plain);
  });

  it('lernt schwerer Aufgaben mehr zu, wenn sie gelöst werden', () => {
    const hard = updateMastery(INITIAL_MASTERY, obs(1, { beta: initialBeta(5) })).state.theta;
    const easy = updateMastery(INITIAL_MASTERY, obs(1, { beta: initialBeta(1) })).state.theta;
    expect(hard).toBeGreaterThan(easy);
  });

  it('macht die Lernrate mit mehr Belegen kleiner', () => {
    const fresh = updateMastery(INITIAL_MASTERY, obs(1)).state.theta;
    const experienced = updateMastery({ theta: 0, evidence: 20 }, obs(1)).state.theta;
    expect(experienced).toBeLessThan(fresh);
  });
});

describe('Matura-Bereitschaft', () => {
  const comps = [
    { code: 'AG 1.1', area: 'AG', weight: 1 },
    { code: 'FA 1.1', area: 'FA', weight: 1 },
  ];

  it('ist 0 ohne Übung und berücksichtigt die Abdeckung', () => {
    expect(computeReadiness(comps, new Map(), null).overall).toBe(0);
    const once = computeReadiness(comps, new Map([['AG 1.1', { theta: 2, evidence: 1 }]]), null);
    const thrice = computeReadiness(comps, new Map([['AG 1.1', { theta: 2, evidence: 3 }]]), null);
    expect(thrice.overall).toBeGreaterThan(once.overall);
    expect(thrice.practiced).toBe(1);
    expect(thrice.explanation[0]).toContain('1 von 2');
  });

  it('mischt Simulationsergebnisse zu 30 % ein', () => {
    expect(computeReadiness(comps, new Map(), 0.8).overall).toBeCloseTo(0.24);
  });
});

describe('reviewGradeFor', () => {
  it('leitet die FSRS-Bewertung aus dem Ergebnis ab', () => {
    expect(reviewGradeFor({ score: 0, hintsUsed: 0, durationMs: null })).toBe('again');
    expect(reviewGradeFor({ score: 1, hintsUsed: 1, durationMs: null })).toBe('hard');
    expect(reviewGradeFor({ score: 1, hintsUsed: 0, durationMs: 200_000 })).toBe('good');
    expect(reviewGradeFor({ score: 1, hintsUsed: 0, durationMs: 30_000 })).toBe('easy');
  });
});
