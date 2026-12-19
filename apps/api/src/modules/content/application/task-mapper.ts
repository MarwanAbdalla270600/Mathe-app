import {
  type Figure,
  instantiateTask,
  type Subtask,
  type Task,
  type TaskResponse,
} from '@mmp/content';
import type { FigureDto, LearnerTaskDto, PublicResponse, TaskSummaryDto } from '@mmp/contracts';
import { latexToFunction } from '@mmp/math';
import type { StoredTask } from './ports.js';

export const toTaskSummary = (t: StoredTask): TaskSummaryDto => ({
  id: t.id,
  slug: t.slug,
  title: t.document.title,
  format: t.document.format,
  status: t.status,
  schoolGrade: t.document.schoolGrade,
  difficulty: t.document.difficulty,
  estimatedMinutes: t.document.estimatedMinutes,
  competenceCodes: [...t.competenceCodes],
});

/** Entfernt alles, was die Lösung verrät (richtige Optionen, Musterlösung, Zielpunkte). */
export const toPublicResponse = (r: TaskResponse): PublicResponse => {
  switch (r.kind) {
    case 'multiple_choice':
      return { kind: r.kind, select: r.select, options: r.options };
    case 'gap_fill':
      return { kind: r.kind, gaps: r.gaps.map((g) => ({ id: g.id, options: g.options })) };
    case 'matching':
      return { kind: r.kind, left: r.left, right: r.right };
    case 'math_input':
      return r.unit ? { kind: r.kind, unit: r.unit } : { kind: r.kind };
    case 'open':
      return { kind: r.kind };
    case 'construction':
      return { kind: r.kind, points: r.target.length };
  }
};

export const SAMPLE_COUNT = 241;
const sampleCache = new Map<string, (number | null)[]>();

/**
 * Funktionsgraphen werden serverseitig abgetastet: Der Browser braucht dann keine
 * Computer-Algebra (spart ~1,5 MB) und kann Graphen auch offline zeichnen.
 */
const sample = (expr: string, [from, to]: readonly [number, number]): (number | null)[] => {
  const key = `${expr}|${from}|${to}`;
  let values = sampleCache.get(key);
  if (!values) {
    const fn = latexToFunction(expr, 'x');
    values = Array.from({ length: SAMPLE_COUNT }, (_, i) => {
      const y = fn(from + ((to - from) * i) / (SAMPLE_COUNT - 1));
      return Number.isFinite(y) ? Math.round(y * 1e6) / 1e6 : null;
    });
    sampleCache.set(key, values);
  }
  return values;
};

export const toFigureDto = (f: Figure): FigureDto =>
  f.kind === 'function'
    ? { ...f, functions: f.functions.map((fn) => ({ ...fn, samples: sample(fn.expr, f.xRange) })) }
    : f;

const VARIANT_CACHE_SIZE = 2000;
const variantCache = new Map<string, Task>();

/**
 * Konkrete Variante einer gespeicherten Vorlage (ADR-0020). Deterministisch – dieselbe
 * Kombination aus Aufgabe, Version und Seed ergibt immer dieselben Zahlen und Optionen.
 */
export const instantiate = (t: StoredTask, variant: number): Task => {
  const key = `${t.id}:${t.version}:${variant}`;
  let task = variantCache.get(key);
  if (task) {
    // Als zuletzt benutzt markieren (einfacher LRU-Cache)
    variantCache.delete(key);
  } else {
    task = instantiateTask(t.document, variant);
    if (variantCache.size >= VARIANT_CACHE_SIZE)
      variantCache.delete(variantCache.keys().next().value!);
  }
  variantCache.set(key, task);
  return task;
};

export const toLearnerTask = (t: StoredTask, variant: number): LearnerTaskDto => {
  const d = instantiate(t, variant);
  return {
    ...toTaskSummary(t),
    version: t.version,
    variant,
    aids: d.aids,
    technology: d.technology,
    context: d.context ?? null,
    contextFigures: d.contextFigures.map(toFigureDto),
    subtasks: d.subtasks.map((s) => ({
      id: s.id,
      label: s.label,
      competences: s.competences,
      prompt: s.prompt,
      figures: s.figures.map(toFigureDto),
      points: s.points,
      hints: s.hints,
      response: toPublicResponse(s.response),
    })),
    license: {
      source: d.license.source,
      license: d.license.license,
      attribution: d.license.attribution,
      url: d.license.url ?? null,
    },
  };
};

/** Lösung einer Teilaufgabe – erst nach der Abgabe sichtbar. */
export const revealSolution = (s: Subtask) => {
  const r = s.response;
  return {
    solution: s.solution,
    scoring: s.scoring,
    correctAnswer:
      r.kind === 'math_input' ? r.answer + (r.unit ? `\\,\\text{${r.unit}}` : '') : null,
    correctOptions:
      r.kind === 'multiple_choice'
        ? [...r.correct]
        : r.kind === 'gap_fill'
          ? r.gaps.map((g) => `${g.id}:${g.correct}`)
          : r.kind === 'matching'
            ? Object.entries(r.correct).map(([l, rr]) => `${l}:${rr}`)
            : null,
    sampleAnswer: r.kind === 'open' ? r.sampleAnswer : null,
  };
};
