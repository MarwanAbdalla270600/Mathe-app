"""Altmatura BHS, Nebentermin 2 2021 und Haupttermin 2022 (2021-PT3, 2022-PT1) – Teil B: HUM/HAK (Farben und Lacke,
Süßwarenproduktion) und HTL (Werkzeuge). Zeichenteile werden als Rechen- bzw. Auswahlaufgaben umgedeutet."""
import math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, roots, gauss, zq, Phi, r0, r1, r2, r3, r4

seed(21033)

# ---------------------------------------------------------------- HUM/HAK 7 Farben und Lacke (2021-PT3)
T = Alt('bhs-2021-PT3-B-HUM-farben und lacke', 'farben-lacke-kosten-gewinngrenze-preisfunktion', 'Farben und Lacke: Kostenfunktion, Gewinngrenze und Preis-Absatz-Funktion',
        ['teil b', 'kostenfunktion', 'gewinnfunktion', 'preis-absatz-funktion', 'prozentrechnung'],
        grade=12, diff=3, mins=25, also=('bhs-2021-PT3-B-HAK-farben und lacke',), schools=['HUM', 'HAK'])
T.context = 'Ein Unternehmen stellt verschiedene Farben und Lacke her. Die Gesamtkosten für Acrylfarbe werden durch $K(x) = a x^3 + b x^2 + c x + d$ beschrieben.'
T.gap('a1', ['B-HUM 4.1', 'B-HAK 4.1'], 'Ergänzen Sie: Wenn (1) ist, dann kann $K$ keine ertragsgesetzliche Kostenfunktion sein, weil in diesem Fall (2).',
      'Ertragsgesetzlich: $a > 0$, $b < 0$, $c > 0$, $d \\ge 0$; $K\'(0) = c$, $K(0) = d$.', '(1) [[o.a1g1a]], (2) [[o.a1g2a]]')
T.mc('b1', ['B-HUM 4.2', 'B-HAK 4.2'], 'Für Acrylfarbe gilt $G(x) = -[[o.g3]] x^3 + [[o.g2]] x^2 + [[o.g1]] x - [[o.F]]$ ($x$ in ME, $G$ in GE). Die Fixkosten steigen um [[o.dF]] GE, variable Kosten und Erlös bleiben gleich. Wo liegt die untere Gewinngrenze der neuen Gewinnfunktion $G_1$?',
     '$G_1(x) = G(x) - [[o.dF]]$; kleinste positive Nullstelle von $G_1$.', '$G_1(x) = G(x) - [[o.dF]] = 0 \\Rightarrow x \\approx [[o.xu]]$ ME')
T.mc('c1', ['B-HUM 4.1', 'B-HAK 4.1'], 'Für einen Kunstharzlack beträgt der Höchstpreis [[o.P]] €/L; bei einem Preis von [[o.p0]] €/L werden [[o.x0]] L abgesetzt. Welche lineare Preis-Absatz-Funktion $p$ und welche Sättigungsmenge ergeben sich?',
     '$p(0) = [[o.P]]$; Steigung aus dem zweiten Punkt; Sättigungsmenge: $p(x) = 0$.', '$p(x) = -[[o.k]] x + [[o.P]]$; Sättigungsmenge [[o.xs]] L')
T.mc('c2', ['B-HUM 4.2', 'B-HAK 4.2'], 'Wie ist die Steigung $-[[o.k]]$ dieser Preis-Absatz-Funktion zu interpretieren?', 'Steigung = Preisänderung pro zusätzlich abgesetztem Liter.',
     'Pro zusätzlich abgesetztem Liter muss der Preis um [[o.kt]] €/L sinken.')
T.mc('d1', 'A1 1.4', 'Auf den Farbkübeln steht: $[[o.r]]$ L Farbe pro m². Ein Ratgeber empfiehlt, zuerst [[o.u]] % mehr zu kaufen und diese Menge dann nochmals um [[o.v]] % zu erhöhen. Welche Formel gibt die Farbmenge $M$ (in L) für $A$ m² an?',
     'Zwei aufeinanderfolgende prozentuelle Erhöhungen werden multipliziert.', '$M = [[o.r]] \\cdot [[o.fu]] \\cdot [[o.fv]] \\cdot A = [[o.m]] \\cdot A$')
