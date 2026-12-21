import type { TaskTemplate } from '@mmp/content';
import type { AnswerRecorded } from '@mmp/domain';
import { describe, expect, it } from 'vitest';
import type { StoredTask, TaskRepository } from '../../content/index.js';
import { mathEquivalenceChecker } from '../infrastructure/math-equivalence-checker.js';
import type { AttemptRecord, PracticeRepository, SessionRecord } from './ports.js';
import { byLevel, PracticeService } from './practice-service.js';

const TASK_ID = '00000000-0000-4000-8000-000000000001';
const USER = '00000000-0000-4000-8000-0000000000aa';

const task: StoredTask = {
  id: TASK_ID,
  slug: 'test-01',
  version: 2,
  status: 'published',
  competenceCodes: ['AG 2.2'],
  document: {
    id: 'test-01',
    version: 2,
    status: 'published',
    title: 'Test',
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
    parameters: {},
    constraints: [],
    subtasks: [
      {
        id: 'a',
        label: 'a1',
        competences: ['AG 2.2'],
        prompt: 'Löse $2x = 10$.',
        figures: [],
        response: { kind: 'math_input', answer: '5', alsoAccepted: [] },
        points: 1,
        hints: ['Dividiere durch 2.'],
        solution: '$x = 5$',
        scoring: '1 Punkt',
        typicalMistakes: [{ match: '20', description: 'multipliziert', hint: 'Dividieren!' }],
      },
    ],
    license: { source: 'original', license: 'CC-BY-SA-4.0', attribution: 'Test' },
    authors: ['t'],
    reviewers: ['r'],
  } satisfies TaskTemplate,
};

const fakeTasks: TaskRepository = {
  list: async () => [task],
  findById: async (id) => (id === TASK_ID ? task : null),
  findByIds: async (ids) => (ids.includes(TASK_ID) ? [task] : []),
  listAll: async () => [task],
};

const createRepo = () => {
  const attempts = new Map<string, AttemptRecord>();
  const events: AnswerRecorded[] = [];
  const sessions = new Map<string, SessionRecord>();
  const repo: PracticeRepository = {
    findAttempt: async (id) => attempts.get(id) ?? null,
    recordAttempt: async (a, e) => {
      if (attempts.has(a.id)) return false;
      attempts.set(a.id, a);
      events.push(e);
      return true;
    },
    createSession: async (s) => {
      const session: SessionRecord = {
        ...s,
        id: `s${sessions.size + 1}`,
        status: 'active',
        completedAt: null,
      };
      sessions.set(session.id, session);
      return session;
    },
    findSession: async (id, userId) => {
      const s = sessions.get(id);
      return s?.userId === userId ? s : null;
    },
    sessionAttempts: async (sid) => [...attempts.values()].filter((a) => a.sessionId === sid),
    completeSession: async (id, at, _event) => {
      const s = sessions.get(id)!;
      sessions.set(id, { ...s, status: 'completed', completedAt: at });
    },
    lastAnsweredByTask: async () => new Map(),
  };
  return { repo, attempts, events };
};

const now = new Date('2026-12-08T10:00:00Z');
const service = (repo: PracticeRepository) =>
  new PracticeService(repo, fakeTasks, mathEquivalenceChecker, { now: () => now });

const answer = (id: string, latex: string | null, extra: Record<string, unknown> = {}) => ({
  id,
  taskId: TASK_ID,
  subtaskId: 'a',
  response: latex === null ? null : { kind: 'math_input' as const, latex },
  hintsUsed: 0,
  ...extra,
});

