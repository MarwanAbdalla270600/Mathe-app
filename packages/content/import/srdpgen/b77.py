"""SRDP Normalverteilung, S. 24–45 (restliche Einträge)."""
import sys, math, pathlib, itertools, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'mathago'))
from mcommon import r, distinct, addmc, addgap, add2, th, GAPTXT, dm
from common import Gen

S = 'Wahrscheinlichkeit&Statistik/Normalverteilung'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=7701)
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


# ---------------------------------------------------------------- Nähmaschine (S. 24): Zuordnung Intervall → Wahrscheinlichkeit
INT = [(-2, None), (None, 1), (-1, 1), (-2, 2), (None, -1), (2, None), (0, 1), (-1, 2), (None, 2), (-1, None), (0, 2), (1, None), (-2, 1), (None, 0)]


def ival(lo, hi):
    return (Phi(hi) if hi is not None else 1) - (Phi(lo) if lo is not None else 0)


def idesc(lo, hi, mu, s, unit='Stunden'):
    f = lambda k: th(mu + k * s)
    if lo is None:
        return f'höchstens ${f(hi)}$ {unit}'
    if hi is None:
        return f'mindestens ${f(lo)}$ {unit}'
    return f'zwischen ${f(lo)}$ und ${f(hi)}$ {unit}'


V = []
for (mu, s), i, j in grid([(800, 50), (1200, 80), (600, 40), (1500, 100), (900, 60), (1000, 75), (750, 25)], range(len(INT)), range(len(INT)), n=600):
    if i == j:
        continue
    v1, v2 = ival(*INT[i]), ival(*INT[j])
    others = [ival(*x) for k, x in enumerate(INT) if k not in (i, j)]
    R.shuffle(others)
    picks = [v1, v2]
    for o in others:
        if all(abs(round(o, 2) - round(p, 2)) >= 0.02 for p in picks):
            picks.append(o)
        if len(picks) == 4:
            break
    if len(picks) < 4 or abs(round(v1, 2) - round(v2, 2)) < 0.02:
        continue
    V.append({'mu': th(mu), 's': dm(s), 'l1': 'Die Lebensdauer beträgt ' + idesc(*INT[i], mu, s) + '.', 'l2': 'Die Lebensdauer beträgt ' + idesc(*INT[j], mu, s) + '.',
              **{f'r{k + 1}': f'$\\approx {dm(round(p, 3))}$' for k, p in enumerate(picks)}})
    if len(V) >= 60:
        break
G.match('naehnadel-lebensdauer-sigma-regeln', ref('Nähmaschine', 'a'), 'Nähmaschine', 2, 3, TAGS + ['sigma-regeln'], V, 24, 'Nähmaschine', CB,
        '''Die Lebensdauer eines bestimmten Nähnadeltyps ist normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ Stunden und der Standardabweichung $\\sigma = [[o.s]]$ Stunden.

Ordnen Sie den beiden Ereignissen jeweils die zutreffende Wahrscheinlichkeit zu.''',
        'Die Grenzen als $\\mu \\pm k \\cdot \\sigma$ schreiben: $P(\\mu - \\sigma \\le X \\le \\mu + \\sigma) \\approx 0{,}683$, $P(\\mu - 2\\sigma \\le X \\le \\mu + 2\\sigma) \\approx 0{,}954$, Symmetrie um $\\mu$ nutzen.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]', nl=2, nr=4)

# ---------------------------------------------------------------- Nähmaschine (S. 41): σ-Regeln ohne Technologie (1 aus 4)
V = []
for (mu, s), i in grid([(800, 50), (1200, 80), (600, 40), (1500, 100), (900, 60), (1000, 75), (750, 25), (2000, 150)], range(len(INT)), n=200):
    v = ival(*INT[i])
    others = sorted({round(ival(*x), 3) for x in INT} - {round(v, 3)}, key=lambda o: R.random())
    opts = [round(v, 3)] + [o for o in others if abs(o - v) > 0.03 and abs(o + v - 1) > 0.001][:3]
    if len(opts) == 4 and far(opts, 0.03):
        addmc(V, [f'$\\approx {dm(o)}$' for o in opts], mu=th(mu), s=dm(s), E='Die Lebensdauer einer zufällig ausgewählten Nähnadel beträgt ' + idesc(*INT[i], mu, s) + '.')
