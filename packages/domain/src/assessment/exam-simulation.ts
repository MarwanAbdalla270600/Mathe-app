/**
 * Zeitregeln einer Prüfungssimulation. Maßgeblich ist die Serverzeit (ADR-0011).
 * Eine kurze Kulanzzeit fängt Netzwerkverzögerungen bei der Abgabe ab.
 */
export const SUBMIT_GRACE_MS = 60_000;

export type SimulationStatus = 'in_progress' | 'submitted' | 'expired';

export const deadlineFor = (startedAt: Date, durationMinutes: number): Date =>
  new Date(startedAt.getTime() + durationMinutes * 60_000);

/** Darf (noch) gespeichert bzw. abgegeben werden? */
export const acceptsAnswers = (status: SimulationStatus, deadline: Date, now: Date): boolean =>
  status === 'in_progress' && now.getTime() <= deadline.getTime() + SUBMIT_GRACE_MS;

/** Abgelaufene, nicht abgegebene Simulationen werden mit dem letzten Zwischenstand bewertet. */
export const mustAutoSubmit = (status: SimulationStatus, deadline: Date, now: Date): boolean =>
  status === 'in_progress' && now.getTime() > deadline.getTime() + SUBMIT_GRACE_MS;