describe('PracticeService', () => {
  it('bewertet serverseitig, speichert die Antwort und schreibt ein Event', async () => {
    const { repo, attempts, events } = createRepo();
    const r = await service(repo).submitAnswer(
      USER,
      answer('00000000-0000-4000-8000-000000000010', 'x=\\frac{10}{2}'),
    );
    expect(r.ok && r.value.status).toBe('correct');
    expect(r.ok && r.value.solution).toBe('$x = 5$');
    expect(attempts.size).toBe(1);
    expect(events[0]?.payload).toMatchObject({
      score: 1,
      difficulty: 2,
      competenceCodes: ['AG 2.2'],
    });
  });

  it('ist idempotent: dieselbe ID wird nur einmal gespeichert', async () => {
    const { repo, attempts, events } = createRepo();
    const s = service(repo);
    const id = '00000000-0000-4000-8000-000000000011';
    await s.submitAnswer(USER, answer(id, '20'));
    const again = await s.submitAnswer(USER, answer(id, '5'));
    expect(attempts.size).toBe(1);
    expect(events).toHaveLength(1);
    expect(again.ok && again.value.status).toBe('incorrect');
    expect(again.ok && again.value.mistake?.hint).toBe('Dividieren!');
  });

  it('speichert unvollständige Eingaben nicht', async () => {
    const { repo, attempts } = createRepo();
    const r = await service(repo).submitAnswer(
      USER,
      answer('00000000-0000-4000-8000-000000000012', '\\frac{'),
    );
    expect(r.ok && r.value).toMatchObject({ status: 'invalid', stored: false, solution: null });
    expect(attempts.size).toBe(0);
  });

  it('„Lösung zeigen“ zählt als nicht gelöst', async () => {
    const { repo, attempts } = createRepo();
    const r = await service(repo).submitAnswer(
      USER,
      answer('00000000-0000-4000-8000-000000000013', null),
    );
    expect(r.ok && r.value.status).toBe('skipped');
    expect([...attempts.values()][0]).toMatchObject({ score: 0, solutionViewed: true });
  });

  it('verwirft unplausible Offline-Zeitstempel', async () => {
    const { repo, attempts } = createRepo();
    const s = service(repo);
    await s.syncAnswers(USER, [
      answer('00000000-0000-4000-8000-000000000014', '5', { answeredAt: '2026-12-07T08:00:00Z' }),
      answer('00000000-0000-4000-8000-000000000015', '5', { answeredAt: '2027-01-01T08:00:00Z' }),
    ]);
    const stored = [...attempts.values()];
    expect(stored[0]?.answeredAt.toISOString()).toBe('2026-12-07T08:00:00.000Z');
    expect(stored[1]?.answeredAt).toEqual(now);
    expect(stored.every((a) => a.origin === 'offline_sync')).toBe(true);
  });

  it('lehnt fremde Antwort-IDs ab', async () => {
    const { repo } = createRepo();
    const s = service(repo);
    const id = '00000000-0000-4000-8000-000000000016';
    await s.submitAnswer(USER, answer(id, '5'));
    const r = await s.submitAnswer('00000000-0000-4000-8000-0000000000bb', answer(id, '5'));
    expect(!r.ok && r.error.code).toBe('antwort-gehoert-anderem-konto');
  });

  it('startet eine Sitzung, liefert Aufgaben ohne Lösung und fasst sie zusammen', async () => {
    const { repo } = createRepo();
    const s = service(repo);
    const started = await s.startSession(USER, 'AHS', { mode: 'mixed', count: 5 });
    expect(started.ok).toBe(true);
    if (!started.ok) return;
    expect(JSON.stringify(started.value.tasks)).not.toContain('"answer"');
    expect(JSON.stringify(started.value.tasks)).not.toContain('solution');
    await s.submitAnswer(
      USER,
      answer('00000000-0000-4000-8000-000000000017', '5', {
        sessionId: started.value.id,
        hintsUsed: 1,
      }),
    );
    const summary = await s.completeSession(USER, started.value.id);
    expect(summary.ok && summary.value).toMatchObject({ answered: 1, correct: 1, hintsUsed: 1 });
  });

  it('wertet genau die angezeigte Variante aus (ADR-0020)', async () => {
    const PARAM_ID = '00000000-0000-4000-8000-000000000002';
    const param: StoredTask = {
      ...task,
      id: PARAM_ID,
      document: {
        ...task.document,
        parameters: { a: { int: [2, 9], not: [] }, x: { int: [2, 40], not: [] }, b: '= a * x' },
        subtasks: [
          {
            ...task.document.subtasks[0]!,
            prompt: 'Löse $[[a]]x = [[b]]$.',
            response: {
              kind: 'multiple_choice',
              select: 1,
              shuffle: true,
              options: [
                { id: 'A', text: '$[[x]]$' },
                { id: 'B', text: '$[[x + 1]]$' },
                { id: 'C', text: '$[[b]]$' },
              ],
              correct: ['A'],
            },
            typicalMistakes: [],
          },
        ],
      },
    };
    const tasks: TaskRepository = {
      ...fakeTasks,
      list: async () => [param],
      findById: async () => param,
      findByIds: async () => [param],
    };
    const { repo, attempts } = createRepo();
    const s = new PracticeService(repo, tasks, mathEquivalenceChecker, { now: () => now });
    const prompts = new Set<string>();
    for (let i = 0; i < 5; i++) {
      const started = await s.startSession(USER, 'AHS', { mode: 'mixed', count: 1 });
      if (!started.ok) throw new Error('Sitzung');
      const shown = started.value.tasks[0]!;
      prompts.add(shown.subtasks[0]!.prompt);
      const r = await s.submitAnswer(USER, {
        id: `00000000-0000-4000-8000-00000000010${i}`,
        sessionId: started.value.id,
        taskId: PARAM_ID,
        subtaskId: 'a',
        variant: shown.variant,
        response: { kind: 'multiple_choice', selected: ['A'] },
        hintsUsed: 0,
      });
      expect(r.ok && r.value.status).toBe('correct');
    }
    expect(prompts.size).toBeGreaterThan(1);
    expect([...attempts.values()].every((a) => a.variant > 0)).toBe(true);
  });
});

describe('Lernpfad-Niveaus', () => {
  const variant = (id: string, format: string, difficulty: number): StoredTask => ({
    ...task,
    id,
    document: { ...task.document, format, difficulty } as TaskTemplate,
  });
  const pool = [
    variant('t1-leicht', 'AHS_TYP_1', 2),
    variant('t1-mittel', 'AHS_TYP_1', 3),
    variant('t1-schwer', 'AHS_TYP_1', 4),
    variant('t2', 'AHS_TYP_2', 3),
  ];

  it('filtert Aufgaben nach Niveau', () => {
    expect(byLevel(pool, 'basis').map((t) => t.id)).toEqual(['t1-leicht']);
    expect(byLevel(pool, 'matura').map((t) => t.id)).toEqual(['t1-mittel', 't1-schwer']);
    expect(byLevel(pool, 'anwenden').map((t) => t.id)).toEqual(['t2']);
  });

  it('nimmt ohne leichte Aufgaben die leichtesten auf Matura-Niveau', () => {
    expect(byLevel(pool.slice(1), 'basis').map((t) => t.id)).toEqual(['t1-mittel']);
  });

  it('nimmt ohne Matura-Aufgaben die schwersten Basis-Aufgaben', () => {
    const easy = [variant('t1-a', 'AHS_TYP_1', 1), variant('t1-b', 'AHS_TYP_1', 2), pool[3]!];
    expect(byLevel(easy, 'matura').map((t) => t.id)).toEqual(['t1-b']);
    expect(byLevel([pool[3]!], 'matura').map((t) => t.id)).toEqual(['t2']);
  });
});
