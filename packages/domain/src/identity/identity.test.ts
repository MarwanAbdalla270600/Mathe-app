import { describe, expect, it } from 'vitest';
import { classLabel, guardianConsentStatus, hasPermission } from './index.js';

describe('Elternzustimmung (§ 4 Abs. 4 DSG)', () => {
  const today = new Date('2026-12-08');
  it('ist ab sicher vollendetem 14. Lebensjahr nicht nötig', () => {
    expect(guardianConsentStatus(2011, today, false)).toBe('not_required');
  });
  it('ist nötig, wenn die Person im laufenden Jahr erst 14 wird', () => {
    expect(guardianConsentStatus(2012, today, false)).toBe('required');
  });
  it('ist erledigt, wenn sie erteilt wurde', () => {
    expect(guardianConsentStatus(2015, today, true)).toBe('granted');
  });
  it('ist nötig, wenn das Geburtsjahr fehlt', () => {
    expect(guardianConsentStatus(null, today, false)).toBe('required');
  });
});

describe('RBAC', () => {
  it('erlaubt Lehrkräften Klassenverwaltung, Schüler:innen nicht', () => {
    expect(hasPermission('teacher', 'classroom:manage')).toBe(true);
    expect(hasPermission('student', 'classroom:manage')).toBe(false);
  });
});

describe('classLabel', () => {
  it('übersetzt Schulstufen in österreichische Klassenbezeichnungen', () => {
    expect(classLabel('AHS', 11)).toBe('7. Klasse');
    expect(classLabel('HTL', 13)).toBe('5. Jahrgang');
    expect(classLabel('AHS', 6)).toBe('2. Klasse (Unterstufe)');
  });
});
