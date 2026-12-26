"""SRDP Kosten- und Preistheorie, S. 34–64 (restliche Einträge)."""
import sys, math, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'mathago'))
from mcommon import r, distinct, addmc, addgap, add2, ptex, pex, th, tablefig, GAPTXT, dm
from common import Gen, funcfig

S = 'Analysis/Kosten-und-Preistheorie'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=7401)
GA = Gen(S, fmt='AHS_TYP_1', area='an', grade=12, seed=7402)
R = G.R
TAGS = ['kosten-preistheorie']
C_MOD = ['A3 3.9', 'A3 3.2']
C_VER = ['A4 4.4', 'A3 3.4']
C_OPT = ['A4 4.4', 'A3 3.9']
C_GRZ = ['A4 4.5', 'A4 4.6']


def grid(*lists, n=60, R=R):
    import itertools
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def far(xs, tol=0.05):
    return all(abs(a - b) > tol * max(abs(a), abs(b), 1e-9) for i, a in enumerate(xs) for b in xs[i + 1:])


def argmin(f, lo, hi, n=4000):
    best = min((f(lo + (hi - lo) * i / n), lo + (hi - lo) * i / n) for i in range(1, n + 1))
    a, b = max(lo, best[1] - (hi - lo) / n), min(hi, best[1] + (hi - lo) / n)
    for _ in range(100):
        m1, m2 = a + (b - a) / 3, b - (b - a) / 3
        if f(m1) < f(m2):
            b = m2
        else:
            a = m1
    return (a + b) / 2


def lin(k, d, var='x'):
    s = f'{dm(k)} \\cdot {var}' if k not in (1, -1) else ('' if k == 1 else '-') + var
    return s + (f' + {dm(d)}' if d > 0 else (f' - {dm(-d)}' if d < 0 else ''))


# ---------------------------------------------------------------- Getränke a)
V = []
for p0, x0, dp, dq in grid([2.8, 2.5, 3.2, 2.4, 3.0], [2000, 1500, 2500, 1800], [0.2, 0.1, 0.25], [200, 100, 150, 250], n=200):
    k = dp / dq
    d = p0 + k * x0
    xm = d / (2 * k)
    Em = d * xm / 2
    if xm <= x0:
        continue
    g1 = [f'$p_N(x) = {lin(-round(k, 5), round(d, 3))}$', f'$p_N(x) = {lin(-round(k, 5), p0)}$', f'$p_N(x) = {lin(-round(k, 5), round(p0 - k * x0, 3))}$']
    g2 = [f'€ ${th(round(Em))}$', f'€ ${th(round(p0 * x0))}$', f'€ ${th(round(d * xm))}$']
    if not far([Em, p0 * x0, d * xm], 0.04):
        continue
    addgap(V, g1, g2, p0=dm(p0), x0=th(x0), dp=dm(dp), dq=dq)
G.gap('dosengetraenk-nachfrage-maximaler-erloes', 'ms_getraenke-a', 'Getränke', 2, 4, TAGS + ['nachfragefunktion', 'erloesfunktion', 'maximum'], V, 34, 'Getränke', C_MOD,
      f'''Bei einem Preis von € $[[o.p0]]$ pro Stück werden von einem Dosengetränk $[[o.x0]]$ Stück verkauft. Laut einer Umfrage würde ein Verringern des Preises um € $[[o.dp]]$ pro Stück zu einer Erhöhung der verkauften Menge um $[[o.dq]]$ Stück führen. Der Zusammenhang wird durch die lineare Preisfunktion der Nachfrage $p_N$ beschrieben ($x$ … Verkaufsmenge in Stück, $p_N(x)$ … Preis in Euro pro Stück).

{GAPTXT}

Es gilt **(1)**; der maximale Erlös beträgt **(2)**.''',
      'Steigung $= -\\frac{[[o.dp]]}{[[o.dq]]}$, Gerade durch $([[o.x0]] \\mid [[o.p0]])$. Erlös $E(x) = x \\cdot p_N(x)$, Maximum am Scheitel.',
      '(1) [[o.g1a]]; (2) $E\'(x) = 0$ liefert den Scheitel der Erlösparabel: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Küchengerät c)
V = []
for a, lam, nz in grid([70, 65, 80, 75, 60], [0.0008, 0.001, 0.0009, 0.0012, 0.0007], [0, 1, 2], n=75):
    xs = [210, 420, 1430, 1760]
    noise = [[1, 1, 1, 1], [1.02, 0.98, 1.01, 0.99], [0.98, 1.03, 0.99, 1.01]][nz]
    ps = [round(a * math.exp(-lam * x) * f) for x, f in zip(xs, noise)]
    ly = [math.log(p) for p in ps]
    mx, my = sum(xs) / 4, sum(ly) / 4
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ly)) / sum((x - mx) ** 2 for x in xs)
    A0 = math.exp(my - k * mx)
    kl = sum((x - mx) * (p - sum(ps) / 4) for x, p in zip(xs, ps)) / sum((x - mx) ** 2 for x in xs)
    lab = lambda aa, ll: f'$p(x) \\approx {r(aa, 2)} \\cdot \\mathrm{{e}}^{{-{r(ll, 6)} \\cdot x}}$'
    w1 = lab(ps[0], -math.log(ps[1] / ps[0]) / 210)
    addmc(V, [lab(A0, -k), lab(sum(ps) / 4 - kl * mx, -kl / (sum(ps) / 4)), w1, lab(A0, -k * 10)], p1=ps[0], p2=ps[1], p3=ps[2], p4=ps[3])
