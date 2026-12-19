import AxeBuilder from '@axe-core/playwright';
import { expect, type Page } from '@playwright/test';
import { fileURLToPath } from 'node:url';

export const DEMO_PASSWORD = process.env['E2E_PASSWORD'] ?? 'Matura-Demo-2026';
export const USERS = {
  schueler: 'schueler@demo.mathematurapilot.at',
  htl: 'htl@demo.mathematurapilot.at',
  redaktion: 'redaktion@demo.mathematurapilot.at',
} as const;

export const stateFile = (role: keyof typeof USERS) =>
  fileURLToPath(new URL(`../.auth/${role}.json`, import.meta.url));

/** WCAG 2.2 AA (axe-core); jede Verletzung lässt den Test scheitern. */
export const expectAccessible = async (page: Page) => {
  // Einblend-Animationen abwarten, sonst misst axe den Kontrast bei halber Deckkraft
  await page.evaluate(() =>
    Promise.all(document.getAnimations().map((a) => a.finished.catch(() => undefined))),
  );
  const { violations } = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  const summary = violations.map(
    (v) =>
      `${v.id} (${v.impact}): ${v.help} – ${v.nodes.map((n) => n.target.join(' ')).join(', ')}`,
  );
  expect(summary, 'Barrierefreiheits-Verletzungen').toEqual([]);
};
