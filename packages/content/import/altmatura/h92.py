"""Altmatura BHS – Teil B 2026-PT1, Teile ohne SRDP-Gegenstück: Teleskoplader HTL (a2, a3), Eisenbahn BAfEP (a), Aktienfonds HAK (b1),
Obst und Gemüse HUM (a2, c1), Weizenbier HTL (a2, b1), Sauna HTL (a, c1, d1); Roboterarme übersprungen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, zq

seed(33492)

T975 = {8: (1.860, 2.306), 9: (1.833, 2.262), 7: (1.895, 2.365), 10: (1.812, 2.228)}  # t-Quantile (0,95; 0,975) je Freiheitsgrad


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


vec = lambda x, y: f'\\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}'

# ---------------------------------------------------------------- Teleskoplader (HTL)
T = Alt('bhs-2026-PT1-B-HTL-teleskoplader', 'teleskoplader-vektorkoordinate-aus-laenge-verlaengerung-teleskoparm', 'Teleskoplader: Vektorkoordinate aus der Länge und Verlängerung des Teleskoparms',
        ['teil b', 'vektoren', 'betrag', 'skalarmultiplikation'], grade=10, diff=1, mins=6)
T.context = 'Der Teleskoparm eines Teleskopladers kann im Punkt $A$ gedreht und in seiner Länge verändert werden (Koordinaten in m). Das Armende bewegt sich von $P$ nach $Q$.'
T.mc('a2', ['B-HTL 2.3'], 'Es gilt $\\overrightarrow{PQ} = [[o.pq]]$ mit $|\\overrightarrow{PQ}| = [[o.L]]$ und [[o.sgn]]. Wie groß ist $v$?', '$v^2 + [[o.w]]^2 = [[o.L]]^2$', '[[o.a2A]]')
T.mc('a3', ['B-HTL 2.3'], 'Von $Q$ aus wird der Arm um [[o.p]] % bis zum Punkt $R$ verlängert. Welche Gleichung trifft zu?', 'Verlängerung um $p$ % ↔ Faktor $1 + \\frac{p}{100}$', '[[o.a3A]]')
V = []
for (w, L), p, neg in grid([(1.2, 1.5), (0.8, 1.7), (1.5, 2.5), (2.4, 2.6), (0.6, 1)], [20, 25, 10, 30, 15], [True, False]):
    v = math.sqrt(L * L - w * w)
    o = dict(pq=vec('v', dm(w)), L=dm(L), w=dm(w), p=p, sgn='$v < 0$' if neg else '$v > 0$')
    vv = lambda x: f'$v = {dm(round(x, 3))}$'
    ok = -v if neg else v
    o.update(four('a2', vv(ok), [vv(-ok), vv(L - w), vv(math.sqrt(L * L + w * w) * (-1 if neg else 1)), vv((L * L - w * w) * (-1 if neg else 1))]))
    f = 1 + p / 100
    eq = lambda k: f'$\\overrightarrow{{OR}} = \\overrightarrow{{OA}} + {dm(k)} \\cdot \\overrightarrow{{AQ}}$'
    o.update(four('a3', eq(f), [eq(p / 100), eq(p), eq(1 - p / 100), f'$\\overrightarrow{{OR}} = {dm(f)} \\cdot \\overrightarrow{{OQ}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Unterwegs mit der Eisenbahn (BAfEP)
T = Alt('bhs-2026-PT1-B-BAFEP-unterwegs mit der eisenbahn', 'eisenbahn-steigung-promille-winkel-gewichtskraft-kraftzerlegung', 'Unterwegs mit der Eisenbahn: Steigungswinkel aus Promille und Zerlegung der Gewichtskraft',
        ['teil b', 'trigonometrie', 'steigungswinkel', 'vektoren', 'kraftzerlegung'], grade=10, diff=2, mins=8)
T.context = 'Eine Lokomotive steht auf einem ansteigenden Teilstück. Ihre senkrecht nach unten wirkende Gewichtskraft $\\vec F_G$ mit $|\\vec F_G| = [[o.F]]$ kN wird in eine Kraft $\\vec a$ parallel zu den Schienen und eine Kraft $\\vec b$ normal auf die Schienen zerlegt.'
T.mc('a1', ['B-BAFEP 2.2'], 'Die Steigung beträgt [[o.pm]] Promille. Wie groß ist der Steigungswinkel $\\alpha$, und wie lautet $\\vec F_G$ im Koordinatensystem ($x$ waagrecht, $y$ senkrecht nach oben)?', '$\\tan\\alpha = \\frac{[[o.pm]]}{1000}$', '[[o.a1A]]')
T.mc('a3', ['B-BAFEP 2.1'], 'Welche Aussage über die Zerlegung trifft **nicht** zu?', 'Rechtwinkeliges Kräftedreieck: Pythagoras, nicht Summe der Beträge', '[[o.a3A]]')
V = []
for F, pm in grid([260, 300, 180, 420, 350], [5, 8, 12, 20, 25]):
    al = math.degrees(math.atan(pm / 1000))
    o = dict(F=F, pm=pm)
    aa = lambda x, fv: f'$\\alpha \\approx {dm(round(x, 3))}°$; $\\vec F_G = {fv}$'
    o.update(four('a1', aa(al, vec(0, -F)), [aa(al, vec(0, F)), aa(pm / 10, vec(0, -F)), aa(math.degrees(math.atan(pm / 100)), vec(0, -F)), aa(al, vec(-F, 0))]))
    o.update(four('a3', '$|\\vec F_G| = |\\vec a| + |\\vec b|$', ['$\\vec a \\cdot \\vec b = 0$', '$\\vec a + \\vec b = \\vec F_G$', '$|\\vec a| = |\\vec b| \\cdot \\tan(\\alpha)$', '$|\\vec b| = \\sqrt{|\\vec F_G|^2 - |\\vec a|^2}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Aktienfonds (HAK)
T = Alt('bhs-2026-PT1-B-HAK-aktienfonds', 'aktienfonds-mittlere-prozentuelle-aenderung-geometrisches-mittel', 'Aktienfonds: Mittlere jährliche prozentuelle Kursänderung mit dem geometrischen Mittel',
        ['teil b', 'geometrisches mittel', 'prozentuelle aenderung', 'mittelwert'], grade=11, diff=2, mins=6)
T.context = 'Die prozentuellen Kursänderungen eines Aktienfonds gegenüber dem Vorjahr betragen in 3 aufeinanderfolgenden Jahren $p_1$ %, $p_2$ % und $p_3$ %.'
T.mc('b1', ['B-HAK 5.5'], 'Welche Formel liefert auf jeden Fall die mittlere jährliche prozentuelle Änderung (als Dezimalzahl)?', 'Wachstumsfaktoren multiplizieren, dritte Wurzel, minus 1', '[[o.b1A]]')
T.mc('b2', ['B-HAK 5.5'], 'Es gilt $p_1 = [[o.p1]]$, $p_2 = [[o.p2]]$, $p_3 = [[o.p3]]$. Wie groß ist die mittlere jährliche prozentuelle Änderung?', '$\\sqrt[3]{(1 + \\frac{p_1}{100})(1 + \\frac{p_2}{100})(1 + \\frac{p_3}{100})} - 1$', '[[o.b2A]]')
fac = lambda k: f'\\left(1 + \\frac{{p_{k}}}{{100}}\\right)'
V = []
for p1, p2, p3 in grid([-1.8, 7.6, 12.5, -4.2, 3.4], [5.2, -2.5, 9.8, 15.1], [10.3, -6.1, 4.4, 1.9]):
    g = ((1 + p1 / 100) * (1 + p2 / 100) * (1 + p3 / 100)) ** (1 / 3) - 1
    o = dict(p1=dm(p1), p2=dm(p2), p3=dm(p3))
    o.update(four('b1', f'$\\sqrt[3]{{{fac(1)} \\cdot {fac(2)} \\cdot {fac(3)}}} - 1$',
                  [f'$\\frac{{p_1 + p_2 + p_3}}{{3 \\cdot 100}}$', f'$\\sqrt[3]{{{fac(1)} \\cdot {fac(2)} \\cdot {fac(3)} - 1}}$', f'$\\sqrt[3]{{\\frac{{p_1}}{{100}} \\cdot \\frac{{p_2}}{{100}} \\cdot \\frac{{p_3}}{{100}}}}$', f'${fac(1)} \\cdot {fac(2)} \\cdot {fac(3)} - 1$']))
    pc = lambda x: f'rund ${dm(round(100 * x, 2))}$ % pro Jahr'
    o.update(four('b2', pc(g), [pc(((1 + p1 / 100) * (1 + p2 / 100) * (1 + p3 / 100)) ** (1 / 3)), pc((1 + p1 / 100) * (1 + p2 / 100) * (1 + p3 / 100) - 1), pc(g * 3), pc(-g)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Obst und Gemüse (HUM)
T = Alt('bhs-2026-PT1-B-HUM-obst und gemüse', 'obst-gemuese-ungleichung-deuten-verteilungsfunktion-erloes', 'Obst und Gemüse: Ungleichung deuten und Wahrscheinlichkeit aus der Verteilungsfunktion',
        ['teil b', 'ungleichungen', 'lineare optimierung', 'normalverteilung', 'verteilungsfunktion'], grade=11, diff=1, mins=6)
T.context = 'Sebastian füllt Marmelade in $x$ kleine und $y$ große Gläser und verkauft seine Produkte auf dem Markt.'
T.mc('a2', ['B-HUM 2.1'], 'Eine Bedingung lautet $[[o.ineq]]$. Was bedeutet sie?', 'Welche Anzahl wird mit welcher verglichen?', '[[o.a2A]]')
T.mc('c1', ['B-HUM 5.1'], 'Der Tageserlös $X$ ist normalverteilt; für die Verteilungsfunktion gilt $F([[o.e]]) = [[o.F]]$. Welche Aussage trifft zu?', '$F(x) = P(X \\leq x)$', '[[o.c1A]]')
V = []
for (k, small_first), (e, Fv) in grid([(2, True), (3, True), (2, False), (4, False), (1.5, True)], [(150, 0.2), (200, 0.35), (120, 0.1), (180, 0.25), (250, 0.6)]):
    kk = dm(k)
    if small_first:
        o_ineq = f'x \\leq {kk} \\cdot y'
        ok = f'Es werden höchstens ${kk}$-mal so viele kleine Gläser wie große Gläser befüllt.'
        wr = [f'Es werden mindestens ${kk}$-mal so viele kleine Gläser wie große Gläser befüllt.', f'Es werden höchstens ${kk}$-mal so viele große Gläser wie kleine Gläser befüllt.',
              f'Es werden höchstens ${kk}$ kleine Gläser mehr als große Gläser befüllt.', f'Insgesamt werden höchstens ${kk}$ Gläser befüllt.']
    else:
        o_ineq = f'y \\geq {kk} \\cdot x'
        ok = f'Es werden mindestens ${kk}$-mal so viele große Gläser wie kleine Gläser befüllt.'
        wr = [f'Es werden höchstens ${kk}$-mal so viele große Gläser wie kleine Gläser befüllt.', f'Es werden mindestens ${kk}$-mal so viele kleine Gläser wie große Gläser befüllt.',
              f'Es werden mindestens ${kk}$ große Gläser mehr als kleine Gläser befüllt.', f'Insgesamt werden mindestens ${kk}$ Gläser befüllt.']
    o = dict(ineq=o_ineq, e=e, F=dm(Fv))
    o.update(four('a2', ok, wr))
    pc = lambda x: f'${round(100 * x)}$ %'
    o.update(four('c1', f'Die Wahrscheinlichkeit für einen Erlös von mindestens {e} Euro beträgt {pc(1 - Fv)}.',
                  [f'Die Wahrscheinlichkeit für einen Erlös von genau {e} Euro beträgt {pc(Fv)}.', f'Die Wahrscheinlichkeit für einen Erlös von mindestens {e} Euro beträgt {pc(Fv)}.',
                   f'Die Wahrscheinlichkeit für einen Erlös von höchstens {e} Euro beträgt {pc(1 - Fv)}.', f'Die Wahrscheinlichkeit für einen Erlös von genau {e} Euro beträgt $0$ % und für mehr als {e} Euro {pc(Fv)}.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Weizenbier (HTL)
T = Alt('bhs-2026-PT1-B-HTL-weizenbier', 'weizenbier-hefe-logistisch-nicht-zutreffend-konfidenzintervall-t', 'Weizenbier: Eigenschaften eines logistischen Hefemodells und Konfidenzintervall mit t-Verteilung',
        ['teil b', 'logistisches wachstum', 'konfidenzintervall', 't-verteilung', 'stichprobe'], grade=12, diff=2, mins=9)
T.context = 'Die Masse der Hefe bei der Gärung wird durch $f(t) = \\frac{[[o.c]]}{1 + [[o.a]] \\cdot e^{-[[o.k]] t}}$ für $t \\geq 0$ beschrieben ($t$ in h, $f(t)$ in mg).'
T.mc('a2', ['B-HTL 4.1'], 'Welche Aussage trifft auf $f$ **nicht** zu?', 'Zähler $> 0$, Nenner $> 0$', '[[o.a2A]]')
T.mc('b1', ['B-HTL 5.3'], 'Eine Stichprobe von $n = [[o.n]]$ Füllmengen (in ml) eines Ausschanks ergab: [[o.data]]. Die Füllmenge ist normalverteilt mit unbekanntem $\\sigma$. Wie lautet das zweiseitige [[o.g]]-%-Konfidenzintervall für $\\mu$?', '$\\bar x \\pm t_{n-1} \\cdot \\frac{s}{\\sqrt{n}}$ mit Stichprobenstandardabweichung $s$', '[[o.b1A]]')
V = []
for (c, a, k), n, g in grid([(663, 72, 0.547), (800, 49, 0.45), (550, 99, 0.6), (720, 64, 0.5)], [9, 8, 10], [90, 95]):
    data = [R.randint(496, 514) for _ in range(n)]
    xb = sum(data) / n
    s = math.sqrt(sum((x - xb) ** 2 for x in data) / (n - 1))
    tq = T975[n - 1][0 if g == 90 else 1]
    zz = zq(0.95 if g == 90 else 0.975)
    o = dict(c=c, a=a, k=dm(k), n=n, g=g, data=', '.join(map(str, data)))
    o.update(four('a2', '$f$ hat genau eine Nullstelle.', ['$f$ hat bei $t = 0$ den kleinsten Funktionswert.', '$f$ hat genau eine Wendestelle.', f'Die Funktionswerte von $f$ nähern sich für $t \\to \\infty$ beliebig nahe der Zahl ${c}$.', '$f$ ist streng monoton steigend.']))
    ki = lambda h: f'$[{dm(round(xb - h, 2))};\\ {dm(round(xb + h, 2))}]$'
    s_pop = math.sqrt(sum((x - xb) ** 2 for x in data) / n)
    o.update(four('b1', ki(tq * s / math.sqrt(n)), [ki(zz * s / math.sqrt(n)), ki(tq * s), ki(tq * s / n), ki(tq * s_pop / math.sqrt(n) * 0.9)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sauna (HTL)
T = Alt('bhs-2026-PT1-B-HTL-sauna', 'sauna-dgl-trennen-der-variablen-normalverteilung-kuebel-rotation-y-achse', 'Sauna: Differenzialgleichung beim Aufheizen, Aufenthaltsdauer und Kübelvolumen',
        ['teil b', 'differenzialgleichung', 'trennen der variablen', 'normalverteilung', 'rotationskoerper'], grade=12, diff=3, mins=14)
T.context = 'Beim Aufheizen einer Sauna gilt $\\frac{dT}{dt} = k \\cdot (T - [[o.Tm]])$ ($t$ in min, $T$ in °C); zu Beginn beträgt die Temperatur [[o.T0]] °C.'
T.mc('a1', ['B-HTL 4.7'], 'Wie lauten die allgemeine und die spezielle Lösung?', '$\\int \\frac{dT}{T - [[o.Tm]]} = \\int k\\,dt$; dann $T(0) = [[o.T0]]$', '[[o.a1A]]')
T.mc('c1', ['B-HTL 5.1'], 'Die Aufenthaltsdauer $X$ in der Sauna ist normalverteilt mit $[\\mu - \\sigma; \\mu + \\sigma] = \\lbrack [[o.lo]]; [[o.hi]] \\rbrack$ (in min). Welche Aussage trifft **nicht** zu?', 'Symmetrie um $\\mu$; $\\pm 2\\sigma$ ≈ 95 %', '[[o.c1A]]')
T.mc('d1', ['B-HTL 4.5'], 'Die Innenform eines Aufgusskübels entsteht durch Rotation des Graphen von $y = [[o.k]] x - [[o.d]]$ um die $y$-Achse; der Kübel ist $[[o.h]]$ dm hoch und beginnt am Boden bei $y = 0$ ($x$, $y$ in dm). Welche Formel liefert das Füllvolumen?', 'Nach $x$ auflösen: $x = \\frac{y + [[o.d]]}{[[o.k]]}$; $V = \\pi \\int x^2\\,dy$', '[[o.d1A]]')
V = []
for (Tm, T0), (lo, hi), (k, d, h) in grid([(86, 20), (90, 18), (80, 22), (95, 15)], [(9, 11), (8, 12), (12, 15), (10, 14), (14, 16)], [(4, -6, 3), (5, -10, 2.5), (3, -4.5, 2), (6, -9, 2.4)]):
    C = T0 - Tm
    o = dict(Tm=Tm, T0=T0, lo=lo, hi=hi, k=k, d=dm(-d), h=dm(h))
    so = lambda g, s: f'allgemein: $T(t) = {g}$; speziell: $T(t) = {s}$'
    o.update(four('a1', so(f'{Tm} + C \\cdot e^{{k t}}', f'{Tm} - {-C} \\cdot e^{{k t}}'), [so(f'{Tm} + C \\cdot e^{{k t}}', f'{Tm} - {T0} \\cdot e^{{k t}}'), so(f'C \\cdot e^{{k t}} - {Tm}', f'{-C} \\cdot e^{{k t}} - {Tm}'),
                                                                                       so(f'{Tm} + e^{{k t}} + C', f'{Tm} + e^{{k t}} - {Tm - T0 + 1}'), so(f'{Tm} \\cdot C \\cdot e^{{k t}}', f'{dm(round(T0 / Tm, 3))} \\cdot {Tm} \\cdot e^{{k t}}')]))
    mu, s = (lo + hi) / 2, (hi - lo) / 2
    o.update(four('c1', f'$P({dm(mu - 3 * s)} \\leq X \\leq {dm(mu - 2 * s)}) = P({dm(mu + 3 * s)} \\leq X \\leq {dm(mu + 4 * s)})$',
                  [f'Der Erwartungswert beträgt ${dm(mu)}$ min.', f'Die Standardabweichung beträgt ${dm(s)}$ min.', f'$P({dm(mu - 2 * s)} \\leq X \\leq {dm(mu + 2 * s)}) \\approx 0{{,}}95$', f'$P(X \\leq {hi}) \\approx 0{{,}}84$']))
    vf = lambda num, lo_, hi_: f'$V = \\pi \\cdot \\int_{{{lo_}}}^{{{hi_}}} \\left({num}\\right)^2 dy$'
    o.update(four('d1', vf(f'\\frac{{y + {-d}}}{{{k}}}', 0, dm(h)), [vf(f'{k} y - {dm(-d)}', 0, dm(h)), vf(f'\\frac{{y + {-d}}}{{{k}}}', dm(-d), dm(h)), vf(f'\\frac{{y - {-d}}}{{{k}}}', 0, dm(h)), vf(f'\\frac{{y}}{{{k}}}', 0, dm(h))]))
    V.append(o)
T.write(V)

skip('bhs-2026-PT1-B-HTL-bewegung von roboterarmen', 'im-srdp-pool', 'Koordinate/Gelenkwinkel und Sinus-Geschwindigkeit im SRDP-Pool')
