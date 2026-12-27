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
  /** `original` = eigene Aufgabe des Projekts; `altmatura` = Aufgabe einer früheren Reifeprüfung; sonst die Herkunft. */
  source: z.enum(['original', 'srdp', 'altmatura', 'other']),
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

type NumSchema = z.ZodType<number | { calc: string }>;

/** In Vorlagen: Zahl oder berechneter Wert `{ calc: "2*a + 1" }` (z. B. Punkte einer Abbildung). */
export const CalcSchema = z.object({ calc: z.string().min(1) }).strict();
const TemplateNumber = z.union([z.number(), CalcSchema]);

/**
 * Parameter einer Aufgabenvorlage (ADR-0020). Reihenfolge = Auswertungsreihenfolge; abgeleitete
 * Werte (`"= a*b"`) dürfen frühere Parameter verwenden.
 */
export const ParameterSpecSchema = z.union([
  z.number(),
  z.string().regex(/^=/, 'Abgeleitete Werte beginnen mit „=“, z. B. "= a * b"'),
  z
    .object({
      int: z.tuple([z.number().int(), z.number().int()]),
      not: z.array(z.number()).default([]),
    })
    .strict(),
  z
    .object({
      range: z.tuple([z.number(), z.number()]),
      step: z.number().positive(),
      not: z.array(z.number()).default([]),
    })
    .strict(),
  z.object({ pick: z.array(z.unknown()).min(1) }).strict(),
]);
export type ParameterSpec = z.infer<typeof ParameterSpecSchema>;

/** Antwortformate – diskriminiert über `kind`. */
const responseSchema = <N extends NumSchema>(num: N) =>
  z.discriminatedUnion('kind', [
    z.object({
      kind: z.literal('multiple_choice'),
      /** z. B. „2 aus 5“: select = 2, options.length = 5 */
      select: z.number().int().min(1),
      options: z.array(ChoiceOption).min(2),
      correct: z.array(z.string()).min(1),
      /**
       * Optionen-Pool: Pro Variante werden `select` richtige und `draw − select` falsche
       * Optionen gezogen (nur in Vorlagen; die Instanz enthält genau die gezogenen).
       */
      draw: z.number().int().min(2).optional(),
      /** Reihenfolge der Optionen pro Variante mischen */
      shuffle: z.boolean().default(true),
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
      tolerance: num.optional(),
      unit: z.string().optional(),
    }),
    z.object({
      kind: z.literal('open'),
      /** Manuell oder per Selbsteinschätzung bewertet; Musterantwort für den Vergleich */
      sampleAnswer: Markdown,
    }),
    z.object({
      kind: z.literal('construction'),
      /**
       * Was markiert wird:
       * - `points`: Punkte setzen (Prüfung über Toleranzradius je Zielpunkt)
       * - `line`: Gerade durch zwei Punkte ziehen (`target` = zwei Punkte der richtigen Geraden;
       *   Prüfung: Abstand beider Zielpunkte zur gezogenen Geraden ≤ `tolerance`)
       * - `interval`: Bereich auf der x-Achse markieren (`target` = linke und rechte Grenze, y = 0;
       *   Prüfung: beide Grenzen bis auf `tolerance`)
       */
      mode: z.enum(['points', 'line', 'interval']).default('points'),
      target: z.array(z.object({ x: num, y: num })).min(1),
      tolerance: num,
      /** Raster, auf das gesetzte Punkte einrasten (z. B. 0.5); ohne Angabe 0.1 */
      snap: num.optional(),
      /** Verschieden skalierte Achsen (z. B. t in s, v in m/s): eigene Toleranz und eigenes Raster für y */
      toleranceY: num.optional(),
      snapY: num.optional(),
      /** Weitere richtige Lösungen (z. B. beide möglichen Normalvektoren); `target` wird als Lösung gezeigt */
      alternatives: z.array(z.array(z.object({ x: num, y: num })).min(1)).optional(),
      /** Nur `points`: Pfeil von diesem Punkt zum gesetzten Punkt zeichnen (Vektor einzeichnen) */
      from: z.object({ x: num, y: num }).optional(),
    }),
  ]);

/** Knoten eines Baumdiagramms: Beschriftung, Ast-Beschriftung (LaTeX) und Kinder. */
export interface TreeNodeInput<N> {
  label?: string;
  edge?: string;
  children?: TreeNodeInput<N>[];
}
const treeNodeSchema = (): z.ZodType<TreeNodeInput<number | { calc: string }>> =>
  z.lazy(() =>
    z.object({
      /** Text im Knoten, z. B. „rot“ */
      label: z.string().optional(),
      /** Beschriftung des Asts zum Knoten (LaTeX ohne $), z. B. „\\frac{3}{5}“ */
      edge: z.string().optional(),
      children: z.array(treeNodeSchema()).optional(),
    }),
  );

