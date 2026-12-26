"""Altmatura BHS – Teil B 2023-PT1, Teile ohne SRDP-Gegenstück: Kaffeegetränke HTL (a2, d), Heizungstechnik HTL (a)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, zq

seed(33473)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kaffeegetränke (HTL)
T = Alt('bhs-2023-PT1-B-HTL-kaffeegetränke', 'kaffee-koffein-sigma-aus-streubereich-cappuccinoglas-durchmesser-volumen', 'Kaffeegetränke: Standardabweichung aus einem Zufallsstreubereich und Cappuccino-Glas',
        ['teil b', 'normalverteilung', 'zufallsstreubereich', 'quadratische-funktion', 'rotationskoerper', 'volumen'], grade=12, diff=2, mins=10)
T.context = 'Es werden Kaffeegetränke und Gläser untersucht.'
T.mc('a2', ['B-HTL 5.1', 'A5 5.5'], 'Der Koffeingehalt eines Kaffeegetränks ist annähernd normalverteilt. Der um $\\mu$ symmetrische [[o.g]]-%-Zufallsstreubereich ist $\\lbrack [[o.lo]] \\text{ mg/L};\\ [[o.hi]] \\text{ mg/L} \\rbrack$. Wie groß ist $\\sigma$?', '$\\mu$ ist die Mitte; halbe Breite $= z \\cdot \\sigma$ mit $\\Phi(z) = \\frac{1 + [[o.gg]]}{2}$', '[[o.a2A]]')
T.mc('d1', ['B-HTL 4.1', 'A4 4.4'], 'Die Außenform eines Cappuccino-Glases entsteht durch Rotation des Graphen von $f(x) = -[[o.p]] x^2 + [[o.q]] x + [[o.r]]$ um die $x$-Achse ($x$, $f(x)$ in cm). Wie groß ist der maximale Außendurchmesser $d$?', 'Hochpunkt von $f$, dann verdoppeln', '[[o.d1A]]')
T.mc('d2', ['B-HTL 4.5'], 'Die Innenform entsteht durch Rotation des Graphen von $g$ im Intervall $[a;\\ b]$ um die $x$-Achse. Welche Formel beschreibt das Innenvolumen $V$?', 'Volumen eines Drehkörpers um die $x$-Achse', '[[o.d2A]]')
V = []
for (g, lo, hi), (p, q, r) in grid([(70, 430, 590), (80, 450, 610), (90, 400, 600), (60, 470, 570), (95, 380, 620)], [(0.02, 0.31, 2.44), (0.025, 0.3, 2.5), (0.018, 0.28, 2.6), (0.03, 0.36, 2.3), (0.022, 0.33, 2.4)]):
    z = zq((1 + g / 100) / 2)
    s = (hi - lo) / 2 / z
    xs = q / (2 * p)
    d = 2 * (r + q * q / (4 * p))
    o = dict(g=g, gg=dm(g / 100), lo=lo, hi=hi, p=dm(p), q=dm(q), r=dm(r))
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 2))}$ mg/L'
    o.update(four('a2', sg(s), [sg((hi - lo) / z), sg((hi - lo) / 2 / zq(g / 100)), sg((hi - lo) / 2 * z), sg((hi - lo) / 2)]))
    dd = lambda v: f'$d \\approx {dm(round(v, 2))}$ cm'
    o.update(four('d1', dd(d), [dd(d / 2), dd(2 * xs), dd(2 * r), dd(2 * (r + q * xs))]))
    vv = lambda s_: f'$V = {s_}$'
    o.update(four('d2', vv('\\pi \\cdot \\int_a^b g(x)^2 \\,dx'), [vv('\\pi \\cdot \\int_a^b g(x) \\,dx'), vv('\\pi \\cdot \\left(\\int_a^b g(x) \\,dx\\right)^2'), vv('2\\pi \\cdot \\int_a^b g(x)^2 \\,dx'), vv('\\pi \\cdot \\int_0^b g(x)^2 \\,dx - \\pi \\cdot \\int_0^a f(x)^2 \\,dx')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Heizungstechnik (HTL)
T = Alt('bhs-2023-PT1-B-HTL-heizungstechnik', 'heizung-raumtemperatur-dgl-homogen-parameter-grenzwert', 'Heizungstechnik: Raumtemperatur als Differenzialgleichung – homogene Gleichung, Parameter und Grenztemperatur',
        ['teil b', 'differenzialgleichung', 'homogene-dgl', 'exponentialfunktion'], grade=13, diff=2, mins=8)
T.context = 'Nach dem Einschalten der Heizung wird die Raumtemperatur $T$ (in °C) durch $\\frac{dT}{dt} = a \\cdot (b - T)$ beschrieben ($t$ in min; $a$, $b$ positive Parameter).'
T.mc('a1', ['B-HTL 4.6'], 'Wie lautet die zugehörige homogene Differenzialgleichung?', 'Störglied weglassen: $\\frac{dT}{dt} = a b - a T$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.6'], 'Die allgemeine Lösung der homogenen Differenzialgleichung ist $T_h(t) = C \\cdot e^{-\\frac{t}{[[o.k]]}}$. Wie groß ist $a$, und welche Bedeutung hat $b$?', 'Vergleich der Exponenten; $\\lim_{t \\to \\infty} T(t)$', '[[o.a2A]]')
T.mc('a3', ['B-HTL 4.6'], 'Für eine Lösung gilt $T(0) = [[o.T0]]$ und $\\lim_{t \\to \\infty} T(t) = [[o.b]]$. Welche Funktion ist diese Lösung (mit $a$ von oben)?', '$T(t) = b + (T(0) - b) \\cdot e^{-a t}$', '[[o.a3A]]')
V = []
for k, T0, b in grid([25, 20, 40, 50, 30, 16], [15, 12, 16, 10], [20, 22, 21, 24]):
    a = 1 / k
    o = dict(k=k, T0=T0, b=b)
    h = lambda s: f'$\\frac{{dT}}{{dt}} = {s}$'
    o.update(four('a1', h('-a \\cdot T'), [h('a \\cdot T'), h('a \\cdot b'), h('-a \\cdot (b - T)'), h('0')]))
    r = lambda aa, mean: f'$a = {aa}$; $b$ ist {mean}'
    o.update(four('a2', r(f'\\frac{{1}}{{{k}}}', 'die Temperatur, der sich die Raumtemperatur langfristig nähert'),
                  [r(str(k), 'die Temperatur, der sich die Raumtemperatur langfristig nähert'), r(f'\\frac{{1}}{{{k}}}', 'die Raumtemperatur beim Einschalten der Heizung'), r(f'-\\frac{{1}}{{{k}}}', 'die Temperatur, der sich die Raumtemperatur langfristig nähert'), r(f'\\frac{{1}}{{{k}}}', 'die Temperaturzunahme pro Minute')]))
    f = lambda s: f'$T(t) = {s}$'
    d = b - T0
    o.update(four('a3', f(f'{b} - {d} \\cdot e^{{-\\frac{{t}}{{{k}}}}}'), [f(f'{b} + {d} \\cdot e^{{-\\frac{{t}}{{{k}}}}}'), f(f'{T0} + {d} \\cdot e^{{-\\frac{{t}}{{{k}}}}}'), f(f'{b} - {d} \\cdot e^{{-{k} t}}'), f(f'{T0} \\cdot e^{{\\frac{{t}}{{{k}}}}}')]))
    V.append(o)
T.write(V)
