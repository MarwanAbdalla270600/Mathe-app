import { expect, test as setup } from '@playwright/test';
import { DEMO_PASSWORD, stateFile, USERS } from './helpers';

// Einmal pro Rolle anmelden (Better Auth begrenzt Anmeldungen pro Minute) und Sitzung speichern
for (const role of Object.keys(USERS) as (keyof typeof USERS)[]) {
  const email = USERS[role];
  setup(`Anmeldung ${role}`, async ({ page }) => {
    await page.goto('/anmelden');
    await page.getByLabel('E-Mail-Adresse').fill(email);
    await page.getByLabel('Passwort', { exact: true }).fill(DEMO_PASSWORD);
    await page.getByRole('button', { name: 'Anmelden', exact: true }).click();
    await expect(page.getByRole('heading', { level: 1, name: /Servus/ })).toBeVisible();
    await page.context().storageState({ path: stateFile(role) });
  });
}
