import { defineConfig, devices } from '@playwright/test';

/**
 * Läuft gegen eine laufende App (Standard: Dev-Server auf :4200 mit Proxy zur API).
 * Voraussetzung: Datenbank migriert und geseedet (Demo-Konten), siehe README.
 */
export default defineConfig({
  testDir: './tests',
  fullyParallel: false,
  forbidOnly: !!process.env['CI'],
  retries: process.env['CI'] ? 1 : 0,
  reporter: process.env['CI'] ? [['github'], ['html', { open: 'never' }]] : 'list',
  use: {
    baseURL: process.env['E2E_BASE_URL'] ?? 'http://localhost:4200',
    locale: 'de-AT',
    timezoneId: 'Europe/Vienna',
    trace: 'retain-on-failure',
  },
  projects: [
    { name: 'setup', testMatch: /auth\.setup\.ts/ },
    {
      name: 'desktop',
      use: { ...devices['Desktop Chrome'] },
      dependencies: ['setup'],
    },
    {
      name: 'mobil',
      use: { ...devices['Pixel 7'] },
      dependencies: ['setup'],
      testMatch: /flows\.spec\.ts/,
    },
  ],
});
