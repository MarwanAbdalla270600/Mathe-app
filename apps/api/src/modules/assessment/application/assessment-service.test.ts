import { describe, expect, it } from 'vitest';
import { matchesTopic } from './assessment-service.js';

describe('Themenauswahl der eigenen Klausur', () => {
  it('passt Inhaltsbereiche, Kapitel und einzelne Grundkompetenzen', () => {
    expect(matchesTopic('AG 2.1', 'AG')).toBe(true);
    expect(matchesTopic('FA 1.4', 'FA 1')).toBe(true);
    expect(matchesTopic('FA 1.4', 'FA 1.4')).toBe(true);
    expect(matchesTopic('FA 1.4', 'FA 1.5')).toBe(false);
    expect(matchesTopic('FA 1.40', 'FA 1.4')).toBe(false);
    expect(matchesTopic('AN 1.1', 'A')).toBe(false);
    expect(matchesTopic('A2 3.1', 'A2')).toBe(true);
    expect(matchesTopic('B-HTL 1.2', 'B-HTL')).toBe(true);
  });
});
