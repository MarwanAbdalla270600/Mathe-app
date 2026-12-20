/* eslint-disable no-console -- CLI-Ausgabe */
import { resolve } from 'node:path';
import { loadTasks } from '../load-tasks.js';
import { instantiateTask } from '../template/instantiate.js';

/**
 * Zeigt Varianten einer Aufgabe im Terminal: Angabe, Optionen (* = richtig) und Lösungsanfang.
 * Aufruf: pnpm --filter @mmp/content preview <aufgaben-id> [seeds, z. B. 1,2,3]
 */
const [id, seedArg = '1,2'] = process.argv.slice(2);
if (!id) {
  console.error('Aufruf: preview <aufgaben-id> [seeds]');
  process.exit(1);
}
const { tasks, errors } = await loadTasks(resolve('tasks'));
for (const e of errors) console.error(`✗ ${e.file}: ${e.issues.map((i) => i.message).join('; ')}`);
const template = tasks.find((t) => t.id === id);
if (!template) {
  console.error(`Aufgabe „${id}“ nicht gefunden.`);
  process.exit(1);
}
for (const seed of seedArg.split(',').map(Number)) {
  const task = instantiateTask(template, seed);
  if (task.context) console.log(`=== Seed ${seed}\n${task.context}`);
  for (const sub of task.subtasks) {
    console.log(`--- Seed ${seed}, ${sub.label}\n${sub.prompt}`);
    const r = sub.response;
    if (r.kind === 'multiple_choice')
      for (const o of r.options)
        console.log(`${r.correct.includes(o.id) ? '*' : ' '} ${o.id}: ${o.text}`);
    else console.log(JSON.stringify(r));
    console.log(`Lösung: ${sub.solution.slice(0, 500)}`);
  }
}
