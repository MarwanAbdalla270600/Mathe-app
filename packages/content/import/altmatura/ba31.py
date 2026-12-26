"""Altmatura BHS – Teil A 2023-PT1, Teilaufgaben ohne SRDP-Gegenstück: Flächenverbauung (c), Taxi (a), Alpentransit (c), Tiefgarage (c1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, sci, Phi, r0, r1, r2, r3, r4

seed(42731)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def binc(n, p, k0):
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k0, n + 1))


# ---------------------------------------------------------------- Flächenverbauung (c)
T = Alt('bhs-2023-PT1-A-flächenverbauung', 'flaechenverbauung-fussballfelder-quadratkilometer', 'Flächenverbauung: Wie viele Fußballfelder entsprechen der täglich verbauten Fläche?',
        ['teil a', 'flaecheninhalt', 'einheiten', 'rechteck'], grade=9, diff=1)
T.context = 'Jeden Tag werden naturbelassene Flächen für unterschiedliche Zwecke verbaut.'
T.mc('c1', 'A1 1.3', 'In einem Land wurde täglich durchschnittlich eine Fläche von [[o.A]] km² neu verbaut. Ein Fußballfeld ist rechteckig mit den Seitenlängen [[o.a]] m und [[o.b]] m. Wie vielen solchen Fußballfeldern entspricht diese Fläche?',
     '1 km² = 1 000 000 m².', '[[o.c1A]]')
V = []
for A, (a, b) in grid([0.6, 0.45, 0.8, 0.55, 0.7, 0.35, 0.9], [(68, 105), (64, 100), (70, 110), (65, 105), (68, 100)]):
    n = A * 1e6 / (a * b)
    o = dict(A=de(A), a=a, b=b)
    o.update(four('c1', f'rund {et(n, 0)} Fußballfelder', [f'rund {et(A * 1e7 / (a * b), 0)} Fußballfelder', f'rund {et(A * 1e4 / (a * b), 1)} Fußballfelder',
                                                         f'rund {et(A * 1e6 / (2 * (a + b)), 0)} Fußballfelder', f'rund {et(A * 1e8 / (a * b), 0)} Fußballfelder']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Taxi (a)
T = Alt('bhs-2023-PT1-A-taxi', 'taxi-fahrgaeste-ereignis-binomialverteilung', 'Taxi: Ereignis zu einer Summe von Wahrscheinlichkeiten und Binomialverteilung',
        ['teil a', 'wahrscheinlichkeit', 'binomialverteilung'], grade=11, diff=1)
T.context = 'Bei Großraumtaxis werden genau [[o.k]] Fahrgäste mit der Wahrscheinlichkeit [[o.p1]] % befördert, [[o.k1]] oder mehr Fahrgäste mit der Wahrscheinlichkeit [[o.p2]] %.'
T.mc('a1', 'A5 5.3', 'Für eine zufällig ausgewählte Taxifahrt gilt $P(E) = [[o.d1]] + [[o.d2]]$. Welche Beschreibung trifft auf $E$ zu?', 'Welche Fahrgastanzahlen werden durch die beiden Summanden abgedeckt?', '[[o.a1A]]')
T.mc('a2', 'A5 5.4', 'Genau 1 Fahrgast wird bei jeder Taxifahrt mit der Wahrscheinlichkeit [[o.q]] % befördert. Wie groß ist die Wahrscheinlichkeit, dass bei [[o.n]] zufällig ausgewählten Taxifahrten mindestens [[o.m]]-mal genau 1 Fahrgast befördert wird?',
     'Binomialverteilung mit $n = [[o.n]]$ und $p = [[o.qd]]$: $P(X \\geq [[o.m]])$.', '[[o.a2A]]')
V = []
for (k, p1, p2), (q, n, m) in grid([(5, 8, 7), (4, 12, 9), (5, 6, 5), (6, 5, 3), (4, 10, 11)], [(31, 30, 8), (28, 25, 6), (35, 20, 8), (30, 40, 10), (25, 30, 9)]):
    o = dict(k=k, k1=k + 1, p1=p1, p2=p2, d1=dm(p1 / 100), d2=dm(p2 / 100), q=q, qd=dm(q / 100), n=n, m=m)
    o.update(four('a1', f'Es werden mindestens {k} Fahrgäste befördert.', [f'Es werden mehr als {k} Fahrgäste befördert.', f'Es werden mehr als {k + 1} Fahrgäste befördert.',
                                                                         f'Es werden genau {k + 1} Fahrgäste befördert.', f'Es werden mindestens {k + 1} Fahrgäste befördert.', f'Es werden höchstens {k} Fahrgäste befördert.']))
    P = binc(n, q / 100, m)
    o.update(four('a2', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(binc(n, q / 100, m + 1))}$', f'$\\approx {r4(math.comb(n, m) * (q / 100) ** m * (1 - q / 100) ** (n - m))}$', f'$\\approx {r4(1 - binc(n, q / 100, m + 1))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Alpentransit (c)
T = Alt('bhs-2023-PT1-A-alpentransit', 'alpentransit-gueterverkehr-anteil-grundwert', 'Alpentransit: Gesamter Gütertransport aus Anteil und Änderung',
        ['teil a', 'prozent', 'grundwert', 'gleitkommadarstellung'], grade=9, diff=1)
T.context = 'Über einen Alpenpass werden Güter entweder auf der Straße oder auf der Schiene transportiert.'
T.mc('c1', 'A1 1.5', 'Im Jahr [[o.y]] wurden auf der Schiene $[[o.S]]$ t an Gütern transportiert. Das entspricht [[o.p]] % des gesamten Gütertransports über den Pass in diesem Jahr. Im Vorjahr war der gesamte Gütertransport um [[o.d]] Millionen t [[o.rtxt]]. Wie groß war der gesamte Gütertransport im Vorjahr?',
     'Grundwert $G = \\frac{W}{p}$, dann die Änderung berücksichtigen.', '[[o.c1A]]')
V = []
for (S, p), d, up in grid([(1.34e7, 29), (1.21e7, 27), (1.45e7, 31), (1.12e7, 25), (1.6e7, 33)], [3, 2, 4, 2.5, 1.5], [0, 1]):
    G = S / (p / 100)
    Gv = G - d * 1e6 if not up else G + d * 1e6
    o = dict(y=2016, S=sci(S), p=p, d=de(d), rtxt='geringer' if not up else 'größer')
    o.update(four('c1', f'rund ${sci(Gv)}$ t', [f'rund ${sci(G)}$ t', f'rund ${sci(G + d * 1e6 if not up else G - d * 1e6)}$ t', f'rund ${sci(G * (1 - p / 100))}$ t',
                                                f'rund ${sci(S - d * 1e6 if not up else S + d * 1e6)}$ t', f'rund ${sci(S / (1 - p / 100))}$ t']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Tiefgarage (c1)
T = Alt('bhs-2023-PT1-A-tiefgarage', 'tiefgarage-parkdauer-normalverteilung-intervall', 'Tiefgarage: Wahrscheinlichkeit für eine Parkdauer in einem Intervall',
        ['teil a', 'normalverteilung', 'wahrscheinlichkeit', 'einheiten'], grade=12, diff=1)
T.context = 'In einer Tiefgarage ist die Parkdauer der abgestellten Autos annähernd normalverteilt mit $\\mu = [[o.mu]]$ min und $\\sigma = [[o.sg]]$ min.'
T.mc('c1', 'A5 5.6', 'Mit welcher Wahrscheinlichkeit beträgt die Parkdauer eines Autos mindestens [[o.lo]] und höchstens [[o.hi]]?', 'Zeitangaben zuerst in Minuten umrechnen.', '[[o.c1A]]')
V = []
for mu, sg, (lo, hi, lt, ht) in grid([100, 90, 110, 120, 80], [30, 25, 35, 20], [(60, 120, '1 Stunde', '2 Stunden'), (30, 90, 'einer halben Stunde', '1,5 Stunden'), (90, 150, '1,5 Stunden', '2,5 Stunden'), (60, 150, '1 Stunde', '2,5 Stunden')]):
    P = Phi((hi - mu) / sg) - Phi((lo - mu) / sg)
    if P < 0.15:
        continue
    o = dict(mu=mu, sg=sg, lo=lt, hi=ht)
    o.update(four('c1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(Phi((hi / 60 * 100 - mu) / sg) - Phi((lo / 60 * 100 - mu) / sg))}$', f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(Phi((hi - mu) / sg))}$',
                                                f'$\\approx {r4(Phi((hi - mu) / (2 * sg)) - Phi((lo - mu) / (2 * sg)))}$', f'$\\approx {r4(1 - Phi((lo - mu) / sg))}$']))
    V.append(o)
T.write(V)
