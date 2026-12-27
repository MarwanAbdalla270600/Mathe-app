/* eslint-disable no-console */
/** Lösungswege prüfen: alle Overlays der genannten Aufgaben mit vielen Seeds rendern, eine Variante zeigen. */
import { checkInstance, instantiateTask, loadTasks, TASKS_DIR } from '../../dist/index.js';

const all = process.argv.includes('--all');
const argIds = process.argv.slice(2).filter((a) => !a.startsWith('-'));
const quiet = process.argv.includes('-q');
const { tasks, errors } = await loadTasks(TASKS_DIR);
for (const e of errors) console.log('FEHLER', e.file, JSON.stringify(e.issues));
// --all: jede Aufgabe mit Overlay (Lösungsweg in subtasks) prüfen
const ids = all
  ? tasks.filter((t) => t.subtasks.some((s) => s.solution && s.hints.length > 1)).map((t) => t.id)
  : argIds;
// Seeds wie im Qualitätstest (tasks-quality.test.ts: seed * 7919, 150 Stück)
const QSEEDS = Array.from({ length: 150 }, (_, i) => (i + 1) * 7919);
for (const id of ids) {
  const t = tasks.find((x) => x.id === id);
  if (!t) {
    console.log('fehlt:', id);
    continue;
  }
  let bad = 0;
  const warn = new Set();
  for (let seed = 1; seed <= 60; seed++) {
    try {
      const inst = instantiateTask(t, seed);
      for (const s of inst.subtasks)
        for (const text of [...s.hints, s.solution]) {
          // Dezimalkomma ohne {,} wird im Mathe-Modus falsch gesetzt
          for (const m of text.match(/\$\$[^$]+\$\$|\$[^$]+\$/g) ?? [])
            if (/\d,\d/.test(m.replace(/\{,\}/g, '')))
              warn.add(`Komma in Mathe: ${m.slice(0, 70)}`);
          if ((text.match(/\*\*/g) ?? []).length % 2) warn.add('unpaariges **');
        }
    } catch (e) {
      bad++;
      if (bad === 1) console.log(id, 'seed', seed, e.message);
    }
  }
  for (const seed of QSEEDS) {
    let issues;
    try {
      issues = checkInstance(instantiateTask(t, seed));
    } catch (e) {
      issues = [{ message: e.message }];
    }
    if (issues.length) {
      console.log(
        `!! ${id} (Seed ${seed}): ${issues[0].message.replace(/\n/g, ' ').slice(0, 160)}`,
      );
      break;
    }
  }
  if (warn.size && !all)
    console.log(
      `?? ${id}: ${[...warn].slice(0, 2).join(' | ')}${warn.size > 2 ? ` (+${warn.size - 2})` : ''}`,
    );
  if (bad) console.log(`!! ${id}: ${bad}/60 Varianten fehlerhaft`);
  if (quiet) continue;
  const inst = instantiateTask(t, 3);
  console.log(`\n==== ${id}`);
  for (const s of inst.subtasks) {
    console.log(`-- ${s.id}: ${s.prompt.replace(/\n+/g, ' ⏎ ').slice(0, 400)}`);
    s.hints.forEach((h, i) => console.log(`  H${i + 1}: ${h}`));
    console.log(
      '  LÖSUNG:\n' +
        s.solution
          .split('\n')
          .map((l) => '    ' + l)
          .join('\n'),
    );
  }
}
