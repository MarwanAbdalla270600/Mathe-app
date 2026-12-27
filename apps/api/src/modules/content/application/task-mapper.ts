import {
  type Figure,
  instantiateTask,
  toPrintableTask,
  type Subtask,
  type Task,
  type TaskResponse,
} from '@mmp/content';
import type {
  FigureDto,
  LearnerTaskDto,
  PrintableTaskDto,
  PublicResponse,
  TaskPoolEntryDto,
  TaskSolutionDto,
  TaskSummaryDto,
} from '@mmp/contracts';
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
      return {
        kind: r.kind,
        points: r.target.length,
        mode: r.mode,
        ...(r.snap === undefined ? {} : { snap: r.snap }),
        ...(r.snapY === undefined ? {} : { snapY: r.snapY }),
        ...(r.from === undefined ? {} : { from: { x: r.from.x, y: r.from.y } }),
      };
  }
};

export const SAMPLE_COUNT = 241;
const sampleCache = new Map<string, (number | null)[]>();

/**
 * Funktionsgraphen werden serverseitig abgetastet: Der Browser braucht dann keine
 * Computer-Algebra (spart ~1,5 MB) und kann Graphen auch offline zeichnen.
 */
const sample = (
  expr: string,
  [from, to]: readonly [number, number],
  domain?: readonly [number, number],
): (number | null)[] => {
  const key = `${expr}|${from}|${to}|${domain?.join(';') ?? ''}`;
  let values = sampleCache.get(key);
  if (!values) {
    const fn = latexToFunction(expr, 'x');
    const eps = ((to - from) / (SAMPLE_COUNT - 1)) * 0.5;
    values = Array.from({ length: SAMPLE_COUNT }, (_, i) => {
      const x = from + ((to - from) * i) / (SAMPLE_COUNT - 1);
      if (domain && (x < domain[0] - eps || x > domain[1] + eps)) return null;
      const y = fn(x);
      return Number.isFinite(y) ? Math.round(y * 1e6) / 1e6 : null;
    });
    sampleCache.set(key, values);
  }
  return values;
};

export const toFigureDto = (f: Figure): FigureDto =>
  f.kind === 'function'
    ? {
        ...f,
        functions: f.functions.map((fn) => ({
          ...fn,
          samples: sample(fn.expr, f.xRange, fn.domain),
        })),
      }
    : f;

const VARIANT_CACHE_SIZE = 2000;
const variantCache = new Map<string, Task>();

/**
 * Konkrete Variante einer gespeicherten Vorlage (ADR-0020). Deterministisch – dieselbe
 * Kombination aus Aufgabe, Version und Seed ergibt immer dieselben Zahlen und Optionen.
 */
export const instantiate = (t: StoredTask, variant: number): Task => {
  const key = `${t.id}:${t.version}:${t.contentHash ?? ''}:${variant}`;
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
    correctConstruction:
      r.kind === 'construction'
        ? { mode: r.mode, target: r.target.map(({ x, y }) => ({ x, y })) }
        : null,
  };
};

/* ---------- Aufgabenpool ---------- */

/** Markdown/LaTeX grob zu Klartext – reicht für Suche und Vorschau. */
/** LaTeX-Befehle, die in der Textvorschau als Zeichen lesbar bleiben sollen */
const SYMBOLS: Readonly<Record<string, string>> = {
  cdot: '·',
  times: '·',
  neq: '≠',
  ne: '≠',
  leq: '≤',
  le: '≤',
  geq: '≥',
  ge: '≥',
  approx: '≈',
  in: '∈',
  notin: '∉',
  subset: '⊂',
  subseteq: '⊆',
  cup: '∪',
  cap: '∩',
  infty: '∞',
  pm: '±',
  to: '→',
  Rightarrow: '⇒',
  sqrt: '√',
  pi: 'π',
  alpha: 'α',
  beta: 'β',
  gamma: 'γ',
  delta: 'δ',
  Delta: 'Δ',
  lambda: 'λ',
  mu: 'μ',
  sigma: 'σ',
  varphi: 'φ',
  varepsilon: 'ε',
  circ: '°',
  degree: '°',
  mid: '|',
  vert: '|',
  ldots: '…',
  dots: '…',
  setminus: '∖',
  colon: ':',
  lbrack: '[',
  rbrack: ']',
  lbrace: '{',
  rbrace: '}',
  N: 'ℕ',
  Z: 'ℤ',
  Q: 'ℚ',
  R: 'ℝ',
  C: 'ℂ',
};

const SUB = '₀₁₂₃₄₅₆₇₈₉';
const cells = (body: string): string[] =>
  body
    .split(/\\\\/)
    .map((c) => c.replace(/&/g, ' ').trim())
    .filter(Boolean);

