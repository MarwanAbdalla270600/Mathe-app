/** Österreichische Notenskala (1 = bestes Ergebnis, 5 = negativ). */
export const AUSTRIAN_GRADES = [1, 2, 3, 4, 5] as const;
export type AustrianGrade = (typeof AUSTRIAN_GRADES)[number];

export const AUSTRIAN_GRADE_LABELS: Readonly<Record<AustrianGrade, string>> = {
  1: 'Sehr gut',
  2: 'Gut',
  3: 'Befriedigend',
  4: 'Genügend',
  5: 'Nicht genügend',
};

/** Bei „Nicht genügend“ in der schriftlichen Klausur kann eine Kompensationsprüfung abgelegt werden. */
export const isCompensationExamPossible = (grade: AustrianGrade): boolean => grade === 5;
