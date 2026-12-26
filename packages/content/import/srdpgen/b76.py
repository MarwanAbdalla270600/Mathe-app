"""SRDP Binomialverteilung, S. 39–57 (restliche Einträge)."""
import sys, math, pathlib, itertools, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'mathago'))
from mcommon import r, distinct, addmc, addgap, add2, th, tablefig, GAPTXT, dm
from common import Gen

S = 'Wahrscheinlichkeit&Statistik/Binomialverteilung'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=7601)
R = G.R
TAGS = ['binomialverteilung']
CB = ['A5 5.5']


def grid(*lists, n=60):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def far(xs, tol=0.04):
    return all(abs(a - b) > tol * max(abs(a), abs(b), 1e-9) for i, a in enumerate(xs) for b in xs[i + 1:])


def pmf(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k) if 0 <= k <= n else 0.0


def P(kind, n, p, k):
    rng = {'le': range(0, k + 1), 'lt': range(0, k), 'ge': range(k, n + 1), 'gt': range(k + 1, n + 1), 'eq': [k]}[kind]
    return sum(pmf(n, p, i) for i in rng)


def pc(x):
    return f'$\\approx {r(100 * x, 2)}\\,\\%$'


DIST = {'le': ['le', 'lt', 'ge', 'eq'], 'ge': ['ge', 'gt', 'le', 'eq'], 'gt': ['gt', 'ge', 'lt', 'eq'], 'lt': ['lt', 'le', 'gt', 'eq'], 'eq': ['eq', 'le', 'ge', 'lt']}


