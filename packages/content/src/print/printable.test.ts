import { describe, expect, it } from 'vitest';
import type { Subtask } from '../task-schema.js';
import { isStatement, toPrintableSubtask } from './printable.js';

const sub = (prompt: string, response: Subtask['response']): Subtask => ({
  id: 'a',
  label: 'a1',
  competences: ['AN 1.1'],
  prompt,
  figures: [],
  response,
  points: 1,
  hints: [],
  solution: 'Lösungsweg',
  scoring: '1 Punkt',
  typicalMistakes: [],
});

const opts = (...texts: string[]) => texts.map((text, i) => ({ id: 'ABCDE'[i]!, text }));

describe('toPrintableSubtask', () => {
  it('stellt Wert-Aufgaben ohne Auswahl und ohne „zutreffend“', () => {
    const p = toPrintableSubtask(
      sub('Berechne $a$.\n\nKreuzen Sie den zutreffenden Wert von $a$ an. [1 aus 4]', {
        kind: 'multiple_choice',
        shuffle: true,
        select: 1,
        options: opts('$2$', '$3$', '$4$', '$5$'),
        correct: ['B'],
      }),
    );
    expect(p.layout).toBe('free');
    expect(p.items).toEqual([]);
    expect(p.prompt).toContain('Geben Sie den Wert von $a$ an.');
    expect(p.prompt).not.toMatch(/Kreuzen|aus 4/);
    expect(p.answer).toEqual([{ label: '', text: '$3$' }]);
  });

  it('lässt Aussagen stehen und verlangt eine Begründung', () => {
    const p = toPrintableSubtask(
      sub('Kreuzen Sie die beiden zutreffenden Aussagen an.', {
        kind: 'multiple_choice',
        shuffle: true,
        select: 2,
        options: opts('$f$ ist steigend', 'b', 'c', 'd', 'e'),
        correct: ['A', 'D'],
      }),
    );
    expect(p.layout).toBe('statements');
    expect(p.items.map((i) => i.label)).toEqual(['A', 'B', 'C', 'D', 'E']);
    expect(p.prompt).toBe(
      'Geben Sie die beiden zutreffenden Aussagen an und begründen Sie Ihre Entscheidung.',
    );
    expect(p.answer.map((a) => a.label)).toEqual(['A', 'D']);
  });

  it('behandelt `$` in der Formel nicht als Ersetzungsmuster', () => {
    const p = toPrintableSubtask(
      sub("Kreuzen Sie die zutreffende Funktionsgleichung $f(x) = 2^{x}$'s an.", {
        kind: 'multiple_choice',
        shuffle: true,
        select: 1,
        options: opts('$1$', '$2$', '$3$', '$4$'),
        correct: ['A'],
      }),
    );
    expect(p.prompt).toBe("Geben Sie die Funktionsgleichung $f(x) = 2^{x}$'s an.");
  });

  it('streicht beim Lückentext den Hinweis auf die Auswahl', () => {
    const p = toPrintableSubtask(
      sub(
        'Ergänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile\nso, dass eine korrekte Aussage entsteht.\n\nEs gilt **(1)** und **(2)**.',
        {
          kind: 'gap_fill',
          gaps: [
            { id: '1', options: opts('$x$', '$y$', '$z$'), correct: 'B' },
            { id: '2', options: opts('steigt', 'fällt', 'bleibt'), correct: 'A' },
          ],
        },
      ),
    );
    expect(p.prompt).toContain('Ergänzen Sie die Textlücken im folgenden Satz so, dass');
    expect(p.layout).toBe('gaps');
    expect(p.answer).toEqual([
      { label: '(1)', text: '$y$' },
      { label: '(2)', text: 'steigt' },
    ]);
  });

  it('macht aus einer Zuordnung eine Liste mit freien Antworten', () => {
    const p = toPrintableSubtask(
      sub('Ordnen Sie den beiden Größen jeweils den zutreffenden Wert aus A bis D zu.', {
        kind: 'matching',
        left: opts('Steigung', 'Achsenabschnitt'),
        right: opts('$1$', '$2$', '$3$', '$4$'),
        correct: { A: 'C', B: 'A' },
      }),
    );
    expect(p.prompt).toBe('Geben Sie zu den beiden Größen jeweils den Wert an.');
    expect(p.items.map((i) => i.text)).toEqual(['Steigung', 'Achsenabschnitt']);
    expect(p.answer.map((a) => a.text)).toEqual(['$3$', '$1$']);
  });
});

describe('offene Fragen mit Ankreuz-Satz', () => {
  it('lässt „Kreuzen Sie das zutreffende Ergebnis an.“ nach einer Rechenaufforderung weg', () => {
    const p = toPrintableSubtask(
      sub('Berechnen Sie die Länge der Strecke $AB$.\n\nKreuzen Sie das zutreffende Ergebnis an.', {
        kind: 'multiple_choice',
        shuffle: true,
        select: 1,
        options: opts('$5$ cm', '$6$ cm', '$7$ cm', '$8$ cm'),
        correct: ['C'],
      }),
    );
    expect(p.prompt).toBe('Berechnen Sie die Länge der Strecke $AB$.');
    expect(p.layout).toBe('free');
    expect(p.scoring).toContain('richtige Antwort');
  });
});

describe('isStatement', () => {
  it('unterscheidet Sätze von Termen', () => {
    expect(isStatement('$f(x) = 2 \\cdot x + 1$')).toBe(false);
    expect(isStatement('Die Funktion $f$ ist im Intervall streng monoton steigend.')).toBe(true);
  });
});
