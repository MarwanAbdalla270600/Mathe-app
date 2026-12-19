// Prüft die Übersetzungsdateien: gleiche Schlüssel in de und en, und jeder im Code
// verwendete Schlüssel (String-Literal mit bekanntem Namensraum) existiert.
// Dynamische Schlüssel (`'grade.' + n`, `area.${code}`) werden über ihr Präfix geprüft.
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const web = join(here, '..');
const sources = [join(web, 'src/app'), join(web, '../../packages/ui/src/lib')];
const PLURAL = new Set(['zero', 'one', 'other']);

const flatten = (node, prefix = '', out = new Map()) => {
  for (const [k, v] of Object.entries(node)) {
    const key = prefix ? `${prefix}.${k}` : k;
    const isPlural = typeof v === 'object' && Object.keys(v).every((p) => PLURAL.has(p));
    if (typeof v === 'string' || isPlural) out.set(key, v);
    else flatten(v, key, out);
  }
  return out;
};

const load = (lang) =>
  flatten(JSON.parse(readFileSync(join(web, `src/i18n/${lang}.json`), 'utf8')));
const de = load('de');
const en = load('en');
const errors = [];

for (const k of de.keys()) if (!en.has(k)) errors.push(`en.json: fehlt ${k}`);
for (const k of en.keys()) if (!de.has(k)) errors.push(`de.json: fehlt ${k}`);
for (const [k, v] of en) if (v === '') errors.push(`en.json: leer ${k}`);

const namespaces = new Set([...de.keys()].map((k) => k.split('.')[0]));
const prefixes = new Set(
  [...de.keys()].flatMap((k) => {
    const parts = k.split('.');
    return parts.slice(1).map((_, i) => parts.slice(0, i + 1).join('.') + '.');
  }),
);

const files = (dir) =>
  readdirSync(dir).flatMap((f) => {
    const p = join(dir, f);
    if (statSync(p).isDirectory()) return files(p);
    return p.endsWith('.ts') && !p.endsWith('.spec.ts') && !p.endsWith('.stories.ts') ? [p] : [];
  });

const KEY = /['`]([a-z][A-Za-z0-9]*(?:\.[A-Za-z0-9]+)+)['`]/g;
const PREFIX = /['`]([a-z][A-Za-z0-9]*(?:\.[A-Za-z0-9]+)*\.)(?:'\s*\+|\$\{)/g;
let used = 0;
for (const file of sources.flatMap(files)) {
  const text = readFileSync(file, 'utf8');
  const rel = file.slice(join(web, '../..').length + 1);
  for (const [, key] of text.matchAll(KEY)) {
    if (!namespaces.has(key.split('.')[0]) || /\.(ts|js|json|html|css)$/.test(key)) continue;
    used++;
    if (!de.has(key)) errors.push(`${rel}: unbekannter Schlüssel ${key}`);
  }
  for (const [, prefix] of text.matchAll(PREFIX)) {
    if (namespaces.has(prefix.split('.')[0]) && !prefixes.has(prefix))
      errors.push(`${rel}: unbekanntes Schlüssel-Präfix ${prefix}`);
  }
}

if (errors.length) {
  console.error(errors.join('\n'));
  process.exit(1);
}
console.log(`i18n ok: ${de.size} Schlüssel je Sprache, ${used} Verwendungen geprüft`);
