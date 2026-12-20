import { fileURLToPath } from 'node:url';
import { migrate } from 'drizzle-orm/node-postgres/migrator';
import type { DatabaseHandle } from './client.js';

/** Ordner mit den von drizzle-kit erzeugten SQL-Migrationen (liegt neben dist/). */
export const MIGRATIONS_DIR = fileURLToPath(new URL('../migrations', import.meta.url));

/**
 * Spielt ausstehende Migrationen ein – für Produktion, wo drizzle-kit (devDependency) fehlt.
 * Nutzt dieselbe Protokolltabelle wie `drizzle-kit migrate`, beide Wege sind austauschbar.
 */
export const runMigrations = (handle: DatabaseHandle): Promise<void> =>
  migrate(handle.db, { migrationsFolder: MIGRATIONS_DIR });
