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
  for (let seed = 1; seed <= 60; seed++) {
    try {
      instantiateTask(t, seed);
    } catch (e) {
      bad++;
      if (bad === 1) console.log(id, 'seed', seed, e.message);
    }
  }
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