/** Position einer Beschriftung relativ zum Punkt */
const LabelPos = z.enum(['n', 'ne', 'e', 'se', 's', 'sw', 'w', 'nw', 'c']);

/**
 * Elemente einer Zeichnung (`diagram`) in Weltkoordinaten. Beschriftungen sind LaTeX ohne `$`.
 * `tone` wählt eine der Akzentfarben (0 = Text, 1–4 = Farben der Inhaltsbereiche).
 */
const diagramElementSchema = <N extends NumSchema>(num: N) => {
  const pt = z.tuple([num, num]);
  const style = {
    tone: z.number().int().min(0).max(4).optional(),
    dashed: z.boolean().optional(),
  };
  return z.discriminatedUnion('type', [
    z.object({
      type: z.literal('point'),
      at: pt,
      label: z.string().optional(),
      pos: LabelPos.optional(),
      ...style,
    }),
    z.object({
      type: z.literal('segment'),
      from: pt,
      to: pt,
      label: z.string().optional(),
      pos: LabelPos.optional(),
      /** Pfeilspitze am Ende (Vektoren) */
      arrow: z.boolean().optional(),
      ...style,
    }),
    z.object({
      type: z.literal('polygon'),
      points: z.array(pt).min(3),
      fill: z.boolean().optional(),
      ...style,
    }),
    z.object({
      type: z.literal('circle'),
      center: pt,
      r: num,
      fill: z.boolean().optional(),
      ...style,
    }),
    z.object({
      type: z.literal('angle'),
      /** Scheitel und je ein Punkt auf den beiden Schenkeln (gegen den Uhrzeigersinn von `from` nach `to`) */
      at: pt,
      from: pt,
      to: pt,
      label: z.string().optional(),
      right: z.boolean().optional(),
      ...style,
    }),
    z.object({
      type: z.literal('text'),
      at: pt,
      text: z.string().min(1),
      pos: LabelPos.optional(),
      ...style,
    }),
  ]);
};

/** Abbildungen werden im Browser gerendert (SVG), nicht als Bild gespeichert → skalierbar und barrierefrei. */
const figureSchema = <N extends NumSchema>(num: N) =>
  z.discriminatedUnion('kind', [
    z.object({
      kind: z.literal('function'),
      /** Funktionsterme als LaTeX in der Variablen x */
      functions: z
        .array(
          z.object({
            expr: z.string().min(1),
            label: z.string().min(1),
            dashed: z.boolean().optional(),
            /** Fläche zwischen Graph und x-Achse von … bis schraffieren (z. B. Normalverteilung, Integral) */
            fill: z.tuple([num, num]).optional(),
            /** Graph nur auf diesem Intervall zeichnen (Definitionsmenge) */
            domain: z.tuple([num, num]).optional(),
          }),
        )
        .default([]),
      points: z.array(z.object({ x: num, y: num, label: z.string().optional() })).default([]),
      /** Strecken ohne Pfeilspitze, z. B. Dreiecke oder Polygonzüge */
      segments: z
        .array(
          z.object({
            from: z.tuple([num, num]),
            to: z.tuple([num, num]),
            dashed: z.boolean().optional(),
          }),
        )
        .default([]),
      /** Pfeile (Vektoren) im Koordinatensystem */
      arrows: z
        .array(
          z.object({
            from: z.tuple([num, num]),
            to: z.tuple([num, num]),
            label: z.string().optional(),
          }),
        )
        .default([]),
      xRange: z.tuple([num, num]),
      yRange: z.tuple([num, num]),
      xLabel: z.string().optional(),
      yLabel: z.string().optional(),
      /** Pflicht-Textalternative mit der mathematisch relevanten Information */
      description: z.string().min(10),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('table'),
      columns: z.array(z.string()).min(1),
      rows: z.array(z.array(z.union([z.string(), num]))).min(1),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('bars'),
      data: z.array(z.object({ label: z.string(), value: num })).min(1),
      description: z.string().min(10),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('tree'),
      root: treeNodeSchema(),
      description: z.string().min(10),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('boxplot'),
      boxes: z
        .array(
          z.object({
            label: z.string().optional(),
            min: num,
            q1: num,
            median: num,
            q3: num,
            max: num,
          }),
        )
        .min(1),
      range: z.tuple([num, num]),
      step: num.optional(),
      unit: z.string().optional(),
      description: z.string().min(10),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('histogram'),
      /** Klassen [from, to) mit Rechteckshöhe; Breiten dürfen verschieden sein */
      classes: z.array(z.object({ from: num, to: num, height: num })).min(1),
      xLabel: z.string().optional(),
      yLabel: z.string().optional(),
      yMax: num.optional(),
      description: z.string().min(10),
      caption: z.string().optional(),
    }),
    z.object({
      kind: z.literal('diagram'),
      /** Sichtbarer Ausschnitt in Weltkoordinaten: [xmin, xmax] und [ymin, ymax] */
      xRange: z.tuple([num, num]),
      yRange: z.tuple([num, num]),
      /** Koordinatenachsen mit Gitter zeichnen (sonst reine Zeichnung, z. B. Dreieck) */
      axes: z.boolean().optional(),
      xLabel: z.string().optional(),
      yLabel: z.string().optional(),
      elements: z.array(diagramElementSchema(num)).min(1),
      description: z.string().min(10),
      caption: z.string().optional(),
    }),
  ]);

