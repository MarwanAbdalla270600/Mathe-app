"""Altmatura BHS – Teil B 2024-PT1, Teile ohne SRDP-Gegenstück: Spargel HTL (a2, b1, b3), Elektrofahrrad HTL (a, b1);
Vektorrennen BAfEP und IT-Ausstattung HUM im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, solve

seed(33480)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Spargel (HTL)
T = Alt('bhs-2024-PT1-B-HTL-spargel', 'spargel-feldumfang-bogenlaenge-spargeldamm-trapez', 'Spargel: Umfang eines Feldes mit Bogenlänge und Querschnitt eines Spargeldamms',
        ['teil b', 'bogenlaenge', 'umfang', 'cosinussatz', 'trapez', 'flaecheninhalt-dreieck'], grade=12, diff=2, mins=10)
T.context = 'Ein Bauer baut Spargel an.'
T.mc('a2', ['B-HTL 4.5'], 'Ein Feld wird vom Graphen von $f$ (oben, von $x = [[o.u]]$ bis $x = [[o.v]]$), der $x$-Achse und den senkrechten Strecken bei $x = [[o.u]]$ und $x = [[o.v]]$ begrenzt. Was berechnet $f([[o.u]]) + \\int_{[[o.u]]}^{[[o.v]]} \\sqrt{1 + f\'(x)^2}\\,dx + f([[o.v]]) + ([[o.v]] - [[o.u]])$?', 'Bogenlänge plus gerade Randstücke', '[[o.a2A]]')
T.mc('b1', ['B-HTL 2.1', 'A2 2.11'], 'Ein Spargeldamm hat im Querschnitt die Form eines gleichschenkeligen Trapezes mit der langen Grundseite $a = [[o.a]]$ cm, den Schenkeln $b = [[o.b]]$ cm und dem Basiswinkel $\\alpha = [[o.al]]°$. Wie lang ist die Diagonale $w$?', 'Cosinussatz im Dreieck aus $a$, $b$ und $w$', '[[o.b1A]]')
T.mc('b3', ['B-HTL 2.1', 'A2 2.11'], 'Die kurze Grundseite ist $c$. Was berechnet $\\frac{1}{2} \\cdot (a + c) \\cdot b \\cdot \\sin(\\alpha)$?', 'Höhe des Trapezes: $b \\cdot \\sin(\\alpha)$', '[[o.b3A]]')
V = []
for (u, v), (a, b, al) in grid([(0, 40), (0, 60), (10, 50), (0, 80), (20, 70)], [(70, 30, 60), (80, 35, 55), (60, 25, 65), (90, 40, 50), (75, 30, 58)]):
    w = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(al)))
    o = dict(u=u, v=v, a=a, b=b, al=al)
    o.update(four('a2', 'den Umfang des Feldes', ['den Flächeninhalt des Feldes', 'die Länge des oberen Randes des Feldes', 'die Länge der geraden Randstücke des Feldes', 'den mittleren Abstand des oberen Randes von der $x$-Achse']))
    m = lambda x: f'$w \\approx {dm(round(x, 2))}$ cm'
    o.update(four('b1', m(w), [m(math.sqrt(a * a + b * b + 2 * a * b * math.cos(math.radians(al)))), m(math.sqrt(a * a + b * b)), m(a - b * math.cos(math.radians(al))), m(math.sqrt(a * a + b * b - 2 * a * b * math.sin(math.radians(al))))]))
    o.update(four('b3', 'den Flächeninhalt des Querschnitts des Spargeldamms', ['den Umfang des Querschnitts', 'die Höhe des Spargeldamms', 'den Flächeninhalt eines der beiden Dreiecke an den Schenkeln', 'das Volumen des Spargeldamms pro Meter Länge in cm³']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Elektrofahrrad (HTL)
T = Alt('bhs-2024-PT1-B-HTL-elektrofahrrad', 'elektrofahrrad-motorleistung-asymptote-parameter-maximum-relativgeschwindigkeit', 'Elektrofahrrad: Motorleistung (Asymptote, Parameter, Maximum) und relative Geschwindigkeit',
        ['teil b', 'exponentialfunktion', 'asymptote', 'extremwert', 'vektoren'], grade=12, diff=3, mins=14)
T.context = 'Beim Anfahren eines Elektrofahrrads wird die Leistung des Motors durch $P(t) = [[o.A]] \\cdot e^{-a t} - [[o.B]] \\cdot e^{-[[o.k]] t} + [[o.C]]$ beschrieben ($t$ in s, $P(t)$ in W, $a > 0$).'
T.mc('a1', ['B-HTL 3.2'], 'Warum nähert sich $P(t)$ für $t \\to \\infty$ dem Wert [[o.C]]?', 'Verhalten von $e^{-ct}$ für $c > 0$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 2.2', 'B-HTL 4.4'], 'Nach [[o.t0]] s beträgt die Leistung [[o.P0]] W. Wie groß ist $a$, und wie groß ist die maximale Leistung?', 'Gleichung nach $a$ lösen; Maximum über $P\'(t) = 0$', '[[o.a2A]]')
T.mc('b1', ['B-HTL 2.3'], 'Beim Fahren gilt: $\\vec{v}_1$ … Windgeschwindigkeit, $\\vec{v}_2$ … Geschwindigkeit des Fahrrads, $\\vec{v}_3 = \\vec{v}_2 - \\vec{v}_1$ … relative Geschwindigkeit des Fahrrads gegenüber der Luft. Welche Formel gilt für $\\vec{v}_1$?', 'Nach $\\vec{v}_1$ umformen', '[[o.b1A]]')
V = []
for (A, B, k, C), (t0, P0) in grid([(380, 500, 0.682, 120), (400, 520, 0.7, 120), (350, 450, 0.6, 100), (420, 560, 0.75, 140)], [(4, 235), (3, 260), (5, 210), (4, 250), (6, 190), (3, 240), (5, 225), (2, 270)]):
    rhs = (P0 - C + B * math.exp(-k * t0)) / A
    if not 0 < rhs < 1:
        continue
    a = -math.log(rhs) / t0
    P = lambda t: A * math.exp(-a * t) - B * math.exp(-k * t) + C
    dP = lambda t: -A * a * math.exp(-a * t) + B * k * math.exp(-k * t)
    if dP(0) <= 0:
        continue
    try:
        tm = solve(dP, 0.001, 30)
    except Exception:
        continue
    Pm = P(tm)
    o = dict(A=A, B=B, k=dm(k), C=C, t0=t0, P0=P0)
    o.update(four('a1', f'Beide Exponentialterme gehen wegen der negativen Exponenten gegen 0, es bleibt der Summand {C}.',
                  [f'Die Exponentialterme heben einander auf, weil ${A} - {B} + {C} = {A - B + C}$ ist.', f'Für $t \\to \\infty$ geht $e^{{-at}}$ gegen 1, daher bleibt {C}.', f'Weil $P(0) = {A - B + C}$ ist.', f'Der Graph hat bei $t = {C}$ eine waagrechte Tangente.']))
    r = lambda aa, pm: f'$a \\approx {dm(round(aa, 4))}$; maximale Leistung rund ${dm(round(pm, 1))}$ W'
    a_w = -math.log((P0 - C) / A) / t0 if 0 < (P0 - C) / A < 1 else a * 1.3
    o.update(four('a2', r(a, Pm), [r(a_w, Pm), r(a, P(tm * 2)), r(a, P0), r(a * 2, Pm)]))
    o.update(four('b1', '$\\vec{v}_1 = \\vec{v}_2 - \\vec{v}_3$', ['$\\vec{v}_1 = \\vec{v}_3 - \\vec{v}_2$', '$\\vec{v}_1 = \\vec{v}_2 + \\vec{v}_3$', '$\\vec{v}_1 = -\\vec{v}_2 - \\vec{v}_3$', '$\\vec{v}_1 = \\frac{\\vec{v}_2 + \\vec{v}_3}{2}$']))
    V.append(o)
T.write(V)
skip('bhs-2024-PT1-B-BAFEP-vektorrennen', 'im-srdp-pool', 'a und b im SRDP-Pool; restliche Teile nur Zeichnen')
skip('bhs-2024-PT1-B-HUM-it ausstattung', 'im-srdp-pool', 'a und b3 im SRDP-Pool; übrige Teile grafikgebunden')
