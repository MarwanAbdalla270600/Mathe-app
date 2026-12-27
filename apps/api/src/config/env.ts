import { z } from 'zod';

const csv = z.string().transform((s) =>
  s
    .split(',')
    .map((v) => v.trim())
    .filter(Boolean),
);

const EnvSchema = z.object({
  NODE_ENV: z.enum(['development', 'test', 'production']).default('development'),
  LOG_LEVEL: z.enum(['fatal', 'error', 'warn', 'info', 'debug', 'trace', 'silent']).default('info'),
  API_PORT: z.coerce.number().int().positive().default(3000),
  API_PUBLIC_URL: z.url().default('http://localhost:3000'),
  WEB_PUBLIC_URL: z.url().default('http://localhost:4200'),
  CORS_ORIGINS: csv.default(['http://localhost:4200']),
  DATABASE_URL: z.string().min(1),
  AUTH_SECRET: z.string().min(32, 'AUTH_SECRET muss mindestens 32 Zeichen lang sein'),
  SMTP_HOST: z.string().default('localhost'),
  SMTP_PORT: z.coerce.number().int().positive().default(1025),
  SMTP_USER: z.string().optional(),
  SMTP_PASSWORD: z.string().optional(),
  /**
   * E-Mail-Bestätigung bei der Registrierung. `false` nur für Testinstanzen: neue Konten gelten
   * sofort als bestätigt und es wird keine Bestätigungsmail verschickt.
   */
  AUTH_REQUIRE_EMAIL_VERIFICATION: z.stringbool().default(true),
  MAIL_FROM: z.string().default('MatheMaturaPilot <noreply@mathematurapilot.local>'),
  GOOGLE_CLIENT_ID: z.string().optional(),
  GOOGLE_CLIENT_SECRET: z.string().optional(),
  MICROSOFT_CLIENT_ID: z.string().optional(),
  MICROSOFT_CLIENT_SECRET: z.string().optional(),
  AI_TUTOR_ENABLED: z.stringbool().default(false),
  ANTHROPIC_API_KEY: z.string().optional(),
  AI_TUTOR_MODEL: z.string().default('claude-haiku-5-5'),
  /** Welche Aufgaben-Status Lernende sehen. Leer = Produktion: published, sonst published + review */
  CONTENT_VISIBLE_STATUSES: csv.optional(),
  /** Betreiberangaben für Impressum und Datenschutzerklärung (in Produktion Pflicht) */
  LEGAL_OPERATOR: z.string().optional(),
  LEGAL_ADDRESS: z.string().optional(),
  LEGAL_EMAIL: z.string().optional(),
  LEGAL_UID: z.string().optional(),
  LEGAL_HOSTING: z.string().optional(),
});

/** Zusätzliche Regeln für NODE_ENV=production: unsichere Entwicklungswerte brechen den Start ab. */
const productionIssues = (env: z.infer<typeof EnvSchema>): string[] => {
  if (env.NODE_ENV !== 'production') return [];
  const issues: string[] = [];
  if (/change-me|ci-only/i.test(env.AUTH_SECRET))
    issues.push('AUTH_SECRET: Beispielwert ersetzen (openssl rand -base64 48)');
  for (const [k, v] of [
    ['API_PUBLIC_URL', env.API_PUBLIC_URL],
    ['WEB_PUBLIC_URL', env.WEB_PUBLIC_URL],
  ] as const)
    if (!v.startsWith('https://')) issues.push(`${k}: in Produktion nur https`);
  for (const k of ['LEGAL_OPERATOR', 'LEGAL_ADDRESS', 'LEGAL_EMAIL'] as const)
    if (!env[k]?.trim()) issues.push(`${k}: für Impressum und Datenschutzerklärung erforderlich`);
  return issues;
};

export type Env = Omit<z.infer<typeof EnvSchema>, 'CONTENT_VISIBLE_STATUSES'> & {
  readonly CONTENT_VISIBLE_STATUSES: string[];
};

/** Liest und validiert die Umgebung einmalig beim Start: Fehlkonfiguration bricht sofort ab. */
export const loadEnv = (source: NodeJS.ProcessEnv = process.env): Env => {
  const parsed = EnvSchema.safeParse(source);
  if (!parsed.success) {
    const details = parsed.error.issues
      .map((i) => `  ${i.path.join('.')}: ${i.message}`)
      .join('\n');
    throw new Error(`Ungültige Konfiguration:\n${details}`);
  }
  const env = parsed.data;
  const prod = productionIssues(env);
  if (prod.length > 0)
    throw new Error(`Ungültige Produktionskonfiguration:\n  ${prod.join('\n  ')}`);
  return {
    ...env,
    CONTENT_VISIBLE_STATUSES:
      env.CONTENT_VISIBLE_STATUSES ??
      (env.NODE_ENV === 'production' ? ['published'] : ['published', 'review']),
  };
};
