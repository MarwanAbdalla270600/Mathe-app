"""SRDP Bewegungsaufgaben, S. 66–71."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=7061)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=7062)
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


# ---------------------------------------------------------------- Zeit-Geschwindigkeit-Diagramm b) (1 aus 4)
V = []
for T, vT, tm in grid([6, 5, 8, 4, 7], [12, 10, 15, 9, 14], [3, 2.5, 4, 2, 3.5], n=300):
    if abs(tm - T / 2) > 1.01 or tm >= T:
        continue
    eq1 = f'{T ** 3}p + {T * T}q + {T}r = {vT}'
    addmc(V, [f'${eq1}$, $\\; r = 0$, $\\; {r(6 * tm, 2)}p + 2q = 0$', f'${eq1}$, $\\; r = 0$, $\\; {3 * T * T}p + {2 * T}q + r = 0$',
              f'${eq1}$, $\\; r = 0$, $\\; {r(3 * tm * tm, 2)}p + {r(2 * tm, 2)}q + r = 0$', f'${eq1}$, $\\; {T * T}p + {T}q + r = 0$, $\\; {r(6 * tm, 2)}p + 2q = 0$'],
          T=T, vT=vT, tm=dm(tm))
G.mc('pkw-geschwindigkeit-gleichungssystem-bedingungen', 'ms_zeit-geschwindigkeit-diagramm-b', 'Zeit-Geschwindigkeit-Diagramm', 2, 4, TAGS + ['gleichungssystem', 'polynomfunktion', 'umkehraufgabe'], V, 66, 'Zeit-Geschwindigkeit-Diagramm', C1,
     '''Für die Geschwindigkeit eines PKW gilt $v_1(t) = p \\cdot t^3 + q \\cdot t^2 + r \\cdot t$ für $t \\in \\left[ 0;\\ [[o.T]] \\right]$ ($t$ in s, $v_1(t)$ in m/s). Außerdem gilt:

- Zum Zeitpunkt $t = [[o.T]]$ beträgt die Geschwindigkeit $[[o.vT]]$ m/s.
- Zum Zeitpunkt $t = 0$ beträgt die Beschleunigung $0$ m/s².
- Zum Zeitpunkt $t = [[o.tm]]$ hat die Beschleunigung ihren maximalen Wert.

Kreuzen Sie das Gleichungssystem an, mit dem $p$, $q$ und $r$ berechnet werden können.''',
     'Beschleunigung $= v_1\'$; maximale Beschleunigung: $v_1\'\'(t) = 0$. $v_1\'(0) = r$.',
     '$v_1([[o.T]]) = [[o.vT]]$, $v_1\'(0) = 0 \\Rightarrow r = 0$, $v_1\'\'([[o.tm]]) = 0$: [[o.A]]',
     mist=[('B', 'Waagrechte Tangente bei $t = [[o.T]]$ angenommen.', 'Gegeben ist das Maximum der Beschleunigung bei $t = [[o.tm]]$, also $v_1\'\'([[o.tm]]) = 0$.'),
           ('C', '$v_1\'([[o.tm]]) = 0$ statt $v_1\'\'([[o.tm]]) = 0$ verwendet.', 'Maximum der Beschleunigung heißt: Ableitung der Beschleunigung ist null.')])

# ---------------------------------------------------------------- Fallschirmsprung a)–c) (Zuordnung)
V = []
for vT, tau, H, T, t9 in grid([56, 50, 60, 54], [4, 5, 3.5, 4.5], [4000, 3500, 4500, 3000], [30, 25, 35], [9, 8, 10, 6], n=500):
    v1 = lambda t: vT - vT * EX(-t / tau)
    w = (v1(10) - v1(5)) / 5
    t1 = -tau * LN(w * tau / vT)
    hO = H - (vT * T - vT * tau * (1 - EX(-T / tau)))
    dv = 9.81 * t9 - v1(t9)
    pc = (9.81 - vT / tau * EX(-t9 / tau)) / 9.81 * 100
    vals = [w, hO, dv, pc, t1, 9.81 * t9]
    if not spread(vals, 0.05):
        continue
    V.append({'vT': vT, 'tau': dm(tau), 'H': th(H), 'T': T, 't9': t9,
              'l1': '$w = \\frac{v_1(10) - v_1(5)}{10 - 5}$ in m/s²', 'l2': 'Höhe über Grund beim Öffnen des Fallschirms in m',
              'l3': f'um so viel m/s ist $v_1({t9})$ kleiner als die Geschwindigkeit ohne Luftwiderstand', 'l4': f'um so viel Prozent ist die Beschleunigung nach ${t9}$ s geringer als ohne Luftwiderstand',
              **{f'r{i + 1}': f'$\\approx {r(x, 2)}$' for i, x in enumerate(vals)}})
G.match('fallschirm-luftwiderstand-groessen-zuordnen', 'ms_fallschirmsprung-abc-bw67', 'Fallschirmsprung', 3, 5, TAGS + ['exponentialfunktion', 'integral', 'prozent'], V, 67, 'Fallschirmsprung', C3,
        '''Bei einem Fallschirmsprung aus $[[o.H]]$ m Höhe über Grund wird der Fallschirm $[[o.T]]$ s nach dem Absprung geöffnet. Bis dahin gilt unter Berücksichtigung des Luftwiderstands

$v_1(t) = [[o.vT]] - [[o.vT]] \\cdot e^{-\\frac{t}{[[o.tau]]}}$ ($t$ … Zeit nach dem Absprung in s, $v_1(t)$ … Fallgeschwindigkeit in m/s; lotrechter Sprung).

Ohne Luftwiderstand hätte der Springer die Anfangsgeschwindigkeit $0$ m/s und die konstante Beschleunigung $9{,}81$ m/s².

Ordnen Sie den vier Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        '$w$ ist eine mittlere Beschleunigung. Höhe beim Öffnen: $[[o.H]] - \\int_0^{[[o.T]]} v_1(t) \\,\\mathrm{d}t$. Ohne Luftwiderstand: $v = 9{,}81 \\cdot t$, Beschleunigung konstant $9{,}81$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- Aufzugsfahrt b)–c) (2 aus 5)
V = []
for A, c, t0 in grid([0.6, 0.5, 0.8, 0.4, 0.7, 0.3], [2, 2.5, 1.5, 3], [1, 0.5, 0.25], n=400):
    ruck = A * (6 * t0 - 6 * t0 * t0)
    ok = abs(ruck) <= 1
    a_tex = f'{dm(A)} \\cdot t^2 \\cdot (3 - 2t)'
    V.append({'R1': f'Die Geschwindigkeitszunahme im Zeitintervall $\\left[ 0;\\ {dm(c + 1)} \\right]$ beträgt ${r(A * c, 3)}$ m/s.',
              'R2': f'Der Ruck zum Zeitpunkt $t = {dm(t0)}$ beträgt ${r(ruck, 3)}$ m/s³; die Bedingung wird {"eingehalten" if ok else "nicht eingehalten"}.',
              'R3': 'Die Flächen zwischen dem Graphen der Beschleunigung und der Zeitachse in der Anfahr- und in der Bremsphase sind gleich groß, weil der Aufzug am Anfang und am Ende stillsteht.',
              'F1': f'Die Geschwindigkeitszunahme im Zeitintervall $\\left[ 0;\\ {dm(c + 1)} \\right]$ beträgt ${r(A * (c + 1), 3)}$ m/s.',
              'F2': f'Der Ruck zum Zeitpunkt $t = {dm(t0)}$ beträgt ${r(A * t0 * t0 * (3 - 2 * t0), 3)}$ m/s³; die Bedingung wird eingehalten.',
              'F3': 'Die Flächen zwischen dem Graphen der Beschleunigung und der Zeitachse in der Anfahr- und in der Bremsphase sind gleich groß, weil beide Phasen gleich lang dauern.',
              'F4': f'Die Höchstgeschwindigkeit wird zum Zeitpunkt $t = 1$ erreicht, weil dort die Beschleunigung den Wert ${dm(A)}$ m/s² erreicht.',
              'A': dm(A), 'c': dm(c), 'c1': dm(c + 1), 'atex': a_tex})
G.mc2('aufzug-beschleunigung-ruck-flaechen', 'ms_aufzugsfahrt-bc', 'Aufzugsfahrt', 3, 5, TAGS + ['integral', 'ableitung', 'beschleunigung'], V, 68, 'Aufzugsfahrt', C3,
      '''Die Beschleunigung eines Aufzugs wird in der Anfahrphase beschrieben durch ($t$ in s, $a_1(t)$ in m/s²)

$a_1(t) = [[o.atex]]$ für $0 \\le t < 1$, $\\quad a_1(t) = [[o.A]]$ für $1 \\le t < [[o.c]]$, $\\quad a_1(t) = [[o.A]] \\cdot (t - [[o.c1]])^2 \\cdot (2 (t - [[o.c]]) \\cdot (-1) + 3) \\cdot \\frac{1}{1}$ … fällt symmetrisch zum Anstieg im Intervall $\\left[ [[o.c]];\\ [[o.c1]] \\right]$ auf $0$.

Danach fährt der Aufzug mit konstanter Geschwindigkeit und bremst am Ende bis zum Stillstand. Der *Ruck* ist die momentane Änderungsrate der Beschleunigung; er soll Werte zwischen $-1$ m/s³ und $1$ m/s³ annehmen.

Kreuzen Sie die beiden zutreffenden Aussagen an.'''.replace(' $\\quad a_1(t) = [[o.A]] \\cdot (t - [[o.c1]])^2 \\cdot (2 (t - [[o.c]]) \\cdot (-1) + 3) \\cdot \\frac{1}{1}$ … fällt', ' und $a_1$ fällt'),
      'Geschwindigkeitszunahme = Fläche unter $a_1$; Anstieg und Abfall liefern je die Hälfte eines Rechtecks der Breite $1$. Ruck $= a_1\'(t)$.',
      'Fläche: $\\frac{[[o.A]]}{2} + [[o.A]] \\cdot ([[o.c]] - 1) + \\frac{[[o.A]]}{2}$. Ruck: $a_1\'(t) = [[o.A]] \\cdot (6t - 6t^2)$. Gleiche Flächen: Geschwindigkeitszunahme und -abnahme heben einander auf.', nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Flugzeuge (2) b) (Lückentext)
V = []
for a, b, vk in grid([1, 1.2, 0.8, 1.5, 2], [5, 4, 6, 3, 8], [90, 100, 108, 120, 144], n=300):
    vs = vk / 3.6
    tl = (vs - b) / (2 * a)
    if tl <= 2:
        continue
    sl = a * tl * tl + b * tl
    tw = solve(lambda t: a * t * t + b * t - vk, 0, 200)
    addgap(V, [f'$t = {r(tl, 2)}$ s', f'$t = {r((vk - b) / (2 * a), 2)}$ s', f'$t = {r(tw, 2)}$ s'],
           [f'rund ${r(sl, 1)}$ m', f'rund ${r(vs * tl, 1)}$ m', f'rund ${r(a * ((vk - b) / (2 * a)) ** 2 + b * (vk - b) / (2 * a), 1)}$ m'],
           a=dm(a), b=dm(b), vk=vk)
G.gap('flugzeug-startbahn-abhebezeitpunkt-weg', 'ms_flugzeuge-2-b-bw', 'Flugzeuge (2)', 2, 3, TAGS + ['ableitung', 'einheiten', 'quadratische-funktion'], V, 69, 'Flugzeuge (2)', C1,
      f'''Der bis zum Abheben auf der Startbahn zurückgelegte Weg eines Flugzeugs wird beschrieben durch

$s(t) = [[o.a]] \\cdot t^2 + [[o.b]] \\cdot t$ ($t$ … Zeit seit Beginn des Startvorgangs in s, $s(t)$ … Weg in m).

Das Flugzeug hebt bei einer Geschwindigkeit von $[[o.vk]]$ km/h ab.

{GAPTXT}

Das Flugzeug hebt zum Zeitpunkt **(1)** ab und legt bis dahin auf der Startbahn **(2)** zurück.''',
      'Geschwindigkeit $= s\'(t)$ in m/s. Rechnen Sie $[[o.vk]]$ km/h in m/s um (durch $3{,}6$).',
      '(1) $s\'(t) = 2 \\cdot [[o.a]] \\cdot t + [[o.b]] = \\frac{[[o.vk]]}{3{,}6}$. (2) Diesen Zeitpunkt in $s$ einsetzen.', calc=True)

# ---------------------------------------------------------------- Testfahrten a)–b) (2 aus 5)
V = []
for vL, T1, T2, D, (vm, ta, tb) in grid([20, 18, 15, 24], [5, 4, 6], [10, 9, 12], [70, 60, 50, 80], [(25, 10, 30), (20, 8, 24), (30, 12, 36), (24, 6, 20)], n=500):
    if T2 <= T1 + 2:
        continue
    k = vL / (2 * (T2 - T1))
    S = lambda t: vL * t if t <= T1 else vL * T1 + vL * (t - T1) - k * (t - T1) ** 2
    Send = S(T2)
    if D >= Send - 20:
        continue
    t0 = solve(lambda t: S(t) - (Send - D), 0, T2)
    vmean = D / (T2 - t0)
    V.append({'R1': f'Die mittlere Geschwindigkeit auf den letzten ${D}$ m der ersten Testfahrt beträgt rund ${r(vmean, 2)}$ m/s.',
              'R2': f'Der Graph von $v_1$ ist im Intervall $\\left[ {T1};\\ {T2} \\right]$ eine fallende Strecke von $({T1} \\mid {vL})$ nach $({T2} \\mid 0)$.',
              'R3': f'Bei der zweiten Testfahrt beträgt die Beschleunigung im Zeitintervall $\\left[ {ta};\\ {tb} \\right]$ rund ${r(-vm / (tb - ta), 3)}$ m/s².',
              'F1': f'Die mittlere Geschwindigkeit auf den letzten ${D}$ m der ersten Testfahrt beträgt rund ${r(D / (T2 - T1), 2)}$ m/s.',
              'F2': f'Der Graph von $v_1$ ist im Intervall $\\left[ {T1};\\ {T2} \\right]$ ein Parabelbogen mit Scheitel bei $t = {T2}$.',
              'F3': f'Bei der zweiten Testfahrt beträgt die Beschleunigung im Zeitintervall $\\left[ {ta};\\ {tb} \\right]$ rund ${r(-vm / tb, 3)}$ m/s².',
              'F4': f'Der Graph von $v_1$ ist im Intervall $\\left[ 0;\\ {T1} \\right]$ eine steigende Strecke.',
              'vL': vL, 'T1': T1, 'T2': T2, 'Se': r(Send, 1), 'vm': vm, 'ta': ta, 'tb': tb})
G.mc2('testfahrten-weg-zeit-geschwindigkeit', 'ms_testfahrten-ab', 'Testfahrten', 2, 4, TAGS + ['mittlere-geschwindigkeit', 'geschwindigkeit-zeit-diagramm'], V, 69, 'Testfahrten', C1,
      '''Erste Testfahrt: Die Weg-Zeit-Funktion $s_1$ ist im Zeitintervall $\\left[ 0;\\ [[o.T1]] \\right]$ linear mit der Steigung $[[o.vL]]$ und im Zeitintervall $\\left[ [[o.T1]];\\ [[o.T2]] \\right]$ quadratisch; an der Stelle $t = [[o.T1]]$ haben beide Teile die gleiche Steigung, an der Stelle $t = [[o.T2]]$ hat die quadratische Funktion die Steigung $0$. Insgesamt werden $[[o.Se]]$ m zurückgelegt ($t$ in s, $s_1(t)$ in m).

Zweite Testfahrt ($30$ s): Aus dem Stillstand nimmt die Geschwindigkeit bis $t = [[o.ta]]$ mit konstanter Beschleunigung auf $[[o.vm]]$ m/s zu und danach mit konstanter Beschleunigung ab, bis das Auto zur Zeit $t = [[o.tb]]$ stillsteht.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Für die letzten Meter: Zeitpunkt bestimmen, zu dem noch so viele Meter fehlen. Die Ableitung einer quadratischen Funktion ist linear.',
      'Zutreffend sind die Aussagen zur mittleren Geschwindigkeit (Weg durch tatsächlich benötigte Zeit), zum linearen Abfall von $v_1$ bzw. zur Beschleunigung $-\\frac{[[o.vm]]}{[[o.tb]] - [[o.ta]]}$.', nR=3, nF=4, calc=True)
