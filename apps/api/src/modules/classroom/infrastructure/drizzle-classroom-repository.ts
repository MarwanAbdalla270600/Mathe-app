import {
  type Database,
  assignmentProgress,
  assignments,
  classes,
  memberships,
  users,
} from '@mmp/db';
import { and, asc, count, desc, eq, inArray, sql } from 'drizzle-orm';
import type { ClassroomRepository } from '../application/ports.js';

export const createDrizzleClassroomRepository = (db: Database): ClassroomRepository => ({
  async createClass(c) {
    const [row] = await db.insert(classes).values(c).returning();
    return row!;
  },
  async classesOfTeacher(teacherId) {
    const rows = await db
      .select({ c: classes, memberCount: count(memberships.studentId) })
      .from(classes)
      .leftJoin(memberships, eq(memberships.classId, classes.id))
      .where(eq(classes.teacherId, teacherId))
      .groupBy(classes.id)
      .orderBy(desc(classes.createdAt));
    return rows.map((r) => ({ ...r.c, memberCount: r.memberCount }));
  },
  async findClass(id) {
    const [row] = await db.select().from(classes).where(eq(classes.id, id));
    return row ?? null;
  },
  async findByCode(code) {
    const [row] = await db.select().from(classes).where(eq(classes.joinCode, code));
    return row ?? null;
  },
  async updateClass(id, patch) {
    await db.update(classes).set(patch).where(eq(classes.id, id));
  },
  async members(classId) {
    return db
      .select({ id: users.id, name: users.name, joinedAt: memberships.joinedAt })
      .from(memberships)
      .innerJoin(users, eq(users.id, memberships.studentId))
      .where(eq(memberships.classId, classId))
      .orderBy(asc(users.name));
  },
  async addMember(classId, studentId) {
    await db.insert(memberships).values({ classId, studentId }).onConflictDoNothing();
  },
  async removeMember(classId, studentId) {
    await db
      .delete(memberships)
      .where(and(eq(memberships.classId, classId), eq(memberships.studentId, studentId)));
  },
  async isMember(classId, studentId) {
    const [row] = await db
      .select({ id: memberships.classId })
      .from(memberships)
      .where(and(eq(memberships.classId, classId), eq(memberships.studentId, studentId)));
    return !!row;
  },
  async classesOfStudent(studentId) {
    const rows = await db
      .select({ c: classes, teacherName: users.name })
      .from(memberships)
      .innerJoin(classes, eq(classes.id, memberships.classId))
      .innerJoin(users, eq(users.id, classes.teacherId))
      .where(eq(memberships.studentId, studentId))
      .orderBy(asc(classes.name));
    return rows.map((r) => ({ ...r.c, teacherName: r.teacherName }));
  },
  async createAssignment(a) {
    const [row] = await db
      .insert(assignments)
      .values({ ...a, competences: [...a.competences] })
      .returning();
    return row!;
  },
  async assignments(classId) {
    return db
      .select()
      .from(assignments)
      .where(eq(assignments.classId, classId))
      .orderBy(desc(assignments.createdAt));
  },
  async findAssignment(id) {
    const [row] = await db.select().from(assignments).where(eq(assignments.id, id));
    return row ?? null;
  },
  async deleteAssignment(id) {
    await db.delete(assignments).where(eq(assignments.id, id));
  },
  async progress(ids) {
    if (ids.length === 0) return [];
    return db
      .select()
      .from(assignmentProgress)
      .where(inArray(assignmentProgress.assignmentId, [...ids]));
  },
  async recordProgress(p) {
    // Bestes Ergebnis zählt; der erste Abschluss bleibt als Zeitpunkt erhalten
    await db
      .insert(assignmentProgress)
      .values(p)
      .onConflictDoUpdate({
        target: [assignmentProgress.assignmentId, assignmentProgress.studentId],
        set: { score: p.score, maxScore: p.maxScore, answered: p.answered },
        setWhere: sql`excluded.score >= ${assignmentProgress.score}`,
      });
  },
});
