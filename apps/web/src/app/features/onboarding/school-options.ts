import {
  SCHOOL_TYPE_LABELS,
  SCHOOL_TYPES,
  type SchoolType,
  classLabel,
  maxGradeFor,
} from '@mmp/domain';

export const schoolTypeOptions = SCHOOL_TYPES.map((value) => ({
  value,
  label: SCHOOL_TYPE_LABELS[value],
}));

/** Schulstufen 5 bis Abschlussstufe, mit österreichischer Klassenbezeichnung. */
export const gradeOptions = (schoolType: SchoolType | null) => {
  const max = schoolType ? maxGradeFor(schoolType) : 13;
  return Array.from({ length: max - 4 }, (_, i) => {
    const grade = i + 5;
    return {
      value: grade,
      label: `${grade}. Schulstufe – ${classLabel(schoolType ?? 'AHS', grade)}`,
    };
  });
};

export const BHS_CLUSTERS = [
  { value: 'HTL', label: 'HTL (Cluster HTL 1/HTL 2)' },
  { value: 'HAK', label: 'HAK (Cluster W)' },
  { value: 'HUM', label: 'HUM/HLW (Cluster P)' },
  { value: 'BAFEP', label: 'BAfEP (Cluster BAfEP)' },
] as const;
