/** Rückmeldung pro Option nach der Auswertung (für Multiple Choice, Lückentext, Zuordnung). */
export type OptionFeedback = 'correct' | 'incorrect' | 'missed' | null;

export interface ChoiceOption {
  readonly id: string;
  readonly text: string;
}

export const feedbackClass = (fb: OptionFeedback): string =>
  fb === 'correct'
    ? 'border-success bg-success-soft'
    : fb === 'incorrect'
      ? 'border-danger bg-danger-soft'
      : fb === 'missed'
        ? 'border-warning bg-warning-soft'
        : 'border-border hover:border-border-strong';

/** Übersetzungsschlüssel der Rückmeldung */
export const feedbackLabel = (fb: OptionFeedback): string =>
  fb === 'correct'
    ? 'ui.feedback.correct'
    : fb === 'incorrect'
      ? 'ui.feedback.incorrect'
      : fb === 'missed'
        ? 'ui.feedback.missed'
        : '';
