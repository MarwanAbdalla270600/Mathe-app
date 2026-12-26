"""Altmatura BHS – Teil B 2023-PT3, Teile ohne SRDP-Gegenstück: Schwimmbad HTL (b), Pilzkultur HTL (b);
Wandfarben HUM im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et

seed(33478)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Schwimmbad (HTL)
T = Alt('bhs-2023-PT3-B-HTL-schwimmbad', 'schwimmbad-chlorkonzentration-foerderstrom-formel', 'Schwimmbad: Chlorkonzentration prüfen und Formel für den Förderstrom deuten',
        ['teil b', 'einheiten', 'volumen-quader', 'formeln-interpretieren', 'proportionalitaet'], grade=10, diff=2, mins=8)
T.context = 'Gemäß einer Bäderhygieneverordnung muss die Konzentration an freiem Chlor im Beckenwasser zwischen 500 µg/L und 1200 µg/L liegen.'
T.mc('b1', ['B-HTL 1.1', 'A1 1.4'], 'Ein quaderförmiges Becken mit den Abmessungen $[[o.l]]$ m × $[[o.w]]$ m × $[[o.h]]$ m ist bis zum Rand gefüllt und enthält [[o.m]] kg freies Chlor. Wird die Verordnung eingehalten?', '$1$ m³ $= 1000$ L, $1$ kg $= 10^9$ µg', '[[o.b1A]]')
T.mc('b2', ['B-HTL 3.2'], 'Für den Förderstrom gilt $Q = \\frac{A}{f \\cdot b} + 3 \\cdot n$ ($A$ … Wasserfläche, $n \\geq 1$ … Anzahl der Benutzerplätze, $f$, $b$ … positive Parameter). Welche Aussage trifft zu?', 'Wegen des Summanden $3n$ ist $Q$ zu keiner Größe direkt oder indirekt proportional.', '[[o.b2A]]')
b2ok = ['Der Förderstrom $Q$ wird kleiner, wenn $b$ größer wird.', 'Der Förderstrom $Q$ wird kleiner, wenn $f$ größer wird.', 'Der Förderstrom $Q$ wird größer, wenn $A$ größer wird.', 'Der Förderstrom $Q$ wird größer, wenn $n$ größer wird.']
b2w = ['Der Förderstrom $Q$ ist direkt proportional zu $n$.', 'Der Förderstrom $Q$ verdoppelt sich, wenn $A$ verdoppelt wird.', 'Der Förderstrom $Q$ ist indirekt proportional zu $f$.', 'Der Förderstrom $Q$ verdoppelt sich, wenn $b$ halbiert wird.', 'Der Förderstrom $Q$ wird größer, wenn $b$ größer wird.']
V = []
for (l, w, h), m, ok in grid([(25, 10, 1.8), (50, 20, 2), (20, 8, 1.5), (25, 12.5, 2), (33, 15, 1.6)], [0.5, 0.3, 1.5, 0.8, 2.5], b2ok):
    Vl = l * w * h * 1000
    c = m * 1e9 / Vl
    o = dict(l=dm(l), w=dm(w), h=dm(h), m=de(m))
    inside = 500 <= c <= 1200
    msg = lambda yes, cc: f'{"Ja" if yes else "Nein"}: Die Konzentration beträgt rund {et(round(cc), 0)} µg/L.'
    o.update(four('b1', msg(inside, c), [msg(not inside, c), msg(500 <= c / 1000 <= 1200, c / 1000), msg(500 <= c * 1000 <= 1200, c * 1000), msg(inside, c * 2.5)]))
    o.update(four('b2', ok, b2w))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pilzkultur (HTL)
T = Alt('bhs-2023-PT3-B-HTL-pilzkultur', 'pilzkultur-dgl-homogen-loesung-pruefen-anfangswert-mittelwert', 'Pilzkultur: Differenzialgleichung – homogene Gleichung, Lösung prüfen, Anfangswert und mittlere Masse',
        ['teil b', 'differenzialgleichung', 'homogene-dgl', 'anfangswert', 'integralmittelwert'], grade=13, diff=2, mins=10)
T.context = 'Die momentane Änderungsrate der Masse einer Pilzkultur wird durch $\\frac{dm}{dt} = a - \\lambda \\cdot m$ beschrieben ($t$ in h, $m(t)$ in µg; $a$, $\\lambda$ positive Konstanten).'
T.mc('b2', ['B-HTL 4.6'], 'Wie lautet die homogene Differenzialgleichung, und ist $m(t) = [[o.cand]]$ eine Lösung der gegebenen Differenzialgleichung?', 'Einsetzen: linke und rechte Seite vergleichen', '[[o.b2A]]')
T.mc('b3', ['B-HTL 4.6'], 'Eine Lösung lautet $m(t) = [[o.M]] - [[o.D]] \\cdot e^{-\\lambda t}$. Welche Anfangsbedingung gehört dazu?', '$t = 0$ einsetzen', '[[o.b3A]]')
T.mc('b4', ['B-HTL 4.5'], 'Was bedeutet $\\frac{1}{t_2 - t_1} \\cdot \\int_{t_1}^{t_2} m(t) \\,dt = [[o.avg]]$?', 'Integralmittelwert', '[[o.b4A]]')
cands = [('a \\cdot e^{-\\lambda t}', False), ('\\frac{a}{\\lambda}', True), ('\\frac{a}{\\lambda} + 5 \\cdot e^{-\\lambda t}', True), ('a - e^{-\\lambda t}', False), ('\\frac{a}{\\lambda} - 3 \\cdot e^{-\\lambda t}', True), ('a \\cdot t', False)]
V = []
for (cand, ok), (M, D), avg in grid(cands, [(1000, 998), (800, 795), (1200, 1190), (500, 497)], [400, 350, 600]):
    o = dict(cand=cand, M=M, D=D, avg=avg)
    hom = '$\\frac{dm}{dt} = -\\lambda \\cdot m$'
    homw = '$\\frac{dm}{dt} = a$'
    yes = 'ja, sie erfüllt die Gleichung'
    no = 'nein, sie erfüllt die Gleichung nicht'
    r = lambda h, a: f'{h}; {a}'
    o.update(four('b2', r(hom, yes if ok else no), [r(hom, no if ok else yes), r(homw, yes if ok else no), r(homw, no if ok else yes), r('$\\frac{dm}{dt} = \\lambda \\cdot m$', yes if ok else no)]))
    ic = lambda v: f'$m(0) = {v}$ µg'
    o.update(four('b3', ic(M - D), [ic(M), ic(D), ic(M + D), ic(2 * (M - D))]))
    o.update(four('b4', f'Die mittlere Masse der Pilzkultur im Zeitraum $\\lbrack t_1;\\ t_2 \\rbrack$ beträgt {avg} µg.',
                  [f'Die Masse nimmt im Zeitraum $\\lbrack t_1;\\ t_2 \\rbrack$ um {avg} µg zu.', f'Die mittlere Änderungsrate der Masse im Zeitraum $\\lbrack t_1;\\ t_2 \\rbrack$ beträgt {avg} µg/h.',
                   f'Die Masse zur Zeit $t_2$ beträgt {avg} µg.', f'Die Masse nimmt im Zeitraum $\\lbrack t_1;\\ t_2 \\rbrack$ durchschnittlich um {avg} µg pro Stunde zu.']))
    V.append(o)
T.write(V)
skip('bhs-2023-PT3-B-HUM-wandfarben', 'im-srdp-pool', 'b und c1–c2 im SRDP-Pool; a grafikgebunden, c3 nur eine Ableitungsgleichung')
