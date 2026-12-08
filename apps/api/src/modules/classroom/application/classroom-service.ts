import type {
  AssignmentDto,
  ClassDetailDto,
  ClassDto,
  CreateAssignment,
  CreateClass,
  StudentClassDto,
} from '@mmp/contracts';
import {
  type DomainError,
  MIN_GROUP_SIZE,
  type Result,
  aggregateIfAnonymous,
  domainError,
  err,
  generateJoinCode,
  normalizeJoinCode,
  ok,
} from '@mmp/domain';
import type { Clock } from '../../../shared/clock.js';
import type { AuthUser } from '../../../shared/http/app-env.js';
import { viennaDay } from '../../analytics/index.js';
import type {
  AssignmentRecord,
  ClassRecord,
  ClassroomRepository,
  LearnerInsights,
  ProgressRecord,
} from './ports.js';

export type ClassroomError = DomainError<
  'klasse-nicht-gefunden' | 'code-ungueltig' | 'klasse-archiviert' | 'auftrag-nicht-gefunden'
>;

const DAY_MS = 24 * 3600 * 1000;

export class ClassroomService {
  constructor(
    private readonly repo: ClassroomRepository,
    private readonly insights: LearnerInsights,
    private readonly clock: Clock,
    private readonly random: () => number = Math.random,
  ) {}

  /* ---------- Lehrkraft ---------- */

  async createClass(teacher: AuthUser, input: CreateClass): Promise<ClassDto> {
    for (let i = 0; ; i++) {
      try {
        const c = await this.repo.createClass({
          teacherId: teacher.id,
          name: input.name,
          schoolYear: input.schoolYear,
          joinCode: generateJoinCode(this.random),
        });
        return toClassDto(c, 0);
      } catch (e) {
        if (i >= 4) throw e; // sehr unwahrscheinliche Code-Kollision → neu würfeln
      }
    }
  }

  async classesOf(teacher: AuthUser): Promise<ClassDto[]> {
    return (await this.repo.classesOfTeacher(teacher.id)).map((c) => toClassDto(c, c.memberCount));
  }

  async detail(
    teacher: AuthUser,
    classId: string,
  ): Promise<Result<ClassDetailDto, ClassroomError>> {
    const c = await this.owned(teacher, classId);
    if (!c) return notFound();
    const members = await this.repo.members(classId);
    const assignments = await this.repo.assignments(classId);
    const progress = await this.repo.progress(assignments.map((a) => a.id));
    const since = viennaDay(new Date(this.clock.now().getTime() - 6 * DAY_MS));

    const memberRows = await Promise.all(
      members.map(async (m) => ({
        id: m.id,
        name: m.name,
        joinedAt: m.joinedAt.toISOString(),
        lastActiveDay: await this.insights.lastActiveDay(m.id),
        answers7d: await this.insights.answersSince(m.id, since),
        assignmentsDone: progress.filter((p) => p.studentId === m.id).length,
      })),
    );

    // Klassendurchschnitt pro Kompetenz nur ab k = 5 beitragenden Personen
    const perCompetence = new Map<string, number[]>();
    for (const m of members) {
      for (const [code, value] of await this.insights.mastery(m.id))
        perCompetence.set(code, [...(perCompetence.get(code) ?? []), value]);
    }
    const codes = [...perCompetence.keys()].sort();
    const descriptions = await this.insights.describe(codes);

    return ok({
      ...toClassDto(c, members.length),
      members: memberRows,
      assignments: assignments.map((a) =>
        toAssignmentDto(a, { doneCount: progress.filter((p) => p.assignmentId === a.id).length }),
      ),
      competenceAverages: codes.map((code) => ({
        code,
        description: descriptions.get(code) ?? '',
        average: aggregateIfAnonymous(perCompetence.get(code)!),
        contributors: perCompetence.get(code)!.length,
      })),
      minGroupSize: MIN_GROUP_SIZE,
    });
  }

  async regenerateCode(
    teacher: AuthUser,
    classId: string,
  ): Promise<Result<ClassDto, ClassroomError>> {
    const c = await this.owned(teacher, classId);
    if (!c) return notFound();
    const joinCode = generateJoinCode(this.random);
    await this.repo.updateClass(classId, { joinCode });
    return ok(toClassDto({ ...c, joinCode }, (await this.repo.members(classId)).length));
  }

  async archive(teacher: AuthUser, classId: string): Promise<Result<null, ClassroomError>> {
    const c = await this.owned(teacher, classId);
    if (!c) return notFound();
    await this.repo.updateClass(classId, { archivedAt: this.clock.now() });
    return ok(null);
  }

  async removeMember(
    teacher: AuthUser,
    classId: string,
    studentId: string,
  ): Promise<Result<null, ClassroomError>> {
    if (!(await this.owned(teacher, classId))) return notFound();
    await this.repo.removeMember(classId, studentId);
    return ok(null);
  }

