import { loadEnv } from '../config/env.js';
import { createContainer } from '../container.js';
import { createLogger } from '../shared/logging/logger.js';
import { createMemoryMailer } from '../shared/mail/mailer.js';
import { seedCurriculum } from './seed/curriculum.js';
import { seedExams } from './seed/exams.js';
import { seedTasks } from './seed/tasks.js';
import { seedTheory } from './seed/theory.js';
import { DEMO_ACCOUNTS, DEMO_PASSWORD, seedDemoAccounts } from './seed/demo-accounts.js';

/**
 * Idempotentes Seeding: Kompetenzkataloge, Lernmodule, Aufgaben, Simulationen und – außer in
 * Produktion – Demo-Konten. Entwicklung: `pnpm db:seed`; Produktion: `node dist/scripts/seed.js`
 * (mit SEED_DEMO_ACCOUNTS=true auch dort Demo-Konten, etwa für eine Testinstanz).
 */
const env = loadEnv();
const logger = createLogger({ ...env, LOG_LEVEL: 'warn' });
const container = createContainer(env, logger, { mailer: createMemoryMailer() });

try {
  const competenceCount = await seedCurriculum(container.db);
  console.warn(`✓ ${competenceCount} Kompetenzen eingespielt`);
  console.warn(`✓ ${await seedTheory(container.db)} Lernmodule eingespielt`);
  const t = await seedTasks(container.db);
  console.warn(
    `✓ Aufgaben: ${t.imported} neu/geändert, ${t.skipped} Entwürfe übersprungen, ${t.errors} fehlerhaft`,
  );
  const ex = await seedExams(container.db);
  console.warn(`✓ ${ex.blueprints} Simulations-Baupläne, ${ex.schemes} Notenschlüssel`);
  const demo = process.env['SEED_DEMO_ACCOUNTS'];
  if (env.NODE_ENV !== 'production' || demo === 'true' || demo === 'students') {
    // „students“: nur Schüler-Konten (öffentlicher Testserver – kein Redaktions-/Admin-Zugang)
    const created = await seedDemoAccounts(container.db, container.auth, demo === 'students');
    console.warn(
      `✓ Demo-Konten bereit (${created.length} neu). Passwort für alle: ${DEMO_PASSWORD}`,
    );
    for (const a of DEMO_ACCOUNTS.filter((d) => demo !== 'students' || d.role === 'student'))
      console.warn(`   ${a.role.padEnd(8)} ${a.email}`);
  } else {
    console.warn('✓ Produktion: keine Demo-Konten angelegt');
  }
} finally {
  await container.database.close();
}
