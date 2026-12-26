"""Altmatura BHS – Teil B 2025-PT1, Teile ohne SRDP-Gegenstück: Kaffee HTL (a1, b2, Standardabweichung), Windräder BAfEP (a1, a2, c1),
Fruchtgetränke HAK (a1–a3, b1), Lauftraining HUM (b1, c3), Wachstumsmodelle HTL (a1, a2, a4)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, zq

seed(33486)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kaffee (HTL)
T = Alt('bhs-2025-PT1-B-HTL-kaffee', 'kaffee-becher-rotation-y-achse-degressiv-standardabweichung', 'Kaffee: Bechervolumen bei Rotation um die y-Achse, degressiver Kostenverlauf und Standardabweichung',
        ['teil b', 'rotationskoerper', 'volumen', 'kostenkehre', 'normalverteilung', 'standardabweichung'], grade=12, diff=2, mins=12)
T.context = 'Ein Unternehmen produziert Kaffeebecher und röstet Kaffee.'
T.mc('a1', ['B-HTL 4.5'], 'Die Innenwand eines $[[o.H]]$ cm hohen Bechers entsteht durch Rotation des Graphen von $y = [[o.k]] \\cdot x^4 + [[o.y0]]$ um die $y$-Achse ($x$, $y$ in cm). Wie groß ist das Innenvolumen?', '$x^2$ durch $y$ ausdrücken; $V = \\pi \\int_{[[o.y0]]}^{[[o.H]]} x^2\\,dy$', '[[o.a1A]]')
T.mc('b2', ['B-HTL 4.4'], 'Für die Röstkosten gilt $K(x) = [[o.a]] x^3 - [[o.b]] x^2 + [[o.c]] x + [[o.F]]$ ($x \\geq 0$ in ME). Wo liegt die Kostenkehre, und in welchem größtmöglichen Intervall ist $K$ monoton steigend und degressiv?', 'Kostenkehre: $K\'\'(x) = 0$; degressiv ↔ $K\'\' < 0$', '[[o.b2A]]')
T.mc('c4', ['B-HTL 5.1'], 'Die Masse von Kaffeepackungen ist normalverteilt mit $\\mu = [[o.mu]]$ g. Mit einer Wahrscheinlichkeit von [[o.p]] % hat eine Packung weniger als [[o.lo]] g. Wie groß ist $\\sigma$?', '$\\frac{[[o.lo]] - \\mu}{\\sigma} = z_{[[o.pp]]}$', '[[o.c4A]]')
V = []
for (k, y0, H), (a, b, c, F), (mu, lo, p) in grid([(0.053, 0.5, 11), (0.04, 0.6, 10), (0.06, 0.4, 12), (0.05, 0.8, 9.5)], [(4, 60, 400, 1000), (2, 36, 300, 800), (3, 54, 420, 900), (1, 15, 120, 500)],
                                                  [(500, 487, 5.2), (1000, 985, 4), (250, 244, 6.5), (750, 738, 3)]):
    V0 = math.pi * 2 / 3 * (H - y0) ** 1.5 / math.sqrt(k)
    o = dict(k=dm(k), y0=dm(y0), H=dm(H), a=a, b=b, c=c, F=F, mu=mu, lo=lo, p=de(p), pp=dm(p / 100))
    vv = lambda v: f'rund ${dm(round(v, 1))}$ cm³'
    q = lambda y: ((y - y0) / k) ** 0.25
    simp = sum(q(y0 + (H - y0) * (i + 0.5) / 400) for i in range(400)) * (H - y0) / 400
    o.update(four('a1', vv(V0), [vv(V0 / math.pi), vv(math.pi * simp), vv(2 * V0), vv(math.pi * 2 / 3 * H ** 1.5 / math.sqrt(k))]))
    kw = b / (3 * a)
    xs = lambda v: dm(round(v, 2))
    iv = lambda w, l: f'Kostenkehre bei ${xs(w)}$ ME; Intervall ${l}$'
    o.update(four('b2', iv(kw, f'[0; {xs(kw)}['), [iv(kw, f']{xs(kw)}; \\infty['), iv(2 * kw, f'[0; {xs(2 * kw)}['), iv(kw / 2, f'[0; {xs(kw / 2)}['), iv(kw, f'[{xs(kw)}; \\infty[')]))
    s = (lo - mu) / zq(p / 100)
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 2))}$ g'
    o.update(four('c4', sg(s), [sg((lo - mu) / zq(p / 200)), sg((mu - lo) / 2.326), sg((mu - lo) / 1.96), sg((mu - lo) / zq(0.5 + p / 100))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Windräder (BAfEP)
T = Alt('bhs-2025-PT1-B-BAFEP-windräder', 'windraeder-geometrisch-nicht-ganzzahlig-arithmetisch-rekursiv-teilmenge', 'Windräder: Geometrische und arithmetische Folge der Rotorblattzahlen und Teilmengen deuten',
        ['teil b', 'folgen', 'geometrische folge', 'arithmetische folge', 'mengen', 'teilmenge'], grade=10, diff=1, mins=7)
T.context = 'Die Anzahlen der Rotorblätter verschiedener Windräder werden durch eine Folge $(f_n)$ mit $f_1 = [[o.f1]]$ und $f_2 = [[o.f2]]$ beschrieben.'
T.mc('a1', ['B-BAFEP 3.2'], 'Max nimmt an, dass $(f_n)$ eine geometrische Folge ist. Was ergibt sich für $f_3$?', '$q = \\frac{f_2}{f_1}$, $f_3 = f_2 \\cdot q$', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 3.2'], 'Michaela nimmt an, dass $(f_n)$ eine arithmetische Folge ist. Welches rekursive Bildungsgesetz trifft zu?', '$f_{n+1} = f_n + d$ mit $d = f_2 - f_1$', '[[o.a2A]]')
T.mc('c1', ['B-BAFEP 1.1'], '$D$ … Windräder mit genau 3 Rotorblättern, $V$ … Windräder mit genau 4 Rotorblättern, $S$ … Windräder, die Strom erzeugen, $M$ … Windräder, die Mehl mahlen. In einer Region gilt $[[o.rel]]$. Was bedeutet das?', '$\\subseteq$: jedes Element der linken Menge liegt auch in der rechten; $\\cap = \\emptyset$: keine gemeinsamen Elemente', '[[o.c1A]]')
rels = [('M \\subseteq V', 'Jedes Windrad, das Mehl mahlt, hat genau 4 Rotorblätter.', ['Jedes Windrad mit genau 4 Rotorblättern mahlt Mehl.', 'Kein Windrad, das Mehl mahlt, hat 4 Rotorblätter.', 'Alle Windräder mahlen Mehl.']),
        ('S \\subseteq D', 'Jedes Windrad, das Strom erzeugt, hat genau 3 Rotorblätter.', ['Jedes Windrad mit genau 3 Rotorblättern erzeugt Strom.', 'Kein Windrad mit 3 Rotorblättern erzeugt Strom.', 'Alle Windräder erzeugen Strom.']),
        ('M \\cap S = \\emptyset', 'Kein Windrad mahlt Mehl und erzeugt gleichzeitig Strom.', ['Jedes Windrad mahlt Mehl oder erzeugt Strom.', 'Jedes Windrad, das Mehl mahlt, erzeugt auch Strom.', 'Es gibt keine Windräder, die Mehl mahlen.']),
        ('D \\cap V = \\emptyset', 'Kein Windrad hat gleichzeitig genau 3 und genau 4 Rotorblätter.', ['Es gibt keine Windräder mit 3 oder 4 Rotorblättern.', 'Jedes Windrad hat 3 oder 4 Rotorblätter.', 'Windräder mit 3 Rotorblättern sind kleiner als solche mit 4.'])]
V = []
for (f1, f2), (rel, ok, wr) in grid([(2, 3), (3, 4), (2, 5), (4, 5), (3, 5), (4, 7)], rels):
    q = f2 / f1
    f3 = f2 * q
    o = dict(f1=f1, f2=f2, rel=rel)
    fs = lambda v: dm(round(v, 3))
    o.update(four('a1', f'$f_3 = {fs(f3)}$ – das ist nicht ganzzahlig.', [f'$f_3 = {2 * f2 - f1}$ – das ist ganzzahlig.', f'$f_3 = {f2 * f2}$ – das ist ganzzahlig.', f'$f_3 = {fs(f2 / q)}$ – das ist nicht ganzzahlig.' if f2 / q != f1 else f'$f_3 = {f1 * f2}$ – das ist ganzzahlig.', f'$f_3 = {fs(f3 * q)}$ – das ist nicht ganzzahlig.']))
    d = f2 - f1
    o.update(four('a2', f'$f_{{n+1}} = f_n + {d}$ mit $f_1 = {f1}$', [f'$f_{{n+1}} = f_n \\cdot {fs(q)}$ mit $f_1 = {f1}$', f'$f_{{n+1}} = f_n + {f2}$ mit $f_1 = {f1}$', f'$f_n = {f1} + {d} \\cdot (n - 1)$', f'$f_{{n+1}} = f_n + {d}$ mit $f_1 = {f2}$']))
    o.update(four('c1', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fruchtgetränke und Fruchtmus (HAK)
T = Alt('bhs-2025-PT1-B-HAK-fruchtgetränke und fruchtmus', 'fruchtmus-matrixprodukt-dimension-element-kostenvektor-sigma-promille', 'Fruchtmus und Fruchtgetränke: Matrixprodukt, Kostenrechnung mit Vektoren und Standardabweichung',
        ['teil b', 'matrizen', 'matrixmultiplikation', 'normalverteilung', 'standardabweichung'], grade=12, diff=2, mins=12)
T.context = 'Aus Apfel-, Bananen- und Mangomus werden zwei Sorten Fruchtmus gemischt und in die Packungen $P_1$ und $P_2$ abgefüllt. Die Mengen (in g) an Apfel-, Bananen- und Mangomus je Packung sind die Zeilen der Matrix $A = [[o.M]] \\cdot [[o.N]]$; die erste Matrix enthält die Gramm je Flasche Sorte 1 bzw. 2, die zweite die Anzahl der Flaschen je Sorte in $P_1$ bzw. $P_2$.'
T.mc('a1', ['B-HAK 2.2'], 'Wie viele Zeilen und Spalten hat $A$, und wie groß ist $x$, wenn $a_{11} = [[o.a11]]$ gilt?', '$(3 \\times 2) \\cdot (2 \\times 2)$; $a_{11}$ = 1. Zeile mal 1. Spalte', '[[o.a1A]]')
T.mc('a3', ['B-HAK 2.1'], 'Der Vektor $\\vec k$ gibt die Kosten in GE pro 100 g für Apfel-, Bananen- und Mangomus an. Welcher Ausdruck liefert die Kosten je Packung $P_1$ und $P_2$?', 'Zeilenvektor mal Matrix; Umrechnung g → 100 g', '[[o.a3A]]')
T.mc('b1', ['B-HAK 5.1'], 'Die Füllmenge eines Fruchtgetränks ist normalverteilt mit $\\mu = [[o.mu]]$ g. Nur [[o.pm]] der Flaschen haben weniger als [[o.lo]] g. Wie groß ist $\\sigma$?', '$\\frac{[[o.lo]] - \\mu}{\\sigma} = z_{p}$', '[[o.b1A]]')
mat = lambda rows: '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(str(v) for v in r) for r in rows) + ' \\end{pmatrix}'
V = []
for (M, x, n12, n21, _), (mu, lo, pmv, pmt) in grid([([[90, 50], [35, 25], [0, 50]], 3, 2, 4, 1), ([[80, 40], [30, 30], [10, 60]], 2, 3, 1, 4), ([[100, 60], [20, 30], [0, 40]], 4, 1, 2, 3), ([[70, 50], [40, 20], [10, 50]], 5, 2, 3, 2)],
                                                     [(128, 125, 0.001, '1 Promille'), (250, 246, 0.002, '2 Promille'), (500, 494, 0.005, '5 Promille'), (330, 326, 0.001, '1 Promille'), (200, 197, 0.003, '3 Promille'), (750, 742, 0.004, '4 Promille')]):
    a11 = M[0][0] * x + M[0][1] * 2
    o = dict(M=mat(M), N=mat([['x', n12], [2, n21]]), a11=a11, mu=mu, lo=lo, pm=pmt)
    ans = lambda r, c, xx: f'{r} Zeilen, {c} Spalten; $x = {dm(xx)}$'
    o.update(four('a1', ans(3, 2, x), [ans(2, 3, x), ans(3, 2, round(a11 / (M[0][0] + M[0][1]), 2)), ans(3, 3, x), ans(2, 2, round((a11 - M[0][1]) / M[0][0], 2))]))
    o.update(four('a3', '$\\frac{1}{100} \\cdot \\vec k^T \\cdot A$', ['$100 \\cdot \\vec k^T \\cdot A$', '$\\frac{1}{100} \\cdot A \\cdot \\vec k$', '$100 \\cdot A \\cdot \\vec k^T$', '$\\frac{1}{100} \\cdot A^T \\cdot \\vec k^T$']))
    s = (lo - mu) / zq(pmv)
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 3))}$ g'
    o.update(four('b1', sg(s), [sg((lo - mu) / zq(pmv * 10)), sg((mu - lo) / 1.645), sg((mu - lo) / zq(1 - pmv / 2)), sg((mu - lo) / 3)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Lauftraining (HUM)
T = Alt('bhs-2025-PT1-B-HUM-lauftraining', 'lauftraining-zielfunktion-energie-ungleichung-deuten', 'Lauftraining: Zielfunktion für den Energiebedarf und Ungleichung im Sachzusammenhang deuten',
        ['teil b', 'lineare optimierung', 'zielfunktion', 'ungleichungen'], grade=11, diff=1, mins=6)
T.context = '$x$ … Länge der Teilstrecke mit geringer Intensität in km, $y$ … Länge der Teilstrecke mit hoher Intensität in km.'
T.mc('b1', ['B-HUM 2.2'], 'Für 1 km mit geringer Intensität benötigt Philip [[o.e1]] kcal, für 1 km mit hoher Intensität [[o.e2]] kcal. Welche Zielfunktion beschreibt die insgesamt benötigte Energiemenge?', 'Energie je km mal Strecke, summiert', '[[o.b1A]]')
T.mc('c3', ['B-HUM 2.1'], 'Für einen Trainingsplan gilt die Ungleichung $[[o.ineq]]$. Welche Aussage trifft darauf zu?', 'Welche Strecke wird mit welcher verglichen?', '[[o.c3A]]')
pc = lambda r: f'{int(round(r * 100))} %'
V = []
for (e1, e2), (r, lowfirst) in grid([(50, 70), (45, 75), (55, 80), (60, 90), (48, 72)], [(0.6, True), (0.8, True), (0.6, False), (0.75, False), (0.5, True)]):
    o = dict(e1=e1, e2=e2)
    o.update(four('b1', f'$Z(x, y) = {e1} x + {e2} y$', [f'$Z(x, y) = {e2} x + {e1} y$', f'$Z(x, y) = {e1 + e2} \\cdot (x + y)$', f'$Z(x, y) = \\frac{{x}}{{{e1}}} + \\frac{{y}}{{{e2}}}$', f'$Z(x, y) = {e1} x \\cdot {e2} y$']))
    if lowfirst:
        o['ineq'] = f'x \\geq {dm(r)} \\cdot y'
        ok = f'Die Teilstrecke mit geringer Intensität soll mindestens {pc(r)} der Länge der Teilstrecke mit hoher Intensität betragen.'
        wr = [f'Die Teilstrecke mit geringer Intensität soll höchstens {pc(r)} der Länge der Teilstrecke mit hoher Intensität betragen.',
              f'Die Teilstrecke mit hoher Intensität soll höchstens {pc(r)} der Länge der Teilstrecke mit geringer Intensität betragen.',
              f'Mindestens {pc(r)} der gesamten Laufstrecke sollen mit geringer Intensität gelaufen werden.',
              f'Mindestens {pc(r)} der gesamten Laufstrecke sollen mit hoher Intensität gelaufen werden.']
    else:
        o['ineq'] = f'y \\leq {dm(r)} \\cdot x'
        ok = f'Die Teilstrecke mit hoher Intensität soll höchstens {pc(r)} der Länge der Teilstrecke mit geringer Intensität betragen.'
        wr = [f'Die Teilstrecke mit hoher Intensität soll mindestens {pc(r)} der Länge der Teilstrecke mit geringer Intensität betragen.',
              f'Die Teilstrecke mit geringer Intensität soll höchstens {pc(r)} der Länge der Teilstrecke mit hoher Intensität betragen.',
              f'Höchstens {pc(r)} der gesamten Laufstrecke sollen mit hoher Intensität gelaufen werden.',
              f'Mindestens {pc(r)} der gesamten Laufstrecke sollen mit geringer Intensität gelaufen werden.']
    o.update(four('c3', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wachstumsmodelle (HTL)
T = Alt('bhs-2025-PT1-B-HTL-wachstumsmodelle', 'wachstumsmodelle-logistisch-grenzwert-wendepunkt-vorzeichen-verschiebung', 'Wachstumsmodelle: Logistische Funktion – Grenzwert, Vorzeichen im Wendepunkt und verschobener Graph',
        ['teil b', 'logistisches wachstum', 'asymptote', 'wendepunkt', 'verschiebung'], grade=12, diff=2, mins=9)
T.context = 'Die Anzahl der bis zur Zeit $t$ (in Jahren) aus der Informatik in ein Wörterbuch übernommenen Fachbegriffe wird durch $p(t) = \\frac{[[o.c]]}{1 + [[o.a]] \\cdot e^{-[[o.b]] t}}$ beschrieben; $W$ ist der Wendepunkt des Graphen.'
T.mc('a1', ['B-HTL 4.1'], 'Welche Begründung zeigt, dass sich $p(t)$ für $t \\to \\infty$ asymptotisch dem Wert [[o.cv]] nähert?', 'Verhalten von $e^{-[[o.b]] t}$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.4'], 'Welche Vorzeichen gelten an der Wendestelle $t_W$?', '$p$ ist positiv und streng monoton steigend; im Wendepunkt gilt $p\'\' = 0$', '[[o.a2A]]')
T.mc('a4', ['B-HTL 3.2'], 'Der Graph von $f$ (Fachbegriffe aus dem Umweltschutz, $t \\geq [[o.s]]$) entsteht aus dem Graphen von $p$ durch Verschiebung um [[o.s]] Jahre nach rechts und um $d$ nach oben. Welche Gleichung trifft zu?', 'Verschiebung nach rechts: $t$ durch $t - [[o.s]]$ ersetzen', '[[o.a4A]]')
V = []
for (c, a, b), s in grid([(800, 39, 0.4), (1200, 24, 0.3), (500, 19, 0.5), (950, 49, 0.35), (650, 29, 0.45)], [15, 10, 12, 8, 20]):
    o = dict(c=c, a=a, b=dm(b), cv=f'${c}$', s=s)
    o.update(four('a1', f'Für $t \\to \\infty$ gilt $e^{{-{dm(b)} t}} \\to 0$, also geht der Nenner gegen $1$ und $p(t) \\to {c}$.',
                  [f'Für $t \\to \\infty$ gilt $e^{{-{dm(b)} t}} \\to \\infty$, also $p(t) \\to {c}$.', f'Für $t \\to \\infty$ geht der Nenner gegen $1 + {a}$, also $p(t) \\to \\frac{{{c}}}{{{1 + a}}}$.',
                   f'Für $t = 0$ gilt $p(0) = {c}$, danach bleibt $p$ konstant.', f'Der Zähler wächst für $t \\to \\infty$ über alle Grenzen.']))
    sg = lambda a_, b_, c_: f'$p(t_W) {a_} 0$, $p\'(t_W) {b_} 0$, $p\'\'(t_W) {c_} 0$'
    o.update(four('a2', sg('>', '>', '='), [sg('>', '=', '>'), sg('=', '>', '='), sg('>', '<', '='), sg('>', '>', '>')]))
    fe = lambda e: f'$f(t) = {e}$'
    o.update(four('a4', fe(f'p(t - {s}) + d'), [fe(f'p(t + {s}) + d'), fe(f'p(t) - {s} + d'), fe(f'p(t - d) + {s}'), fe(f'p(t - {s}) \\cdot d')]))
    V.append(o)
T.write(V)
