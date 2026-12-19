/**
 * Schultypen mit Mathematik-Matura. Die BHS-Typen bestimmen den Cluster
 * für Teil B der Klausur „Angewandte Mathematik“.
 */
export const SCHOOL_TYPES = ['AHS', 'HTL', 'HAK', 'HUM', 'BAFEP'] as const;
export type SchoolType = (typeof SCHOOL_TYPES)[number];

export const SCHOOL_TYPE_LABELS: Readonly<Record<SchoolType, string>> = {
  AHS: 'AHS (Allgemeinbildende höhere Schule)',
  HTL: 'HTL (Höhere technische Lehranstalt)',
  HAK: 'HAK (Handelsakademie)',
  HUM: 'HUM (Humanberufliche Schulen, z. B. HLW)',
  BAFEP: 'BAfEP (Bildungsanstalt für Elementarpädagogik)',
};

export type MaturaExam = 'AHS_MATHEMATIK' | 'BHS_ANGEWANDTE_MATHEMATIK';
/** Alle Kataloge: die beiden Matura-Klausuren und die Unterstufe (Lückenschluss). */
export type Exam = MaturaExam | 'SEK1';

export const maturaExamFor = (schoolType: SchoolType): MaturaExam =>
  schoolType === 'AHS' ? 'AHS_MATHEMATIK' : 'BHS_ANGEWANDTE_MATHEMATIK';

export const isSchoolType = (value: string): value is SchoolType =>
  (SCHOOL_TYPES as readonly string[]).includes(value);
