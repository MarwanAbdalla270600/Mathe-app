/* eslint-disable no-console */
/** Lösungswege prüfen: alle Overlays der genannten Aufgaben mit vielen Seeds rendern, eine Variante zeigen. */
import { instantiateTask, loadTasks, TASKS_DIR } from '../../dist/index.js';

const ids = process.argv.slice(2).filter((a) => !a.startsWith('-'));
const quiet = process.argv.includes('-q');
const { tasks, errors } = await loadTasks(TASKS_DIR);
for (const e of errors) console.log('FEHLER', e.file, JSON.stringify(e.issues));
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
  if (warn.size)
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
