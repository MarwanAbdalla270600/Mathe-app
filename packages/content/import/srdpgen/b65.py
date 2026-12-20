"""SRDP Bewegungsaufgaben, S. 34–38."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=6561)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=6562)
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


# ---------------------------------------------------------------- Beschleunigungstest a), c) (Lückentext)
V = []
for tp, vp, (a1, a2), (v1, v2) in grid([2, 3, 1.5, 2.5, 4], [50, 60, 45, 70, 40], [(6.7, 1.4), (6.2, 1.2), (7.1, 1.6), (5.8, 1.1), (6.5, 1.5)], [(80, 160), (60, 150), (90, 180), (70, 160)], n=500):
    if vp / tp > 40:
        continue
    A = 0.0003
    b, c = lsolve([[v1, 1], [v2, 1]], [a1 - A * v1 ** 2, a2 - A * v2 ** 2])
    b2, c2 = lsolve([[v1, 1], [v2, 1]], [a1, a2])
    addgap(V, [f'$v_1(t) = {r(vp / tp, 2)} \\cdot t$', f'$v_1(t) = {r(tp / vp, 4)} \\cdot t$', f'$v_1(t) = {r(vp / tp / 3.6, 2)} \\cdot t$'],
           [f'$b \\approx {r(b, 4)}$ und $c \\approx {r(c, 2)}$', f'$b \\approx {r(b2, 4)}$ und $c \\approx {r(c2, 2)}$', f'$b \\approx {r(c, 2)}$ und $c \\approx {r(b, 4)}$'],
           tp=dm(tp), vp=vp, a1=dm(a1), a2=dm(a2), v1=v1, v2=v2)
G.gap('beschleunigungstest-proportional-koeffizienten', 'ms_beschleunigungstest-a', 'Beschleunigungstest', 1, 4, TAGS + ['direkte-proportionalitaet', 'gleichungssystem'], V, 34, 'Beschleunigungstest', C1,
      f'''Bei einem Beschleunigungstest wird ein Sportwagen aus dem Stillstand beschleunigt. Nach $[[o.tp]]$ s beträgt seine Geschwindigkeit $[[o.vp]]$ km/h. Es wird angenommen, dass die Geschwindigkeit $v_1$ im Zeitintervall $\\left[ 0;\\ [[o.tp]] \\right]$ direkt proportional zur Zeit $t$ ist ($t$ in s, $v_1(t)$ in km/h).

Die Geschwindigkeit-Beschleunigung-Funktion $a$ mit $a(v) = 0{{,}}0003 \\cdot v^2 + b \\cdot v + c$ ordnet jeder Geschwindigkeit $v$ (in km/h) die Beschleunigung $a(v)$ (in m/s²) zu. Es gilt $a([[o.v1]]) = [[o.a1]]$ und $a([[o.v2]]) = [[o.a2]]$.

{GAPTXT}

Es gilt **(1)**, und für die Parameter gilt **(2)**.''',
      'Direkt proportional: $v_1(t) = k \\cdot t$ mit $k = \\frac{v_1(t)}{t}$. Für $b$ und $c$ die beiden Wertepaare einsetzen und das Gleichungssystem lösen.',
      '(1) $k = \\frac{[[o.vp]]}{[[o.tp]]}$. (2) $0{,}0003 \\cdot [[o.v1]]^2 + [[o.v1]] b + c = [[o.a1]]$ und $0{,}0003 \\cdot [[o.v2]]^2 + [[o.v2]] b + c = [[o.a2]]$ lösen.', calc=True)

# ---------------------------------------------------------------- Beschleunigungstest b) (1 aus 4)
V = []
for tgt, (c4, c3, c2, c1) in grid([130, 100, 120, 150, 140, 110, 90, 160], [(0.001, 0.078, 2.23, 32), (0.0012, 0.08, 2.3, 33), (0.0009, 0.075, 2.15, 31), (0.001, 0.07, 2.0, 30)], n=200):
    v = lambda t: -c4 * t ** 4 + c3 * t ** 3 - c2 * t * t + c1 * t
    if max(v(i / 10) for i in range(201)) < tgt + 5 or any(v((i + 1) / 10) < v(i / 10) for i in range(150)):
        continue
    t2 = solve(lambda t: v(t) - tgt, 0, 15)
    tu = solve(lambda t: v(t) - tgt / 3.6, 0, 15)
    vals = [t2, tu, tgt / c1, tgt / v(20) * 20]
    if not spread(vals, 0.12):
        continue
    addmc(V, [f'$t_2 \\approx {r(x, 2)}$ s' for x in vals], tgt=tgt, c4=dm(c4), c3=dm(c3), c2=dm(c2), c1=c1)
G.mc('beschleunigungstest-zeitpunkt-polynom', 'ms_beschleunigungstest-b', 'Beschleunigungstest', 1, 3, TAGS + ['polynomfunktion', 'gleichung'], V, 34, 'Beschleunigungstest', C1,
     '''Bei einer Modellierung wird die Geschwindigkeit eines Sportwagens im Zeitintervall $\\left[ 0;\\ 20 \\right]$ beschrieben durch

$v_2(t) = -[[o.c4]] \\cdot t^4 + [[o.c3]] \\cdot t^3 - [[o.c2]] \\cdot t^2 + [[o.c1]] \\cdot t$ ($t$ … Zeit in s, $v_2(t)$ … Geschwindigkeit in km/h).

Kreuzen Sie den Zeitpunkt $t_2 \\in \\left[ 0;\\ 20 \\right]$ an, zu dem die Geschwindigkeit $[[o.tgt]]$ km/h beträgt.''',
     'Lösen Sie die Gleichung $v_2(t) = [[o.tgt]]$ mit Technologie; die Einheit km/h ist bereits die Einheit von $v_2$.',
     '$v_2(t) = [[o.tgt]]$ liefert im Intervall [[o.A]].', calc=True,
     mist=[('B', 'In m/s umgerechnet, obwohl $v_2$ in km/h angegeben ist.', 'Die Funktion liefert bereits km/h.'), ('C', 'Nur den linearen Term verwendet.', 'Alle Terme des Polynoms gehören zur Gleichung.')])

# ---------------------------------------------------------------- Wiener U-Bahn a) (2 aus 5)
V = []
for kk, T1, T2, m, m2 in grid([0.08, 0.06, 0.1, 0.05, 0.12], [15, 12, 10, 18, 20], [50, 45, 55, 40], [0.14, 0.12, 0.16], [0.2, 0.25, 0.1, 0.08], n=500):
    vm = kk * T1 * T1
    if not 9 <= vm <= 26 or T2 - T1 < 15:
        continue
    tb, tb2 = math.sqrt(vm / m), math.sqrt(vm / m2)
    sb, sb2 = 2 / 3 * vm * tb, 2 / 3 * vm * tb2
    shorter = m2 > m
    d = {'R1': f'Im Zeitintervall $\\left[ {T1};\\ {T2} \\right]$ legt die U-Bahn rund ${r(vm * (T2 - T1), 1)}$ m zurück.',
         'R2': f'Mit dem Wert ${"-" + dm(m2)}$ statt ${"-" + dm(m)}$ kommt die U-Bahn {"früher" if shorter else "später"} zum Stillstand.',
         'R3': f'Mit dem Wert ${"-" + dm(m2)}$ statt ${"-" + dm(m)}$ wird der Bremsweg {"kürzer" if shorter else "länger"} (rund ${r(sb2, 1)}$ m statt rund ${r(sb, 1)}$ m).',
         'F1': f'Im Zeitintervall $\\left[ {T1};\\ {T2} \\right]$ legt die U-Bahn rund ${r(vm * T2, 1)}$ m zurück.',
         'F2': f'Mit dem Wert ${"-" + dm(m2)}$ statt ${"-" + dm(m)}$ ändert sich die Höchstgeschwindigkeit der U-Bahn.',
         'F3': f'Mit dem Wert ${"-" + dm(m2)}$ statt ${"-" + dm(m)}$ wird der Bremsweg {"länger" if shorter else "kürzer"}.',
         'F4': f'Im Zeitintervall $\\left[ {T1};\\ {T2} \\right]$ legt die U-Bahn rund ${r(vm, 1)}$ m zurück.'}
    V.append({**d, 'k': dm(kk), 'T1': T1, 'T2': T2, 'm': dm(m), 'vm': r(vm, 2), 'T3': r(T2 + tb, 2)})
G.mc2('u-bahn-weg-bremsparameter', 'ms_wiener-u-bahn-a-bw', 'Wiener U-Bahn', 2, 4, TAGS + ['weg', 'integral', 'parameter'], V, 35, 'Wiener U-Bahn', C3,
      '''Die Geschwindigkeit einer U-Bahn zwischen zwei Stationen wird modellhaft durch drei abschnittsweise definierte Funktionen beschrieben ($t$ in s, $v$ in m/s):

$v_1(t) = [[o.k]] \\cdot t^2$ für $0 \\le t < [[o.T1]]$, $\\quad v_2(t) = [[o.vm]]$ für $[[o.T1]] \\le t < [[o.T2]]$, $\\quad v_3(t) = -[[o.m]] \\cdot (t - [[o.T2]])^2 + [[o.vm]]$ für $[[o.T2]] \\le t \\le [[o.T3]]$

Die Funktion $v_3$ modelliert den Bremsvorgang.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Weg bei konstanter Geschwindigkeit: Geschwindigkeit mal Zeit. Ein betragsmäßig größerer Koeffizient vor $(t - [[o.T2]])^2$ lässt $v_3$ schneller auf $0$ fallen.',
      'Der Weg im mittleren Abschnitt ist $[[o.vm]] \\cdot ([[o.T2]] - [[o.T1]])$ m. Der Koeffizient von $v_3$ bestimmt, wie schnell die Geschwindigkeit auf $0$ sinkt; die Höchstgeschwindigkeit bleibt gleich.', nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Fußballspielen im Park b)–c) (Lückentext)
V = []
for a, b, hc, (hg, dg) in grid([0.003, 0.0025, 0.0035, 0.002], [0.057, 0.05, 0.06, 0.045], [1.8, 1.5, 2, 1.6], [(2.8, 10), (2.5, 8), (3, 12), (2.2, 6), (3.2, 14)], n=600):
    h = lambda x: -a * x ** 3 + b * x * x
    xe = b / a
    xt = 2 * b / (3 * a)
    if h(xt) <= hc + 0.3 or dg >= xe:
        continue
    x1 = solve(lambda x: h(x) - hc, 0, xt)
    x2 = solve(lambda x: h(x) - hc, xt, xe)
    hd = h(dg)
    if abs(hd - hg) < 0.05:
        continue
    over = hd > hg
    addgap(V, [f'rund ${r(x1, 2)}$ m oder rund ${r(x2, 2)}$ m', f'rund ${r(x1, 2)}$ m oder rund ${r(xe, 2)}$ m', f'rund ${r(xt, 2)}$ m oder rund ${r(x2, 2)}$ m'],
           [f'{"über" if over else "nicht über"} das Klettergerüst fliegen, weil $h({dg}) \\approx {r(hd, 2)}$ m {">" if over else "<"} ${dm(hg)}$ m ist',
            f'{"nicht über" if over else "über"} das Klettergerüst fliegen, weil $h({dg}) \\approx {r(hd, 2)}$ m {">" if over else "<"} ${dm(hg)}$ m ist',
            f'{"nicht über" if over else "über"} das Klettergerüst fliegen, weil der höchste Punkt der Flugbahn bei rund ${r(h(xt), 2)}$ m liegt'],
           a=dm(a), b=dm(b), hc=dm(hc), hg=dm(hg), dg=dg)
G.gap('fussball-flugbahn-hoehe-klettergeruest', 'ms_fussballspielen-park-bc', 'Fußballspielen im Park', 2, 4, TAGS + ['polynomfunktion', 'gleichung', 'flugbahn'], V, 36, 'Fußballspielen', C1,
      f'''Roland schießt einen Ball von der horizontalen Wiese. Die Flugbahn wird näherungsweise beschrieben durch

$h(x) = -[[o.a]] \\cdot x^3 + [[o.b]] \\cdot x^2$ mit $x \\ge 0$ ($x$ … horizontale Entfernung von der Abschussstelle in m, $h(x)$ … Höhe des Balles über dem Boden in m).

Julia fängt den Ball aus einer Höhe von $[[o.hc]]$ m. Ein $[[o.hg]]$ m hohes Klettergerüst steht in Schussrichtung $[[o.dg]]$ m von der Abschussstelle entfernt.

{GAPTXT}

Julia kann sich in einer horizontalen Entfernung von **(1)** befinden, und der Ball kann **(2)**.''',
      'Lösen Sie $h(x) = [[o.hc]]$ (zwei positive Lösungen). Für das Klettergerüst ist die Höhe an der Stelle $x = [[o.dg]]$ entscheidend.',
      '(1) Beide Lösungen von $h(x) = [[o.hc]]$ zwischen $0$ und der Nullstelle. (2) $h([[o.dg]])$ mit $[[o.hg]]$ m vergleichen.', calc=True)

# ---------------------------------------------------------------- Erfassen der Geschwindigkeit a)–b) (Zuordnung)
V = []
for (t1, s1, t2, s2), (p, q, w) in grid([(1, 1, 2.5, 3), (1, 0.8, 2, 2), (1, 1.2, 3, 4), (1.5, 1, 3, 3), (1, 0.9, 2.5, 3), (1, 1.1, 2, 2.4), (2, 2, 3, 3.5)],
                                         [(1 / 3, 2, 1 / 3), (0.5, 3, 0.25), (1 / 3, 1.5, 0.5), (0.25, 2, 0), (0.5, 2, 0.5), (1 / 3, 2.5, 0.25), (0.25, 1.5, 1 / 3)], n=300):
    A, B = lsolve([[t1 * t1, t1], [t2 * t2, t2]], [s1, s2])
    t0 = q / (3 * p)
    pt = 'frac{1}{3}' if abs(p - 1 / 3) < 1e-9 else None
    pv = '\\frac{1}{3}' if abs(p - 1 / 3) < 1e-9 else dm(p)
    wv = '\\frac{1}{3}' if abs(w - 1 / 3) < 1e-9 else dm(w)
    V.append({'t1': dm(t1), 's1': dm(s1), 't2': dm(t2), 's2': dm(s2), 'pv': pv, 'q': dm(q), 'wv': wv,
              'l1': 'Koeffizient $a$ der Funktion $s_1$', 'l2': 'Koeffizient $b$ der Funktion $s_1$', 'l3': 'Geschwindigkeit des zweiten Autos zu Beginn in km/min',
              'l4': 'Zeitpunkt $t_0$ in min, zu dem die Beschleunigung des zweiten Autos null ist',
              'r1': f'$\\approx {r(A, 4)}$', 'r2': f'$\\approx {r(B, 4)}$', 'r3': f'$\\approx {r(w, 4)}$' if w else '$0$', 'r4': f'$\\approx {r(t0, 4)}$',
              'r5': f'$\\approx {r(2 * t0, 4)}$', 'r6': f'$\\approx {r(A + B, 4)}$'})
G.match('teststrecke-weg-polynome-zuordnen', 'ms_erfassen-geschwindigkeit-ab', 'Erfassen der Geschwindigkeit', 2, 4, TAGS + ['polynomfunktion', 'ableitung', 'gleichungssystem'], V, 36, 'Erfassen', C1,
        '''Eine Teststrecke beginnt bei einem Stoppschild. Für ein Auto wurden folgende Werte gemessen: Zum Zeitpunkt $t = 0$ steht es beim Stoppschild, nach $[[o.t1]]$ min hat es $[[o.s1]]$ km und nach $[[o.t2]]$ min $[[o.s2]]$ km zurückgelegt. Der Weg wird durch $s_1(t) = a \\cdot t^2 + b \\cdot t + c$ beschrieben.

Der Weg eines zweiten Autos wird beschrieben durch $s_2(t) = -[[o.pv]] \\cdot t^3 + [[o.q]] \\cdot t^2 + [[o.wv]] \\cdot t$ ($t$ … Zeit in min, $s_2(t)$ … Weg in km).

Ordnen Sie den vier Größen jeweils den zutreffenden Wert zu.''',
        '$s_1(0) = 0$ liefert $c = 0$; zwei weitere Gleichungen aus den Messwerten. Geschwindigkeit $= s_2\'$, Beschleunigung $= s_2\'\'$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- E-Bikes b) (Lückentext)
V = []
for r1, k1, r2, k2 in grid([12, 11, 13, 10], [0.15, 0.12, 0.18, 0.2], [6.5, 6, 7, 5.5], [0.1, 0.08, 0.12, 0.14], n=500):
    v1 = lambda t: r1 * (1 - EX(-k1 * t))
    v2 = lambda t: r2 * (1 - EX(-k2 * t))
    D = integ(lambda t: v1(t) - v2(t), 0, 20)
    vals = [D, (v1(20) - v2(20)) * 20, (v1(20) - v2(20)) * 10]
    if not spread(vals, 0.2):
        continue
    rk = r(r1 / k1, 2)
    addgap(V, [f'rund ${r(D, -1)}$ m', f'rund ${r(vals[1], -1)}$ m', f'rund ${r(vals[2], -1)}$ m'],
           [f'$s_1(t) = {r1} \\cdot t + {rk} \\cdot e^{{-{dm(k1)} \\cdot t}} - {rk}$', f'$s_1(t) = {r1} \\cdot t - {rk} \\cdot e^{{-{dm(k1)} \\cdot t}} + {rk}$',
            f'$s_1(t) = {r1} \\cdot t + {r(r1 * k1, 2)} \\cdot e^{{-{dm(k1)} \\cdot t}} - {r(r1 * k1, 2)}$'],
           r1=r1, k1=dm(k1), r2=dm(r2), k2=dm(k2), v1x=f'{r1}(1-e^{{-{e(k1)}x}})', v2x=f'{e(r2)}(1-e^{{-{e(k2)}x}})', ym=r1 + 2)
G.gap('e-bikes-wegdifferenz-stammfunktion', 'ms_e-bikes-b', 'E-Bikes', 2, 4, TAGS + ['integral', 'stammfunktion', 'exponentialfunktion'], V, 38, 'E-Bikes', C3,
      f'''Zwei E-Bikes werden auf einer Teststrecke verglichen. Ihre Geschwindigkeiten werden modellhaft beschrieben durch

$v_1(t) = [[o.r1]] \\cdot (1 - e^{{-[[o.k1]] \\cdot t}})$ und $v_2(t) = [[o.r2]] \\cdot (1 - e^{{-[[o.k2]] \\cdot t}})$ ($t$ … Zeit nach dem Start in s, $v_1(t)$, $v_2(t)$ in m/s; siehe Abbildung).

$s_1$ ist die zu $v_1$ gehörige Zeit-Weg-Funktion mit $s_1(0) = 0$ ($s_1(t)$ in m).

{GAPTXT}

In den ersten $20$ s legt das erste E-Bike um **(1)** mehr zurück als das zweite, und es gilt **(2)**.''',
      'Die Wegdifferenz ist die Fläche zwischen den beiden Graphen. Für $s_1$: Stammfunktion von $v_1$ bilden und $s_1(0) = 0$ beachten.',
      '(1) $\\int_0^{20} (v_1(t) - v_2(t)) \\,\\mathrm{d}t$. (2) Eine Stammfunktion von $-[[o.r1]] e^{-[[o.k1]] t}$ ist $\\frac{[[o.r1]]}{[[o.k1]]} e^{-[[o.k1]] t}$; die Konstante folgt aus $s_1(0) = 0$.',
      figs=funcfig('Zwei steigende, nach rechts abflachende Geschwindigkeitsgraphen; v1 liegt über v2.', [('v1x', 'v_1'), ('v2x', 'v_2', True)], ('0', '20'), ('0', 'o.ym')), calc=True)
