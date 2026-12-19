import { SCHOOL_TYPES } from '@mmp/domain';

/** Schultypen mit Übersetzungsschlüssel (`schoolType.AHS` …) */
export const schoolTypeOptions = SCHOOL_TYPES.map((value) => ({
  value,
  label: `schoolType.${value}`,
}));
