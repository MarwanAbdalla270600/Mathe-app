"""Altmatura BHS, Haupttermin 2020 (2020-PT1) – Teil B: HUM (Fruchtsaftproduktion, Lagerhalle) und HTL (Blumentopf,
Bitterfelder Bogen, Hochstuhl für Kleinkinder). Ablesen und Einzeichnen in Grafiken entfällt."""
import math, statistics, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, roots, gauss, zq, r0, r1, r2, r3, r4

seed(20011)
TQ = {7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201}  # t-Quantile 0,975


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- HUM 7 Fruchtsaftproduktion
T = Alt('bhs-2020-PT1-B-HUM-fruchtsaftproduktion', 'fruchtsaft-kostenkehre-grenzgewinn', 'Fruchtsaftproduktion: Kostenkehre, Erlös und Grenzgewinn', ['teil b', 'kostenfunktion', 'kostenkehre', 'erloesfunktion', 'grenzgewinn'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen produziert Fruchtsaft ($x$ in hl, Beträge in €).'
T.mc('a1', 'B-HUM 4.3', 'Für $K(x) = a x^3 + b x^2 + [[o.c]] x + [[o.F]]$ betragen die Grenzkosten bei [[o.xk]] hl [[o.Gk]] €/hl, und es gilt $K\'\'([[o.xk]]) = 0$. Was bedeutet [[o.xk]], und wie lauten $a$ und $b$?',
     '$K\'([[o.xk]]) = [[o.Gk]]$ und $K\'\'([[o.xk]]) = 0$.', 'Kostenkehre bei [[o.xk]] hl; $a = [[o.a]]$, $b = [[o.b]]$')
T.gap('c1', 'B-HUM 4.2', 'Für $E(x) = a x^2 + b x$ gilt: Der Koeffizient $a$ muss [[1]] sein, weil der Graph von $E$ [[2]].', 'Erlös hat ein Maximum.', 'negativ; nach unten geöffnet ist')
T.mc('d1', 'B-HUM 4.2', 'Es gilt $G\'(x) = -[[o.g2]] x^2 - [[o.g1]] x + [[o.g0]]$, die Fixkosten betragen € [[o.Ft]]. Bei welcher Absatzmenge ist der Gewinn maximal, und in welchem Bereich beträgt er mindestens € [[o.Gmt]]?',
     'Nullstelle von $G\'$; $G(x) = -\\frac{[[o.g2]]}{3} x^3 - \\frac{[[o.g1]]}{2} x^2 + [[o.g0]] x - [[o.F]]$.', 'Maximum bei $\\approx [[o.xm]]$ hl; $G \\ge [[o.Gmt]]$ für $[[o.u]] \\le x \\le [[o.o]]$ hl')
V = []
for (c, F, xk, Gk), (g2, g1, g0, Gm) in grid([(105, 1215, 25, 30), (90, 1000, 20, 30), (120, 1500, 30, 30), (80, 900, 15, 35), (100, 1200, 25, 25)],
                                              [(0.12, 4, 220, 1000), (0.09, 3, 180, 800), (0.15, 5, 260, 1200), (0.06, 2, 150, 1500), (0.12, 3, 200, 900)]):
    a, b = gauss([[3 * xk * xk, 2 * xk], [6 * xk, 2]], [Gk - c, 0])
    xm = (-g1 + math.sqrt(g1 * g1 + 4 * g2 * g0)) / (2 * g2)
    G = lambda x: -g2 / 3 * x ** 3 - g1 / 2 * x ** 2 + g0 * x - F
    rr = roots(lambda x: G(x) - Gm, 0, 200)
    if len(rr) != 2:
        continue
    V.append(dict(c=c, F=F, Ft=et(F, 0), xk=xk, Gk=Gk, a=r4(a), b=r4(b), g2=dm(g2), g1=g1, g0=g0, Gmt=et(Gm, 0), xm=r2(xm), u=r2(rr[0]), o=r2(rr[1]),
                  a1A=f'Kostenkehre; $a = {r4(a)}$, $b = {r4(b)}$', a1B=f'Betriebsoptimum; $a = {r4(a)}$, $b = {r4(b)}$', a1C=f'Kostenkehre; $a = {r4(-a)}$, $b = {r4(-b)}$',
                  a1D=f'Kostenkehre; $a = {r4(a * 3)}$, $b = {r4(b)}$',
                  c1g1a='negativ', c1g1b='positiv', c1g1c='gleich null', c1g2a='nach unten geöffnet ist', c1g2b='durch den Ursprung geht', c1g2c='keinen Wendepunkt hat',
                  d1A=f'$\\approx {r2(xm)}$ hl; $[{r2(rr[0])}; {r2(rr[1])}]$', d1B=f'$\\approx {r2(xm)}$ hl; $[0; {r2(rr[1])}]$', d1C=f'$\\approx {r2(g0 / g1)}$ hl; $[{r2(rr[0])}; {r2(rr[1])}]$',
                  d1D=f'$\\approx {r2(xm)}$ hl; $[{r2(rr[0] / 2)}; {r2(xm)}]$'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Lagerhalle
T = Alt('bhs-2020-PT1-B-HUM-lagerhalle', 'lagerhalle-ruecklagen-quartalsraten', 'Lagerhalle: Rücklagen, Quartalsraten und Tilgungsplan', ['teil b', 'finanzmathematik', 'zinseszins', 'rentenrechnung', 'tilgungsplan'],
        grade=12, diff=3, mins=25)
T.context = 'Für den Kauf einer Lagerhalle benötigt ein Unternehmen € [[o.St]].'
T.mc('a1', 'B-HUM 3.1', 'Vor 4 Jahren wurden € [[o.A4t]], vor 3 Jahren € [[o.A3t]] zurückgelegt ($[[o.i]] \\%$ p. a.). Wie viel fehlt heute noch?', '$X = [[o.S]] - [[o.A4]] q^4 - [[o.A3]] q^3$.', '$X \\approx [[o.X]]$ €')
T.mc('b1', 'B-HUM 3.4', 'Ein Kredit über die volle Summe wird mit [[o.n]] nachschüssigen Quartalsraten bei $[[o.iq]] \\%$ p. q. getilgt. Wie hoch ist eine Rate?', 'Barwert der Rente = Kredit.', '$R \\approx [[o.R]]$ €')
T.mc('c1', 'B-HUM 3.4', 'Im Tilgungsplan eines anderen Angebots steht für Jahr 1: Zinsen € [[o.Z1t]], Tilgung € −[[o.Z1t]], Annuität € 0, Restschuld € [[o.R1t]]. Im Jahr 2 sinkt die Restschuld wieder auf € [[o.St]]. Wie lauten Zinssatz und Zeile für Jahr 2?',
     'Zinssatz = Zinsen / Kredit; Tilgung in Jahr 2 = [[o.Z1t]].', '$i = [[o.ic]] \\%$; Jahr 2: Zinsen $[[o.Z2]]$ €, Tilgung $[[o.Z1]]$ €, Annuität $[[o.A2]]$ €')
V = []
for S, (A4, A3, i), (n, iq), ic in grid([180000, 150000, 240000, 200000], [(50000, 70000, 2.5), (40000, 60000, 2), (60000, 50000, 3), (30000, 80000, 1.5)], [(40, 1), (32, 1.2), (48, 0.8), (40, 0.75)], [3, 2.5, 4, 3.5]):
    q = 1 + i / 100
    X = S - A4 * q ** 4 - A3 * q ** 3
    if X <= 0:
        continue
    R_ = S * iq / 100 / (1 - (1 + iq / 100) ** -n)
    Z1 = S * ic / 100
    Z2 = (S + Z1) * ic / 100
    V.append(dict(St=et(S, 0), S=eu(S, 0), A4t=et(A4, 0), A3t=et(A3, 0), A4=eu(A4, 0), A3=eu(A3, 0), i=dm(i), X=eu(X), n=n, iq=dm(iq), R=eu(R_), Z1t=et(Z1, 0), R1t=et(S + Z1, 0), ic=dm(ic), Z2=eu(Z2),
                  Z1=eu(Z1), A2=eu(Z1 + Z2),
                  a1A=f'$\\approx {eu(X)}$ €', a1B=f'$\\approx {eu(S - A4 - A3)}$ €', a1C=f'$\\approx {eu(S - A4 * q ** 3 - A3 * q ** 4)}$ €', a1D=f'$\\approx {eu(S - (A4 + A3) * q ** 4)}$ €',
                  b1A=f'$\\approx {eu(R_)}$ €', b1B=f'$\\approx {eu(S / n)}$ €', b1C=f'$\\approx {eu(S * iq / 100 / ((1 + iq / 100) ** n - 1))}$ €', b1D=f'$\\approx {eu(S * iq * 4 / 100 / (1 - (1 + iq * 4 / 100) ** -(n // 4)))}$ €',
                  c1A=f'${dm(ic)} \\%$; ${eu(Z2)}$; ${eu(Z1)}$; ${eu(Z1 + Z2)}$', c1B=f'${dm(ic)} \\%$; ${eu(Z1)}$; ${eu(Z1)}$; ${eu(2 * Z1)}$', c1C=f'${dm(ic)} \\%$; ${eu(Z2)}$; $0$; ${eu(Z2)}$',
                  c1D=f'${r2(Z1 / (S + Z1) * 100)} \\%$; ${eu(Z2)}$; ${eu(Z1)}$; ${eu(Z1 + Z2)}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 6 Blumentopf
T = Alt('bhs-2020-PT1-B-HTL-blumentopf', 'blumentopf-rotationsvolumen-normalverteilung', 'Blumentopf: Rotationsvolumen, Normalverteilung und Erlös', ['teil b', 'rotationskoerper', 'gerade-funktion', 'normalverteilung', 'quadratische-ungleichung'],
        grade=12, diff=3, mins=25)
T.context = 'Die Innenwand eines Blumentopfs entsteht durch Rotation des Graphen von $f(x) = \\frac{[[o.hh]]}{[[o.R]]^6} x^6 + [[o.b]]$ ($-[[o.R]] \\le x \\le [[o.R]]$, Angaben in cm) um die $y$-Achse.'
T.mc('a1', 'B-HTL 4.7', 'Warum ist $f$ gerade, und wie groß ist das Innenvolumen?', '$f(-x) = f(x)$; $V = \\pi \\int_{[[o.b]]}^{[[o.H]]} x^2 \\, dy$.', 'Nur gerade Potenz von $x$; $V \\approx [[o.V]]$ cm³')
T.mc('b1', 'B-HTL 5.2', 'Stangenlängen sind normalverteilt mit $\\mu = [[o.mu]]$ cm; $[[o.pp]] \\%$ der Stangen sind höchstens [[o.xs]] cm lang. Wie groß ist $\\sigma$?', '$\\sigma = \\frac{x - \\mu}{z}$.', '$\\sigma \\approx [[o.sg]]$ cm')
T.mc('c1', 'B-HTL 3.3', 'Für $E(x) = [[o.e1]] x - [[o.e2]] x^2$: In welchem größtmöglichen Intervall beträgt der Erlös mindestens [[o.Em]] GE?', 'Quadratische Ungleichung lösen.', '$\\lbrack [[o.u]]; [[o.o]] \\rbrack$')
V = []
for (R, H, b), (mu, pp, xs), (e1, e2, Em) in grid([(19, 40, 3), (15, 30, 2), (20, 35, 4), (12, 25, 2), (17, 38, 3)], [(150, 92.3, 151), (120, 95, 121), (200, 90, 202), (180, 97.5, 181)],
                                                [(20, 0.12, 100), (30, 0.2, 200), (25, 0.1, 300), (18, 0.15, 150)]):
    Vol = 0.75 * math.pi * R * R * (H - b)
    sg = (xs - mu) / zq(pp / 100)
    disc = e1 * e1 - 4 * e2 * Em
    if disc <= 0:
        continue
    u, o = (e1 - math.sqrt(disc)) / (2 * e2), (e1 + math.sqrt(disc)) / (2 * e2)
    V.append(dict(hh=H - b, R=R, b=b, H=H, V=eu(Vol, 1), mu=mu, pp=dm(pp), xs=xs, sg=r3(sg), e1=e1, e2=dm(e2), Em=Em, u=r2(u), o=r2(o),
                  a1A=f'gerade Potenz; $\\approx {eu(Vol, 1)}$ cm³', a1B=f'gerade Potenz; $\\approx {eu(math.pi * R * R * (H - b), 1)}$ cm³', a1C=f'gerade Potenz; $\\approx {eu(math.pi * R * R * H * 0.75, 1)}$ cm³',
                  a1D=f'ungerade Potenz; $\\approx {eu(Vol, 1)}$ cm³',
                  b1A=f'$\\approx {r3(sg)}$ cm', b1B=f'$\\approx {r3((xs - mu) * zq(pp / 100))}$ cm', b1C=f'$\\approx {r3((xs - mu) / zq(0.5 + pp / 200))}$ cm', b1D=f'$\\approx {r3(sg * 2)}$ cm',
                  c1A=f'$[{r2(u)}; {r2(o)}]$', c1B=f'$[0; {r2(o)}]$', c1C=f'$[{r2(u)}; {r2(e1 / e2)}]$', c1D=f'$[{r2(u)}; {r2(e1 / (2 * e2))}]$'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Bitterfelder Bogen
T = Alt('bhs-2020-PT1-B-HTL-bitterfelder bogen', 'bitterfelder-bogen-kreis-exponential', 'Bitterfelder Bogen: Kreisbogen, Exponentialfunktion und Vertrauensbereich', ['teil b', 'kreis', 'exponentialfunktion', 'bogenlaenge', 'vertrauensbereich'],
        grade=12, diff=4, mins=30)
T.context = 'Der Bitterfelder Bogen ist eine Stahlkonstruktion aus mehreren Bögen ($x$, $y$ in m).'
T.mc('a1', 'B-HTL 2.1', 'Ein Kreisbogen hat die halbe Sehnenlänge $a$ und die Bogenhöhe $h$. Wie lautet der Radius $r$, und wie groß ist er für $a = [[o.a]]$ m und $h = [[o.h]]$ m?', '$r^2 = a^2 + (r - h)^2$.',
     '$r = \\frac{a^2}{2h} + \\frac{h}{2} \\approx [[o.r]]$ m')
T.mc('b1', 'B-HTL 3.3', 'Der Bogen wird durch $f(x) = [[o.A]] \\cdot (1 - e^{\\frac{x - [[o.L]]}{[[o.k]]}})$ ($0 \\le x \\le [[o.L]]$) und das Spiegelbild $g$ an der $y$-Achse beschrieben. Auf $[[o.hp]]$ m Höhe liegt eine Plattform $PQ$. Wie lang ist $PQ$, und unter welchem Winkel $\\alpha$ schneiden sich $f$ und $g$?',
     '$f(x) = [[o.hp]]$; Steigungswinkel von $f$ bei $x = 0$, dann $\\alpha = 180° - 2 \\cdot |\\varphi|$.', '$\\overline{PQ} \\approx [[o.PQ]]$ m; $\\alpha \\approx [[o.al]]°$')
T.mc('b2', 'B-HTL 4.7', 'Was berechnet $2 \\int_0^{[[o.L]]} \\sqrt{1 + f\'(x)^2} \\, dx \\approx [[o.BL]]$?', 'Formel für die Bogenlänge.', 'Die Länge des gesamten Bogens ($\\approx [[o.BL]]$ m).')
T.mc('d1', 'B-HTL 5.4', 'Gemessene Maximalpulse: [[o.data]]. Wie lautet der zweiseitige 95-%-Vertrauensbereich für den Erwartungswert (Normalverteilung, $t_{[[o.df]];0{,}975} = [[o.tq]]$)?',
     '$\\bar{x} \\pm t \\cdot \\frac{s}{\\sqrt{n}}$ mit der Stichprobenstandardabweichung $s$.', '$\\bar{x} \\approx [[o.mx]]$, $s \\approx [[o.sd]]$: $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$')
V = []
for (a, h), (A, L, k, hp), data in grid([(40, 25), (30, 20), (50, 22), (35, 28), (45, 18)], [(30, 35, 13, 21), (28, 32, 12, 20), (32, 38, 14, 24), (25, 30, 10, 18)],
                                        [(182, 192, 183, 185, 189, 185, 179, 189, 192), (175, 181, 178, 184, 179, 183, 180, 186), (190, 186, 193, 188, 191, 187, 194, 189, 192, 185),
                                         (170, 176, 172, 178, 174, 171, 177, 175, 173, 179, 172), (184, 188, 181, 190, 186, 183, 187, 189)]):
    r = a * a / (2 * h) + h / 2
    f = lambda x: A * (1 - math.exp((x - L) / k))
    fd = lambda x: -A / k * math.exp((x - L) / k)
    xp = L + k * math.log(1 - hp / A)
    phi = math.degrees(math.atan(abs(fd(0))))
    al = 180 - 2 * phi
    BL = 2 * simpson(lambda x: math.sqrt(1 + fd(x) ** 2), 0, L)
    n = len(data)
    mx, sd = statistics.mean(data), statistics.stdev(data)
    tq = TQ[n - 1]
    V.append(dict(a=a, h=h, r=r2(r), A=A, L=L, k=k, hp=hp, PQ=r2(2 * xp), al=r2(al), BL=r2(BL), data=', '.join(str(d) for d in data), df=n - 1, tq=dm(tq), mx=r2(mx), sd=r2(sd),
                  lo=r1(mx - tq * sd / math.sqrt(n)), hi=r1(mx + tq * sd / math.sqrt(n)),
                  a1A=f'$\\approx {r2(r)}$ m', a1B=f'$\\approx {r2(a * a / (2 * h))}$ m', a1C=f'$\\approx {r2((a * a + h * h) / h)}$ m', a1D=f'$\\approx {r2(math.hypot(a, h))}$ m',
                  b1A=f'$\\approx {r2(2 * xp)}$ m; $\\approx {r2(al)}°$', b1B=f'$\\approx {r2(xp)}$ m; $\\approx {r2(al)}°$', b1C=f'$\\approx {r2(2 * xp)}$ m; $\\approx {r2(2 * phi)}°$',
                  b1D=f'$\\approx {r2(2 * xp)}$ m; $\\approx {r2(180 - phi)}°$',
                  b2A='Länge des Bogens', b2B='Fläche unter dem Bogen', b2C='Höhe des Bogens', b2D='Volumen des Bogens',
                  d1A=f'$[{r1(mx - tq * sd / math.sqrt(n))}; {r1(mx + tq * sd / math.sqrt(n))}]$', d1B=f'$[{r1(mx - 1.96 * sd)}; {r1(mx + 1.96 * sd)}]$',
                  d1C=f'$[{r1(mx - tq * sd / n)}; {r1(mx + tq * sd / n)}]$', d1D=f'$[{r1(mx - tq * sd)}; {r1(mx + tq * sd)}]$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Hochstuhl für Kleinkinder
T = Alt('bhs-2020-PT1-B-HTL-hochstuhl für kleinkinder', 'hochstuhl-polynom-flaeche', 'Hochstuhl für Kleinkinder: Rückenlehne als Polynom', ['teil b', 'polynomfunktion', 'gleichungssystem', 'integral', 'flaecheninhalt'],
        grade=12, diff=3, mins=20)
T.context = 'Die obere Begrenzung einer Rückenlehne ist $f(x) = a x^4 + b x^2 + c$ ($x$, $f(x)$ in cm); die untere entsteht durch Spiegelung an der $x$-Achse. Die Lehne reicht von $x = -[[o.p]]$ bis $x = [[o.p]]$.'
T.mc('b1', 'B-HTL 3.2', 'Der Graph geht durch $Q = (0 \\mid [[o.q]])$ und $P = ([[o.p]] \\mid [[o.y]])$, in $P$ verläuft die Tangente waagrecht. Welche Koeffizienten ergeben sich?',
     '$f(0) = [[o.q]]$, $f([[o.p]]) = [[o.y]]$, $f\'([[o.p]]) = 0$.', '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c = [[o.q]]$')
T.mc('b2', 'B-HTL 4.6', 'Wie groß ist der Flächeninhalt der Rückenlehne?', '$A = 2 \\int_{-[[o.p]]}^{[[o.p]]} f(x) \\, dx$.', '$A \\approx [[o.A]]$ cm²')
V = []
for p in [21, 18, 20, 22, 24, 19]:
    for q, y in [(10, 6), (12, 7), (9, 5), (11, 8), (14, 9)]:
        a = (q - y) / p ** 4
        b = -2 * a * p * p
        F = lambda x: a * x ** 5 / 5 + b * x ** 3 / 3 + q * x
        A = 4 * F(p)
        V.append(dict(p=p, q=q, y=y, a=dm(round(a, 7)), b=r4(b), A=r1(A),
                      b1A=f'$a \\approx {dm(round(a, 7))}$, $b \\approx {r4(b)}$', b1B=f'$a \\approx {dm(round(-a, 7))}$, $b \\approx {r4(-b)}$', b1C=f'$a \\approx {dm(round(a, 7))}$, $b \\approx {r4(b / 2)}$',
                      b1D=f'$a \\approx {dm(round(2 * a, 7))}$, $b \\approx {r4(b)}$',
                      b2A=f'$\\approx {r1(A)}$ cm²', b2B=f'$\\approx {r1(A / 2)}$ cm²', b2C=f'$\\approx {r1(4 * p * q)}$ cm²', b2D=f'$\\approx {r1(2 * p * (q + y))}$ cm²'))
T.write(V)
