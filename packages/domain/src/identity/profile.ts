import type { BhsCluster } from '../curriculum/content-area.js';
import type { SchoolType } from '../curriculum/school-type.js';

/** Lernprofil (ADR-0021): nur der Schultyp entscheidet über Klausur und Cluster. */
export interface LearnerProfile {
  readonly schoolType: SchoolType | null;
  readonly maturaDate: string | null;
}

/** Onboarding ist abgeschlossen, sobald der Schultyp bekannt ist. */
export const isProfileComplete = (p: LearnerProfile): boolean => p.schoolType !== null;

/** BHS-Cluster für Teil B ergibt sich direkt aus dem Schultyp (AHS: keiner). */
export const bhsClusterOf = (schoolType: SchoolType | null): BhsCluster | null =>
  schoolType === null || schoolType === 'AHS' ? null : schoolType;
