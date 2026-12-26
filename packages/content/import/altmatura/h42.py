"""Altmatura BHS – Teil B 2018-PT1, Teile ohne SRDP-Gegenstück: Würfel BAfEP (a, b1), Wiener Öffis BAfEP (a, b3), Bewegung eines Bootes HTL (a–c)."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, linreg

seed(32142)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def frs(f):
    return f'\\frac{{{f.numerator}}}{{{f.denominator}}}'


# ---------------------------------------------------------------- Würfel (BAfEP)
T = Alt('bhs-2018-PT1-B-BAFEP-würfel', 'wuerfel-augensumme-gewinnwahrscheinlichkeit-treppe-rekursiv', 'Würfel: Augensummen zweier Würfel, faires Spiel und rekursive Würfeltreppe',
        ['teil b', 'laplace', 'augensumme', 'wahrscheinlichkeitsverteilung', 'rekursiv'], grade=11, diff=2, mins=15)
T.context = 'Es werden 2 faire Spielwürfel mit den Augenzahlen 1 bis 6 gleichzeitig geworfen, und es wird die Augensumme bestimmt.'
T.mc('a1', ['B-BAFEP 5.2', 'A5 5.1'], 'Wie groß ist die Wahrscheinlichkeit für die Augensumme [[o.s]]?', 'Günstige Paare abzählen; es gibt 36 gleich wahrscheinliche Paare.', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 5.2', 'A5 5.1'], 'Spielvorschlag: Man gewinnt entweder (1) bei einer Augensumme von [[o.set]] oder (2) bei allen übrigen Augensummen. Welche Möglichkeit hat die höhere Gewinnwahrscheinlichkeit?',
     'Wahrscheinlichkeiten der Augensummen der Menge addieren.', '[[o.a2A]]')
T.mc('b', 'B-BAFEP 3.2', 'Mit Würfeln wird eine Treppe gebaut: In der obersten (1.) Ebene liegen [[o.d]] Würfel, in jeder Ebene darunter jeweils [[o.d]] Würfel mehr. Welches rekursive Bildungsgesetz beschreibt die Anzahl $a_n$ der Würfel in der $n$-ten Ebene?',
     'Differenz zweier aufeinanderfolgender Ebenen', '[[o.bA]]')
V = []
P = {s: Fr(6 - abs(s - 7), 36) for s in range(2, 13)}
sets = [(5, 6, 7, 8), (6, 7, 8), (4, 5, 6, 7), (6, 7, 8, 9), (5, 7, 9), (2, 3, 7, 11, 12), (7, 8, 9, 10), (3, 6, 9, 12), (4, 6, 8, 10)]
for s, st, d in grid(list(range(2, 13)), sets, [3, 2, 4]):
    o = dict(s=s, set=', '.join(map(str, st[:-1])) + f' oder {st[-1]}', d=d)
    f = lambda x: f'${frs(x)}$'
    o.update(four('a1', f(P[s]), [f(Fr(1, 11)), f(Fr(1, 36)), f(Fr(abs(s - 7) + 1, 36)) if s != 7 else f(Fr(1, 12)), f(Fr(s - 1, 36)) if s - 1 != 6 - abs(s - 7) else f(Fr(s, 36)), f(Fr(1, 6))]))
    p1 = sum(P[x] for x in st)
    if p1 == Fr(1, 2):
        continue
    better = 'Möglichkeit (1)' if p1 > Fr(1, 2) else 'Möglichkeit (2)'
    worse = 'Möglichkeit (2)' if p1 > Fr(1, 2) else 'Möglichkeit (1)'
    hi, lo = max(p1, 1 - p1), min(p1, 1 - p1)
    o.update(four('a2', f'{better}, denn ihre Gewinnwahrscheinlichkeit ist ${frs(hi)}$ (gegenüber ${frs(lo)}$).',
                  [f'{worse}, denn ihre Gewinnwahrscheinlichkeit ist ${frs(hi)}$ (gegenüber ${frs(lo)}$).', 'Beide Möglichkeiten sind gleich wahrscheinlich.',
                   f'Möglichkeit (2), denn sie umfasst {11 - len(st)} der 11 Augensummen.' if len(st) < 6 else f'Möglichkeit (1), denn sie umfasst {len(st)} der 11 Augensummen.',
                   f'{better}, denn ihre Gewinnwahrscheinlichkeit ist ${frs(Fr(round(hi * 11), 11))}$.' if Fr(round(hi * 11), 11) != hi else f'{worse}, denn ihre Gewinnwahrscheinlichkeit ist $\\frac{{1}}{{2}}$.']))
    r = lambda a, b: f'$a_{{n+1}} = {a} \\text{{ mit }} a_1 = {b}$'
    o.update(four('b', r(f'a_n + {d}', d), [r(f'a_n \\cdot {d}', d), r(f'a_n + {d}', 1), r(f'a_n + {d} \\cdot n', d), r(f'{d} \\cdot n', d)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wiener Öffis (BAfEP)
T = Alt('bhs-2018-PT1-B-BAFEP-wiener öffis', 'wiener-oeffis-relative-aenderung-regression-prognose-haltestellen', 'Wiener Öffis: relative Änderung, lineare Regression der Fahrgastzahlen und Haltestellen',
        ['teil b', 'relative-aenderung', 'lineare-regression', 'prognose', 'laplace'], grade=11, diff=2, mins=20)
T.context = 'Die Fahrgastzahl eines städtischen Verkehrsbetriebs (in Millionen pro Jahr) entwickelte sich so: [[o.tab]].'
T.mc('a1', 'A1 1.4', 'Was gibt das Ergebnis der Berechnung $\\frac{[[o.y3]] - [[o.y0]]}{[[o.y0]]} \\approx [[o.rel]]$ an?', 'Absolute Änderung im Verhältnis zum Ausgangswert', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 5.1', 'A3 3.3'], 'Die Fahrgastzahl soll durch eine lineare Regressionsfunktion $f$ beschrieben werden ($t$ in Jahren, $t = 0$ für das Jahr [[o.j0]]). Welche Gleichung hat $f$, und welche Prognose liefert sie für das Jahr [[o.jp]]?',
     'Lineare Regression mit Technologie; dann $t = [[o.tp]]$ einsetzen.', '[[o.a2A]]')
T.mc('b', ['B-BAFEP 1.1', 'A5 5.1'], 'In einem Ausschnitt des U-Bahn-Netzes liegen [[o.n]] verschiedene Haltestellen; [[o.m]] davon liegen an mehr als einer Linie. Eine Haltestelle wird zufällig ausgewählt. Wie groß ist die Wahrscheinlichkeit, dass sie an mehr als einer Linie liegt?',
     'Laplace: günstige durch mögliche Fälle', '[[o.bA]]')
V = []
for base, (step, (n, m)) in grid([722.4, 650.0, 810.5, 540.2, 905.8], [(3, (13, 3)), (3, (12, 4)), (2, (15, 3)), (4, (14, 5)), (3, (11, 2)), (2, (16, 4))]):
    j0 = R.choice([2002, 2004, 2006])
    xs = [0, step, 2 * step, 3 * step]
    ys = [base]
    for i in range(3):
        ys.append(round(ys[-1] * (1 + R.uniform(0.02, 0.06) * step / 3), 1))
    jp = j0 + 3 * step + R.choice([4, 6, 7])
    k, d = linreg(xs, ys)
    o = dict(tab='; '.join(f'{j0 + x}: {de(y)}' for x, y in zip(xs, ys)), y0=dm(ys[0]), y3=dm(ys[3]), rel=dm(round((ys[3] - ys[0]) / ys[0], 2)), j0=j0, jp=jp, tp=jp - j0, n=n, m=m)
    o['tab'] = '; '.join(f'{j0 + x}: ${dm(y)}$' for x, y in zip(xs, ys))
    rp = round((ys[3] - ys[0]) / ys[0] * 100)
    o.update(four('a1', f'Die Fahrgastzahl ist von {j0} bis {j0 + 3 * step} um rund {rp} % gestiegen.',
                  [f'Die Fahrgastzahl ist von {j0} bis {j0 + 3 * step} um rund {rp} Millionen gestiegen.', f'Die Fahrgastzahl ist von {j0} bis {j0 + 3 * step} jährlich um rund {rp} % gestiegen.',
                   f'Die Fahrgastzahl ist im Jahr {j0 + 3 * step} rund {rp}-mal so groß wie {j0}.', f'Die Fahrgastzahl ist von {j0} bis {j0 + 3 * step} um rund {rp} % gesunken.']))
    pr = lambda kk, dd, t: f'$f(t) = {dm(round(kk, 2))} \\cdot t + {dm(round(dd, 1))}$; Prognose rund ${dm(round(kk * t + dd, 1))}$ Mio.'
    tp = jp - j0
    o.update(four('a2', pr(k, d, tp), [pr(k, d, tp - 1), pr(k, d, tp + 3), pr(k * 1.5, d - 10, tp), pr(k * step, d, tp)]))
    f = lambda x: f'${frs(x)} \\approx {dm(round(float(x), 3))}$'
    o.update(four('b', f(Fr(m, n)), [f(Fr(m, n - m)), f(Fr(n - m, n)), f(Fr(1, m)), f(Fr(m + 1, n)), f(Fr(m - 1, n))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bewegung eines Bootes (HTL)
T = Alt('bhs-2018-PT1-B-HTL-bewegung eines bootes', 'boot-differenzialgleichung-exponentielle-ausgleichsfunktion-asymptote', 'Bewegung eines Bootes: Differenzialgleichung, exponentielle Ausgleichsfunktion und Asymptote',
        ['teil b', 'differenzialgleichung', 'exponentielle-regression', 'asymptote', 'exponentialfunktion'], grade=13, diff=3, mins=25)
T.context = 'Die Bewegung eines Bootes ohne Antrieb wird durch die Differenzialgleichung $m \\cdot \\frac{dv}{dt} = -k \\cdot v$ beschrieben ($m$ … Masse, $v > 0$ … Geschwindigkeit, $k > 0$ … Konstante, $t$ … Zeit).'
T.mc('a1', ['B-HTL 4.4', 'A4 4.3'], 'Mit welcher Argumentation folgt aus der Differenzialgleichung, dass die Geschwindigkeit mit zunehmender Zeit abnimmt?', 'Vorzeichen von $\\frac{dv}{dt}$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.6', 'A4 4.4'], 'Welche Funktion ist die allgemeine Lösung der Differenzialgleichung (für $m = [[o.m]]$ kg und $k = [[o.k]]$ kg/s)?', 'Trennen der Variablen: $\\frac{dv}{v} = -\\frac{k}{m}\\,dt$', '[[o.a2A]]')
T.mc('b', ['B-HTL 4.1', 'A3 3.3'], 'Nach dem Lösen des Schleppseils wurde gemessen (Zeit in s | Geschwindigkeit in m/s): [[o.tab]]. Welche exponentielle Ausgleichsfunktion ergibt sich, und welchen Schätzwert liefert sie für $t = [[o.te]]$ s?',
     'Exponentielle Regression mit Technologie', '[[o.bA]]')
T.mc('c', ['B-HTL 4.1', 'A3 3.4'], 'Ein anderes Motorboot hat die Geschwindigkeit $v_{MB}(t) = a + b \\cdot \\left(e^{-[[o.r]] t} - e^{-t}\\right)$ mit positiven Konstanten $a$, $b$. Warum ist die Gerade $v = a$ eine Asymptote?',
     'Grenzwert für $t \\to \\infty$', '[[o.cA]]')
V = []
for (m, k), (v0, q), r, te in grid([(200, 40), (150, 25), (300, 45), (120, 30), (250, 20)], [(10.5, 0.86), (9, 0.85), (12, 0.88), (8, 0.83)], [0.1, 0.2, 0.05], [5, 6, 7, 12]):
    ts = [3, 9, 15, 21]
    vs = [round(v0 * q ** t * R.uniform(0.95, 1.05), 1) for t in ts]
    kk, dd = linreg(ts, [math.log(v) for v in vs])
    a_, b_ = math.exp(dd), math.exp(kk)
    o = dict(m=m, k=k, r=dm(r), te=te, tab='; '.join(f'$({t} \\mid {dm(v)})$' for t, v in zip(ts, vs)))
    o.update(four('a1', 'Wegen $\\frac{dv}{dt} = -\\frac{k}{m} \\cdot v < 0$ (da $k, m, v > 0$) ist $v$ streng monoton fallend.',
                  ['Wegen $\\frac{dv}{dt} = \\frac{k}{m} \\cdot v > 0$ ist $v$ streng monoton fallend.', 'Weil $v > 0$ ist, muss $v$ mit der Zeit abnehmen.',
                   'Wegen $\\frac{dv}{dt} = -k \\cdot v \\cdot m < 0$ ist $v$ streng monoton fallend.', 'Weil $m$ konstant ist, ist auch $\\frac{dv}{dt}$ konstant und negativ.']))
    c = k / m
    sol = lambda e: f'$v(t) = C \\cdot e^{{{e}}}$ mit $C \\in \\mathbb{{R}}$'
    o.update(four('a2', sol(f'-{dm(round(c, 4))} t'), [sol(f'{dm(round(c, 4))} t'), sol(f'-{dm(round(m / k, 4))} t'), f'$v(t) = C - {dm(round(c, 4))} t$ mit $C \\in \\mathbb{{R}}$', sol(f'-{k} t')]))
    fx = lambda a, b, t: f'$v(t) = {dm(round(a, 2))} \\cdot {dm(round(b, 4))}^t$; $v({te}) \\approx {dm(round(a * b ** t, 2))}$ m/s'
    o.update(four('b', fx(a_, b_, te), [fx(a_, 1 / b_, te), fx(a_ * b_, b_, te), fx(vs[0], b_, te), fx(a_, b_ ** 2, te)]))
    o.update(four('c', 'Für $t \\to \\infty$ gehen $e^{-' + dm(r) + ' t}$ und $e^{-t}$ gegen 0, also geht $v_{MB}(t)$ gegen $a$.',
                  ['Für $t = 0$ gilt $v_{MB}(0) = a$.', 'Für $t \\to \\infty$ geht $e^{-t}$ gegen 1, also geht $v_{MB}(t)$ gegen $a + b$.',
                   'Weil $b$ positiv ist, liegt der Graph immer unterhalb von $v = a$.', 'Für $t \\to \\infty$ geht $v_{MB}(t)$ gegen $b$, weil sich die beiden Exponentialterme aufheben.']))
    V.append(o)
T.write(V)
