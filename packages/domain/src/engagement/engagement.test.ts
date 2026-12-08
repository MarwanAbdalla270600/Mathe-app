import { describe, expect, it } from 'vitest';
import { earnedBadges } from './badges.js';
import { computeStreak } from './streak.js';

describe('computeStreak', () => {
  it('zählt bis heute bzw. – wenn heute noch nichts passiert ist – bis gestern', () => {
    expect(computeStreak(['2026-12-06', '2026-12-07', '2026-12-08'], '2026-12-08')).toEqual({
      current: 3,
      longest: 3,
      activeToday: true,
    });
    expect(computeStreak(['2026-12-06', '2026-12-07'], '2026-12-08')).toMatchObject({
      current: 2,
      activeToday: false,
    });
    expect(
      computeStreak(['2026-12-01', '2026-12-02', '2026-12-03', '2026-12-06'], '2026-12-08'),
    ).toEqual({ current: 0, longest: 3, activeToday: false });
  });

  it('funktioniert über Monatsgrenzen', () => {
    expect(computeStreak(['2026-11-30', '2026-12-01'], '2026-12-01').current).toBe(2);
  });
});

describe('earnedBadges', () => {
  it('vergibt Abzeichen nach Regeln', () => {
    const ids = earnedBadges({
      totalAnswers: 60,
      longestStreak: 3,
      simulations: 1,
      bestSimulationGrade: 3,
      practicedCompetences: 4,
      masteredCompetences: 0,
      areasPracticed: 4,
      totalAreas: 4,
    });
    expect(ids).toEqual([
      'erste-antwort',
      'fleissig-50',
      'serie-3',
      'erste-simulation',
      'breit-aufgestellt',
    ]);
  });
});
