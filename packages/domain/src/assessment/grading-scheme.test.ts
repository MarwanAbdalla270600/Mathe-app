import { describe, expect, it } from 'vitest';
import { deadlineFor, acceptsAnswers, mustAutoSubmit } from './exam-simulation.js';
import { type GradingScheme, gradeExam } from './grading-scheme.js';

const scheme: GradingScheme = {
  id: 'test',
  exam: 'AHS_MATHEMATIK',
  label: 'Test',
  validFromYear: 2027,
  official: false,
  source: 'Test',
  thresholds: [
    { grade: 1, minShare: 0.875 },
    { grade: 2, minShare: 0.75 },
    { grade: 3, minShare: 0.625 },
    { grade: 4, minShare: 0.5 },
  ],
  passRule: { part: 'T1', minShare: 0.5, creditFrom: 'T2' },
};

describe('gradeExam', () => {
  it('vergibt Noten nach Anteilen der Gesamtpunkte', () => {
    expect(
      gradeExam(scheme, { T1: { points: 24, max: 24 }, T2: { points: 20, max: 24 } }).grade,
    ).toBe(1);
    expect(
      gradeExam(scheme, { T1: { points: 18, max: 24 }, T2: { points: 12, max: 24 } }).grade,
    ).toBe(3);
    expect(
      gradeExam(scheme, { T1: { points: 12, max: 24 }, T2: { points: 12, max: 24 } }).grade,
    ).toBe(4);
  });

  it('verlangt die Mindestpunkte in Teil 1, rechnet aber Teil 2 an', () => {
    const credited = gradeExam(scheme, {
      T1: { points: 10, max: 24 },
      T2: { points: 16, max: 24 },
    });
    expect(credited.grade).toBe(4);
    expect(credited.explanation.join(' ')).toContain('angerechnet');
    expect(
      gradeExam(scheme, { T1: { points: 6, max: 24 }, T2: { points: 4, max: 24 } }).grade,
    ).toBe(5);
  });

  it('ist bei 0 erreichbaren Punkten negativ', () => {
    expect(gradeExam(scheme, {}).grade).toBe(5);
  });
});

describe('Zeitregeln', () => {
  const start = new Date('2026-12-08T08:00:00Z');
  const deadline = deadlineFor(start, 45);

  it('berechnet die Deadline aus der Dauer', () => {
    expect(deadline.toISOString()).toBe('2026-12-08T08:45:00.000Z');
  });

  it('nimmt Antworten bis kurz nach der Deadline an', () => {
    expect(acceptsAnswers('in_progress', deadline, new Date('2026-12-08T08:45:30Z'))).toBe(true);
    expect(acceptsAnswers('in_progress', deadline, new Date('2026-12-08T08:47:00Z'))).toBe(false);
    expect(acceptsAnswers('submitted', deadline, start)).toBe(false);
    expect(mustAutoSubmit('in_progress', deadline, new Date('2026-12-08T08:47:00Z'))).toBe(true);
  });
});
