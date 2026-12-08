/**
 * Deterministische Uhr für Tests von Streaks, Zeitlimits und Spaced Repetition.
 * Wird ab Schritt 4 um Factories (Konten, Aufgaben, Versuche) und
 * Testcontainers-Helfer für Postgres-Integrationstests erweitert.
 */
export interface Clock {
  now(): Date;
}

export const fixedClock = (iso: string): Clock & { advanceBy(ms: number): void } => {
  let current = new Date(iso).getTime();
  return {
    now: () => new Date(current),
    advanceBy: (ms: number) => {
      current += ms;
    },
  };
};
