import { describe, expect, it } from 'vitest';
import { parseCompetenceCode } from './competence-code.js';

describe('parseCompetenceCode', () => {
  it.each([
    ['AG 2.1', 'AG 2.1'],
    ['ag2.1', 'AG 2.1'],
    ['WS-3.4', 'WS 3.4'],
    ['  fa 1.10 ', 'FA 1.10'],
    ['a3 1.2', 'A3 1.2'],
    ['b-htl 2.1', 'B-HTL 2.1'],
    ['S1-G1.3', 'S1-G 1.3'],
  ])('normalisiert „%s“ zu „%s“', (raw, expected) => {
    const result = parseCompetenceCode(raw);
    expect(result.ok && result.value.code).toBe(expected);
  });

  it.each(['XY 1.1', 'AG 1', 'AG 0.1', '', 'AN 2.1.3', 'A6 1.1', 'B-XYZ 1.1', 'S1-Q 1.1'])(
    'lehnt „%s“ ab',
    (raw) => {
      const result = parseCompetenceCode(raw);
      expect(result.ok).toBe(false);
      if (!result.ok) expect(result.error.code).toBe('INVALID_COMPETENCE_CODE');
    },
  );

  it('liefert Bereich, Thema und Nummer', () => {
    const result = parseCompetenceCode('AN 3.2');
    expect(result).toEqual({ ok: true, value: { area: 'AN', topic: 3, item: 2, code: 'AN 3.2' } });
  });
});
