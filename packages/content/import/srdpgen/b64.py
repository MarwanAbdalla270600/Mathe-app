"""SRDP Bewegungsaufgaben, S. 22–31."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Bewegungsaufgaben'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=6461)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=6462)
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


# ---------------------------------------------------------------- Straßenrad-WM c) (1 aus 4, Diagramm deuten)
ST0 = ['{a} und {b} fahren mit der gleichen Geschwindigkeit.', '{a} befindet sich im Stillstand und {b} beschleunigt.',
       'Die Geschwindigkeit von {a} ist zu jedem Zeitpunkt höher als jene von {b}.', 'Die Geschwindigkeit von {a} ist konstant und {b} beschleunigt.']
NP = [('Lena', 'Tom'), ('Mia', 'Jonas'), ('Sara', 'Paul'), ('Eva', 'Felix'), ('Nina', 'David'), ('Lisa', 'Max'), ('Anna', 'Ben')]
V = []
for sc, T, c1, c2, (n1, n2) in grid([0, 1, 2, 3, 4, 5], [10, 20, 30, 15, 25], [8, 10, 12, 9], [3, 4, 5, 6], NP, n=900):
    ST = [x.format(a=n1, b=n2) for x in ST0]
    if sc == 0:   # s-t parallel
        f1, f2, yl, ok, ym = f'{c1}x+{c2 * 10}', f'{c1}x', 'Weg in Metern', 0, c1 * T + c2 * 10 + 10
    elif sc == 1:  # s-t: R1 waagrecht, R2 Parabel
        f1, f2, yl, ok, ym = f'{c1 * T}', f'{e(c1 / T, 9)}x^2', 'Weg in Metern', 1, c1 * T + 10
    elif sc == 2:  # v-t: R1 über R2, beide fallend parallel
        f1, f2, yl, ok, ym = f'{c1 + c2}-{e(c2 / T / 2, 9)}x', f'{c1}-{e(c2 / T / 2, 9)}x', 'Geschwindigkeit in m/s', 2, c1 + c2 + 3
    elif sc == 3:  # v-t: R1 konstant, R2 steigt (unter R1)
        f1, f2, yl, ok, ym = f'{c1 + c2}', f'{c2}+{e(c1 / T / 2, 9)}x', 'Geschwindigkeit in m/s', 3, c1 + c2 + 3
    elif sc == 4:  # v-t: R1 konstant, R2 steigt und überholt
        f1, f2, yl, ok, ym = f'{c1}', f'{c2}+{e((c1 - c2) * 2 / T, 9)}x', 'Geschwindigkeit in m/s', 3, 2 * c1 - c2 + 3
    else:          # v-t: beide konstant, R1 höher
        f1, f2, yl, ok, ym = f'{c1 + c2}', f'{c1}', 'Geschwindigkeit in m/s', 2, c1 + c2 + 3
    kind = 'Weg-Zeit-Diagramm' if 'Weg' in yl else 'Geschwindigkeit-Zeit-Diagramm'
    lab = [ST[ok]] + [s for i, s in enumerate(ST) if i != ok]
    addmc(V, lab, f1=f1, f2=f2, T=T, ym=ym, kind=kind, yl=yl, n1=n1, n2=n2)
G.mc('strassenrad-diagramm-deuten', 'ms_strassenrad-wm-c', 'Straßenrad-WM', 1, 2, TAGS + ['weg-zeit-diagramm', 'geschwindigkeit-zeit-diagramm'], V, 22, 'Straßenrad-WM', C1,
     '''Von zwei Radrennfahrern, [[o.n1]] ($R_1$) und [[o.n2]] ($R_2$), wurden auf einem Streckenabschnitt Diagramme aufgezeichnet. Die Abbildung zeigt ein **[[o.kind]]** über $[[o.T]]$ Sekunden (senkrechte Achse: [[o.yl]], waagrechte Achse: Zeit in Sekunden).

Kreuzen Sie die zutreffende Aussage an.''',
     'Im Weg-Zeit-Diagramm ist die Steigung die Geschwindigkeit; im Geschwindigkeit-Zeit-Diagramm ist die Steigung die Beschleunigung.',
     'Aus dem [[o.kind]] folgt: [[o.A]]',
     figs=funcfig('Zwei Graphen für die Radrennfahrer R1 und R2.', [('f1', 'R_1'), ('f2', 'R_2', True)], ('0', 'o.T'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Steig- bzw. Sinkflug b) (Lückentext)
V = []
for t0, T, pk, (a, b) in grid([500, 450, 600, 550, 400], [2200, 2400, 2000, 2500], [20, 25, 18, 22], [(1550, 1800), (1200, 1500), (1000, 1250), (1700, 1900), (800, 1100), (700, 900), (900, 1300)], n=600):
    if b >= T or a <= t0:
        continue
    g = lambda t: t * (t0 - t) * EX(-2 * t / t0)
    tx = max(range(1, t0), key=g)
    k = pk / g(tx)
    f = lambda t: k * g(t)
    I = integ(f, a, b)
    addgap(V, [f'$t_m = {t0}$ s', f'$t_m \\approx {r(tx, -1)}$ s', f'$t_m = {T}$ s'],
           [f'die Flughöhe im Zeitintervall $\\left[ {a};\\ {b} \\right]$ um rund ${th(round(-I))}$ m abnimmt', f'das Flugzeug im Zeitintervall $\\left[ {a};\\ {b} \\right]$ eine Strecke von rund ${th(round(-I))}$ m zurücklegt',
            f'die Flughöhe zum Zeitpunkt ${b}$ s rund ${th(round(-I))}$ m beträgt'],
           a=a, b=b, I=th(round(I)).replace('-', '-'), fx=f'{e(k, 12)}x({t0}-x)e^{{-{e(2 / t0, 9)}x}}', T=T, yl=math.ceil(pk / 5) * 5 + 5, ylo=-(math.ceil(-min(f(t) for t in range(t0, T, 20)) / 5) * 5 + 5))
G.gap('steig-sinkflug-maximale-flughoehe-integral', 'ms_steig-sinkflug-b', 'Steig- bzw. Sinkflug von Flugzeugen', 2, 4, TAGS + ['integral', 'aenderungsrate', 'interpretation'], V, 25, 'Steig', C3,
      f'''Die momentane Änderungsrate der Flughöhe (Steig- bzw. Sinkgeschwindigkeit) eines Flugzeugs wird modellhaft durch die Funktion $f$ beschrieben (siehe Abbildung; $t$ … Zeit in s, $f(t)$ in m/s). Zur Zeit $t = 0$ hebt das Flugzeug ab.

Es wird folgende Berechnung durchgeführt: $\\int_{{[[o.a]]}}^{{[[o.b]]}} f(t) \\,\\mathrm{{d}}t \\approx [[o.I]]$ m

{GAPTXT}

Das Flugzeug erreicht seine maximale Flughöhe zur Zeit **(1)**, und das Ergebnis der Berechnung bedeutet, dass **(2)**.''',
      'Die Flughöhe steigt, solange $f(t) > 0$ ist. Das Integral der Änderungsrate ist die Änderung der Flughöhe im Intervall.',
      '(1) Maximale Flughöhe dort, wo $f$ von positiv auf negativ wechselt (Nullstelle), nicht beim Maximum von $f$. (2) Integral der Steiggeschwindigkeit = Höhenänderung (negativ: Abnahme).',
      figs=funcfig('Steiggeschwindigkeit: zuerst positiv mit einem Maximum, nach einer Nullstelle negativ bis zur Landung.', [('fx', 'f')], ('0', 'o.T'), ('o.ylo', 'o.yl')))

# ---------------------------------------------------------------- Straßenbahn (3) a) (Lückentext, Formel)
V = []
for t1, t2, tq in grid([10, 5, 8, 12, 6], [30, 25, 20, 35, 40], [15, 12, 18, 20, 22, 14, 16, 25], n=500):
    if not t1 < tq < t2:
        continue
    d, q = t2 - t1, tq - t1
    addgap(V, ['die Beschleunigung der Straßenbahn in diesem Zeitintervall (in m/s²)', 'die mittlere Geschwindigkeit der Straßenbahn in diesem Zeitintervall (in m/s)',
               'den pro Sekunde zurückgelegten Weg der Straßenbahn (in m)'],
           [f'$v({tq}) = v_A + \\frac{{v_B - v_A}}{{{d}}} \\cdot {q}$', f'$v({tq}) = v_A + \\frac{{v_B - v_A}}{{{d}}} \\cdot {tq}$', f'$v({tq}) = \\frac{{v_B - v_A}}{{{d}}} \\cdot {tq}$'],
           t1=t1, t2=t2, tq=tq)
G.gap('strassenbahn-steigung-geschwindigkeitsformel', 'ms_strassenbahn-3-a', 'Straßenbahn (3)', 1, 3, TAGS + ['lineare-funktion', 'beschleunigung'], V, 26, 'Straßenbahn (3)', C1,
      f'''Eine Straßenbahn fährt von einer Haltestelle los. Ihre Geschwindigkeit nimmt im Zeitintervall $\\left[ [[o.t1]];\\ [[o.t2]] \\right]$ linear zu; dabei gilt $v([[o.t1]]) = v_A$ und $v([[o.t2]]) = v_B$ ($t$ … Zeit in s, $v(t)$ … Geschwindigkeit in m/s).

{GAPTXT}

Die Steigung dieser linearen Funktion beschreibt **(1)**, und für die Geschwindigkeit $[[o.tq]]$ Sekunden nach Beginn der Fahrt gilt **(2)**.''',
      'Die Steigung eines Geschwindigkeit-Zeit-Graphen ist eine Beschleunigung. Von $t = [[o.t1]]$ bis $t = [[o.tq]]$ vergehen $[[o.tq]] - [[o.t1]]$ Sekunden.',
      '(1) Steigung $= \\frac{\\Delta v}{\\Delta t}$ in m/s² = Beschleunigung. (2) Ausgehend von $v_A$ wird die Steigung mit der seit $t = [[o.t1]]$ vergangenen Zeit multipliziert.')

# ---------------------------------------------------------------- Kontrolle der Geschwindigkeit c) (2 aus 5)
V = []
for T, vm in grid([45, 40, 50, 36, 60, 48], [10.8, 12, 9, 13.5, 15, 11.2, 9.6], n=300):
    k = vm / (T / 3 * (2 * T / 3) ** 2)
    s = k * T ** 4 / 12
    V.append({'R1': f'Der im Zeitintervall $\\left[ 0;\\ {T} \\right]$ zurückgelegte Weg beträgt rund ${r(s, -1)}$ m.',
              'R2': f'Die Höchstgeschwindigkeit beträgt rund ${r(vm * 3.6, 0)}$ km/h.',
              'F1': f'Die Höchstgeschwindigkeit beträgt rund ${r(vm, 1)}$ km/h.',
              'F2': f'Der im Zeitintervall $\\left[ 0;\\ {T} \\right]$ zurückgelegte Weg beträgt rund ${r(vm * T, -1)}$ m.',
              'F3': f'Die Höchstgeschwindigkeit wird nach rund ${r(T / 2, 1)}$ s erreicht.',
              'T': T, 'vx': f'{e(k, 12)}x({T}-x)^2', 'ym': math.ceil(vm / 5) * 5 + 5})
G.mc2('geschwindigkeitsverlauf-weg-hoechstgeschwindigkeit', 'ms_kontrolle-geschwindigkeit-c', 'Kontrolle der Geschwindigkeit', 1, 3, TAGS + ['weg', 'integral', 'einheiten'], V, 27, 'Kontrolle', C3,
      '''Der dargestellte Graph zeigt annähernd den Geschwindigkeitsverlauf eines im Stadtgebiet fahrenden Autos (Zeit in s, Geschwindigkeit in m/s) im Zeitintervall $\\left[ 0;\\ [[o.T]] \\right]$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Der Weg ist die Fläche unter dem Graphen (z. B. mit Rechtecken oder Trapezen abschätzen). $1$ m/s $= 3{,}6$ km/h.',
      'Zutreffend: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=funcfig('Geschwindigkeit steigt vom Stillstand auf ein Maximum nach einem Drittel der Zeit und sinkt danach wieder auf null.', [('vx', 'v')], ('0', 'o.T'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Navigationsgeräte c) (Lückentext)
V = []
for L, v1, v2 in grid([200, 240, 120, 180, 300, 160], [100, 120, 90, 80, 130], [50, 60, 40, 70, 45], n=400):
    if v2 >= v1:
        continue
    ta, tb = L / 2 / v1, L / 2 / v2
    vm = L / (ta + tb)
    addgap(V, [f'$\\left( {r(ta, 2)} \\mid {L // 2} \\right)$', f'$\\left( {r(tb, 2)} \\mid {L // 2} \\right)$', f'$\\left( {r((ta + tb) / 2, 2)} \\mid {L // 2} \\right)$'],
           [f'rund ${r(vm, 1)}$ km/h', f'${r((v1 + v2) / 2, 1)}$ km/h', f'rund ${r(v1 * v2 / (v1 + v2), 1)}$ km/h'], L=L, v1=v1, v2=v2, avg=r((v1 + v2) / 2, 1))
G.gap('navigation-weghaelften-mittlere-geschwindigkeit', 'ms_navigationsgeraete-c', 'Navigationsgeräte', 2, 3, TAGS + ['mittlere-geschwindigkeit', 'weg-zeit-diagramm'], V, 27, 'Navigationsgeräte', C1,
      f'''Entlang einer $[[o.L]]$ km langen Strecke fährt jemand die erste Hälfte des Weges mit $[[o.v1]]$ km/h und die zweite Hälfte mit $[[o.v2]]$ km/h (jeweils konstant). Jemand behauptet, die mittlere Geschwindigkeit für die gesamte Fahrt betrage $[[o.avg]]$ km/h.

{GAPTXT}

Der Weg-Zeit-Graph dieser Fahrt (Zeit in h, Weg in km) besteht aus zwei Strecken mit dem Knickpunkt **(1)**, und die mittlere Geschwindigkeit beträgt tatsächlich **(2)**.''',
      'Zeit für eine Weghälfte = halbe Strecke durch Geschwindigkeit. Mittlere Geschwindigkeit = Gesamtweg durch Gesamtzeit.',
      '(1) Nach $\\frac{[[o.L]]/2}{[[o.v1]]}$ h ist die halbe Strecke zurückgelegt. (2) $\\frac{[[o.L]]}{t_1 + t_2}$ – nicht der Mittelwert der Geschwindigkeiten, weil die langsame Hälfte länger dauert.')

# ---------------------------------------------------------------- Der Pauliberg b) (Lückentext)
V = []
for dly, a, b in grid([1.5, 0.5, 1, 2, 0.75, 1.25], [8, 10, 12, 9, 6, 14], [4, 3.5, 5, 4.5, 3], n=500):
    if b - dly < 1:
        continue
    d = dm(dly)
    addgap(V, [f'$v = \\frac{{a}}{{b - {d}}}$', f'$v = \\frac{{a}}{{b}} - {d}$', f'$v = \\frac{{a}}{{b + {d}}}$'],
           [f'rund ${r(a / (b - dly), 2)}$ km/h', f'rund ${r(a / b, 2)}$ km/h', f'rund ${r(a / (b + dly), 2)}$ km/h'], d=d, a=a, b=dm(b))
G.gap('pauliberg-mittlere-geschwindigkeit-formel', 'ms_pauliberg-b', 'Der Pauliberg', 1, 3, TAGS + ['mittlere-geschwindigkeit', 'formel'], V, 28, 'Der Pauliberg', C1,
      f'''Sarah benötigt für eine $a$ Kilometer lange Wanderung $b$ Stunden. Leonie wandert auf der gleichen Strecke, startet aber $[[o.d]]$ Stunden später. Sarah und Leonie erreichen gleichzeitig das Ziel.

{GAPTXT}

Für die mittlere Geschwindigkeit $v$ von Leonie in km/h gilt **(1)**; für $a = [[o.a]]$ und $b = [[o.b]]$ beträgt sie **(2)**.''',
      'Leonie legt dieselbe Strecke in kürzerer Zeit zurück: Ihre Gehzeit ist $b - [[o.d]]$ Stunden.',
      '(1) $v = \\frac{\\text{Weg}}{\\text{Zeit}} = \\frac{a}{b - [[o.d]]}$. (2) Einsetzen: $\\frac{[[o.a]]}{[[o.b]] - [[o.d]]}$.', calc=True)

# ---------------------------------------------------------------- Blobbing a) (Lückentext)
V = []
for Jx, Jy, Bx, By, pc, xm in grid([0.5, 0.4, 0.6], [8, 7, 9, 7.5], [8, 7, 7.5], [2.4, 2.2, 2.5], [65, 60, 70], [10.5, 10, 11], n=600):
    al = math.degrees(math.atan((Jy - By) / (Bx - Jx)))
    H = Jy * pc / 100
    a = (By - H) / (Bx - xm) ** 2
    if a >= 0 or xm <= Bx:
        continue
    x0 = xm + math.sqrt(-H / a)
    al2 = math.degrees(math.atan((Bx - Jx) / (Jy - By)))
    addgap(V, [f'$\\alpha \\approx {r(al, 1)}^\\circ$', f'$\\alpha \\approx {r(al2, 1)}^\\circ$', f'$\\alpha \\approx {r(math.degrees(math.atan(Jy / Bx)), 1)}^\\circ$'],
           [f'rund ${r(x0, 2)}$ m', f'rund ${r(xm + (xm - Bx), 2)}$ m', f'rund ${r(xm + math.sqrt(H / -a) / 2, 2)}$ m'],
           Jx=dm(Jx), Jy=dm(Jy), Bx=dm(Bx), By=dm(By), pc=pc, xm=dm(xm))
G.gap('blobbing-tiefenwinkel-flugbahn', 'ms_blobbing-a', 'Blobbing', 2, 4, TAGS + ['quadratische-funktion', 'trigonometrie', 'flugbahn'], V, 29, 'Blobbing', C1,
      f'''Beim Blobbing springt eine Person (der Jumper) von einem Sprungturm auf ein Luftkissen und schleudert dadurch eine andere Person (den Blobber) in die Luft. Unmittelbar vor dem Absprung befindet sich der Jumper im Punkt $J = ([[o.Jx]] \\mid [[o.Jy]])$, der Blobber im Punkt $B = ([[o.Bx]] \\mid [[o.By]])$ (Angaben in m). Der Jumper sieht den Blobber unter dem Tiefenwinkel $\\alpha$.

Die Flugbahn des Blobbers wird durch $h(x) = a \\cdot x^2 + b \\cdot x + c$ beschrieben; sie beginnt im Punkt $B$. Die maximale Höhe entspricht $[[o.pc]]\\,\\%$ der Absprunghöhe des Jumpers und wird in einer waagrechten Entfernung von $[[o.xm]]$ m vom Sprungturm erreicht ($x$ … waagrechte Entfernung vom Sprungturm in m, $h(x)$ … Höhe über der Wasseroberfläche in m).

{GAPTXT}

Es gilt **(1)**, und der Blobber trifft in einer waagrechten Entfernung von **(2)** vom Sprungturm auf der Wasseroberfläche auf.''',
      'Tiefenwinkel: $\\tan(\\alpha) = \\frac{\\text{Höhenunterschied}}{\\text{waagrechter Abstand}}$. Scheitelform $h(x) = a \\cdot (x - [[o.xm]])^2 + H$ mit $B$ einsetzen, dann $h(x) = 0$ lösen.',
      '(1) $\\tan(\\alpha) = \\frac{[[o.Jy]] - [[o.By]]}{[[o.Bx]] - [[o.Jx]]}$. (2) Scheitel $([[o.xm]] \\mid H)$ mit $H = [[o.pc]]\\,\\% \\cdot [[o.Jy]]$; aus $h([[o.Bx]]) = [[o.By]]$ folgt $a$; dann die größere Nullstelle.', calc=True)

# ---------------------------------------------------------------- Golf a) (Lückentext)
V = []
for xm, p in grid([120, 100, 140, 150, 110, 130, 90], [40, 60, 80, 160, 170, 180, 200, 50], n=400):
    if abs(p - xm) < 20 or p >= 2 * xm:
        continue
    if p < xm:
        g1 = [f"$h_1'({p}) > 0$", f"$h_1'({p}) = 0$", f"$h_1'({p}) < 0$"]
    else:
        g1 = [f"$h_1'({p}) < 0$", f"$h_1'({p}) = 0$", f"$h_1'({p}) > 0$"]
    addgap(V, g1, [f"$h_1'({xm}) = 0$", f'$h_1({xm}) = 0$', f"$h_1''({xm}) = 0$"], xm=xm, p=p)
G.gap('golf-flugbahn-ableitung-vorzeichen', 'ms_golf-a', 'Golf', 1, 2, TAGS + ['ableitung', 'quadratische-funktion', 'extremstelle'], V, 30, 'Golf', C1,
      f'''Die Flugbahn eines Golfballs nach dem Abschlag wird durch die quadratische Funktion $h_1$ modelliert ($x$ … waagrechte Entfernung vom Abschlagpunkt in m, $h_1(x)$ … Flughöhe bei der Entfernung $x$ in m). Der Ball verlässt den Boden im Abschlagpunkt und erreicht an der Stelle $x = [[o.xm]]$ die größte Flughöhe.

{GAPTXT}

An der Stelle $x = [[o.p]]$ gilt **(1)**, und an der Stelle $x = [[o.xm]]$ gilt **(2)**.''',
      'Vor dem Hochpunkt steigt der Graph ($h_1\' > 0$), danach fällt er ($h_1\' < 0$). Im Hochpunkt ist die Tangente waagrecht.',
      '(1) Liegt $[[o.p]]$ vor bzw. nach dem Hochpunkt, ist die Steigung positiv bzw. negativ. (2) Im Hochpunkt gilt $h_1\'([[o.xm]]) = 0$; $h_1\'\'$ ist bei einer Parabel konstant negativ.', calc=False)

# ---------------------------------------------------------------- Bremsvorgänge a) (Zuordnung)
V = []
for acc, v0 in grid([4, 5, 2.5, 8, 6, 3], [20, 25, 15, 30, 12, 24], n=300):
    T = v0 / acc
    if T > 12 or abs(T - round(T, 2)) > 1e-9:
        continue
    V.append({'acc': dm(acc), 'v0': v0,
              'l1': f'die Zahl $-{dm(acc)}$', 'l2': f'die Zahl ${v0}$', 'l3': f'der Wert $\\frac{{{v0}}}{{{dm(acc)}}} = {r(T, 2)}$', 'l4': f'der Wert $\\frac{{{v0} \\cdot {r(T, 2)}}}{{2}} = {r(v0 * T / 2, 2)}$',
              'r1': 'Beschleunigung während der Vollbremsung in m/s²', 'r2': 'Geschwindigkeit zu Beginn der Vollbremsung in m/s', 'r3': 'Dauer der Vollbremsung in s', 'r4': 'Länge des Bremswegs in m',
              'r5': 'mittlere Geschwindigkeit während der Vollbremsung in m/s', 'r6': 'Geschwindigkeitsabnahme pro Meter Bremsweg'})
G.match('vollbremsung-koeffizienten-deuten', 'ms_bremsvorgaenge-a', 'Bremsvorgänge', 1, 3, TAGS + ['lineare-funktion', 'beschleunigung', 'interpretation'], V, 31, 'Bremsvorgänge', C3,
        '''Ein Fahrzeug wird durch eine Vollbremsung bis zum Stillstand abgebremst. Für die Zeit-Geschwindigkeit-Funktion gilt

$v(t) = -[[o.acc]] \\cdot t + [[o.v0]]$ ($t$ … Zeit in s ab Beginn der Vollbremsung, $v(t)$ … Geschwindigkeit in m/s).

Ordnen Sie den vier Zahlen bzw. Werten jeweils die zutreffende Bedeutung zu.''',
        'Die Steigung von $v$ ist die Beschleunigung, der Achsenabschnitt die Anfangsgeschwindigkeit. Stillstand: $v(t) = 0$. Bremsweg = Fläche unter dem Graphen.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].')

# ---------------------------------------------------------------- Bremsvorgänge a2) b2) (2 aus 5)
FAC = {'halbiert': (0.5, 'ein Viertel', 'die Hälfte'), 'verdoppelt': (2, 'das Vierfache', 'das Doppelte'), 'gedrittelt': (1 / 3, 'ein Neuntel', 'ein Drittel'),
       'verdreifacht': (3, 'das Neunfache', 'das Dreifache')}
V = []
for fk, v, sym in grid(list(FAC), [25, 20, 30, 15, 22, 18], [('t_1', 't_2'), ('t_R', 't_S'), ('t_1', 't_E')], n=300):
    f, ok, wr = FAC[fk]
    a, b = sym
    V.append({'R1': f'Wird die Anfangsgeschwindigkeit {fk}, so beträgt der Bremsweg bei gleicher negativer Beschleunigung {ok} des ursprünglichen Bremswegs.',
              'R2': f'Für den Anhalteweg gilt: $s_A = {v} \\cdot {a} + \\frac{{{v} \\cdot ({b} - {a})}}{{2}}$.',
              'R3': f'Der Anhalteweg ist um $\\frac{{{v} \\cdot ({b} - {a})}}{{2}}$ m länger als der während der Reaktionszeit zurückgelegte Weg.',
              'F1': f'Wird die Anfangsgeschwindigkeit {fk}, so beträgt der Bremsweg bei gleicher negativer Beschleunigung {wr} des ursprünglichen Bremswegs.',
              'F2': f'Für den Anhalteweg gilt: $s_A = {v} \\cdot {a} + \\frac{{{v} \\cdot {b}}}{{2}}$.',
              'F3': f'Für den Anhalteweg gilt: $s_A = \\frac{{{v} \\cdot {b}}}{{2}}$.',
              'F4': f'Der Anhalteweg ist um $\\frac{{{v} \\cdot {a}}}{{2}}$ m länger als der während der Reaktionszeit zurückgelegte Weg.',
              'v': v, 'a': a, 'b': b})
G.mc2('bremsweg-anhalteweg-aussagen', 'ms_bremsvorgaenge-b', 'Bremsvorgänge', 2, 4, TAGS + ['weg', 'integral', 'quadratische-abhaengigkeit'], V, 31, 'Bremsvorgänge', C3,
      '''Ein Fahrzeug fährt mit der konstanten Geschwindigkeit $[[o.v]]$ m/s. Zum Zeitpunkt $t = 0$ sieht die Lenkerin ein Hindernis. Bis zum Zeitpunkt $[[o.a]]$ (Reaktionszeit) fährt das Fahrzeug mit $[[o.v]]$ m/s weiter, dann bremst es mit konstanter negativer Beschleunigung und steht zum Zeitpunkt $[[o.b]]$ still ($t$ in s). Der Weg im Zeitintervall $\\left[ 0;\\ [[o.b]] \\right]$ heißt Anhalteweg $s_A$ (in m).

Bei einer Vollbremsung mit konstanter negativer Beschleunigung $a$ aus der Geschwindigkeit $v_0$ gilt für den Bremsweg $s_B = \\frac{v_0^2}{2 \\cdot |a|}$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Zeichnen Sie das Zeit-Geschwindigkeit-Diagramm: Rechteck bis $[[o.a]]$, danach ein Dreieck bis $[[o.b]]$. Der Bremsweg hängt quadratisch von $v_0$ ab.',
      'Anhalteweg = Rechteck $[[o.v]] \\cdot [[o.a]]$ plus Dreieck $\\frac{[[o.v]] \\cdot ([[o.b]] - [[o.a]])}{2}$; der Bremsweg ändert sich mit dem Quadrat des Faktors.', nR=3, nF=4)
