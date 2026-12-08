import { type SchoolType, maturaExamFor } from '../curriculum/school-type.js';

export interface LearnerProfile {
  readonly schoolType: SchoolType | null;
  readonly schoolGrade: number | null;
  readonly bhsCluster: string | null;
  readonly maturaDate: string | null;
  readonly birthYear: number | null;
}

/** Onboarding ist abgeschlossen, wenn Schultyp, Schulstufe und Geburtsjahr bekannt sind (BHS zusätzlich: Cluster ab der 11. Schulstufe optional). */
export const isProfileComplete = (p: LearnerProfile): boolean =>
  p.schoolType !== null && p.schoolGrade !== null && p.birthYear !== null;

/** Maximale Schulstufe pro Schultyp (AHS 12, BHS 13). */
export const maxGradeFor = (schoolType: SchoolType): number =>
  maturaExamFor(schoolType) === 'AHS_MATHEMATIK' ? 12 : 13;

/** Übliche Klassenbezeichnung zur Schulstufe („7. Klasse“ in der AHS = 11. Schulstufe). */
export const classLabel = (schoolType: SchoolType, grade: number): string => {
  if (grade <= 8) return `${grade - 4}. Klasse (Unterstufe)`;
  if (schoolType === 'AHS') return `${grade - 4}. Klasse`;
  return `${grade - 8}. Jahrgang`;
};
