import { latexToFunction } from '@mmp/math';
import { describe, expect, it } from 'vitest';
import { loadCurricula } from './load-curricula.js';
import { loadTasks } from './load-tasks.js';
import { CURRICULUM_DIR, TASKS_DIR } from './paths.js';
import { instantiateTask, variantFingerprint } from './template/instantiate.js';
import { PENDING_TEMPLATES } from './pending-templates.js';
import { checkInstance } from './validate-task.js';

/** Antwortformate für Lernende: nur Auswahl (Ankreuzen, Dropdown, Zuordnen). */
/** Auswahlformate (ADR-0019) und Zeichenaufgaben (ADR-0024) – kein Eintippen. */
const CHOICE_KINDS = ['multiple_choice', 'gap_fill', 'matching', 'construction'];
/** So viele Varianten werden je Aufgabe erzeugt und geprüft. */
const SEEDS = 150;
/** Mindestanzahl verschiedener Varianten je Aufgabe – keine fixen Zahlen (ADR-0020). */
const MIN_VARIANTS = 20;

/**
 * Qualitätssicherung für das gesamte Aufgaben-Repository. Geprüft werden nicht die Vorlagen,
 * sondern viele konkrete Varianten: Jede muss gültig sein, sich von den anderen unterscheiden
 * und eindeutige Antwortmöglichkeiten haben. Läuft in CI bei jeder Inhaltsänderung.
 */
describe('Aufgaben-Repository', async () => {
  const { tasks, errors } = await loadTasks(TASKS_DIR);

  it('enthält nur gültige Aufgaben', () => {
    expect(errors).toEqual([]);
    expect(tasks.length).toBeGreaterThanOrEqual(40);
  });

  it('nur Auswahlformate – niemand soll länger tippen als rechnen (ADR-0019)', () => {
    for (const t of tasks)
      for (const sub of t.subtasks)
        expect(CHOICE_KINDS, `${t.id}/${sub.id}`).toContain(sub.response.kind);
  });

  it('Übergangsliste enthält nur noch existierende, unumgestellte Aufgaben', () => {
    const ids = new Set(tasks.map((t) => t.id));
    for (const id of PENDING_TEMPLATES) expect(ids.has(id), `${id} gibt es nicht mehr`).toBe(true);
  });

  it('nur Kompetenzen aus den offiziellen Katalogen, Teil B mit Cluster-Code', async () => {
    const curricula = await loadCurricula(CURRICULUM_DIR);
    const known = new Set(
      curricula.flatMap((c) =>
        c.areas.flatMap((a) => a.chapters.flatMap((ch) => ch.competences.map((x) => x.code))),
      ),
    );
    const wrong: string[] = [];
    for (const t of tasks) {
      const codes = t.subtasks.flatMap((s) => s.competences);
      for (const c of codes) if (!known.has(c)) wrong.push(`${t.id}: ${c} unbekannt`);
      const teilB = codes.some((c) => c.startsWith('B-'));
      if (t.format === 'BHS_TEIL_B' && !teilB) wrong.push(`${t.id}: Teil B ohne Cluster-Code`);
      if (t.format !== 'BHS_TEIL_B' && teilB)
        wrong.push(`${t.id}: Cluster-Code außerhalb von Teil B`);
    }
    expect(wrong).toEqual([]);
  });

  it('jede Aufgabe hat Herkunft, Lizenz und Namensnennung', () => {
    for (const t of tasks) {
      expect(t.license.license, t.id).toBeTruthy();
      expect(t.license.attribution, t.id).toBeTruthy();
    }
  });

  it('SRDP-Aufgaben: CC BY 4.0 mit Pflicht-Namensnennung, Quelle und Aufgabennummer', () => {
    const seen = new Map<string, string>();
    for (const t of tasks.filter((x) => x.license.source === 'srdp')) {
      // Nutzungsregelung des BMB (aufgabenpool.at, Abschnitt 9): CC BY 4.0, Namensnennung
      // „Datenquelle: Bundesministerium für Bildung“; Bearbeitungen werden kenntlich gemacht.
      expect(t.license.license, t.id).toBe('CC-BY-4.0');
      expect(t.license.attribution, t.id).toMatch(/^Datenquelle: Bundesministerium für Bildung \(/);
      expect(t.license.attribution, t.id).toMatch(/bearbeitet/);
      expect(t.license.url, t.id).toMatch(/^https:\/\/aufgabenpool\.at\//);
      const tag = t.tags.find((x) => /^srdp-\w+_[\w-]+$/.test(x));
      expect(tag, `${t.id}: Tag srdp-<Nummer> fehlt`).toBeDefined();
      expect(t.license.attribution, t.id).toContain(tag!.slice(5));
      expect(seen.get(tag!), `${tag} doppelt übernommen`).toBeUndefined();
      seen.set(tag!, t.id);
    }
  });

  for (const template of tasks) {
    it(`${template.id}: ${SEEDS} gültige, abwechslungsreiche Varianten`, () => {
      const fingerprints = new Set<string>();
      for (let seed = 1; seed <= SEEDS; seed++) {
        const task = instantiateTask(template, seed * 7919);
        const where = `${template.id} (Seed ${seed * 7919})`;
        expect(checkInstance(task), where).toEqual([]);
        fingerprints.add(variantFingerprint(task));

        for (const sub of task.subtasks) {
          const r = sub.response;
          if (r.kind === 'multiple_choice') {
            const ids = r.options.map((o) => o.id);
            expect(new Set(ids).size, where).toBe(ids.length);
            expect(r.correct.length, where).toBe(r.select);
            expect(r.options.length, where).toBeGreaterThanOrEqual(r.select === 1 ? 3 : 4);
            for (const c of r.correct) expect(ids, where).toContain(c);
            const texts = r.options.map((o) => o.text);
            expect(new Set(texts).size, `${where}: gleiche Antworttexte`).toBe(texts.length);
            for (const m of sub.typicalMistakes.filter((x) => x.match))
              expect(r.correct, `${where}: Fehler verweist auf richtige Option`).not.toContain(
                m.match,
              );
          }
          if (r.kind === 'gap_fill')
            for (const g of r.gaps) {
              const texts = g.options.map((o) => o.text);
              expect(new Set(texts).size, `${where}: gleiche Satzteile in Lücke ${g.id}`).toBe(
                texts.length,
              );
            }
          for (const f of [...sub.figures, ...task.contextFigures]) {
            if (f.kind !== 'function') continue;
            for (const fn of f.functions) {
              const mid = (f.xRange[0] + f.xRange[1]) / 2 + 0.123;
              expect(Number.isFinite(latexToFunction(fn.expr, 'x')(mid)), fn.expr).toBe(true);
            }
          }
        }
      }
      if (PENDING_TEMPLATES.has(template.id)) {
        // Noch feste Zahlen: Sobald die Vorlage umgestellt ist, aus der Liste entfernen
        expect(
          fingerprints.size,
          `${template.id} ist umgestellt – aus PENDING_TEMPLATES streichen`,
        ).toBeLessThan(MIN_VARIANTS);
        return;
      }
      expect(
        fingerprints.size,
        `${template.id}: nur ${fingerprints.size} verschiedene Varianten`,
      ).toBeGreaterThanOrEqual(MIN_VARIANTS);
    });
  }
});