GAP = [('$c < 0$', 'die Grenzkosten bei der Produktionsmenge 0 negativ sind', '$d < 0$', 'die Fixkosten negativ sind'),
       ('$d < 0$', 'die Fixkosten negativ sind', '$c < 0$', 'die Grenzkosten bei der Produktionsmenge 0 negativ sind'),
       ('$a < 0$', 'die Kosten für große Produktionsmengen fallen würden', '$d < 0$', 'die Fixkosten negativ sind'),
       ('$b > 0$', 'keine Kostenkehre im positiven Bereich existiert', '$c < 0$', 'die Grenzkosten bei der Produktionsmenge 0 negativ sind')]
V = []
for gp, (g3, g2, g1, F), dF, (P, p0, x0), (r, u, v) in grid(GAP, [(0.002, 0.18, 1.5, 160), (0.0015, 0.13, 2, 150), (0.0025, 0.2, 1, 120), (0.002, 0.15, 2.5, 200)], [50, 40, 30],
                                                             [(60, 20, 200), (80, 30, 250), (50, 20, 150), (90, 45, 300), (40, 16, 120)], [(0.14, 10, 20), (0.12, 15, 10), (0.16, 10, 15), (0.15, 20, 10)]):
    G = lambda x: -g3 * x ** 3 + g2 * x * x + g1 * x - F
    xm = solve(lambda x: -3 * g3 * x * x + 2 * g2 * x + g1, 1, 200)
    if G(xm) < dF + 15:
        continue
    xu = solve(lambda x: G(x) - dF, 0.01, xm)
    xu0 = solve(G, 0.01, xm)
    xo = solve(lambda x: G(x) - dF, xm, 400)
    k = (P - p0) / x0
    xs = P / k
    o1, r1t, o2, r2t = gp
    others1 = [x for x in ['$b < 0$', '$c > 0$', '$b < c$', '$d > 0$'] if x != o1]
    others2 = [x for x in ['die Kosten stets steigen', 'die Grenzkosten bei der Produktionsmenge 0 positiv sind', 'eine Kostenkehre existiert'] if x != r1t]
    fu, fv = 1 + u / 100, 1 + v / 100
    V.append(dict(g3=dm(g3), g2=dm(g2), g1=dm(g1), F=F, dF=dF, xu=r1(xu), P=P, p0=p0, x0=x0, k=dm(round(k, 4)), kt=de(round(k, 4)), xs=r0(xs), r=dm(r), u=u, v=v, fu=dm(fu), fv=dm(fv), m=dm(round(r * fu * fv, 6)),
                  a1g1a=o1, a1g1b=others1[0], a1g1c=others1[1], a1g2a=r1t, a1g2b=r2t if r2t != r1t else others2[0], a1g2c=others2[1],
                  b1A=f'$\\approx {r1(xu)}$ ME', b1B=f'$\\approx {r1(xu0)}$ ME', b1C=f'$\\approx {r1(xo)}$ ME', b1D=f'$\\approx {r1(xm)}$ ME',
                  c1A=f'$p(x) = -{dm(round(k, 4))} x + {P}$; {r0(xs)} L', c1B=f'$p(x) = -{dm(round(p0 / x0, 4))} x + {P}$; {r0(P * x0 / p0)} L',
                  c1C=f'$p(x) = -{dm(round(k, 4))} x + {P}$; {r0(xs / 2)} L', c1D=f'$p(x) = -{dm(round(x0 / (P - p0), 4))} x + {P}$; {r0(P * (P - p0) / x0)} L',
                  c2A=f'Pro zusätzlich abgesetztem Liter muss der Preis um {de(round(k, 4))} €/L sinken.', c2B=f'Pro Preissenkung um 1 €/L werden {de(round(k, 4))} L mehr abgesetzt.',
                  c2C=f'Der Erlös sinkt pro Liter um {de(round(k, 4))} €.', c2D=f'Der Preis sinkt pro Liter um {de(round(k, 4))} %.',
                  d1A=f'$M = {dm(round(r * fu * fv, 6))} \\cdot A$', d1B=f'$M = {dm(round(r * (1 + (u + v) / 100), 6))} \\cdot A$' if u != v else f'$M = {dm(round(r * 1.2, 6))} \\cdot A$',
                  d1C=f'$M = {dm(round(r + (u + v) / 100, 6))} \\cdot A$', d1D=f'$M = {dm(round(r * (1 + u * v / 10000), 6))} \\cdot A$'))
