"""SRDP Kosten- und Preistheorie, S. 10–20."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Kosten-und-Preistheorie'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=7261)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=7262)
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


# ---------------------------------------------------------------- Punschstand b) (Lückentext)
V = []
for F, v, x1, x2 in grid([400, 300, 350, 250, 450, 500], [1.5, 2, 1.2, 2.5, 0.8], [2, 4, 5], [20, 25, 30], n=400):
    k1, k2 = F / x1 + v, F / x2 + v
    if abs(round(k2, 2) - k2) > 1e-9 or abs(round(k1, 2) - k1) > 1e-9:
        continue
    vw = (k2 - k1) / (x2 - x1)
    addgap(V, [f'$F + {x1} v = {dm(x1 * k1)}$ und $F + {x2} v = {dm(x2 * k2)}$', f'$F + {x1} v = {dm(k1)}$ und $F + {x2} v = {dm(k2)}$',
               f'$\\frac{{F}}{{{x1}}} + {x1} v = {dm(k1)}$ und $\\frac{{F}}{{{x2}}} + {x2} v = {dm(k2)}$'],
           [f'$F = {dm(F)}$ und $v = {dm(v)}$', f'$F = {dm(round(k1 - vw * x1, 2))}$ und $v = {dm(round(vw, 4))}$', f'$F = {dm(x1 * k1)}$ und $v = {dm(k2)}$'],
           x1=x1, x2=x2, k1=dm(k1), k2=dm(k2), kx=f'{F}/x+{e(v)}', ym=round(F / x1 * 2 + v), xm=x2 + 8, k1n=round(k1, 2), k2n=round(k2, 2))
G.gap('punschstand-stueckkosten-gleichungssystem', 'ms_punschstand-b', 'Punschstand', 1, 3, TAGS + ['stueckkosten', 'gleichungssystem', 'lineare-funktion'], V, 10, 'Punschstand', CG,
      f'''Ein Verein verkauft an einem Punschstand Punsch in Tassen. Die Gesamtkosten für $x$ Tassen werden durch die lineare Kostenfunktion $K(x) = F + v \\cdot x$ beschrieben ($K(x)$ in Euro).

Der Graph der zugehörigen Stückkostenfunktion $\\overline{{K}}$ verläuft durch die Punkte $A = ([[o.x1]] \\mid [[o.k1]])$ und $B = ([[o.x2]] \\mid [[o.k2]])$ ($\\overline{{K}}(x)$ in Euro pro Tasse).

{GAPTXT}

Ein Gleichungssystem zur Berechnung von $F$ und $v$ lautet **(1)**; seine Lösung ist **(2)**.''',
      'Stückkosten $\\overline{K}(x) = \\frac{K(x)}{x}$. Aus einem Punkt von $\\overline{K}$ erhält man daher $K(x) = x \\cdot \\overline{K}(x)$.',
      '(1) $K([[o.x1]]) = [[o.x1]] \\cdot [[o.k1]]$ und $K([[o.x2]]) = [[o.x2]] \\cdot [[o.k2]]$. (2) Subtrahieren der Gleichungen liefert $v$, danach $F$.',
      figs=funcfig('Fallende, linksgekrümmte Stückkostenkurve mit waagrechter Asymptote, durch die Punkte A und B.', [('kx', 'K̄')], ('0', 'o.xm'), ('0', 'o.ym'), [('o.x1', 'o.k1n', 'A'), ('o.x2', 'o.k2n', 'B')]), calc=True)

# ---------------------------------------------------------------- Federelemente b) (2 aus 5)
V = []
for a, b, c, d, xu in grid([0.1, 0.15, 0.2, 0.08, 0.12], [1, 1.2, 1.5, 0.9], [5, 6, 4, 7], [10, 15, 8, 12], [2, 3, 4], n=600):
    if c <= b * b / (3 * a):
        continue
    K = lambda x: a * x ** 3 - b * x * x + c * x + d
    p = K(xu) / xu
    Gf = lambda x: p * x - K(x)
    if Gf(xu + 0.5) <= 0:
        continue
    try:
        xo = solve(Gf, xu + 0.5, 40)
    except ZeroDivisionError:
        continue
    if Gf(40) > 0 or xo > 25:
        continue
    xg = solve(lambda x: p - (3 * a * x * x - 2 * b * x + c), xu, xo)
    if abs(xg - xo) < 1 or abs(p - (3 * a * xu * xu - 2 * b * xu + c)) < 0.3:
        continue
    V.append({'R1': f'Der Verkaufspreis beträgt $p = {r(p, 2)}$ GE/ME.',
              'R2': f'Die obere Gewinngrenze liegt bei $x_o \\approx {r(xo, 2)}$ ME.',
              'R3': 'Die Gewinnfunktion ist eine Polynomfunktion 3. Grades, weil beim Bilden von $E(x) - K(x)$ der Term mit $x^3$ nicht wegfällt.',
              'F1': f'Der Verkaufspreis beträgt $p = {r(3 * a * xu * xu - 2 * b * xu + c, 2)}$ GE/ME.',
              'F2': f'Die obere Gewinngrenze liegt bei $x_o \\approx {r(xg, 2)}$ ME.',
              'F3': 'Die Gewinnfunktion ist eine quadratische Funktion, weil die Erlösfunktion linear ist.',
              'F4': f'Der Gewinn ist an der Stelle $x = {xu}$ am größten.',
              'K': ptex([a, -b, c, d]), 'xu': xu})
G.mc2('federelemente-gewinngrenzen-grad', 'ms_federelemente-b', 'Federelemente', 2, 4, TAGS + ['gewinngrenze', 'polynomfunktion', 'erloesfunktion'], V, 11, 'Federelemente', CQ,
      '''Die Kosten für die Erzeugung eines Federelements werden durch die Polynomfunktion 3. Grades

$K(x) = [[o.K]]$ ($x$ … Menge in ME, $K(x)$ … Kosten in GE)

beschrieben. Die Erlösfunktion ist linear vom Typ $E(x) = p \\cdot x$. Die untere Gewinngrenze liegt bei $x = [[o.xu]]$ ME.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'An der unteren Gewinngrenze gilt $E(x) = K(x)$. Die obere Gewinngrenze ist die zweite Lösung von $p \\cdot x = K(x)$.',
      '$p = \\frac{K([[o.xu]])}{[[o.xu]]}$; obere Gewinngrenze: $p \\cdot x - K(x) = 0$ numerisch lösen. $G = E - K$ enthält $-a x^3$ und bleibt daher vom Grad 3.', nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Kaffee b) (Lückentext)
V = []
for a, xk, ex, d in grid([4, 2, 3, 5, 1, 6], [5, 4, 6, 8, 10, 3], [40, 100, 25, 60], [1000, 500, 800], n=500):
    b = -3 * a * xk
    c = 3 * a * xk * xk + ex
    Kxk = a * xk ** 3 + b * xk * xk + c * xk + d
    addgap(V, [f'$x = {xk}$ ME', f'$x = {dm(xk / 2)}$ ME', f'$x = {2 * xk}$ ME'],
           [f'${th(ex)}$ GE/ME', f'${th(round(Kxk))}$ GE/ME', f'${th(c)}$ GE/ME'],
           K=ptex([a, b, c, d]), xk=xk)
G.gap('kaffee-kostenkehre-grenzkosten', 'ms_kaffee-b', 'Kaffee', 2, 3, TAGS + ['kostenkehre', 'grenzkosten', 'wendepunkt'], V, 11, 'Kaffee', CD,
      f'''Die Kosten für das Rösten von Kaffee werden durch

$K(x) = [[o.K]]$ mit $x \\ge 0$ ($x$ … Menge in ME, $K(x)$ … Kosten in GE)

beschrieben.

{GAPTXT}

Die Kostenkehre liegt bei **(1)**; an dieser Stelle betragen die Grenzkosten **(2)**. Im Intervall von $0$ bis zur Kostenkehre ist $K$ monoton steigend und degressiv.''',
      'Kostenkehre $=$ Wendestelle von $K$: $K\'\'(x) = 0$. Grenzkosten $= K\'(x)$.',
      '(1) $K\'\'(x) = 0$ liefert $x = [[o.xk]]$. (2) $K\'([[o.xk]])$ ist der kleinste Wert der Grenzkosten.', calc=True)

# ---------------------------------------------------------------- Thermosflasche c) (1 aus 4)
V = []
for d, k, x0 in grid([100, 120, 80, 150, 200, 250, 90], [5, 4, 6, 3.5, 7.5, 2.5], [40, 50, 80, 100, 60], n=300):
    addmc(V, [f'$k = {dm(k)}$ GE/ME, $\\; d = {d}$ GE, $\\; K({x0}) = {dm(k * x0 + d)}$ GE', f'$k = {d}$ GE/ME, $\\; d = {dm(k)}$ GE, $\\; K({x0}) = {dm(d * x0 + k)}$ GE',
              f'$k = {dm(k)}$ GE/ME, $\\; d = {d}$ GE, $\\; K({x0}) = {dm(round(d / x0 + k, 2))}$ GE', f'$k = {dm(k + d)}$ GE/ME, $\\; d = 0$ GE, $\\; K({x0}) = {dm((k + d) * x0)}$ GE'],
          d=d, k=dm(k), x0=x0)
G.mc('thermosflasche-stueckkosten-parameter', 'ms_thermosflasche-c', 'Thermosflasche', 1, 2, TAGS + ['stueckkosten', 'lineare-funktion'], V, 12, 'Thermosflasche', CL,
     '''Die Kosten für die Produktion von $x$ Thermosflaschen werden durch die lineare Kostenfunktion $K(x) = k \\cdot x + d$ beschrieben ($x$ in ME, $K(x)$ in GE, $k$ und $d$ positiv). Für die zugehörige Stückkostenfunktion gilt

$\\overline{K}(x) = \\frac{[[o.d]]}{x} + [[o.k]]$.

Kreuzen Sie die zutreffenden Werte von $k$ und $d$ sowie die Gesamtkosten für $[[o.x0]]$ ME an.''',
     '$\\overline{K}(x) = \\frac{K(x)}{x} = k + \\frac{d}{x}$.',
     'Vergleich: $k = [[o.k]]$, $d = [[o.d]]$; $K([[o.x0]]) = [[o.k]] \\cdot [[o.x0]] + [[o.d]]$. Richtig: [[o.A]]',
     mist=[('C', 'Stückkosten statt Gesamtkosten berechnet.', 'Gesamtkosten $= k \\cdot x + d$, Stückkosten $= \\frac{K(x)}{x}$.'),
           ('B', '$k$ und $d$ vertauscht.', 'Der Summand ohne $x$ in $\\overline{K}$ ist $k$, der Zähler des Bruchs ist $d$.')])

# ---------------------------------------------------------------- Schreibtischlampen c) (2 aus 5)
V = []
for a, xP, ex, d, dl in grid([0.02, 0.05, 0.04, 0.1, 0.03], [5, 6, 8, 10], [2, 3, 5, 4], [20, 30, 40, 50], [1, 2, 3], n=600):
    b = -3 * a * xP
    c = 3 * a * xP * xP + ex
    K = lambda x: a * x ** 3 + b * x * x + c * x + d
    Kp = lambda x: 3 * a * x * x + 2 * b * x + c
    xB = xP - dl
    p = K(xB) / xB
    if xB <= 0 or Kp(xB) >= p - 0.2:
        continue
    V.append({'R1': f'An der Gewinnschwelle $x_B = {xB}$ gilt $K\'(x_B) > 0$ und $K\'\'(x_B) < 0$.',
              'R2': f'Die Kostenkehre liegt bei $x_P = {xP}$; dort gilt $K\'(x_P) > 0$ und $K\'\'(x_P) = 0$.',
              'R3': f'Die Erlösfunktion lautet $E(x) = {r(p, 2)} \\cdot x$.',
              'F1': f'An der Gewinnschwelle $x_B = {xB}$ gilt $K\'(x_B) > 0$ und $K\'\'(x_B) > 0$.',
              'F2': f'An der Kostenkehre $x_P = {xP}$ sind die Grenzkosten am größten.',
              'F3': f'Die Erlösfunktion lautet $E(x) = {r(Kp(xB), 2)} \\cdot x$.',
              'F4': f'An der Kostenkehre $x_P = {xP}$ gilt $K\'(x_P) = 0$.',
              'K': ptex([a, b, c, d]), 'Kx': pex([a, b, c, d]), 'xB': xB, 'KB': round(K(xB), 2), 'xm': round(2 * xP + 2), 'ym': round(K(2 * xP + 2) * 1.1)})
G.mc2('schreibtischlampen-gewinnschwelle-kostenkehre', 'ms_schreibtischlampen-c', 'Schreibtischlampen', 2, 4, TAGS + ['kostenkehre', 'gewinnschwelle', 'erloesfunktion'], V, 12, 'Schreibtischlampen', CD,
      '''Die Gesamtkosten für die Herstellung von Schreibtischlampen werden durch

$K(x) = [[o.K]]$ ($x$ … Menge in ME, $K(x)$ … Kosten in GE)

beschrieben. Die Lampen werden zu einem fixen Preis pro ME verkauft; die Gewinnschwelle liegt bei $x_B = [[o.xB]]$ ME.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Kostenkehre $=$ Wendestelle von $K$. Links davon ist $K$ negativ gekrümmt. An der Gewinnschwelle gilt $E(x_B) = K(x_B)$.',
      '$K\'\'(x) = 0$ liefert die Kostenkehre; dort sind die Grenzkosten minimal (nicht null). Preis $= \\frac{K(x_B)}{x_B}$.',
      figs=funcfig('Kostenkurve 3. Grades: zuerst negativ, dann positiv gekrümmt; Gewinnschwelle B markiert.', [('Kx', 'K')], ('0', 'o.xm'), ('0', 'o.ym'), [('o.xB', 'o.KB', 'B')]), nR=3, nF=4, calc=True)
# ---------------------------------------------------------------- Tennissocken c) (Lückentext)
V = []
for c, s, e0, m, dl in grid([42, 40, 45, 48, 36], [0.08, 0.1, 0.06], [4, 2, 5, 6], [0.05, 0.04, 0.06], [4, 5, 6], n=500):
    xs = (c - e0) / (s + m)
    ps = c - s * xs
    P = round(ps) - dl
    if P <= e0 + 1:
        continue
    D, A = (c - P) / s, (P - e0) / m
    X = c / s
    addgap(V, [f'rund ${r(ps, 2)}$ €/Stück', f'rund ${r((c + e0) / 2, 2)}$ €/Stück', f'rund ${r(e0 + s * xs, 2)}$ €/Stück'],
           [f'rund ${round(D - A)}$ Stück', f'rund ${round(D)}$ Stück', f'rund ${round(A)}$ Stück'],
           c=c, s=dm(s), e0=e0, m=dm(m), P=P, **pl('n', [(0, c), (X, 0)]), **pl('a', [(0, e0), (X, e0 + m * X)]), xm=round(X * 1.05), ym=c + 4)
G.gap('tennissocken-marktgleichgewicht-ueberhang', 'ms_tennissocken-c', 'Tennissocken', 2, 3, TAGS + ['angebot-nachfrage', 'marktgleichgewicht', 'lineare-funktion'], V, 13, 'Tennissocken', CL,
      f'''Für eine Großpackung Tennissocken gilt für die Preisfunktion der Nachfrage $p_N(x) = [[o.c]] - [[o.s]] \\cdot x$ und für die Preisfunktion des Angebots $p_A(x) = [[o.e0]] + [[o.m]] \\cdot x$ ($x$ in Stück, $p(x)$ in €/Stück).

{GAPTXT}

Der Gleichgewichtspreis beträgt **(1)**. Wird der Preis auf $[[o.P]]$ €/Stück festgelegt, so übersteigt die Nachfrage das Angebot um **(2)**.''',
      'Gleichgewicht: $p_N(x) = p_A(x)$. Beim festgelegten Preis Nachfrage- und Angebotsmenge getrennt berechnen.',
      '(1) $[[o.c]] - [[o.s]] x = [[o.e0]] + [[o.m]] x$ lösen und in $p_N$ einsetzen. (2) Nachfragemenge $\\frac{[[o.c]] - [[o.P]]}{[[o.s]]}$ minus Angebotsmenge $\\frac{[[o.P]] - [[o.e0]]}{[[o.m]]}$.',
      figs=polyfig('Fallende Gerade (Nachfrage) und steigende Gerade (Angebot), die einander im Marktgleichgewicht schneiden.', [('n', 2), ('a', 2)], ("{ calc: '0' }", "{ calc: 'o.xm' }"), ("{ calc: '0' }", "{ calc: 'o.ym' }"), 'x in Stück', 'p in €/Stück'), calc=True)

# ---------------------------------------------------------------- Heizungstechnik b) (1 aus 4)
V = []
for k, d, m, n in grid([20, 25, 30, 15, 40], [200, 300, 250, 400], [80, 100, 90, 120], [0.5, 1, 0.8, 2, 1.5], n=400):
    xs = (m - k) / (2 * n)
    gt = lambda bb, cc: f'G(x) = -{dm(n)} x^2 + {dm(bb)} x {"-" if cc < 0 else "+"} {abs(cc)}'
    addmc(V, [f'${gt(m - k, -d)}$; Scheitel bei $x = {r(xs, 2)}$', f'${gt(m + k, -d)}$; Scheitel bei $x = {r((m + k) / (2 * n), 2)}$',
              f'${gt(m - k, d)}$; Scheitel bei $x = {r(xs, 2)}$', f'${gt(m - k, -d)}$; Scheitel bei $x = {r((m - k) / n, 2)}$'],
          k=k, d=d, m=m, n=dm(n), Kx=f'{k}x+{d}', Ex=f'{m}x-{e(n)}x^2', xm=round(m / n), ym=round(m * m / (4 * n) * 1.15))
G.mc('waermepumpen-gewinnfunktion-scheitel', 'ms_heizungstechnik-b', 'Heizungstechnik', 2, 3, TAGS + ['gewinnfunktion', 'quadratische-funktion', 'scheitelpunkt'], V, 14, 'Heizungstechnik', CQ,
     '''Für einen Typ von Wärmepumpen gilt

$K(x) = [[o.k]] \\cdot x + [[o.d]]$ und $E(x) = [[o.m]] \\cdot x - [[o.n]] \\cdot x^2$

($x$ … Anzahl der Wärmepumpen, $K(x)$ … Kosten, $E(x)$ … Erlös, jeweils in GE).

Kreuzen Sie die zutreffende Gewinnfunktion samt der Stelle ihres Scheitelpunkts an.''',
     '$G(x) = E(x) - K(x)$. Scheitel: $G\'(x) = 0$, allgemein $x_S = \\frac{m - k}{2n}$.',
     '$G(x) = -[[o.n]] x^2 + ([[o.m]] - [[o.k]]) x - [[o.d]]$, $G\'(x) = 0 \\Rightarrow x_S = \\frac{[[o.m]] - [[o.k]]}{2 \\cdot [[o.n]]}$. Richtig: [[o.A]]',
     mist=[('B', 'Kosten addiert statt subtrahiert.', 'Gewinn $=$ Erlös $-$ Kosten; auch $k x$ wird abgezogen.'),
           ('C', 'Vorzeichen der Fixkosten falsch.', 'Die Fixkosten $d$ werden vom Erlös abgezogen.')],
     figs=funcfig('Steigende Kostengerade und nach unten offene Erlösparabel durch den Ursprung, die einander zweimal schneiden.', [('Kx', 'K'), ('Ex', 'E')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Müsli d) (Zuordnung)
V = []
for p0, xS, x1, p1, q in grid([30, 25, 35, 40], [180, 150, 200, 160], [80, 60, 100], [10, 12, 8, 15, 18], [6, 5, 8], n=600):
    if p1 >= p0 or x1 >= xS:
        continue
    a, b = lsolve([[xS * xS, xS], [x1 * x1, x1]], [-p0, p1 - p0])
    if b >= 0 or 2 * a * xS + b >= 0:
        continue
    P = p0 - q
    xd = solve(lambda x: a * x * x + b * x + p0 - P, 0, xS)
    x2 = xS // 2
    vals = [a, b, xd, a * x2 * x2 + b * x2 + p0, xS * q / p0, -a]
    if not spread(vals, 0.08):
        continue
    f4 = lambda x: f'$\\approx {dm(float(f"{x:.3g}"))}$'
    V.append({'p0': p0, 'xS': xS, 'x1': x1, 'p1': p1, 'P': P, 'x2': x2,
              'l1': 'Koeffizient $a$', 'l2': 'Koeffizient $b$', 'l3': f'Nachfrage (in Packungen) bei einem Preis von ${P}$ €', 'l4': f'Preis (in €) bei einer Nachfrage von ${x2}$ Packungen',
              **{f'r{i + 1}': f4(x) for i, x in enumerate(vals)}})
G.match('muesli-nachfrage-quadratisch-zuordnen', 'ms_muesli-d', 'Müsli', 2, 4, TAGS + ['nachfragefunktion', 'gleichungssystem', 'quadratische-funktion'], V, 15, 'Müsli', CQ,
        '''Für die Preisfunktion der Nachfrage einer Müslisorte gilt $p_N(x) = a \\cdot x^2 + b \\cdot x + [[o.p0]]$ ($x$ … Anzahl der nachgefragten Packungen, $p_N(x)$ … Preis in Euro pro Packung).

Die Sättigungsmenge liegt bei $[[o.xS]]$ Packungen. Bei einem Preis von $[[o.p1]]$ Euro pro Packung beträgt die Nachfrage $[[o.x1]]$ Packungen.

Ordnen Sie den vier Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        'Sättigungsmenge: $p_N([[o.xS]]) = 0$. Zweite Gleichung: $p_N([[o.x1]]) = [[o.p1]]$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- Rasenmähroboter c) (1 aus 4)
V = []
for a, xk, mn, d in grid([0.5, 1, 2, 0.25, 0.4], [2, 3, 4, 5, 6], [2, 5, 8, 10, 3], [20, 40, 50, 30], n=400):
    b = -3 * a * xk
    c = mn + 3 * a * xk * xk
    K = lambda x: a * x ** 3 + b * x * x + c * x + d
    addmc(V, [f'eine nach oben offene Parabel mit dem Scheitelpunkt $({xk} \\mid {dm(mn)})$ ohne Nullstelle', f'eine nach unten offene Parabel mit dem Scheitelpunkt $({xk} \\mid {dm(mn)})$',
              f'eine nach oben offene Parabel mit dem Scheitelpunkt $({xk} \\mid {dm(-mn)})$ und zwei Nullstellen', f'eine nach oben offene Parabel mit dem Scheitelpunkt $({xk} \\mid {dm(round(K(xk), 2))})$ ohne Nullstelle'],
          K=ptex([a, b, c, d]), Kx=pex([a, b, c, d]), xk=xk, xm=2 * xk + 1, ym=round(K(2 * xk + 1) * 1.1))
G.mc('rasenmaehroboter-grenzkosten-graph', 'ms_rasenmaehroboter-c-kp', 'Rasenmähroboter', 2, 3, TAGS + ['grenzkosten', 'ableitung', 'polynomfunktion'], V, 16, 'Rasenmähroboter', CD,
     '''Die Kosten für die Herstellung von Rasenmährobotern werden durch die streng monoton steigende Kostenfunktion

$K(x) = [[o.K]]$ ($x$ … Produktionsmenge in ME, $K(x)$ … Kosten in GE)

beschrieben (siehe Abbildung).

Der Graph der Grenzkostenfunktion $K\'$ ist …''',
     '$K\'$ ist eine quadratische Funktion mit positivem Leitkoeffizienten. Ihr Scheitel liegt an der Wendestelle von $K$.',
     '$K\'(x)$ ist quadratisch mit positivem Leitkoeffizienten; Scheitel bei $K\'\'(x) = 0$, d. h. bei $x = [[o.xk]]$. Da $K$ streng monoton steigt, ist $K\' > 0$. Richtig: [[o.A]]',
     mist=[('D', 'Funktionswert von $K$ statt von $K\'$ an der Wendestelle verwendet.', 'Der Scheitel von $K\'$ hat die $y$-Koordinate $K\'(x_W)$.'),
           ('C', 'Monotonie nicht beachtet.', 'Streng monoton steigend bedeutet $K\'(x) > 0$ für alle $x$.')],
     figs=funcfig('Streng monoton steigende Kostenkurve 3. Grades, zuerst negativ, dann positiv gekrümmt.', [('Kx', 'K')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Waldführungen c) (Lückentext)
V = []
for p0, xS, xd, (Xm, Ym, T), y0 in grid([17.5, 20, 15, 18, 24], [35, 40, 30, 36], [8, 10, 12, 6], [(15, 15, 20), (18, 12, 24), (12, 16, 22), (20, 14, 26)], [8, 10, 13, 6, 11], n=600):
    P = p0 * (1 - xd / xS)
    if abs(round(P, 2) - P) > 1e-9 or y0 > Ym:
        continue
    mx = min(Xm, T - y0)
    vd = lambda ok: 'erfüllt werden' if ok else 'nicht erfüllt werden'
    addgap(V, [f'${xd}$ Stück', f'${dm(round(xS * P / p0, 2))}$ Stück', f'${dm(xS / 2)}$ Stück'],
           [f'{vd(xd <= mx)}, da bei ${y0}$ Erwachsenenkarten höchstens ${mx}$ Jugendkarten möglich sind', f'{vd(xd > mx)}, da bei ${y0}$ Erwachsenenkarten höchstens ${mx}$ Jugendkarten möglich sind',
            f'{vd(xd <= T)}, da insgesamt höchstens ${T}$ Jugendkarten möglich sind'],
           p0=dm(p0), xS=xS, P=dm(P), Xm=Xm, Ym=Ym, T=T, y0=y0)
G.gap('waldfuehrungen-nachfrage-loesungsbereich', 'ms_waldfuehrungen-c', 'Waldführungen', 2, 3, TAGS + ['nachfragefunktion', 'ungleichungssystem', 'lineare-optimierung'], V, 17, 'Waldführungen', CL,
      f'''Für Abenteuertouren werden Jugend- und Erwachsenenkarten verkauft. Die Preisfunktion der Nachfrage für Jugendkarten ist linear; ihr Graph verläuft von $(0 \\mid [[o.p0]])$ bis zur Sättigungsmenge $([[o.xS]] \\mid 0)$ ($x$ in Stück, $p_N(x)$ in €/Stück).

Für die Anzahl $x$ der verkauften Jugendkarten und die Anzahl $y$ der verkauften Erwachsenenkarten pro Tag gilt: $x \\le [[o.Xm]]$, $\\; y \\le [[o.Ym]]$, $\\; x + y \\le [[o.T]]$, $\\; x, y \\ge 0$.

{GAPTXT}

Bei einem Preis von $[[o.P]]$ €/Stück beträgt die Nachfrage nach Jugendkarten **(1)**. An einem Tag mit $[[o.y0]]$ verkauften Erwachsenenkarten kann diese Nachfrage **(2)**.''',
      'Lineare Funktion durch die beiden Achsenpunkte aufstellen und $p_N(x) = [[o.P]]$ lösen. Danach $y = [[o.y0]]$ in alle Ungleichungen einsetzen.',
      '(1) $p_N(x) = [[o.p0]] - \\frac{[[o.p0]]}{[[o.xS]]} x = [[o.P]]$. (2) Mit $y = [[o.y0]]$: $x \\le [[o.T]] - [[o.y0]]$ und $x \\le [[o.Xm]]$.', calc=True)

# ---------------------------------------------------------------- Der Pauliberg c) (1 aus 4)
V = []
for R, v, Dl, w in grid([450, 500, 400, 600, 550], [1.5, 2, 1, 2.5], [50, 100, 150, 75], [1, 0.5, 1.5, 2], n=400):
    R2, v2 = R - Dl, v + w
    x0 = Dl / w
    ns = math.floor(x0) + 1
    nd = int(x0) if x0 == int(x0) else math.floor(x0)
    X = 100 if x0 < 80 else 200
    addmc(V, [f'$K(x) = {dm(v)} \\cdot x + {R}$; ab ${ns}$ Personen', f'$K(x) = {R} \\cdot x + {dm(v)}$; ab ${ns}$ Personen',
              f'$K(x) = {dm(v)} \\cdot x + {R}$; ab ${math.ceil(Dl / v2)}$ Personen', f'$K(x) = {dm(v)} \\cdot x + {R}$; ab ${nd}$ Personen'],
          R=R, v=dm(v), **pl('k', [(0, R2), (X, R2 + v2 * X)]), xm=X, ym=math.ceil((R2 + v2 * X) / 100) * 100 + 50)
G.mc('pauliberg-raummiete-tarifvergleich', 'ms_der-pauliberg-c-kp', 'Der Pauliberg', 1, 3, TAGS + ['lineare-funktion', 'kostenvergleich'], V, 19, 'Der Pauliberg', CL,
     '''Für eine Veranstaltung in einer Burgruine beträgt die Raummiete $[[o.R]]$ €; zusätzlich sind pro teilnehmender Person $[[o.v]]$ € zu bezahlen. Die Gesamtkosten $K(x)$ (in €) sollen in Abhängigkeit von der Anzahl $x$ der Personen durch eine lineare Funktion beschrieben werden.

Der Vermieter schlägt eine neue Preisgestaltung vor, deren Gesamtkosten in der Abbildung dargestellt sind.

Kreuzen Sie die zutreffende Funktionsgleichung von $K$ und die Anzahl an Personen an, ab der die Gesamtkosten mit der neuen Preisgestaltung höher als bisher sind.''',
     'Aus der Grafik: Achsenabschnitt und Steigung der neuen Geraden ablesen. Dann „neu $>$ alt“ als Ungleichung lösen.',
     'Neue Kosten $>$ $[[o.v]] x + [[o.R]]$ lösen; da $x$ eine Anzahl ist, ist die nächstgrößere ganze Zahl gesucht, falls Gleichheit genau bei einer ganzen Zahl eintritt. Richtig: [[o.A]]',
     mist=[('D', 'Bei Gleichheit sind die Kosten noch nicht höher.', 'Gesucht ist die kleinste Anzahl, bei der die neue Preisgestaltung echt teurer ist.'),
           ('B', 'Fixkosten und Kosten pro Person vertauscht.', 'Die Raummiete fällt einmal an, der Betrag pro Person wird mit $x$ multipliziert.')],
     figs=polyfig('Steigende Gerade der neuen Gesamtkosten mit positivem Achsenabschnitt.', [('k', 2)], ("{ calc: '0' }", "{ calc: 'o.xm' }"), ("{ calc: '0' }", "{ calc: 'o.ym' }"), 'Anzahl der Personen', 'Gesamtkosten in €'), calc=True)

# ---------------------------------------------------------------- Baseball b) (1 aus 5)
V = []
for v, F, n in grid([6.4, 5.8, 7.2, 4.5, 8, 5.5], [570, 600, 450, 720, 500], [75, 60, 80, 100, 50], n=300):
    ps = v + F / n
    if abs(round(ps, 2) - ps) > 1e-9:
        continue
    K = f'$K(x) = {dm(v)} \\cdot x + {F}$'
    add5(V, f'{K}; ohne Verlust ab einem Preis von ${dm(round(ps, 2))}$ € pro Stück',
         [f'$K(x) = {F} \\cdot x + {dm(v)}$; ohne Verlust ab einem Preis von ${dm(round(ps, 2))}$ € pro Stück',
          f'{K}; ohne Verlust ab einem Preis von ${dm(round(F / n, 2))}$ € pro Stück',
          f'{K}; ohne Verlust ab einem Preis von ${dm(round(v * n + F, 2))}$ € pro Stück',
          f'$K(x) = {dm(v + F)} \\cdot x$; ohne Verlust ab einem Preis von ${dm(round(v + F, 2))}$ € pro Stück'],
         v=dm(v), F=F, n=n)
G.mc('baseball-shirts-kostendeckender-preis', 'ms_baseball-b-kp', 'Baseball', 1, 2, TAGS + ['lineare-funktion', 'break-even'], V, 20, 'Baseball', CL,
     '''Ein Baseball-Verein will Fan-Shirts über eine Online-Plattform verkaufen. Die Herstellung eines T-Shirts kostet $[[o.v]]$ €; für Betreuung und Servermiete sind monatlich $[[o.F]]$ € zu zahlen ($x$ … Anzahl der T-Shirts, $K(x)$ … monatliche Kosten in €).

Man rechnet damit, dass $[[o.n]]$ T-Shirts pro Monat produziert und verkauft werden.

Kreuzen Sie die zutreffende Kostenfunktion samt dem Verkaufspreis an, ab dem ohne Verlust verkauft wird.''',
     'Fixkosten pro Monat plus variable Kosten pro Stück. Ohne Verlust: Erlös $\\ge$ Kosten bei $[[o.n]]$ Stück.',
     '$K(x) = [[o.v]] x + [[o.F]]$; $p \\cdot [[o.n]] \\ge K([[o.n]]) \\Rightarrow p \\ge [[o.v]] + \\frac{[[o.F]]}{[[o.n]]}$. Richtig: [[o.A]]', keys='ABCDE')
