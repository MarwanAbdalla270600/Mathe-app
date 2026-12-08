import {
  index,
  integer,
  primaryKey,
  real,
  smallint,
  text,
  timestamp,
  uniqueIndex,
  uuid,
} from 'drizzle-orm/pg-core';
import { auditColumns, id } from './_columns.js';
import { classroom } from './contexts.js';
import { users } from './identity.js';

export const classes = classroom.table(
  'classes',
  {
    id: id(),
    teacherId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    name: text().notNull(),
    schoolYear: text().notNull(),
    joinCode: text().notNull(),
    archivedAt: timestamp({ withTimezone: true }),
    ...auditColumns(),
  },
  (t) => [
    uniqueIndex('classes_join_code_uq').on(t.joinCode),
    index('classes_teacher_idx').on(t.teacherId),
  ],
);

export const memberships = classroom.table(
  'memberships',
  {
    classId: uuid()
      .notNull()
      .references(() => classes.id, { onDelete: 'cascade' }),
    studentId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    joinedAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
  },
  (t) => [
    primaryKey({ columns: [t.classId, t.studentId] }),
    index('memberships_student_idx').on(t.studentId),
  ],
);

export const assignments = classroom.table(
  'assignments',
  {
    id: id(),
    classId: uuid()
      .notNull()
      .references(() => classes.id, { onDelete: 'cascade' }),
    title: text().notNull(),
    competences: text().array().notNull(),
    taskCount: smallint().notNull(),
    dueAt: timestamp({ withTimezone: true }),
    ...auditColumns(),
  },
  (t) => [index('assignments_class_idx').on(t.classId)],
);

/** Aus `practice.session_completed` (Event) – kein direkter Zugriff auf Practice-Tabellen. */
export const assignmentProgress = classroom.table(
  'assignment_progress',
  {
    assignmentId: uuid()
      .notNull()
      .references(() => assignments.id, { onDelete: 'cascade' }),
    studentId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    completedAt: timestamp({ withTimezone: true }).notNull(),
    answered: integer().notNull(),
    score: real().notNull(),
    maxScore: real().notNull(),
  },
  (t) => [primaryKey({ columns: [t.assignmentId, t.studentId] })],
);
