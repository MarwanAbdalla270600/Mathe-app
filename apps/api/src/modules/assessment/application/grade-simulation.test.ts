import type { Blueprint, Task } from '@mmp/content';
import type { GradingScheme } from '@mmp/domain';
import { describe, expect, it } from 'vitest';
import { mathEquivalenceChecker } from '../../practice/index.js';
import { gradeSimulation } from './grade-simulation.js';

const scheme: GradingScheme = {
  id: 's',
  exam: 'AHS_MATHEMATIK',
  label: 'Test',
  validFromYear: 2027,
  official: false,
  source: 'Test',
  thresholds: [
    { grade: 1, minShare: 0.875 },
    { grade: 2, minShare: 0.75 },
    { grade: 3, minShare: 0.625 },
    { grade: 4, minShare: 0.5 },
  ],
};

const blueprint: Blueprint = {
  id: 'b',
  exam: 'AHS_MATHEMATIK',
  title: 'B',
  description: 'B',
  durationMinutes: 10,
  gradingSchemeId: 's',
  schoolTypes: [],
  custom: false,
  sortOrder: 0,
  parts: [{ id: 'T1', label: 'Teil 1', format: 'AHS_TYP_1', count: 2, areas: [] }],
};

const task = (id: string, response: Task['subtasks'][number]['response']): Task => ({
  id,
  version: 1,
  status: 'published',
  title: id,
  format: 'AHS_TYP_1',
  schoolTypes: ['AHS'],
  schoolGrade: 9,
  difficulty: 2,
  estimatedMinutes: 3,
  aids: [],
  technology: 'none',
  tags: [],
  topics: [],
  level: 'matura',
  contextFigures: [],
  subtasks: [
    {
      id: 'a',
      label: 'a1',
      competences: ['AG 2.2'],
      prompt: 'p',
      figures: [],
      response,
      points: 1,
      hints: [],
      solution: 's',
      scoring: 's',
      typicalMistakes: [],
    },
  ],
  license: { source: 'original', license: 'CC-BY-SA-4.0', attribution: 't' },
  authors: ['t'],
  reviewers: [],
});

const items = [
  {
    taskId: 't1',
    part: 'T1',
    task: task('t1', { kind: 'math_input', answer: '5', alsoAccepted: [] }),
  },
  { taskId: 't2', part: 'T1', task: task('t2', { kind: 'open', sampleAnswer: 'weil' }) },
];

describe('gradeSimulation', () => {
  it('bewertet, markiert offene Antworten als vorläufig und unbeantwortete als 0', () => {
    const r = gradeSimulation(
      blueprint,
      scheme,
      items,
      { 't1/a': { kind: 'math_input', latex: '10/2' }, 't2/a': { kind: 'open', text: 'x' } },
      mathEquivalenceChecker,
    );
    expect(r.items.map((i) => i.status)).toEqual(['correct', 'needs_self_assessment']);
    expect(r.provisional).toBe(true);
    expect(r.grade).toBe(4);
    expect(
      gradeSimulation(blueprint, scheme, items, {}, mathEquivalenceChecker).items[0]?.status,
    ).toBe('unanswered');
  });

  it('übernimmt die Selbsteinschätzung in die Note', () => {
    const r = gradeSimulation(
      blueprint,
      scheme,
      items,
      { 't1/a': { kind: 'math_input', latex: '5' }, 't2/a': { kind: 'open', text: 'x' } },
      mathEquivalenceChecker,
      { 't2/a': 'correct' },
    );
    expect(r).toMatchObject({ grade: 1, provisional: false, points: 2 });
  });
});