G.mc('kuechengeraet-exponentielle-regression', 'ms_kuechengeraet-c', 'Küchengerät', 2, 3, TAGS + ['regression', 'preis-absatz-funktion', 'exponentialfunktion'], V, 34, 'Küchengerät', ['A3 3.5', 'A3 3.9'],
     '''Eine Marktforschungsanalyse zu einem Küchengerät hat ergeben, dass die in der Tabelle angegebenen Mengen bei den jeweiligen Preisen abgesetzt werden können.

Mit diesen Daten soll mithilfe exponentieller Regression eine Preis-Absatz-Funktion $p$ mit $p(x) = a \\cdot \\mathrm{e}^{-\\lambda \\cdot x}$ erstellt werden.

Kreuzen Sie die Regressionsfunktion an (Parameter gerundet).''',
     'Mit Technologie: exponentielle Regression (entspricht einer linearen Regression von $\\ln(p)$ in Abhängigkeit von $x$).',
     'Exponentielle Regression über alle vier Datenpunkte: [[o.A]]', calc=True,
     figs=tablefig(['abgesetzte Menge in Stück', 'Preis in Euro/Stück'], [['210', '[[o.p1]]'], ['420', '[[o.p2]]'], ['1430', '[[o.p3]]'], ['1760', '[[o.p4]]']]))

# ---------------------------------------------------------------- Farben und Lacke c)
V = []
for pH, p1, x1 in grid([60, 50, 80, 45, 70, 90], [20, 15, 25, 30, 10], [200, 150, 250, 300, 120], n=200):
    if p1 >= pH:
        continue
    k = (pH - p1) / x1
    xs = pH / k
    g1 = [f'um € ${r(k, 3)}$ pro Liter sinkt, wenn um $1$ L mehr abgesetzt wird', f'um € ${r(k, 3)}$ pro Liter steigt, wenn um $1$ L mehr abgesetzt wird', f'um € ${r(1 / k, 3)}$ pro Liter sinkt, wenn um $1$ L mehr abgesetzt wird']
    g2 = [f'${r(xs, 1)}$ L', f'${r(pH / p1 * x1, 1)}$ L', f'${r(x1 + p1 / pH * x1, 1)}$ L']
    if not far([xs, pH / p1 * x1, x1 + p1 / pH * x1], 0.05) or abs(k - 1) < 0.2:
        continue
    addgap(V, g1, g2, pH=pH, p1=p1, x1=x1)
