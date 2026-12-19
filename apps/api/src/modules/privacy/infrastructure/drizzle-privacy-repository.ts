import {
  type Database,
  accounts,
  assignmentProgress,
  badges,
  classes,
  competenceMastery,
  consents,
  dailyActivity,
  guardianRequests,
  memberships,
  outbox,
  practiceAttempts,
  practiceSessions,
  profiles,
  remindersSent,
  sessions,
  simulationResults,
  simulations,
  users,
} from '@mmp/db';
import { and, eq, sql } from 'drizzle-orm';
import type { PrivacyRepository } from '../application/privacy-service.js';

export const createDrizzlePrivacyRepository = (db: Database): PrivacyRepository => ({
  async collect(userId) {
    const [user] = await db
      .select({
        id: users.id,
        name: users.name,
        email: users.email,
        emailVerified: users.emailVerified,
        role: users.role,
        createdAt: users.createdAt,
      })
      .from(users)
      .where(eq(users.id, userId));
    const by = <T extends { userId: unknown }>(t: T) => eq(t.userId as never, userId);
    return {
      konto: user ?? null,
      profil: (await db.select().from(profiles).where(by(profiles)))[0] ?? null,
      einwilligungen: await db.select().from(consents).where(by(consents)),
      elternzustimmung: await db
        .select({
          guardianEmail: guardianRequests.guardianEmail,
          expiresAt: guardianRequests.expiresAt,
          confirmedAt: guardianRequests.confirmedAt,
        })
        .from(guardianRequests)
        .where(by(guardianRequests)),
      anmeldungen: await db
        .select({
          createdAt: sessions.createdAt,
          expiresAt: sessions.expiresAt,
          userAgent: sessions.userAgent,
          ipAddress: sessions.ipAddress,
        })
        .from(sessions)
        .where(by(sessions)),
      verknuepfteKonten: await db
        .select({ providerId: accounts.providerId, createdAt: accounts.createdAt })
        .from(accounts)
        .where(by(accounts)),
      uebungen: {
        sitzungen: await db.select().from(practiceSessions).where(by(practiceSessions)),
        antworten: await db.select().from(practiceAttempts).where(by(practiceAttempts)),
      },
      simulationen: await db.select().from(simulations).where(by(simulations)),
      lernstand: {
        kompetenzen: await db.select().from(competenceMastery).where(by(competenceMastery)),
        aktivitaet: await db.select().from(dailyActivity).where(by(dailyActivity)),
        simulationsergebnisse: await db
          .select()
          .from(simulationResults)
          .where(by(simulationResults)),
      },
      engagement: {
        abzeichen: await db.select().from(badges).where(by(badges)),
        erinnerungen: await db.select().from(remindersSent).where(by(remindersSent)),
      },
      klassen: {
        mitgliedschaften: await db
          .select({ classId: memberships.classId, joinedAt: memberships.joinedAt })
          .from(memberships)
          .where(eq(memberships.studentId, userId)),
        erledigteAuftraege: await db
          .select()
          .from(assignmentProgress)
          .where(eq(assignmentProgress.studentId, userId)),
        eigeneKlassen: await db.select().from(classes).where(eq(classes.teacherId, userId)),
      },
    };
  },
  async contact(userId) {
    const [u] = await db
      .select({ email: users.email, name: users.name })
      .from(users)
      .where(eq(users.id, userId));
    return u ?? null;
  },
  async passwordHash(userId) {
    const [a] = await db
      .select({ password: accounts.password })
      .from(accounts)
      .where(and(eq(accounts.userId, userId), eq(accounts.providerId, 'credential')));
    return a?.password ?? null;
  },
  async deleteUser(userId) {
    await db.transaction(async (tx) => {
      // Noch nicht zugestellte Events mit Personenbezug verwerfen
      await tx.delete(outbox).where(sql`${outbox.payload}->>'userId' = ${userId}`);
      await tx.delete(users).where(eq(users.id, userId));
    });
  },
});
