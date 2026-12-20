"""SRDP Differentialrechnung (BHS Teil A), ★-Aufgaben S. 22–29."""
import sys, math, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Differentialrechnung'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=5353)
bc.init(G)
C1, C2 = ['A4 1.1'], ['A4 1.2']
TAGS = ['differentialrechnung']
E = math.exp


def e(x, d=6):
    return f'{round(x, d):g}'


def frac(q):
    q = Fr(q).limit_denominator(100000)
    return str(q.numerator) if q.denominator == 1 else f'\\frac{{{q.numerator}}}{{{q.denominator}}}'


def argmax(f, a, b, n=4000):
    best = max(range(n + 1), key=lambda i: f(a + (b - a) * i / n))
    return a + (b - a) * best / n


# ---------------------------------------------------------------- Koffein a) (Lückentext)
V = []
for k, Km in grid([1.4, 1.5, 1.6, 1.75, 1.8, 2, 2.2, 2.4, 2.5], [3.5, 4, 4.5, 5, 5.5], n=300):
    c = Km * k * math.e
    tmax = 1 / k
    I = round(1.4 / k, 1)
    if not tmax < I < 2 / k:
        continue
    mins = round(60 * tmax)
    addgap(V, [f'bei rund ${mins}$ min ein Maximum', f'bei rund ${round(100 * tmax)}$ min ein Maximum', f'bei rund ${round(120 * tmax)}$ min ein Maximum'],
           ['Steigung', 'Krümmung', 'Funktionswerte'],
           I=dm(I), Km=dm(Km), fx=f'{e(c, 4)}x\\cdot e^{{-{e(k)}x}}', xm=3, ym=math.ceil(Km + 1))
