"""Mathago Bewegungsaufgaben / Differentialrechnung (AHS Teil 1): 1_175, 1_581, 1_549, 1_036, 1_382."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

R = None

# ---------------------------------------------------------------- 1_175 Durchschnittsgeschwindigkeit (1 aus 4)
G = Gen('Bewegungsaufgaben', fmt='AHS_TYP_1', area='ag', grade=9, seed=9201)
R = G.R
V = []
for L, (h, m0, s0), dur in G.grid([10, 8, 12, 6, 7.5, 5], [(9, 32, 26), (14, 7, 50), (7, 55, 12), (17, 41, 3), (11, 18, 39)], [355, 300, 420, 260, 330, 390, 280], n=200):
    v = L / (dur / 3600)
    if not 70 < v < 140:
        continue
    t0 = h * 3600 + m0 * 60 + s0
    t1 = t0 + dur
    fmt = lambda t: f'{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}'
    mm = dur // 60 + (dur % 60) / 100  # falsch: Minuten und Sekunden als Dezimalzahl gelesen
    addmc(V, [f'rund ${r(v, 1)}$ km/h', f'rund ${r(L / mm * 60, 1)}$ km/h', f'rund ${r(L * 1000 / dur, 1)}$ km/h', f'rund ${r(L / ((t1 // 60 - t0 // 60) / 60), 1)}$ km/h'],
          L=dm(L), t0=fmt(t0), t1=fmt(t1), dur=dur, v=r(v, 1))
G.mc('section-control-durchschnittsgeschwindigkeit', '1_175', 'Durchschnittsgeschwindigkeit', 1, 2, ['bewegung', 'geschwindigkeit', 'einheiten'], V, 7, 'Durchschnittsgeschwindigkeit', 'AG 2.1',
     '''Ein Fahrzeug erreichte den 1. Messpunkt einer Abschnittskontrolle zur Geschwindigkeitsüberwachung (Section-Control) um [[o.t0]] Uhr. Die Streckenlänge der Section-Control beträgt $[[o.L]]$ km. Der 2. Messpunkt wurde um [[o.t1]] Uhr durchfahren.

Kreuzen Sie die Durchschnittsgeschwindigkeit des Fahrzeugs auf diesem Abschnitt an.''',
     'Fahrzeit in Sekunden bestimmen und in Stunden umrechnen ($1\\,\\text{h} = 3600\\,\\text{s}$); Durchschnittsgeschwindigkeit $=$ Weg durch Zeit.',
     'Die Fahrzeit beträgt $[[o.dur]]$ s, also $\\frac{[[o.dur]]}{3600}$ h. $\\bar{v} = [[o.L]] : \\frac{[[o.dur]]}{3600} \\approx [[o.v]]$ km/h.', calc=True)

# ---------------------------------------------------------------- 1_581 Differenzieren einer Exponentialfunktion (1 aus 4)
G = Gen('Differentialrechnung', fmt='AHS_TYP_1', area='an', grade=12, seed=9202)
R = G.R
V = []
for lam, xr, k in G.grid([-0.5, 0.5, -1, 1, -1.5, 1.5, -2, 2, -0.25, 0.25, -3, 3], [3, 4], range(4), n=200):
    pool = [-lam, 1 / lam, lam * lam, round(math.exp(lam), 2), 2 * lam, lam / 2]
    w = [pool[(k + j) % 6] for j in range(3)]
    lab = [f'$\\lambda = {dm(round(x, 4))}$' for x in [lam] + w]
    if len(set(lab)) < 4:
        continue
    ys = [math.exp(lam * x) for x in (-xr, xr)] + [lam * math.exp(lam * x) for x in (-xr, xr)]
    ymin, ymax = max(min(ys + [0]) - 0.5, -6), min(max(ys + [0]) + 0.5, 6)
    if ymax - ymin < 2.5:
        continue
    addmc(V, lab, fe=f'e^{{{e(lam)}x}}', fpe=f'{e(lam)}e^{{{e(lam)}x}}', xa=-xr, xb=xr, ya=round(ymin, 1), yb=round(ymax, 1), lam=dm(lam))
G.mc('exponentialfunktion-lambda-aus-ableitungsgraph', '1_581', 'Differenzieren einer Exponentialfunktion', 2, 2, ['exponentialfunktion', 'ableitung', 'graph-ablesen'], V, 5, 'Differenzieren einer Exponentialfunktion', 'AN 3.2',
     '''Gegeben ist eine Funktion $f$ mit $f(x) = e^{\\lambda \\cdot x}$ mit $\\lambda \\in \\mathbb{R}$.

Die nachstehende Abbildung zeigt die Graphen der Funktion $f$ und ihrer Ableitungsfunktion $f'$.

Kreuzen Sie den Wert des Parameters $\\lambda$ an.''',
     "$f'(x) = \\lambda \\cdot e^{\\lambda \\cdot x}$, also $f(0) = 1$ und $f'(0) = \\lambda$. Lesen Sie ab, wo der Graph von $f'$ die senkrechte Achse schneidet.",
     "Wegen $f'(0) = \\lambda \\cdot e^0 = \\lambda$ schneidet der Graph von $f'$ die senkrechte Achse bei $\\lambda = [[o.lam]]$.",
     figs=funcfig('Graphen von f (durch den Punkt (0 | 1)) und von f′ in einem gemeinsamen Koordinatensystem mit Gitterlinien im Abstand 0,5.', [('fe', 'f'), ('fpe', "f′", True)], ('o.xa', 'o.xb'), ('o.ya', 'o.yb')))

# ---------------------------------------------------------------- 1_549 Grafisch differenzieren (2 aus 5, umgedeutet)
V = []
for x1, x2, y0, a in G.grid([-3, -2, -4], [0, 1, 2], [1, 2, 3, 1.5], [0.25, 0.5, 0.2, 0.4], n=200):
    if x2 - x1 < 2:
        continue
    # f'(x) = 3a (x - x1)(x - x2): Hochpunkt bei x1, Tiefpunkt bei x2
    c3, c2, c1 = a, -1.5 * a * (x1 + x2), 3 * a * x1 * x2
    f = lambda x: c3 * x ** 3 + c2 * x * x + c1 * x
    c0 = y0 - f(x2)
    F = lambda x: f(x) + c0
    xw = (x1 + x2) / 2
    if F(x1) > 7 or F(x1) - F(x2) < 1.5:
        continue
    true = [f"$f'$ hat im Intervall $[{x1}; {x2}]$ genau an den Stellen $x = {x1}$ und $x = {x2}$ Nullstellen.",
            f"$f'(x) < 0$ für alle $x$ mit ${x1} < x < {x2}$.",
            f"$f'$ hat an der Stelle $x = {dm(xw)}$ ein lokales Minimum.",
            f"Der Graph von $f'$ ist eine nach oben offene Parabel."]
    false = [f"$f'(x) > 0$ für alle $x$ mit ${x1} < x < {x2}$.",
             f"$f'$ hat an der Stelle $x = {dm(xw)}$ ein lokales Maximum.",
             f"$f'$ hat an der Stelle $x = {x2}$ ein lokales Minimum.",
             f"Der Graph von $f'$ ist eine nach unten offene Parabel.",
             f"$f'({x2}) = {dm(round(F(x2), 2))}$"]
    for _ in range(3):
        add2(V, R, true, false, fe=pex([c3, c2, c1, round(c0, 6)]), xa=x1 - 1.5, xb=x2 + 1.5, ya=-3, yb=round(F(x1) + 2), x1=x1, x2=x2,
             y1=round(F(x1), 3), y2=round(F(x2), 3))
G.mc2('polynom-dritten-grades-ableitungsgraph-eigenschaften', '1_549', 'Grafisch differenzieren', 2, 3, ['ableitung', 'graph-ablesen', 'polynomfunktion'], V, 6, 'Grafisch differenzieren', 'AN 3.2',
      '''Gegeben ist der Graph einer Polynomfunktion dritten Grades $f$. Die Funktion hat an der Stelle $x = [[o.x1]]$ ein lokales Maximum und an der Stelle $x = [[o.x2]]$ ein lokales Minimum (beide Punkte sind eingezeichnet).

Kreuzen Sie die beiden Aussagen an, die auf die Ableitungsfunktion $f'$ im Intervall $\\lbrack [[o.x1]]; [[o.x2]] \\rbrack$ bzw. auf ihren Graphen zutreffen.''',
      "Extremstellen von $f$ sind Nullstellen von $f'$; wo $f$ fällt, ist $f' < 0$. Die Wendestelle von $f$ (in der Mitte zwischen den Extremstellen) ist eine Extremstelle von $f'$.",
      "Die Ableitung einer Polynomfunktion dritten Grades ist quadratisch. Zwischen Hoch- und Tiefpunkt fällt $f$, also ist $f'$ dort negativ; an der Wendestelle ist die Steigung am kleinsten. Richtig: [[o.R1]] [[o.R2]]",
      nR=2, nF=3, figs=funcfig('Graph der Polynomfunktion dritten Grades f mit Hochpunkt H und Tiefpunkt T.', [('fe', 'f')], ('o.xa', 'o.xb'), ('o.ya', 'o.yb'),
                               [('o.x1', 'o.y1', 'H'), ('o.x2', 'o.y2', 'T')]))

# ---------------------------------------------------------------- 1_036 Steigung einer Funktion (1 aus 4)
V = []
FR = [(1, 4), (3, 2), (1, 2), (1, 3), (2, 3), (3, 4), (1, 6), (5, 2)]
for (a1, a2), (b1, b2), c, d, x0 in G.grid(FR, FR, [4, 2, -3, 5, -1], [5, 1, -2, 3], [2, 1, -2, 3], n=400):
    a, b = a1 / a2, b1 / b2
    k = 3 * a * x0 * x0 + 2 * b * x0 + c
    if abs(k - round(k, 2)) > 1e-9:
        continue
    vals = [k, a * x0 ** 3 + b * x0 ** 2 + c * x0 + d, 6 * a * x0 + 2 * b, a * x0 ** 2 + b * x0 + c, 3 * a * x0 * x0 + 2 * b * x0 + c + d]
    lab = [f'${r(v, 4)}$' for v in vals]
    w = R.sample(lab[1:], 3)
    fr = lambda p, q: (f'\\frac{{{p}}}{{{q}}}' if q != 1 else f'{p}')
    sx = lambda v: ('+ ' if v > 0 else '- ') + str(abs(v))
    addmc(V, [lab[0]] + w, ft=f'{fr(a1, a2)} x^3 + {fr(b1, b2)} x^2 {sx(c)} x {sx(d)}'.replace(' 1 x ', ' x '), x0=x0, k=r(k, 4))
G.mc('steigung-polynom-dritten-grades-an-stelle', '1_036', 'Steigung einer Funktion', 1, 2, ['ableitung', 'steigung', 'polynomfunktion'], V, 14, 'Steigung einer Funktion', 'AN 3.3',
     '''Gegeben ist die Funktion $f$ mit der Gleichung $f(x) = [[o.ft]]$.

Kreuzen Sie den Wert der Steigung der Funktion $f$ an der Stelle $x = [[o.x0]]$ an.''',
     "Die Steigung an einer Stelle ist der Wert der ersten Ableitung: $f'(x) = 3a x^2 + 2b x + c$.",
     "$f'([[o.x0]]) = [[o.k]]$")

# ---------------------------------------------------------------- 1_382 Negative erste Ableitung (1 aus 4)
V = []
for xs, ys, w, xa in G.grid([4, 3, 5, 2, 6], [-6.5, -5, -4, -6, -3], [5, 4, 6], [-3, -2, -4], n=300):
    a = -ys / w ** 2
    xb = xs + (xs - xa)
    if a * (xa - xs) ** 2 + ys > 8:
        continue
    lab = [f'$I = [{xa}; {xs})$', f'$I = ({xs}; {xb}]$', f'$I = ({xs - w}; {xs + w})$', f'$I = [{xa}; {xs - w})$', f'$I = ({xs - w}; {xs})$']
    w3 = R.sample(lab[1:], 3)
    addmc(V, [lab[0]] + w3, fe=pex([round(a, 6), round(-2 * a * xs, 6), round(a * xs * xs + ys, 6)]), xa=xa, xb=xb, xs=xs, ys=ys,
          ya=ys - 1, yb=round(a * (xa - xs) ** 2 + ys + 1, 1), zl=xs - w, zr=xs + w)
G.mc('negative-erste-ableitung-intervall-parabel', '1_382', 'Negative erste Ableitung', 1, 2, ['ableitung', 'monotonie', 'graph-ablesen'], V, 15, 'Negative erste Ableitung', 'AN 3.3',
     '''In der nachstehenden Abbildung ist der Graph einer quadratischen Funktion $f$ im Intervall $\\lbrack [[o.xa]]; [[o.xb]] \\rbrack$ dargestellt. An der Stelle $x = [[o.xs]]$ hat die Funktion ein lokales Minimum, die Nullstellen liegen bei $x = [[o.zl]]$ und $x = [[o.zr]]$.

Kreuzen Sie das Intervall $I$ aller Stellen $x \\in \\lbrack [[o.xa]]; [[o.xb]] \\rbrack$ an, für die gilt: $f'(x) < 0$.''',
     "$f'(x) < 0$ heißt: $f$ ist streng monoton fallend. Die Nullstellen von $f$ spielen dafür keine Rolle.",
     "Links vom Minimum fällt $f$: [[o.A]]. An der Stelle $x = [[o.xs]]$ ist $f'(x) = 0$, daher gehört sie nicht dazu.",
     figs=funcfig('Nach oben offene Parabel mit Tiefpunkt T.', [('fe', 'f')], ('o.xa', 'o.xb'), ('o.ya', 'o.yb'), [('o.xs', 'o.ys', 'T')]))
