import { z } from 'zod';

export const ClassDtoSchema = z
  .object({
    id: z.uuid(),
    name: z.string(),
    schoolYear: z.string(),
    joinCode: z.string(),
    memberCount: z.number().int(),
    archived: z.boolean(),
    createdAt: z.string(),
  })
  .meta({ id: 'Class' });

export const AssignmentDtoSchema = z
  .object({
    id: z.uuid(),
    classId: z.uuid(),
    title: z.string(),
    competences: z.array(z.string()),
    taskCount: z.number().int(),
    dueAt: z.string().nullable(),
    createdAt: z.string(),
    /** Lehrkraft: wie viele erledigt; Schüler:in: selbst erledigt */
    doneCount: z.number().int().nullable(),
    done: z.boolean().nullable(),
    score: z.number().nullable(),
    maxScore: z.number().nullable(),
  })
  .meta({ id: 'Assignment' });

export const ClassDetailDtoSchema = ClassDtoSchema.extend({
  members: z.array(
    z.object({
      id: z.uuid(),
      name: z.string(),
      joinedAt: z.string(),
      lastActiveDay: z.string().nullable(),
      answers7d: z.number().int(),
      assignmentsDone: z.number().int(),
    }),
  ),
  assignments: z.array(AssignmentDtoSchema),
  /** Klassendurchschnitt pro Kompetenz – nur ab 5 beitragenden Personen (k-Anonymität) */
  competenceAverages: z.array(
    z.object({
      code: z.string(),
      description: z.string(),
      average: z.number().nullable(),
      contributors: z.number().int(),
    }),
  ),
  minGroupSize: z.number().int(),
}).meta({ id: 'ClassDetail' });

export const StudentClassDtoSchema = z
  .object({
    id: z.uuid(),
    name: z.string(),
    teacherName: z.string(),
    assignments: z.array(AssignmentDtoSchema),
  })
  .meta({ id: 'StudentClass' });

export const CreateClassSchema = z
  .object({
    name: z.string().trim().min(1).max(60),
    schoolYear: z
      .string()
      .trim()
      .regex(/^\d{4}\/\d{2}$/, 'Format: 2026/27'),
  })
  .meta({ id: 'CreateClass' });

export const CreateAssignmentSchema = z
  .object({
    title: z.string().trim().min(1).max(120),
    competences: z.array(z.string().max(20)).min(1).max(10),
    taskCount: z.number().int().min(1).max(20),
    dueAt: z.iso.datetime({ offset: true }).nullable().optional(),
  })
  .meta({ id: 'CreateAssignment' });

export const JoinClassSchema = z
  .object({ code: z.string().trim().min(4).max(12) })
  .meta({ id: 'JoinClass' });

export type ClassDto = z.infer<typeof ClassDtoSchema>;
export type ClassDetailDto = z.infer<typeof ClassDetailDtoSchema>;
export type AssignmentDto = z.infer<typeof AssignmentDtoSchema>;
export type StudentClassDto = z.infer<typeof StudentClassDtoSchema>;
export type CreateClass = z.infer<typeof CreateClassSchema>;
export type CreateAssignment = z.infer<typeof CreateAssignmentSchema>;
