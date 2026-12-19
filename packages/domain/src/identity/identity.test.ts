import { describe, expect, it } from 'vitest';
import { bhsClusterOf, hasPermission, isProfileComplete, isRole } from './index.js';

describe('Profil (ADR-0021)', () => {
  it('ist mit dem Schultyp vollständig', () => {
    expect(isProfileComplete({ schoolType: null, maturaDate: null })).toBe(false);
    expect(isProfileComplete({ schoolType: 'HAK', maturaDate: null })).toBe(true);
  });

  it('leitet den BHS-Cluster aus dem Schultyp ab', () => {
    expect(bhsClusterOf('AHS')).toBeNull();
    expect(bhsClusterOf('HTL')).toBe('HTL');
    expect(bhsClusterOf(null)).toBeNull();
  });
});

describe('RBAC', () => {
  it('erlaubt nur der Redaktion das Prüfen von Inhalten', () => {
    expect(hasPermission('student', 'practice:use')).toBe(true);
    expect(hasPermission('student', 'content:review')).toBe(false);
    expect(hasPermission('editor', 'content:review')).toBe(true);
  });

  it('kennt keine Lehrkräfte oder Eltern mehr', () => {
    expect(isRole('teacher')).toBe(false);
    expect(isRole('guardian')).toBe(false);
  });
});