const subtaskSchema = <N extends NumSchema>(num: N) =>
  z.object({
    id: z.string().min(1),
    /** Kennzeichnung wie in der SRDP-Klausur, z. B. „a1“ */
    label: z.string().min(1),
    competences: z.array(CompetenceCodeSchema).min(1),
    prompt: Markdown,
    figures: z.array(figureSchema(num)).default([]),
    response: responseSchema(num),
    points: z.number().positive(),
    /** Gestufte Hilfen: Hinweis 1 → Hinweis 2 → Lösungsweg */
    hints: z.array(Markdown).max(3).default([]),
    solution: Markdown,
    scoring: Markdown.describe('Bewertungsschlüssel'),
    typicalMistakes: z.array(TypicalMistakeSchema).default([]),
  });

const taskSchema = <N extends NumSchema>(num: N) =>
  z.object({
    $schema: z.string().optional(),
    id: TaskIdSchema,
    version: z.number().int().positive(),
    status: z.enum(['draft', 'review', 'published', 'retired']),
    title: z.string().min(1),
    /** Typ 1 = Grundkompetenz-Aufgabe, Typ 2 = Kontext-/Vernetzungsaufgabe, BHS: Teil A / Teil B */
    format: z.enum(['AHS_TYP_1', 'AHS_TYP_2', 'BHS_TEIL_A', 'BHS_TEIL_B']),
    schoolTypes: z.array(z.enum(SCHOOL_TYPES)).min(1),
    schoolGrade: z.number().int().min(9).max(13),
    difficulty: z.number().int().min(1).max(5),
    estimatedMinutes: z.number().positive(),
    aids: z.array(AidSchema).default([]),
    technology: z.enum(['none', 'allowed', 'required']).default('none'),
    tags: z.array(z.string()).default([]),
    /** Themengebiete für die Suche, z. B. „Kurvendiskussion“ (erzeugt mit import/topics.py) */
    topics: z.array(z.string()).default([]),
    /**
     * `matura`: Aufgabe auf Prüfungsniveau (SRDP-Stil), kommt auch in Simulationen und Klausuren.
     * `basis`: leichtere Einstiegsaufgabe zum Lernen und Üben – nie in Simulationen oder Klausuren.
     */
    level: z.enum(['basis', 'matura']).default('matura'),
    /** Einleitungs-/Kontexttext für mehrteilige Aufgaben */
    context: Markdown.optional(),
    contextFigures: z.array(figureSchema(num)).default([]),
    subtasks: z.array(subtaskSchema(num)).min(1),
    license: LicenseSchema,
    authors: z.array(z.string()).min(1),
    reviewers: z.array(z.string()).default([]),
  });

/** Konkrete Aufgabe (eine Variante) – so wird sie ausgewertet und angezeigt. */
export const TaskSchema = taskSchema(z.number());
export const SubtaskSchema = subtaskSchema(z.number());
export const ResponseSchema = responseSchema(z.number());
export const FigureSchema = figureSchema(z.number());

/** Aufgabenvorlage, wie sie im YAML steht: mit Parametern und Platzhaltern `[[ausdruck]]`. */
export const TaskTemplateSchema = taskSchema(TemplateNumber).extend({
  parameters: z.record(z.string().regex(/^[A-Za-z_]\w*$/), ParameterSpecSchema).default({}),
  /** Bedingungen, die jede Variante erfüllen muss, z. B. "isInt(x)" oder "a != b" */
  constraints: z.array(z.string().min(1)).default([]),
});

export type Task = z.infer<typeof TaskSchema>;
export type TaskTemplate = z.infer<typeof TaskTemplateSchema>;
export type TaskInput = z.input<typeof TaskSchema>;
export type Subtask = z.infer<typeof SubtaskSchema>;
export type TaskResponse = z.infer<typeof ResponseSchema>;
export type Figure = z.infer<typeof FigureSchema>;
