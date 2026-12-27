import { hash, verify } from '@node-rs/argon2';
import { CURRENT_PRIVACY_VERSION, CURRENT_TERMS_VERSION } from '@mmp/domain';
import {
  type Database,
  accounts,
  consents,
  profiles,
  rateLimits,
  sessions,
  users,
  verifications,
} from '@mmp/db';
import { betterAuth } from 'better-auth';
import { drizzleAdapter } from 'better-auth/adapters/drizzle';
import type { Mailer } from '../../../shared/mail/mailer.js';
import { resetPasswordMail, verifyEmailMail } from '../../../shared/mail/templates.js';

/** OWASP-Empfehlung für Argon2id (19 MiB, 2 Iterationen, 1 Thread). */
const ARGON2 = { memoryCost: 19_456, timeCost: 2, parallelism: 1 } as const;

export interface AuthConfig {
  readonly secret: string;
  /** Öffentliche Herkunft, unter der die Nutzer:innen die App sehen (Cookies gelten dafür). */
  readonly baseUrl: string;
  readonly trustedOrigins: readonly string[];
  readonly production: boolean;
  /** E-Mail-Bestätigung erzwingen (Standard). `false`: Konten gelten sofort als bestätigt. */
  readonly requireEmailVerification?: boolean | undefined;
  readonly google?: { clientId: string; clientSecret: string } | undefined;
  readonly microsoft?: { clientId: string; clientSecret: string } | undefined;
}

export const createAuth = (db: Database, mailer: Mailer, config: AuthConfig) => {
  const mustVerify = config.requireEmailVerification ?? true;
  return betterAuth({
    appName: 'MatheMaturaPilot',
    secret: config.secret,
    baseURL: config.baseUrl,
    basePath: '/api/auth',
    trustedOrigins: [...config.trustedOrigins],
    database: drizzleAdapter(db, {
      provider: 'pg',
      schema: {
        user: users,
        session: sessions,
        account: accounts,
        verification: verifications,
        rateLimit: rateLimits,
      },
    }),
    advanced: {
      database: { generateId: 'uuid' },
      cookiePrefix: 'mmp',
      // Client-IP für das Login-Rate-Limit: X-Real-IP setzt nginx selbst (aus der echten
      // Verbindung bzw. der vertrauenswürdigen Proxy-Kette), X-Forwarded-For wäre fälschbar.
      ipAddress: { ipAddressHeaders: ['x-real-ip'] },
      useSecureCookies: config.production,
      defaultCookieAttributes: { httpOnly: true, sameSite: 'lax', secure: config.production },
    },
    user: {
      additionalFields: {
        role: { type: 'string', required: false, defaultValue: 'student', input: false },
      },
    },
    session: {
      expiresIn: 60 * 60 * 24 * 30,
      updateAge: 60 * 60 * 24,
    },
    emailAndPassword: {
      enabled: true,
      requireEmailVerification: mustVerify,
      minPasswordLength: 10,
      maxPasswordLength: 128,
      resetPasswordTokenExpiresIn: 60 * 60,
      revokeSessionsOnPasswordReset: true,
      password: {
        hash: (password) => hash(password, ARGON2),
        verify: ({ hash: stored, password }) => verify(stored, password),
      },
      sendResetPassword: async ({ user, url }) => {
        await mailer.send(resetPasswordMail(user.email, user.name, url));
      },
    },
    emailVerification: {
      sendOnSignUp: mustVerify,
      autoSignInAfterVerification: true,
      expiresIn: 60 * 60 * 24,
      sendVerificationEmail: async ({ user, url }) => {
        await mailer.send(verifyEmailMail(user.email, user.name, url));
      },
    },
    socialProviders: {
      ...(config.google ? { google: { ...config.google, prompt: 'select_account' as const } } : {}),
      ...(config.microsoft
        ? {
            microsoft: {
              ...config.microsoft,
              tenantId: 'common',
              prompt: 'select_account' as const,
            },
          }
        : {}),
    },
    rateLimit: {
      enabled: true,
      storage: 'database',
      modelName: 'rateLimit',
      window: 60,
      max: 100,
      customRules: {
        '/sign-in/email': { window: 60, max: 5 },
        '/sign-up/email': { window: 60, max: 5 },
        '/request-password-reset': { window: 300, max: 3 },
        '/send-verification-email': { window: 300, max: 3 },
      },
    },
    databaseHooks: {
      user: {
        create: {
          // Ohne Bestätigungspflicht (Testinstanz) gilt die Adresse sofort als bestätigt
          before: (user) =>
            Promise.resolve(mustVerify ? true : { data: { ...user, emailVerified: true } }),
          // Mit der Registrierung werden AGB und Datenschutzerklärung akzeptiert (Checkbox im Formular).
          after: async (user) => {
            await db.insert(profiles).values({ userId: user.id }).onConflictDoNothing();
            await db.insert(consents).values([
              { userId: user.id, purpose: 'terms', version: CURRENT_TERMS_VERSION, granted: true },
              {
                userId: user.id,
                purpose: 'privacy',
                version: CURRENT_PRIVACY_VERSION,
                granted: true,
              },
            ]);
          },
        },
      },
    },
  });
};

export type Auth = ReturnType<typeof createAuth>;
