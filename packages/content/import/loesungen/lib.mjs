/** Hilfen für das Nachrüsten von Lösungswegen und gestuften Hinweisen (Overlay unter `solutions/`). */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import yaml from 'js-yaml';

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const ROOT = path.resolve(HERE, '../..');
export const TASKS = path.join(ROOT, 'tasks');
export const SOLUTIONS = path.join(ROOT, 'solutions');

/** Reihenfolge: AHS Teil 1 → AHS Teil 2 → BHS Teil A → BHS Teil B. */
const ORDER = [
  'altmatura/ahs/teil-1/fa',
  'srdp/ahs/fa',
  'altmatura/ahs/teil-1/ag',
  'srdp/ahs/ag',
  'altmatura/ahs/teil-1/an',
  'srdp/ahs/an',
  'altmatura/ahs/teil-1/ws',
  'srdp/ahs/ws',
  'altmatura/ahs/teil-2',
  'srdp/ahs/typ2',
  'altmatura/bhs/teil-a',
  'srdp/bhs/teil-a',
  'altmatura/bhs/teil-b',
  'srdp/bhs/teil-b',
];

const walk = (dir, out = []) => {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, out);
    else if (e.name.endsWith('.yaml')) out.push(p);
  }
  return out;
};

export const allTasks = () => {
  const files = walk(TASKS).map((f) => ({
    file: f,
    rel: path.relative(TASKS, f),
    id: path.basename(f, '.yaml'),
  }));
  const rank = (r) => {
    const i = ORDER.findIndex((o) => r.startsWith(o + '/'));
    return i < 0 ? 99 : i;
  };
  return files.sort((a, b) => rank(a.rel) - rank(b.rel) || a.rel.localeCompare(b.rel));
};

export const overlayPath = (rel) => path.join(SOLUTIONS, rel);
export const hasOverlay = (rel) => fs.existsSync(overlayPath(rel));
export const loadTask = (file) => yaml.load(fs.readFileSync(file, 'utf8'));
export const findTask = (id) => allTasks().find((t) => t.id === id);
