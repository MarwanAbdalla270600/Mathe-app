/** Inhaltsbereiche des AHS-Grundkompetenzkatalogs. */
export const AHS_CONTENT_AREAS = ['AG', 'FA', 'AN', 'WS'] as const;
export type AhsContentArea = (typeof AHS_CONTENT_AREAS)[number];

export const AHS_CONTENT_AREA_LABELS: Readonly<Record<AhsContentArea, string>> = {
  AG: 'Algebra und Geometrie',
  FA: 'Funktionale Abhängigkeiten',
  AN: 'Analysis',
  WS: 'Wahrscheinlichkeit und Statistik',
};
