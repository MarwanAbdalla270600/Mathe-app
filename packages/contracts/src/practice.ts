import { z } from 'zod';

/* ---------- Aufgaben (Sicht der Lernenden: ohne Lösungen) ---------- */

const OptionSchema = z.object({ id: z.string(), text: z.string() });

export interface TreeNodeDto {
  label?: string | undefined;
  edge?: string | undefined;
  children?: TreeNodeDto[] | undefined;
}
export const TreeNodeDtoSchema: z.ZodType<TreeNodeDto> = z.lazy(() =>
  z
    .object({
      label: z.string().optional(),
      edge: z.string().optional(),
      children: z.array(TreeNodeDtoSchema).optional(),
    })
    .meta({ id: 'TreeNode' }),
);

const Pt = z.tuple([z.number(), z.number()]);
const LabelPos = z.enum(['n', 'ne', 'e', 'se', 's', 'sw', 'w', 'nw', 'c']);
const elementStyle = { tone: z.number().int().optional(), dashed: z.boolean().optional() };
export const DiagramElementDtoSchema = z
  .discriminatedUnion('type', [
    z.object({
      type: z.literal('point'),
      at: Pt,
      label: z.string().optional(),
      pos: LabelPos.optional(),
      ...elementStyle,
    }),
    z.object({
      type: z.literal('segment'),
      from: Pt,
      to: Pt,
      label: z.string().optional(),
      pos: LabelPos.optional(),
      arrow: z.boolean().optional(),
      ...elementStyle,
    }),
    z.object({
      type: z.literal('polygon'),
      points: z.array(Pt),
      fill: z.boolean().optional(),
      ...elementStyle,
    }),
    z.object({
      type: z.literal('circle'),
      center: Pt,
      r: z.number(),
      fill: z.boolean().optional(),
      ...elementStyle,
    }),
    z.object({
      type: z.literal('angle'),
      at: Pt,
      from: Pt,
      to: Pt,
      label: z.string().optional(),
      right: z.boolean().optional(),
      ...elementStyle,
    }),
    z.object({
      type: z.literal('text'),
      at: Pt,
      text: z.string(),
      pos: LabelPos.optional(),
      ...elementStyle,
    }),
  ])
  .meta({ id: 'DiagramElement' });
export type DiagramElementDto = z.infer<typeof DiagramElementDtoSchema>;

export const FigureDtoSchema = z
  .discriminatedUnion('kind', [
    z.object({
      kind: z.literal('function'),
      functions: z.array(
        z.object({
          expr: z.string(),
          label: z.string(),
          dashed: z.boolean().optional(),
          /** Vom Server berechnete y-Werte an gleichverteilten Stellen über xRange (null = nicht definiert) */
          samples: z.array(z.number().nullable()).optional(),
          /** Fläche zwischen Graph und x-Achse schraffieren */
          fill: z.tuple([z.number(), z.number()]).optional(),
          domain: z.tuple([z.number(), z.number()]).optional(),
        }),
      ),
      points: z.array(z.object({ x: z.number(), y: z.number(), label: z.string().optional() })),
      segments: z
        .array(
          z.object({
            from: z.tuple([z.number(), z.number()]),
            to: z.tuple([z.number(), z.number()]),
            dashed: z.boolean().optional(),
          }),
        )
        .default([]),
      arrows: z
        .array(
          z.object({
            from: z.tuple([z.number(), z.number()]),
            to: z.tuple([z.number(), z.number()]),
            label: z.string().optional(),
          }),
        )
        .default([]),
      xRange: z.tuple([z.number(), z.number()]),
      yRange: z.tuple([z.number(), z.number()]),
      xLabel: z.string().optional(),
      yLabel: z.string().optional(),
      description: z.string(),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('table'),
      columns: z.array(z.string()),
      rows: z.array(z.array(z.union([z.string(), z.number()]))),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('bars'),
      data: z.array(z.object({ label: z.string(), value: z.number() })),
      description: z.string(),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('tree'),
      root: TreeNodeDtoSchema,
      description: z.string(),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('boxplot'),
      boxes: z.array(
        z.object({
          label: z.string().optional(),
          min: z.number(),
          q1: z.number(),
          median: z.number(),
          q3: z.number(),
          max: z.number(),
        }),
      ),
      range: z.tuple([z.number(), z.number()]),
      step: z.number().optional(),
      unit: z.string().optional(),
      description: z.string(),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('histogram'),
      classes: z.array(z.object({ from: z.number(), to: z.number(), height: z.number() })),
      xLabel: z.string().optional(),
      yLabel: z.string().optional(),
      yMax: z.number().optional(),
      description: z.string(),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('diagram'),
      xRange: z.tuple([z.number(), z.number()]),
      yRange: z.tuple([z.number(), z.number()]),
      axes: z.boolean().optional(),
      xLabel: z.string().optional(),
      yLabel: z.string().optional(),
      elements: z.array(DiagramElementDtoSchema),
      description: z.string(),
      caption: z.string().optional(),
    }),
  ])
  .meta({ id: 'Figure' });

