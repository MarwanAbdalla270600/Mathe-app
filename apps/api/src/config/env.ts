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
});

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
  return {
    ...env,
    CONTENT_VISIBLE_STATUSES:
      env.CONTENT_VISIBLE_STATUSES ??
      (env.NODE_ENV === 'production' ? ['published'] : ['published', 'review']),
  };
};
