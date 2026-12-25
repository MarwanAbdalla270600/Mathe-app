"""Altmatura BHS, Nebentermin 2 2016 (2016-PT3) – Teil B: HUM (Fairtrade, Fruchtsäfte, Kunst und Kaffee) und HTL
(Seile, Snowboard, Widerstände). Diagramme werden durch Gleichungen bzw. Ungleichungen ersetzt."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(16091)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def eu(x, d=2):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', '{,}').replace(' ', '\\,')


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def zq(p):
    lo, hi = -10, 10
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if Phi(m) < p else (lo, m)
    return (lo + hi) / 2


def roots3(c3, c2, c1, c0, lo=-500, hi=500, steps=20000):
    f = lambda x: ((c3 * x + c2) * x + c1) * x + c0
    out, h = [], (hi - lo) / steps
    x = lo
    for _ in range(steps):
        if f(x) == 0 or (f(x) > 0) != (f(x + h) > 0):
            a, b = x, x + h
            for _ in range(100):
                m = (a + b) / 2
                a, b = (m, b) if (f(a) > 0) == (f(m) > 0) else (a, m)
            out.append((a + b) / 2)
        x += h
    return out


# ---------------------------------------------------------------- HUM 6 Fairtrade
T = Alt('bhs-2016-PT3-B-HUM-fairtrade', 'fairtrade-umsatz-regression', 'Fairtrade: Umsatzentwicklung und Regression', ['teil b', 'lineare-regression', 'korrelation', 'prognose', 'prozent'],
        grade=11, diff=2, mins=20)
T.context = ('Jährlicher Gesamtumsatz von Fairtrade-Produkten in Österreich (in Mio. Euro):\n\n| Jahr | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 |\n|---|---|---|---|---|---|---|---|\n'
             '| Umsatz | 53 | 65 | 72 | 87 | 100 | 107 | 130 |')
T.mc('a1', 'B-HUM 5.2', 'Welche lineare Regressionsfunktion ergibt sich ($t = 0$ für 2007), und welchen Umsatz prognostiziert sie für [[o.Y]]?', 'Regression mit Technologie.',
     '$f(t) \\approx 12{,}25 t + 50{,}96$; $f([[o.tY]]) \\approx [[o.fY]]$ Mio. Euro')
T.mc('a2', 'B-HUM 5.3', 'Der Korrelationskoeffizient beträgt $r \\approx 0{,}991$. Was folgt daraus?', 'Wie nahe liegt $r$ bei $1$?', 'Es besteht ein starker positiver linearer Zusammenhang; das lineare Modell ist geeignet.')
T.mc('b1', 'B-HUM 3.5', 'Für [[o.y0]] bis 2013 gilt näherungsweise $f(t) = [[o.k]] t + [[o.d]]$ ($t$ in Jahren ab [[o.y0]]). Was bedeutet der Wert $[[o.k]]$?', 'Steigung einer linearen Funktion.',
     'Der jährliche Gesamtumsatz steigt laut Modell pro Jahr um $[[o.k]]$ Mio. Euro.')
T.mc('c1', 'A1 1.5', '2012 betrug der Umsatz an [[o.prod]] etwa [[o.s]] Mio. Euro. Wie viel Prozent des Gesamtumsatzes 2012 waren das?', 'Anteil am Wert 107.', '$\\frac{[[o.s]]}{107} \\approx [[o.pc]] \\%$')
V = []
xs, ys = list(range(7)), [53, 65, 72, 87, 100, 107, 130]
mx, my = sum(xs) / 7, sum(ys) / 7
k0 = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
d0 = my - k0 * mx
for Y, (y0, k, d), prod, s in grid([2016, 2018, 2020, 2022, 2025], [(2009, 13.6, 72), (2010, 14.2, 86), (2008, 13.1, 64)], ['Süßwaren', 'Kaffee', 'Rosen', 'Fruchtsäften'], [24, 19, 15, 12]):
    tY = Y - 2007
    fY = k0 * tY + d0
    V.append(dict(Y=Y, tY=tY, fY=dm(round(fY, 1)), y0=y0, k=dm(k), d=d, prod=prod, s=s, pc=dm(round(s / 107 * 100, 1)),
                  a1A=f'$\\approx {dm(round(fY, 1))}$ Mio. Euro', a1B=f'$\\approx {dm(round(k0 * Y + d0, 1))}$ Mio. Euro', a1C=f'$\\approx {dm(round(130 + k0 * (Y - 2013) * 2, 1))}$ Mio. Euro',
                  a1D=f'$\\approx {dm(round(53 * (130 / 53) ** (tY / 6), 1))}$ Mio. Euro',
                  a2A='starker linearer Zusammenhang, Modell geeignet', a2B='kein linearer Zusammenhang', a2C='starker negativer Zusammenhang', a2D='$99{,}1 \\%$ der Werte liegen auf der Geraden',
                  b1A=f'Zunahme um ${dm(k)}$ Mio. Euro pro Jahr', b1B=f'Zunahme um ${dm(k)} \\%$ pro Jahr', b1C=f'Umsatz von ${dm(k)}$ Mio. Euro im Jahr {y0}', b1D=f'Umsatz von ${d}$ Mio. Euro pro Jahr',
                  c1A=f'$\\approx {dm(round(s / 107 * 100, 1))} \\%$', c1B=f'$\\approx {dm(round(107 / s, 1))} \\%$', c1C=f'$\\approx {dm(round(s / 130 * 100, 1))} \\%$', c1D=f'$\\approx {dm(round(s / 107, 3))} \\%$'))
T.write(V)

# ---------------------------------------------------------------- HUM 7 Fruchtsäfte
T = Alt('bhs-2016-PT3-B-HUM-fruchtsäfte', 'fruchtsaefte-lineare-optimierung', 'Fruchtsäfte: Lineare Optimierung', ['teil b', 'lineare-optimierung', 'ungleichungen', 'zielfunktion'],
        grade=11, diff=3, mins=25)
T.context = 'Ein Unternehmen erzeugt Fruchtsäfte; $x$ und $y$ sind die pro Tag erzeugten Mengeneinheiten (ME) zweier Säfte, 1 ME = 1000 Flaschen.'
T.mc('a1', 'B-HUM 2.1', 'Insgesamt können höchstens [[o.C]] ME der beiden Säfte erzeugt werden, vom zweiten Saft maximal [[o.Y]] ME. Welche Ungleichungen gelten?', 'Kapazität und Einzelgrenze.', '$x + y \\le [[o.C]]$ und $y \\le [[o.Y]]$')
T.mc('b1', 'B-HUM 2.1', 'Welcher Punkt liegt im Lösungsbereich von $x + [[o.b1]] y \\le [[o.r1]]$, $x + [[o.b2]] y \\le [[o.r2]]$, $0 \\le x \\le [[o.xm]]$, $y \\ge 0$?', 'Punkt in alle Ungleichungen einsetzen.', '[[o.b1A]]')
T.mc('c1', 'B-HUM 2.2', 'Lösungsbereich: $x + y \\le [[o.s]]$, $y \\le [[o.ym]]$, $x \\le [[o.xmc]]$, $x, y \\ge 0$. Gewinn pro Flasche: € [[o.g1t]] bzw. € [[o.g2t]]. Wie groß ist der maximale Tagesgewinn?',
     'Zielfunktion $Z = [[o.z1]] x + [[o.z2]] y$ (in € pro ME); Eckpunkte prüfen.', 'Optimum in $([[o.xo]] \\mid [[o.yo]])$: $Z = [[o.Zo]]$ €')
T.mc('c2', 'B-HUM 2.2', 'Zusätzlich dürfen höchstens [[o.xn]] ME des ersten Safts erzeugt werden. Wie wirkt sich das auf den maximalen Gewinn aus?', 'Liegt der optimale Eckpunkt noch im Lösungsbereich?', '[[o.c2A]]')
V = []
for (C, Y), (b1, r1, b2, r2, xm), (s, ym, xmc), (g1, g2), xn in grid([(200, 40), (180, 50), (240, 60), (150, 30)], [(10, 200, 5, 125, 100), (8, 160, 4, 100, 80), (6, 180, 3, 120, 90)],
                                                                  [(120, 70, 100), (100, 60, 90), (140, 80, 110)], [(0.12, 0.20), (0.15, 0.10), (0.10, 0.25)], [60, 40]):
    verts = [(0, 0), (xmc, 0), (xmc, s - xmc), (s - ym, ym), (0, ym)]
    z1, z2 = round(g1 * 1000), round(g2 * 1000)
    best = max(verts, key=lambda v: z1 * v[0] + z2 * v[1])
    Zo = z1 * best[0] + z2 * best[1]
    pin = (xm // 2, min((r1 - xm // 2) // b1, (r2 - xm // 2) // b2) // 2)
    pout = (xm // 2, (r2 - xm // 2) // b2 + 5)
    pout2 = (xm + 10, 1)
    verts2 = [v for v in verts if v[0] <= xn] + [(xn, 0), (xn, min(ym, s - xn))]
    best2 = max(verts2, key=lambda v: z1 * v[0] + z2 * v[1])
    Z2 = z1 * best2[0] + z2 * best2[1]
    same = best[0] <= xn
    V.append(dict(C=C, Y=Y, b1=b1, r1=r1, b2=b2, r2=r2, xm=xm, s=s, ym=ym, xmc=xmc, g1t=f'{g1:.2f}'.replace('.', ','), g2t=f'{g2:.2f}'.replace('.', ','), z1=z1, z2=z2, xo=best[0], yo=best[1], Zo=eu(Zo, 0), xn=xn,
                  a1A=f'$x + y \\le {C}$, $y \\le {Y}$', a1B=f'$x + y \\ge {C}$, $y \\ge {Y}$', a1C=f'$x + y \\le {C}$, $x \\le {Y}$', a1D=f'$x \\le {C}$, $y \\le {Y}$',
                  b1A=f'$({pin[0]} \\mid {pin[1]})$', b1B=f'$({pout[0]} \\mid {pout[1]})$', b1C=f'$({pout2[0]} \\mid {pout2[1]})$', b1D=f'$({pin[0]} \\mid {-5})$',
                  c1A=f'€ ${eu(Zo, 0)}$', c1B=f'€ ${eu(z1 * xmc + z2 * ym, 0)}$', c1C=f'€ ${eu(g1 * best[0] + g2 * best[1], 2)}$',
                  c1D=f'€ ${eu(max(z1 * v[0] + z2 * v[1] for v in verts if v != best), 0)}$',
                  c2A=('Keine Änderung: Der optimale Eckpunkt liegt weiterhin im Lösungsbereich.' if same else f'Der Gewinn sinkt auf € {eu(Z2, 0).replace(chr(92) + ",", ".")}, weil der bisherige optimale Eckpunkt wegfällt.'),
                  c2B=('Der Gewinn sinkt, weil weniger erzeugt werden kann.' if same else 'Keine Änderung: Der optimale Eckpunkt liegt weiterhin im Lösungsbereich.'),
                  c2C='Der Gewinn steigt, weil der Lösungsbereich kleiner wird.', c2D='Es gibt dann keine Lösung mehr.'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Kunst und Kaffee
T = Alt('bhs-2016-PT3-B-HUM-kunst und kaffee', 'kunst-und-kaffee-erloes-gewinn', 'Kunst und Kaffee: Nachfrage, Erlös und Gewinn', ['teil b', 'preisfunktion', 'erloesfunktion', 'gewinnmaximum', 'scheitelpunkt'],
        grade=11, diff=2, mins=20)
T.context = ('Für ein Kombiangebot gilt die Preisfunktion der Nachfrage $p(x) = -[[o.s]] x + [[o.h]]$ ($x$ … Besucher/innen pro Tag, $p$ in € pro Person). '
             'Die täglichen Kosten sind $K(x) = [[o.ka]] x^2 + [[o.kb]] x + [[o.kc]]$ (in €).')
T.mc('a1', 'B-HUM 4.2', 'Wie groß ist die Sättigungsmenge?', '$p(x) = 0$.', '$x = \\frac{[[o.h]]}{[[o.s]]} = [[o.xs]]$ Besucher/innen')
T.mc('b1', 'B-HUM 4.2', 'Um welchen Betrag muss der Preis gesenkt werden, um [[o.n]] Besucher/innen pro Tag mehr zu gewinnen?', 'Steigung der Preisfunktion.', 'Um $[[o.n]] \\cdot [[o.s]] = [[o.dp]]$ € pro Person')
T.mc('c1', 'B-HUM 4.2', 'Was bedeuten die Koordinaten des Scheitelpunkts der Erlösfunktion $E(x) = p(x) \\cdot x$, und wie lauten sie?', 'Scheitel einer nach unten offenen Parabel.',
     'Bei $[[o.xE]]$ Besucher/innen ist der Erlös maximal; der maximale Erlös beträgt $[[o.EM]]$ €.')
T.mc('c2', 'B-HUM 4.2', 'Wie hoch ist der maximale Gewinn?', '$G(x) = E(x) - K(x)$, $G\'(x) = 0$.', '$G(x) = -[[o.gs]] x^2 + [[o.gl]] x - [[o.kc]]$, $x = [[o.xG]]$, $G_{max} \\approx [[o.GM]]$ €')
V = []
for (s, h), (ka, kb, kc), n in grid([(0.25, 45), (0.2, 40), (0.5, 60), (0.3, 54), (0.4, 50)], [(0.05, 12, 500), (0.1, 10, 400), (0.05, 15, 300), (0.02, 8, 600)], [10, 20, 8]):
    xE = h / (2 * s)
    EM = h * h / (4 * s)
    gs = s + ka
    gl = h - kb
    xG = gl / (2 * gs)
    GM = gl * gl / (4 * gs) - kc
    if GM <= 0:
        continue
    V.append(dict(s=dm(s), h=h, ka=dm(ka), kb=kb, kc=kc, xs=dm(h / s), n=n, dp=dm(round(n * s, 2)), xE=dm(round(xE, 2)), EM=dm(round(EM, 2)), gs=dm(round(gs, 3)), gl=gl,
                  xG=dm(round(xG, 2)), GM=dm(round(GM, 2)),
                  a1A=f'${dm(h / s)}$', a1B=f'${dm(h * s)}$', a1C=f'${dm(round(xE, 2))}$', a1D=f'${h}$',
                  b1A=f'€ ${dm(round(n * s, 2))}$', b1B=f'€ ${dm(round(n / s, 2))}$', b1C=f'€ ${dm(round(s, 2))}$', b1D=f'€ ${dm(round(h - s * n, 2))}$',
                  c1A=f'$({dm(round(xE, 2))} \\mid {dm(round(EM, 2))})$: Besucherzahl mit maximalem Erlös; maximaler Erlös', c1B=f'$({dm(round(xE, 2))} \\mid {dm(round(EM, 2))})$: Besucherzahl mit maximalem Gewinn; maximaler Gewinn',
                  c1C=f'$({dm(h / s)} \\mid 0)$: Sättigungsmenge; Erlös null', c1D=f'$({dm(round(xE, 2))} \\mid {dm(round(h / 2, 2))})$: optimale Besucherzahl; optimaler Preis',
                  c2A=f'$\\approx {dm(round(GM, 2))}$ €', c2B=f'$\\approx {dm(round(EM, 2))}$ €', c2C=f'$\\approx {dm(round(GM + kc, 2))}$ €',
                  c2D=f'$\\approx {dm(round(-s * xE * xE + h * xE - (ka * xE * xE + kb * xE + kc), 2))}$ €' if abs(xE - xG) > 0.01 else f'$\\approx {dm(round(GM / 2, 2))}$ €'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Seile
T = Alt('bhs-2016-PT3-B-HTL-seile', 'seile-kettenlinie-kraefte', 'Seile: Kettenlinie, Schnittwinkel und Seilkräfte', ['teil b', 'steigungswinkel', 'exponentialfunktion', 'schnittwinkel', 'sinussatz', 'kraefte'],
        grade=12, diff=4, mins=25)
T.context = ('Ein durchhängendes Seil wird durch $g(x) = \\frac{e^x + e^{-x}}{2}$ beschrieben und näherungsweise durch $h(x) = a x^2 + 1$; die Graphen schneiden einander bei $x = \\pm [[o.X]]$. '
             'Eine Ampel (Gewichtskraft $|\\vec G| = [[o.G]]$ N) hängt an zwei Seilen, die mit den senkrechten Hausmauern die Winkel $\\alpha = [[o.al]]°$ und $\\beta = [[o.be]]°$ einschließen.')
T.mc('a1', 'A4 4.2', 'Ein Seil verläuft zwischen $P_1 = (0 \\mid a)$ und $P_2 = (c \\mid b)$ entlang des Graphen von $f$. Was beschreibt $\\frac{b - a}{c}$, und wie berechnet man den Steigungswinkel in $P_2$?',
     'Differenzenquotient bzw. Tangentensteigung.', 'Die mittlere Steigung des Seils zwischen $P_1$ und $P_2$; $\\varphi = \\arctan(f\'(c))$.')
T.mc('b1', 'B-HTL 4.2', 'Wie groß ist $a$, und unter welchem Winkel schneiden einander $g$ und $h$ bei $x = [[o.X]]$?', '$h([[o.X]]) = g([[o.X]])$; Winkel aus $\\arctan(g\'([[o.X]])) - \\arctan(h\'([[o.X]]))$.',
     '$a \\approx [[o.a]]$; $\\arctan(g\'([[o.X]])) \\approx [[o.wg]]°$, $\\arctan(h\'([[o.X]])) \\approx [[o.wh]]°$: Schnittwinkel $\\approx [[o.ws]]°$')
T.mc('c1', 'B-HTL 2.1', 'Welche Kräfte wirken auf die beiden Seile?', 'Kräftedreieck mit dem Winkel $180° - \\alpha - \\beta$ gegenüber $\\vec G$; Sinussatz.',
     '$F_\\alpha = \\frac{[[o.G]] \\cdot \\sin([[o.be]]°)}{\\sin([[o.ga]]°)} \\approx [[o.Fa]]$ N, $F_\\beta = \\frac{[[o.G]] \\cdot \\sin([[o.al]]°)}{\\sin([[o.ga]]°)} \\approx [[o.Fb]]$ N')
V = []
for X, G, (al, be) in grid([1.5, 2, 2.5, 1.2], [1500, 1200, 2000, 800], [(71, 78), (65, 75), (70, 70), (60, 80), (75, 72)]):
    a = (math.cosh(X) - 1) / X ** 2
    wg = math.degrees(math.atan(math.sinh(X)))
    wh = math.degrees(math.atan(2 * a * X))
    ga = 180 - al - be
    Fa = G * math.sin(math.radians(be)) / math.sin(math.radians(ga))
    Fb = G * math.sin(math.radians(al)) / math.sin(math.radians(ga))
    V.append(dict(X=dm(X), G=G, al=al, be=be, ga=ga, a=dm(round(a, 4)), wg=dm(round(wg, 2)), wh=dm(round(wh, 2)), ws=dm(round(wg - wh, 2)), Fa=dm(round(Fa, 1)), Fb=dm(round(Fb, 1)),
                  a1A='mittlere Steigung; $\\varphi = \\arctan(f\'(c))$', a1B='Steigung in $P_2$; $\\varphi = \\arctan\\left(\\frac{b - a}{c}\\right)$', a1C='mittlere Steigung; $\\varphi = \\tan(f\'(c))$',
                  a1D='Höhenunterschied; $\\varphi = f\'(c)$',
                  b1A=f'$a \\approx {dm(round(a, 4))}$; $\\approx {dm(round(wg - wh, 2))}°$', b1B=f'$a \\approx {dm(round(math.cosh(X) / X ** 2, 4))}$; $\\approx {dm(round(wg - wh, 2))}°$',
                  b1C=f'$a \\approx {dm(round(a, 4))}$; $\\approx {dm(round(wg, 2))}°$', b1D=f'$a \\approx {dm(round(a, 4))}$; $\\approx {dm(round(math.degrees(math.atan(math.sinh(X) - 2 * a * X)), 2))}°$',
                  c1A=f'$\\approx {dm(round(Fa, 1))}$ N und $\\approx {dm(round(Fb, 1))}$ N', c1B=f'$\\approx {dm(round(G / 2, 1))}$ N und $\\approx {dm(round(G / 2 + 1, 1))}$ N',
                  c1C=f'$\\approx {dm(round(G * math.cos(math.radians(al)), 1))}$ N und $\\approx {dm(round(G * math.cos(math.radians(be)), 1))}$ N',
                  c1D=f'$\\approx {dm(round(G * math.sin(math.radians(be)), 1))}$ N und $\\approx {dm(round(G * math.sin(math.radians(al)), 1))}$ N'))
for v in V:
    if v['al'] == v['be']:
        v['c1B'] = f'$\\approx {dm(round(v["G"] / 2, 1))}$ N und $\\approx {dm(round(v["G"] / 2, 1))}$ N'
T.write(V)

# ---------------------------------------------------------------- HTL 8 Snowboard
T = Alt('bhs-2016-PT3-B-HTL-snowboard', 'snowboard-polynom-gewinn', 'Snowboard: Polynomfunktion und Gewinn', ['teil b', 'polynomfunktion', 'gleichungssystem', 'gewinnfunktion', 'gewinnbereich'],
        grade=12, diff=3, mins=25)
T.context = ('Ein Snowboard-Design enthält den Graphen einer Polynomfunktion 4. Grades $f$ mit einer Nullstelle bei $x = [[o.n0]]$, einem Hochpunkt $([[o.xh]] \\mid [[o.yh]])$ und einem Tiefpunkt $([[o.xt]] \\mid [[o.yt]])$ (in cm). '
             'Für eine limitierte Serie gilt $K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x + [[o.k0]]$ und $E(x) = [[o.p]] x$ ($x$ in ME, Beträge in GE).')
T.mc('a1', 'B-HTL 3.3', 'Welches Gleichungssystem bestimmt die Koeffizienten von $f$?', 'Nullstelle, zwei Punkte und zwei waagrechte Tangenten.',
     '$f([[o.n0]]) = 0$, $f([[o.xh]]) = [[o.yh]]$, $f\'([[o.xh]]) = 0$, $f([[o.xt]]) = [[o.yt]]$, $f\'([[o.xt]]) = 0$')
T.mc('c1', 'A4 4.4', 'Wie groß ist der maximale Gewinn?', '$G(x) = E(x) - K(x)$, $G\'(x) = 0$.', '$G\'(x) = 0 \\Rightarrow x \\approx [[o.xm]]$; $G_{max} \\approx [[o.Gm]]$ GE')
T.mc('c2', 'A3 3.8', 'Wie lautet der Gewinnbereich?', 'Positive Nullstellen von $G$.', '$\\lbrack [[o.u]]; [[o.o]] \\rbrack$ ME (gerundet)')
V = []
for (n0, xh, yh, xt, yt), (k3, k2, k1, k0), p in grid([(22, 38, 15, 47, 13), (20, 35, 14, 45, 12), (24, 40, 16, 50, 13), (18, 36, 15, 46, 11)],
                                                    [(0.27, 15, 591.67, 10000), (0.3, 16, 600, 9000), (0.25, 14, 580, 11000)], [1000, 950, 1100, 1050]):
    c3, c2, c1, c0 = -k3, k2, p - k1, -k0
    G = lambda x: ((c3 * x + c2) * x + c1) * x + c0
    disc = 4 * c2 * c2 - 12 * c3 * c1
    xm = (-2 * c2 - math.sqrt(disc)) / (6 * c3)
    zs = sorted(z for z in roots3(c3, c2, c1, c0, 0, 300) if z > 0)
    if len(zs) < 2:
        continue
    V.append(dict(n0=n0, xh=xh, yh=yh, xt=xt, yt=yt, k3=dm(k3), k2=k2, k1=dm(k1), k0=eu(k0, 0), p=eu(p, 0), xm=dm(round(xm, 2)), Gm=dm(round(G(xm), 2)), u=dm(round(zs[0], 1)), o=dm(round(zs[1], 1)),
                  a1A=f'$f({n0}) = 0$, $f({xh}) = {yh}$, $f\'({xh}) = 0$, $f({xt}) = {yt}$, $f\'({xt}) = 0$', a1B=f'$f({n0}) = 0$, $f({xh}) = {yh}$, $f\'\'({xh}) = 0$, $f({xt}) = {yt}$, $f\'\'({xt}) = 0$',
                  a1C=f'$f(0) = {n0}$, $f({xh}) = {yh}$, $f\'({xh}) = 0$, $f({xt}) = {yt}$, $f\'({xt}) = 0$', a1D=f'$f({n0}) = 0$, $f({yh}) = {xh}$, $f\'({yh}) = 0$, $f({yt}) = {xt}$, $f\'({yt}) = 0$',
                  c1A=f'$\\approx {dm(round(G(xm), 2))}$ GE', c1B=f'$\\approx {dm(round(p * xm, 2))}$ GE', c1C=f'$\\approx {dm(round(G(xm) + k0, 2))}$ GE', c1D=f'$\\approx {dm(round(xm, 2))}$ GE',
                  c2A=f'$\\lbrack {dm(round(zs[0], 1))}; {dm(round(zs[1], 1))} \\rbrack$', c2B=f'$\\lbrack 0; {dm(round(zs[1], 1))} \\rbrack$', c2C=f'$\\lbrack {dm(round(zs[0], 1))}; {dm(round(xm, 1))} \\rbrack$',
                  c2D=f'$\\lbrack {dm(round(xm, 1))}; {dm(round(zs[1], 1))} \\rbrack$'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Widerstände
T = Alt('bhs-2016-PT3-B-HTL-widerstände', 'widerstaende-normalverteilung-komplex', 'Widerstände: Normalverteilung und komplexe Widerstände',
        ['teil b', 'normalverteilung', 'stichprobenmittelwert', 'zufallsstreubereich', 'komplexe-zahlen'], grade=13, diff=3, mins=25)
T.context = 'Die Widerstandswerte elektrischer Widerstände sind normalverteilt.'
T.mc('a1', 'B-HTL 5.2', 'Bei $\\mu = [[o.mu]]$ Ω und $\\sigma = [[o.sg]]$ Ω werden [[o.n]] Widerstände geprüft. In welchem um $\\mu$ symmetrischen Bereich liegt der Stichprobenmittelwert mit $[[o.lv]] \\%$ Wahrscheinlichkeit?',
     '$\\mu \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$.', '$[[o.mu]] \\pm [[o.z]] \\cdot \\frac{[[o.sg]]}{\\sqrt{[[o.n]]}}$: $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$ Ω')
T.mc('b1', 'B-HTL 5.1', 'Bei anderen Widerständen gilt $\\mu = [[o.m2]]$ Ω, $\\sigma = [[o.s2]]$ Ω. Wie groß ist $P(X \\le [[o.x0]])$?', 'Verteilungsfunktion der Normalverteilung.', '$P(X \\le [[o.x0]]) \\approx [[o.P]]$')
T.mc('c1', 'B-HTL 1.2', 'Für eine RLC-Serienschaltung gilt $Z = R + j \\omega L + \\frac{1}{j \\omega C}$. Bei welcher Kreisfrequenz ist $Z$ reell, wenn $L = [[o.L]]$ H und $C = [[o.C]]$ µF?',
     '$\\frac{1}{j \\omega C} = -j \\frac{1}{\\omega C}$; Imaginärteil null.', '$\\omega L = \\frac{1}{\\omega C} \\Rightarrow \\omega = \\frac{1}{\\sqrt{L C}} \\approx [[o.w]]$ s⁻¹')
T.mc('d1', 'B-HTL 1.2', 'Warum ist $z \\cdot z^*$ für $z = a + b j$ stets reell?', 'Ausmultiplizieren, $j^2 = -1$.', '$(a + b j)(a - b j) = a^2 - b^2 j^2 = a^2 + b^2 \\in \\mathbb{R}$')
V = []
for (mu, sg), n, lv, (m2, s2, x0), (L, C) in grid([(100, 3.2), (220, 5), (470, 9.4), (1000, 20)], [20, 25, 16], [90, 95, 99], [(654, 8, 650), (330, 6, 340), (560, 11, 545)], [(0.1, 10), (0.5, 2), (0.2, 47)]):
    z = zq(0.5 + lv / 200)
    e = z * sg / math.sqrt(n)
    P = Phi((x0 - m2) / s2)
    w = 1 / math.sqrt(L * C * 1e-6)
    V.append(dict(mu=mu, sg=dm(sg), n=n, lv=lv, z=dm(round(z, 3)), lo=dm(round(mu - e, 2)), hi=dm(round(mu + e, 2)), m2=m2, s2=s2, x0=x0, P=dm(round(P, 4)), L=dm(L), C=C, w=dm(round(w, 1)),
                  a1A=f'$\\lbrack {dm(round(mu - e, 2))}; {dm(round(mu + e, 2))} \\rbrack$', a1B=f'$\\lbrack {dm(round(mu - z * sg, 2))}; {dm(round(mu + z * sg, 2))} \\rbrack$',
                  a1C=f'$\\lbrack {dm(round(mu - z * sg / n, 2))}; {dm(round(mu + z * sg / n, 2))} \\rbrack$', a1D=f'$\\lbrack {dm(round(mu - sg / math.sqrt(n), 2))}; {dm(round(mu + sg / math.sqrt(n), 2))} \\rbrack$',
                  b1A=f'$\\approx {dm(round(P, 4))}$', b1B=f'$\\approx {dm(round(1 - P, 4))}$', b1C=f'$\\approx {dm(round(abs(x0 - m2) / s2, 4))}$', b1D=f'$\\approx {dm(round(Phi((x0 - m2) / s2 / 2), 4))}$',
                  c1A=f'$\\approx {dm(round(w, 1))}$ s⁻¹', c1B=f'$\\approx {dm(round(1 / (L * C * 1e-6), 1))}$ s⁻¹', c1C=f'$\\approx {dm(round(math.sqrt(L * C * 1e-6), 5))}$ s⁻¹', c1D=f'$\\approx {dm(round(w / (2 * math.pi), 1))}$ s⁻¹',
                  d1A='$z \\cdot z^* = a^2 + b^2$', d1B='$z \\cdot z^* = a^2 - b^2$', d1C='$z \\cdot z^* = 2 a b j$', d1D='$z \\cdot z^* = a^2 + 2 a b j - b^2$'))
T.write(V)
