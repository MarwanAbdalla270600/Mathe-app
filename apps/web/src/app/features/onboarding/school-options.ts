import { SCHOOL_TYPE_LABELS, SCHOOL_TYPES } from '@mmp/domain';

export const schoolTypeOptions = SCHOOL_TYPES.map((value) => ({
  value,
  label: SCHOOL_TYPE_LABELS[value],
}));
