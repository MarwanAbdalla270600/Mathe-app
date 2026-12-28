import type { ParameterSpec, Task, TaskTemplate } from '../task-schema.js';
import {
  evaluate,
  ExpressionError,
  formatNumber,
  isTruthy,
  type Value,
  variablesOf,
} from './expression.js';
import { mulberry32, type Rng, randomInt, sample, shuffle } from './random.js';

export class TemplateError extends Error {
  override readonly name = 'TemplateError';
}

/** Platzhalter in Texten: `[[a]]`, `[[2*a - b]]`, `[[frac(p, q)]]` */
const PLACEHOLDER = /\[\[([\s\S]+?)\]\]/g;
const MAX_TRIES = 2000;
const EPS = 1e-9;

const valuesOf = (min: number, max: number, step: number, not: readonly number[]): number[] => {
  const out: number[] = [];
  const count = Math.floor((max - min) / step + EPS);
  for (let i = 0; i <= count; i++) {
    const v = Math.round((min + i * step) * 1e10) / 1e10;
    if (!not.some((n) => Math.abs(n - v) < EPS)) out.push(v);
  }
  return out;
};

const sampleParameter = (
  name: string,
  spec: ParameterSpec,
  rng: Rng,
  scope: Record<string, Value>,
): Value => {
  if (typeof spec === 'number') return spec;
  if (typeof spec === 'string') return evaluate(spec.slice(1), scope);
  if ('pick' in spec) return spec.pick[randomInt(rng, 0, spec.pick.length - 1)] as Value;
  const [min, max] = 'int' in spec ? spec.int : spec.range;
  const values = valuesOf(min, max, 'int' in spec ? 1 : spec.step, spec.not ?? []);
  if (values.length === 0) throw new TemplateError(`Parameter „${name}“ hat keine möglichen Werte`);
  return values[randomInt(rng, 0, values.length - 1)]!;
};

/**
 * Feste Auswertungsreihenfolge, unabhängig von der Reihenfolge der Schlüssel: Postgres-`jsonb`
 * sortiert Objektschlüssel um. Zufallsparameter kommen alphabetisch zuerst, abgeleitete
 * Parameter (`= ausdruck`) danach in Abhängigkeitsreihenfolge (bei Gleichstand alphabetisch).
 */
export const parameterOrder = (parameters: Readonly<Record<string, ParameterSpec>>): string[] => {
  const names = Object.keys(parameters).sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  const derived = (n: string) => typeof parameters[n] === 'string';
  const order = names.filter((n) => !derived(n));
  const done = new Set(order);
  const pending = names.filter(derived);
  const deps = new Map(
    pending.map((n) => [
      n,
      [...variablesOf((parameters[n] as string).slice(1))].filter((v) =>
        Object.hasOwn(parameters, v),
      ),
    ]),
  );
  while (pending.length) {
    const i = pending.findIndex((n) => deps.get(n)!.every((d) => done.has(d)));
    if (i < 0) throw new TemplateError(`Zirkuläre Abhängigkeit zwischen ${pending.join(', ')}`);
    const [next] = pending.splice(i, 1);
    order.push(next!);
    done.add(next!);
  }
  return order;
};

const toText = (v: Value, expr: string): string => {
  if (typeof v === 'number') return formatNumber(v);
  if (typeof v === 'string') return v;
  throw new TemplateError(`[[${expr}]] ergibt keinen Text, sondern ${JSON.stringify(v)}`);
};

const interpolate = (node: unknown, scope: Record<string, Value>): unknown => {
  if (typeof node === 'string')
    return node.replace(PLACEHOLDER, (_, expr: string) =>
      toText(evaluate(expr.trim(), scope), expr),
    );
  if (Array.isArray(node)) return node.map((n) => interpolate(n, scope));
  if (node && typeof node === 'object') {
    const keys = Object.keys(node);
    if (keys.length === 1 && keys[0] === 'calc') {
      const expr = (node as { calc: string }).calc;
      const v = evaluate(expr, scope);
      if (typeof v !== 'number' || !Number.isFinite(v))
        throw new TemplateError(`calc „${expr}“ ergibt keine Zahl`);
      return Math.round(v * 1e9) / 1e9;
    }
    return Object.fromEntries(Object.entries(node).map(([k, v]) => [k, interpolate(v, scope)]));
  }
  return node;
};

const normalize = (text: string) => text.replace(/\s+/g, '').toLowerCase();
const distinct = (texts: readonly string[]) => new Set(texts.map(normalize)).size === texts.length;

type MutableResponse = Task['subtasks'][number]['response'] & Record<string, unknown>;

