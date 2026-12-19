import { expect, test } from '@playwright/test';
import { expectAccessible, stateFile } from './helpers';

const PUBLIC_PAGES = [
  ['/', 'Startseite'],
  ['/anmelden', 'Anmelden'],
  ['/registrieren', 'Registrieren'],
  ['/datenschutz', 'Datenschutz'],
  ['/barrierefreiheit', 'Barrierefreiheit'],
] as const;

test.describe('Barrierefreiheit – öffentliche Seiten', () => {
  for (const [path, name] of PUBLIC_PAGES) {
    test(name, async ({ page }) => {
      await page.goto(path);
      await expect(page.locator('h1').first()).toBeVisible();
      await expectAccessible(page);
    });
  }
});

test.describe('Barrierefreiheit – Lernbereich', () => {
  test.use({ storageState: stateFile('schueler') });

  for (const [path, name] of [
    ['/', 'Übersicht'],
    ['/ueben', 'Üben'],
    ['/fortschritt', 'Fortschritt'],
    ['/simulation', 'Simulation'],
    ['/profil', 'Profil'],
  ] as const) {
    test(name, async ({ page }) => {
      await page.goto(path);
      await expect(page.locator('h1').first()).toBeVisible();
      await page.waitForLoadState('networkidle');
      await expectAccessible(page);
    });
  }

  test('Übungsaufgabe mit Rückmeldung', async ({ page }) => {
    await page.goto('/ueben');
    await page.getByRole('button', { name: /Algebra und Geometrie/ }).click();
    await expect(page).toHaveURL(/\/ueben\/sitzung\//);
    await page.getByRole('radio').or(page.getByRole('checkbox')).first().check();
    await page.getByRole('button', { name: 'Antwort prüfen' }).first().click();
    await expect(page.getByRole('status').first()).toBeVisible();
    await expectAccessible(page);
  });
});
