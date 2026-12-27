import type { AdminUserDto } from '@mmp/contracts';
import { type Database, accounts, outbox, profiles, sessions, users } from '@mmp/db';
import { isRole, isSchoolType } from '@mmp/domain';
import { desc, eq, sql } from 'drizzle-orm';
import type { UserAdminRepository } from '../application/user-admin-service.js';

export const createDrizzleUserAdminRepository = (db: Database): UserAdminRepository => {
  const select = () =>
    db
      .select({
        id: users.id,
        name: users.name,
        email: users.email,
        emailVerified: users.emailVerified,
        role: users.role,
        createdAt: users.createdAt,
        schoolType: profiles.schoolType,
        providers: sql<
          string[]
        >`coalesce((select array_agg(distinct ${accounts.providerId}) from ${accounts} where ${accounts.userId} = ${users.id}), '{}')`,
        lastSeenAt: sql<
          string | null
        >`(select max(${sessions.updatedAt}) from ${sessions} where ${sessions.userId} = ${users.id})`,
      })
      .from(users)
      .leftJoin(profiles, eq(profiles.userId, users.id));
  type Row = Awaited<ReturnType<ReturnType<typeof select>['execute']>>[number];
  const toDto = (r: Row): AdminUserDto => ({
    id: r.id,
    name: r.name,
    email: r.email,
    emailVerified: r.emailVerified,
    role: isRole(r.role) ? r.role : 'student',
    schoolType: r.schoolType && isSchoolType(r.schoolType) ? r.schoolType : null,
    providers: [...r.providers].sort(),
    createdAt: r.createdAt.toISOString(),
    lastSeenAt: r.lastSeenAt ? new Date(r.lastSeenAt).toISOString() : null,
  });
  return {
    async list() {
      return (await select().orderBy(desc(users.createdAt))).map(toDto);
    },
    async find(id) {
      const [r] = await select().where(eq(users.id, id));
      return r ? toDto(r) : null;
    },
    async update(id, input) {
      await db
        .update(users)
        .set({
          ...(input.role !== undefined ? { role: input.role } : {}),
          ...(input.emailVerified !== undefined ? { emailVerified: input.emailVerified } : {}),
          updatedAt: new Date(),
        })
        .where(eq(users.id, id));
    },
    async delete(id) {
      await db.transaction(async (tx) => {
        // Noch nicht zugestellte Events mit Personenbezug verwerfen (wie bei der Selbstlöschung)
        await tx.delete(outbox).where(sql`${outbox.payload}->>'userId' = ${id}`);
        await tx.delete(users).where(eq(users.id, id));
      });
    },
    async countAdmins() {
      const [r] = await db
        .select({ n: sql<number>`count(*)::int` })
        .from(users)
        .where(eq(users.role, 'admin'));
      return r?.n ?? 0;
    },
  };
};
