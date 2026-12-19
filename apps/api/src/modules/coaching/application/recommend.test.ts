import type { CompetenceProgress } from '@mmp/contracts';
import { describe, expect, it } from 'vitest';
import { buildStudyPlan, recommend } from './recommend.js';

const catalog = [
  { code: 'AG 1.1', chapter: 'AG 1', description: 'Zahlen', area: 'AG', minGrade: 9, requires: [] },
  {
    code: 'AG 2.1',
    chapter: 'AG 2',
    description: 'Terme',
    area: 'AG',
    minGrade: 9,
    requires: ['AG 1.1'],
  },
  {
    code: 'FA 1.1',
    chapter: 'FA 1',
    description: 'Funktionen',
    area: 'FA',
    minGrade: 9,
    requires: [],
  },
  {
    code: 'AN 1.1',
    chapter: 'AN 1',
    description: 'Änderung',
    area: 'AN',
    minGrade: 11,
    requires: [],
  },
];
const now = new Date('2026-12-08T10:00:00Z');
const p = (
  code: string,
  mastery: number | null,
  extra: Partial<CompetenceProgress> = {},
): CompetenceProgress => ({
  code,
  description: code,
  area: code.slice(0, 2),
  mastery,
  evidence: mastery === null ? 0 : 3,
  attempts: mastery === null ? 0 : 3,
  correct: 1,
  due: null,
  uncertain: mastery === null,
  ...extra,
});

describe('recommend', () => {
  it('schlägt ohne Daten einen Einstieg vor', () => {
    const r = recommend({
      progress: catalog.map((c) => p(c.code, null)),
      catalog,
      lastSimulationAt: null,
      now,
    });
    expect(r[0]?.kind).toBe('start');
    // AN 1.1 ist erst ab der 11. Schulstufe dran, AG 2.1 hat unerfüllte Voraussetzungen
    expect(r.filter((x) => x.kind === 'next').map((x) => x.competence)).toEqual([
      'AG 1.1',
      'FA 1.1',
    ]);
  });

  it('priorisiert fällige Wiederholungen und Schwächen', () => {
    const progress = [
      p('AG 1.1', 0.9, { due: '2026-12-07T00:00:00Z' }),
      p('AG 2.1', null),
      p('FA 1.1', 0.2),
      p('AN 1.1', null),
    ];
    const r = recommend({ progress, catalog, lastSimulationAt: null, now });
    expect(r.map((x) => x.kind)).toEqual(['review', 'weakness', 'next', 'next']);
    expect(r.find((x) => x.kind === 'next')?.competence).toBe('AG 2.1');
  });
});

describe('buildStudyPlan', () => {
  it('plant bis zur Matura mit Schlussphase', () => {
    const plan = buildStudyPlan({
      progress: [],
      catalog,
      maturaDate: '2027-01-18',
      weeklyMinutes: 80,
      now,
    });
    expect(plan.weeks).toHaveLength(6);
    expect(plan.weeks[0]?.weekStart).toBe('2026-12-07');
    expect(plan.weeks[0]?.focus).toHaveLength(2);
    expect(plan.weeks.at(-1)?.activities[0]).toContain('Klausur');
  });

  it('nennt Annahmen, wenn Profilangaben fehlen', () => {
    const plan = buildStudyPlan({
      progress: [],
      catalog,
      maturaDate: null,
      weeklyMinutes: null,
      now,
    });
    expect(plan.weeks).toHaveLength(12);
    expect(plan.assumptions).toHaveLength(2);
  });
});
