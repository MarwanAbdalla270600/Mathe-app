import { describe, expect, it } from 'vitest';
import { type EquivalenceChecker, evaluateAnswer } from './evaluate-answer.js';

/** Einfacher Test-Checker: vergleicht Zahlenwerte. */
const checker: EquivalenceChecker = {
  check: (expected, actual, { tolerance }) => {
    const a = Number(actual.replace(',', '.').replace(/^x=/, ''));
    if (Number.isNaN(a)) return 'invalid';
    return Math.abs(a - Number(expected)) <= (tolerance ?? 1e-9) ? 'equivalent' : 'not_equivalent';
  },
};

const mc = {
  kind: 'multiple_choice',
  select: 2,
  options: ['A', 'B', 'C', 'D', 'E'].map((id) => ({ id, text: id })),
  correct: ['B', 'D'],
} as const;

describe('evaluateAnswer', () => {
  it('Multiple Choice „2 aus 5“: nur vollständig richtig gibt den Punkt', () => {
    expect(
      evaluateAnswer(mc, { kind: 'multiple_choice', selected: ['B', 'D'] }, 1, [], checker).score,
    ).toBe(1);
    const half = evaluateAnswer(
      mc,
      { kind: 'multiple_choice', selected: ['B', 'C'] },
      1,
      [],
      checker,
    );
    expect(half.status).toBe('incorrect');
    expect(half.score).toBe(0);
    expect(half.optionFeedback).toEqual({ B: 'correct', C: 'incorrect', D: 'missed' });
  });

  it('meldet zu viele Kreuze als ungültig statt als falsch', () => {
    expect(
      evaluateAnswer(mc, { kind: 'multiple_choice', selected: ['A', 'B', 'C'] }, 1, [], checker)
        .status,
    ).toBe('invalid');
  });

  it('erkennt typische Fehler bei Multiple Choice', () => {
    const r = evaluateAnswer(
      mc,
      { kind: 'multiple_choice', selected: ['A', 'B'] },
      1,
      [{ match: 'A', description: 'd', hint: 'h' }],
      checker,
    );
    expect(r.mistake?.hint).toBe('h');
  });

  it('Lückentext: beide Lücken müssen stimmen', () => {
    const spec = {
      kind: 'gap_fill',
      gaps: [
        {
          id: '1',
          options: [
            { id: 'a', text: '' },
            { id: 'b', text: '' },
          ],
          correct: 'a',
        },
        {
          id: '2',
          options: [
            { id: 'a', text: '' },
            { id: 'b', text: '' },
          ],
          correct: 'b',
        },
      ],
    } as const;
    expect(
      evaluateAnswer(spec, { kind: 'gap_fill', selected: { '1': 'a', '2': 'b' } }, 1, [], checker)
        .status,
    ).toBe('correct');
    const wrong = evaluateAnswer(
      spec,
      { kind: 'gap_fill', selected: { '1': 'a', '2': 'a' } },
      1,
      [],
      checker,
    );
    expect(wrong.status).toBe('incorrect');
    expect(wrong.optionFeedback['2:b']).toBe('missed');
    expect(
      evaluateAnswer(spec, { kind: 'gap_fill', selected: { '1': 'a' } }, 1, [], checker).status,
    ).toBe('invalid');
  });

  it('Formel-Eingabe: Gleichwertigkeit, alternative Lösungen und typische Fehler', () => {
    const spec = { kind: 'math_input', answer: '15', alsoAccepted: ['15.0'] } as const;
    expect(evaluateAnswer(spec, { kind: 'math_input', latex: 'x=15' }, 1, [], checker).status).toBe(
      'correct',
    );
    const r = evaluateAnswer(
      spec,
      { kind: 'math_input', latex: '11' },
      1,
      [{ match: '11', description: 'Klammer', hint: 'Ausmultiplizieren!' }],
      checker,
    );
    expect(r.status).toBe('incorrect');
    expect(r.mistake?.hint).toBe('Ausmultiplizieren!');
    expect(evaluateAnswer(spec, { kind: 'math_input', latex: 'abc' }, 1, [], checker).status).toBe(
      'invalid',
    );
  });

  it('Offene Antwort: Selbsteinschätzung bestimmt die Punkte', () => {
    const spec = { kind: 'open', sampleAnswer: '…' } as const;
    expect(evaluateAnswer(spec, { kind: 'open', text: 'weil …' }, 2, [], checker).status).toBe(
      'self_assessed',
    );
    expect(
      evaluateAnswer(
        spec,
        { kind: 'open', text: 'weil …', selfAssessment: 'partial' },
        2,
        [],
        checker,
      ).score,
    ).toBe(1);
  });

  it('Konstruktion: Punkte innerhalb der Toleranz', () => {
    const spec = { kind: 'construction', target: [{ x: 2, y: 3 }], tolerance: 0.3 } as const;
    expect(
      evaluateAnswer(spec, { kind: 'construction', points: [{ x: 2.1, y: 2.9 }] }, 1, [], checker)
        .status,
    ).toBe('correct');
    expect(
      evaluateAnswer(spec, { kind: 'construction', points: [{ x: 3, y: 3 }] }, 1, [], checker)
        .status,
    ).toBe('incorrect');
  });

  it('Gerade: beide Zielpunkte müssen nahe an der gezogenen Geraden liegen', () => {
    const spec = {
      kind: 'construction',
      mode: 'line',
      target: [
        { x: 0, y: 1 },
        { x: 4, y: 3 },
      ],
      tolerance: 0.25,
    } as const;
    const ev = (points: { x: number; y: number }[]) =>
      evaluateAnswer(spec, { kind: 'construction', points }, 1, [], checker).status;
    // andere Punkte auf derselben Geraden y = 0,5x + 1
    expect(
      ev([
        { x: -2, y: 0 },
        { x: 2, y: 2 },
      ]),
    ).toBe('correct');
    expect(
      ev([
        { x: 0, y: 1 },
        { x: 4, y: 4 },
      ]),
    ).toBe('incorrect');
    expect(ev([{ x: 0, y: 1 }])).toBe('invalid');
    expect(
      ev([
        { x: 1, y: 1 },
        { x: 1, y: 1 },
      ]),
    ).toBe('incorrect');
  });

  it('Intervall: Reihenfolge der Grenzen egal, Toleranz je Grenze', () => {
    const spec = {
      kind: 'construction',
      mode: 'interval',
      target: [
        { x: -1, y: 0 },
        { x: 2, y: 0 },
      ],
      tolerance: 0.2,
    } as const;
    const ev = (points: { x: number; y: number }[]) =>
      evaluateAnswer(spec, { kind: 'construction', points }, 1, [], checker).status;
    expect(
      ev([
        { x: 2.1, y: 5 },
        { x: -0.9, y: -3 },
      ]),
    ).toBe('correct');
    expect(
      ev([
        { x: -1, y: 0 },
        { x: 2.5, y: 0 },
      ]),
    ).toBe('incorrect');
  });
});

