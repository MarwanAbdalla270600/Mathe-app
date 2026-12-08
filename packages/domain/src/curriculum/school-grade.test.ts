import { describe, expect, it } from 'vitest';
import { isLowerSecondary, schoolGrade } from './school-grade.js';

describe('schoolGrade', () => {
  it('akzeptiert 5. bis 13. Schulstufe', () => {
    for (let g = 5; g <= 13; g++) expect(schoolGrade(g).ok).toBe(true);
  });

  it.each([4, 14, 8.5, Number.NaN])('lehnt %s ab', (value) => {
    expect(schoolGrade(value).ok).toBe(false);
  });

  it('erkennt die Sekundarstufe I', () => {
    const eight = schoolGrade(8);
    const nine = schoolGrade(9);
    expect(eight.ok && isLowerSecondary(eight.value)).toBe(true);
    expect(nine.ok && isLowerSecondary(nine.value)).toBe(false);
  });
});
