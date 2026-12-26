"""Altmatura BHS – Teil A, Teilaufgaben ohne SRDP-Gegenstück: Brennofen (b, c; 2016-PT2), Körpergröße (a, b1), Skatepark (a), Windräder (a, c) (2016-PT3).
Zeichenaufträge werden durch Rechnungen ersetzt."""
import math, statistics, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, zq, r0, r1, r2, r3, r4

seed(41818)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Brennofen (2016-PT2)
T = Alt('bhs-2016-PT2-A-brennofen', 'brennofen-tangente-achsenabschnitt-differenzenquotient-kettenregel', 'Brennofen: Tangente mit gegebenem Achsenabschnitt, Differenzenquotient und Kettenregel',
        ['teil a', 'exponentialfunktion', 'tangente', 'differenzenquotient', 'kettenregel'], grade=12, diff=2)
T.context = 'Ein Krug kühlt nach der Entnahme aus dem Brennofen gemäß $T(t) = [[o.U]] + [[o.A]] \\cdot e^{-[[o.k]] \\cdot t}$ ab ($t$ in h, $T(t)$ in °C).'
T.mc('b1', 'A4 4.2', 'An welcher Stelle $t_0$ hat die Tangente an den Graphen von $T$ den Achsenabschnitt [[o.d]] auf der vertikalen Achse?',
     'Tangente: $y = T\'(t_0) \\cdot (t - t_0) + T(t_0)$; bei $t = 0$ muss $y = [[o.d]]$ gelten. Gleichung mit Technologieeinsatz lösen.', '[[o.b1A]]')
