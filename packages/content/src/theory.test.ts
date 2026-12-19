import katex from 'katex';
import { describe, expect, it } from 'vitest';
import { loadCurricula } from './load-curricula.js';
import { CURRICULUM_DIR, THEORY_DIR } from './paths.js';
import { loadTheory, type Theory } from './theory-schema.js';

/** Alle `$…$`/`$$…$$`-Formeln eines Markdown-Texts */
const formulas = (md: string): string[] =>
  [...md.matchAll(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g)].map((m) => (m[1] ?? m[2])!);

const texts = (t: Theory): string[] => [
  t.intro,
  ...t.sections.flatMap((s) => [s.body, s.keyFact ?? '']),
  ...t.examples.flatMap((e) => [e.problem, ...e.steps, e.result]),
  ...t.pitfalls,
];

describe('Lernmodule (Theorie)', async () => {
  const theory = await loadTheory(THEORY_DIR);
  const curricula = await loadCurricula(CURRICULUM_DIR);

  it('gibt es für jedes Kapitel, und jede Grundkompetenz wird erklärt', () => {
    const missing: string[] = [];
    for (const cur of curricula)
      for (const area of cur.areas)
        for (const ch of area.chapters) {
          const t = theory.find((x) => x.exam === cur.exam && x.chapter === ch.code);
          if (!t) {
            missing.push(`${cur.exam}/${ch.code} (ganzes Kapitel)`);
            continue;
          }
          const covered = new Set(t.sections.flatMap((s) => s.competences));
          for (const c of ch.competences)
            if (!covered.has(c.code)) missing.push(`${cur.exam}/${c.code}`);
        }
    expect(missing).toEqual([]);
  });

  it('verweist nur auf Kompetenzen des eigenen Kapitels', () => {
    const wrong: string[] = [];
    for (const t of theory) {
      const cur = curricula.find((c) => c.exam === t.exam)!;
      const ch = cur.areas.flatMap((a) => a.chapters).find((c) => c.code === t.chapter);
      if (!ch) {
        wrong.push(`${t.exam}/${t.chapter}: Kapitel unbekannt`);
        continue;
      }
      const codes = new Set(ch.competences.map((c) => c.code));
      for (const code of [
        ...t.sections.flatMap((s) => s.competences),
        ...t.examples.flatMap((e) => e.competences),
      ])
        if (!codes.has(code)) wrong.push(`${t.chapter}: ${code}`);
    }
    expect(wrong).toEqual([]);
  });

  it('enthält nur Formeln, die KaTeX darstellen kann', () => {
    const broken: string[] = [];
    for (const t of theory)
      for (const text of texts(t))
        for (const f of formulas(text)) {
          try {
            katex.renderToString(f, { throwOnError: true, strict: 'ignore' });
          } catch (e) {
            broken.push(`${t.chapter}: ${f} → ${(e as Error).message.slice(0, 80)}`);
          }
        }
    expect(broken).toEqual([]);
  });

  it('nennt Herkunft und Lizenz', () => {
    for (const t of theory) expect(t.license.attribution.length).toBeGreaterThan(0);
  });
});
