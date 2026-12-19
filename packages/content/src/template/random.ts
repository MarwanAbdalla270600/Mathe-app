/** Deterministischer Zufall: gleiche Vorlage + gleicher Seed = gleiche Aufgabenvariante. */

export type Rng = () => number;

/** Mulberry32 – klein, schnell und für Aufgabenvarianten ausreichend gleichverteilt. */
export const mulberry32 = (seed: number): Rng => {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};

/** FNV-1a (32 Bit) über eine Zeichenkette. */
export const hashString = (s: string): number => {
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return h >>> 0;
};

/**
 * Seed einer Aufgabe innerhalb eines Kontexts (Übungseinheit, Simulation): stabil beim Neuladen,
 * aber in jeder neuen Einheit eine andere Variante.
 */
export const variantSeed = (contextId: string, taskId: string): number =>
  hashString(`${contextId}:${taskId}`);

/** Zufälliger Seed für Aufrufe ohne Kontext. */
export const randomSeed = (): number => Math.floor(Math.random() * 2 ** 31);

export const randomInt = (rng: Rng, min: number, max: number): number =>
  min + Math.floor(rng() * (max - min + 1));

export const shuffle = <T>(rng: Rng, items: readonly T[]): T[] => {
  const out = [...items];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [out[i], out[j]] = [out[j]!, out[i]!];
  }
  return out;
};

export const sample = <T>(rng: Rng, items: readonly T[], n: number): T[] =>
  shuffle(rng, items).slice(0, n);
