import { describe, expect, it } from 'vitest';
import {
  DEFAULT_DAILY_GOAL,
  type EngagementRepository,
  EngagementService,
} from './engagement-service.js';

const repo = (
  activeDays: string[],
  answers: number,
): EngagementRepository & { awarded: Set<string> } => {
  const awarded = new Set<string>();
  return {
    awarded,
    activeDays: async () => activeDays,
    todayAnswers: async () => 3,
    stats: async (_u, totalAreas) => ({
      totalAnswers: answers,
      simulations: 0,
      bestSimulationGrade: null,
      practicedCompetences: 1,
      masteredCompetences: 0,
      areasPracticed: 1,
      totalAreas,
    }),
    badges: async () => new Map([...awarded].map((id) => [id, new Date('2026-12-08T10:00Z')])),
    async award(_u, ids) {
      const fresh = ids.filter((id) => !awarded.has(id));
      fresh.forEach((id) => awarded.add(id));
      return fresh;
    },
  };
};

const clock = { now: () => new Date('2026-12-08T10:00Z') };

describe('EngagementService', () => {
  it('liefert Serie, Standard-Tagesziel und alle Abzeichen', async () => {
    const svc = new EngagementService(repo(['2026-12-06', '2026-12-07'], 0), clock);
    const o = await svc.overview('u', { dailyGoal: null, remindersEnabled: false, totalAreas: 4 });
    expect(o.streak).toMatchObject({ current: 2, activeToday: false });
    expect(o.dailyGoal).toBe(DEFAULT_DAILY_GOAL);
    expect(o.today.answers).toBe(3);
    expect(o.badges.every((b) => b.earnedAt === null)).toBe(true);
  });

  it('vergibt Abzeichen idempotent', async () => {
    const r = repo(['2026-12-08'], 1);
    const svc = new EngagementService(r, clock);
    const first = await svc.evaluateBadges('u', 4);
    expect(first.length).toBeGreaterThan(0);
    expect(await svc.evaluateBadges('u', 4)).toEqual([]);
    const o = await svc.overview('u', { dailyGoal: 10, remindersEnabled: true, totalAreas: 4 });
    expect(
      o.badges
        .filter((b) => b.earnedAt)
        .map((b) => b.id)
        .sort(),
    ).toEqual([...first].sort());
  });
});
