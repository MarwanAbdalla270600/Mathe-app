import { ComputeEngine, isFunction, isSymbol } from '@cortex-js/compute-engine';
import { normalizeLatex, stripUnit } from './normalize.js';

export type EquivalenceResult =
  | { readonly status: 'equivalent'; readonly method: 'numeric' | 'symbolic' | 'sampling' }
  | { readonly status: 'not_equivalent' }
  | { readonly status: 'invalid'; readonly message: string };

export interface EquivalenceOptions {
  /** Absolute Toleranz, z. B. 0.01 für „auf zwei Nachkommastellen gerundet“ */
  readonly tolerance?: number | undefined;
  /** Erwartete Einheit, die in der Antwort optional angegeben werden darf */
  readonly unit?: string | undefined;
}

const ce = new ComputeEngine();
type Expr = NonNullable<ReturnType<typeof ce.parse>>;

const REL_EPS = 1e-9;
const SAMPLE_POINTS = [-2.7, -1.3, -0.4, 0.6, 1.1, 1.9, 3.2, 4.5];

/** Aus „x = 15“ wird „15“, wenn links nur eine Variable steht (Aufgabe fragt nach dem Wert). */
const unwrapAssignment = (expr: Expr): Expr => {
  if (!isFunction(expr, 'Equal')) return expr;
  const [lhs, rhs] = expr.ops;
  return isSymbol(lhs) && rhs ? rhs : expr;
};

const parse = (latex: string, unit?: string): Expr | null => {
  const source = normalizeLatex(stripUnit(latex, unit));
  if (!source) return null;
  const parsed = ce.parse(source);
  if (!parsed?.isValid) return null;
  const expr = unwrapAssignment(parsed);
  return expr.isValid ? expr : null;
};

const numeric = (expr: Expr, values: Record<string, number> = {}): number => {
  const e = Object.keys(values).length ? expr.subs(values) : expr;
  const re = e.N().re;
  return typeof re === 'number' ? re : Number.NaN;
};

const close = (a: number, b: number, tolerance: number | undefined): boolean => {
  if (!Number.isFinite(a) || !Number.isFinite(b)) return false;
  const diff = Math.abs(a - b);
  if (tolerance !== undefined) return diff <= tolerance + 1e-12;
  return diff <= REL_EPS * Math.max(1, Math.abs(a), Math.abs(b));
};

/**
 * Prüft, ob `actual` mathematisch gleichwertig zu `expected` ist (ADR-0009):
 * 1. reine Zahlen → numerischer Vergleich (mit optionaler Toleranz),
 * 2. symbolischer Vergleich der Compute Engine,
 * 3. bei unentschiedenem Ergebnis → Vergleich an mehreren Stichprobenstellen.
 */
export const checkEquivalence = (
  expected: string,
  actual: string,
  options: EquivalenceOptions = {},
): EquivalenceResult => {
  const a = parse(actual, options.unit);
  if (!a)
    return {
      status: 'invalid',
      message: 'Die Eingabe ist kein vollständiger mathematischer Ausdruck.',
    };
  const e = parse(expected, options.unit);
  if (!e) throw new Error(`Musterlösung „${expected}“ ist nicht parsebar`);

  const unknowns = [...new Set([...e.unknowns, ...a.unknowns])];
  if (unknowns.length === 0) {
    return close(numeric(e), numeric(a), options.tolerance)
      ? { status: 'equivalent', method: 'numeric' }
      : { status: 'not_equivalent' };
  }
  try {
    const symbolic = e.isEqual(a);
    if (symbolic === true) return { status: 'equivalent', method: 'symbolic' };
  } catch {
    // Symbolischer Vergleich nicht möglich → Stichproben entscheiden.
  }

  let compared = 0;
  for (const [i, base] of SAMPLE_POINTS.entries()) {
    const values = Object.fromEntries(unknowns.map((u, k) => [u, base + k * 0.37 + i * 0.01]));
    const ve = numeric(e, values);
    const va = numeric(a, values);
    if (!Number.isFinite(ve) && !Number.isFinite(va)) continue;
    if (!close(ve, va, options.tolerance)) return { status: 'not_equivalent' };
    compared++;
  }
  return compared >= 3
    ? { status: 'equivalent', method: 'sampling' }
    : { status: 'not_equivalent' };
};

/** Prüft, ob eine Eingabe syntaktisch ein gültiger Ausdruck ist (für Live-Validierung im Formular). */
export const isValidExpression = (latex: string): boolean => parse(latex) !== null;