T.mc('b2', 'A4 4.2', 'Was wird mit dem Ausdruck $\\frac{T([[o.t2]]) - T([[o.t1]])}{[[o.dt]]}$ berechnet?', 'Differenzenquotient = mittlere Änderungsrate.', '[[o.b2A]]')
T.mc('c1', 'A4 4.1', 'Jemand berechnet die Ableitung als $T\'(t) = [[o.A]] \\cdot e^{-[[o.k]] \\cdot t}$. Welche Ableitungsregel wurde verletzt, und wie lautet die richtige Ableitung?', 'Innere Ableitung von $-[[o.k]] \\cdot t$ beachten.', '[[o.c1A]]')
V = []
for (U, A, k), d, (t1, t2) in grid([(20, 780, 1.2825), (20, 900, 1.1), (25, 800, 0.95), (18, 950, 1.35), (22, 700, 0.8)], [600, 500, 400, 700], [(1, 3), (0.5, 2), (2, 4), (1, 2), (0.5, 1.5)]):
    Tf = lambda t: U + A * math.exp(-k * t)
    D = lambda t: -k * A * math.exp(-k * t)
    g = lambda t: Tf(t) - t * D(t) - d
    if not (g(0) > 0 and g(6) < 0) and not (g(0) < 0 and g(6) > 0):
        continue
    if d >= U + A or d <= U:
        continue
    t0 = solve(g, 0, 6)
    dt = t2 - t1
    o = dict(U=U, A=A, k=dm(k), d=d, t1=dm(t1), t2=dm(t2), dt=dm(dt))
    o.update(four('b1', f'$t_0 \\approx {r2(t0)}$ h', [f'$t_0 \\approx {r2(math.log(A / (d - U)) / k)}$ h', f'$t_0 \\approx {r2(t0 / 2)}$ h', f'$t_0 \\approx {r2(t0 + 0.5)}$ h', f'$t_0 \\approx {r2(1 / k)}$ h']))
    o.update(four('b2', f'Die mittlere Temperaturänderung pro Stunde im Zeitintervall $[{dm(t1)}; {dm(t2)}]$ (in °C/h).', [f'Die Temperaturänderung pro Stunde zum Zeitpunkt $t = {dm(t2)}$ h.', f'Die mittlere Temperatur im Zeitintervall $[{dm(t1)}; {dm(t2)}]$.',
                                                                                                          f'Die gesamte Temperaturabnahme im Zeitintervall $[{dm(t1)}; {dm(t2)}]$ (in °C).', f'Die relative Temperaturänderung im Zeitintervall $[{dm(t1)}; {dm(t2)}]$ (in Prozent).']))
    o.update(four('c1', f'Kettenregel; $T\'(t) = -{dm(round(k * A, 2))} \\cdot e^{{-{dm(k)} \\cdot t}}$', [f'Produktregel; $T\'(t) = {U} \\cdot e^{{-{dm(k)} \\cdot t}}$', f'Summenregel; $T\'(t) = {U} + {A} \\cdot e^{{-{dm(k)} \\cdot t}}$',
                                                                                                f'Kettenregel; $T\'(t) = {dm(round(k * A, 2))} \\cdot e^{{-{dm(k)} \\cdot t}}$', f'Potenzregel; $T\'(t) = -{dm(k)} \\cdot {A} \\cdot e^{{-{dm(k)} \\cdot t - 1}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Körpergröße (2016-PT3)
T = Alt('bhs-2016-PT3-A-körpergröße', 'koerpergroesse-mittelwert-median-tippfehler-quantil', 'Körpergröße: Mittelwert, Standardabweichung, Median bei einem Tippfehler und Quantil der Normalverteilung',
        ['teil a', 'mittelwert', 'standardabweichung', 'median', 'normalverteilung', 'quantile'], grade=11, diff=2)
T.context = 'An einer Universität werden Daten zur Körpergröße männlicher Sportstudenten erhoben. Gemessene Körpergrößen (in cm) von 10 zufällig ausgewählten Studenten: [[o.xs]].'
T.mc('a1', 'A5 5.2', 'Wie groß sind das arithmetische Mittel und die Standardabweichung (der Stichprobe, Nenner $n$) dieser Körpergrößen?', 'Technologieeinsatz; Standardabweichung mit Nenner $n$.', '[[o.a1A]]')
T.mc('a2', 'A5 5.2', 'Durch einen Tippfehler wird statt eines Messwerts ein Wert über 1000 cm eingegeben. Dadurch ändert sich der Median von [[o.m0]] cm auf [[o.m1]] cm. Welche Messwerte kommen für die fehlerhafte Eingabe in Frage?',
     'Der neue Median ist das Mittel aus dem 6. und 7. Wert der ursprünglichen Liste, wenn ein Wert der unteren Hälfte ersetzt wird.', '[[o.a2A]]')
T.mc('b1', 'A5 5.6', 'Die Körpergröße ist normalverteilt mit $\\mu = [[o.mu]]$ cm und $\\sigma = [[o.sg]]$ cm. Welche Körpergröße wird von einem zufällig ausgewählten Studenten mit [[o.P]] % Wahrscheinlichkeit überschritten?',
     'Gesucht ist das $(1 - [[o.Pd]])$-Quantil.', '[[o.b1A]]')
V = []
for xs, (mu, sg, P) in grid([[168, 169, 171, 174, 179, 181, 182, 183, 188, 191], [165, 170, 172, 175, 177, 180, 184, 185, 187, 193], [166, 168, 173, 176, 178, 182, 183, 186, 189, 190],
                             [170, 171, 174, 176, 179, 183, 185, 187, 190, 194], [163, 167, 170, 173, 176, 178, 181, 184, 186, 192]], [(178, 6.5, 80), (180, 7, 90), (176, 6, 75), (179, 7.5, 85), (177, 5.5, 70)]):
    m = statistics.mean(xs)
    s = statistics.pstdev(xs)
    ss = statistics.stdev(xs)
    m0 = (xs[4] + xs[5]) / 2
    m1 = (xs[5] + xs[6]) / 2
    q = mu + zq(1 - P / 100) * sg
    lower = ', '.join(str(x) for x in xs[:5])
    o = dict(xs=', '.join(str(x) for x in xs), m0=de(m0), m1=de(m1), mu=dm(mu), sg=dm(sg), P=P, Pd=dm(P / 100))
    o.update(four('a1', f'$\\bar{{x}} = {r1(m)}$ cm; $s \\approx {r2(s)}$ cm', [f'$\\bar{{x}} = {r1(m)}$ cm; $s \\approx {r2(s * s)}$ cm', f'$\\bar{{x}} = {r1(m0)}$ cm; $s \\approx {r2(s)}$ cm', f'$\\bar{{x}} = {r1(m)}$ cm; $s \\approx {r2((max(xs) - min(xs)) / 2)}$ cm',
                                                                          f'$\\bar{{x}} = {r1(m)}$ cm; $s \\approx {r2(s / math.sqrt(10))}$ cm']))
    o.update(four('a2', f'jeder der Werte {lower}', [f'jeder der Werte {", ".join(str(x) for x in xs[5:])}', f'nur der Wert {xs[0]}', f'nur der Wert {xs[4]}', f'nur der Wert {xs[9]}']))
    o.update(four('b1', f'rund {de(round(q, 1))} cm', [f'rund {de(round(2 * mu - q, 1))} cm', f'rund {de(round(mu - (P / 100) * sg, 1))} cm', f'rund {de(round(mu + zq(P / 100) * sg * 2, 1))} cm', f'rund {de(round(mu - zq(1 - P / 200) * sg, 1))} cm']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Skatepark (2016-PT3, a)
T = Alt('bhs-2016-PT3-A-skatepark', 'skatepark-halfpipe-querschnitt-dichte-umrechnen', 'Skatepark: Querschnittsfläche einer Halfpipe und Umrechnung der Dichte',
        ['teil a', 'flaecheninhalt', 'kreis', 'formel-aufstellen', 'einheiten'], grade=10, diff=1)
T.context = 'Der Querschnitt einer Halfpipe ist ein Rechteck der Breite $2a + b$ und der Höhe $h$, aus dem oben eine Mulde ausgespart ist: in der Mitte ein Rechteck der Breite $b$ und Tiefe $r$, links und rechts davon je ein Viertelkreis mit dem Radius $r$ (mit $r \\leq a$, $r < h$).'
T.mc('a1', ['A2 2.6', 'A2 2.5'], 'Welche Formel beschreibt den Flächeninhalt $A$ der Querschnittsfläche, und wie groß ist er für $a = [[o.a]]$ m, $b = [[o.b]]$ m, $h = [[o.h]]$ m und $r = [[o.r]]$ m?',
     'Rechteck minus ausgesparte Teile; zwei Viertelkreise ergeben einen Halbkreis.', '[[o.a1A]]')
T.mc('a2', 'A1 1.3', 'Die Halfpipe wird aus Beton mit der Dichte [[o.rho]] t/m³ gefertigt. Wie groß ist die Dichte in g/cm³ und wie viel Beton (in t) braucht man für eine [[o.L]] m lange Halfpipe mit dem obigen Querschnitt?',
     '1 t = $10^6$ g und 1 m³ = $10^6$ cm³; Masse = Volumen · Dichte.', '[[o.a2A]]')
V = []
for (a, b, h, r), (rho, L) in grid([(3, 4, 3.5, 3), (2.5, 3, 3, 2.5), (3.5, 5, 4, 3.2), (2, 4, 2.5, 2), (3, 6, 3.4, 2.8)], [(2.4, 4), (2.3, 5), (2.5, 3), (2.2, 6), (2.35, 4.5)]):
    A = (2 * a + b) * h - b * r - r * r * math.pi / 2
    Aw = (2 * a + b) * h - b * r - r * r * math.pi
    Aw2 = (2 * a + b) * h - r * r * math.pi / 2
    m = A * L * rho
    F = lambda f, v: f'${f}$; $A \\approx {r2(v)}$ m²'
    o = dict(a=dm(a), b=dm(b), h=dm(h), r=dm(r), rho=de(rho), L=de(L))
    o.update(four('a1', F('A = (2a + b) \\cdot h - b \\cdot r - \\frac{r^2 \\pi}{2}', A), [x for x in [F('A = (2a + b) \\cdot h - b \\cdot r - r^2 \\pi', Aw), F('A = (2a + b) \\cdot h - \\frac{r^2 \\pi}{2}', Aw2),
                                                                                         F('A = (2a + b) \\cdot h - b \\cdot r - \\frac{r^2 \\pi}{4}', (2 * a + b) * h - b * r - r * r * math.pi / 4), F('A = (2a + b) \\cdot h - b \\cdot r - r \\pi', (2 * a + b) * h - b * r - r * math.pi)] if '-' not in x.split('approx')[1]]))
    o.update(four('a2', f'{de(rho)} g/cm³; rund {de(round(m, 1))} t', [f'{de(rho / 1000)} g/cm³; rund {de(round(m, 1))} t', f'{et(rho * 1000, 0)} g/cm³; rund {de(round(m, 1))} t', f'{de(rho)} g/cm³; rund {de(round(A * rho, 1))} t', f'{de(rho)} g/cm³; rund {de(round(A * L / rho, 1))} t']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Windräder (2016-PT3, a, c)
T = Alt('bhs-2016-PT3-A-windräder', 'windraeder-rotordurchmesser-leistung-relative-aenderung', 'Windräder: Rotordurchmesser aus der Nennleistung, Windgeschwindigkeit und relative Leistungsänderung',
        ['teil a', 'kreis', 'formel-umformen', 'quadratische-funktion', 'relative-aenderung'], grade=11, diff=2)
T.context = 'Die Nennleistung eines Windrads wird vereinfacht durch $P_N = c \\cdot A$ mit $c = [[o.c]] \\cdot 10^{-3}$ MW/m² berechnet ($A$ … von den Rotoren überstrichene Kreisfläche in m²).'
T.mc('a1', ['A2 2.6', 'A2 2.5'], 'Ein Windrad hat eine Nennleistung von [[o.PN]] MW. Wie groß ist der Durchmesser der überstrichenen Kreisfläche?', '$A = \\frac{P_N}{c}$ und $A = \\frac{d^2 \\pi}{4}$.', '[[o.a1A]]')
T.mc('c1', 'A2 2.8', 'Für $5 \\leq v \\leq 10$ (Windgeschwindigkeit in m/s) gilt $P(v) = [[o.p2]] v^2 - [[o.p1]] v + [[o.p0]]$ (Leistung in MW). Bei welcher Windgeschwindigkeit wird eine Leistung von [[o.L]] MW erzielt?',
     'Quadratische Gleichung $P(v) = [[o.L]]$ lösen, Lösung im Intervall $[5; 10]$ wählen.', '[[o.c1A]]')
T.mc('c2', 'A4 4.2', 'Was wird mit $\\frac{P([[o.v2]]) - P([[o.v1]])}{P([[o.v1]])}$ ermittelt?', 'Änderung bezogen auf den Ausgangswert.', '[[o.c2A]]')
V = []
for c, PN, (p2, p1, p0, L), (v1, v2) in grid([0.169, 0.18, 0.155], [0.85, 1.2, 2, 0.6, 1.5], [(0.0175, 0.0796, 0.0391, 0.5), (0.018, 0.08, 0.04, 0.6), (0.016, 0.07, 0.03, 0.45), (0.019, 0.085, 0.045, 0.7)], [(7, 8), (6, 7), (8, 9), (6, 8)]):
    A = PN / (c * 1e-3)
    d = math.sqrt(4 * A / math.pi)
    disc = p1 * p1 - 4 * p2 * (p0 - L)
    v = (p1 + math.sqrt(disc)) / (2 * p2)
    if not 5 <= v <= 10:
        continue
    o = dict(c=dm(c), PN=de(PN), p2=dm(p2), p1=dm(p1), p0=dm(p0), L=de(L), v1=v1, v2=v2)
    o.update(four('a1', f'rund {de(round(d, 1))} m', [f'rund {de(round(math.sqrt(A / math.pi), 1))} m', f'rund {de(round(math.sqrt(4 * PN / (c * math.pi)), 2))} m', f'rund {et(A / math.pi, 1)} m', f'rund {de(round(math.sqrt(A), 1))} m']))
    vm = (p1 - math.sqrt(disc)) / (2 * p2)
    o.update(four('c1', f'bei rund {de(round(v, 2))} m/s', [f'bei rund {de(round(vm, 2))} m/s' if vm > 0 else f'bei rund {de(round(-vm, 2))} m/s', f'bei rund {de(round(math.sqrt(L / p2), 2))} m/s', f'bei rund {de(round((L - p0) / p2 / 10, 2))} m/s',
                                                         f'bei rund {de(round(v + 1, 2))} m/s']))
    o.update(four('c2', f'Die relative Änderung der Leistung, wenn die Windgeschwindigkeit von {v1} m/s auf {v2} m/s steigt.', [f'Die absolute Änderung der Leistung, wenn die Windgeschwindigkeit von {v1} m/s auf {v2} m/s steigt.',
                                                                                                                         f'Die mittlere Änderungsrate der Leistung im Intervall $[{v1}; {v2}]$ in MW pro m/s.', f'Die momentane Änderungsrate der Leistung bei {v1} m/s.',
                                                                                                                         f'Die relative Änderung der Windgeschwindigkeit, wenn die Leistung von $P({v1})$ auf $P({v2})$ steigt.']))
    V.append(o)
T.write(V)
