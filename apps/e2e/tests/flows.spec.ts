import { expect, test } from '@playwright/test';
import { stateFile } from './helpers';

test('Lernbereich ist ohne Anmeldung gesperrt', async ({ page }) => {
  await page.goto('/ueben');
  await expect(page).toHaveURL(/\/anmelden/);
});

test.describe('Schüler:in', () => {
  test.use({ storageState: stateFile('schueler') });

  test('übt eine Aufgabe nur durch Ankreuzen', async ({ page }) => {
    await page.goto('/ueben');
    await page.getByRole('button', { name: /Algebra und Geometrie/ }).click();
    await expect(page).toHaveURL(/\/ueben\/sitzung\//);
    // Kein Texteingabefeld für Ergebnisse (ADR-0019)
    await expect(page.getByRole('textbox')).toHaveCount(0);
    const options = page.getByRole('radio').or(page.getByRole('checkbox'));
    await options.first().check();
    await page.getByRole('button', { name: 'Antwort prüfen' }).first().click();
    await expect(page.getByRole('status').first()).toContainText(
      /Richtig!|Noch nicht richtig|Teilweise richtig/,
    );
  });

  test('sieht Simulationen inklusive Grundlagen-Check', async ({ page }) => {
    await page.goto('/simulation');
    await expect(page.getByText('Grundlagen-Check Unterstufe')).toBeVisible();
  });

  test('kann seine Daten herunterladen', async ({ page }) => {
    await page.goto('/profil');
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Meine Daten herunterladen' }).click();
    expect((await download).suggestedFilename()).toMatch(/^mathematurapilot-daten-.*\.json$/);
  });
});

test.describe('Lehrkraft', () => {
  test.use({ storageState: stateFile('lehrer') });

  test('legt eine Klasse an und sieht den Beitrittscode', async ({ page }) => {
    await page.goto('/klassen');
    await page.getByLabel('Name').fill(`E2E ${Date.now() % 100000}`);
    await page.getByRole('button', { name: 'Klasse anlegen' }).click();
    await expect(page.getByText(/Beitrittscode: [A-Z0-9]{6}/)).toBeVisible();
  });
});

test.describe('Redaktion', () => {
  test.use({ storageState: stateFile('redaktion') });

  test('sieht alle Aufgaben mit Status und Herkunft', async ({ page }) => {
    await page.goto('/redaktion');
    await expect(page.getByRole('table')).toBeVisible();
    expect(await page.getByRole('row').count()).toBeGreaterThan(50);
  });
});
