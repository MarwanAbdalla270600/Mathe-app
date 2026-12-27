import type { FeedbackCategory, FeedbackDto } from '@mmp/contracts';
import { type Database, feedback, tasks, users } from '@mmp/db';
import { desc, eq, sql } from 'drizzle-orm';
import type { FeedbackRepository } from '../application/feedback-service.js';

const CATEGORIES: readonly FeedbackCategory[] = ['task', 'usability', 'idea', 'other'];

export const createDrizzleFeedbackRepository = (db: Database): FeedbackRepository => ({
  async create(input) {
    await db.insert(feedback).values({
      userId: input.userId,
      category: input.category,
      message: input.message,
      path: input.path,
      taskId: input.taskId ?? null,
      variant: input.variant ?? null,
      userAgent: input.userAgent,
      viewport: input.viewport ?? null,
    });
  },
  async list() {
    const rows = await db
      .select({
        id: feedback.id,
        category: feedback.category,
        message: feedback.message,
        path: feedback.path,
        taskId: feedback.taskId,
        taskTitle: sql<string | null>`${tasks.document}->>'title'`,
        variant: feedback.variant,
        userAgent: feedback.userAgent,
        viewport: feedback.viewport,
        status: feedback.status,
        createdAt: feedback.createdAt,
        userId: users.id,
        userName: users.name,
        userEmail: users.email,
      })
      .from(feedback)
      .innerJoin(users, eq(users.id, feedback.userId))
      .leftJoin(tasks, eq(tasks.id, feedback.taskId))
      .orderBy(desc(feedback.createdAt))
      .limit(1000);
    return rows.map((r): FeedbackDto => ({
      id: r.id,
      category: CATEGORIES.includes(r.category as FeedbackCategory)
        ? (r.category as FeedbackCategory)
        : 'other',
      message: r.message,
      path: r.path,
      taskId: r.taskId,
      taskTitle: r.taskTitle,
      variant: r.variant,
      userAgent: r.userAgent,
      viewport: r.viewport,
      status: r.status === 'done' ? 'done' : 'new',
      createdAt: r.createdAt.toISOString(),
      user: { id: r.userId, name: r.userName, email: r.userEmail },
    }));
  },
  async setStatus(id, status) {
    const r = await db
      .update(feedback)
      .set({ status })
      .where(eq(feedback.id, id))
      .returning({ id: feedback.id });
    return r.length > 0;
  },
  async delete(id) {
    const r = await db.delete(feedback).where(eq(feedback.id, id)).returning({ id: feedback.id });
    return r.length > 0;
  },
});
