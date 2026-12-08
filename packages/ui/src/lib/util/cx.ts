/** Verbindet CSS-Klassen und ignoriert leere Werte. */
export const cx = (...classes: (string | false | null | undefined)[]): string =>
  classes.filter(Boolean).join(' ');

let counter = 0;
/** Eindeutige IDs für ARIA-Verknüpfungen (label/for, aria-describedby). */
export const uniqueId = (prefix: string): string => `${prefix}-${++counter}`;
