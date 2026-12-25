"""Altmatura BHS 2022-PT2, 2022-PT3, 2023-PT2 – Teil B: HUM (Parfumherstellung, Fahrradhelme) und HTL (Fischzucht,
Smartphones und Mobilfunk). Zeichen- und Ableseteile werden als Rechen- bzw. Auswahlaufgaben umgedeutet."""
import math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, roots, gauss, zq, Phi, r0, r1, r2, r3, r4

seed(22023)
T95 = {7: 1.895, 8: 1.860, 9: 1.833, 11: 1.796, 15: 1.753}   # t-Quantile 0,95
T975 = {7: 2.365, 8: 2.306, 9: 2.262, 11: 2.201}             # t-Quantile 0,975

# ---------------------------------------------------------------- HUM 6 Parfumherstellung (2022-PT2)
T = Alt('bhs-2022-PT2-B-HUM-parfumherstellung', 'parfum-grenzkosten-gewinnbereich', 'Parfumherstellung: Grenzkosten, Kostenfunktion und Gewinnbereich',
        ['teil b', 'kostenfunktion', 'grenzkosten', 'stammfunktion', 'gewinnbereich', 'gewinnmaximum'], grade=12, diff=3, mins=25)
T.context = 'In einem Betrieb wird Parfum hergestellt ($x$ … Menge in ME). Für die ertragsgesetzliche Kostenfunktion gilt $K\'(x) = [[o.p]] x^2 - [[o.q]] x + c$ (in GE/ME).'
T.mc('a1', 'B-HUM 4.2', 'Für welche Produktionsmengen liegt ein progressiver Kostenverlauf vor?', 'Progressiv: $K\'\'(x) > 0$.', '$K\'\'(x) = [[o.p2]] x - [[o.q]] > 0 \\Rightarrow x > [[o.xk]]$ ME')
T.mc('a2', 'B-HUM 4.4', 'Die Grenzkosten müssen im gesamten Definitionsbereich positiv sein. Für welche Werte von $c$ ist das erfüllt?', '$K\'(x) = 0$ darf keine Lösung haben: Diskriminante $< 0$.', '$[[o.q]]^2 - 4 \\cdot [[o.p]] \\cdot c < 0 \\Rightarrow c > [[o.cmin]]$')
T.mc('a3', 'B-HUM 4.1', 'Es gilt $c = [[o.c]]$, die Fixkosten betragen [[o.F]] GE. Wie lautet $K$?', '$K(x) = \\int K\'(x) \\, dx$, Integrationskonstante = Fixkosten.', '$K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.c]] x + [[o.F]]$')
T.mc('b1', 'B-HUM 4.2', 'Der Verkaufspreis beträgt [[o.P]] GE/ME. Welcher Gewinnbereich ergibt sich mit dieser Kostenfunktion $K$?', 'Gewinnbereich: $E(x) = [[o.P]] x \\ge K(x)$.', '$\\lbrack [[o.x1]]; [[o.x2]] \\rbrack$ (in ME)')
T.mc('c1', 'B-HUM 4.2', 'Für ein anderes Parfum gilt $G(x) = -[[o.g3]] x^3 + [[o.g2]] x^2 - [[o.g1]] x - [[o.g0]]$. Wie groß ist der durchschnittliche Gewinn pro ME bei [[o.xa]] ME, und wie groß ist der maximale Gewinn?',
     'Durchschnittlicher Gewinn $\\frac{G(x)}{x}$; Maximum über $G\'(x) = 0$.', '$\\frac{G([[o.xa]])}{[[o.xa]]} \\approx [[o.ga]]$ GE/ME; $G_{max} \\approx [[o.Gm]]$ GE')
