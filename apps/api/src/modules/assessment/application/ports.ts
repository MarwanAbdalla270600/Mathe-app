import type { Blueprint } from '@mmp/content';
import type { SimulationResultDto } from '@mmp/contracts';
import type { AnswerInput, DomainEvent, GradingScheme, SimulationStatus } from '@mmp/domain';

export interface SimulationItem {
  readonly taskId: string;
  readonly version: number;
  readonly part: string;
}

export interface SimulationRecord {
  readonly id: string;
  readonly userId: string;
  readonly blueprintId: string;
  readonly gradingSchemeId: string;
  readonly status: SimulationStatus;
  readonly startedAt: Date;
  readonly deadline: Date;
  readonly submittedAt: Date | null;
  readonly items: readonly SimulationItem[];
  /** Eigene Klausur: der tatsächlich gewählte Bauplan, sonst `null` */
  readonly customBlueprint: Blueprint | null;
  readonly answers: Readonly<Record<string, AnswerInput>>;
  readonly revision: number;
  readonly result: SimulationResultDto | null;
}

export interface AssessmentRepository {
  listBlueprints(exam: string): Promise<{ blueprint: Blueprint; scheme: GradingScheme }[]>;
  findBlueprint(id: string): Promise<{ blueprint: Blueprint; scheme: GradingScheme } | null>;
  findScheme(id: string): Promise<GradingScheme | null>;
  create(
    sim: Omit<
      SimulationRecord,
      'id' | 'status' | 'submittedAt' | 'answers' | 'revision' | 'result'
    >,
  ): Promise<SimulationRecord>;
  find(id: string, userId: string): Promise<SimulationRecord | null>;
  list(userId: string): Promise<SimulationRecord[]>;
  /** @returns neue Revision oder `null` bei Konflikt (optimistisches Sperren) */
  saveAnswers(
    id: string,
    expectedRevision: number,
    answers: Record<string, AnswerInput>,
  ): Promise<number | null>;
  /** Abschluss bzw. Neubewertung inkl. Event (Transactional Outbox) */
  finalize(
    id: string,
    update: {
      status: SimulationStatus;
      submittedAt: Date;
      answers: Record<string, AnswerInput>;
      result: SimulationResultDto;
    },
    event: DomainEvent | null,
  ): Promise<void>;
  /** Letztes abgeschlossenes Ergebnis desselben Bauplans vor `before` */
  previous(userId: string, blueprintId: string, before: Date): Promise<SimulationRecord | null>;
}
