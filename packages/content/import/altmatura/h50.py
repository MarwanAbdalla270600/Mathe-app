"""Altmatura BHS – Teil B 2019-PT2 HTL, Teile ohne SRDP-Gegenstück: Ausstellungshalle (a, c, d, e), Champagner (a; b nur mit Abbildung)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, Phi

seed(32150)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def quad(f, a, b, n=4000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h


# ---------------------------------------------------------------- Ausstellungshalle
T = Alt('bhs-2019-PT2-B-HTL-ausstellungshalle', 'ausstellungshalle-dachlinie-bogenlaenge-knickfrei-schallpegel-ziegel', 'Ausstellungshalle: Länge der Dachlinie, knickfreier Übergang, Schallpegel und Dachziegel',
        ['teil b', 'bogenlaenge', 'tangente', 'logarithmus', 'normalverteilung'], grade=13, diff=3, mins=30)
T.context = 'Für eine Ausstellungshalle werden Dachlinien entworfen ($x$, $y$ in m).'
T.mc('a1', ['B-HTL 4.5', 'A4 4.8'], 'Im 1. Entwurf wird die Dachlinie durch $f_1(x) = 3 + \\frac{x}{[[o.n]]}$ für $[[o.x0]] \\leq x \\leq 6$ und $g_1(x) = -\\frac{1}{9} x^2 + \\frac{5}{3} x - 1$ für $6 \\leq x \\leq 10$ beschrieben. Wie lang ist die Dachlinie im Intervall $\\lbrack [[o.x0]];\\ 10 \\rbrack$?',
     'Bogenlänge $\\int \\sqrt{1 + (f\'(x))^2}\\,dx$ für beide Teile addieren.', '[[o.a1A]]')
T.mc('c', ['B-HTL 4.4', 'A4 4.4'], 'Im 2. Entwurf verläuft die lineare Funktion $f_2$ durch $R = (0 \\mid 3)$ mit dem Steigungswinkel [[o.w]]°. Sie geht im Punkt $S_2$ knickfrei (gleicher Funktionswert, gleiche Steigung) in $g_2(x) = -\\frac{1}{9} x^2 + \\frac{5}{3} x + c$ über. Welche Werte haben $x_{S_2}$ und $c$?',
     '$g_2\'(x_{S_2}) = \\tan([[o.w]]°)$, dann $g_2(x_{S_2}) = f_2(x_{S_2})$', '[[o.cA]]')
T.mc('d', ['B-HTL 3.3', 'A3 3.2'], 'Für die Schallpegelminderung gilt $L(A) = 10 \\cdot \\lg\\left(1 + \\frac{A}{[[o.a0]]}\\right)$ ($A$ … zusätzliche Absorptionsfläche in m², $L$ in dB). Welche Fläche braucht man für eine Minderung um [[o.L]] dB?', '$\\lg(u) = v \\iff u = 10^v$', '[[o.dA]]')
T.mc('e', ['B-HTL 5.1', 'A5 5.6'], 'Die Breite von Dachziegeln ist normalverteilt mit $\\mu = [[o.mu]]$ mm und $\\sigma = [[o.sg]]$ mm. Wie groß ist die Wahrscheinlichkeit für eine Breite von mindestens [[o.lo]] mm und höchstens [[o.hi]] mm?', '$P([[o.lo]] \\leq X \\leq [[o.hi]])$ mit Technologie', '[[o.eA]]')
V = []
g1p = lambda x: -2 / 9 * x + 5 / 3
for (n, x0), w, (a0, L), (mu, sg, dl, dh) in grid([(3, -0.5), (3, -1), (3, 0)], [25, 20, 30, 22, 28], [(10, 10), (10, 6), (20, 10), (15, 8), (10, 12)], [(215, 2, 3, 2), (220, 1.5, 2, 3), (210, 2.5, 4, 2), (200, 1.8, 3, 3)]):
    l1 = math.sqrt(1 + 1 / n ** 2) * (6 - x0)
    l2 = quad(lambda x: math.sqrt(1 + g1p(x) ** 2), 6, 10)
    o = dict(n=n, x0=dm(x0), w=w, a0=a0, L=L, mu=mu, sg=dm(sg), lo=mu - dl, hi=mu + dh)
    mm = lambda x: f'rund {de(round(x, 2))} m'
    o.update(four('a1', mm(l1 + l2), [mm(10 - x0), mm(l1 + 4), mm(l1 + quad(lambda x: math.sqrt(1 + g1p(x)), 6, 10)), mm(math.hypot(10 - x0, 2))]))
    t = math.tan(math.radians(w))
    xs = (5 / 3 - t) * 9 / 2
    c = 3 + t * xs - (-xs * xs / 9 + 5 / 3 * xs)
    cx = lambda a, b: f'$x_{{S_2}} \\approx {dm(round(a, 2))}$; $c \\approx {dm(round(b, 2))}$'
    xw = (5 / 3 - math.radians(w)) * 9 / 2
    o.update(four('c', cx(xs, c), [cx(xw, 3 + math.radians(w) * xw - (-xw * xw / 9 + 5 / 3 * xw)), cx(xs, -c), cx(xs, 3 - c), cx((5 / 3 - t) * 9, c)]))
    A = a0 * (10 ** (L / 10) - 1)
    qm = lambda x: f'rund ${dm(round(x, 1))}$ m²'
    o.update(four('d', qm(A), [qm(a0 * 10 ** (L / 10)), qm(a0 * (math.exp(L / 10) - 1)), qm(a0 * (L / 10)), qm(a0 * (10 ** (L / 20) - 1))]))
    p = Phi(dh / sg) - Phi(-dl / sg)
    pp = lambda x: f'rund {de(round(100 * x, 2))} %'
    o.update(four('e', pp(p), [pp(Phi(dh / sg)), pp(1 - p), pp(2 * Phi(dh / sg) - 1), pp(Phi((dh + dl) / sg) - 0.5)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Champagner
T = Alt('bhs-2019-PT2-B-HTL-champagner', 'champagner-abkuehlung-differenzialgleichung-loesung', 'Champagner: Abkühlung im Kühlschrank als Differenzialgleichung',
        ['teil b', 'differenzialgleichung', 'exponentialfunktion', 'abkuehlung'], grade=13, diff=3, mins=15)
T.context = 'Eine Flasche Champagner wird zur Zeit $t = 0$ in einen Kühlschrank mit $\\vartheta_U = [[o.TU]]$ °C gelegt. Zu Beginn hat der Champagner [[o.T0]] °C, nach [[o.t1]] h hat er [[o.T1]] °C. Die momentane Änderungsrate der Temperatur ist direkt proportional zur Temperaturdifferenz $\\vartheta - \\vartheta_U$ ($t$ in h, $\\vartheta$ in °C).'
T.mc('a1', ['B-HTL 4.6', 'A4 4.4'], 'Welche Differenzialgleichung beschreibt die Temperatur $\\vartheta$ (Proportionalitätsfaktor $k$)?', 'Änderungsrate $\\frac{d\\vartheta}{dt}$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.6', 'A4 4.4'], 'Welche Funktion ist die Lösung für diesen Abkühlungsprozess?', 'Allgemeine Lösung $\\vartheta(t) = C \\cdot e^{k t} + \\vartheta_U$; $C$ aus $\\vartheta(0)$, $k$ aus $\\vartheta([[o.t1]])$', '[[o.a2A]]')
V = []
for TU, T0, t1, T1 in grid([4, 5, 6, 3], [16, 18, 20, 22], [1, 2, 3], [10, 12, 9, 14]):
    if not TU < T1 < T0:
        continue
    o = dict(TU=TU, T0=T0, t1=t1, T1=T1)
    dg = lambda s: f'$\\frac{{d\\vartheta}}{{dt}} = {s}$'
    o.update(four('a1', dg(f'k \\cdot (\\vartheta - {TU})'), [dg('k \\cdot \\vartheta'), dg(f'k \\cdot ({T0} - {TU})'), dg(f'k \\cdot (\\vartheta - {T0})'), dg(f'\\vartheta - {TU}')]))
    C = T0 - TU
    k = math.log((T1 - TU) / C) / t1
    sol = lambda c, kk, d: f'$\\vartheta(t) = {c} \\cdot e^{{{dm(round(kk, 4))} t}} + {d}$'
    o.update(four('a2', sol(C, k, TU), [sol(T0, k, TU), sol(C, -k, TU), sol(C, k, T0), sol(C, math.log((T1 - TU) / C) * t1, TU), sol(C, math.log(T1 / T0) / t1, TU)]))
    V.append(o)
T.write(V)
