import { defineConfig } from 'drizzle-kit';

export default defineConfig({
  dialect: 'postgresql',
  schema: './src/schema/index.ts',
  out: './migrations',
  dbCredentials: { url: process.env['DATABASE_URL'] ?? 'postgres://mmp:mmp@localhost:5432/mmp' },
  schemaFilter: [
    'platform',
    'identity',
    'curriculum',
    'content',
    'practice',
    'assessment',
    'analytics',
    'coaching',
    'engagement',
    'classroom',
  ],
  casing: 'snake_case',
  strict: true,
  verbose: true,
});
