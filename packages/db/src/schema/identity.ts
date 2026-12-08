import { sql } from 'drizzle-orm';
import {
  bigint,
  boolean,
  check,
  date,
  index,
  integer,
  jsonb,
  smallint,
  text,
  timestamp,
  uniqueIndex,
  uuid,
} from 'drizzle-orm/pg-core';
import { auditColumns, deletedAt, id } from './_columns.js';
import { identity } from './contexts.js';

export const roleEnum = identity.enum('role', [
  'student',
  'teacher',
  'editor',
  'admin',
  'guardian',
]);

/* ---------- Tabellen, die Better Auth verwaltet (Feldnamen = Better-Auth-Modell) ---------- */

export const users = identity.table(
  'users',
  {
    id: id(),
    name: text().notNull(),
    email: text().notNull(),
    emailVerified: boolean().notNull().default(false),
    image: text(),
    role: roleEnum().notNull().default('student'),
    ...auditColumns(),
    deletedAt: deletedAt(),
  },
  (t) => [uniqueIndex('users_email_lower_uq').on(sql`lower(${t.email})`)],
);

export const sessions = identity.table(
  'sessions',
  {
    id: id(),
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    token: text().notNull().unique(),
    expiresAt: timestamp({ withTimezone: true }).notNull(),
    ipAddress: text(),
    userAgent: text(),
    ...auditColumns(),
  },
  (t) => [index('sessions_user_idx').on(t.userId)],
);

export const accounts = identity.table(
  'accounts',
  {
    id: id(),
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    accountId: text().notNull(),
    providerId: text().notNull(),
    accessToken: text(),
    refreshToken: text(),
    idToken: text(),
    accessTokenExpiresAt: timestamp({ withTimezone: true }),
    refreshTokenExpiresAt: timestamp({ withTimezone: true }),
    scope: text(),
    /** Argon2id-Hash, nur bei providerId = 'credential' */
    password: text(),
    ...auditColumns(),
  },
  (t) => [
    index('accounts_user_idx').on(t.userId),
    uniqueIndex('accounts_provider_uq').on(t.providerId, t.accountId),
  ],
);

export const verifications = identity.table(
  'verifications',
  {
    id: id(),
    identifier: text().notNull(),
    value: text().notNull(),
    expiresAt: timestamp({ withTimezone: true }).notNull(),
    ...auditColumns(),
  },
  (t) => [index('verifications_identifier_idx').on(t.identifier)],
);

export const rateLimits = identity.table('rate_limits', {
  id: id(),
  key: text().notNull().unique(),
  count: integer().notNull(),
  lastRequest: bigint({ mode: 'number' }).notNull(),
});

/* ---------- Fachliche Identity-Daten ---------- */

export const profiles = identity.table(
  'profiles',
  {
    userId: uuid()
      .primaryKey()
      .references(() => users.id, { onDelete: 'cascade' }),
    schoolType: text(),
    schoolGrade: smallint(),
    bhsCluster: text(),
    maturaDate: date({ mode: 'string' }),
    /** Nur das Geburtsjahr (Datensparsamkeit) – reicht für die 14-Jahres-Grenze */
    birthYear: smallint(),
    goals: jsonb()
      .$type<{ targetGrade?: number; weeklyMinutes?: number; note?: string }>()
      .notNull()
      .default({}),
    settings: jsonb()
      .$type<{
        theme?: 'system' | 'light' | 'dark';
        emailReminders?: boolean;
        pushReminders?: boolean;
        quietHours?: [string, string];
      }>()
      .notNull()
      .default({}),
    timezone: text().notNull().default('Europe/Vienna'),
    onboardedAt: timestamp({ withTimezone: true }),
    ...auditColumns(),
  },
  (t) => [
    check('profiles_grade_ck', sql`${t.schoolGrade} between 5 and 13`),
    check('profiles_birth_year_ck', sql`${t.birthYear} between 1900 and 2100`),
  ],
);

export const consentPurposeEnum = identity.enum('consent_purpose', [
  'terms',
  'privacy',
  'reminders',
  'analytics',
  'guardian',
]);

/** Protokoll aller Einwilligungen (append-only; Widerruf = neuer Eintrag mit granted = false). */
export const consents = identity.table(
  'consents',
  {
    id: id(),
    userId: uuid()
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    purpose: consentPurposeEnum().notNull(),
    version: text().notNull(),
    granted: boolean().notNull(),
    grantedBy: text({ enum: ['self', 'guardian'] })
      .notNull()
      .default('self'),
    guardianEmail: text(),
    recordedAt: timestamp({ withTimezone: true }).notNull().defaultNow(),
  },
  (t) => [index('consents_user_purpose_idx').on(t.userId, t.purpose, t.recordedAt)],
);

/** Offene Anfragen zur Elternzustimmung (Token wird nur gehasht gespeichert). */
export const guardianRequests = identity.table('guardian_requests', {
  id: id(),
  userId: uuid()
    .notNull()
    .references(() => users.id, { onDelete: 'cascade' }),
  guardianEmail: text().notNull(),
  tokenHash: text().notNull().unique(),
  expiresAt: timestamp({ withTimezone: true }).notNull(),
  confirmedAt: timestamp({ withTimezone: true }),
  ...auditColumns(),
});
