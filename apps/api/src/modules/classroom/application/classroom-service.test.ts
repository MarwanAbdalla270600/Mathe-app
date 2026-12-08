import { randomUUID } from 'node:crypto';
import { describe, expect, it } from 'vitest';
import type { AuthUser } from '../../../shared/http/app-env.js';
import type {
  AssignmentRecord,
  ClassRecord,
  ClassroomRepository,
  LearnerInsights,
  ProgressRecord,
} from './ports.js';
import { ClassroomService } from './classroom-service.js';

const user = (role: AuthUser['role'], name: string = role): AuthUser => ({
  id: randomUUID(),
  email: `${name}@example.at`,
  name,
  role,
  emailVerified: true,
});

const memoryRepo = (): ClassroomRepository => {
  const classes = new Map<string, ClassRecord>();
  const members = new Map<string, Map<string, Date>>();
  const assignments = new Map<string, AssignmentRecord>();
  const progress: ProgressRecord[] = [];
  return {
    async createClass(c) {
      const r = { ...c, id: randomUUID(), archivedAt: null, createdAt: new Date() };
      classes.set(r.id, r);
      return r;
    },
    async classesOfTeacher(t) {
      return [...classes.values()]
        .filter((c) => c.teacherId === t)
        .map((c) => ({ ...c, memberCount: members.get(c.id)?.size ?? 0 }));
    },
    findClass: async (id) => classes.get(id) ?? null,
    findByCode: async (code) => [...classes.values()].find((c) => c.joinCode === code) ?? null,
    async updateClass(id, patch) {
      classes.set(id, { ...classes.get(id)!, ...patch });
    },
    members: async (id) =>
      [...(members.get(id) ?? new Map<string, Date>())].map(([sid, joinedAt]) => ({
        id: sid,
        name: `S-${sid.slice(0, 4)}`,
        joinedAt,
      })),
    async addMember(id, sid) {
      if (!members.has(id)) members.set(id, new Map());
      members.get(id)!.set(sid, new Date());
    },
    async removeMember(id, sid) {
      members.get(id)?.delete(sid);
    },
    isMember: async (id, sid) => members.get(id)?.has(sid) ?? false,
    classesOfStudent: async (sid) =>
      [...classes.values()]
        .filter((c) => members.get(c.id)?.has(sid))
        .map((c) => ({ ...c, teacherName: 'Frau Lehrerin' })),
    async createAssignment(a) {
      const r = { ...a, id: randomUUID(), createdAt: new Date() };
      assignments.set(r.id, r);
      return r;
    },
    assignments: async (cid) => [...assignments.values()].filter((a) => a.classId === cid),
    findAssignment: async (id) => assignments.get(id) ?? null,
    async deleteAssignment(id) {
      assignments.delete(id);
    },
    progress: async (ids) => progress.filter((p) => ids.includes(p.assignmentId)),
    async recordProgress(p) {
      if (!progress.some((x) => x.assignmentId === p.assignmentId && x.studentId === p.studentId))
        progress.push(p);
    },
  };
};

const insights: LearnerInsights = {
  lastActiveDay: async () => '2026-12-07',
  answersSince: async () => 12,
  mastery: async () => new Map([['AG 2.2', 0.8]]),
  describe: async (codes) => new Map(codes.map((c) => [c, `Beschreibung ${c}`])),
};

const setup = () => {
  const svc = new ClassroomService(memoryRepo(), insights, {
    now: () => new Date('2026-12-08T10:00Z'),
  });
  return { svc, teacher: user('teacher', 'lehrerin') };
};

