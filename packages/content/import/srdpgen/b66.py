"""SRDP Bewegungsaufgaben, S. 38–42."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=6661)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=6662)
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


# ---------------------------------------------------------------- Triathlon b), d) (Lückentext)
V = []
for dl, T, (c3, c2, c1, c0), Y in grid([1.45, 1.2, 2.1, 0.8, 1.75, 2.5], [291, 275, 305, 260, 320], [(0.1275, 8.525, 198.425, 15), (0.12, 8.1, 190, 20), (0.13, 8.7, 200, 12), (0.11, 7.6, 185, 18)], [40, 30, 35, 25], n=500):
    f = lambda t: c3 * t ** 3 - c2 * t * t + c1 * t + c0
    if min(f(t) for t in range(Y + 1)) < 0:
        continue
    n = (f(Y) - f(0)) / Y
    fp = 3 * c3 * Y * Y - 2 * c2 * Y + c1
    addgap(V, [f'um wie viele Kilometer Stefanie zum Zeitpunkt $t = {T}$ vor Tanja liegt', f'um wie viele Minuten Stefanie früher im Ziel ist als Tanja',
               f'wie viele Kilometer Tanja im Zeitintervall $\\left[ {dm(dl)};\\ {T} \\right]$ zurücklegt'],
           [f'$n \\approx {r(n, 1)}$', f'$n \\approx {r(f(Y) / Y, 1)}$', f'$n \\approx {r(fp, 1)}$'],
           dl=dm(dl), T=T, c3=dm(c3), c2=dm(c2), c1=dm(c1), c0=c0, Y=Y, Y1=1978 + Y)
G.gap('triathlon-integraldifferenz-mittlerer-anstieg', 'ms_triathlon-bd-bw', 'Triathlon', 2, 4, TAGS + ['integral', 'mittlere-aenderungsrate', 'interpretation'], V, 38, 'Triathlon', C3,
      f'''Beim Radbewerb eines Triathlons startet Stefanie $[[o.dl]]$ min vor Tanja ($t$ … Zeit in min, $t = 0$ … Start von Stefanie; $v_S(t)$, $v_T(t)$ … Geschwindigkeit von Stefanie bzw. Tanja in km/min). Stefanie erreicht das Ziel nach $[[o.T]]$ min; Tanja ist zu dieser Zeit noch auf der Radstrecke. Betrachtet wird

$\\int_0^{{[[o.T]]}} v_S(t) \\,\\mathrm{{d}}t - \\int_{{[[o.dl]]}}^{{[[o.T]]}} v_T(t) \\,\\mathrm{{d}}t$

Die Anzahl der Teilnehmenden eines Triathlon-Bewerbs wird für den Zeitraum von 1978 bis $[[o.Y1]]$ durch $f(t) = [[o.c3]] \\cdot t^3 - [[o.c2]] \\cdot t^2 + [[o.c1]] \\cdot t + [[o.c0]]$ beschrieben ($t$ in Jahren, $t = 0$ für 1978). Im Mittel ist die Anzahl in diesem Zeitraum um $n$ Personen pro Jahr gestiegen.

{GAPTXT}

Der Ausdruck gibt an, **(1)**, und es gilt **(2)**.''',
      'Das Integral der Geschwindigkeit ist der zurückgelegte Weg. Mittlerer Anstieg pro Jahr: Differenzenquotient über den gesamten Zeitraum.',
      '(1) Weg von Stefanie minus Weg von Tanja bis zum Zeitpunkt $[[o.T]]$ = Vorsprung in km. (2) $n = \\frac{f([[o.Y]]) - f(0)}{[[o.Y]]}$.', calc=True)

# ---------------------------------------------------------------- Fahrradtour a) (Lückentext)
V = []
for k, v0, fr, t1 in grid([0.8, 1, 1.2, 1.5, 2, 0.6], [16, 18, 15, 20, 14], [0.6, 0.7, 0.75, 0.8, 0.85], [1, 1.5, 0.5], n=500):
    s = lambda t: v0 * t - k * t ** 3 / 3
    D = round(fr * s(2))
    tD = solve(lambda t: s(t) - D, 0, 2)
    tw = solve(lambda t: v0 * t - k * t ** 3 - D, 0, 3) if v0 * 2 - k * 8 > D else None
    if tw is None or not spread([tD, D / v0, tw], 0.03):
        continue
    addgap(V, [f'rund ${r(tD, 3)}$ h', f'rund ${r(D / v0, 3)}$ h', f'rund ${r(tw, 3)}$ h'],
           [f'$v\'({dm(t1)}) = {r(-2 * k * t1, 2)}$ km/h²', f'$v\'({dm(t1)}) = {r(-2 * k * t1, 2)}$ km/h', f'$v({dm(t1)}) = {r(v0 - k * t1 * t1, 2)}$ km/h²'],
           k=dm(k), v0=v0, D=D, t1=dm(t1))
G.gap('fahrradtour-zeitdauer-beschleunigung', 'ms_fahrradtour-a', 'Fahrradtour', 2, 4, TAGS + ['integral', 'ableitung', 'einheiten'], V, 39, 'Fahrradtour', C3,
      f'''Bettina macht eine 2-stündige Fahrradtour. Ihre Geschwindigkeit wird näherungsweise beschrieben durch

$v(t) = -[[o.k]] \\cdot t^2 + [[o.v0]]$ mit $0 \\le t \\le 2$ ($t$ … Zeit in h ab Beginn der Tour, $v(t)$ … Geschwindigkeit in km/h).

{GAPTXT}

Für die ersten $[[o.D]]$ km benötigt Bettina **(1)**, und für die Beschleunigung zum Zeitpunkt $t = [[o.t1]]$ gilt **(2)**.''',
      'Weg $= \\int_0^{t} v(x) \\,\\mathrm{d}x$; lösen Sie $\\int_0^{t} v(x) \\,\\mathrm{d}x = [[o.D]]$. Beschleunigung $= v\'$, Einheit km/h².',
      '(1) $[[o.v0]] t - \\frac{[[o.k]]}{3} t^3 = [[o.D]]$ mit Technologie lösen. (2) $v\'(t) = -2 \\cdot [[o.k]] \\cdot t$ in km/h².', calc=True)

# ---------------------------------------------------------------- Skatepark b)–c) (2 aus 5)
V = []
for T, vm, (a, b), t0, (c, d) in grid([1.36, 1.2, 1.5, 1.4], [2.9, 2.5, 3.2, 2.7], [(0.5, 1), (0.4, 0.9), (0.3, 0.8), (0.6, 1.1)], [0.3, 0.2, 0.4, 0.25], [(0.6, 1.2), (0.4, 1), (0.5, 1.1)], n=600):
    if b >= T or d >= T:
        continue
    kq = 4 * vm / T ** 2
    v = lambda t: kq * t * (T - t)
    S = lambda t: kq * (T * t * t / 2 - t ** 3 / 3)
    sab = S(b) - S(a)
    vmean = (S(d) - S(c)) / (d - c)
    V.append({'R1': f'Der zwischen $t = {dm(a)}$ s und $t = {dm(b)}$ s zurückgelegte Weg entspricht der Fläche unter dem Graphen von $v$ und beträgt rund ${r(sab, 2)}$ m.',
              'R2': f'$v\'({dm(t0)})$ beschreibt die Beschleunigung der Skaterin zum Zeitpunkt $t = {dm(t0)}$ s in m/s².',
              'R3': f'Die mittlere Geschwindigkeit zwischen $t = {dm(c)}$ s und $t = {dm(d)}$ s beträgt rund ${r(vmean, 2)}$ m/s.',
              'F1': f'Der zwischen $t = {dm(a)}$ s und $t = {dm(b)}$ s zurückgelegte Weg beträgt $v({dm(b)}) - v({dm(a)}) \\approx {r(v(b) - v(a), 2)}$ m.',
              'F2': f'$v\'({dm(t0)})$ beschreibt den bis zum Zeitpunkt $t = {dm(t0)}$ s zurückgelegten Weg in m.',
              'F3': f'Die mittlere Geschwindigkeit zwischen $t = {dm(c)}$ s und $t = {dm(d)}$ s beträgt $\\frac{{v({dm(c)}) + v({dm(d)})}}{{2}} \\approx {r((v(c) + v(d)) / 2, 2)}$ m/s.',
              'F4': f'$v\'({dm(t0)})$ beschreibt die mittlere Beschleunigung im Zeitintervall $\\left[ 0;\\ {dm(t0)} \\right]$.',
              'vx': f'{e(kq, 9)}x({e(T)}-x)', 'T': dm(T), 'Tn': T, 'ym': math.ceil(vm) + 0.5})
G.mc2('skaterin-weg-beschleunigung-mittelwert', 'ms_skatepark-bc-bw', 'Skatepark', 2, 4, TAGS + ['integral', 'ableitung', 'mittlere-geschwindigkeit'], V, 40, 'Skatepark', C3,
      '''Die Geschwindigkeit einer Skaterin wird näherungsweise durch die Funktion $v$ beschrieben; der Graph ist eine nach unten geöffnete Parabel mit den Nullstellen $0$ und $[[o.T]]$ (siehe Abbildung; $t$ in s, $v(t)$ in m/s).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Weg = Fläche unter $v$. $v\'$ ist die momentane Beschleunigung. Mittlere Geschwindigkeit = zurückgelegter Weg durch Zeitdauer.',
      'Zutreffend sind die Aussagen zur Fläche unter dem Graphen, zur Beschleunigung als $v\'$ bzw. zur mittleren Geschwindigkeit als Weg durch Zeit.', nR=3, nF=4, calc=True,
      figs=funcfig('Parabelförmiger Geschwindigkeitsverlauf: Anstieg vom Stillstand zu einem Maximum in der Mitte, danach Abfall auf null.', [('vx', 'v')], ('0', 'o.Tn'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Fallschirmsprung a)–b) (Lückentext)
V = []
for vT, tau, t1, Tz in grid([53, 50, 55, 48, 58], [4, 3.5, 4.5, 5], [1.5, 1, 2, 2.5, 1.2], [55, 50, 60, 45], n=500):
    A = vT * (Tz - tau * (1 - EX(-Tz / tau)))
    g = 9.81
    addgap(V, [f'rund ${r(g * t1, 2)}$ m/s', f'rund ${r(g / 2 * t1 * t1, 2)}$ m/s', f'rund ${r(g * t1 * t1, 2)}$ m/s'],
           [f'die in den ersten ${Tz}$ s zurückgelegte Fallstrecke von rund ${th(round(A, -1))}$ m', f'die mittlere Geschwindigkeit von rund ${th(round(A, -1))}$ m/s in den ersten ${Tz}$ s',
            f'die Fallstrecke von rund ${th(round(A, -1))}$ km in den ersten ${Tz}$ s'],
           t1=dm(t1), Tz=Tz, vx=f'{vT}(1-e^{{-{e(1 / tau)}x}})', ym=vT + 10)
G.gap('fallschirmsprung-fallgesetz-flaeche', 'ms_fallschirmsprung-ab-bw', 'Fallschirmsprung', 1, 3, TAGS + ['freier-fall', 'integral', 'interpretation'], V, 41, 'Fallschirmsprung', C3,
      f'''In den ersten Sekunden nach dem Absprung gilt für einen Fallschirmspringer annähernd das Fallgesetz $s(t) = \\frac{{g}}{{2}} \\cdot t^2$ mit $g = 9{{,}}81$ m/s² ($t$ … Zeit nach dem Absprung in s, $s(t)$ … Fallstrecke in m). Nach $[[o.Tz]]$ s öffnet sich der Fallschirm. Das Diagramm zeigt den (modellhaften) Geschwindigkeitsverlauf bis dahin (Zeit in s, Geschwindigkeit in m/s).

{GAPTXT}

$[[o.t1]]$ s nach dem Absprung beträgt die Geschwindigkeit laut Fallgesetz **(1)**, und der Flächeninhalt zwischen Geschwindigkeitskurve und Zeitachse im Intervall $\\left[ 0;\\ [[o.Tz]] \\right]$ beschreibt **(2)**.''',
      'Geschwindigkeit $= s\'(t) = g \\cdot t$. Die Fläche unter einem Geschwindigkeit-Zeit-Graphen ist ein Weg.',
      '(1) $s\'([[o.t1]]) = 9{,}81 \\cdot [[o.t1]]$. (2) Fläche ≈ Rechtecke/Trapeze abschätzen; Einheit m/s · s = m.',
      figs=funcfig('Geschwindigkeit steigt rasch an und nähert sich einem nahezu konstanten Wert.', [('vx', 'v')], ('0', 'o.Tz'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Bewegung von Roboterarmen b) (1 aus 5, nicht zutreffend)
TRUE = ['$\\int_0^{\\frac{u}{4}} v(t) \\,\\mathrm{d}t = \\int_{\\frac{3u}{4}}^{u} v(t) \\,\\mathrm{d}t$',
        '$\\int_{\\frac{u}{4}}^{\\frac{3u}{4}} v(t) \\,\\mathrm{d}t = 2 \\cdot \\int_{\\frac{u}{2}}^{\\frac{3u}{4}} v(t) \\,\\mathrm{d}t$',
        '$s(u) > s\\left( \\frac{u}{2} \\right)$', '$a\\left( \\frac{u}{4} \\right) + a\\left( \\frac{3u}{4} \\right) = 0$',
        '$a\\left( \\frac{u}{2} \\right) = 0$', '$c = \\frac{d}{2}$', '$A = \\frac{d}{2}$', '$\\omega = \\frac{2\\pi}{u}$', '$s(u) = 2 \\cdot s\\left( \\frac{u}{2} \\right)$']
FALSE = ['$a\\left( \\frac{u}{4} \\right) < a\\left( \\frac{u}{2} \\right)$', '$c = d$', '$\\varphi = 0$', '$\\int_0^{\\frac{u}{4}} v(t) \\,\\mathrm{d}t > \\int_{\\frac{3u}{4}}^{u} v(t) \\,\\mathrm{d}t$',
         '$s(u) = 4 \\cdot s\\left( \\frac{u}{4} \\right)$', '$\\omega = \\frac{\\pi}{u}$', '$a\\left( \\frac{u}{2} \\right) = d$']
V = []
for sd in range(600):
    R = G.R
    add5(V, R.choice(FALSE), R.sample(TRUE, 4))
G.mc('roboterarm-sinusgeschwindigkeit-nicht-zutreffend', 'ms_roboterarm-b', 'Bewegung von Roboterarmen', 3, 4, TAGS + ['winkelfunktion', 'integral', 'symmetrie'], V, 42, 'Bewegung von Roboterarmen', C3,
     '''Ein Roboterarm bewegt ein Werkstück. Die Geschwindigkeit wird modellhaft beschrieben durch $v(t) = A \\cdot \\sin(\\omega \\cdot t + \\varphi) + c$ ($t$ … Zeit mit $t = 0$ für den Beginn der Bewegung; $A, \\omega, \\varphi, c$ … Parameter). Der Graph von $v$ startet bei $v(0) = 0$, steigt auf das Maximum $d$ an der Stelle $\\frac{u}{2}$ und fällt symmetrisch dazu bis $v(u) = 0$ (eine volle Periode, $-\\frac{\\pi}{2} \\le \\varphi < 0$).

Die zugehörige Weg-Zeit-Funktion heißt $s$ (mit $s(0) = 0$), die Beschleunigung-Zeit-Funktion $a$.

Kreuzen Sie die **nicht** zutreffende Aussage an.''',
     'Der Graph ist symmetrisch zu $t = \\frac{u}{2}$. Die Beschleunigung ist die Steigung von $v$: maximal bei $\\frac{u}{4}$, null bei $\\frac{u}{2}$, minimal bei $\\frac{3u}{4}$. Es gilt $v(t) = \\frac{d}{2} - \\frac{d}{2} \\cos\\left( \\frac{2\\pi}{u} t \\right)$.',
     'Nicht zutreffend ist [[o.A]]. Mit $v(t) = \\frac{d}{2} \\sin\\left( \\frac{2\\pi}{u} t - \\frac{\\pi}{2} \\right) + \\frac{d}{2}$ lassen sich alle Aussagen über Symmetrie und Steigung prüfen.', keys='ABCDE', calc=False)
