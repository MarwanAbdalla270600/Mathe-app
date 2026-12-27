/**
 * Umbau bestehender Aufgaben zu Zeichen- und Markieraufgaben (ADR-0024): Auswahlaufgaben, deren
 * Antwort eine Stelle, ein Punkt, ein Pfeil, eine Gerade oder ein Bereich in einer Abbildung ist,
 * werden direkt im Koordinatensystem beantwortet – ohne Tippen, mit Finger oder Maus.
 *
 * Die Dateien bekommen die Markierung `# grafik:`, damit die ursprünglichen Generatoren sie nicht
 * zurückbauen (taskgen.grafik_locked, altgen.Alt.write).
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import yaml from 'js-yaml';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const TASKS = path.resolve(HERE, '../../tasks');
const ORIG = path.join(HERE, 'orig');

const index = new Map();
const walk = (dir) => {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name.endsWith('.yaml')) index.set(e.name.slice(0, -5), p);
  }
};
walk(TASKS);

export const calc = (expr) => ({ calc: expr });

export const SCORING = {
  points:
    'Ein Punkt ist nur dann zu geben, wenn der Punkt (bzw. die Punkte) im Rahmen der Zeichengenauigkeit richtig gesetzt ist.',
  line: 'Ein Punkt ist nur dann zu geben, wenn die Gerade im Rahmen der Zeichengenauigkeit richtig eingezeichnet ist.',
  interval:
    'Ein Punkt ist nur dann zu geben, wenn der Bereich im Rahmen der Zeichengenauigkeit richtig markiert ist.',
  vector:
    'Ein Punkt ist nur dann zu geben, wenn der Pfeil vom angegebenen Punkt ausgeht und der Endpunkt im Rahmen der Zeichengenauigkeit richtig ist.',
};

/** Aufgabe laden; `edit(doc)` ändert sie, danach wird sie markiert und gespeichert. */
export const rebuild = (slug, lock, edit) => {
  const file = index.get(slug);
  if (!file) throw new Error(`Aufgabe ${slug} nicht gefunden`);
  // Ursprungsfassung sichern bzw. von dort neu aufbauen – so bleibt jeder Lauf idempotent
  const orig = path.join(ORIG, `${slug}.yaml`);
  const current = fs.readFileSync(file, 'utf8');
  if (!current.includes('# grafik:')) {
    fs.mkdirSync(ORIG, { recursive: true });
    fs.writeFileSync(orig, current);
  }
  const text = fs.readFileSync(orig, 'utf8');
  const doc = yaml.load(text);
  edit(doc);
  doc.version = (doc.version ?? 1) + 1;
  const lic = doc.license;
  if (lic?.attribution && !/Zeichenaufgabe|Abbildung/.test(lic.attribution))
    lic.attribution = lic.attribution.replace(
      /bearbeitet: [^)]*\)/,
      'bearbeitet: Zeichenaufgabe im Koordinatensystem und wechselnde Zahlen)',
    );
  const head = text.split('\n')[0].startsWith('# yaml-language-server')
    ? text.split('\n')[0]
    : null;
  const body = yaml.dump(doc, { lineWidth: -1, noRefs: true, quotingType: "'" });
  const out = [head, `# grafik: umbau/${lock}`, body].filter(Boolean).join('\n');
  fs.writeFileSync(file, out);
  return file;
};

/** Teilaufgabe zur Zeichenaufgabe machen. */
export const toConstruction = (
  s,
  {
    mode = 'points',
    target,
    tolerance = 0.35,
    snap = 0.5,
    from,
    alternatives,
    prompt,
    solution,
    hint,
  },
) => {
  s.response = {
    kind: 'construction',
    mode,
    target,
    tolerance,
    snap,
    ...(from ? { from } : {}),
    ...(alternatives ? { alternatives } : {}),
  };
  if (prompt) s.prompt = prompt;
  if (solution) s.solution = solution;
  if (hint) s.hints = [hint];
  s.scoring = SCORING[from ? 'vector' : mode];
  // Typische Fehler verweisen auf Antwortoptionen – bei Zeichenaufgaben nicht anwendbar
  delete s.typicalMistakes;
};

/** LaTeX-Beschriftung als Klartext für das Zeichenfeld (\\vec{a} → a, A_1 → A₁). */
const SUB = '₀₁₂₃₄₅₆₇₈₉';
export const plainLabel = (l) =>
  l
    ?.replace(/\\(?:vec|overrightarrow)\{([^}]*)\}/g, '$1')
    .replace(/_\{?(\d)\}?/g, (_, d) => SUB[Number(d)])
    .replace(/[$\\{}]/g, '');

/** Diagramm (Strecken/Punkte/Polygone) in ein Funktions-Koordinatensystem umwandeln – das Zeichenfeld. */
export const diagramToFunction = (fig) => {
  const segments = [];
  const points = [];
  const arrows = [];
  for (const el of fig.elements ?? []) {
    const label = plainLabel(el.label);
    if (el.type === 'segment' && el.arrow)
      arrows.push({ from: el.from, to: el.to, ...(label ? { label } : {}) });
    else if (el.type === 'segment')
      segments.push({ from: el.from, to: el.to, ...(el.dashed ? { dashed: true } : {}) });
    else if (el.type === 'polygon') {
      const pts = el.points;
      pts.forEach((p, i) => segments.push({ from: p, to: pts[(i + 1) % pts.length] }));
    } else if (el.type === 'point')
      points.push({ x: el.at[0], y: el.at[1], ...(label ? { label } : {}) });
    else throw new Error(`Diagramm-Element ${el.type} nicht umwandelbar`);
  }
  return {
    kind: 'function',
    functions: [],
    points,
    segments,
    arrows,
    xRange: fig.xRange,
    yRange: fig.yRange,
    description: fig.description,
    ...(fig.caption ? { caption: fig.caption } : {}),
  };
};
