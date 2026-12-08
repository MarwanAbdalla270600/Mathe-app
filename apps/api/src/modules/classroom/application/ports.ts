export interface ClassRecord {
  readonly id: string;
  readonly teacherId: string;
  readonly name: string;
  readonly schoolYear: string;
  readonly joinCode: string;
  readonly archivedAt: Date | null;
  readonly createdAt: Date;
}

export interface AssignmentRecord {
  readonly id: string;
  readonly classId: string;
  readonly title: string;
  readonly competences: readonly string[];
  readonly taskCount: number;
  readonly dueAt: Date | null;
  readonly createdAt: Date;
}

export interface ProgressRecord {
  readonly assignmentId: string;
  readonly studentId: string;
  readonly completedAt: Date;
  readonly score: number;
  readonly maxScore: number;
}

export interface ClassroomRepository {
  createClass(c: Omit<ClassRecord, 'id' | 'archivedAt' | 'createdAt'>): Promise<ClassRecord>;
  classesOfTeacher(teacherId: string): Promise<(ClassRecord & { memberCount: number })[]>;
  findClass(id: string): Promise<ClassRecord | null>;
  findByCode(code: string): Promise<ClassRecord | null>;
  updateClass(
    id: string,
    patch: Partial<Pick<ClassRecord, 'joinCode' | 'archivedAt' | 'name'>>,
  ): Promise<void>;
  members(classId: string): Promise<{ id: string; name: string; joinedAt: Date }[]>;
  addMember(classId: string, studentId: string): Promise<void>;
  removeMember(classId: string, studentId: string): Promise<void>;
  isMember(classId: string, studentId: string): Promise<boolean>;
  classesOfStudent(studentId: string): Promise<(ClassRecord & { teacherName: string })[]>;
  createAssignment(a: Omit<AssignmentRecord, 'id' | 'createdAt'>): Promise<AssignmentRecord>;
  assignments(classId: string): Promise<AssignmentRecord[]>;
  findAssignment(id: string): Promise<AssignmentRecord | null>;
  deleteAssignment(id: string): Promise<void>;
  progress(assignmentIds: readonly string[]): Promise<ProgressRecord[]>;
  recordProgress(p: ProgressRecord & { answered: number }): Promise<void>;
}

/** Lesezugriff auf abgeleitete Lerndaten (Adapter: Analytics). */
export interface LearnerInsights {
  lastActiveDay(userId: string): Promise<string | null>;
  answersSince(userId: string, sinceDay: string): Promise<number>;
  mastery(userId: string): Promise<Map<string, number>>;
  describe(codes: readonly string[]): Promise<Map<string, string>>;
}
