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
  AI_TUTOR_ENABLED: z.stringbool().default(false),
});

export type Env = z.infer<typeof EnvSchema>;

/** Liest und validiert die Umgebung einmalig beim Start: Fehlkonfiguration bricht sofort ab. */
export const loadEnv = (source: NodeJS.ProcessEnv = process.env): Env => {
  const parsed = EnvSchema.safeParse(source);
  if (!parsed.success) {
    const details = parsed.error.issues
      .map((i) => `  ${i.path.join('.')}: ${i.message}`)
      .join('\n');
    throw new Error(`Ungültige Konfiguration:\n${details}`);
  }
  return parsed.data;
};
