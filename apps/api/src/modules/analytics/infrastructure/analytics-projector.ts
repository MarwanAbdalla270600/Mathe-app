import {
  type Database,
  competenceMastery,
  dailyActivity,
  processedEvents,
  simulationResults,
  subtaskDifficulty,
} from '@mmp/db';
import {
  type AnswerRecorded,
  INITIAL_MASTERY,
  MASTERY_CONFIG,
  initialBeta,
  reviewGradeFor,
  updateMastery,
} from '@mmp/domain';
import { and, eq, sql } from 'drizzle-orm';
import { type Card, Rating, createEmptyCard, fsrs } from 'ts-fsrs';
import type { EventConsumer, PublishedEvent } from '../../../shared/events/outbox-dispatcher.js';

/** Für Kompetenzen ohne Lernschritte im Minutenbereich – Wiederholungen ab einem Tag. */
const scheduler = fsrs({ enable_short_term: false });
const RATING = {
  again: Rating.Again,
  hard: Rating.Hard,
  good: Rating.Good,
  easy: Rating.Easy,
} as const;

interface Evidence {
  readonly taskId: string;
  readonly subtaskId: string;
  readonly competenceCodes: readonly string[];
  readonly score: number;
  readonly maxScore: number;
  readonly hintsUsed: number;
  readonly difficulty: number;
  readonly durationMs: number | null;
}

interface SimulationGraded {
  readonly simulationId: string;
  readonly userId: string;
  readonly grade: number;
  readonly share: number;
  readonly items: readonly Omit<Evidence, 'hintsUsed' | 'durationMs'>[];
}

/** Kalendertag in Wien (Streaks und Tagesstatistik richten sich nach österreichischer Zeit). */
export const viennaDay = (d: Date): string =>
  d.toLocaleDateString('sv-SE', { timeZone: 'Europe/Vienna' });

type Tx = Parameters<Parameters<Database['transaction']>[0]>[0];

/**
 * Projektion: aus Antworten (Practice) und Simulationen (Assessment) werden Beherrschung,
 * Wiederholungsplan, Aufgabenschwierigkeit und Tagesaktivität abgeleitet.
 */
export const createAnalyticsProjector = (db: Database): EventConsumer => {
  const apply = async (tx: Tx, userId: string, ev: Evidence, at: Date, weight: number) => {
    const share = 1 / Math.max(1, ev.competenceCodes.length);
    const [d] = await tx
      .select()
      .from(subtaskDifficulty)
      .where(
        and(eq(subtaskDifficulty.taskId, ev.taskId), eq(subtaskDifficulty.subtaskId, ev.subtaskId)),
      );
    let beta = d?.beta ?? initialBeta(ev.difficulty);
    const score = ev.maxScore > 0 ? ev.score / ev.maxScore : 0;

    for (const code of ev.competenceCodes) {
      const [row] = await tx
        .select()
        .from(competenceMastery)
        .where(
          and(eq(competenceMastery.userId, userId), eq(competenceMastery.competenceCode, code)),
        );
      const updated = updateMastery(
        row ? { theta: row.theta, evidence: row.evidence } : INITIAL_MASTERY,
        {
          score,
          hintsUsed: ev.hintsUsed,
          beta,
          weight,
          share,
        },
      );
      beta = updated.beta;
      const previous = row?.card ? (row.card as Card) : createEmptyCard(at);
      const card = scheduler.next(
        previous,
        at,
        RATING[reviewGradeFor({ score, hintsUsed: ev.hintsUsed, durationMs: ev.durationMs })],
      ).card;
      const values = {
        theta: updated.state.theta,
        evidence: updated.state.evidence,
        attempts: (row?.attempts ?? 0) + 1,
        correct: (row?.correct ?? 0) + (score >= 1 ? 1 : 0),
        lastAnsweredAt: row?.lastAnsweredAt && row.lastAnsweredAt > at ? row.lastAnsweredAt : at,
        card,
        due: card.due,
        updatedAt: new Date(),
      };
      await tx
        .insert(competenceMastery)
        .values({ userId, competenceCode: code, ...values })
        .onConflictDoUpdate({
          target: [competenceMastery.userId, competenceMastery.competenceCode],
          set: values,
        });
    }

    await tx
      .insert(subtaskDifficulty)
      .values({ taskId: ev.taskId, subtaskId: ev.subtaskId, beta, answers: 1 })
      .onConflictDoUpdate({
        target: [subtaskDifficulty.taskId, subtaskDifficulty.subtaskId],
        set: { beta, answers: sql`${subtaskDifficulty.answers} + 1` },
      });

    await tx
      .insert(dailyActivity)
      .values({
        userId,
        day: viennaDay(at),
        answers: 1,
        correct: score >= 1 ? 1 : 0,
        points: ev.score,
        durationMs: ev.durationMs ?? 0,
      })
      .onConflictDoUpdate({
        target: [dailyActivity.userId, dailyActivity.day],
        set: {
          answers: sql`${dailyActivity.answers} + 1`,
          correct: sql`${dailyActivity.correct} + ${score >= 1 ? 1 : 0}`,
          points: sql`${dailyActivity.points} + ${ev.score}`,
          durationMs: sql`${dailyActivity.durationMs} + ${ev.durationMs ?? 0}`,
        },
      });
  };

  return {
    name: 'analytics',
    types: ['practice.answer_recorded', 'assessment.simulation_graded', 'assessment.self_assessed'],
    async handle(event: PublishedEvent) {
      await db.transaction(async (tx) => {
        const fresh = await tx
          .insert(processedEvents)
          .values({ consumer: 'analytics', eventId: event.eventId })
          .onConflictDoNothing()
          .returning();
        if (fresh.length === 0) return;

        if (event.type === 'practice.answer_recorded') {
          const p = event.payload as AnswerRecorded['payload'];
          await apply(
            tx,
            p.userId,
            p,
            new Date(p.answeredAt),
            p.origin === 'exam' ? MASTERY_CONFIG.examWeight : 1,
          );
          return;
        }
        const p = event.payload as SimulationGraded;
        for (const item of p.items) {
          await apply(
            tx,
            p.userId,
            { ...item, hintsUsed: 0, durationMs: null },
            event.occurredAt,
            MASTERY_CONFIG.examWeight,
          );
        }
        if (
          event.type === 'assessment.simulation_graded' ||
          event.type === 'assessment.self_assessed'
        ) {
          await tx
            .insert(simulationResults)
            .values({
              simulationId: p.simulationId,
              userId: p.userId,
              share: p.share,
              grade: p.grade,
              gradedAt: event.occurredAt,
            })
            .onConflictDoUpdate({
              target: simulationResults.simulationId,
              set: { share: p.share, grade: p.grade },
            });
        }
      });
    },
  };
};