G.gap('koffein-maximum-steigung', 'ms_koffein-a', 'Koffein', 2, 3, TAGS + ['extremstelle', 'graph'], V, 22, 'Koffein', C2,
      f'''Lea trinkt eine Tasse Kaffee. Die Funktion $K$ beschreibt modellhaft die Konzentration $K(t)$ von Koffein in Leas Blut in Abhängigkeit von der Zeit $t$ nach dem Trinken ($t$ in h, $K(t)$ in mg/L). Ihr Graph ist in der nachstehenden Abbildung dargestellt; die höchste Konzentration beträgt rund $[[o.Km]]$ mg/L.

{GAPTXT}

Die Funktion $K$ hat im Intervall $(0;\\ [[o.I]])$ **(1)**, und in diesem Intervall ändert sich das Vorzeichen der **(2)**.''',
      'Lesen Sie die Stelle des Hochpunkts ab und rechnen Sie Stunden in Minuten um ($1$ h $= 60$ min).',
      'Am Hochpunkt hat $K$ eine Extremstelle (Maximum); dort wechselt die Steigung $K\'(t)$ ihr Vorzeichen von $+$ nach $-$.',
      figs=funcfig('Graph von K: steigt von 0 rasch zu einem Hochpunkt und fällt danach langsam ab.', [('fx', 'K')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Weltbevölkerung c) (1 aus 4)
V = []
for a, b, c in grid([3.5, 3.6, 3.7, 3.8, 3.9], [0.0001, 0.00012, 0.00008, 0.00015, 0.00009], [0.02, 0.018, 0.022, 0.025, 0.016], n=300):
    ts = c / (2 * b)
    M = a * E(c * c / (4 * b))
    if not 40 <= ts <= 160:
        continue
    y = 1970 + round(ts)
    y2 = 1970 + round(c / b)
    wrongM = a * E(c * ts)
    addmc(V, [f'rund ${r(M, 1)}$ Milliarden im Jahr ${y}$', f'rund ${r(M, 1)}$ Milliarden im Jahr ${y2}$',
              f'rund ${r(wrongM, 1)}$ Milliarden im Jahr ${y}$', f'rund ${r(a, 1)}$ Milliarden im Jahr ${y2}$'],
          a=dm(a), b=dm(b), c=dm(c))
G.mc('weltbevoelkerung-maximum-jahr', 'ms_weltbevoelkerung-c', 'Weltbevölkerung', 2, 4, TAGS + ['extremwert', 'exponentialfunktion'], V, 23, 'Weltbevölkerung', C2,
     '''In einem Modell wird die Entwicklung der Weltbevölkerung ab 1970 durch die Funktion $g$ beschrieben:

$g(t) = [[o.a]] \\cdot e^{-[[o.b]] \\cdot t^2 + [[o.c]] \\cdot t}$ ($t$ … Zeit ab 1970 in Jahren, $g(t)$ … Weltbevölkerung in Milliarden)

Gemäß diesem Modell nimmt die Weltbevölkerung zunächst zu und danach ab. Kreuzen Sie die zutreffende Angabe zum Maximum der Weltbevölkerung an.''',
     'Ableiten mit der Kettenregel: $g\'(t) = g(t) \\cdot (-2 \\cdot [[o.b]] \\cdot t + [[o.c]])$. Das Maximum liegt dort, wo der Exponent die Ableitung null hat.',
     'Aus $-2 \\cdot [[o.b]] \\cdot t + [[o.c]] = 0$ folgt die Stelle $t$; einsetzen liefert das Maximum: [[o.A]].', calc=True)

# ---------------------------------------------------------------- Schwimmbecken c) (1 aus 4)
V = []
for h, L in grid([2, 2.5, 3, 3.5, 4, 4.5, 5, 6], [4, 5, 6, 7, 8, 10], n=300):
    a, b = Fr(2) * Fr(h) / Fr(L) ** 3, Fr(3) * Fr(h) / Fr(L) ** 2
    addmc(V, [f'$x_1 = {r(L / 2, 2)}$ m', f'$x_1 = {r(L / 3, 2)}$ m', f'$x_1 = {r(2 * L / 3, 2)}$ m', f'$x_1 = {r(L, 2)}$ m'],
          a=frac(a), b=frac(b), h=dm(h), L=dm(L))
G.mc('schwimmbecken-rutsche-steilste-stelle', 'ms_schwimmbecken-c', 'Schwimmbecken', 2, 3, TAGS + ['wendestelle', 'steigung'], V, 23, 'Schwimmbecken', C2,
     '''Das seitliche Profil einer Wasserrutsche wird durch den Graphen der Funktion $f\\colon [0;\\ [[o.L]]] \\to \\mathbb{R}$ beschrieben:

$f(x) = [[o.a]] \\cdot x^3 - [[o.b]] \\cdot x^2 + [[o.h]]$ ($x$ in m, $f(x)$ in m)

Die Rutsche verläuft an der Stelle $x_1$ am steilsten bergab. Kreuzen Sie den zutreffenden Wert an.''',
     'Am steilsten ist die Rutsche dort, wo die Steigung $f\'$ extremal ist, also an der Nullstelle von $f\'\'$.',
     '$f\'\'(x) = 6 \\cdot [[o.a]] \\cdot x - 2 \\cdot [[o.b]] = 0$ liefert [[o.A]] (die Wendestelle).', calc=True)

# ---------------------------------------------------------------- Kinderfreundliches Restaurant c) (1 aus 4)
V = []
for h, L in grid([5, 6, 7, 8, 9, 6.5, 7.5], [12, 15, 16, 18, 20, 24, 25, 30], n=300):
    a, b = Fr(2) * Fr(str(h)) / Fr(L) ** 3, Fr(3) * Fr(str(h)) / Fr(L) ** 2
    addmc(V, [f'$M = ({r(L / 2, 2)} \\mid {r(h / 2, 2)})$', f'$M = ({r(L / 2, 2)} \\mid {r(h, 2)})$',
              f'$M = ({r(L / 3, 2)} \\mid {r(h * (1 - 3 / 9 + 2 / 27), 2)})$', f'$M = ({r(L, 2)} \\mid 0)$'],
          a=frac(a), b=frac(b), h=dm(h))
G.mc('restaurant-rutsche-steilster-punkt', 'ms_kinderrestaurant-c', 'Kinderfreundliches Restaurant', 2, 3, TAGS + ['wendepunkt'], V, 29, 'Kinderfreundliches Restaurant', C2,
     '''Über einem Teil einer Treppe eines Restaurants verläuft eine Rutsche. Ihr seitliches Profil wird näherungsweise durch den Graphen der Funktion $h$ beschrieben:

$h(x) = [[o.a]] \\cdot x^3 - [[o.b]] \\cdot x^2 + [[o.h]]$ ($x$ … horizontale Entfernung in dm, $h(x)$ … Höhe über dem Boden in dm)

Der Punkt, in dem die Rutsche am steilsten ist, wird mit $M$ bezeichnet. Kreuzen Sie die zutreffenden Koordinaten von $M$ an.''',
     'Der steilste Punkt ist der Wendepunkt: $h\'\'(x) = 0$.',
     '$h\'\'(x) = 6 \\cdot [[o.a]] \\cdot x - 2 \\cdot [[o.b]] = 0$; mit dem zugehörigen Funktionswert ergibt sich [[o.A]].', calc=True)

# ---------------------------------------------------------------- Fressverhalten von Furchenwalen b) (1 aus 4)
P0 = [-17, 204, -922.5, 1863]  # Koeffizienten von t^4, t^3, t^2, t
V = []
for k, T in grid([150, 160, 175, 180, 200, 225, 250], [5, 5.5, 6, 6.5, 7, 8], n=300):
    s = 6 / T  # Zeit strecken: t_neu = t_alt / s
    co = [P0[0] * s ** 4, P0[1] * s ** 3, P0[2] * s ** 2, P0[3] * s]
    co = [round(c, 3) for c in co]
    m = lambda t: (co[0] * t ** 4 + co[1] * t ** 3 + co[2] * t ** 2 + co[3] * t) / k
    tm = argmax(m, 0, T)
    M = m(tm)
    addmc(V, [f'rund ${r(M, 2)}$ m²', f"rund ${r(m(T / 4), 2)}$ m²", f'rund ${r(m(T), 2)}$ m²', f'rund ${r(M * k / 100, 2)}$ m²'],
          k=k, T=dm(T), c4=dm(-co[0]), c3=dm(co[1]), c2=dm(-co[2]), c1=dm(co[3]))
G.mc('furchenwale-maximale-maulöffnung'.replace('ö', 'oe'), 'ms_furchenwale-b', 'Fressverhalten von Furchenwalen', 2, 4, TAGS + ['extremwert', 'polynomfunktion'], V, 24, 'Fressverhalten von Furchenwalen', C2,
     '''Die Größe der Maulöffnung bei einem Beutestoß eines Furchenwals kann näherungsweise durch die Funktion $m$ beschrieben werden:

$m(t) = \\frac{1}{[[o.k]]} \\cdot \\left(-[[o.c4]] \\cdot t^4 + [[o.c3]] \\cdot t^3 - [[o.c2]] \\cdot t^2 + [[o.c1]] \\cdot t\\right)$ mit $0 \\le t \\le [[o.T]]$

$t$ … Zeit seit Beginn des Öffnens des Mauls in s, $m(t)$ … Größe der Maulöffnung in m²

Kreuzen Sie die maximale Größe der Maulöffnung an.''',
     'Bestimmen Sie mit Technologie die Stelle im Intervall, an der $m\'(t) = 0$ gilt und $m$ maximal ist.',
     'Das Maximum von $m$ im Intervall $[0;\\ [[o.T]]]$ beträgt [[o.A]].', calc=True)

# ---------------------------------------------------------------- Sauna a) (1 aus 4)
V = []
for T0, Tinf, k in grid([36.5, 36.6, 36.8, 37], [38.6, 38.8, 39, 39.2, 39.5], [0.08, 0.1, 0.12, 0.15, 0.09], n=300):
    d0 = (Tinf - T0) * k
    addmc(V, [f'positiv und streng monoton fallend; $f\'(0) \\approx {r(d0, 2)}$ °C/min',
              f'positiv und streng monoton steigend; $f\'(0) \\approx {r(d0, 2)}$ °C/min',
              f'positiv und streng monoton fallend; $f\'(0) \\approx {r(T0, 1)}$ °C/min',
              f'negativ und streng monoton fallend; $f\'(0) \\approx {r(-d0, 2)}$ °C/min'],
          fx=f'{e(Tinf)}-{e(Tinf - T0)}e^{{-{e(k)}x}}', T0=dm(T0), ym=math.ceil(Tinf + 0.5), y0=math.floor(T0 - 0.5))
G.mc('sauna-koerpertemperatur-ableitung', 'ms_sauna-a', 'Sauna', 1, 3, TAGS + ['ableitungsfunktion', 'graph'], V, 24, 'Sauna', C2,
     '''Der Graph der Funktion $f$ in der nachstehenden Abbildung zeigt die Körpertemperatur eines Saunagasts während eines Saunagangs ($t$ … Zeit seit Betreten der Sauna in min, $f(t)$ … Körpertemperatur in °C).

Kreuzen Sie die zutreffende Beschreibung der Ableitungsfunktion $f\'$ im Intervall $[0;\\ 16]$ an.''',
     '$f$ steigt, aber immer langsamer (negativ gekrümmt). Was folgt daraus für Vorzeichen und Monotonie von $f\'$?',
     '$f$ ist streng monoton steigend, also $f\' > 0$; $f$ ist negativ gekrümmt, also ist $f\'$ fallend. Die Anfangssteigung liest man aus dem Graphen ab: [[o.A]].',
     figs=funcfig('Steigender, negativ gekrümmter Graph der Körpertemperatur von 0 bis 16 Minuten.', [('fx', 'f')], ('0', '16'), ('o.y0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Papier d) (Lückentext)
V = []
for v, m, c0 in grid([20, 22, 24, 25, 26, 28], [2, 3, 4, 5], [55, 60, 62, 65, 68], n=300):
    a = (c0 - m) / v ** 2
    C = lambda t: a * (t - v) ** 2 + m
    d10 = abs(C(10) - C(0))
    addgap(V, [f'rund ${r(d10, 0)}$', f'rund ${r(C(10), 0)}$', f'rund ${r(abs(C(10) - C(0)) / 10, 1)}$'],
           ['eine steigende Gerade, die im Intervall $[0;\\ 20]$ nur negative Funktionswerte hat', 'eine fallende Gerade mit negativen Funktionswerten',
            'eine nach oben offene Parabel mit dem Scheitel auf der $t$-Achse'],
           fx=f'{e(a)}(x-{v})^2+{m}', ym=math.ceil(c0 / 10 + 1) * 10, c0=c0)
G.gap('papier-zellstoff-differenz-ableitungsgraph', 'ms_papier-d', 'Papier', 2, 3, TAGS + ['ableitungsfunktion', 'quadratische-funktion'], V, 25, 'Papier', C2,
      f'''Die weltweite Produktionsmenge von mit Chlor gebleichtem Zellstoff kann ab 1990 durch die quadratische Funktion $C$ modelliert werden ($t$ … Zeit ab 1990 in Jahren, $C(t)$ … Produktionsmenge in Millionen Tonnen pro Jahr). Der Graph von $C$ ist in der nachstehenden Abbildung dargestellt.

{GAPTXT}

Es gilt $|C(10) - C(0)| \\approx$ **(1)** Millionen Tonnen pro Jahr, und der Graph der Ableitungsfunktion $C\'$ ist **(2)**.''',
      'Lesen Sie $C(0)$ und $C(10)$ ab. Die Ableitung einer quadratischen Funktion ist linear; ihr Vorzeichen entspricht dem Steigen oder Fallen von $C$.',
      '$|C(10) - C(0)|$ ist die Differenz der abgelesenen Werte. $C$ fällt und ist positiv gekrümmt, daher ist $C\'$ eine steigende Gerade mit negativen Werten.',
      figs=funcfig('Fallender, positiv gekrümmter Parabelast der Produktionsmenge von t = 0 bis t = 20.', [('fx', 'C')], ('0', '20'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Feinstaub a) (Lückentext)
V = []
for a, b, c, t2, rate in grid([1.2, 1.4, 1.5, 1.6, 1.8], [10, 11, 12, 9.6], [42, 45, 47, 50], [3, 4], [-8, -10, -12], n=400):
    dq = (-a * t2 ** 2 + b * t2) / t2
    tt = (b - rate) / (2 * a)
    if not (0 < tt <= 8 and dq > 0):
        continue
    hh = 5 + tt
    H, M = int(hh), round((hh - int(hh)) * 60)
    if M == 60:
        H, M = H + 1, 0
    if M % 5:
        continue
    clock = lambda H, M: f'{H}:{M:02d} Uhr'
    hw = 5 + (b + rate) / (2 * a) if (b + rate) > 0 else 5 + tt / 2
    Hw, Mw = int(hw), round((hw - int(hw)) * 60) % 60
    addgap(V, [f'zwischen 5:00 Uhr und {5 + t2}:00 Uhr durchschnittlich um ${r(dq, 2)}$ µg/m³ pro Stunde zunimmt',
               f'um {5 + t2}:00 Uhr ${r(dq, 2)}$ µg/m³ beträgt',
               f'zwischen 5:00 Uhr und {5 + t2}:00 Uhr um ${r(dq, 2)}\\,\\%$ zunimmt'],
           [clock(H, M), clock(int(5 + tt / 2), round((5 + tt / 2 - int(5 + tt / 2)) * 60) % 60), clock(Hw, Mw)],
           a=dm(a), b=dm(b), c=c, t2=t2, dq=dm(round(dq, 2)), rate=rate)
G.gap('feinstaub-differenzenquotient-uhrzeit', 'ms_feinstaub-a', 'Feinstaub', 2, 4, TAGS + ['differenzenquotient', 'ableitung'], V, 26, 'Feinstaub', C1,
      f'''An einer Messstelle wurde an einem Tag von 5:00 Uhr bis 13:00 Uhr die Feinstaubbelastung gemessen. Die Funktion $f$ beschreibt sie näherungsweise:

$f(t) = -[[o.a]] \\cdot t^2 + [[o.b]] \\cdot t + [[o.c]]$ mit $0 \\le t \\le 8$ ($t$ … Zeit in h mit $t = 0$ für 5:00 Uhr, $f(t)$ … Feinstaubbelastung in µg/m³)

Für $t_1 = 0$ h und $t_2 = [[o.t2]]$ h gilt $\\frac{{f(t_2) - f(t_1)}}{{t_2 - t_1}} = [[o.dq]]$.

{GAPTXT}

Das Ergebnis bedeutet, dass die Feinstaubbelastung **(1)**, und es gilt $f\'(t) = [[o.rate]]$ um **(2)**.''',
      'Der Differenzenquotient ist eine mittlere Änderungsrate (Einheit: µg/m³ pro h). Für (2): $f\'(t) = -2 \\cdot [[o.a]] \\cdot t + [[o.b]]$ gleich $[[o.rate]]$ setzen.',
      'Mittlere Änderungsrate im Zeitraum von 5:00 Uhr bis $(5 + [[o.t2]])$ Uhr; aus $-2 \\cdot [[o.a]] \\cdot t + [[o.b]] = [[o.rate]]$ folgt $t$, das man zu 5:00 Uhr addiert.', calc=True)

# ---------------------------------------------------------------- Gartensauna c) (1 aus 4)
V = []
for x1, x2, x3, k in grid([0.6, 0.8, 1, 1.2], [2.6, 2.8, 3, 3.2, 3.4], [4.6, 4.8, 5, 5.2], [-0.08, -0.07, -0.09], n=300):
    s1, s2, s3 = x1 + x2 + x3, x1 * x2 + x1 * x3 + x2 * x3, x1 * x2 * x3
    c4, c3, c2, c1 = round(k / 4, 4), round(-k * s1 / 3, 4), round(k * s2 / 2, 4), round(-k * s3, 4)
    hp = lambda x: 4 * c4 * x ** 3 + 3 * c3 * x ** 2 + 2 * c2 * x + c1
    h2 = lambda x: 12 * c4 * x ** 2 + 6 * c3 * x + 2 * c2
    # Nullstelle von h' nahe x2 per Bisektion
    lo, hi = (x1 + x2) / 2, (x2 + x3) / 2
    if hp(lo) * hp(hi) > 0:
        continue
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if hp(lo) * hp(mid) > 0 else (lo, mid)
    xp = (lo + hi) / 2
    if h2(xp) <= 0:
        continue
    addmc(V, [f'$x_P \\approx {r(xp, 2)}$ m', f'$x_P \\approx {r(x1, 2)}$ m', f'$x_P \\approx {r(x3, 2)}$ m', f'$x_P \\approx {r((x1 + x3) / 2 + 0.4, 2)}$ m'],
          c4=dm(-c4), c3=dm(c3), c2=dm(-c2), c1=dm(c1))
G.mc('gartensauna-tiefpunkt-dach', 'ms_gartensauna-c', 'Gartensauna', 2, 4, TAGS + ['extremstelle', 'polynomfunktion'], V, 26, 'Gartensauna', C2,
     '''Die obere Begrenzungslinie des Daches einer Gartensauna wird durch den Graphen der Funktion $h$ beschrieben:

$h(x) = -[[o.c4]] \\cdot x^4 + [[o.c3]] \\cdot x^3 - [[o.c2]] \\cdot x^2 + [[o.c1]] \\cdot x + 1{,}54$ mit $0 \\le x \\le 6{,}2$

($x$ … horizontale Entfernung vom linken Dachrand in m, $h(x)$ … Höhe über dem Boden in m)

An der Stelle $x_P$ gilt $h\'(x_P) = 0$ und $h\'\'(x_P) > 0$. Kreuzen Sie den zutreffenden Wert an.''',
     '$h\'(x_P) = 0$ und $h\'\'(x_P) > 0$ beschreibt einen Tiefpunkt. Lösen Sie $h\'(x) = 0$ mit Technologie.',
     '$h\'(x) = 0$ hat drei Lösungen; an zwei davon ist $h\'\' < 0$ (Hochpunkte). Der Tiefpunkt liegt bei [[o.A]].', calc=True)

# ---------------------------------------------------------------- Straßenrad-WM b) (1 aus 4)
V = []
for b, A1, m1, A2, m2, w in grid([550, 580, 600, 620], [380, 420, 450, 480], [10, 11, 12, 13], [250, 300, 320], [22, 23, 24, 25], [6, 8, 10], n=400):
    h = lambda x: b + A1 * E(-(x - m1) ** 2 / w) + A2 * E(-(x - m2) ** 2 / w)
    xm = argmax(h, 5, 15)
    lo = min((h(17 + i / 100), 17 + i / 100) for i in range(0, 400))
    addmc(V, [f'$P \\approx ({r(xm, 0)} \\mid {r(round(h(xm), -1), 0)})$', f'$P \\approx ({r(m2, 0)} \\mid {r(round(h(m2), -1), 0)})$',
              f'$P \\approx ({r(lo[1], 0)} \\mid {r(round(lo[0], -1), 0)})$', f'$P \\approx ({r(m1 - math.sqrt(w / 2), 0)} \\mid {r(round(h(m1 - math.sqrt(w / 2)), -1), 0)})$'],
          fx=f'{b}+{A1}e^{{-\\frac{{(x-{m1})^2}}{{{w}}}}}+{A2}e^{{-\\frac{{(x-{m2})^2}}{{{w}}}}}', ym=math.ceil((b + A1) / 100 + 1) * 100)
G.mc('strassenrad-wm-hochpunkt', 'ms_strassenrad-wm-b', 'Straßenrad-WM', 1, 3, TAGS + ['extremstelle', 'graph'], V, 27, 'Straßenrad-WM', C2,
     '''Für einen Teilabschnitt eines Radrennens wird die Höhe über dem Meeresspiegel in Abhängigkeit vom zurückgelegten Weg $x$ durch die Funktion $h$ modelliert ($x$ in km, $h(x)$ in m, siehe Abbildung).

Im Intervall $[5;\\ 15]$ gibt es genau eine Stelle $x_1$ mit $h\'(x_1) = 0$ und $h\'\'(x_1) < 0$. Kreuzen Sie die zutreffenden (gerundeten) Koordinaten des Punktes $P = (x_1 \\mid h(x_1))$ an.''',
     '$h\'(x_1) = 0$ und $h\'\'(x_1) < 0$: Hochpunkt. Er muss im Intervall $[5;\\ 15]$ liegen.',
     'Gesucht ist der Hochpunkt im Intervall $[5;\\ 15]$: [[o.A]].',
     figs=funcfig('Höhenprofil mit zwei Bergen: ein höherer Gipfel zwischen 10 und 13 km, ein niedrigerer zwischen 22 und 25 km.', [('fx', 'h')], ('0', '32'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Windkraftanlagen a) (1 aus 5)
V = []
for Pm, (a, bb) in grid([2000, 2500, 3000, 3500, 4000], [(3, 11), (4, 12), (3, 13), (2, 12), (4, 14), (5, 13)], n=300):
    smax = 1.5 * Pm / (bb - a)
    mid = (a + bb) / 2
    vals = [round(smax, -1), round(Pm / (bb - a), -1), Pm, round(Pm / mid, -1), round(2 * smax, -1)]
    if len(set(vals)) < 5:
        continue
    V.append({'A': f'$\\approx {num(vals[0])}\\ \\frac{{\\text{{kW}}}}{{\\text{{m/s}}}}$', 'B': f'$\\approx {num(vals[1])}\\ \\frac{{\\text{{kW}}}}{{\\text{{m/s}}}}$',
              'C': f'$\\approx {num(vals[2])}\\ \\frac{{\\text{{kW}}}}{{\\text{{m/s}}}}$', 'D': f'$\\approx {num(vals[3])}\\ \\frac{{\\text{{kW}}}}{{\\text{{m/s}}}}$',
              'E': f'$\\approx {num(vals[4])}\\ \\frac{{\\text{{kW}}}}{{\\text{{m/s}}}}$',
              'fx': f'{Pm}\\cdot(3\\cdot(\\frac{{x-{a}}}{{{bb - a}}})^2-2\\cdot(\\frac{{x-{a}}}{{{bb - a}}})^3)', 'a': a, 'b': bb, 'Pm': num(Pm),
              'mid': dm(mid), 'ym': Pm + 500})
G.mc('windkraftanlage-lokale-aenderungsrate', 'ms_windkraftanlagen-a', 'Windkraftanlagen', 2, 3, TAGS + ['lokale-aenderungsrate', 'graph'], V, 28, 'Windkraftanlagen', C1,
     '''Die Leistung einer Windkraftanlage hängt von der Windgeschwindigkeit ab. Für eine Anlage wird dieser Zusammenhang durch die Funktion $P$ beschrieben ($v$ … Windgeschwindigkeit in m/s, $P(v)$ … Leistung in kW). Zwischen $[[o.a]]$ m/s und $[[o.b]]$ m/s steigt die Leistung von $0$ auf $[[o.Pm]]$ kW (siehe Abbildung), danach bleibt sie konstant.

Die lokale Änderungsrate der Leistung ist bei $[[o.mid]]$ m/s am größten. Kreuzen Sie den besten Näherungswert für diese lokale Änderungsrate an.''',
     'Legen Sie im Graphen an der Stelle $[[o.mid]]$ eine Tangente an und bestimmen Sie ihre Steigung (Steigungsdreieck).',
     'Die Steigung der Tangente an der steilsten Stelle beträgt [[o.A]].', keys='ABCDE',
     figs=funcfig('S-förmig steigender Graph der Leistung zwischen der Einschalt- und der Nenngeschwindigkeit.', [('fx', 'P')], ('o.a', 'o.b'), ('0', 'o.ym')), calc=True)
