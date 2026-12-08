import { checkEquivalence, latexToFunction } from '@mmp/math';
import { describe, expect, it } from 'vitest';
import { loadTasks } from './load-tasks.js';
import { TASKS_DIR } from './paths.js';

/**
 * Qualitätssicherung für das gesamte Aufgaben-Repository: Musterlösungen müssen von der
 * Gleichwertigkeitsprüfung akzeptiert, typische Fehler als falsch erkannt und Funktionsgraphen
 * auswertbar sein. Läuft in CI bei jeder Inhaltsänderung.
 */
describe('Aufgaben-Repository', async () => {
  const { tasks, errors } = await loadTasks(TASKS_DIR);

  it('enthält nur gültige Aufgaben', () => {
    expect(errors).toEqual([]);
    expect(tasks.length).toBeGreaterThanOrEqual(40);
  });

  it('jede Aufgabe hat Herkunft, Lizenz und Namensnennung', () => {
    for (const t of tasks) {
      expect(t.license.license, t.id).toBeTruthy();
      expect(t.license.attribution, t.id).toBeTruthy();
    }
  });

  for (const task of tasks) {
    for (const sub of task.subtasks) {
      const r = sub.response;
      const figures = [...sub.figures, ...task.contextFigures];
      if (r.kind !== 'math_input' && figures.length === 0) continue;
      it(`${task.id}/${sub.id}`, () => {
        if (r.kind === 'math_input') {
          const opts = { tolerance: r.tolerance, unit: r.unit };
          for (const accepted of [r.answer, ...r.alsoAccepted])
            expect(checkEquivalence(r.answer, accepted, opts).status, accepted).toBe('equivalent');
          for (const m of sub.typicalMistakes.filter((x) => x.match))
            expect(checkEquivalence(r.answer, m.match!, opts).status, m.match).toBe(
              'not_equivalent',
            );
        }
        for (const f of figures) {
          if (f.kind !== 'function') continue;
          for (const fn of f.functions) {
            const mid = (f.xRange[0] + f.xRange[1]) / 2 + 0.123;
            expect(Number.isFinite(latexToFunction(fn.expr, 'x')(mid)), fn.expr).toBe(true);
          }
        }
      });
    }
  }
});
