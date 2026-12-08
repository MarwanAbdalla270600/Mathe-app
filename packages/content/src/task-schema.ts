import { parseCompetenceCode, SCHOOL_TYPES } from '@mmp/domain';
import { z } from 'zod';

/** Markdown mit LaTeX in `$…$` bzw. `$$…$$` (Darstellung mit KaTeX). */
const Markdown = z.string().min(1);

const CompetenceCodeSchema = z
  .string()
  .refine((raw) => parseCompetenceCode(raw).ok, { message: 'Ungültiger Grundkompetenz-Code' });

export const TaskIdSchema = z
  .string()
  .regex(/^[a-z0-9]+(-[a-z0-9]+)*$/, 'IDs bestehen aus Kleinbuchstaben, Ziffern und Bindestrichen');

export const AidSchema = z.enum([
  'FORMELSAMMLUNG',
  'GEOGEBRA',
  'TI_NSPIRE',
  'TABELLENKALKULATION',
  'TASCHENRECHNER',
]);

export const LicenseSchema = z.object({
  /** `original` = eigene Aufgabe des Projekts; sonst die Herkunft. */
  source: z.enum(['original', 'srdp', 'other']),
  license: z.string().min(1).describe('SPDX-Kennung oder Lizenzname, z. B. CC-BY-4.0'),
  attribution: z.string().min(1),
  url: z.url().optional(),
});

export const TypicalMistakeSchema = z.object({
  /** Antwort bzw. Muster, an dem der Fehler erkannt wird (optional bei rein textuellen Hinweisen). */
  match: z.string().optional(),
  description: z.string().min(1),
  hint: Markdown,
});

const ChoiceOption = z.object({ id: z.string().min(1), text: Markdown });

/** Antwortformate – diskriminiert über `kind`. */
export const ResponseSchema = z.discriminatedUnion('kind', [
  z.object({
    kind: z.literal('multiple_choice'),
    /** z. B. „2 aus 5“: select = 2, options.length = 5 */
    select: z.number().int().min(1),
    options: z.array(ChoiceOption).min(2),
    correct: z.array(z.string()).min(1),
  }),
  z.object({
    kind: z.literal('gap_fill'),
    /** Satzergänzung: je Lücke 3 Optionen, genau eine richtig */
    gaps: z
      .array(
        z.object({ id: z.string(), options: z.array(ChoiceOption).min(2), correct: z.string() }),
      )
      .min(1),
  }),
  z.object({
    kind: z.literal('matching'),
    left: z.array(ChoiceOption).min(2),
    right: z.array(ChoiceOption).min(2),
    /** Zuordnung left.id → right.id */
    correct: z.record(z.string(), z.string()),
  }),
  z.object({
    kind: z.literal('math_input'),
    /** Musterlösung als LaTeX; geprüft wird auf mathematische Gleichwertigkeit. */
    answer: z.string().min(1),
    alsoAccepted: z.array(z.string()).default([]),
    /** Für Näherungslösungen (z. B. GeoGebra-Ergebnisse) */
    tolerance: z.number().nonnegative().optional(),
    unit: z.string().optional(),
  }),
  z.object({
    kind: z.literal('open'),
    /** Manuell oder per Selbsteinschätzung bewertet; Musterantwort für den Vergleich */
    sampleAnswer: Markdown,
  }),
  z.object({
    kind: z.literal('construction'),
    /** Zu setzende Punkte im Koordinatensystem; Prüfung über Toleranzradius */
    target: z.array(z.object({ x: z.number(), y: z.number() })).min(1),
    tolerance: z.number().positive(),
  }),
]);

const Range = z
  .tuple([z.number(), z.number()])
  .refine(([a, b]) => a < b, 'Bereichsanfang muss kleiner als das Ende sein');

/** Abbildungen werden im Browser gerendert (SVG), nicht als Bild gespeichert → skalierbar und barrierefrei. */
export const FigureSchema = z.discriminatedUnion('kind', [
  z.object({
    kind: z.literal('function'),
    /** Funktionsterme als LaTeX in der Variablen x */
    functions: z
      .array(
        z.object({
          expr: z.string().min(1),
          label: z.string().min(1),
          dashed: z.boolean().optional(),
        }),
      )
      .default([]),
    points: z
      .array(z.object({ x: z.number(), y: z.number(), label: z.string().optional() }))
      .default([]),
    xRange: Range,
    yRange: Range,
    yLabel: z.string().optional(),
    /** Pflicht-Textalternative mit der mathematisch relevanten Information */
    description: z.string().min(10),
    caption: z.string().optional(),
  }),
  z.object({
    kind: z.literal('table'),
    columns: z.array(z.string()).min(1),
    rows: z.array(z.array(z.union([z.string(), z.number()]))).min(1),
    caption: z.string().optional(),
  }),
  z.object({
    kind: z.literal('bars'),
    data: z.array(z.object({ label: z.string(), value: z.number() })).min(1),
    description: z.string().min(10),
    caption: z.string().optional(),
  }),
]);

export const SubtaskSchema = z.object({
  id: z.string().min(1),
  /** Kennzeichnung wie in der SRDP-Klausur, z. B. „a1“ */
  label: z.string().min(1),
  competences: z.array(CompetenceCodeSchema).min(1),
  prompt: Markdown,
  figures: z.array(FigureSchema).default([]),
  response: ResponseSchema,
  points: z.number().positive(),
  /** Gestufte Hilfen: Hinweis 1 → Hinweis 2 → Lösungsweg */
  hints: z.array(Markdown).max(3).default([]),
  solution: Markdown,
  scoring: Markdown.describe('Bewertungsschlüssel'),
  typicalMistakes: z.array(TypicalMistakeSchema).default([]),
});

export const TaskSchema = z.object({
  $schema: z.string().optional(),
  id: TaskIdSchema,
  version: z.number().int().positive(),
  status: z.enum(['draft', 'review', 'published', 'retired']),
  title: z.string().min(1),
  /** Typ 1 = Grundkompetenz-Aufgabe, Typ 2 = Kontext-/Vernetzungsaufgabe, BHS: Teil A / Teil B */
  format: z.enum(['AHS_TYP_1', 'AHS_TYP_2', 'BHS_TEIL_A', 'BHS_TEIL_B', 'SEK1']),
  schoolTypes: z.array(z.enum(SCHOOL_TYPES)).min(1),
  schoolGrade: z.number().int().min(5).max(13),
  difficulty: z.number().int().min(1).max(5),
  estimatedMinutes: z.number().positive(),
  aids: z.array(AidSchema).default([]),
  technology: z.enum(['none', 'allowed', 'required']).default('none'),
  tags: z.array(z.string()).default([]),
  /** Einleitungs-/Kontexttext für mehrteilige Aufgaben */
  context: Markdown.optional(),
  contextFigures: z.array(FigureSchema).default([]),
  subtasks: z.array(SubtaskSchema).min(1),
  license: LicenseSchema,
  authors: z.array(z.string()).min(1),
  reviewers: z.array(z.string()).default([]),
});

export type Task = z.infer<typeof TaskSchema>;
export type TaskInput = z.input<typeof TaskSchema>;
export type Subtask = z.infer<typeof SubtaskSchema>;
export type TaskResponse = z.infer<typeof ResponseSchema>;
export type Figure = z.infer<typeof FigureSchema>;
