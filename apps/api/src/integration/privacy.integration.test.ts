import { randomUUID } from 'node:crypto';
import {
  badges,
  consents,
  createDatabase,
  outbox,
  practiceSessions,
  profiles,
  users,
} from '@mmp/db';
import { eq, inArray } from 'drizzle-orm';
import { afterAll, describe, expect, it } from 'vitest';
import { createDrizzlePrivacyRepository } from '../modules/privacy/index.js';

/**
 * Läuft gegen eine echte, migrierte Datenbank (`pnpm test:integration`, nutzt DATABASE_URL).
 * Prüft, dass Export und Löschung alle Bereiche erfassen – die Kaskaden-Fremdschlüssel sind
 * die eigentliche Garantie für Art. 17 DSGVO und lassen sich nur hier testen.
 */
const url = process.env['DATABASE_URL'];
const handle = url ? createDatabase(url, { max: 2 }) : null;

afterAll(async () => {
  await handle?.pool.end();
});

describe.skipIf(!handle)('Datenschutz gegen Postgres', () => {
  const db = handle!.db;
  const repo = createDrizzlePrivacyRepository(db);

  const createUser = async () => {
    const id = randomUUID();
    await db.insert(users).values({ id, name: 'Integration', email: `it-${id}@example.at` });
    await db.insert(profiles).values({ userId: id, schoolType: 'AHS', schoolGrade: 11 });
    await db
      .insert(consents)
      .values({ userId: id, purpose: 'privacy', version: '2026-1', granted: true });
    await db.insert(practiceSessions).values({ userId: id, mode: 'mixed', taskIds: [] });
    await db.insert(badges).values({ userId: id, badgeId: 'erste-antwort' });
    await db.insert(outbox).values({
      eventId: randomUUID(),
      type: 'practice.answer_recorded',
      aggregateId: randomUUID(),
      payload: { userId: id },
      occurredAt: new Date(),
      // bereits zugestellt markieren, damit ein parallel laufender Dispatcher sie nicht anfasst
      publishedAt: new Date(),
    });
    return id;
  };

  it('exportiert alle Bereiche einer Person', async () => {
    const id = await createUser();
    const data = await repo.collect(id);
    expect(data).toMatchObject({
      konto: { email: `it-${id}@example.at` },
      profil: { schoolGrade: 11 },
      einwilligungen: [expect.anything()],
      uebungen: { sitzungen: [expect.anything()] },
      engagement: { abzeichen: [expect.anything()] },
    });
    await repo.deleteUser(id);
  });

  it('löscht Konto, abhängige Daten und eigene Events – fremde bleiben', async () => {
    const id = await createUser();
    const other = await createUser();
    await repo.deleteUser(id);

    expect(await db.select().from(users).where(eq(users.id, id))).toEqual([]);
    expect(await db.select().from(profiles).where(eq(profiles.userId, id))).toEqual([]);
    expect(await db.select().from(consents).where(eq(consents.userId, id))).toEqual([]);
    expect(await db.select().from(practiceSessions).where(eq(practiceSessions.userId, id))).toEqual(
      [],
    );
    expect(await db.select().from(badges).where(eq(badges.userId, id))).toEqual([]);
    const events = await db.select({ payload: outbox.payload }).from(outbox);
    const owners = events.map((e) => (e.payload as { userId?: string }).userId);
    expect(owners).not.toContain(id);
    expect(owners).toContain(other);

    await repo.deleteUser(other);
    expect(
      await db
        .select()
        .from(users)
        .where(inArray(users.id, [id, other])),
    ).toEqual([]);
  });
});