V = []
for (p, q), (cd, F), P, (g3, g2, g1, g0, xa) in grid([(0.15, 6), (0.12, 4.8), (0.3, 9), (0.09, 5.4), (0.24, 7.2)], [(20, 250), (30, 200), (15, 300), (25, 350)], [75, 90, 60, 110],
                                                     [(0.05, 2.4, 9, 180, 25), (0.04, 2, 6, 150, 20), (0.06, 3, 12, 200, 30), (0.05, 2.7, 10, 250, 25)]):
    xk = q / (2 * p)
    cmin = q * q / (4 * p)
    c = cmin + cd
    K = lambda x: p / 3 * x ** 3 - q / 2 * x * x + c * x + F
    rt = [z for z in roots(lambda x: P * x - K(x), 0.01, 300) if z > 0]
    if len(rt) < 2:
        continue
    x1, x2 = rt[0], rt[1]
    G = lambda x: -g3 * x ** 3 + g2 * x * x - g1 * x - g0
    xm = solve(lambda x: -3 * g3 * x * x + 2 * g2 * x - g1, xk * 0 + 3, 200)
    V.append(dict(p=dm(p), q=dm(q), p2=dm(2 * p), xk=r1(xk), cmin=r1(cmin), c=dm(round(c, 2)), F=F, k3=dm(round(p / 3, 4)), k2=dm(q / 2), P=P, x1=r1(x1), x2=r1(x2),
                  g3=dm(g3), g2=dm(g2), g1=dm(g1), g0=g0, xa=xa, ga=r2(G(xa) / xa), Gm=r1(G(xm)),
                  a1A=f'$x > {r1(xk)}$ ME', a1B=f'$x < {r1(xk)}$ ME', a1C=f'$x > {r1(q / p)}$ ME', a1D=f'$x > {r1(xk / 2)}$ ME',
                  a2A=f'$c > {r1(cmin)}$', a2B=f'$c > {r1(q * q / (2 * p))}$', a2C=f'$c > {r1(q / (2 * p))}$', a2D=f'$c < {r1(cmin)}$',
                  a3A=f'$K(x) = {dm(round(p / 3, 4))} x^3 - {dm(q / 2)} x^2 + {dm(round(c, 2))} x + {F}$', a3B=f'$K(x) = {dm(p)} x^3 - {dm(q)} x^2 + {dm(round(c, 2))} x + {F}$',
                  a3C=f'$K(x) = {dm(round(p / 3, 4))} x^3 - {dm(q / 2)} x^2 + {dm(round(c, 2))} x$', a3D=f'$K(x) = {dm(2 * p)} x - {dm(q)} + {F}$',
                  b1A=f'$\\lbrack {r1(x1)}; {r1(x2)} \\rbrack$', b1B=f'$\\lbrack 0; {r1(x2)} \\rbrack$', b1C=f'$\\lbrack {r1(x1)}; {r1(xk * 2)} \\rbrack$' if abs(2 * xk - x2) > 1 else f'$\\lbrack {r1(x1)}; {r1(x2 + 10)} \\rbrack$',
                  b1D=f'$\\lbrack {r1(xk)}; {r1(x2)} \\rbrack$' if abs(xk - x1) > 1 else f'$\\lbrack {r1(x1 / 2)}; {r1(x2)} \\rbrack$',
                  c1A=f'$\\approx {r2(G(xa) / xa)}$ GE/ME; $\\approx {r1(G(xm))}$ GE', c1B=f'$\\approx {r2(G(xa))}$ GE/ME; $\\approx {r1(G(xm))}$ GE',
                  c1C=f'$\\approx {r2(G(xa) / xa)}$ GE/ME; $\\approx {r1(G(xm) + g0)}$ GE', c1D=f'$\\approx {r2((G(xa) - G(0)) / xa)}$ GE/ME; $\\approx {r1(xm)}$ GE'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Fischzucht (2022-PT3)
T = Alt('bhs-2022-PT3-B-HTL-fischzucht', 'fischzucht-stichprobe-logskala-dgl', 'Fischzucht: Stichprobenmittelwerte, Vertrauensbereich, logarithmische Skala und Differenzialgleichung',
        ['teil b', 'normalverteilung', 'stichprobenmittelwert', 'konfidenzintervall', 'logarithmische-skala', 'differenzialgleichung'], grade=12, diff=3, mins=30)
T.context = 'In einer Fischzucht werden Forellen und Saiblinge gezüchtet; ihre Massen sind annähernd normalverteilt.'
T.mc('a1', 'B-HTL 5.2', 'Bei Stichproben vom Umfang $n = [[o.n]]$ hat die Dichte der Stichprobenmittelwerte ihr Maximum bei [[o.mu]] g und Wendepunkte bei [[o.wl]] g und [[o.wr]] g. Wie groß sind $P([[o.lo]] \\le \\bar{X} \\le [[o.mu]])$ und $\\sigma$ der Grundgesamtheit?',
     '$\\sigma_{\\bar{x}} = [[o.d]]$; $\\sigma = \\sigma_{\\bar{x}} \\cdot \\sqrt{n}$.', '$P \\approx [[o.P]]$; $\\sigma = [[o.d]] \\cdot \\sqrt{[[o.n]]} = [[o.sg]]$ g')
T.mc('b1', 'B-HTL 5.3', 'Bei einer Stichprobe vom Umfang $n = [[o.m]]$ wurden $\\bar{x} = [[o.xq]]$ g und $s_{n-1} = [[o.s]]$ g ermittelt. Wie lautet der zweiseitige 90-%-Vertrauensbereich für $\\mu$?',
     '$\\bar{x} \\pm t_{[[o.df]];0{,}95} \\cdot \\frac{s}{\\sqrt{n}}$ mit $t_{[[o.df]];0{,}95} = [[o.tq]]$.', '$\\lbrack [[o.clo]]; [[o.chi]] \\rbrack$ g')
T.mc('c1', 'B-HTL 3.4', 'Die Gesamtmasse $m$ der Fische sinkt; in einem ordinatenlogarithmischen Koordinatensystem ist der Graph eine Gerade durch $(0 \\mid [[o.m0]])$ und $(30 \\mid [[o.m30]])$ ($t$ in Tagen, $m$ in kg). Welche Funktionsgleichung trifft zu?',
     'Gerade bei logarithmischer $y$-Achse $\\Leftrightarrow$ Exponentialfunktion.', '$m(t) = [[o.m0]] \\cdot [[o.b]]^t$')
T.mc('d1', 'B-HTL 4.6', 'Die momentane Änderungsrate der Fischanzahl $f$ ist proportional zur Differenz zwischen der Maximalanzahl $G$ und $f$. Eine Lösung ist $f(t) = [[o.G]] - [[o.A]] \\cdot e^{-k t}$. Welche Differenzialgleichung und welche Anfangsbedingung gehören dazu?',
     'Änderungsrate $= \\frac{df}{dt}$; $f(0)$ einsetzen.', '$\\frac{df}{dt} = k \\cdot (G - f)$; $f(0) = [[o.f0]]$')
V = []
for (n, mu, d), off, (m, xq, s), (m0, m30), (G, A) in grid([(9, 350, 2), (16, 400, 1.5), (4, 300, 3), (9, 250, 1), (25, 500, 2)], [1, 0.5, 1.5], [(9, 299, 6.3), (8, 315, 5.4), (10, 280, 4.8), (12, 330, 7.2)],
                                                         [(200, 10), (500, 40), (800, 100), (300, 20)], [(1000, 900), (800, 650), (1200, 1000), (600, 450)]):
    sg = d * math.sqrt(n)
    lo = mu - off * d
    P = Phi(off) - 0.5
    tq = T95[m - 1]
    hw = tq * s / math.sqrt(m)
    b = (m30 / m0) ** (1 / 30)
    V.append(dict(n=n, mu=mu, d=dm(d), wl=de(mu - d), wr=de(mu + d), lo=dm(lo), P=r4(P), sg=dm(sg), m=m, xq=xq, s=dm(s), df=m - 1, tq=dm(tq), clo=r2(xq - hw), chi=r2(xq + hw), m0=m0, m30=m30, b=r4(b), G=G, A=A, f0=G - A,
                  a1A=f'$P \\approx {r4(P)}$; $\\sigma = {dm(sg)}$ g', a1B=f'$P \\approx {r4(P)}$; $\\sigma = {dm(round(d / math.sqrt(n), 4))}$ g', a1C=f'$P \\approx {r4(Phi(off / math.sqrt(n)) - 0.5)}$; $\\sigma = {dm(sg)}$ g',
                  a1D=f'$P \\approx {r4(2 * P)}$; $\\sigma = {dm(d * n)}$ g',
                  b1A=f'$\\lbrack {r2(xq - hw)}; {r2(xq + hw)} \\rbrack$', b1B=f'$\\lbrack {r2(xq - 1.645 * s / math.sqrt(m))}; {r2(xq + 1.645 * s / math.sqrt(m))} \\rbrack$',
                  b1C=f'$\\lbrack {r2(xq - T975[m - 1] * s / math.sqrt(m))}; {r2(xq + T975[m - 1] * s / math.sqrt(m))} \\rbrack$' if m - 1 in T975 else f'$\\lbrack {r2(xq - tq * s / m)}; {r2(xq + tq * s / m)} \\rbrack$',
                  b1D=f'$\\lbrack {r2(xq - tq * s)}; {r2(xq + tq * s)} \\rbrack$',
                  c1A=f'$m(t) = {m0} \\cdot {r4(b)}^t$', c1B=f'$m(t) = -{dm(round((m0 - m30) / 30, 4))} t + {m0}$', c1C=f'$m(t) = {m0} \\cdot \\lg(t) + {m30}$', c1D=f'$m(t) = {m0} \\cdot t^{{{r4(b)}}}$',
                  d1A=f'$\\frac{{df}}{{dt}} = k \\cdot (G - f)$; $f(0) = {G - A}$', d1B=f'$\\frac{{df}}{{dt}} = k \\cdot f \\cdot (G - f)$; $f(0) = {G - A}$',
                  d1C=f'$\\frac{{df}}{{dt}} = k \\cdot (G - f)$; $f(0) = {G}$', d1D=f'$\\frac{{df}}{{dt}} = k \\cdot f$; $f(0) = {A}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 7 Fahrradhelme (2023-PT2)
T = Alt('bhs-2023-PT2-B-HUM-fahrradhelme', 'fahrradhelme-fixkosten-preis-gewinnfunktion', 'Fahrradhelme: Fixkosten, Preis und quadratische Gewinnfunktion',
        ['teil b', 'kostenfunktion', 'grenzkosten', 'erloesfunktion', 'gewinnfunktion', 'gleichungssystem'], grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen produziert Fahrradhelme verschiedener Modelle ($x$ … Menge in ME).'
T.mc('a1', 'B-HUM 4.4', 'Für das Modell Green gilt $K\'(x) = [[o.a]] x^2 - [[o.b]] x + [[o.c]]$; bei [[o.x0]] ME betragen die Gesamtkosten [[o.K0]] GE. Wie hoch sind die Fixkosten?',
     '$K(x) = \\int K\'(x) \\, dx + F$; $K([[o.x0]]) = [[o.K0]]$.', '$F = [[o.F]]$ GE')
T.gap('b1', 'B-HUM 4.2', 'Für das Modell Silver gilt $E(x) = -[[o.e2]] x^2 + [[o.e1]] x$. Ergänzen Sie: Das Ergebnis von $\\frac{E([[o.xe]])}{[[o.xe]]} = [[o.pe]]$ entspricht (1) bei einem Absatz von [[o.xe]] ME in der Einheit (2).',
      '$E(x) = p(x) \\cdot x$.', '(1) dem Preis, (2) GE/ME')
T.mc('c1', 'B-HUM 4.1', 'Für das Modell Gold ist $G(x) = a x^2 + b x + c$ quadratisch; die Fixkosten betragen [[o.F2]] GE, der Break-even-Point liegt bei [[o.xb]] ME, der maximale Gewinn bei [[o.xm]] ME. Wie lauten $a$, $b$ und $c$?',
     '$G(0) = -[[o.F2]]$, $G([[o.xb]]) = 0$, $G\'([[o.xm]]) = 0$.', '$a = [[o.ga]]$, $b = [[o.gb]]$, $c = -[[o.F2]]$')
V = []
for (a, b, c, F, x0), (e2, e1, xe), (F2, xb, xm) in grid([(0.003, 0.4, 18, 200, 40), (0.006, 0.6, 25, 300, 30), (0.0015, 0.3, 20, 150, 50), (0.009, 0.9, 30, 250, 20), (0.003, 0.36, 15, 400, 60)],
                                                       [(0.0045, 5.45, 700), (0.004, 6, 500), (0.005, 5, 600), (0.003, 4.5, 800), (0.006, 7.2, 400)],
                                                       [(220, 50, 300), (300, 60, 400), (180, 40, 250), (250, 50, 350), (400, 80, 500)]):
    Kv = a / 3 * x0 ** 3 - b / 2 * x0 ** 2 + c * x0
    K0 = round(Kv + F)
    ga = F2 / (xb * (xb - 2 * xm))
    gb = -2 * ga * xm
    pe = round(-e2 * xe + e1, 4)
    V.append(dict(a=dm(a), b=dm(b), c=c, x0=x0, K0=K0, F=r0(K0 - Kv), e2=dm(e2), e1=dm(e1), xe=xe, pe=dm(pe), F2=F2, xb=xb, xm=xm, ga=dm(round(ga, 6)), gb=dm(round(gb, 4)),
                  a1A=f'${r0(K0 - Kv)}$ GE', a1B=f'${r0(K0 - (a * x0 ** 3 - b * x0 ** 2 + c * x0))}$ GE', a1C=f'${r0(K0 - (a * x0 * x0 - b * x0 + c))}$ GE', a1D=f'${r0(K0 - Kv / 2)}$ GE',
                  b1g1a='dem Preis', b1g1b='dem Grenzerlös', b1g1c='den Durchschnittskosten', b1g2a='GE/ME', b1g2b='GE', b1g2c='ME',
                  c1A=f'$a = {dm(round(ga, 6))}$, $b = {dm(round(gb, 4))}$, $c = -{F2}$', c1B=f'$a = {dm(round(-ga, 6))}$, $b = {dm(round(-gb, 4))}$, $c = -{F2}$',
                  c1C=f'$a = {dm(round(ga, 6))}$, $b = {dm(round(gb, 4))}$, $c = {F2}$', c1D=f'$a = {dm(round(F2 / (xb * (xb - xm)), 6))}$, $b = {dm(round(-F2 / (xb * (xb - xm)) * xm, 4))}$, $c = -{F2}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Smartphones und Mobilfunk (2023-PT2)
T = Alt('bhs-2023-PT2-B-HTL-smartphones und mobilfunk', 'smartphones-logskala-sar-vertrauensbereich', 'Smartphones und Mobilfunk: logarithmische Skalen und Vertrauensbereich',
        ['teil b', 'logarithmische-skala', 'stichprobenmittelwert', 'konfidenzintervall', 'potenzfunktion'], grade=12, diff=3, mins=20)
T.context = 'Mobilfunk basiert auf elektromagnetischen Wellen.'
T.mc('a1', 'B-HTL 3.4', 'Auf einer logarithmischen Frequenzskala (in Hz) sind die Marken $10^6$, $10^8$ und $10^{10}$ eingetragen. An welcher Stelle $\\lg(f)$ liegt die Frequenz [[o.fq]] MHz?',
     '$[[o.fq]] \\text{ MHz} = [[o.fhz]]$ Hz; $\\lg$ davon.', '$\\lg([[o.fhz]]) \\approx [[o.lg]]$')
T.mc('b1', 'B-HTL 5.3', 'Der SAR-Wert eines Smartphone-Modells ist normalverteilt. Eine Stichprobe ergab (in W/kg): [[o.data]]. Wie lautet der zweiseitige 95-%-Vertrauensbereich für $\\mu$?',
     '$\\bar{x} \\pm t_{[[o.df]];0{,}975} \\cdot \\frac{s_{n-1}}{\\sqrt{n}}$ mit $t_{[[o.df]];0{,}975} = [[o.tq]]$.', '$\\bar{x} \\approx [[o.xq]]$, $s_{n-1} \\approx [[o.sd]]$; $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$')
T.gap('c1', 'B-HTL 3.4', 'Für die Feldstärke gilt $F(r) = [[o.fr]]$ ($k$, $\\lambda > 0$). Ergänzen Sie: Der Graph von $F$ erscheint in einem (1) Koordinatensystem als (2) Gerade.',
      '$\\lg$ einer Potenzfunktion ist linear in $\\lg r$; $\\lg$ einer Exponentialfunktion ist linear in $r$.', '(1) [[o.c1g1a]], (2) [[o.c1g2a]]')
LOG = ['abszissenlogarithmischen', 'ordinatenlogarithmischen', 'doppeltlogarithmischen']
FR = [('\\frac{k}{r^2}', 2, 'fallende'), ('\\frac{k}{r^3}', 2, 'fallende'), ('k \\cdot r^2', 2, 'steigende'), ('k \\cdot \\sqrt{r}', 2, 'steigende'),
      ('k \\cdot e^{-\\lambda r}', 1, 'fallende'), ('k \\cdot e^{\\lambda r}', 1, 'steigende'), ('k \\cdot \\lg(r)', 0, 'steigende')]
V = []
for fq, (mu, sg, n), (fr, li, dirn) in grid([2000, 900, 1800, 2600, 3500, 5000], [(0.97, 0.0027, 8), (1.2, 0.004, 8), (0.85, 0.003, 9), (1.05, 0.005, 10)], FR):
    data = [round(mu + R.gauss(0, sg), 3) for _ in range(n)]
    xq, sd = statistics.mean(data), statistics.stdev(data)
    tq = T975[n - 1]
    hw = tq * sd / math.sqrt(n)
    lg = math.log10(fq * 1e6)
    V.append(dict(fq=fq, fhz=f'{dm(fq / 1000)} \\cdot 10^9', lg=r3(lg), data='; '.join(de(x) for x in data), df=n - 1, tq=dm(tq), xq=r4(xq), sd=dm(round(sd, 5)), lo=r4(xq - hw), hi=r4(xq + hw), fr=fr,
                  a1A=f'$\\approx {r3(lg)}$', a1B=f'$\\approx {r3(math.log10(fq * 1e3))}$', a1C=f'$\\approx {r3(math.log10(fq))}$', a1D=f'$\\approx {r3(math.log(fq * 1e6))}$',
                  b1A=f'$\\lbrack {r4(xq - hw)}; {r4(xq + hw)} \\rbrack$', b1B=f'$\\lbrack {r4(xq - 1.96 * sd / math.sqrt(n))}; {r4(xq + 1.96 * sd / math.sqrt(n))} \\rbrack$',
                  b1C=f'$\\lbrack {r4(xq - tq * sd)}; {r4(xq + tq * sd)} \\rbrack$', b1D=f'$\\lbrack {r4(xq - tq * sd / n)}; {r4(xq + tq * sd / n)} \\rbrack$',
                  c1g1a=LOG[li], c1g1b=LOG[(li + 1) % 3], c1g1c=LOG[(li + 2) % 3], c1g2a=dirn, c1g2b='steigende' if dirn == 'fallende' else 'fallende', c1g2c='waagrechte'))
T.write(V)
