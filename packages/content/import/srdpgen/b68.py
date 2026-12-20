"""SRDP Bewegungsaufgaben, S. 49–58."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=6861)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=6862)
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


# ---------------------------------------------------------------- Bremsvorgänge e) (2 aus 5)
V = []
for T1, T2, dd in grid([2, 3, 1.5, 2.5, 4], [4, 5, 6, 3.5, 7], [20, 30, 24, 16, 36], n=300):
    if T2 <= T1 + 1:
        continue
    c = dd / T1
    sT = dd + c * (T2 - T1) / 2
    V.append({'R1': f'$c = \\frac{{d}}{{{dm(T1)}}}$', 'R2': f'Für $d = {dd}$ m gilt $s({dm(T2)}) = {r(sT, 2)}$ m.',
              'R3': f'Der Graph von $s$ ist im Intervall $\\left[ {dm(T1)};\\ {dm(T2)} \\right]$ negativ gekrümmt und hat an der Stelle ${dm(T2)}$ eine waagrechte Tangente.',
              'F1': f'$c = {dm(T1)} \\cdot d$', 'F2': f'Für $d = {dd}$ m gilt $s({dm(T2)}) = {r(2 * dd, 2)}$ m.',
              'F3': f'Der Graph von $s$ ist im Intervall $\\left[ {dm(T1)};\\ {dm(T2)} \\right]$ eine Strecke mit kleinerer Steigung als im Intervall $\\left[ 0;\\ {dm(T1)} \\right]$.',
              'F4': f'Der Graph von $s$ ist im Intervall $\\left[ {dm(T1)};\\ {dm(T2)} \\right]$ positiv gekrümmt.',
              'T1': dm(T1), 'T2': dm(T2)})
G.mc2('bewegung-konstant-dann-bremsen-weg', 'ms_bremsvorgaenge-e', 'Bremsvorgänge', 2, 3, TAGS + ['weg-zeit-diagramm', 'geschwindigkeit-zeit-diagramm'], V, 49, 'Bremsvorgänge', C3,
      '''Bei einem Bewegungsvorgang ist die Geschwindigkeit im Zeitintervall $\\left[ 0;\\ [[o.T1]] \\right]$ konstant $c$ (in m/s) und nimmt danach linear ab, bis sie zur Zeit $[[o.T2]]$ s den Wert $0$ erreicht. Der Weg-Zeit-Graph ist im Intervall $\\left[ 0;\\ [[o.T1]] \\right]$ eine Strecke vom Ursprung bis zum Punkt $([[o.T1]] \\mid d)$ ($t$ in s, $s(t)$ in m).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Konstante Geschwindigkeit: $d = c \\cdot [[o.T1]]$. Danach nimmt der Weg weiter zu, aber immer langsamer (Dreiecksfläche unter $v$).',
      'Aus $d = c \\cdot [[o.T1]]$ folgt $c = \\frac{d}{[[o.T1]]}$; im Bremsintervall kommt die Dreiecksfläche $\\frac{c \\cdot ([[o.T2]] - [[o.T1]])}{2}$ dazu; der Graph von $s$ wird flacher und endet waagrecht.', nR=3, nF=4)

# ---------------------------------------------------------------- San Francisco b) (1 aus 4)
V = []
for m, A, w, ph in grid([6, 5, 7, 8], [1.5, 2, 1, 2.5], [0.4, 0.5, 0.6, 0.3, 0.8], [0.8, 1, 0.6, 1.2], n=300):
    tm, tM = (math.pi - ph) / w, (2 * math.pi - ph) / w
    a_, b_ = r(tm, 2), r(tM, 2)
    addmc(V, [f'$\\int_0^{{{b_}}} v(t) \\,\\mathrm{{d}}t$', f'$\\int_0^{{{a_}}} v(t) \\,\\mathrm{{d}}t$', f'$v({b_}) \\cdot {b_}$', f'$\\int_{{{a_}}}^{{{b_}}} v(t) \\,\\mathrm{{d}}t$'],
          m=m, Am=dm(A), w=dm(w), ph=dm(ph), vx=f'{m}+{e(A)}\\cos({e(w)}x+{e(ph)})', xm=round(tM + 2), ym=m + A + 2, tM=b_)
G.mc('lombard-street-weg-bis-maximum', 'ms_san-francisco-b', 'San Francisco', 1, 2, TAGS + ['integral', 'winkelfunktion'], V, 52, 'San Francisco', C3,
     '''Aleksandar zeichnet beim Fahren in einer kurvenreichen Straße seine Geschwindigkeit auf. Sie wird modellhaft beschrieben durch

$v(t) = [[o.m]] + [[o.Am]] \\cdot \\cos([[o.w]] \\cdot t + [[o.ph]])$ ($t$ … Zeit in s, $v(t)$ … Geschwindigkeit in m/s; siehe Abbildung).

Die Geschwindigkeit nimmt zuerst ab und erreicht nach dem Minimum ihren größten Wert zum Zeitpunkt $t \\approx [[o.tM]]$.

Kreuzen Sie den Ausdruck an, mit dem man den bis zum Erreichen der maximalen Geschwindigkeit zurückgelegten Weg berechnen kann.''',
     'Der Weg ist die Fläche unter dem Geschwindigkeit-Zeit-Graphen – vom Beginn bis zum Zeitpunkt des Maximums.',
     'Weg vom Beginn bis zum Maximum: [[o.A]]',
     figs=funcfig('Wellenförmiger Geschwindigkeitsverlauf: zuerst fallend bis zu einem Minimum, dann steigend bis zu einem Maximum.', [('vx', 'v')], ('0', 'o.xm'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Wandern (2) a) (1 aus 4)
V = []
for v1, t1, v2, T in grid([4, 5, 4.5, 3.5, 6], [1.25, 1.5, 1, 2, 0.75], [2, 3, 2.5, 1.5], [3.75, 4, 3.5, 4.5, 3], n=400):
    if T <= t1 + 0.5 or v2 >= v1:
        continue
    S = v1 * t1 + v2 * (T - t1)
    vals = [S / T, (v1 + v2) / 2, (v1 * t1 + v2 * T) / T, S / (T - t1)]
    if not spread(vals, 0.04):
        continue
    hmn = lambda x: f'{int(x)} h {round((x - int(x)) * 60)} min' if x != int(x) else f'{int(x)} h'
    addmc(V, [f'rund ${r(x, 2)}$ km/h' for x in vals], v1=dm(v1), t1=hmn(t1), v2=dm(v2), T=hmn(T))
G.mc('wanderung-mittlere-geschwindigkeit-abschnitte', 'ms_wandern-2-a', 'Wandern (2)', 1, 3, TAGS + ['mittlere-geschwindigkeit'], V, 52, 'Wandern (2)', C1,
     '''Lukas unternimmt eine Wanderung. Zu Beginn wandert er [[o.t1]] lang mit einer konstanten Geschwindigkeit von $[[o.v1]]$ km/h, dann mit einer konstanten Geschwindigkeit von $[[o.v2]]$ km/h weiter. Für die gesamte Wanderung benötigt er [[o.T]].

Kreuzen Sie die mittlere Geschwindigkeit für die gesamte Wanderung an.''',
     'Mittlere Geschwindigkeit = Gesamtweg durch Gesamtzeit. Berechnen Sie zuerst die Wege der beiden Abschnitte.',
     '$\\frac{[[o.v1]] \\cdot t_1 + [[o.v2]] \\cdot (T - t_1)}{T}$ ergibt [[o.A]].', calc=True,
     mist=[('B', 'Mittelwert der beiden Geschwindigkeiten gebildet.', 'Die Abschnitte dauern verschieden lang – es muss gewichtet werden.')])

# ---------------------------------------------------------------- Wandern (2) b) (Lückentext)
V = []
for a3, a2, a1, vt in grid([0.32, 0.3, 0.35, 0.28], [2.32, 2.2, 2.5, 2.1], [7.08, 6.8, 7.5, 6.5], [5, 4.5, 5.5, 4], n=400):
    tmin = 2 * a2 / (6 * a3)
    vmin = 3 * a3 * tmin ** 2 - 2 * a2 * tmin + a1
    if vmin >= vt - 0.3 or vmin <= 0.5 or tmin > 4:
        continue
    A_, B_, C_ = 3 * a3, -2 * a2, a1 - vt
    D = B_ * B_ - 4 * A_ * C_
    x1, x2 = (-B_ - math.sqrt(D)) / (2 * A_), (-B_ + math.sqrt(D)) / (2 * A_)
    if x1 < 0 or x2 > 4.5:
        continue
    s = lambda t: a3 * t ** 3 - a2 * t * t + a1 * t
    addgap(V, [f'rund ${r(tmin, 2)}$ h', f'rund ${r(a2 / (3 * a3) * 2, 2)}$ h', f'rund ${r(solve(lambda t: s(t) - vt, 0, 4.5), 2)}$ h'],
           [f'$\\left[ {r(x1, 2)};\\ {r(x2, 2)} \\right]$', f'$\\left[ 0;\\ {r(x1, 2)} \\right]$', f'$\\left[ {r(x2, 2)};\\ 4{{,}}5 \\right]$'],
           a3=dm(a3), a2=dm(a2), a1=dm(a1), vt=dm(vt), sx=f'{e(a3)}x^3-{e(a2)}x^2+{e(a1)}x', ym=math.ceil(s(4.5)) + 2)
G.gap('wanderung-polynom-geringste-geschwindigkeit', 'ms_wandern-2-b', 'Wandern (2)', 2, 4, TAGS + ['ableitung', 'ungleichung', 'polynomfunktion'], V, 52, 'Wandern (2)', C1,
      f'''Der von Lena bei einer Wanderung zurückgelegte Weg wird beschrieben durch

$s(t) = [[o.a3]] \\cdot t^3 - [[o.a2]] \\cdot t^2 + [[o.a1]] \\cdot t$ mit $0 \\le t \\le 4{{,}}5$ ($t$ … Zeit in h, $s(t)$ … Weg in km; siehe Abbildung).

{GAPTXT}

Lena wandert nach **(1)** mit der geringsten Geschwindigkeit, und mit einer Geschwindigkeit von höchstens $[[o.vt]]$ km/h wandert sie im Zeitintervall **(2)**.''',
      'Geschwindigkeit $= s\'(t)$. Geringste Geschwindigkeit: $s\'\'(t) = 0$. Für das Intervall die Ungleichung $s\'(t) \\le [[o.vt]]$ lösen.',
      '(1) $s\'\'(t) = 6 \\cdot [[o.a3]] \\cdot t - 2 \\cdot [[o.a2]] = 0$. (2) $s\'(t) = [[o.vt]]$ hat zwei Lösungen; dazwischen ist $s\'(t) \\le [[o.vt]]$.',
      figs=funcfig('Steigender Weg-Zeit-Graph, zuerst negativ, dann positiv gekrümmt.', [('sx', 's')], ('0', '4.5'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Fahrzeugtests (3) b) (Lückentext)
V = []
for vm, k, (k1, k2), T in grid([50, 45, 55, 40], [0.1123, 0.1, 0.12, 0.09, 0.13], [(40, 100), (30, 80), (50, 100), (0, 100), (20, 90)], [10, 8, 12, 5], n=500):
    t = lambda vk: -LN(1 - vk / 3.6 / vm) / k
    dt = t(k2) - t(k1)
    A = vm * (T - (1 - EX(-k * T)) / k)
    addgap(V, [f'rund ${r(dt, 2)}$ s', f'rund ${r(t(k2), 2)}$ s' if k1 else f'rund ${r(t(k2) / 2, 2)}$ s', f'rund ${r((k2 - k1) / 3.6 / (vm * k), 2)}$ s'],
           [f'der in den ersten ${T}$ s zurückgelegte Weg von rund ${r(A, 1)}$ m', f'die Geschwindigkeit nach ${T}$ s von rund ${r(A, 1)}$ m/s',
            f'die mittlere Geschwindigkeit in den ersten ${T}$ s von rund ${r(A, 1)}$ m/s'],
           vm=vm, k=dm(k), k1=k1, k2=k2, T=T)
G.gap('elektroauto-beschleunigungszeit-flaeche', 'ms_fahrzeugtests-3-b', 'Fahrzeugtests (3)', 2, 4, TAGS + ['exponentialfunktion', 'integral', 'einheiten'], V, 54, 'Fahrzeugtests (3)', C3,
      f'''Bei einem Beschleunigungstest eines Elektroautos ergibt sich die Geschwindigkeit-Zeit-Funktion

$v(t) = [[o.vm]] \\cdot (1 - e^{{-[[o.k]] \\cdot t}})$ ($t$ … Zeit nach dem Start in s, $v(t)$ … Geschwindigkeit in m/s).

{GAPTXT}

Für die Beschleunigung von $[[o.k1]]$ km/h auf $[[o.k2]]$ km/h benötigt das Auto **(1)**, und der Flächeninhalt zwischen dem Graphen von $v$ und der Zeitachse im Intervall $\\left[ 0;\\ [[o.T]] \\right]$ beschreibt **(2)**.''',
      'Geschwindigkeiten zuerst in m/s umrechnen (durch $3{,}6$), dann $v(t) = \\dots$ jeweils nach $t$ lösen. Fläche unter $v$: m/s · s = m.',
      '(1) $t = -\\frac{\\ln(1 - v/[[o.vm]])}{[[o.k]]}$ für beide Geschwindigkeiten, Differenz bilden. (2) $\\int_0^{[[o.T]]} v(t) \\,\\mathrm{d}t$ ist ein Weg in m.', calc=True)

# ---------------------------------------------------------------- Distelsamen c) (1 aus 5, nicht zutreffend)
V = []
for vm, k, t1, t2, tq in grid([5, 4, 6, 4.5], [1.8, 2, 2.5, 1.5, 3], [0.5, 0.25, 0.4], [1, 1.5, 0.8], [0.5, 0.4, 0.6], n=300):
    if t2 <= t1:
        continue
    v = lambda t: vm * (1 - EX(-k * t))
    S = vm * (tq - (1 - EX(-k * tq)) / k)
    ma = v(tq) / tq
    true = ['Die Beschleunigung des Distelsamens nähert sich dem Wert $0$ cm/s².', f'Die Beschleunigung zur Zeit $t = {dm(t1)}$ s ist größer als zur Zeit $t = {dm(t2)}$ s.',
            f'Der Distelsamen legt im Zeitintervall $\\left[ 0\\text{{ s}};\\ {dm(tq)}\\text{{ s}} \\right]$ rund ${r(S, 2)}$ cm zurück.',
            'Die zugehörige Beschleunigung-Zeit-Funktion ist streng monoton fallend.', f'Die mittlere Beschleunigung im Zeitintervall $\\left[ 0\\text{{ s}};\\ {dm(tq)}\\text{{ s}} \\right]$ beträgt rund ${r(ma, 1)}$ cm/s².']
    false = ['Die zugehörige Beschleunigung-Zeit-Funktion ist streng monoton steigend.', f'Die Beschleunigung zur Zeit $t = {dm(t1)}$ s ist kleiner als zur Zeit $t = {dm(t2)}$ s.',
             f'Der Distelsamen legt im Zeitintervall $\\left[ 0\\text{{ s}};\\ {dm(tq)}\\text{{ s}} \\right]$ rund ${r(v(tq) * tq, 2)}$ cm zurück.',
             f'Die Beschleunigung des Distelsamens nähert sich dem Wert ${dm(vm)}$ cm/s².', f'Die mittlere Beschleunigung im Zeitintervall $\\left[ 0\\text{{ s}};\\ {dm(tq)}\\text{{ s}} \\right]$ beträgt rund ${r(v(tq) * tq, 1)}$ cm/s².']
    add5t(V, true, ['lim', 'cmp', 'weg', 'mono', 'ma'], false, ['mono', 'cmp', 'weg', 'lim', 'ma'], G.R, n=2,
          vm=dm(vm), vx=f'{e(vm)}(1-e^{{-{e(k)}x}})', ym=vm + 1)
G.mc('distelsamen-geschwindigkeit-nicht-zutreffend', 'ms_distelsamen-c', 'Distelsamen', 2, 4, TAGS + ['beschleunigung', 'integral', 'exponentialfunktion'], V, 54, 'Distelsamen', C3,
     '''Ein Distelsamen fällt aus einer bestimmten Höhe senkrecht herab. Seine Geschwindigkeit wird durch eine streng monoton steigende Funktion $v$ modelliert, die sich asymptotisch dem Wert $[[o.vm]]$ cm/s nähert (siehe Abbildung; $t$ in s, $v(t)$ in cm/s).

Kreuzen Sie die **nicht** zutreffende Aussage an.''',
     'Die Beschleunigung ist die Steigung von $v$: Der Graph wird immer flacher. Weg = Fläche unter $v$; mittlere Beschleunigung = Geschwindigkeitsänderung durch Zeitdauer.',
     'Nicht zutreffend ist: [[o.A]]', keys='ABCDE', calc=True,
     figs=funcfig('Geschwindigkeit steigt vom Ursprung steil an und nähert sich asymptotisch einem Grenzwert.', [('vx', 'v')], ('0', '5'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Stau a)–b) (2 aus 5)
V = []
for a3, a2 in grid([0.08, 0.06, 0.1, 0.05, 0.12, 0.09], [1.2, 1, 1.5, 0.9, 1.8, 0.75], n=300):
    tv = a2 / (3 * a3)
    vmax = -3 * a3 * tv ** 2 + 2 * a2 * tv
    if not 3 <= vmax <= 15:
        continue
    V.append({'R1': f'Die maximale Geschwindigkeit des Autos $A$ beträgt ${r(vmax, 2)}$ m/s.',
              'R2': 'Im Schnittpunkt der Graphen von $v_A$ und $v_B$ haben beide Autos zum Zeitpunkt $t_1$ die gleiche Geschwindigkeit.',
              'R3': 'Der Weg-Zeit-Graph eines Autos, dessen Geschwindigkeit in den ersten $3$ s zu- und danach abnimmt, ist zuerst positiv und dann negativ gekrümmt.',
              'F1': f'Die maximale Geschwindigkeit des Autos $A$ beträgt ${r(-a3 * tv ** 3 + a2 * tv * tv, 2)}$ m/s.',
              'F2': 'Im Schnittpunkt der Graphen von $v_A$ und $v_B$ haben beide Autos zum Zeitpunkt $t_1$ den gleichen Weg zurückgelegt.',
              'F3': 'Im Schnittpunkt der Graphen von $v_A$ und $v_B$ holt das Auto $B$ das Auto $A$ ein.',
              'F4': 'Der Weg-Zeit-Graph eines Autos, dessen Geschwindigkeit in den ersten $3$ s zu- und danach abnimmt, ist zuerst negativ und dann positiv gekrümmt.',
              'a3': dm(a3), 'a2': dm(a2), 'T': r(2 * a2 / (3 * a3), 2)})
G.mc2('stau-maximale-geschwindigkeit-schnittpunkt', 'ms_stau-ab', 'Stau', 2, 4, TAGS + ['ableitung', 'kruemmung', 'interpretation'], V, 56, 'Stau', C1,
      '''Zwei Autos $A$ und $B$ stehen im Stau hintereinander, beschleunigen und bremsen wieder ab. Die Weg-Zeit-Funktion des Autos $A$ lautet

$s_A(t) = -[[o.a3]] \\cdot t^3 + [[o.a2]] \\cdot t^2$ mit $0 \\le t \\le [[o.T]]$ ($t$ in s, $s_A(t)$ in m).

Die Graphen der Geschwindigkeit-Zeit-Funktionen $v_A$ und $v_B$ sind nach unten geöffnete Parabeln; $B$ fährt später los, und die Graphen schneiden einander zum Zeitpunkt $t_1$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Maximale Geschwindigkeit: $s_A\'\'(t) = 0$, dann $s_A\'$ berechnen. Ein Schnittpunkt von Geschwindigkeitsgraphen sagt nichts über die Wege aus. Zunehmende Geschwindigkeit ↔ positiv gekrümmter Weg-Zeit-Graph.',
      'Zutreffend sind die Aussagen zur maximalen Geschwindigkeit, zur gleichen Geschwindigkeit im Schnittpunkt bzw. zur Krümmung (zuerst positiv, dann negativ).', nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Olympische Sommerspiele 2008 a) (Zuordnung)
V = []
for vB, kB, vT, kT, (t1, t2), tz in grid([12.151, 12.0, 12.3], [0.684, 0.7, 0.66], [12.15, 11.9, 12.05], [0.601, 0.58, 0.62], [(5, 8), (4, 7), (6, 9), (3, 6)], [9.69, 9.8, 9.75], n=600):
    sB = lambda t: vB * (t - (1 - EX(-kB * t)) / kB)
    sT = lambda t: vT * (t - (1 - EX(-kT * t)) / kT)
    if abs(sB(tz) - 100) > 3:
        continue
    acc = vB * kB * EX(-kB)
    mv = (sB(t2) - sB(t1)) / (t2 - t1)
    gap = 100 - sT(tz)
    if gap <= 0.3:
        continue
    vals = [acc, mv, gap, sB(2), vB * kB, sB(t2) - sB(t1)]
    if not spread(vals, 0.05):
        continue
    V.append({'vB': dm(vB), 'kB': dm(kB), 'vT': dm(vT), 'kT': dm(kT), 't1': t1, 't2': t2, 'tz': dm(tz),
              'l1': 'Beschleunigung von Bolt $1$ s nach dem Start in m/s²', 'l2': f'$\\frac{{1}}{{{t2} - {t1}}} \\cdot \\int_{{{t1}}}^{{{t2}}} v_B(t) \\,\\mathrm{{d}}t$ in m/s',
              'l3': 'Entfernung von Thompson zur Ziellinie, als Bolt sie überquert, in m', 'l4': 'von Bolt in den ersten $2$ s zurückgelegter Weg in m',
              **{f'r{i + 1}': f'$\\approx {r(x, 2)}$' for i, x in enumerate(vals)}})
G.match('sprint-modell-groessen-zuordnen', 'ms_olympia-peking-a', 'Olympische Sommerspiele 2008 in Peking', 2, 4, TAGS + ['exponentialfunktion', 'integral', 'ableitung'], V, 57, 'Olympische', C3,
        '''Die Geschwindigkeiten zweier Läufer bei einem 100-Meter-Lauf werden modellhaft beschrieben durch

$v_B(t) = [[o.vB]] \\cdot (1 - e^{-[[o.kB]] \\cdot t})$ (Bolt) und $v_T(t) = [[o.vT]] \\cdot (1 - e^{-[[o.kT]] \\cdot t})$ (Thompson)

($t$ … Zeit ab dem Start in s, $v(t)$ in m/s). Bolt überquert die Ziellinie $[[o.tz]]$ s nach dem Start.

Ordnen Sie den vier Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        'Beschleunigung $= v_B\'$. Der Ausdruck mit dem Integral ist eine mittlere Geschwindigkeit. Für Thompson: $100 - \\int_0^{[[o.tz]]} v_T(t) \\,\\mathrm{d}t$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- Torre de Collserola a)–c) (Lückentext)
V = []
for vm, T1, T2, T3 in grid([1.2, 1, 1.5, 1.4, 0.8], [30, 20, 25, 15], [105, 90, 100, 80, 120], [150, 130, 140, 160], n=500):
    if not T1 < T2 < T3 or T3 - T2 < 20:
        continue
    k = -vm / (T3 - T2)
    S = vm * (T1 / 2 + (T2 - T1) + (T3 - T2) / 2)
    addgap(V, [f'$k \\approx {r(k, 4)}$ m/s²; die Geschwindigkeit nimmt pro Sekunde um rund ${r(-k, 4)}$ m/s ab',
               f'$k \\approx {r(k, 4)}$ m/s; der Aufzug legt pro Sekunde um rund ${r(-k, 4)}$ m weniger zurück',
               f'$k \\approx {r(-k, 4)}$ m/s²; die Geschwindigkeit nimmt pro Sekunde um rund ${r(-k, 4)}$ m/s zu'],
           [f'rund ${r(S, 1)}$ m', f'rund ${r(vm * T3, 1)}$ m', f'rund ${r(vm * (T2 - T1) + vm * (T3 - T2) / 2, 1)}$ m'],
           vm=dm(vm), T1=T1, T2=T2, T3=T3, **pl('q', [(T2, vm), (T3, 0)]), **pl('p', [(T1 * i / 6, vm * (3 * (i / 6) ** 2 - 2 * (i / 6) ** 3)) for i in range(7)] + [(T2, vm)]), ym=round(vm * 1.3, 2), xm=T3 + 10)
G.gap('aufzug-steigung-gesamtweg', 'ms_torre-collserola-ac', 'Torre de Collserola', 2, 4, TAGS + ['beschleunigung', 'integral', 'weg'], V, 57, 'Torre de Collserola', C3,
      f'''Ein Aufzug fährt senkrecht nach oben. Seine Geschwindigkeit steigt im Zeitintervall $\\left[ 0;\\ [[o.T1]] \\right]$ gemäß einer Polynomfunktion 3. Grades vom Stillstand auf $[[o.vm]]$ m/s (mit waagrechten Tangenten an beiden Rändern), bleibt bis $[[o.T2]]$ s konstant und nimmt dann linear ab, bis der Aufzug nach $[[o.T3]]$ s steht (siehe Abbildung; $t$ in s, $v(t)$ in m/s). Für das erste Intervall gilt $\\int_0^{{[[o.T1]]}} v(t) \\,\\mathrm{{d}}t = \\frac{{[[o.vm]] \\cdot [[o.T1]]}}{{2}}$.

{GAPTXT}

Für die Steigung $k$ der Geschwindigkeit-Zeit-Funktion im Intervall $\\left[ [[o.T2]];\\ [[o.T3]] \\right]$ gilt **(1)**, und der insgesamt zurückgelegte Weg beträgt **(2)**.''',
      'Steigung $= \\frac{\\Delta v}{\\Delta t}$ in m/s². Gesamtweg = Fläche unter dem Graphen: erster Abschnitt laut Angabe, dann Rechteck und Dreieck.',
      '(1) $k = \\frac{0 - [[o.vm]]}{[[o.T3]] - [[o.T2]]}$; negativ, also Abnahme der Geschwindigkeit. (2) $\\frac{[[o.vm]] \\cdot [[o.T1]]}{2} + [[o.vm]] \\cdot ([[o.T2]] - [[o.T1]]) + \\frac{[[o.vm]] \\cdot ([[o.T3]] - [[o.T2]])}{2}$.',
      figs=polyfig('Geschwindigkeit steigt S-förmig bis zum Höchstwert, bleibt konstant und fällt dann linear auf null.', [('p', 8), ('q', 2)],
                   ("{ calc: '0' }", "{ calc: 'o.xm' }"), ("{ calc: '0' }", "{ calc: 'o.ym' }"), 't in s', 'v in m/s'), calc=True)

# ---------------------------------------------------------------- Winterliche Fahrbahnverhältnisse a) (Lückentext)
V = []
for v0, tS, tT in grid([10, 12, 15, 8, 14], [7, 6, 8, 5.5, 9], [2.5, 2, 3, 1.5, 3.5], n=400):
    if tT >= tS - 1:
        continue
    aS = -v0 / tS
    d = v0 * (tS - tT) / 2
    addgap(V, [f'rund ${r(aS, 2)}$ m/s²', f'rund ${r(-v0 / tT, 2)}$ m/s²', f'rund ${r(-tS / v0, 2)}$ m/s²'],
           [f'${r(d, 2)}$ m', f'${r(v0 * (tS - tT), 2)}$ m', f'${r(v0 * tS / 2, 2)}$ m'], v0=v0, tS=dm(tS), tT=dm(tT), tSn=tS, tTn=tT, xm=tS + 1, ym=v0 + 1,
           **pl('s', [(0, v0), (tS, 0)]), **pl('t', [(0, v0), (tT, 0)]))
G.gap('winterfahrbahn-bremsbeschleunigung-bremswegdifferenz', 'ms_winterliche-fahrbahn-a', 'Winterliche Fahrbahnverhältnisse im Straßenverkehr', 1, 3, TAGS + ['beschleunigung', 'weg', 'lineare-funktion'], V, 58, 'Winterliche', C3,
      f'''Die Bremswege eines PKW auf schneebedeckter und auf trockener Fahrbahn werden verglichen. Die Geschwindigkeit nimmt jeweils linear von $[[o.v0]]$ m/s bis zum Stillstand ab: auf schneebedeckter Fahrbahn in $[[o.tS]]$ s ($v_S$), auf trockener Fahrbahn in $[[o.tT]]$ s ($v_T$) (siehe Abbildung; $t$ in s, $v$ in m/s). Der Bremsweg ist die Strecke vom Reagieren der Bremse ($t = 0$) bis zum Stillstand.

{GAPTXT}

Die (negative) Beschleunigung auf schneebedeckter Fahrbahn beträgt **(1)**, und der Bremsweg auf schneebedeckter Fahrbahn ist um **(2)** länger als auf trockener Fahrbahn.''',
      'Beschleunigung = Steigung des Geschwindigkeit-Zeit-Graphen. Bremsweg = Dreiecksfläche unter dem Graphen.',
      '(1) $\\frac{0 - [[o.v0]]}{[[o.tS]]}$. (2) $\\frac{[[o.v0]] \\cdot [[o.tS]]}{2} - \\frac{[[o.v0]] \\cdot [[o.tT]]}{2}$.',
      figs=polyfig('Zwei fallende Geraden vom selben Anfangswert: v_T erreicht früher null als v_S.', [('s', 2), ('t', 2)],
                   ("{ calc: '0' }", "{ calc: 'o.xm' }"), ("{ calc: '0' }", "{ calc: 'o.ym' }"), 't in s', 'v in m/s'))
