import { resolve } from 'node:path';
import { loadTasks } from '../load-tasks.js';

const root = resolve(process.argv[2] ?? 'tasks');
const { tasks, errors } = await loadTasks(root);

for (const { file, issues } of errors) {
  console.error(`✗ ${file}`);
  for (const issue of issues) console.error(`    ${issue.path}: ${issue.message}`);
}
console.warn(`${tasks.length} gültige Aufgabe(n), ${errors.length} fehlerhafte Datei(en).`);
process.exitCode = errors.length > 0 ? 1 : 0;
