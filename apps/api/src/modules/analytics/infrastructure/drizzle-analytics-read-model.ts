import { type Database, competenceMastery, dailyActivity, simulationResults } from '@mmp/db';
import { and, asc, avg, eq, gte, max } from 'drizzle-orm';
import type { AnalyticsReadModel } from '../application/ports.js';

export const createDrizzleAnalyticsReadModel = (db: Database): AnalyticsReadModel => ({
  async mastery(userId) {
    return db
      .select({
        competenceCode: competenceMastery.competenceCode,
        theta: competenceMastery.theta,
        evidence: competenceMastery.evidence,
        attempts: competenceMastery.attempts,
        correct: competenceMastery.correct,
        lastAnsweredAt: competenceMastery.lastAnsweredAt,
        due: competenceMastery.due,
      })
      .from(competenceMastery)
      .where(eq(competenceMastery.userId, userId));
  },
  async activity(userId, sinceDay) {
    return db
      .select({
        day: dailyActivity.day,
        answers: dailyActivity.answers,
        correct: dailyActivity.correct,
        points: dailyActivity.points,
        durationMs: dailyActivity.durationMs,
      })
      .from(dailyActivity)
      .where(and(eq(dailyActivity.userId, userId), gte(dailyActivity.day, sinceDay)))
      .orderBy(asc(dailyActivity.day));
  },
  async simulationShare(userId, since) {
    const [row] = await db
      .select({ share: avg(simulationResults.share) })
      .from(simulationResults)
      .where(and(eq(simulationResults.userId, userId), gte(simulationResults.gradedAt, since)));
    return row?.share === null || row?.share === undefined ? null : Number(row.share);
  },
  async lastSimulationAt(userId) {
    const [row] = await db
      .select({ at: max(simulationResults.gradedAt) })
      .from(simulationResults)
      .where(eq(simulationResults.userId, userId));
    return row?.at ?? null;
  },
});
