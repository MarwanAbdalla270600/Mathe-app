"""SRDP Bewegungsaufgaben, S. 17–24."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=6361)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=6362)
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


# ---------------------------------------------------------------- Flugreisen b) (1 aus 4, v-t-Graph)
V = []
for T, vT in grid([32, 30, 28, 36, 40, 24, 34], [70, 60, 80, 75, 65, 85], n=400):
    vals = [vT * T / 2, vT * T, vT / T, vT * T / 4]
    addmc(V, [f'rund ${r(x, 1)}$ m' for x in vals], T=T, vT=vT, vx=f'{e(vT / T, 9)}x', ym=vT + 10)
G.mc('flugzeug-startbahn-weg-aus-geschwindigkeit', 'ms_flugreisen-b-bw', 'Flugreisen', 1, 2, TAGS + ['weg', 'integral', 'lineare-funktion'], V, 17, 'Flugreisen', C3,
     '''Ein Flugzeug beschleunigt auf der Startbahn aus dem Stillstand und hebt nach $[[o.T]]$ s ab. Die Geschwindigkeit wird als lineare Funktion $v$ der Zeit $t$ modelliert; zum Zeitpunkt des Abhebens beträgt sie $[[o.vT]]$ m/s (siehe Abbildung, $t$ in s, $v(t)$ in m/s).

Kreuzen Sie die Länge desjenigen Weges an, den das Flugzeug bis zum Abheben zurücklegt.''',
     'Der zurückgelegte Weg entspricht der Fläche zwischen dem Graphen von $v$ und der Zeitachse.',
     'Die Fläche ist ein Dreieck: $\\frac{[[o.T]] \\cdot [[o.vT]]}{2}$ ergibt [[o.A]].',
     figs=funcfig('Steigende Gerade durch den Ursprung bis zum Abhebezeitpunkt.', [('vx', 'v')], ('0', 'o.T'), ('0', 'o.ym'), [('o.T', 'o.vT', 'Abheben')]),
     mist=[('B', 'Rechteck statt Dreieck berechnet.', 'Die Geschwindigkeit steigt von $0$ an – die Fläche ist ein Dreieck.'), ('C', 'Beschleunigung statt Weg berechnet.', 'Gefragt ist die Fläche, nicht die Steigung.')])

# ---------------------------------------------------------------- Teleskoplader b) (Zuordnung, Trapez-Diagramm)
V = []
for u, t, k in grid([0.2, 0.3, 0.4, 0.5, 0.25, 0.6], [6, 8, 10, 12, 9], [1, 2, 1.5], n=400):
    if t < 4 * k:
        continue
    ws = [u * k / 2, u * (t - k), u * (t - 2 * k), u * (t - 1.5 * k), u * t, u * k]
    V.append({'u': dm(u), 't': t, 'k': dm(k), 'tk': dm(t - k),
              'l1': f'$\\left[ {dm(t - k)};\\ {t} \\right]$', 'l2': f'$\\left[ 0;\\ {t} \\right]$', 'l3': f'$\\left[ {dm(k)};\\ {dm(t - k)} \\right]$', 'l4': f'$\\left[ 0;\\ {dm(t - k)} \\right]$',
              **{f'r{i + 1}': f'${r(w, 3)}$ m' for i, w in enumerate(ws)}, **pl('q', [(0, 0), (k, u), (t - k, u), (t, 0)]), 'ym': round(u * 1.4, 3), 'xm': t + 1})
G.match('teleskoplader-weg-trapez-zuordnen', 'ms_teleskoplader-b', 'Teleskoplader', 1, 3, TAGS + ['weg', 'integral', 'flaeche'], V, 17, 'Teleskoplader', C3,
        '''Die Länge des Teleskoparms eines Teleskopladers wird verändert. Die Geschwindigkeit eines Punktes am Ende des Teleskoparms ist im Geschwindigkeit-Zeit-Diagramm modellhaft dargestellt: Sie steigt in den ersten $[[o.k]]$ s linear auf $[[o.u]]$ m/s, bleibt bis zum Zeitpunkt $[[o.tk]]$ s konstant und sinkt dann bis zum Zeitpunkt $[[o.t]]$ s linear auf $0$ (Zeit in s).

Ordnen Sie den vier Zeitintervallen jeweils den in diesem Intervall zurückgelegten Weg zu.''',
        'Der Weg ist die Fläche unter dem Geschwindigkeit-Zeit-Graphen: Dreiecke an den Rändern, ein Rechteck in der Mitte.',
        'Flächen berechnen: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].',
        figs=polyfig('Trapezförmiger Geschwindigkeitsverlauf: linearer Anstieg, konstanter Abschnitt, linearer Abfall auf null.', [('q', 4)],
                     ("{ calc: '0' }", "{ calc: 'o.xm' }"), ("{ calc: '0' }", "{ calc: 'o.ym' }"), 'Zeit in s', 'Geschwindigkeit in m/s'), calc=True)

# ---------------------------------------------------------------- Autobus a) (1 aus 5, nicht zutreffend)
V = []
for v0, T, d in grid([15, 12, 18, 20, 10, 16], [20, 15, 24, 30, 12, 25], [5, 4, 3, 6, 2], n=600):
    if T % d:
        continue
    a = v0 / T
    true = [f'Die Beschleunigung beträgt während des gesamten Bremsvorgangs ${r(-a, 2)}$ m/s².',
            f'Die Geschwindigkeit nimmt alle ${d}$ s um ${r(a * d, 2)}$ m/s ab.',
            'Die Beschleunigung-Zeit-Funktion ist eine konstante Funktion.',
            'Der Graph der zugehörigen Weg-Zeit-Funktion ist Teil einer nach unten geöffneten Parabel.',
            f'Der Bremsweg beträgt ${r(v0 * T / 2, 1)}$ m.']
    false = [f'Der Autobus legt alle ${d}$ s eine gleich lange Strecke zurück.', f'Der Bremsweg beträgt ${r(v0 * T, 1)}$ m.',
             'Der Graph der zugehörigen Weg-Zeit-Funktion ist eine fallende Gerade.', f'Die Beschleunigung beträgt ${r(a, 2)}$ m/s².']
    R = G.R
    for _ in range(3):
        ok = R.choice(false)
        add5(V, ok, R.sample(true, 4), v0=v0, T=T, vx=f'{v0}-{e(a, 9)}x', ym=v0 + 3)
G.mc('autobus-bremsvorgang-nicht-zutreffend', 'ms_autobus-a', 'Autobus', 1, 3, TAGS + ['beschleunigung', 'weg', 'lineare-funktion'], V, 19, 'Autobus', C3,
     '''Ein Autobus bremst ab und verringert dabei seine Geschwindigkeit bis zum Stillstand. Die Geschwindigkeit wird durch die lineare Funktion $v$ modelliert: Zu Beginn des Bremsvorgangs ($t = 0$) beträgt sie $[[o.v0]]$ m/s, nach $[[o.T]]$ s steht der Autobus (siehe Abbildung; $t$ in s, $v(t)$ in m/s).

Kreuzen Sie die auf diesen Bremsvorgang **nicht** zutreffende Aussage an.''',
     'Konstante Steigung von $v$ heißt konstante Beschleunigung. Der Weg ist die Fläche unter dem Graphen von $v$ – bei abnehmender Geschwindigkeit wird sie pro Zeitabschnitt kleiner.',
     'Nicht zutreffend ist: [[o.A]] Die Beschleunigung ist $-\\frac{[[o.v0]]}{[[o.T]]}$ m/s², der Bremsweg $\\frac{[[o.v0]] \\cdot [[o.T]]}{2}$ m.',
     figs=funcfig('Fallende Gerade von der Anfangsgeschwindigkeit bis zum Stillstand.', [('vx', 'v')], ('0', 'o.T'), ('0', 'o.ym')), keys='ABCDE')

# ---------------------------------------------------------------- Haunold b) (Lückentext, Weg-Zeit)
V = []
for L, a, p, w, dly in grid([2, 3, 2.4, 1.8], [0.5, 0.4, 0.6], [0.5, 0.25, 0.4], [3, 3.6, 4, 4.5, 2.4], [0.5, 0.25, 0.75], n=800):
    b = a  # zweite Hälfte gleich schnell
    T = a + p + b
    v = L / 2 / a
    pos = lambda t: v * t if t <= a else (L / 2 if t <= a + p else min(L, L / 2 + v * (t - a - p)))
    ac = lambda t: max(0.0, w * (t - dly))
    tm = None
    for i in range(1, 4000):
        t = dly + i * 0.0005
        if ac(t) >= pos(t) - 1e-9 and ac(t) < L:
            tm = t
            break
    if tm is None or tm > T:
        continue
    fin = dly + L / w
    vv = L / (T - p)
    if w <= vv:
        continue
    t_np = w * dly / (w - vv)
    addgap(V, [hm(9, tm), hm(9, t_np), hm(9, a + p)], [hm(9, fin), hm(9, L / w), hm(9, T)],
           L=dm(L), am=round(a * 60), pm=round(p * 60), Tm=round(T * 60), w=dm(w), st=hm(9, dly), **pl('s', [(0, 0), (a, L / 2), (a + p, L / 2), (T, L)]), xm=round(max(T, fin) + 0.2, 1), ym=L)
G.gap('haunold-spaziergang-einholen-weg-zeit', 'ms_haunold-b', 'Haunold', 2, 4, TAGS + ['weg-zeit-diagramm', 'lineare-funktion'], V, 19, 'Haunold', C1,
      f'''Ein Spaziergang ist $[[o.L]]$ km lang. Luca und Florin starten um 9:00 Uhr. Für die erste Hälfte des Weges benötigen sie $[[o.am]]$ min, dann machen sie eine $[[o.pm]]$-minütige Pause und gehen anschließend gleich schnell wie vorher ohne Pause bis ins Ziel (insgesamt $[[o.Tm]]$ min). Ihr Weg-Zeit-Graph ist dargestellt (Zeit nach 9:00 Uhr in Stunden, Weg in km).

Andrea und Chris starten um [[o.st]] beim selben Startpunkt. Sie machen keine Pause und gehen mit einer konstanten Geschwindigkeit von $[[o.w]]$ km/h.

{GAPTXT}

Andrea und Chris holen Luca und Florin um **(1)** ein und erreichen das Ziel um **(2)**.''',
      'Zeichnen Sie den Graphen für Andrea und Chris als Gerade ab ihrem Startzeitpunkt ein. Der Schnittpunkt der beiden Graphen ist der Zeitpunkt des Einholens.',
      '(1) Schnittpunkt der Geraden $s = [[o.w]] \\cdot (t - t_{\\text{Start}})$ mit dem Weg-Zeit-Graphen von Luca und Florin (Pause beachten). (2) Startzeit plus $\\frac{[[o.L]]}{[[o.w]]}$ h.',
      figs=polyfig('Weg-Zeit-Graph von Luca und Florin: Anstieg bis zur Hälfte, waagrechter Abschnitt während der Pause, gleich steiler Anstieg bis zum Ziel.', [('s', 4)],
                   ("{ calc: '0' }", "{ calc: 'o.xm' }"), ("{ calc: '0' }", "{ calc: 'o.ym' }"), 'Zeit nach 9:00 Uhr in h', 'Weg in km'))

# ---------------------------------------------------------------- Im Vergnügungspark a) (2 aus 5)
V = []
for H, T, t1, g in grid([80, 60, 100, 70, 90, 75], [3, 2.5, 3.5, 2], [1, 1.5, 2, 2.5], [10, 9.81], n=600):
    if t1 >= T or g * T * T / 2 >= H:
        continue
    vk = g * t1 * 3.6
    gs = dm(g)
    hg = dm(g / 2)
    d = {'R1': f'Die Geschwindigkeit der Kabine beträgt ${dm(t1)}$ s nach Beginn des freien Falles rund ${r(vk, 1)}$ km/h.',
         'R2': f'Für die Höhe gilt: $h(t) = {H} - {hg} \\cdot t^2$.',
         'R3': 'Der Graph von $h$ ist im Intervall $\\left[ 0;\\ ' + dm(T) + ' \\right]$ streng monoton fallend und negativ gekrümmt.',
         'F1': f'Die Geschwindigkeit der Kabine beträgt ${dm(t1)}$ s nach Beginn des freien Falles rund ${r(g * t1, 1)}$ km/h.',
         'F2': f'Für die Höhe gilt: $h(t) = {H} - {gs} \\cdot t$.',
         'F3': 'Der Graph von $h$ ist im Intervall $\\left[ 0;\\ ' + dm(T) + ' \\right]$ streng monoton fallend und positiv gekrümmt.',
         'F4': f'Nach ${dm(T / 2)}$ s hat die Kabine die Hälfte der in ${dm(T)}$ s zurückgelegten Fallstrecke zurückgelegt.'}
    V.append({**d, 'H': H, 'T': dm(T), 'g': gs})
G.mc2('freifallturm-geschwindigkeit-hoehenfunktion', 'ms_vergnuegungspark-a', 'Im Vergnügungspark', 1, 3, TAGS + ['freier-fall', 'quadratische-funktion', 'einheiten'], V, 20, 'Im Vergnügungspark', C3,
      '''Bei einem Freifallturm fällt eine Kabine aus dem Stillstand senkrecht nach unten. Sie fällt aus einer Höhe von $[[o.H]]$ m für $[[o.T]]$ s im freien Fall; die Beschleunigung beträgt dabei konstant $[[o.g]]$ m/s² (Luftwiderstand vernachlässigt).

$t$ … Zeit in s mit $t = 0$ für den Beginn des freien Falles, $h(t)$ … Höhe der Kabine über dem Boden zur Zeit $t$ in m

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$v(t) = [[o.g]] \\cdot t$ in m/s; Umrechnung: $1$ m/s $= 3{,}6$ km/h. Die Fallstrecke ist $\\frac{[[o.g]]}{2} \\cdot t^2$.',
      'Zutreffend sind die Aussagen mit $v = [[o.g]] \\cdot t \\cdot 3{,}6$ km/h, mit $h(t) = [[o.H]] - \\frac{[[o.g]]}{2} t^2$ bzw. mit dem fallenden, negativ gekrümmten Graphen.', nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Mondrakete Saturn V c) (1 aus 4, Fläche schätzen)
V = []
for a, b, (t1, t2) in grid([1.6, 1.4, 1.8, 1.5, 2.0], [0.053, 0.04, 0.06, 0.07, 0.03], [(5, 13), (4, 12), (2, 10), (6, 14), (3, 11), (5, 15), (4, 10)], n=400):
    v = lambda t: a * t + b * t * t
    s = integ(v, t1, t2)
    vals = [s, v(t2) * (t2 - t1), v(t2) - v(t1), (v(t2) - v(t1)) * (t2 - t1) / 2]
    if not spread(vals, 0.2):
        continue
    addmc(V, [f'rund ${r(x, -1)}$ m' for x in vals], t1=t1, t2=t2, vx=f'{e(b)}x^2+{e(a)}x', ym=math.ceil(v(15) / 5) * 5 + 5)
G.mc('mondrakete-weg-flaeche-schaetzen', 'ms_mondrakete-saturn-v-c', 'Mondrakete Saturn V', 1, 3, TAGS + ['weg', 'integral', 'schaetzen'], V, 21, 'Mondrakete', C3,
     '''Nach dem Start fliegt eine Mondrakete zunächst senkrecht nach oben. Das zugehörige Geschwindigkeit-Zeit-Diagramm ist modellhaft dargestellt (Zeit in s, Geschwindigkeit in m/s).

Kreuzen Sie den Wert an, der die Länge des Weges, den die Rakete im Zeitintervall $\\left[ [[o.t1]];\\ [[o.t2]] \\right]$ zurücklegt, am besten abschätzt.''',
     'Der Weg ist die Fläche unter dem Graphen. Schätzen Sie sie z. B. durch ein Trapez ab.',
     'Trapez: $\\frac{v([[o.t1]]) + v([[o.t2]])}{2} \\cdot ([[o.t2]] - [[o.t1]])$ liefert ungefähr [[o.A]].',
     figs=funcfig('Steigender, leicht positiv gekrümmter Geschwindigkeitsverlauf ab dem Ursprung.', [('vx', 'v')], ('0', '15'), ('0', 'o.ym')),
     mist=[('C', 'Geschwindigkeitsänderung statt Weg bestimmt.', 'Der Weg ist die Fläche unter dem Graphen, nicht die Differenz der Funktionswerte.')])

# ---------------------------------------------------------------- Schiffsfähre b) (1 aus 5, s-t-Graph)
V = []
for L, T in grid([320, 280, 400, 360, 240, 300], [220, 200, 240, 180, 160], n=200):
    s = lambda t: L * (3 * (t / T) ** 2 - 2 * (t / T) ** 3)
    sp = lambda t: L * (6 * t / T ** 2 - 6 * t * t / T ** 3)
    R = G.R
    for _ in range(4):
        t1 = R.choice([0.3, 0.4, 0.45, 0.5, 0.6]) * T
        e1 = R.choice([0.05, 0.1, 0.15]) * T
        m1 = R.choice([0.45, 0.5, 0.55]) * T
        w = 0.1 * T
        true = [f'Die mittlere Geschwindigkeit im Zeitintervall $\\left[ 0;\\ {T} \\right]$ beträgt rund ${r(L / T, 2)}$ m/s.',
                f'Die Geschwindigkeit ist nach rund ${r(T / 2, 0)}$ s maximal.',
                f'Die mittlere Geschwindigkeit im Zeitintervall $\\left[ 0;\\ {r(t1, 0)} \\right]$ ist geringer als die momentane Geschwindigkeit bei ${r(t1, 0)}$ s Fahrzeit.',
                f'Der zurückgelegte Weg im Zeitintervall $\\left[ {r(m1, 0)};\\ {r(m1 + w, 0)} \\right]$ ist länger als der im Zeitintervall $\\left[ {r(e1, 0)};\\ {r(e1 + w, 0)} \\right]$.']
        false = [f'Die mittlere Geschwindigkeit im Zeitintervall $\\left[ 0;\\ {T} \\right]$ beträgt rund ${r(T / L, 2)}$ m/s.',
                 f'Die Geschwindigkeit ist im Zeitintervall $\\left[ 0;\\ {T} \\right]$ monoton steigend.',
                 f'Die Beschleunigung ist nach rund ${r(T / 2, 0)}$ s maximal.',
                 f'Der zurückgelegte Weg im Zeitintervall $\\left[ {r(e1, 0)};\\ {r(e1 + w, 0)} \\right]$ ist länger als der im Zeitintervall $\\left[ {r(m1, 0)};\\ {r(m1 + w, 0)} \\right]$.',
                 f'Die mittlere Geschwindigkeit im Zeitintervall $\\left[ 0;\\ {r(t1, 0)} \\right]$ ist größer als die momentane Geschwindigkeit bei ${r(t1, 0)}$ s Fahrzeit.']
        add5(V, R.choice(true), R.sample(false, 4), L=L, T=T, sx=f'{e(3 * L / T ** 2, 9)}x^2-{e(2 * L / T ** 3, 12)}x^3', ym=L + 40)
G.mc('schiffsfaehre-weg-zeit-aussagen', 'ms_schiffsfaehre-b', 'Schiffsfähre', 2, 3, TAGS + ['weg-zeit-diagramm', 'mittlere-geschwindigkeit', 'beschleunigung'], V, 23, 'Schi', C1,
     '''Das Weg-Zeit-Diagramm beschreibt die Fahrt einer Schiffsfähre, die von einer Anlegestelle zur gegenüberliegenden, $[[o.L]]$ m entfernten Anlegestelle fährt; die Fahrt dauert $[[o.T]]$ s. Der Graph ist bis zur Mitte der Fahrzeit positiv und danach negativ gekrümmt; er ist symmetrisch bezüglich seines Wendepunkts.

Kreuzen Sie die zutreffende Aussage an.''',
     'Steigung des Weg-Zeit-Graphen = Geschwindigkeit, Krümmung = Beschleunigung. Am Wendepunkt ist die Geschwindigkeit maximal und die Beschleunigung null.',
     'Zutreffend ist: [[o.A]]',
     figs=funcfig('S-förmiger Weg-Zeit-Graph von 0 bis zur Gesamtstrecke, flach am Anfang und am Ende, am steilsten in der Mitte.', [('sx', 's')], ('0', 'o.T'), ('0', 'o.ym')), keys='ABCDE')

# ---------------------------------------------------------------- Bordcomputer c) (1 aus 5, v-t-Graph)
V = []
for sc, sh in grid([1, 0.9, 1.1, 1.2, 0.8, 1.05], [0, 0.1, -0.1, 0.2], n=200):
    pts = [(0, 1.5 * sc + sh), (3, 1.88 * sc + sh), (8, 1.5 * sc + sh), (12, 1.0 * sc + sh)]
    cs = lsolve([[x ** 3, x ** 2, x, 1] for x, _ in pts], [y for _, y in pts])
    v = lambda t: cs[0] * t ** 3 + cs[1] * t ** 2 + cs[2] * t + cs[3]
    vp = lambda t: 3 * cs[0] * t * t + 2 * cs[1] * t + cs[2]
    R = G.R
    for _ in range(5):
        a = R.choice([4, 5, 6])
        b = a + R.choice([3, 4, 5, 6])
        if b > 12 or max(vp(a + i * (b - a) / 50) for i in range(51)) >= 0:
            continue
        lo, hi = v(b), v(a)
        mean = integ(v, a, b) / (b - a)
        kin = round((lo + 0.4 * (hi - lo)) * 60)
        kout = round((lo - 0.25) * 60 / 5) * 5
        true = [f'Die Beschleunigung des PKW ist im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$ negativ.',
                f'Es gibt einen Zeitpunkt im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$, zu dem der PKW mit ${kin}$ km/h fährt.',
                f'Die mittlere Geschwindigkeit des PKW ist im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$ größer als ${r(lo, 2)}$ km/min.']
        false = [f'Der vom PKW zurückgelegte Weg nimmt im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$ ab.',
                 f'Die Geschwindigkeit des PKW nimmt im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$ zu.',
                 f'Die mittlere Geschwindigkeit des PKW ist im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$ geringer als ${r(lo, 2)}$ km/min.',
                 f'Es gibt einen Zeitpunkt im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$, zu dem der PKW mit ${kout}$ km/h fährt.',
                 f'Die Beschleunigung des PKW ist im Intervall $\\left[ {a}\\text{{ min}};\\ {b}\\text{{ min}} \\right]$ positiv.']
        add5(V, R.choice(true), R.sample(false, 4), vx=poly_tex(cs), ym=2.5 * sc + 0.5)
G.mc('bordcomputer-geschwindigkeit-aussagen', 'ms_bordcomputer-c', 'Bordcomputer', 2, 3, TAGS + ['geschwindigkeit', 'beschleunigung', 'einheiten'], V, 23, 'Bordcomputer', C1,
     '''Ein Bordcomputer hat $12$ min lang die Geschwindigkeit eines PKW aufgezeichnet. Der Graph der Geschwindigkeit-Zeit-Funktion $v$ ist modellhaft dargestellt (Zeit in min, Geschwindigkeit in km/min).

Kreuzen Sie die zutreffende Aussage an.''',
     'Fallender Graph von $v$: negative Beschleunigung. Der Weg nimmt nie ab, solange $v > 0$ ist. Umrechnung: $1$ km/min $= 60$ km/h.',
     'Zutreffend ist: [[o.A]]',
     figs=funcfig('Geschwindigkeit steigt anfangs leicht bis zu einem Maximum nach etwa 3 min und fällt danach bis zum Ende ab.', [('vx', 'v')], ('0', '12'), ('0', 'o.ym')), keys='ABCDE', calc=True)
