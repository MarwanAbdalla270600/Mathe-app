"""Altmatura BHS – Teil A (alle Cluster) 2020-PT3 bis 2021: New Horizons, Niederschlagsmessung, Sicherheit auf dem Schulweg (2020-PT3),
Darts (2021-PT1), Kosmetikartikel (2021-PT2), Erkältung (2021-PT3). Zeichen- und Ableseteile werden durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, zq, Phi, r0, r1, r2, r3, r4

seed(40505)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bpmf(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def bcdf(n, p, k):
    return sum(bpmf(n, p, i) for i in range(k + 1))


def sci(x, d=2):
    e = math.floor(math.log10(abs(x)))
    return f'{dm(round(x / 10 ** e, d))} \\cdot 10^{{{e}}}'


# ---------------------------------------------------------------- New Horizons (2020-PT3)
T = Alt('bhs-2020-PT3-A-new horizons', 'new-horizons-weg-zehnerpotenz-lineares-modell-sehwinkel', 'New Horizons: zurückgelegter Weg, lineares Entfernungsmodell und Sehwinkel',
        ['teil a', 'zehnerpotenzen', 'einheiten', 'lineare-funktion', 'trigonometrie'], grade=10, diff=2)
T.context = 'New Horizons ist eine Raumsonde, die im Jahr 2006 von der Erde aus gestartet ist und immer noch unterwegs ist.'
T.mc('a1', ['A1 1.2', 'A1 1.3'], 'Eine Raumsonde bewegt sich [[o.y]] Jahre lang mit einer mittleren Geschwindigkeit von [[o.v]] km/s (1 Jahr = 365 Tage). Wie lang ist der in dieser Zeit zurückgelegte Weg?',
     'Zeit in Sekunden umrechnen: 1 Jahr = $365 \\cdot 24 \\cdot 3600$ s; Weg = Geschwindigkeit · Zeit.', '[[o.a1A]]')
T.mc('b1', 'A3 3.2', 'Die Entfernung von New Horizons von der Erde wird näherungsweise durch $E(t) = [[o.k]] \\cdot t$ beschrieben ($t$ in Jahren nach dem Start, $E(t)$ in AE). [[o.ds]] Jahre nach New Horizons startet eine weitere Sonde auf derselben Route mit [[o.ftxt]] Geschwindigkeit. Welche Funktion beschreibt die Entfernung $E_2$ dieser Sonde (für $t \\geq [[o.ds]]$, $t$ wieder in Jahren nach dem Start von New Horizons)?',
     'Startzeitpunkt verschiebt den Graphen nach rechts: $E_2(t) = k_2 \\cdot (t - [[o.ds]])$.', '[[o.b1A]]')
T.mc('c1', 'A2 2.12', 'Die Sonne (Radius $r$) wird von der Sonde aus betrachtet, die sich im Abstand $x$ vom Sonnenmittelpunkt befindet. Modellhaft wird der Sonnendurchmesser als Strecke der Länge $2r$ normal zur Verbindungslinie Sonde–Sonnenmittelpunkt angenommen. Mit welcher Formel berechnet man den Sehwinkel $\\alpha$, und wie groß ist er für $r = [[o.r]]$ km und $x = [[o.x]]$ km?',
     'Halber Sehwinkel im rechtwinkeligen Dreieck: $\\tan(\\frac{\\alpha}{2}) = \\frac{r}{x}$.', '[[o.c1A]]')
V = []
for (y, v), (k, ds, ftxt, f), (r, x) in grid([(9, 16.2), (7, 14.5), (11, 17.8), (5, 20.4), (8, 12.6)], [(3.4, 4, 'halber', 0.5), (3.1, 3, 'doppelter', 2), (2.9, 5, 'halber', 0.5), (3.6, 2, '1,5-facher', 1.5), (3.2, 6, 'dreifacher', 3)],
                                       [('696\\,000', 4.8e9), ('696\\,000', 6.2e9), ('696\\,000', 7.5e9), ('696\\,000', 5.9e9), ('696\\,000', 3.4e9)]):
    s = v * y * 365 * 86400
    rr = 696000
    al = 2 * math.degrees(math.atan(rr / x))
    o = dict(y=y, v=de(v), k=dm(k), ds=ds, ftxt=ftxt, r=r, x=sci(x, 1))
    o.update(four('a1', f'rund ${sci(s)}$ km', [f'rund ${sci(s / 86400 * 24)}$ km', f'rund ${sci(v * y * 365 * 24)}$ km', f'rund ${sci(s * 1000)}$ km', f'rund ${sci(v * y * 365 * 1440)}$ km']))
    k2 = k * f
    o.update(four('b1', f'$E_2(t) = {r2(k2)} \\cdot (t - {ds})$', [f'$E_2(t) = {r2(k2)} \\cdot (t + {ds})$', f'$E_2(t) = {r2(k2)} \\cdot t - {ds}$', f'$E_2(t) = {r2(k / f)} \\cdot (t - {ds})$' if f != 1 else '', f'$E_2(t) = {r2(k2)} \\cdot t$']))
    o.update(four('c1', f'$\\alpha = 2 \\cdot \\arctan(\\frac{{r}}{{x}})$; $\\alpha \\approx {r4(al)}°$', [f'$\\alpha = \\arctan(\\frac{{r}}{{x}})$; $\\alpha \\approx {r4(al / 2)}°$', f'$\\alpha = 2 \\cdot \\arctan(\\frac{{x}}{{r}})$; $\\alpha \\approx {r4(2 * math.degrees(math.atan(x / rr)))}°$',
                                                                                                     f'$\\alpha = \\arctan(\\frac{{2 r}}{{x}}) \\cdot 2$; $\\alpha \\approx {r4(2 * math.degrees(math.atan(2 * rr / x)))}°$', f'$\\alpha = 2 \\cdot \\arcsin(\\frac{{x}}{{r}})$; nicht berechenbar']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Niederschlagsmessung (2020-PT3)
T = Alt('bhs-2020-PT3-A-niederschlagsmessung', 'niederschlagsmessung-boxplot-prozent-stueckweise', 'Niederschlagsmessung: Boxplot, Prozentvergleich und stückweise definierte Zuordnung',
        ['teil a', 'boxplot', 'prozent', 'stueckweise-funktion'], grade=10, diff=1)
T.context = 'An Wetterstationen wird täglich die Niederschlagshöhe in mm (1 mm entspricht 1 L/m²) gemessen.'
T.mc('a1', 'A5 5.2', 'Für die täglichen Niederschlagshöhen eines Monats gilt: Minimum [[o.mn]] mm, 1. Quartil [[o.q1]] mm, Median [[o.me]] mm, 3. Quartil [[o.q3]] mm, Maximum [[o.mx]] mm. Welche Aussage ist richtig?',
     'Zwischen Minimum und $q_1$, $q_1$ und Median usw. liegen jeweils rund 25 % der Werte.', '[[o.a1A]]')
T.mc('b1', 'A1 1.5', 'Im Juni betrug die Niederschlagshöhe an einer Messstation insgesamt [[o.h]] mm. Der langjährige Normalwert für Juni beträgt [[o.nw]] mm. Um wie viel Prozent lag die Niederschlagshöhe [[o.dir]] dem Normalwert?',
     'Prozentuelle Abweichung bezogen auf den Normalwert: $\\frac{h - n}{n} \\cdot 100\\,\\%$.', '[[o.b1A]]')
T.mc('c1', 'A3 3.1', 'Bei einer Stationshöhe bis einschließlich 500 m ü. d. M. wird das Messgerät 1 m über dem Boden aufgestellt, bei mehr als 500 m bis einschließlich 800 m in 1,5 m Höhe und bei mehr als 800 m in 2 m Höhe. In welcher Höhe wird das Gerät an Stationen in [[o.H1]] m, [[o.H2]] m und [[o.H3]] m ü. d. M. aufgestellt?',
     'Genau auf die Grenzen achten: „bis einschließlich“ gehört zum unteren Bereich.', '[[o.c1A]]')
V = []
hmap = lambda H: 1 if H <= 500 else (1.5 if H <= 800 else 2)
hwrong = lambda H: 1 if H < 500 else (1.5 if H < 800 else 2)
for (mn, q1, me, q3, mx), (h, nw), (H1, H2, H3) in grid([(0, 2, 6, 15, 40), (0, 1, 4, 12, 35), (0, 3, 8, 20, 45), (0, 1.5, 5, 18, 38), (0, 0.5, 3, 10, 28)], [(79, 70), (52, 65), (96, 80), (41, 55), (88, 72)],
                                                        [(500, 650, 800), (420, 800, 950), (500, 801, 1200), (300, 500, 800), (510, 780, 820)]):
    o = dict(mn=de(mn), q1=de(q1), me=de(me), q3=de(q3), mx=de(mx), h=h, nw=nw, dir='über' if h > nw else 'unter', H1=H1, H2=H2, H3=H3)
    o.update(four('a1', f'An mindestens 75 % aller Tage betrug die Niederschlagshöhe höchstens {de(q3)} mm.', [
        'An jedem Tag dieses Monats gab es Niederschlag.', f'An über 50 % aller Tage betrug die Niederschlagshöhe mehr als {de(me)} mm.',
        'An mindestens 25 % aller Tage gab es keinen Niederschlag.', f'An 75 % aller Tage betrug die Niederschlagshöhe mehr als {de(q3)} mm.']))
    pc = abs(h - nw) / nw * 100
    o.update(four('b1', f'um rund {de(round(pc, 1))} %', [f'um rund {de(round(abs(h - nw) / h * 100, 1))} %', f'um rund {de(round(h / nw * 100, 1))} %', f'um {abs(h - nw)} %', f'um rund {de(round(nw / h * 100, 1))} %']))
    ok = '; '.join(f'{de(hmap(H))} m' for H in (H1, H2, H3))
    wr = ['; '.join(f'{de(hwrong(H))} m' for H in (H1, H2, H3)), '; '.join(f'{de(hmap(H) + 0.5 if hmap(H) < 2 else 1)} m' for H in (H1, H2, H3)), '; '.join(f'{de(round(H / 500, 1))} m' for H in (H1, H2, H3)),
          '; '.join(f'{de(1 if H < 800 else 2)} m' for H in (H1, H2, H3)), '; '.join(f'{de(hmap(H - 100))} m' for H in (H1, H2, H3))]
    o.update(four('c1', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sicherheit auf dem Schulweg (2020-PT3)
T = Alt('bhs-2020-PT3-A-sicherheit auf dem schulweg', 'schulweg-binomial-grundwert-quartil-exponentialparameter', 'Sicherheit auf dem Schulweg: Tempolimit, Quartile und ein Exponentialmodell',
        ['teil a', 'binomialverteilung', 'prozent', 'quartile', 'exponentialfunktion'], grade=11, diff=2)
T.context = 'Im Nahbereich von Schulen stellen zu- und abfahrende Fahrzeuge ein großes Problem dar.'
T.mc('a1', 'A5 5.5', 'Kfz-Lenker/innen halten sich vor einer Schule mit einer Wahrscheinlichkeit von [[o.p]] % an das Tempolimit. Wie groß ist die Wahrscheinlichkeit, dass sich von [[o.n]] zufällig ausgewählten Lenkerinnen und Lenkern mehr als die Hälfte an das Tempolimit hält?',
     'Mehr als die Hälfte von [[o.n]]: $X \\geq [[o.k]]$; $P(X \\geq [[o.k]]) = 1 - P(X \\leq [[o.km]])$.', '[[o.a1A]]')
T.mc('b1', ['A1 1.5', 'A5 5.2'], 'In einer Woche fuhren [[o.N]] kontrollierte Fahrzeuge, das sind [[o.pc]] % aller kontrollierten Fahrzeuge, langsamer als [[o.vg]] km/h. Wie viele Fahrzeuge wurden insgesamt kontrolliert, und warum kann das 3. Quartil der Geschwindigkeiten nicht [[o.v3]] km/h betragen?',
     'Grundwert = Anteil : Prozentsatz. Das 3. Quartil ist der Wert, unter dem rund 75 % der Daten liegen.', '[[o.b1A]]')
T.mc('c1', 'A3 3.5', 'Der Anteil der Schüler/innen, die mit dem Auto zur Schule gebracht werden, wird durch $f(t) = [[o.c]] + [[o.a]] \\cdot b^t$ beschrieben ($b > 0$, $b \\neq 1$). Welche Aussage ist richtig?',
     '$b^0 = 1$. Für $b > 1$ wächst $b^t$, für $0 < b < 1$ fällt $b^t$.', '[[o.c1A]]')
V = []
for (p, n), (N, pc, vg, v3), (c, a) in grid([(26, 20), (30, 16), (22, 24), (35, 14), (40, 18)], [(2958, 85, 33, 35), (1734, 80, 31, 34), (2185, 92, 35, 38), (3264, 85, 30, 32), (1407, 84, 32, 36)], [(0.1, 0.2), (0.15, 0.25), (0.05, 0.3), (0.2, 0.1), (0.12, 0.18)]):
    k = n // 2 + 1
    P = 1 - bcdf(n, p / 100, k - 1)
    tot = N / (pc / 100)
    o = dict(p=p, n=n, k=k, km=k - 1, N=et(N, 0), pc=pc, vg=vg, v3=v3, c=dm(c), a=dm(a))
    o.update(four('a1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - bcdf(n, p / 100, k - 2))}$', f'$\\approx {r4(bcdf(n, p / 100, k - 1))}$', f'$\\approx {r4(bpmf(n, p / 100, k))}$', f'$\\approx {r4(1 - bcdf(n, p / 100, k))}$']))
    o.update(four('b1', f'{et(round(tot), 0)} Fahrzeuge; da {pc} % (also mehr als 75 %) langsamer als {vg} km/h fuhren, ist $q_3 \\leq {vg}$ km/h.', [
        f'{et(round(N * pc / 100), 0)} Fahrzeuge; da {pc} % (also mehr als 75 %) langsamer als {vg} km/h fuhren, ist $q_3 \\leq {vg}$ km/h.',
        f'{et(round(tot), 0)} Fahrzeuge; das 3. Quartil muss genau {vg} km/h betragen.', f'{et(round(N * (1 + pc / 100)), 0)} Fahrzeuge; da {pc} % langsamer als {vg} km/h fuhren, ist $q_3 \\leq {vg}$ km/h.',
        f'{et(round(tot), 0)} Fahrzeuge; das 3. Quartil ist immer größer als der Median, daher ist {v3} km/h zu groß.']))
    o.update(four('c1', f'Für $b > 1$ ist $f$ streng monoton steigend, für $0 < b < 1$ streng monoton fallend; es gilt $f(0) = {dm(round(c + a, 2))}$.', [
        f'Für $b > 1$ ist $f$ streng monoton fallend, für $0 < b < 1$ streng monoton steigend; es gilt $f(0) = {dm(round(c + a, 2))}$.', f'Für $b > 1$ ist $f$ streng monoton steigend, für $0 < b < 1$ streng monoton fallend; es gilt $f(0) = {dm(c)}$, da $b^0 = 0$.',
        f'$f$ ist für jedes $b > 0$ streng monoton steigend; es gilt $f(0) = {dm(round(c + a, 2))}$.', f'Für $b > 1$ ist $f$ streng monoton steigend, für $0 < b < 1$ streng monoton fallend; es gilt $f(0) = {dm(round(c * a, 3))}$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Darts (2021-PT1)
T = Alt('bhs-2021-PT1-A-darts', 'darts-kreisflaechen-prozent-sehwinkel', 'Darts: Kreisflächen im Vergleich und Sehwinkel zur Scheibe',
        ['teil a', 'kreis', 'prozent', 'trigonometrie', 'formel'], grade=10, diff=2)
T.context = 'Beim Darts werden Pfeile auf eine kreisförmige Dartscheibe geworfen.'
T.mc('a1', ['A2 2.5', 'A1 1.5'], 'Zwei Kreise auf der Dartscheibe haben einen gemeinsamen Mittelpunkt; der innere hat den Durchmesser $d = [[o.d]]$ cm, der äußere $D = [[o.D]]$ cm. Wie viel Prozent der Fläche des äußeren Kreises macht die Fläche des inneren Kreises aus?',
     'Kreisflächen verhalten sich wie die Quadrate der Durchmesser.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Eine Dartscheibe mit Durchmesser $D$ hängt senkrecht an der Wand. Das Auge eines Spielers befindet sich auf Höhe des Scheibenmittelpunkts im Abstand $L$ von diesem. Mit welcher Formel berechnet man den Sehwinkel $\\alpha$, und wie groß ist er für $D = [[o.D]]$ cm und $L = [[o.L]]$ m?',
     'Halber Sehwinkel: $\\tan(\\frac{\\alpha}{2}) = \\frac{D/2}{L}$; Einheiten angleichen.', '[[o.b1A]]')
V = []
for (d, D), L in grid([(34, 45), (32, 45), (30, 40), (36, 46), (28, 42), (33, 44)], [2.37, 2.5, 3, 2.2, 2.8]):
    pc = (d / D) ** 2 * 100
    al = 2 * math.degrees(math.atan(D / 200 / L))
    o = dict(d=d, D=D, L=dm(L))
    o.update(four('a1', f'rund {de(round(pc, 1))} %', [f'rund {de(round(d / D * 100, 1))} %', f'rund {de(round(100 - pc, 1))} %', f'rund {de(round((d / D) ** 2 * 100 / 4, 1))} %', f'rund {de(round(math.sqrt(d / D) * 100, 1))} %']))
    o.update(four('b1', f'$\\alpha = 2 \\cdot \\arctan(\\frac{{D}}{{2 L}})$; $\\alpha \\approx {r2(al)}°$', [f'$\\alpha = \\arctan(\\frac{{D}}{{L}})$; $\\alpha \\approx {r2(math.degrees(math.atan(D / 100 / L)))}°$',
                                                                                                 f'$\\alpha = 2 \\cdot \\arctan(\\frac{{D}}{{2 L}})$; $\\alpha \\approx {r2(2 * math.degrees(math.atan(D / 2 / L)))}°$', f'$\\alpha = 2 \\cdot \\arctan(\\frac{{2 L}}{{D}})$; $\\alpha \\approx {r2(2 * math.degrees(math.atan(2 * L * 100 / D)))}°$',
                                                                                                 f'$\\alpha = \\arctan(\\frac{{D}}{{2 L}})$; $\\alpha \\approx {r2(al / 2)}°$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kosmetikartikel (2021-PT2)
T = Alt('bhs-2021-PT2-A-kosmetikartikel', 'kosmetikartikel-normalverteilung-intervall-boxplots', 'Kosmetikartikel: Füllvolumen normalverteilt und Boxplots im Vergleich',
        ['teil a', 'normalverteilung', 'boxplot', 'vergleich'], grade=12, diff=2)
T.context = 'Ein Kosmetikunternehmen kontrolliert Abfüllung und Kundschaft seiner Produkte.'
T.mc('a1', 'A5 5.6', 'Das Füllvolumen von Parfumfläschchen ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ ml und $\\sigma = [[o.sg]]$ ml. In welchem um $\\mu$ symmetrischen Intervall liegt das Füllvolumen eines zufällig ausgewählten Fläschchens mit [[o.P]] % Wahrscheinlichkeit, und wie groß ist die Wahrscheinlichkeit für höchstens [[o.g]] ml?',
     'Intervall $\\mu \\pm z \\cdot \\sigma$ mit $\\Phi(z) = \\frac{1 + P}{2}$; $P(X \\leq g)$ mit Technologie.', '[[o.a1A]]')
T.mc('b1', 'A5 5.2', 'Das Alter (in Jahren) der Kundinnen und Kunden eines Kosmetikartikels: weiblich – Minimum [[o.w0]], $q_1$ = [[o.w1]], Median [[o.w2]], $q_3$ = [[o.w3]], Maximum [[o.w4]]; männlich – Minimum [[o.m0]], $q_1$ = [[o.m1]], Median [[o.m2]], $q_3$ = [[o.m3]], Maximum [[o.m4]]. Welche Aussage trifft zu?',
     'Spannweite = Maximum − Minimum; „mehr als die Hälfte älter als …“ bedeutet: Median größer als dieser Wert.', '[[o.b1A]]')
V = []
def box():
    q = sorted(R.sample(range(48, 88), 5))
    return tuple(q)


pairs = []
while len(pairs) < 40:
    w, m = box(), box()
    st = [w[4] - w[0] < m[4] - m[0], m[0] < w[0], m[2] > w[2], w[2] > 65, w[3] > m[3]]
    if sum(st) == 1 and w[4] - w[0] != m[4] - m[0] and m[2] != w[2] and w[3] != m[3] and w[2] != 65 and m[0] != w[0]:
        pairs.append((w, m))
for (mu, sg, P, g), (w, m) in grid([(75, 1.5, 80, 76), (50, 1.2, 90, 52), (100, 2, 80, 97), (30, 0.8, 95, 31), (125, 2.5, 90, 128)], pairs):
    z = zq((1 + P / 100) / 2)
    pg = Phi((g - mu) / sg)
    o = dict(mu=mu, sg=de(sg), P=P, g=g, w0=w[0], w1=w[1], w2=w[2], w3=w[3], w4=w[4], m0=m[0], m1=m[1], m2=m[2], m3=m[3], m4=m[4])
    o.update(four('a1', f'$[{r2(mu - z * sg)}; {r2(mu + z * sg)}]$; $P \\approx {r4(pg)}$', [f'$[{r2(mu - zq(P / 100) * sg)}; {r2(mu + zq(P / 100) * sg)}]$; $P \\approx {r4(pg)}$', f'$[{r2(mu - z * sg)}; {r2(mu + z * sg)}]$; $P \\approx {r4(1 - pg)}$',
                                                                                          f'$[{r2(mu - sg)}; {r2(mu + sg)}]$; $P \\approx {r4(pg)}$', f'$[{r2(mu - z * sg * sg)}; {r2(mu + z * sg * sg)}]$; $P \\approx {r4(Phi(g - mu))}$']))
    st = [(w[4] - w[0] < m[4] - m[0], 'Die Spannweite des Alters der weiblichen Kunden ist kleiner als diejenige der männlichen Kunden.'),
          (m[0] < w[0], 'Die jüngste Person, die den Artikel gekauft hat, ist männlich.'),
          (m[2] > w[2], 'Der Median des Alters der männlichen Kunden ist größer als derjenige der weiblichen Kunden.'),
          (w[2] > 65, 'Mehr als die Hälfte der weiblichen Kunden ist älter als 65 Jahre.'),
          (w[3] > m[3], 'Das 3. Quartil des Alters der weiblichen Kunden ist größer als dasjenige der männlichen Kunden.')]
    true = [s for t, s in st if t]
    false = [s for t, s in st if not t]
    if len(true) != 1 or w[4] - w[0] == m[4] - m[0] or m[2] == w[2] or w[3] == m[3]:
        continue
    o.update(four('b1', true[0], false))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Erkältung (2021-PT3)
T = Alt('bhs-2021-PT3-A-erkältung', 'erkaeltung-kumulierte-anzahl-binomial-erwartungswert', 'Erkältung: kumulierte Anzahl, Binomialverteilung und Erwartungswert',
        ['teil a', 'polynomfunktion', 'interpretation', 'binomialverteilung', 'erwartungswert'], grade=11, diff=2)
T.context = 'In einer Stadt wird die Ausbreitung von Erkältungen beobachtet.'
T.mc('a1', ['A3 3.1', 'A4 4.2'], 'Die Gesamtanzahl der Personen, die sich seit Jahresbeginn erkältet haben, wird durch $N(t) = -[[o.a]] \\cdot t^3 + [[o.b]] \\cdot t^2 + [[o.c]] \\cdot t$ mit $0 \\leq t \\leq 13$ beschrieben ($t$ in Wochen). Was gibt $N([[o.t2]]) - N([[o.t1]])$ an?',
     'Differenz zweier Werte einer Gesamtanzahl = Anzahl der Neuerkrankungen in diesem Zeitraum.', '[[o.a1A]]')
T.mc('b1', 'A5 5.5', '[[o.p]] % der erkälteten Personen haben auch Fieber. Welche Wahrscheinlichkeit hat das Ereignis „In einer Zufallsstichprobe von [[o.n]] erkälteten Personen hat [[o.ev]] Person auch Fieber.“?',
     '„Mindestens 1“: Gegenereignis „keine“; „genau 1“: Binomialverteilung mit $k = 1$.', '[[o.b1A]]')
T.mc('b2', 'A5 5.5', 'In einer Stadt sind [[o.M]] Personen erkältet ([[o.p]] % davon mit Fieber). Wie groß ist der Erwartungswert für die Anzahl der Personen mit Fieber?',
     'Erwartungswert der Binomialverteilung: $n \\cdot p$.', '[[o.b2A]]')
V = []
for (a, b, c), (t1, t2), (p, n, ev), M in grid([(72.5, 1378, 4646), (60, 1200, 4000), (80, 1500, 5000), (55, 1100, 3800), (90, 1700, 4500)], [(4, 8), (2, 6), (5, 10), (0, 3), (7, 12)],
                                             [(20, 10, 'mindestens 1'), (20, 10, 'genau 1'), (15, 8, 'mindestens 1'), (25, 6, 'genau 1'), (10, 12, 'mindestens 1'), (30, 5, 'genau 1')], [700, 450, 1200, 960]):
    N = lambda t: -a * t ** 3 + b * t * t + c * t
    dn = N(t2) - N(t1)
    q = p / 100
    o = dict(a=dm(a), b=et(b, 0).replace('.', '\\,'), c=et(c, 0).replace('.', '\\,'), t1=t1, t2=t2, p=p, n=n, ev=ev, M=M)
    o.update(four('a1', f'die Anzahl der Personen, die sich zwischen Woche {t1} und Woche {t2} neu erkältet haben (rund {et(round(dn), 0)})', [
        f'die Anzahl der Personen, die in Woche {t2} erkältet sind (rund {et(round(dn), 0)})', f'die mittlere Anzahl der Neuerkrankungen pro Woche zwischen Woche {t1} und Woche {t2} (rund {et(round(dn), 0)})',
        f'die Anzahl der Personen, die sich bis Woche {t2} erkältet haben (rund {et(round(dn), 0)})', f'die Anzahl der Personen, die zwischen Woche {t1} und Woche {t2} wieder gesund geworden sind (rund {et(round(dn), 0)})']))
    Pm = f'$1 - {dm(1 - q)}^{{{n}}}$'
    Pg = f'${n} \\cdot {dm(q)} \\cdot {dm(1 - q)}^{{{n - 1}}}$'
    others = [f'$1 - {dm(q)}^{{{n}}}$', f'${dm(q)} \\cdot {dm(1 - q)}^{{{n - 1}}}$', f'${dm(1 - q)}^{{{n}}}$']
    o.update(four('b1', Pm if ev.startswith('mind') else Pg, ([Pg] if ev.startswith('mind') else [Pm]) + others))
    o.update(four('b2', f'{de(M * q)} Personen', [f'{de(M * (1 - q))} Personen', f'{de(round(M * q * (1 - q), 1))} Personen', f'{de(round(math.sqrt(M * q * (1 - q)), 1))} Personen', f'{de(M / p)} Personen' if M / p != M * q else f'{p} Personen']))
    V.append(o)
T.write(V)
