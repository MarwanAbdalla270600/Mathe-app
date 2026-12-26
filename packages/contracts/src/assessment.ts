import { z } from 'zod';
import { AnswerInputSchema, ConstructionRevealSchema, LearnerTaskDtoSchema } from './practice.js';

export const BlueprintDtoSchema = z
  .object({
    id: z.string(),
    title: z.string(),
    description: z.string(),
    durationMinutes: z.number().int(),
    /** Eigene Klausur: Themen und Anzahl wählt man selbst */
    custom: z.boolean(),
    parts: z.array(
      z.object({
        id: z.string(),
        label: z.string(),
        count: z.number().int(),
        minutesPerTask: z.number().nullable(),
        maxCount: z.number().int().nullable(),
      }),
    ),
    gradingScheme: z.object({
      label: z.string(),
      official: z.boolean(),
      validFromYear: z.number().int(),
    }),
  })
  .meta({ id: 'Blueprint' });

const SelfAssessment = z.enum(['correct', 'partial', 'incorrect']);

export const SimulationItemResultSchema = z.object({
  key: z.string(),
  taskId: z.uuid(),
  subtaskId: z.string(),
  part: z.string(),
  competences: z.array(z.string()),
  status: z.enum([
    'correct',
    'partially_correct',
    'incorrect',
    'unanswered',
    'needs_self_assessment',
  ]),
  score: z.number(),
  maxScore: z.number(),
  optionFeedback: z.record(z.string(), z.enum(['correct', 'incorrect', 'missed'])),
  mistake: z.object({ description: z.string(), hint: z.string() }).nullable(),
  solution: z.string(),
  correctAnswer: z.string().nullable(),
  correctOptions: z.array(z.string()).nullable(),
  sampleAnswer: z.string().nullable(),
  correctConstruction: ConstructionRevealSchema.default(null),
  selfAssessment: SelfAssessment.nullable(),
});

export const SimulationResultDtoSchema = z
  .object({
    grade: z.number().int().min(1).max(5),
    gradeLabel: z.string(),
    points: z.number(),
    maxPoints: z.number(),
    share: z.number(),
    explanation: z.array(z.string()),
    scheme: z.object({ label: z.string(), official: z.boolean(), validFromYear: z.number().int() }),
    compensationExamPossible: z.boolean(),
    /** Offene Antworten sind noch nicht selbst eingeschätzt → Note vorläufig */
    provisional: z.boolean(),
    parts: z.array(
      z.object({ id: z.string(), label: z.string(), points: z.number(), max: z.number() }),
    ),
    byArea: z.array(z.object({ area: z.string(), points: z.number(), max: z.number() })),
    items: z.array(SimulationItemResultSchema),
    previous: z
      .object({ grade: z.number().int(), share: z.number(), submittedAt: z.string() })
      .nullable(),
  })
  .meta({ id: 'SimulationResult' });

export const SimulationDtoSchema = z
  .object({
    id: z.uuid(),
    blueprint: BlueprintDtoSchema,
    status: z.enum(['in_progress', 'submitted', 'expired']),
    startedAt: z.string(),
    deadline: z.string(),
    submittedAt: z.string().nullable(),
    /** Serverzeit zum Abgleich der Uhr im Browser */
    serverNow: z.string(),
    revision: z.number().int(),
    items: z.array(z.object({ part: z.string(), task: LearnerTaskDtoSchema })),
    answers: z.record(z.string(), AnswerInputSchema),
    result: SimulationResultDtoSchema.nullable(),
  })
  .meta({ id: 'Simulation' });

export const SimulationSummaryDtoSchema = z
  .object({
    id: z.uuid(),
    blueprintId: z.string(),
    title: z.string(),
    status: z.enum(['in_progress', 'submitted', 'expired']),
    startedAt: z.string(),
    deadline: z.string(),
    grade: z.number().int().nullable(),
    share: z.number().nullable(),
  })
  .meta({ id: 'SimulationSummary' });

export const StartSimulationSchema = z
  .object({
    blueprintId: z.string().min(1).max(60),
    /** Nur für Baupläne mit `custom: true` */
    custom: z
      .object({
        /** Inhaltsbereiche („AG“, „A2“) oder einzelne Grundkompetenzen („FA 1.4“) */
        topics: z.array(z.string().min(1).max(20)).min(1).max(80),
        /** Anzahl der Aufgaben je Teil (Teil-ID → Anzahl) */
        counts: z.record(z.string().max(10), z.number().int().min(0).max(40)),
      })
      .optional(),
  })
  .meta({ id: 'StartSimulation' });

export const SaveAnswersSchema = z
  .object({
    revision: z.number().int().min(0),
    answers: z.record(z.string().max(80), AnswerInputSchema),
  })
  .meta({ id: 'SaveAnswers' });

export const SubmitSimulationSchema = z
  .object({ answers: z.record(z.string().max(80), AnswerInputSchema).optional() })
  .meta({ id: 'SubmitSimulation' });

export const SelfAssessSchema = z
  .object({ assessments: z.record(z.string().max(80), SelfAssessment) })
  .meta({ id: 'SelfAssess' });

export type BlueprintDto = z.infer<typeof BlueprintDtoSchema>;
export type SimulationDto = z.infer<typeof SimulationDtoSchema>;
export type SimulationResultDto = z.infer<typeof SimulationResultDtoSchema>;
export type SimulationItemResult = z.infer<typeof SimulationItemResultSchema>;
export type SimulationSummaryDto = z.infer<typeof SimulationSummaryDtoSchema>;
export type SaveAnswers = z.infer<typeof SaveAnswersSchema>;