describe('ClassroomService', () => {
  it('Lehrkraft legt Klasse an, Schüler:in tritt mit Code bei (Groß-/Kleinschreibung egal)', async () => {
    const { svc, teacher } = setup();
    const c = await svc.createClass(teacher, { name: '8B', schoolYear: '2026/27' });
    expect(c.joinCode).toMatch(/^[A-Z0-9]{4,}/);
    const student = user('student');
    const res = await svc.join(student, ` ${c.joinCode.toLowerCase()} `);
    expect(res.ok).toBe(true);
    expect((await svc.myClasses(student))[0]?.name).toBe('8B');
  });

  it('fremde Lehrkraft sieht die Klasse nicht', async () => {
    const { svc, teacher } = setup();
    const c = await svc.createClass(teacher, { name: '8B', schoolYear: '2026/27' });
    const res = await svc.detail(user('teacher', 'andere'), c.id);
    expect(res.ok).toBe(false);
  });

  it('Kompetenz-Durchschnitt erst ab fünf Personen (k-Anonymität)', async () => {
    const { svc, teacher } = setup();
    const c = await svc.createClass(teacher, { name: '8B', schoolYear: '2026/27' });
    for (let i = 0; i < 4; i++) await svc.join(user('student'), c.joinCode);
    let d = await svc.detail(teacher, c.id);
    if (!d.ok) throw new Error('detail');
    expect(d.value.competenceAverages[0]).toMatchObject({
      code: 'AG 2.2',
      average: null,
      contributors: 4,
    });

    await svc.join(user('student'), c.joinCode);
    d = await svc.detail(teacher, c.id);
    if (!d.ok) throw new Error('detail');
    expect(d.value.competenceAverages[0]?.average).toBeCloseTo(0.8);
  });

  it('archivierte Klasse und alter Code nehmen niemanden mehr auf', async () => {
    const { svc, teacher } = setup();
    const c = await svc.createClass(teacher, { name: '8B', schoolYear: '2026/27' });
    const renewed = await svc.regenerateCode(teacher, c.id);
    if (!renewed.ok) throw new Error('code');
    expect((await svc.join(user('student'), c.joinCode)).ok).toBe(false);
    await svc.archive(teacher, c.id);
    const res = await svc.join(user('student'), renewed.value.joinCode);
    expect(res.ok ? null : res.error.code).toBe('klasse-archiviert');
  });

  it('Aufträge nur für Mitglieder; Abschluss wird einmal gezählt', async () => {
    const { svc, teacher } = setup();
    const c = await svc.createClass(teacher, { name: '8B', schoolYear: '2026/27' });
    const a = await svc.createAssignment(teacher, c.id, {
      title: 'Gleichungen',
      competences: ['AG 2.2'],
      taskCount: 3,
    });
    if (!a.ok) throw new Error('assign');
    const member = user('student');
    const outsider = user('student');
    await svc.join(member, c.joinCode);

    expect(await svc.assignmentForStudent(a.value.id, outsider.id)).toBeNull();
    expect(await svc.assignmentForStudent(a.value.id, member.id)).toEqual({
      competences: ['AG 2.2'],
      taskCount: 3,
    });

    const done = {
      assignmentId: a.value.id,
      answered: 3,
      score: 2,
      maxScore: 3,
      completedAt: '2026-12-08T10:00:00Z',
    };
    await svc.recordCompletion({ ...done, userId: member.id });
    await svc.recordCompletion({ ...done, userId: member.id });
    await svc.recordCompletion({ ...done, userId: outsider.id });
    const d = await svc.detail(teacher, c.id);
    if (!d.ok) throw new Error('detail');
    expect(d.value.assignments[0]?.doneCount).toBe(1);
    expect((await svc.myClasses(member))[0]?.assignments[0]).toMatchObject({
      done: true,
      score: 2,
    });
  });
});

describe('ClassroomService – leere Sitzung', () => {
  it('zählt einen ohne Antwort abgeschlossenen Auftrag nicht als erledigt', async () => {
    const { svc, teacher } = setup();
    const c = await svc.createClass(teacher, { name: '8B', schoolYear: '2026/27' });
    const a = await svc.createAssignment(teacher, c.id, {
      title: 'X',
      competences: ['AG 2.2'],
      taskCount: 2,
    });
    if (!a.ok) throw new Error('assign');
    const s = user('student');
    await svc.join(s, c.joinCode);
    await svc.recordCompletion({
      assignmentId: a.value.id,
      userId: s.id,
      answered: 0,
      score: 0,
      maxScore: 0,
      completedAt: '2026-12-08T10:00:00Z',
    });
    expect((await svc.myClasses(s))[0]?.assignments[0]?.done).toBe(false);
  });
});
