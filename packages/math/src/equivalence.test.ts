import { describe, expect, it } from 'vitest';
import { checkEquivalence } from './equivalence.js';
import { latexToFunction } from './evaluate.js';

const eq = (expected: string, actual: string, opts = {}) =>
  checkEquivalence(expected, actual, opts).status;

describe('checkEquivalence', () => {
  it.each([
    ['15', '\\frac{30}{2}'],
    ['15', 'x=15'],
    ['0.5', '\\frac{1}{2}'],
    ['3.5', '3{,}5'],
    ['3.5', '3,5'],
    ['2\\sqrt{2}', '\\sqrt{8}'],
    ['2x+2', '2(x+1)'],
    ['x^2-1', '(x-1)(x+1)'],
    ['1', '\\sin(x)^2+\\cos(x)^2'],
    ['e^{2x}', '(e^x)^2'],
    ['0.25', '25\\%'],
    ['3x^2', '3\\cdot x^2'],
  ])('erkennt %s ≡ %s', (expected, actual) => {
    expect(eq(expected, actual)).toBe('equivalent');
  });

  it.each([
    ['15', '11'],
    ['2x+2', '2x+1'],
    ['x^2-1', '(x-1)^2'],
    ['3.5', '35'],
    ['2x', '2y'],
  ])('erkennt %s ≢ %s', (expected, actual) => {
    expect(eq(expected, actual)).toBe('not_equivalent');
  });

  it('meldet unvollständige Eingaben als ungültig', () => {
    expect(eq('15', '2x+')).toBe('invalid');
    expect(eq('15', '')).toBe('invalid');
  });

  it('akzeptiert Näherungswerte innerhalb der Toleranz', () => {
    expect(eq('\\sqrt{2}', '1.41', { tolerance: 0.01 })).toBe('equivalent');
    expect(eq('\\sqrt{2}', '1.4', { tolerance: 0.01 })).toBe('not_equivalent');
  });

  it('ignoriert eine erwartete Einheit', () => {
    expect(eq('12', '12\\text{ m}', { unit: 'm' })).toBe('equivalent');
    expect(eq('12', '12 m', { unit: 'm' })).toBe('equivalent');
  });
});

describe('latexToFunction', () => {
  it('wertet Funktionsterme aus', () => {
    const f = latexToFunction('2x^2-3');
    expect(f(2)).toBeCloseTo(5);
    const g = latexToFunction('a\\cdot e^{kx}', 'x', { a: 2, k: 0 });
    expect(g(5)).toBeCloseTo(2);
  });
});