def prob_task(slug, title, page, letter, params, kind, story, question, tags, hint, diff=1, mins=2, extra=None):
    """params: Liste von (n, p, k, Anzeige-Dict)."""
    V = []
    for n, p, k, show in params:
        vals = [P(x, n, p, k) for x in DIST[kind]]
        vals[3] = 1 - vals[0] if kind != 'eq' else vals[3]
        if not far(vals, 0.04) or not all(1e-4 < v < 0.9999 for v in vals):
            continue
        addmc(V, [pc(v) for v in vals], n=n, k=k, **show)
    G.mc(slug, 'ms_' + re.sub(r'[^a-z0-9]+', '-', title.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')).strip('-') + f'-{letter}', title, diff, mins, TAGS + tags, V, page, title, CB,
         story + '\n\n' + question, hint, 'Mit Technologie (Binomialverteilung) berechnet: [[o.A]]', calc=True)


def pct(p):
    return dm(round(100 * p, 2))


def binsum(n, lo, hi, a, b, var='a'):
    return f'\\sum_{{{var}={lo}}}^{{{hi}}} \\binom{{{n}}}{{{var}}} \\cdot {a}^{{{var}}} \\cdot {b}^{{{n}-{var}}}'


# ---------------------------------------------------------------- Schularbeiten b)
V = []
for h0, m in grid([0.15, 0.1, 0.2, 0.12, 0.18, 0.25, 0.3, 0.08], [3, 4, 5, 6], n=32):
    q, hh = dm(round(1 - h0, 2)), dm(h0)
    g1 = [f'$\\binom{{{m}}}{{k}} \\cdot {q}^k \\cdot {hh}^{{{m} - k}}$', f'$\\binom{{{m}}}{{k}} \\cdot {hh}^k \\cdot {q}^{{{m} - k}}$', f'${q}^k \\cdot {hh}^{{{m} - k}}$']
    g2 = [f'$\\lbrace 0, 1, \\dots, {m} \\rbrace$', f'$\\lbrace 1, 2, \\dots, {m} \\rbrace$', f'$\\lbrace 0, 1, \\dots, {m - 1} \\rbrace$']
    addgap(V, g1, g2, m=m, hp=pct(h0))
G.gap('schularbeiten-fehlen-verteilung-term', 'ms_schularbeiten-b', 'Schularbeiten', 2, 3, TAGS + ['binomialkoeffizient', 'modellannahmen'], V, 39, 'Schularbeiten', CB,
      f'''Ein Lehrer weiß aus langjähriger Erfahrung, dass bei einer Schularbeit mit einer Wahrscheinlichkeit von $[[o.hp]]\\,\\%$ niemand fehlt. In einer Klasse werden $[[o.m]]$ Schularbeiten geschrieben; Schülerinnen und Schüler fehlen zufällig und unabhängig voneinander.

Die Zufallsvariable $X$ beschreibt die Anzahl der Schularbeiten, bei denen mindestens eine Schülerin oder ein Schüler fehlt.

{GAPTXT}

Die Wahrscheinlichkeitsverteilung von $X$ ist gegeben durch $P(X = k) =$ **(1)** mit $k \\in$ **(2)**.''',
      '„Mindestens eine Person fehlt“ ist das Gegenereignis zu „niemand fehlt“. $X$ kann jeden Wert von $0$ bis zur Anzahl der Schularbeiten annehmen.',
      'Erfolgswahrscheinlichkeit $1 - [[o.hp]]\\,\\%$: (1) [[o.g1a]], (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Aufnahmetest b)
prob_task('aufnahmetest-nicht-bestanden', 'Aufnahmetest', 40, 'b',
          [(n, 1 / m, k, {'m': m}) for n in [10, 12, 15, 8, 20] for m in [4, 3, 5] for k in [n // 2, n // 2 - 1, n // 2 + 1]], 'lt',
          'Bei einem Aufnahmetest werden $[[o.n]]$ Multiple-Choice-Fragen gestellt, für jede Frage gibt es $[[o.m]]$ Antwortmöglichkeiten, von denen genau eine richtig ist. Kandidat $K$ kreuzt alle Antworten zufällig und unabhängig voneinander an. Wer mindestens $[[o.k]]$ Fragen richtig beantwortet, wird aufgenommen.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass Kandidat $K$ **nicht** aufgenommen wird.',
          ['gegenereignis'], 'Nicht aufgenommen heißt: weniger als $[[o.k]]$ richtige Antworten, also $X \\le [[o.k]] - 1$.', diff=2)

# ---------------------------------------------------------------- Straßenbeleuchtung b)
V = []
for p, k in grid([0.002, 0.003, 0.004, 0.005, 0.006, 0.01, 0.008], [2, 3, 4, 5], n=28):
    a, b = dm(p), dm(round(1 - p, 3))
    V.append({'pp': dm(round(100 * p, 1)), 'k': k,
              'l1': f'Mindestens ${k}$ LED-Lampen fallen aus.', 'l2': f'Mindestens ${k}$ LED-Lampen fallen nicht aus.',
              'r1': f'$1 - {binsum("n", 0, k - 1, a, b)}$', 'r2': f'${binsum("n", 0, f"n-{k}", a, b)}$',
              'r3': f'$\\binom{{n}}{{{k}}} \\cdot {a}^{{{k}}} \\cdot {b}^{{n-{k}}}$', 'r4': f'${binsum("n", 0, k - 1, b, a)}$'})
G.match('led-lampen-ausfall-summen-zuordnen', 'ms_strassenbeleuchtung-b', 'Straßenbeleuchtung', 2, 3, TAGS + ['mindestens', 'gegenereignis'], V, 45, 'Straßenbeleuchtung', CB,
        '''Die Wahrscheinlichkeit, dass eine LED-Lampe innerhalb des ersten Jahres ausfällt, beträgt $[[o.pp]]\\,\\%$. Eine Gemeinde verwendet $n$ LED-Lampen für die Straßenbeleuchtung; die Ausfälle sind voneinander unabhängig.

Ordnen Sie den beiden Ereignissen jeweils die zutreffende Wahrscheinlichkeit zu.''',
        '„Mindestens $[[o.k]]$ fallen aus“ ist das Gegenereignis zu „höchstens $[[o.k]] - 1$ fallen aus“. „Mindestens $[[o.k]]$ fallen nicht aus“ heißt „höchstens $n - [[o.k]]$ fallen aus“.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]', nl=2, nr=4)

# ---------------------------------------------------------------- Pendlersituation in Österreich b)
V = []
for p, n in grid([0.55, 0.6, 0.45, 0.65, 0.7, 0.4, 0.35], [6, 7, 8, 9, 10], n=35):
    a, b = dm(p), dm(round(1 - p, 2))
    V.append({'pp': pct(p), 'n': n,
              'l1': f'${b}^{{{n}}} + {n} \\cdot {a} \\cdot {b}^{{{n - 1}}}$', 'l2': f'$1 - {a}^{{{n}}}$',
              'r1': 'Höchstens $1$ Person fährt mit dem PKW zum Arbeitsplatz.', 'r2': f'Höchstens ${n - 1}$ Personen fahren mit dem PKW zum Arbeitsplatz.',
              'r3': 'Mindestens $1$ Person fährt mit dem PKW zum Arbeitsplatz.', 'r4': f'Mindestens ${n - 1}$ Personen fahren mit dem PKW zum Arbeitsplatz.'})
G.match('pendler-pkw-ausdruecke-ereignissen', 'ms_pendlersituation-in-oesterreich-b', 'Pendlersituation in Österreich', 1, 3, TAGS + ['gegenereignis', 'hoechstens'], V, 45, 'Pendlersituation', CB,
        '''Die Wahrscheinlichkeit, dass eine zufällig ausgewählte Person mit dem PKW zum Arbeitsplatz fährt, beträgt $[[o.pp]]\\,\\%$. Eine Zufallsstichprobe von $[[o.n]]$ Personen wird untersucht.

Ordnen Sie den beiden Wahrscheinlichkeiten jeweils das zutreffende Ereignis zu.''',
        'Erster Ausdruck: „niemand“ plus „genau eine Person“. Zweiter Ausdruck: Gegenereignis zu „alle Personen fahren mit dem PKW“.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]', nl=2, nr=4)

# ---------------------------------------------------------------- Fluggepäck c)
V = []
for n, p in grid([300, 250, 400, 500, 200, 350, 150], [0.007, 0.005, 0.01, 0.008, 0.004], n=35):
    q = dm(round(1 - p, 3))
    addmc(V, ['Mindestens $1$ Gepäckstück wird beim Transport beschädigt.', 'Kein Gepäckstück wird beim Transport beschädigt.',
              'Genau $1$ Gepäckstück wird beim Transport beschädigt.', f'Höchstens ${n - 1}$ Gepäckstücke werden beim Transport beschädigt.'],
          n=n, q=q, pp=dm(round(100 * p, 1)), v=r(1 - (1 - p) ** n, 2))
G.mc('fluggepaeck-beschaedigt-ereignis', 'ms_fluggepaeck-c', 'Fluggepäck', 1, 2, TAGS + ['gegenereignis', 'mindestens'], V, 46, 'Fluggepäck', CB,
     '''Die Wahrscheinlichkeit, dass ein Gepäckstück beim Transport beschädigt wird, beträgt jeweils $[[o.pp]]\\,\\%$. Eine Zufallsstichprobe von $[[o.n]]$ Gepäckstücken wird nach dem Transport untersucht.

Kreuzen Sie das Ereignis $E$ an, dessen Wahrscheinlichkeit mit $P(E) = 1 - [[o.q]]^{[[o.n]]} \\approx [[o.v]]$ berechnet wird.''',
     '$[[o.q]]^{[[o.n]]}$ ist die Wahrscheinlichkeit, dass kein Gepäckstück beschädigt wird.',
     'Gegenereignis zu „keines beschädigt“: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Taxi (2) a)
V = []
for k, pa, pb in grid([3, 4, 5, 6, 7], [8, 6, 10, 12], [7, 5, 9, 4], n=60):
    V.append({'k': k, 'pa': pa, 'pb': pb, 'k1': k + 1, 'a': dm(pa / 100), 'b': dm(pb / 100), 'A': f'Es werden mindestens ${k}$ Fahrgäste befördert.', 'B': f'Es werden mehr als ${k}$ Fahrgäste befördert.',
              'C': f'Es werden genau ${k + 1}$ Fahrgäste befördert.', 'D': f'Es werden mehr als ${k + 1}$ Fahrgäste befördert.',
              'E': f'Es werden mindestens ${k + 1}$ Fahrgäste befördert.'})
G.mc('taxi-fahrgaeste-ereignis-summe', 'ms_taxi-2-a', 'Taxi (2)', 1, 2, TAGS + ['mindestens'], V, 47, 'Taxi', CB,
     '''Eine Studie über die Auslastung von Großraumtaxis ergab: Die Wahrscheinlichkeit, dass bei einer Taxifahrt genau $[[o.k]]$ Fahrgäste befördert werden, beträgt $[[o.pa]]\\,\\%$. Die Wahrscheinlichkeit, dass $[[o.k1]]$ oder mehr Fahrgäste befördert werden, beträgt $[[o.pb]]\\,\\%$.

Für eine zufällig ausgewählte Taxifahrt gilt $P(E) = [[o.a]] + [[o.b]]$. Kreuzen Sie die auf $E$ zutreffende Beschreibung an.''',
     'Die beiden Ereignisse „genau $[[o.k]]$“ und „$[[o.k1]]$ oder mehr“ schließen einander aus und ergeben zusammen …',
     'Richtig ist: [[o.A]]', calc=False, keys='ABCDE')

# ---------------------------------------------------------------- Bluthochdruck bei Erwachsenen b)
V = []
for n, k in grid([20, 15, 25, 30, 12, 18, 10, 40], [1, 2, 3], n=24):
    terms = ' + '.join(f'\\binom{{{n}}}{{{i}}} \\cdot p^{{{i}}} \\cdot (1 - p)^{{{n - i}}}' for i in range(k, -1, -1))
    V.append({'n': n, 'k': k, 'T': terms, 'A': f'Höchstens ${k}$ Personen haben Bluthochdruck.', 'B': f'Mindestens ${k}$ Personen haben Bluthochdruck.',
              'C': f'Genau ${k}$ Personen haben Bluthochdruck.', 'D': f'Mindestens ${k}$ Personen haben keinen Bluthochdruck.',
              'E': f'Höchstens ${k}$ Personen haben keinen Bluthochdruck.'})
G.mc('bluthochdruck-summe-ereignis', 'ms_bluthochdruck-bei-erwachsenen-b', 'Bluthochdruck bei Erwachsenen', 1, 2, TAGS + ['hoechstens', 'binomialkoeffizient'], V, 48, 'Bluthochdruck', CB,
     '''In einem bestimmten Land beträgt die Wahrscheinlichkeit, dass eine zufällig ausgewählte Person Bluthochdruck hat, $p$. Es werden $[[o.n]]$ Personen zufällig und unabhängig voneinander ausgewählt.

Kreuzen Sie das Ereignis $E$ an, für dessen Wahrscheinlichkeit gilt:

$P(E) = [[o.T]]$''',
     'Die Exponenten von $p$ geben an, wie viele Personen Bluthochdruck haben – hier $0$ bis $[[o.k]]$.',
     'Summiert werden die Fälle $0, 1, \\dots, [[o.k]]$: [[o.A]]', calc=False, keys='ABCDE')

# ---------------------------------------------------------------- Glücksspiel b)–c)
V = []
for N, g, m in grid([12, 10, 8, 15, 9, 14, 11, 13], [7, 3, 5, 4, 6], [3, 4, 5], n=120):
    if g >= N or 2 * g == N:
        continue
    f, fg = f'\\left(\\frac{{{N - g}}}{{{N}}}\\right)^{{{m}}}', f'\\left(\\frac{{{g}}}{{{N}}}\\right)^{{{m}}}'
    addgap(V, [f'mindestens $1$ Kugel grün ist', f'alle ${m}$ Kugeln grün sind', 'höchstens $1$ Kugel grün ist'],
           [f'$1 - {f}$', f'$1 - {fg}$', f'${f}$'], N=N, g=g, y=N - g, m=m)
G.gap('gluecksspiel-kugeln-mindestens-eine-gruen', 'ms_gluecksspiel-c', 'Glücksspiel', 1, 2, TAGS + ['gegenereignis', 'mindestens'], V, 49, 'Glücksspiel', CB,
      f'''In einem Gefäß befinden sich $[[o.N]]$ Kugeln, $[[o.g]]$ davon sind grün, die anderen $[[o.y]]$ sind gelb. Moritz zieht $1$ Kugel und legt sie anschließend wieder zurück. Das macht er insgesamt $[[o.m]]$-mal.

{GAPTXT}

Die Wahrscheinlichkeit, dass **(1)**, ist durch den Ausdruck **(2)** gegeben.''',
      '$\\frac{[[o.y]]}{[[o.N]]}$ ist die Wahrscheinlichkeit für eine gelbe Kugel; „keine grüne Kugel“ hat die Wahrscheinlichkeit $\\left(\\frac{[[o.y]]}{[[o.N]]}\\right)^{[[o.m]]}$.',
      'Gegenereignis zu „nur gelbe Kugeln“: [[o.g1a]] – [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Pauschalreisen a)
prob_task('pauschalreisen-plaetze-nicht-genutzt', 'Pauschalreisen', 49, 'a',
          [(n, p, k, {'pp': pct(p)}) for n in [100, 80, 120, 150, 90] for p in [0.05, 0.04, 0.06, 0.08] for k in [4, 3, 5, 6]], 'le',
          'Ein Reisebüro vermittelt Plätze für Pauschalreisen. Es wird angenommen, dass die vermittelten Plätze unabhängig voneinander mit einer Wahrscheinlichkeit von $[[o.pp]]\\,\\%$ nicht in Anspruch genommen werden. Alle $[[o.n]]$ zur Verfügung stehenden Plätze werden vermittelt.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass höchstens $[[o.k]]$ der vermittelten Plätze nicht in Anspruch genommen werden.',
          ['hoechstens'], '$X$ … Anzahl der nicht genutzten Plätze, $X \\sim B([[o.n]]; [[o.pp]]\\,\\%)$, gesucht $P(X \\le [[o.k]])$.')

# ---------------------------------------------------------------- Gummibärchen ziehen b)
V = []
for m, (col, gen) in grid([10, 8, 12, 15, 6, 20], [('weiß', 'weißen'), ('rot', 'roten'), ('grün', 'grünen'), ('gelb', 'gelben')], n=24):
    addmc(V, [f'Weil andersfarbige Gummibärchen gegessen werden, ändert sich der Anteil der {gen} Gummibärchen in der Packung – die Wahrscheinlichkeit für „{col}“ ist nicht bei jedem Zug gleich.',
              'Weil die Gummibärchen mehr als zwei Farben haben, gibt es bei jedem Zug mehr als zwei mögliche Ausgänge.',
              f'Weil Stefan genau ${m}$-mal zieht, ist die Anzahl der Versuche nicht zufällig.',
              f'Weil die {gen} Gummibärchen zurückgelegt werden, kann dasselbe Gummibärchen mehrmals gezogen werden.'], m=m, col=col, gen=gen)
G.mc('gummibaerchen-keine-binomialverteilung', 'ms_gummibaerchen-ziehen-b', 'Gummibärchen ziehen', 1, 2, TAGS + ['modellannahmen'], V, 50, 'Gummibärchen', CB,
     '''Stefan nimmt ohne hinzusehen ein Gummibärchen aus einer Packung mit verschiedenfärbigen Gummibärchen. Ist es [[o.col]], legt er es zurück; ist es andersfärbig, wird es sofort gegessen. Das macht er $[[o.m]]$-mal hintereinander. Die Zufallsvariable $X$ beschreibt die Anzahl der gezogenen [[o.gen]] Gummibärchen.

Kreuzen Sie die zutreffende Begründung an, warum $X$ nicht binomialverteilt ist.''',
     'Eine Binomialverteilung verlangt eine bei jedem Versuch gleichbleibende Erfolgswahrscheinlichkeit. Zwei Ausgänge erhält man immer durch „[[o.col]]“ / „nicht [[o.col]]“.',
     'Richtig ist: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Batterien a)
prob_task('batterien-defekt-hoechstens', 'Batterien', 50, 'a',
          [(n, p, k, {'pp': pct(p)}) for n in [40, 50, 30, 60, 80, 100] for p in [0.02, 0.03, 0.015, 0.025] for k in [2, 1, 3]], 'le',
          'Ein Händler kauft Batterien und erhält die Information, dass erfahrungsgemäß $[[o.pp]]\\,\\%$ der gelieferten Batterien defekt sind. Er entnimmt einer umfangreichen Lieferung eine Zufallsstichprobe von $[[o.n]]$ Batterien.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass höchstens $[[o.k]]$ der entnommenen Batterien defekt sind.',
          ['hoechstens'], '$X \\sim B([[o.n]]; [[o.pp]]\\,\\%)$, gesucht $P(X \\le [[o.k]])$.')

# ---------------------------------------------------------------- Roulette a)
prob_task('roulette-zahl-mindestens', 'Roulette', 52, 'a',
          [(n, 1 / 37, k, {}) for n in [80, 60, 100, 74, 90, 120, 50, 70, 110, 140] for k in [4, 3, 5, 2, 6]], 'ge',
          'Beim Roulette wird bei jedem Spiel eine der $37$ Zahlen $0$ bis $36$ mit derselben Wahrscheinlichkeit ausgewählt; die Spiele sind voneinander unabhängig. Die Zufallsvariable $X$ beschreibt, wie oft die Kugel bei $[[o.n]]$ Spielen auf eine bestimmte Zahl fällt.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass die Kugel bei $[[o.n]]$ Spielen mindestens $[[o.k]]$-mal auf diese Zahl fällt.',
          ['mindestens', 'gegenereignis'], '$X \\sim B([[o.n]]; \\frac{1}{37})$, gesucht $P(X \\ge [[o.k]]) = 1 - P(X \\le [[o.k]] - 1)$.', diff=2)

# ---------------------------------------------------------------- Abstandsmessung b)
V = []
BOX = [(0.3, 0.9, 1.2, 2.1, 2.7), (0.4, 1.0, 1.4, 2.3, 3.0), (0.2, 0.8, 1.5, 2.2, 2.9), (0.5, 1.1, 1.6, 2.4, 3.2), (0.3, 0.7, 1.3, 1.9, 2.6)]
for (mn, q1, me, q3, mx), lvl, n, k in grid(BOX, [0, 1, 2], [10, 12, 8], [6, 5, 4, 7], n=200):
    t = [round((me + q3) / 2, 1), round((q1 + me) / 2, 1), round((mn + q1) / 2, 1)][lvl]
    if not ((me < t <= q3) if lvl == 0 else (q1 < t <= me) if lvl == 1 else (mn < t <= q1)):
        continue
    p = [0.25, 0.5, 0.75][lvl]
    vals = [P('ge', n, p, k), P('gt', n, p, k), P('le', n, p, k)]
    if not far(vals, 0.05) or not all(0.001 < v < 0.999 for v in vals) or k >= n:
        continue
    g1 = [f'${int(100 * p)}\\,\\%$'] + [f'${int(100 * x)}\\,\\%$' for x in [0.25, 0.5, 0.75] if x != p]
    addgap(V, g1, [pc(v) for v in vals], mn=dm(mn), q1=dm(q1), me=dm(me), q3=dm(q3), mx=dm(mx), t=dm(t), n=n, k=k)
G.gap('tiefenabstand-boxplot-binomial', 'ms_abstandsmessung-b', 'Abstandsmessung', 3, 4, TAGS + ['boxplot', 'quartile', 'mindestens'], V, 53, 'Abstandsmessung', CB,
      f'''Bei einer Schwerpunktkontrolle wurden die Tiefenabstände (in Sekunden) von $1\\,000$ Fahrzeugen ermittelt und in einem Boxplot dargestellt: Minimum $[[o.mn]]$, erstes Quartil $[[o.q1]]$, Median $[[o.me]]$, drittes Quartil $[[o.q3]]$, Maximum $[[o.mx]]$.

Der größte Prozentsatz der Fahrzeuge, von dem man aus dem Boxplot mit Sicherheit ablesen kann, dass sie einen Tiefenabstand von mindestens $[[o.t]]$ Sekunden eingehalten haben, wird als Wahrscheinlichkeit $p$ für das Einhalten dieses Abstands angenommen. Es werden $[[o.n]]$ Messungen zufällig und unabhängig voneinander ausgewählt.

{GAPTXT}

Aus dem Boxplot liest man $p =$ **(1)** ab; die Wahrscheinlichkeit, dass mindestens $[[o.k]]$-mal der Abstand von $[[o.t]]$ Sekunden eingehalten wurde, beträgt **(2)**.''',
      'Mindestens $25\\,\\%$ der Werte liegen im Bereich vom dritten Quartil bis zum Maximum, mindestens $50\\,\\%$ ab dem Median, mindestens $75\\,\\%$ ab dem ersten Quartil. Danach $P(X \\ge [[o.k]])$ mit $X \\sim B([[o.n]]; p)$.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Psi-Tests b)
V = []
for n, fk, fj in grid([50, 40, 30, 60, 20, 24, 36, 44], [0.8, 0.7, 0.75], [0.4, 0.3, 0.45], n=72):
    k, j = round(n * fk), round(n * fj)
    s = lambda lo, hi: binsum(n, lo, hi, '0{,}5', '0{,}5', 'k')
    V.append({'n': n, 'k': k, 'j': j, 'l1': f'Die Versuchsperson erzielt mindestens ${k}$ Treffer.', 'l2': f'Die Versuchsperson erzielt höchstens ${j}$ Treffer.',
              'r1': f'${s(k, n)}$', 'r2': f'${s(0, j)}$', 'r3': f'${s(j, n)}$', 'r4': f'${s(0, k)}$'})
G.match('psi-test-summen-zuordnen', 'ms_psi-tests-b', 'Psi-Tests', 1, 2, TAGS + ['mindestens', 'hoechstens'], V, 56, 'Psi-Tests', CB,
        '''Eine Versuchsperson muss angeben, ob in einem Kabel Strom fließt oder nicht. Der Versuch wird $[[o.n]]$-mal durchgeführt. Es wird angenommen, dass die Versuchsperson keine besonderen Fähigkeiten besitzt und daher bei jeder Durchführung mit einer Wahrscheinlichkeit von $50\\,\\%$ einen Treffer erzielt.

Ordnen Sie den beiden Ereignissen jeweils die zutreffende Wahrscheinlichkeit zu.''',
        'Der Summationsindex $k$ läuft genau über die Trefferanzahlen, die zum Ereignis gehören.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]', nl=2, nr=4)

# ---------------------------------------------------------------- Lieblingsfarbe b)
V = []
for p, c in grid([0.07, 0.05, 0.1, 0.04, 0.08, 0.12, 0.06, 0.15], [0.9, 0.95, 0.99, 0.8], n=32):
    x = math.log(1 - c) / math.log(1 - p)
    N = math.ceil(x)
    addmc(V, [f'$n = {N}$', f'$n = {N - 1}$', f'$n = {math.ceil(c / p)}$', f'$n = {max(2, math.ceil(math.log(c) / math.log(1 - p)))}$'],
          pp=pct(p), cp=r(100 * c, 0), x=r(x, 2), N=N)
G.mc('lieblingsfarbe-mindestanzahl-befragte', 'ms_lieblingsfarbe-b', 'Lieblingsfarbe', 2, 3, TAGS + ['mindestens', 'gegenereignis', 'logarithmus'], V, 57, 'Lieblingsfarbe', CB,
     '''Die Wahrscheinlichkeit, dass eine zufällig ausgewählte Person Orange als Lieblingsfarbe nennt, beträgt $[[o.pp]]\\,\\%$. Unter $n$ befragten Personen soll mit einer Wahrscheinlichkeit von mindestens $[[o.cp]]\\,\\%$ mindestens $1$ Person sein, die Orange als Lieblingsfarbe nennt.

Kreuzen Sie die Anzahl $n$ an, die dafür mindestens befragt werden muss.''',
     'Ansatz: $1 - (1 - p)^n \\ge [[o.cp]]\\,\\%$, nach $n$ auflösen (Logarithmus; Achtung: Division durch eine negative Zahl dreht das Ungleichheitszeichen).',
     '$n \\ge [[o.x]]$, also mindestens [[o.A]]', calc=True)
