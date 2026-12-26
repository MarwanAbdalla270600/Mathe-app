"""Altmatura BHS – Teil B 2019-PT2, Teile ohne SRDP-Gegenstück: Auf dem Laufband HTL (a1, c2), Navigationsgeräte BAfEP (a), Fahrräder HUM (a, c, e)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, linreg, et

seed(32149)


def et_(x):
    return et(round(x, -1), 0)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Auf dem Laufband (HTL)
T = Alt('bhs-2019-PT2-B-HTL-auf dem laufband', 'laufband-groesste-beschleunigung-hoehe-cosinussatz', 'Auf dem Laufband: Abschnitt mit größter Beschleunigung und Höhe des Laufbands mit dem Cosinussatz',
        ['teil b', 'beschleunigung', 'stueckweise-lineare-funktion', 'cosinussatz'], grade=11, diff=2, mins=15)
T.context = ('Die Geschwindigkeit eines Läufers während einer Trainingseinheit von 25 min ist abschnittsweise linear ($t$ in min, $v(t)$ in m/min): Sie steigt in der ersten Minute von 0 auf $[[o.va]]$ (Abschnitt 1), '
             'ist bis $t = 5$ konstant (2), sinkt bis $t = 6$ auf $[[o.vb]]$ (3), ist bis $t = 11$ konstant (4), steigt bis $t = 13$ auf $[[o.vc]]$ (5), ist bis $t = 19$ konstant (6), sinkt bis $t = 20$ auf $[[o.ve]]$ (7) und dann bis $t = 25$ auf 0 (8).')
T.mc('a1', ['B-HTL 4.4', 'A4 4.2'], 'In welchem Abschnitt ist die Beschleunigung am größten?', 'Größte positive Steigung des Graphen', '[[o.a1A]]')
T.mc('c2', ['B-HTL 2.1', 'A2 2.12'], 'In der Seitenansicht des Laufbands bilden die Punkte $A$, $B$, $C$ ein Dreieck mit $\\overline{AB} = [[o.ab]]$ cm, $\\overline{BC} = m = [[o.m]]$ cm und dem Winkel $\\alpha = [[o.al]]°$ zwischen $AB$ und $BC$. Wie groß ist die Höhe $\\overline{AC}$?',
     'Cosinussatz: $\\overline{AC}^2 = m^2 + \\overline{AB}^2 - 2 \\cdot m \\cdot \\overline{AB} \\cdot \\cos(\\alpha)$', '[[o.c2A]]')
V = []
for (va, vb, vc, ve), (ab, m, al) in grid([(160, 120, 200, 120), (140, 100, 220, 100), (180, 120, 200, 140), (150, 110, 240, 120), (120, 100, 200, 80), (100, 80, 220, 120), (60, 40, 240, 120), (80, 60, 260, 100)],
                                         [(150, 155, 13), (140, 150, 12), (160, 165, 10), (145, 150, 15), (155, 160, 11)]):
    o = dict(va=va, vb=vb, vc=vc, ve=ve, ab=ab, m=m, al=al)
    acc = {1: va, 3: vb - va, 5: (vc - vb) / 2, 7: ve - vc, 8: -ve / 5}
    best = max(acc, key=acc.get)
    if sorted(acc.values())[-1] == sorted(acc.values())[-2]:
        continue
    o.update(four('a1', f'Abschnitt {best}', [f'Abschnitt {k}' for k in (1, 3, 5, 6, 7) if k != best]))
    ac = math.sqrt(m * m + ab * ab - 2 * m * ab * math.cos(math.radians(al)))
    cm = lambda x: f'rund {de(round(x, 1))} cm'
    o.update(four('c2', cm(ac), [cm(m * math.sin(math.radians(al))), cm(ab * math.tan(math.radians(al))), cm(math.sqrt(m * m - ab * ab)), cm(math.sqrt(m * m + ab * ab - 2 * m * ab * math.sin(math.radians(al))))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Navigationsgeräte (BAfEP)
T = Alt('bhs-2019-PT2-B-BAFEP-navigationsgeräte', 'navigationsgeraete-stau-baumdiagramm-ereignis', 'Navigationsgeräte: Staumeldungen im Baumdiagramm',
        ['teil b', 'baumdiagramm', 'wahrscheinlichkeit', 'ereignis'], grade=11, diff=1, mins=10)
T.context = 'Auf einem Straßenabschnitt tritt mit [[o.ps]] % Wahrscheinlichkeit ein Stau auf. Bei Stau meldet das Navi mit [[o.ss]] % „Stau“, ohne Stau meldet es mit [[o.fs]] % fälschlich „Stau“.'
T.mc('a1', ['B-BAFEP 5.2', 'A5 5.1'], 'Wie groß ist die Wahrscheinlichkeit, dass bei einer zufällig ausgewählten Fahrt ein Stau auftritt und das Navi ihn meldet?', 'Pfadregel: Wahrscheinlichkeiten entlang des Pfades multiplizieren.', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 5.2', 'A5 5.1'], 'Welches Ereignis $E$ hat die Wahrscheinlichkeit $P(E) = [[o.p]] \\cdot [[o.s]] + [[o.q]] \\cdot [[o.f]]$?', 'Welche Pfade werden addiert?', '[[o.a2A]]')
V = []
for ps, ss, fs in grid([20, 15, 25, 10, 30, 12], [93, 90, 95, 88], [2, 3, 5, 4]):
    p, s, f = ps / 100, ss / 100, fs / 100
    o = dict(ps=ps, ss=ss, fs=fs, p=dm(p), s=dm(s), q=dm(round(1 - p, 2)), f=dm(f))
    pp = lambda x: f'${dm(round(x, 4))}$'
    o.update(four('a1', pp(p * s), [pp(p * s + (1 - p) * f), pp(s), pp(p + s - p * s), pp(p * (1 - s)), pp((1 - p) * f)]))
    o.update(four('a2', 'Das Navi meldet „Stau“.', ['Es tritt ein Stau auf.', 'Das Navi meldet richtig.', 'Das Navi meldet „kein Stau“.', 'Es tritt ein Stau auf und das Navi meldet ihn.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fahrräder (HUM)
T = Alt('bhs-2019-PT2-B-HUM-fahrräder', 'fahrraeder-e-bikes-regression-halbebene-zielfunktion-mehrdeutig', 'Fahrräder: Regression der E-Bike-Verkäufe, Halbebenen und nicht eindeutiges Optimum',
        ['teil b', 'lineare-regression', 'ungleichung', 'lineare-optimierung', 'zielfunktion'], grade=12, diff=2, mins=20)
T.context = 'Verkaufszahlen von E-Bikes (gerundet auf 1000): [[o.tab]].'
T.mc('a1', ['B-HUM 5.2', 'A3 3.3'], 'Die Anzahl der pro Jahr verkauften E-Bikes soll durch eine lineare Regressionsfunktion beschrieben werden ($t = 0$ für das Jahr [[o.j0]]). Welche Gleichung ergibt sich?', 'Lineare Regression mit Technologie', '[[o.a1A]]')
T.mc('a2', ['B-HUM 5.2', 'A3 3.4'], 'Was bedeutet die Steigung dieser Regressionsfunktion?', 'Änderung pro Jahr', '[[o.a2A]]')
T.mc('c', ['B-HUM 2.1', 'A2 2.7'], 'Welcher Bereich beschreibt die Lösungsmenge der Ungleichung $[[o.ie]]$ ($x, y \\geq 0$)?', 'Nach $y$ umformen.', '[[o.cA]]')
T.mc('e', ['B-HUM 2.2', 'A2 2.7'], 'Der Lösungsbereich eines Fahrradverleihs hat eine Randstrecke auf der Geraden $[[o.g]]$, an der der Erlös maximal wird. Die Zielfunktion ist $E(x, y) = [[o.ea]] x + [[o.eb]] y$. Warum gibt es keine eindeutige Lösung?',
     'Steigungen von Zielfunktion und Randgerade vergleichen.', '[[o.eA]]')
V = []
for (j0, base), (c1, c2), (ga, gb, gc) in grid([(2008, (8000, 20000, 41000, 43000)), (2010, (12000, 26000, 38000, 51000)), (2009, (5000, 15000, 30000, 36000)), (2011, (20000, 33000, 47000, 55000))],
                                               [(2, 50), (3, 40), (2, 30), (4, 60)], [(3, 2, 240), (2, 1, 160), (3, 1, 150), (1, 2, 200), (4, 3, 360)]):
    xs = [0, 2, 4, 5]
    ys = list(base)
    k, d = linreg(xs, ys)
    o = dict(tab='; '.join(f'{j0 + x}: ${dm(y)}$' for x, y in zip(xs, ys)), j0=j0)
    eq = lambda kk, dd: f'$f(t) = {dm(round(kk, 1))} \\cdot t + {dm(round(dd, 1))}$'
    k2 = (ys[-1] - ys[0]) / 5
    o.update(four('a1', eq(k, d), [eq(k2, ys[0]), eq(d, k), eq(k, ys[0]), eq(k / 2, d)]))
    o.update(four('a2', f'Die Anzahl der pro Jahr verkauften E-Bikes steigt jährlich um rund {et_(k)} Stück.',
                  [f'Es werden insgesamt rund {et_(k)} E-Bikes pro Jahr verkauft.', f'Die Anzahl der verkauften E-Bikes steigt jährlich um rund {et_(k)} %.',
                   f'Im Jahr {j0} wurden rund {et_(k)} E-Bikes verkauft.', f'Die Anzahl der pro Jahr verkauften E-Bikes steigt insgesamt um rund {et_(k)} Stück.']))
    ie = f'{c1} \\cdot x \\leq y + {c2}'
    o['ie'] = ie
    o.update(four('c', f'alle Punkte auf oder oberhalb der Geraden $y = {c1} x - {c2}$',
                  [f'alle Punkte auf oder unterhalb der Geraden $y = {c1} x - {c2}$', f'alle Punkte auf oder oberhalb der Geraden $y = {c1} x + {c2}$',
                   f'alle Punkte auf oder unterhalb der Geraden $y = -{c1} x + {c2}$', f'alle Punkte auf oder oberhalb der Geraden $y = \\frac{{x}}{{{c1}}} - {c2}$']))
    f = R.choice([10, 15, 20])
    o.update(g=f'{ga} x + {gb} y = {gc}', ea=ga * f, eb=gb * f)
    o.update(four('e', f'Die Niveaulinien der Zielfunktion sind parallel zur Randgeraden (gleiche Steigung $-\\frac{{{ga}}}{{{gb}}}$); alle Punkte dieser Randstrecke liefern denselben maximalen Erlös.',
                  ['Der Lösungsbereich ist nicht beschränkt, daher gibt es kein Maximum.', 'Die Zielfunktion hat zwei Variablen, daher gibt es immer mehrere Lösungen.',
                   f'Die Niveaulinien der Zielfunktion stehen normal auf die Randgerade, daher ist jeder Eckpunkt optimal.', 'Der Erlös ist in allen Punkten des Lösungsbereichs gleich groß.']))
    V.append(o)
T.write(V)