T.write(V)

# ---------------------------------------------------------------- HUM/HAK 6 Süßwarenproduktion (2022-PT1)
T = Alt('bhs-2022-PT1-B-HUM-süßwarenproduktion', 'suesswaren-kostenvergleich-betriebsoptimum', 'Süßwarenproduktion: Kostenvergleich zweier Werke, Gewinnmaximum und Betriebsoptimum',
        ['teil b', 'kostenfunktion', 'grenzkosten', 'durchschnittskosten', 'gewinnmaximum', 'betriebsoptimum'],
        grade=12, diff=3, mins=25, also=('bhs-2022-PT1-B-HAK-süßwarenproduktion',), schools=['HUM', 'HAK'])
T.context = 'Ein Unternehmen produziert Süßwaren ($x$ … Menge in ME, Kosten in GE).'
T.mc('a1', ['B-HUM 4.2', 'B-HAK 4.2'], 'Bei der Menge $x_1$ sind die Gesamtkosten der Werke A und B gleich hoch. Welche Aussage folgt daraus?', 'Durchschnittskosten $\\overline{K}(x) = \\frac{K(x)}{x}$.',
     'Auch die Durchschnittskosten bei $x_1$ sind gleich, weil $\\frac{K_A(x_1)}{x_1} = \\frac{K_B(x_1)}{x_1}$.')
T.mc('a2', ['B-HUM 4.4', 'B-HAK 4.1'], 'Es gilt $K_A(x) = [[o.qa]] x^2 + [[o.qb]] x + [[o.qc]]$; $K_B$ ist linear mit Fixkosten [[o.fb]] GE und variablen Stückkosten $[[o.vb]]$ GE/ME. Bei welcher Menge sind die Grenzkosten beider Werke gleich?',
     '$K_B(x) = [[o.vb]] x + [[o.fb]]$; $K_A\'(x) = K_B\'(x)$.', '$2 \\cdot [[o.qa]] x + [[o.qb]] = [[o.vb]] \\Rightarrow x = [[o.xg]]$ ME')
T.mc('b1', ['B-HUM 4.1', 'B-HAK 4.1'], 'Für Waffelschnitten ist $K(x) = a x + b$ linear. Die Grenzkosten betragen konstant $[[o.gk]]$ GE/ME, die Durchschnittskosten bei [[o.xb]] ME betragen $[[o.dk]]$ GE/ME. Wie lautet $K$?',
     '$K\'(x) = a$; $\\overline{K}(x) = a + \\frac{b}{x}$.', '$K(x) = [[o.gk]] x + [[o.bb]]$')
T.mc('c1', ['B-HUM 4.2', 'B-HAK 4.2'], 'Für Schokolinsen gilt $K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x + [[o.k0]]$ und $E(x) = [[o.pe]] x$. Wie groß ist der maximale Gewinn?',
     '$G(x) = E(x) - K(x)$; $G\'(x) = 0$.', 'Bei $x \\approx [[o.xm]]$ ME beträgt der maximale Gewinn $\\approx [[o.Gm]]$ GE.')
