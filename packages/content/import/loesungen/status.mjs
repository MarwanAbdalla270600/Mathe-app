/* eslint-disable no-console */
import { allTasks, hasOverlay } from './lib.mjs';
const groups = {};
for (const t of allTasks()) {
  const g = t.rel.split('/').slice(0, -1).join('/');
  groups[g] ??= [0, 0];
  groups[g][0]++;
  if (hasOverlay(t.rel)) groups[g][1]++;
}
let a = 0,
  b = 0;
for (const [g, [n, d]] of Object.entries(groups)) {
  console.log(`${String(d).padStart(4)}/${String(n).padEnd(4)} ${g}`);
  a += n;
  b += d;
}
console.log(`${b}/${a} Aufgaben mit Lösungsweg`);
