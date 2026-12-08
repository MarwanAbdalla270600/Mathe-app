import { describe, expect, it } from 'vitest';
import { aggregateIfAnonymous, generateJoinCode, normalizeJoinCode } from './classroom.js';

describe('Klassen', () => {
  it('erzeugt lesbare Beitrittscodes', () => {
    const code = generateJoinCode();
    expect(code).toMatch(/^[A-HJKMNP-Z2-9]{6}$/);
    expect(normalizeJoinCode(' ab-c 12x ')).toBe('ABC12X');
  });

  it('zeigt Durchschnitte erst ab 5 Personen', () => {
    expect(aggregateIfAnonymous([1, 1, 1, 1])).toBeNull();
    expect(aggregateIfAnonymous([1, 0, 1, 0, 1])).toBeCloseTo(0.6);
  });
});
