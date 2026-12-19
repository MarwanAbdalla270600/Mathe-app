/** Inhaltsbereiche des AHS-Grundkompetenzkatalogs. */
export const AHS_CONTENT_AREAS = ['AG', 'FA', 'AN', 'WS'] as const;
export type AhsContentArea = (typeof AHS_CONTENT_AREAS)[number];

export const AHS_CONTENT_AREA_LABELS: Readonly<Record<AhsContentArea, string>> = {
  AG: 'Algebra und Geometrie',
  FA: 'Funktionale Abhängigkeiten',
  AN: 'Analysis',
  WS: 'Wahrscheinlichkeit und Statistik',
};

/**
 * BHS „Angewandte Mathematik“, Teil A (gemeinsamer Kern aller BHS-Formen). Die Bereichs-Präfixe
 * A1–A5 sind eine Konvention dieser Plattform, damit Codes eindeutig bleiben (ADR-0018).
 */
export const BHS_A_AREAS = ['A1', 'A2', 'A3', 'A4', 'A5'] as const;
export const BHS_A_AREA_LABELS: Readonly<Record<(typeof BHS_A_AREAS)[number], string>> = {
  A1: 'Zahlen und Maße',
  A2: 'Algebra und Geometrie',
  A3: 'Funktionale Zusammenhänge',
  A4: 'Analysis',
  A5: 'Stochastik',
};

/** BHS Teil B: ein Bereich pro Cluster (= BHS-Schultyp, siehe `bhsClusterOf`). */
export const BHS_CLUSTERS = ['HTL', 'HAK', 'HUM', 'BAFEP'] as const;
export type BhsCluster = (typeof BHS_CLUSTERS)[number];
export const BHS_B_AREAS = BHS_CLUSTERS.map((c) => `B-${c}` as const);
export const bhsClusterArea = (cluster: BhsCluster): `B-${BhsCluster}` => `B-${cluster}`;

export const CONTENT_AREAS = [...AHS_CONTENT_AREAS, ...BHS_A_AREAS, ...BHS_B_AREAS] as const;
export type ContentArea = (typeof CONTENT_AREAS)[number];

export type AreaFamily = 'AHS' | 'BHS_A' | 'BHS_B';
export const areaFamily = (area: ContentArea): AreaFamily =>
  (AHS_CONTENT_AREAS as readonly string[]).includes(area)
    ? 'AHS'
    : (BHS_A_AREAS as readonly string[]).includes(area)
      ? 'BHS_A'
      : 'BHS_B';
