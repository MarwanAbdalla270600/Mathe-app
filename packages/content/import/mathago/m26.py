"""Mathago BHS – letzte offene Einträge: Änderungsmaße, Bewegung, Bogenlänge, Differential- und Integralrechnung,
Potenzfunktionen, Rotationsvolumen, harmonische Schwingung, Wachstum.
B_239, B_176, B_070, B_362, B_013, B_476, B_310, B_063, B_287, B_057, B_111, B_053, B_076, B_195, B_131."""
import sys, pathlib, math
from fractions import Fraction
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

C_INT = ['B-HTL 4.5']
C_DIFF = ['B-HTL 4.4']
C_WACHS = ['B-HAK 3.5', 'B-HUM 3.5']
PI = math.pi


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


def far(xs, tol=0.06):
    """alle Werte paarweise relativ mindestens tol auseinander"""
    return all(abs(x - y) > tol * max(abs(x), abs(y)) for i, x in enumerate(xs) for y in xs[i + 1:])


def th(x):
    x = int(x)
    return f'{x // 1000}\\,{x % 1000:03d}' if x >= 10000 else str(x)


def sci(x):
    if abs(x) >= 0.001:
        return dm(x)
    e = math.floor(math.log10(abs(x)))
    return f'{dm(round(x / 10 ** e, 4))} \\cdot 10^{{{e}}}'


def sg(x):
    return f'+ {dm(x)}' if x >= 0 else f'- {dm(-x)}'


# ================================================================ Änderungsmaße (Teil-A-Kompetenz)
GA = Gen('Aenderungsmasse', fmt='BHS_TEIL_A', grade=11, seed=12601)
V = []
for T1, T2, T0 in GA.grid([10, 12, 15, 19, 5, 0], [25, 30, 35, 40], [15, 20, 25, 30], n=96):
    c = lambda T: 331.5 * math.sqrt(1 + T / 273.15)
    m = (c(T2) - c(T1)) / (T2 - T1)
    g1 = [f'$\\approx {r(m, 3)}$ m/s pro °C', f'$\\approx {r(c(T2) - c(T1), 2)}$ m/s', f'$\\approx {r((c(T2) - c(T1)) / c(T1), 4)}$ pro °C']
    g2 = [f'die 1. Ableitung $c\'({T0})$ berechnet', f'den Funktionswert $c({T0})$ berechnet', f'den Differenzenquotienten von $c$ im Intervall $[0; {T0}]$ berechnet']
    addgap(V, g1, g2, T1=T1, T2=T2, T0=T0)
GA.gap('blockfloete-schallgeschwindigkeit-aenderungsrate', 'B_239', 'Blockflöte', 1, 3, ['aenderungsrate', 'differenzenquotient'], V, 25, 'Blockflöte', ['A4 4.2'],
       f'''Der Zusammenhang zwischen der Schallgeschwindigkeit und der Temperatur kann durch $c(T) = 331{{,}}5 \\cdot \\sqrt{{1 + \\frac{{T}}{{273{{,}}15}}}}$ beschrieben werden ($T$ … Temperatur in °C, $c(T)$ … Schallgeschwindigkeit in m/s).

{GAPTXT}

Die mittlere Änderungsrate der Schallgeschwindigkeit von $[[o.T1]]$ °C bis $[[o.T2]]$ °C beträgt **(1)**; die Steigung der Tangente an den Graphen von $c$ an der Stelle $T = [[o.T0]]$ °C erhält man, indem man **(2)**.''',
       'Mittlere Änderungsrate $= \\frac{c(T_2) - c(T_1)}{T_2 - T_1}$; die Tangentensteigung ist die lokale Änderungsrate.',
       '(1) $\\frac{c([[o.T2]]) - c([[o.T1]])}{[[o.T2]] - [[o.T1]]}$: [[o.g1a]]; (2) [[o.g2a]]', calc=True)

V = []
for a, vm_, Kmin, v0 in GA.grid([0.004, 0.005, 0.006, 0.008], [35, 40, 45, 50], [8.5, 9.0, 10.3, 11.0], [55, 60, 65, 70], n=200):
    b = 2 * a * vm_
    c0 = Kmin + a * vm_ ** 2
    d = 2 * a * v0 - b
    g1 = [f'$v = {dm(vm_)}$ km/h', f'$v = {r(b / a, 2)}$ km/h', f'$v = {r(c0 / b, 1)}$ km/h']
    g2 = [f'$\\approx {r(d, 3)}$ L/100 km pro km/h', f'$\\approx {r(a * v0 ** 2 - b * v0 + c0, 2)}$ L/100 km pro km/h', f'$\\approx {r(a * v0, 3)}$ L/100 km pro km/h']
    if not far([vm_, b / a, c0 / b], 0.1):
        continue
    addgap(V, g1, g2, a=dm(a), b=dm(round(b, 3)), c=dm(round(c0, 2)), v0=v0)
