"""SRDP Bewegungsaufgaben, S. 72–79."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=7161)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=7162)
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


# ---------------------------------------------------------------- Ballonfahren a) (Lückentext)
V = []
for k, H0, T2, m in grid([1, 0.5, 1.5, 0.75, 1.25], [240, 200, 300, 180, 260], [30, 35, 40], [10, 8, 12, 6], n=400):
    p, q, c = 0.09 * k, 7.2 * k, 108 * k
    Hm = round(960 * k + H0)
    h1 = f'{dm(p / 3)} t^3 - {dm(q / 2)} t^2 + {dm(c)} t + {H0}'
    sys1 = f'{400}a + 20b + c = {Hm}'
    sys2 = f'{T2 * T2}a + {T2}b + c = {H0}'
    addgap(V, [f'$h_1(t) = {h1}$', f'$h_1(t) = {dm(p / 3)} t^3 - {dm(q / 2)} t^2 + {dm(c)} t$', f'$h_1(t) = {dm(p)} t^3 - {dm(q)} t^2 + {dm(c)} t + {H0}$'],
           [f'${sys1}$, $\\; {sys2}$, $\\; {2 * T2}a + b = -{m}$', f'${sys1}$, $\\; {sys2}$, $\\; {2 * T2}a + b = {m}$', f'${sys1}$, $\\; {sys2}$, $\\; {2 * T2}a = -{m}$'],
           p=dm(p), q=dm(q), c=dm(c), H0=H0, Hm=Hm, T2=T2, m=m)
G.gap('ballon-hoehe-stammfunktion-gleichungssystem', 'ms_ballonfahren-a', 'Ballonfahren', 3, 5, TAGS + ['stammfunktion', 'gleichungssystem', 'polynomfunktion'], V, 72, 'Ballonfahren', C2,
      f'''Die Steiggeschwindigkeit eines Heißluftballons wird in den ersten $20$ min beschrieben durch

$h_1'(t) = [[o.p]] t^2 - [[o.q]] t + [[o.c]]$ ($t$ … Zeit in min, $h_1(t)$ … Höhe über dem Meeresspiegel in m).

Der Ballon startet zur Zeit $t = 0$ in einer Höhe von $[[o.H0]]$ m und erreicht nach $20$ min die Höhe $[[o.Hm]]$ m. Danach sinkt er und landet zur Zeit $t = [[o.T2]]$ wieder auf $[[o.H0]]$ m Höhe. Für $20 \\le t \\le [[o.T2]]$ wird die Höhe durch $h_2(t) = a t^2 + b t + c$ beschrieben; bei der Landung beträgt die Sinkgeschwindigkeit $[[o.m]]$ m/min.

{GAPTXT}

Für die Höhe in den ersten $20$ min gilt **(1)**, und die Koeffizienten von $h_2$ erfüllen das Gleichungssystem **(2)**.''',
      'Stammfunktion bilden und die Integrationskonstante über die Starthöhe bestimmen. „Sinken“ bedeutet eine negative Änderungsrate.',
      '(1) $h_1(t) = \\int h_1\'(t) \\,\\mathrm{d}t$ mit $h_1(0) = [[o.H0]]$. (2) $h_2(20) = [[o.Hm]]$, $h_2([[o.T2]]) = [[o.H0]]$, $h_2\'([[o.T2]]) = -[[o.m]]$ mit $h_2\'(t) = 2at + b$.', calc=True)

# ---------------------------------------------------------------- Rasenmähroboter b) (1 aus 4)
V = []
for a0, T1, T2 in grid([0.2, 0.25, 0.1, 0.15, 0.3], [2, 3, 4, 2.5], [33, 30, 40, 25, 36], n=300):
    vc = a0 * T1
    p2 = vc * (T2 - T1)
    lin = f'Phase 1: $v(t) = {dm(a0)} \\cdot t$ (linear)'
    qua = f'Phase 1: $v(t) = {dm(a0 / 2)} \\cdot t^2$ (quadratisch)'
    kon = f'Phase 2: $v(t) = {dm(vc)}$ (konstant)'
    addmc(V, [f'{lin}; {kon}; Weg in Phase 2: ${r(p2, 2)}$ m', f'{lin}; {kon}; Weg in Phase 2: ${r(vc * T2, 2)}$ m',
              f'{qua}; {kon}; Weg in Phase 2: ${r(p2, 2)}$ m', f'{lin}; Phase 2: $v(t) = 0$ (Stillstand); Weg in Phase 2: ${r(a0 / 2 * (T2 - T1) ** 2, 2)}$ m'],
          a0=dm(a0), T1=dm(T1), T2=T2)
G.mc('rasenmaehroboter-phasen-geschwindigkeit-weg', 'ms_rasenmaehroboter-b', 'Rasenmähroboter', 2, 3, TAGS + ['beschleunigung', 'lineare-funktion'], V, 72, 'Rasenmähroboter', C1,
     '''Für die ersten zwei Phasen der Bewegung eines Rasenmähroboters gilt modellhaft:

| | Zeit $t$ in s | Beschleunigung in m/s² |
|---|---|---|
| Phase 1 | $0 \\le t < [[o.T1]]$ | $[[o.a0]]$ |
| Phase 2 | $[[o.T1]] \\le t < [[o.T2]]$ | $0$ |

Zur Zeit $t = 0$ beträgt die Geschwindigkeit des Roboters $0$ m/s.

Kreuzen Sie die zutreffende Beschreibung der Geschwindigkeit $v$ und des in Phase 2 zurückgelegten Weges an.''',
     'Konstante Beschleunigung $\\Rightarrow$ lineare Geschwindigkeit. Beschleunigung $0$ $\\Rightarrow$ Geschwindigkeit bleibt gleich (aber nicht $0$).',
     'Phase 1: $v(t) = [[o.a0]] t$, also $v([[o.T1]]) = [[o.a0]] \\cdot [[o.T1]]$. Phase 2: diese Geschwindigkeit bleibt konstant; Weg $=$ Geschwindigkeit $\\cdot$ Dauer $([[o.T2]] - [[o.T1]])$ s. Richtig: [[o.A]]',
     mist=[('B', 'Mit der gesamten Zeit statt mit der Dauer der Phase 2 gerechnet.', 'Phase 2 dauert nur $[[o.T2]] - [[o.T1]]$ Sekunden.'),
           ('D', 'Beschleunigung $0$ mit Geschwindigkeit $0$ verwechselt.', 'Ohne Beschleunigung bleibt die erreichte Geschwindigkeit erhalten.')])

# ---------------------------------------------------------------- Sinkgeschwindigkeit von Fässern c) (Zuordnung)
V = []
for vE, d, k, D in grid([8, 7, 9, 6, 10], [5, 4, 3, 6], [0.25, 0.2, 0.3, 0.4, 0.5], [100, 80, 120, 150, 60], n=600):
    if d >= vE:
        continue
    tD = solve(lambda t: vE * t - d / k * (1 - EX(-k * t)) - D, 0, 200)
    vals = [vE - d, d * k, tD, D / tD, vE, D / vE]
    if not spread(vals, 0.06):
        continue
    V.append({'vE': vE, 'd': d, 'k': dm(k), 'D': D,
              'l1': 'Sinkgeschwindigkeit beim Eintauchen in m/s', 'l2': 'größte Beschleunigung in m/s²',
              'l3': f'Zeit bis zum Erreichen von ${D}$ m Wassertiefe in s', 'l4': f'mittlere Sinkgeschwindigkeit auf den ersten ${D}$ m in m/s',
              **{f'r{i + 1}': f'$\\approx {r(x, 2)}$' for i, x in enumerate(vals)}})
G.match('faesser-sinkgeschwindigkeit-groessen-zuordnen', 'ms_sinkgeschwindigkeit-von-faessern-c', 'Sinkgeschwindigkeit von Fässern', 3, 5, TAGS + ['exponentialfunktion', 'integral', 'beschleunigung'], V, 73, 'Sinkgeschwindigkeit von Fässern', C2,
        '''Fässer werden von einem Schiff über Bord geworfen und sinken nach dem Eintauchen senkrecht nach unten. Ihre Sinkgeschwindigkeit wird beschrieben durch

$v_1(t) = [[o.vE]] - [[o.d]] \\cdot e^{-[[o.k]] \\cdot t}$ mit $t \\ge 0$ ($t$ … Zeit nach dem Eintauchen in s, $v_1(t)$ … Sinkgeschwindigkeit in m/s).

Ordnen Sie den vier Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        'Beschleunigung $= v_1\'(t) = [[o.d]] \\cdot [[o.k]] \\cdot e^{-[[o.k]] t}$ ist streng monoton fallend. Wassertiefe $= \\int_0^{t} v_1(u) \\,\\mathrm{d}u$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- Motorbootrennen (2) a)–b) (2 aus 5)
V = []
for V0, lam, T, (VA, mu) in grid([14, 12, 15, 16], [0.1, 0.12, 0.08, 0.15], [30, 20, 25, 40], [(13, 0.165), (12, 0.2), (13, 0.18), (11, 0.22)], n=400):
    mean = (V0 * T + V0 / lam * (EX(-lam * T) - 1)) / T
    vT = V0 * (1 - EX(-lam * T))
    V.append({'R1': f'Die Beschleunigung von Boot $B$ nimmt pro Sekunde um rund ${r((1 - EX(-lam)) * 100, 2)}$ % ab.',
              'R2': f'Die mittlere Geschwindigkeit von Boot $B$ in den ersten ${T}$ s beträgt rund ${r(mean, 2)}$ m/s.',
              'R3': f'Die Steigung der Tangente $h_A$ ist die Beschleunigung von Boot $A$ zur Zeit $t = 0$; sie beträgt rund ${r(VA * mu, 2)}$ m/s².',
              'F1': f'Die Beschleunigung von Boot $B$ nimmt pro Sekunde um rund ${r(lam * 100, 2)}$ % ab.',
              'F2': f'Die mittlere Geschwindigkeit von Boot $B$ in den ersten ${T}$ s beträgt rund ${r(vT / 2, 2)}$ m/s.',
              'F3': f'Die Steigung der Tangente $h_A$ ist die Geschwindigkeit, die Boot $A$ auf lange Sicht erreicht; sie beträgt ${VA}$ m/s.',
              'F4': f'Der Graph von $\\frac{{\\mathrm{{d}}v_B}}{{\\mathrm{{d}}t}}$ beginnt bei ${V0}$ m/s² und ist streng monoton fallend.',
              'V0': V0, 'lam': dm(lam), 'VA': VA, 'mu': dm(mu), 'T': T})
G.mc2('motorboote-beschleunigung-tangente-mittelwert', 'ms_motorbootrennen-2-ab', 'Motorbootrennen (2)', 3, 5, TAGS + ['exponentialfunktion', 'tangente', 'mittelwert', 'prozent'], V, 74, 'Motorbootrennen (2)', C3,
      '''Die Geschwindigkeiten zweier Motorboote $A$ und $B$ während einer Wettfahrt werden beschrieben durch

$v_A(t) = [[o.VA]] \\cdot (1 - e^{-[[o.mu]] \\cdot t})$ und $v_B(t) = [[o.V0]] \\cdot (1 - e^{-[[o.lam]] \\cdot t})$ ($t$ … Zeit in s, $v(t)$ … Geschwindigkeit in m/s).

$h_A$ ist die Tangente an den Graphen von $v_A$ zur Zeit $t = 0$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$v_B\'(t) = [[o.V0]] \\cdot [[o.lam]] \\cdot e^{-[[o.lam]] t}$: Exponentialfunktion mit Faktor $e^{-[[o.lam]]}$ pro Sekunde. Mittlere Geschwindigkeit $= \\frac{1}{[[o.T]]} \\int_0^{[[o.T]]} v_B(t) \\,\\mathrm{d}t$.',
      'Abnahme pro Sekunde: $1 - e^{-[[o.lam]]}$. Mittelwert über das Integral (nicht über $\\frac{v_B([[o.T]])}{2}$, da $v_B$ nicht linear ist). Tangentensteigung $= v_A\'(0) = [[o.VA]] \\cdot [[o.mu]]$.', nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Motorbootrennen (1) c) (Lückentext)
V = []
for V0, lam, D, dl in grid([14, 12, 15, 16], [0.1, 0.12, 0.08, 0.15], [700, 600, 800, 500], [5, 3, 4, 6], n=400):
    tc = solve(lambda t: V0 * t + V0 / lam * (EX(-lam * t) - 1) - D, 0, 500)
    tw = solve(lambda t: V0 * t + V0 / lam * (1 - EX(-lam * t)) - D, 0, 500)
    if not spread([tc, D / V0, tw], 0.04):
        continue
    addgap(V, [f'rund ${r(tc, 1)}$ s', f'rund ${r(D / V0, 1)}$ s', f'rund ${r(tw, 1)}$ s'],
           [f'$v_{{B_{{neu}}}}(t) = {V0} \\cdot (1 - e^{{-{dm(lam)} \\cdot (t - {dl})}})$', f'$v_{{B_{{neu}}}}(t) = {V0} \\cdot (1 - e^{{-{dm(lam)} \\cdot (t + {dl})}})$',
            f'$v_{{B_{{neu}}}}(t) = {V0} \\cdot (1 - e^{{-{dm(lam)} \\cdot t}}) - {dl}$'],
           V0=V0, lam=dm(lam), D=D, dl=dl)
G.gap('motorboot-ueberholzeitpunkt-verschiebung', 'ms_motorbootrennen-1-c', 'Motorbootrennen (1)', 3, 4, TAGS + ['exponentialfunktion', 'integral', 'funktionsverschiebung'], V, 77, 'Motorbootrennen (1)', C3,
      f'''Die Geschwindigkeit eines Motorboots $B$ wird beschrieben durch

$v_B(t) = [[o.V0]] \\cdot (1 - e^{{-[[o.lam]] \\cdot t}})$ mit $t \\ge 0$ ($t$ … Zeit in s, $v_B(t)$ … Geschwindigkeit in m/s).

Nach einer Fahrt von $[[o.D]]$ m überholt das Boot $B$ ein anderes Boot. In einem zweiten Szenario startet $B$ um $[[o.dl]]$ s später (bei sonst unverändertem Geschwindigkeitsverlauf); dies beschreibt die Funktion $v_{{B_{{neu}}}}$ für $t \\ge [[o.dl]]$.

{GAPTXT}

Das Überholen findet zum Zeitpunkt **(1)** statt, und es gilt **(2)**.''',
      'Weg in den ersten $n$ Sekunden: $s = \\int_0^n v_B(t) \\,\\mathrm{d}t$. Ein späterer Start verschiebt den Graphen nach rechts.',
      '(1) $s = [[o.V0]] n + \\frac{[[o.V0]]}{[[o.lam]]} \\cdot (e^{-[[o.lam]] n} - 1) = [[o.D]]$ numerisch lösen. (2) Verschiebung um $[[o.dl]]$ nach rechts: $t$ durch $t - [[o.dl]]$ ersetzen.', calc=True)

# ---------------------------------------------------------------- Wings for Life World Run a) (2 aus 5)
V = []
for c1, c2, a, b, c0 in grid([15, 14, 13, 12], [16, 17, 18, 15], [0.73, 0.6, 0.8, 0.7], [2.43, 2.2, 2.6], [10, 9, 11, 12], n=800):
    if c1 >= c2:
        continue
    K = 1.5 * c2 - c1
    sR = lambda t: -a / 3 * t ** 3 + b / 2 * t * t + c0 * t
    f = lambda t: c2 * t - K - sR(t)
    if not (f(1.5) < 0 < f(2.5)):
        continue
    tc = solve(f, 1.5, 2.5)
    V.append({'R1': f'Im Zeitintervall $\\left] 0{{,}}5;\\ 1{{,}}5 \\right]$ gilt $s(t) = {c1} \\cdot t - {dm(c1 / 2)}$.',
              'R2': f'Der Läufer wird nach rund ${r(tc, 2)}$ h eingeholt, rund ${r(sR(tc), 1)}$ km nach dem Start.',
              'R3': f'Im Zeitintervall $\\left] 1{{,}}5;\\ 2{{,}}5 \\right]$ fährt das Catcher-Car mit ${c2}$ km/h.',
              'F1': f'Im Zeitintervall $\\left] 0{{,}}5;\\ 1{{,}}5 \\right]$ gilt $s(t) = {c1} \\cdot t$.',
              'F2': f'Der Läufer wird nach rund ${r(tc - 0.5, 2)}$ h eingeholt, da das Catcher-Car eine halbe Stunde später startet.',
              'F3': f'Im Zeitintervall $\\left] 1{{,}}5;\\ 2{{,}}5 \\right]$ fährt das Catcher-Car mit ${c1}$ km/h.',
              'F4': f'Der Läufer erreicht seine maximale Geschwindigkeit zum Zeitpunkt $t \\approx {r(b / a, 2)}$ h.',
              'c2': c2, 'K': dm(K), 'c1': c1, 'a': dm(a), 'b': dm(b), 'c0': c0})
G.mc2('catcher-car-stueckweise-einholen', 'ms_wings-for-life-world-run-a', 'Wings for Life World Run', 3, 5, TAGS + ['stueckweise-funktion', 'integral', 'gleichung'], V, 79, 'Wings for Life World Run', C3,
      '''Bei einem Benefizlauf starten alle Läufer/innen gleichzeitig. Eine halbe Stunde später fährt ein Catcher-Car los; wer eingeholt wird, scheidet aus. Der vom Catcher-Car zurückgelegte Weg wird beschrieben durch

$s(t) = 0$ für $t \\le 0{,}5$, $\\quad s(t)$ linear für $0{,}5 < t \\le 1{,}5$ (konstante Geschwindigkeit, stetiger Übergang), $\\quad s(t) = [[o.c2]] \\cdot t - [[o.K]]$ für $1{,}5 < t \\le 2{,}5$

($t$ … Zeit ab dem Start der Läufer/innen in h, $s(t)$ … Weg in km).

Die Geschwindigkeit eines bestimmten Läufers ist $v(t) = -[[o.a]] t^2 + [[o.b]] t + [[o.c0]]$ ($v(t)$ in km/h). Er wird im Zeitintervall $\\left] 1{,}5;\\ 2{,}5 \\right]$ eingeholt.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Stetigkeit: $s(0{,}5) = 0$ und $s(1{,}5) = [[o.c2]] \\cdot 1{,}5 - [[o.K]]$. Weg des Läufers: $\\int_0^t v(u) \\,\\mathrm{d}u$; Einholen: beide Wege gleich.',
      'Mittelstück durch $(0{,}5 \\mid 0)$ und $(1{,}5 \\mid [[o.c1]])$: Steigung $[[o.c1]]$. Einholen: $-\\frac{[[o.a]]}{3} t^3 + \\frac{[[o.b]]}{2} t^2 + [[o.c0]] t = [[o.c2]] t - [[o.K]]$. Geschwindigkeit des Autos $=$ Steigung von $s$.', nR=3, nF=4, calc=True)
