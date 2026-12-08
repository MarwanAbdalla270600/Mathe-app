/** Mindestgröße für aggregierte Klassenauswertungen (k-Anonymität, ADR-0015). */
export const MIN_GROUP_SIZE = 5;

/** Beitrittscode ohne verwechselbare Zeichen (0/O, 1/I/L). */
const ALPHABET = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';

export const generateJoinCode = (random: () => number = Math.random, length = 6): string =>
  Array.from({ length }, () => ALPHABET[Math.floor(random() * ALPHABET.length)]).join('');

export const normalizeJoinCode = (raw: string): string =>
  raw.toUpperCase().replace(/[^A-Z0-9]/g, '');

/** Aggregat nur, wenn genug Personen beitragen – sonst `null` (nicht anzeigen). */
export const aggregateIfAnonymous = (
  values: readonly number[],
  min = MIN_GROUP_SIZE,
): number | null =>
  values.length >= min ? values.reduce((s, v) => s + v, 0) / values.length : null;
