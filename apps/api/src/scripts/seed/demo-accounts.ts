import type { Role, SchoolType } from '@mmp/domain';
import { type Database, profiles, users } from '@mmp/db';
import { eq, sql } from 'drizzle-orm';
import type { Auth } from '../../modules/identity/index.js';

export const DEMO_PASSWORD = 'Matura-Demo-2026';

interface DemoAccount {
  readonly email: string;
  readonly name: string;
  readonly role: Role;
  readonly profile: { schoolType: SchoolType; maturaDate?: string };
}

export const DEMO_ACCOUNTS: readonly DemoAccount[] = [
  {
    email: 'schueler@demo.mathematurapilot.at',
    name: 'Lena (Demo)',
    role: 'student',
    profile: { schoolType: 'AHS', maturaDate: '2027-05-07' },
  },
  {
    email: 'htl@demo.mathematurapilot.at',
    name: 'Jonas (Demo)',
    role: 'student',
    profile: { schoolType: 'HTL', maturaDate: '2027-05-10' },
  },
  {
    email: 'redaktion@demo.mathematurapilot.at',
    name: 'Redaktion (Demo)',
    role: 'editor',
    profile: { schoolType: 'AHS' },
  },
  {
    email: 'admin@demo.mathematurapilot.at',
    name: 'Admin (Demo)',
    role: 'admin',
    profile: { schoolType: 'AHS' },
  },
];

/** Legt Demo-Konten über Better Auth an (echter Passwort-Hash) und setzt sie auf „bestätigt“. */
export const seedDemoAccounts = async (
  db: Database,
  auth: Pick<Auth, 'api'>,
  studentsOnly = false,
): Promise<string[]> => {
  const created: string[] = [];
  for (const account of DEMO_ACCOUNTS.filter((a) => !studentsOnly || a.role === 'student')) {
    const [existing] = await db
      .select({ id: users.id })
      .from(users)
      .where(eq(sql`lower(${users.email})`, account.email));
    let userId = existing?.id;
    if (!userId) {
      const result = await auth.api.signUpEmail({
        body: { email: account.email, password: DEMO_PASSWORD, name: account.name },
      });
      userId = result.user.id;
      created.push(account.email);
    }
    await db
      .update(users)
      .set({ emailVerified: true, role: account.role })
      .where(eq(users.id, userId));
    await db
      .insert(profiles)
      .values({ userId, ...account.profile, onboardedAt: new Date() })
      .onConflictDoUpdate({
        target: profiles.userId,
        set: { ...account.profile, onboardedAt: new Date() },
      });
  }
  return created;
};