  async createAssignment(
    teacher: AuthUser,
    classId: string,
    input: CreateAssignment,
  ): Promise<Result<AssignmentDto, ClassroomError>> {
    const c = await this.owned(teacher, classId);
    if (!c) return notFound();
    if (c.archivedAt) return err(domainError('klasse-archiviert', 'Die Klasse ist archiviert.'));
    const a = await this.repo.createAssignment({
      classId,
      title: input.title,
      competences: [...new Set(input.competences)],
      taskCount: input.taskCount,
      dueAt: input.dueAt ? new Date(input.dueAt) : null,
    });
    return ok(toAssignmentDto(a, { doneCount: 0 }));
  }

  async deleteAssignment(
    teacher: AuthUser,
    assignmentId: string,
  ): Promise<Result<null, ClassroomError>> {
    const a = await this.repo.findAssignment(assignmentId);
    if (!a || !(await this.owned(teacher, a.classId)))
      return err(domainError('auftrag-nicht-gefunden', 'Auftrag nicht gefunden.'));
    await this.repo.deleteAssignment(assignmentId);
    return ok(null);
  }

  /* ---------- Schüler:in ---------- */

  async join(student: AuthUser, rawCode: string): Promise<Result<StudentClassDto, ClassroomError>> {
    const c = await this.repo.findByCode(normalizeJoinCode(rawCode));
    if (!c)
      return err(
        domainError('code-ungueltig', 'Diesen Klassencode gibt es nicht. Prüfe die Schreibweise.'),
      );
    if (c.archivedAt)
      return err(domainError('klasse-archiviert', 'Diese Klasse ist nicht mehr aktiv.'));
    await this.repo.addMember(c.id, student.id);
    const mine = (await this.myClasses(student)).find((x) => x.id === c.id)!;
    return ok(mine);
  }

  async leave(student: AuthUser, classId: string): Promise<void> {
    await this.repo.removeMember(classId, student.id);
  }

  async myClasses(student: AuthUser): Promise<StudentClassDto[]> {
    const classes = (await this.repo.classesOfStudent(student.id)).filter((c) => !c.archivedAt);
    return Promise.all(
      classes.map(async (c) => {
        const assignments = await this.repo.assignments(c.id);
        const progress = (await this.repo.progress(assignments.map((a) => a.id))).filter(
          (p) => p.studentId === student.id,
        );
        return {
          id: c.id,
          name: c.name,
          teacherName: c.teacherName,
          assignments: assignments.map((a) =>
            toAssignmentDto(a, { mine: progress.find((p) => p.assignmentId === a.id) ?? null }),
          ),
        };
      }),
    );
  }

  /** Port-Adapter für Practice: Auftrag nur für Mitglieder der Klasse. */
  async assignmentForStudent(assignmentId: string, studentId: string) {
    const a = await this.repo.findAssignment(assignmentId);
    if (!a || !(await this.repo.isMember(a.classId, studentId))) return null;
    return { competences: a.competences, taskCount: a.taskCount };
  }

  async recordCompletion(p: {
    assignmentId: string;
    userId: string;
    answered: number;
    score: number;
    maxScore: number;
    completedAt: string;
  }) {
    // Eine leer abgeschlossene Sitzung erfüllt keinen Auftrag
    if (p.answered === 0) return;
    const a = await this.repo.findAssignment(p.assignmentId);
    if (!a || !(await this.repo.isMember(a.classId, p.userId))) return;
    await this.repo.recordProgress({
      assignmentId: p.assignmentId,
      studentId: p.userId,
      completedAt: new Date(p.completedAt),
      answered: p.answered,
      score: p.score,
      maxScore: p.maxScore,
    });
  }

  private async owned(user: AuthUser, classId: string): Promise<ClassRecord | null> {
    const c = await this.repo.findClass(classId);
    return c && (c.teacherId === user.id || user.role === 'admin') ? c : null;
  }
}

const notFound = () => err(domainError('klasse-nicht-gefunden', 'Klasse nicht gefunden.'));

const toClassDto = (c: ClassRecord, memberCount: number): ClassDto => ({
  id: c.id,
  name: c.name,
  schoolYear: c.schoolYear,
  joinCode: c.joinCode,
  memberCount,
  archived: c.archivedAt !== null,
  createdAt: c.createdAt.toISOString(),
});

const toAssignmentDto = (
  a: AssignmentRecord,
  extra: { doneCount?: number; mine?: ProgressRecord | null },
): AssignmentDto => ({
  id: a.id,
  classId: a.classId,
  title: a.title,
  competences: [...a.competences],
  taskCount: a.taskCount,
  dueAt: a.dueAt?.toISOString() ?? null,
  createdAt: a.createdAt.toISOString(),
  doneCount: extra.doneCount ?? null,
  done: extra.mine === undefined ? null : extra.mine !== null,
  score: extra.mine?.score ?? null,
  maxScore: extra.mine?.maxScore ?? null,
});
