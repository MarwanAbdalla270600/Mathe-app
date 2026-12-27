/**
 * Umbau 2: Zuordnungen, die im Original am Graphen gestellt werden („Kurvenverlauf“, „Punkte auf einem
 * Graphen“), bisher aber mit ausgeschriebenen Funktionstermen. Jetzt wird – wie im Original – der Graph
 * gezeichnet und die Stellen sind als Punkte markiert; abgelesen wird am Kurvenverlauf.
 */
import { calc, rebuild } from './lib.mjs';

const LOCK = 'u02.mjs';
const ATTR = 'bearbeitet: Graph als Abbildung, Zuordnungsformat und wechselnde Zahlen)';
let seed = 20261227;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const pick = (a) => a[Math.floor(rnd() * a.length)];
const shuffle = (a) => {
  const b = [...a];
  for (let i = b.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [b[i], b[j]] = [b[j], b[i]];
  }
  return b;
};
const n = (x) => {
  const r = Math.round(x * 1e6) / 1e6;
  return r < 0 ? `(${r})` : `${r}`;
};
const attr = (d) => {
  d.license.attribution = d.license.attribution.replace(/bearbeitet: [^)]*\)/, ATTR);
};
const fig = (expr, xr, yr, desc, points, caption) => ({
  kind: 'function',
  functions: [{ expr, label: 'f' }],
  points,
  xRange: xr,
  yRange: yr,
  yLabel: 'f(x)',
  description: desc,
  ...(caption ? { caption } : {}),
});

// ---------------------------------------------------------------- Kurvenverlauf (ms_dr09a)
const SIGN = [
  [1, 1, "$f'(x_P) > 0$ und $f''(x_P) > 0$", 'steigt und ist linksgekrümmt'],
  [1, -1, "$f'(x_P) > 0$ und $f''(x_P) < 0$", 'steigt und ist rechtsgekrümmt'],
  [-1, 1, "$f'(x_P) < 0$ und $f''(x_P) > 0$", 'fällt und ist linksgekrümmt'],
  [-1, -1, "$f'(x_P) < 0$ und $f''(x_P) < 0$", 'fällt und ist rechtsgekrümmt'],
];
const ZERO = [
  "$f'(x_P) > 0$ und $f''(x_P) = 0$",
  "$f'(x_P) < 0$ und $f''(x_P) = 0$",
  "$f'(x_P) = 0$ und $f''(x_P) > 0$",
  "$f'(x_P) = 0$ und $f''(x_P) < 0$",
];
rebuild('srdp-an-kurvenverlauf-vorzeichen-ableitungen', LOCK, (d) => {
  d.tags.push('grafik');
  attr(d);
  const variants = [];
  for (let k = 0; k < 40; k++) {
    const v = {};
    const order = shuffle(SIGN);
    const sol = [];
    order.forEach(([s1, s2, text, words], i) => {
      const p = pick([-2, -1, 0, 1, 2]);
      const y0 = pick([-2, -1, 0, 1, 2]);
      const m = s1 * pick([0.8, 1, 1.25, 1.5]);
      const c2 = s2 * pick([0.4, 0.5, 0.6]);
      const c3 = (pick([1, -1]) * Math.abs(c2)) / 6; // Wendestelle 2 Einheiten von P entfernt
      v[`e${i + 1}`] =
        `${n(y0)} + ${n(m)} \\cdot (x - ${n(p)}) + ${n(c2)} \\cdot (x - ${n(p)})^2 + ${n(c3)} \\cdot (x - ${n(p)})^3`;
      v[`p${i + 1}`] = p;
      v[`q${i + 1}`] = y0;
      v[`r${i + 1}`] = text;
      sol.push(`Graph ${i + 1}: Der Graph ${words} in $P$`);
    });
    const [z1, z2] = shuffle(ZERO);
    v.r5 = z1;
    v.r6 = z2;
    v.s = sol.join('; ');
    variants.push(v);
  }
  d.parameters = { o: { pick: variants } };
  const s = d.subtasks[0];
  s.prompt =
    'In den nachstehenden Abbildungen sind die Graphen von vier Polynomfunktionen $f$ dargestellt. Auf jedem Graphen ist ein Punkt $P = (x_P \\mid f(x_P))$ markiert.\n\n' +
    "Ordnen Sie den vier Graphen jeweils die zutreffende Aussage über $f'(x_P)$ und $f''(x_P)$ aus A bis F zu.";
  s.figures = [1, 2, 3, 4].map((i) =>
    fig(
      `[[o.e${i}]]`,
      [-5, 5],
      [-6, 6],
      `Graph ${i}: Graph einer Polynomfunktion f mit markiertem Punkt P`,
      [{ x: calc(`o.p${i}`), y: calc(`o.q${i}`), label: 'P' }],
      `Graph ${i}`,
    ),
  );
  s.response.left = [1, 2, 3, 4].map((i) => ({ id: String(i), text: `Graph ${i}` }));
  s.hints = [
    "Steigt der Graph in $P$, ist $f'(x_P) > 0$. Ist er dort linksgekrümmt (nach oben offen), ist $f''(x_P) > 0$.",
  ];
  s.solution = 'Am Kurvenverlauf abgelesen: [[o.s]].';
});

