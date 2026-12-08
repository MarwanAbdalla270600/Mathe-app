import { ComputeEngine } from '@cortex-js/compute-engine';
import { normalizeLatex } from './normalize.js';

const ce = new ComputeEngine();

/**
 * Wandelt einen LaTeX-Funktionsterm (z. B. „2x^2 - 3“ oder „a \cdot e^{kx}“) in eine
 * JavaScript-Funktion um – für Funktionsgraphen in Aufgaben. Parameter werden fest eingesetzt.
 */
export const latexToFunction = (
  latex: string,
  variable = 'x',
  parameters: Record<string, number> = {},
): ((x: number) => number) => {
  let expr = ce.parse(normalizeLatex(latex));
  if (!expr?.isValid) throw new Error(`Ungültiger Funktionsterm: ${latex}`);
  if (Object.keys(parameters).length) expr = expr.subs(parameters);
  const cache = new Map<number, number>();
  return (x: number) => {
    const cached = cache.get(x);
    if (cached !== undefined) return cached;
    const re = expr.subs({ [variable]: x }).N().re;
    const y = typeof re === 'number' ? re : Number.NaN;
    if (cache.size < 5000) cache.set(x, y);
    return y;
  };
};

/** Numerischer Wert eines LaTeX-Ausdrucks ohne Variablen. */
export const evaluateNumber = (latex: string): number => {
  const re = ce.parse(normalizeLatex(latex))?.N().re;
  return typeof re === 'number' ? re : Number.NaN;
};
