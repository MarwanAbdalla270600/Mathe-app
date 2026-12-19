import { expect, test } from '@playwright/test';
import { expectAccessible, stateFile } from './helpers';

test('Lernbereich ist ohne Anmeldung gesperrt', async ({ page }) => {
  await page.goto('/ueben');
  await expect(page).toHaveURL(/\/anmelden/);
});

test('Sprachumschalter wechselt auf Englisch und merkt sich die Wahl', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByRole('heading', { level: 1 })).toContainText('Mathe-Matura');
  await page.getByLabel('Sprache').selectOption('en');
  await expect(page.getByRole('heading', { level: 1 })).toContainText('maths Matura');
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  await page.reload();
  await expect(page.getByLabel('Language')).toHaveValue('en');
  await expect(page).toHaveTitle(/MatheMaturaPilot/);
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

  test('sieht nur die Simulationen seines Schultyps', async ({ page }) => {
    await page.goto('/simulation');
    await expect(page.getByRole('heading', { name: 'Mini-Klausur (45 Minuten)' })).toBeVisible();
    await expect(page.getByRole('heading', { name: 'Mini-Klausur BHS (50 Minuten)' })).toHaveCount(
      0,
    );
  });

  test('stellt eine eigene Klausur aus angekreuzten Themen zusammen', async ({ page }) => {
    await page.goto('/simulation');
    await expect(page.getByRole('heading', { name: 'Eigene Klausur' })).toBeVisible();
    await expectAccessible(page);
    await page.getByRole('checkbox', { name: /^FA – / }).check();
    await page.getByRole('spinbutton', { name: /Teil 1/ }).fill('4');
    await expect(page.getByText(/4 Aufgaben · etwa 20 Minuten/)).toBeVisible();
    await page.getByRole('button', { name: 'Eigene Klausur starten' }).click();
    await page.getByRole('button', { name: 'Jetzt starten' }).click();
    await expect(page).toHaveURL(/\/simulation\/[0-9a-f-]{36}/);
    await expect(page.getByText(/Eigene Klausur: FA/).first()).toBeVisible();
  });

  test('kann seine Daten herunterladen', async ({ page }) => {
    await page.goto('/profil');
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Meine Daten herunterladen' }).click();
    expect((await download).suggestedFilename()).toMatch(/^mathematurapilot-daten-.*\.json$/);
  });
});

test.describe('HTL-Schüler:in', () => {
  test.use({ storageState: stateFile('htl') });

  test('bekommt die BHS-Simulationen und keinen Klassenbereich', async ({ page }) => {
    await page.goto('/simulation');
    await expect(
      page.getByRole('heading', { name: 'Mini-Klausur BHS (50 Minuten)' }),
    ).toBeVisible();
    await expect(page.getByRole('link', { name: 'Klassen' })).toHaveCount(0);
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
