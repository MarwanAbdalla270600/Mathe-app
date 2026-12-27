import { profiles, users } from '@mmp/db';
import { eq, sql } from 'drizzle-orm';
import { loadEnv } from '../config/env.js';
import { createContainer } from '../container.js';
import { createLogger } from '../shared/logging/logger.js';
import { createMemoryMailer } from '../shared/mail/mailer.js';

/**
 * Legt ein Admin-Konto an oder stuft ein bestehendes hoch (bestätigt, Rolle admin, Profil AHS).
 * Zugangsdaten kommen nur aus der Umgebung – nie ins Repository:
 *   ADMIN_EMAIL=… ADMIN_PASSWORD=… node dist/scripts/create-admin.js
 * Ein bestehendes Konto behält sein Passwort, außer ADMIN_RESET_PASSWORD=true.
 */
const email = process.env['ADMIN_EMAIL']?.trim().toLowerCase();
const password = process.env['ADMIN_PASSWORD'];
const name = process.env['ADMIN_NAME']?.trim() || 'Administration';
if (!email || !password || password.length < 10) {
  console.error('ADMIN_EMAIL und ADMIN_PASSWORD (mind. 10 Zeichen) setzen.');
  process.exit(1);
}

const env = loadEnv();
const container = createContainer(env, createLogger({ ...env, LOG_LEVEL: 'warn' }), {
  mailer: createMemoryMailer(),
});
const { db, auth } = container;

try {
  const [existing] = await db
    .select({ id: users.id })
    .from(users)
    .where(eq(sql`lower(${users.email})`, email));
  let userId = existing?.id;
  if (!userId) {
    userId = (await auth.api.signUpEmail({ body: { email, password, name } })).user.id;
    console.warn(`✓ Konto ${email} angelegt`);
  } else if (process.env['ADMIN_RESET_PASSWORD'] === 'true') {
    const ctx = await auth.$context;
    await ctx.internalAdapter.updatePassword(userId, await ctx.password.hash(password));
    console.warn(`✓ Passwort für ${email} neu gesetzt`);
  }
  await db.update(users).set({ emailVerified: true, role: 'admin' }).where(eq(users.id, userId));
  await db
    .insert(profiles)
    .values({ userId, schoolType: 'AHS', onboardedAt: new Date() })
    .onConflictDoUpdate({
      target: profiles.userId,
      set: { schoolType: sql`coalesce(${profiles.schoolType}, 'AHS')`, onboardedAt: new Date() },
    });
  console.warn(`✓ ${email} ist Admin (E-Mail bestätigt)`);
} finally {
  await container.database.close();
}
