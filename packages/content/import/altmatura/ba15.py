"""Altmatura BHS – Teil A, Teilaufgaben ohne SRDP-Gegenstück: Farbenfrohe Gummibären, Ganzkörperhyperthermie, Bakterienkultur (2015-PT1),
Tennis (2015-PT2), Riesen-Pizza (2016-PT2). Die bereits im SRDP-Pool enthaltenen Teile werden ausgelassen, Grafikteile durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, Phi, r0, r1, r2, r3, r4

seed(41515)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


C3 = ['BAFEP', 'HAK', 'HTL']

# ---------------------------------------------------------------- Farbenfrohe Gummibären (2015-PT1)
T = Alt('bhs-2015-PT1-A-farbenfrohe gummibären', 'gummibaeren-mittelwert-anteil-aussortieren', 'Farbenfrohe Gummibären: Mittelwert aus Häufigkeiten, Farbanteil und Ausschusswahrscheinlichkeit',
        ['teil a', 'mittelwert', 'haeufigkeiten', 'prozent', 'normalverteilung'], grade=11, diff=1, schools=C3)
T.context = 'Gummibären werden in [[o.nf]] Farben bzw. [[o.ng]] Geschmacksrichtungen hergestellt; nur die Farbe [[o.col]] gibt es in [[o.k]] Geschmacksrichtungen, jede andere Farbe in genau einer.'
T.mc('a1', 'A5 5.2', 'Anzahl weißer Gummibären pro Packung: [[o.tab]]. Wie groß ist das arithmetische Mittel der Anzahl weißer Gummibären pro Packung?',
     'Gewichtetes Mittel: $\\bar{x} = \\frac{\\sum x_i \\cdot h_i}{\\sum h_i}$.', '[[o.a1A]]')
T.mc('c1', 'A1 1.5', 'In einer Packung sind alle Geschmacksrichtungen in gleichen Anteilen zu finden. Wie viel Prozent der Gummibären haben die Farbe [[o.col]]?',
     'Anteil = Anzahl der Geschmacksrichtungen dieser Farbe : Anzahl aller Geschmacksrichtungen.', '[[o.c1A]]')
T.mc('d1', 'A5 5.6', 'Die Masse ist normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.sg]]$ g. Gummibären, die um mehr als [[o.dl]] g vom Erwartungswert abweichen, werden aussortiert. Mit welcher Wahrscheinlichkeit wird ein Gummibär aussortiert?',
     '$P(\\text{aussortiert}) = 1 - P(\\mu - \\delta \\leq X \\leq \\mu + \\delta)$.', '[[o.d1A]]')
V = []
for (xs, hs), (nf, k, col), (mu, sg, dl) in grid([((17, 20, 21, 22, 24), (2, 3, 3, 1, 4)), ((15, 18, 19, 21, 23), (1, 4, 2, 3, 2)), ((16, 19, 20, 22, 25), (3, 2, 4, 2, 1)), ((18, 20, 22, 23, 26), (2, 2, 3, 4, 1)), ((14, 17, 20, 21, 24), (4, 1, 3, 2, 3))],
                                                 [(5, 2, 'Rot'), (4, 2, 'Grün'), (6, 3, 'Rot'), (5, 3, 'Gelb'), (6, 2, 'Orange')], [(2.3, 0.1, 0.25), (2.4, 0.12, 0.2), (2.2, 0.08, 0.15), (2.5, 0.15, 0.3), (2.3, 0.1, 0.18)]):
    n = sum(hs)
    m = sum(x * h for x, h in zip(xs, hs)) / n
    ng = nf - 1 + k
    pr = k / ng * 100
    pa = 2 * (1 - Phi(dl / sg))
    tab = '; '.join(f'{x} Stück in {h} Packung' + ('en' if h != 1 else '') for x, h in zip(xs, hs))
    o = dict(tab=tab, nf=nf, ng=ng, col=col, k=k, mu=dm(mu), sg=dm(sg), dl=de(dl))
    o.update(four('a1', f'$\\bar{{x}} \\approx {r2(m)}$', [f'$\\bar{{x}} \\approx {r2(sum(xs) / 5)}$' if abs(sum(xs) / 5 - m) > 0.005 else f'$\\bar{{x}} \\approx {r2(m + 0.5)}$', f'$\\bar{{x}} \\approx {r2(sum(x * h for x, h in zip(xs, hs)) / 5)}$',
                                                          f'$\\bar{{x}} = {dm(sorted(x for x, h in zip(xs, hs) for _ in range(h))[n // 2])}$', f'$\\bar{{x}} \\approx {r2(n / 5)}$']))
    o.update(four('c1', f'rund {de(round(pr, 1))} %', [f'rund {de(round(100 / nf, 1))} %', f'rund {de(round(100 / ng, 1))} %', f'rund {de(round(k / nf * 100, 1))} %', f'rund {de(round((1 - k / ng) * 100, 1))} %']))
    o.update(four('d1', f'$\\approx {r4(pa)}$', [f'$\\approx {r4(1 - pa)}$', f'$\\approx {r4(pa / 2)}$', f'$\\approx {r4(1 - Phi(dl / sg))}$' if abs(pa / 2 - (1 - Phi(dl / sg))) > 1e-4 else f'$\\approx {r4(2 * Phi(-dl / sg / 2))}$', f'$\\approx {r4(2 * Phi(-dl / sg / 2))}$', f'$\\approx {r4(Phi(dl / sg))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Ganzkörperhyperthermie (2015-PT1)
T = Alt('bhs-2015-PT1-A-ganzkörperhyperthermie', 'hyperthermie-zeitpunkt-temperatur-wendepunkt-mittelwert', 'Ganzkörperhyperthermie: Zeitpunkt einer Temperatur, stärkste Zunahme und mittlere Temperatur',
        ['teil a', 'polynomfunktion', 'wendepunkt', 'mittelwert-integral', 'gleichung'], grade=12, diff=2, schools=C3)
T.context = 'Bei einem Therapieverfahren wird die Körpertemperatur bewusst stark erhöht (künstliches Fieber). Der Verlauf wird beschrieben durch $f(t) = -[[o.a]] \\cdot t^3 + [[o.b]] \\cdot t^2 + [[o.c]] \\cdot t + [[o.d]]$ mit $0 \\leq t \\leq 5$ ($t$ in h, $f(t)$ in °C).'
T.mc('a1', 'A2 2.8', 'Zu welchem Zeitpunkt beträgt die Körpertemperatur [[o.T1]] °C?', 'Gleichung $f(t) = [[o.T1]]$ im Intervall $[0; 5]$ lösen (Technologieeinsatz).', '[[o.a1A]]')
T.mc('c1', 'A4 4.4', 'Zu welchem Zeitpunkt nimmt die Temperatur am stärksten zu?', 'Stärkste Zunahme: Maximum von $f\'$, also $f\'\'(t) = 0$.', '[[o.c1A]]')
T.mc('d1', 'A4 4.5', 'Wie hoch ist die mittlere Körpertemperatur $\\bar{f} = \\frac{1}{5} \\int_0^5 f(t)\\,\\mathrm{d}t$ während der 5 Stunden?', 'Stammfunktion bilden und Grenzen einsetzen.', '[[o.d1A]]')
V = []
for (a, b, c), d, dT in grid([(0.18, 0.85, 0.6), (0.2, 0.95, 0.5), (0.16, 0.8, 0.55), (0.22, 1.05, 0.4), (0.15, 0.7, 0.7), (0.19, 0.9, 0.45)], [36.6, 36.8, 37.0, 36.5], [0.4, 0.8, 1.2, 1.5]):
    f = lambda t: -a * t ** 3 + b * t ** 2 + c * t + d
    T1 = round(d + dT, 1)
    if f(5) > T1:
        continue
    t1 = solve(lambda t: f(t) - T1, 0, 2.5) if f(2.5) > T1 else None
    if t1 is None:
        continue
    tw = b / (3 * a)
    mean = d + c * 5 / 2 + b * 25 / 3 - a * 125 / 4
    tmax = (2 * b + math.sqrt(4 * b * b + 12 * a * c)) / (6 * a)
    o = dict(a=dm(a), b=dm(b), c=dm(c), d=dm(d), T1=de(T1))
    o.update(four('a1', f'nach rund {de(round(t1, 2))} h', [f'nach rund {de(round(tw, 2))} h', f'nach rund {de(round(tmax, 2))} h', f'nach rund {de(round(dT / c, 2))} h', f'nach rund {de(round(solve(lambda t: f(t) - T1, 2.5, 5), 2))} h' if f(5) < T1 < f(2.5) else f'nach rund {de(round(t1 + 1, 2))} h']))
    o.update(four('c1', f'nach rund {de(round(tw, 2))} h', [f'nach rund {de(round(tmax, 2))} h', f'nach rund {de(round(b / (2 * a), 2))} h', f'nach rund {de(round(2 * b / (3 * a), 2))} h', f'nach rund {de(round(b / (6 * a), 2))} h']))
    o.update(four('d1', f'rund {de(round(mean, 2))} °C', [f'rund {de(round((f(0) + f(5)) / 2, 2))} °C', f'rund {de(round(f(2.5), 2))} °C', f'rund {de(round((f(0) + f(tmax) + f(5)) / 3, 2))} °C', f'rund {de(round(f(tmax), 2))} °C']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bakterienkultur (2015-PT1, HTL)
T = Alt('bhs-2015-PT1-A-bakterienkultur', 'bakterienkultur-differenzialgleichung-wachstum-logistisch', 'Bakterienkultur: exponentielles Wachstum aus der Differenzialgleichung und logistisches Wachstum',
        ['teil a', 'differenzialgleichung', 'exponentialfunktion', 'logistisches-wachstum'], grade=12, diff=2, schools=['HTL'])
T.context = 'Eine Bakterienkultur mit [[o.N0]] Bakterien wird zum Zeitpunkt $t = 0$ angelegt. Nach [[o.t1]] Minuten werden [[o.N1]] Bakterien gezählt. Die Änderungsrate $N\'(t)$ ist proportional zu $N(t)$ ($t$ in Minuten).'
T.mc('a1', 'A3 3.5', 'Welche Differenzialgleichung beschreibt das Wachstum, und wie lautet ihre Lösung mit den gegebenen Daten?', 'Trennen der Variablen liefert $N(t) = N_0 \\cdot e^{k t}$; $k$ aus dem zweiten Messwert.', '[[o.a1A]]')
T.mc('a2', 'A3 3.5', 'Wie viele Bakterien sind nach [[o.h]] Stunden vorhanden, und wie ändert sich das Wachstum bei größerer Wachstumsrate $k$?', 'Stunden in Minuten umrechnen.', '[[o.a2A]]')
T.mc('c1', 'A3 3.5', 'Eine andere Kultur wird durch $\\frac{\\mathrm{d}B}{\\mathrm{d}t} = [[o.kl]] \\cdot B \\cdot ([[o.G]] - B)$ mit $B > 0$ beschrieben. Für welche Werte von $B$ nimmt die Bakterienanzahl zu, und bei welcher Anzahl ist das Wachstum am größten?',
     'Vorzeichen der rechten Seite untersuchen; das Produkt $B \\cdot (G - B)$ ist bei $B = \\frac{G}{2}$ maximal.', '[[o.c1A]]')
V = []
for (N0, t1, N1), h, (kl, G) in grid([(50, 100, 750), (40, 90, 600), (60, 120, 900), (30, 80, 480), (80, 100, 1000)], [3, 2, 4, 5], [('8{,}35 \\cdot 10^{-5}', 1000), ('6{,}2 \\cdot 10^{-5}', 1500), ('4{,}1 \\cdot 10^{-5}', 2000), ('1{,}2 \\cdot 10^{-4}', 800)]):
    k = math.log(N1 / N0) / t1
    Nh = N0 * math.exp(k * 60 * h)
    Nhw = N0 * math.exp(k * h)
    kd = dm(round(k, 5))
    o = dict(N0=N0, t1=t1, N1=N1, h=h, kl=kl, G=eu(G, 0))
    o.update(four('a1', f'$N\' = k \\cdot N$; $N(t) = {N0} \\cdot e^{{{kd} t}}$', [f'$N\' = k$; $N(t) = {N0} + {dm(round((N1 - N0) / t1, 2))} t$', f'$N\' = k \\cdot N$; $N(t) = {N0} \\cdot e^{{{dm(round((N1 / N0) / t1, 5))} t}}$',
                                                                                  f'$N\' = k \\cdot t$; $N(t) = {N0} + {dm(round(k / 2, 5))} t^2$', f'$N\' = k \\cdot N$; $N(t) = {N1} \\cdot e^{{{kd} t}}$']))
    o.update(four('a2', f'rund {et(round(Nh), 0)} Bakterien; die Anzahl wächst schneller.', [f'rund {et(round(Nhw), 0)} Bakterien; die Anzahl wächst schneller.', f'rund {et(round(Nh), 0)} Bakterien; die Anzahl wächst langsamer.',
                                                                                         f'rund {et(round(Nh), 0)} Bakterien; nur der Anfangsbestand wird größer.', f'rund {et(round(N0 + (N1 - N0) / t1 * 60 * h), 0)} Bakterien; die Anzahl wächst schneller.']))
    o.update(four('c1', f'für $0 < B < {eu(G, 0)}$; am größten bei $B = {eu(G / 2, 0)}$', [f'für $B > {eu(G, 0)}$; am größten bei $B = {eu(G / 2, 0)}$', f'für $0 < B < {eu(G, 0)}$; am größten bei $B = {eu(G, 0)}$',
                                                                                          f'für alle $B > 0$; am größten bei $B = {eu(G / 2, 0)}$', f'für $0 < B < {eu(G / 2, 0)}$; am größten bei $B = {eu(G / 4, 0)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Tennis (2015-PT2)
T = Alt('bhs-2015-PT2-A-tennis', 'tennis-boxplot-quartile-aufschlag-netzhoehe', 'Tennis: Quartile der Aufschlaggeschwindigkeit und Aufschlag als Gerade über das Netz',
        ['teil a', 'boxplot', 'quartile', 'lineare-funktion', 'aehnlichkeit'], grade=10, diff=1, schools=C3)
T.context = 'Im Rahmen der Nachwuchsförderung werden die Leistungen der Teilnehmer eines Tennisturniers beobachtet.'
T.mc('a1', 'A5 5.2', 'Für die Aufschlaggeschwindigkeiten (in km/h) ergibt der Boxplot: Minimum [[o.mn]], 1. Quartil [[o.q1]], Median [[o.md]], 3. Quartil [[o.q3]], Maximum [[o.mx]]. Welche Geschwindigkeit wurde von (mindestens) 25 % der Teilnehmer nicht übertroffen, und wie groß ist der Quartilsabstand?',
     '25 % der Werte liegen höchstens beim 1. Quartil; Quartilsabstand $= q_3 - q_1$.', '[[o.a1A]]')
T.mc('b1', ['A3 3.2', 'A2 2.5'], 'Ein Spieler trifft den Ball in [[o.h]] m Höhe genau über der Mitte der Grundlinie und zielt geradlinig auf die Mitte der gegnerischen Aufschlaglinie. Die Grundlinie ist [[o.dn]] m vom Netz entfernt, die Aufschlaglinie [[o.ds]] m hinter dem Netz. Der Ball muss das Netz in mindestens [[o.nh]] m Höhe überqueren. Geht der Ball über das Netz?',
     'Gerade durch $(0 \\mid [[o.h]])$ und $([[o.dn]] + [[o.ds]] \\mid 0)$; Höhe an der Stelle $x = [[o.dn]]$ berechnen.', '[[o.b1A]]')
V = []
for (mn, q1, md, q3, mx), h, (dn, ds, nh) in grid([(92, 105, 118, 126, 148), (85, 98, 110, 121, 140), (100, 112, 121, 133, 155), (88, 101, 114, 128, 150), (95, 108, 116, 124, 142)],
                                                  [2.3, 2.5, 2.7, 2.9, 3.1, 3.3], [(11.9, 6.4, 1), (11.9, 6.4, 0.9)]):
    y = h * ds / (dn + ds)
    ok = y >= nh
    tx = lambda yy, s: f'{s}: Er überquert die Netzlinie in rund {de(round(yy, 2))} m Höhe.'
    o = dict(mn=mn, q1=q1, md=md, q3=q3, mx=mx, h=de(h), dn=de(dn), ds=de(ds), nh=de(nh))
    o.update(four('a1', f'{q1} km/h; Quartilsabstand {q3 - q1} km/h', [f'{md} km/h; Quartilsabstand {q3 - q1} km/h', f'{q1} km/h; Quartilsabstand {mx - mn} km/h', f'{q3} km/h; Quartilsabstand {q3 - q1} km/h', f'{q1} km/h; Quartilsabstand {q3 - md} km/h']))
    o.update(four('b1', tx(y, 'Ja' if ok else 'Nein'), [tx(y, 'Nein' if ok else 'Ja'), tx(h * dn / (dn + ds), 'Ja' if h * dn / (dn + ds) >= nh else 'Nein'), tx(h * ds / dn, 'Ja' if h * ds / dn >= nh else 'Nein'), tx(h - nh, 'Ja' if h - nh >= nh else 'Nein')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Riesen-Pizza (2016-PT2)
T = Alt('bhs-2016-PT2-A-riesen pizza', 'riesenpizza-flaeche-skalierung-preisminimum-normalverteilung', 'Riesen-Pizza: Flächenvervielfachung, minimaler Preis pro Fläche und Normalverteilung des Durchmessers',
        ['teil a', 'kreis', 'quadratische-funktion', 'extremwert', 'normalverteilung'], grade=11, diff=2)
T.context = 'In den USA wird die Größe einer Pizza durch ihren Durchmesser in Inches angegeben. Pizzen werden als kreisrund angenommen.'
T.mc('b1', 'A2 2.6', 'Der Durchmesser einer Pizza wird [[o.ktxt]]. Wie ändert sich der Flächeninhalt?', '$A = \\frac{\\pi}{4} d^2$: Der Flächeninhalt ist proportional zum Quadrat des Durchmessers.', '[[o.b1A]]')
T.mc('c1', ['A4 4.4', 'A2 2.5'], 'Der Preis pro Flächeneinheit (in US-Dollar pro Quadrat-Inch) wird durch $P(d) = [[o.p]] \\cdot d^2 - [[o.q]] \\cdot d + [[o.r]]$ mit $8 \\leq d \\leq 30$ beschrieben. Für welchen Durchmesser ist er am geringsten, und wie viel kostet diese Pizza?',
     'Scheitel bei $P\'(d) = 0$; Preis = $P(d) \\cdot \\frac{\\pi}{4} d^2$.', '[[o.c1A]]')
T.mc('d1', 'A5 5.6', 'Die Durchmesser von „[[o.mu]]-Inch-Pizzen“ sind normalverteilt mit $\\mu = [[o.mu]]$ Inch und $\\sigma = [[o.sg]]$ Inch. Wie groß ist die Wahrscheinlichkeit, dass eine Pizza einen Durchmesser von mindestens [[o.x]] Inch hat?',
     '$P(X \\geq x) = 1 - \\Phi(\\frac{x - \\mu}{\\sigma})$.', '[[o.d1A]]')
V = []
for (k, ktxt), (p, q, r), (mu, sg, x) in grid([(2, 'verdoppelt'), (3, 'verdreifacht'), (1.5, 'um 50 % vergrößert'), (0.5, 'halbiert')], [(0.0003, 0.015, 0.2619), (0.0004, 0.016, 0.28), (0.0002, 0.011, 0.24), (0.0005, 0.022, 0.31), (0.00025, 0.012, 0.25)],
                                              [(16, 0.3, 16.2), (12, 0.25, 12.4), (14, 0.4, 14.5), (18, 0.35, 18.3), (16, 0.2, 16.3)]):
    d0 = q / (2 * p)
    if not 8 <= d0 <= 30:
        continue
    pr = (p * d0 * d0 - q * d0 + r) * math.pi / 4 * d0 * d0
    px = 1 - Phi((x - mu) / sg)
    kk = k * k
    ft = lambda f: f'Er wird mit dem Faktor {de(f)} multipliziert.'
    o = dict(ktxt=ktxt, p=dm(p), q=dm(q), r=dm(r), mu=mu, sg=dm(sg), x=de(x))
    o.update(four('b1', ft(kk), [ft(k), ft(2 * k), ft(round(kk * math.pi, 2)), ft(round(math.sqrt(k), 2))]))
    pm = p * d0 * d0 - q * d0 + r
    o.update(four('c1', f'$d = {r1(d0)}$ Inch; rund {de(round(pr, 2))} Dollar', [f'$d = {r1(d0)}$ Inch; rund {de(round(pm, 2))} Dollar', f'$d = {r1(d0)}$ Inch; rund {de(round(pm * math.pi * d0 * d0, 2))} Dollar',
                                                                                  f'$d = {r1(q / p)}$ Inch; rund {de(round(pr, 2))} Dollar' if q / p <= 30 else f'$d = 30$ Inch; rund {de(round((p * 900 - q * 30 + r) * math.pi * 225, 2))} Dollar', f'$d = 8$ Inch; rund {de(round((p * 64 - q * 8 + r) * math.pi * 16, 2))} Dollar']))
    o.update(four('d1', f'$\\approx {r4(px)}$', [f'$\\approx {r4(1 - px)}$', f'$\\approx {r4(1 - Phi((x - mu) / sg ** 2))}$', f'$\\approx {r4(0.5 - px)}$', f'$\\approx {r4(2 * px)}$']))
    V.append(o)
T.write(V)
