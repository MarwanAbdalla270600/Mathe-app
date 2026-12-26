"""Altmatura BHS – Teil A ohne SRDP-Gegenstück: Produktion von Rucksäcken, Leistung einer Solaranlage (2015-PT2, BAfEP/HAK/HTL),
Am Fluss (2016-PT1), Münzen (2018-PT3), Mathematik-Olympiade (2019-PT2). Grafikteile werden durch Zahlenangaben ersetzt."""
import math, statistics, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, r0, r1, r2, r3, r4

seed(41212)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bcdf(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def fr(q):
    q = Fr(q)
    return str(q.numerator) if q.denominator == 1 else f'\\frac{{{q.numerator}}}{{{q.denominator}}}'


# ---------------------------------------------------------------- Produktion von Rucksäcken (2015-PT2)
T = Alt('bhs-2015-PT2-A-produktion von rucksäcken', 'rucksaecke-unabhaengige-fehler-gegenereignis-binomial', 'Produktion von Rucksäcken: unabhängige Fehlerarten, Gegenereignis und Binomialverteilung',
        ['teil a', 'unabhaengigkeit', 'gegenwahrscheinlichkeit', 'binomialverteilung'], grade=11, diff=2, schools=['BAFEP', 'HAK', 'HTL'])
T.context = 'Bei der Produktion von Rucksäcken treten 3 Fehlerarten unabhängig voneinander auf: Nahtfehler mit [[o.a]] %, Reißverschlussdefekt mit [[o.b]] % und Farbfehler mit [[o.c]] %.'
T.mc('a1', 'A5 5.4', 'Ein Rucksack wird zufällig ausgewählt. Welches Ereignis hat die Wahrscheinlichkeit $P(E) = [[o.expr]]$?',
     'Jeder Faktor gehört zu einer Fehlerart: $p$ heißt „Fehler tritt auf“, $1 - p$ heißt „Fehler tritt nicht auf“.', '[[o.a1A]]')
T.mc('b1', 'A5 5.4', 'Wie groß ist die Wahrscheinlichkeit, dass ein zufällig ausgewählter Rucksack mindestens 1 der 3 Fehlerarten aufweist?',
     'Gegenereignis: kein Fehler, $(1 - p_1)(1 - p_2)(1 - p_3)$.', '[[o.b1A]]')
T.mc('c1', 'A5 5.5', 'Wie groß ist die Wahrscheinlichkeit, dass in einer Zufallsstichprobe von [[o.n]] Rucksäcken weniger als [[o.k]] einen [[o.ft]] haben?',
     'Binomialverteilung; „weniger als [[o.k]]“ heißt $X \\leq [[o.km]]$.', '[[o.c1A]]')
V = []
for (a, b, c), which, (n, k), ft in grid([(2, 3, 1), (1.5, 2.5, 4), (3, 1, 2), (2.5, 4, 1.5), (1, 2, 3)], ['N', 'R', 'F', 'NR'], [(100, 3), (80, 2), (150, 4), (60, 2)], ['R', 'N', 'F']):
    p = {'N': a, 'R': b, 'F': c}
    nm = {'N': 'Nahtfehler', 'R': 'Reißverschlussdefekt', 'F': 'Farbfehler'}
    pd = {x: dm(p[x] / 100) for x in p}
    qd = {x: dm(round(1 - p[x] / 100, 4)) for x in p}
    if which == 'NR':
        expr = f'{pd["N"]} \\cdot {pd["R"]} \\cdot {qd["F"]}'
        ok = 'Der Rucksack hat einen Nahtfehler und einen Reißverschlussdefekt, aber keinen Farbfehler.'
    else:
        others = [x for x in 'NRF' if x != which]
        expr = f'{pd[which]} \\cdot {qd[others[0]]} \\cdot {qd[others[1]]}'
        ok = f'Der Rucksack hat nur einen {nm[which]} (und keine der beiden anderen Fehlerarten).'
    wr = [f'Der Rucksack hat mindestens einen {nm[which if which != "NR" else "N"]}.', 'Der Rucksack hat genau einen der drei Fehler.', 'Der Rucksack hat keinen Fehler.', 'Der Rucksack hat alle drei Fehler.',
          'Der Rucksack hat einen Nahtfehler und einen Reißverschlussdefekt, aber keinen Farbfehler.' if which != 'NR' else 'Der Rucksack hat nur einen Nahtfehler (und keine der beiden anderen Fehlerarten).']
    none = (1 - a / 100) * (1 - b / 100) * (1 - c / 100)
    pp = p[ft] / 100
    o = dict(a=de(a), b=de(b), c=de(c), expr=expr, n=n, k=k, km=k - 1, ft=nm[ft])
    o.update(four('a1', ok, wr))
    o.update(four('b1', f'$\\approx {r4(1 - none)}$', [f'$\\approx {r4((a + b + c) / 100)}$' if abs((a + b + c) / 100 - (1 - none)) > 5e-5 else f'$\\approx {r4(none)}$', f'$\\approx {r4(none)}$', f'$\\approx {r4(1 - (1 - a / 100) * (1 - b / 100))}$', f'$\\approx {r4(max(a, b, c) / 100)}$']))
    o.update(four('c1', f'$\\approx {r4(bcdf(n, pp, k - 1))}$', [f'$\\approx {r4(bcdf(n, pp, k))}$', f'$\\approx {r4(1 - bcdf(n, pp, k - 1))}$', f'$\\approx {r4(math.comb(n, k - 1) * pp ** (k - 1) * (1 - pp) ** (n - k + 1))}$', f'$\\approx {r4(bcdf(n, pp, k - 2))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Leistung einer Solaranlage (2015-PT2)
T = Alt('bhs-2015-PT2-A-leistung einer solaranlage', 'solaranlage-polynom-maximum-parameter-energie-integral', 'Leistung einer Solaranlage: Parameter aus Maximum, Energie als Integral und Wendestellen',
        ['teil a', 'polynomfunktion', 'extremstelle', 'integral', 'wendestelle'], grade=12, diff=3, schools=['BAFEP', 'HAK', 'HTL'])
T.context = 'Die Leistung einer Solaranlage wird durch Polynomfunktionen beschrieben ($t$ in h, $t = 0$ entspricht 7 Uhr; $P(t)$ in kW).'
T.mc('a1', ['A4 4.4', 'A2 2.4'], 'Es gilt $P(t) = [[o.c4]] \\cdot t^4 - [[o.c3]] \\cdot t^3 + a \\cdot t^2$ mit $0 \\leq t \\leq 12$. Die Leistung ist um [[o.uhr]] Uhr am höchsten. Wie groß ist $a$?',
     '$P\'(t_{\\max}) = 0$ mit $t_{\\max} = [[o.tm]]$ ansetzen und nach $a$ lösen.', '[[o.a1A]]')
T.mc('b1', ['A4 4.5', 'A4 4.8'], 'Eine andere Anlage wird von 7 Uhr bis 19 Uhr betrieben; $P(t) = [[o.d4]] \\cdot t^4 - [[o.d3]] \\cdot t^3 + [[o.d2]] \\cdot t^2 + [[o.d0]]$ mit $0 \\leq t \\leq 12$. Wie viel Energie liefert sie an diesem Tag?',
     'Energie = $\\int_0^{12} P(t)\\,\\mathrm{d}t$ (in kWh).', '[[o.b1A]]')
T.mc('c1', 'A4 4.4', 'Warum hat jede Polynomfunktion 3. Grades genau eine Wendestelle?',
     'Die 2. Ableitung einer Polynomfunktion 3. Grades ist linear und nicht konstant.', '[[o.c1A]]')
V = []
for (c4, c3, tm), (d4, d3, d2, d0) in grid([(Fr(7, 648), Fr(7, 27), 6), (Fr(1, 96), Fr(1, 4), 5), (Fr(1, 120), Fr(1, 5), 6), (Fr(1, 64), Fr(1, 3), 7), (Fr(1, 150), Fr(1, 6), 5)],
                                           [(0.007, 0.165, 0.972, 1.221), (0.006, 0.15, 0.95, 1.1), (0.008, 0.18, 1.02, 0.9), (0.005, 0.13, 0.86, 1.3), (0.0065, 0.16, 0.99, 1.0)]):
    a = (3 * c3 * tm - 4 * c4 * tm * tm) / 2
    E = d4 * 12 ** 5 / 5 - d3 * 12 ** 4 / 4 + d2 * 12 ** 3 / 3 + d0 * 12
    o = dict(c4=fr(c4), c3=fr(c3), tm=tm, uhr=7 + tm, d4=dm(d4), d3=dm(d3), d2=dm(d2), d0=dm(d0))
    if a <= 0:
        continue
    o.update(four('a1', f'$a = {fr(a)} \\approx {r4(float(a))}$', [f'$a = {fr((3 * c3 * (tm + 7) - 4 * c4 * (tm + 7) ** 2) / 2)} \\approx {r4(float((3 * c3 * (tm + 7) - 4 * c4 * (tm + 7) ** 2) / 2))}$',
                                                                  f'$a = {fr(3 * c3 * tm - 4 * c4 * tm * tm)} \\approx {r4(float(3 * c3 * tm - 4 * c4 * tm * tm))}$', f'$a = {fr(c3 * tm - c4 * tm * tm)} \\approx {r4(float(c3 * tm - c4 * tm * tm))}$',
                                                                  f'$a = {fr((6 * c3 * tm - 12 * c4 * tm * tm) / 2)} \\approx {r4(float((6 * c3 * tm - 12 * c4 * tm * tm) / 2))}$']))
    o.update(four('b1', f'rund {de(round(E, 1))} kWh', [f'rund {de(round(E / 12, 2))} kWh', f'rund {de(round(d4 * 12 ** 4 - d3 * 12 ** 3 + d2 * 144 + d0, 1))} kWh', f'rund {de(round(E - d0 * 12, 1))} kWh', f'rund {de(round(E * 2, 1))} kWh']))
    o.update(four('c1', '$f\'\'$ ist eine lineare Funktion mit Steigung $\\neq 0$; sie hat genau eine Nullstelle, an der sie das Vorzeichen wechselt.', [
        '$f\'$ ist eine quadratische Funktion und hat daher genau eine Nullstelle.', 'Jede Polynomfunktion 3. Grades hat genau zwei Extremstellen, dazwischen liegt eine Wendestelle.', '$f\'\'\'$ ist konstant 0.', 'Der Graph ist punktsymmetrisch zum Ursprung.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Am Fluss (2016-PT1)
T = Alt('bhs-2016-PT1-A-am fluss', 'am-fluss-querschnitt-wendestelle-ballon-hoehenwinkel', 'Am Fluss: stärkster Anstieg des Querschnitts und aufsteigender Ballon',
        ['teil a', 'polynomfunktion', 'wendestelle', 'trigonometrie', 'hoehenwinkel'], grade=11, diff=2)
T.context = 'An einem künstlichen Flusslauf werden Querschnitt und Umgebung vermessen ($x$, $f(x)$ in m).'
T.mc('a1', 'A4 4.4', 'Das Querschnittsprofil wird durch $f(x) = -[[o.a]] \\cdot x^3 + [[o.b]] \\cdot x^2$ mit $[[o.lo]] \\leq x \\leq [[o.hi]]$ beschrieben. An welcher Stelle steigt das Profil auf der Ostseite ($x > 0$) am stärksten an?',
     'Stärkster Anstieg: Maximum von $f\'$, also Nullstelle von $f\'\'$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Ein Ballon steigt von einem Punkt $A$ senkrecht auf. Vom Punkt $B$ in [[o.d]] m Entfernung sieht man ihn zuerst unter dem Höhenwinkel $\\alpha = [[o.al]]°$ (Position $C$), später unter $\\beta = [[o.be]]°$ (Position $D$). Wie groß ist die Strecke $\\overline{CD}$?',
     'Höhen $d \\cdot \\tan(\\alpha)$ und $d \\cdot \\tan(\\beta)$; Differenz bilden.', '[[o.b1A]]')
V = []
for (a, b, lo, hi), (d, al, be) in grid([(Fr(1, 8), Fr(3, 4), -2, 4), (Fr(1, 6), Fr(1, 1), -2, 5), (Fr(1, 4), Fr(3, 2), -1, 5), (Fr(1, 10), Fr(3, 5), -2, 5), (Fr(1, 12), Fr(1, 2), -2, 5)], [(100, 30, 40), (80, 25, 45), (120, 20, 35), (150, 15, 30), (90, 35, 50)]):
    xw = b / (3 * a)
    cd = d * (math.tan(math.radians(be)) - math.tan(math.radians(al)))
    o = dict(a=fr(a), b=fr(b), lo=lo, hi=hi, d=d, al=al, be=be)
    o.update(four('a1', f'bei $x = {fr(xw)}$ m', [f'bei $x = {fr(2 * b / (3 * a))}$ m', f'bei $x = {fr(b / a)}$ m' if b / a != 2 * b / (3 * a) else 'bei $x = 0$ m', f'bei $x = {hi}$ m' if hi != xw else 'bei $x = 1$ m', 'bei $x = 0$ m']))
    o.update(four('b1', f'rund {de(round(cd, 2))} m', [f'rund {de(round(d * math.tan(math.radians(be - al)), 2))} m', f'rund {de(round(d * (math.sin(math.radians(be)) - math.sin(math.radians(al))), 2))} m', f'rund {de(round(d * math.tan(math.radians(be)), 2))} m', f'rund {de(round(d / math.tan(math.radians(al)) - d / math.tan(math.radians(be)), 2))} m']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Münzen (2018-PT3)
T = Alt('bhs-2018-PT3-A-münzen', 'muenzen-ziehen-gesamtwert-binomial-mindestanzahl', 'Münzen: Ziehen aus zwei Schachteln, Binomialverteilung und Anzahl der Würfe',
        ['teil a', 'baumdiagramm', 'binomialverteilung', 'gegenwahrscheinlichkeit'], grade=11, diff=2)
T.context = 'Zwei Personen spielen mit fairen Münzen; „Kopf“ und „Zahl“ treten jeweils mit Wahrscheinlichkeit 0,5 auf.'
T.mc('a1', 'A5 5.4', '[[o.s]] hat eine Schachtel mit [[o.s1]] Ein-Euro- und [[o.s2]] Zwei-Euro-Münzen, [[o.m]] eine mit [[o.m1]] Ein-Euro- und [[o.m2]] Zwei-Euro-Münzen. Beide ziehen zufällig je 1 Münze. Mit welcher Wahrscheinlichkeit ergibt sich ein Gesamtwert von € 3?',
     '€ 3 = € 1 + € 2 oder € 2 + € 1; beide Pfade addieren.', '[[o.a1A]]')
T.mc('b1', 'A5 5.5', 'Eine Münze wird [[o.n]]-mal geworfen. Mit welcher Wahrscheinlichkeit erhält man mindestens [[o.k]]-mal „Zahl“?',
     '$P(X \\geq [[o.k]]) = 1 - P(X \\leq [[o.km]])$ mit $p = 0{,}5$.', '[[o.b1A]]')
T.mc('c1', ['A5 5.5', 'A2 2.10'], 'Es gilt $P(X \\geq 1) = 1 - 0{,}5^n = [[o.P]]$ ($X$ … Anzahl der Würfe mit „Zahl“). Wie groß ist $n$, und was bedeutet $n$?',
     '$0{,}5^n = 1 - [[o.P]]$ mit Logarithmus lösen.', '[[o.c1A]]')
V = []
for (s, s1, s2, m, m1, m2), (n, k), nn in grid([('Susi', 3, 5, 'Markus', 2, 3), ('Lea', 4, 2, 'Tim', 3, 3), ('Mia', 2, 6, 'Jan', 4, 1), ('Ana', 5, 3, 'Ben', 1, 4), ('Ida', 3, 3, 'Max', 2, 5)], [(10, 3), (8, 2), (12, 4), (9, 3), (15, 5)], [4, 3, 5, 6, 7]):
    S, M = s1 + s2, m1 + m2
    P3 = Fr(s1, S) * Fr(m2, M) + Fr(s2, S) * Fr(m1, M)
    Pn = 1 - 0.5 ** nn
    o = dict(s=s, s1=s1, s2=s2, m=m, m1=m1, m2=m2, n=n, k=k, km=k - 1, P=dm(round(Pn, 6)))
    o.update(four('a1', f'${fr(P3)} = {dm(round(float(P3), 4))}$', [f'${fr(Fr(s1, S) * Fr(m2, M))} = {dm(round(float(Fr(s1, S) * Fr(m2, M)), 4))}$', f'${fr(Fr(s1 + m2, S + M))} = {dm(round(float(Fr(s1 + m2, S + M)), 4))}$',
                                                                   f'${fr(Fr(s1, S) * Fr(m1, M) + Fr(s2, S) * Fr(m2, M))} = {dm(round(float(Fr(s1, S) * Fr(m1, M) + Fr(s2, S) * Fr(m2, M)), 4))}$', f'${fr(Fr(s2, S) * Fr(m1, M))} = {dm(round(float(Fr(s2, S) * Fr(m1, M)), 4))}$']))
    o.update(four('b1', f'$\\approx {r4(1 - bcdf(n, 0.5, k - 1))}$', [f'$\\approx {r4(1 - bcdf(n, 0.5, k))}$', f'$\\approx {r4(bcdf(n, 0.5, k - 1))}$', f'$\\approx {r4(math.comb(n, k) * 0.5 ** n)}$', f'$\\approx {r4(bcdf(n, 0.5, k))}$']))
    o.update(four('c1', f'$n = {nn}$; Anzahl der Münzwürfe', [f'$n = {nn}$; Anzahl der Würfe mit „Zahl“', f'$n = {nn - 1}$; Anzahl der Münzwürfe', f'$n = {nn + 1}$; Anzahl der Münzwürfe', f'$n = {2 ** nn}$; Anzahl der möglichen Ausgänge']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Mathematik-Olympiade (2019-PT2)
T = Alt('bhs-2019-PT2-A-mathematik olympiade', 'mathematik-olympiade-boxplots-vergleich-varianzformel', 'Mathematik-Olympiade: Boxplots vergleichen und Varianzformel lesen',
        ['teil a', 'boxplot', 'quartile', 'varianz', 'standardabweichung'], grade=11, diff=2)
T.context = 'Bei der Mathematik-Olympiade kann man im ersten Teil maximal 32 Punkte erreichen.'
T.mc('a1', 'A5 5.2', 'Kennzahlen der erreichten Punkte: [[o.y1]] – Minimum [[o.a0]], $q_1$ = [[o.a1]], Median [[o.a2]], $q_3$ = [[o.a3]], Maximum [[o.a4]]; [[o.y2]] – Minimum [[o.b0]], $q_1$ = [[o.b1]], Median [[o.b2]], $q_3$ = [[o.b3]], Maximum [[o.b4]]. Lara erreichte [[o.y1]] [[o.l1]] Punkte und [[o.y2]] [[o.l2]] Punkte. In welchem Jahr war ihr Ergebnis im Vergleich zu den anderen besser, und warum?',
     'Lage von Laras Punkten relativ zu Median und Quartilen des jeweiligen Jahres vergleichen.', '[[o.a1A]]')
T.mc('b1', 'A5 5.2', 'Für die Punkte von [[o.n]] Jugendlichen ergibt sich die Varianz $s^2 = \\frac{1}{[[o.n1]]} \\cdot ([[o.terms]])$. Wie groß sind das arithmetische Mittel und die Standardabweichung $s$?',
     'Der in jeder Klammer abgezogene Wert ist das arithmetische Mittel; $s = \\sqrt{s^2}$.', '[[o.b1A]]')
V = []
boxes = [((6, 21, 27.5, 30, 32), (3, 10, 17, 20, 28), 29, 18), ((8, 18, 24, 28, 32), (4, 9, 14, 19, 30), 26, 20), ((5, 16, 22, 27, 31), (6, 12, 18, 23, 32), 21, 25), ((10, 20, 25, 29, 32), (2, 8, 13, 17, 26), 27, 18), ((4, 15, 21, 26, 32), (5, 11, 16, 21, 29), 22, 22)]
for (A, B, l1, l2), (n, pts), (y1, y2) in grid(boxes, [(8, [16, 22, 21, 30, 4, 11, 9, 15]), (6, [12, 18, 25, 9, 20, 6]), (7, [14, 20, 27, 8, 17, 23, 3]), (5, [10, 22, 18, 26, 14])], [(2014, 2015), (2016, 2017), (2021, 2022)]):
    def rel(x, bx):
        return 0 if x < bx[1] else 1 if x < bx[2] else 2 if x < bx[3] else 3
    r1_, r2_ = rel(l1, A), rel(l2, B)
    if r1_ == r2_:
        continue
    better = y2 if r2_ > r1_ else y1
    worse = y1 if better == y2 else y2
    desc = lambda x, bx, y: (f'{y} lag sie unter dem 1. Quartil' if x < bx[1] else f'{y} lag sie zwischen 1. Quartil und Median' if x < bx[2] else f'{y} lag sie zwischen Median und 3. Quartil' if x < bx[3] else f'{y} lag sie über dem 3. Quartil')
    reason = f'{desc(l1, A, y1)}, {desc(l2, B, y2)}.'
    mean = statistics.mean(pts)
    s = statistics.stdev(pts)
    terms = ' + '.join(f'({p} - {dm(round(mean, 2))})^2' for p in pts)
    o = dict(y1=y1, y2=y2, a0=A[0], a1=A[1], a2=de(A[2]), a3=A[3], a4=A[4], b0=B[0], b1=B[1], b2=de(B[2]), b3=B[3], b4=B[4], l1=l1, l2=l2, n=n, n1=n - 1, terms=terms)
    o.update(four('a1', f'{better}: {reason}', [f'{worse}: {reason}', f'{y1}: Sie hatte {y1} mehr Punkte.' if l1 > l2 else f'{y2}: Sie hatte {y2} mehr Punkte.', f'{better}: In diesem Jahr war die Spannweite kleiner.', f'{worse}: In diesem Jahr war der Median größer.']))
    o.update(four('b1', f'$\\bar{{x}} = {dm(round(mean, 2))}$; $s \\approx {r2(s)}$', [f'$\\bar{{x}} = {dm(round(mean, 2))}$; $s \\approx {r2(s * s)}$', f'$\\bar{{x}} = {dm(round(mean, 2))}$; $s \\approx {r2(statistics.pstdev(pts))}$', f'$\\bar{{x}} = {n - 1}$; $s \\approx {r2(s)}$',
                                                                                     f'$\\bar{{x}} = {dm(round(statistics.median(pts), 2))}$; $s \\approx {r2(s)}$' if statistics.median(pts) != mean else f'$\\bar{{x}} = {dm(round(mean + 1, 2))}$; $s \\approx {r2(s)}$']))
    V.append(o)
T.write(V)
