import type { AreaCode } from '@mmp/ui';

/** Inhaltsbereich aus einem Kompetenz-Code („AG 2.1“ → „AG“). */
export const areaOf = (code: string | undefined): AreaCode => {
  const prefix = code?.split(' ')[0] ?? '';
  if (prefix === 'AG' || prefix === 'FA' || prefix === 'AN' || prefix === 'WS') return prefix;
  if (prefix === 'SEK1' || prefix.startsWith('S1-')) return 'SEK1';
  return 'BHS';
};
