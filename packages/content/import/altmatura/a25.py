"""Altmatura AHS, Nebentermin 1 2015 (2015-PT2) – Teil 2 (Aufgaben 1–4). Die Graphen (Mehrkampf c/d) werden durch die
Punkteformel ersetzt."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2025)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def sg(x):
    return f'+ {x}' if x >= 0 else f'- {-x}'


def sx(b):
    """b · x als Summand"""
    if b == 0:
        return ''
    if b == 1:
        return ' + x'
    if b == -1:
        return ' - x'
    return f' + {b} x' if b > 0 else f' - {-b} x'


# ---------------------------------------------------------------- 1 Parameter einer Polynomfunktion
T = Alt('ahs-2015-PT2-2-01', 'parameter-quadratische-funktion', 'Bedeutung der Parameter einer quadratischen Funktion',
        ['typ 2', 'quadratische-funktion', 'parameter', 'extremstelle', 'tangente', 'funktionenschar'], grade=11, diff=3, mins=20)
T.context = 'Betrachtet werden die Funktionen $f$ mit $f(x) = x^2 + b \\cdot x + [[o.C]]$ ($b \\in \\mathbb{R}$).'
T.mc('a1', 'AN 3.3', 'Der Graph von $f$ geht durch $P = ([[o.xp]] \\mid [[o.yp]])$. Welchen Wert hat $b$, und welche Steigung hat $f$ an der Stelle $[[o.xp]]$?', '$P$ einsetzen; $f\'(x) = 2x + b$.',
     '$[[o.yp]] = [[o.xp2]] + b \\cdot ([[o.xp]]) + [[o.C]] \\Rightarrow b = [[o.b0]]$; $f\'([[o.xp]]) = [[o.m]]$')
T.mc('b1', 'AN 3.3', 'Welcher Zusammenhang besteht zwischen der Extremstelle $x_E$ und $b$, und für welche $b$ gilt $f(x_E) = [[o.fe]]$?', '$f\'(x_E) = 0$; dann $f(x_E)$ in Abhängigkeit von $b$.',
     '$x_E = -\\frac{b}{2}$; $f(x_E) = [[o.C]] - \\frac{b^2}{4} = [[o.fe]] \\Rightarrow b = \\pm [[o.bk]]$')
T.mc('c1', 'FA 1.5', 'Für welche $b$ liegt der Tiefpunkt auf einer Koordinatenachse, und welche Funktion $g$ zweiten Grades geht durch alle diese Tiefpunkte?',
     'Tiefpunkt auf der $x$-Achse: Diskriminante 0; auf der senkrechten Achse: $b = 0$.', '$b = \\pm [[o.b2]]$: $T = (\\mp [[o.r]] \\mid 0)$; $b = 0$: $T = (0 \\mid [[o.C]])$; $g(x) = -x^2 + [[o.C]]$')
T.mc('d1', 'AN 3.3', 'Die Tangente an den Graphen von $f$ im Punkt $Q = ([[o.q]] \\mid f([[o.q]]))$ schneidet die senkrechte Achse in $R$. Wo liegt $R$?', '$t(x) = f\'([[o.q]]) (x - [[o.q]]) + f([[o.q]])$, dann $t(0)$.',
     '$t(0) = f([[o.q]]) - [[o.q]] \\cdot f\'([[o.q]]) = [[o.q2]] + [[o.q]] b + [[o.C]] - [[o.q]] (2 \\cdot [[o.q]] + b) = [[o.Ry]]$: $R = (0 \\mid [[o.Ry]])$, unabhängig von $b$')
V = []
for C, (xp, b0), k, q in grid([16, 9, 25, 4, 36], [(-1, 10), (1, 6), (2, -4), (-2, 8), (3, -2)], [5, 3, 4, 6], [2, 1, 3, -1]):
    r = int(math.isqrt(C))
    yp = xp * xp + b0 * xp + C
    fe = C - k * k
    Ry = C - q * q
    V.append(dict(C=C, xp=xp, yp=yp, xp2=xp * xp, b0=b0, m=2 * xp + b0, fe=fe, bk=2 * k, b2=2 * r, r=r, q=q, q2=q * q, Ry=Ry,
                  a1A=f'$b = {b0}$, Steigung ${2 * xp + b0}$', a1B=f'$b = {-b0}$, Steigung ${2 * xp - b0}$' if b0 != 0 else '$b = 1$, Steigung $1$',
                  a1C=f'$b = {b0}$, Steigung ${yp}$' if yp != 2 * xp + b0 else f'$b = {b0}$, Steigung ${yp + 1}$', a1D=f'$b = {b0}$, Steigung ${xp + b0}$' if xp + b0 != 2 * xp + b0 else f'$b = {b0}$, Steigung $0$',
                  b1A=f'$x_E = -\\frac{{b}}{{2}}$; $b = \\pm {2 * k}$', b1B=f'$x_E = -b$; $b = \\pm {k}$', b1C=f'$x_E = \\frac{{b}}{{2}}$; $b = \\pm {2 * k}$', b1D=f'$x_E = -\\frac{{b}}{{2}}$; $b = \\pm {k}$',
                  c1A=f'$g(x) = -x^2 + {C}$', c1B=f'$g(x) = x^2 + {C}$', c1C=f'$g(x) = -x^2 + {r}$', c1D=f'$g(x) = -{C} x^2 + {C}$',
                  d1A=f'$R = (0 \\mid {Ry})$, unabhängig von $b$', d1B=f'$R = (0 \\mid {C})$, unabhängig von $b$' if C != Ry else f'$R = (0 \\mid {C + 1})$, unabhängig von $b$',
                  d1C=f'$R = (0 \\mid {Ry} + {q} b)$, abhängig von $b$', d1D=f'$R = (0 \\mid {C + q * q})$, unabhängig von $b$'))
T.write(V)

# ---------------------------------------------------------------- 2 Mehrkampf
T = Alt('ahs-2015-PT2-2-02', 'mehrkampf-punkteformel', 'Mehrkampf-Punkteformel', ['typ 2', 'potenzfunktion', 'ableitung', 'aenderungsrate', 'lineare-funktion', 'modellieren'],
        grade=12, diff=4, mins=25)
T.context = ('Punkte im Mehrkampf: Laufbewerbe $P = a \\cdot (b - M)^c$ für $M < b$, Sprung- und Wurfbewerbe $P = a \\cdot (M - b)^c$ für $M > b$, sonst $P = 0$ '
             '($M$ … Leistung; Läufe in s, Sprünge in cm, Würfe in m).\n\n| Disziplin | $a$ | $b$ | $c$ |\n|---|---|---|---|\n| [[o.n1]] | $[[o.a1]]$ | $[[o.b1]]$ | $[[o.c1]]$ |\n'
             '| [[o.n2]] | $[[o.a2]]$ | $[[o.b2]]$ | $[[o.c2]]$ |\n| [[o.n3]] | $[[o.a3]]$ | $[[o.b3]]$ | $[[o.c3]]$ |')
T.mc('a1', 'FA 3.1', 'Wie viele Punkte bringt im Bewerb [[o.n1]] die Leistung $M = [[o.M1]]$?', 'In die passende Formel einsetzen.', '$P = [[o.a1]] \\cdot ([[o.d1]])^{[[o.c1]]} \\approx [[o.P1]]$')
T.mc('a2', 'FA 1.7', 'Welche Bedeutung hat der Parameter $b$ beim Bewerb [[o.n1]]?', 'Wann ist $P = 0$?', '[[o.a2A]]')
T.mc('b1', 'AN 3.3', 'Wie groß ist beim Bewerb [[o.n2]] die Steigung der Tangente an $P$ bei $M = [[o.M2]]$, und was bedeutet sie?', '$P\'(M) = a \\cdot c \\cdot (M - b)^{c - 1}$.',
     '$P\'([[o.M2]]) = [[o.a2]] \\cdot [[o.c2]] \\cdot ([[o.d2]])^{[[o.c21]]} \\approx [[o.dP]]$: so viele Punkte bringt etwa ein Zentimeter mehr bei dieser Leistung.')
T.mc('c1', 'FA 2.2', 'Beim Bewerb [[o.n3]] wird $P$ durch die lineare Funktion durch $(M_1 \\mid P(M_1))$ und $(M_2 \\mid P(M_2))$ mit $M_1 = [[o.m1]]$ und $M_2 = [[o.m2]]$ angenähert. Bis zu welcher Laufzeit gibt es dann Punkte?',
     'Gerade durch die beiden Punkte, dann Nullstelle.', '$P(M_1) \\approx [[o.p1]]$, $P(M_2) \\approx [[o.p2]]$, $k \\approx [[o.k]]$; Nullstelle bei $M \\approx [[o.M0]]$ s')
T.mc('d1', 'AN 1.3', 'Wie groß sind beim Bewerb [[o.n3]] die mittleren Änderungsraten von $P$ in $\\lbrack [[o.m1]]; [[o.m2]] \\rbrack$ und in $\\lbrack [[o.m2]]; [[o.m3]] \\rbrack$?', 'Differenzenquotienten.',
     '$[[o.r1]]$ bzw. $[[o.r2]]$ Punkte pro Sekunde: Bei besseren Leistungen (kürzere Zeiten) wirkt sich eine Änderung stärker aus, weil $P$ linksgekrümmt ist.')
THROW = [('Diskuswurf (Männer)', 12.91, 4, 1.1, [70.24, 50, 45.5, 60]), ('Kugelstoß (Männer)', 51.39, 1.5, 1.05, [16, 14.5, 18, 21.3]),
         ('Speerwurf (Frauen)', 15.9803, 3.8, 1.04, [45, 60, 52.3, 70]), ('Speerwurf (Männer)', 10.14, 7, 1.08, [65, 80, 72.4, 90])]
JUMP = [('Hochsprung (Frauen)', 1.84523, 75, 1.348, [209, 180, 175, 195]), ('Weitsprung (Männer)', 0.14354, 220, 1.4, [750, 700, 800, 680]),
        ('Weitsprung (Frauen)', 0.188807, 210, 1.41, [650, 600, 700, 620]), ('Hochsprung (Männer)', 0.8465, 75, 1.42, [210, 200, 220, 190])]
RUN = [('800 m (Frauen)', 0.11193, 254, 1.88, (100, 150, 200)), ('100 m (Männer)', 25.4347, 18, 1.81, (9, 11, 13)), ('400 m (Männer)', 1.53775, 82, 1.81, (45, 55, 65)),
       ('200 m (Frauen)', 4.99087, 42.5, 1.81, (22, 26, 30))]
V = []
for (n1, a1, b1, c1, Ms1), (n2, a2, b2, c2, Ms2), (n3, a3, b3, c3, (m1, m2, m3)), i in grid(THROW, JUMP, RUN, [0, 1, 2, 3]):
    M1, M2 = Ms1[i], Ms2[i]
    P1 = a1 * (M1 - b1) ** c1
    dP = a2 * c2 * (M2 - b2) ** (c2 - 1)
    P = lambda M: a3 * (b3 - M) ** c3
    p1, p2, p3 = P(m1), P(m2), P(m3)
    k = (p2 - p1) / (m2 - m1)
    M0 = m1 - p1 / k
    r1, r2 = (p2 - p1) / (m2 - m1), (p3 - p2) / (m3 - m2)
    V.append(dict(n1=n1, a1=dm(a1), b1=dm(b1), c1=dm(c1), n2=n2, a2=dm(a2), b2=dm(b2), c2=dm(c2), n3=n3, a3=dm(a3), b3=dm(b3), c3=dm(c3),
                  M1=dm(M1), d1=dm(round(M1 - b1, 2)), P1=dm(round(P1, 2)), M2=M2, d2=dm(M2 - b2), c21=dm(round(c2 - 1, 3)), dP=dm(round(dP, 2)),
                  m1=m1, m2=m2, m3=m3, p1=dm(round(p1, 2)), p2=dm(round(p2, 2)), k=dm(round(k, 2)), M0=dm(round(M0, 2)), r1=dm(round(r1, 2)), r2=dm(round(r2, 2)),
                  a1A=f'$\\approx {dm(round(P1, 1))}$ Punkte', a1B=f'$\\approx {dm(round(a1 * M1 ** c1, 1))}$ Punkte', a1C=f'$\\approx {dm(round(a1 * (M1 - b1) * c1, 1))}$ Punkte',
                  a1D=f'$\\approx {dm(round(a1 * (M1 - b1) ** (1 / c1), 1))}$ Punkte',
                  a2A=f'Mindestleistung ($M > {dm(b1)}$ m), die übertroffen werden muss, um Punkte zu bekommen.', a2B='Höchstpunktezahl, die erreichbar ist.',
                  a2C='Punkte pro Meter Wurfweite.', a2D='Weltrekordweite in dieser Disziplin.',
                  b1A=f'$\\approx {dm(round(dP, 2))}$ Punkte pro cm', b1B=f'$\\approx {dm(round(a2 * (M2 - b2) ** c2, 2))}$ Punkte pro cm', b1C=f'$\\approx {dm(round(a2 * c2 * (M2 - b2) ** c2, 1))}$ Punkte pro cm',
                  b1D=f'$\\approx {dm(round(a2 * (M2 - b2) ** c2 / M2, 2))}$ Punkte pro cm',
                  c1A=f'bis rund ${dm(round(M0, 2))}$ s', c1B=f'bis rund ${dm(b3)}$ s', c1C=f'bis rund ${dm(round(m2 - p2 / k * 2, 2))}$ s', c1D=f'bis rund ${dm(round(-p1 / k, 2))}$ s',
                  d1A=f'${dm(round(r1, 2))}$ und ${dm(round(r2, 2))}$', d1B=f'${dm(round(r2, 2))}$ und ${dm(round(r1, 2))}$', d1C=f'${dm(round(-r1, 2))}$ und ${dm(round(-r2, 2))}$',
                  d1D=f'${dm(round((p3 - p1) / (m3 - m1), 2))}$ und ${dm(round((p3 - p1) / (m3 - m1), 2) - 1)}$'))
T.write(V)

# ---------------------------------------------------------------- 3 Lorenz-Kurve
T = Alt('ahs-2015-PT2-2-03', 'lorenz-kurve-gini-polynom', 'Lorenz-Kurve und Gini-Koeffizient', ['typ 2', 'polynomfunktion', 'integral', 'kruemmung', 'gini-koeffizient', 'interpretieren'],
        grade=12, diff=3, mins=20)
T.context = ('Die Lorenz-Kurve gibt an, welcher Prozentsatz des Gesamteinkommens auf die unteren $x$ % der Haushalte entfällt. Für ein Land gilt '
             '$f(x) = [[o.al]] x^4 + [[o.be]] x^2 + [[o.ga]] x$ ($x$ und $f(x)$ in %), die Gleichverteilungsgerade ist $g(x) = x$.')
T.mc('a1', 'FA 1.4', 'Wie viel Prozent des Gesamteinkommens entfallen auf die reichsten [[o.q]] % der Haushalte?', '$100 - f([[o.x0]])$.', '$100 - f([[o.x0]]) \\approx [[o.sh]] \\%$')
T.mc('a2', 'AN 3.3', 'Warum ist $f$ in $\\lbrack 0; 100 \\rbrack$ linksgekrümmt?', '$f\'\'$ berechnen.', '$f\'\'(x) = [[o.al12]] x^2 + [[o.be2]] > 0$ für alle $x$.')
T.mc('b1', 'AN 4.3', 'Der Gini-Koeffizient ist der Anteil der Fläche zwischen $g$ und $f$ an der Fläche unter $g$ in $\\lbrack 0; 100 \\rbrack$. Wie groß ist er?', '$\\int_0^{100} f(x)\\,\\mathrm{d}x$ berechnen.',
     '$\\int_0^{100} f = [[o.I]]$; Gini $= \\frac{5000 - [[o.I]]}{5000} \\approx [[o.G]]$')
T.mc('b2', 'AN 4.3', 'Welchen Gini-Koeffizienten hat ein Land, in dem alle Haushalte gleich viel verdienen?', 'Dann fällt die Lorenz-Kurve mit $g$ zusammen.', '0')
V = []
for (A, B, G), q in grid([(40, 20, 40), (30, 30, 40), (50, 20, 30), (20, 30, 50), (35, 15, 50), (45, 25, 30), (25, 25, 50)], [20, 10, 30, 40, 50]):
    al, be, ga = A / 1e8, B / 1e4, G / 100
    f = lambda x: al * x ** 4 + be * x ** 2 + ga * x
    x0 = 100 - q
    sh = 100 - f(x0)
    I = 20 * A + B * 100 / 3 + 50 * G
    Gi = (5000 - I) / 5000
    sci = lambda v, e: f'{dm(v)} \\cdot 10^{{{e}}}'
    V.append(dict(al=sci(A / 10, -7) if A % 10 == 0 else sci(A / 10, -7), be=sci(B / 10, -3), ga=sci(G / 10, -1), q=q, x0=x0, sh=dm(round(sh, 2)),
                  al12=sci(round(12 * A / 10, 2), -7), be2=sci(2 * B / 10, -3), I=dm(round(I, 2)), G=dm(round(Gi, 3)),
                  a1A=f'$\\approx {dm(round(sh, 1))} \\%$', a1B=f'$\\approx {dm(round(f(q), 1))} \\%$', a1C=f'$\\approx {dm(round(f(x0), 1))} \\%$', a1D=f'${q} \\%$' if abs(sh - q) > 0.5 else f'$\\approx {dm(round(sh * 2, 1))} \\%$',
                  a2A='$f\'\' > 0$ in $\\lbrack 0; 100 \\rbrack$', a2B='$f\' > 0$ in $\\lbrack 0; 100 \\rbrack$', a2C='$f(x) < x$ in $(0; 100)$', a2D='$f\'\'\' > 0$ in $\\lbrack 0; 100 \\rbrack$',
                  b1A=f'$\\approx {dm(round(Gi, 2))}$', b1B=f'$\\approx {dm(round(I / 10000, 2))}$', b1C=f'$\\approx {dm(round(1 - Gi, 2))}$' if abs(1 - 2 * Gi) > 0.02 else f'$\\approx {dm(round(Gi * 2, 2))}$',
                  b1D=f'$\\approx {dm(round((5000 - I) / 10000, 2))}$',
                  b2A='0', b2B='1', b2C='$0{,}5$', b2D='100'))
T.write(V)

# ---------------------------------------------------------------- 4 FSME-Impfung
T = Alt('ahs-2015-PT2-2-04', 'fsme-zecken-wahrscheinlichkeit', 'FSME und Zeckenbisse', ['typ 2', 'wahrscheinlichkeit', 'baumdiagramm', 'erwartungswert', 'konfidenzintervall'],
        grade=12, diff=3, mins=20)
T.context = ('FSME wird durch infizierte Zecken übertragen; die Übertragungswahrscheinlichkeit pro Biss beträgt [[o.u]] %. Nur bei 10 % bis [[o.sy]] % der Infizierten treten Krankheitserscheinungen auf; '
             '1 % der Erkrankungen verläuft tödlich. In Risikogebieten sind 0,5 % bis [[o.rz]] % der Zecken infiziert, sonst nur jede [[o.Nz]]. Zecke.')
T.mc('a1', 'WS 2.3', 'Mit welcher Wahrscheinlichkeit zeigt eine ungeimpfte, in einem Risikogebiet gebissene Person Krankheitserscheinungen (jeweils der ungünstigste Fall)?', 'Pfadregel.',
     '$[[o.rzd]] \\cdot [[o.ud]] \\cdot [[o.syd]] = [[o.p]]$, also $[[o.pp]] \\%$')
T.mc('a2', 'WS 2.3', 'Um welchen Faktor ändert sich diese Wahrscheinlichkeit, wenn der Biss außerhalb eines Risikogebiets erfolgt?', 'Anteile infizierter Zecken vergleichen.',
     '$\\frac{1/[[o.Nzm]]}{[[o.rzd]]} = \\frac{1}{[[o.f]]}$')
T.mc('b1', 'WS 3.1', 'In einem Jahr gab es [[o.ne]] Erkrankungen und [[o.td]] Todesfälle. Waren das mehr oder weniger als zu erwarten?', '1 % der Erkrankungen.', 'Erwartet: $[[o.ex]]$; [[o.b1A]]')
T.mc('b2', 'WS 4.1', 'Von [[o.n]] Befragten in einem Risikogebiet wurden [[o.x]] schon einmal von einer Zecke gebissen. Welches symmetrische 95-%-Konfidenzintervall ergibt sich?',
     '$h \\pm 1{,}96\\sqrt{\\frac{h(1-h)}{n}}$.', '$h = [[o.h]]$: [[o.b2A]]')
V = []
for (u, sy, rz, Nz), (ne, td), (n, x) in grid([(30, 30, 5, 20000), (30, 30, 4, 10000), (25, 30, 5, 20000), (30, 20, 3, 15000), (30, 30, 2, 5000)],
                                            [(113, 4), (250, 1), (180, 2), (90, 3), (400, 2)], [(400, 64), (500, 95), (300, 66), (250, 40), (600, 84)]):
    p = rz / 100 * u / 100 * sy / 100
    fct = round(rz / 100 * Nz)
    ex = ne / 100
    more = td > ex
    h = x / n
    e = 1.96 * math.sqrt(h * (1 - h) / n)
    iv = lambda a_, b_: f'$\\lbrack {dm(round(a_, 3))}; {dm(round(b_, 3))} \\rbrack$'
    V.append(dict(u=u, sy=sy, rz=rz, Nz=f'{Nz:,}'.replace(',', '.'), Nzm=f'{Nz:,}'.replace(',', '\\,'), rzd=dm(rz / 100), ud=dm(u / 100), syd=dm(sy / 100), p=dm(round(p, 6)), pp=dm(round(p * 100, 4)), f=fct,
                  ne=ne, td=td, ex=dm(ex), n=n, x=x, h=dm(round(h, 3)),
                  a1A=f'${dm(round(p * 100, 4))} \\%$', a1B=f'${dm(round(0.005 * u / 100 * 0.1 * 100, 4))} \\%$', a1C=f'${dm(round(rz / 100 * u / 100 * 100, 2))} \\%$', a1D=f'${dm(round((rz + u + sy) / 3, 2))} \\%$',
                  a2A=f'Faktor $\\frac{{1}}{{{fct}}}$', a2B=f'Faktor ${fct}$', a2C=f'Faktor $\\frac{{1}}{{{Nz}}}$'.replace(f'{Nz}', f'{Nz:,}'.replace(',', '\\,')), a2D='Faktor $\\frac{1}{10}$' if fct != 10 else 'Faktor $\\frac{1}{100}$',
                  b1A=('mehr Todesfälle als erwartet' if more else ('weniger Todesfälle als erwartet' if td < ex else 'genau so viele wie erwartet')),
                  b1B=('weniger Todesfälle als erwartet' if more else 'mehr Todesfälle als erwartet'),
                  b1C='Das lässt sich ohne die Zahl der Zeckenbisse nicht beurteilen.', b1D=f'Erwartet wären {round(ne * 0.3)} Todesfälle.',
                  b2A=iv(h - e, h + e), b2B=iv(h - e / 1.96, h + e / 1.96), b2C=iv(h - 2.576 * e / 1.96, h + 2.576 * e / 1.96), b2D=iv(h - 1.96 * h * (1 - h) / math.sqrt(n), h + 1.96 * h * (1 - h) / math.sqrt(n))))
T.write(V)
