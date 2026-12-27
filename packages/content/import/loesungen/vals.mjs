/* eslint-disable no-console */
/** Alle verschiedenen Werte von Variantenfeldern: `node vals.mjs <id> [feldpräfix …]` (ohne Präfix: alle Felder mit Anzahl). */
import { findTask, loadTask } from './lib.mjs';
const [id, ...pre] = process.argv.slice(2);
const d = loadTask(findTask(id).file);
const pick = d.parameters?.o?.pick ?? [];
const out = {};
for (const v of pick)
  for (const [k, x] of Object.entries(v))
    if (!pre.length || pre.some((p) => k.startsWith(p)))
      (out[k] ??= new Set()).add(typeof x === 'string' ? x : JSON.stringify(x));
if (pre.length) {
  const all = new Set();
  for (const s of Object.values(out)) for (const x of s) all.add(x);
  for (const x of all) console.log('· ' + x);
} else
  for (const [k, s] of Object.entries(out))
    console.log(k, s.size, [...s].slice(0, 6).join(' | ').slice(0, 300));