describe('Konstruktion mit Alternativen', () => {
  const checker = { check: () => 'invalid' as const };
  it('akzeptiert jede der angegebenen Lösungen', () => {
    const spec = {
      kind: 'construction',
      target: [{ x: 1, y: 2 }],
      alternatives: [[{ x: -1, y: -2 }]],
      tolerance: 0.3,
    } as const;
    const ev = (x: number, y: number) =>
      evaluateAnswer(spec, { kind: 'construction', points: [{ x, y }] }, 1, [], checker).status;
    expect(ev(1, 2)).toBe('correct');
    expect(ev(-1, -2)).toBe('correct');
    expect(ev(2, 1)).toBe('incorrect');
  });

  it('Konstruktion: eigene y-Toleranz bei verschieden skalierten Achsen', () => {
    const spec = {
      kind: 'construction',
      target: [{ x: 3.5, y: 17 }],
      tolerance: 0.2,
      toleranceY: 1,
    } as const;
    const ev = (x: number, y: number) =>
      evaluateAnswer(spec, { kind: 'construction', points: [{ x, y }] }, 1, [], checker).status;
    expect(ev(3.5, 17.8)).toBe('correct');
    expect(ev(3.5, 18.5)).toBe('incorrect');
    expect(ev(4, 17)).toBe('incorrect');
    const line = {
      kind: 'construction',
      mode: 'line',
      target: [
        { x: 0, y: 20 },
        { x: 5, y: 35 },
      ],
      tolerance: 0.2,
      toleranceY: 1,
    } as const;
    const evl = (pts: { x: number; y: number }[]) =>
      evaluateAnswer(line, { kind: 'construction', points: pts }, 1, [], checker).status;
    expect(
      evl([
        { x: 0, y: 20.5 },
        { x: 5, y: 35 },
      ]),
    ).toBe('correct');
    expect(
      evl([
        { x: 0, y: 25 },
        { x: 5, y: 35 },
      ]),
    ).toBe('incorrect');
  });
});