T.mc('c2', ['B-HUM 4.3', 'B-HAK 4.3'], 'Jemand löst $\\overline{K}\'(x) = 0$ und erhält $x \\approx [[o.xo]]$. Was gibt diese Zahl an?', '$\\overline{K}$ = Durchschnitts- bzw. Stückkosten.', 'das Betriebsoptimum (Menge mit minimalen Stückkosten)')
V = []
for (qa, qb, qc, fb, vb), (gk, xb, bb), (k3, k2, k1, k0, pe) in grid([(0.0001, 0.17, 200, 260, 0.3), (0.0002, 0.15, 180, 250, 0.35), (0.00015, 0.2, 220, 300, 0.32), (0.0001, 0.12, 150, 200, 0.25), (0.00025, 0.1, 300, 350, 0.4)],
                                                                     [(0.6, 5, 10), (0.8, 4, 6), (0.5, 10, 8), (1.2, 5, 4), (0.4, 8, 12)],
                                                                     [(0.0003, 0.017, 0.4, 40, 1.5), (0.0004, 0.02, 0.5, 50, 1.6), (0.0002, 0.012, 0.3, 30, 1.2), (0.0005, 0.025, 0.6, 45, 1.8)]):
    xg = (vb - qb) / (2 * qa)
    dk = gk + bb / xb
    G = lambda x: pe * x - (k3 * x ** 3 - k2 * x * x + k1 * x + k0)
    xm = solve(lambda x: pe - (3 * k3 * x * x - 2 * k2 * x + k1), 1, 500)
    xo = solve(lambda x: 2 * k3 * x - k2 - k0 / x ** 2, 1, 500)
    xs = solve(lambda x: 6 * k3 * x - 2 * k2, 0.1, 500)
    V.append(dict(qa=dm(qa), qb=dm(qb), qc=qc, fb=fb, vb=dm(vb), xg=r0(xg), gk=dm(gk), xb=xb, dk=dm(dk), bb=bb, k3=dm(k3), k2=dm(k2), k1=dm(k1), k0=k0, pe=dm(pe), xm=r1(xm), Gm=r1(G(xm)), xo=r1(xo),
                  a1A='Auch die Durchschnittskosten bei $x_1$ sind gleich, weil $\\frac{K_A(x_1)}{x_1} = \\frac{K_B(x_1)}{x_1}$.', a1B='Auch die Grenzkosten bei $x_1$ sind gleich hoch.',
                  a1C='Auch die Fixkosten beider Werke sind gleich hoch.', a1D='Die Kostenfunktionen stimmen für alle $x$ überein.',
                  a2A=f'$x = {r0(xg)}$ ME', a2B=f'$x = {r0((vb - qb) / qa)}$ ME', a2C=f'$x \\approx {r0(next((z for z in roots(lambda x: qa * x * x + qb * x + qc - vb * x - fb, 1, 20000) if z > 0), 0))}$ ME', a2D=f'$x = {r0((vb + qb) / (2 * qa))}$ ME',
                  b1A=f'$K(x) = {dm(gk)} x + {bb}$', b1B=f'$K(x) = {dm(dk)} x + {bb}$', b1C=f'$K(x) = {dm(gk)} x + {dm(round(dk * xb, 4))}$', b1D=f'$K(x) = {dm(round(dk - gk, 4))} x + {dm(round(gk * xb, 4))}$',
                  c1A=f'$\\approx {r1(G(xm))}$ GE', c1B=f'$\\approx {r1(G(xm) + k0)}$ GE', c1C=f'$\\approx {r1(G(xs))}$ GE', c1D=f'$\\approx {r1(pe * xm)}$ GE',
                  c2A='das Betriebsoptimum (Menge mit minimalen Stückkosten)', c2B='das Betriebsminimum (Menge mit minimalen variablen Stückkosten)', c2C='die Kostenkehre', c2D='die gewinnmaximierende Menge'))
T.write(V)