GA.gap('kraftstoffverbrauch-minimum-momentane-rate', 'B_176', 'Kraftstoffverbrauch', 2, 3, ['ableitung', 'extremstelle', 'aenderungsrate'], V, 26, 'Kraftstoffverbrauch', ['A4 4.4', 'A4 4.2'],
       f'''Der Kraftstoffverbrauch eines Kleinlastwagens lässt sich im Intervall $[30; 75]$ näherungsweise durch $K(v) = [[o.a]] \\cdot v^2 - [[o.b]] \\cdot v + [[o.c]]$ beschreiben ($v$ … Geschwindigkeit in km/h, $K(v)$ … Kraftstoffverbrauch in L/100 km).

{GAPTXT}

Der Kraftstoffverbrauch ist bei **(1)** minimal; die momentane Änderungsrate des Kraftstoffverbrauchs bei $[[o.v0]]$ km/h beträgt **(2)**.''',
       'Minimum: $K\'(v) = 0$. Die momentane Änderungsrate ist $K\'([[o.v0]])$.',
       '(1) $K\'(v) = 2 \\cdot [[o.a]] \\cdot v - [[o.b]] = 0$: [[o.g1a]]; (2) $K\'([[o.v0]])$: [[o.g2a]]', calc=True)

V = []
for a, b in GA.grid([-6.25e-5, -5e-5, -8e-5, -4e-5, -1e-4, -1.2e-4, -7.5e-5], [9.375e-3, 7.5e-3, 6e-3, 1.2e-2, 4.8e-3, 3.6e-3, 2.4e-3], n=49):
    xw = -b / (3 * a)
    opts = [xw, -b / (2 * a), -b / (6 * a), -2 * b / (3 * a)]
    if max(opts) > 100 or not far(opts, 0.08):
        continue
    addmc(V, [f'$x \\approx {r(x, 1)}$ mm' for x in opts], a=sci(a), b=sci(b))
GA.mc('rollladen-nut-maximale-steigung', 'B_013', 'Rollladen', 2, 3, ['wendepunkt', 'ableitung'], V, 25, 'Rollladen', ['A4 4.4'],
      '''Der innere Kantenverlauf einer Nut kann näherungsweise durch $g(x) = [[o.a]] \\cdot x^3 + [[o.b]] \\cdot x^2 + 8{,}75 \\cdot 10^{-2} \\cdot x$ beschrieben werden ($0 \\le x \\le 100$, $x$ und $g(x)$ in mm).

Kreuzen Sie die Stelle an, an der der Graph von $g$ die maximale Steigung hat.''',
      'Die Steigung $g\'$ ist maximal, wo $g\'\'(x) = 0$ gilt (Wendestelle von $g$).',
      '$g\'\'(x) = 6 a x + 2 b = 0 \\Rightarrow x = -\\frac{b}{3a}$: [[o.A]]', calc=True)

# ================================================================ Bewegung (Teil B, HTL)
GB = Gen('Bewegungsaufgaben', fmt='BHS_TEIL_B', grade=12, seed=12602)
R = GB.R
V = []
for v1, v2, t1, t2 in GB.grid([10, 12, 14, 16], [18, 20, 22, 24], [5, 6, 7, 8], [11, 12, 13, 14], n=200):
    if v2 <= v1:
        continue
    s = v1 * t1 + (v1 + v2) / 2 * (t2 - t1) + v2 * (20 - t2)
    acc = (v2 - v1) / (t2 - t1)
    g1 = [f'${r(s, 1)}$ m', f'${r(v1 * t2 + v2 * (20 - t2), 1)}$ m', f'${r((v1 + v2) / 2 * 20, 1)}$ m']
    g2 = [f'$\\approx {r(acc, 2)}$ m/s²', f'$\\approx {r(v2 / t2, 2)}$ m/s²', f'$\\approx {r((v2 - v1) / 20, 2)}$ m/s²']
    if not far([s, v1 * t2 + v2 * (20 - t2), (v1 + v2) / 2 * 20], 0.02):
        continue
    addgap(V, g1, g2, v1=v1, v2=v2, t1=t1, t2=t2)
GB.gap('linienbus-weg-beschleunigung', 'B_070', 'Linienbus', 2, 3, ['bewegung', 'integral', 'beschleunigung'], V, 45, 'Linienbus', C_INT + C_DIFF,
       f'''Ein Bus fährt zunächst $[[o.t1]]$ s lang mit der konstanten Geschwindigkeit $[[o.v1]]$ m/s. Danach nimmt seine Geschwindigkeit linear zu und erreicht zum Zeitpunkt $t = [[o.t2]]$ s den Wert $[[o.v2]]$ m/s. Mit dieser Geschwindigkeit fährt er bis $t = 20$ s weiter.

{GAPTXT}

In den ersten $20$ s legt der Bus **(1)** zurück; im mittleren Abschnitt beträgt seine Beschleunigung **(2)**.''',
       'Weg $=$ Fläche unter dem Geschwindigkeit-Zeit-Graphen (Rechteck, Trapez, Rechteck). Beschleunigung $=$ Steigung im Geschwindigkeit-Zeit-Diagramm.',
       '(1) $[[o.v1]] \\cdot [[o.t1]] + \\frac{[[o.v1]] + [[o.v2]]}{2} \\cdot ([[o.t2]] - [[o.t1]]) + [[o.v2]] \\cdot (20 - [[o.t2]])$: [[o.g1a]]; (2) $\\frac{[[o.v2]] - [[o.v1]]}{[[o.t2]] - [[o.t1]]}$: [[o.g2a]]', calc=True)