/** Antwortformat ohne die richtige Lösung. */
export const PublicResponseSchema = z
  .discriminatedUnion('kind', [
    z.object({
      kind: z.literal('multiple_choice'),
      select: z.number().int(),
      options: z.array(OptionSchema),
    }),
    z.object({
      kind: z.literal('gap_fill'),
      gaps: z.array(z.object({ id: z.string(), options: z.array(OptionSchema) })),
    }),
    z.object({
      kind: z.literal('matching'),
      left: z.array(OptionSchema),
      right: z.array(OptionSchema),
    }),
    z.object({ kind: z.literal('math_input'), unit: z.string().optional() }),
    z.object({ kind: z.literal('open') }),
    z.object({
      kind: z.literal('construction'),
      points: z.number().int(),
      mode: z.enum(['points', 'line', 'interval']).default('points'),
      snap: z.number().optional(),
      snapY: z.number().optional(),
      from: z.object({ x: z.number(), y: z.number() }).optional(),
    }),
  ])
  .meta({ id: 'PublicResponse' });

export const LicenseDtoSchema = z.object({
  source: z.string(),
  license: z.string(),
  attribution: z.string(),
  url: z.string().nullable(),
});

export const TaskSummaryDtoSchema = z
  .object({
    id: z.uuid(),
    slug: z.string(),
    title: z.string(),
    format: z.string(),
    status: z.string(),
    schoolGrade: z.number().int(),
    difficulty: z.number().int(),
    estimatedMinutes: z.number(),
    competenceCodes: z.array(z.string()),
  })
  .meta({ id: 'TaskSummary' });

export const LearnerTaskDtoSchema = TaskSummaryDtoSchema.extend({
  version: z.number().int(),
  /** Seed der Variante (andere Zahlen bei jedem Üben) – mit der Antwort zurückschicken */
  variant: z.number().int().min(0),
  aids: z.array(z.string()),
  technology: z.string(),
  context: z.string().nullable(),
  contextFigures: z.array(FigureDtoSchema),
  subtasks: z.array(
    z.object({
      id: z.string(),
      label: z.string(),
      competences: z.array(z.string()),
      prompt: z.string(),
      figures: z.array(FigureDtoSchema),
      points: z.number(),
      /** Gestufte Hinweise – die Nutzung wird mit der Antwort gemeldet */
      hints: z.array(z.string()),
      response: PublicResponseSchema,
    }),
  ),
  license: LicenseDtoSchema,
}).meta({ id: 'LearnerTask' });

export const TaskListQuerySchema = z.object({
  competence: z.string().optional(),
  area: z
    .enum(['AG', 'FA', 'AN', 'WS'])
    .or(z.string().regex(/^[A-Z0-9 ]{1,12}$/))
    .optional(),
  format: z.string().optional(),
});

/* ---------- Antworten ---------- */

const PointSchema = z.object({ x: z.number(), y: z.number() });

/** Richtige Lösung einer Konstruktionsaufgabe – wird nach der Abgabe eingezeichnet. */
export const ConstructionRevealSchema = z
  .object({ mode: z.enum(['points', 'line', 'interval']), target: z.array(PointSchema) })
  .nullable();

export const AnswerInputSchema = z
  .discriminatedUnion('kind', [
    z.object({ kind: z.literal('multiple_choice'), selected: z.array(z.string()).max(20) }),
    z.object({ kind: z.literal('gap_fill'), selected: z.record(z.string(), z.string()) }),
    z.object({ kind: z.literal('matching'), assignment: z.record(z.string(), z.string()) }),
    z.object({ kind: z.literal('math_input'), latex: z.string().max(500) }),
    z.object({
      kind: z.literal('open'),
      text: z.string().max(5000),
      selfAssessment: z.enum(['correct', 'partial', 'incorrect']).optional(),
    }),
    z.object({ kind: z.literal('construction'), points: z.array(PointSchema).max(10) }),
  ])
  .meta({ id: 'AnswerInput' });

export const SubmitAnswerSchema = z
  .object({
    /** Im Client erzeugte UUID – macht das Senden idempotent (Offline-Sync) */
    id: z.uuid(),
    sessionId: z.uuid().nullable().optional(),
    taskId: z.uuid(),
    subtaskId: z.string().min(1).max(20),
    /** Seed der beantworteten Variante (aus `LearnerTask.variant`) */
    variant: z.number().int().min(0).max(4294967295).optional(),
    /** `null` = „Ich weiß es nicht – Lösung zeigen“ */
    response: AnswerInputSchema.nullable(),
    hintsUsed: z.number().int().min(0).max(3).default(0),
    durationMs: z
      .number()
      .int()
      .min(0)
      .max(24 * 3600 * 1000)
      .optional(),
    answeredAt: z.iso.datetime({ offset: true }).optional(),
  })
  .meta({ id: 'SubmitAnswer' });

