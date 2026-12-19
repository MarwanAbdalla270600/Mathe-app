import type { Blueprint, GradingSchemeDocument } from '@mmp/content';
import type { SimulationResultDto } from '@mmp/contracts';
import { type Database, blueprints, gradingSchemes, outbox, simulations } from '@mmp/db';
import type { AnswerInput, GradingScheme } from '@mmp/domain';
import { and, asc, desc, eq, isNotNull, lt, sql } from 'drizzle-orm';
import { randomUUID } from 'node:crypto';
import type {
  AssessmentRepository,
  SimulationItem,
  SimulationRecord,
} from '../application/ports.js';

type Row = typeof simulations.$inferSelect;

const toRecord = (r: Row): SimulationRecord => ({
  id: r.id,
  userId: r.userId,
  blueprintId: r.blueprintId,
  gradingSchemeId: r.gradingSchemeId,
  status: r.status as SimulationRecord['status'],
  startedAt: r.startedAt,
  deadline: r.deadline,
  submittedAt: r.submittedAt,
  items: r.items as SimulationItem[],
  customBlueprint: (r.customBlueprint as Blueprint | null) ?? null,
  answers: r.answers as Record<string, AnswerInput>,
  revision: r.revision,
  result: (r.result as SimulationResultDto | null) ?? null,
});

export const createDrizzleAssessmentRepository = (db: Database): AssessmentRepository => {
  const loadPair = async (where: ReturnType<typeof eq>) => {
    const rows = await db
      .select({ blueprint: blueprints.document, scheme: gradingSchemes.document })
      .from(blueprints)
      .innerJoin(
        gradingSchemes,
        eq(gradingSchemes.id, sql`${blueprints.document}->>'gradingSchemeId'`),
      )
      .where(where)
      .orderBy(asc(blueprints.sortOrder));
    return rows.map((r) => ({
      blueprint: r.blueprint as Blueprint,
      scheme: r.scheme as GradingSchemeDocument as GradingScheme,
    }));
  };

  return {
    listBlueprints: (exam) => loadPair(eq(blueprints.exam, exam)),
    async findBlueprint(id) {
      return (await loadPair(eq(blueprints.id, id)))[0] ?? null;
    },
    async findScheme(id) {
      const [row] = await db
        .select({ d: gradingSchemes.document })
        .from(gradingSchemes)
        .where(eq(gradingSchemes.id, id));
      return row ? (row.d as GradingScheme) : null;
    },
    async create(s) {
      const [row] = await db
        .insert(simulations)
        .values({ ...s, items: [...s.items] })
        .returning();
      return toRecord(row!);
    },
    async find(id, userId) {
      const [row] = await db
        .select()
        .from(simulations)
        .where(and(eq(simulations.id, id), eq(simulations.userId, userId)));
      return row ? toRecord(row) : null;
    },
    async list(userId) {
      const rows = await db
        .select()
        .from(simulations)
        .where(eq(simulations.userId, userId))
        .orderBy(desc(simulations.startedAt))
        .limit(50);
      return rows.map(toRecord);
    },
    async saveAnswers(id, expectedRevision, answers) {
      const rows = await db
        .update(simulations)
        .set({ answers, revision: expectedRevision + 1 })
        .where(
          and(
            eq(simulations.id, id),
            eq(simulations.revision, expectedRevision),
            eq(simulations.status, 'in_progress'),
          ),
        )
        .returning({ revision: simulations.revision });
      return rows[0]?.revision ?? null;
    },
    async finalize(id, update, event) {
      await db.transaction(async (tx) => {
        await tx
          .update(simulations)
          .set({ ...update, revision: sql`${simulations.revision} + 1` })
          .where(eq(simulations.id, id));
        if (event) {
          await tx.insert(outbox).values({
            eventId: randomUUID(),
            type: event.type,
            aggregateId: id,
            payload: event.payload,
            occurredAt: event.occurredAt,
          });
        }
      });
    },
    async previous(userId, blueprintId, before) {
      const [row] = await db
        .select()
        .from(simulations)
        .where(
          and(
            eq(simulations.userId, userId),
            eq(simulations.blueprintId, blueprintId),
            lt(simulations.startedAt, before),
            isNotNull(simulations.result),
          ),
        )
        .orderBy(desc(simulations.startedAt))
        .limit(1);
      return row ? toRecord(row) : null;
    },
  };
};
