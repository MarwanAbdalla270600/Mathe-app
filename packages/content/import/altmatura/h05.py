"""Altmatura BHS, Haupttermin 2017 (2017-PT1) – Teil B: HUM (Catering, Lampenproduktion, Seegrundstück) und HTL
(Bodenunebenheiten, Prismen und Linsen, Leistungsdiagnostik im Sport). Grafiken werden durch Gleichungen ersetzt;
Dreieckspannung (Fourier-Reihe am Graphen) bleibt offen."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(17061)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def eu(x, d=2):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', '{,}').replace(' ', '\\,')


def et(x, d=2):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')


def gauss(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def solve(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if (f(lo) > 0) == (f(m) > 0):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def zq(p):
    return solve(lambda z: Phi(z) - p, -10, 10)


def sci(x, d=2):
    e = math.floor(math.log10(abs(x)))
    return f'{dm(round(x / 10 ** e, d))} \\cdot 10^{{{e}}}'


# ---------------------------------------------------------------- HUM 6 Catering
T = Alt('bhs-2017-PT1-B-HUM-catering', 'catering-lineare-optimierung', 'Catering: Ungleichungen und Optimierung', ['teil b', 'lineare-optimierung', 'ungleichungen', 'zielfunktion', 'schnittpunkt'],
        grade=11, diff=3, mins=25)
T.context = 'Eine Schülergruppe liefert $x$ Stück pikantes Fingerfood und $y$ Stück Dessert für Events.'
T.mc('a1', 'B-HUM 2.1', 'Insgesamt sollen mindestens [[o.N]] Stück geliefert werden, höchstens [[o.D]] davon Dessert, und mindestens [[o.mw]] so viel Fingerfood wie Dessert. Welche Ungleichungen gelten?',
     'Drei Bedingungen übersetzen.', '$x + y \\ge [[o.N]]$, $y \\le [[o.D]]$, $x \\ge [[o.m]] y$')
T.mc('b1', 'B-HUM 2.2', 'Für ein anderes Event gilt $x + y \\ge [[o.S]]$, $y \\ge [[o.ym]]$, $x \\ge 2y$, $x \\le [[o.xM]]$. Ein Stück Fingerfood kostet € [[o.c1t]], ein Dessert € [[o.c2t]]. Bei welchen Mengen sind die Kosten minimal?',
     'Zielfunktion $Z = [[o.c1]] x + [[o.c2]] y$ minimieren; Eckpunkte prüfen.', 'Minimum bei $x = [[o.xo]]$, $y = [[o.ym]]$: $Z = [[o.Zo]]$ €')
T.mc('c1', 'B-HUM 2.2', 'Der maximale Gewinn liegt im Schnittpunkt der Begrenzungsgeraden durch $([[o.zero]] \\mid [[o.b1]])$ und $([[o.dx]] \\mid [[o.b1d]])$ bzw. durch $(0 \\mid [[o.s2]])$ und $([[o.s2]] \\mid 0)$. Welche Stückzahlen sind optimal?',
     'Beide Geradengleichungen aufstellen und gleichsetzen.', '$y = -\\frac{[[o.dy]]}{[[o.dx]]} x + [[o.b1]]$ und $y = -x + [[o.s2]]$ $\\Rightarrow x = [[o.xs]]$, $y = [[o.ys]]$')
V = []
for (N, D, m), (S, ym, c1, c2), (b1, dx, dy, s2) in grid([(270, 100, 2), (300, 80, 3), (240, 90, 2), (320, 120, 2)], [(360, 60, 0.8, 1), (300, 50, 0.7, 1.2), (330, 40, 0.9, 1.1), (390, 70, 0.6, 0.9)],
                                                         [(220, 70, 20, 360), (200, 60, 20, 340), (240, 80, 30, 400), (180, 90, 30, 300)]):
    xo = S - ym
    xs = (s2 - b1) / (1 - dy / dx)
    ys = s2 - xs
    if abs(xs - round(xs)) > 1e-9:
        continue
    alt = [(xo, ym), (2 * S / 3, S / 3), (S - 0, 0)]
    V.append(dict(N=N, D=D, m=m, mw='doppelt' if m == 2 else 'dreimal', S=S, ym=ym, xM=xo + 20, c1t=f'{c1:.2f}'.replace('.', ','), c2t=f'{c2:.2f}'.replace('.', ','), c1=dm(c1), c2=dm(c2), xo=xo,
                  Zo=dm(round(c1 * xo + c2 * ym, 2)), zero=0, b1=b1, dx=dx, dy=dy, b1d=b1 - dy, s2=s2, xs=round(xs), ys=round(ys),
                  a1A=f'$x + y \\ge {N}$, $y \\le {D}$, $x \\ge {m} y$', a1B=f'$x + y \\le {N}$, $y \\le {D}$, $x \\ge {m} y$', a1C=f'$x + y \\ge {N}$, $y \\le {D}$, $y \\ge {m} x$',
                  a1D=f'$x + y \\ge {N}$, $x \\le {D}$, $x \\ge {m} y$',
                  b1A=f'$x = {xo}$, $y = {ym}$', b1B=f'$x = {round(2 * S / 3)}$, $y = {round(S / 3)}$', b1C=f'$x = {xo + 20}$, $y = {ym}$', b1D=f'$x = {2 * ym}$, $y = {ym}$',
                  c1A=f'$x = {round(xs)}$, $y = {round(ys)}$', c1B=f'$x = {round(ys)}$, $y = {round(xs)}$' if round(xs) != round(ys) else f'$x = {round(xs) + 10}$, $y = {round(ys) - 10}$',
                  c1C=f'$x = {dx}$, $y = {b1 - dy}$', c1D=f'$x = {s2 - b1}$, $y = {b1}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 7 Lampenproduktion
T = Alt('bhs-2017-PT1-B-HUM-lampenproduktion', 'lampenproduktion-kosten-gewinn', 'Lampenproduktion: Grenzkosten, Fixkosten und Gewinn', ['teil b', 'grenzkosten', 'betriebsoptimum', 'gewinnfunktion', 'extremstelle'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen produziert verschiedene Lampen ($x$ in ME, Beträge in GE).'
T.mc('a1', 'B-HUM 4.4', 'Für eine Leuchte gilt $K\'(x) = [[o.al]] x + [[o.be]]$; das Betriebsoptimum liegt bei [[o.xo]] ME. Wie hoch sind die Fixkosten?', 'Im Betriebsoptimum gilt $\\overline{K}(x) = K\'(x)$.',
     '$K(x) = [[o.al2]] x^2 + [[o.be]] x + C$; $\\overline{K}([[o.xo]]) = K\'([[o.xo]]) = [[o.Kd]] \\Rightarrow C = [[o.C]]$ GE')
T.mc('b1', 'B-HUM 4.2', 'Für eine Pendelleuchte gilt $K(x) = [[o.ka]] x^2 + [[o.kb]] x + [[o.kc]]$, der Preis beträgt [[o.p]] GE/ME. Wie lauten die Gewinngrenzen und der maximale Gewinn?',
     '$G(x) = [[o.p]] x - K(x)$; $G(x) = 0$ und $G\'(x) = 0$.', 'Gewinngrenzen $\\approx [[o.u]]$ ME und $\\approx [[o.o]]$ ME; $G_{max} = G([[o.xm]]) = [[o.Gm]]$ GE')
T.mc('c1', 'B-HUM 4.2', 'Für $G(x) = a x^2 + b x + c$ liegt die Extremstelle bei $x_0 = -\\frac{b}{2a}$. Wann ist sie eine Maximumstelle?', '$G\'\'(x) = 2a$.', 'Für $a < 0$ (nach unten offene Parabel).')
V = []
for (al, be, xo), (ka, kb, kc, p) in grid([(0.5, 5, 20), (0.4, 6, 25), (0.6, 4, 15), (0.2, 8, 30), (0.8, 3, 10)], [(0.05, 3, 155, 9), (0.04, 2, 120, 8), (0.1, 4, 120, 12), (0.02, 5, 40, 7), (0.05, 2, 150, 8)]):
    C = al / 2 * xo ** 2
    gs, gl = ka, p - kb
    disc = gl * gl - 4 * gs * kc
    if disc <= 0:
        continue
    u, o = (gl - math.sqrt(disc)) / (2 * gs), (gl + math.sqrt(disc)) / (2 * gs)
    xm = gl / (2 * gs)
    Gm = gl * gl / (4 * gs) - kc
    V.append(dict(al=dm(al), al2=dm(al / 2), be=be, xo=xo, Kd=dm(al * xo + be), C=dm(round(C, 2)), ka=dm(ka), kb=kb, kc=kc, p=p, u=dm(round(u, 2)), o=dm(round(o, 2)), xm=dm(round(xm, 2)), Gm=dm(round(Gm, 2)),
                  a1A=f'${dm(round(C, 2))}$ GE', a1B=f'${dm(round(al * xo ** 2, 2))}$ GE', a1C=f'${dm(round((al * xo + be) * xo, 2))}$ GE', a1D=f'${dm(round(al / 2 * xo, 2))}$ GE',
                  b1A=f'$\\approx {dm(round(u, 2))}$ und $\\approx {dm(round(o, 2))}$ ME; ${dm(round(Gm, 2))}$ GE', b1B=f'$\\approx {dm(round(u, 2))}$ und $\\approx {dm(round(o, 2))}$ ME; ${dm(round(Gm + kc, 2))}$ GE',
                  b1C=f'$0$ und $\\approx {dm(round(o, 2))}$ ME; ${dm(round(Gm, 2))}$ GE', b1D=f'$\\approx {dm(round(u, 2))}$ und $\\approx {dm(round(o, 2))}$ ME; ${dm(round(p * xm, 2))}$ GE',
                  c1A='für $a < 0$', c1B='für $a > 0$', c1C='für $b < 0$', c1D='für $c > 0$'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Seegrundstück
T = Alt('bhs-2017-PT1-B-HUM-seegrundstück', 'seegrundstueck-kredit-tilgung', 'Seegrundstück: Kredit, Restzahlung und Tilgungsplan', ['teil b', 'finanzmathematik', 'kredit', 'tilgungsplan', 'rentenrechnung'],
        grade=12, diff=4, mins=30)
T.context = 'Für den Kauf eines Seegrundstücks wird ein Kredit über € [[o.St]] aufgenommen (Spesen und Gebühren bleiben unberücksichtigt).'
T.mc('a1', 'B-HUM 3.4', 'Am Ende jedes Jahres wird eine Rate von € [[o.Rt]] bezahlt ($[[o.i]] \\%$ p. a.). Wie viele volle Raten sind nötig, und wie hoch ist der Restbetrag ein Jahr nach der letzten vollen Rate?',
     'Barwert der nachschüssigen Rente = Kreditsumme; Restschuld aufzinsen.', '$n \\approx [[o.n]]$: [[o.nv]] volle Raten; Restbetrag $\\approx [[o.Rest]]$ €')
T.mc('b1', 'B-HUM 3.4', 'Ein Tilgungsplan weist im Jahr 1 einen Zinsanteil von € [[o.Z1t]] und einen Tilgungsanteil von € [[o.T1t]] aus. Wie hoch sind Annuität und Restschuld im Jahr 1?', 'Annuität = Zinsen + Tilgung.',
     'Annuität € $[[o.A]]$, Restschuld € $[[o.RS]]$')
T.mc('b2', 'B-HUM 3.4', 'Im Jahr 2 sind Zinsanteil und Tilgungsanteil bis auf das Vorzeichen gleich. Was bedeutet das für die Restschuld?', 'Negative Tilgung.', 'Es wird nichts bezahlt; die Restschuld erhöht sich um die anfallenden Zinsen.')
T.mc('c1', 'B-HUM 3.4', 'Ein anderes Angebot: € [[o.P1t]] nach 1 Jahr, € [[o.P3t]] nach 3 Jahren, € [[o.P4t]] nach 4 Jahren, danach 6 nachschüssige Jahresraten $R$ ($[[o.ic]] \\%$ p. a.). Wie groß ist $R$?',
     'Restschuld zum Zeitpunkt 4 berechnen, dann Barwert einer 6-maligen Rente.', 'Restschuld bei $t = 4$: $\\approx [[o.RS4]]$ €; $R \\approx [[o.Rc]]$ €')
V = []
for S, (Rr, i), (ib, A), (P1, P3, P4, ic) in grid([865000, 600000, 450000, 720000], [(100000, 6.75), (80000, 5.5), (90000, 6), (120000, 7)], [(5.95, 105000), (5.5, 90000), (6.25, 100000)],
                                                  [(100000, 80000, 110000, 6), (50000, 60000, 70000, 5), (80000, 80000, 80000, 4.5)]):
    q = 1 + i / 100
    if Rr <= S * i / 100:
        continue
    n = -math.log(1 - S * (i / 100) / Rr) / math.log(q)
    nv = math.floor(n)
    Rest = (S - Rr * (1 - q ** -nv) / (i / 100)) * q ** (nv + 1)
    Z1 = S * ib / 100
    T1 = A - Z1
    if T1 <= 0:
        continue
    qc = 1 + ic / 100
    RS4 = S * qc ** 4 - P1 * qc ** 3 - P3 * qc - P4
    Rc = RS4 * (ic / 100) / (1 - qc ** -6)
    V.append(dict(St=et(S, 0), Rt=et(Rr, 0), i=dm(i), n=dm(round(n, 2)), nv=nv, Rest=eu(Rest), Z1t=et(Z1), T1t=et(T1), A=eu(A, 2), RS=eu(S - T1), P1t=et(P1, 0), P3t=et(P3, 0), P4t=et(P4, 0), ic=dm(ic),
                  RS4=eu(RS4), Rc=eu(Rc),
                  a1A=f'{nv} Raten; $\\approx {eu(Rest)}$ €', a1B=f'{nv + 1} Raten; $\\approx {eu(Rest)}$ €', a1C=f'{nv} Raten; $\\approx {eu(Rest / q)}$ €',
                  a1D=f'{nv} Raten; $\\approx {eu((n - nv) * Rr)}$ €',
                  b1A=f'€ ${eu(A)}$; € ${eu(S - T1)}$', b1B=f'€ ${eu(T1)}$; € ${eu(S - Z1)}$', b1C=f'€ ${eu(A)}$; € ${eu(S - A)}$', b1D=f'€ ${eu(Z1)}$; € ${eu(S - T1)}$',
                  b2A='Restschuld steigt um die Zinsen', b2B='Restschuld bleibt gleich', b2C='Restschuld sinkt um die Zinsen', b2D='Restschuld ist null',
                  c1A=f'$\\approx {eu(Rc)}$ €', c1B=f'$\\approx {eu((S - P1 - P3 - P4) / 6)}$ €', c1C=f'$\\approx {eu(RS4 / 6)}$ €', c1D=f'$\\approx {eu(RS4 * (ic / 100) / (qc ** 6 - 1))}$ €'))
T.write(V)

# ---------------------------------------------------------------- HTL 6 Bodenunebenheiten
T = Alt('bhs-2017-PT1-B-HTL-bodenunebenheiten', 'bodenunebenheiten-polynom-tangente', 'Bodenunebenheiten: Polynomfunktion und Messlatte', ['teil b', 'polynomfunktion', 'gleichungssystem', 'tangente', 'ableitung'],
        grade=12, diff=3, mins=25)
T.context = ('Das Profil eines Bodens wird durch eine Polynomfunktion $p$ beschrieben ($x$ in m, $p(x)$ in mm), die Unterkante einer Messlatte durch eine lineare Funktion $f$ mit Steigung $k$. '
             'Die Messlatte berührt den Boden in $P_1 = (x_1 \\mid p(x_1))$ und $P_2 = (x_2 \\mid p(x_2))$.')
T.mc('a1', 'A4 4.4', 'Welche Aussage trifft im Allgemeinen nicht zu?', 'In den Berührpunkten hat $p$ die Steigung der Messlatte.', '[[o.a1A]] – in $P_1$ gilt $p\'(x_1) = k$, nicht null.')
T.mc('c1', 'A2 2.8', 'Der Graph von $p(x) = a x^4 + b x^3 + c x^2 + d x + e$ verläuft durch $(0 \\mid [[o.y0]])$, $(0{,}25 \\mid [[o.y1]])$, $(0{,}5 \\mid [[o.y2]])$, $(0{,}75 \\mid [[o.y3]])$ und $(1 \\mid [[o.y4]])$. Welche Koeffizienten ergeben sich?',
     'Fünf Gleichungen, mit Technologie lösen.', '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c \\approx [[o.c]]$, $d \\approx [[o.d]]$, $e = [[o.y0]]$')
T.mc('d1', 'B-HTL 4.4', 'Für einen anderen Boden gilt $p(x) = -70 x^4 + 150 x^3 - 100 x^2 + 17 x + 3$ und $f(x) = [[o.k]] x + [[o.fd]]$. Im Punkt $T$ (mit $0{,}3 < x < 0{,}7$) ist die Tangente an $p$ parallel zu $f$. Welche $x$-Koordinate hat $T$?',
     '$p\'(x) = [[o.k]]$.', '$-280 x^3 + 450 x^2 - 200 x + 17 = [[o.k]] \\Rightarrow x \\approx [[o.xT]]$')
A1 = ['$p\'(x_1) = 0$', '$k = \\frac{p(x_2) - p(x_1)}{x_2 - x_1}$', '$p\'(x_2) = k$', '$p\'(x_1) = p\'(x_2)$', '$f(x_1) = p(x_1)$']
V = []
for ys, k in grid([(1.8, 2.1, 0.4, 0.7, 0.5), (2.0, 2.4, 0.6, 0.9, 0.4), (1.5, 1.9, 0.3, 0.8, 0.6), (1.6, 2.2, 0.5, 0.6, 0.3), (2.2, 2.5, 0.8, 1.0, 0.7)],
                  [-4.046, -3.5, -5, -4.5, -3]):
    xs = [0, 0.25, 0.5, 0.75, 1]
    co = gauss([[x ** 4, x ** 3, x ** 2, x, 1] for x in xs], list(ys))
    xT = solve(lambda x: -280 * x ** 3 + 450 * x ** 2 - 200 * x + 17 - k, 0.3, 0.7)
    others = R.sample(A1[1:], 3)
    r = lambda v: dm(round(v, 3))
    V.append(dict(y0=dm(ys[0]), y1=dm(ys[1]), y2=dm(ys[2]), y3=dm(ys[3]), y4=dm(ys[4]), a=r(co[0]), b=r(co[1]), c=r(co[2]), d=r(co[3]), k=dm(k), fd=dm(4.378), xT=dm(round(xT, 4)),
                  a1A=A1[0], a1B=others[0], a1C=others[1], a1D=others[2],
                  c1A=f'$a \\approx {r(co[0])}$, $b \\approx {r(co[1])}$, $c \\approx {r(co[2])}$, $d \\approx {r(co[3])}$', c1B=f'$a \\approx {r(-co[0])}$, $b \\approx {r(-co[1])}$, $c \\approx {r(-co[2])}$, $d \\approx {r(co[3])}$',
                  c1C=f'$a \\approx {r(co[3])}$, $b \\approx {r(co[2])}$, $c \\approx {r(co[1])}$, $d \\approx {r(co[0])}$', c1D=f'$a \\approx {r(co[0] / 2)}$, $b \\approx {r(co[1] / 2)}$, $c \\approx {r(co[2])}$, $d \\approx {r(co[3])}$',
                  d1A=f'$\\approx {dm(round(xT, 4))}$', d1B=f'$\\approx {dm(round(solve(lambda x: -70 * x ** 4 + 150 * x ** 3 - 100 * x ** 2 + 17 * x + 3 - (k * x + 4.378), 0.3, 0.75), 4))}$',
                  d1C=f'$\\approx {dm(round(solve(lambda x: -840 * x ** 2 + 900 * x - 200, 0.3, 0.7), 4))}$', d1D=f'$\\approx {dm(round(-k / 10, 4))}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Prismen und Linsen
T = Alt('bhs-2017-PT1-B-HTL-prismen und linsen', 'prismen-linsen-strahlengang', 'Prismen und Linsen: Strahlengang und Linsendicke', ['teil b', 'gleitkommadarstellung', 'sinussatz', 'linsengleichung', 'normalverteilung'],
        grade=12, diff=3, mins=25)
T.context = 'Lichtstrahlen werden durch Glasprismen und Linsen gelenkt.'
T.mc('a1', 'A1 1.2', 'In einem Spezialglas beträgt die Lichtgeschwindigkeit [[o.v]] m/s, der Strahlengang ist $[[o.L]]$ cm lang. Wie lange braucht der Strahl?', '$t = \\frac{s}{v}$, Einheiten beachten.', '$t = \\frac{[[o.Lm]]}{[[o.vm]]} \\approx [[o.t]]$ s')
T.mc('b1', 'B-HTL 2.1', 'Ein Strahlengang besteht aus $z$, $y$ und $x$: $z = \\frac{a}{\\tan \\beta}$ mit $a = [[o.a]]$ cm; im Dreieck mit $x = [[o.x]]$ cm liegen $\\beta = [[o.be]]°$ gegenüber $x$ und $\\varepsilon = 180° - \\beta - (180° - 2\\gamma)$ gegenüber $y$, $\\gamma = [[o.ga]]°$. Wie lang ist $x + y + z$?',
     'Sinussatz: $y = \\frac{x \\cdot \\sin \\varepsilon}{\\sin \\beta}$.', '$z \\approx [[o.z]]$, $\\varepsilon = [[o.ep]]°$, $y \\approx [[o.y]]$: $x + y + z \\approx [[o.tot]]$ cm')
T.mc('c1', 'A2 2.6', 'Für eine Sammellinse gilt $\\frac{B}{G} = \\frac{b}{g}$ und $b = \\frac{g \\cdot f}{g - f}$. Was gilt für $g = [[o.kk]] \\cdot f$?', '$\\frac{B}{G} = \\frac{f}{g - f}$.', '$\\frac{B}{G} = \\frac{1}{[[o.kk]] - 1} = [[o.ratio]]$: [[o.c1A]]')
T.mc('d1', 'B-HTL 5.1', 'Die Linsendicke ist normalverteilt mit $\\mu = [[o.mu]]$ mm und $\\sigma = [[o.sg]]$ mm. Mit welcher Wahrscheinlichkeit weicht sie um höchstens $\\pm [[o.tol]]$ mm vom Erwartungswert ab?',
     '$P(\\mu - [[o.tol]] \\le X \\le \\mu + [[o.tol]])$.', '$\\approx [[o.P]]$')
V = []
for (v, L), (a, x, be, ga), kk, (mu, sg, tol) in grid([(205337300, 5), (199861638, 4), (186000000, 6), (197000000, 3)], [(0.5, 0.55, 40, 68), (0.6, 0.5, 35, 65), (0.45, 0.6, 42, 70)],
                                                      [1.5, 2, 3, 4], [(12, 0.06, 0.04), (8, 0.05, 0.08), (10, 0.04, 0.05)]):
    t = L / 100 / v
    z = a / math.tan(math.radians(be))
    de_ = 180 - 2 * ga
    ep = 180 - be - de_
    y = x * math.sin(math.radians(ep)) / math.sin(math.radians(be))
    ratio = 1 / (kk - 1)
    st = 'B ist größer als G.' if ratio > 1 else ('B ist gleich G.' if ratio == 1 else 'B ist kleiner als G.')
    P = 2 * Phi(tol / sg) - 1
    V.append(dict(v=f'{v:,}'.replace(',', '.'), L=L, Lm=dm(L / 100), vm=f'{v:,}'.replace(',', '\\,'), t=sci(t), a=dm(a), x=dm(x), be=be, ga=ga, z=dm(round(z, 3)), ep=ep, y=dm(round(y, 3)),
                  tot=dm(round(x + y + z, 2)), kk=dm(kk), ratio=dm(round(ratio, 3)), mu=dm(mu), sg=dm(sg), tol=dm(tol), P=dm(round(P, 4)),
                  a1A=f'$\\approx {sci(t)}$ s', a1B=f'$\\approx {sci(t * 100)}$ s', a1C=f'$\\approx {sci(t / 1000)}$ s', a1D=f'$\\approx {sci(v / L * 100, 2)}$ s',
                  b1A=f'$\\approx {dm(round(x + y + z, 2))}$ cm', b1B=f'$\\approx {dm(round(x + y + a * math.tan(math.radians(be)), 2))}$ cm',
                  b1C=f'$\\approx {dm(round(x + x * math.sin(math.radians(be)) / math.sin(math.radians(ep)) + z, 2))}$ cm', b1D=f'$\\approx {dm(round(x + z, 2))}$ cm',
                  c1A=st, c1B=('B ist kleiner als G.' if ratio > 1 else 'B ist größer als G.'), c1C=('B ist gleich G.' if ratio != 1 else 'B ist doppelt so groß wie G.'),
                  c1D='Es entsteht kein Bild.',
                  d1A=f'$\\approx {dm(round(P, 4))}$', d1B=f'$\\approx {dm(round(Phi(tol / sg), 4))}$', d1C=f'$\\approx {dm(round(1 - P, 4))}$', d1D=f'$\\approx {dm(round(2 * Phi(tol / sg / 2) - 1, 4))}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Leistungsdiagnostik im Sport
T = Alt('bhs-2017-PT1-B-HTL-leistungsdiagnostik im sport', 'leistungsdiagnostik-laktat-sauerstoff', 'Leistungsdiagnostik: Laktatschwelle und Sauerstoffdefizit',
        ['teil b', 'exponentialfunktion', 'ableitung', 'steigungswinkel', 'integral'], grade=12, diff=3, mins=20)
T.context = 'Die Laktatkonzentration eines Sportlers bei der Laufgeschwindigkeit $x$ (in km/h) ist $f(x) = [[o.c]] \\cdot e^{[[o.k]] x} + [[o.d]]$ (in mmol/L). An der anaeroben Schwelle hat $f$ den Steigungswinkel 45°.'
T.mc('a1', 'B-HTL 4.2', 'Bei welcher Geschwindigkeit liegt die anaerobe Schwelle, und welche Laktatkonzentration hat sie?', '45° entspricht $f\'(x) = 1$.',
     '$[[o.ck]] \\cdot e^{[[o.k]] x} = 1 \\Rightarrow x \\approx [[o.x]]$ km/h; $f([[o.x]]) \\approx [[o.fx]]$ mmol/L')
T.mc('b1', 'A4 4.5', 'Die Sauerstoffaufnahme $s(t)$ (in L/min) steigt nach Belastungsbeginn $t_1$ verzögert bis zum Wert $s_{Arbeit}$ zum Zeitpunkt $t_2$. Wie berechnet man das Sauerstoffdefizit $D$, und welche Einheit hat es?',
     'Fläche zwischen der Geraden $y = s_{Arbeit}$ und dem Graphen von $s$.', '$D = \\int_{t_1}^{t_2} \\left(s_{Arbeit} - s(t)\\right)\\mathrm{d}t$ in $\\frac{\\text{L}}{\\text{min}} \\cdot \\text{min} = \\text{L}$')
V = []
for c, k, d in grid([0.0461, 0.05, 0.04, 0.06, 0.035], [0.29, 0.3, 0.27, 0.32, 0.25], [0.9, 1, 0.8]):
    x = math.log(1 / (c * k)) / k
    V.append(dict(c=dm(c), k=dm(k), d=dm(d), ck=dm(round(c * k, 6)), x=dm(round(x, 2)), fx=dm(round(c * math.exp(k * x) + d, 2)),
                  a1A=f'$\\approx {dm(round(x, 2))}$ km/h; $\\approx {dm(round(c * math.exp(k * x) + d, 2))}$ mmol/L', a1B=f'$\\approx {dm(round(math.log(1 / c) / k, 2))}$ km/h; $\\approx {dm(round(1 + d, 2))}$ mmol/L',
                  a1C=f'$\\approx {dm(round(x, 2))}$ km/h; $\\approx {dm(round(math.tan(math.radians(45)) * x, 2))}$ mmol/L', a1D=f'$\\approx {dm(round(math.log(45 / (c * k)) / k, 2))}$ km/h; $\\approx {dm(round(45 / k + d, 2))}$ mmol/L',
                  b1A='$\\int_{t_1}^{t_2} (s_{Arbeit} - s(t))\\,\\mathrm{d}t$; Liter', b1B='$\\int_{t_1}^{t_2} s(t)\\,\\mathrm{d}t$; Liter', b1C='$\\int_{t_1}^{t_2} (s_{Arbeit} - s(t))\\,\\mathrm{d}t$; Liter pro Minute',
                  b1D='$s_{Arbeit} - s(t_1)$; Liter pro Minute'))
T.write(V)