G.gap('kunstharzlack-preis-absatz-saettigung', 'ms_farben-und-lacke-c', 'Farben und Lacke', 1, 3, TAGS + ['preis-absatz-funktion', 'saettigungsmenge', 'lineare-funktion'], V, 35, 'Farben und Lacke', C_MOD,
      f'''Für einen Kunstharzlack beträgt der Höchstpreis $[[o.pH]]$ €/L. Bei einem Preis von $[[o.p1]]$ €/L können $[[o.x1]]$ L abgesetzt werden. Der Zusammenhang wird durch eine lineare Preis-Absatz-Funktion $p$ beschrieben ($x$ … Absatzmenge in L, $p(x)$ … Preis in €/L).

{GAPTXT}

Die Steigung von $p$ bedeutet, dass der Preis **(1)**; die Sättigungsmenge beträgt **(2)**.''',
      'Gerade durch $(0 \\mid [[o.pH]])$ und $([[o.x1]] \\mid [[o.p1]])$. Sättigungsmenge: $p(x) = 0$.',
      '(1) Steigung $\\frac{[[o.p1]] - [[o.pH]]}{[[o.x1]]}$: [[o.g1a]]; (2) $p(x) = 0$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Martinigläser c)
V = []
for p0, x0, dp, dx in grid([5, 4, 6, 4.5, 5.5], [100, 80, 120, 150], [1.5, 1, 2, 1.2], [200, 100, 150, 250], n=200):
    k = dp / dx
    d = p0 + k * x0
    f = lambda kk, dd: f'$p_N(x) = {lin(round(kk, 4), round(dd, 3))}$'
    addmc(V, [f(-k, d), f(-dx / dp, p0 + dx / dp * x0), f(-k, p0 - k * x0), f(k, p0 - k * x0)], p0=dm(p0), x0=x0, dp=dm(dp), dx=dx)
G.mc('martiniglaeser-lineare-nachfrage', 'ms_martiniglaeser-c', 'Martinigläser', 1, 2, TAGS + ['nachfragefunktion', 'lineare-funktion'], V, 37, 'Martinigläser', C_MOD,
     '''Beim Verkauf von Martinigläsern geht man von einem linearen Zusammenhang zwischen dem Preis in GE/ME und der Verkaufsmenge in ME aus. Bei einem Preis von $[[o.p0]]$ GE/ME können $[[o.x0]]$ ME verkauft werden. Sinkt der Preis um $[[o.dp]]$ GE/ME, können um $[[o.dx]]$ ME mehr verkauft werden.

Kreuzen Sie die zugehörige Preisfunktion der Nachfrage $p_N$ an.''',
     'Steigung $= \\frac{\\Delta p}{\\Delta x} = \\frac{-[[o.dp]]}{[[o.dx]]}$; die Gerade verläuft durch $([[o.x0]] \\mid [[o.p0]])$.',
     'Richtig ist [[o.A]]', calc=True)

# ---------------------------------------------------------------- Scharniere a)
V = []
for k0, k40, F, (e1, e0) in grid([5, 4, 6, 3], [15, 12, 18, 14], [50, 40, 60, 80], [(0.5, 20), (0.4, 16), (0.5, 25), (0.25, 10)], n=200):
    m = (k40 - k0) / 40
    f = lambda a2, a1, a0: f'$K(x) = {ptex([round(a2, 4), a1, a0])}$'
    g1 = [f(m / 2, k0, F), f(m, k0, F), f(m / 2, k0, 0)]
    xe = e0 / e1
    g2 = [f'bei ${r(xe, 1)}$ ME der Erlös maximal ist', f'bei ${r(xe, 1)}$ ME der Gewinn maximal ist', f'bei ${r(xe, 1)}$ ME kein Erlös erzielt wird']
    addgap(V, g1, g2, k0=k0, k40=k40, F=F, e1=dm(e1), e0=e0)
G.gap('scharniere-grenzkosten-kostenfunktion', 'ms_scharniere-a', 'Scharniere', 2, 3, TAGS + ['grenzkosten', 'stammfunktion', 'grenzerloes'], V, 38, 'Scharniere', C_GRZ,
      f'''Die Grenzkostenfunktion $K'$ für die Herstellung von Scharnieren ist linear mit $K'(0) = [[o.k0]]$ und $K'(40) = [[o.k40]]$ (in GE/ME). Die Fixkosten betragen $[[o.F]]$ GE. Für die Grenzerlösfunktion gilt $E'(x) = -[[o.e1]] \\cdot x + [[o.e0]]$ ($x$ … Absatzmenge in ME).

{GAPTXT}

Für die Kostenfunktion gilt **(1)**; die Nullstelle von $E'$ bedeutet, dass **(2)**.''',
      '$K\'(x) = k \\cdot x + d$ aufstellen, dann integrieren und die Fixkosten als Konstante verwenden. $E\'(x) = 0$: Stelle mit waagrechter Tangente des Erlöses.',
      '(1) Stammfunktion von $K\'$ mit $K(0) = [[o.F]]$: [[o.g1a]]; (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Drucker a)
V = []
for a, b, c, F in grid([2, 1, 3], [30, 24, 36, 18], [187, 150, 200, 160, 120], [1000, 800, 1200, 1500], n=200):
    K = lambda x: a * x ** 3 - b * x ** 2 + c * x + F
    if 3 * a * c <= b * b:
        continue
    xo = argmin(lambda x: K(x) / x, 0.1, 60)
    lpug = K(xo) / xo
    xm = b / (2 * a)
    kpug = a * xm ** 2 - b * xm + c
    kmin = c - b * b / (3 * a)
    opts = [lpug, kpug, xo, kmin]
    if not far(opts, 0.06):
        continue
    addmc(V, [f'${r(x, 2)}$ GE/ME' for x in opts], K=ptex([a, -b, c, F]))
G.mc('drucker-langfristige-preisuntergrenze', 'ms_drucker-a', 'Drucker', 2, 3, TAGS + ['preisuntergrenze', 'betriebsoptimum', 'stueckkosten'], V, 41, 'Drucker', C_OPT,
     '''Für ein Druckermodell wurde die Kostenfunktion $K$ mit $K(x) = [[o.K]]$ ermittelt ($x$ … Produktionsmenge in ME, $K(x)$ … Kosten in GE).

Kreuzen Sie die langfristige Preisuntergrenze an.''',
     'Langfristige Preisuntergrenze $=$ minimale Stückkosten $\\bar K(x) = \\frac{K(x)}{x}$ (Funktionswert im Betriebsoptimum).',
     '$\\bar K\'(x) = 0$ liefert das Betriebsoptimum; der Funktionswert dort ist [[o.A]]', calc=True)

# ---------------------------------------------------------------- Handcreme a)
V = []
for p1, x1, dp, (q, qt) in grid([4.2, 3.8, 5, 4.5, 6], [500, 400, 600, 800], [1, 0.8, 1.2, 0.5], [(2, 'verdoppelt'), (1.5, 'um $50\\,\\%$ erhöht')], n=200):
    x2 = x1 * q
    k = dp / (x2 - x1)
    d = p1 + k * x1
    xs = d / k
    g1 = [f'$p_N(x) = {lin(-round(k, 5), round(d, 3))}$', f'$p_N(x) = {lin(-round(k, 5), p1)}$', f'$p_N(x) = {lin(-round(dp / x1, 5), round(p1 + dp, 3))}$']
    g2 = [f'${th(round(xs))}$ ME', f'${th(round(x2 + x1))}$ ME', f'${th(round(d / (dp / x1)))}$ ME']
    if len({round(xs), round(x2 + x1), round(d / (dp / x1))}) < 3:
        continue
    addgap(V, g1, g2, p1=dm(p1), x1=x1, p2=dm(round(p1 - dp, 2)), qt=qt)
G.gap('handcreme-nachfrage-saettigungsmenge', 'ms_handcreme-a', 'Handcreme', 1, 3, TAGS + ['nachfragefunktion', 'saettigungsmenge'], V, 42, 'Handcreme', C_MOD,
      f'''Bei einem Preis von $[[o.p1]]$ GE/ME werden $[[o.x1]]$ ME einer Handcreme nachgefragt. Wird der Preis auf $[[o.p2]]$ GE/ME gesenkt, so wird die nachgefragte Menge [[o.qt]]. Der Zusammenhang wird durch eine lineare Preisfunktion der Nachfrage $p_N$ beschrieben.

{GAPTXT}

Es gilt **(1)**; die Sättigungsmenge beträgt **(2)**.''',
      'Zwei Punkte der Geraden: $([[o.x1]] \\mid [[o.p1]])$ und die neue Menge mit $[[o.p2]]$ GE/ME. Sättigungsmenge: $p_N(x) = 0$.',
      '(1) [[o.g1a]]; (2) $p_N(x) = 0$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Bauteile b)
V = []
for a, b, c in grid([2, 1, 3, 4], [60, 30, 48, 72, 36], [700, 500, 900, 600], n=80):
    t = lambda s: f'${s} = 0$'
    addmc(V, [t(lin(2 * a, -b)), t(lin(6 * a, -2 * b)), t(f'{3 * a} \\cdot x^2 - {2 * b} \\cdot x + {c}'), t(f'{3 * a} \\cdot x^2 - {2 * b} \\cdot x')],
          K=ptex([a, -b, c, 6000]))
G.mc('bauteile-betriebsminimum-gleichung', 'ms_bauteile-b', 'Bauteile', 2, 3, TAGS + ['betriebsminimum', 'stueckkosten', 'ableitung'], V, 44, 'Bauteile', C_OPT,
     '''Für die Kostenfunktion $K$ eines Bauteils gilt $K(x) = [[o.K]]$ ($x$ … produzierte Menge in ME, $K(x)$ … Kosten in GE).

Kreuzen Sie diejenige Gleichung an, deren Lösung das Betriebsminimum ist.''',
     'Betriebsminimum $=$ Minimumstelle der variablen Stückkosten $\\bar K_v(x) = \\frac{K(x) - K(0)}{x}$.',
     '$\\bar K_v(x)$ ist quadratisch; $\\bar K_v\'(x) = 0$ ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Parfumherstellung a)
V = []
for a, b in grid([0.15, 0.1, 0.2, 0.3, 0.12, 0.25], [6, 4, 8, 3, 9, 12], n=36):
    xw = b / (2 * a)
    cm = b * b / (4 * a)
    g1 = [f'$x > {r(xw, 2)}$', f'$x > {r(2 * xw, 2)}$', f'$0 \\le x < {r(xw, 2)}$']
    g2 = [f'$c > {r(cm, 2)}$', f'$c > {r(2 * cm, 2)}$', f'$c > {r(xw, 2)}$']
    if abs(cm - xw) < 1:
        continue
    addgap(V, g1, g2, a=dm(a), b=dm(b))
G.gap('parfum-progressiver-kostenverlauf', 'ms_parfumherstellung-a', 'Parfumherstellung', 2, 3, TAGS + ['kostenkehre', 'grenzkosten', 'ertragsgesetzlich'], V, 50, 'Parfumherstellung', C_VER,
      f'''Die Gesamtkosten für die Produktion eines Parfums werden durch eine ertragsgesetzliche Kostenfunktion $K$ beschrieben. Für die Grenzkostenfunktion gilt $K'(x) = [[o.a]] \\cdot x^2 - [[o.b]] \\cdot x + c$ mit $x \\ge 0$ ($x$ … Produktionsmenge in ME, $c$ … Parameter).

{GAPTXT}

Ein progressiver Kostenverlauf liegt für **(1)** vor; die Grenzkosten sind im gesamten Definitionsbereich positiv, wenn **(2)** gilt.''',
      'Progressiv: $K\'\'(x) > 0$. Die Grenzkosten sind am kleinsten in der Kostenkehre; dort muss $K\' > 0$ sein.',
      '(1) $K\'\'(x) = 2 \\cdot [[o.a]] \\cdot x - [[o.b]] > 0$: [[o.g1a]]; (2) $K\'$ an der Kostenkehre positiv: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Süßwarenproduktion a)
V = []
for a2, a1, FA, FB, kB in grid([0.0001, 0.0002, 0.00015, 0.00008], [0.17, 0.15, 0.2, 0.12], [200, 150, 250], [260, 300, 220], [0.3, 0.35, 0.25], n=200):
    if kB <= a1:
        continue
    xg = (kB - a1) / (2 * a2)
    g1 = [f'$K_B(x) = {lin(kB, FB)}$', f'$K_B(x) = {lin(FB, kB)}$', f'$K_B(x) = {lin(kB + FB, 0)}$']
    g2 = [f'${r(xg, 1)}$ ME', f'${r((kB - a1) / a2, 1)}$ ME', f'${r(xg / 2, 1)}$ ME']
    addgap(V, g1, g2, KA=ptex([a2, a1, FA]), FB=FB, kB=dm(kB))
G.gap('schokoriegel-zwei-werke-grenzkosten', 'ms_suesswarenproduktion-a', 'Süßwarenproduktion', 2, 3, TAGS + ['grenzkosten', 'lineare-funktion', 'quadratische-funktion'], V, 51, 'Süßwarenproduktion', C_GRZ,
      f'''Schokoriegel werden in den Werken $A$ und $B$ produziert ($x$ … Produktionsmenge in ME, Kosten in GE). Für Werk $A$ gilt $K_A(x) = [[o.KA]]$. $K_B$ ist linear; die Fixkosten betragen $[[o.FB]]$ GE, die variablen Stückkosten $[[o.kB]]$ GE/ME.

{GAPTXT}

Es gilt **(1)**; die Grenzkosten in beiden Werken sind bei **(2)** gleich hoch.''',
      'Lineare Kostenfunktion: $K_B(x) = $ variable Stückkosten $\\cdot x +$ Fixkosten. Grenzkosten gleichsetzen: $K_A\'(x) = K_B\'(x)$.',
      '(1) [[o.g1a]]; (2) $K_A\'(x) = [[o.kB]]$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Scheiben für PKWs b)
V = []
for (a, b, c), F, (m, pH) in grid([(0.0029, 0.45, 24), (0.002, 0.36, 22), (0.003, 0.42, 20), (0.0025, 0.4, 25)], [450, 400, 500, 600], [(0.16, 30), (0.2, 32), (0.15, 28), (0.12, 30)], n=64):
    K = lambda x: a * x ** 3 - b * x ** 2 + c * x + F
    xo = argmin(lambda x: K(x) / x, 1, 150)
    lpug = K(xo) / xo
    Gf = lambda x: x * (pH - m * x) - K(x)
    xc = argmin(lambda x: -Gf(x), 0.1, pH / m)
    pc = pH - m * xc
    g1 = [f'${r(lpug, 2)}$ GE/ME', f'${r(xo, 2)}$ GE/ME', f'${r(c - b * b / (4 * a), 2)}$ GE/ME']
    g2 = [f'${r(pc, 2)}$ GE/ME', f'${r(pH / 2, 2)}$ GE/ME', f'${r(xc, 2)}$ GE/ME']
    if not far([lpug, xo, c - b * b / (4 * a)], 0.05) or not far([pc, pH / 2, xc], 0.05):
        continue
    addgap(V, g1, g2, Kv=ptex([a, -b, c, 0]), F=F, pN=lin(-m, pH))
G.gap('heckscheiben-preisuntergrenze-cournot', 'ms_scheiben-fuer-pkws-b', 'Scheiben für PKWs', 3, 5, TAGS + ['preisuntergrenze', 'cournot', 'gewinnfunktion'], V, 54, 'Scheiben für PKWs', C_OPT,
      f'''Die variablen Kosten bei der Produktion von Heckscheiben werden durch $K_v(x) = [[o.Kv]]$ beschrieben, die Fixkosten betragen $[[o.F]]$ GE ($x$ … Menge in ME). Die Preisfunktion der Nachfrage ist $p_N(x) = [[o.pN]]$ (in GE/ME).

{GAPTXT}

Die langfristige Preisuntergrenze beträgt **(1)**; der Cournot'sche Preis beträgt **(2)**.''',
      'Langfristige Preisuntergrenze: Minimum von $\\frac{K_v(x) + [[o.F]]}{x}$. Cournot: Gewinn $G(x) = x \\cdot p_N(x) - K(x)$ maximieren, dann $p_N$ an dieser Stelle.',
      '(1) [[o.g1a]]; (2) $G\'(x_C) = 0$, Preis $p_N(x_C)$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Möbel c)
V = []
for a3, a2, F, x1, K1 in grid([0.001, 0.002, 0.0015], [0.9, 0.6, 1.2, 0.75], [3000, 2000, 4000], [100, 80, 120, 150], [35000, 30000, 40000, 25000], n=400):
    a = (K1 - a3 * x1 ** 3 + a2 * x1 ** 2 - F) / x1
    if a <= a2 ** 2 / (3 * a3):
        continue
    K = lambda x: a3 * x ** 3 - a2 * x ** 2 + a * x + F
    xo = argmin(lambda x: K(x) / x, 1, 2000)
    g1 = [f'$a = {r(a, 2)}$', f'$a = {r(K1 / x1, 2)}$', f'$a = {r((K1 - F) / x1, 2)}$']
    g2 = [f'$\\approx {r(xo, 1)}$ Stück', f'$\\approx {r(a2 / (3 * a3), 1)}$ Stück', f'$\\approx {r(a2 / (2 * a3), 1)}$ Stück']
    if not far([a, K1 / x1, (K1 - F) / x1], 0.03) or not far([xo, a2 / (3 * a3), a2 / (2 * a3)], 0.05):
        continue
    addgap(V, g1, g2, a3=dm(a3), a2=dm(a2), F=th(F), x1=x1, K1=th(K1))
G.gap('kommoden-kostenparameter-betriebsoptimum', 'ms_moebel-c', 'Möbel', 2, 4, TAGS + ['betriebsoptimum', 'stueckkosten', 'parameter'], V, 57, 'Möbel', C_OPT,
      f'''Die Kostenfunktion eines Betriebs bei der Produktion von Kommoden ist $K(x) = [[o.a3]] \\cdot x^3 - [[o.a2]] \\cdot x^2 + a \\cdot x + [[o.F]]$ ($x$ … Produktionsmenge in Stück, $K(x)$ … Gesamtkosten in GE). Bei einer Produktion von $[[o.x1]]$ Kommoden betragen die Gesamtkosten $[[o.K1]]$ GE.

{GAPTXT}

Für den Koeffizienten gilt **(1)**; das Betriebsoptimum liegt bei **(2)**.''',
      '$K([[o.x1]]) = [[o.K1]]$ nach $a$ lösen. Betriebsoptimum: Minimum der Stückkosten $\\frac{K(x)}{x}$.',
      '(1) [[o.g1a]]; (2) $\\bar K\'(x) = 0$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Kostenfunktion 2_052 (AHS)
V = []
for a, b, c, (x1, x2) in grid([8e-7, 6e-7, 1e-6, 5e-7], [7.5e-4, 6e-4, 9e-4, 4.8e-4], [0.2405, 0.3, 0.25], [(100, 200), (50, 150), (200, 300)], n=96):
    K = lambda x: a * x ** 3 - b * x ** 2 + c * x + 42
    mr = (K(x2) - K(x1)) / (x2 - x1)
    xw = b / (3 * a)
    sci = lambda v: (lambda e: f'{dm(round(v / 10 ** e, 3))} \\cdot 10^{{{e}}}')(math.floor(math.log10(v)))
    g1 = [f'$\\approx {r(mr, 4)}$ GE/ME', f'$\\approx {r(K(x2) - K(x1), 2)}$ GE', f'$\\approx {r((K(x2) / x2 + K(x1) / x1) / 2, 4)}$ GE/ME']
    g2 = [f'${r(xw, 1)}$ ME', f'${r(b / (2 * a), 1)}$ ME', f'${r(2 * b / (3 * a), 1)}$ ME']
    if not far([mr, (K(x2) / x2 + K(x1) / x1) / 2], 0.05) or xw > 2000:
        continue
    addgap(V, g1, g2, K=f'{sci(a)} \\cdot x^3 - {sci(b)} \\cdot x^2 + {dm(c)} \\cdot x + 42', x1=x1, x2=x2)
GA.gap('kostenfunktion-kostenanstieg-grenzkosten-steigen', '2_052', 'Kostenfunktion', 2, 4, ['kostenfunktion', 'differenzenquotient', 'wendestelle'], V, 61, 'Kostenfunktion', ['AN 1.3', 'AN 3.3'],
       f'''Die monatlichen Produktionskosten eines Produkts lassen sich durch $K(x) = [[o.K]]$ modellieren ($x$ … Produktionsmenge in ME, $K(x)$ in GE).

{GAPTXT}

Der durchschnittliche Kostenanstieg pro zusätzlich produzierter ME im Intervall $\\lbrack [[o.x1]]; [[o.x2]] \\rbrack$ beträgt **(1)**; die Grenzkosten steigen ab einer Produktionsmenge von **(2)**.''',
       'Durchschnittlicher Anstieg $=$ Differenzenquotient. Die Grenzkosten $K\'$ steigen, wo $K\'\'(x) > 0$ ist.',
       '(1) $\\frac{K([[o.x2]]) - K([[o.x1]])}{[[o.x2]] - [[o.x1]]}$: [[o.g1a]]; (2) $K\'\'(x) = 0$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Produktionskosten 2_016 (AHS)
V = []
for xw, x1, x2, x3 in grid([40, 50, 60, 30], [10, 20], [70, 80, 90], [100, 110], n=48):
    if x2 <= xw:
        continue
    true = [f"$K''({x1}) < K''({x2})$", f"$K''({x2}) > 0$", f'Für alle $x \\in [0; 110]$ gilt: $K\'(x) > 0$.', f'Der Kostenzuwachs ist bei $x = {xw}$ minimal.', f"$K'({x2}) < K'({x3})$"]
    false = [f"$K''({x1}) > K''({x2})$", f"$K''({x1}) > 0$", f'Der Kostenzuwachs ist bei $x = {x2}$ maximal.', f"$K'({xw}) > K'({x3})$", f'Für alle $x \\in [0; 110]$ gilt: $K\'\'(x) > 0$.']
    add2(V, R, true, false, xw=xw)
GA.mc2('produktionskosten-kostenkehre-aussagen', '2_016', 'Produktionskosten', 2, 3, ['kostenfunktion', 'kruemmung', 'ableitung'], V, 63, 'Produktionskosten', ['AN 3.3', 'AN 3.2'],
       '''Die Produktionskosten eines Betriebes werden durch eine streng monoton steigende Polynomfunktion dritten Grades $K$ beschrieben ($x$ … produzierte Menge in ME pro Tag, höchstens $110$ ME). Bis $x = [[o.xw]]$ ME ist der Kostenverlauf degressiv (negativ gekrümmt), danach progressiv (positiv gekrümmt).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
       'Degressiv: $K\'\' < 0$, progressiv: $K\'\' > 0$. Bei einer Polynomfunktion 3. Grades mit Kostenkehre steigt $K\'\'$ überall; $K\'$ ist in der Kostenkehre minimal.',
       'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=False)

# ---------------------------------------------------------------- Angebot und Nachfrage 2_056 (AHS)
V = []
for c, k in grid([36, 25, 49, 64, 100, 81, 16, 144], [1, 2, 4, 0.25], n=32):
    xn = math.sqrt(c / k)
    mr = -c / xn
    xe = math.sqrt(c / (3 * k))
    g1 = [f'$\\approx {r(mr, 2)}$ GE/ME pro ME', f'$\\approx {r(-c, 2)}$ GE/ME pro ME', f'$\\approx {r(mr / 2, 2)}$ GE/ME pro ME']
    g2 = [f'$x_E \\approx {r(xe, 2)}$ ME', f'$x_E \\approx {r(xn / 2, 2)}$ ME', f'$x_E \\approx {r(math.sqrt(c / (2 * k)), 2)}$ ME']
    kk = '' if k == 1 else f'{dm(k)} \\cdot '
    addgap(V, g1, g2, pN=f'{c} - {kk}x^2')
GA.gap('nachfrage-quadratisch-aenderungsrate-erloesmax', '2_056', 'Angebot und Nachfrage', 2, 4, ['nachfragefunktion', 'differenzenquotient', 'erloesfunktion'], V, 64, 'Angebot und Nachfrage', ['AN 1.3', 'AN 3.3'],
       f'''Für die Preisfunktion der Nachfrage gilt $p_N(x) = [[o.pN]]$ ($x$ in ME, $p_N(x)$ in GE/ME). Alle $x \\ge 0$ mit $p_N(x) \\ge 0$ liegen im Intervall $[x_0; x_n]$. Der Erlös ist $E(x) = x \\cdot p_N(x)$.

{GAPTXT}

Die mittlere Änderungsrate von $p_N$ im Intervall $[x_0; x_n]$ beträgt **(1)**; der Erlös ist maximal bei **(2)**.''',
       '$x_0 = 0$, $x_n$ ist die positive Nullstelle von $p_N$. Erlösmaximum: $E\'(x) = 0$.',
       '(1) $\\frac{p_N(x_n) - p_N(0)}{x_n - 0}$: [[o.g1a]]; (2) $E\'(x) = 0$: [[o.g2a]]', calc=True)