/** Zieht Optionen aus dem Pool, mischt und prüft, dass sich alle Optionen unterscheiden. */
const arrangeResponse = (r: MutableResponse, rng: Rng): boolean => {
  if (r.kind === 'multiple_choice') {
    let options = r.options;
    let correct = r.correct;
    if (r.draw !== undefined) {
      const right = sample(
        rng,
        options.filter((o) => r.correct.includes(o.id)),
        r.select,
      );
      const wrong = sample(
        rng,
        options.filter((o) => !r.correct.includes(o.id)),
        r.draw - r.select,
      );
      correct = right.map((o) => o.id);
      const chosen = new Set([...right, ...wrong].map((o) => o.id));
      options = options.filter((o) => chosen.has(o.id));
      delete r.draw;
    }
    r.options = r.shuffle ? shuffle(rng, options) : options;
    r.correct = correct;
    return distinct(r.options.map((o) => o.text));
  }
  if (r.kind === 'gap_fill') {
    r.gaps = r.gaps.map((g) => ({ ...g, options: shuffle(rng, g.options) }));
    return r.gaps.every((g) => distinct(g.options.map((o) => o.text)));
  }
  if (r.kind === 'matching') {
    r.right = shuffle(rng, r.right);
    return distinct(r.left.map((o) => o.text)) && distinct(r.right.map((o) => o.text));
  }
  return true;
};

/**
 * Code-Spans (`…`, z. B. GeoGebra-Eingaben) müssen eintippbar bleiben: Zahlen aus `num()`/Feldern
 * kommen mit LaTeX-Tausendertrennern (`12\,000`) bzw. `{,}`, Terme aus Feldern als LaTeX
 * (`\frac{1}{2} \cdot x`) – beides in GeoGebra-Schreibweise umsetzen.
 */
export const cleanCodeSpans = (text: string): string =>
  text.replace(/`[^`\n]+`/g, (code) => {
    let c = code
      .replace(/(\d)\\[,;!]\s?(?=\d)/g, '$1')
      .replace(/(\d)\{,\}(?=\d)/g, '$1.')
      .replace(/\s*\\cdot\s*/g, ' * ')
      .replace(/\\left|\\right/g, '')
      .replace(/\\pi\b/g, 'pi');
    // \frac{a}{b} → (a)/(b), von innen nach außen
    for (let prev = ''; prev !== c;) {
      prev = c;
      c = c.replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g, '($1)/($2)');
    }
    return c;
  });

const cleanTask = (task: Task): Task => ({
  ...task,
  subtasks: task.subtasks.map((s) => ({
    ...s,
    hints: s.hints.map(cleanCodeSpans),
    ...(s.solution === undefined ? {} : { solution: cleanCodeSpans(s.solution) }),
  })),
});

/**
 * Erzeugt aus einer Vorlage die Variante zum `seed` (deterministisch, ADR-0020): Parameter ziehen,
 * Bedingungen prüfen, Platzhalter ersetzen, Optionen ziehen und mischen. Varianten, in denen zwei
 * Antwortmöglichkeiten gleich aussehen, werden verworfen.
 */
export const instantiateTask = (template: TaskTemplate, seed: number): Task => {
  const { parameters = {}, constraints = [], ...body } = template;
  const rng = mulberry32(seed);
  const order = parameterOrder(parameters);
  let lastError: unknown = null;
  for (let attempt = 0; attempt < MAX_TRIES; attempt++) {
    const scope: Record<string, Value> = {};
    try {
      for (const name of order) scope[name] = sampleParameter(name, parameters[name]!, rng, scope);
      if (!constraints.every((c) => isTruthy(evaluate(c, scope)))) continue;
      const task = interpolate(body, scope) as Task;
      if (task.subtasks.every((s) => arrangeResponse(s.response as MutableResponse, rng)))
        return cleanTask(task);
    } catch (error) {
      // Rechenfehler einer Variante (z. B. Division durch 0) → nächste Variante
      if (!(error instanceof ExpressionError)) throw error;
      if (error.fatal) throw new TemplateError(`Vorlage „${template.id}“: ${error.message}`);
      lastError = error;
    }
  }
  throw new TemplateError(
    `Vorlage „${template.id}“: keine gültige Variante gefunden` +
      (lastError ? ` (zuletzt: ${(lastError as Error).message})` : ''),
  );
};

/** Sichtbarer Inhalt einer Variante – zum Zählen verschiedener Varianten. */
export const variantFingerprint = (task: Task): string =>
  JSON.stringify([
    task.context,
    task.subtasks.map((s) => [
      s.prompt,
      s.response.kind === 'multiple_choice'
        ? s.response.options.map((o) => o.text).sort()
        : s.response.kind === 'gap_fill'
          ? s.response.gaps.map((g) => g.options.map((o) => o.text).sort())
          : s.response.kind === 'matching'
            ? [s.response.left.map((o) => o.text), s.response.right.map((o) => o.text).sort()]
            : s.response.kind === 'construction'
              ? s.response.target
              : null,
      s.figures,
    ]),
  ]);
