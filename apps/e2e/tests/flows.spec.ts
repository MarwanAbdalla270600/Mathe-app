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
  // Kopfzeile darf auf dem Handy nicht überstehen (sonst zoomt der Browser heraus)
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(
    true,
  );
  await page.reload();
  await expect(page.getByLabel('Language')).toHaveValue('en');
  await expect(page).toHaveTitle(/MatheMaturaPilot/);
});

test.describe('Schüler:in', () => {
  test.use({ storageState: stateFile('schueler') });

  test('übt eine Aufgabe nur durch Ankreuzen', async ({ page }) => {
    await page.goto('/ueben');
    await page.getByRole('button', { name: 'Zufällige Aufgaben' }).click();
    await expect(page).toHaveURL(/\/ueben\/sitzung\//);
    // Kein Texteingabefeld für Ergebnisse (ADR-0019)
    await expect(page.getByRole('textbox')).toHaveCount(0);
    // Je nach Format alles ankreuzen, was eine vollständige Antwort braucht
    const st = page.locator('mmp-practice-subtask').first();
    await st.locator('input, select').first().waitFor();
    const groups = await st.locator('fieldset:has(input[type=radio])').all();
    for (const g of groups) await g.getByRole('radio').first().check();
    if (!groups.length && (await st.getByRole('radio').count()))
      await st.getByRole('radio').first().check();
    const boxes = await st.getByRole('checkbox').all();
    for (const b of boxes.slice(0, 2)) await b.check();
    const selects = await st.getByRole('combobox').all();
    for (const [i, sel] of selects.entries()) await sel.selectOption({ index: i + 1 });
    await page.getByRole('button', { name: 'Antwort prüfen' }).first().click();
    await expect(page.getByRole('status').first()).toContainText(
      /Richtig!|Noch nicht richtig|Teilweise richtig/,
    );
  });

  test('nimmt Rückmeldungen nicht in die nächste Aufgabe mit', async ({ page }) => {
    await page.goto('/ueben');
    await page.getByRole('button', { name: 'Zufällige Aufgaben' }).click();
    await expect(page).toHaveURL(/\/ueben\/sitzung\//);
    const solve = page.getByRole('button', { name: 'Lösung anzeigen' });
    await solve.first().waitFor();
    // Alle Teilaufgaben der ersten Aufgabe auflösen (je ein Klick, dann verschwindet der Knopf)
    const total = await solve.count();
    for (let i = total; i > 0; i--) {
      await solve.first().click();
      await expect(solve).toHaveCount(i - 1);
    }
    await expect(
      page.getByText('Kein Problem – sieh dir den Lösungsweg an.').first(),
    ).toBeVisible();
    await page.getByRole('button', { name: 'Nächste Aufgabe' }).click();
    // Neue Aufgabe: keine alte Rückmeldung, wieder beantwortbar
    await expect(page.getByText('Kein Problem – sieh dir den Lösungsweg an.')).toHaveCount(0);
    await expect(solve.first()).toBeEnabled();
  });

  test('übt mehrere gewählte Themen', async ({ page }) => {
    await page.goto('/ueben');
    await page.getByRole('button', { name: /^Kurvendiskussion/ }).click();
    await page.getByRole('button', { name: /^Integralrechnung/ }).click();
    await page.getByRole('button', { name: /Mit 2 Thema\/Themen starten/ }).click();
    await expect(page).toHaveURL(/\/ueben\/sitzung\//);
  });

  test('startet aus dem Fortschritt direkt eine Übung zu einem Thema', async ({ page }) => {
    await page.goto('/');
    await expect(page.getByRole('heading', { name: 'Dein nächstes Thema' })).toBeVisible();
    await page.goto('/fortschritt');
    await expect(page.getByRole('heading', { name: 'Deine Themen' })).toBeVisible();
    await page.getByRole('button', { name: 'Üben', exact: true }).first().click();
    await expect(page).toHaveURL(/\/ueben\/sitzung\//);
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
