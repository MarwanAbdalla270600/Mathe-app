#!/usr/bin/env node
// Einmaliges lokales Setup: `pnpm run setup` – danach `pnpm dev`.
import { execSync } from 'node:child_process';
import { copyFileSync, existsSync } from 'node:fs';

const run = (cmd) => {
  console.warn(`\n› ${cmd}`);
  execSync(cmd, { stdio: 'inherit' });
};

if (!existsSync('.env')) {
  copyFileSync('.env.example', '.env');
  console.warn('✓ .env aus .env.example angelegt');
}
run('pnpm install');
try {
  run('pnpm db:up');
} catch {
  console.error('⚠ Docker nicht erreichbar – Postgres und Mailpit bitte manuell starten.');
}
run('pnpm build');
try {
  run('pnpm db:setup');
} catch {
  console.error('⚠ Migration/Seed fehlgeschlagen – läuft Postgres? Danach: pnpm db:setup');
}
console.warn('\n✓ Fertig. Starte alles mit:  pnpm dev');
console.warn('  Web:     http://localhost:4200');
console.warn('  API:     http://localhost:3000/docs');
console.warn('  Mailpit: http://localhost:8025');
console.warn('  Demo-Login: schueler@demo.mathematurapilot.at / Matura-Demo-2026');
