import { defineConfig } from 'drizzle-kit';

export default defineConfig({
  dialect: 'postgresql',
  schema: './src/schema/index.ts',
  out: './migrations',
  dbCredentials: { url: process.env['DATABASE_URL'] ?? 'postgres://mmp:mmp@localhost:5432/mmp' },
  schemaFilter: [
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
  strict: true,
  verbose: true,
});
