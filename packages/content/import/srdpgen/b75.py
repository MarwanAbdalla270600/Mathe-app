"""SRDP Binomialverteilung, S. 22–34 (restliche Einträge)."""
import sys, math, pathlib, itertools, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'mathago'))
from mcommon import r, distinct, addmc, addgap, add2, th, tablefig, GAPTXT, dm
from common import Gen

S = 'Wahrscheinlichkeit&Statistik/Binomialverteilung'
G = Gen(S, fmt='BHS_TEIL_A', grade=11, seed=7501)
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


# ---------------------------------------------------------------- Flugreisen c)
V = []
for n in [124, 150, 180, 98, 110, 136, 160, 200, 88, 76, 120, 140, 170, 190, 210, 230, 102, 116, 128, 144, 156, 168, 184]:
    w = [('höchstens', n - 2), ('mindestens', n - 1), ('genau', n - 2)]
    addgap(V, ['höchstens', 'mindestens', 'genau'], [f'${n - 2}$', f'${n - 1}$', f'${n}$'], n=n, n1=n - 1)
G.gap('flug-gebuchte-plaetze-ereignis-deuten', 'ms_flugreisen-c', 'Flugreisen', 2, 2, TAGS + ['gegenereignis'], V, 22, 'Flugreisen', CB,
      f'''Für einen Flug haben $[[o.n]]$ Personen jeweils einen Platz gebucht. Die gebuchten Plätze werden unabhängig voneinander jeweils mit der Wahrscheinlichkeit $p$ in Anspruch genommen. Für die Wahrscheinlichkeit des Ereignisses $E$ gilt:

$P(E) = 1 - \\binom{{[[o.n]]}}{{[[o.n1]]}} \\cdot p^{{[[o.n1]]}} \\cdot (1 - p) - \\binom{{[[o.n]]}}{{[[o.n]]}} \\cdot p^{{[[o.n]]}}$

{GAPTXT}

Das Ereignis $E$ ist: „Es werden **(1)** **(2)** der gebuchten Plätze in Anspruch genommen.“''',
      'Abgezogen werden die Fälle „genau $n - 1$“ und „genau $n$“ Plätze.',
      '$E$ ist das Gegenereignis von „mindestens $[[o.n1]]$“: [[o.g1a]] [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Aufnahmetest a)
V = []
for nq, m in grid([10, 12, 15, 20, 8, 25], [4, 3, 5], n=18):
    true = [f'Bei jeder Frage gibt es nur die beiden Ausgänge „richtig“ und „falsch“.',
            f'Die Wahrscheinlichkeit, eine Frage richtig zu beantworten, ist bei jeder Frage gleich $\\frac{{1}}{{{m}}}$.',
            'Die Antworten werden unabhängig voneinander angekreuzt.']
    false = [f'Die Wahrscheinlichkeit für eine richtige Antwort beträgt bei jeder Frage $\\frac{{1}}{{{nq}}}$.',
             'Die Anzahl der richtigen Antworten ist bei jedem Test gleich.',
             f'Es gibt genau ${m}$ mögliche Ausgänge für die Anzahl der richtigen Antworten.',
             'Jede Frage wird mit Wahrscheinlichkeit $\\frac{1}{2}$ richtig beantwortet, weil es nur „richtig“ und „falsch“ gibt.']
    for _ in range(3):
        add2(V, R, true, false, nq=nq, m=m)
G.mc2('aufnahmetest-gruende-binomialverteilung', 'ms_aufnahmetest-a', 'Aufnahmetest', 1, 2, TAGS + ['modellannahmen'], V, 25, 'Aufnahmetest', CB,
      '''Bei einem Aufnahmetest werden $[[o.nq]]$ Multiple-Choice-Fragen gestellt; für jede Frage gibt es $[[o.m]]$ Antwortmöglichkeiten, von denen genau eine richtig ist. Ein Kandidat kreuzt alle Antworten zufällig und unabhängig voneinander an.

Kreuzen Sie die beiden Aussagen an, die begründen, dass die Anzahl der richtig beantworteten Fragen binomialverteilt ist.''',
      'Binomialverteilung: feste Anzahl unabhängiger Versuche mit je zwei Ausgängen und gleichbleibender Erfolgswahrscheinlichkeit.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=False)

# ---------------------------------------------------------------- Deepfakes a)
prob_task('deepfakes-mindestens-haelfte', 'Deepfakes', 25, 'a',
          [(n, p, n // 2, {'pp': pct(p)}) for n in [10, 12, 14, 16, 20, 8] for p in [0.48, 0.45, 0.52, 0.4, 0.55]], 'ge',
          'Bei einem Experiment kann eine Testperson vorgelegte Fotos unabhängig voneinander mit einer Wahrscheinlichkeit von jeweils $[[o.pp]]\\,\\%$ richtig als real bzw. als Deepfake einstufen. Ihr werden $[[o.n]]$ Fotos vorgelegt.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass die Testperson mindestens die Hälfte der Fotos richtig einstuft.',
          ['mindestens'], '„Mindestens die Hälfte“: $X \\ge [[o.k]]$.')

# ---------------------------------------------------------------- Teesalon c)
prob_task('teesalon-kuchen-hoechstens', 'Teesalon', 25, 'c',
          [(n, p, k, {'pp': pct(p)}) for n in [12, 10, 15, 14] for p in [0.54, 0.5, 0.6, 0.45] for k in [5, 4, 6]], 'le',
          'Im Gastronomiebereich eines Teesalons bestellen $[[o.pp]]\\,\\%$ der Gäste, die Tee bestellen, auch Kuchen.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass bei $[[o.n]]$ unabhängigen Teebestellungen höchstens $[[o.k]]$-mal auch Kuchen bestellt wird.',
          ['hoechstens'], '„Höchstens $[[o.k]]$“: $X \\le [[o.k]]$, also $0$ bis $[[o.k]]$ einschließlich.')

# ---------------------------------------------------------------- Tomaten d)
prob_task('tomaten-saatgut-keimen-hoechstens', 'Tomaten', 26, 'd',
          [(n, p, k, {'pp': pct(p)}) for n in [100, 80, 120, 150] for p in [0.93, 0.9, 0.95, 0.92] for k in [round(n * p) - 5, round(n * p) - 3, round(n * p) - 2]], 'le',
          'Jedes einzelne Korn eines Tomatensaatguts keimt unabhängig von den anderen Körnern mit einer Wahrscheinlichkeit von $[[o.pp]]\\,\\%$.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass bei einer Zufallsstichprobe von $[[o.n]]$ Körnern höchstens $[[o.k]]$ Körner keimen.',
          ['hoechstens'], '$X$ … Anzahl der keimenden Körner, $X \\le [[o.k]]$.')

# ---------------------------------------------------------------- Raucherentwöhnung a)
V = []
for n, k, p in grid([10, 12, 8, 15, 9], [8, 7, 6, 3, 2], [0.6, 0.7, 0.4, 0.3, 0.75], n=125):
    if k >= n:
        continue
    pp, qq = dm(p), dm(round(1 - p, 2))
    t = lambda a, b, kk, ex: f'$P(E) = \\binom{{{n}}}{{{kk}}} \\cdot {a}^{{{ex}}} \\cdot {b}^{{{n - ex}}}$'
    addmc(V, [t(pp, qq, k, k), t(qq, pp, k, k), f'$P(E) = 1 - \\binom{{{n}}}{{{k}}} \\cdot {pp}^{{{k}}} \\cdot {qq}^{{{n - k}}}$', t(pp, qq, n - k, n - k)],
          n=n, k=k, pp=pct(p))
G.mc('raucherentwoehnung-binomialausdruck', 'ms_raucherentwoehnung-a', 'Raucherentwöhnung', 1, 2, TAGS + ['binomialkoeffizient'], V, 26, 'Raucherentwöhnung', CB,
     '''$[[o.n]]$ Raucher führen unabhängig voneinander eine Entwöhnungskur durch; die Kur ist jeweils mit einer Wahrscheinlichkeit von $[[o.pp]]\\,\\%$ erfolgreich.

Kreuzen Sie den zutreffenden Ausdruck für die Wahrscheinlichkeit des Ereignisses $E$ an: „Bei genau $[[o.k]]$ Rauchern ist die Kur erfolgreich.“''',
     '$P(X = k) = \\binom{n}{k} \\cdot p^k \\cdot (1 - p)^{n - k}$ mit $p$ … Erfolgswahrscheinlichkeit.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Lern-App a)
V = []
for p, n, m in grid([0.78, 0.8, 0.72, 0.65, 0.85, 0.7], [25, 20, 30, 40, 50], [5, 4, 6], n=90):
    q = round(1 - p, 2)
    g1 = [f'${r(n * q, 2)}$', f'${r(n * p, 2)}$', f'${r(n * p * q, 2)}$']
    g2 = [f'$1 - {dm(q)}^{{{m}}}$', f'$1 - {dm(p)}^{{{m}}}$', f'${dm(q)}^{{{m}}}$']
    addgap(V, g1, g2, pp=pct(p), n=n, m=m)
G.gap('lern-app-erwartungswert-mindestens-eine', 'ms_lern-app-a', 'Lern-App', 1, 3, TAGS + ['erwartungswert', 'gegenereignis'], V, 26, 'Lern-App', CB,
      f'''In einer Lern-App enthält eine zufällig ausgewählte Übung mit einer Wahrscheinlichkeit von $[[o.pp]]\\,\\%$ Multiple-Choice-Aufgaben.

{GAPTXT}

Für ein Arbeitspaket aus $[[o.n]]$ zufällig ausgewählten Übungen beträgt der Erwartungswert für die Anzahl der Übungen **ohne** Multiple-Choice-Aufgaben **(1)**; die Wahrscheinlichkeit, dass von $[[o.m]]$ zufällig ausgewählten Übungen mindestens eine Multiple-Choice-Aufgaben enthält, ist **(2)**.''',
      'Erwartungswert $n \\cdot p$ mit der Wahrscheinlichkeit für „ohne Multiple-Choice“. „Mindestens eine“: Gegenereignis „keine“.',
      '(1) $[[o.n]] \\cdot (1 - [[o.pp]]\\,\\%)$: [[o.g1a]]; (2) $1 - P(\\text{keine})$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Sonnenblumen c)
V = []
for n in range(6, 31):
    g1 = [f'$\\binom{{{n}}}{{1}} \\cdot p \\cdot (1 - p)^{{{n - 1}}} + (1 - p)^{{{n}}}$', f'$\\binom{{{n}}}{{1}} \\cdot p \\cdot (1 - p)^{{{n - 1}}}$', f'$1 - \\binom{{{n}}}{{{n - 1}}} \\cdot p^{{{n - 1}}} \\cdot (1 - p)$']
    g2 = [f'$\\binom{{{n}}}{{{n - 1}}} \\cdot p^{{{n - 1}}} \\cdot (1 - p)$', f'$1 - \\binom{{{n}}}{{{n - 1}}} \\cdot p^{{{n - 1}}} \\cdot (1 - p)$', f'$\\binom{{{n}}}{{{n - 1}}} \\cdot p \\cdot (1 - p)^{{{n - 1}}}$']
    addgap(V, g1, g2, n=n, n1=n - 1)
G.gap('sonnenblumen-kerne-ausdruecke', 'ms_sonnenblumen-c', 'Sonnenblumen', 2, 2, TAGS + ['binomialkoeffizient', 'hoechstens'], V, 27, 'Sonnenblumen', CB,
      f'''In einer Gärtnerei werden in jede Kiste $[[o.n]]$ Sonnenblumenkerne eingesetzt. Jeder Kern keimt unabhängig von den anderen mit einer Wahrscheinlichkeit $p$.

{GAPTXT}

Die Wahrscheinlichkeit, dass in einer Kiste höchstens $1$ Kern keimt, ist **(1)**; die Wahrscheinlichkeit, dass genau $[[o.n1]]$ Kerne keimen, ist **(2)**.''',
      '„Höchstens 1“ $=$ „genau 0“ oder „genau 1“. Bei „genau $k$“ steht $p$ hoch $k$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Mit Pfeil und Bogen b)
V = []
for p, n, k in grid([0.8, 0.75, 0.85, 0.7, 0.9], [20, 15, 25, 30], [17, 12, 21, 13, 18, 23], n=120):
    if k >= n or k < n * 0.6:
        continue
    q = round(1 - p, 2)
    g1 = ['bei $n$ Schüssen mindestens einmal den schwarzen Bereich trifft', 'bei $n$ Schüssen nie den schwarzen Bereich trifft', 'bei $n$ Schüssen jedes Mal den schwarzen Bereich trifft']
    v = [P('ge', n, p, k), P('gt', n, p, k), P('le', n, p, k)]
    if not far(v, 0.04):
        continue
    addgap(V, g1, [pc(x) for x in v], pp=dm(p), qq=dm(q), n=n, k=k)
G.gap('bogenschuetze-ereignis-mindestens', 'ms_mit-pfeil-und-bogen-b', 'Mit Pfeil und Bogen', 2, 3, TAGS + ['gegenereignis', 'mindestens'], V, 27, 'Mit Pfeil und Bogen', CB,
      f'''Ein Bogenschütze trifft bei jedem Schuss unabhängig von den anderen Schüssen mit der Wahrscheinlichkeit $p = [[o.pp]]$ den schwarzen Bereich der Zielscheibe.

{GAPTXT}

Mit $P(E) = 1 - [[o.qq]]^n$ wird die Wahrscheinlichkeit berechnet, dass der Schütze **(1)**; die Wahrscheinlichkeit, bei $[[o.n]]$ Schüssen mindestens $[[o.k]]$-mal zu treffen, beträgt **(2)**.''',
      '$[[o.qq]]^n$ ist die Wahrscheinlichkeit für $n$ Fehlschüsse. „Mindestens $[[o.k]]$“: $X \\ge [[o.k]]$.',
      '(1) Gegenereignis von „kein Treffer“: [[o.g1a]]; (2) $P(X \\ge [[o.k]])$: [[o.g2a]]', calc=True)

# ---------------------------------------------------------------- Erkältung b)
V = []
for p, n in grid([0.2, 0.25, 0.1, 0.15, 0.3, 0.35, 0.4], [10, 8, 12, 15, 6], n=80):
    pp, qq = dm(p), dm(round(1 - p, 2))
    g1 = [f'$1 - {qq}^{{{n}}}$', f'$1 - {pp}^{{{n}}}$', f'${pp} \\cdot {qq}^{{{n - 1}}}$']
    g2 = [f'${n} \\cdot {pp} \\cdot {qq}^{{{n - 1}}}$', f'${pp} \\cdot {qq}^{{{n - 1}}}$', f'$1 - {qq}^{{{n}}}$']
    addgap(V, g1, g2, pq=pct(p), n=n)
G.gap('erkaeltung-fieber-mindestens-genau-eine', 'ms_erkaeltung-b', 'Erkältung', 1, 2, TAGS + ['gegenereignis'], V, 28, 'Erkältung', CB,
      f'''$[[o.pq]]\\,\\%$ der erkälteten Personen haben während der Erkältung auch Fieber.

{GAPTXT}

Die Wahrscheinlichkeit, dass in einer Zufallsstichprobe von $[[o.n]]$ erkälteten Personen mindestens $1$ Person Fieber hat, ist **(1)**; die Wahrscheinlichkeit, dass genau $1$ Person Fieber hat, ist **(2)**.''',
      '„Mindestens 1“ über das Gegenereignis „keine“. Bei „genau 1“ gibt es $\\binom{n}{1} = n$ mögliche Positionen.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Darts d)
V = []
for n in range(4, 15):
    for k in [n - 1, n - 2]:
        terms = [f'\\binom{{{n}}}{{{i}}} \\cdot p^{{{i}}} \\cdot (1 - p)^{{{n - i}}}' if i < n else f'p^{{{n}}}' for i in range(k, n + 1)]
        terms = [t.replace('(1 - p)^{1}', '(1 - p)') for t in terms]
        e1 = '$' + ' + '.join(terms) + '$'
        e2 = '$1 - ' + ' - '.join(terms) + '$'
        g1 = [f'mindestens ${k}$-mal', f'höchstens ${k}$-mal', f'mindestens ${k - 1}$-mal']
        g2 = [f'höchstens ${k - 1}$-mal', f'mindestens ${k - 1}$-mal', f'höchstens ${k}$-mal']
        addgap(V, g1, g2, n=n, e1=e1, e2=e2)
G.gap('darts-bulls-eye-ausdruecke-deuten', 'ms_darts-d', 'Darts', 2, 2, TAGS + ['gegenereignis', 'mindestens'], V, 29, 'Darts', CB,
      f'''Ein Spieler wirft $[[o.n]]$-mal hintereinander auf eine Dartscheibe. Die Wahrscheinlichkeit, das Bull's Eye zu treffen, beträgt bei jedem Wurf $p$.

{GAPTXT}

Mit [[o.e1]] wird die Wahrscheinlichkeit berechnet, dass der Spieler **(1)** das Bull's Eye trifft; mit [[o.e2]] die Wahrscheinlichkeit, dass er es **(2)** trifft.''',
      'Der erste Ausdruck addiert die Fälle „genau $k$“ bis „genau $n$“ Treffer; der zweite ist das Gegenereignis.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Sauna d)
V = []
for p, (wd, wt) in grid([0.9, 0.8, 0.85, 0.95, 0.75, 0.7], [('Mittwoch', 'Mittwochen'), ('Montag', 'Montagen'), ('Freitag', 'Freitagen'), ('Sonntag', 'Sonntagen')], n=24):
    q = dm(round(1 - p, 2))
    addmc(V, [f'Sie besucht an mindestens einem der $n$ {wt} die Sauna.', f'Sie besucht an keinem der $n$ {wt} die Sauna.',
              f'Sie besucht an allen $n$ {wt} die Sauna.', f'Sie besucht an genau einem der $n$ {wt} die Sauna.'], pp=pct(p), q=q, wd=wd)
G.mc('sauna-termine-ereignis-beschreiben', 'ms_sauna-d', 'Sauna', 1, 2, TAGS + ['gegenereignis'], V, 29, 'Sauna', CB,
     '''Frau Maier nimmt sich vor, im Winter an jedem [[o.wd]] die Sauna zu besuchen. Sie nimmt diese Termine unabhängig voneinander mit jeweils $[[o.pp]]\\,\\%$ Wahrscheinlichkeit wahr. Man betrachtet $n$ Wochen.

Kreuzen Sie das Ereignis $E$ an, dessen Wahrscheinlichkeit mit $P(E) = 1 - [[o.q]]^n$ berechnet werden kann.''',
     '$[[o.q]]^n$ ist die Wahrscheinlichkeit, an keinem der $n$ Termine zu gehen.',
     'Gegenereignis von „kein Besuch“: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Sicherheit auf dem Schulweg a)
prob_task('schulweg-tempolimit-mehr-als-haelfte', 'Sicherheit auf dem Schulweg', 29, 'a',
          [(n, p, n // 2, {'pp': pct(p)}) for n in [20, 16, 24, 30, 18, 12, 14, 22, 26] for p in [0.26, 0.3, 0.35, 0.4, 0.45, 0.38]], 'gt',
          'Vor einer Schule ist bekannt, dass sich Kfz-Lenker/innen mit einer Wahrscheinlichkeit von nur $[[o.pp]]\\,\\%$ an das Tempolimit halten.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass sich von $[[o.n]]$ zufällig ausgewählten Kfz-Lenkerinnen und -Lenkern mehr als die Hälfte an das Tempolimit hält.',
          ['mehr-als'], '„Mehr als die Hälfte“: $X > [[o.k]]$, also $X \\ge [[o.k]] + 1$.')

# ---------------------------------------------------------------- Fahrscheine b)
V = []
for n, p, k in grid([300, 200, 250, 400, 150], [0.025, 0.02, 0.03, 0.05], [2, 3], n=40):
    q = dm(round(1 - p, 3))
    pp = dm(p)
    e1 = f'$\\binom{{{n}}}{{{k}}} \\cdot {q}^{{{n - k}}} \\cdot {pp}^{{{k}}}$'
    e2 = '$1 - ' + ' - '.join(f'\\binom{{{n}}}{{{i}}} \\cdot {q}^{{{n - i}}} \\cdot {pp}^{{{i}}}' for i in range(k - 1, -1, -1)) + '$'
    g1 = [f'genau ${k}$-mal kontrolliert', f'genau ${k}$-mal nicht kontrolliert', f'mindestens ${k}$-mal kontrolliert']
    g2 = [f'mindestens ${k}$-mal kontrolliert', f'mindestens ${k}$-mal nicht kontrolliert', f'höchstens ${k - 1}$-mal kontrolliert']
    addgap(V, g1, g2, n=n, pq=dm(round(100 * p, 1)), e1=e1, e2=e2)
G.gap('fahrscheine-kontrolle-ausdruecke', 'ms_fahrscheine-b', 'Fahrscheine', 2, 3, TAGS + ['binomialkoeffizient', 'gegenereignis'], V, 30, 'Fahrscheine', CB,
      f'''Bei einer Fahrt mit einer U-Bahn-Linie wird man mit einer Wahrscheinlichkeit von $[[o.pq]]\\,\\%$ kontrolliert. Eine Person fährt $[[o.n]]$-mal mit dieser Linie.

{GAPTXT}

[[o.e1]] ist die Wahrscheinlichkeit, dass die Person **(1)** wird; [[o.e2]] ist die Wahrscheinlichkeit, dass sie **(2)** wird.''',
      'Der Exponent der Kontrollwahrscheinlichkeit gibt die Anzahl der Kontrollen an; „$1 - \\dots$“ deutet auf ein Gegenereignis hin.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Kontrolle der Geschwindigkeit a)
V = []
for n, p in grid([1500, 1200, 800, 2000, 1000, 600], [0.04, 0.05, 0.03, 0.06, 0.02], n=30):
    pp, qq = dm(p), dm(round(1 - p, 2))
    t = lambda b, a1, a2: f'$P(X = a) = {b} \\cdot {a1}^a \\cdot {a2}^{{{n} - a}}$'
    addmc(V, [t(f'\\binom{{{n}}}{{a}}', pp, qq), t(f'\\binom{{{n}}}{{a}}', qq, pp), t('', pp, qq).replace('=  \\cdot', '='), t(f'\\binom{{a}}{{{n}}}', pp, qq)],
          n=th(n), pq=pct(p))
G.mc('geschwindigkeit-formel-genau-a', 'ms_kontrolle-der-geschwindigkeit-a', 'Kontrolle der Geschwindigkeit', 1, 2, TAGS + ['binomialkoeffizient'], V, 30, 'Kontrolle der Geschwindigkeit', CB,
     '''Die Wahrscheinlichkeit, dass auf einem Autobahnabschnitt ein Fahrzeug mit überhöhter Geschwindigkeit unterwegs ist, beträgt $[[o.pq]]\\,\\%$. Eine Zufallsstichprobe von $[[o.n]]$ Fahrzeugen wird überprüft; $X$ ist die Anzahl der zu schnellen Fahrzeuge.

Kreuzen Sie die Formel für die Wahrscheinlichkeit an, dass genau $a$ Fahrzeuge zu schnell sind.''',
     '$P(X = k) = \\binom{n}{k} \\cdot p^k \\cdot (1 - p)^{n - k}$.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Wahlmöglichkeiten beim Fliegen b)
V = []
for q, gr in grid([0.99, 0.95, 0.9, 0.98, 0.97, 0.999], [('das vegetarische Gericht', 'vegetarische'), ('ein veganes Gericht', 'vegane'), ('Tee statt Kaffee', 'Tee-'), ('das Fischgericht', 'Fisch-'), ('ein Kindermenü', 'Kinder-')], n=30):
    qq, cc = dm(q), dm(round(1 - q, 3))
    addmc(V, [f'$1 - (1 - p)^n = {qq}$', f'$(1 - p)^n = {qq}$', f'$1 - (1 - p)^n = {cc}$', f'$1 - p^n = {qq}$'], g=gr[0], qq=qq, qp=dm(round(100 * q, 1)))
G.mc('fliegen-mindestens-einer-gleichung', 'ms_wahlmoeglichkeiten-beim-fliegen-b', 'Wahlmöglichkeiten beim Fliegen', 1, 2, TAGS + ['mindestens', 'gegenereignis'], V, 31, 'Wahlmöglichkeiten beim Fliegen', CB,
     '''Auf einem Flug wählt ein Fluggast mit der Wahrscheinlichkeit $p$ [[o.g]]; die Wahl jedes Fluggastes ist unabhängig von den anderen. Die Wahrscheinlichkeit, dass mindestens einer von insgesamt $n$ Fluggästen [[o.g]] wählt, beträgt $[[o.qp]]\\,\\%$.

Kreuzen Sie die zutreffende Gleichung an.''',
     '„Mindestens einer“ $= 1 - P(\\text{keiner})$; $P(\\text{keiner}) = (1 - p)^n$.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Würfelspiele d)
prob_task('pat-cha-wuerfel-mindestens', 'Würfelspiele', 31, 'd',
          [(n, 1 / 6, k, {}) for n in range(5, 17) for k in [3, 2, 4, 5]], 'ge',
          'Ein Würfelspiel wird mit $[[o.n]]$ fairen Würfeln gespielt. Jede Spielerin/jeder Spieler setzt auf eine der $6$ Augenzahlen und gewinnt, wenn mindestens $[[o.k]]$ der $[[o.n]]$ Würfel die gesetzte Zahl zeigen. Martin setzt auf die Augenzahl $6$.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass Martin gewinnt.',
          ['wuerfel', 'mindestens'], '$X$ … Anzahl der Würfel mit Augenzahl 6, $X \\sim B([[o.n]]; \\frac{1}{6})$, gesucht $P(X \\ge [[o.k]])$.')

# ---------------------------------------------------------------- Fußball b)
prob_task('elfmeter-genau-verwandelt', 'Fußball', 32, 'b',
          [(n, p, k, {'pp': pct(p)}) for n in [5, 6, 8, 10] for p in [0.8, 0.75, 0.7, 0.85] for k in [n - 1, n - 2]], 'eq',
          'Eine Mannschaft verwandelt $[[o.pp]]\\,\\%$ der Elfmeter.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass die Mannschaft genau $[[o.k]]$ von $[[o.n]]$ Elfmetern verwandelt (Binomialverteilung).',
          ['genau'], '$P(X = [[o.k]]) = \\binom{[[o.n]]}{[[o.k]]} \\cdot p^{[[o.k]]} \\cdot (1 - p)^{[[o.n]] - [[o.k]]}$.')

# ---------------------------------------------------------------- Äpfel d)
prob_task('aepfel-wurmstichig-hoechstens', 'Äpfel', 32, 'd',
          [(n, 1 / d, k, {'d': d}) for n in [200, 150, 300, 250] for d in [30, 25, 40, 50] for k in [5, 4, 6, 8]], 'le',
          'Aus Erfahrung ist bekannt, dass $\\frac{1}{[[o.d]]}$ aller Äpfel einer Lieferung wurmstichig ist.',
          'Kreuzen Sie die Wahrscheinlichkeit an, dass in einer Zufallsstichprobe von $[[o.n]]$ Äpfeln höchstens $[[o.k]]$ Äpfel wurmstichig sind.',
          ['hoechstens'], '$X \\sim B([[o.n]]; \\frac{1}{[[o.d]]})$, gesucht $P(X \\le [[o.k]])$.')

# ---------------------------------------------------------------- Vergnügungspark (2) c)
V = []
for n, k in grid([10, 12, 8, 15, 9, 20], [3, 2, 4, 5], n=24):
    addmc(V, [f'Genau ${k}$ der ${n}$ Personen nutzen die Attraktion.', f'Genau ${n - k}$ der ${n}$ Personen nutzen die Attraktion.',
              f'Höchstens ${k}$ der ${n}$ Personen nutzen die Attraktion.', f'Mindestens ${n - k}$ der ${n}$ Personen nutzen die Attraktion.'], n=n, k=k, nk=n - k)
G.mc('vergnuegungspark-ereignis-zum-ausdruck', 'ms_vergnuegungspark-2-c', 'Vergnügungspark (2)', 1, 2, TAGS + ['binomialkoeffizient'], V, 33, 'Vergnügungspark', CB,
     '''Eine bestimmte Attraktion eines Vergnügungsparks wird von jeder Person mit der Wahrscheinlichkeit $p$ genutzt. Es werden $[[o.n]]$ Personen zufällig ausgewählt.

Kreuzen Sie das Ereignis $E$ an, für dessen Wahrscheinlichkeit $P(E) = \\binom{[[o.n]]}{[[o.k]]} \\cdot p^{[[o.k]]} \\cdot (1 - p)^{[[o.nk]]}$ gilt.''',
     'Der Exponent von $p$ gibt die Anzahl der Personen an, die die Attraktion nutzen.',
     'Richtig ist: [[o.A]]', calc=False)

# ---------------------------------------------------------------- Vernetzte Welt c)
V = []
for p, n in grid([0.02, 0.01, 0.03, 0.05, 0.015], [10, 8, 12, 20, 15, 25], n=30):
    v = [1 - (1 - p) ** n, p ** n, n * p * (1 - p) ** (n - 1), (1 - p) ** n]
    if not far(v, 0.04):
        continue
    addmc(V, [pc(x) if x > 1e-4 else f'$\\approx {dm(float(f"{x:.2e}".split("e")[0]))} \\cdot 10^{{{int(f"{x:.2e}".split("e")[1])}}}$' for x in v], pp=pct(p), n=n)
G.mc('vernetzte-bauteile-systemausfall', 'ms_vernetzte-welt-c', 'Vernetzte Welt', 1, 2, TAGS + ['mindestens', 'gegenereignis'], V, 33, 'Vernetzte Welt', CB,
     '''Die Bauteile eines elektronischen Systems haben innerhalb eines Jahres unabhängig voneinander eine Ausfallwahrscheinlichkeit von $[[o.pp]]\\,\\%$. Das System fällt aus, wenn mindestens $1$ Bauteil ausfällt.

Kreuzen Sie die Wahrscheinlichkeit an, dass ein System aus $[[o.n]]$ vernetzten Bauteilen innerhalb eines Jahres ausfällt.''',
     'Gegenereignis: kein Bauteil fällt aus, Wahrscheinlichkeit $(1 - p)^n$.',
     '$1 - (1 - [[o.pp]]\\,\\%)^{[[o.n]]}$: [[o.A]]', calc=True)

# ---------------------------------------------------------------- Teilchenbeschleuniger b)
V = []
for n, k, p, N in grid([500, 400, 600, 300], [2, 3, 1, 4], [0.034, 0.025, 0.04, 0.018], [1000, 2000, 500, 1500], n=120):
    g1 = [f'bei ${n}$ Kollisionen genau ${k}$ Teilchen dieses Typs entstehen', f'bei ${n}$ Kollisionen höchstens ${k}$ Teilchen dieses Typs entstehen', f'bei ${n}$ Kollisionen genau ${n - k}$ Teilchen dieses Typs entstehen']
    g2 = [f'${r(N * p, 1)}$', f'${r(n * p, 1)}$', f'${r(N * p * (1 - p), 2)}$']
    if not far([N * p, n * p, N * p * (1 - p)], 0.03):
        continue
    addgap(V, g1, g2, n=n, k=k, nk=n - k, pp=dm(p), qq=dm(round(1 - p, 3)), N=th(N), pq=dm(round(100 * p, 1)))
G.gap('teilchen-kollision-ereignis-erwartungswert', 'ms_teilchenbeschleuniger-b', 'Teilchenbeschleuniger', 1, 3, TAGS + ['erwartungswert', 'binomialkoeffizient'], V, 34, 'Teilchenbeschleuniger', CB,
      f'''Die Wahrscheinlichkeit, dass bei einer Kollision im Teilchenbeschleuniger ein Teilchen eines bestimmten Typs entsteht, beträgt $[[o.pq]]\\,\\%$.

{GAPTXT}

Mit $P(E) = \\binom{{[[o.n]]}}{{[[o.k]]}} \\cdot [[o.pp]]^{{[[o.k]]}} \\cdot (1 - [[o.pp]])^{{[[o.nk]]}}$ wird die Wahrscheinlichkeit berechnet, dass **(1)**; bei $[[o.N]]$ Kollisionen entstehen im Mittel **(2)** dieser Teilchen.''',
      'Exponent von $[[o.pp]]$: Anzahl der entstandenen Teilchen. Erwartungswert $= n \\cdot p$.',
      '(1) [[o.g1a]]; (2) $[[o.N]] \\cdot [[o.pp]]$: [[o.g2a]]', calc=True)
