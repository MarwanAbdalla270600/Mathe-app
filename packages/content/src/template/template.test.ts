import { describe, expect, it } from 'vitest';
import { TaskTemplateSchema } from '../task-schema.js';
import { evaluate, formatNumber } from './expression.js';
import { cleanCodeSpans, instantiateTask, TemplateError } from './instantiate.js';
import { variantSeed } from './random.js';

describe('Ausdrücke', () => {
  it('rechnet mit üblicher Rangfolge', () => {
    expect(evaluate('2 + 3 * 4')).toBe(14);
    expect(evaluate('-2^2')).toBe(-4);
    expect(evaluate('2^3^2')).toBe(512);
    expect(evaluate('(a - b) / 2', { a: 7, b: 3 })).toBe(2);
    expect(evaluate('a > 0 && !(b == 3) ? 1 : 2', { a: 1, b: 3 })).toBe(2);
    expect(evaluate('ctx.einheit + "!"', { ctx: { einheit: 'cm' } })).toBe('cm!');
  });

  it('kennt Hilfsfunktionen für die Darstellung', () => {
    expect(evaluate('num(2.5)')).toBe('2{,}5');
    expect(evaluate('fix(2.5, 2)')).toBe('2{,}50');
    expect(evaluate('txt(1/3, 2)')).toBe('0,33');
    expect(evaluate('pm(-3)')).toBe('- 3');
    expect(evaluate('coef(1)')).toBe('');
    expect(evaluate('coef(-1)')).toBe('-');
    expect(evaluate('pmcoef(-1)')).toBe('- ');
    expect(evaluate('frac(6, -4)')).toBe('-\\frac{3}{2}');
    expect(evaluate('frac(4, 2)')).toBe('2');
    expect(evaluate('isInt(2.0000000001)')).toBe(true);
    expect(evaluate('dot(-2.5)')).toBe('-2.5');
    expect(evaluate('eur(1.8)')).toBe('1,80');
    expect(evaluate('pifrac(2, 6)')).toBe('\\frac{\\pi}{3}');
    expect(evaluate('pifrac(2, 1)')).toBe('2\\pi');
    expect(evaluate('pifrac(2, 2)')).toBe('\\pi');
    expect(formatNumber(12500)).toBe('12\\,500');
    expect(formatNumber(1250)).toBe('1250');
  });

  it('erlaubt keinen Zugriff auf JavaScript', () => {
    expect(() => evaluate('constructor')).toThrow();
    expect(() => evaluate('a.constructor', { a: {} })).toThrow();
    expect(() => evaluate('toString()')).toThrow();
  });
});

const template = (extra: Record<string, unknown>) =>
  TaskTemplateSchema.parse({
    id: 'test-vorlage',
    version: 1,
    status: 'draft',
    title: 'Test',
    format: 'AHS_TYP_1',
    schoolTypes: ['AHS'],
    schoolGrade: 9,
    difficulty: 1,
    estimatedMinutes: 2,
    license: { source: 'original', license: 'CC-BY-SA-4.0', attribution: 'Test' },
    authors: ['Test'],
    ...extra,
  });

const linear = template({
  parameters: { a: { int: [2, 9] }, x: { int: [-9, 9], not: [0] }, b: '= a * x' },
  constraints: ['b != 0'],
  subtasks: [
    {
      id: 'a',
      label: 'a1',
      competences: ['AG 2.2'],
      prompt: 'Löse $[[a]]x = [[b]]$.',
      points: 1,
      solution: '$x = [[x]]$',
      scoring: 'Ein Punkt.',
      response: {
        kind: 'multiple_choice',
        select: 1,
        options: [
          { id: 'A', text: '$x = [[x]]$' },
          { id: 'B', text: '$x = [[-x]]$' },
          { id: 'C', text: '$x = [[b - a]]$' },
          { id: 'D', text: '$x = [[a * b]]$' },
        ],
        correct: ['A'],
      },
    },
  ],
});

