"""Altmatura BHS, Haupttermin 2018 (2018-PT1) – Teil B: HUM (Rohrproduktion, Baugrundstücke) und HTL (Abrissbirnen,
Sternbild Großer Wagen, Durchmesser einer Stahlwelle). Skizzen der Verteilungsfunktion entfallen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, gauss, zq, Phi, r1, r2, r3, r4

seed(18011)


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- HUM 8 Rohrproduktion
T = Alt('bhs-2018-PT1-B-HUM-rohrproduktion', 'rohrproduktion-kosten-erloes-preis', 'Rohrproduktion: Break-even, Kostenkehre und Preisfunktion', ['teil b', 'kostenfunktion', 'stammfunktion', 'kostenkehre', 'preisfunktion'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen stellt Rohre her ($x$ in ME, Beträge in GE). Für Kunststoffrohre gilt $K\'(x) = \\frac{[[o.p3]]}{[[o.q3]]} x^2 - \\frac{[[o.p2]]}{[[o.q2]]} x + [[o.c1]]$.'
T.mc('b1', 'B-HUM 4.1', 'Wie lautet die Kostenfunktion mit $K([[o.xs]]) = [[o.Ks]]$, und wo liegt die Kostenkehre?', 'Stammfunktion bilden, $C$ aus der Bedingung; $K\'\'(x) = 0$.',
     '$K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.c1]] x + [[o.C]]$; Kostenkehre bei $x \\approx [[o.xk]]$ ME')
T.mc('a1', 'B-HUM 4.2', 'Der Break-even-Point liegt bei [[o.xb]] ME mit Kosten von $[[o.Kb]]$ GE (Fixpreis). Wie hoch sind der Marktpreis sowie $G(0)$ und $G([[o.xs]])$?', '$p = \\frac{K(x_b)}{x_b}$; $G = E - K$.',
     '$p = [[o.p]]$ GE/ME; $G(0) = -[[o.C]]$, $G([[o.xs]]) = [[o.Gs]]$')
T.mc('c1', 'B-HUM 4.2', 'Für Keramikrohre (quadratische Erlösfunktion) gilt $E(10) = [[o.e0]]$, $E\'(10) = [[o.e1]]$, $E\'\'(10) = [[o.e2]]$. Wie groß ist $E(11)$?',
     '$E(11) = E(10) + E\'(10) + \\frac{E\'\'(10)}{2}$.', '$E(11) = [[o.E11]]$')
T.mc('d1', 'B-HUM 4.2', 'Für Betonrohre gilt $E(x) = -[[o.u]] \\cdot x \\cdot (x - [[o.s]])$. Wie lauten die Preisfunktion der Nachfrage und der Höchstpreis?', '$p_N(x) = \\frac{E(x)}{x}$; Höchstpreis $p_N(0)$.',
     '$p_N(x) = -[[o.u]] x + [[o.ps]]$; Höchstpreis $[[o.ps]]$ GE/ME')
V = []
for (p3, q3, p2, q2, c1, xs, Ks), (e0, e1, e2), (u, s) in grid([(15, 32, 35, 4, 60, 16, 600), (3, 4, 15, 1, 100, 10, 900), (3, 8, 10, 1, 90, 12, 760), (9, 16, 18, 1, 150, 8, 900), (3, 16, 9, 2, 40, 20, 900)],
                                                             [(15, -1.5, -0.6), (20, -2, -0.4), (18, 1.5, -0.8), (12, -1, -0.5), (25, 2.5, -1.2)], [(3.2, 25), (2.5, 40), (4, 30), (1.5, 60)]):
    k3, k2 = p3 / q3 / 3, p2 / q2 / 2
    C = Ks - (k3 * xs ** 3 - k2 * xs ** 2 + c1 * xs)
    if C <= 0:
        continue
    K = lambda x: k3 * x ** 3 - k2 * x ** 2 + c1 * x + C
    xk = k2 / (3 * k3)
    xb = round(xs / 2)
    Kb = K(xb)
    p = Kb / xb
    Gs = p * xs - Ks
    E11 = e0 + e1 + e2 / 2
    ps = u * s
    V.append(dict(p3=p3, q3=q3, p2=p2, q2=q2, c1=c1, xs=xs, Ks=Ks, k3=r4(k3), k2=r4(k2), C=r2(C), xk=r2(xk), xb=xb, Kb=r2(Kb), p=r2(p), Gs=r2(Gs), e0=e0, e1=dm(e1), e2=dm(e2), E11=dm(round(E11, 2)),
                  u=dm(u), s=s, ps=dm(round(ps, 2)),
                  b1A=f'$C = {r2(C)}$; $x \\approx {r2(xk)}$', b1B=f'$C = {r2(C)}$; $x \\approx {r2(2 * k2 / (3 * k3))}$', b1C=f'$C = {Ks}$; $x \\approx {r2(xk)}$',
                  b1D=f'$C = {r2(Ks - (p3 / q3 * xs ** 2 - p2 / q2 * xs + c1))}$; $x \\approx {r2(xk)}$',
                  a1A=f'$p = {r2(p)}$; $G(0) = -{r2(C)}$, $G({xs}) = {r2(Gs)}$', a1B=f'$p = {r2(p)}$; $G(0) = 0$, $G({xs}) = {r2(Gs)}$',
                  a1C=f'$p = {r2(Kb * xb)}$; $G(0) = -{r2(C)}$, $G({xs}) = {r2(Kb * xb * xs - Ks)}$', a1D=f'$p = {r2(p)}$; $G(0) = -{r2(C)}$, $G({xs}) = {r2(-Gs)}$',
                  c1A=f'${dm(round(E11, 2))}$', c1B=f'${dm(round(e0 + e1 + e2, 2))}$', c1C=f'${dm(round(e0 + e1, 2))}$', c1D=f'${dm(round(e0 - e1 + e2 / 2, 2))}$',
                  d1A=f'$p_N(x) = -{dm(u)} x + {dm(round(ps, 2))}$; ${dm(round(ps, 2))}$', d1B=f'$p_N(x) = -{dm(u)} x + {dm(round(ps, 2))}$; ${dm(round(ps * s / 4, 2))}$',
                  d1C=f'$p_N(x) = -{dm(u)} x^2 + {dm(round(ps, 2))} x$; ${dm(round(ps, 2))}$', d1D=f'$p_N(x) = -{dm(u)} x + {s}$; ${s}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 9 Baugrundstücke
T = Alt('bhs-2018-PT1-B-HUM-baugrundstücke', 'baugrundstuecke-zinssatz-kredit', 'Baugrundstücke: Zinssatz, Angebotsvergleich und Tilgung', ['teil b', 'finanzmathematik', 'aequivalenzprinzip', 'rentenrechnung', 'tilgungsplan'],
        grade=12, diff=3, mins=30)
T.context = 'Rund um Baugrundstücke werden Zahlungen verglichen (ohne Spesen, Gebühren und Steuern).'
T.mc('a1', 'B-HUM 3.1', 'Ein Grundstück wird um € [[o.K0t]] gekauft und [[o.n]] Jahre später um € [[o.Knt]] verkauft. Wie hoch ist der mittlere jährliche Zinssatz?', '$i = \\sqrt[n]{K_n / K_0} - 1$.', '$i \\approx [[o.i]] \\%$')
T.mc('b1', 'B-HUM 3.2', 'Angebot 1: € [[o.A1t]] sofort und € [[o.A2t]] nach 2 Jahren. Angebot 2: € [[o.Bt]] nach 1 Jahr. Um wie viel unterscheiden sich die Barwerte bei $[[o.ib]] \\%$ p. a., und was bedeutet die Lösung $x$ von $[[o.A1]] x^2 + [[o.A2]] = [[o.B]] x$?',
     'Abzinsen; $x = 1 + i$.', 'Differenz $\\approx [[o.D]]$ €; $x \\approx [[o.x]]$ ist der Aufzinsungsfaktor, bei dem beide Angebote gleichwertig sind.')
T.mc('c1', 'B-HUM 3.4', 'Ein Kredit über € [[o.St]] ($[[o.ic]] \\%$ p. a.) wird durch € [[o.Pt]] nach 1 Jahr und [[o.m]] gleiche Zahlungen $R$ an den Jahresenden 3 bis [[o.mE]] getilgt. Wie groß ist $R$?',
     'Bezugszeitpunkt des Barwerts der nachschüssigen Rente: $t = 2$.', '$[[o.S]] \\cdot q^2 - [[o.P]] \\cdot q = [[o.B2]] \\Rightarrow R \\approx [[o.R]]$ €')
T.mc('d1', 'B-HUM 3.4', 'Ein Kredit über € [[o.Ct]] ($[[o.id]] \\%$ p. a.) ist im Jahr 1 annuitätenfrei, im Jahr 2 werden nur die Zinsen gezahlt. Ab Jahr 3 werden Annuitäten von € [[o.At]] bezahlt. Wie viele volle Annuitäten sind nötig?',
     'Restschuld nach Jahr 1 und 2: $C \\cdot q$.', 'Restschuld $[[o.RS]]$ €; $n \\approx [[o.nd]]$: [[o.nv]] volle Annuitäten')
V = []
for (K0, Kn, n), (A1, A2, B, ib), (S, ic, P, m), (C, idd, A) in grid([(228000, 753000, 4), (150000, 420000, 5), (300000, 690000, 6), (90000, 240000, 3)],
                                                                    [(150000, 50000, 202000, 3), (100000, 80000, 182000, 2.5), (120000, 60000, 184000, 4), (200000, 40000, 243000, 3.5)],
                                                                    [(100000, 3, 20000, 8), (150000, 2.5, 30000, 10), (80000, 3.5, 10000, 6), (120000, 2, 25000, 9)],
                                                                    [(120000, 2.5, 10000), (100000, 3, 8000), (150000, 2, 12000), (90000, 3.5, 9000)]):
    i = ((Kn / K0) ** (1 / n) - 1) * 100
    qb = 1 + ib / 100
    D = abs(A1 + A2 / qb ** 2 - B / qb)
    xs = [x for x in [(B + s * math.sqrt(B * B - 4 * A1 * A2)) / (2 * A1) for s in (1, -1)] if 1 < x < 1.2] if B * B > 4 * A1 * A2 else []
    if len(xs) != 1:
        continue
    q = 1 + ic / 100
    B2 = S * q * q - P * q
    R_ = B2 * (ic / 100) / (1 - q ** -m)
    qd = 1 + idd / 100
    RS = C * qd
    nd = -math.log(1 - RS * idd / 100 / A) / math.log(qd)
    V.append(dict(K0t=et(K0, 0), Knt=et(Kn, 0), n=n, i=r2(i), A1t=et(A1, 0), A2t=et(A2, 0), Bt=et(B, 0), ib=dm(ib), A1=A1, A2=A2, B=B, D=eu(D), x=r4(xs[0]), St=et(S, 0), ic=dm(ic), Pt=et(P, 0), m=m, mE=m + 2,
                  S=eu(S, 0), P=eu(P, 0), B2=eu(B2), R=eu(R_), Ct=et(C, 0), id=dm(idd), At=et(A, 0), RS=eu(RS), nd=r2(nd), nv=math.floor(nd),
                  a1A=f'$\\approx {r2(i)} \\%$', a1B=f'$\\approx {r2((Kn / K0 - 1) / n * 100)} \\%$', a1C=f'$\\approx {r2(((Kn / K0) ** (1 / (n + 1)) - 1) * 100)} \\%$', a1D=f'$\\approx {r2((Kn / K0 - 1) * 100 / (n * n))} \\%$',
                  b1A=f'$\\approx {eu(D)}$ €; Aufzinsungsfaktor bei Gleichwertigkeit', b1B=f'$\\approx {eu(abs(A1 + A2 - B))}$ €; Aufzinsungsfaktor bei Gleichwertigkeit',
                  b1C=f'$\\approx {eu(D)}$ €; Zinssatz in Prozent', b1D=f'$\\approx {eu(D * qb)}$ €; Differenz der Angebote',
                  c1A=f'$\\approx {eu(R_)}$ €', c1B=f'$\\approx {eu((S - P) * (ic / 100) / (1 - q ** -m))}$ €', c1C=f'$\\approx {eu(S * q * (ic / 100) / (1 - q ** -m))}$ €', c1D=f'$\\approx {eu(B2 / m)}$ €',
                  d1A=f'${math.floor(nd)}$', d1B=f'${math.floor(nd) + 1}$', d1C=f'${math.floor(-math.log(1 - C * idd / 100 / A) / math.log(qd))}$' if math.floor(-math.log(1 - C * idd / 100 / A) / math.log(qd)) not in (math.floor(nd), math.floor(nd) + 1) else f'${math.floor(nd) - 2}$',
                  d1D=f'${math.floor(C / A)}$' if math.floor(C / A) not in (math.floor(nd), math.floor(nd) + 1, math.floor(nd) - 2) else f'${math.floor(nd) + 3}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Abrissbirnen
T = Alt('bhs-2018-PT1-B-HTL-abrissbirnen', 'abrissbirnen-kugel-rotationsvolumen', 'Abrissbirnen: Kugelformel, Polynom und Rotationsvolumen', ['teil b', 'formeln', 'gleichungssystem', 'polynomfunktion', 'rotationskoerper'],
        grade=12, diff=4, mins=30)
T.context = 'Abrissbirnen werden als Kugeln oder als Rotationskörper um die $x$-Achse modelliert (Masse = Volumen · Dichte).'
T.mc('a1', 'A2 2.6', 'Eine kugelförmige Abrissbirne hat Masse $m$ und Dichte $\\varrho$. Wie lautet $d$, und um welchen Faktor wächst $d$, wenn die Masse [[o.kw]] wird?', '$V = \\frac{\\pi d^3}{6} = \\frac{m}{\\varrho}$.',
     '$d = \\sqrt[3]{\\frac{6 m}{\\pi \\varrho}}$; Faktor $\\sqrt[3]{[[o.k]]} \\approx [[o.f]]$')
T.mc('b1', 'B-HTL 3.2', 'Der Graph von $f(x) = a x^4 + b x^3 + c x^2 + d x + e$ verläuft durch $(0 \\mid 0)$, $([[o.x1]] \\mid [[o.y1]])$, $([[o.x2]] \\mid [[o.y2]])$ und $([[o.x3]] \\mid 0)$; bei $x = [[o.x2]]$ ist der Durchmesser maximal. Welche Koeffizienten ergeben sich?',
     'Fünf Gleichungen, die fünfte: $f\'([[o.x2]]) = 0$.', '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c \\approx [[o.c]]$, $d \\approx [[o.d]]$, $e = 0$')
T.mc('c1', 'B-HTL 4.7', 'Für $g(x) = -0{,}00157 x^4 + 0{,}03688 x^3 - 0{,}29882 x^2 + 1{,}26325 x$ rotiert der Graph auf $[1; b]$ ($b$ Nullstelle) um die $x$-Achse. Bis zu welcher Stelle $a$ muss man rotieren, damit das Volumen um $[[o.dV]]$ dm³ kleiner ist?',
     '$\\pi \\int_a^b g(x)^2 \\, dx = [[o.dV]]$.', '$b \\approx [[o.bz]]$; $a \\approx [[o.ast]]$')
g = lambda x: -0.00157 * x ** 4 + 0.03688 * x ** 3 - 0.29882 * x ** 2 + 1.26325 * x
bz = solve(g, 10, 16)
V = []
for (k, kw), (x1, y1, x2, y2, x3), dV in grid([(2, 'verdoppelt'), (3, 'verdreifacht'), (4, 'vervierfacht'), (5, 'verfünffacht')],
                                              [(1.1, 2.2, 9.4, 5.1, 12), (1.0, 2.0, 8.5, 4.6, 11), (1.2, 2.5, 10, 5.5, 13), (0.8, 1.8, 7.5, 4.2, 10), (1.0, 2.4, 9, 5, 12)], [5, 10, 15, 20, 8]):
    co = gauss([[0, 0, 0, 0, 1], [x1 ** 4, x1 ** 3, x1 ** 2, x1, 1], [x2 ** 4, x2 ** 3, x2 ** 2, x2, 1], [x3 ** 4, x3 ** 3, x3 ** 2, x3, 1], [4 * x2 ** 3, 3 * x2 ** 2, 2 * x2, 1, 0]],
               [0, y1, y2, 0, 0])
    ast = solve(lambda a: math.pi * simpson(lambda x: g(x) ** 2, a, bz) - dV, 1, bz)
    a2 = solve(lambda a: simpson(lambda x: g(x) ** 2, a, bz) - dV, 1, bz)
    f = k ** (1 / 3)
    V.append(dict(k=k, kw=kw, f=r3(f), x1=dm(x1), y1=dm(y1), x2=dm(x2), y2=dm(y2), x3=x3, a=r4(co[0]), b=r4(co[1]), c=r4(co[2]), d=r4(co[3]), dV=dV, bz=r2(bz), ast=r2(ast),
                  a1A=f'$d = \\sqrt[3]{{\\frac{{6 m}}{{\\pi \\varrho}}}}$; $\\approx {r3(f)}$', a1B=f'$d = \\sqrt[3]{{\\frac{{3 m}}{{4 \\pi \\varrho}}}}$; $\\approx {r3(f)}$',
                  a1C=f'$d = \\sqrt[3]{{\\frac{{6 m}}{{\\pi \\varrho}}}}$; $\\approx {r3(math.sqrt(k))}$', a1D=f'$d = \\sqrt{{\\frac{{6 m}}{{\\pi \\varrho}}}}$; ${k}$',
                  b1A=f'$a \\approx {r4(co[0])}$, $b \\approx {r4(co[1])}$, $c \\approx {r4(co[2])}$, $d \\approx {r4(co[3])}$',
                  b1B=f'$a \\approx {r4(-co[0])}$, $b \\approx {r4(co[1])}$, $c \\approx {r4(-co[2])}$, $d \\approx {r4(co[3])}$',
                  b1C=f'$a \\approx {r4(co[3])}$, $b \\approx {r4(co[2])}$, $c \\approx {r4(co[1])}$, $d \\approx {r4(co[0])}$',
                  b1D=f'$a \\approx {r4(co[0] * 2)}$, $b \\approx {r4(co[1])}$, $c \\approx {r4(co[2] / 2)}$, $d \\approx {r4(co[3])}$',
                  c1A=f'$a \\approx {r2(ast)}$', c1B=f'$a \\approx {r2(a2)}$', c1C=f'$a \\approx {r2(bz - dV / 10)}$', c1D=f'$a \\approx {r2(ast - 1)}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Sternbild Großer Wagen
T = Alt('bhs-2018-PT1-B-HTL-sternbild großer wagen', 'sternbild-koordinaten-vektoren', 'Sternbild Großer Wagen: Kugelkoordinaten, Vektoren und Logarithmen', ['teil b', 'vektoren', 'winkelfunktionen', 'logarithmus', 'raumkoordinaten'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Stern $S$ wird von der Erde $O$ aus durch die Entfernung $\\overline{OS}$, den Winkel $\\alpha$ in der $xy$-Ebene (von der $x$-Achse aus) und den Höhenwinkel $\\delta$ über der $xy$-Ebene beschrieben.'
T.mc('a1', 'B-HTL 2.1', 'Welche Formeln gelten für $x_S$, $y_S$ und $z_S$?', 'Erst in die $xy$-Ebene projizieren: Länge $\\overline{OS} \\cos \\delta$.', '[[o.a1A]]')
T.mc('b1', 'B-HTL 2.2', 'Der Polarstern $P$ liegt auf der Geraden durch $S_1 = ([[o.s1x]] \\mid [[o.s1y]])$ und $S_2 = ([[o.s2x]] \\mid [[o.s2y]])$, der Abstand $\\overline{S_2 P}$ ist das [[o.k]]-Fache von $\\overline{S_1 S_2}$ (über $S_2$ hinaus). Wo liegt $P$?',
     '$P = S_2 + [[o.k]] \\cdot \\overrightarrow{S_1 S_2}$.', '$P = ([[o.px]] \\mid [[o.py]])$')
T.mc('c1', 'A2 2.3', 'Welcher Ausdruck entspricht nicht dem Entfernungsmodul $[[o.c]] \\cdot \\lg\\left(\\frac{r}{10}\\right)$?', 'Logarithmenregeln anwenden.', '[[o.c1A]]')
V = []
fA = ['$x_S = \\overline{OS} \\cos\\alpha \\cos\\delta$, $y_S = \\overline{OS} \\sin\\alpha \\cos\\delta$, $z_S = \\overline{OS} \\sin\\delta$',
      '$x_S = \\overline{OS} \\cos\\alpha \\sin\\delta$, $y_S = \\overline{OS} \\sin\\alpha \\sin\\delta$, $z_S = \\overline{OS} \\cos\\delta$',
      '$x_S = \\overline{OS} \\sin\\alpha \\cos\\delta$, $y_S = \\overline{OS} \\cos\\alpha \\cos\\delta$, $z_S = \\overline{OS} \\sin\\delta$',
      '$x_S = \\overline{OS} \\cos\\alpha \\cos\\delta$, $y_S = \\overline{OS} \\sin\\alpha \\cos\\delta$, $z_S = \\overline{OS} \\cos\\delta$']
for (s1x, s1y, s2x, s2y), k, c in grid([(5.5, 3.8, 5.0, 4.4), (6.2, 2.5, 5.8, 3.3), (4.0, 1.5, 4.6, 2.2), (7.1, 3.0, 6.5, 3.4), (3.2, 2.8, 3.6, 3.5)], [4, 5, 6], [5, 2, 3]):
    px, py = s2x + k * (s2x - s1x), s2y + k * (s2y - s1y)
    good = [f'${-c} \\cdot \\lg\\left(\\frac{{10}}{{r}}\\right)$', f'$\\lg\\left(\\left(\\frac{{r}}{{10}}\\right)^{c}\\right)$', f'${c} \\cdot (\\lg r - 1)$', f'$-{c} + \\lg(r^{c})$']
    bad = f'${c} \\cdot \\lg r - \\lg 10$'
    V.append(dict(s1x=dm(s1x), s1y=dm(s1y), s2x=dm(s2x), s2y=dm(s2y), k=k, px=r2(px), py=r2(py), c=c,
                  a1A=fA[0], a1B=fA[1], a1C=fA[2], a1D=fA[3],
                  b1A=f'$({r2(px)} \\mid {r2(py)})$', b1B=f'$({r2(s1x + k * (s2x - s1x))} \\mid {r2(s1y + k * (s2y - s1y))})$', b1C=f'$({r2(s2x + k * (s1x - s2x))} \\mid {r2(s2y + k * (s1y - s2y))})$',
                  b1D=f'$({r2(k * s2x)} \\mid {r2(k * s2y)})$',
                  c1A=bad, c1B=good[0], c1C=good[1], c1D=good[2 + (s1x > 5)]))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Durchmesser einer Stahlwelle
T = Alt('bhs-2018-PT1-B-HTL-durchmesser einer stahlwelle', 'stahlwelle-normalverteilung-streubereich', 'Durchmesser einer Stahlwelle: Normalverteilung und Stichprobenumfang', ['teil b', 'normalverteilung', 'erwartungswert', 'streubereich', 'stichprobenumfang'],
        grade=12, diff=3, mins=20)
T.context = 'Die Durchmesser von Stahlwellen sind annähernd normalverteilt (Angaben in mm).'
T.mc('a1', 'B-HTL 5.1', 'Bei Maschine A gilt $\\mu = 10$ mm und $\\sigma = [[o.sa]]$ mm. Wie groß ist die Wahrscheinlichkeit für einen Durchmesser von mindestens $[[o.xa]]$ mm?', '$P(X \\ge [[o.xa]]) = 1 - F([[o.xa]])$.', '$\\approx [[o.Pa]]$')
T.mc('b1', 'B-HTL 5.2', 'Bei Maschine B gilt $\\sigma = [[o.sb]]$ mm; ein Durchmesser von $[[o.xb]]$ mm wird von $[[o.pb]] \\%$ der Wellen unterschritten. Wie groß ist $\\mu$?', '$\\mu = x - z \\cdot \\sigma$ mit $z = [[o.zb]]$.', '$\\mu \\approx [[o.mub]]$ mm')
T.mc('c1', 'B-HTL 5.3', 'Bei Maschine C gilt $\\mu = 10$ mm und $\\sigma = [[o.sc]]$ mm. In welchem symmetrischen Bereich liegen [[o.pc]] % der Mittelwerte von Stichproben mit $n = [[o.n]]$?', '$\\mu \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$.',
     '$\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$ mm')
T.mc('c2', 'B-HTL 5.3', 'Um welchen Faktor muss der Stichprobenumfang geändert werden, damit sich die Breite des Bereichs [[o.cw]]?', 'Breite proportional zu $\\frac{1}{\\sqrt{n}}$.', 'Faktor [[o.fn]]')
V = []
for (sa, xa), (sb, xb, pb), (sc, n, pc), (cw, fn) in grid([(0.02, 10.02), (0.015, 10.03), (0.025, 10.04), (0.01, 10.015)], [(0.02, 9.97, 0.1), (0.03, 9.95, 1), (0.015, 9.98, 0.5), (0.025, 9.96, 2)],
                                                          [(0.03, 30, 99), (0.02, 25, 95), (0.04, 40, 99), (0.025, 20, 90)], [('halbiert', 4), ('drittelt', 9), ('viertelt', 16)]):
    Pa = 1 - Phi((xa - 10) / sa)
    zb = zq(pb / 100)
    mub = xb - zb * sb
    z = zq(0.5 + pc / 200)
    se = sc / math.sqrt(n)
    V.append(dict(sa=dm(sa), xa=dm(xa), Pa=r4(Pa), sb=dm(sb), xb=dm(xb), pb=dm(pb), zb=r3(zb), mub=r3(mub), sc=dm(sc), n=n, pc=pc, lo=r3(10 - z * se), hi=r3(10 + z * se), cw=cw, fn=fn,
                  a1A=f'$\\approx {r4(Pa)}$', a1B=f'$\\approx {r4(1 - Pa)}$', a1C=f'$\\approx {r4(1 - 2 * Pa)}$', a1D=f'$\\approx {r4(Pa / 2)}$',
                  b1A=f'$\\approx {r3(mub)}$ mm', b1B=f'$\\approx {r3(xb + zb * sb)}$ mm', b1C=f'$\\approx {r3(xb - zb * sb / 10)}$ mm' if abs(zb * sb / 10) > 0.0015 else f'$\\approx {r3(xb + 0.1)}$ mm', b1D=f'$\\approx {r3(mub + sb)}$ mm',
                  c1A=f'$[{r3(10 - z * se)}; {r3(10 + z * se)}]$', c1B=f'$[{r3(10 - z * sc)}; {r3(10 + z * sc)}]$', c1C=f'$[{r3(10 - zq(pc / 100) * se)}; {r3(10 + zq(pc / 100) * se)}]$',
                  c1D=f'$[{r3(10 - z * sc / n)}; {r3(10 + z * sc / n)}]$',
                  c2A=f'${fn}$', c2B=f'${round(fn ** 0.5)}$', c2C=f'$\\frac{{1}}{{{fn}}}$', c2D=f'${fn * 2}$'))
T.write(V)
