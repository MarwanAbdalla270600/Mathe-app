"""SRDP Änderungsmaße, S. 29–36."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Aenderungsmasse'
G = Gen(S, fmt='BHS_TEIL_A', grade=10, seed=6261)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=11, seed=6262)
bc.init(G)
C1 = ['A4 1.1']
TAGS = ['aenderungsmasse']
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


# ---------------------------------------------------------------- Bahnverkehr in Österreich c) (Lückentext, Balkendiagramm)
BASEB = [209.8, 209.3, 224.1, 233.2, 235.1]
V = []
for sd in range(800):
    R = G.R
    vals = [round(v + R.uniform(-7, 7), 1) for v in BASEB]
    y0 = R.choice([2008, 2009, 2010, 2011, 2012, 2013])
    if vals[-1] <= vals[0]:
        continue
    mx, mn = max(vals), min(vals)
    rel = (vals[-1] - vals[0]) / vals[0]
    if mx - mn < 5:
        continue
    addgap(V, [f'${r(mx - mn, 1)}$ Millionen', f'${r(vals[-1] - vals[0], 1)}$ Millionen', f'${r(mx - vals[1], 1)}$ Millionen'],
           [f'die Fahrgastzahl von {y0} bis {y0 + 4} um rund ${r(rel * 100, 0)}\\,\\%$ gestiegen ist',
            f'die Fahrgastzahl von {y0} bis {y0 + 4} jährlich um rund ${r(rel * 100, 0)}\\,\\%$ gestiegen ist',
            f'die Fahrgastzahl von {y0} bis {y0 + 4} um rund ${r(rel, 2)}$ Millionen gestiegen ist'],
           y0=y0, y4=y0 + 4, v0=dm(vals[0]), v4=dm(vals[-1]), rv=r(rel, 2), **{f'b{i}': v for i, v in enumerate(vals)})
G.gap('bahnverkehr-fahrgaeste-spannweite-relative-aenderung', 'ms_bahnverkehr-oesterreich-c', 'Bahnverkehr in Österreich', 1, 3, TAGS + ['relative-aenderung', 'spannweite'], V, 29,
      'Bahnverkehr in Österreich', C1,
      f'''Das Balkendiagramm zeigt die Fahrgastzahlen einer Bahngesellschaft für fünf aufeinanderfolgende Jahre ab dem Jahr $[[o.y0]]$ (in Millionen, Balken von links nach rechts).

Es wird folgende Berechnung durchgeführt: $\\frac{{[[o.v4]] - [[o.v0]]}}{{[[o.v0]]}} \\approx [[o.rv]]$

{GAPTXT}

Die Spannweite der Fahrgastzahlen beträgt **(1)**, und das Ergebnis der Berechnung bedeutet, dass **(2)**.''',
      'Spannweite = größter minus kleinster Wert. Der Bruch ist eine relative Änderung über den gesamten Zeitraum.',
      '(1) Größter minus kleinster Balkenwert. (2) $\\frac{\\text{neu} - \\text{alt}}{\\text{alt}}$ ist die relative Änderung vom ersten bis zum letzten Jahr (in Prozent: mal $100$) – nicht pro Jahr.',
      figs=bars('Fünf Balken mit den Fahrgastzahlen in Millionen für fünf aufeinanderfolgende Jahre.', ['1. Jahr', '2. Jahr', '3. Jahr', '4. Jahr', '5. Jahr'], [f'b{i}' for i in range(5)]))

# ---------------------------------------------------------------- Der Bodensee b) (1 aus 4, Graph)
V = []
for sy, sh, (a, d) in grid([1, 0.95, 1.05, 0.9, 1.1, 0.97], [0, 3, -3, 5], [(12, 6), (10, 6), (14, 6), (16, 4), (8, 4), (18, 6), (20, 8), (12, 8), (6, 4), (22, 6)], n=400):
    pts = [(0, 43 * sy + sh), (8, 85.5 * sy + sh), (20, 52 * sy + sh), (34, 11 * sy + sh)]
    cs = lsolve([[x ** 3, x ** 2, x, 1] for x, _ in pts], [y for _, y in pts])
    f = lambda t: cs[0] * t ** 3 + cs[1] * t ** 2 + cs[2] * t + cs[3]
    b = a + d
    if a + d > 34 or min(f(t / 2) for t in range(69)) < 3:
        continue
    q = (f(b) - f(a)) / d
    fp = 3 * cs[0] * ((a + b) / 2) ** 2 + 2 * cs[1] * (a + b) / 2 + cs[2]
    vals = [q, f(b) - f(a), (f(b) - f(a)) / f(a) * 100, -q]
    if not spread(vals, 0.3):
        continue
    U = ' µg/L pro Jahr'
    addmc(V, [f'rund ${r(q, 1)}${U}', f'rund ${r(f(b) - f(a), 1)}${U}', f'rund ${r((f(b) - f(a)) / f(a) * 100, 1)}${U}', f'rund ${r(-q, 1)}${U}'],
          a=a, b=b, fx=poly_tex(cs), ym=math.ceil(f(8) / 10) * 10 + 10)
G.mc('bodensee-phosphor-mittlere-aenderungsrate-graph', 'ms_bodensee-b', 'Der Bodensee', 1, 3, TAGS + ['mittlere-aenderungsrate', 'graph'], V, 30, 'Der Bodensee', C1,
     '''Der Phosphorgehalt in einem See kann für einen Zeitraum von 34 Jahren näherungsweise durch eine Polynomfunktion $f$ beschrieben werden ($t$ … Zeit in Jahren ab Beobachtungsbeginn, $f(t)$ … Phosphorgehalt in Mikrogramm pro Liter, µg/L). Der Graph von $f$ ist unten dargestellt.

Kreuzen Sie an, welcher Wert der mittleren Änderungsrate des Phosphorgehalts im Zeitintervall $\\left[ [[o.a]];\\ [[o.b]] \\right]$ am besten entspricht.''',
     'Lesen Sie $f([[o.a]])$ und $f([[o.b]])$ am Graphen ab. Mittlere Änderungsrate = Differenz der Funktionswerte durch die Intervalllänge.',
     '$\\frac{f([[o.b]]) - f([[o.a]])}{[[o.b]] - [[o.a]]}$ ergibt [[o.A]]. Der Gehalt nimmt in diesem Intervall ab, daher ist die Rate negativ.',
     figs=funcfig('Graph von f: Anstieg bis zu einem Maximum nach etwa 8 Jahren, danach Abnahme bis zum Ende des Zeitraums.', [('fx', 'f')], ('0', '34'), ('0', 'o.ym')),
     mist=[('B', 'Nicht durch die Intervalllänge dividiert.', 'Die Änderungsrate ist die Änderung **pro Jahr**.'), ('D', 'Vorzeichen vergessen.', 'Der Graph fällt im Intervall – die Rate ist negativ.')])

# ---------------------------------------------------------------- Section-Control b) (Lückentext, Weg-Zeit-Graph)
V = []
for D, T1, T2, v0 in grid([2000, 1600, 2400, 1800, 1200], [60, 70, 80, 50], [100, 110, 120, 90], [30, 25, 35, 20], n=600):
    if T2 - T1 < 30:
        continue
    c = v0
    a, b = lsolve([[T1 ** 3, T1 ** 2], [T2 ** 3, T2 ** 2]], [D / 2 - c * T1, D - c * T2])
    sp = lambda t: 3 * a * t * t + 2 * b * t + c
    if min(sp(t / 2) for t in range(2 * T2 + 1)) < 2:
        continue
    v1, v2 = D / 2 / T1, D / 2 / (T2 - T1)
    addgap(V, [f'rund ${r(v1, 1)}$ m/s', f'rund ${r(D / T2, 1)}$ m/s', f'rund ${r(v2, 1)}$ m/s'],
           [f'für die zweite Weghälfte (${th(D // 2)}$ m) weniger Zeit benötigt wird als für die erste', 'der Graph auf der zweiten Weghälfte linksgekrümmt ist',
            'die zweite Weghälfte später durchfahren wird als die erste'],
           D=th(D), H=th(D // 2), T2=T2, sx=f'{e(a, 12)}x^3+{e(b, 9)}x^2+{e(c)}x', ym=round(D * 1.15))
G.gap('section-control-mittlere-geschwindigkeit-weghaelfte', 'ms_section-control-b', 'Section-Control', 1, 3, TAGS + ['mittlere-aenderungsrate', 'geschwindigkeit'], V, 31, 'Section-Control', C1,
      f'''Bei einer *Section-Control* wird die mittlere Geschwindigkeit über eine längere Strecke ermittelt. Im Weg-Zeit-Diagramm ist die Fahrt eines Fahrzeugs in einem überprüften Bereich der Länge $[[o.D]]$ m dargestellt (Zeit in s, Weg in m).

{GAPTXT}

Die mittlere Geschwindigkeit auf der ersten Weghälfte beträgt **(1)**; sie ist kleiner als jene auf der zweiten Weghälfte, weil **(2)**.''',
      'Suchen Sie die Zeit, zu der die halbe Strecke zurückgelegt ist. Mittlere Geschwindigkeit = Weg durch Zeit.',
      '(1) Halbe Strecke durch die abgelesene Zeit. (2) Gleich lange Wege: Wer weniger Zeit braucht, ist im Mittel schneller.',
      figs=funcfig('Weg-Zeit-Graph: zunächst steil, dann flacher, gegen Ende wieder steiler ansteigend bis zur Gesamtstrecke.', [('sx', 's')], ('0', 'o.T2'), ('0', 'o.ym')))

# ---------------------------------------------------------------- Section-Control a) (1 aus 4)
V = []
for L, v, p in grid([6, 5, 8, 4, 10, 3, 12], [60, 80, 100, 50, 30, 70], [10, 20, 15, 25, 5], n=400):
    t0 = L / v * 60
    t1 = L / (v * (1 + p / 100)) * 60
    red = (1 - 1 / (1 + p / 100)) * 100
    addmc(V, [f'Die Fahrzeit sinkt von ${r(t0, 2)}$ min auf rund ${r(t1, 2)}$ min, also nur um rund ${r(red, 2)}\\,\\%$ – die Behauptung ist falsch.',
              f'Die Fahrzeit sinkt von ${r(t0, 2)}$ min auf ${r(t0 * (1 - p / 100), 2)}$ min, also um genau ${p}\\,\\%$ – die Behauptung ist richtig.',
              f'Die Fahrzeit sinkt um rund ${r(p / (100 - p) * 100, 2)}\\,\\%$, also um mehr als ${p}\\,\\%$ – die Behauptung ist falsch.',
              f'Die Fahrzeit sinkt von ${r(t0, 2)}$ min auf rund ${r(t1, 2)}$ min; die Differenz beträgt ${p}\\,\\%$ der neuen Fahrzeit – die Behauptung ist richtig.'],
          L=L, v=v, p=p, v1=r(v * (1 + p / 100), 1))
G.mc('section-control-prozentuelle-fahrzeitverkuerzung', 'ms_section-control-a', 'Section-Control', 2, 3, TAGS + ['relative-aenderung', 'indirekte-proportionalitaet'], V, 36, 'Section-Control', C1,
     '''In einem $[[o.L]]$ km langen Baustellenbereich wird eine *Section-Control* errichtet. Es gilt eine zulässige Höchstgeschwindigkeit von $[[o.v]]$ km/h.

Jemand behauptet: „Wenn ich die zulässige Höchstgeschwindigkeit im gesamten Baustellenbereich um $[[o.p]]\\,\\%$ überschreite, dann verkürzt sich meine Fahrzeit im Baustellenbereich um $[[o.p]]\\,\\%$.“

Kreuzen Sie die zutreffende Überprüfung der Behauptung an.''',
     'Fahrzeit $= \\frac{\\text{Weg}}{\\text{Geschwindigkeit}}$ – Zeit und Geschwindigkeit sind indirekt proportional. Vergleichen Sie die Fahrzeiten bei $[[o.v]]$ km/h und bei $[[o.v1]]$ km/h.',
     'Bei $[[o.v1]]$ km/h beträgt die Fahrzeit das $\\frac{1}{1 + [[o.p]]/100}$-Fache der ursprünglichen: [[o.A]]',
     mist=[('B', 'Direkte statt indirekte Proportionalität angenommen.', 'Die Zeit sinkt auf das $\\frac{1}{1{,}…}$-Fache, nicht auf das $(1 - p)$-Fache.'),
           ('D', 'Prozentsatz auf die neue Fahrzeit bezogen.', 'Die Verkürzung wird auf die ursprüngliche Fahrzeit bezogen.')])

# ---------------------------------------------------------------- Gondelbahn auf den Untersberg a) (2 aus 5, Zeichnung)
NAMES = ['Talstation', 'Stütze I', 'Stütze II', 'Bergstation']
V = []
for sd in range(800):
    R = G.R
    xs = [0, round(1385 + R.uniform(-150, 150)), 0, round(2521 + R.uniform(-200, 200))]
    xs[2] = xs[1] + round(327 + R.uniform(-60, 60))
    ys = [round(456 + R.uniform(-60, 60)), round(1148 + R.uniform(-80, 80)), round(1382 + R.uniform(-80, 80)), round(1776 + R.uniform(-100, 100))]
    i, j = R.choice([(0, 3), (0, 3), (0, 1), (1, 2), (2, 3), (0, 2), (1, 3)])
    q = (ys[j] - ys[i]) / (xs[j] - xs[i])
    A_, B_ = NAMES[i], NAMES[j]
    qs, qp = r(q, 2), r(q * 100, 0)
    d = {'R1': f'Zwischen {A_} und {B_} nimmt die Höhe des Seils pro Meter horizontaler Entfernung durchschnittlich um rund ${qs}$ m zu.',
         'R2': f'Die mittlere Steigung zwischen {A_} und {B_} beträgt rund ${qp}\\,\\%$.',
         'R3': f'Pro $100$ m horizontaler Entfernung gewinnt man zwischen {A_} und {B_} im Mittel rund ${qp}$ m an Höhe.',
         'F1': f'Der Steigungswinkel zwischen {A_} und {B_} beträgt rund ${qp}^\\circ$.',
         'F2': f'Pro Meter Seillänge nimmt die Höhe zwischen {A_} und {B_} um rund ${qs}$ m zu.',
         'F3': f'Der Höhenunterschied zwischen {A_} und {B_} beträgt rund ${qs}$ km.',
         'F4': f'Pro Meter Höhenunterschied legt man zwischen {A_} und {B_} horizontal rund ${qs}$ m zurück.'}
    V.append({**d, 'yi': ys[i], 'yj': ys[j], 'xi': xs[i], 'xj': xs[j], 'qs': qs, **pl('c', list(zip(xs, ys))),
              **{f'p{k}x': xs[k] for k in range(4)}, **{f'p{k}y': ys[k] for k in range(4)}, 'xm': xs[3] + 300, 'ymx': ys[3] + 200})
G.mc2('gondelbahn-differenzenquotient-deutung', 'ms_gondelbahn-untersberg-a', 'Gondelbahn auf den Untersberg', 1, 3, TAGS + ['differenzenquotient', 'steigung', 'interpretation'], V, 31,
      'Gondelbahn auf den Untersberg', C1,
      '''Die Abbildung zeigt vereinfacht den Verlauf des Tragseils einer Gondelbahn von der Talstation über zwei Stützen zur Bergstation ($x$ … horizontaler Abstand von der Talstation in m, $y$ … Höhe über dem Meeresniveau in m).

Es wird folgende Berechnung durchgeführt:

$\\frac{\\Delta y}{\\Delta x} = \\frac{[[o.yj]] - [[o.yi]]}{[[o.xj]] - [[o.xi]]} \\approx [[o.qs]]$

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$\\frac{\\Delta y}{\\Delta x}$ ist eine mittlere Steigung: Höhenänderung pro horizontalem Meter – kein Winkel und nicht pro Meter Seillänge.',
      'Der Differenzenquotient gibt die durchschnittliche Höhenzunahme pro Meter horizontaler Entfernung an ($[[o.qs]]$ m pro m, also rund $[[o.qs]] \\cdot 100\\,\\%$ Steigung).',
      nR=3, nF=4,
      figs=polyfig('Tragseil als Streckenzug von der Talstation über Stütze I und Stütze II zur Bergstation, jeweils ansteigend.', [('c', 4)], ("{ calc: '0' }", "{ calc: 'o.xm' }"),
                   ("{ calc: '0' }", "{ calc: 'o.ymx' }"), 'x in m', 'y in m',
                   [('p0', 'Talstation', 'n'), ('p1', 'Stütze I', 'n'), ('p2', 'Stütze II', 'n'), ('p3', 'Bergstation', 'n')]))

# ---------------------------------------------------------------- Lernen b) (1 aus 4, Tabelle)
TL = [('0 min', 0), ('20 min', 1 / 3), ('60 min', 1), ('9 h', 9), ('24 h', 24), ('48 h', 48), ('6 Tage', 144), ('31 Tage', 744)]
BASEL = [100, 56, 44, 35, 31, 27, 23, 14]
V = []
for sd in range(800):
    R = G.R
    vals = [100] + sorted({round(v + R.uniform(-4, 4)) for v in BASEL[1:]}, reverse=True)
    if len(vals) < 8:
        continue
    i, j = R.choice([(1, 3), (1, 3), (2, 4), (1, 4), (3, 5), (2, 3), (3, 4), (1, 2), (2, 5), (1, 5)])
    dh = TL[j][1] - TL[i][1]
    dv = vals[j] - vals[i]
    opts_ = [dv / dh, dv / TL[j][1], dv / (dh * 60), -dv / dh]
    if not spread(opts_, 0.1):
        continue
    addmc(V, [f'rund ${r(x, 3 if abs(x) < 0.1 else 2)}$ Prozentpunkte pro Stunde' for x in opts_], ti=TL[i][0], tj=TL[j][0], **{f'w{k}': vals[k] for k in range(8)})
G.mc('vergessenskurve-mittlere-aenderungsrate', 'ms_lernen-b', 'Lernen', 1, 3, TAGS + ['mittlere-aenderungsrate', 'einheiten'], V, 32, 'Lernen', C1,
     '''Die *Vergessenskurve nach Ebbinghaus* veranschaulicht, wie viel Wissen nach einer bestimmten Zeit noch vorhanden ist. Die Tabelle enthält Werte, die aus einer solchen Grafik abgelesen wurden (korrekte Wiedergabe in Prozent).

Kreuzen Sie die mittlere Änderungsrate der korrekten Wiedergabe im Zeitintervall von [[o.ti]] bis [[o.tj]] an.''',
     'Rechnen Sie beide Zeitpunkte in Stunden um ($20$ min $= \\frac{1}{3}$ h, $1$ Tag $= 24$ h) und dividieren Sie die Änderung durch die Zeitdauer.',
     '$\\frac{\\text{Wert bei [[o.tj]]} - \\text{Wert bei [[o.ti]]}}{\\text{Zeitdauer in Stunden}}$ ergibt [[o.A]].', calc=True,
     figs=tablefig(['Zeit', 'korrekte Wiedergabe in %'], [[t, f'[[o.w{k}]]'] for k, (t, _) in enumerate(TL)]),
     mist=[('B', 'Durch den Endzeitpunkt statt durch die Zeitdauer dividiert.', 'Die Zeitdauer ist Endzeit minus Anfangszeit.'),
           ('C', 'Zeitdauer in Minuten statt in Stunden eingesetzt.', 'Für „pro Stunde“ muss die Zeit in Stunden angegeben sein.')])

# ---------------------------------------------------------------- Gold (2) c) (Zuordnung, Tabelle)
BASEG = [400, 700, 500, 650, 1300, 900, 1200, 1450, 1250, 2200, 2600, 2700]
V = []
for sd in range(2000):
    R = G.R
    vals = [max(150, round(v + R.uniform(-250, 250), -1)) for v in BASEG]
    inc = [vals[k + 1] - vals[k] for k in range(11)]
    rel = [vals[k + 1] / vals[k] for k in range(11)]
    si = sorted(inc)
    if si[-1] - si[-2] < 60 or si[1] - si[0] < 60 or si[0] >= 0:
        continue
    srel = sorted(rel)
    if srel[-1] - srel[-2] < 0.08:
        continue
    sab = sorted(abs(x) for x in inc)
    if sab[1] - sab[0] < 40:
        continue
    k1, k2 = inc.index(si[-1]), inc.index(si[0])
    k3 = rel.index(srel[-1])
    k4 = min(range(11), key=lambda k: abs(inc[k]))
    if len({k1, k2, k3, k4}) < 4:
        continue
    rest = [k for k in range(11) if k not in (k1, k2, k3, k4)]
    R.shuffle(rest)
    dec = lambda k: f'{1900 + 10 * k} bis {1910 + 10 * k}'
    V.append({'l1': 'stärkste absolute Zunahme der Förderung', 'l2': 'stärkste absolute Abnahme der Förderung', 'l3': 'größte relative Zunahme der Förderung',
              'l4': 'geringste absolute Änderung der Förderung',
              'r1': dec(k1), 'r2': dec(k2), 'r3': dec(k3), 'r4': dec(k4), 'r5': dec(rest[0]), 'r6': dec(rest[1]),
              **{f'g{k}': th(vals[k]) for k in range(12)}})
G.match('goldfoerderung-jahrzehnte-zuordnen', 'ms_gold-c-2', 'Gold', 2, 4, TAGS + ['absolute-aenderung', 'relative-aenderung'], V, 32, 'Gold', C1,
        '''Die Tabelle zeigt (modellhaft gerundet) die weltweite jährliche Goldförderung in Tonnen pro Jahr jeweils zu Beginn eines Jahrzehnts.

Ordnen Sie den vier Beschreibungen jeweils das zutreffende Jahrzehnt zu.''',
        'Absolute Änderung: Differenz aufeinanderfolgender Werte. Relative Änderung: Quotient (neuer Wert durch alten Wert).',
        'Differenzen und Quotienten aufeinanderfolgender Werte bilden: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].',
        figs=tablefig(['Jahr', 'Tonnen pro Jahr'], [[str(1900 + 10 * k), f'[[o.g{k}]]'] for k in range(12)]))

# ---------------------------------------------------------------- Sonnenblumen a) 3) (Lückentext)
V = []
for k, c, h0, t1 in grid([15, 12, 20, 18, 16, 14], [0.2, 0.1, 0.3, 0.25, 0.15], [5, 4, 6, 3, 7], [2, 3, 5, 7, 4], n=400):
    f = lambda t: t * t / k + c * t + h0
    fp21 = 42 / k + c
    H = f(21) + 10.5 * fp21
    q = (H - f(t1)) / (42 - t1)
    addgap(V, [f'rund ${r(q, 2)}$ cm pro Tag', f'rund ${r(H - f(t1), 2)}$ cm pro Tag', f'rund ${r((H - f(t1)) / 42, 2)}$ cm pro Tag'],
           [f'die mittlere Wachstumsgeschwindigkeit der Sonnenblume im Zeitintervall $\\left[ {t1};\\ 42 \\right]$', 'die momentane Wachstumsgeschwindigkeit der Sonnenblume am Tag $42$',
            f'die Höhenzunahme der Sonnenblume im Zeitintervall $\\left[ {t1};\\ 42 \\right]$'],
           k=k, c=dm(c), h0=h0, t1=t1, H=r(H, 1), f21=r(f(21), 1))
G.gap('sonnenblumen-differenzenquotient-deutung', 'ms_sonnenblumen-a', 'Sonnenblumen', 2, 4, TAGS + ['differenzenquotient', 'quadratische-funktion'], V, 33, 'Sonnenblumen', C1,
      f'''Die Höhe einer Sonnenblume lässt sich näherungsweise durch zwei quadratische Funktionen $f$ und $g$ beschreiben, deren Graphen im Punkt $P = (21 \\mid [[o.f21]])$ mit gleicher Steigung ineinander übergehen:

$f(t) = \\frac{{1}}{{[[o.k]]}} \\cdot t^2 + [[o.c]] \\cdot t + [[o.h0]]$ mit $0 \\le t \\le 21$, $\\quad g(t) = a \\cdot t^2 + b \\cdot t + c$ mit $21 \\le t \\le 42$

$t$ … Zeit ab Beobachtungsbeginn in Tagen, $f(t)$, $g(t)$ … Höhe in cm. Am Tag $42$ ist die Sonnenblume laut Modell $[[o.H]]$ cm hoch.

Betrachtet wird der Term $\\frac{{g(t_2) - f(t_1)}}{{t_2 - t_1}}$ mit $t_1 = [[o.t1]]$ Tage und $t_2 = 42$ Tage.

{GAPTXT}

Der Wert des Terms beträgt **(1)**, und er beschreibt **(2)**.''',
      'Berechnen Sie $f([[o.t1]])$; für $g(42)$ ist die Höhe am Tag $42$ angegeben. Der Term ist ein Differenzenquotient.',
      '(1) $\\frac{[[o.H]] - f([[o.t1]])}{42 - [[o.t1]]}$. (2) Ein Differenzenquotient ist eine mittlere Änderungsrate – hier die mittlere Wachstumsgeschwindigkeit in cm pro Tag.', calc=True)

# ---------------------------------------------------------------- Wiener U-Bahn b) (Lückentext, Zeit-Geschwindigkeit-Diagramm)
V = []
for kk, T1, T2, m in grid([0.08, 0.06, 0.1, 0.05, 0.12, 0.07, 0.09], [15, 12, 10, 18, 20, 14, 16], [50, 45, 55], [0.14, 0.12, 0.16, 0.2], n=600):
    vm = kk * T1 * T1
    if not 9 <= vm <= 26:
        continue
    T3 = T2 + math.sqrt(vm / m)
    pts = [(T1 * i / 8, kk * (T1 * i / 8) ** 2) for i in range(9)] + [(T2 + (T3 - T2) * i / 6, vm - m * ((T3 - T2) * i / 6) ** 2) for i in range(7)]
    addgap(V, [f'rund ${r(vm / T1, 2)}$ m/s²', f'rund ${r(2 * kk * T1, 2)}$ m/s²', f'rund ${r(vm / 3, 2)}$ m/s²'],
           [f'sich die Beschleunigung an der Stelle ${T1}$ s sprunghaft von rund ${r(2 * kk * T1, 2)}$ m/s² auf $0$ m/s² ändert',
            f'sich die Geschwindigkeit an der Stelle ${T1}$ s sprunghaft ändert', f'die U-Bahn an der Stelle ${T1}$ s kurz stillsteht'],
           k=dm(kk), T1=T1, T2=T2, m=dm(m), T3=r(T3, 2), vm=r(vm, 2), a1=T1 - 1, b1=T1 + 1, xm=round(T3) + 5, yv=math.ceil(vm) + 4, **pl('u', pts))
G.gap('u-bahn-mittlere-beschleunigung-knick', 'ms_wiener-u-bahn-b', 'Wiener U-Bahn', 2, 4, TAGS + ['mittlere-aenderungsrate', 'beschleunigung'], V, 35, 'Wiener U-Bahn', C1,
      f'''Die Geschwindigkeit einer U-Bahn zwischen zwei Stationen wird modellhaft durch drei abschnittsweise definierte Funktionen beschrieben:

$v_1(t) = [[o.k]] \\cdot t^2$ für $t \\in [0;\\ [[o.T1]]]$, $\\quad v_2(t) = [[o.vm]]$ für $t \\in [[[o.T1]];\\ [[o.T2]]]$, $\\quad v_3(t) = -[[o.m]] \\cdot (t - [[o.T2]])^2 + [[o.vm]]$ für $t \\in [[[o.T2]];\\ [[o.T3]]]$

$t$ … Zeit in s, $v$ … Geschwindigkeit in m/s (siehe Zeit-Geschwindigkeit-Diagramm).

{GAPTXT}

Die mittlere Beschleunigung vom Losfahren bis zum Erreichen der Höchstgeschwindigkeit beträgt **(1)**. Der Verlauf im Intervall $\\left[ [[o.a1]];\\ [[o.b1]] \\right]$ entspricht meist nicht der Realität, weil **(2)**.'''.replace('[[[o.T1]];', '\\left[ [[o.T1]];').replace('\\ [[o.T2]]]$', '\\ [[o.T2]] \\right]$').replace('[[[o.T2]];', '\\left[ [[o.T2]];').replace('\\ [[o.T3]]]$', '\\ [[o.T3]] \\right]$').replace('[0;\\ [[o.T1]]]$', '\\left[ 0;\\ [[o.T1]] \\right]$'),
      'Mittlere Beschleunigung = Geschwindigkeitsänderung durch Zeitdauer. Die momentane Beschleunigung ist die Steigung des Graphen von $v$.',
      '(1) $\\frac{[[o.vm]] - 0}{[[o.T1]] - 0}$ m/s². (2) Am Knick springt die Steigung (Beschleunigung) von $v_1\'([[o.T1]]) = 2 \\cdot [[o.k]] \\cdot [[o.T1]]$ auf $0$ – ein solcher Ruck ist unrealistisch.',
      figs=polyfig('Zeit-Geschwindigkeit-Diagramm: Parabelbogen bis zur Höchstgeschwindigkeit, waagrechter Abschnitt, dann fallender Parabelbogen bis zum Stillstand.',
                   [('u', 16)], ("{ calc: '0' }", "{ calc: 'o.xm' }"), ("{ calc: '0' }", "{ calc: 'o.yv' }"), 't in s', 'v in m/s'), calc=True)

# ---------------------------------------------------------------- Müsliriegel a) (Zuordnung)
V = []
for N, cst, P, (n1, a1), (n2, a2), (n3, a3) in grid([100000, 80000, 120000, 50000], [1, 0.8, 1.2, 0.9], [80000, 60000, 50000, 100000],
                                                    [(9000, 2), (8000, 2), (10000, 1), (6000, 3)], [(900, 5), (1000, 5), (500, 10), (800, 4)], [(100, 65), (50, 100), (20, 250), (200, 20)], n=600):
    W = n1 * a1 + n2 * a2 + n3 * a3
    p = math.ceil((P + N * cst + W) / N * 100 - 1e-9) / 100
    p0 = math.ceil((P + N * cst) / N * 100 - 1e-9) / 100
    red = (p - p0) / p * 100
    eur = lambda x: f'€ ${dm(f"{x:.2f}")}$'
    V.append({'N': th(N), 'cst': dm(f'{cst:.2f}'), 'P': th(P), 'n1': th(n1), 'a1': a1, 'n2': th(n2), 'a2': a2, 'n3': th(n3), 'a3': a3,
              'l1': 'kleinstmöglicher Verkaufspreis mit Gewinnspiel', 'l2': 'kleinstmöglicher Verkaufspreis ohne Gewinnspiel',
              'l3': 'mögliche Preissenkung ohne Gewinnspiel in Prozent', 'l4': 'Summe aller ausbezahlten Sofortgewinne',
              'r1': eur(p), 'r2': eur(p0), 'r3': f'rund ${r(red, 2)}\\,\\%$', 'r4': f'€ ${th(W)}$',
              'r5': eur(math.ceil((P + W) / N * 100 - 1e-9) / 100), 'r6': f'rund ${r((p - p0) / p0 * 100, 2)}\\,\\%$'})
G.match('muesliriegel-verkaufspreis-sofortgewinne', 'ms_muesliriegel-a', 'Müsliriegel', 2, 4, TAGS + ['relative-aenderung', 'kosten', 'gewinn'], V, 35, 'Müsliriegel', C1,
        '''Ein Hersteller produziert $[[o.N]]$ Stück eines neuen Müsliriegels. Auf den Verpackungen werden Sofortgewinne angekündigt: Es werden $[[o.n1]]$ Sofortgewinne zu je € $[[o.a1]]$, $[[o.n2]]$ Sofortgewinne zu je € $[[o.a2]]$ und $[[o.n3]]$ Sofortgewinne zu je € $[[o.a3]]$ ausbezahlt.

Jeder Müsliriegel kostet in der Produktion durchschnittlich € $[[o.cst]]$. Alle Riegel haben denselben Verkaufspreis, der (auf ganze Cent gerundet) so festgelegt wird, dass nach dem Verkauf aller Riegel und Auszahlung aller Sofortgewinne ein Gewinn von mindestens € $[[o.P]]$ erzielt wird.

Ordnen Sie den vier Größen jeweils den zutreffenden Wert zu.''',
        'Erlös $=$ Stückzahl $\\cdot$ Preis. Gewinn $=$ Erlös $-$ Produktionskosten $-$ Sofortgewinne. Die prozentuelle Senkung bezieht sich auf den ursprünglichen Preis.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)
