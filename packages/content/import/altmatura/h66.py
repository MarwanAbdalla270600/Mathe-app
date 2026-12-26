"""Altmatura BHS – Teil B 2022-PT1, Teile ohne SRDP-Gegenstück: Rasenmähroboter HTL (b, c), Landung eines Flugzeugs HTL (c);
Sonnencreme HUM bis auf Grafikteile im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid

seed(33366)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Rasenmähroboter (HTL)
T = Alt('bhs-2022-PT1-B-HTL-rasenmähroboter', 'rasenmaehroboter-bewegungsphasen-weg-kosten-grenzkosten', 'Rasenmähroboter: Bewegungsphasen, zurückgelegter Weg und Eigenschaften von Kosten- und Grenzkostenfunktion',
        ['teil b', 'bewegung', 'beschleunigung', 'integral', 'kostenfunktion', 'grenzkosten'], grade=12, diff=2, mins=12)
T.context = 'Für die ersten zwei Bewegungsphasen eines Rasenmähroboters gilt: Phase 1 ($0 \\leq t < [[o.t1]]$): Beschleunigung $[[o.a]]$ m/s²; Phase 2 ($[[o.t1]] \\leq t < [[o.t2]]$): Beschleunigung $0$ ($t$ in s). Zur Zeit $t = 0$ beträgt die Geschwindigkeit $0$ m/s.'
T.mc('b1', ['B-HTL 4.5', 'A4 4.7'], 'Durch welche Funktionen wird die Geschwindigkeit in den beiden Phasen beschrieben?', 'Geschwindigkeit = Stammfunktion der Beschleunigung', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.5', 'A4 4.7'], 'Wie lang ist der Weg, den der Roboter in Phase 2 zurücklegt?', 'Konstante Geschwindigkeit $v([[o.t1]])$ mal Dauer', '[[o.b2A]]')
T.mc('c1', ['B-HTL 4.4', 'A4 4.4'], 'Die Kostenfunktion $K(x) = a x^3 + b x^2 + c x + d$ mit $a > 0$, $d > 0$ ist streng monoton steigend. Welche Aussage über $K$ und die Grenzkostenfunktion $K\'$ trifft zu?', '$K\'$ ist eine quadratische Funktion', '[[o.c1A]]')
V = []
for a, t1, t2 in grid([0.2, 0.25, 0.15, 0.3, 0.1], [2, 3, 4, 1.5], [33, 40, 25, 30, 45]):
    v1 = a * t1
    s2 = v1 * (t2 - t1)
    o = dict(a=dm(a), t1=dm(t1), t2=t2)
    o.update(four('b1', f'Phase 1: $v(t) = {dm(a)} \\cdot t$ (linear); Phase 2: $v(t) = {dm(round(v1, 3))}$ (konstant, $\\neq 0$)',
                  [f'Phase 1: $v(t) = {dm(a)}$ (konstant); Phase 2: $v(t) = 0$', f'Phase 1: $v(t) = {dm(a / 2)} \\cdot t^2$ (quadratisch); Phase 2: $v(t) = 0$',
                   f'Phase 1: $v(t) = {dm(a)} \\cdot t$ (linear); Phase 2: $v(t) = 0$', f'Phase 1: $v(t) = {dm(a / 2)} \\cdot t^2$ (quadratisch); Phase 2: $v(t) = {dm(round(v1, 3))}$ (konstant)']))
    m = lambda x: f'rund ${dm(round(x, 2))}$ m'
    o.update(four('b2', m(s2), [m(v1 * t2), m(a / 2 * t1 ** 2), m(a * (t2 - t1)), m(s2 + a / 2 * t1 ** 2)]))
    o.update(four('c1', 'Der Graph von $K$ schneidet die senkrechte Achse im positiven Bereich; der Graph von $K\'$ ist eine nach oben offene Parabel, die im betrachteten Bereich nicht unterhalb der $x$-Achse verläuft.',
                  ['Der Graph von $K$ verläuft durch den Ursprung; der Graph von $K\'$ ist eine nach oben offene Parabel.', 'Der Graph von $K\'$ ist eine nach unten offene Parabel, weil $K$ streng monoton steigt.',
                   'Der Graph von $K\'$ ist eine steigende Gerade, weil $K$ eine Polynomfunktion 3. Grades ist.', 'Der Graph von $K\'$ schneidet die $x$-Achse zweimal, weil $K$ eine Wendestelle hat.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Landung eines Flugzeugs (HTL)
T = Alt('bhs-2022-PT1-B-HTL-landung eines flugzeugs', 'rollwiderstand-prozentuelle-zunahme-residuum', 'Rollwiderstandskoeffizient: prozentuelle Zunahme und Abweichung eines Messwerts von der Regressionsgeraden',
        ['teil b', 'lineare-regression', 'prozentrechnung', 'residuum'], grade=11, diff=1, mins=8)
T.context = 'Für den Rollwiderstandskoeffizienten eines Flugzeugs wurde die Regressionsfunktion $c(v) = [[o.k]] \\cdot v + [[o.d]]$ ermittelt ($v$ … Geschwindigkeit in Knoten).'
T.mc('c1', ['B-HTL 5.4', 'A1 1.4'], 'Um wie viel Prozent ist der Rollwiderstandskoeffizient bei [[o.v2]] Knoten größer als bei [[o.v1]] Knoten?', '$\\frac{c([[o.v2]])}{c([[o.v1]])} - 1$', '[[o.c1A]]')
T.mc('c2', ['B-HTL 5.4', 'A5 5.4'], 'Für den Messwert $M = ([[o.vm]] \\mid y_M)$ gilt $c([[o.vm]]) - y_M = [[o.res]]$. Was trifft zu?', '$y_M = c([[o.vm]]) - ([[o.res]])$', '[[o.c2A]]')
V = []
for (k, d), (v1, v2), vm, res in grid([(0.00023, 0.01177), (0.00019, 0.0124), (0.00027, 0.0109)], [(30, 60), (20, 50), (40, 80), (25, 75)], [40, 50, 35], [-0.004, 0.003, -0.002, 0.005]):
    c1, c2 = k * v1 + d, k * v2 + d
    cm = k * vm + d
    yM = cm - res
    o = dict(k=dm(k), d=dm(d), v1=v1, v2=v2, vm=vm, res=dm(res))
    pc = lambda x: f'um rund {de(round(x, 2))} %'
    o.update(four('c1', pc((c2 / c1 - 1) * 100), [pc((1 - c1 / c2) * 100), pc((v2 / v1 - 1) * 100), pc((c2 - c1) * 100), pc(c2 / c1 * 100)]))
    pos = 'oberhalb' if yM > cm else 'unterhalb'
    neg = 'unterhalb' if pos == 'oberhalb' else 'oberhalb'
    r = lambda y, p: f'$y_M \\approx {dm(round(y, 5))}$; $M$ liegt {p} der Regressionsgeraden'
    o.update(four('c2', r(yM, pos), [r(cm + res, neg), r(yM, neg), r(cm, 'auf'), r(res, pos)]))
    V.append(o)
T.write(V)
skip('bhs-2022-PT1-B-HUM-sonnencreme', 'im-srdp-pool', 'a im SRDP-Pool; b nur mit Abbildungen der Lösungsbereiche lösbar')
