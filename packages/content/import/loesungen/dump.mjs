/* eslint-disable no-console */
/** Aufgaben kompakt ausgeben, um Lösungswege zu schreiben: `node dump.mjs --next 8` oder `node dump.mjs <id> …`. */
import { instantiateTask } from '../../dist/index.js';
import { allTasks, hasOverlay, loadTask } from './lib.mjs';

const args = process.argv.slice(2);
let list;
if (args[0] === '--next')
  list = allTasks()
    .filter((t) => !hasOverlay(t.rel))
    .slice(0, Number(args[1] ?? 8));
else list = allTasks().filter((t) => args.includes(t.id));
const short = (o) => JSON.stringify(o).replace(/"(\w+)":/g, '$1:');
for (const t of list) {
  const d = loadTask(t.file);
  console.log(`\n######## ${t.rel}  [${d.format}, tech: ${d.technology}, ${d.title}]`);
  const p = d.parameters ?? {};
  if (p.o?.pick) {
    console.log(`PARAMS o.pick (${p.o.pick.length}), z. B.:`);
    for (const v of p.o.pick.slice(0, 2)) console.log('  ' + short(v).slice(0, 900));
    const rest = Object.fromEntries(Object.entries(p).filter(([k]) => k !== 'o'));
    if (Object.keys(rest).length) console.log('  weitere: ' + short(rest).slice(0, 600));
  } else console.log('PARAMS ' + short(p).slice(0, 1500));
  if (d.constraints?.length) console.log('CONSTRAINTS ' + d.constraints.join(' ; '));
  if (d.context) console.log('CONTEXT ' + d.context.slice(0, 1500));
  for (const s of d.subtasks) {
    console.log(`--- ${s.id} (${s.response.kind}) ${s.competences.join(',')}`);
    console.log(s.prompt.slice(0, 1500));
    const r = { ...s.response };
    console.log('RESP ' + short(r).slice(0, 900));
    console.log('HINTS ' + short(s.hints ?? []));
    console.log('SOL ' + s.solution.slice(0, 900));
    if (s.figures?.length)
      console.log(
        'FIG ' +
          s.figures.map((f) => f.kind + ':' + (f.description ?? '').slice(0, 120)).join(' | '),
      );
  }
  try {
    const inst = instantiateTask(d, 7);
    const s0 = inst.subtasks[0];
    console.log(
      'BEISPIEL seed 7: ' +
        s0.prompt.slice(0, 500).replace(/\n+/g, ' ⏎ ') +
        ' || SOL: ' +
        s0.solution.slice(0, 300),
    );
  } catch (e) {
    console.log('instantiate: ' + e.message);
  }
}