export const AnswerResultDtoSchema = z
  .object({
    attemptId: z.uuid(),
    /** `invalid` und `self_assessed` werden nicht gespeichert */
    status: z.enum([
      'correct',
      'partially_correct',
      'incorrect',
      'invalid',
      'self_assessed',
      'skipped',
    ]),
    stored: z.boolean(),
    score: z.number(),
    maxScore: z.number(),
    optionFeedback: z.record(z.string(), z.enum(['correct', 'incorrect', 'missed'])),
    mistake: z.object({ description: z.string(), hint: z.string() }).nullable(),
    message: z.string().nullable(),
    /** Nach der Auswertung: Lösungsweg, Bewertungsschlüssel, richtige Antwort */
    solution: z.string().nullable(),
    scoring: z.string().nullable(),
    correctAnswer: z.string().nullable(),
    correctOptions: z.array(z.string()).nullable(),
    sampleAnswer: z.string().nullable(),
    correctConstruction: ConstructionRevealSchema.default(null),
  })
  .meta({ id: 'AnswerResult' });

export const SyncAnswersSchema = z
  .object({ answers: z.array(SubmitAnswerSchema).min(1).max(200) })
  .meta({ id: 'SyncAnswers' });

export const SyncResultDtoSchema = z
  .object({
    results: z.array(
      z.object({
        id: z.uuid(),
        status: AnswerResultDtoSchema.shape.status,
        stored: z.boolean(),
        error: z.string().nullable(),
      }),
    ),
  })
  .meta({ id: 'SyncResult' });

/* ---------- Übungssitzungen ---------- */

export const StartSessionSchema = z
  .object({
    mode: z.enum(['competence', 'area', 'mixed', 'review', 'task']).default('mixed'),
    competence: z.string().max(20).optional(),
    area: z.string().max(10).optional(),
    format: z.enum(['AHS_TYP_1', 'AHS_TYP_2', 'BHS_TEIL_A', 'BHS_TEIL_B']).optional(),
    /** Themengebiete (mindestens eines muss passen); leer = alle Themen */
    topics: z.array(z.string().min(1).max(80)).max(40).optional(),
    taskId: z.uuid().optional(),
    /** Lernpfad: basis (Schwierigkeit 1–2), matura (Typ 1 / Teil A), anwenden (Typ 2 / Teil B) */
    level: z.enum(['basis', 'matura', 'anwenden']).optional(),
    count: z.number().int().min(1).max(20).default(5),
  })
  .meta({ id: 'StartSession' });

export const SessionAttemptDtoSchema = z.object({
  id: z.uuid(),
  taskId: z.uuid(),
  subtaskId: z.string(),
  status: z.string(),
  score: z.number(),
  maxScore: z.number(),
  hintsUsed: z.number().int(),
});

export const PracticeSessionDtoSchema = z
  .object({
    id: z.uuid(),
    mode: z.string(),
    status: z.enum(['active', 'completed', 'abandoned']),
    startedAt: z.string(),
    completedAt: z.string().nullable(),
    tasks: z.array(LearnerTaskDtoSchema),
    attempts: z.array(SessionAttemptDtoSchema),
  })
  .meta({ id: 'PracticeSession' });

export const SessionSummaryDtoSchema = z
  .object({
    sessionId: z.uuid(),
    answered: z.number().int(),
    correct: z.number().int(),
    score: z.number(),
    maxScore: z.number(),
    hintsUsed: z.number().int(),
    durationMs: z.number().int(),
    byCompetence: z.array(z.object({ code: z.string(), score: z.number(), maxScore: z.number() })),
  })
  .meta({ id: 'SessionSummary' });

export type FigureDto = z.infer<typeof FigureDtoSchema>;
export type PublicResponse = z.infer<typeof PublicResponseSchema>;
export type TaskSummaryDto = z.infer<typeof TaskSummaryDtoSchema>;
export type LearnerTaskDto = z.infer<typeof LearnerTaskDtoSchema>;
export type AnswerInputDto = z.infer<typeof AnswerInputSchema>;
export type SubmitAnswer = z.infer<typeof SubmitAnswerSchema>;
export type AnswerResultDto = z.infer<typeof AnswerResultDtoSchema>;
export type StartSession = z.infer<typeof StartSessionSchema>;
export type PracticeSessionDto = z.infer<typeof PracticeSessionDtoSchema>;
export type SessionSummaryDto = z.infer<typeof SessionSummaryDtoSchema>;
export type SyncResultDto = z.infer<typeof SyncResultDtoSchema>;
