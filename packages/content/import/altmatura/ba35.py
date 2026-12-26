"""Altmatura BHS – Teil A 2024-PT2: Grundstücke (a, b), Pendlersituation in Österreich (FREI: a als Quartilsklassen, b, c2),
Windkraftanlagen (a2, b), Kunststoffmüll (b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42735)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def binc(n, p, k0):
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k0, n + 1))


# ---------------------------------------------------------------- Grundstücke (a, b)
T = Alt('bhs-2024-PT2-A-grundstücke', 'grundstueck-trapez-seite-flaeche-massstab-hangweg', 'Grundstücke: rechtwinkeliges Trapez, Maßstab und Höhe eines Hangwegs',
        ['teil a', 'trigonometrie', 'trapez', 'massstab', 'steigung'], grade=10, diff=1)
T.context = ('Ein Grundstück hat die Form eines Trapezes mit den parallelen Seiten $a = [[o.a]]$ m und $c = [[o.c]]$ m. Die Seite $b$ steht auf beiden parallelen Seiten normal. '
             'Die vierte Seite schließt mit der Seite $c$ einen Winkel von [[o.w]]° ein.')
T.mc('a1', 'A2 2.12', 'Wie lang ist die Seite $b$?', 'Teildreieck mit der Kathete $c - a$ und dem Winkel $[[o.w]]° - 90°$ bzw. $180° - [[o.w]]°$ betrachten.', '[[o.a1A]]')
T.mc('a2', 'A2 2.5', 'Wie groß ist der Flächeninhalt des Grundstücks?', '$A = \\frac{(a + c) \\cdot b}{2}$', '[[o.a2A]]')
T.mc('a3', 'A1 1.3', 'In einem Plan ist die Seite $a$ als Strecke mit der Länge [[o.pl]] cm eingezeichnet. In welchem Maßstab ist der Plan gezeichnet?', 'Beide Längen in dieselbe Einheit umrechnen.', '[[o.a3A]]')
T.mc('b1', 'A2 2.12', 'Ein geradliniger Weg führt mit zwei Abschnitten von der Grundstücksgrenze zur Haustür: [[o.l1]] m (waagrecht gemessen) mit [[o.s1]] % Steigung, danach [[o.l2]] m mit [[o.s2]] % Steigung. Welchen Höhenunterschied $h$ überwindet der Weg?',
     'Steigung = Höhenunterschied : waagrechte Entfernung.', '[[o.b1A]]')
V = []
for (a, c, pl), w, (l1, s1, l2, s2) in grid([(33, 46, 6.6), (28, 40, 5.6), (35, 52, 7), (30, 44, 6), (24, 38, 4.8), (40, 55, 8)], [105, 110, 115, 120], [(8, 5, 3, 2), (10, 4, 5, 3), (6, 6, 4, 2), (12, 3, 4, 5)]):
    be = 180 - w
    b = (c - a) / math.tan(math.radians(be))
    A = (a + c) * b / 2
    m = round(a * 100 / pl)
    h = l1 * s1 / 100 + l2 * s2 / 100
    o = dict(a=a, c=c, w=w, pl=de(pl), l1=l1, s1=s1, l2=l2, s2=s2)
    o.update(four('a1', f'$b \\approx {r1(b)}$ m', [f'$b \\approx {r1((c - a) * math.tan(math.radians(be)))}$ m', f'$b \\approx {r1((c - a) / math.tan(math.radians(w - 90)))}$ m',
                                                    f'$b \\approx {r1((c - a) / math.sin(math.radians(be)))}$ m', f'$b \\approx {r1(c / math.tan(math.radians(be)))}$ m']))
    o.update(four('a2', f'$A \\approx {eu(A, 1)}$ m²', [f'$A \\approx {eu((a + c) * b, 1)}$ m²', f'$A \\approx {eu(a * c / 2, 1)}$ m²', f'$A \\approx {eu(c * b, 1)}$ m²', f'$A \\approx {eu(a * b, 1)}$ m²']))
    o.update(four('a3', f'1 : {et(m, 0)}', [f'1 : {et(m / 100, 0)}', f'1 : {et(m * 10, 0)}', f'1 : {et(m / 10, 0)}', f'1 : {de(pl / a)}']))
    o.update(four('b1', f'$h = {dm(round(h, 2))}$ m', [f'$h = {dm(round((l1 + l2) * (s1 + s2) / 100, 2))}$ m', f'$h = {dm(round(l1 * s1 + l2 * s2, 1))}$ m', f'$h = {dm(round((l1 + l2) * (s1 + s2) / 200, 3))}$ m',
                                                        f'$h = {dm(round(l1 * s2 / 100 + l2 * s1 / 100, 2))}$ m']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pendlersituation in Österreich (FREI)
T = Alt('bhs-2024-PT2-A-pendlersituation in österreich', 'pendler-entfernung-quartile-binomial-fernpendler', 'Pendlersituation: Quartile aus einer Klassentabelle, Binomialverteilung und Baumdiagramm',
        ['teil a', 'quartile', 'boxplot', 'binomialverteilung', 'baumdiagramm', 'totale-wahrscheinlichkeit'], grade=11, diff=2)
T.context = 'Ein Marktforschungsinstitut untersuchte die Pendlersituation in Österreich.'
T.mc('a1', 'A5 5.1', '[[o.N]] Personen wurden nach der Entfernung des Arbeitsplatzes von der Wohnung befragt: [[o.tab]]. In welchen Klassen liegen das 1. Quartil, der Median und das 3. Quartil?',
     'Kumulierte Häufigkeiten bilden und die Positionen $\\frac{N}{4}$, $\\frac{N}{2}$ und $\\frac{3N}{4}$ suchen.', '[[o.a1A]]')
T.match('b1', 'A5 5.4', 'Eine zufällig ausgewählte Person fährt mit der Wahrscheinlichkeit [[o.p]] % mit dem PKW zum Arbeitsplatz. Es werden [[o.n]] Personen zufällig ausgewählt. Ordnen Sie den beiden Wahrscheinlichkeiten jeweils das zutreffende Ereignis zu.',
        'Welche Anzahlen $k$ von PKW-Fahrern stecken in den Summanden?', 'Der erste Ausdruck ist $P(X = [[o.n]]) + P(X = [[o.n1]])$, der zweite $P(X = 0) + P(X = 1)$.', nl=2, nr=4)
T.mc('b2', 'A5 5.4', 'Eine Person fährt mit der Wahrscheinlichkeit [[o.q]] % mit öffentlichen Verkehrsmitteln. Wie groß ist die Wahrscheinlichkeit, dass von [[o.m]] zufällig ausgewählten Personen mindestens [[o.k]] öffentlich fahren?',
     '$P(X \\geq [[o.k]]) = 1 - P(X \\leq [[o.k1]])$', '[[o.b2A]]')
T.mc('c2', 'A5 5.4', '[[o.p]] % der Befragten fahren mit dem PKW; [[o.f]] % davon sind Fernpendler. Von den übrigen Befragten ist der Anteil $x$ Fernpendler. Insgesamt sind [[o.g]] % der Befragten Fernpendler. Wie groß ist $x$?',
     'Totale Wahrscheinlichkeit: $[[o.pd]] \\cdot [[o.fd]] + [[o.rd]] \\cdot x = [[o.gd]]$', '[[o.c2A]]')
CL = ['< 1', '[1; 5[', '[5; 10[', '[10; 20[', '[20; 50[', '≥ 50']
V = []
for H, (p, n), (q, m, k), (f, g) in grid([(65, 146, 108, 81, 97, 43), (52, 160, 120, 90, 80, 38), (70, 130, 95, 110, 100, 35), (40, 120, 150, 100, 90, 40), (80, 150, 110, 70, 90, 40)],
                                        [(55, 7), (60, 8), (52, 6), (65, 9)], [(18, 10, 3), (22, 12, 4), (15, 15, 3), (25, 8, 3)], [(12.5, 8), (10, 7), (15, 9.5), (12, 8.5)]):
    N = sum(H)
    cum = [sum(H[:i + 1]) for i in range(6)]
    if any(abs(c - N * r) < 1 for c in cum for r in (0.25, 0.5, 0.75)):
        continue
    cls = lambda pos: CL[next(i for i, c in enumerate(cum) if c >= pos)]
    q1, md, q3 = cls(N / 4), cls(N / 2), cls(3 * N / 4)
    tab = '; '.join(f'{c} km: {h}' for c, h in zip(CL, H))
    tx = lambda a, b, c: f'$q_1$: {a} km, Median: {b} km, $q_3$: {c} km'
    o = dict(N=N, tab=tab, p=p, n=n, n1=n - 1, q=q, m=m, k=k, k1=k - 1, f=de(f), g=de(g), pd=dm(p / 100), fd=dm(f / 100), rd=dm(round(1 - p / 100, 2)), gd=dm(g / 100))
    i1, i2, i3 = CL.index(q1), CL.index(md), CL.index(q3)
    C = lambda i: CL[min(max(i, 0), 5)]
    alt = [tx(C(i1 - 1), md, q3), tx(q1, C(i2 + 1), q3), tx(q1, md, C(i3 + 1)), tx(q1, C(i2 - 1), C(i3 - 1)), tx(C(i1 + 1), C(i2 + 1), C(i3 + 1))]
    o.update(four('a1', tx(q1, md, q3), alt))
    P, Q = dm(p / 100), dm(round(1 - p / 100, 2))
    o.update(b1l1=f'${P}^{{{n}}} + {n} \\cdot {P}^{{{n - 1}}} \\cdot {Q}$', b1l2=f'${Q}^{{{n}}} + {n} \\cdot {P} \\cdot {Q}^{{{n - 1}}}$',
             b1r1=f'Mindestens {n - 1} Personen fahren mit dem PKW zum Arbeitsplatz.', b1r2='Höchstens 1 Person fährt mit dem PKW zum Arbeitsplatz.',
             b1r3='Mindestens 1 Person fährt mit dem PKW zum Arbeitsplatz.', b1r4=f'Höchstens {n - 1} Personen fahren mit dem PKW zum Arbeitsplatz.')
    B = binc(m, q / 100, k)
    o.update(four('b2', f'$\\approx {r4(B)}$', [f'$\\approx {r4(1 - B)}$', f'$\\approx {r4(binc(m, q / 100, k + 1))}$', f'$\\approx {r4(math.comb(m, k) * (q / 100) ** k * (1 - q / 100) ** (m - k))}$', f'$\\approx {r4(1 - binc(m, q / 100, k - 1))}$']))
    x = (g / 100 - p / 100 * f / 100) / (1 - p / 100)
    if x <= 0:
        continue
    o.update(four('c2', f'$x \\approx {r4(x)}$', [f'$x \\approx {r4(g / 100 - p / 100 * f / 100)}$', f'$x \\approx {r4((g / 100 - f / 100) / (1 - p / 100))}$' if g > f else f'$x \\approx {r4(g / 100 / (1 - p / 100))}$',
                                                 f'$x \\approx {r4((g / 100 - (1 - p / 100) * f / 100) / (p / 100))}$', f'$x \\approx {r4(1 - x)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Windkraftanlagen (a2, b)
T = Alt('bhs-2024-PT2-A-windkraftanlagen', 'windkraftanlagen-einheiten-gigawatt-kreisflaeche-prozent', 'Windkraftanlagen: Umrechnung in Gigawatt und prozentuelle Zunahme der Rotorfläche',
        ['teil a', 'einheiten', 'kreis', 'prozent'], grade=9, diff=1)
T.context = 'Windkraftanlagen wandeln Windenergie in elektrische Energie um.'
T.mc('a2', 'A1 1.3', 'Wie viele Gigawatt (GW) sind [[o.kw]] kW?', '1 GW = $10^6$ kW.', '[[o.a2A]]')
T.mc('b1', 'A1 1.5', 'Der Rotordurchmesser von Windrad B ist um [[o.p]] % größer als jener von Windrad A. Um wie viel Prozent ist die überstrichene Kreisfläche von B größer als jene von A?', 'Die Fläche wächst mit dem Quadrat des Durchmessers.', '[[o.b1A]]')
V = []
for kw, p in grid([3000, 2500, 4200, 1800, 5500, 6000], [35, 20, 40, 25, 15, 30]):
    o = dict(kw=et(kw, 0), p=p)
    o.update(four('a2', f'${dm(kw / 1e6)}$ GW', [f'${dm(kw / 1e3)}$ GW', f'${dm(kw / 1e9)}$ GW', f'${eu(kw * 1e3, 0)}$ GW', f'${dm(kw / 1e5)}$ GW']))
    f = (1 + p / 100) ** 2
    o.update(four('b1', f'um {de(round((f - 1) * 100, 2))} %', [f'um {p} %', f'um {2 * p} %', f'um {de(round(f * 100, 2))} %', f'um {de(round(p * p / 100, 2))} %', f'um {de(round(((1 + p / 100) ** 3 - 1) * 100, 2))} %']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kunststoffmüll (b)
T = Alt('bhs-2024-PT2-A-kunststoffmüll', 'kunststoffverpackung-verteilungsfunktion-parameter', 'Kunststoffmüll: Parameter einer Normalverteilung aus der Verteilungsfunktion',
        ['teil a', 'normalverteilung', 'verteilungsfunktion', 'standardabweichung'], grade=12, diff=2)
T.context = 'Die Verwendungsdauer bestimmter Kunststoffverpackungen ist annähernd normalverteilt (μ, σ in Jahren).'
T.mc('b1', 'A5 5.6', 'Für die Verteilungsfunktion $F$ gilt $F([[o.x1]]) \\approx 0{,}16$ und $F([[o.x2]]) = 0{,}5$. Welche Aussage gibt beide Parameter richtig an?', '$F(\\mu) = 0{,}5$; $F(\\mu - \\sigma) \\approx 0{,}16$.', '[[o.b1A]]')
V = []
for mu, sg in grid([0.5, 0.8, 1.2, 2, 1.5, 3, 0.6], [0.1, 0.2, 0.3, 0.05, 0.4]):
    if mu - sg <= 0:
        continue
    x1 = round(mu - sg, 2)
    tx = lambda a, b: f'$\\mu \\approx {dm(a)}$ und $\\sigma \\approx {dm(b)}$'
    o = dict(x1=dm(x1), x2=dm(mu))
    o.update(four('b1', tx(mu, sg), [tx(x1, 0.16), tx(x1, round(sg * 0.4, 3)), tx(mu, round(2 * sg, 2)), tx(round(2 * mu, 2), round(mu, 2)), tx(mu, 0.16)]))
    V.append(o)
T.write(V)