describe('Vorlagen', () => {
  it('erzeugt deterministisch dieselbe Variante zum selben Seed', () => {
    expect(instantiateTask(linear, 42)).toEqual(instantiateTask(linear, 42));
  });

  it('hängt nicht von der Reihenfolge der Parameter ab (jsonb sortiert Schlüssel um)', () => {
    const reordered = {
      ...linear,
      parameters: { b: '= a * x', x: linear.parameters['x']!, a: linear.parameters['a']! },
    };
    for (const seed of [1, 42, 777])
      expect(instantiateTask(reordered, seed)).toEqual(instantiateTask(linear, seed));
  });

  it('erkennt zirkuläre Abhängigkeiten', () => {
    expect(() =>
      instantiateTask({ ...linear, parameters: { p: '= q + 1', q: '= p + 1' } }, 1),
    ).toThrow(TemplateError);
  });

  it('setzt Parameter ein und die richtige Lösung passt zur Angabe', () => {
    for (let seed = 0; seed < 50; seed++) {
      const task = instantiateTask(linear, seed);
      const sub = task.subtasks[0]!;
      const [, a, b] = /\$(-?\d+)x = (-?\d+)\$/.exec(sub.prompt)!;
      const r = sub.response;
      if (r.kind !== 'multiple_choice') throw new Error();
      const right = r.options.find((o) => o.id === r.correct[0])!;
      expect(right.text).toBe(`$x = ${Number(b) / Number(a)}$`);
      expect(new Set(r.options.map((o) => o.text)).size).toBe(4);
    }
  });

  it('liefert viele verschiedene Varianten und mischt die Optionen', () => {
    const prompts = new Set<string>();
    const firstIds = new Set<string>();
    for (let seed = 0; seed < 100; seed++) {
      const task = instantiateTask(linear, variantSeed('sitzung', String(seed)));
      prompts.add(task.subtasks[0]!.prompt);
      const r = task.subtasks[0]!.response;
      if (r.kind === 'multiple_choice') firstIds.add(r.options[0]!.id);
    }
    expect(prompts.size).toBeGreaterThan(40);
    expect(firstIds.size).toBe(4);
  });

  it('zieht Optionen aus einem Pool', () => {
    const pooled = template({
      parameters: linear.parameters,
      subtasks: [
        {
          ...linear.subtasks[0],
          response: {
            kind: 'multiple_choice',
            select: 2,
            draw: 4,
            options: ['R1', 'R2', 'R3', 'F1', 'F2', 'F3', 'F4'].map((id) => ({ id, text: id })),
            correct: ['R1', 'R2', 'R3'],
          },
        },
      ],
    });
    const task = instantiateTask(pooled, 7);
    const r = task.subtasks[0]!.response;
    if (r.kind !== 'multiple_choice') throw new Error();
    expect(r.options).toHaveLength(4);
    expect(r.correct).toHaveLength(2);
    expect(r.correct.every((c) => c.startsWith('R'))).toBe(true);
    expect('draw' in r).toBe(false);
  });

  it('berechnet Zahlenfelder mit calc', () => {
    const withFigure = template({
      parameters: { ...linear.parameters, k: { int: [1, 3] } },
      subtasks: [
        {
          ...linear.subtasks[0],
          figures: [
            {
              kind: 'function',
              functions: [{ expr: '[[k]]x', label: 'f' }],
              points: [{ x: 1, y: { calc: 'k' } }],
              xRange: [-2, 2],
              yRange: [{ calc: '-2*k' }, { calc: '2*k' }],
              description: 'Gerade durch den Ursprung',
            },
          ],
        },
      ],
    });
    const f = instantiateTask(withFigure, 1).subtasks[0]!.figures[0]!;
    if (f.kind !== 'function') throw new Error();
    expect(typeof f.points[0]!.y).toBe('number');
    expect(f.yRange[1]).toBe(-f.yRange[0]);
  });

  it('meldet Tippfehler in Platzhaltern sofort', () => {
    const typo = template({
      subtasks: [{ ...linear.subtasks[0], prompt: 'Löse $[[aa]]x$.' }],
      parameters: linear.parameters,
    });
    expect(() => instantiateTask(typo, 1)).toThrow(/Unbekannte Variable „aa“/);
  });

  it('meldet unerfüllbare Bedingungen', () => {
    const impossible = template({ ...linear, constraints: ['a > 100'] });
    expect(() => instantiateTask(impossible, 1)).toThrow(TemplateError);
  });
});

describe('val – formatierte Zahlen aus Variantenfeldern', () => {
  it.each([
    ['1{,}6', 1.6],
    ['6.000', 6000],
    ['12.500{,}5', 12500.5],
    ['0,85', 0.85],
    ['-\\frac{8}{3}', -8 / 3],
    ['$2$', 2],
    ['10\\,000', 10000],
    ['€ $12\\,000$', 12000],
    ['3{,}5\\,\\%', 3.5],
    [7, 7],
  ])('%s', (input, expected) => {
    expect(evaluate('val(x)', { x: input })).toBeCloseTo(expected);
  });
  it('wirft bei Text', () => {
    expect(() => evaluate('val(x)', { x: 'abc' })).toThrow();
  });
});

describe('cleanCodeSpans – GeoGebra-Eingaben eintippbar', () => {
  it('entfernt LaTeX-Tausendertrenner und setzt Dezimalpunkt nur in Code-Spans', () => {
    expect(cleanCodeSpans('$9\\,227\\,465$ und `Löse(x = 9\\,227\\,465, x)`')).toBe(
      '$9\\,227\\,465$ und `Löse(x = 9227465, x)`',
    );
    expect(cleanCodeSpans('`f(x) = 2{,}5 x + 12\\,000`')).toBe('`f(x) = 2.5 x + 12000`');
    expect(cleanCodeSpans('`Punkt (0,0)` bleibt')).toBe('`Punkt (0,0)` bleibt');
    expect(cleanCodeSpans('`P(x) = 4 \\cdot \\frac{x-\\frac{1}{2}}{10}`')).toBe(
      '`P(x) = 4 * (x-(1)/(2))/(10)`',
    );
  });
});
