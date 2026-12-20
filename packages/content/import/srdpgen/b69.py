"""SRDP Bewegungsaufgaben, S. 58–66."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=6961)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=6962)
bc.init(G)
C1, C2, C3 = ['A4 1.1'], ['A4 1.2'], ['A4 1.3']
TAGS = ['bewegung']
EX, LN = math.exp, math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def spread(vals, rel=0.05):
    return all(abs(a - b) > rel * max(abs(a), abs(b), 1e-9) for i, a in enumerate(vals) for b in vals[i + 1:])


def _m(c):
    import re
    return re.sub(r'(\[\[o\.\w+\]\])', r'$\1$', c) if '$' not in c else c


def tablefig(columns, rows):
    rows = [[_m(c) for c in row] for row in rows]
    s = '    figures:\n      - kind: table\n        columns: [' + ', '.join(f"'{yq(c)}'" for c in columns) + ']\n        rows:\n'
    for row in rows:
        s += '          - [' + ', '.join(f"'{yq(c)}'" for c in row) + ']\n'
    return s


def solve(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(lo) < 0) == (f(m) < 0) else (lo, m)
    return (lo + hi) / 2


def lsolve(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(M[i][c]))
        M[c], M[p] = M[p], M[c]
        for i in range(n):
            if i != c:
                f = M[i][c] / M[c][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def poly_tex(cs):
    """cs: Koeffizienten absteigend (Grad len-1) -> LaTeX in x."""
    n = len(cs) - 1
    parts = []
    for i, c in enumerate(cs):
        p = n - i
        t = e(c, 9)
        parts.append(t + ('' if p == 0 else ('x' if p == 1 else f'x^{p}')))
    return '+'.join(parts)


def bars(desc, labels, fields):
    s = '    figures:\n      - kind: bars\n        data:\n'
    for l, f in zip(labels, fields):
        s += f"          - {{ label: '{yq(l)}', value: {{ calc: 'o.{f}' }} }}\n"
    return s + f"        description: '{yq(desc)}'\n"


def polyfig(desc, lines, xr, yr, xl='', yl='', points=()):
    """lines: [(prefix, n)] -> Polylinie aus Feldern prefix{i}x / prefix{i}y; points: [(prefix, label, pos)]."""
    s = f"    figures:\n      - kind: diagram\n        xRange: [{xr[0]}, {xr[1]}]\n        yRange: [{yr[0]}, {yr[1]}]\n        axes: true\n"
    if xl:
        s += f"        xLabel: '{yq(xl)}'\n"
    if yl:
        s += f"        yLabel: '{yq(yl)}'\n"
    s += '        elements:\n'
    for pre, n in lines:
        for i in range(n - 1):
            s += (f"          - {{ type: segment, from: [{{ calc: 'o.{pre}{i}x' }}, {{ calc: 'o.{pre}{i}y' }}], "
                  f"to: [{{ calc: 'o.{pre}{i + 1}x' }}, {{ calc: 'o.{pre}{i + 1}y' }}], tone: 1 }}\n")
    for pre, lab, pos in points:
        s += f"          - {{ type: point, at: [{{ calc: 'o.{pre}x' }}, {{ calc: 'o.{pre}y' }}], label: '{yq(lab)}', pos: {pos} }}\n"
    return s + f"        description: '{yq(desc)}'\n"


def pl(pre, pts):
    d = {}
    for i, (x, y) in enumerate(pts):
        d[f'{pre}{i}x'] = round(x, 3)
        d[f'{pre}{i}y'] = round(y, 3)
    return d


def th(n):
    return f'{n:,}'.replace(',', '\\,')


def integ(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def add5(V, ok, wrong, **kw):
    """1 aus 5: ok = richtige Aussage, wrong = 4 falsche."""
    lab = [ok] + list(wrong)
    if len(set(lab)) == 5:
        V.append({**kw, **dict(zip('ABCDE', lab))})


def hm(h0, t):
    m = round(h0 * 60 + t * 60)
    return f'{m // 60}:{m % 60:02d} Uhr'


def add5t(V, true, ttop, false, ftop, R, n=2, **kw):
    """1 aus 5 (eine falsche Aussage), ohne wahre Aussage zum selben Thema."""
    for _ in range(n):
        j = R.randrange(len(false))
        pool = [x for x, tp in zip(true, ttop) if tp != ftop[j]]
        if len(pool) >= 4:
            add5(V, false[j], R.sample(pool, 4), **kw)


# ---------------------------------------------------------------- Winterliche Fahrbahnverhältnisse b) (Lückentext)
V = []
for q, pA, cA, pB, t0, t1 in grid([2, 1.5, 2.5, 3], [20, 18, 22, 16], [12, 10, 15, 8], [24, 22, 26, 28], [2, 1, 3, 1.5], [3, 2.5, 4, 2], n=500):
    if pB <= pA or t1 * 2 * q >= pA:
        continue
    sA = -q * t0 * t0 + pA * t0 + cA
    vA, vB = pA - 2 * q * t1, pB - 2 * q * t1
    sA1, sB1 = -q * t1 * t1 + pA * t1 + cA, -q * t1 * t1 + pB * t1
    addgap(V, [f'${r(sA, 2)}$ m', f'${r(sA - cA, 2)}$ m', f'${r(pA - 2 * q * t0, 2)}$ m'],
           [f'$s_A\'({dm(t1)}) = {r(vA, 2)}$ m/s kleiner als $s_B\'({dm(t1)}) = {r(vB, 2)}$ m/s ist',
            f'$s_A({dm(t1)}) = {r(sA1, 2)}$ m {"kleiner" if sA1 < sB1 else "größer"} als $s_B({dm(t1)}) = {r(sB1, 2)}$ m ist',
            f'$s_A\'\'({dm(t1)}) = s_B\'\'({dm(t1)}) = {r(-2 * q, 2)}$ m/s² ist'],
           q=dm(q), pA=pA, cA=cA, pB=pB, t0=dm(t0), t1=dm(t1))
G.gap('bremsversuche-abstand-geschwindigkeitsvergleich', 'ms_winterliche-fahrbahn-b', 'Winterliche Fahrbahnverhältnisse im Straßenverkehr', 1, 3, TAGS + ['ableitung', 'quadratische-funktion'], V, 58, 'Winterliche', C1,
      f'''Auf einer geraden Teststrecke werden mit zwei PKWs Bremsversuche durchgeführt; beide fahren in die gleiche Richtung. Die Abstände zu einer Markierungslinie werden beschrieben durch

$s_A(t) = -[[o.q]] \\cdot t^2 + [[o.pA]] \\cdot t + [[o.cA]]$ und $s_B(t) = -[[o.q]] \\cdot t^2 + [[o.pB]] \\cdot t$ ($t$ in s, $s_A(t)$, $s_B(t)$ in m).

{GAPTXT}

Zur Zeit $t = [[o.t0]]$ beträgt der Abstand des PKW $A$ zur Markierungslinie **(1)**, und PKW $A$ fährt zur Zeit $t = [[o.t1]]$ langsamer als PKW $B$, weil **(2)**.''',
      'Abstand: $s_A$ einsetzen. Geschwindigkeit = erste Ableitung des Abstands.',
      '(1) $s_A([[o.t0]])$. (2) Geschwindigkeiten vergleichen: $s_A\'(t) = [[o.pA]] - 2 \\cdot [[o.q]] \\cdot t$ und $s_B\'(t) = [[o.pB]] - 2 \\cdot [[o.q]] \\cdot t$.')

# ---------------------------------------------------------------- Wasserski-Wettbewerb (1) a) (1 aus 4)
V = []
for e1, d, T in grid([27, 25, 30, 24, 28], [41, 40, 42, 38, 44], [30, 28, 32, 35, 26], n=300):
    b1, b2 = e1 + 5 * d, 2 * e1 + 5 * d
    addmc(V, ['die mittlere Geschwindigkeit der Wasserskifahrerin entlang ihrer Fahrstrecke in m/s',
              'die Länge der Fahrstrecke der Wasserskifahrerin in m',
              f'die mittlere Geschwindigkeit der Wasserskifahrerin in Richtung der $x$-Achse ($\\frac{{{b2}}}{{{T}}}$ m/s)',
              'die mittlere Steigung der Fahrstrecke'], e1=e1, b1=b1, b2=b2, T=T, d=d)
G.mc('wasserski-bogenlaenge-mittlere-geschwindigkeit', 'ms_wasserski-1-a', 'Wasserski-Wettbewerb (1)', 2, 3, TAGS + ['integral', 'bogenlaenge', 'interpretation'], V, 60, 'Wasserski', C3,
     '''Bei einem Wasserski-Wettbewerb wird ein Slalom um 6 Bojen gefahren. Die Bahn einer Wasserskifahrerin wird abschnittsweise durch die Graphen von $f$ (vom Start bis $x = [[o.e1]]$), $g$ (bis $x = [[o.b1]]$) und $h$ (bis ins Ziel bei $x = [[o.b2]]$) beschrieben ($x$, $f(x)$, $g(x)$, $h(x)$ … Koordinaten in m; die Bojen haben in $x$-Richtung den Abstand $[[o.d]]$ m). Für die gesamte Fahrt benötigt sie $[[o.T]]$ s.

Betrachtet wird der Ausdruck

$\\frac{\\int_0^{[[o.e1]]} \\sqrt{1 + (f'(x))^2} \\,\\mathrm{d}x + \\int_{[[o.e1]]}^{[[o.b1]]} \\sqrt{1 + (g'(x))^2} \\,\\mathrm{d}x + \\int_{[[o.b1]]}^{[[o.b2]]} \\sqrt{1 + (h'(x))^2} \\,\\mathrm{d}x}{[[o.T]]}$

Kreuzen Sie an, was mit diesem Ausdruck berechnet wird.''',
     'Ein Integral der Form $\\int \\sqrt{1 + (f\'(x))^2} \\,\\mathrm{d}x$ ist eine Bogenlänge (Kurvenlänge). Dividiert durch die Zeit ergibt sich …',
     'Die Summe der Integrale ist die Länge der gesamten Fahrstrecke in m; durch $[[o.T]]$ s dividiert: [[o.A]].',
     mist=[('B', 'Die Division durch die Fahrzeit übersehen.', 'Der Zähler ist eine Länge, der Bruch daher Länge pro Zeit.')])

# ---------------------------------------------------------------- Auf dem Laufband (1) a)–b) (Lückentext)
V = []
for va, vb, vc, ve in grid([160, 150, 170, 140], [120, 110, 100, 130], [200, 210, 190, 220], [120, 100, 130, 110], n=400):
    if not (vb < va and vc > va and ve < vc):
        continue
    pts = [(0, 0), (1, va), (5, va), (6, vb), (11, vb), (13, vc), (19, vc), (20, ve), (25, 0)]
    acc = [(pts[i + 1][1] - pts[i][1]) / (pts[i + 1][0] - pts[i][0]) for i in range(8)]
    S11 = sum((pts[i + 1][1] + pts[i][1]) / 2 * (pts[i + 1][0] - pts[i][0]) for i in range(4))
    sl = (vc - vb) / 2
    addgap(V, [f'$v(t) = {r(sl, 1)} \\cdot t - {r(sl * 11 - vb, 1)}$', f'$v(t) = {r(sl, 1)} \\cdot t + {vb}$', f'$v(t) = {r(sl, 1)} \\cdot t - {r(sl * 13 - vb, 1)}$'],
           [f'rund ${r(S11 / 1000, 3)}$ km', f'rund ${r(S11, 0)}$ km', f'rund ${r((va + vb) / 2 * 11 / 1000, 3)}$ km'],
           va=va, vb=vb, vc=vc, ve=ve, **pl('q', pts))
G.gap('laufband-abschnitt-gleichung-weg', 'ms_laufband-1-ab', 'Auf dem Laufband (1)', 2, 4, TAGS + ['lineare-funktion', 'weg', 'einheiten'], V, 61, 'Auf dem Laufband', C3,
      f'''Die Abbildung zeigt modellhaft die Geschwindigkeit eines Läufers während einer Trainingseinheit von $25$ min ($t$ in min, $v(t)$ in m/min). Die Funktion $v$ ist abschnittsweise linear: Sie steigt in der ersten Minute auf $[[o.va]]$ m/min, ist bis $t = 5$ konstant, sinkt bis $t = 6$ auf $[[o.vb]]$ m/min, ist bis $t = 11$ konstant, steigt bis $t = 13$ auf $[[o.vc]]$ m/min, ist bis $t = 19$ konstant, sinkt bis $t = 20$ auf $[[o.ve]]$ m/min und dann bis $t = 25$ auf $0$.

{GAPTXT}

Für den Abschnitt im Zeitintervall $\\left[ 11;\\ 13 \\right]$ gilt **(1)**, und in den ersten $11$ min legt der Läufer **(2)** zurück.''',
      'Steigung $= \\frac{\\Delta v}{\\Delta t}$; die Gerade geht durch $(11 \\mid [[o.vb]])$. Weg = Fläche unter dem Graphen (Dreiecke, Rechtecke, Trapeze), Einheit m → km.',
      '(1) $k = \\frac{[[o.vc]] - [[o.vb]]}{2}$ und $v(11) = [[o.vb]]$. (2) Fläche von $0$ bis $11$ in m, dann durch $1000$.',
      figs=polyfig('Abschnittsweise linearer Geschwindigkeitsverlauf mit drei waagrechten Abschnitten verschiedener Höhe.', [('q', 9)],
                   ("{ calc: '0' }", "{ calc: '28' }"), ("{ calc: '0' }", "{ calc: '240' }"), 'Zeit t in min', 'v(t) in m/min'))

# ---------------------------------------------------------------- Bahnsteige (1) c) (Lückentext)
V = []
for T1, T2, S in grid([5, 4, 6, 3, 8], [27, 25, 30, 22, 32], [240, 200, 260, 300, 180], n=400):
    v0 = S / (T1 + (T2 - T1) / 2)
    k = v0 / (T2 - T1)
    addgap(V, [f'$v_0 = {r(v0, 2)}$ m/s', f'$v_0 = {r(S / T2, 2)}$ m/s', f'$v_0 = {r(2 * S / T2, 2)}$ m/s'],
           [f'$v(t) = -{r(k, 4)} \\cdot (t - {T1}) + {r(v0, 2)}$', f'$v(t) = -{r(k, 4)} \\cdot t + {r(v0, 2)}$', f'$v(t) = {r(k, 4)} \\cdot (t - {T2})$'],
           T1=T1, T2=T2, S=S)
G.gap('zugeinfahrt-anfangsgeschwindigkeit-gerade', 'ms_bahnsteige-1-c', 'Bahnsteige (1)', 2, 3, TAGS + ['lineare-funktion', 'weg', 'flaeche'], V, 62, 'Bahnsteige (1)', C3,
      f'''Bei der Einfahrt eines Zuges in einen Bahnhof ist die Geschwindigkeit in den ersten $[[o.T1]]$ s konstant $v_0$ und nimmt anschließend linear ab. Die Einfahrt dauert insgesamt $[[o.T2]]$ s; dabei legt der Zug $[[o.S]]$ m zurück ($t$ in s, $v(t)$ in m/s).

{GAPTXT}

Es gilt **(1)**, und für die lineare Geschwindigkeit-Zeit-Funktion im Zeitintervall $\\left[ [[o.T1]];\\ [[o.T2]] \\right]$ gilt **(2)**.''',
      'Weg = Rechteck $v_0 \\cdot [[o.T1]]$ plus Dreieck $\\frac{v_0 \\cdot ([[o.T2]] - [[o.T1]])}{2}$. Die Gerade geht durch $([[o.T1]] \\mid v_0)$ und $([[o.T2]] \\mid 0)$.',
      '(1) $v_0 \\cdot \\left( [[o.T1]] + \\frac{[[o.T2]] - [[o.T1]]}{2} \\right) = [[o.S]]$. (2) Steigung $-\\frac{v_0}{[[o.T2]] - [[o.T1]]}$, Punkt $([[o.T1]] \\mid v_0)$.', calc=True)

# ---------------------------------------------------------------- Eisenbahn b)–c) (Lückentext)
V = []
for vv, L, t0 in grid([80, 60, 100, 75, 90, 120], [200, 180, 240, 150], [12, 13, 11.5, 14, 10.5, 15], n=400):
    c = L + vv * t0
    tA = c / vv
    addgap(V, [hm(0, t0), hm(0, tA), hm(0, L / vv)],
           ['die zugehörigen Graphen im Bildfahrplan parallel sind (gleiche Steigung)', 'die zugehörigen Graphen einander im Bildfahrplan schneiden',
            'beide Züge im Bildfahrplan bei derselben Entfernung starten'],
           vv=vv, c=th(round(c)), L=L)
G.gap('bildfahrplan-abfahrtszeit-gleiche-geschwindigkeit', 'ms_eisenbahn-bc', 'Eisenbahn', 1, 3, TAGS + ['lineare-funktion', 'weg-zeit-diagramm'], V, 63, 'Eisenbahn', C1,
      f'''In einem Bildfahrplan sind Fahrten von Zügen zwischen den $[[o.L]]$ km voneinander entfernten Orten Altheim und Burghausen als Strecken dargestellt (Zeit nach Mitternacht in h, Entfernung von Altheim in km; konstante Geschwindigkeiten). Die Fahrt eines Zuges wird durch einen Ausschnitt des Graphen von

$s(t) = -[[o.vv]] \\cdot t + [[o.c]]$ ($t$ … Zeit nach Mitternacht in h, $s(t)$ … Entfernung von Altheim in km)

beschrieben.

{GAPTXT}

Dieser Zug fährt um **(1)** in Burghausen ab; zwei Züge fahren mit der gleichen Geschwindigkeit, wenn **(2)**.''',
      'In Burghausen gilt $s(t) = [[o.L]]$. Die Geschwindigkeit ist die (betragsmäßige) Steigung der Strecke im Bildfahrplan.',
      '(1) $-[[o.vv]] t + [[o.c]] = [[o.L]]$ lösen und in Uhrzeit umrechnen. (2) Gleiche Steigung ↔ gleiche Geschwindigkeit.')

# ---------------------------------------------------------------- Fallschirmsprung (2) a)–b) (2 aus 5)
V = []
for t1, vT, tau, Tz in grid([1.5, 1, 2, 2.5, 1.2, 0.8], [53, 50, 55, 48], [4, 3.5, 4.5], [55, 50, 60], n=300):
    A = vT * (Tz - tau * (1 - EX(-Tz / tau)))
    V.append({'R1': f'Laut Fallgesetz beträgt die Geschwindigkeit ${dm(t1)}$ s nach dem Absprung rund ${r(9.81 * t1, 2)}$ m/s.',
              'R2': f'Der Flächeninhalt zwischen Geschwindigkeitskurve und Zeitachse im Intervall $\\left[ 0;\\ {Tz} \\right]$ beträgt rund ${th(round(A, -1))}$ m und ist die Fallstrecke bis zum Öffnen des Schirms.',
              'F1': f'Laut Fallgesetz beträgt die Geschwindigkeit ${dm(t1)}$ s nach dem Absprung rund ${r(9.81 / 2 * t1 * t1, 2)}$ m/s.',
              'F2': f'Der Flächeninhalt zwischen Geschwindigkeitskurve und Zeitachse im Intervall $\\left[ 0;\\ {Tz} \\right]$ ist die mittlere Geschwindigkeit in m/s.',
              'F3': f'Der Flächeninhalt zwischen Geschwindigkeitskurve und Zeitachse im Intervall $\\left[ 0;\\ {Tz} \\right]$ beträgt rund ${th(round(vT * Tz, -1))}$ m.',
              'Tz': Tz, 'vx': f'{vT}(1-e^{{-{e(1 / tau)}x}})', 'ym': vT + 10})
G.mc2('fallschirmsprung-fallgesetz-flaeche-aussagen', 'ms_fallschirmsprung-ab-bw64', 'Fallschirmsprung', 1, 3, TAGS + ['freier-fall', 'integral'], V, 64, 'Fallschirmsprung', C3,
      '''Bei einem Fallschirmsprung gilt in den ersten Sekunden annähernd das Fallgesetz $s(t) = \\frac{g}{2} \\cdot t^2$ mit $g = 9{,}81$ m/s² ($t$ in s, $s(t)$ in m). Nach $[[o.Tz]]$ s öffnet sich der Fallschirm. Das Diagramm zeigt den (modellhaften) Geschwindigkeitsverlauf bis dahin (Zeit in s, Geschwindigkeit in m/s); die Geschwindigkeit steigt zuerst steil und bleibt dann nahezu konstant.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Geschwindigkeit $= s\'(t)$. Flächeninhalt unter dem Geschwindigkeit-Zeit-Graphen: m/s · s = m. Zum Abschätzen ist ein Rechteck mit der Endgeschwindigkeit zu groß.',
      'Zutreffend: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=funcfig('Geschwindigkeit steigt rasch an und nähert sich einem nahezu konstanten Wert.', [('vx', 'v')], ('0', 'o.Tz'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Bungee-Jumping a) (Zuordnung)
V = []
for H, k, P, hm_ in grid([90, 80, 100, 70, 110], [0.03, 0.04, 0.025, 0.05], [12, 10, 14, 8], [70, 60, 75, 65], n=500):
    a = H / 2
    h = lambda t: a * (EX(-k * t) * math.cos(2 * math.pi * t / P) + 1)
    tl, tt = P / 2, P
    up = h(tt) - h(tl)
    if hm_ >= H - 5:
        continue
    t1 = solve(lambda t: h(t) - hm_, 0, P / 2)
    t2 = solve(lambda t: h(t) - hm_, P / 2, P)
    if h(P) > hm_:
        t3 = solve(lambda t: h(t) - hm_, P, 1.5 * P)
        dd = t1 + (t3 - t2)
    else:
        dd = t1
    vals = [a, h(tl), up, dd, H, h(tt)]
    if not spread(vals, 0.05):
        continue
    V.append({'H': H, 'k': dm(k), 'P': P, 'hm': hm_,
              'l1': 'Parameter $a$', 'l2': 'Höhe über dem Boden im ersten tiefsten Punkt in m', 'l3': 'Strecke, um die Sabine nach dem ersten tiefsten Punkt nach oben gezogen wird, in m',
              'l4': f'gesamte Zeitdauer in s, in der Sabine höher als ${hm_}$ m ist',
              **{f'r{i + 1}': f'$\\approx {r(x, 2)}$' for i, x in enumerate(vals)}})
G.match('bungee-schwingung-groessen-zuordnen', 'ms_bungee-jumping-a', 'Bungee-Jumping', 3, 5, TAGS + ['winkelfunktion', 'exponentialfunktion', 'gleichung'], V, 64, 'Bungee-Jumping', C1,
        '''Sabine unternimmt einen Bungeesprung und schwingt dabei mehrmals auf und ab. Ihre Höhe über dem Boden wird beschrieben durch

$h(t) = a \\cdot \\left( e^{-[[o.k]] \\cdot t} \\cdot \\cos\\left( \\frac{2\\pi \\cdot t}{[[o.P]]} \\right) + 1 \\right)$ ($t$ … Zeit nach dem Absprung in s, $h(t)$ … Höhe in m, $a > 0$).

Zum Zeitpunkt $t = 0$ springt Sabine von der Absprungplattform in $[[o.H]]$ m Höhe.

Ordnen Sie den vier Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        '$h(0) = 2a = [[o.H]]$. Tiefster bzw. höchster Punkt näherungsweise bei $t = \\frac{[[o.P]]}{2}$ bzw. $t = [[o.P]]$ (Kosinus $-1$ bzw. $1$). Für die Zeitdauer $h(t) = [[o.hm]]$ lösen.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- Zeit-Geschwindigkeit-Diagramm a) (Lückentext)
V = []
for vm, T6, S6, T in grid([12, 10, 14, 15, 9], [6, 5, 4, 7], [36, 30, 28, 40, 25], [10, 12, 9, 11], n=500):
    if S6 >= vm * T6 or S6 <= vm * T6 / 3 or T <= T6 + 2:
        continue
    cB = vm / T ** 2
    dA = S6 + vm * (T - T6)
    dB = cB * T ** 3 / 3
    addgap(V, [f'$d = {S6} + {vm} \\cdot (t_1 - {T6})$', f'$d = {vm} \\cdot t_1$', f'$d = {S6} + {vm} \\cdot t_1$'],
           [f'${r(dA - dB, 2)}$ m', f'${r(dA, 2)}$ m', f'${r(vm * T - dB, 2)}$ m'], vm=vm, T6=T6, S6=S6, T=T, cB=dm(round(cB, 6)))
G.gap('zwei-pkw-weg-formel-differenz', 'ms_zeit-geschwindigkeit-diagramm-a', 'Zeit-Geschwindigkeit-Diagramm', 2, 4, TAGS + ['integral', 'weg', 'formel'], V, 66, 'Zeit-Geschwindigkeit-Diagramm', C3,
      f'''Zwei PKWs $A$ und $B$ starten zum Zeitpunkt $t = 0$ aus dem Stillstand; beide haben zum Zeitpunkt $t = [[o.T]]$ eine Geschwindigkeit von $[[o.vm]]$ m/s ($t$ in s, Geschwindigkeiten in m/s). PKW $A$ beschleunigt bis $t = [[o.T6]]$ und fährt danach mit der konstanten Geschwindigkeit $[[o.vm]]$ m/s; im Zeitintervall $\\left[ 0;\\ [[o.T6]] \\right]$ legt er $[[o.S6]]$ m zurück. PKW $B$ fährt mit $v_3(t) = [[o.cB]] \\cdot t^2$.

Im Zeitintervall $\\left[ 0;\\ t_1 \\right]$ mit $[[o.T6]] \\le t_1 \\le [[o.T]]$ legt PKW $A$ die Strecke $d$ (in m) zurück.

{GAPTXT}

Es gilt **(1)**, und im Zeitintervall $\\left[ 0;\\ [[o.T]] \\right]$ legt PKW $A$ um **(2)** mehr zurück als PKW $B$.''',
      'Nach $t = [[o.T6]]$ fährt $A$ gleichförmig: Weg = Geschwindigkeit mal Zeitdauer. Für $B$: $\\int_0^{[[o.T]]} v_3(t) \\,\\mathrm{d}t$.',
      '(1) $[[o.S6]]$ m plus $[[o.vm]] \\cdot (t_1 - [[o.T6]])$. (2) $[[o.S6]] + [[o.vm]] \\cdot ([[o.T]] - [[o.T6]]) - \\int_0^{[[o.T]]} [[o.cB]] t^2 \\,\\mathrm{d}t$.', calc=True)
