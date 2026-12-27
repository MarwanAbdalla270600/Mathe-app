/** Umbau 1: Punkt, Pfeil, Stellen, Bereich und Gerade direkt im Koordinatensystem markieren. */
import { calc, diagramToFunction, rebuild, toConstruction } from './lib.mjs';

const LOCK = 'u01.mjs';
const num = (s) => Number(String(s).replace('{,}', '.'));

// ---------------------------------------------------------------- Dreieck verschieben: C₁ setzen
rebuild('srdp-ag-dreieck-verschieben-bildpunkt', LOCK, (d) => {
  d.tags.push('zeichnen', 'grafik');
  const s = d.subtasks[0];
  s.figures = [diagramToFunction(s.figures[0])];
  toConstruction(s, {
    target: [{ x: calc('o.Cx + o.Ex - o.Ax'), y: calc('o.Cy + o.Ey - o.Ay') }],
    snap: 1,
    prompt: s.prompt.replace(
      'Kreuzen Sie die zutreffenden Koordinaten des Punktes $C_1$ an.',
      'Markieren Sie den Punkt $C_1$ im Koordinatensystem.',
    ),
  });
});

// ---------------------------------------------------------------- Vektordifferenz: Pfeil von P einzeichnen
rebuild('srdp-ag-vektor-differenz-pfeil-endpunkt', LOCK, (d) => {
  d.tags.push('zeichnen', 'grafik');
  const s = d.subtasks[0];
  s.figures = [diagramToFunction(s.figures[0])];
  toConstruction(s, {
    target: [{ x: calc('o.qx'), y: calc('o.qy') }],
    from: { x: calc('o.Px'), y: calc('o.Py') },
    snap: 1,
    prompt: s.prompt.replace(
      'Kreuzen Sie den Endpunkt $Q$ dieses Pfeils an.',
      'Zeichnen Sie diesen Pfeil ein. Setzen Sie dazu seinen Endpunkt $Q$.',
    ),
  });
});

// ---------------------------------------------------------------- Extremstellen aus dem Graphen von f′
rebuild('am-ahs1-extremstellen-aus-graph-der-ableitung', LOCK, (d) => {
  d.tags.push('zeichnen', 'grafik');
  const s = d.subtasks[0];
  toConstruction(s, {
    target: [
      { x: calc('o.r1'), y: 0 },
      { x: calc('o.r3'), y: 0 },
    ],
    tolerance: 0.3,
    snap: 0.5,
    prompt: s.prompt.replace(
      'An welchen Stellen hat $f$ im Intervall $(-5; 5)$ jedenfalls lokale Extrema? Kreuzen Sie die zutreffende Antwort an.',
      'Markieren Sie auf der $x$-Achse alle Stellen, an denen $f$ im Intervall $(-5; 5)$ jedenfalls eine lokale Extremstelle hat.',
    ),
    solution: s.solution.replace(
      'Daher: [[o.a1A]].',
      'Die lokalen Extremstellen von $f$ liegen daher bei [[o.sol]].',
    ),
  });
});

// ---------------------------------------------------------------- f′(x) < 0: Bereich auf der x-Achse markieren
rebuild('srdp-an-negative-erste-ableitung-intervall-parabel', LOCK, (d) => {
  d.tags.push('zeichnen', 'grafik', 'intervall');
  const s = d.subtasks[0];
  // Ränder des Intervalls sollen innerhalb der Zeichenfläche liegen
  const fig = s.figures[0];
  fig.xRange = [calc('o.xa - 1'), calc('o.xb + 1')];
  fig.functions[0].domain = [calc('o.xa'), calc('o.xb')];
  for (const v of d.parameters.o.pick) v.yb = Math.max(num(v.yb), 1); // x-Achse sichtbar
  toConstruction(s, {
    mode: 'interval',
    target: [
      { x: calc('o.xa'), y: 0 },
      { x: calc('o.xs'), y: 0 },
    ],
    tolerance: 0.3,
    snap: 0.5,
    prompt: s.prompt.replace(
      "Kreuzen Sie das Intervall $I$ aller Stellen $x \\in \\lbrack [[o.xa]]; [[o.xb]] \\rbrack$ an, für die gilt: $f'(x) < 0$.",
      "Markieren Sie auf der $x$-Achse den Bereich aller Stellen $x \\in \\lbrack [[o.xa]]; [[o.xb]] \\rbrack$, für die gilt: $f'(x) < 0$.",
    ),
  });
});

// ---------------------------------------------------------------- Gewinnfunktion: Graph von G einzeichnen
rebuild('srdp-fa-gewinnfunktion-aus-kosten-und-erloes', LOCK, (d) => {
  d.tags.push('zeichnen', 'grafik');
  for (const v of d.parameters.o.pick) {
    const k = num(v.k);
    const p = num(v.p);
    v.G6 = Math.round((6 * (p - k) - v.F) * 1e6) / 1e6;
    v.y0 = Math.min(num(v.y0), Math.floor(-v.F - 1), Math.floor(v.G6 - 1));
  }
  const s = d.subtasks[0];
  toConstruction(s, {
    mode: 'line',
    target: [
      { x: 0, y: calc('-o.F') },
      { x: 6, y: calc('o.G6') },
    ],
    tolerance: 0.3,
    snap: 0.5,
    prompt: s.prompt.replace(
      'Kreuzen Sie die zutreffende Funktionsgleichung von $G$ an.',
      'Zeichnen Sie den Graphen von $G$ im Koordinatensystem ein. Setzen Sie dazu zwei Punkte, durch die der Graph verläuft.',
    ),
    solution:
      '$K(x) = [[o.k]] \\cdot x + [[o.F]]$ und $E(x) = [[o.p]] \\cdot x$, also [[o.A]]. Der Graph von $G$ ist eine Gerade durch $(0 \\mid -[[o.F]])$ ' +
      'und $(6 \\mid [[o.G6]])$; er schneidet die $x$-Achse dort, wo sich $K$ und $E$ schneiden.',
  });
});
