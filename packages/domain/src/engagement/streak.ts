/** Tage als ISO-Datum (YYYY-MM-DD) in Europe/Vienna. */
const addDays = (day: string, n: number): string => {
  const d = new Date(`${day}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
};

export interface StreakInfo {
  /** Aufeinanderfolgende aktive Tage bis heute bzw. gestern */
  readonly current: number;
  readonly longest: number;
  /** Heute schon gelernt? Wenn nicht, bleibt die Serie bis Mitternacht erhalten. */
  readonly activeToday: boolean;
}

/**
 * Lernserie: Ein Tag zählt, wenn mindestens eine Aufgabe beantwortet wurde.
 * Bewusst ohne Strafen – eine verpasste Serie wird in der UI freundlich kommentiert.
 */
export const computeStreak = (activeDays: readonly string[], today: string): StreakInfo => {
  const days = new Set(activeDays);
  const activeToday = days.has(today);
  let current = 0;
  for (let d = activeToday ? today : addDays(today, -1); days.has(d); d = addDays(d, -1)) current++;
  let longest = 0;
  let run = 0;
  let prev: string | null = null;
  for (const d of [...days].sort()) {
    run = prev && addDays(prev, 1) === d ? run + 1 : 1;
    longest = Math.max(longest, run);
    prev = d;
  }
  return { current, longest, activeToday };
};
