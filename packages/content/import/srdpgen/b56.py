"""SRDP Differentialrechnung, S. 7, 19, 44–54."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Differentialrechnung'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=5656)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=11, seed=5657)
bc.init(G)
C1, C2 = ['A4 1.1'], ['A4 1.2']
TAGS = ['differentialrechnung']
EX, LN = math.exp, math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def solve(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(lo) < 0) == (f(m) < 0) else (lo, m)
    return (lo + hi) / 2


def deg(x):
    return math.degrees(math.atan(x))


# ---------------------------------------------------------------- Online-Shopping b) (Lückentext)
V = []
for M, A0, k, t0 in grid([70, 65, 75, 80, 60], [15, 10, 20, 25], [0.25, 0.2, 0.3, 0.35, 0.15], [3, 4, 5, 6], n=400):
    A = lambda t: M - (M - A0) * EX(-k * t)
    d1 = k * (M - A0) * EX(-k * t0)
    avg = (A(t0) - A0) / t0
    addgap(V, [f'rund ${r(d1, 1)}$ Prozentpunkte pro Jahr', f'rund ${r(avg, 1)}$ Prozentpunkte pro Jahr', f'rund ${r(A(t0), 1)}$ Prozentpunkte pro Jahr'],
           ['$A\'\'(t_0) < 0$', '$A\'\'(t_0) > 0$', '$A\'\'(t_0) = 0$'],
           M=M, A0=A0, k=dm(k), t0=t0, ax=f'{M}-{M - A0}e^{{-{e(k)}x}}', xm=30 if k < 0.2 else 20, ym=M + 10)
G.gap('online-shopping-anteil-ableitungen-deuten', 'ms_online-shopping-b', 'Online-Shopping', 2, 4, TAGS + ['ableitung', 'kruemmung'], V, 44, 'Online-Shopping', C2,
      f'''Der Anteil der Personen, die online einkaufen, wird modellhaft durch die Funktion $A$ beschrieben:

$A(t) = [[o.M]] - [[o.M]] \\cdot e^{{-[[o.k]] \\cdot t}} + [[o.A0]] \\cdot e^{{-[[o.k]] \\cdot t}}$ ($t$ … Zeit in Jahren, $A(t)$ … Anteil in %)

Der Graph nähert sich langfristig der Geraden $y = [[o.M]]$ (siehe Abbildung). Betrachtet wird der Zeitpunkt $t_0 = [[o.t0]]$.

{GAPTXT}

Zum Zeitpunkt $t_0$ nimmt der Anteil momentan um **(1)** zu, und es gilt **(2)**.''',
      'Die momentane Zunahme ist $A\'(t_0)$, nicht der Funktionswert und nicht die mittlere Änderungsrate seit $t = 0$. Der Graph wird immer flacher.',
      '$A\'(t) = [[o.k]] \\cdot ([[o.M]] - [[o.A0]]) \\cdot e^{-[[o.k]] \\cdot t}$, ausgewertet bei $t_0 = [[o.t0]]$. Da der Graph steigt, aber immer flacher wird (negativ gekrümmt), gilt $A\'\'(t_0) < 0$.',
      figs=funcfig('Steigender, negativ gekrümmter Graph, der sich von unten einer waagrechten Asymptote nähert.', [('ax', 'A')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Flugzeuge (3) c) (2 aus 5)
V = []
for x0, H, D in grid([8, 9, 10, 11, 12, 13, 14, 15, 16], [600, 800, 900, 1000, 1200], [20, 24, 25, 30], n=400):
    if D < x0 + 6:
        continue
    V.append({'R1': f'$h\'({x0}) < 0$', 'R2': f'$h\'\'({x0}) = 0$', 'R3': f'$h\'({x0 - 1}) > h\'({x0})$',
              'F1': f'$h\'({x0}) = 0$', 'F2': f'$h\'\'({x0}) < 0$', 'F3': f'$h\'\'({x0}) > 0$', 'F4': f'$h\'({x0}) > 0$',
              'F5': f'$h({x0}) = 0$', 'F6': f'$h\'({x0 + 1}) < h\'({x0})$', 'x0': x0, 'H': H, 'D': D})
G.mc2('flugzeug-landeanflug-staerkste-abnahme', 'ms_flugzeuge3-c', 'Flugzeuge (3)', 2, 3, TAGS + ['wendepunkt', 'ableitung'], V, 44, 'Flugzeuge (3)', C2,
      '''Ein Flugzeug befindet sich im Landeanflug. Nachdem es einen Kontrollpunkt in $[[o.H]]$ m Höhe überflogen hat, wird seine Höhe über der Landebahn durch eine Polynomfunktion 3. Grades $h$ beschrieben; nach $[[o.D]]$ km waagrechter Entfernung setzt es auf.

$x$ … waagrechte Entfernung vom Kontrollpunkt in km, $h(x)$ … Höhe in m

In einer waagrechten Entfernung von $[[o.x0]]$ km nimmt die Höhe pro km waagrechter Entfernung **am stärksten** ab.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Die stärkste Abnahme ist ein Minimum der 1. Ableitung, also eine Wendestelle von $h$.',
      'An der Stelle $[[o.x0]]$ ist $h\'$ negativ und minimal: $h\'([[o.x0]]) < 0$ und $h\'\'([[o.x0]]) = 0$ (Wendestelle). Links und rechts davon ist $h\'$ größer.', nR=3, nF=6,
      mist=[('F1', '1. Ableitung gleich null gesetzt.', 'Null ist $h\'$ bei einem Extrempunkt – hier ist die Steigung am stärksten negativ.')])

# ---------------------------------------------------------------- Ruderboot b) (1 aus 4)
V = []
for a, xW, c in grid([1.6, 1.2, 2, 1.5, 1.8, 1.4], [0.4, 0.45, 0.5, 0.55, 0.6, 0.35], [1.7, 1.5, 1.9, 2], n=400):
    b = round(3 * a * xW, 3)
    d = round(a - b + c, 2)
    f = lambda x: a * x ** 3 - b * x ** 2 + c * x - d
    xw = b / (3 * a)
    if not (d > 0 and f(0) < f(xw) < 0):
        continue
    addmc(V, [f'$s \\approx {r(2 * xw, 2)}$ m', f'$s \\approx {r(xw, 2)}$ m', f'$s \\approx {r(b / a, 2)}$ m', f'$s \\approx {r(2 * abs(f(xw)), 2)}$ m'],
          a=dm(a), b=dm(b), c=dm(c), d=dm(d))
G.mc('ruderboot-wendepunkte-verbindung', 'ms_ruderboot-b', 'Ruderboot', 2, 3, TAGS + ['wendepunkt', 'symmetrie'], V, 45, 'Ruderboot', C2,
     '''Die rechte Hälfte des Querschnitts eines Ruderboots wird durch die Funktion $f$ beschrieben:

$f(x) = [[o.a]] \\cdot x^3 - [[o.b]] \\cdot x^2 + [[o.c]] \\cdot x - [[o.d]]$ ($x$, $f(x)$ in m)

Die linke Hälfte wird durch die zu $f$ bezüglich der senkrechten Achse symmetrische Funktion $h$ beschrieben. Zwischen dem Wendepunkt $W_1$ von $f$ und dem Wendepunkt $W_2$ von $h$ soll eine horizontale Verbindung $s$ angebracht werden.

Kreuzen Sie die zutreffende Länge von $s$ an.''',
     'Wendestelle aus $f\'\'(x) = 0$. Wegen der Symmetrie liegt $W_2$ genau gegenüber von $W_1$.',
     '$f\'\'(x) = 6 \\cdot [[o.a]] \\cdot x - 2 \\cdot [[o.b]] = 0$ liefert $x_W = \\frac{[[o.b]]}{3 \\cdot [[o.a]]}$. Wegen der Symmetrie ist $s = 2 \\cdot x_W$: [[o.A]].', calc=True,
     mist=[('B', 'Nur die halbe Länge berechnet.', 'Die Verbindung reicht von $W_2$ bis $W_1$ – also über beide Seiten der Symmetrieachse.')])

# ---------------------------------------------------------------- Wasserstand a) (Lückentext)
V = []
for a, b, c, d in grid([0.00469, 0.0045, 0.005, 0.0042, 0.0048], [0.218, 0.2, 0.23, 0.21], [1.48, 1.3, 1.6, 1.4], [164, 150, 170, 158, 145], n=400):
    f = lambda t: a * t ** 3 - b * t ** 2 + c * t + d
    fp = lambda t: 3 * a * t ** 2 - 2 * b * t + c
    disc = 4 * b * b - 12 * a * c
    if disc <= 0:
        continue
    tmin = (2 * b + math.sqrt(disc)) / (6 * a)
    if not (f(tmin) < 0.9 * d and f(tmin) < d - 10 and tmin < 40):
        continue
    t1 = solve(lambda t: f(t) - 0.9 * d, 1, tmin)
    t2 = solve(lambda t: f(t) - (d - 10), 1, tmin)
    q = 10
    addgap(V, [f'rund ${r(t1, 1)}$ Tagen', f'rund ${r(t2, 1)}$ Tagen', f'rund ${r(tmin, 1)}$ Tagen'],
           [f'momentan um rund ${r(abs(fp(q)), 2)}$ cm pro Tag', f'momentan um rund ${r(abs((f(q) - d) / q), 2)}$ cm pro Tag', f'momentan um rund ${r(abs(f(q) - d), 2)}$ cm'],
           a=dm(a), b=dm(b), c=dm(c), d=d)
G.gap('wasserstand-zeitpunkt-und-aenderungsrate', 'ms_wasserstand-a', 'Wasserstand', 2, 4, TAGS + ['momentane-aenderungsrate', 'gleichung-loesen'], V, 46, 'Wasserstand', C1,
      f'''Der Wasserstand eines Sees wird modellhaft durch die Funktion $f$ beschrieben:

$f(t) = [[o.a]] \\cdot t^3 - [[o.b]] \\cdot t^2 + [[o.c]] \\cdot t + [[o.d]]$

$t$ … Zeit in Tagen ab Beobachtungsbeginn, $f(t)$ … Wasserstand in cm

{GAPTXT}

Der Wasserstand ist erstmals um $10\\,\\%$ niedriger als zu Beobachtungsbeginn nach **(1)**, und am Tag $t = 10$ sinkt er **(2)**.''',
      '$10\\,\\%$ niedriger heißt $f(t) = 0{,}9 \\cdot f(0)$. Die momentane Änderung zur Zeit $10$ ist $f\'(10)$ (Einheit cm pro Tag).',
      '(1) $f(t) = 0{,}9 \\cdot [[o.d]]$ mit Technologie lösen (erste Lösung). (2) $f\'(t) = 3 \\cdot [[o.a]] \\cdot t^2 - 2 \\cdot [[o.b]] \\cdot t + [[o.c]]$ bei $t = 10$ auswerten; der Wert ist negativ, der Wasserstand sinkt.', calc=True)

# ---------------------------------------------------------------- Nussbaum und Nüsse a) (1 aus 4)
V = []
for vm, m, s in grid([2, 1.5, 2.5, 1.8, 3], [10, 8, 12, 9, 11], [4, 5, 6, 3, 7], n=400):
    w = s / math.sqrt(2)
    addmc(V, [f'$t_1 \\approx {r(m + w, 1)}$', f'$t_1 = {m}$', f'$t_1 \\approx {r(m - w, 1)}$', f'$t_1 = {m + s}$'],
          vm=dm(vm), m=m, s=s, vx=f'{e(vm)}e^{{-(\\frac{{x-{m}}}{{{s}}})^2}}', xm=m + 3 * s, ym=math.ceil(vm) + 1)
G.mc('nussbaum-wachstum-staerkste-abnahme', 'ms_nussbaum-a', 'Nussbaum und Nüsse', 2, 4, TAGS + ['wendepunkt', 'interpretation'], V, 47, 'Nussbaum und Nüsse', C2,
     '''Die Wachstumsgeschwindigkeit eines Nussbaums wird modellhaft durch die Funktion $v$ beschrieben (siehe Abbildung):

$v(t) = [[o.vm]] \\cdot e^{-\\left(\\frac{t - [[o.m]]}{[[o.s]]}\\right)^2}$ ($t$ … Alter in Jahren, $v(t)$ … Wachstumsgeschwindigkeit in m pro Jahr)

Zum Zeitpunkt $t_1$ nimmt die Wachstumsgeschwindigkeit am stärksten ab.

Kreuzen Sie den zutreffenden Wert von $t_1$ an.''',
     'Gesucht ist die Wendestelle von $v$ **nach** dem Maximum: dort ist $v\'$ minimal (am stärksten negativ).',
     'Die Wendestellen von $v$ liegen bei $t = [[o.m]] \\pm \\frac{[[o.s]]}{\\sqrt{2}}$. Die stärkste Abnahme liegt rechts vom Maximum: [[o.A]].',
     figs=funcfig('Glockenförmiger Graph: Die Wachstumsgeschwindigkeit steigt bis zu einem Maximum und nimmt danach wieder ab.', [('vx', 'v')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True,
     mist=[('B', 'Stelle des Maximums gewählt.', 'Am Maximum ist $v\' = 0$ – die stärkste Abnahme kommt erst danach, an der Wendestelle.'),
           ('C', 'Wendestelle vor dem Maximum gewählt.', 'Dort nimmt $v$ am stärksten **zu**.')])

# ---------------------------------------------------------------- Blutzuckerwerte a) (1 aus 4)
V = []
for a, b, c, d in grid([29.9, 25, 32, 28, 35], [80.7, 75, 85, 90, 70], [15.3, 12, 18, 10], [82, 85, 90, 78], n=400):
    tw = b / (3 * a)
    disc = 4 * b * b - 12 * a * c
    if disc <= 0:
        continue
    tmax = (2 * b + math.sqrt(disc)) / (6 * a)
    addmc(V, [f'nach rund ${r(60 * tw, 0)}$ min', f'nach rund ${r(60 * tmax, 0)}$ min', f'nach rund ${r(100 * tw, 0)}$ min', f'nach rund ${r(30 * tw, 0)}$ min'],
          a=dm(a), b=dm(b), c=dm(c), d=d)
G.mc('blutzucker-staerkster-anstieg', 'ms_blutzucker-a', 'Blutzuckerwerte', 2, 4, TAGS + ['wendepunkt', 'einheiten'], V, 48, 'Blutzuckerwerte', C2,
     '''Der Blutzuckerwert einer Person nach einer Mahlzeit wird modellhaft durch die Funktion $f$ beschrieben:

$f(t) = -[[o.a]] \\cdot t^3 + [[o.b]] \\cdot t^2 - [[o.c]] \\cdot t + [[o.d]]$

$t$ … Zeit nach der Mahlzeit in Stunden, $f(t)$ … Blutzuckerwert in mg/dL

Kreuzen Sie an, wann der Blutzuckerwert am stärksten ansteigt.''',
     'Am stärksten steigt $f$ an der Wendestelle ($f\'\' = 0$). Das Ergebnis ist in Stunden – in Minuten umrechnen.',
     '$f\'\'(t) = -6 \\cdot [[o.a]] \\cdot t + 2 \\cdot [[o.b]] = 0$ ergibt $t = \\frac{[[o.b]]}{3 \\cdot [[o.a]]}$ h; mal $60$ ergibt [[o.A]].', calc=True,
     mist=[('B', 'Zeitpunkt des Maximums berechnet.', 'Gesucht ist der stärkste Anstieg, also das Maximum von $f\'$, nicht von $f$.'),
           ('C', 'Mit $100$ statt $60$ umgerechnet.', 'Eine Stunde hat $60$ Minuten.')])

# ---------------------------------------------------------------- Blutzuckerwerte b) (Zuordnung 2 zu 4)
V = []
for y0, y1, t1, y2, T in grid([160, 150, 140, 155, 145], [170, 180, 175, 165], [0.5, 0.25, 1], [70, 80, 90], [3, 2.5, 4, 3.5], n=400):
    k1 = (y1 - y0) / t1
    k2 = (y2 - y1) / (T - t1)
    V.append({'l1': f'$h\'(t)$ für $0 < t < {dm(t1)}$', 'l2': f'$h\'(t)$ für ${dm(t1)} < t < {dm(T)}$',
              'r1': f'${r(k1, 2)}$', 'r2': f'${r(k2, 2)}$', 'r3': f'${r((y2 - y0) / T, 2)}$', 'r4': f'${r(-k2, 2)}$',
              'y0': y0, 'y1': y1, 't1': dm(t1), 'y2': y2, 'T': dm(T)})
G.match('blutzucker-stueckweise-linear-ableitung', 'ms_blutzucker-b', 'Blutzuckerwerte', 2, 3, TAGS + ['lineare-funktion', 'ableitung'], V, 49, 'Blutzuckerwerte', C1,
        '''Der Blutzuckerwert einer anderen Person wird modellhaft durch eine abschnittsweise lineare Funktion $h$ beschrieben ($t$ … Zeit in h, $h(t)$ … Blutzuckerwert in mg/dL): Er steigt von $[[o.y0]]$ mg/dL zur Zeit $t = 0$ linear auf $[[o.y1]]$ mg/dL zur Zeit $t = [[o.t1]]$ und sinkt danach linear auf $[[o.y2]]$ mg/dL zur Zeit $t = [[o.T]]$.

Ordnen Sie den beiden Ausdrücken jeweils den zutreffenden Wert (in mg/dL pro h) zu.''',
        'Auf jedem linearen Abschnitt ist die Ableitung konstant gleich der Steigung $\\frac{\\Delta h}{\\Delta t}$ dieses Abschnitts.',
        'Erster Abschnitt: $\\frac{[[o.y1]] - [[o.y0]]}{[[o.t1]]}$. Zweiter Abschnitt: $\\frac{[[o.y2]] - [[o.y1]]}{[[o.T]] - [[o.t1]]}$ (negativ, der Wert sinkt).', nl=2, nr=4, calc=True)

# ---------------------------------------------------------------- Weltbevölkerung d) (Zuordnung 2 zu 4, Verbalbeschreibungen)
V = []
for K, tW, k in grid([10, 11, 12, 10.5, 11.5], [80, 85, 90, 95, 100, 75], [0.03, 0.025, 0.035, 0.04], n=400):
    b = EX(k * tW)
    V.append({'l1': '1. Ableitung von $N_3$', 'l2': '2. Ableitung von $N_3$',
              'r1': f'Der Graph verläuft oberhalb der $t$-Achse und hat bei $t = {tW}$ einen Hochpunkt.',
              'r2': f'Der Graph ist für $t < {tW}$ positiv, schneidet bei $t = {tW}$ die $t$-Achse und ist danach negativ.',
              'r3': f'Der Graph verläuft unterhalb der $t$-Achse und hat bei $t = {tW}$ einen Tiefpunkt.',
              'r4': f'Der Graph verläuft oberhalb der $t$-Achse und berührt sie bei $t = {tW}$ in einem Tiefpunkt.',
              'K': dm(K), 'Kh': K / 2, 'tW': tW, 'nx': f'\\frac{{{e(K)}}}{{1+{e(b, 3)}e^{{-{e(k)}x}}}}', 'ym': math.ceil(K) + 2})
G.match('weltbevoelkerung-logistisch-ableitungsgraphen', 'ms_weltbevoelkerung-d', 'Weltbevölkerung', 2, 3, TAGS + ['wendepunkt', 'logistisches-wachstum'], V, 50, 'Weltbevölkerung', C2,
        '''Die Entwicklung der Weltbevölkerung ab 1900 wird näherungsweise durch die logistische Funktion $N_3$ beschrieben ($t$ … Zeit in Jahren mit $t = 0$ für das Jahr 1900, $N_3(t)$ … Weltbevölkerung in Milliarden Menschen). Langfristig nähert sie sich $[[o.K]]$ Milliarden. Der Graph hat den Wendepunkt $W$ an der Stelle $t_W = [[o.tW]]$ (siehe Abbildung).

Ordnen Sie den beiden Ableitungen jeweils die zutreffende Beschreibung ihres Graphen zu.''',
        '$N_3$ steigt überall, am stärksten bei $t_W$. Die 2. Ableitung wechselt bei $t_W$ das Vorzeichen.',
        '$N_3\'$ ist positiv und am Wendepunkt maximal (Hochpunkt bei $t_W$). $N_3\'\'$ ist links von $t_W$ positiv (positiv gekrümmt), rechts negativ und hat bei $t_W$ eine Nullstelle.',
        nl=2, nr=4, calc=False,
        figs=funcfig('S-förmig steigender Graph der Weltbevölkerung mit Wendepunkt W an der Stelle t_W; danach flacht er ab.', [('nx', 'N_3')], ('0', '200'), ('0', 'o.ym'), [('o.tW', 'o.Kh', 'W')]))

# ---------------------------------------------------------------- Belastungstests b) (1 aus 4)
V = []
for A, k1, k2, c0 in grid([31.2, 28, 34, 30, 26], [0.066, 0.06, 0.07, 0.08, 0.075], [0.325, 0.3, 0.35, 0.4], [1.13, 1, 1.2, 0.9], n=400):
    c = lambda t: A * (EX(-k1 * t) - EX(-k2 * t)) + c0
    tm = LN(k2 / k1) / (k2 - k1)
    cm = c(tm)
    if c(30) > cm / 2:
        continue
    t1 = solve(lambda t: c(t) - cm / 2, tm, 30)
    t0 = solve(lambda t: c(t) - cm / 2, 0, tm)
    tb = solve(lambda t: c(t) - (cm + c0) / 2, tm, 30)
    if abs(tb - t1) < 0.15:
        continue
    addmc(V, [f'$t_1 \\approx {r(t1, 1)}$ min', f'$t_1 \\approx {r(t0, 1)}$ min', f'$t_1 \\approx {r(2 * tm, 1)}$ min', f'$t_1 \\approx {r(tb, 1)}$ min'],
          amp=dm(A), k1=dm(k1), k2=dm(k2), c0=dm(c0))
G.mc('belastungstest-laktat-halber-maximalwert', 'ms_belastungstests-b', 'Belastungstests', 3, 5, TAGS + ['extremwert', 'exponentialfunktion'], V, 51, 'Belastungstests', C2,
     '''Bei einem Belastungstest wird die Laktatkonzentration im Blut gemessen. Die Funktion $c_2\\colon [0;\\ 30] \\to \\mathbb{R}^+$ mit

$c_2(t) = [[o.amp]] \\cdot \\left(e^{-[[o.k1]] \\cdot t} - e^{-[[o.k2]] \\cdot t}\\right) + [[o.c0]]$

beschreibt modellhaft die Laktatkonzentration ($t$ in min, $c_2(t)$ in mmol/L). Zum Zeitpunkt $t_1$ ist die Laktatkonzentration wieder auf die Hälfte des maximal erreichten Wertes abgesunken.

Kreuzen Sie den zutreffenden Wert von $t_1$ an.''',
     'Zuerst das Maximum mit $c_2\'(t) = 0$ bestimmen, dann $c_2(t) = \\frac{c_{\\max}}{2}$ lösen – gesucht ist die Lösung **nach** dem Maximum.',
     '$c_2\'(t) = 0$ liefert $t_{\\max} = \\frac{\\ln([[o.k2]] : [[o.k1]])}{[[o.k2]] - [[o.k1]]}$ und damit $c_{\\max} = c_2(t_{\\max})$. Die Gleichung $c_2(t) = \\frac{c_{\\max}}{2}$ hat zwei Lösungen; „wieder abgesunken“ ist die spätere: [[o.A]].', calc=True,
     mist=[('B', 'Die Lösung vor dem Maximum gewählt.', 'Vor dem Maximum steigt die Konzentration – „wieder abgesunken“ meint den Zeitpunkt danach.')])

# ---------------------------------------------------------------- Kunstvolle Becher a) (Lückentext)
V = []
for a1, b1, c1, a2, b2, c2 in grid([0.117, 0.11, 0.12, 0.125], [1.18, 1.1, 1.25], [5, 4.8, 5.2], [0.0952, 0.09, 0.1], [1.9, 1.8, 2], [12.1, 11.8, 12.4], n=500):
    A, B, Cc = a1 - a2, b2 - b1, c1 - c2
    disc = B * B - 4 * A * Cc
    if A <= 0 or disc <= 0:
        continue
    xs = sorted([(-B + math.sqrt(disc)) / (2 * A), (-B - math.sqrt(disc)) / (2 * A)])
    xB, xO = xs[1], xs[0]
    f = lambda x: a1 * x * x - b1 * x + c1
    if not (4 < xB < 12 and f(xB) > 0):
        continue
    sf, sg = 2 * a1 * xB - b1, 2 * a2 * xB - b2
    ang = abs(deg(sf) - deg(sg))
    ang = min(ang, 180 - ang)
    w1 = abs(abs(deg(sf)) - abs(deg(sg)))
    w2 = deg(abs(sf - sg))
    if min(abs(ang - w1), abs(ang - w2), abs(w1 - w2)) < 1:
        continue
    addgap(V, [f'$B \\approx ({r(xB, 2)} \\mid {r(f(xB), 2)})$', f'$B \\approx ({r(xB, 2)} \\mid {r(sf, 2)})$', f'$B \\approx ({r(f(xB), 2)} \\mid {r(xB, 2)})$'],
           [f'rund ${r(ang, 1)}^\\circ$', f'rund ${r(w1, 1)}^\\circ$', f'rund ${r(w2, 1)}^\\circ$'],
           a1=dm(a1), b1=dm(b1), c1=dm(c1), a2=dm(a2), b2=dm(b2), c2=dm(c2))
G.gap('kunstvolle-becher-schnittpunkt-schnittwinkel', 'ms_kunstvolle-becher-a', 'Kunstvolle Becher', 3, 5, TAGS + ['schnittwinkel', 'quadratische-funktion'], V, 52, 'Kunstvolle Becher', C2,
      f'''Die äußere Begrenzungslinie einer becherförmigen Skulptur wird abschnittsweise durch quadratische Funktionen modelliert. Für die Funktionen $f$ und $g$ gilt:

$f(x) = [[o.a1]] \\cdot x^2 - [[o.b1]] \\cdot x + [[o.c1]]$

$g(x) = [[o.a2]] \\cdot x^2 - [[o.b2]] \\cdot x + [[o.c2]]$

$x$, $f(x)$, $g(x)$ … Koordinaten in dm

Die Graphen von $f$ und $g$ schneiden einander im Punkt $B$ mit positiver $x$-Koordinate.

{GAPTXT}

Der Schnittpunkt ist **(1)**, und der Schnittwinkel von $f$ und $g$ in $B$ beträgt **(2)**.''',
      'Schnittpunkt: $f(x) = g(x)$ lösen. Schnittwinkel: Steigungswinkel beider Tangenten mit $\\arctan(f\'(x_B))$ und $\\arctan(g\'(x_B))$ berechnen und die Differenz bilden.',
      'Aus $f(x) = g(x)$ folgt eine quadratische Gleichung; die positive Lösung ist $x_B$, $y_B = f(x_B)$. Der Schnittwinkel ist $|\\arctan(f\'(x_B)) - \\arctan(g\'(x_B))|$. Bei einer Verschiebung entlang der senkrechten Achse ändert sich übrigens nur das konstante Glied von $f$.', calc=True)

# ---------------------------------------------------------------- Förderband b) (Lückentext)
V = []
for y0, dy, L, p in grid([1, 0.5, 1.5, 0.8, 1.2], [1, 0.8, 1.2, 1.5, 2], [8, 6, 10, 12, 5], [20, 15, 25, 30], n=500):
    y1 = y0 + dy
    a, d = -dy / 2, y0 + dy / 2
    smax = dy / 2 * math.pi / L * 100
    swrong = dy / L * 100
    ok = lambda s: 'die Vorgabe wird eingehalten' if s <= p else 'die Vorgabe wird nicht eingehalten'
    notok = lambda s: 'die Vorgabe wird nicht eingehalten' if s <= p else 'die Vorgabe wird eingehalten'
    if abs(smax - p) < 1 or abs(swrong - smax) < 1:
        continue
    addgap(V, [f'$a = {r(a, 2)}$ und $d = {r(d, 2)}$', f'$a = {r(-a, 2)}$ und $d = {r(d, 2)}$', f'$a = {r(-dy, 2)}$ und $d = {r(y1, 2)}$'],
           [f'rund ${r(smax, 1)}\\,\\%$, {ok(smax)}', f'rund ${r(smax, 1)}\\,\\%$, {notok(smax)}', f'rund ${r(swrong, 1)}\\,\\%$, {ok(swrong)}'],
           y0=dm(y0), y1=dm(y1), L=L, p=p, hx=f'{e(a)}\\cos({e(math.pi / L)}x)+{e(d)}', ym=math.ceil(y1) + 1)
G.gap('foerderband-kosinusmodell-steigung', 'ms_foerderband-b', 'Förderband', 3, 5, TAGS + ['winkelfunktion', 'maximale-steigung'], V, 53, 'Förderband', C2,
      f'''Ein Förderband soll bis zum Punkt $P = (0 \\mid [[o.y0]])$ horizontal verlaufen, dann ansteigen und ab dem Punkt $Q = ([[o.L]] \\mid [[o.y1]])$ wieder horizontal verlaufen ($x$, $h(x)$ in m). Im Intervall $[0;\\ [[o.L]]]$ wird der Verlauf durch die Funktion $h$ mit

$h(x) = a \\cdot \\cos\\left(\\frac{{\\pi}}{{[[o.L]]}} \\cdot x\\right) + d$

beschrieben; der Graph verläuft durch $P$ und $Q$ und hat dort jeweils eine waagrechte Tangente (siehe Abbildung). Das Förderband soll an keiner Stelle eine Steigung von mehr als $[[o.p]]\\,\\%$ haben.

{GAPTXT}

Für die Parameter gilt **(1)**; die maximale Steigung beträgt **(2)**.''',
      '$\\cos(0) = 1$ und $\\cos(\\pi) = -1$: daraus $h(0) = a + d$ und $h([[o.L]]) = -a + d$. Die größte Steigung liegt in der Mitte bei $x = \\frac{[[o.L]]}{2}$.',
      '$a + d = [[o.y0]]$ und $-a + d = [[o.y1]]$ ergibt (1). $h\'(x) = -a \\cdot \\frac{\\pi}{[[o.L]]} \\cdot \\sin\\left(\\frac{\\pi}{[[o.L]]} \\cdot x\\right)$ ist in der Mitte maximal: $|a| \\cdot \\frac{\\pi}{[[o.L]]}$, als Prozentwert mit der Vorgabe vergleichen.',
      figs=funcfig('Förderband: Der Graph von h steigt S-förmig von P (waagrechte Tangente) bis Q (waagrechte Tangente).', [('hx', 'h')], ('0', 'o.L'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Federung von Mountainbikes c) (Zuordnung 3 zu 5)
V = []
for m, q, al, xa, xb in grid([40, 35, 45, 50], [4, 5, 6, 3], [0.008, 0.01, 0.012, 0.006], [10, 15, 20, 25], [70, 80, 90, 100], n=400):
    if not xa < m - 5:
        continue
    V.append({'l1': f'$x = {m}$', 'l2': f'$x = {xa}$', 'l3': f'$x = {xb}$',
              'r1': '$f\'(x) = 0$', 'r2': '$f\'(x) < 0$', 'r3': '$f\'(x) > 0$', 'r4': '$f(x) = 0$', 'r5': '$f(x) < 0$',
              'm': m, 'q': q, 'al': dm(al), 'fx': f'{e(al)}(x-{m})^2+{q}', 'ym': math.ceil(al * m * m + q + 4)})
G.match('federung-mtb-ableitung-federkraft', 'ms_federung-mtb-c', 'Federung von Mountainbikes', 2, 3, TAGS + ['ableitung', 'graph'], V, 54, 'Federung von Mountainbikes', C2,
        '''Die Federkraft einer Federgabel in Abhängigkeit von der Stauchung $x$ (in mm) wird durch die Funktion $F$ (in N) beschrieben. Für ihre Ableitungsfunktion $f = F\'$ (in N/mm) gilt im betrachteten Bereich

$f(x) = [[o.al]] \\cdot (x - [[o.m]])^2 + [[o.q]]$ (siehe Abbildung).

Ordnen Sie den drei Stellen jeweils die zutreffende Aussage zu.''',
        'Der Graph von $f$ ist eine nach oben offene Parabel mit Scheitel bei $x = [[o.m]]$. Ist $f$ irgendwo null oder negativ?',
        'Links vom Scheitel fällt $f$ ($f\' < 0$), am Scheitel ist $f\' = 0$, rechts davon steigt $f$ ($f\' > 0$). Da $f(x) \\ge [[o.q]] > 0$, steigt die Federkraft $F$ überall.', nl=3, nr=5, calc=False,
        figs=funcfig('Nach oben offene Parabel f mit Tiefpunkt über der x-Achse.', [('fx', 'f')], ('0', '150'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Graphen von Ableitungsfunktionen a) (AHS, Zuordnung 4 zu 6)
V = []
for a, k in grid([2, 3, 0.5, 4, 5, 1.5, 6], [0.5, 2, 3, 1.5, 4], n=300):
    A = '' if a == 1 else f'{dm(a)} \\cdot '
    V.append({'l1': f'$f_1(x) = \\frac{{{dm(a)}}}{{x}}$', 'l2': f'$f_2(x) = -\\frac{{{dm(a)}}}{{x^2}}$', 'l3': f'$f_3(x) = {A}\\ln(x)$', 'l4': f'$f_4(x) = {A}e^{{{dm(k)} \\cdot x}}$',
              'r1': f'$-\\frac{{{dm(a)}}}{{x^2}}$', 'r2': f'$\\frac{{{dm(2 * a)}}}{{x^3}}$', 'r3': f'$\\frac{{{dm(a)}}}{{x}}$', 'r4': f'${dm(round(a * k, 4))} \\cdot e^{{{dm(k)} \\cdot x}}$',
              'r5': f'$\\frac{{{dm(a)}}}{{x^2}}$', 'r6': f'$-\\frac{{{dm(2 * a)}}}{{x^3}}$'})
GA.match('ableitungsfunktionen-zuordnen-potenz-ln-exp', 'ms_graphen-ableitungsfkt-a', 'Graphen von Ableitungsfunktionen', 2, 3, ['ableitung', 'ableitungsregeln'], V, 7,
         'Graphen von Ableitungsfunktionen', ['AN 3.1'],
         '''Gegeben sind vier Funktionen $f_1$ bis $f_4$ (jeweils auf ihrer maximalen Definitionsmenge).

Ordnen Sie den vier Funktionen jeweils ihre Ableitungsfunktion (aus A bis F) zu.''',
         '$\\frac{a}{x} = a \\cdot x^{-1}$ und $\\frac{a}{x^2} = a \\cdot x^{-2}$ mit der Potenzregel ableiten; $(\\ln x)\' = \\frac{1}{x}$; $(e^{kx})\' = k \\cdot e^{kx}$.',
         'Potenzregel: $(a x^{-1})\' = -a x^{-2}$, $(-a x^{-2})\' = 2a x^{-3}$. Außerdem $(a \\ln x)\' = \\frac{a}{x}$ und $(a e^{kx})\' = a k \\cdot e^{kx}$ (Kettenregel).', nl=4, nr=6, calc=False)

# ---------------------------------------------------------------- Ableitungen zweier Funktionen a) (AHS, 2 aus 5)
V = []
R = G.R
for a1, w1, p1, c1, a2, w2, p2, c2 in grid([2.2, 1.8, 2, 1.5], [1.1, 1.3, 1.2, 1.4], [0.2, 0.5, 0, -0.3], [-0.3, 0, -0.5], [1, 0.8, 1.2], [1.5, 1.7, 1.6, 2], [1, 2, 1.5, 0.5], [-1.3, -1, -1.5], n=800):
    f = lambda x: a1 * math.sin(w1 * x + p1) + c1
    g = lambda x: a2 * math.sin(w2 * x + p2) + c2
    if max(abs(f(x / 10)) for x in range(76)) > 2.9 or max(abs(g(x / 10)) for x in range(76)) > 2.9:
        continue
    d1 = lambda h, x: (h(x + 1e-4) - h(x - 1e-4)) / 2e-4
    d2 = lambda h, x: (h(x + 1e-3) - 2 * h(x) + h(x - 1e-3)) / 1e-6
    st = []
    for x0 in range(1, 7):
        for ordn, dd in (("'", d1), ("''", d2)):
            u, v = dd(f, x0), dd(g, x0)
            thr = 0.4 if ordn == "'" else 0.8
            if abs(u - v) > thr:
                st.append((f'$f{ordn}({x0}) > g{ordn}({x0})$', u > v))
        u = d1(g, x0)
        if abs(u - 1) > 0.4:
            st.append((f'$g\'({x0}) > 1$', u > 1))
        u = d1(f, x0)
        if abs(u) > 0.4:
            st.append((f'$f\'({x0}) > 0$', u > 0))
    T = [s for s, t in st if t]
    F = [s for s, t in st if not t]
    if len(T) < 2 or len(F) < 3:
        continue
    R.shuffle(T)
    R.shuffle(F)
    V.append({'R1': T[0], 'R2': T[1], 'F1': F[0], 'F2': F[1], 'F3': F[2],
              'fx': f'{e(a1)}\\sin({e(w1)}x+{e(p1)})+{e(c1)}', 'gx': f'{e(a2)}\\sin({e(w2)}x+{e(p2)})+{e(c2)}'})
GA.mc2('ableitungen-zweier-funktionen-graphisch', 'ms_ableitungen-zweier-fkt-a', 'Ableitungen zweier Funktionen', 2, 3, ['ableitung', 'kruemmung', 'graph'], V, 19,
       'Ableitungen zweier Funktionen', ['AN 3.3'],
       '''In der Abbildung sind die Graphen der zwei zweimal differenzierbaren Funktionen $f$ und $g$ dargestellt.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
       'Die 1. Ableitung ist die Steigung der Tangente, die 2. Ableitung beschreibt die Krümmung (positiv gekrümmt: $> 0$, negativ gekrümmt: $< 0$).',
       'An jeder Stelle die Steigungen (bzw. Krümmungen) beider Graphen ablesen und vergleichen. Eine Steigung größer als $1$ bedeutet: steiler als $45^\\circ$ ansteigend.', nR=2, nF=3,
       figs=funcfig('Zwei wellenförmige Graphen f (durchgezogen) und g (strichliert) im Bereich 0 bis 7,5.', [('fx', 'f'), ('gx', 'g', True)], ('0', '7.5'), ('-3', '3')))
