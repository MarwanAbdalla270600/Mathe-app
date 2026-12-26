import { z } from 'zod';
import { AnswerInputSchema, ConstructionRevealSchema, FigureDtoSchema } from './practice.js';

/* ---------- Aufgabenpool ---------- */

/** Eintrag im Aufgabenpool – alles, was zum Suchen, Filtern und Sortieren nötig ist. */
export const TaskPoolEntryDtoSchema = z
  .object({
    id: z.uuid(),
    slug: z.string(),
    title: z.string(),
    format: z.string(),
    schoolTypes: z.array(z.string()),
    schoolGrade: z.number().int(),
    difficulty: z.number().int(),
    estimatedMinutes: z.number(),
    competenceCodes: z.array(z.string()),
    /** Schlagwörter ohne interne Kennungen */
    tags: z.array(z.string()),
    /** Themengebiete, z. B. „Kurvendiskussion“ – für Suche und Filter */
    topics: z.array(z.string()),
    /** SRDP-Aufgabennummer, z. B. „B_414“ oder „2_112“ */
    srdpRef: z.string().nullable(),
    source: z.string(),
    /** „basis“ = Einstiegsaufgabe nur zum Üben, „matura“ = Prüfungsniveau */
    level: z.enum(['basis', 'matura']),
    /** Antwortformate der Teilaufgaben, z. B. „multiple_choice“, „gap_fill“ */
    responseKinds: z.array(z.string()),
    /** Anfang der Angabe (Klartext) für die Volltextsuche und die Vorschau */
    excerpt: z.string(),
  })
  .meta({ id: 'TaskPoolEntry' });

export const VariantQuerySchema = z.object({
  /** Seed der Variante; ohne Angabe eine zufällige */
  variant: z.coerce.number().int().min(0).max(4294967295).optional(),
});

/** Lösungen aller Teilaufgaben einer bestimmten Variante. */
export const TaskSolutionDtoSchema = z
  .object({
    variant: z.number().int(),
    subtasks: z.array(
      z.object({
        id: z.string(),
        solution: z.string(),
        scoring: z.string(),
        correctAnswer: z.string().nullable(),
        correctOptions: z.array(z.string()).nullable(),
        sampleAnswer: z.string().nullable(),
        correctConstruction: ConstructionRevealSchema.default(null),
      }),
    ),
  })
  .meta({ id: 'TaskSolution' });

/** Antwort im Aufgabenpool prüfen – wird nicht gespeichert und zählt nicht zum Lernstand. */
export const CheckAnswerSchema = z
  .object({
    variant: z.number().int().min(0).max(4294967295),
    subtaskId: z.string().min(1).max(20),
    response: AnswerInputSchema,
  })
  .meta({ id: 'CheckAnswer' });

export const CheckResultDtoSchema = z
  .object({
    status: z.enum(['correct', 'partially_correct', 'incorrect', 'invalid', 'self_assessed']),
    score: z.number(),
    maxScore: z.number(),
    optionFeedback: z.record(z.string(), z.enum(['correct', 'incorrect', 'missed'])),
    mistake: z.object({ description: z.string(), hint: z.string() }).nullable(),
    message: z.string().nullable(),
  })
  .meta({ id: 'CheckResult' });

/* ---------- Klausur zum Ausdrucken ---------- */

const PrintableItemSchema = z.object({ label: z.string(), text: z.string() });

export const PrintableTaskDtoSchema = z
  .object({
    taskId: z.uuid(),
    variant: z.number().int(),
    part: z.string(),
    title: z.string(),
    format: z.string(),
    competenceCodes: z.array(z.string()),
    context: z.string().nullable(),
    contextFigures: z.array(FigureDtoSchema),
    subtasks: z.array(
      z.object({
        id: z.string(),
        label: z.string(),
        prompt: z.string(),
        figures: z.array(FigureDtoSchema),
        points: z.number(),
        layout: z.enum(['free', 'gaps', 'list', 'statements']),
        items: z.array(PrintableItemSchema),
        answerLines: z.number().int(),
        answer: z.array(PrintableItemSchema),
        solution: z.string(),
        scoring: z.string(),
      }),
    ),
  })
  .meta({ id: 'PrintableTask' });

export const PrintExamRequestSchema = z
  .object({
    blueprintId: z.string().min(1).max(60),
    /** Inhaltsbereiche („AG“, „A2“) oder einzelne Grundkompetenzen („FA 1.4“) */
    topics: z.array(z.string().min(1).max(20)).min(1).max(80),
    /** Anzahl der Aufgaben je Teil (Teil-ID → Anzahl) */
    counts: z.record(z.string().max(10), z.number().int().min(0).max(40)),
  })
  .meta({ id: 'PrintExamRequest' });

export const PrintExamDtoSchema = z
  .object({
    title: z.string(),
    description: z.string(),
    durationMinutes: z.number().int(),
    parts: z.array(z.object({ id: z.string(), label: z.string() })),
    maxPoints: z.number(),
    tasks: z.array(PrintableTaskDtoSchema),
  })
  .meta({ id: 'PrintExam' });

export type TaskPoolEntryDto = z.infer<typeof TaskPoolEntryDtoSchema>;
export type TaskSolutionDto = z.infer<typeof TaskSolutionDtoSchema>;
export type CheckAnswer = z.infer<typeof CheckAnswerSchema>;
export type CheckResultDto = z.infer<typeof CheckResultDtoSchema>;
export type PrintableTaskDto = z.infer<typeof PrintableTaskDtoSchema>;
export type PrintExamRequest = z.infer<typeof PrintExamRequestSchema>;
export type PrintExamDto = z.infer<typeof PrintExamDtoSchema>;