V = []
for v1, v2, t1, t2 in GB.grid([10, 12, 14, 16], [18, 20, 22, 24], [5, 6, 7, 8], [11, 12, 13, 14], n=120):
    true = [f'$v({t1}) = {v1}$', f'$v({t2}) = {v2}$', f"$v'({t1}) = 0$", f"$v'({t2}) = 0$"]
    false = [f"$v''({t1}) = 0$", f'$v({t1}) = 0$', f"$v'({t2}) = {v2}$", f"$v'({t1}) = {r((v2 - v1) / (t2 - t1), 2)}$", f'$v(0) = {v1}$', f"$v''({t2}) = 0$"]
    add2(V, R, true, false, v1=v1, v2=v2, t1=t1, t2=t2)
GB.mc2('linienbus-polynom-bedingungen', 'B_070', 'Linienbus', 2, 3, ['bewegung', 'umkehraufgabe', 'polynomfunktion'], V, 45, 'Linienbus', C_DIFF,
       '''Bei einem anderen Bus soll der Geschwindigkeitsverlauf zwischen $P_1 = ([[o.t1]] \\mid [[o.v1]])$ und $P_2 = ([[o.t2]] \\mid [[o.v2]])$ durch eine Funktion $v$ mit $v(t) = a \\cdot t^3 + b \\cdot t^2 + c \\cdot t + d$ angenähert werden ($t$ in s, $v(t)$ in m/s). Der Graph verläuft durch $P_1$ und $P_2$; zu den Zeitpunkten $t = [[o.t1]]$ s und $t = [[o.t2]]$ s ist die Beschleunigung null.

Kreuzen Sie die beiden Bedingungen an, die zur Bestimmung der Koeffizienten verwendet werden.''',
       'Durch einen Punkt: Funktionswert. Beschleunigung null: $v\'(t) = 0$ (die Beschleunigung ist die Ableitung der Geschwindigkeit).',
       'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=False)
merge('BHS_TEIL_B', ['linienbus-weg-beschleunigung', 'linienbus-polynom-bedingungen'])

# ================================================================ Bogenlänge, Integral, Rotationsvolumen (Teil B, HTL)
GI = Gen('Integral', fmt='BHS_TEIL_B', grade=12, seed=12603)
V = []
for xc, xb, hb in GI.grid([6, 7, 8, 9, 10], [2, 2.5, 3], [5, 6, 7, 8], n=60):
    a = hb / (xb * (xb - xc) ** 2)
    h = lambda x: a * x * (x - xc) ** 2
    dh = lambda x: a * ((x - xc) ** 2 + 2 * x * (x - xc))
    L = simpson(lambda x: math.sqrt(1 + dh(x) ** 2), 0, xc)
    A = simpson(h, 0, xc)
    I2 = simpson(lambda x: 1 + dh(x) ** 2, 0, xc)
    opts = [L, A, I2, xc + 2 * hb]
    if not far(opts, 0.06):
        continue
    addmc(V, [f'$\\approx {r(x, 2)}$ m' for x in opts], xc=xc, xb=dm(xb), hb=hb, a=dm(round(a, 5)))
GI.mc('drohne-flugbahn-bogenlaenge', 'B_362', 'Drohnen', 3, 5, ['bogenlaenge', 'integral', 'polynomfunktion'], V, 4, 'Drohnen', C_INT,
      '''Die Flugbahn einer Drohne wird durch eine Polynomfunktion $h$ dritten Grades beschrieben ($x$ … horizontale Entfernung vom Startpunkt $A = (0 \\mid 0)$ in m, $h(x)$ … Höhe in m). Die Flugbahn verläuft durch $B = ([[o.xb]] \\mid [[o.hb]])$ und hat im Punkt $C = ([[o.xc]] \\mid 0)$ ein Minimum. Daraus erhält man $h(x) = [[o.a]] \\cdot x \\cdot (x - [[o.xc]])^2$.

Kreuzen Sie die Länge der Flugbahn zwischen $A$ und $C$ an.''',
      'Bogenlänge: $s = \\int_0^{[[o.xc]]} \\sqrt{1 + (h\'(x))^2} \\, \\mathrm{d}x$ (mit Technologie berechnen).',
      '$s = \\int_0^{[[o.xc]]} \\sqrt{1 + (h\'(x))^2} \\, \\mathrm{d}x$: [[o.A]]', calc=True)

V = []
for c0, yp, p in GI.grid([9, 10, 11, 12], [5, 6, 7, 8], [18, 20, 21, 24], n=64):
    a = (c0 - yp) / p ** 4
    b = -2 * (c0 - yp) / p ** 2
    I = a * p ** 5 / 5 + b * p ** 3 / 3 + c0 * p
    opts = [4 * I, 2 * I, 4 * c0 * p]
    if not far(opts, 0.04):
        continue
    fr = lambda q: f'\\frac{{{q.numerator}}}{{{q.denominator}}}'
    g1 = [f'$b = -{fr(Fraction(2 * (c0 - yp), p * p))}$', f'$b = {fr(Fraction(2 * (c0 - yp), p * p))}$', f'$b = -{fr(Fraction(c0 - yp, p * p))}$']
    g2 = [f'$\\approx {r(x, 1)}$ cm²' for x in opts[:3]]
    addgap(V, g1, g2, c0=c0, yp=yp, p=p, w=2 * p)
GI.gap('hochstuhl-lehne-polynom-flaeche', 'B_476', 'Hochstuhl für Kinder', 3, 5, ['integral', 'umkehraufgabe', 'flaeche'], V, 46, 'Hochstuhl für Kinder', C_INT + ['B-BAFEP 4.1'],
       f'''Die Rückenlehne eines Hochstuhls ist $[[o.w]]$ cm breit und symmetrisch zur senkrechten Achse. Die obere Begrenzungslinie wird durch $f(x) = a \\cdot x^4 + b \\cdot x^2 + c$ beschrieben ($x$, $f(x)$ in cm). Sie verläuft durch $Q = (0 \\mid [[o.c0]])$ und $P = ([[o.p]] \\mid [[o.yp]])$; in $P$ ist die Tangente waagrecht. Die untere Begrenzungslinie entsteht durch Spiegelung des Graphen von $f$ an der $x$-Achse.

{GAPTXT}

Für den Koeffizienten gilt **(1)**; der Flächeninhalt der Rückenlehne beträgt **(2)**.''',
       'Bedingungen: $f(0) = [[o.c0]]$, $f([[o.p]]) = [[o.yp]]$, $f\'([[o.p]]) = 0$. Fläche: oberer Teil $\\int_{-[[o.p]]}^{[[o.p]]} f(x) \\, \\mathrm{d}x$, wegen der Spiegelung verdoppeln.',
       '(1) aus $4 a p^3 + 2 b p = 0$ folgt $b = -2 a p^2$, mit $f(p) = [[o.yp]]$: [[o.g1a]]; (2) $2 \\cdot \\int_{-[[o.p]]}^{[[o.p]]} f(x) \\, \\mathrm{d}x$: [[o.g2a]]', calc=True)

GR = Gen('Rotationsvolumen', fmt='BHS_TEIL_B', grade=12, seed=12604)
V = []
for p, q, s in GR.grid([0.1, 0.08, 0.12, 0.15], [0.35, 0.3, 0.4, 0.45], [0.85, 0.8, 0.9, 0.75], n=64):
    xN = (1 / s - q) / p
    if xN <= 0.5:
        continue
    f = lambda x: 1 / (p * x + q) - s
    Vr = PI * simpson(lambda x: f(x) ** 2, 0, xN)
    A = simpson(f, 0, xN)
    opts = [Vr, A, PI * A, PI * A ** 2]
    if not far(opts, 0.08):
        continue
    addmc(V, [f'$\\approx {r(x, 2)}$ VE' for x in opts], p=dm(p), q=dm(q), s=dm(s), xN=r(xN, 3))
GR.mc('hydraulikzylinder-rotationsvolumen', 'B_287', 'Hydraulik', 2, 4, ['rotationskoerper', 'integral'], V, 3, 'Hydraulik', C_INT,
      '''Für die Modellierung eines Gehäuses eines Hydraulikzylinders wird die Funktion $f$ mit $f(x) = \\frac{1}{[[o.p]] \\cdot x + [[o.q]]} - [[o.s]]$ verwendet ($x$, $f(x)$ in Längeneinheiten). Rotiert der Graph von $f$ im Intervall $[0; x_N]$ um die $x$-Achse, erhält man das Gehäuse; dabei ist $x_N \\approx [[o.xN]]$ die Nullstelle von $f$.

Kreuzen Sie das Volumen des Gehäuses an (VE … Volumeneinheiten).''',
      'Rotation um die $x$-Achse: $V = \\pi \\cdot \\int_0^{x_N} (f(x))^2 \\, \\mathrm{d}x$.',
      '$V = \\pi \\cdot \\int_0^{x_N} (f(x))^2 \\, \\mathrm{d}x$: [[o.A]]', calc=True)

V = []
for k, c, (ub, ubt) in GR.grid([0.5, 0.4, 0.3, 0.6], [1, 1.2, 0.8, 1.5], [(1.5 * PI, '\\frac{3\\pi}{2}'), (PI, '\\pi'), (2 * PI, '2\\pi')], n=48):
    if k >= c:
        continue
    f = lambda x: -k * math.sin(x) + c
    Vr = PI * simpson(lambda x: f(x) ** 2, 0, ub)
    A = simpson(f, 0, ub)
    opts = [Vr, A, PI * A, 2 * PI * A]
    if not far(opts, 0.05):
        continue
    addmc(V, [f'$\\approx {r(x, 2)}$ VE' for x in opts], k=dm(k), c=dm(c), ubt=ubt)
GR.mc('schachfigur-sinus-rotationsvolumen', 'B_057', 'Schachfigur', 2, 4, ['rotationskoerper', 'integral', 'winkelfunktion'], V, 11, 'Schachfigur', C_INT,
      '''Eine Schachfigur entsteht durch Rotation des Graphen von $f$ mit $f(x) = -[[o.k]] \\cdot \\sin(x) + [[o.c]]$, $0 \\le x \\le [[o.ubt]]$, um die $x$-Achse.

Kreuzen Sie das Volumen der Schachfigur an (VE … Volumeneinheiten).''',
      '$V = \\pi \\cdot \\int_0^{[[o.ubt]]} (f(x))^2 \\, \\mathrm{d}x$ – zuerst quadrieren, dann integrieren.',
      '$V = \\pi \\cdot \\int_0^{[[o.ubt]]} (-[[o.k]] \\cdot \\sin(x) + [[o.c]])^2 \\, \\mathrm{d}x$: [[o.A]]', calc=True)

V = []
for A, Rr in GR.grid([4, 5, 6, 7.5, 8, 9, 12], [1.2, 1.5, 2, 2.5, 3, 0.8], n=42):
    addmc(V, [f'$V \\approx {r(2 * PI * Rr * A, 1)}$ cm³', f'$V \\approx {r(PI * Rr * A, 1)}$ cm³', f'$V \\approx {r(PI * Rr ** 2 * A, 1)}$ cm³', f'$V \\approx {r(2 * PI * Rr * A ** 2, 1)}$ cm³'],
          A0=dm(A), Rr=dm(Rr))
GR.mc('guldin-regel-volumen', 'B_057', 'Schachfigur', 2, 3, ['rotationskoerper', 'integral'], V, 11, 'Schachfigur', C_INT,
      '''Zur Berechnung des Volumens $V$ eines Rotationskörpers kann die zweite Guldin'sche Regel $V = A \\cdot 2\\pi \\cdot R$ verwendet werden ($A$ … Flächeninhalt der erzeugenden Fläche, $R$ … Normalabstand des Schwerpunkts dieser Fläche von der Rotationsachse). Für die Rotation um die $x$-Achse gilt $R = \\frac{1}{2A} \\cdot \\int_{x_1}^{x_2} f^2(x) \\, \\mathrm{d}x$.

Für eine andere Figur ist $A = [[o.A0]]$ cm² und $R = [[o.Rr]]$ cm. Kreuzen Sie das Volumen an.''',
      'Setzt man $R$ in $V = A \\cdot 2\\pi \\cdot R$ ein, erhält man $V = \\pi \\cdot \\int f^2(x) \\, \\mathrm{d}x$ – die bekannte Volumenformel.',
      '$V = [[o.A0]] \\cdot 2\\pi \\cdot [[o.Rr]]$: [[o.A]]', calc=True)
merge('BHS_TEIL_B', ['schachfigur-sinus-rotationsvolumen', 'guldin-regel-volumen'])

V = []
for r0, rL, L in GR.grid([4, 5, 6, 3], [0.5, 1, 1.5, 0.8], [20, 25, 30, 40], n=64):
    a = r0 ** 2
    b = (r0 ** 2 - rL ** 2) / L
    Vr = PI * L * (r0 ** 2 + rL ** 2) / 2
    g1 = [f'$a = {dm(a)}$ und $b = {r(b, 4)}$', f'$a = {dm(r0)}$ und $b = {r((r0 - rL) / L, 4)}$', f'$a = {dm(a)}$ und $b = {r((r0 - rL) / L, 4)}$']
    g2 = [f'$\\approx {r(Vr, 1)}$ mm³', f'$\\approx {r(PI * L * ((r0 + rL) / 2) ** 2, 1)}$ mm³', f'$\\approx {r(PI * r0 ** 2 * L, 1)}$ mm³']
    if not far([Vr, PI * L * ((r0 + rL) / 2) ** 2, PI * r0 ** 2 * L], 0.05):
        continue
    addgap(V, g1, g2, r0=dm(r0), rL=dm(rL), L=L)
GR.gap('venturi-duese-parameter-volumen', 'B_111', 'Der Venturi-Effekt', 2, 4, ['rotationskoerper', 'integral', 'wurzelfunktion'], V, 12, 'Der Venturi-Effekt', C_INT,
       f'''Bei einer Düse ist der Innenradius am linken Rand $r_0 = [[o.r0]]$ mm, an der Austrittsöffnung (rechts) $r_L = [[o.rL]]$ mm; die Düse ist $L = [[o.L]]$ mm lang. Die Begrenzungslinie wird durch $f(x) = \\sqrt{{a - b \\cdot x}}$ mit $0 \\le x \\le [[o.L]]$ beschrieben; die Düse entsteht durch Rotation um die $x$-Achse.

{GAPTXT}

Für die Parameter gilt **(1)**; das Innenvolumen der Düse beträgt **(2)**.''',
       '$f(0) = r_0$ und $f(L) = r_L$ quadrieren. Volumen: $\\pi \\int_0^L (a - b x) \\, \\mathrm{d}x$.',
       '(1) $a = r_0^2$, $b = \\frac{r_0^2 - r_L^2}{L}$: [[o.g1a]]; (2) $\\pi \\cdot \\left(a L - \\frac{b L^2}{2}\\right)$: [[o.g2a]]', calc=True)

# ================================================================ Harmonische Schwingung (Teil B, HTL)
GT = Gen('Trigonometrische_Funktionen', fmt='BHS_TEIL_B', grade=12, seed=12605)
V = []
for Am, T in GT.grid([2, 3, 4, 5, 6, 8], [1, 2, 4, 0.5, 1.5, 3], n=36):
    w = 2 * PI / T
    wt = {1: '2\\pi', 2: '\\pi', 4: '\\frac{\\pi}{2}', 0.5: '4\\pi', 1.5: '\\frac{4\\pi}{3}', 3: '\\frac{2\\pi}{3}'}[T]
    g1 = [f'$v(t) = {Am} \\cdot {wt} \\cdot \\cos({wt} \\cdot t)$', f'$v(t) = {Am} \\cdot \\cos({wt} \\cdot t)$', f'$v(t) = -{Am} \\cdot {wt} \\cdot \\cos({wt} \\cdot t)$']
    g2 = [f'$\\approx {r(Am * w, 2)}$ cm/s', f'$\\approx {r(Am / T, 2)}$ cm/s', f'$\\approx {r(Am * w ** 2, 2)}$ cm/s']
    if not far([Am * w, Am / T, Am * w * w], 0.05):
        continue
    addgap(V, g1, g2, Am=Am, T=dm(T), T4=dm(T / 4), T2=dm(T / 2))
GT.gap('pendel-geschwindigkeit-maximal', 'B_053', 'Harmonische Schwingung', 2, 3, ['winkelfunktion', 'ableitung', 'schwingung'], V, 14, 'Harmonische Schwingung', ['B-HTL 4.2', 'B-HTL 3.3'],
       f'''Die Auslenkung eines harmonisch schwingenden Pendels wird durch $y(t) = A \\cdot \\sin(\\omega \\cdot t)$ mit $\\omega = \\frac{{2\\pi}}{{T}}$ beschrieben ($t$ in s, $y(t)$ in cm). Die Amplitude beträgt $A = [[o.Am]]$ cm, die Schwingungsdauer $T = [[o.T]]$ s.

{GAPTXT}

Für die Geschwindigkeit gilt **(1)**; den größten Betrag der Geschwindigkeit, nämlich **(2)**, hat das Pendel beim Durchgang durch die Ruhelage (z. B. bei $t = [[o.T2]]$ s).''',
       'Die Geschwindigkeit ist die Ableitung der Auslenkung (Kettenregel: innere Ableitung $\\omega$).',
       '(1) $v(t) = y\'(t) = A \\omega \\cos(\\omega t)$: [[o.g1a]]; (2) maximal $A \\cdot \\omega$: [[o.g2a]]', calc=True)

V = []
for Am, w, ph in GT.grid([2, 3, 1.5, 4], [2, 3, 1, 4], [0.5, 0.3, 0.8, 1.0, 0.2], n=80):
    k = Am * w * math.cos(ph)
    d = Am * math.sin(ph)
    lab = lambda kk, dd: f'$y(t) \\approx {r(kk, 3)} \\cdot t {sg(round(dd, 3))}$'
    addmc(V, [lab(k, d), lab(Am * math.cos(ph), d), lab(k, Am * math.cos(ph)), lab(Am * w * math.sin(ph), d)], Am=dm(Am), w=w, ph=dm(ph))
GT.mc('pendel-lineare-naeherung', 'B_053', 'Harmonische Schwingung', 2, 3, ['winkelfunktion', 'ableitung', 'tangente'], V, 14, 'Harmonische Schwingung', ['B-HTL 4.2'],
      '''Ein anderes harmonisch schwingendes Pendel hat die Auslenkung $y(t) = [[o.Am]] \\cdot \\sin([[o.w]] \\cdot t + [[o.ph]])$ ($t$ in s, $y(t)$ in cm, Phasenwinkel im Bogenmaß).

Kreuzen Sie die lineare Näherung der Auslenkung zum Zeitpunkt $t = 0$ s an (Parameter auf 3 Dezimalstellen gerundet).''',
      'Lineare Näherung $=$ Tangente an der Stelle $0$: $y(t) \\approx y\'(0) \\cdot t + y(0)$.',
      '$y(0) = [[o.Am]] \\cdot \\sin([[o.ph]])$, $y\'(0) = [[o.Am]] \\cdot [[o.w]] \\cdot \\cos([[o.ph]])$: [[o.A]]', calc=True)
merge('BHS_TEIL_B', ['pendel-geschwindigkeit-maximal', 'pendel-lineare-naeherung'])

# ================================================================ Potenzfunktionen (Teil-A-Kompetenz)
GP = Gen('Potenzfunktionenen', fmt='BHS_TEIL_A', grade=10, seed=12606)
FAC = [(2, 'verdoppelt', '4'), (3, 'verdreifacht', '9'), (0.5, 'halbiert', '\\frac{1}{4}'), (4, 'vervierfacht', '16'), (1.5, 'um $50\\,\\%$ vergrößert', '2{,}25')]
V = []
for B, (q, qt, q2) in GP.grid([30, 35, 40, 45, 50, 55, 60, 70, 80], FAC, n=45):
    v = B * B / 1000
    g1 = [f'$V = \\frac{{BHD^2}}{{1000}}$, also rund ${r(v, 2)}$ m³', f'$V = \\frac{{2 \\cdot BHD}}{{1000}}$, also rund ${r(2 * B / 1000, 2)}$ m³', f'$V = \\frac{{BHD^3}}{{1000}}$, also rund ${r(B ** 3 / 1000, 1)}$ m³']
    g2 = [f'mit ${q2}$ multipliziert', f'mit ${dm(q)}$ multipliziert', f'mit ${dm(q ** 3)}$ multipliziert']
    addgap(V, g1, g2, B=B, qt=qt)
GP.gap('baumvolumen-brusthoehendurchmesser', 'B_310', 'Volumen eines Baumes', 1, 2, ['potenzfunktion', 'formel'], V, 14, 'Volumen eines Baumes', ['A3 3.3', 'A2 2.6'],
       f'''Näherungsweise kann das Volumen eines stehenden Baums so ermittelt werden: „Man misst den Brusthöhendurchmesser in cm, multipliziert diese Zahl mit sich selbst und teilt das Ergebnis durch $1\\,000$. Die Maßzahl des Ergebnisses ist die Maßzahl des Volumens in m³.“

{GAPTXT}

Für einen Baum mit $BHD = [[o.B]]$ cm gilt **(1)**; wird der Brusthöhendurchmesser [[o.qt]], so wird das Volumen **(2)**.''',
       '„mit sich selbst multiplizieren“ bedeutet quadrieren. Bei einer Potenzfunktion $V = c \\cdot BHD^2$ wirkt ein Faktor quadratisch.',
       '(1) [[o.g1a]]; (2) $(q \\cdot BHD)^2 = q^2 \\cdot BHD^2$: [[o.g2a]]', calc=True)

V = []
for kk, f, (q, qt) in GP.grid([300, 400, 500, 600, 800], [0.5, 0.8, 1.2, 1.5, 2, 2.5], [(2, 'verdoppelt'), (4, 'vervierfacht'), (0.5, 'halbiert'), (9, 'verneunfacht')], n=120):
    m = kk / (4 * PI ** 2 * f ** 2)
    g1 = [f'$m \\approx {r(m, 2)}$ kg', f'$m \\approx {r(kk / (2 * PI * f) ** 1, 2)}$ kg', f'$m \\approx {r(kk * f ** 2 / (4 * PI ** 2), 2)}$ kg']
    sq = {2: '\\sqrt{2}', 4: '2', 0.5: '\\frac{1}{\\sqrt{2}}', 9: '3'}[q]
    wq = {2: '2', 4: '4', 0.5: '\\frac{1}{2}', 9: '9'}[q]
    iq = {2: '\\frac{1}{\\sqrt{2}}', 4: '\\frac{1}{2}', 0.5: '\\sqrt{2}', 9: '\\frac{1}{3}'}[q]
    if not far([m, kk / (2 * PI * f), kk * f * f / (4 * PI ** 2)], 0.1):
        continue
    addgap(V, g1, [f'mit ${sq}$ multipliziert', f'mit ${wq}$ multipliziert', f'mit ${iq}$ multipliziert'], kk=kk, f=dm(f), qt=qt)
GP.gap('skylab-federpendel-masse-frequenz', 'B_063', 'Skylab', 2, 3, ['potenzfunktion', 'formel', 'wurzel'], V, 14, 'Skylab', ['A3 3.3', 'A2 2.6'],
       f'''Im Weltraum kann die Masse eines Objekts mit einem Federpendel bestimmt werden. Es gilt $T = \\frac{{1}}{{f}}$ und $T = 2\\pi \\cdot \\sqrt{{\\frac{{m}}{{k}}}}$ ($T$ … Schwingungsdauer in s, $f$ … Frequenz in Hz, $m$ … Masse in kg, $k$ … Federkonstante in N/m).

{GAPTXT}

Bei $k = [[o.kk]]$ N/m und $f = [[o.f]]$ Hz gilt **(1)**; wird bei gleicher Masse die Federkonstante [[o.qt]], so wird die Frequenz **(2)**.''',
       'Beide Formeln gleichsetzen: $\\frac{1}{f} = 2\\pi \\sqrt{\\frac{m}{k}}$, nach $m$ bzw. $f$ umformen.',
       '(1) $m = \\frac{k}{4\\pi^2 f^2}$: [[o.g1a]]; (2) $f = \\frac{1}{2\\pi} \\cdot \\sqrt{\\frac{k}{m}}$, also wirkt der Faktor unter der Wurzel: [[o.g2a]]', calc=True)

# ================================================================ Wachstum
GW = Gen('Wachstum_Zerfall', fmt='BHS_TEIL_A', grade=11, seed=12607)
V = []
for h, d, p in GW.grid([5.3, 4.2, 6.0, 3.5, 4.8], [1, 2, 3], [5, 10, 2, 1], n=60):
    x = h * math.log(p / 100) / math.log(0.5)
    n = math.ceil(x / d - 1e-9)
    g1 = [f'$I(x) = 100 \\cdot 0{{,}}5^{{\\frac{{x}}{{{dm(h)}}}}}$', f'$I(x) = 100 \\cdot 0{{,}}5^{{{dm(h)} \\cdot x}}$', f'$I(x) = 100 - \\frac{{50}}{{{dm(h)}}} \\cdot x$']
    g2 = [f'${m}$ Platten' for m in (n, n + 1, n - 1 if n > 1 else n + 2)]
    addgap(V, g1, g2, h=dm(h), d=d, p=p)
GW.gap('cobalt60-aluminium-halbwertsdicke', 'B_076', 'Cobalt-60', 2, 3, ['exponentialfunktion', 'halbwertszeit', 'logarithmus'], V, 25, 'Cobalt-60', ['A3 3.5', 'A2 2.10'],
       f'''Beim Durchdringen von Aluminium wird die Strahlungsintensität einer Strahlenquelle pro $[[o.h]]$ cm Dicke der Aluminiumschicht jeweils um die Hälfte abgeschwächt ($x$ … Dicke der Schicht in cm, $I(x)$ … Intensität in Prozent der Ausgangsintensität).

{GAPTXT}

Für die Intensität gilt **(1)**; um die Intensität auf höchstens $[[o.p]]\\,\\%$ zu reduzieren, benötigt man mindestens **(2)** mit je $[[o.d]]$ cm Dicke.''',
       'Halbierung pro $[[o.h]]$ cm: Hochzahl $\\frac{x}{[[o.h]]}$. Danach $I(x) \\le [[o.p]]$ nach $x$ lösen und durch die Plattendicke dividieren (aufrunden).',
       '(1) [[o.g1a]]; (2) $x = [[o.h]] \\cdot \\frac{\\ln([[o.p]]/100)}{\\ln(0{,}5)}$, durch $[[o.d]]$ dividieren und aufrunden: [[o.g2a]]', calc=True)

GL = Gen('Wachstum_Zerfall_beschraenkt_logistisch', fmt='BHS_TEIL_B', grade=12, seed=12608)
V = []
for Gm, (z, nn), k, X in GL.grid([16000, 12000, 20000, 15000], [(11, 9), (3, 2), (5, 4), (7, 3), (2, 1)], [0.0363, 0.03, 0.045, 0.05], [0.75, 0.9], n=160):
    q = z / nn
    N0 = Gm / (1 + q)
    Xn = round(Gm * X / 100) * 100
    t = -math.log((Gm / Xn - 1) / q) / k
    g1 = [f'${th(round(x))}$ Wale' for x in (N0, Gm / q, Gm * q / (1 + q))]
    if Xn <= N0 or not far([N0, Gm / q, Gm * q / (1 + q)], 0.05):
        continue
    t2 = math.log(Xn / N0) / k
    t3 = -math.log(Gm / Xn - 1) / k
    if not far([t, t2, t3], 0.1) or t3 <= 0:
        continue
    g2 = [f'$\\approx {r(t, 1)}$ Jahren', f'$\\approx {r(t2, 1)}$ Jahren', f'$\\approx {r(t3, 1)}$ Jahren']
    addgap(V, g1, g2, Gm=th(Gm), z=z, nn=nn, k=dm(k), Xn=th(Xn))
GL.gap('groenlandwale-logistisch-anfang-zeit', 'B_195', 'Grönlandwale', 2, 4, ['logistisches-wachstum'], V, 9, 'Grönlandwale', C_WACHS,
       f'''Für das Wachstum einer Wal-Population gilt unter gleichbleibenden Bedingungen $N(t) = \\frac{{[[o.Gm]]}}{{1 + \\frac{{[[o.z]]}}{{[[o.nn]]}} \\cdot \\mathrm{{e}}^{{-[[o.k]] \\cdot t}}}}$ ($t$ … Zeit in Jahren, $N(t)$ … Anzahl der Wale).

{GAPTXT}

Zu Beginn ($t = 0$) umfasst die Population **(1)**; die Anzahl von $[[o.Xn]]$ Walen wird nach **(2)** erreicht.''',
       '$N(0)$: $\\mathrm{e}^0 = 1$ einsetzen. Für (2) die Gleichung $N(t) = [[o.Xn]]$ nach $t$ lösen.',
       '(1) $N(0) = \\frac{[[o.Gm]]}{1 + [[o.z]]/[[o.nn]]}$: [[o.g1a]]; (2) $\\frac{[[o.z]]}{[[o.nn]]} \\cdot \\mathrm{e}^{-[[o.k]] t} = \\frac{[[o.Gm]]}{[[o.Xn]]} - 1$ logarithmieren: [[o.g2a]]', calc=True)

V = []
for y0, y5, Gm, t in GL.grid([140, 120, 160, 100, 150], [244, 220, 260, 200, 230], [1000, 800, 1200], [15, 20, 25], n=200):
    c = Gm - y0
    qq = (Gm - y5) / c
    yb = Gm - c * qq ** (t / 5)
    ye = y0 * (y5 / y0) ** (t / 5)
    yl = y0 + (y5 - y0) / 5 * t
    yw = Gm - Gm * ((Gm - y5) / Gm) ** (t / 5)
    opts = [yb, ye, yl, yw]
    if not far(opts, 0.04):
        continue
    addmc(V, [f'$\\approx {r(x, 0)}$ Tiere' for x in opts], y0=y0, y5=y5, Gm=Gm, t=t)
GL.mc('grosstrappen-beschraenktes-wachstum', 'B_131', 'Großtrappen', 2, 4, ['beschraenktes-wachstum'], V, 9, 'Großtrappen', C_WACHS,
      '''Zu Beginn eines Beobachtungszeitraums wurden $[[o.y0]]$ Großtrappen gezählt, $5$ Jahre später $[[o.y5]]$. Man nimmt beschränktes Wachstum mit der Obergrenze $G = [[o.Gm]]$ an: $y(t) = G - c \\cdot \\mathrm{e}^{\\lambda \\cdot t}$ ($t$ … Zeit in Jahren, $y(t)$ … Anzahl der Tiere, $c$ … Anzahl der Tiere, um die der Anfangsbestand bis zur Obergrenze zunehmen kann).

Kreuzen Sie den Bestand nach $[[o.t]]$ Jahren nach diesem Modell an.''',
      '$c = G - y(0)$; $\\lambda$ aus $y(5) = [[o.y5]]$ berechnen, dann $y([[o.t]])$.',
      '$c = [[o.Gm]] - [[o.y0]]$, $\\mathrm{e}^{5\\lambda} = \\frac{[[o.Gm]] - [[o.y5]]}{c}$: [[o.A]]', calc=True)
