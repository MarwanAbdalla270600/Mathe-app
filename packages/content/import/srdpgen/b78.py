"""SRDP Normalverteilung, S. 48–69 (restliche Einträge)."""
import sys, math, pathlib, itertools, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'mathago'))
from mcommon import r, distinct, addmc, addgap, add2, th, GAPTXT, dm
from common import Gen

S = 'Wahrscheinlichkeit&Statistik/Normalverteilung'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=7801)
R = G.R
TAGS = ['normalverteilung']
CB = ['A5 5.6']


def grid(*lists, n=60):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def far(xs, tol=0.04):
    return all(abs(a - b) > tol * max(abs(a), abs(b), 1e-9) for i, a in enumerate(xs) for b in xs[i + 1:])


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def zq(p):
    lo, hi = -12, 12
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if Phi(m) < p else (lo, m)
    return (lo + hi) / 2


def pc(x):
    return f'$\\approx {r(100 * x, 2)}\\,\\%$'


def num(x, d=2, unit=''):
    return f'$\\approx {r(x, d)}' + (f'\\,\\text{{{unit}}}' if unit else '') + '$'


def ref(title, letter):
    return 'ms_' + re.sub(r'[^a-z0-9]+', '-', title.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')).strip('-') + f'-{letter}'


def normprob(slug, title, page, letter, mk, params, kind, story, question, tags, hint, diff=1, mins=2):
    """params: (mu, sigma, a, b, show). kind: 'le' (X<=a), 'ge' (X>=a), 'bw' (a<=X<=b)."""
    V = []
    for mu, s, a, b, show in params:
        za, zb = (a - mu) / s, ((b if b is not None else a) - mu) / s
        if kind == 'le':
            vals = [Phi(za), 1 - Phi(za), Phi(za / 2) if za < 0 else Phi(2 * za), abs(0.5 - Phi(za))]
        elif kind == 'ge':
            vals = [1 - Phi(za), Phi(za), 1 - Phi(za / 2) if za > 0 else 1 - Phi(2 * za), abs(Phi(za) - 0.5)]
        else:
            v = Phi(zb) - Phi(za)
            vals = [v, 1 - v, Phi(zb), 1 - Phi(za)]
        if not far(vals, 0.05) or not all(0.001 < x < 0.999 for x in vals):
            continue
        addmc(V, [pc(x) for x in vals], mu=dm(mu), s=dm(s), a=dm(a), b=dm(b if b is not None else a), **show)
    G.mc(slug, ref(title, letter), title, diff, mins, TAGS + tags, V, page, mk, CB, story + '\n\n' + question, hint,
         'Mit Technologie (Normalverteilung) berechnet: [[o.A]]', calc=True)


def dist3(xs, d):
    return len({r(x, d) for x in xs}) == len(xs)


# ---------------------------------------------------------------- Thermometer c)
V = []
for mu, d, F in grid([37, 36.8, 37.2, 36.5, 38], [0.1, 0.15, 0.2, 0.25], [0.25, 0.2, 0.3, 0.1, 0.15], n=100):
    z = -zq(F)
    vals = [d / z, d * z, d / -zq(F / 2), d / (1 - F)]
    if far(vals, 0.05):
        addmc(V, [num(v, 3, '°C') for v in vals], mu=dm(mu), x=dm(round(mu - d, 2)), F=dm(F), z=r(z, 4))
G.mc('thermometer-sigma-aus-verteilungsfunktion', ref('Thermometer', 'c'), 'Thermometer', 2, 3, TAGS + ['verteilungsfunktion', 'standardabweichung', 'umkehraufgabe'], V, 48, 'Thermometer', CB,
     '''Die bei einer Qualitätskontrolle ermittelten Temperaturen von Thermometern sind annähernd normalverteilt. Aus dem Graphen der zugehörigen Verteilungsfunktion $F$ liest man ab: $F([[o.mu]]) = 0{,}5$ und $F([[o.x]]) \\approx [[o.F]]$.

Kreuzen Sie die zugehörige Standardabweichung $\\sigma$ an.''',
     '$\\mu$ ist die Stelle mit $F(\\mu) = 0{,}5$. Dann $\\Phi\\left(\\frac{[[o.x]] - \\mu}{\\sigma}\\right) = [[o.F]]$ nach $\\sigma$ lösen.',
     '$\\frac{\\mu - [[o.x]]}{\\sigma} \\approx [[o.z]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Kosmetikartikel a)
V = []
for mu, s, c in grid([75, 50, 100, 30, 125, 60], [1.5, 1, 2, 0.8, 2.5], [0.8, 0.9, 0.95, 0.85], n=80):
    z, z1 = zq((1 + c) / 2), zq(c)
    iv = lambda a, b: f'$\\lbrack {r(a, 2)}\\,\\text{{ml}};\\ {r(b, 2)}\\,\\text{{ml}} \\rbrack$'
    if far([z, z1, c], 0.05):
        addmc(V, [iv(mu - z * s, mu + z * s), iv(mu - z1 * s, mu + z1 * s), iv(mu - c * s, mu + c * s), iv(mu - z * s / 2, mu + z * s / 2)], mu=mu, s=dm(s), cp=r(100 * c, 0), z=r(z, 4))
G.mc('parfum-fuellvolumen-symmetrisches-intervall', ref('Kosmetikartikel', 'a'), 'Kosmetikartikel', 2, 2, TAGS + ['symmetrisches-intervall', 'verteilungsfunktion'], V, 49, 'Kosmetikartikel', CB,
     '''Das Füllvolumen von Parfumfläschchen ist annähernd normalverteilt mit der Standardabweichung $\\sigma = [[o.s]]$ ml. Für die zugehörige Verteilungsfunktion $F$ gilt $F([[o.mu]]) = 0{,}5$.

Kreuzen Sie dasjenige um $\\mu$ symmetrische Intervall an, in dem das Füllvolumen eines zufällig ausgewählten Fläschchens mit einer Wahrscheinlichkeit von $[[o.cp]]\\,\\%$ liegt.''',
     '$\\mu = [[o.mu]]$ ml, weil $F(\\mu) = 0{,}5$. Intervall $\\mu \\pm z \\cdot \\sigma$ mit $\\Phi(z) = \\frac{1 + [[o.cp]]\\,\\%}{2}$.',
     '$z \\approx [[o.z]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Sauna c)
V = []
for mu, s, k in grid([14, 12, 10, 15, 18, 9], [2, 1.5, 1, 2.5, 3], [1, 2, 0.5, 1.5], n=120):
    v = 1 - Phi(k)
    g2 = [v, Phi(k), 1 - Phi(k / 2)]
    if far(g2, 0.05):
        addgap(V, [f'${dm(s)}$ min', f'${dm(2 * s)}$ min', f'${dm(mu + s)}$ min'], [pc(x) for x in g2], mu=dm(mu), w1=dm(mu - s), w2=dm(mu + s), b=dm(mu + k * s))
G.gap('saunagaeste-sigma-aus-wendestellen', ref('Sauna', 'c'), 'Sauna', 1, 3, TAGS + ['dichtefunktion', 'wendepunkt'], V, 50, 'Sauna', CB,
      f'''Die Aufenthaltsdauer der Saunagäste ist annähernd normalverteilt. Der Graph der zugehörigen Dichtefunktion hat seinen Hochpunkt bei $[[o.mu]]$ min und Wendestellen bei $[[o.w1]]$ min und $[[o.w2]]$ min.

{GAPTXT}

Die Standardabweichung beträgt **(1)**; die Wahrscheinlichkeit, dass ein zufällig ausgewählter Saunagast länger als $[[o.b]]$ min bleibt, beträgt **(2)**.''',
      'Die Wendestellen der Dichte liegen bei $\\mu \\pm \\sigma$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Blumentopf b)
V = []
for mu, d, p in grid([150, 120, 200, 80, 60], [1, 2, 1.5, 0.5, 3], [0.923, 0.9, 0.95, 0.85, 0.977], n=100):
    z = zq(p)
    vals = [d / z, d * z, d / zq((1 + p) / 2), d / p]
    if far(vals, 0.05):
        addmc(V, [num(v, 3, 'cm') for v in vals], mu=mu, b=dm(mu + d), pp=dm(round(100 * p, 1)), z=r(z, 4))
G.mc('kletterstangen-laenge-sigma', ref('Blumentopf', 'b'), 'Blumentopf', 2, 3, TAGS + ['standardabweichung', 'umkehraufgabe'], V, 51, 'Blumentopf', CB,
     '''Die Länge von Stangen für Kletterpflanzen ist annähernd normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ cm. Es ist bekannt, dass $[[o.pp]]\\,\\%$ dieser Stangen eine Länge von höchstens $[[o.b]]$ cm haben.

Kreuzen Sie die zugehörige Standardabweichung an.''',
     '$\\Phi\\left(\\frac{[[o.b]] - [[o.mu]]}{\\sigma}\\right) = [[o.pp]]\\,\\%$ (einseitig!).',
     '$\\frac{[[o.b]] - [[o.mu]]}{\\sigma} \\approx [[o.z]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Ausstellungshalle e)
normprob('dachziegel-breite-zwischen', 'Ausstellungshalle', 53, 'e', 'Ausstellungshalle',
         [(mu, s, mu - da, mu + db, {}) for mu in [215, 200, 250, 180] for s in [2, 1.5, 2.5, 3] for da, db in [(3, 2), (2, 4), (4, 1), (1, 3)]], 'bw',
         'Die Breite bestimmter Dachziegel ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ mm und $\\sigma = [[o.s]]$ mm.',
         'Kreuzen Sie die Wahrscheinlichkeit an, dass ein zufällig ausgewählter Dachziegel eine Breite von mindestens $[[o.a]]$ mm und höchstens $[[o.b]]$ mm hat.',
         ['intervall'], '$P([[o.a]] \\le X \\le [[o.b]]) = F([[o.b]]) - F([[o.a]])$.')

# ---------------------------------------------------------------- Hängematten c)
V = []
for L, s, p in grid([1000, 800, 1200, 1500, 600], [50, 40, 60, 30, 80], [0.001, 0.002, 0.005, 0.01], n=100):
    z = -zq(p)
    vals = [L + z * s, L - z * s, L - zq(min(10 * p, 0.2)) * s, L + s * -zq(p / 2)]
    if dist3(vals, 1) and far([z * s, -zq(min(10 * p, 0.2)) * s, -zq(p / 2) * s], 0.05):
        addmc(V, [f'$\\mu_{{\\text{{neu}}}} \\approx {r(v, 1)}$ N' for v in vals], L=th(L), s=s, pm=dm(round(1000 * p, 1)), z=r(z, 4))
G.mc('seile-belastbarkeit-neuer-erwartungswert', ref('Hängematten', 'c'), 'Hängematten', 2, 3, TAGS + ['erwartungswert', 'umkehraufgabe'], V, 53, 'Hängematten', CB,
     '''Die Belastbarkeit von Seilen ist annähernd normalverteilt. Bei gleichbleibender Standardabweichung $\\sigma = [[o.s]]$ N soll die Maschine auf einen neuen Erwartungswert $\\mu_{\\text{neu}}$ eingestellt werden, sodass nur bei $[[o.pm]]$ Promille der Seile die Belastbarkeit weniger als $[[o.L]]$ N beträgt.

Kreuzen Sie den zutreffenden Wert von $\\mu_{\\text{neu}}$ an.''',
     '$\\Phi\\left(\\frac{[[o.L]] - \\mu_{\\text{neu}}}{[[o.s]]}\\right) = \\frac{[[o.pm]]}{1000}$; der Erwartungswert muss deutlich über $[[o.L]]$ N liegen.',
     '$\\mu_{\\text{neu}} = [[o.L]] + [[o.z]] \\cdot [[o.s]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Qualitätstest bei Objektiven (1) c)
V = []
for mu, d, p in grid([1950, 1800, 2100, 1500, 2400], [50, 40, 60, 30, 80], [0.977, 0.95, 0.9, 0.99, 0.975], n=100):
    z = zq(p)
    g1 = [d / z, d * z, d / zq((1 + p) / 2)]
    if far(g1, 0.05):
        addgap(V, [num(v, 2, 'LP/BH') for v in g1], ['breiter und niedriger', 'schmäler und höher', 'breiter und gleich hoch'], mu=th(mu), a=th(mu - d), pp=dm(round(100 * p, 1)))
G.gap('objektive-sigma-und-dichtevergleich', ref('Qualitätstest bei Objektiven (1)', 'c'), 'Qualitätstest bei Objektiven (1)', 2, 3, TAGS + ['standardabweichung', 'dichtefunktion', 'umkehraufgabe'], V, 54, 'Qualitätstest bei Objektiven', CB,
      f'''Die Anzahl der Linienpaare pro Bildhöhe (LP/BH) eines Objektiv-Typs ist annähernd normalverteilt; die Hersteller $A$, $B$ und $C$ produzieren jeweils mit $\\mu = [[o.mu]]$ LP/BH und den Standardabweichungen $\\sigma_A < \\sigma_B$ bzw. $\\sigma_C$. Die Wahrscheinlichkeit, dass ein Objektiv von $C$ mindestens $[[o.a]]$ LP/BH darstellen kann, beträgt $[[o.pp]]\\,\\%$.

{GAPTXT}

Es gilt $\\sigma_C \\approx$ **(1)**; der Graph der Dichtefunktion von $B$ ist im Vergleich zu jenem von $A$ **(2)**.''',
      '$P(X \\ge [[o.a]]) = 1 - \\Phi\\left(\\frac{[[o.a]] - \\mu}{\\sigma_C}\\right)$. Größeres $\\sigma$ bei gleicher Gesamtfläche $1$: breiter und flacher.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Schokoriegel b)
V = []
for mu, s, q in grid([48, 50, 45, 60, 35], [1.3, 1.5, 1, 2, 1.2], [0.2, 0.1, 0.25, 0.15, 0.05], n=120):
    z = zq(1 - q)
    g2 = [mu + z * s, mu - z * s, mu + (1 - q) * s]
    if dist3(g2, 2):
        addgap(V, [f'${dm(round(mu + s, 2))}$ g', f'${dm(round(mu + 2 * s, 2))}$ g', f'${dm(round(mu + s / 2, 2))}$ g'], [num(v, 2, 'g') for v in g2], mu=dm(mu), s=dm(s), qp=r(100 * q, 0))
G.gap('schokoriegel-wendestelle-schwerste', ref('Schokoriegel', 'b'), 'Schokoriegel', 2, 3, TAGS + ['wendepunkt', 'quantil'], V, 55, 'Schokoriegel', CB,
      f'''Die Masse bestimmter Schokoriegel ist annähernd normalverteilt mit dem Erwartungswert $[[o.mu]]$ g und der Standardabweichung $[[o.s]]$ g.

{GAPTXT}

Die rechte Wendestelle der Dichtefunktion liegt bei **(1)**; ein Schokoriegel, der zu den schwersten $[[o.qp]]\\,\\%$ zählt, hat mindestens die Masse **(2)**.''',
      'Wendestellen bei $\\mu \\pm \\sigma$. Für die schwersten $[[o.qp]]\\,\\%$: $P(X \\le x) = 1 - [[o.qp]]\\,\\%$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Grafikkarte a)
V = []
for mu, s, p in grid([90, 60, 120, 144, 75], [10, 8, 12, 15, 6], [0.001, 0.01, 0.005], n=60):
    g2 = [mu + zq(p) * s, mu + zq(min(10 * p, 0.1)) * s, mu - zq(p) * s]
    if dist3(g2, 1) and mu + zq(p) * s > 0:
        addgap(V, [f'${s}$ FPS', f'${2 * s}$ FPS', f'${mu - s}$ FPS'], [num(v, 1, 'FPS') for v in g2], mu=mu, w=mu - s, pp=dm(round(100 * p, 1)))
G.gap('grafikkarte-fps-low-quantil', ref('Grafikkarte', 'a'), 'Grafikkarte', 2, 3, TAGS + ['wendepunkt', 'quantil'], V, 58, 'Grafikkarte', CB,
      f'''Die Bildfrequenz (in FPS) einer Grafikkarte bei einer bestimmten Anwendung ist normalverteilt. Der Graph der Dichtefunktion hat seinen Hochpunkt bei $[[o.mu]]$ FPS und einen Wendepunkt bei $[[o.w]]$ FPS. Das sogenannte „$[[o.pp]]\\,\\%$ low“ ist jene Bildfrequenz, die in $[[o.pp]]\\,\\%$ der Fälle unterschritten wird.

{GAPTXT}

Die Standardabweichung beträgt **(1)**, das „$[[o.pp]]\\,\\%$ low“ beträgt **(2)**.''',
      'Abstand zwischen Hochpunkt und Wendepunkt ist $\\sigma$. Gesucht $x$ mit $P(X < x) = [[o.pp]]\\,\\%$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Mehl c)
V = []
for L, s, p in grid([500, 1000, 250, 750, 2000], [4, 5, 3, 6, 8], [0.01, 0.02, 0.05, 0.005], n=60):
    z = -zq(p)
    g1 = [L + z * s, L - z * s, L + z / s]
    if dist3(g1, 1):
        addgap(V, [num(v, 1, 'g') for v in g1], ['nicht verschoben und der Graph wird breiter und niedriger', 'nicht verschoben und der Graph wird breiter und bleibt gleich hoch', 'nach rechts verschoben und der Graph wird breiter und höher'],
               L=th(L), s=s, pp=r(100 * p, 1), z=r(z, 4))
G.gap('mehlpackung-erwartungswert-sigma-aenderung', ref('Mehl', 'c'), 'Mehl', 2, 3, TAGS + ['erwartungswert', 'dichtefunktion', 'umkehraufgabe'], V, 59, 'Mehl', CB,
      f'''Die Masse einer Mehlpackung wird durch die normalverteilte Zufallsvariable $X$ mit der Standardabweichung $\\sigma = [[o.s]]$ g modelliert. Die Masse von $[[o.pp]]\\,\\%$ aller Packungen beträgt höchstens $[[o.L]]$ g. Einige Jahre später hat sich die Standardabweichung vergrößert, der Erwartungswert ist gleich geblieben.

{GAPTXT}

Der Erwartungswert beträgt **(1)**; durch die Änderung wird die Maximumstelle der Dichtefunktion **(2)**.''',
      '$\\Phi\\left(\\frac{[[o.L]] - \\mu}{[[o.s]]}\\right) = [[o.pp]]\\,\\%$. Die Fläche unter der Dichte bleibt $1$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Liegestuhl c)
V = []
for L, s, q in grid([122.1, 118.4, 125.6, 130.2, 115.5], [0.2, 0.3, 0.25, 0.4, 0.15], [0.3, 0.2, 0.1, 0.4, 0.25], n=100):
    z = zq(1 - q)
    vals = [L - z * s, L + z * s, L - s * zq(1 - q / 2), L - q * s]
    if dist3(vals, 3):
        addmc(V, [f'$\\mu_2 \\approx {r(v, 3)}$ cm' for v in vals], L=dm(L), s=dm(s), qp=r(100 * q, 0), z=r(z, 4))
G.mc('stoffbahn-laenge-erwartungswert', ref('Liegestuhl', 'c'), 'Liegestuhl', 2, 3, TAGS + ['erwartungswert', 'umkehraufgabe'], V, 60, 'Liegestuhl', CB,
     '''Die Länge einer maschinell geschnittenen Stoffbahn wird durch die normalverteilte Zufallsvariable $X$ mit der Standardabweichung $\\sigma_2 = [[o.s]]$ cm modelliert. Die Wahrscheinlichkeit, dass eine Stoffbahn mindestens $[[o.L]]$ cm lang ist, beträgt $[[o.qp]]\\,\\%$.

Kreuzen Sie den zugehörigen Erwartungswert $\\mu_2$ an.''',
     'Weil nur $[[o.qp]]\\,\\%$ mindestens $[[o.L]]$ cm lang sind, liegt $\\mu_2$ links von $[[o.L]]$: $P(X \\le [[o.L]]) = 1 - [[o.qp]]\\,\\%$.',
     '$\\mu_2 = [[o.L]] - [[o.z]] \\cdot [[o.s]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Fahrzeiten (1) a)
V = []
for mu, d1, d2 in grid([40, 35, 45, 30, 50, 25], [5, 3, 2, 4], [10, 8, 6, 12], n=100):
    I = lambda a, b: f'$P(E) = \\int_{{{a}}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$'
    addmc(V, [I(mu + d1, mu + d2), I(d1, d2), I(mu - d1, mu + d2), I(mu + d1, '\\infty')], mu=mu, d1=d1, d2=d2)
G.mc('fahrzeit-ereignis-integralgrenzen', ref('Fahrzeiten (1)', 'a'), 'Fahrzeiten (1)', 1, 2, TAGS + ['dichtefunktion', 'integral'], V, 62, 'Fahrzeiten', CB,
     '''Die normalverteilte Zufallsvariable $X$ beschreibt die Fahrzeit von Sophie in min, mit dem Erwartungswert $\\mu = [[o.mu]]$ min und der Dichtefunktion $f$. Betrachtet wird das Ereignis

$E$ … Sophies Fahrzeit ist um mindestens $[[o.d1]]$ min länger als $\\mu$ und um höchstens $[[o.d2]]$ min länger als $\\mu$.

Kreuzen Sie die zutreffende Formel an.''',
     'Übersetzen: $\\mu + [[o.d1]] \\le X \\le \\mu + [[o.d2]]$.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Kaffeegetränke a)
V = []
for mu, hw, c in grid([510, 500, 480, 450, 520, 600], [80, 60, 40, 50, 100], [0.7, 0.8, 0.9, 0.6], n=100):
    z = zq((1 + c) / 2)
    g2 = [hw / z, hw / zq(c), hw * z]
    if far(g2, 0.05):
        addgap(V, [f'${mu}$ mg/L', f'${hw}$ mg/L', f'${mu - hw // 2}$ mg/L'], [num(v, 2, 'mg/L') for v in g2], a=mu - hw, b=mu + hw, cp=r(100 * c, 0))
G.gap('koffeingehalt-streubereich-sigma', ref('Kaffeegetränke', 'a'), 'Kaffeegetränke', 2, 3, TAGS + ['symmetrisches-intervall', 'standardabweichung', 'umkehraufgabe'], V, 62, 'Kaffeegetränke', CB,
      f'''Der Koffeingehalt eines Kaffeegetränks ist annähernd normalverteilt. Der um den Erwartungswert $\\mu$ symmetrische $[[o.cp]]$-%-Zufallsstreubereich beträgt $\\lbrack [[o.a]]\\,\\text{{mg/L}};\\ [[o.b]]\\,\\text{{mg/L}} \\rbrack$.

{GAPTXT}

Der Erwartungswert beträgt **(1)**, die Standardabweichung **(2)**.''',
      '$\\mu$ ist die Mitte des Streubereichs. Halbe Breite $= z \\cdot \\sigma$ mit $\\Phi(z) = \\frac{1 + [[o.cp]]\\,\\%}{2}$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Baumstammwerfen c) (Boxplot-Teil)
V = []
for mx, sp, med, q1, q3 in [(16, 12, 9, 6, 10), (18, 14, 10, 7, 12), (15, 10, 8, 6, 11), (20, 15, 12, 9, 14), (14, 11, 7, 5, 9), (17, 13, 11, 8, 13), (19, 12, 13, 10, 15), (13, 9, 8, 6, 10), (22, 16, 14, 10, 17), (12, 8, 7, 5, 8), (21, 13, 15, 12, 17), (25, 18, 16, 12, 19)]:
    for ask in range(3):
        mn = mx - sp
        g1 = [f'${mn}$', f'${sp}$', f'${mx - med}$']
        g2 = [[f'${q3 - q1}$', f'${mx - q3}$', f'${q3 - med}$'], [f'${mx - q3}$', f'${q3 - q1}$', f'${mx - med}$'], ['$50\\,\\%$', '$25\\,\\%$', '$75\\,\\%$']][ask]
        addgap(V, g1, g2, mx=mx, sp=sp, med=med, q1=q1, q3=q3, Q=['den Interquartilsabstand', 'die Länge des rechten Whiskers (vom 3. Quartil bis zum Maximum)', 'den Anteil der Personen, deren Anzahl zwischen dem 1. und dem 3. Quartil liegt'][ask])
CBS = ['A5 5.2']
G.gap('baumstammwerfen-boxplot-kennzahlen', ref('Baumstammwerfen', 'c'), 'Baumstammwerfen', 1, 2, ['statistik', 'boxplot', 'quartile'], V, 63, 'Baumstammwerfen', CBS,
      f'''Bei einem Wettbewerb im Baumstammwerfen werden die Anzahlen der von den teilnehmenden Personen geworfenen Baumstämme in einem Boxplot dargestellt. Bekannt sind: Maximum $[[o.mx]]$, Spannweite $[[o.sp]]$, Median $[[o.med]]$, 1. Quartil $[[o.q1]]$, 3. Quartil $[[o.q3]]$.

{GAPTXT}

Das Minimum beträgt **(1)**; für [[o.Q]] gilt **(2)**.''',
      'Spannweite $=$ Maximum $-$ Minimum; Interquartilsabstand $= q_3 - q_1$; zwischen $q_1$ und $q_3$ liegt die mittlere Hälfte der Werte.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Zirkus c)
V = []
for mu, s, d in grid([120, 90, 150, 100, 135], [5, 4, 6, 8], [5, 3, 8, -4, -5, 2], n=100):
    b = mu + d
    if d > 0:
        t = [f'$0{{,}}5 + \\int_{{{mu}}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$', f'$\\int_{{-\\infty}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$', f'$F({b})$', f'$1 - \\int_{{{b}}}^{{\\infty}} f(x)\\,\\mathrm{{d}}x$']
    else:
        t = [f'$0{{,}}5 - \\int_{{{b}}}^{{{mu}}} f(x)\\,\\mathrm{{d}}x$', f'$\\int_{{-\\infty}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$', f'$F({b})$', f'$1 - \\int_{{{b}}}^{{\\infty}} f(x)\\,\\mathrm{{d}}x$']
    R.shuffle(t)
    V.append({'mu': mu, 's': s, 'b': b, 'A': f'$1 - F({b})$', 'B': t[0], 'C': t[1], 'D': t[2], 'E': t[3]})
G.mc('zirkusvorstellung-darstellung-nicht', ref('Zirkus', 'c'), 'Zirkus', 2, 2, TAGS + ['verteilungsfunktion', 'dichtefunktion', 'integral'], V, 64, 'Zirkus', CB,
     '''Die Dauer von Zirkusvorstellungen ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ min und $\\sigma = [[o.s]]$ min; $f$ ist die Dichtefunktion, $F$ die Verteilungsfunktion. Betrachtet wird die Wahrscheinlichkeit, dass eine zufällig ausgewählte Vorstellung höchstens $[[o.b]]$ min dauert.

Kreuzen Sie diejenige Darstellung an, die **nicht** dieser Wahrscheinlichkeit entspricht.''',
     '$P(X \\le [[o.b]]) = F([[o.b]])$ ist die Fläche links von $[[o.b]]$; links von $\\mu$ liegt genau die Hälfte.',
     'Nicht zutreffend: [[o.A]] (das ist $P(X > [[o.b]])$).', calc=False, keys='ABCDE')

# ---------------------------------------------------------------- Obsthändler c)
V = []
for mu, d, F, (c, p) in grid([16, 20, 12, 25, 30], [2, 3, 1.5, 4], [0.2, 0.1, 0.3, 0.25], [(2, 5), (3, 5), (1, 4), (3, 8), (2, 7)], n=150):
    s = d / -zq(F)
    q = mu + zq((p - c) / p) * s
    g1, g2 = [s, d * -zq(F), d / F], [q, mu - zq((p - c) / p) * s, mu + (p - c) / p * s]
    if far(g1, 0.05) and dist3(g2, 2) and abs((p - c) / p - 0.5) > 0.05:
        addgap(V, [num(v, 2, 'ME') for v in g1], [num(v, 2, 'ME') for v in g2], mu=mu, x=dm(mu - d), F=dm(F), c=c, p=p)
G.gap('obst-nachfrage-zeitungsjungen-modell', ref('Obsthändler', 'c'), 'Obsthändler', 3, 4, TAGS + ['verteilungsfunktion', 'quantil', 'standardabweichung'], V, 66, 'Obsthändler', CB,
      f'''Die tägliche Nachfrage $X$ (in ME) nach einer Obstsorte ist annähernd normalverteilt. Aus dem Graphen der Verteilungsfunktion liest man ab: $\\mu = [[o.mu]]$ ME und $P(X \\le [[o.x]]) \\approx [[o.F]]$. Nach dem *Zeitungsjungen-Modell* ist die Bestandsmenge $q$ optimal, wenn $P(X \\le q) = \\frac{{p - c}}{{p}}$ gilt ($c$ … Einkaufspreis, $p$ … Verkaufspreis in GE/ME). Es sei $c = [[o.c]]$ und $p = [[o.p]]$.

{GAPTXT}

Die Standardabweichung beträgt **(1)**, die optimale Bestandsmenge **(2)**.''',
      '$\\Phi\\left(\\frac{[[o.x]] - [[o.mu]]}{\\sigma}\\right) = [[o.F]]$ liefert $\\sigma$. Danach $P(X \\le q) = \\frac{[[o.p]] - [[o.c]]}{[[o.p]]}$ nach $q$ lösen.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Durchmesser einer Stahlwelle b)
V = []
for L, s, p in grid([9.97, 19.95, 4.98, 14.96, 24.94], [0.02, 0.01, 0.015, 0.025], [0.001, 0.002, 0.005, 0.01], n=100):
    z = -zq(p)
    vals = [L + z * s, L - z * s, L + s * -zq(p / 2), L + z * s * s]
    if dist3(vals, 4):
        addmc(V, [f'$\\mu \\approx {r(v, 4)}$ mm' for v in vals], L=dm(L), s=dm(s), pp=dm(round(100 * p, 1)), z=r(z, 4))
G.mc('stahlwelle-durchmesser-erwartungswert', ref('Durchmesser einer Stahlwelle', 'b'), 'Durchmesser einer Stahlwelle', 2, 3, TAGS + ['erwartungswert', 'umkehraufgabe'], V, 69, 'Durchmesser einer Stahlwelle', CB,
     '''Bei einer Maschine sind die Durchmesser der hergestellten Stahlwellen annähernd normalverteilt mit der Standardabweichung $\\sigma = [[o.s]]$ mm. Ein Durchmesser von $[[o.L]]$ mm wird von $[[o.pp]]\\,\\%$ der Stahlwellen unterschritten.

Kreuzen Sie den zugehörigen Erwartungswert $\\mu$ an.''',
     '$\\Phi\\left(\\frac{[[o.L]] - \\mu}{[[o.s]]}\\right) = [[o.pp]]\\,\\%$; $\\mu$ liegt rechts von $[[o.L]]$.',
     '$\\mu = [[o.L]] + [[o.z]] \\cdot [[o.s]]$: [[o.A]]', calc=True)
