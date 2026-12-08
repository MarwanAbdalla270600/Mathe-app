/**
 * Bewertung für die Wiederholungsplanung (FSRS pro Kompetenz, ADR-0008):
 * falsch → Again, richtig mit Hinweis → Hard, richtig → Good, schnell und richtig → Easy.
 */
export type ReviewGrade = 'again' | 'hard' | 'good' | 'easy';

export const reviewGradeFor = (input: {
  score: number;
  hintsUsed: number;
  durationMs: number | null;
  estimatedMinutes?: number;
}): ReviewGrade => {
  if (input.score < 0.5) return 'again';
  if (input.hintsUsed > 0 || input.score < 1) return 'hard';
  const expectedMs = (input.estimatedMinutes ?? 4) * 60_000;
  if (input.durationMs !== null && input.durationMs > 0 && input.durationMs < expectedMs / 2)
    return 'easy';
  return 'good';
};
