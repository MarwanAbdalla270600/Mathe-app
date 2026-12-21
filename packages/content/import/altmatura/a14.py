"""Altmatura AHS, Nebentermin Winter 2019/20 – Teil 2. Tennis a ist als SRDP-Aufgabe vorhanden; Aufzugsfahrt grafikgebunden bzw. SRDP."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(2014)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


skip('ahs-2019-PT3-2-27', 'im-srdp-pool', 'Aufzugsfahrt: a, b nur mit Abbildung; c in srdp-bhs-a-aufzug-beschleunigung-ruck-flaechen')

# ---------------------------------------------------------------- 25 Einsatz von Antibiotika
T = Alt('ahs-2019-PT3-2-25', 'einsatz-von-antibiotika', 'Einsatz von Antibiotika', ['typ 2', 'exponentialfunktion', 'extremstelle', 'wendestelle', 'parameter'], grade=12, diff=4, mins=22)
T.context = ('Die Anzahl der Bakterien (in Millionen) bei Antibiotikagabe wird beschrieben durch $B(t) = b \\cdot e^{k t - \\frac{c}{2} t^2}$ mit $b, c, k > 0$ '
             '($t$ in h, $b$ … Anzahl zu Beginn, $c$ … Giftwirkung).')
T.mc('a1', 'AN 3.3', 'Die Funktion $B$ hat genau eine positive Extremstelle $t_1$. Wie hängt $t_1$ von $k$ und $c$ ab?', 'Kettenregel: $B\'(t) = B(t) \\cdot (k - c t)$; $B(t) > 0$.',
     '$k - c t = 0 \\Rightarrow t_1 = \\frac{k}{c}$')
T.mc('a2', 'FA 1.5', 'Welche Auswirkung hat eine Vergrößerung von $c$ (bei gleichem $k$) auf die Extremstelle $t_1$?', '$t_1 = \\frac{k}{c}$ betrachten.',
     'Größeres $c$ ⇒ kleineres $t_1$: Das Maximum wird früher erreicht.')
T.mc('b1', 'FA 5.2', 'Für eine Population gilt $B_1(t) = [[o.b]] \\cdot e^{[[o.k]] t - [[o.ch]] t^2}$. Zu welchem Zeitpunkt $t_2 \\neq 0$ erreicht sie wieder ihre ursprüngliche Anzahl?',
     'Exponent gleich null setzen.', '$[[o.k]] t - [[o.ch]] t^2 = 0 \\Rightarrow t_2 = \\frac{[[o.k]]}{[[o.ch]]} \\approx [[o.t2]]$ h')
T.mc('b2', 'AN 1.3', 'Was gibt $B_1\'(t_2)$ im Kontext an?', '$B_1\'(t_2) = [[o.b]] \\cdot ([[o.k]] - [[o.c]] \\cdot t_2)$ berechnen.',
     '$B_1\'(t_2) = [[o.b]] \\cdot (-[[o.k]]) = -[[o.d]]$: Zum Zeitpunkt $t_2$ nimmt die Population momentan um [[o.dT]] Millionen Bakterien pro Stunde ab.')
T.mc('c1', 'AN 3.3', 'Eine andere Population mit $B_2(t) = [[o.b2]] \\cdot e^{[[o.k2]] t - \\frac{t^2}{2}}$ hat bei $t = [[o.k2]]$ ihr Maximum. Wann nimmt sie am stärksten ab?',
     'Stärkste Abnahme: Minimum von $B_2\'$, also $B_2\'\' = 0$ (mit $t >$ Maximumstelle).',
     '$B_2\'\'(t) = B_2(t) \\cdot (([[o.k2]] - t)^2 - 1) = 0 \\Rightarrow t_3 = [[o.k2]] + 1 = [[o.t3]]$ h')
T.mc('c2', 'FA 5.3', 'Wie viel Prozent der maximalen Anzahl sind zum Zeitpunkt $t_3$ noch vorhanden?', '$\\frac{B_2(t_3)}{B_2([[o.k2]])}$ berechnen.',
     '$\\frac{B_2([[o.t3]])}{B_2([[o.k2]])} = e^{-\\frac{1}{2}} \\approx 60{,}65\\,\\%$')
V = []
for b, (k, c), b2, k2 in grid([20, 10, 15, 25, 30], [(2, 0.9), (2, 0.8), (3, 1.2), (1.5, 0.6), (2.5, 1)], [5, 8, 12], [3, 4, 5, 6]):
    ch = c / 2
    t2 = k / ch
    d = b * k
    V.append(dict(b=b, k=dm(k), c=dm(c), ch=dm(ch), t2=dm(round(t2, 3)), d=dm(d), dT=de(d), b2=b2, k2=k2, t3=k2 + 1,
                  a1A='$t_1 = \\frac{k}{c}$', a1B='$t_1 = \\frac{c}{k}$', a1C='$t_1 = \\frac{2k}{c}$', a1D='$t_1 = k \\cdot c$',
                  a2A='$t_1$ wird kleiner – das Maximum tritt früher ein.', a2B='$t_1$ wird größer – das Maximum tritt später ein.', a2C='$t_1$ ändert sich nicht.',
                  a2D='$t_1$ wird kleiner – das Maximum wird größer.',
                  b1A=f'$t_2 \\approx {dm(round(t2, 3))}$ h', b1B=f'$t_2 \\approx {dm(round(k / c, 3))}$ h', b1C=f'$t_2 \\approx {dm(round(2 * t2, 3))}$ h', b1D=f'$t_2 \\approx {dm(round(ch / k, 3))}$ h',
                  b2A=f'Die Population nimmt zum Zeitpunkt $t_2$ momentan um {de(d)} Millionen Bakterien pro Stunde ab.',
                  b2B=f'Die Population hat zum Zeitpunkt $t_2$ um {de(d)} Millionen Bakterien abgenommen.',
                  b2C=f'Die Population nimmt zum Zeitpunkt $t_2$ momentan um {de(d)} Millionen Bakterien pro Stunde zu.',
                  b2D=f'Im Mittel nimmt die Population bis $t_2$ um {de(d)} Millionen Bakterien pro Stunde ab.',
                  c1A=f'$t_3 = {k2 + 1}$ h', c1B=f'$t_3 = {k2 - 1}$ h', c1C=f'$t_3 = {2 * k2}$ h', c1D=f'$t_3 = {dm(k2 + 0.5)}$ h',
                  c2A='rund 60,65 %', c2B='rund 36,79 %', c2C='rund 50 %', c2D='rund 39,35 %'))
T.write(V)

# ---------------------------------------------------------------- 26 Tennis (b, c)
T = Alt('ahs-2019-PT3-2-26', 'tennis', 'Tennis', ['typ 2', 'term-aufstellen', 'beschleunigung', 'wahrscheinlichkeit', 'prozentpunkte'], grade=11, diff=3, mins=18)
T.mc('b1', 'AG 2.1', 'Ein Ball fällt lotrecht auf den Boden und springt lotrecht zurück. Für den Restitutionskoeffizienten gilt $r = \\frac{v_2}{v_1}$ ($v_1$, $v_2$ … Beträge der Geschwindigkeit '
     'vor bzw. nach dem Aufprall). Für die Geschwindigkeitsdifferenz gilt $\\Delta v = v_2 - (-v_1)$. Wie lässt sich $\\Delta v$ durch $v_1$ und $r$ ausdrücken?',
     '$v_2 = r \\cdot v_1$ einsetzen.', '$\\Delta v = r v_1 + v_1 = v_1 \\cdot (1 + r)$')
T.mc('b2', 'AN 1.3', 'Ein Ball trifft mit $v_1 = [[o.v1]]$ m/s auf, $r = [[o.r]]$, die Kontaktzeit beträgt [[o.tcT]] s. Wie groß ist die durchschnittliche Beschleunigung während des Aufpralls?',
     'Durchschnittliche Beschleunigung = $\\frac{\\Delta v}{\\Delta t}$.', '$a = \\frac{[[o.v1]] \\cdot (1 + [[o.r]])}{[[o.tc]]} = [[o.av]]$ m/s²')
T.mc('c1', 'WS 1.3', 'Wahrscheinlichkeit $m$ für einen Matchgewinn (Fünf-Satz-Match) bei Gewinnwahrscheinlichkeit $p$ pro Game:\n\n| $p$ | 0,5 | 0,51 | 0,55 | 0,6 | 0,7 |\n'
     '|---|---|---|---|---|---|\n| $m$ | 0,5 | 0,6302 | 0,9512 | 0,9995 | 1,000 |\n\nSpieler A gewinnt ein Game mit einer um [[o.dp]] Prozentpunkte höheren Wahrscheinlichkeit als '
     'sein Gegner. Um wie viele Prozentpunkte ist As Wahrscheinlichkeit für einen Matchgewinn höher?', 'Die beiden Game-Wahrscheinlichkeiten addieren sich auf 1.',
     '$p_A = [[o.pA]]$, $p_B = [[o.pB]]$ ⇒ $m_A = [[o.mA]]$, $m_B = 1 - m_A = [[o.mB]]$; Differenz [[o.c1A]]')
T.mc('c2', 'FA 1.4', 'Gegen einen schwächeren Gegner C hat A einen Vorteil von [[o.dp2]] Prozentpunkten pro Game. Um wie viel Prozent ist As Matchgewinnwahrscheinlichkeit gegen C höher als gegen den Gegner aus der vorigen Frage?',
     'Relative Änderung von $m$.', '$\\frac{[[o.mC]]}{[[o.mA]]} - 1 \\approx [[o.rel]]$')
M = {0.51: 0.6302, 0.55: 0.9512, 0.6: 0.9995}
V = []
for v1, r, tc, (dp, dp2) in grid([4.4, 5.0, 6.2, 3.8, 7.5], [0.6, 0.55, 0.7, 0.75], [0.01, 0.005, 0.008], [(2, 10), (2, 20), (10, 20)]):
    pA = 0.5 + dp / 200
    pC = 0.5 + dp2 / 200
    mA, mC = M[round(pA, 2)], M[round(pC, 2)]
    a = v1 * (1 + r) / tc
    rel = (mC / mA - 1) * 100
    V.append(dict(v1=dm(v1), r=dm(r), tc=dm(tc), tcT=de(tc), av=dm(round(a, 1)), dp=dp, dp2=dp2, pA=dm(round(pA, 2)), pB=dm(round(1 - pA, 2)), mA=dm(mA), mB=dm(round(1 - mA, 4)),
                  mC=dm(mC), rel=dm(round(rel, 2)) + ' \\, \\%',
                  b1A='$\\Delta v = v_1 \\cdot (1 + r)$', b1B='$\\Delta v = v_1 \\cdot (r - 1)$', b1C='$\\Delta v = v_1 \\cdot (1 - r)$', b1D='$\\Delta v = r \\cdot v_1$',
                  b2A=f'rund {de(round(a, 1))} m/s²', b2B=f'rund {de(round(v1 * (1 - r) / tc, 1))} m/s²', b2C=f'rund {de(round(v1 * r / tc, 1))} m/s²', b2D=f'rund {de(round(v1 * (1 + r) * tc, 4))} m/s²',
                  c1A=f'{de(round((2 * mA - 1) * 100, 2))} Prozentpunkte', c1B=f'{dp} Prozentpunkte', c1C=f'{de(round((mA - 0.5) * 100, 2))} Prozentpunkte',
                  c1D=f'{de(round(mA * 100, 2))} Prozentpunkte',
                  c2A=f'um rund {de(round(rel, 2))} %', c2B=f'um rund {de(round((mC - mA) * 100, 2))} %', c2C=f'um rund {de(round((1 - mA / mC) * 100, 2))} %',
                  c2D=f'um rund {de(round((dp2 / dp - 1) * 100, 2))} %'))
V = [v for v in V if v['c2A'] != v['c2B']]
T.write(V)

# ---------------------------------------------------------------- 28 E-Book
T = Alt('ahs-2019-PT3-2-28', 'e-book', 'E-Book', ['typ 2', 'aenderungsmasse', 'prozent', 'exponentielles-wachstum', 'lineares-wachstum', 'binomialverteilung'],
        grade=11, diff=3, mins=22)
T.context = ('Schätzwerte für den Markt für E-Books in Deutschland:\n\n| Jahr | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 |\n|---|---|---|---|---|---|---|\n'
             '| Umsatz (Mio. €) | [[o.U]] |\n| Nutzer (Mio.) | [[o.N]] |')
T.mc('a1', 'AN 1.1', 'Wie groß sind die absolute und die relative Änderung des Umsatzes **pro Nutzer** von 2015 bis 2020?', 'Zuerst Umsatz pro Nutzer für beide Jahre berechnen.',
     '[[o.u0]] € und [[o.u5]] € pro Nutzer ⇒ [[o.a1A]]')
T.mc('a2', 'AN 1.1', 'Wie groß ist der Differenzenquotient des Umsatzes pro Nutzer für den Zeitraum von 2015 bis 2020?', 'Absolute Änderung : 5 Jahre.', '[[o.a2A]]')
T.mc('b1', 'FA 5.3', 'Die Steigerung des Umsatzes wird als „[[o.g]] Prozent Wachstum pro Jahr“ beschrieben. Wie hätte die Schätzung für 2017 lauten müssen, wenn der Umsatz ab 2015 tatsächlich '
     'jährlich um [[o.g]] % gewachsen wäre?', 'Zwei Jahre exponentielles Wachstum.', '$[[o.U0]] \\cdot [[o.q]]^2 \\approx [[o.U2]]$ Mio. €')
T.mc('b2', 'FA 2.2', 'Jemand beschreibt die Steigerung von 2015 bis 2020 als „$a$ Millionen Euro Wachstum pro Jahr“. Wie groß ist $a$?', 'Lineares Modell: gleiche absolute Zunahme pro Jahr.',
     '$a = \\frac{[[o.U5]] - [[o.U0]]}{5} = [[o.av]]$')
T.mc('c1', 'FA 1.4', '2015 hatte Deutschland rund 82,18 Mio. Einwohner, Österreich rund 8,58 Mio. Wie viele Personen aus Österreich waren 2015 E-Book-Nutzer, wenn der Anteil gleich war wie in Deutschland?',
     'Anteil in Deutschland auf Österreich übertragen.', '$\\frac{[[o.N0]]}{82{,}18} \\cdot 8{,}58 \\approx [[o.at]]$ Mio.')
T.mc('c2', 'WS 3.2', 'Von [[o.n]] zufällig ausgewählten Personen aus Österreich ist jede mit Wahrscheinlichkeit [[o.pp]] % E-Book-Nutzer ($X$ binomialverteilt). '
     'Wie groß ist die Wahrscheinlichkeit, dass mindestens [[o.k]] Nutzer in der Auswahl sind?', 'Mit Technologie: $P(X \\geq [[o.k]]) = 1 - P(X \\leq [[o.k1]])$.', '$P(X \\geq [[o.k]]) \\approx [[o.Pv]]$')
DATA = [((349, 446, 550, 659, 773, 869), (7.0, 7.8, 8.2, 8.5, 8.8, 9.1)), ((310, 402, 495, 610, 705, 820), (6.5, 7.1, 7.6, 8.0, 8.4, 8.7)),
        ((380, 470, 585, 690, 810, 905), (7.4, 8.0, 8.6, 9.0, 9.3, 9.6))]


def binom_ge(n, p, k):
    return 1 - sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k))


V = []
for (U, N), g, (n, pp, k) in grid(DATA, [20, 18, 22], [(500, 12, 50), (400, 10, 35), (600, 12, 80), (300, 15, 40), (500, 8, 50)]):
    u0, u5 = U[0] / N[0], U[5] / N[5]
    ab, rel = u5 - u0, (u5 / u0 - 1) * 100
    q = 1 + g / 100
    a = (U[5] - U[0]) / 5
    at = N[0] / 82.18 * 8.58
    P = binom_ge(n, pp / 100, k)
    V.append(dict(U=' | '.join(map(str, U)), N=' | '.join(de(x) for x in N), u0=de(round(u0, 2)), u5=de(round(u5, 2)), g=g, q=dm(q), U0=U[0], U5=U[5], U2=dm(round(U[0] * q * q, 2)),
                  av=dm(a), N0=dm(N[0]), at=dm(round(at, 4)), n=n, pp=pp, k=k, k1=k - 1, Pv=dm(round(P, 4)),
                  a1A=f'absolut rund {de(round(ab, 2))} €, relativ rund {de(round(rel, 1))} %', a1B=f'absolut rund {de(round(ab, 2))} €, relativ rund {de(round(ab / u5 * 100, 1))} %',
                  a1C=f'absolut rund {de(U[5] - U[0])} €, relativ rund {de(round((U[5] / U[0] - 1) * 100, 1))} %', a1D=f'absolut rund {de(round(ab / 5, 2))} €, relativ rund {de(round(rel / 5, 1))} %',
                  a2A=f'rund {de(round(ab / 5, 2))} € pro Nutzer und Jahr', a2B=f'rund {de(round(ab, 2))} € pro Nutzer und Jahr', a2C=f'rund {de(round(rel / 5, 2))} % pro Jahr',
                  a2D=f'rund {de(round((U[5] - U[0]) / 5, 2))} € pro Nutzer und Jahr',
                  b1A=f'rund {de(round(U[0] * q * q, 2))} Mio. €', b1B=f'rund {de(round(U[0] * (1 + 2 * g / 100), 2))} Mio. €', b1C=f'rund {de(round(U[0] * q, 2))} Mio. €',
                  b1D=f'rund {de(round(U[0] * q ** 3, 2))} Mio. €',
                  b2A=f'$a = {dm(a)}$', b2B=f'$a = {dm(round((U[5] - U[0]) / 6, 2))}$', b2C=f'$a = {U[5] - U[0]}$', b2D=f'$a = {dm(round(U[0] * g / 100, 2))}$',
                  c1A=f'rund {th(int(round(at * 1e6, -3)))} Personen', c1B=f'rund {th(int(round(N[0] * 8.58 / 100 * 1e6, -3)))} Personen',
                  c1C=f'rund {th(int(round(N[0] / 8.58 * 1e6 / 10, -3)))} Personen', c1D=f'rund {th(int(round(8.58 / 82.18 * 1e6, -3)))} Personen',
                  c2A=f'rund {de(round(P * 100, 2))} %', c2B=f'rund {de(round((1 - P) * 100, 2))} %', c2C=f'rund {de(round((P - (math.comb(n, k) * (pp / 100) ** k * (1 - pp / 100) ** (n - k))) * 100, 2))} %',
                  c2D=f'rund {de(round(math.comb(n, k) * (pp / 100) ** k * (1 - pp / 100) ** (n - k) * 100, 2))} %'))
T.write(V)
