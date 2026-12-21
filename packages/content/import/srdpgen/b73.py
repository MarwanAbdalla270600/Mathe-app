"""SRDP Kosten- und Preistheorie, S. 21–33."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Kosten-und-Preistheorie'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=7361)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=7362)
bc.init(G)
CL, CQ, CD, CG = ['A3 1.1', 'B-HAK 1.2'], ['A3 1.2', 'B-HAK 1.2'], ['A4 1.2', 'B-HAK 1.2'], ['A2 1.2', 'B-HAK 1.2']
TAGS = ['kosten-preistheorie']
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


def pex(cs):
    """Koeffizienten absteigend -> Ausdruck in x für Funktionsgraphen."""
    n = len(cs) - 1
    s = ''
    for i, c in enumerate(cs):
        if c == 0:
            continue
        p = n - i
        t = e(abs(c), 9) + ('' if p == 0 else ('x' if p == 1 else f'x^{p}'))
        s += ('-' if c < 0 else ('+' if s else '')) + t
    return s or '0'


def ptex(cs, var='x'):
    """Koeffizienten absteigend -> LaTeX mit Dezimalkomma."""
    n = len(cs) - 1
    s = ''
    for i, c in enumerate(cs):
        if c == 0:
            continue
        p = n - i
        co = '' if (abs(c) == 1 and p > 0) else dm(abs(c)) + (' \\cdot ' if p > 0 else '')
        t = co + ('' if p == 0 else (var if p == 1 else f'{var}^{p}'))
        s += (' - ' if c < 0 else (' + ' if s else '')) + t
    return (s.strip() if not s.startswith(' - ') else '-' + s[3:]) or '0'


def eqx(cs, rhs='0'):
    return f'${ptex(cs)} = {rhs}$'


# ---------------------------------------------------------------- Waschmaschinen b) (Zuordnung)
V = []
for a, b, c, d, p in grid([1, 2, 0.5], [55, 40, 60, 45, 30], [1100, 900, 1300, 1000, 800], [1000, 1500, 800, 2000], [500, 600, 450, 700], n=500):
    if c <= b * b / (3 * a):
        continue
    K = ptex([a, -b, c, d])
    V.append({'K': K, 'p': p,
              'l1': 'Break-even-Point', 'l2': 'Betriebsoptimum', 'l3': 'Kostenkehre', 'l4': 'Gewinnmaximum',
              'r1': f'${p} x - ({K}) = 0$', 'r2': f'${ptex([2 * a, -b])} - \\frac{{{d}}}{{x^2}} = 0$',
              'r3': eqx([6 * a, -2 * b]), 'r4': f'${p} - ({ptex([3 * a, -2 * b, c])}) = 0$',
              'r5': eqx([3 * a, -2 * b, c]), 'r6': eqx([2 * a, -b])})
G.match('waschmaschinen-kennzahlen-gleichungen', 'ms_waschmaschinen-b', 'Waschmaschinen', 2, 4, TAGS + ['break-even', 'betriebsoptimum', 'kostenkehre'], V, 21, 'Waschmaschinen', CD,
        '''Für ein Waschmaschinenmodell gilt die Kostenfunktion

$K(x) = [[o.K]]$ ($x$ … Menge in Stück, $K(x)$ … Kosten in Euro).

Die Waschmaschinen werden zum Preis von $[[o.p]]$ Euro pro Stück verkauft.

Ordnen Sie den vier Kennzahlen jeweils die Gleichung zu, mit der sie berechnet werden kann.''',
        'Break-even: $E = K$. Betriebsoptimum: Minimum der Stückkosten $\\frac{K(x)}{x}$. Kostenkehre: $K\'\' = 0$. Gewinnmaximum: $E\' = K\'$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]]. Die Gleichung $K\'(x) = 0$ hat keine Lösung, die Gleichung mit $\\frac{K_v(x)}{x}$ liefert das Betriebsminimum.', calc=True)

# ---------------------------------------------------------------- Malbedarf a) (2 aus 5)
V = []
for xv, yv, dy, (f1, f2) in grid([150, 100, 200, 120, 80], [100, 80, 120, 60, 90], [50, 40, 60, 30], [(4 / 3, 2), (1.2, 1.8), (1.5, 2), (1, 1.5)], n=400):
    a = dy / xv ** 2
    x1, x2 = round(f1 * xv), round(f2 * xv)
    A = a / 3 * ((x2 - xv) ** 3 - (x1 - xv) ** 3) + yv * (x2 - x1)
    V.append({'R1': 'Bei $0$ ME sind die Gesamtkosten minimal.',
              'R2': f'Bei ${xv}$ ME liegt die Kostenkehre.',
              'R3': f'Der Inhalt der grau markierten Fläche beträgt rund ${r(A, 0)}$; die Gesamtkosten steigen bei einer Erhöhung der Produktion von ${x1}$ ME auf ${x2}$ ME um rund diesen Betrag (in GE).',
              'F1': f'Bei ${xv}$ ME sind die Gesamtkosten minimal.',
              'F2': 'Bei $0$ ME können in der Abbildung die Fixkosten abgelesen werden.',
              'F3': f'Der Inhalt der grau markierten Fläche gibt die Durchschnittskosten für die Produktionsmenge zwischen ${x1}$ ME und ${x2}$ ME an.',
              'F4': f'Bei ${xv}$ ME sind die Gesamtkosten maximal.',
              'Kp': f'{e(a, 9)}(x-{xv})^2+{yv}', 'xv': xv, 'yv': yv, 'y0': yv + dy, 'x1': x1, 'x2': x2, 'xm': round(2.3 * xv), 'ym': round((yv + dy) * 1.4)})
G.mc2('malbedarf-grenzkosten-graph-flaeche', 'ms_malbedarf-a', 'Malbedarf', 2, 4, TAGS + ['grenzkosten', 'integral', 'kostenkehre'], V, 22, 'Malbedarf', CD,
      '''Die Abbildung zeigt den Graphen der Grenzkostenfunktion $K\'$ für die Produktion von Malkästen ($x$ in ME, $K\'(x)$ in GE/ME). Der Graph ist eine Parabel mit dem Scheitelpunkt $([[o.xv]] \\mid [[o.yv]])$ und verläuft durch $(0 \\mid [[o.y0]])$. Die Fläche unter dem Graphen zwischen $x = [[o.x1]]$ und $x = [[o.x2]]$ ist grau markiert.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Grenzkosten überall positiv $\\Rightarrow$ $K$ streng monoton steigend. Minimum von $K\'$ $=$ Wendestelle von $K$. $\\int_{x_1}^{x_2} K\'(x) \\,\\mathrm{d}x = K(x_2) - K(x_1)$.',
      '$K\' > 0$: Gesamtkosten am kleinsten bei $0$ ME. Minimum von $K\'$ bei $[[o.xv]]$ ME: Kostenkehre. Fläche $= K([[o.x2]]) - K([[o.x1]])$, berechnet mit $K\'(x) = a (x - [[o.xv]])^2 + [[o.yv]]$. Die Fixkosten sind aus $K\'$ nicht ablesbar.',
      figs=funcfig('Nach oben offene Parabel (Grenzkosten) mit Minimum im Scheitelpunkt; die Fläche unter dem Graphen zwischen x1 und x2 ist markiert.', [('Kp', 'K′')], ('0', 'o.xm'), ('0', 'o.ym'), [('o.xv', 'o.yv', 'S'), ('0', 'o.y0', '')]), nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Malbedarf b) (Lückentext)
V = []
for a, b, c, d, n in grid([6, 4, 5, 3, 8], [83, 60, 75, 54, 90], [528, 400, 450, 350, 600], [1500, 1200, 2000, 1000], [20, 15, 25, 30], n=500):
    if c <= b * b / (3 * a):
        continue
    K = lambda x: a * x ** 3 - b * x * x + c * x + d
    xk = b / (3 * a)
    addgap(V, [f'rund ${r(K(n) / n, 2)}$ GE/ME', f'rund ${r(3 * a * n * n - 2 * b * n + c, 2)}$ GE/ME', f'rund ${r((K(n) - d) / n, 2)}$ GE/ME'],
           [f'rund ${r(xk, 2)}$ ME', f'rund ${r(b / (6 * a), 2)}$ ME', f'rund ${r(b / a, 2)}$ ME'],
           K=ptex([a, -b, c, d]), n=n)
G.gap('farbstifte-durchschnittskosten-kostenkehre', 'ms_malbedarf-b', 'Malbedarf', 2, 3, TAGS + ['durchschnittskosten', 'kostenkehre'], V, 22, 'Malbedarf', CD,
      f'''Die Kosten für die Produktion von Farbstiften werden durch

$K(x) = [[o.K]]$ ($x$ … Produktionsmenge in ME, $K(x)$ … Kosten in GE)

beschrieben.

{GAPTXT}

Bei einer Produktionsmenge von $[[o.n]]$ ME betragen die Durchschnittskosten **(1)**; die Kostenkehre liegt bei **(2)**.''',
      'Durchschnittskosten (Stückkosten) $= \\frac{K(x)}{x}$. Kostenkehre: $K\'\'(x) = 0$.',
      '(1) $\\overline{K}([[o.n]]) = \\frac{K([[o.n]])}{[[o.n]]}$. (2) $K\'\'(x) = 0$ nach $x$ lösen.', calc=True)

# ---------------------------------------------------------------- Socken a) (Lückentext)
V = []
for a, b, c, dl in grid([0.09, 0.06, 0.12, 0.15, 0.03], [0.8, 0.6, 1, 1.2, 0.5], [3, 2, 4, 5], [1, 1.5, 0.8], n=500):
    if b * b - 4 * a * c >= 0:
        continue
    xk = b / (2 * a)
    xL, xR = round(xk - dl, 1), round(xk + dl, 1)
    if xL <= 0:
        continue
    addgap(V, [f'$\\overline{{K_v}}(x) = {ptex([round(a / 3, 6), -round(b / 2, 6), c])}$', f'$\\overline{{K_v}}(x) = {ptex([a, -b, c])}$',
               f'$\\overline{{K_v}}(x) = {ptex([round(a / 3, 6), -round(b / 2, 6), c, 0])}$'],
           [f'bei ${dm(xR)}$ ME eine positive Krümmung', f'bei ${dm(xL)}$ ME eine positive Krümmung', f'bei ${dm(xR)}$ ME eine negative Steigung'],
           Kp=ptex([a, -b, c]), xk=dm(round(xk, 1)))
G.gap('socken-variable-durchschnittskosten-kruemmung', 'ms_socken-a', 'Socken', 2, 3, TAGS + ['durchschnittskosten', 'stammfunktion', 'kruemmung'], V, 24, 'Socken', CD,
      f'''Für die Grenzkostenfunktion bei der Produktion von Wandersocken gilt

$K\'(x) = [[o.Kp]]$ ($x$ … Produktionsmenge in ME, $K\'(x)$ … Grenzkosten in GE/ME).

Die zugehörige Kostenfunktion $K$ ist ertragsgesetzlich; die Kostenkehre liegt bei rund $[[o.xk]]$ ME.

{GAPTXT}

Für die variable Durchschnittskostenfunktion gilt **(1)**, und die Kostenfunktion $K$ hat **(2)**.''',
      'Variable Kosten: Stammfunktion von $K\'$ ohne Konstante. Variable Durchschnittskosten $= \\frac{K_v(x)}{x}$. Rechts der Kostenkehre ist $K$ positiv gekrümmt.',
      '(1) $K_v(x) = \\int K\'(x) \\,\\mathrm{d}x$ ohne Fixkosten, danach durch $x$ dividieren. (2) $K\'\' > 0$ rechts der Kostenkehre; $K\' > 0$ überall.', calc=True)

# ---------------------------------------------------------------- Kleiderständer a) (1 aus 4)
V = []
R = G.R
for p0, s, xc, nz in grid([100, 110, 95, 120], [0.5, 0.6, 0.45, 0.7], [80, 70, 90, 60], [0, 1, 2, 3], n=400):
    xs = [40, 60, 70, 90]
    ys = [round(p0 - s * x + R.choice([-2, -1, 0, 1, 2])) for x in xs]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    d = my - k * mx
    c1 = 0.003 * xc * xc + 0.04 * xc
    Gf = lambda x: -0.001 * x ** 3 - 0.02 * x * x + c1 * x - 200
    k2 = (ys[-1] - ys[0]) / (xs[-1] - xs[0])
    addmc(V, [f'rund ${r(d + k * xc, 2)}$ GE/ME', f'rund ${r(Gf(xc), 2)}$ GE/ME', f'rund ${r(ys[0] + k2 * (xc - xs[0]), 2)}$ GE/ME', f'rund ${r(d + k * (-d / k) / 2, 2)}$ GE/ME'],
          y1=ys[0], y2=ys[1], y3=ys[2], y4=ys[3], c1=dm(round(c1, 4)), xc=xc)
G.mc('kleiderstaender-regression-cournot-preis', 'ms_kleiderstaender-a-kp', 'Kleiderständer', 2, 4, TAGS + ['regression', 'cournot', 'gewinnfunktion'], V, 25, 'Kleiderständer', CD,
     '''Mittels einer Befragung wurde der Zusammenhang zwischen der nachgefragten Menge und dem Preis von Kleiderständern untersucht:

| nachgefragte Menge in ME | $40$ | $60$ | $70$ | $90$ |
|---|---|---|---|---|
| Preis in GE/ME | $[[o.y1]]$ | $[[o.y2]]$ | $[[o.y3]]$ | $[[o.y4]]$ |

Die Preisfunktion der Nachfrage $p_N$ wird mithilfe linearer Regression ermittelt. Für die zugehörige Gewinnfunktion gilt

$G(x) = -0{,}001 \\cdot x^3 - 0{,}02 \\cdot x^2 + [[o.c1]] \\cdot x - 200$ ($x$ in ME, $G(x)$ in GE).

Kreuzen Sie den Cournot\'schen Preis an.''',
     'Cournot\'scher Punkt: Gewinnmaximum. Erst $G\'(x) = 0$ lösen, dann die Menge in $p_N$ einsetzen.',
     '$G\'(x) = -0{,}003 x^2 - 0{,}04 x + [[o.c1]] = 0 \\Rightarrow x = [[o.xc]]$; Regressionsgerade $p_N$ an dieser Stelle auswerten. Richtig: [[o.A]]',
     mist=[('B', 'Maximaler Gewinn statt Preis angegeben.', 'Der Cournot\'sche Preis ist $p_N(x_C)$, nicht $G(x_C)$.'),
           ('C', 'Gerade durch zwei Tabellenpunkte statt Regressionsgerade verwendet.', 'Die Regressionsgerade berücksichtigt alle vier Datenpunkte.')], calc=True)
# ---------------------------------------------------------------- Sonnenbrillen a) (2 aus 5)
V = []
for x1, x2, Gm in grid([40, 30, 50, 20, 60], [280, 240, 300, 200, 260], [200, 150, 250, 300, 180], n=400):
    xm = (x1 + x2) / 2
    k = Gm / ((x2 - x1) / 2) ** 2
    Fx = k * x1 * x2
    if abs(Fx - Gm) < 5:
        continue
    V.append({'R1': f'Bei einer Absatzmenge von ${x2}$ ME sind die Kosten und der Erlös gleich hoch.',
              'R2': f'Bei einer Absatzmenge von ${dm(xm)}$ ME ist der Gewinn maximal; er beträgt ${Gm}$ GE.',
              'R3': f'Die Fixkosten betragen rund ${r(Fx, 2)}$ GE.',
              'F1': f'Bei einer Absatzmenge von ${x2}$ ME ist der Gewinn maximal.',
              'F2': f'Die Fixkosten betragen ${Gm}$ GE.',
              'F3': f'Bei einer Absatzmenge von ${dm(xm)}$ ME sind die Kosten und der Erlös gleich hoch.',
              'F4': f'Der Gewinnbereich ist das Intervall $\\left] 0;\\ {x2} \\right[$.',
              'Gx': f'-{e(k, 9)}(x-{x1})(x-{x2})', 'x1': x1, 'x2': x2, 'Gm': Gm, 'xm': x2 + 40, 'yl': -round(Fx * 1.1 + 10), 'yh': round(Gm * 1.3)})
G.mc2('sonnenbrillen-gewinnfunktion-graph', 'ms_sonnenbrillen-a', 'Sonnenbrillen', 2, 3, TAGS + ['gewinnfunktion', 'quadratische-funktion', 'fixkosten'], V, 27, 'Sonnenbrillen', CQ,
      '''Die Abbildung zeigt den Graphen der quadratischen Gewinnfunktion $G$ für Sonnenbrillen ($x$ … Absatzmenge in ME, $G(x)$ … Gewinn in GE). Der Graph schneidet die $x$-Achse bei $x = [[o.x1]]$ und $x = [[o.x2]]$; der Scheitelpunkt hat die $y$-Koordinate $[[o.Gm]]$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Nullstellen von $G$: Gewinngrenzen ($E = K$). Der Scheitel liegt in der Mitte zwischen den Nullstellen. $G(0) = -$Fixkosten.',
      '$G(x) = -k (x - [[o.x1]])(x - [[o.x2]])$ mit $k$ aus dem Scheitelwert. Fixkosten $= -G(0) = k \\cdot [[o.x1]] \\cdot [[o.x2]]$.',
      figs=funcfig('Nach unten offene Parabel mit zwei Nullstellen (Gewinngrenzen) und negativem Wert bei x = 0.', [('Gx', 'G')], ('0', 'o.xm'), ('o.yl', 'o.yh')), nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Trinkflaschen a) (1 aus 5)
V = []
for ee, f, k2, k1, F in grid([0.25, 0.2, 0.5, 0.3], [3, 4, 2.5, 5], [0.1, 0.05, 0.15], [0.5, 0.8, 1], [2, 2.5, 3, 1.5], n=500):
    xc = (f - k1) / (2 * (ee + k2))
    E = lambda x: -ee * x * x + f * x
    Gc = E(xc) - (k2 * xc * xc + k1 * xc + F)
    if Gc <= 0.3:
        continue
    vals = [f - ee * xc, E(xc), Gc, xc, f / 2]
    if not spread(vals, 0.06):
        continue
    add5(V, *[f'${r(v, 2)}$ GE/ME' for v in vals[:1]], [f'${r(v, 2)}$ GE/ME' for v in vals[1:]],
         Et=ptex([-ee, f, 0]), Kt=ptex([k2, k1, F]), Ex=pex([-ee, f, 0]), Kx=pex([k2, k1, F]), Gx=pex([-ee - k2, f - k1, -F]), xm=round(f / ee * 1.1, 1), ym=round(f * f / (4 * ee) * 1.4, 1), yl=-F - 1)
G.mc('trinkflaschen-cournot-preis', 'ms_trinkflaschen-a', 'Trinkflaschen', 2, 3, TAGS + ['cournot', 'gewinnfunktion', 'erloesfunktion'], V, 28, 'Trinkflaschen', CQ,
     '''Für die Produktion von Trinkflaschen aus Glas gilt

$E(x) = [[o.Et]]$ und $K(x) = [[o.Kt]]$

($x$ … Menge in ME, $E(x)$ … Erlös, $K(x)$ … Kosten, jeweils in GE). Die Abbildung zeigt die Graphen von $K$, $E$ und $G = E - K$.

Kreuzen Sie den Cournot\'schen Preis an.''',
     'Cournot\'scher Punkt: Gewinnmaximum. Preis $= \\frac{E(x)}{x}$ an der gewinnmaximalen Menge.',
     '$G\'(x) = 0$ liefert die Cournot\'sche Menge $x_C$; Cournot\'scher Preis $= \\frac{E(x_C)}{x_C}$. Richtig: [[o.A]]',
     figs=funcfig('Kostenkurve (steigend), Erlösparabel durch den Ursprung und Gewinnparabel mit negativem Startwert.', [('Kx', 'K'), ('Ex', 'E'), ('Gx', 'G')], ('0', 'o.xm'), ('o.yl', 'o.ym')), keys='ABCDE', calc=True)

# ---------------------------------------------------------------- Trinkflaschen b) (Lückentext)
V = []
for a, b, c, d, g, n in grid([0.035, 0.03, 0.04, 0.05], [0.32, 0.3, 0.4, 0.36], [1.2, 1, 1.5], [4, 5, 3], [2.8, 3, 2.5, 3.5], [8, 6, 10, 7], n=600):
    if c <= b * b / (3 * a) or g <= c:
        continue
    K = lambda x: a * x ** 3 - b * x * x + c * x + d
    xg = (2 * b + math.sqrt(4 * b * b - 12 * a * (c - g))) / (6 * a)
    disc = b * b - 4 * a * (c - g)
    if disc <= 0:
        continue
    xw = (b + math.sqrt(disc)) / (2 * a)
    addgap(V, [f'rund ${r(xg, 2)}$ ME', f'rund ${r(xw, 2)}$ ME', f'rund ${r(b / (3 * a), 2)}$ ME'],
           [f'rund ${r(K(n + 1) - K(n), 3)}$ GE', f'rund ${r(3 * a * n * n - 2 * b * n + c, 3)}$ GE', f'rund ${r(K(n + 1) / (n + 1) - K(n) / n, 3)}$ GE'],
           K=ptex([a, -b, c, d]), g=dm(g), n=n, n1=n + 1)
G.gap('edelstahlflaschen-grenzkosten-kostenzuwachs', 'ms_trinkflaschen-b', 'Trinkflaschen', 2, 3, TAGS + ['grenzkosten', 'absolute-aenderung'], V, 28, 'Trinkflaschen', CD,
      f'''Für Trinkflaschen aus Edelstahl gilt die Kostenfunktion

$K(x) = [[o.K]]$ ($x$ … Produktionsmenge in ME, $K(x)$ … Kosten in GE).

{GAPTXT}

Die Grenzkosten betragen $[[o.g]]$ GE/ME bei einer Produktionsmenge von **(1)**; steigert man die Produktion von $[[o.n]]$ ME auf $[[o.n1]]$ ME, so ändern sich die Gesamtkosten um **(2)**.''',
      'Grenzkosten $= K\'(x)$. Absolute Änderung: Differenz zweier Funktionswerte von $K$.',
      '(1) $K\'(x) = [[o.g]]$ lösen (positive Lösung). (2) $K([[o.n1]]) - K([[o.n]])$.', calc=True)

# ---------------------------------------------------------------- Kaffeegetränke c) (Lückentext)
V = []
for A, B, c, F, p in grid([5000000, 4000000, 6000000, 4500000], [2000, 2500, 1600, 1800], [0.6, 0.5, 0.7], [200, 150, 250], [0.5, 0.6, 0.45], n=600):
    K = lambda x: x ** 3 / A - x * x / B + c * x + F
    Gf = lambda x: p * x - K(x)
    xs = [i * 5 for i in range(1, 2000)]
    ch = [x for x0, x in zip(xs, xs[1:]) if (Gf(x0) < 0) != (Gf(x) < 0)]
    if len(ch) != 2:
        continue
    x1 = solve(Gf, ch[0] - 5, ch[0])
    x2 = solve(Gf, ch[1] - 5, ch[1])
    xg = solve(lambda x: p - (3 * x * x / A - 2 * x / B + c), x1, x2)
    if x2 - x1 < 100:
        continue
    addgap(V, [f'rund ${r(A / (3 * B), 1)}$ ME', f'rund ${r(A / (6 * B), 1)}$ ME', f'rund ${r(A / B / 1000, 1)}$ ME'],
           [f'$\\left[ {round(x1)};\\ {round(x2)} \\right]$', f'$\\left[ 0;\\ {round(x2)} \\right]$', f'$\\left[ {round(x1)};\\ {round(xg)} \\right]$'],
           A=th(A), B=th(B), c=dm(c), F=F, p=dm(p))
G.gap('heissgetraenk-kostenkehre-gewinnbereich', 'ms_kaffeegetraenke-c', 'Kaffeegetränke', 3, 4, TAGS + ['kostenkehre', 'gewinnbereich', 'polynomfunktion'], V, 30, 'Kaffeegetränke', CD,
      f'''Die Kosten für die Produktion eines Heißgetränks werden beschrieben durch

$K_2(x) = \\frac{{1}}{{[[o.A]]}} \\cdot x^3 - \\frac{{1}}{{[[o.B]]}} \\cdot x^2 + [[o.c]] \\cdot x + [[o.F]]$ ($x$ … Produktionsmenge in ME, $K_2(x)$ … Kosten in GE).

Der Preis des Heißgetränks beträgt $[[o.p]]$ GE/ME.

{GAPTXT}

Die Kostenkehre liegt bei **(1)**, und der Gewinnbereich ist (auf ganze ME gerundet) **(2)**.''',
      'Kostenkehre: $K_2\'\'(x) = 0$. Gewinnbereich: alle $x$ mit $[[o.p]] x - K_2(x) \\ge 0$.',
      '(1) $K_2\'\'(x) = \\frac{6x}{[[o.A]]} - \\frac{2}{[[o.B]]} = 0$. (2) Die beiden positiven Nullstellen von $G(x) = [[o.p]] x - K_2(x)$ numerisch bestimmen.', calc=True)

# ---------------------------------------------------------------- Müsliriegel (Zuordnung, Gozinto)
V = []
RM = [[30, 40, 50], [5, 20, 0], [5, 10, 10], [5, 0, 20]]
comps = {6: [(2, 2, 2), (4, 2, 0), (2, 4, 0), (0, 2, 4), (2, 0, 4), (4, 0, 2)],
         12: [(2, 4, 6), (4, 4, 4), (6, 4, 2), (2, 6, 4), (4, 6, 2), (6, 2, 4)],
         18: [(10, 4, 4), (6, 6, 6), (4, 10, 4), (8, 6, 4), (4, 4, 10), (6, 8, 4)]}
for s, ci, sc in grid([6, 12, 18], range(6), [1, 1, 1.2, 0.8], n=200):
    col = comps[s][ci]
    R2 = [[round(v * sc) if i == 0 else v for v in row] for i, row in enumerate(RM)]
    need = [sum(rr * cc for rr, cc in zip(row, col)) for row in R2]
    rev = col[::-1]
    vals = need + [sum(rr * cc for rr, cc in zip(R2[0], rev)), sum(rr * cc for rr, cc in zip(R2[1], rev))]
    if len(set(vals)) < 6:
        continue
    V.append({'s': s, 'z1': col[0], 'z2': col[1], 'z3': col[2], 'h1': R2[0][0], 'h2': R2[0][1], 'h3': R2[0][2],
              'l1': 'Haferflocken', 'l2': 'Früchte', 'l3': 'Nüsse', 'l4': 'Schokolade',
              **{f'r{i + 1}': f'${v}$ g' for i, v in enumerate(vals)}})
G.match('muesliriegel-gozinto-rohstoffbedarf', 'ms_muesliriegel-kp', 'Müsliriegel', 2, 4, TAGS + ['matrizen', 'gozinto', 'bedarfsrechnung'], V, 31, 'Müsliriegel', CG,
        '''Aus den Rohstoffen Haferflocken, Früchte, Nüsse und Schokolade werden Müsliriegel der Sorten *Crunchy* ($Z_1$), *Fruity* ($Z_2$) und *Sweety* ($Z_3$) hergestellt. Der Bedarf in Gramm pro Riegel beträgt:

| | $Z_1$ | $Z_2$ | $Z_3$ |
|---|---|---|---|
| Haferflocken | $[[o.h1]]$ | $[[o.h2]]$ | $[[o.h3]]$ |
| Früchte | $5$ | $20$ | $0$ |
| Nüsse | $5$ | $10$ | $10$ |
| Schokolade | $5$ | $0$ | $20$ |

Eine $[[o.s]]$er-Packung enthält $[[o.z1]]$ Riegel *Crunchy*, $[[o.z2]]$ Riegel *Fruity* und $[[o.z3]]$ Riegel *Sweety*.

Ordnen Sie jedem Rohstoff den Bedarf für eine solche Packung zu.''',
        'Bedarf eines Rohstoffs $=$ Zeile der Bedarfstabelle mal Stückzahlen der Packung (Skalarprodukt).',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]] (jeweils Zeile $\\cdot$ $([[o.z1]], [[o.z2]], [[o.z3]])$).', calc=True)

# ---------------------------------------------------------------- Werkzeugproduktion a) (1 aus 4)
V = []
for p, k2, k1, F in grid([5, 4, 6, 4.5, 5.5], [0.008, 0.006, 0.01, 0.007], [0.8, 1, 0.5, 1.2], [500, 400, 600, 450], n=500):
    def roots(pp):
        A, B, C = k2, k1 - pp, F
        D = B * B - 4 * A * C
        if D <= 0:
            return None
        return ((-B - math.sqrt(D)) / (2 * A), (-B + math.sqrt(D)) / (2 * A))
    rt = roots(p)
    p2 = p + 0.5
    rt2 = roots(p2)
    if not rt or not rt2 or rt[1] > 700:
        continue
    xg = (p - k1) / (2 * k2)
    addmc(V, [f'$E(x) = {dm(p)} \\cdot x$; Gewinngrenzen bei rund ${round(rt[0])}$ ME und ${round(rt[1])}$ ME', f'$E(x) = {dm(p2)} \\cdot x$; Gewinngrenzen bei rund ${round(rt2[0])}$ ME und ${round(rt2[1])}$ ME',
              f'$E(x) = {dm(p)} \\cdot x$; Gewinngrenzen bei rund ${round(rt[0])}$ ME und ${round(xg)}$ ME', f'$E(x) = {dm(p)} \\cdot x$; Gewinngrenzen bei $0$ ME und rund ${round(rt[1])}$ ME'],
          E50=th(round(50 * p)), E110=th(round(110 * p2, 1)).replace('.', '{,}'), K=ptex([k2, k1, F]), Kx=pex([k2, k1, F]), xm=round(rt[1] * 1.3, -1), ym=round(F + k1 * rt[1] * 1.3 + k2 * (rt[1] * 1.3) ** 2, -2))
G.mc('werkzeug-erloesfunktion-gewinngrenzen', 'ms_werkzeugproduktion-a', 'Werkzeugproduktion', 2, 3, TAGS + ['erloesfunktion', 'gewinngrenze', 'quadratische-gleichung'], V, 32, 'Werkzeugproduktion', CQ,
     '''Im Shop einer Werkzeugfabrik wird ein Schraubenzieher zu einem fixen Preis verkauft. Erfasst wurden die Erlöse $[[o.E50]]$ GE für $50$ ME und $[[o.E110]]$ GE für $110$ ME; diese Daten können nicht beide stimmen. Es stellt sich heraus, dass nur der Erlös für $50$ ME korrekt erfasst wurde.

Für die Gesamtkosten gilt $K(x) = [[o.K]]$ ($x$ in ME, $K(x)$ in GE).

Kreuzen Sie die zutreffende Erlösfunktion samt den Gewinngrenzen an.''',
     'Fixer Preis $\\Rightarrow$ $E(x) = p \\cdot x$ mit $p = \\frac{E(50)}{50}$. Gewinngrenzen: $E(x) = K(x)$.',
     '$p = \\frac{[[o.E50]]}{50}$; $p x = K(x)$ ist eine quadratische Gleichung mit zwei positiven Lösungen. Richtig: [[o.A]]',
     mist=[('B', 'Den fehlerhaften Tabellenwert verwendet.', 'Nur der Erlös für $50$ ME ist korrekt.'),
           ('C', 'Gewinnmaximum mit oberer Gewinngrenze verwechselt.', 'Gewinngrenzen sind die Lösungen von $E(x) = K(x)$.')],
     figs=funcfig('Steigende, positiv gekrümmte Kostenkurve mit positivem Startwert.', [('Kx', 'K')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True)