const plain = (md: string): string =>
  md
    .replace(/\$([^$]*)\$/g, '$1')
    .replace(
      /\\begin\{[pbv]?matrix\}([\s\S]*?)\\end\{[pbv]?matrix\}/g,
      (_, body: string) => `(${cells(body).join(', ')})`,
    )
    .replace(
      /\\begin\{(aligned|cases|array|align\*?)\}(?:\{[^}]*\})?([\s\S]*?)\\end\{\1\}/g,
      (_, _env: string, body: string) => ` ${cells(body).join('; ')} `,
    )
    .replace(/_\{?(\d+)\}?/g, (_, d: string) => [...d].map((c) => SUB[Number(c)]).join(''))
    .replace(/_\{([^{}]*)\}|_([A-Za-z])/g, (_, a?: string, b?: string) => a ?? b ?? '')
    .replace(/\{,\}/g, ',')
    .replace(/\\%/g, '%')
    .replace(/\\\{/g, '\uE000')
    .replace(/\\\}/g, '\uE001')
    .replace(/\\mathbb\{([A-Z])\}/g, (_, l: string) => SYMBOLS[l] ?? l)
    .replace(/\\(?:left|right|,|;|!|quad|qquad|\s)/g, ' ')
    .replace(/\\not\s*=/g, '≠')
    .replace(/\|?(?:\s*:?-{3,}:?\s*\|)+/g, ' ')
    .replace(/\\(?:frac|dfrac|tfrac)\{([^{}]*)\}\{([^{}]*)\}/g, '$1/$2')
    .replace(/\\(?:text|mathrm|mathit|operatorname|textrm)\{([^{}]*)\}/g, '$1')
    .replace(/\\([a-zA-Z]+)/g, (_, cmd: string) => (SYMBOLS[cmd] ? ` ${SYMBOLS[cmd]} ` : ' '))
    .replace(/\^(?:\{2\}|2(?!\d))/g, '²')
    .replace(/\^(?:\{3\}|3(?!\d))/g, '³')
    .replace(/[{}]/g, '')
    .replace(/^\s*>\s?/gm, '')
    .replace(/[*_#`]/g, ' ')
    .replace(/\uE000\s*/g, '{')
    .replace(/\s*\uE001/g, '}')
    .replace(/\s+([,.;:)])/g, '$1')
    .replace(/([([])\s+/g, '$1')
    .replace(/\s+/g, ' ')
    .trim();

const EXCERPT_LENGTH = 400;
const poolCache = new Map<string, TaskPoolEntryDto>();

/** Pool-Eintrag; die Vorschau stammt aus einer festen Variante (Seed 1), damit sie stabil bleibt. */
export const toPoolEntry = (t: StoredTask): TaskPoolEntryDto => {
  const key = `${t.id}:${t.version}:${t.contentHash ?? ''}`;
  const cached = poolCache.get(key);
  if (cached) return cached;
  const d = instantiateTask(t.document, 1);
  const srdpTag = d.tags.find((tag) => tag.startsWith('srdp-'));
  const ref = srdpTag?.slice('srdp-'.length) ?? null;
  const text = [d.context ?? '', ...d.subtasks.map((s) => s.prompt)].join(' ');
  const entry: TaskPoolEntryDto = {
    ...toTaskSummary(t),
    schoolTypes: [...d.schoolTypes],
    tags: d.tags.filter((tag) => !tag.startsWith('srdp-') && !tag.startsWith('altmatura-')),
    topics: [...d.topics],
    srdpRef: ref && !ref.startsWith('ms_') ? ref : null,
    source: d.license.source,
    level: d.level,
    responseKinds: [...new Set(d.subtasks.map((s) => s.response.kind))],
    excerpt: plain(text).slice(0, EXCERPT_LENGTH),
  };
  poolCache.set(key, entry);
  return entry;
};

export const toSolutionDto = (t: StoredTask, variant: number): TaskSolutionDto => ({
  variant,
  subtasks: instantiate(t, variant).subtasks.map((s) => ({ id: s.id, ...revealSolution(s) })),
});

export const toPrintableTaskDto = (
  t: StoredTask,
  variant: number,
  part: string,
): PrintableTaskDto => {
  const p = toPrintableTask(instantiate(t, variant));
  return {
    taskId: t.id,
    variant,
    part,
    title: p.title,
    format: t.document.format,
    competenceCodes: [...t.competenceCodes],
    context: p.context,
    contextFigures: p.contextFigures.map(toFigureDto),
    subtasks: p.subtasks.map((s) => ({
      ...s,
      figures: s.figures.map(toFigureDto),
      items: [...s.items],
      answer: [...s.answer],
    })),
  };
};