// ---------------------------------------------------------------- Punkte auf einem Graphen (ms_dr16a)
rebuild('srdp-an-punkte-auf-einem-graphen-ableitungsvorzeichen', LOCK, (d) => {
  d.tags.push('grafik');
  attr(d);
  const LAB = ['P', 'Q', 'R', 'S'];
  for (const v of d.parameters.o.pick) {
    const m = v.fx.match(/^(-?\d*)(?:\(x ([+-]) (\d+)\)|x)\^2 \\cdot \(x - (\d+)\)$/);
    if (!m) throw new Error(`fx nicht erkannt: ${v.fx}`);
    const k = m[1] === '-' ? -1 : m[1] === '' ? 1 : Number(m[1]);
    const a = m[2] ? (m[2] === '+' ? -Number(m[3]) : Number(m[3])) : 0;
    const b = Number(m[4]);
    const f = (x) => k * (x - a) ** 2 * (x - b);
    const xs = [1, 2, 3, 4].map((i) => Number(v[`l${i}`].replace(/[$x= ]/g, '')));
    const lo = Math.min(...xs) - 1;
    const hi = Math.max(...xs) + 1;
    // y-Bereich nur aus der Umgebung der Punkte, damit die Kurve dort nicht flachgedrückt wird
    const a0 = Math.min(...xs) - 0.4;
    const b0 = Math.max(...xs) + 0.4;
    const ys = Array.from({ length: 201 }, (_, i) => f(a0 + ((b0 - a0) * i) / 200));
    const ymin = Math.min(0, ...ys);
    const ymax = Math.max(0, ...ys);
    const pad = (ymax - ymin) * 0.2;
    v.xlo = lo;
    v.xhi = hi;
    v.ylo = Math.floor(ymin - pad);
    v.yhi = Math.ceil(ymax + pad);
    xs.forEach((x, i) => {
      v[`px${i + 1}`] = x;
      v[`py${i + 1}`] = f(x);
      v[`l${i + 1}`] = `Punkt $${LAB[i]}$`;
    });
  }
  const s = d.subtasks[0];
  s.prompt =
    'In der nachstehenden Abbildung ist der Graph einer Polynomfunktion $f$ dritten Grades dargestellt. Die Punkte $P$, $Q$, $R$ und $S$ liegen auf dem Graphen.\n\n' +
    "Ordnen Sie den vier Punkten jeweils die zutreffende Aussage über $f'$ und $f''$ an der jeweiligen Stelle aus A bis F zu.";
  s.figures = [
    fig(
      '[[o.fx]]',
      [calc('o.xlo'), calc('o.xhi')],
      [calc('o.ylo'), calc('o.yhi')],
      'Graph einer Polynomfunktion f dritten Grades mit den markierten Punkten P, Q, R und S',
      LAB.map((l, i) => ({ x: calc(`o.px${i + 1}`), y: calc(`o.py${i + 1}`), label: l })),
    ),
  ];
  s.hints = [
    "Waagrechte Tangente: $f' = 0$; Graph steigt: $f' > 0$. Wendepunkt: $f'' = 0$; linksgekrümmt (nach oben offen): $f'' > 0$.",
  ];
  s.solution = `${s.solution}\n\nDer Funktionsterm des abgebildeten Graphen ist $f(x) = [[o.fx]]$.`;
});
