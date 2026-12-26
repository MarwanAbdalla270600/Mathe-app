"""Altmatura BHS – Teil A 2022-PT1, Teilaufgaben ohne SRDP-Gegenstück: Winterdienst (c1, c2), Papier (a, b, c),
Stand-up-Paddling (a2, b1), Bluthochdruck bei Erwachsenen (a2, b, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42728)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Winterdienst (c1, c2)
T = Alt('bhs-2022-PT1-A-winterdienst', 'winterdienst-salzmenge-exponentialfunktion-zwei-punkte', 'Winterdienst: Exponentialfunktion durch zwei Punkte und Abnahme auf 10 %',
        ['teil a', 'exponentialfunktion', 'logarithmus', 'funktionsgleichung'], grade=11, diff=2)
T.context = ('Auf einer Straße wird Auftausalz gestreut. Die Salzmenge auf der Straße in Prozent der gestreuten Salzmenge nimmt mit der Anzahl der Fahrzeuge exponentiell ab '
             'und wird durch die Funktion $f$ beschrieben ($x$ … Anzahl der Fahrzeuge, $f(x)$ … Salzmenge in %). Der Graph von $f$ verläuft durch die Punkte '
             '$P = (0 \\mid 100)$ und $Q = ([[o.x1]] \\mid [[o.y1]])$.')
T.mc('c1', 'A3 3.3', 'Welche Gleichung beschreibt die Funktion $f$?', 'Ansatz $f(x) = 100 \\cdot a^x$; $a$ aus $f([[o.x1]]) = [[o.y1]]$.', '[[o.c1A]]')
T.mc('c2', 'A3 3.3', 'Nach wie vielen Fahrzeugen ist die Salzmenge auf 10 % der gestreuten Salzmenge gesunken?', 'Löse $f(x) = 10$ mit dem Logarithmus.', '[[o.c2A]]')
V = []
for x1, y1 in grid([300, 400, 500, 600, 250, 350, 450], [40, 45, 50, 55, 60, 65, 70]):
    a = (y1 / 100) ** (1 / x1)
    x10 = math.log(0.1) / math.log(a)
    lin = 90 / ((100 - y1) / x1)
    o = dict(x1=eu(x1, 0), y1=y1)
    A = f'{a:.5f}'.replace('.', '{,}')
    o.update(four('c1', f'$f(x) = 100 \\cdot {A}^x$', [f'$f(x) = {y1} \\cdot {A}^x$', f'$f(x) = 100 - {dm(round((100 - y1) / x1, 4))} \\cdot x$',
                                                         f'$f(x) = 100 \\cdot {dm(round(y1 / 100 / x1, 5))}^x$', f'$f(x) = 100 \\cdot {(f"{1 / a:.5f}").replace(".", "{,}")}^x$']))
    o.update(four('c2', f'nach rund {et(x10, 0)} Fahrzeugen', [f'nach rund {et(lin, 0)} Fahrzeugen', f'nach rund {et(x1 * 0.1 * 100 / y1, 0)} Fahrzeugen',
                                                              f'nach rund {et(x10 / 2, 0)} Fahrzeugen', f'nach rund {et(x10 * 1.5, 0)} Fahrzeugen']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Papier (a, b, c)
T = Alt('bhs-2022-PT1-A-papier', 'papier-standardbrief-produktionsanteil-differenzenquotient', 'Papier: Standardbrief, Produktionsanteile, Energieverbrauch und Differenzenquotient',
        ['teil a', 'einheiten', 'prozent', 'differenzenquotient', 'lineares-modell'], grade=10, diff=1)
T.context = 'Papier wird nach seiner flächenbezogenen Masse (in g/m²) eingeteilt. Ein Blatt im Format A4 misst 210 mm × 297 mm.'
T.mc('a1', 'A1 1.3', 'Ein Brief besteht aus [[o.n]] A4-Blättern Papier mit [[o.g]] g/m² und einem Briefumschlag mit [[o.u]] g. Ein Standardbrief darf höchstens 20 g wiegen. Ist das ein Standardbrief?',
     'Fläche eines Blattes in m² berechnen: $0{,}21 \\cdot 0{,}297$ m².', '[[o.a1A]]')
T.mc('b1', 'A1 1.5', 'Die weltweite Papierproduktion betrug in einem Jahr [[o.W]] Millionen Tonnen. Die vier größten Produzenten stellten [[o.s1]], [[o.s2]], [[o.s3]] und [[o.s4]] Millionen Tonnen her. Wie viel Prozent der weltweiten Produktion entfallen auf diese vier Staaten insgesamt?',
     'Summe der vier Werte durch die Gesamtproduktion.', '[[o.b1A]]')
T.mc('b2', 'A1 1.3', 'Die Herstellung von 1 kg Papier benötigt im Mittel [[o.e]] kWh. Wie groß ist der Energieverbrauch für [[o.s4]] Millionen Tonnen Papier in Gigawattstunden (GWh)?',
     '1 t = 1 000 kg, 1 GWh = 1 000 000 kWh.', '[[o.b2A]]')
T.mc('c1', 'A3 3.2', 'Die Gesamtproduktion eines Landes betrug [[o.p0]] Mio. t im Jahr [[o.j0]], [[o.p1]] Mio. t im Jahr [[o.j1]] und [[o.p2]] Mio. t im Jahr [[o.j2]]. Welche Begründung zeigt, dass ein lineares Modell nicht passt?',
     'Bei einem linearen Modell ist der Differenzenquotient in jedem Zeitintervall gleich.', '[[o.c1A]]')
V = []
for (n, g, u), (W, s), e, (j0, j1, j2, p0, p1, p2) in grid([(3, 80, 4), (4, 70, 3), (3, 90, 5), (4, 60, 5), (2, 120, 6), (5, 50, 4), (3, 100, 3)],
                                                         [(412, (109, 69, 25, 22)), (420, (112, 67, 24, 21)), (400, (104, 70, 26, 23)), (430, (117, 66, 23, 22))],
                                                         [2.5, 2.8, 3, 2.2],
                                                         [(1990, 2000, 2012, 2.93, 4.39, 5.00), (1995, 2005, 2015, 3.6, 4.95, 5.0), (1990, 2002, 2014, 2.9, 4.6, 4.9), (1992, 2004, 2016, 3.1, 4.3, 5.1)]):
    m = n * g * 0.21 * 0.297 + u
    if abs(m - 20) < 0.3:
        continue
    ok = m <= 20
    tm = lambda yes, x: f'{"Ja" if yes else "Nein"}, der Brief wiegt rund {de(round(x, 1))} g.'
    S = sum(s)
    E = s[3] * 1e9 * e / 1e6
    k1, k2 = (p1 - p0) / (j1 - j0), (p2 - p1) / (j2 - j1)
    o = dict(n=n, g=g, u=u, W=W, s1=s[0], s2=s[1], s3=s[2], s4=s[3], e=de(e), j0=j0, j1=j1, j2=j2, p0=de(p0), p1=de(p1), p2=de(p2))
    o.update(four('a1', tm(ok, m), [tm(not ok, m), tm(n * g * 0.21 * 0.297 <= 20, n * g * 0.21 * 0.297), tm(n * g * 0.0624 + u <= 20, n * g * 0.0624 + u), tm(True, g * 0.21 * 0.297 + u)]))
    o.update(four('b1', f'rund {de(round(S / W * 100, 1))} %', [f'rund {de(round(s[0] / W * 100, 1))} %', f'rund {de(round(W / S, 2))} %', f'rund {de(round((W - S) / W * 100, 1))} %', f'rund {de(round(S / (W + S) * 100, 1))} %']))
    o.update(four('b2', f'{et(E, 0)} GWh', [f'{et(E / 1000, 0)} GWh', f'{et(E * 1000, 0)} GWh', f'{et(s[3] * e, 1)} GWh', f'{et(E / e, 0)} GWh']))
    dq = lambda x: dm(round(x, 3))
    o.update(four('c1', f'Die Differenzenquotienten ${dq(k1)}$ und ${dq(k2)}$ (Mio. t pro Jahr) in den beiden Zeiträumen sind verschieden.',
                  [f'Die absoluten Zunahmen ${dm(round(p1 - p0, 2))}$ und ${dm(round(p2 - p1, 2))}$ Mio. t sind verschieden.',
                   f'Der Differenzenquotient ${dq((p2 - p0) / (j2 - j0))}$ im gesamten Zeitraum ist positiv.',
                   f'Die Produktion nimmt in jedem Zeitraum zu, also ist ${dq(k1)} = {dq(k2)}$.',
                   f'Die relativen Zunahmen in den beiden Zeiträumen sind gleich groß.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Stand-up-Paddling (a2, b1)
T = Alt('bhs-2022-PT1-A-stand up paddling', 'sup-board-maximale-breite-trainingsstrecke-gleichungssystem', 'Stand-up-Paddling: maximale Breite eines Boards und Gleichungssystem für eine Trainingsstrecke',
        ['teil a', 'extremwert', 'polynomfunktion', 'gleichungssystem'], grade=11, diff=2)
T.context = 'Stand-up-Paddling ist eine Wassersportart, bei der man aufrecht auf einem Board steht und paddelt.'
T.mc('a1', 'A4 4.5', 'Ein Board-Entwurf ist symmetrisch bezüglich der $x$-Achse; die obere Randlinie ist $f(x) = -[[o.a]] x^3 + [[o.b]] x^2 + [[o.c]] x + [[o.d]]$ mit $0 \\leq x \\leq [[o.L]]$ ($x$, $f(x)$ in m). Wie groß ist die maximale Breite des Boards?',
     'Maximum von $f$ über $f\'(x) = 0$; die Breite ist $2 \\cdot f_{\\max}$.', '[[o.a1A]]')
T.mc('b1', 'A3 3.3', 'Eine Trainingsstrecke wird durch $p(x) = a x^3 + b x^2 + c x + d$ beschrieben. Die Punkte $H = ([[o.hx]] \\mid [[o.hy]])$ und $T = ([[o.tx]] \\mid [[o.ty]])$ sind Extrempunkte des Graphen. Welches Gleichungssystem liefert die Koeffizienten?',
     'Jeder Extrempunkt liefert zwei Bedingungen: Punkt liegt auf dem Graphen, Ableitung ist dort null.', '[[o.b1A]]')
V = []
for (a, b, c, d, L), (hx, hy, tx, ty) in grid([(0.0125, 0.02, 0.07, 0.2, 4), (0.01, 0.02, 0.06, 0.18, 4), (0.015, 0.03, 0.05, 0.22, 4), (0.012, 0.015, 0.08, 0.2, 4), (0.02, 0.04, 0.04, 0.19, 3.5), (0.01, 0.01, 0.09, 0.21, 4)],
                                             [(25, 200, 70, 60), (20, 180, 65, 50), (30, 220, 75, 70), (25, 160, 60, 40), (15, 150, 55, 30)]):
    # f'(x) = -3a x^2 + 2b x + c = 0
    xm = (2 * b + math.sqrt(4 * b * b + 12 * a * c)) / (6 * a)
    f = lambda x: -a * x ** 3 + b * x ** 2 + c * x + d
    fm = f(xm)
    o = dict(a=dm(a), b=dm(b), c=dm(c), d=dm(d), L=dm(L), hx=hx, hy=hy, tx=tx, ty=ty)
    o.update(four('a1', f'$b \\approx {dm(round(2 * fm, 3))}$ m', [f'$b \\approx {dm(round(fm, 3))}$ m', f'$b \\approx {dm(round(2 * d, 3))}$ m', f'$b \\approx {dm(round(2 * f(L / 2), 3))}$ m', f'$b \\approx {dm(round(2 * xm, 3))}$ m']))
    eq = lambda *r: '; '.join(f'${x}$' for x in r)
    P = lambda x, y: f'{x**3} a + {x**2} b + {x} c + d = {y}'
    D = lambda x: f'{3 * x * x} a + {2 * x} b + c = 0'
    P2 = lambda x, y: f'{x**3} a + {x**2} b + {x} c = {y}'
    D2 = lambda x: f'{6 * x} a + 2 b = 0'
    o.update(four('b1', eq(P(hx, hy), D(hx), P(tx, ty), D(tx)), [eq(P(hx, hy), D2(hx), P(tx, ty), D2(tx)), eq(P2(hx, hy), D(hx), P2(tx, ty), D(tx)),
                                                                 eq(P(hy, hx), D(hy), P(ty, tx), D(ty)), eq(P(hx, hy), D(hx), P(tx, ty), f'{3 * tx * tx} a + {2 * tx} b + c = {ty}')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bluthochdruck (a2, b, c)
T = Alt('bhs-2022-PT1-A-bluthochdruck bei erwachsenen', 'bluthochdruck-dichtefunktion-binomial-ereignis-anteil', 'Bluthochdruck: Dichtefunktion vergleichen, Binomialverteilung und Anteile richtig deuten',
        ['teil a', 'normalverteilung', 'binomialverteilung', 'erwartungswert', 'prozent'], grade=12, diff=2)
T.context = 'Der (systolische) Blutdruck wird in mmHg angegeben.'
T.gap('a2', 'A5 5.6', 'Der Blutdruck einer Bevölkerung ist normalverteilt mit $\\mu = [[o.mu]]$ mmHg und $\\sigma = [[o.sg]]$ mmHg. Im Idealfall wäre er normalverteilt mit dem Erwartungswert [[o.mu2]] mmHg und einer [[o.st]] Standardabweichung. Für den Graphen der Dichtefunktion im Idealfall gilt im Vergleich: Der Hochpunkt liegt **(1)** und **(2)**.',
      'Der Erwartungswert bestimmt die Lage des Hochpunkts, die Standardabweichung seine Höhe (Fläche bleibt 1).',
      'Die Stelle des Hochpunkts ist der Erwartungswert, seine Höhe ist $\\frac{1}{\\sigma\\sqrt{2\\pi}}$.')
T.mc('b1', 'A5 5.4', 'Die Wahrscheinlichkeit für Bluthochdruck ist $p$. Es werden [[o.n]] Personen zufällig ausgewählt. Für welches Ereignis $E$ gilt $P(E) = [[o.term]]$?',
     'Welche Anzahlen $k$ kommen in der Summe vor – und zählt $k$ die Personen mit oder ohne Bluthochdruck?', '[[o.b1A]]')
T.mc('b2', 'A5 5.4', 'Es werden [[o.N]] Personen zufällig ausgewählt. Für welche Wahrscheinlichkeit $p$ ergibt sich ein Erwartungswert von [[o.EW]] Personen mit Bluthochdruck?', '$E(X) = n \\cdot p$.', '[[o.b2A]]')
T.mc('c1', 'A1 1.5', 'Im Jahr [[o.y0]] hatten in einer Stadt [[o.q0]] % aller Männer Bluthochdruck, im Jahr [[o.y1]] nur noch [[o.q1]] %. Jemand behauptet: „[[o.y0]] war die Anzahl der Männer mit Bluthochdruck sicher größer.“ Welche Aussage trifft zu?',
     'Ein Prozentsatz ist ein Anteil – die Anzahl hängt auch vom Grundwert ab.', '[[o.c1A]]')
V = []
for (mu, sg, mu2, small), (n, k, typ), (N, EW), (y0, y1, q0, q1) in grid([(130, 11.9, 115, True), (135, 12.5, 120, True), (125, 10, 140, False), (128, 9.5, 118, False), (132, 11, 115, True)],
                                                                    [(20, 2, 'ho'), (15, 1, 'ho'), (25, 3, 'ho'), (20, 18, 'mi'), (12, 10, 'mi')],
                                                                    [(250, 55), (300, 72), (200, 38), (400, 86)], [(1975, 2015, 40.8, 25.2), (1980, 2020, 38.5, 24.1), (1970, 2010, 42.3, 27.6)]):
    o = dict(mu=mu, sg=de(sg), mu2=mu2, st='kleineren' if small else 'größeren', n=n, N=N, EW=EW, y0=y0, y1=y1, q0=de(q0), q1=de(q1))
    o.update(a2g1a='weiter links' if mu2 < mu else 'weiter rechts', a2g1b='weiter rechts' if mu2 < mu else 'weiter links', a2g1c='an der gleichen Stelle',
             a2g2a='höher' if small else 'niedriger', a2g2b='niedriger' if small else 'höher', a2g2c='auf der gleichen Höhe')
    if typ == 'ho':
        term = ' + '.join(f'\\binom{{{n}}}{{{j}}} p^{{{j}}} (1-p)^{{{n - j}}}' for j in range(k, -1, -1))
        ok, wr = f'Höchstens {k} Personen haben Bluthochdruck.', [f'Mindestens {k} Personen haben Bluthochdruck.', f'Genau {k} Personen haben Bluthochdruck.',
                                                                 f'Höchstens {k} Personen haben keinen Bluthochdruck.', f'Mindestens {k} Personen haben keinen Bluthochdruck.', f'Weniger als {k} Personen haben Bluthochdruck.']
    else:
        term = f'1 - \\sum_{{j=0}}^{{{k - 1}}} \\binom{{{n}}}{{j}} p^j (1-p)^{{{n}-j}}'
        ok, wr = f'Mindestens {k} Personen haben Bluthochdruck.', [f'Höchstens {k} Personen haben Bluthochdruck.', f'Genau {k} Personen haben Bluthochdruck.',
                                                                  f'Mehr als {k} Personen haben Bluthochdruck.', f'Mindestens {k} Personen haben keinen Bluthochdruck.', f'Höchstens {k - 1} Personen haben Bluthochdruck.']
    o['term'] = term
    o.update(four('b1', ok, wr))
    p = EW / N
    o.update(four('b2', f'$p = {dm(round(p, 4))}$', [f'$p = {dm(round(N / EW / 100, 4))}$', f'$p = {dm(round(EW / 100, 4))}$', f'$p = {dm(round(1 - p, 4))}$', f'$p = {dm(round(math.sqrt(p), 4))}$']))
    c = [f'Die Behauptung ist unzulässig: Die Prozentsätze beziehen sich auf die Gesamtzahl der Männer, die sich von {y0} bis {y1} geändert haben kann.',
         f'Die Behauptung stimmt, weil {de(q0)} % größer als {de(q1)} % ist.',
         f'Die Behauptung stimmt, weil die Anzahl um {de(round(q0 - q1, 1))} % gesunken ist.',
         f'Die Behauptung ist unzulässig, weil die Anzahl um genau {de(round(q0 - q1, 1))} Prozentpunkte gestiegen ist.',
         f'Die Behauptung stimmt nur, wenn der Anteil um mehr als die Hälfte gesunken ist.']
    o.update(four('c1', c[0], c[1:]))
    V.append(o)
T.write(V)
