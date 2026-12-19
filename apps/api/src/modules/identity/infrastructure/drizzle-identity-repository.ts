import type { Profile } from '@mmp/contracts';
import { isProfileComplete, isRole, isSchoolType } from '@mmp/domain';
import { type Database, profiles, users } from '@mmp/db';
import { and, eq, isNull } from 'drizzle-orm';
import type { IdentityRepository } from '../application/ports.js';

export const createDrizzleIdentityRepository = (db: Database): IdentityRepository => ({
  async findUserWithProfile(userId) {
    const [row] = await db
      .select({ user: users, profile: profiles })
      .from(users)
      .leftJoin(profiles, eq(profiles.userId, users.id))
      .where(and(eq(users.id, userId), isNull(users.deletedAt)));
    if (!row) return null;
    const p = row.profile;
    const profile: Profile = {
      schoolType: p?.schoolType && isSchoolType(p.schoolType) ? p.schoolType : null,
      maturaDate: p?.maturaDate ?? null,
      goals: p?.goals ?? {},
      settings: p?.settings ?? {},
      timezone: p?.timezone ?? 'Europe/Vienna',
    };
    return {
      user: {
        id: row.user.id,
        name: row.user.name,
        email: row.user.email,
        emailVerified: row.user.emailVerified,
        role: isRole(row.user.role) ? row.user.role : 'student',
      },
      profile,
    };
  },

  async updateProfile(userId, input, now) {
    const { name, ...rest } = input;
    await db.transaction(async (tx) => {
      if (name) await tx.update(users).set({ name }).where(eq(users.id, userId));
      const [existing] = await tx.select().from(profiles).where(eq(profiles.userId, userId));
      const merged = {
        schoolType:
          rest.schoolType !== undefined ? rest.schoolType : (existing?.schoolType ?? null),
        maturaDate:
          rest.maturaDate !== undefined ? rest.maturaDate : (existing?.maturaDate ?? null),
        goals: rest.goals ? { ...existing?.goals, ...rest.goals } : (existing?.goals ?? {}),
        settings: rest.settings
          ? { ...existing?.settings, ...rest.settings }
          : (existing?.settings ?? {}),
      };
      const onboardedAt =
        existing?.onboardedAt ??
        (isProfileComplete({
          ...merged,
          schoolType:
            merged.schoolType && isSchoolType(merged.schoolType) ? merged.schoolType : null,
        })
          ? now
          : null);
      await tx
        .insert(profiles)
        .values({ userId, ...merged, onboardedAt })
        .onConflictDoUpdate({ target: profiles.userId, set: { ...merged, onboardedAt } });
    });
  },
});
