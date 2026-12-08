import {
  type Database,
  badges,
  competenceMastery,
  dailyActivity,
  simulationResults,
} from '@mmp/db';
import { MASTERY_CONFIG, masteryProbability } from '@mmp/domain';
import { and, count, eq, min, sum } from 'drizzle-orm';
import type { EngagementRepository } from '../application/engagement-service.js';

export const createDrizzleEngagementRepository = (db: Database): EngagementRepository => ({
  async activeDays(userId) {
    const rows = await db
      .select({ day: dailyActivity.day })
      .from(dailyActivity)
      .where(eq(dailyActivity.userId, userId));
    return rows.filter(Boolean).map((r) => r.day);
  },
  async todayAnswers(userId, day) {
    const [row] = await db
      .select({ answers: dailyActivity.answers })
      .from(dailyActivity)
      .where(and(eq(dailyActivity.userId, userId), eq(dailyActivity.day, day)));
    return row?.answers ?? 0;
  },
  async stats(userId, totalAreas) {
    const [answers] = await db
      .select({ n: sum(dailyActivity.answers) })
      .from(dailyActivity)
      .where(eq(dailyActivity.userId, userId));
    const [sims] = await db
      .select({ n: count(), best: min(simulationResults.grade) })
      .from(simulationResults)
      .where(eq(simulationResults.userId, userId));
    const mastery = await db
      .select()
      .from(competenceMastery)
      .where(eq(competenceMastery.userId, userId));
    const practiced = mastery.filter((m) => m.evidence > 0);
    return {
      totalAnswers: Number(answers?.n ?? 0),
      simulations: sims?.n ?? 0,
      bestSimulationGrade: sims?.best ?? null,
      practicedCompetences: practiced.length,
      masteredCompetences: practiced.filter(
        (m) => m.evidence >= MASTERY_CONFIG.coverageEvidence && masteryProbability(m) >= 0.8,
      ).length,
      areasPracticed: new Set(practiced.map((m) => m.competenceCode.split(' ')[0])).size,
      totalAreas,
    };
  },
  async badges(userId) {
    const rows = await db.select().from(badges).where(eq(badges.userId, userId));
    return new Map(rows.map((r) => [r.badgeId, r.earnedAt]));
  },
  async award(userId, ids) {
    if (ids.length === 0) return [];
    const rows = await db
      .insert(badges)
      .values(ids.map((badgeId) => ({ userId, badgeId })))
      .onConflictDoNothing()
      .returning({ id: badges.badgeId });
    return rows.map((r) => r.id);
  },
});