# ---------------------------------------------------------------- HTL 6 Werkzeuge (2022-PT1)
TQ = {7: 2.365, 8: 2.306, 9: 2.262}
T = Alt('bhs-2022-PT1-B-HTL-werkzeuge', 'werkzeuge-folge-saegeblatt-vertrauensbereich', 'Werkzeuge: Schlüsselsatz, Sägeblatt-Dreieck und Vertrauensbereich',
        ['teil b', 'geometrische-folge', 'cosinussatz', 'sinussatz', 'stichprobenmittelwert', 'konfidenzintervall'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Werkzeughersteller fertigt Innensechskantschlüssel, Sägeblätter und Stahlnägel.'
T.mc('a1', 'B-HTL 3.2', 'Ein Set besteht aus 6 Schlüsseln; das Verhältnis der Länge eines Schlüssels zur Länge des nächstgrößeren beträgt jeweils [[o.p]] zu [[o.q]]. Der kürzeste ist [[o.l1]] cm lang. Wie lang ist der längste?',
     '$\\ell_{n+1} = \\frac{[[o.q]]}{[[o.p]]} \\cdot \\ell_n$, also $\\ell_6 = \\ell_1 \\cdot \\left(\\frac{[[o.q]]}{[[o.p]]}\\right)^5$.', '$\\ell_6 \\approx [[o.l6]]$ cm')
T.mc('b1', 'B-HTL 2.1', 'Ein Zahn eines Sägeblatts ist ein Dreieck mit den Seiten $a = [[o.a]]$ mm, $b = [[o.b]]$ mm und $s = [[o.s]]$ mm; $\\varphi$ ist der Winkel zwischen $b$ und $s$. Wie groß ist $\\varphi$?',
     'Cosinussatz: $a^2 = b^2 + s^2 - 2bs \\cos \\varphi$.', '$\\varphi \\approx [[o.ph]]°$')
T.mc('b2', 'B-HTL 2.1', 'In diesem Dreieck liegt $\\varepsilon$ gegenüber von $b$ und $\\varphi$ gegenüber von $a$; $h$ ist die Höhe auf $s$. Welche Aussage trifft im Allgemeinen nicht zu?', 'Sinussatz: $\\frac{a}{\\sin \\varphi} = \\frac{b}{\\sin \\varepsilon}$.',
     '$\\frac{h}{\\sin \\varepsilon} = \\frac{a}{\\sin \\varphi}$ ist falsch.')
T.mc('c1', 'B-HTL 5.2', 'Die Masse von Nagelpackungen ist normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.sg]]$ g. Die Dichte der Stichprobenmittelwerte hat ihre Wendepunkte bei $[[o.wl]]$ g und $[[o.wr]]$ g. Aus wie vielen Packungen besteht eine Stichprobe?',
     'Wendepunkte bei $\\mu \\pm \\frac{\\sigma}{\\sqrt{n}}$.', '$\\frac{[[o.sg]]}{\\sqrt{n}} = [[o.dd]] \\Rightarrow n = [[o.n]]$')
T.mc('c2', 'B-HTL 5.3', 'Bei einer anderen Sorte wurden in einer Stichprobe folgende Massen (in g) gemessen: [[o.data]]. Wie lautet der zweiseitige 95-%-Vertrauensbereich für $\\mu$?',
     '$\\bar{x} \\pm t_{[[o.df]];0{,}975} \\cdot \\frac{s}{\\sqrt{n}}$ mit $t_{[[o.df]];0{,}975} = [[o.tq]]$.', '$\\bar{x} = [[o.xq]]$, $s \\approx [[o.sd]]$; $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$')
T.mc('d1', 'B-HTL 5.1', 'Die Lebensdauer von Bohrmaschinen ist normalverteilt mit Verteilungsfunktion $F$. Welches Ereignis hat die Wahrscheinlichkeit $1 - F([[o.T]])$?', '$F(t) = P(X \\le t)$.', 'Eine zufällig ausgewählte Bohrmaschine hält länger als [[o.T]] Betriebsstunden.')
V = []
for (p, q, l1), (a, b, s), (mu, sg, dd), n, T0 in grid([(10, 11, 9), (9, 10, 8), (11, 12, 10), (8, 9, 7), (10, 11, 8)], [(23.7, 10.4, 18.8), (21, 9.5, 16), (25, 11, 20), (19.5, 8.6, 15.2)],
                                                      [(1000, 6, 2), (500, 4, 1), (750, 9, 3), (250, 3, 1)], [8, 9, 10], [1200, 1500, 2000]):
    l6 = l1 * (q / p) ** 5
    ph = math.degrees(math.acos((b * b + s * s - a * a) / (2 * b * s)))
    nn = round((sg / dd) ** 2)
    mu2 = mu // 2
    data = [round(mu2 + R.gauss(0.8, 1.0), 1) for _ in range(n)]
    xq = statistics.mean(data)
    sd = statistics.stdev(data)
    tq = TQ[n - 1]
    hw = tq * sd / math.sqrt(n)
    V.append(dict(p=p, q=q, l1=l1, l6=r2(l6), a=dm(a), b=dm(b), s=dm(s), ph=r2(ph), mu=mu, sg=sg, wl=mu - dd, wr=mu + dd, dd=dd, n=nn, data='; '.join(de(x) for x in data), df=n - 1, tq=dm(tq),
                  xq=r3(xq), sd=r3(sd), lo=r2(xq - hw), hi=r2(xq + hw), T=T0,
                  a1A=f'$\\approx {r2(l6)}$ cm', a1B=f'$\\approx {r2(l1 * (q / p) ** 6)}$ cm', a1C=f'$\\approx {r2(l1 * (p / q) ** 5)}$ cm', a1D=f'$\\approx {r2(l1 * (1 + 5 * (q - p) / p))}$ cm',
                  b1A=f'$\\approx {r2(ph)}°$', b1B=f'$\\approx {r2(180 - ph)}°$', b1C=f'$\\approx {r2(math.degrees(math.acos((a * a + s * s - b * b) / (2 * a * s))))}°$', b1D=f'$\\approx {r2(math.degrees(math.acos((a * a + b * b - s * s) / (2 * a * b))))}°$',
                  b2A='$\\frac{h}{\\sin \\varepsilon} = \\frac{a}{\\sin \\varphi}$', b2B='$\\frac{a}{b} = \\frac{\\sin \\varphi}{\\sin \\varepsilon}$', b2C='$s^2 = a^2 + b^2 - 2ab \\cos(180° - \\varepsilon - \\varphi)$', b2D='$\\frac{s \\cdot b \\cdot \\sin \\varphi}{2} = \\frac{h \\cdot s}{2}$',
                  c1A=f'${nn}$', c1B=f'${round(sg / dd)}$', c1C=f'${2 * nn}$', c1D=f'${round(sg * sg / dd)}$' if round(sg * sg / dd) != nn else f'${nn + 1}$',
                  c2A=f'$\\lbrack {r2(xq - hw)}; {r2(xq + hw)} \\rbrack$', c2B=f'$\\lbrack {r2(xq - 1.96 * sd / math.sqrt(n))}; {r2(xq + 1.96 * sd / math.sqrt(n))} \\rbrack$',
                  c2C=f'$\\lbrack {r2(xq - tq * sd)}; {r2(xq + tq * sd)} \\rbrack$', c2D=f'$\\lbrack {r2(xq - tq * sd / n)}; {r2(xq + tq * sd / n)} \\rbrack$',
                  d1A=f'Eine zufällig ausgewählte Bohrmaschine hält länger als {T0} Betriebsstunden.', d1B=f'Eine zufällig ausgewählte Bohrmaschine hält höchstens {T0} Betriebsstunden.',
                  d1C=f'Eine zufällig ausgewählte Bohrmaschine hält genau {T0} Betriebsstunden.', d1D=f'Die mittlere Lebensdauer beträgt mehr als {T0} Betriebsstunden.'))
T.write(V)
