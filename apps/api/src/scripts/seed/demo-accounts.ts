import type { Role, SchoolType } from '@mmp/domain';
import { type Database, profiles, users } from '@mmp/db';
import { eq, sql } from 'drizzle-orm';
import type { Auth } from '../../modules/identity/index.js';

export const DEMO_PASSWORD = 'Matura-Demo-2026';

interface DemoAccount {
  readonly email: string;
  readonly name: string;
  readonly role: Role;
  readonly profile: {
    schoolType: SchoolType;
    schoolGrade: number;
    birthYear: number;
    maturaDate?: string;
    bhsCluster?: string;
  };
}

export const DEMO_ACCOUNTS: readonly DemoAccount[] = [
  {
    email: 'schueler@demo.mathematurapilot.at',
    name: 'Lena (Demo)',
    role: 'student',
    profile: { schoolType: 'AHS', schoolGrade: 12, birthYear: 2008, maturaDate: '2027-05-07' },
  },
  {
    email: 'htl@demo.mathematurapilot.at',
    name: 'Jonas (Demo)',
    role: 'student',
    profile: {
      schoolType: 'HTL',
      schoolGrade: 13,
      birthYear: 2007,
      maturaDate: '2027-05-10',
      bhsCluster: 'HTL',
    },
  },
  {
    email: 'lehrer@demo.mathematurapilot.at',
    name: 'Mag. Huber (Demo)',
    role: 'teacher',
    profile: { schoolType: 'AHS', schoolGrade: 12, birthYear: 1985 },
  },
  {
    email: 'redaktion@demo.mathematurapilot.at',
    name: 'Redaktion (Demo)',
    role: 'editor',
    profile: { schoolType: 'AHS', schoolGrade: 12, birthYear: 1980 },
  },
  {
    email: 'admin@demo.mathematurapilot.at',
    name: 'Admin (Demo)',
    role: 'admin',
    profile: { schoolType: 'AHS', schoolGrade: 12, birthYear: 1980 },
  },
];

/** Legt Demo-Konten über Better Auth an (echter Passwort-Hash) und setzt sie auf „bestätigt“. */
export const seedDemoAccounts = async (
  db: Database,
  auth: Pick<Auth, 'api'>,
): Promise<string[]> => {
  const created: string[] = [];
  for (const account of DEMO_ACCOUNTS) {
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
