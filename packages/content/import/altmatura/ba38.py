"""Altmatura BHS – Teil A 2025-PT2, Teilaufgaben ohne SRDP-Gegenstück: Kartenspiele (b2), Minigolf (a, d), Forellen (c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, r0, r1, r2, r3, r4

seed(42738)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kartenspiele (b2)
T = Alt('bhs-2025-PT2-A-kartenspiele', 'kartenspiel-herz-ziehen-mit-zuruecklegen-ausdruck-deuten', 'Kartenspiele: Ausdrücke beim Ziehen mit Zurücklegen deuten',
        ['teil a', 'binomialverteilung', 'erwartungswert', 'gegenereignis'], grade=11, diff=1)
T.context = 'Jede Karte eines Kartenspiels trägt genau eines von [[o.s]] Symbolen; zu jedem Symbol gibt es gleich viele Karten. Marija zieht [[o.n]]-mal eine Karte, notiert, ob sie das Symbol [[o.sym]] trägt, legt sie zurück und mischt.'
T.gap('b2', 'A5 5.4', 'Mit dem Ausdruck **(1)** berechnet man **(2)**.', 'Wahrscheinlichkeit für [[o.sym]] bei einem Zug: $\\frac{1}{[[o.s]]}$.', 'Es gilt: [[o.erk]]')
V = []
for (s, sym), n, typ in grid([(4, 'Herz'), (4, 'Pik'), (5, 'Stern'), (6, 'Mond'), (3, 'Krone'), (8, 'Blitz')], [5, 6, 4, 8], [0, 1, 2]):
    E = f'${n} \\cdot \\frac{{1}}{{{s}}}$'
    M = f'$1 - \\left(\\frac{{{s - 1}}}{{{s}}}\\right)^{{{n}}}$'
    A = f'$\\left(\\frac{{1}}{{{s}}}\\right)^{{{n}}}$'
    texts = [f'den Erwartungswert für die Anzahl der gezogenen {sym}-Karten', f'die Wahrscheinlichkeit für das Ziehen von mindestens 1 {sym}-Karte', f'die Wahrscheinlichkeit für das Ziehen von genau {n} {sym}-Karten']
    exprs = [E, M, A]
    o = dict(s=s, n=n, sym=sym, erk=f'{exprs[typ]} ist {texts[typ]}.')
    others = [i for i in range(3) if i != typ]
    o.update(b2g1a=exprs[typ], b2g1b=exprs[others[0]], b2g1c=exprs[others[1]], b2g2a=texts[typ], b2g2b=texts[others[0]], b2g2c=texts[others[1]])
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Minigolf (a, d)
T = Alt('bhs-2025-PT2-A-minigolf', 'minigolf-flugbahn-gleichungssystem-stahlplatte-dichte', 'Minigolf: Gleichungssystem für eine Flugbahn nach einer Rampe und Dichte einer Stahlplatte',
        ['teil a', 'gleichungssystem', 'quadratische-funktion', 'dichte', 'einheiten'], grade=11, diff=2)
T.context = 'Auf einer Minigolfbahn rollt der Ball nach dem Abschlag über eine Rampe mit konstanter Steigung und fliegt danach in Richtung eines Netzes.'
T.mc('a1', 'A3 3.3', 'Die Rampe steigt auf einer waagrechten Länge von $[[o.l]]$ m um $[[o.h]]$ m an. Die Flugbahn $f(x) = a x^2 + b x + c$ beginnt am oberen Rampenende $P = (0 \\mid [[o.h]])$ mit der Steigung der Rampe und verläuft durch $R = ([[o.rx]] \\mid [[o.ry]])$. Welches Gleichungssystem liefert $a$, $b$ und $c$?',
     'Steigung der Rampe = Höhe : waagrechte Länge; sie ist gleich $f\'(0) = b$.', '[[o.a1A]]')
T.mc('d1', ['A1 1.3', 'A2 2.5'], 'Eine quaderförmige Stahlplatte mit den Abmessungen [[o.dx]] mm × [[o.dy]] mm × [[o.dz]] mm hat eine Masse von [[o.m]] kg. Wie groß ist die Dichte des Stahls?', 'Volumen in m³ umrechnen, dann $\\varrho = \\frac{m}{V}$.', '[[o.d1A]]')
V = []
for (l, h), (rx, ry), (dx, dy, dz, m) in grid([(1.4, 0.6), (1.5, 0.5), (1.2, 0.6), (2, 0.8), (1.6, 0.4)], [(3.2, 1.05), (3, 1.1), (2.8, 0.95), (3.5, 1.2)], [(500, 400, 3, 4.8), (600, 400, 4, 7.5), (500, 500, 2, 3.9), (400, 300, 5, 4.7), (800, 500, 3, 9.4)]):
    k = h / l
    K = dm(round(k, 4))
    sy = lambda *e: '; '.join(f'${x}$' for x in e)
    I, II = f'c = {dm(h)}', f'{dm(round(rx * rx, 2))} a + {dm(rx)} b + c = {dm(ry)}'
    o = dict(l=dm(l), h=dm(h), rx=dm(rx), ry=dm(ry), dx=dx, dy=dy, dz=dz, m=de(m))
    o.update(four('a1', sy(I, II, f'b = {K}'), [sy(I, II, f'b = {dm(round(l / h, 4))}'), sy(I, II, f'2 a + b = {K}'), sy(I, II, f'b = 0'), sy(f'c = 0', II, f'b = {K}')]))
    Vm = dx * dy * dz / 1e9
    rho = m / Vm
    o.update(four('d1', f'$\\varrho = {eu(rho, 0)}$ kg/m³', [f'$\\varrho = {eu(rho / 1000, 0)}$ kg/m³' if rho / 1000 >= 1 else f'$\\varrho = {dm(round(rho / 1000, 2))}$ kg/m³', f'$\\varrho = {eu(rho * 1000, 0)}$ kg/m³', f'$\\varrho = {dm(round(m * Vm * 1e6, 3))}$ kg/m³', f'$\\varrho = {eu(rho / 10, 0)}$ kg/m³']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Forellen (c)
T = Alt('bhs-2025-PT2-A-forellen', 'forellen-koerpermasse-parallele-tangente-gleichung-loesen', 'Forellen: parallele Tangente zur Sekante und Körperlänge zu einer Masse',
        ['teil a', 'polynomfunktion', 'differenzenquotient', 'tangente', 'gleichung'], grade=11, diff=2)
T.context = 'Der Zusammenhang zwischen Körperlänge $x$ (in cm) und Körpermasse (in kg) einer Forellenart wird durch $m(x) = [[o.a]] x^3 + [[o.b]] x^2 - [[o.c]] x + [[o.d]]$ beschrieben.'
T.mc('c1', 'A4 4.3', 'Die Gerade $g_1$ verläuft durch $P = ([[o.x1]] \\mid m([[o.x1]]))$ und $Q = ([[o.x2]] \\mid m([[o.x2]]))$. Die Tangente $g_2$ an der Stelle $x_T$ ist parallel zu $g_1$. Welche Aussage trifft zu?',
     'Parallele Geraden haben die gleiche Steigung.', '[[o.c1A]]')
T.mc('c2', 'A3 3.3', 'Bei welcher Körperlänge ist eine Körpermasse von [[o.M]] kg zu erwarten?', 'Gleichung $m(x) = [[o.M]]$ mit Technologieeinsatz lösen.', '[[o.c2A]]')
V = []
for (a, b, c, d), (x1, x2), M in grid([(0.00001, 0.0002, 0.013, 0.2), (0.000012, 0.0001, 0.01, 0.15), (0.000009, 0.0003, 0.015, 0.25), (0.000011, 0.00015, 0.012, 0.18)], [(50, 110), (40, 100), (60, 120), (45, 105)], [9, 6, 12, 8, 10]):
    m = lambda x: a * x ** 3 + b * x ** 2 - c * x + d
    xs = solve(lambda x: m(x) - M, 10, 300)
    o = dict(a=dm(a), b=dm(b), c=dm(c), d=dm(d), x1=x1, x2=x2, M=M)
    dq = f'\\frac{{m({x2}) - m({x1})}}{{{x2 - x1}}}'
    o.update(four('c1', f'$m\'(x_T) = {dq}$', [f'$m(x_T) = {dq}$', f'$m\'(x_T) = m\'({x1})$', f'$m\'(x_T) = m({x2}) - m({x1})$', f'$m\'(x_T) = \\frac{{m({x2}) - m({x1})}}{{m({x1})}}$', f'$m\'\'(x_T) = 0$']))
    o.update(four('c2', f'bei rund {de(round(xs, 1))} cm', [f'bei rund {de(round(solve(lambda x: a * x ** 3 - M, 10, 400), 1))} cm', f'bei rund {de(round(solve(lambda x: a * x ** 3 + b * x ** 2 - M, 10, 400), 1))} cm', f'bei rund {de(round(solve(lambda x: a * x ** 3 + b * x ** 2 + c * x + d - M, 10, 300), 1))} cm',
                                                             f'bei rund {de(round(solve(lambda x: m(x) - M / 2, 10, 300), 1))} cm']))
    V.append(o)
T.write(V)
