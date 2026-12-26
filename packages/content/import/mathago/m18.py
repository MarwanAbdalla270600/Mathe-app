"""Mathago Kosten- und Preistheorie (BHS Teil B, Cluster HAK/HUM): B_151, B_220, B_183, B_303, B_269, B_191, B_307."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Kosten_Preis', fmt='BHS_TEIL_B', grade=12, seed=11801)
R = G.R
TAGS = ['kosten-preistheorie']
C_MOD = ['B-HAK 4.1', 'B-HUM 4.1']
C_DEUT = ['B-HAK 4.2', 'B-HUM 4.2']
C_STK = ['B-HAK 4.3', 'B-HUM 4.3']
C_GRENZ = ['B-HAK 4.4', 'B-HUM 4.4']


def det(M):
    if len(M) == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return sum((-1) ** j * M[0][j] * det([row[:j] + row[j + 1:] for row in M[1:]]) for j in range(3))


def lsolve(M, y):
    D = det(M)
    return [det([row[:j] + [y[i]] + row[j + 1:] for i, row in enumerate(M)]) / D for j in range(len(M))]


def linfit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    m = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return m, my - m * mx


def kt(cs, d=6):
    return ptex([round(c, d) for c in cs])


def solve(f, lo, hi):
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return (lo + hi) / 2


def ge(x, d=2):
    return f'$\\approx {r(x, d)}$ GE'


def me(x, d=2):
    return f'$\\approx {r(x, d)}$ ME'


# ---------------------------------------------------------------- B_151 a) Erlösmaximum, b) Kostenfunktion aus Grenzkosten
V = []
for a, b in G.grid([0.2, 0.25, 0.4, 0.5, 0.3, 0.16], [86, 90, 120, 64, 75, 96], n=36):
    g1 = [me(b / (2 * a)), me(b / a), me(b / (4 * a))]
    g2 = [ge(b * b / (4 * a)), ge(b * b / (2 * a)), ge(b * b / (8 * a))]
    addgap(V, g1, g2, a=dm(a), b=b)
G.gap('computerspiele-erloesmaximum', 'B_151', 'Computerspiele', 1, 3, TAGS + ['erloesfunktion', 'extremwert'], V, 8, 'Computerspiele', C_MOD + C_DEUT,
      f'''Für ein bestimmtes Verkaufsgebiet wird die Abhängigkeit des Verkaufspreises $p$ in GE/ME von der nachgefragten Menge $x$ in ME durch die Funktion
$$p(x) = -[[o.a]] \\cdot x + [[o.b]]$$
beschrieben.

{GAPTXT}

Der Erlös ist bei einer Verkaufsmenge von **(1)** maximal; der maximale Erlös beträgt **(2)**.''',
      'Erlösfunktion $E(x) = p(x) \\cdot x$ aufstellen und $E\'(x) = 0$ lösen.',
      '$E(x) = -[[o.a]] x^2 + [[o.b]] x$, $E\'(x) = 0$ liefert (1) [[o.g1a]]; (2) [[o.g2a]]')

V = []
for k3, k2, k1, F in G.grid([0.0003, 0.0006, 0.0009, 0.0012, 0.0015], [0.2, 0.3, 0.4, 0.24], [40, 30, 50, 45], [2000, 1500, 2500, 1800], n=120):
    addmc(V, [f'$K(x) = {kt([k3 / 3, -k2 / 2, k1, F])}$', f'$K(x) = {kt([k3, -k2, k1, F])}$', f'$K(x) = {kt([k3 / 3, -k2 / 2, k1])}$',
              f'$K(x) = {kt([k3 / 3, -k2 / 2, k1 + F])}$'],
          kp=kt([k3, -k2, k1]), F=F)
G.mc('computerspiele-kostenfunktion-aus-grenzkosten', 'B_151', 'Computerspiele', 1, 2, TAGS + ['grenzkosten', 'stammfunktion'], V, 8, 'Computerspiele', C_GRENZ,
     '''Für die Produktion eines anderen Spiels wird der Verlauf der Grenzkosten durch die Funktion $K'$ beschrieben:
$$K'(x) = [[o.kp]]$$
$x$ … Menge in ME, $K'(x)$ … Grenzkosten in GE/ME

Die Fixkosten betragen $[[o.F]]$ GE. Kreuzen Sie die zugehörige Kostenfunktion $K$ an.''',
     'Kostenfunktion $=$ Stammfunktion der Grenzkostenfunktion; die Integrationskonstante entspricht den Fixkosten.',
     'Integrieren und $K(0) = [[o.F]]$ setzen: [[o.A]]', calc=False)
merge('BHS_TEIL_B', ['computerspiele-erloesmaximum', 'computerspiele-kostenfunktion-aus-grenzkosten'])

# ---------------------------------------------------------------- B_220 a) Kostenfunktion aus Tabelle, c) maximaler Gewinn
V = []
for a, b, c, F in G.grid([0.5, 1, 0.8, 0.6, 1.2], [-6, -5, -4, -8, -7], [25, 30, 20, 35, 28], [40, 60, 50], n=200):
    if b * b >= 3 * a * c:
        continue
    xs = [2, 5, 9]
    ys = [a * x ** 3 + b * x * x + c * x + F for x in xs]
    M = [[x ** 3, x * x, x] for x in xs]
    a0, b0, c0 = lsolve(M, ys)
    a1, b1, c1 = lsolve(M, [y - 2 * F for y in ys])
    a2, b2, c2 = lsolve(M, [y - F for y in ys])
    opts = [f'$K(x) = {kt([a2, b2, c2, F], 4)}$', f'$K(x) = {kt([a0, b0, c0], 4)}$', f'$K(x) = {kt([a1, b1, c1, F], 4)}$', f'$K(x) = {kt([a2, -b2, c2, F], 4)}$']
    addmc(V, opts, F=F, y1=r(ys[0], 2), y2=r(ys[1], 2), y3=r(ys[2], 2))
G.mc('produktion-kostenfunktion-aus-tabelle', 'B_220', 'Produktion', 2, 3, TAGS + ['kostenfunktion', 'gleichungssystem'], V, 11, 'Produktion', C_MOD,
     '''Die Gesamtkosten $K(x)$ in GE eines Unternehmens für die Produktionsmenge $x$ in ME sind in der nachstehenden Tabelle angegeben. Die Fixkosten betragen $[[o.F]]$ GE. Der Verlauf soll durch eine ertragsgesetzliche Kostenfunktion $K(x) = a \\cdot x^3 + b \\cdot x^2 + c \\cdot x + d$ modelliert werden.

Kreuzen Sie die richtige Kostenfunktion an.''',
     'Fixkosten $= K(0) = d$. Die drei Tabellenwerte liefern ein lineares Gleichungssystem für $a$, $b$ und $c$.',
     '$d = [[o.F]]$; das Gleichungssystem $K(2) = [[o.y1]]$, $K(5) = [[o.y2]]$, $K(9) = [[o.y3]]$ liefert [[o.A]].',
     figs=tablefig(['x in ME', '2', '5', '9'], [['K(x) in GE', '$[[o.y1]]$', '$[[o.y2]]$', '$[[o.y3]]$']]))

V = []
for k, c, p, F in G.grid([9, 6, 12, 7.5, 10.5], [55, 40, 30, 60, 45], [90, 80, 100, 75, 110], [190, 150, 250, 300], n=200):
    if p <= c:
        continue
    x0 = (2 * k + math.sqrt(4 * k * k + 12 * (p - c))) / 6
    Gf = lambda x: p * x - (x ** 3 - k * x * x + c * x + F)
    if Gf(x0) <= 0:
        continue
    addmc(V, [ge(Gf(x0)), ge(Gf(x0) + F), ge(p * x0), ge(Gf(k / 3))], k=dm(k), c=c, p=p, F=F)
G.mc('produktion-maximaler-gewinn-kubisch', 'B_220', 'Produktion', 2, 3, TAGS + ['gewinnfunktion', 'extremwert'], V, 11, 'Produktion', C_DEUT,
     '''Für ein anderes Produkt verwendet das Unternehmen die folgende Kostenfunktion $K$ und die folgende Erlösfunktion $E$:
$$K(x) = x^3 - [[o.k]] \\cdot x^2 + [[o.c]] \\cdot x + [[o.F]] \\qquad E(x) = [[o.p]] \\cdot x$$
$x$ in ME, $K(x)$, $E(x)$ in GE

Kreuzen Sie die Höhe des maximalen Gewinns an.''',
     '$G(x) = E(x) - K(x)$; $G\'(x) = 0$ liefert die gewinnmaximale Menge (positive Lösung).',
     '$G(x) = -x^3 + [[o.k]] x^2 + ([[o.p]] - [[o.c]]) x - [[o.F]]$; $G\'(x) = 0$ und Einsetzen liefert [[o.A]].')
merge('BHS_TEIL_B', ['produktion-kostenfunktion-aus-tabelle', 'produktion-maximaler-gewinn-kubisch'])

# ---------------------------------------------------------------- B_183 a) gewinnmaximale Menge und Cournot'scher Punkt, b) Betriebsoptimum
V = []
for a3, a2, a1, e, f in G.grid([0.001, 0.002, 0.0015], [0.03, 0.06, 0.09], [2, 3, 5], [5, 4, 6, 3], [3000, 2500, 3500, 2800], n=200):
    # G'(x) = -3 a3 x^2 + 2 a2 x - a1 - 2 e x + f = 0
    A_, B_, C_ = -3 * a3, 2 * a2 - 2 * e, f - a1
    x0 = (-B_ - math.sqrt(B_ * B_ - 4 * A_ * C_)) / (2 * A_)
    g1 = [me(x0, 1), me(f / (2 * e), 1), me(x0 * 2, 1)]
    pc = f - e * x0
    g2 = [f'$\\approx {r(pc, 1)}$ €', f'$\\approx {r(f / 2, 1)}$ €', f'$\\approx {r(3 * a3 * x0 * x0 - 2 * a2 * x0 + a1, 1)}$ €']
    addgap(V, g1, g2, a3=dm(a3), a2=dm(a2), a1=a1, e=e, f=f)
G.gap('traktoren-gewinnmaximum-cournot', 'B_183', 'Traktoren-Steuerung', 2, 4, TAGS + ['gewinnfunktion', 'cournot-punkt', 'preisfunktion'], V, 12,
      'Traktoren-Steuerung', C_DEUT,
      f'''Für die Produktion von Ersatzteilen sind die Kostenfunktion $K$ und die Erlösfunktion $E$ bekannt:
$$K(x) = [[o.a3]] \\cdot x^3 - [[o.a2]] \\cdot x^2 + [[o.a1]] \\cdot x + 70\\,000 \\qquad E(x) = -[[o.e]] \\cdot x^2 + [[o.f]] \\cdot x$$
$x$ … Anzahl der produzierten bzw. verkauften Stück, $K(x)$, $E(x)$ in Euro

{GAPTXT}

Der maximale Gewinn wird bei **(1)** erzielt; der Cournot'sche Preis beträgt **(2)**.''',
      '$G\'(x) = E\'(x) - K\'(x) = 0$. Die Preis-Absatz-Funktion ist $p(x) = \\frac{E(x)}{x}$; der Cournot\'sche Preis ist $p$ an der gewinnmaximalen Stelle.',
      '$G\'(x) = 0$ liefert (1) [[o.g1a]]; $p(x) = -[[o.e]] x + [[o.f]]$ liefert (2) [[o.g2a]]')

V = []
for a3, a2, a1, F in G.grid([0.001, 0.002, 0.0015, 0.0008], [0.03, 0.06, 0.09, 0.12], [1, 2, 5], [70000, 50000, 40000, 90000], n=150):
    kb = lambda x: a3 * x * x - a2 * x + a1 + F / x
    xo = solve(lambda x: 2 * a3 * x - a2 - F / x ** 2, 1, 5000)
    xm = a2 / (2 * a3)
    addmc(V, [f'$\\approx {r(v, 1)}$ Stück' for v in (xo, xm, (F / a3) ** (1 / 3), kb(xo))], a3=dm(a3), a2=dm(a2), a1=a1, F=F, Ft=r(F, 0) if F < 10000 else f'{F // 1000}\\,000')
G.mc('traktoren-betriebsoptimum-stueckkosten', 'B_183', 'Traktoren-Steuerung', 2, 3, TAGS + ['stueckkosten', 'betriebsoptimum'], V, 12,
     'Traktoren-Steuerung', C_STK,
     '''Bei einem anderen Ersatzteil werden die Stückkosten durch die folgende Funktion $\\overline{K}$ beschrieben:
$$\\overline{K}(x) = [[o.a3]] \\cdot x^2 - [[o.a2]] \\cdot x + [[o.a1]] + \\frac{[[o.Ft]]}{x}$$
$x$ … Anzahl produzierter Stück, $\\overline{K}(x)$ … Stückkosten in Euro/Stück

Kreuzen Sie diejenige Stückzahl an, bei der das Betriebsoptimum liegt.''',
     'Das Betriebsoptimum ist die Minimumstelle der Stückkostenfunktion: $\\overline{K}\'(x) = 0$.',
     '$\\overline{K}\'(x) = 2 \\cdot [[o.a3]] \\cdot x - [[o.a2]] - \\frac{[[o.Ft]]}{x^2} = 0$ liefert [[o.A]].')
merge('BHS_TEIL_B', ['traktoren-gewinnmaximum-cournot', 'traktoren-betriebsoptimum-stueckkosten'])

# ---------------------------------------------------------------- B_303 a) lineare Regression, c) Cournot'scher Punkt
V = []
XS = [[240, 310, 400, 500], [200, 280, 350, 450], [150, 260, 330, 420], [300, 380, 460, 550]]
for xs, b, a in G.grid(XS, [262, 250, 280, 300, 240], [0.16, 0.2, 0.14, 0.18, 0.12], n=100):
    ys = [round(b - a * x + R.choice([-2, -1, 0, 1, 2])) for x in xs]
    m, q = linfit(xs, ys)
    m2 = (ys[-1] - ys[0]) / (xs[-1] - xs[0])
    q2 = ys[0] - m2 * xs[0]
    mi, qi = linfit(ys, xs)
    lab = lambda mm, qq: f'$p_N(x) = {kt([mm, qq], 4)}$'
    if abs(m - m2) < 0.0006:
        continue
    addmc(V, [lab(round(m, 4), round(q, 2)), lab(round(m2, 4), round(q2, 2)), lab(round(1 / mi, 4), round(-qi / mi, 2)), lab(round(m, 4), round(sum(ys) / 4, 2))],
          **{f'x{i}': xs[i] for i in range(4)}, **{f'y{i}': ys[i] for i in range(4)})
G.mc('golfschlaeger-lineare-regression-preisfunktion', 'B_303', 'Golfschläger', 1, 3, TAGS + ['regression', 'preisfunktion'], V, 13, 'Golfschläger', C_MOD + ['B-HAK 5.4'],
     '''Durch Marktforschung konnten die in der nachstehenden Tabelle angegebenen Verkaufsdaten ermittelt werden. Auf Grundlage dieser Daten soll mithilfe linearer Regression eine Preisfunktion der Nachfrage $p_N$ mit $p_N(x) = a \\cdot x + b$ ermittelt werden ($x$ in Stück, $p_N(x)$ in €/Stück).

Kreuzen Sie die richtige Funktionsgleichung an (Koeffizienten gerundet).''',
     'Lineare Regression mit Technologie: $x$-Werte $=$ Nachfrage, $y$-Werte $=$ Preis.',
     'Die Regressionsgerade lautet [[o.A]].',
     figs=tablefig(['Nachfrage in Stück', '[[o.x0]]', '[[o.x1]]', '[[o.x2]]', '[[o.x3]]'], [['Preis in €/Stk.', '[[o.y0]]', '[[o.y1]]', '[[o.y2]]', '[[o.y3]]']]))

V = []
for g3, g2, g1, F, m, h in G.grid([0.0001, 0.0002, 0.00015], [0.17, 0.12, 0.2, 0.15], [200, 180, 220], [16000, 12000, 20000], [0.2, 0.25, 0.15], [280, 300, 260], n=200):
    A_, B_, C_ = -3 * g3, -2 * g2, g1
    x0 = (-B_ - math.sqrt(B_ * B_ - 4 * A_ * C_)) / (2 * A_)
    Gf = lambda x: -g3 * x ** 3 - g2 * x * x + g1 * x - F
    if Gf(x0) <= 0 or h - m * x0 <= 0:
        continue
    pt = lambda x, y: f'$C \\approx ({r(x, 1)}\\,|\\,{r(y, 2)})$'
    addmc(V, [pt(x0, h - m * x0), pt(x0, Gf(x0)), pt(h / (2 * m), h / 2), pt(x0, h - 2 * m * x0)],
          g3=dm(g3), g2=dm(g2), g1=g1, F=f'{F // 1000}\\,000', m=dm(m), h=h)
G.mc('golfschlaeger-cournot-punkt', 'B_303', 'Golfschläger', 2, 3, TAGS + ['cournot-punkt', 'gewinnfunktion'], V, 13, 'Golfschläger', C_DEUT,
     '''Von einer Golfschlägerproduktion sind die Gewinnfunktion $G$ und die Preisfunktion der Nachfrage $p_N$ bekannt:
$$G(x) = -[[o.g3]] \\cdot x^3 - [[o.g2]] \\cdot x^2 + [[o.g1]] \\cdot x - [[o.F]] \\qquad p_N(x) = -[[o.m]] \\cdot x + [[o.h]]$$
$x$ … Anzahl der Golfschläger in Stück, $G(x)$ … Gewinn in €, $p_N(x)$ … Preis in €/Stk.

Kreuzen Sie den Cournot'schen Punkt $C$ an.''',
     'Der Cournot\'sche Punkt liegt auf dem Graphen der Preisfunktion an der gewinnmaximalen Stelle.',
     '$G\'(x) = 0$ liefert die gewinnmaximale Menge $x_C$; $C = (x_C\\,|\\,p_N(x_C))$, also [[o.A]].')
merge('BHS_TEIL_B', ['golfschlaeger-lineare-regression-preisfunktion', 'golfschlaeger-cournot-punkt'])

# ---------------------------------------------------------------- B_269 Tischlereibetrieb
V = []
for k, c, h, m, F in G.grid([300, 200, 400, 600], [200, 150, 250, 180], [875, 800, 950, 900], [2.5, 3, 4, 5], [9000, 6000, 12000], n=200):
    # G'(x) = -3x^2/k + 2x - c - 2 m x + h
    A_, B_, C_ = -3 / k, 2 - 2 * m, h - c
    x0 = (-B_ - math.sqrt(B_ * B_ - 4 * A_ * C_)) / (2 * A_)
    Kf = lambda x: x ** 3 / k - x * x + c * x + F
    x1 = (-(2 - m) - math.sqrt((2 - m) ** 2 + 12 / k * (h - c))) / (-6 / k)
    xe = h / (2 * m)
    g1 = [me(x0), me(x1), me(xe)]
    g2 = [f'$\\approx {r(Kf(x0) / x0, 2)}$ GE/ME', f'$\\approx {r(Kf(x1) / x1, 2)}$ GE/ME', f'$\\approx {r((Kf(x0) - F) / x0, 2)}$ GE/ME']
    addgap(V, g1, g2, k=k, c=c, h=h, m=dm(m), F=f'{F // 1000}\\,000')
G.gap('tischlerei-gewinnmaximum-durchschnittskosten', 'B_269', 'Tischlereibetrieb', 2, 4, TAGS + ['gewinnfunktion', 'stueckkosten'], V, 23, 'Tischlereibetrieb', C_DEUT + C_STK,
      f'''Die Kosten für die Produktion eines Tischgruppenmodells werden durch die Kostenfunktion $K$ beschrieben, der Zusammenhang zwischen Absatz und Preis durch die Preis-Absatz-Funktion $p$:
$$K(x) = \\frac{{x^3}}{{[[o.k]]}} - x^2 + [[o.c]] \\cdot x + [[o.F]] \\qquad p(x) = -[[o.m]] \\cdot x + [[o.h]]$$
$x$ … Menge in ME, $K(x)$ … Kosten in GE, $p(x)$ … Preis in GE/ME

{GAPTXT}

Der maximale Gewinn wird bei einer Menge von **(1)** erreicht; die Durchschnittskosten betragen bei dieser Menge **(2)**.''',
      '$G(x) = p(x) \\cdot x - K(x)$, $G\'(x) = 0$. Durchschnittskosten $\\overline{K}(x) = \\frac{K(x)}{x}$.',
      '$G\'(x) = 0$ liefert (1) [[o.g1a]]; $\\overline{K}(x_0) = \\frac{K(x_0)}{x_0}$ ergibt (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_191 USB-Sticks
V = []
for a, b, c in G.grid([-0.12, -0.1, -0.08, -0.15, -0.09], [1.9, 1.6, 2.2, 2.5, 1.8], [-1.4, -2, -1, -3, -2.5], n=125):
    y1, y2 = a * 100 + b * 10 + c, a * 400 + b * 20 + c
    a1, b1 = lsolve([[100, 10], [400, 20]], [y1, y2])
    lab = lambda co: f'$G(x) = {kt(co, 4)}$'
    addmc(V, [lab([a, b, c]), lab([a1, b1, 0]), lab([a, b, -c]), lab([b / 10, a * 10, c])], c=dm(c), y1=dm(round(y1, 2)), y2=dm(round(y2, 2)))
G.mc('usb-sticks-gewinnfunktion-gleichungssystem', 'B_191', 'USB-Sticks', 1, 3, TAGS + ['gewinnfunktion', 'gleichungssystem'], V, 23, 'USB-Sticks', C_MOD,
     '''Für bestimmte USB-Sticks wurden die in der nachstehenden Tabelle aufgelisteten Gewinne $G$ in GE in Abhängigkeit von der Absatzmenge $x$ in ME ermittelt. Die Gewinnfunktion hat die Form $G(x) = a x^2 + b x + c$.

Kreuzen Sie die Gleichung der Gewinnfunktion an.''',
     '$G(0) = c$. Die beiden anderen Wertepaare liefern ein Gleichungssystem für $a$ und $b$.',
     '$c = [[o.c]]$; $100 a + 10 b + c = [[o.y1]]$ und $400 a + 20 b + c = [[o.y2]]$ liefern [[o.A]].',
     figs=tablefig(['x', '0', '10', '20'], [['G(x)', '$[[o.c]]$', '$[[o.y1]]$', '$[[o.y2]]$']]))

V = []
for e, f in G.grid([1.25, 1.5, 2, 0.75, 2.5, 1.2], [21, 18, 24, 15, 30, 27], n=36):
    g1 = [f'$[0;\\,{r(f / e, 2)}]$', f'$[0;\\,{r(f / (2 * e), 2)}]$', f'$[0;\\,{r(f, 2)}]$']
    g2 = [ge(f * f / (4 * e)), ge(f * f / (2 * e)), ge(f / (2 * e))]
    addgap(V, g1, g2, e=dm(e), f=f)
G.gap('usb-sticks-erloes-definitionsbereich-maximum', 'B_191', 'USB-Sticks', 1, 2, TAGS + ['erloesfunktion', 'definitionsbereich'], V, 23, 'USB-Sticks', C_DEUT,
      f'''Die Erlösfunktion $E$ beim Verkauf anderer USB-Sticks wird beschrieben durch
$$E(x) = -[[o.e]] \\cdot x^2 + [[o.f]] \\cdot x$$
$x$ … Absatzmenge in ME, $E(x)$ … Erlös in GE

{GAPTXT}

Der ökonomisch relevante Definitionsbereich ist **(1)**; der maximale Erlös beträgt **(2)**.''',
      'Der Erlös darf nicht negativ sein: Nullstellen von $E$. Maximum: $E\'(x) = 0$.',
      '(1) [[o.g1a]] (zwischen den Nullstellen); (2) [[o.g2a]]')

V = []
for H, S in G.grid([6, 8, 10, 12, 5, 9, 4], [18, 12, 20, 15, 24, 10, 30, 16], n=56):
    kq = S * S / H
    if kq != int(kq):
        continue
    kq = int(kq)
    corr = f'$p(x) = {H} - \\frac{{x^2}}{{{kq}}}$'
    d = [f'$p(x) = {H} - \\frac{{x^2}}{{{S}}}$', f'$p(x) = {H} - \\frac{{x}}{{{S}}}$', f'$p(x) = {H} - \\frac{{{H}\\,x^2}}{{{S}}}$']
    if kq == S:
        continue
    addmc(V, [corr] + d, H=H, S=S)
G.mc('usb-sticks-preisfunktion-hoechstpreis-saettigung', 'B_191', 'USB-Sticks', 1, 2, TAGS + ['preisfunktion', 'hoechstpreis', 'saettigungsmenge'], V, 24, 'USB-Sticks', C_MOD,
     '''Ein spezieller Typ von USB-Sticks hat den Höchstpreis von $[[o.H]]$ GE/ME und eine Sättigungsmenge von $[[o.S]]$ ME.

Kreuzen Sie diejenige Darstellung der Preisfunktion $p$ ($x$ … Absatzmenge in ME, $p(x)$ … Preis in GE/ME) an, die diese beiden Kriterien erfüllt.''',
     'Höchstpreis: $p(0) = [[o.H]]$. Sättigungsmenge: $p([[o.S]]) = 0$.',
     'Nur für [[o.A]] gilt $p(0) = [[o.H]]$ und $p([[o.S]]) = 0$.', calc=False)
merge('BHS_TEIL_B', ['usb-sticks-gewinnfunktion-gleichungssystem', 'usb-sticks-erloes-definitionsbereich-maximum', 'usb-sticks-preisfunktion-hoechstpreis-saettigung'])

# ---------------------------------------------------------------- B_307 Zahnpasta
V = []
for p1, dp, x1, dx in G.grid([2, 2.5, 3, 1.8, 2.2], [0.2, 0.3, 0.1, 0.4], [500, 400, 800, 600], [100, 50, 80, 150], n=160):
    p2, x2 = round(p1 - dp, 2), x1 + dx
    d = p2 * x2 - p1 * x1
    if abs(d) < 1:
        continue
    g1 = ['steigt' if d > 0 else 'sinkt', 'sinkt' if d > 0 else 'steigt', 'bleibt gleich']
    g2 = [f'€ ${r(abs(d), 2)}$', f'€ ${r(dp * x1, 2)}$', f'€ ${r(p2 * dx, 2)}$']
    addgap(V, g1, g2, p1=dm(p1, 2), p2=dm(p2, 2), x1=x1, x2=x2)
G.gap('zahnpasta-preissenkung-erloes', 'B_307', 'Zahnpasta', 1, 2, TAGS + ['erloes', 'preissenkung'], V, 24, 'Zahnpasta', C_DEUT,
      f'''In der Marketingabteilung eines Zahnpastaproduzenten stellt man fest, dass sich bei einem Preis von € $[[o.p1]]$ pro Tube täglich $[[o.x1]]$ Stück absetzen lassen. Nach einer Preissenkung auf € $[[o.p2]]$ lassen sich täglich $[[o.x2]]$ Stück absetzen.

{GAPTXT}

Durch die Preissenkung **(1)** der tägliche Erlös um **(2)**.''',
      'Erlös $=$ Preis $\\cdot$ Absatzmenge, vorher und nachher vergleichen.',
      '$[[o.p1]] \\cdot [[o.x1]]$ und $[[o.p2]] \\cdot [[o.x2]]$ vergleichen: (1) [[o.g1a]]; (2) [[o.g2a]]')

V = []
for H, p1, dp, x1, dx in G.grid([3.15, 3, 3.5, 2.8, 4], [2, 2.2, 1.8, 2.5], [0.2, 0.3, 0.1], [500, 400, 600], [100, 50, 150], n=200):
    p2, x2 = p1 - dp, x1 + dx
    if p1 >= H:
        continue
    a, b = lsolve([[x1 * x1, x1], [x2 * x2, x2]], [p1 - H, p2 - H])
    if a >= 0:
        continue
    disc = b * b - 4 * a * H
    s = (-b - math.sqrt(disc)) / (2 * a)
    if s <= x2:
        continue
    ml = (p2 - p1) / dx
    sl = x1 - p1 / ml
    s2 = H * x1 / (H - p1)
    addmc(V, [f'$\\approx {r(s, 0)}$ Stück', f'$\\approx {r(sl, 0)}$ Stück', f'$\\approx {r(s2, 0)}$ Stück', f'$\\approx {r(abs((-b + math.sqrt(disc)) / (2 * a)), 0)}$ Stück'],
          H=dm(H, 2), p1=dm(p1, 2), p2=dm(p2, 2), x1=x1, x2=x2)
G.mc('zahnpasta-quadratische-preisfunktion-saettigung', 'B_307', 'Zahnpasta', 2, 3, TAGS + ['preisfunktion', 'saettigungsmenge', 'gleichungssystem'], V, 24, 'Zahnpasta', C_MOD,
     '''In einer bestimmten Region lassen sich bei einem Preis von € $[[o.p1]]$ pro Tube täglich $[[o.x1]]$ Stück absetzen, bei einem Preis von € $[[o.p2]]$ täglich $[[o.x2]]$ Stück. Der Höchstpreis liegt bei € $[[o.H]]$. Der Zusammenhang zwischen dem Preis $p$ in Euro und der nachgefragten Menge $x$ in Stück soll durch eine quadratische Funktion $p(x) = a x^2 + b x + c$ beschrieben werden.

Kreuzen Sie die Sättigungsmenge an.''',
     '$c$ ist der Höchstpreis. Die beiden Wertepaare liefern ein Gleichungssystem für $a$ und $b$; die Sättigungsmenge ist die positive Nullstelle.',
     '$c = [[o.H]]$; Gleichungssystem lösen und $p(x) = 0$ setzen liefert [[o.A]].')
merge('BHS_TEIL_B', ['zahnpasta-preissenkung-erloes', 'zahnpasta-quadratische-preisfunktion-saettigung'])
