import { domainError, type DomainError } from '../shared-kernel/domain-error.js';
import type { Brand } from '../shared-kernel/brand.js';
import { err, ok, type Result } from '../shared-kernel/result.js';

/**
 * Schulstufe nach österreichischer Zählung: 5.–8. Schulstufe = Sekundarstufe I,
 * 9.–12. (AHS) bzw. 9.–13. (BHS) = Sekundarstufe II.
 */
export type SchoolGrade = Brand<number, 'SchoolGrade'>;

export const MIN_SCHOOL_GRADE = 5;
export const MAX_SCHOOL_GRADE = 13;

export const schoolGrade = (
  value: number,
): Result<SchoolGrade, DomainError<'INVALID_SCHOOL_GRADE'>> =>
  Number.isInteger(value) && value >= MIN_SCHOOL_GRADE && value <= MAX_SCHOOL_GRADE
    ? ok(value as SchoolGrade)
    : err(
        domainError(
          'INVALID_SCHOOL_GRADE',
          `Schulstufe muss eine ganze Zahl zwischen ${MIN_SCHOOL_GRADE} und ${MAX_SCHOOL_GRADE} sein.`,
        ),
      );

export const isLowerSecondary = (grade: SchoolGrade): boolean => grade <= 8;
