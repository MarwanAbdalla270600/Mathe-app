import type { Profile } from '@mmp/contracts';
import { isProfileComplete, isRole, isSchoolType } from '@mmp/domain';
import { type Database, consents, guardianRequests, profiles, users } from '@mmp/db';
import { and, desc, eq, gt, isNull } from 'drizzle-orm';
import type { IdentityRepository } from '../application/ports.js';

export const createDrizzleIdentityRepository = (db: Database): IdentityRepository => ({
  async findUserWithProfile(userId) {
    const [row] = await db
      .select({ user: users, profile: profiles })
      .from(users)
      .leftJoin(profiles, eq(profiles.userId, users.id))
      .where(and(eq(users.id, userId), isNull(users.deletedAt)));
    if (!row) return null;
    const [latestGuardian] = await db
      .select({ granted: consents.granted })
      .from(consents)
      .where(and(eq(consents.userId, userId), eq(consents.purpose, 'guardian')))
      .orderBy(desc(consents.recordedAt))
      .limit(1);
    const [pending] = await db
      .select({ id: guardianRequests.id })
      .from(guardianRequests)
      .where(
        and(
          eq(guardianRequests.userId, userId),
          isNull(guardianRequests.confirmedAt),
          gt(guardianRequests.expiresAt, new Date()),
        ),
      )
      .limit(1);
    const p = row.profile;
    const profile: Profile = {
      schoolType: p?.schoolType && isSchoolType(p.schoolType) ? p.schoolType : null,
      schoolGrade: p?.schoolGrade ?? null,
      bhsCluster: p?.bhsCluster ?? null,
      maturaDate: p?.maturaDate ?? null,
      birthYear: p?.birthYear ?? null,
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
      hasGuardianConsent: latestGuardian?.granted ?? false,
      guardianRequestPending: Boolean(pending),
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
        schoolGrade:
          rest.schoolGrade !== undefined ? rest.schoolGrade : (existing?.schoolGrade ?? null),
        bhsCluster:
          rest.bhsCluster !== undefined ? rest.bhsCluster : (existing?.bhsCluster ?? null),
        maturaDate:
          rest.maturaDate !== undefined ? rest.maturaDate : (existing?.maturaDate ?? null),
        birthYear: rest.birthYear !== undefined ? rest.birthYear : (existing?.birthYear ?? null),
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

  async createGuardianRequest(input) {
    await db.insert(guardianRequests).values(input);
  },

  async confirmGuardianRequest(tokenHash, now) {
    return db.transaction(async (tx) => {
      const [request] = await tx
        .update(guardianRequests)
        .set({ confirmedAt: now })
        .where(
          and(
            eq(guardianRequests.tokenHash, tokenHash),
            isNull(guardianRequests.confirmedAt),
            gt(guardianRequests.expiresAt, now),
          ),
        )
        .returning();
      if (!request) return null;
      await tx.insert(consents).values({
        userId: request.userId,
        purpose: 'guardian',
        version: 'v1',
        granted: true,
        grantedBy: 'guardian',
        guardianEmail: request.guardianEmail,
        recordedAt: now,
      });
      const [child] = await tx
        .select({ name: users.name })
        .from(users)
        .where(eq(users.id, request.userId));
      return { childName: child?.name ?? 'Ihr Kind' };
    });
  },
});
