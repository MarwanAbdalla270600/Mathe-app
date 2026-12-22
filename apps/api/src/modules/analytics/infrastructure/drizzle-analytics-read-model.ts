import {
  type Database,
  competenceMastery,
  dailyActivity,
  simulationResults,
  subtaskDifficulty,
} from '@mmp/db';
import { and, asc, avg, eq, gte, max, sql, sum } from 'drizzle-orm';
import type { AnalyticsReadModel } from '../application/ports.js';

export const createDrizzleAnalyticsReadModel = (db: Database): AnalyticsReadModel => ({
  async topics(userId, schoolType) {
    const st = schoolType ? sql`and ${schoolType} = any(k.school_types)` : sql``;
    const { rows } = await db.execute<{
      topic: string;
      tasks: number;
      attempted: number;
      answers: number;
      score: number;
      max_score: number;
      recent_score: number;
      recent_max: number;
      last_at: Date | string | null;
    }>(sql`
      with avail as (
        select t.topic, count(*)::int as tasks
        from content.tasks k, jsonb_array_elements_text(k.document->'topics') t(topic)
        where k.status not in ('retired', 'draft') ${st}
        group by t.topic
      ),
      mine as (
        select t.topic, a.task_id, a.score::float as score, a.max_score::float as max_score,
               a.answered_at,
               row_number() over (partition by t.topic order by a.answered_at desc) as rn
        from practice.attempts a
        join content.tasks k on k.id = a.task_id,
             jsonb_array_elements_text(k.document->'topics') t(topic)
        where a.user_id = ${userId}
      )
      select v.topic, v.tasks,
             count(distinct m.task_id)::int as attempted,
             count(m.task_id)::int as answers,
             coalesce(sum(m.score), 0)::float as score,
             coalesce(sum(m.max_score), 0)::float as max_score,
             coalesce(sum(m.score) filter (where m.rn <= 10), 0)::float as recent_score,
             coalesce(sum(m.max_score) filter (where m.rn <= 10), 0)::float as recent_max,
             max(m.answered_at) as last_at
      from avail v left join mine m on m.topic = v.topic
      group by v.topic, v.tasks
    `);
    return rows.map((r) => ({
      topic: r.topic,
      tasks: Number(r.tasks),
      attempted: Number(r.attempted),
      answers: Number(r.answers),
      score: Number(r.score),
      maxScore: Number(r.max_score),
      recentScore: Number(r.recent_score),
      recentMax: Number(r.recent_max),
      lastAnsweredAt: r.last_at ? new Date(r.last_at) : null,
    }));
  },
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
  async taskStatistics() {
    const rows = await db
      .select({
        taskId: subtaskDifficulty.taskId,
        answers: sum(subtaskDifficulty.answers),
        beta: avg(subtaskDifficulty.beta),
      })
      .from(subtaskDifficulty)
      .groupBy(subtaskDifficulty.taskId);
    return new Map(
      rows.map((r) => [r.taskId, { answers: Number(r.answers ?? 0), beta: Number(r.beta ?? 0) }]),
    );
  },
  async lastSimulationAt(userId) {
    const [row] = await db
      .select({ at: max(simulationResults.gradedAt) })
      .from(simulationResults)
      .where(eq(simulationResults.userId, userId));
    return row?.at ?? null;
  },
});
