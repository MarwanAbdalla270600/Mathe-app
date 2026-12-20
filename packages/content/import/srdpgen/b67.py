"""SRDP Bewegungsaufgaben, S. 43–50."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=6761)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=6762)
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


# ---------------------------------------------------------------- Freier Fall b) (2 aus 5)
V = []
for k, a, T in grid([50, 40, 60, 45, 55, 30], [0.5, 0.6, 0.4, 0.45, 0.55, 0.7], [2, 1.5, 2.5, 3], n=300):
    v = lambda t: k * (1 - a ** t) / (1 + a ** t)
    V.append({'R1': f'Für $t \\to \\infty$ strebt ${dm(a)}^t$ gegen $0$, daher strebt $v(t)$ gegen ${k} \\cdot \\frac{{1 - 0}}{{1 + 0}} = {k}$.',
              'R2': f'Der im Zeitintervall $\\left[ 0;\\ {dm(T)} \\right]$ zurückgelegte Weg entspricht der Fläche zwischen dem Graphen von $v$ und der Zeitachse in diesem Intervall.',
              'R3': 'Der Graph der zugehörigen Beschleunigungsfunktion verläuft oberhalb der Zeitachse und ist streng monoton fallend.',
              'F1': f'Für $t \\to \\infty$ strebt ${dm(a)}^t$ gegen $\\infty$, daher strebt $v(t)$ gegen ${k}$.',
              'F2': f'Der im Zeitintervall $\\left[ 0;\\ {dm(T)} \\right]$ zurückgelegte Weg beträgt $v({dm(T)}) \\cdot {dm(T)} \\approx {r(v(T) * T, 1)}$ m.',
              'F3': 'Der Graph der zugehörigen Beschleunigungsfunktion ist eine fallende Gerade, die die Zeitachse schneidet.',
              'F4': 'Der Graph der zugehörigen Beschleunigungsfunktion verläuft oberhalb der Zeitachse und ist streng monoton steigend.',
              'k': k, 'a': dm(a), 'vx': f'{k}\\frac{{1-{e(a)}^{{x}}}}{{1+{e(a)}^{{x}}}}', 'ym': k + 5})
G.mc2('freier-fall-luftwiderstand-asymptote', 'ms_freier-fall-b', 'Freier Fall', 2, 4, TAGS + ['grenzwert', 'integral', 'beschleunigung'], V, 43, 'Freier Fall', C3,
      '''Die Geschwindigkeit eines Körpers im freien Fall wird unter Berücksichtigung des Luftwiderstands beschrieben durch

$v(t) = [[o.k]] \\cdot \\frac{1 - [[o.a]]^t}{1 + [[o.a]]^t}$ ($t$ … Zeit in s ab Beginn des freien Falles, $v(t)$ … Geschwindigkeit in m/s; siehe Abbildung).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Für $0 < a < 1$ geht $a^t$ gegen $0$. Weg = Fläche unter $v$. Die Beschleunigung ist die Steigung von $v$: Der Graph wird immer flacher.',
      'Zutreffend sind die Aussagen über den Grenzwert $[[o.k]]$, über den Weg als Fläche bzw. über die positive, fallende Beschleunigung.', nR=3, nF=4,
      figs=funcfig('Geschwindigkeit steigt vom Ursprung an und nähert sich asymptotisch einem Grenzwert.', [('vx', 'v')], ('0', '5'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Freier Fall c) (Zuordnung)
V = []
for A, b, (t1, t2), D, vs in grid([5, 6, 4.5, 5.5, 7], [4, 3, 3.5, 5], [(1, 1.5), (0.5, 1), (0.25, 0.75), (0.5, 1.5)], [10, 8, 12, 15], [4, 3, 3.5, 4.5], n=500):
    w = lambda t: A * (EX(b * t) - 1) / (EX(b * t) + 1)
    if vs >= A - 0.2:
        continue
    ma = (w(t2) - w(t1)) / (t2 - t1)
    tD = solve(lambda t: integ(w, 0, t, 200) - D, 0.01, 20)
    ts = solve(lambda t: w(t) - vs, 0, 10)
    vals = [ma, tD, ts, integ(w, 0, 1, 200), D / A, vs / A]
    if not spread(vals, 0.08):
        continue
    V.append({'A': dm(A), 'b': dm(b), 't1': dm(t1), 't2': dm(t2), 'D': D, 'vs': dm(vs),
              'l1': f'mittlere Beschleunigung im Zeitintervall $\\left[ {dm(t1)};\\ {dm(t2)} \\right]$ in m/s²', 'l2': f'Zeit in s für die ersten ${D}$ m',
              'l3': f'Zeitpunkt in s, zu dem die Geschwindigkeit ${dm(vs)}$ m/s beträgt', 'l4': 'im ersten Sekunde zurückgelegter Weg in m'.replace('im ersten', 'in der ersten'),
              **{f'r{i + 1}': f'$\\approx {r(x, 3)}$' for i, x in enumerate(vals)}})
G.match('fallschirm-tanh-modell-zuordnen', 'ms_freier-fall-c', 'Freier Fall', 2, 4, TAGS + ['integral', 'mittlere-aenderungsrate', 'exponentialfunktion'], V, 43, 'Freier Fall', C3,
        '''Für einen Fallschirmsprung wird die Geschwindigkeit während des freien Falles modelliert durch

$w(t) = [[o.A]] \\cdot \\frac{e^{[[o.b]] \\cdot t} - 1}{e^{[[o.b]] \\cdot t} + 1}$ ($t$ … Zeit in s ab Beginn des freien Falles, $w(t)$ … Geschwindigkeit in m/s).

Ordnen Sie den vier Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        'Mittlere Beschleunigung = Geschwindigkeitsänderung durch Zeitdauer. Weg = Integral von $w$; für die Zeit $\\int_0^{t} w = [[o.D]]$ mit Technologie lösen.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- Zugfahrt (1) a) (1 aus 5, nicht zutreffend)
V = []
for dH, vG, t0, vS in grid([12, 10, 15, 8, 20], [40, 50, 30, 45, 60], [0.2, 0.25, 0.3, 0.15, 0.1], [80, 90, 100, 120, 75], n=600):
    if vS <= vG:
        continue
    tm = (dH + vS * t0) / (vS - vG)
    if tm > 1.5 or tm <= t0:
        continue
    sm = vS * (tm - t0)
    lead = dH + vG * t0
    mn = round(t0 * 60)
    true = [f'Der Schnellzug fährt um 8:{mn:02d} Uhr ab.', f'Die Geschwindigkeit des Schnellzugs beträgt ${vS}$ km/h.',
            f'Der Schnellzug holt nach ${r(sm, 1)}$ km Fahrt den Güterzug ein.', f'Der Schnellzug holt rund ${r((tm - t0) * 60, 0)}$ min nach seiner Abfahrt den Güterzug ein.',
            f'Zum Zeitpunkt der Abfahrt des Schnellzugs hat der Güterzug einen Vorsprung von ${r(lead, 1)}$ km.', f'Für den Güterzug gilt: $s_G(t) = {vG} \\cdot t + {dH}$.']
    false = [f'Zum Zeitpunkt der Abfahrt des Schnellzugs hat der Güterzug einen Vorsprung von ${dH}$ km.', f'Für den Güterzug gilt: $s_G(t) = {dH} \\cdot t + {vG}$.',
             f'Der Schnellzug holt rund ${r(tm * 60, 0)}$ min nach seiner Abfahrt den Güterzug ein.', f'Die Geschwindigkeit des Schnellzugs beträgt ${r(sm / tm, 1)}$ km/h.']
    if abs(lead - dH) < 1 or abs(tm - (tm - t0)) < 0.05:
        continue
    R = G.R
    TT, FT = ['dep', 'speed', 'km', 'min', 'lead', 'eq'], ['lead', 'eq', 'min', 'speed']
    for _ in range(2):
        j = R.randrange(len(false))
        pool = [x for x, tp in zip(true, TT) if tp != FT[j]]
        add5(V, false[j], R.sample(pool, 4), dH=dH, vG=vG, mn=f'{mn:02d}',
             **pl('g', [(0, dH), (1.2, dH + vG * 1.2)]), **pl('s', [(t0, 0), (min(1.2, t0 + (dH + vG * 1.2) / vS), vS * (min(1.2, t0 + (dH + vG * 1.2) / vS) - t0))]), ym=round(dH + vG * 1.2 + 10))
G.mc('zugfahrt-weg-zeit-einholen-nicht-zutreffend', 'ms_zugfahrt-1-a', 'Zugfahrt (1)', 2, 4, TAGS + ['lineare-funktion', 'weg-zeit-diagramm'], V, 45, 'Zugfahrt (1)', C1,
     '''Eine Stadt liegt auf einer Bahnstrecke $[[o.dH]]$ km von einem Hauptbahnhof entfernt. Um 8:00 Uhr fährt dort ein Güterzug mit konstant $[[o.vG]]$ km/h vom Hauptbahnhof weg. Um 8:[[o.mn]] Uhr fährt im Hauptbahnhof ein Schnellzug in dieselbe Richtung ab (konstante Geschwindigkeit). Die Abbildung zeigt die Weg-Zeit-Graphen $s_G$ (Güterzug) und $s_S$ (Schnellzug) ($t$ … Zeit ab 8:00 Uhr in h, $s$ … Entfernung vom Hauptbahnhof in km).

Kreuzen Sie die **nicht** zutreffende Aussage an.''',
     'Steigung = Geschwindigkeit, Achsenabschnitt = Entfernung zu Beginn. Beim Einholen schneiden sich die Graphen.',
     'Nicht zutreffend ist: [[o.A]]',
     figs=polyfig('Zwei steigende Geraden: der Güterzug startet bei positiver Entfernung, der Schnellzug später bei 0 und steiler.', [('g', 2), ('s', 2)],
                  ("{ calc: '0' }", "{ calc: '1.2' }"), ("{ calc: '0' }", "{ calc: 'o.ym' }"), 'Zeit ab 8:00 Uhr in h', 'Entfernung in km'), keys='ABCDE', calc=True)

# ---------------------------------------------------------------- Zugfahrt (1) b)–c) (Lückentext)
V = []
for T, aa, (c1, c2) in grid([4, 5, 3, 6], [0.12, 0.1, 0.08, 0.15, 0.06], [(120, 180), (60, 120), (100, 160), (40, 100)], n=400):
    b = 1.5 * aa * T
    vmax = 0.75 * aa * T * T
    if not 0.8 <= vmax <= 2.5:
        continue
    addgap(V, [f'rund ${r(vmax * 60, 1)}$ km/h', f'rund ${r(vmax, 2)}$ km/h', f'rund ${r((-aa * T ** 3 + b * T * T) / T * 60, 1)}$ km/h'],
           [f'den im Zeitintervall $\\left[ {c1};\\ {c2} \\right]$ zurückgelegten Weg in Metern', f'die mittlere Geschwindigkeit im Zeitintervall $\\left[ {c1};\\ {c2} \\right]$ in m/s',
            f'die Geschwindigkeitszunahme im Zeitintervall $\\left[ {c1};\\ {c2} \\right]$ in m/s'],
           T=T, a=dm(aa), b=r(b, 3), c1=c1, c2=c2)
G.gap('zug-hoechstgeschwindigkeit-flaeche-deuten', 'ms_zugfahrt-1-bc', 'Zugfahrt (1)', 2, 4, TAGS + ['ableitung', 'integral', 'einheiten'], V, 45, 'Zugfahrt (1)', C1,
      f'''Ein Zug fährt ohne Zwischenstopp $[[o.T]]$ min lang. Der zurückgelegte Weg wird beschrieben durch $s(t) = -[[o.a]] \\cdot t^3 + [[o.b]] \\cdot t^2$ mit $0 \\le t \\le [[o.T]]$ ($t$ … Zeit in min, $s(t)$ … Weg in km); nach $[[o.T]]$ min steht der Zug still.

Für einen anderen Zug ist der Graph der Geschwindigkeit-Zeit-Funktion $v$ gegeben ($t$ in s, $v(t)$ in m/s); die Fläche zwischen dem Graphen und der Zeitachse im Intervall $\\left[ [[o.c1]];\\ [[o.c2]] \\right]$ ist markiert.

{GAPTXT}

Die maximale Geschwindigkeit des ersten Zuges beträgt **(1)**, und der Inhalt der markierten Fläche beschreibt **(2)**.''',
      'Geschwindigkeit $= s\'(t)$ in km/min; das Maximum liegt dort, wo $s\'\'(t) = 0$ ist. $1$ km/min $= 60$ km/h. Fläche unter $v$ = Weg.',
      '(1) $s\'\'(t) = 0$ liefert $t = \\frac{[[o.T]]}{2}$; $s\'$ dort mal $60$. (2) m/s · s = m: zurückgelegter Weg.', calc=True)

# ---------------------------------------------------------------- Wiener U-Bahn b) (1 aus 5, nicht zutreffend)
V = []
for L, vb in grid([1590, 1200, 1450, 980, 1820, 1350, 760], [32.5, 30, 35, 28, 36, 31.5], n=200):
    tmin = L / 1000 / vb * 60
    Lk = dm(L / 1000)
    true = [f'Die Fahrzeit beträgt rund ${r(tmin, 1)}$ min.', f'$\\frac{{s(t_1) - s(t_0)}}{{t_1 - t_0}} = {dm(vb)}$ km/h',
            'Es gibt mindestens einen Zeitpunkt $t \\in \\left[ t_0;\\ t_1 \\right]$ mit $s\'\'(t) = 0$.', f'$s(t_1) - s(t_0) = {Lk}$ km', '$s\'(t_0) = s\'(t_1) = 0$']
    false = [f'$s\'(t) = {dm(vb)}$ km/h für alle Zeitpunkte $t \\in \\left[ t_0;\\ t_1 \\right]$', f'Die Fahrzeit beträgt rund ${r(tmin / 60 * 100, 1)}$ min.',
             f'$s(t_1) - s(t_0) = {L}$ km', f'$s\'(t_0) = {dm(vb)}$ km/h']
    R = G.R
    TT, FT = ['zeit', 'dq', 'wp', 'diff', 'rand'], ['dq', 'zeit', 'diff', 'rand']
    for _ in range(3):
        j = R.randrange(len(false))
        pool = [x for x, tp in zip(true, TT) if tp != FT[j]]
        add5(V, false[j], R.sample(pool, 4), L=th(L), vb=dm(vb))
G.mc('u-bahn-polynom-weg-nicht-zutreffend', 'ms_wiener-u-bahn-b-bw47', 'Wiener U-Bahn', 2, 3, TAGS + ['mittlere-geschwindigkeit', 'ableitung'], V, 47, 'Wiener U-Bahn', C1,
     '''Die Länge der Fahrstrecke einer U-Bahn zwischen zwei Stationen beträgt $[[o.L]]$ m, die durchschnittliche Fahrgeschwindigkeit $[[o.vb]]$ km/h. Die Garnitur steht zur Zeit $t_0$ in der ersten Station, fährt los und bleibt erst zur Zeit $t_1$ in der nächsten Station stehen. Der zurückgelegte Weg wird durch eine Polynomfunktion 3. Grades $s$ beschrieben ($t$ in h, $s(t)$ in km).

Kreuzen Sie die **nicht** zutreffende Aussage an.''',
     'Die Durchschnittsgeschwindigkeit ist ein Differenzenquotient, nicht die momentane Geschwindigkeit. In den Stationen steht die U-Bahn still.',
     'Nicht zutreffend ist: [[o.A]]', keys='ABCDE', calc=True)

# ---------------------------------------------------------------- Bremsvorgänge (2) a) (Lückentext)
V = []
for p, q in grid([12, 10, 15, 20, 18, 16, 14, 25], [1, 0.8, 1.25, 1.5, 2, 2.5], n=300):
    ts = p / (2 * q)
    addgap(V, [f'rund ${r(p * 3.6, 1)}$ km/h', f'${p}$ km/h', f'rund ${r(p / 3.6, 2)}$ km/h'],
           [f'$t = {r(ts, 2)}$ s', f'$t = {r(p / q, 2)}$ s', f'$t = {r(math.sqrt(p / q), 2)}$ s'], p=p, q=dm(q))
G.gap('lkw-bremsvorgang-anfangsgeschwindigkeit-stillstand', 'ms_bremsvorgaenge-2-a', 'Bremsvorgänge (2)', 1, 3, TAGS + ['ableitung', 'einheiten'], V, 47, 'Bremsvorgänge (2)', C1,
      f'''Ein LKW bremst vor einer Kreuzung ab. Für den Zeitraum vom Beginn des Bremsvorgangs bis zum Stillstand gilt für die Weg-Zeit-Funktion

$s_L(t) = [[o.p]] \\cdot t - [[o.q]] \\cdot t^2$ ($t$ … Zeit in s ab Beginn des Bremsvorgangs, $s_L(t)$ … zurückgelegter Weg in m).

{GAPTXT}

Die Geschwindigkeit zu Beginn des Bremsvorgangs beträgt **(1)**, und der LKW kommt zum Zeitpunkt **(2)** zum Stillstand.''',
      'Geschwindigkeit $= s_L\'(t)$ in m/s; $1$ m/s $= 3{,}6$ km/h. Stillstand: $s_L\'(t) = 0$ – nicht $s_L(t) = 0$.',
      '(1) $s_L\'(0) = [[o.p]]$ m/s, mal $3{,}6$. (2) $[[o.p]] - 2 \\cdot [[o.q]] \\cdot t = 0$.')

# ---------------------------------------------------------------- Bremsvorgänge a), d) (Lückentext)
V = []
for v0, sb, A, k, c in grid([25, 20, 30, 15, 22], [35, 40, 50, 30, 45], [30, 25, 35, 28], [0.28, 0.25, 0.3, 0.35, 0.2], [2, 1.5, 3, 2.5], n=500):
    t1 = 2 * sb / v0
    if t1 > 6:
        continue
    ts = LN(A / c) / k
    SB = A / k * (1 - EX(-k * ts)) - c * ts
    vals = [SB, A / k, A / k - c * ts + c * 0]
    vals[2] = A / k * (1 - EX(-k * ts))
    if not spread(vals, 0.04):
        continue
    addgap(V, [f'$t_1 = {r(t1, 2)}$ s', f'$t_1 = {r(sb / v0, 2)}$ s', f'$t_1 = {r(v0 / sb * 2, 2)}$ s'],
           [f'rund ${r(vals[0], 1)}$ m', f'rund ${r(vals[1], 1)}$ m', f'rund ${r(vals[2], 1)}$ m'], v0=v0, sb=sb, A=A, k=dm(k), c=dm(c))
G.gap('bremsweg-linear-und-exponentiell', 'ms_bremsvorgaenge-ad', 'Bremsvorgänge', 2, 4, TAGS + ['integral', 'exponentialfunktion', 'weg'], V, 49, 'Bremsvorgänge', C3,
      f'''Der Bremsweg ist die Länge des zurückgelegten Weges vom Beginn des Bremsvorgangs bis zum Stillstand.

Bei einem PKW nimmt die Geschwindigkeit linear von $[[o.v0]]$ m/s bis zum Stillstand zur Zeit $t_1$ ab; der Bremsweg beträgt $[[o.sb]]$ m.

Ein anderes Fahrzeug wird bis zum Stillstand abgebremst; seine Geschwindigkeit wird beschrieben durch $v(t) = [[o.A]] \\cdot e^{{-[[o.k]] \\cdot t}} - [[o.c]]$ mit $t \\ge 0$ ($t$ in s, $v(t)$ in m/s).

{GAPTXT}

Für den PKW gilt **(1)**, und der Bremsweg des anderen Fahrzeugs beträgt **(2)**.''',
      'Lineare Abnahme: Bremsweg = Dreiecksfläche $\\frac{[[o.v0]] \\cdot t_1}{2}$. Beim zweiten Fahrzeug zuerst den Stillstand $v(t) = 0$ bestimmen, dann bis dorthin integrieren.',
      '(1) $\\frac{[[o.v0]] \\cdot t_1}{2} = [[o.sb]]$. (2) $t_s = \\frac{\\ln([[o.A]] / [[o.c]])}{[[o.k]]}$, Bremsweg $= \\int_0^{t_s} v(t) \\,\\mathrm{d}t$.', calc=True)
