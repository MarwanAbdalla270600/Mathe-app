/**
 * Bereitet Eingaben aus der österreichischen Schreibweise für den Parser auf:
 * Dezimalkomma (`3,5` bzw. MathLive `3{,}5`) → Punkt, Leerraum-Befehle entfernen,
 * Multiplikationspunkt vereinheitlichen.
 */
export const normalizeLatex = (input: string): string =>
  input
    .trim()
    .replace(/\{,\}/g, '.')
    .replace(/(\d)\s*,\s*(?=\d)/g, '$1.')
    .replace(/\\[,;:!]|\\(?:quad|qquad)\b/g, ' ')
    .replace(/\\left|\\right/g, '')
    .replace(/·|\\times/g, '\\cdot ')
    .replace(/\s+/g, ' ')
    .trim();

/** Entfernt eine erwartete Einheit am Ende („12 \text{ m}“ → „12“). */
export const stripUnit = (input: string, unit: string | undefined): string => {
  if (!unit) return input;
  const escaped = unit.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  return input
    .replace(new RegExp(`\\\\(?:text|mathrm)\\{\\s*${escaped}\\s*\\}\\s*$`), '')
    .replace(new RegExp(`\\s*${escaped}\\s*$`), '')
    .trim();
};