G.mc('naehnadel-wahrscheinlichkeit-ohne-technologie', ref('Nähmaschine', 'd'), 'Nähmaschine', 1, 2, TAGS + ['sigma-regeln'], V, 41, 'Nähmaschine', CB,
     '''Die Lebensdauer eines bestimmten Nähnadeltyps ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ Stunden und $\\sigma = [[o.s]]$ Stunden. Betrachtet wird das Ereignis:

[[o.E]]

Kreuzen Sie die zutreffende Wahrscheinlichkeit an (die Grenzen sind ganzzahlige Vielfache von $\\sigma$ vom Erwartungswert entfernt).''',
     'Für die Standardnormalverteilung gilt $\\Phi(1) \\approx 0{,}841$ und $\\Phi(2) \\approx 0{,}977$; außerdem $\\Phi(-z) = 1 - \\Phi(z)$.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Stricktuch c)
V = []
for mu, s, c in grid([150, 120, 200, 180, 160, 135, 240], [3, 2, 4, 2.5, 5], [0.9, 0.95, 0.99, 0.8], n=60):
    z, z1 = zq((1 + c) / 2), zq(c)
    iv = lambda a, b: f'$[{r(a, 2)}\\,\\text{{m}};\\ {r(b, 2)}\\,\\text{{m}}]$'
    addmc(V, [iv(mu - z * s, mu + z * s), iv(mu - z1 * s, mu + z1 * s), iv(mu - c * s, mu + c * s), iv(mu, mu + z * s)], mu=mu, s=dm(s), cp=r(100 * c, 0), z=r(z, 4))
G.mc('wollknaeuel-symmetrisches-intervall', ref('Stricktuch', 'c'), 'Stricktuch', 1, 2, TAGS + ['symmetrisches-intervall'], V, 26, 'Stricktuch', CB,
     '''Die Gesamtlänge $X$ des Wollfadens eines Knäuels ist normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ m und der Standardabweichung $\\sigma = [[o.s]]$ m.

Kreuzen Sie dasjenige um den Erwartungswert symmetrische Intervall an, in dem die Gesamtlänge eines Knäuels mit einer Wahrscheinlichkeit von $[[o.cp]]\\,\\%$ liegt.''',
     'Außerhalb des Intervalls liegen links und rechts je die Hälfte des Rests. Also $\\Phi(z) = \\frac{1 + [[o.cp]]\\,\\%}{2}$.',
     '$z \\approx [[o.z]]$, Intervall $\\mu \\pm z \\cdot \\sigma$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Waschmaschinen c)
V = []
for mu, (da, db), c in grid([50, 60, 45, 80, 40, 70], [(10, 5), (8, 4), (5, 10), (6, 3), (12, 6), (4, 8)], [0.8, 0.75, 0.7, 0.85], n=100):
    lo, hi = 0.01, 100
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if Phi(db / m) - Phi(-da / m) > c else (lo, m)
    sg = (lo + hi) / 2
    z = zq((1 + c) / 2)
    vals = [sg, (da + db) / 2 / z, db / z, da / z]
    if far(vals, 0.04):
        addmc(V, [num(v, 2, 'L') for v in vals], mu=mu, a=mu - da, b=mu + db, cp=r(100 * c, 0))
G.mc('waschmaschine-wasserverbrauch-sigma', ref('Waschmaschinen', 'c'), 'Waschmaschinen', 2, 3, TAGS + ['standardabweichung', 'umkehraufgabe'], V, 26, 'Waschmaschinen', CB,
     '''Der Wasserverbrauch pro Waschgang einer Waschmaschine ist normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ L und der Standardabweichung $\\sigma$. Die Wahrscheinlichkeit, dass pro Waschgang zwischen $[[o.a]]$ L und $[[o.b]]$ L verbraucht werden, beträgt $[[o.cp]]\\,\\%$.

Kreuzen Sie den zutreffenden Wert von $\\sigma$ an.''',
     'Das Intervall liegt nicht symmetrisch um $\\mu$. Die Gleichung $P([[o.a]] \\le X \\le [[o.b]]) = [[o.cp]]\\,\\%$ wird mit Technologie nach $\\sigma$ gelöst.',
     'Lösung der Gleichung: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Sauna (1) c)
V = []
for mu, s, wrong in grid([10, 12, 15, 8, 20, 9, 14], [1, 2, 1.5, 0.5], range(4), n=100):
    a, b = mu - s, mu + s
    true = [f'Der Erwartungswert beträgt ${dm(mu)}$ min.', f'Die Standardabweichung beträgt ${dm(s)}$ min.',
            f'$P({dm(mu - 2 * s)} \\le X \\le {dm(mu + 2 * s)}) \\approx 0{{,}}95$', f'$P({dm(mu - 3 * s)} \\le X \\le {dm(mu - 2 * s)}) = P({dm(mu + 2 * s)} \\le X \\le {dm(mu + 3 * s)})$',
            f'$P(X \\le {dm(b)}) \\approx 0{{,}}84$']
    false = [f'Die Standardabweichung beträgt ${dm(2 * s)}$ min.', f'$P(X \\le {dm(b)}) \\approx 0{{,}}68$',
             f'$P({dm(mu - 2 * s)} \\le X \\le {dm(mu + 2 * s)}) \\approx 0{{,}}68$', f'$P({dm(mu - 3 * s)} \\le X \\le {dm(mu - 2 * s)}) = P({dm(mu + s)} \\le X \\le {dm(mu + 2 * s)})$'][wrong]
    drop = [1, 4, 2, 3][wrong]
    keep = [t for k, t in enumerate(true) if k != drop]
    R.shuffle(keep)
    V.append({'a': dm(a), 'b': dm(b), 'A': false, 'B': keep[0], 'C': keep[1], 'D': keep[2], 'E': keep[3]})
G.mc('sauna-aufenthalt-nicht-zutreffend', ref('Sauna (1)', 'c'), 'Sauna (1)', 2, 3, TAGS + ['sigma-regeln', 'symmetrie'], V, 26, 'Sauna (1)', CB,
     '''Die Dauer des Aufenthalts in einer Sauna wird durch die normalverteilte Zufallsvariable $X$ (in min) modelliert. Es gilt:

$\\lbrack \\mu - \\sigma;\\ \\mu + \\sigma \\rbrack = \\lbrack [[o.a]]\\,\\text{min};\\ [[o.b]]\\,\\text{min} \\rbrack$

Kreuzen Sie die **nicht** zutreffende Aussage an.''',
     '$\\mu$ ist die Mitte, $\\sigma$ die halbe Breite des Intervalls. $P(X \\le \\mu + \\sigma) \\approx 0{,}84$, $P(\\mu - 2\\sigma \\le X \\le \\mu + 2\\sigma) \\approx 0{,}95$, Dichte symmetrisch um $\\mu$.',
     'Nicht zutreffend: [[o.A]]', calc=False, keys='ABCDE')

# ---------------------------------------------------------------- Fruchtgetränke und Fruchtmus b)
V = []
for mu, d, p in grid([128, 250, 500, 330, 1000, 200, 750], [3, 5, 8, 10, 4], [0.001, 0.002, 0.005, 0.003], n=80):
    z = -zq(p)
    vals = [d / z, d / -zq(p / 2), d * z, d / -zq(10 * p)]
    if far(vals, 0.04):
        addmc(V, [num(v, 3, 'g') for v in vals], mu=mu, a=mu - d, pm=dm(round(1000 * p, 1)), z=r(z, 4))
G.mc('fruchtgetraenk-fuellmenge-sigma-promille', ref('Fruchtgetränke und Fruchtmus', 'b'), 'Fruchtgetränke und Fruchtmus', 2, 3, TAGS + ['standardabweichung', 'umkehraufgabe'], V, 27, 'Fruchtgetränke', CB,
     '''Die Füllmenge einer Flasche wird durch die normalverteilte Zufallsvariable $X$ mit dem Erwartungswert $\\mu = [[o.mu]]$ g modelliert. Die Füllanlage wird so eingestellt, dass nur $[[o.pm]]$ Promille der Flaschen weniger als $[[o.a]]$ g Füllmenge haben.

Kreuzen Sie die zugehörige Standardabweichung $\\sigma$ an.''',
     '$[[o.pm]]\\,‰ = $ $\\frac{[[o.pm]]}{1000}$. Ansatz: $\\Phi\\left(\\frac{[[o.a]] - [[o.mu]]}{\\sigma}\\right) = \\frac{[[o.pm]]}{1000}$.',
     '$\\frac{[[o.mu]] - [[o.a]]}{\\sigma} \\approx [[o.z]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Marmelade (1) c)
normprob('marmelade-hoechstens-nennfuellmenge', 'Marmelade (1)', 27, 'c', 'Marmelade',
         [(mu, s, nn, None, {}) for mu in [251, 252, 501, 502, 253] for s in [0.6, 0.8, 1, 1.2, 0.5] for nn in [mu - 1, mu - 2] if (mu - nn) / s < 2.9], 'le',
         'Die Füllmenge eines Glases Marillenmarmelade ist normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ g und der Standardabweichung $\\sigma = [[o.s]]$ g. Die Nennfüllmenge beträgt $[[o.a]]$ g.',
         'Kreuzen Sie die Wahrscheinlichkeit an, dass ein zufällig ausgewähltes Glas höchstens die Nennfüllmenge enthält.',
         ['hoechstens'], '$P(X \\le [[o.a]]) = \\Phi\\left(\\frac{[[o.a]] - [[o.mu]]}{[[o.s]]}\\right)$.')

# ---------------------------------------------------------------- Schilf b)
V = []
for mu, d, q in grid([4.3, 3.8, 5.2, 6, 2.9, 4.8], [0.7, 0.5, 0.6, 0.9, 0.4], [0.25, 0.2, 0.1, 0.3], n=120):
    if mu - 2 * d <= 0:
        continue
    z = zq(1 - q)
    g2 = [d / z, d * z, d / zq(1 - q / 2)]
    if not far(g2, 0.05):
        continue
    frac = {0.25: 'Ein Viertel', 0.2: 'Ein Fünftel', 0.1: 'Ein Zehntel', 0.3: '$30\\,\\%$'}[q]
    addgap(V, [f'${dm(round(mu - d, 2))}$ cm', f'${dm(round(mu - 2 * d, 2))}$ cm', f'${dm(round(d, 2))}$ cm'], [num(v, 3, 'cm') for v in g2],
           mu=dm(mu), b=dm(round(mu + d, 2)), fr=frac, frl=frac[0].lower() + frac[1:] if not frac.startswith('$') else frac)
G.gap('schilfhalme-durchmesser-symmetrie-sigma', ref('Schilf', 'b'), 'Schilf', 2, 3, TAGS + ['symmetrie', 'standardabweichung', 'umkehraufgabe'], V, 27, 'Schilf', CB,
      f'''Der Durchmesser von Schilfhalmen ist annähernd normalverteilt mit dem Erwartungswert $[[o.mu]]$ cm. [[o.fr]] dieser Schilfhalme hat einen Durchmesser von mehr als $[[o.b]]$ cm.

{GAPTXT}

Aus Symmetriegründen hat [[o.frl]] der Schilfhalme einen Durchmesser von weniger als **(1)**; die zugehörige Standardabweichung beträgt **(2)**.''',
      'Die Dichte ist symmetrisch um $\\mu$: gleicher Abstand nach links. Für $\\sigma$: $P(X > [[o.b]]) = 1 - \\Phi\\left(\\frac{[[o.b]] - [[o.mu]]}{\\sigma}\\right)$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Werkzeugproduktion b)
V = []
for mu, d, c in grid([5, 10, 2.5, 20, 25, 8], [0.1, 0.2, 0.05, 0.3, 0.15], [0.9, 0.95, 0.8, 0.99], n=100):
    z = zq((1 + c) / 2)
    vals = [d / z, d / zq(c), d * z, 2 * d / z]
    if far(vals, 0.04):
        addmc(V, [num(v, 4, 'kg') for v in vals], mu=dm(mu), d=dm(d), cp=r(100 * c, 0), z=r(z, 4))
G.mc('rohstoffpackung-masse-sigma-abweichung', ref('Werkzeugproduktion', 'b'), 'Werkzeugproduktion', 2, 3, TAGS + ['standardabweichung', 'umkehraufgabe'], V, 29, 'Werkzeugproduktion', CB,
     '''Die Masse von Rohstoffpackungen ist annähernd normalverteilt mit einem Erwartungswert von $[[o.mu]]$ kg. Die Wahrscheinlichkeit, dass die Masse einer zufällig ausgewählten Packung um höchstens $[[o.d]]$ kg vom Erwartungswert abweicht, beträgt $[[o.cp]]\\,\\%$.

Kreuzen Sie die zugehörige Standardabweichung an.''',
     'Symmetrisches Intervall $[\\mu - [[o.d]];\\ \\mu + [[o.d]]]$ mit Wahrscheinlichkeit $[[o.cp]]\\,\\%$: $\\Phi\\left(\\frac{[[o.d]]}{\\sigma}\\right) = \\frac{1 + [[o.cp]]\\,\\%}{2}$.',
     '$\\frac{[[o.d]]}{\\sigma} \\approx [[o.z]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Werkzeuge d)
V = []
for n, (dev, devp) in grid([800, 1200, 1500, 2000, 950, 1100, 1800], [('Bohrmaschine', 'Bohrmaschinen'), ('Akkuschrauber', 'Akkuschrauber'), ('Stichsäge', 'Stichsägen'), ('Winkelschleifer', 'Winkelschleifer')], n=28):
    addgap(V, ['$F(n)$', '$1 - F(n)$', "$F'(n)$"], [f'länger als ${th(n)}$ Betriebsstunden hält', f'höchstens ${th(n)}$ Betriebsstunden hält', f'genau ${th(n)}$ Betriebsstunden hält'],
           n=th(n), dev=dev, devp=devp)
G.gap('lebensdauer-verteilungsfunktion-deuten', ref('Werkzeuge', 'd'), 'Werkzeuge', 1, 2, TAGS + ['verteilungsfunktion', 'dichtefunktion'], V, 30, 'Werkzeuge', CB,
      f'''Die Lebensdauer von [[o.devp]] eines bestimmten Modells (in Betriebsstunden) ist annähernd normalverteilt mit der Dichtefunktion $f$ und der Verteilungsfunktion $F$. Es sei $n = [[o.n]]$.

{GAPTXT}

Das Integral $\\int_{{-\\infty}}^{{n}} f(x)\\,\\mathrm{{d}}x$ ist gleich **(1)**; $1 - F(n)$ ist die Wahrscheinlichkeit, dass ein zufällig ausgewähltes Gerät (Typ: [[o.dev]]) **(2)**.''',
      '$F(n) = P(X \\le n)$ ist die Fläche unter $f$ links von $n$; $1 - F(n) = P(X > n)$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Körpermaße (1) a)
normprob('oberarmlaenge-mindestens', 'Körpermaße (1)', 30, 'a', 'Körpermaße',
         [(mu, s, mu - d, None, {}) for mu in [34.7, 32.5, 36.2, 30.8] for s in [0.4, 0.5, 0.6, 0.8] for d in [0.3, 0.5, 0.2, 0.6]], 'ge',
         'Die Oberarmlänge von Burschen einer bestimmten Altersgruppe ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ cm und $\\sigma = [[o.s]]$ cm.',
         'Kreuzen Sie die Wahrscheinlichkeit an, dass die Oberarmlänge eines zufällig ausgewählten Burschen mindestens $[[o.a]]$ cm beträgt.',
         ['mindestens'], '$P(X \\ge [[o.a]]) = 1 - \\Phi\\left(\\frac{[[o.a]] - [[o.mu]]}{[[o.s]]}\\right)$; der Wert liegt unter $\\mu$, also ist die Wahrscheinlichkeit größer als $50\\,\\%$.')

# ---------------------------------------------------------------- Entwicklung von Katzen und Hunden b)
V = []
for mu, s, q in grid([3.6, 4.2, 5.1, 3.2, 4.8], [0.7, 0.5, 0.6, 0.8, 0.9], [0.1, 0.05, 0.2, 0.15], n=100):
    z = zq(1 - q)
    vals = [mu + z * s, mu + zq(1 - q / 2) * s, mu - z * s, mu + (1 - q) * s]
    if far(vals, 0.015):
        addmc(V, [num(v, 2, 'kg') for v in vals], mu=dm(mu), s=dm(s), qp=r(100 * q, 0), z=r(z, 4))
G.mc('katzen-uebergewicht-quantil', ref('Entwicklung von Katzen und Hunden', 'b'), 'Entwicklung von Katzen und Hunden', 1, 2, TAGS + ['quantil', 'umkehraufgabe'], V, 31, 'Entwicklung von Katzen', CB,
     '''Die Körpermasse ausgewachsener Katzen einer bestimmten Rasse ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ kg und $\\sigma = [[o.s]]$ kg. Die schwersten $[[o.qp]]\\,\\%$ der Katzen werden als übergewichtig bezeichnet.

Kreuzen Sie diejenige Körpermasse an, ab der eine Katze als übergewichtig bezeichnet wird.''',
     'Gesucht ist $x$ mit $P(X \\ge x) = [[o.qp]]\\,\\%$, also $P(X \\le x) = 1 - [[o.qp]]\\,\\%$.',
     '$x = \\mu + z \\cdot \\sigma$ mit $z \\approx [[o.z]]$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Betonrohre d)
V = []
for mu, d, p in grid([100, 80, 120, 150, 60, 200], [2, 3, 1.5, 4, 5], [0.03, 0.05, 0.02, 0.04, 0.01], n=60):
    a, pp = dm(mu - d), dm(p)
    addmc(V, [f'$\\Phi\\left(\\frac{{{a} - {mu}}}{{\\sigma}}\\right) = {pp}$', f'$\\Phi\\left(\\frac{{{mu} - {a}}}{{\\sigma}}\\right) = {pp}$',
              f'$\\Phi\\left(\\frac{{{a} - {mu}}}{{\\sigma}}\\right) = {dm(round(1 - p, 2))}$', f'$\\Phi\\left(({a} - {mu}) \\cdot \\sigma\\right) = {pp}$'],
          mu=mu, a=a, pc=r(100 * p, 0), sg=r((mu - (mu - d)) / -zq(p), 3))
G.mc('betonrohre-sigma-gleichung', ref('Betonrohre', 'd'), 'Betonrohre', 1, 2, TAGS + ['standardabweichung', 'umkehraufgabe'], V, 31, 'Betonrohre', CB,
     '''Der Durchmesser von Betonrohren eines Modells ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ mm. Bei $[[o.pc]]\\,\\%$ der Rohre ist der Durchmesser kleiner als $[[o.a]]$ mm.

Kreuzen Sie die Gleichung an, mit der die zugehörige Standardabweichung $\\sigma$ berechnet werden kann ($\\Phi$ … Verteilungsfunktion der Standardnormalverteilung).''',
     '$P(X < [[o.a]]) = \\Phi\\left(\\frac{[[o.a]] - \\mu}{\\sigma}\\right)$ – standardisieren mit $z = \\frac{x - \\mu}{\\sigma}$.',
     'Richtig ist [[o.A]]; daraus $\\sigma \\approx [[o.sg]]$ mm.', calc=False)

# ---------------------------------------------------------------- Obst und Gemüse c)
V = []
for mu, d, p in grid([170, 200, 150, 240, 120, 300], [20, 30, 25, 15, 40], [0.2, 0.1, 0.15, 0.3, 0.05, 0.35], n=120):
    if d >= mu:
        continue
    addgap(V, [f'zwischen ${mu - d}$ Euro und ${mu + d}$ Euro', f'von mindestens ${mu - d}$ Euro', f'von genau ${mu - d}$ Euro'],
           [f'${r(100 * (1 - 2 * p), 0)}\\,\\%$', f'${r(100 * p, 0)}\\,\\%$', f'${r(200 * p, 0)}\\,\\%$'], mu=mu, a=mu - d, p=dm(p))
G.gap('markt-erloes-verteilungsfunktion-symmetrie', ref('Obst und Gemüse', 'c'), 'Obst und Gemüse', 2, 3, TAGS + ['verteilungsfunktion', 'symmetrie'], V, 33, 'Obst und Gemüse', CB,
      f'''Der Tageserlös $X$ (in Euro) eines Marktstands ist normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ Euro. Für die zugehörige Verteilungsfunktion $F$ gilt $F([[o.a]]) = [[o.p]]$.

{GAPTXT}

Die Wahrscheinlichkeit, dass an einem zufällig ausgewählten Tag ein Erlös **(1)** erzielt wird, beträgt **(2)**.''',
      'Wegen der Symmetrie um $\\mu$ liegt rechts von $2\\mu - [[o.a]]$ ebenfalls die Wahrscheinlichkeit $[[o.p]]$. Ein einzelner Wert hat Wahrscheinlichkeit $0$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Elektroschrott c)
V = []
for mu, s, (ka, kb) in grid([17, 15, 20, 12, 22, 18], [2, 1.5, 2.5, 3, 1], [(-0.5, 0.5), (-1, 0.5), (-0.5, 1), (-1, 1), (0, 1), (-1, 0)], n=120):
    xs = [mu + k * s / 2 for k in range(-4, 5)]
    tab = '; '.join(f'$F({dm(x)}) \\approx {dm(round(Phi((x - mu) / s), 2))}$' for x in xs)
    a, b = mu + ka * s, mu + kb * s
    Fa, Fb = round(Phi(ka), 2), round(Phi(kb), 2)
    g2 = [Fb - Fa, 1 - Fa, Fb]
    if not far(g2, 0.05):
        continue
    addgap(V, [f'${dm(mu)}$ kg', f'${dm(mu + s / 2)}$ kg', f'${dm(mu - s)}$ kg'], [f'$\\approx {dm(round(v, 2))}$' for v in g2], T=tab, a=dm(a), b=dm(b))
G.gap('elektroschrott-verteilungsfunktion-tabelle', ref('Elektroschrott', 'c'), 'Elektroschrott', 1, 3, TAGS + ['verteilungsfunktion'], V, 33, 'Elektroschrott', CB,
      f'''Die in einer Region jährlich pro Kopf gesammelte Masse an Elektroschrott wird durch die normalverteilte Zufallsvariable $X$ (in kg) mit dem Erwartungswert $\\mu$ modelliert. Von der zugehörigen Verteilungsfunktion $F$ sind folgende (gerundete) Werte bekannt:

[[o.T]]

{GAPTXT}

Der Erwartungswert beträgt $\\mu =$ **(1)**, und es gilt $P([[o.a]] \\le X \\le [[o.b]]) \\approx$ **(2)**.''',
      'Bei einer Normalverteilung ist $F(\\mu) = 0{,}5$. $P(a \\le X \\le b) = F(b) - F(a)$.',
      '(1) [[o.g1a]], (2) $F([[o.b]]) - F([[o.a]])$ [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Elektroautos c)
V = []
for mu, d, q in grid([290, 350, 420, 250, 310, 480], [25, 30, 20, 40, 35], [0.1, 0.05, 0.2, 0.15], n=100):
    z = zq(1 - q)
    g1 = [d / z, d * z, d / zq(1 - q / 2)]
    if not far(g1, 0.05):
        continue
    addgap(V, [num(v, 2, 'km') for v in g1], ['weiter rechts und niedriger', 'weiter rechts und höher', 'weiter links und niedriger'], mu=mu, b=mu + d, qp=r(100 * q, 0))
G.gap('elektroauto-reichweite-sigma-dichte-vergleich', ref('Elektroautos', 'c'), 'Elektroautos', 2, 3, TAGS + ['standardabweichung', 'dichtefunktion', 'umkehraufgabe'], V, 34, 'Elektroautos', CB,
      f'''Die Reichweite eines Elektroautos mit Batterie A ist normalverteilt mit $\\mu = [[o.mu]]$ km. Bei $[[o.qp]]\\,\\%$ aller Fahrten wird eine Reichweite von mindestens $[[o.b]]$ km erreicht. Bei Batterie B sind sowohl der Erwartungswert als auch die Standardabweichung größer als bei Batterie A.

{GAPTXT}

Die Standardabweichung bei Batterie A beträgt **(1)**; der Hochpunkt der Dichtefunktion von Batterie B liegt im Vergleich zu jenem von Batterie A **(2)**.''',
      '$P(X \\ge [[o.b]]) = [[o.qp]]\\,\\%$ → $\\frac{[[o.b]] - [[o.mu]]}{\\sigma} = z$ mit $\\Phi(z) = 1 - [[o.qp]]\\,\\%$. Größeres $\\mu$ verschiebt nach rechts, größeres $\\sigma$ macht die Kurve breiter und flacher.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Kaffee c)
V = []
for mu, s, (k, Fv) in grid([1000, 500, 250, 750, 1500], [5, 4, 8, 2.5, 10, 6], [(1, '0{,}84'), (-1, '0{,}16'), (2, '0{,}98'), (-2, '0{,}02')], n=120):
    x = mu + k * s
    vals = [s, 2 * s, s / 2, 3 * s] if abs(k) == 1 else [s, 2 * s, s / 2, 4 * s]
    addmc(V, [f'$\\sigma \\approx {dm(v)}$ g' for v in vals], mu=th(mu), x=th(x), Fv=Fv)
G.mc('kaffeepackung-sigma-aus-verteilungsfunktion', ref('Kaffee', 'c'), 'Kaffee', 2, 2, TAGS + ['verteilungsfunktion', 'sigma-regeln'], V, 35, 'Kaffee', CB,
     '''Die Masse von Kaffeepackungen wird durch die normalverteilte Zufallsvariable $X$ mit dem Erwartungswert $\\mu = [[o.mu]]$ g und der Standardabweichung $\\sigma$ modelliert. Für die zugehörige Verteilungsfunktion $F$ gilt $F([[o.x]]) \\approx [[o.Fv]]$.

Kreuzen Sie den zutreffenden Wert von $\\sigma$ an.''',
     '$F(\\mu + \\sigma) \\approx 0{,}84$, $F(\\mu - \\sigma) \\approx 0{,}16$, $F(\\mu + 2\\sigma) \\approx 0{,}98$, $F(\\mu - 2\\sigma) \\approx 0{,}02$.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Im Holzlabor d)
V = []
for mu, a, b in grid([250, 300, 180, 400, 220], [150, 200, 120, 250, 100], [300, 350, 280, 260, 420], n=125):
    if not a < b:
        continue
    addmc(V, [f'$p = \\int_{{{a}}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$', f'$p = f({b}) - f({a})$', f'$p = \\int_{{0}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$', f'$p = f({b}) \\cdot ({b} - {a})$'],
          mu=mu, a=a, b=b)
G.mc('holzprobe-wahrscheinlichkeit-flaeche', ref('Im Holzlabor', 'd'), 'Im Holzlabor', 1, 2, TAGS + ['verteilungsfunktion', 'dichtefunktion', 'integral'], V, 36, 'Im Holzlabor', CB,
     '''Die Masse einer Holzprobe (in g) ist annähernd normalverteilt mit dem Erwartungswert $[[o.mu]]$ g, der Verteilungsfunktion $F$ und der Dichtefunktion $f$. Es gilt $p = F([[o.b]]) - F([[o.a]])$.

Kreuzen Sie die zutreffende Darstellung von $p$ an.''',
     'Die Verteilungsfunktion ist eine Stammfunktion der Dichtefunktion; $F(b) - F(a)$ ist die Fläche unter $f$ zwischen $a$ und $b$.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Kunststoffmüll b)
V = []
for mu, s, (k, Fv) in grid([0.5, 2, 1.5, 3, 0.8, 4], [0.1, 0.2, 0.25, 0.3, 0.5], [(-1, '0{,}16'), (1, '0{,}84')], n=60):
    x = mu + k * s
    if x <= 0:
        continue
    o = [(mu, s), (x, float(Fv.replace('{,}', '.'))), (x, abs(mu - x) / 2), (mu, 2 * s), (2 * mu, mu)]
    lab = [f'$\\mu \\approx {dm(round(a, 3))}$ und $\\sigma \\approx {dm(round(b, 3))}$' for a, b in o]
    if len(set(lab)) == 5:
        V.append({'mu': dm(mu), 'x': dm(round(x, 3)), 'Fv': Fv, **dict(zip('ABCDE', lab))})
G.mc('verpackung-parameter-aus-verteilungsfunktion', ref('Kunststoffmüll', 'b'), 'Kunststoffmüll', 1, 2, TAGS + ['verteilungsfunktion', 'sigma-regeln'], V, 37, 'Kunststoffmüll', CB,
     '''Die Verwendungsdauer (in Jahren) bestimmter Kunststoffverpackungen ist annähernd normalverteilt. Für die zugehörige Verteilungsfunktion $F$ gilt $F([[o.mu]]) = 0{,}5$ und $F([[o.x]]) \\approx [[o.Fv]]$.

Kreuzen Sie diejenige Aussage an, die beide Parameter dieser Normalverteilung richtig angibt.''',
     '$F(\\mu) = 0{,}5$; $F(\\mu - \\sigma) \\approx 0{,}16$ bzw. $F(\\mu + \\sigma) \\approx 0{,}84$.',
     'Richtig ist: [[o.A]]', calc=False, keys='ABCDE')

# ---------------------------------------------------------------- Nussbaum und Nüsse b)
t0 = 0.1234
POOL = [('P(X \\ge \\mu - {k})', lambda t: 1 - t), ('P(\\mu - {k} \\le X \\le \\mu + {k})', lambda t: 1 - 2 * t), ('P(X \\le \\mu - {k})', lambda t: t),
        ('P(X > \\mu + {k})', lambda t: t), ('P(|X - \\mu| > {k})', lambda t: 2 * t), ('P(\\mu \\le X \\le \\mu + {k})', lambda t: 0.5 - t), ('P(X < \\mu + {k})', lambda t: 1 - t)]
RIGHT = [('P(X \\le \\mu + {k})', lambda t: 1 - t), ('1 - 2 \\cdot P(X \\ge \\mu + {k})', lambda t: 1 - 2 * t), ('P(X \\ge \\mu + {k})', lambda t: t),
         ('2 \\cdot P(X \\ge \\mu + {k})', lambda t: 2 * t), ('P(X \\le \\mu + {k}) - 0{{,}}5', lambda t: 0.5 - t), ('1 - P(X \\le \\mu - {k})', lambda t: 1 - t)]
V = []
for kk, i, j in grid(['\\sigma', '2\\sigma', '3\\sigma', '1{,}5\\sigma'], range(len(POOL)), range(len(POOL)), n=400):
    vi, vj = POOL[i][1](t0), POOL[j][1](t0)
    if i == j or abs(vi - vj) < 1e-9:
        continue
    ri = [x for x in RIGHT if abs(x[1](t0) - vi) < 1e-9]
    rj = [x for x in RIGHT if abs(x[1](t0) - vj) < 1e-9]
    rest = [x for x in RIGHT if abs(x[1](t0) - vi) > 1e-9 and abs(x[1](t0) - vj) > 1e-9]
    vals = {round(x[1](t0), 6) for x in rest}
    if not ri or not rj or len(vals) < 2:
        continue
    R.shuffle(rest)
    d = []
    for x in rest:
        if round(x[1](t0), 6) not in {round(y[1](t0), 6) for y in d}:
            d.append(x)
    f = lambda e: '$' + e.format(k=kk) + '$'
    pi, pj = R.choice(ri), R.choice(rj)
    if POOL[i][0].replace('\\ge', '').replace('\\le', '') == pi[0]:
        continue
    V.append({'l1': f(POOL[i][0]), 'l2': f(POOL[j][0]), 'r1': f(pi[0]), 'r2': f(pj[0]), 'r3': f(d[0][0]), 'r4': f(d[1][0])})
    if len(V) >= 80:
        break
G.match('nusspackung-symmetrie-gleiche-wahrscheinlichkeit', ref('Nussbaum und Nüsse', 'b'), 'Nussbaum und Nüsse', 2, 3, TAGS + ['symmetrie', 'gegenereignis'], V, 38, 'Nussbaum und Nüsse', CB,
        '''Die Masse einer Packung Nüsse in g wird durch die normalverteilte Zufallsvariable $X$ mit dem Erwartungswert $\\mu$ und der Standardabweichung $\\sigma$ modelliert.

Ordnen Sie den beiden Wahrscheinlichkeiten jeweils die gleich große Wahrscheinlichkeit zu.''',
        'Die Dichte ist symmetrisch um $\\mu$: $P(X \\le \\mu - c) = P(X \\ge \\mu + c)$. Außerdem $P(\\mu \\le X) = 0{,}5$ und Gegenwahrscheinlichkeit $1 - P(\\dots)$.',
        'Richtig: [[o.l1]] = [[o.r1]]; [[o.l2]] = [[o.r2]]', nl=2, nr=4)

# ---------------------------------------------------------------- Tomaten c)
V = []
for mu, s, q in grid([110, 90, 130, 150, 75, 200], [30, 25, 20, 35, 15], [0.2, 0.1, 0.3, 0.25, 0.15], n=120):
    z = zq(1 - q)
    g2 = [mu + z * s, mu - z * s, mu + (1 - q) * s]
    addgap(V, [f'${dm(round(1 - q, 2))}$', f'${dm(q)}$', f'${dm(round(0.5 + q, 2))}$' if q != 0.25 else '$0{,}5$'], [num(v, 1, 'g') for v in g2], mu=mu, s=s, q=dm(q))
G.gap('tomate-masse-verteilungsfunktion-quantil', ref('Tomaten', 'c'), 'Tomaten', 2, 3, TAGS + ['verteilungsfunktion', 'quantil'], V, 39, 'Tomaten', CB,
      f'''Die Zufallsvariable $X$ beschreibt die Masse einer Tomate in g; sie ist normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.s]]$ g, $F$ ist die zugehörige Verteilungsfunktion.

{GAPTXT}

Gesucht ist $x$ mit $P(X \\ge x) = [[o.q]]$. Dafür muss $F(x) =$ **(1)** gelten, und man erhält $x \\approx$ **(2)**.''',
      '$P(X \\ge x) = 1 - F(x)$. Liegt die Wahrscheinlichkeit rechts von $x$ unter $0{,}5$, so liegt $x$ rechts von $\\mu$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Schwimmbad (2) c)
V = []
for mu, s in grid([4, 3.5, 5, 2.5, 6, 3], [0.5, 0.4, 0.6, 0.3, 0.25, 0.75], n=36):
    addmc(V, [f'Hochpunkt bei $x = {dm(mu)}$, Wendestellen bei $x = {dm(mu - s)}$ und $x = {dm(mu + s)}$', f'Hochpunkt bei $x = {dm(mu + s)}$, Wendestelle bei $x = {dm(mu)}$',
              f'Hochpunkt bei $x = {dm(mu)}$, Wendestellen bei $x = {dm(mu - 2 * s)}$ und $x = {dm(mu + 2 * s)}$', f'Hochpunkt bei $x = {dm(mu)}$ mit $f({dm(mu)}) = 0{{,}}5$, Wendestellen bei $x = {dm(mu - s)}$ und $x = {dm(mu + s)}$'],
          mu=dm(mu), x1=dm(mu + s))
G.mc('saunabereich-dichte-aus-verteilungsfunktion', ref('Schwimmbad (2)', 'c'), 'Schwimmbad (2)', 2, 2, TAGS + ['verteilungsfunktion', 'dichtefunktion'], V, 40, 'Schwimmbad', CB,
     '''Die Aufenthaltsdauer (in Stunden) der Gäste im Saunabereich eines Thermalbads ist annähernd normalverteilt. Für die zugehörige Verteilungsfunktion $F$ gilt $F([[o.mu]]) = 0{,}5$ und $F([[o.x1]]) \\approx 0{,}84$.

Kreuzen Sie die zutreffende Beschreibung des Graphen der zugehörigen Dichtefunktion $f$ an.''',
     'Hochpunkt der Dichte bei $\\mu$ (dort ist $F = 0{,}5$), Wendestellen bei $\\mu \\pm \\sigma$. $f(\\mu)$ ist kein Wert der Verteilungsfunktion.',
     'Richtig ist: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Lern-App b)
normprob('lernzeit-mindestens', 'Lern-App', 42, 'b', 'Lern-App',
         [(mu, s, a, None, {}) for mu in [35, 40, 30, 45, 50] for s in [10, 8, 12, 6] for a in [mu - 5, mu - 8, mu + 5]], 'ge',
         'Die tägliche Lernzeit von Daniela ist annähernd normalverteilt mit dem Erwartungswert $[[o.mu]]$ min und der Standardabweichung $[[o.s]]$ min.',
         'Kreuzen Sie die Wahrscheinlichkeit an, dass Danielas tägliche Lernzeit mindestens $[[o.a]]$ min beträgt.',
         ['mindestens'], '$P(X \\ge [[o.a]]) = 1 - \\Phi\\left(\\frac{[[o.a]] - [[o.mu]]}{[[o.s]]}\\right)$.')

# ---------------------------------------------------------------- Spielshow b)
normprob('holzstueck-zu-lang', 'Spielshow', 43, 'b', 'Spielshow',
         [(mu, s, mu + d, None, {'d': d}) for mu in [10, 15, 20, 12] for s in [2, 2.5, 3, 1.5] for d in [3, 2, 4]], 'ge',
         'In einer Spielshow sollen Personen ohne Messgerät ein $[[o.mu]]$ cm langes Stück Holz absägen. Die Länge der abgesägten Stücke ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ cm und $\\sigma = [[o.s]]$ cm.',
         'Kreuzen Sie die Wahrscheinlichkeit an, dass ein zufällig ausgewähltes Holzstück um mindestens $[[o.d]]$ cm zu lang ist.',
         ['mindestens'], '„Um mindestens $[[o.d]]$ cm zu lang“: $X \\ge [[o.a]]$.')

# ---------------------------------------------------------------- Fischzucht a)
V = []
for mu, sx, n, (ka, kb) in grid([350, 250, 400, 300, 500], [2, 1.5, 3, 2.5], [9, 16, 25, 4], [(-0.5, 0), (0, 1), (-1, 0.5), (-1.5, 0), (0.5, 1.5)], n=150):
    v = Phi(kb) - Phi(ka)
    vals = [v, Phi(kb / math.sqrt(n)) - Phi(ka / math.sqrt(n)), Phi(kb * math.sqrt(n)) - Phi(ka * math.sqrt(n)), 1 - v]
    if far(vals, 0.05) and all(0.001 < x < 0.999 for x in vals):
        addmc(V, [pc(x) for x in vals], mu=th(mu), w1=dm(mu - sx), w2=dm(mu + sx), n=n, a=dm(mu + ka * sx), b=dm(mu + kb * sx))
G.mc('forellen-stichprobenmittel-wendepunkte', ref('Fischzucht', 'a'), 'Fischzucht', 2, 3, TAGS + ['stichprobenmittelwert', 'dichtefunktion'], V, 44, 'Fischzucht', CB,
     '''Die Masse einer Forelle ist annähernd normalverteilt. Bei Qualitätskontrollen werden Stichproben vom Umfang $n = [[o.n]]$ entnommen. Die Dichtefunktion der Stichprobenmittelwerte $\\bar X$ hat ihren Hochpunkt bei $[[o.mu]]$ g und ihre Wendepunkte bei $[[o.w1]]$ g und $[[o.w2]]$ g.

Kreuzen Sie die Wahrscheinlichkeit $P([[o.a]] \\le \\bar X \\le [[o.b]])$ an.''',
     'Die Wendestellen liegen bei $\\mu \\pm \\sigma_{\\bar X}$ – die Standardabweichung der Mittelwerte ist also direkt ablesbar (kein weiteres Dividieren durch $\\sqrt{n}$).',
     '$\\sigma_{\\bar X} = \\frac{[[o.w2]] - [[o.w1]]}{2}$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Küchengerät b)
V = []
for mu, d, p in grid([10, 8, 12, 15, 6], [3, 2, 4, 2.5], [0.12, 0.1, 0.15, 0.08, 0.2], n=100):
    z = -zq(p)
    g2 = [d / z, d * z, d / -zq(p / 2)]
    if not far(g2, 0.05):
        continue
    addgap(V, [f'links von ${dm(mu - d)}$', f'rechts von ${dm(mu - d)}$', f'zwischen ${dm(mu - d)}$ und ${dm(mu + d)}$'], [num(v, 2, 'Jahre') for v in g2],
           mu=dm(mu), a=dm(mu - d), pp=r(100 * p, 0))
G.gap('kuechengeraet-lebensdauer-flaeche-sigma', ref('Küchengerät', 'b'), 'Küchengerät', 2, 3, TAGS + ['standardabweichung', 'dichtefunktion', 'umkehraufgabe'], V, 45, 'Küchengerät', CB,
      f'''Die Lebensdauer eines Küchengeräts ist normalverteilt mit einem Erwartungswert von $[[o.mu]]$ Jahren. Die Wahrscheinlichkeit, dass ein zufällig ausgewähltes Gerät eine Lebensdauer von maximal $[[o.a]]$ Jahren hat, beträgt $[[o.pp]]\\,\\%$.

{GAPTXT}

Diese Wahrscheinlichkeit entspricht der Fläche unter der Dichtefunktion **(1)**; die zugehörige Standardabweichung beträgt **(2)**.''',
      '„Maximal $[[o.a]]$ Jahre“ ist $P(X \\le [[o.a]])$ – Fläche links. Danach $\\Phi\\left(\\frac{[[o.a]] - [[o.mu]]}{\\sigma}\\right) = [[o.pp]]\\,\\%$ lösen.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)
