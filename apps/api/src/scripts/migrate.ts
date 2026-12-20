import { createDatabase, runMigrations } from '@mmp/db';

/** Produktion: `node dist/scripts/migrate.js` – spielt ausstehende Datenbank-Migrationen ein. */
const url = process.env['DATABASE_URL'];
if (!url) throw new Error('DATABASE_URL fehlt');
const handle = createDatabase(url, { max: 1 });
try {
  await runMigrations(handle);
  console.warn('✓ Migrationen eingespielt');
} finally {
  await handle.close();
}
