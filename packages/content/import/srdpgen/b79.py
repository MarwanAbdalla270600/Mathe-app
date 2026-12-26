"""SRDP Statistik (Sammlung „Statistik“), S. 28–50 (restliche Einträge)."""
import sys, math, pathlib, itertools, re, statistics as st
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'mathago'))
from mcommon import r, distinct, addmc, addgap, add2, th, GAPTXT, dm, tablefig, boxfig, barsfig
from common import Gen

S = 'Wahrscheinlichkeit&Statistik/Statistik'
G = Gen(S, fmt='BHS_TEIL_A', grade=10, seed=7901)
GA = Gen(S, fmt='AHS_TYP_2', grade=12, seed=7902)
R = G.R
TAGS = ['statistik']
CB = ['A5 5.2']
Q = ['mi', 'q1', 'md', 'q3', 'ma']


def ref(title, letter):
    return 'ms_' + re.sub(r'[^a-z0-9]+', '-', title.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')).strip('-') + f'-{letter}'


def one_of_five(V, true, false, **kw):
    true, false = list(dict.fromkeys(true)), [f for f in dict.fromkeys(false) if f not in true]
    if true and len(false) >= 4:
        t, f = R.choice(true), R.sample(false, 4)
        V.append({**kw, 'A': t, 'B': f[0], 'C': f[1], 'D': f[2], 'E': f[3]})


def four_of_five_true(V, true, false, **kw):
    """„nicht zutreffend“: A falsch, B–E wahr."""
    true, false = list(dict.fromkeys(true)), [f for f in dict.fromkeys(false) if f not in true]
    if false and len(true) >= 4:
        f, t = R.choice(false), R.sample(true, 4)
        V.append({**kw, 'A': f, 'B': t[0], 'C': t[1], 'D': t[2], 'E': t[3]})


def five():
    mi = R.randint(45, 60)
    q1 = mi + R.randint(1, 6)
    md = q1 + R.randint(2, 7)
    q3 = md + R.randint(2, 8)
    ma = q3 + R.randint(3, 12)
    return [mi, q1, md, q3, ma]


# ---------------------------------------------------------------- Kosmetikartikel b)
V = []
for _ in range(400):
    M, W = five(), five()
    if len({M[0], W[0]}) < 2 or M[2] == W[2] or M[3] == W[3] or M[4] - M[0] == W[4] - W[0]:
        continue
    true, false = [], []
    (true if W[4] - W[0] < M[4] - M[0] else false).append('Die Spannweite des Alters der weiblichen Kunden ist kleiner als diejenige der männlichen Kunden.')
    (true if W[4] - W[0] > M[4] - M[0] else false).append('Die Spannweite des Alters der männlichen Kunden ist kleiner als diejenige der weiblichen Kunden.')
    (true if M[0] < W[0] else false).append('Die jüngste Person, die den Kosmetikartikel gekauft hat, ist männlich.')
    (true if W[0] < M[0] else false).append('Die jüngste Person, die den Kosmetikartikel gekauft hat, ist weiblich.')
    (true if M[2] > W[2] else false).append('Der Median des Alters der männlichen Kunden ist größer als derjenige der weiblichen Kunden.')
    (true if W[3] > M[3] else false).append('Das 3. Quartil des Alters der weiblichen Kunden ist größer als dasjenige der männlichen Kunden.')
    x = R.choice([W[1], W[2], W[3]])
    (true if x < W[2] else false).append(f'Mehr als die Hälfte der weiblichen Kunden ist älter als ${x}$ Jahre.')
    false.append(f'Genau $25\\,\\%$ der männlichen Kunden sind jünger als ${M[0]}$ Jahre.')
    false.append(f'Höchstens $50\\,\\%$ der männlichen Kunden sind zwischen ${M[1]}$ und ${M[3]}$ Jahre alt.')
    kw = {f'm{q}': v for q, v in zip(Q, M)}
    kw.update({f'w{q}': v for q, v in zip(Q, W)})
    one_of_five(V, true, false, **kw)
    if len(V) >= 60:
        break
G.mc('kosmetik-kundenalter-zwei-boxplots', ref('Kosmetikartikel', 'b'), 'Kosmetikartikel', 1, 2, TAGS + ['boxplot', 'quartile'], V, 28, 'Kosmetikartikel', CB,
     '''Ein bestimmter Kosmetikartikel wurde sowohl von männlichen als auch von weiblichen Kunden gekauft. Eine Erhebung zum Alter aller Kunden ist in der nachstehenden Abbildung in Form zweier Boxplots zusammengefasst.

Kreuzen Sie die zutreffende Aussage an.''',
     'Minimum, Quartile und Maximum ablesen. „Mehr als die Hälfte älter als $x$“ ist nur sicher, wenn $x$ unter dem Median liegt.',
     'Richtig ist: [[o.A]]', calc=False, keys='ABCDE',
     figs=boxfig([('männliche Kunden', 'm'), ('weibliche Kunden', 'w')], ('40', '100'), 5, 'Zwei Boxplots zum Alter in Jahren: männliche Kunden mit Minimum [[o.mmi]], Quartilen [[o.mq1]], [[o.mmd]], [[o.mq3]] und Maximum [[o.mma]]; weibliche Kunden mit Minimum [[o.wmi]], Quartilen [[o.wq1]], [[o.wmd]], [[o.wq3]] und Maximum [[o.wma]].', unit='Jahre'))

# ---------------------------------------------------------------- Pflanzenschutzmittel b)
V = []
for _ in range(400):
    h = [R.randint(1, 11) for _ in range(6)]
    n = sum(h)
    mean = sum((i + 1) * c for i, c in enumerate(h)) / n
    data = sorted(v for i, c in enumerate(h) for v in [i + 1] * c)
    vals = [mean, 3.5, n / 6, st.median(data)]
    if len({r(v, 2) for v in vals}) == 4 and abs(mean - st.median(data)) > 0.15:
        addmc(V, [f'$\\approx {r(v, 2)}$' for v in vals], n=n, **{f'h{i}': c for i, c in enumerate(h)})
    if len(V) >= 60:
        break
G.mc('marillen-rueckstaende-mittelwert-haeufigkeit', ref('Pflanzenschutzmittel', 'b'), 'Pflanzenschutzmittel', 1, 2, TAGS + ['arithmetisches-mittel', 'haeufigkeitstabelle'], V, 29, 'Pflanzenschutzmittel', CB,
     '''Es wurden insgesamt $[[o.n]]$ Proben von Marillen auf Rückstände von Pflanzenschutzmitteln untersucht (siehe nachstehende Tabelle).

Kreuzen Sie das arithmetische Mittel der Anzahl der festgestellten Pflanzenschutzmittel pro Probe an.''',
     'Gewichtetes Mittel: $\\bar x = \\frac{1 \\cdot h_1 + 2 \\cdot h_2 + \\dots + 6 \\cdot h_6}{[[o.n]]}$.',
     'Richtig ist [[o.A]]', calc=True,
     figs=tablefig(['Anzahl der Pflanzenschutzmittel pro Probe', 'Anzahl der Proben'], [[str(i + 1), f'[[o.h{i}]]'] for i in range(6)]))

# ---------------------------------------------------------------- Pendlersituation in Österreich a)
CL = ['$\\lbrack 0; 1 \\lbrack$', '$\\lbrack 1; 5 \\lbrack$', '$\\lbrack 5; 10 \\lbrack$', '$\\lbrack 10; 20 \\lbrack$', '$\\lbrack 20; 50 \\lbrack$', '$\\lbrack 50; \\infty \\lbrack$']
V = []
for _ in range(600):
    c = [R.randint(30, 160) for _ in range(6)]
    n = sum(c)
    cum = list(itertools.accumulate(c))
    def cls(pos):
        return next(i for i, x in enumerate(cum) if x >= pos)
    m, q3 = cls(n / 2), cls(3 * n / 4)
    if m == q3 or any(abs(x - n / 2) < 3 or abs(x - 3 * n / 4) < 3 for x in cum):
        continue
    others = [i for i in range(6) if i not in (m,)]
    g1 = [CL[m]] + [CL[i] for i in R.sample([i for i in range(6) if i != m], 2)]
    g2 = [CL[q3]] + [CL[i] for i in R.sample([i for i in range(6) if i != q3], 2)]
    addgap(V, g1, g2, n=n, **{f'c{i}': x for i, x in enumerate(c)})
    if len(V) >= 60:
        break
G.gap('pendler-entfernung-median-quartil-klasse', ref('Pendlersituation in Österreich', 'a'), 'Pendlersituation in Österreich', 2, 3, TAGS + ['median', 'quartile', 'klassen'], V, 30, 'Pendlersituation', CB,
      f'''$[[o.n]]$ Personen wurden nach der Entfernung des Arbeitsplatzes von ihrer Wohnung (in km) befragt. Das Ergebnis ist in der nachstehenden Tabelle zusammengefasst.

{GAPTXT}

Der Median der Entfernungen liegt im Intervall **(1)**, das 3. Quartil liegt im Intervall **(2)**.''',
      'Kumulierte Häufigkeiten bilden: Der Median ist der Wert an der Position $\\frac{n}{2}$, das 3. Quartil an der Position $\\frac{3n}{4}$ der geordneten Liste.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=False,
      figs=tablefig(['Entfernung in km', 'Anzahl der Personen'], [['< 1', '[[o.c0]]'], ['[1; 5[', '[[o.c1]]'], ['[5; 10[', '[[o.c2]]'], ['[10; 20[', '[[o.c3]]'], ['[20; 50[', '[[o.c4]]'], ['≥ 50', '[[o.c5]]']]))

# ---------------------------------------------------------------- Judo a)
V = []
YEARS = [2005, 2007, 2009, 2011, 2013, 2015, 2017, 2019]
for _ in range(400):
    base = R.randint(12, 20) * 1000
    v = [base + R.randint(-800, 800)]
    for _ in range(7):
        v.append(v[-1] + R.choice([R.randint(-900, 900), R.randint(1500, 4000)]))
    mx, mn = max(v), min(v)
    vals = [mx - mn, v[-1] - v[0], mx - sorted(v)[1], round(st.mean(v))]
    if len(set(vals)) == 4 and v.index(mn) != 0 and v.index(mx) != 7:
        addmc(V, [f'${th(x)}$' for x in vals], **{f'y{i}': x for i, x in enumerate(v)})
    if len(V) >= 60:
        break
G.mc('judoverband-mitglieder-spannweite', ref('Judo', 'a'), 'Judo', 1, 1, TAGS + ['spannweite', 'saeulendiagramm'], V, 31, 'Judo', CB,
     '''Im nachstehenden Diagramm ist für einige ausgewählte Jahre die Anzahl der Mitglieder in einem Judoverband jeweils zum Jahresende dargestellt.

Kreuzen Sie die Spannweite der Mitgliederzahlen für die angegebenen Jahre an.''',
     'Spannweite $=$ größter Wert $-$ kleinster Wert (nicht: letzter $-$ erster Wert).',
     'Richtig ist [[o.A]]', calc=False,
     figs=barsfig(YEARS, [f'y{i}' for i in range(8)], 'Säulendiagramm der Mitgliederzahlen 2005 bis 2019: [[o.y0]], [[o.y1]], [[o.y2]], [[o.y3]], [[o.y4]], [[o.y5]], [[o.y6]], [[o.y7]].'))

# ---------------------------------------------------------------- Forellen a)
V = []
for _ in range(600):
    lens = list(range(25, 40))
    h = [R.choice([0, 0, 1, 1, 2, 3, 4, 5]) for _ in lens]
    n = sum(h)
    if n % 2 == 0 or n < 15:
        continue
    data = sorted(v for l, c in zip(lens, h) for v in [l] * c)
    med = data[n // 2]
    mode = lens[h.index(max(h))]
    mean = st.mean(data)
    vals = [med, round(mean, 1), mode, (data[0] + data[-1]) / 2]
    if len({r(x, 1) for x in vals}) == 4 and h.count(max(h)) == 1:
        addmc(V, [f'${r(x, 1)}$ cm' for x in vals], n=n, T='; '.join(f'${l}$ cm: ${c}$' for l, c in zip(lens, h) if c))
    if len(V) >= 60:
        break
G.mc('forellen-koerperlaenge-median', ref('Forellen', 'a'), 'Forellen', 1, 2, TAGS + ['median', 'haeufigkeitstabelle'], V, 32, 'Forellen', CB,
     '''Für eine wissenschaftliche Untersuchung wurden $[[o.n]]$ Forellen gefangen und ihre Körperlängen gemessen (ganzzahlig gerundet). Die Anzahl der Forellen je Körperlänge:

[[o.T]]

Kreuzen Sie den Median der Körperlängen an (er soll im Boxplot eingezeichnet werden).''',
     'Bei $[[o.n]]$ Werten ist der Median der Wert an der Position $\\frac{[[o.n]] + 1}{2}$ der geordneten Liste.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Wasser d)
EFF = ['so steigt der Median und die Spannweite ändert sich.', 'so sinkt der Median und die Spannweite ändert sich.',
       'so steigt der Median und die Spannweite bleibt gleich.', 'so sinkt der Median und die Spannweite bleibt gleich.']
COUNTRIES = ['Deutschland', 'Großbritannien', 'Frankreich', 'Italien', 'Kanada', 'USA', 'Spanien', 'Schweden']
V = []
for _ in range(800):
    ks = R.sample(COUNTRIES, 6)
    vals = sorted(R.sample([x / 100 for x in range(30, 241, 5)], 6), reverse=True)
    med0 = st.median(vals)
    def eff(i):
        rest = vals[:i] + vals[i + 1:]
        m1 = st.median(rest)
        same = max(rest) - min(rest) == max(vals) - min(vals)
        if m1 == med0:
            return None
        return (0 if m1 > med0 else 1) + (2 if same else 0)
    i, j = R.sample(range(6), 2)
    ei, ej = eff(i), eff(j)
    if ei is None or ej is None or ei == ej:
        continue
    rest = [k for k in range(4) if k not in (ei, ej)]
    V.append({**{f'v{k}': vals[k] for k in range(6)}, **{f'k{k}': ks[k] for k in range(6)}, 'l1': f'Lässt man den Wert von {ks[i]} weg,', 'l2': f'Lässt man den Wert von {ks[j]} weg,',
              'r1': EFF[ei], 'r2': EFF[ej], 'r3': EFF[rest[0]], 'r4': EFF[rest[1]]})
    if len(V) >= 60:
        break
G.match('trinkwasser-kosten-median-spannweite', ref('Wasser', 'd'), 'Wasser', 2, 2, TAGS + ['median', 'spannweite'], V, 33, 'Wasser', CB,
        '''Die nachstehende Abbildung zeigt die Kosten für $1\\,000$ L Trinkwasser (in Euro) in einigen Ländern. Man betrachtet die Spannweite und den Median dieser Werte.

Ordnen Sie den beiden Satzteilen jeweils die richtige Fortsetzung zu.''',
        'Bei $6$ Werten ist der Median das Mittel der beiden mittleren Werte, bei $5$ Werten der mittlere Wert. Die Spannweite ändert sich nur, wenn der größte oder kleinste Wert wegfällt.',
        'Richtig: [[o.l1]] [[o.r1]] – [[o.l2]] [[o.r2]]', nl=2, nr=4,
        figs=barsfig([f'[[o.k{k}]]' for k in range(6)], [f'v{k}' for k in range(6)], 'Säulendiagramm der Kosten in Euro: ' + ', '.join(f'[[o.k{k}]] $[[o.v{k}]]$' for k in range(6)) + '.'))

# ---------------------------------------------------------------- Marmelade a)
V = []
for c in itertools.product([1, 2, 3], [1, 2, 3, 4], [2, 3, 4, 5], [2, 3, 4, 5]):
    lo = c[0] + c[1] + c[2]
    x = 2 * lo - sum(c)
    if x < 1:
        continue
    opts = [x, x + 1, x - 1 if x > 1 else x + 2, x + 3]
    addmc(V, [f'${o}$' for o in opts], a=c[0], b=c[1], d=c[2], e=c[3], n=sum(c) + x)
G.mc('marmelade-fehlende-anzahl-median', ref('Marmelade', 'a'), 'Marmelade', 2, 2, TAGS + ['median', 'haeufigkeitstabelle'], V, 35, 'Marmelade', CB,
     '''Bei einer Qualitätsprüfung wurden die Füllmengen von Marmeladegläsern erhoben. Beim Erstellen der Tabelle wurde die Anzahl der Gläser mit einer Füllmenge von $252$ g irrtümlich nicht eingetragen.

Füllmenge und Anzahl der Gläser: $248$ g: $[[o.a]]$; $249$ g: $[[o.b]]$; $250$ g: $[[o.d]]$; $251$ g: $[[o.e]]$; $252$ g: ?

Kreuzen Sie diejenige Anzahl für $252$ g an, mit der der Median der Füllmenge $250{,}5$ g beträgt.''',
     'Ein Median von $250{,}5$ g heißt: Genau die Hälfte der Gläser hat höchstens $250$ g, die andere Hälfte mindestens $251$ g.',
     'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Hunde in Österreich a) (AHS, Teil 2)
STATES = ['Vorarlberg', 'Tirol', 'Salzburg', 'Oberösterreich', 'Niederösterreich', 'Wien', 'Kärnten', 'Steiermark', 'Burgenland']
V = []
for _ in range(600):
    v = R.sample(range(30, 121), 9)
    order = sorted(range(9), key=lambda i: v[i])
    med_i = order[4]
    mean = st.mean(v)
    mean_i = min(range(9), key=lambda i: abs(v[i] - mean))
    mid_i = min(range(9), key=lambda i: abs(v[i] - (max(v) + min(v)) / 2))
    cand = [med_i, mean_i, mid_i, 4]
    if len(set(cand)) == 4:
        addmc(V, [STATES[i] for i in cand], T='; '.join(f'{s}: ${x}$' for s, x in zip(STATES, v)))
    if len(V) >= 60:
        break
GA.mc('hunde-pro-tausend-median-bundesland', ref('Hunde in Österreich', 'a'), 'Hunde in Österreich', 1, 2, TAGS + ['median'], V, 39, 'Hunde in Österreich', ['WS 1.3'],
      '''Die Anzahl der Hunde pro tausend Einwohner/innen in den $9$ Bundesländern (modellhafte Werte):

[[o.T]]

Der Median dieser $9$ Werte ist gleich der Anzahl der Hunde pro tausend Einwohner/innen in einem bestimmten Bundesland. Kreuzen Sie dieses Bundesland an.''',
      'Werte der Größe nach ordnen; bei $9$ Werten ist der $5.$ Wert der Median. Der Median ist weder das arithmetische Mittel noch die Mitte zwischen Minimum und Maximum.',
      'Richtig ist [[o.A]]', calc=False)

# ---------------------------------------------------------------- Erkältung c)
V = []
for _ in range(600):
    T = 37
    meds = sorted([round(R.uniform(36.2, 38.0), 1) for _ in range(10)], reverse=True)
    maxs = [round(m + R.uniform(0.6, 2.4), 1) for m in meds]
    k = sum(1 for m in meds if m > T)
    a, b = R.sample(range(2, 11), 2)
    a, b = min(a, b), max(a, b)
    if maxs[b - 1] <= maxs[a - 1] or any(abs(m - T) < 0.05 for m in meds) or meds[b - 1] >= meds[a - 1]:
        continue
    g1 = [f'${k}$'] + [f'${x}$' for x in R.sample([x for x in range(1, 10) if x != k], 2)]
    g2 = [f'das Maximum an Tag ${b}$ größer ist als das Maximum an Tag ${a}$', f'der Median an Tag ${b}$ größer ist als der Median an Tag ${a}$', f'das Minimum an Tag ${b}$ größer ist als das Maximum an Tag ${a}$']
    addgap(V, g1, g2, a=a, b=b, T='; '.join(f'Tag ${i + 1}$: Median ${dm(m)}$, Maximum ${dm(x)}$' for i, (m, x) in enumerate(zip(meds, maxs))))
    if len(V) >= 60:
        break
G.gap('erkaeltung-koerpertemperatur-boxplots-tage', ref('Erkältung', 'c'), 'Erkältung', 2, 3, TAGS + ['boxplot', 'median'], V, 41, 'Erkältung', CB,
      f'''Im Rahmen einer Studie wurde die Körpertemperatur von erkälteten Personen am Morgen gemessen. Für jeden der ersten $10$ Tage nach dem Auftreten der ersten Symptome wurde ein Boxplot erstellt. Median und Maximum (in °C):

[[o.T]]

{GAPTXT}

Bei mindestens der Hälfte der Personen wurde an **(1)** Tagen mehr als $37$ °C gemessen. Bei zumindest einer Person wurde an Tag $[[o.b]]$ eine höhere Temperatur gemessen als an Tag $[[o.a]]$, weil **(2)**.''',
      '„Mindestens die Hälfte über $37$ °C“ heißt: Median über $37$ °C. Die Aussage über „zumindest eine Person“ folgt aus den Maxima.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Testfahrten c)
POOLR = [('Das arithmetische Mittel wird größer.', lambda a, b: st.mean(b) > st.mean(a)), ('Das arithmetische Mittel wird kleiner.', lambda a, b: st.mean(b) < st.mean(a)),
         ('Der Median wird kleiner.', lambda a, b: st.median(b) < st.median(a)), ('Der Median wird größer.', lambda a, b: st.median(b) > st.median(a)),
         ('Der Median bleibt unverändert.', lambda a, b: st.median(b) == st.median(a)), ('Die Spannweite wird kleiner.', lambda a, b: max(b) - min(b) < max(a) - min(a)),
         ('Die Spannweite wird größer.', lambda a, b: max(b) - min(b) > max(a) - min(a))]
V = []
for _ in range(3000):
    d = sorted(R.sample(range(14, 36), 4))
    if (d[1] + d[2]) % 2:
        continue
    v1, v2 = R.sample([d[0] - R.randint(1, 4), d[3] + R.randint(1, 4), (d[1] + d[2]) // 2, d[1], d[2], R.randint(d[0] + 1, d[3] - 1)], 2)
    if v1 == v2:
        continue
    t1 = [i for i, (_, f) in enumerate(POOLR) if f(d, d + [v1])]
    t2 = [i for i, (_, f) in enumerate(POOLR) if f(d, d + [v2])]
    only1, only2 = [i for i in t1 if i not in t2], [i for i in t2 if i not in t1]
    neither = [i for i in range(len(POOLR)) if i not in t1 and i not in t2]
    if not only1 or not only2 or len(neither) < 2:
        continue
    a1, a2 = R.choice(only1), R.choice(only2)
    n1, n2 = R.sample(neither, 2)
    V.append({'D': '\\quad '.join(str(x) for x in d), 'l1': f'Zu dieser Datenliste wird der Wert ${v1}$ hinzugefügt.', 'l2': f'Zu dieser Datenliste wird der Wert ${v2}$ hinzugefügt.',
              'r1': POOLR[a1][0], 'r2': POOLR[a2][0], 'r3': POOLR[n1][0], 'r4': POOLR[n2][0]})
    if len(V) >= 60:
        break
for v in V:
    v['dl'] = v.pop('D')
G.match('testfahrten-wert-hinzufuegen-auswirkung', ref('Testfahrten', 'c'), 'Testfahrten', 2, 2, TAGS + ['median', 'arithmetisches-mittel', 'spannweite'], V, 43, 'Testfahrten', CB,
        '''Auf einer Teststrecke wurden unter anderem folgende Geschwindigkeiten in m/s gemessen:

$[[o.dl]]$

Ordnen Sie den beiden Aussagen jeweils die zutreffende Auswirkung auf diese Datenliste zu.''',
        'Für jede Auswirkung neu rechnen: Mittelwert (Summe durch Anzahl), Median (bei $5$ Werten der mittlere), Spannweite (Maximum $-$ Minimum).',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]', nl=2, nr=4)

# ---------------------------------------------------------------- Zehnfingersystem b)
V = []
for _ in range(800):
    d = sorted([R.randint(188, 242) for _ in range(24)], reverse=True)
    if d[11] == d[12] or d[0] == d[1]:
        continue
    med = (d[11] + d[12]) / 2
    th0 = R.choice([205, 210, 215, 220])
    rel = sum(1 for x in d if x > th0) / 24
    sp = d[0] - d[-1]
    true, false = [], []
    (true if rel > 0.4 else false).append(f'Die relative Häufigkeit der Schüler/innen mit mehr als ${th0}$ Anschlägen pro Minute liegt über $0{{,}}4$.')
    sp2 = sp + R.choice([-6, -4, 4, 6, 10])
    false.append(f'Die Spannweite beträgt ${sp2}$ Anschläge pro Minute.')
    true.append(f'Die Spannweite beträgt ${sp}$ Anschläge pro Minute.')
    y = R.choice([200, 205, 210, 215])
    (true if med < y else false).append(f'Der Median liegt unter ${y}$ Anschlägen pro Minute.')
    false.append(f'Hätte die/der Erstplatzierte ${d[0] + 10}$ Anschläge pro Minute erreicht, wäre der Median größer.')
    false.append('Wird genau ein Wert der Liste entfernt, bleibt der Median in jedem Fall gleich.')
    false.append(f'Der Median beträgt ${d[11]}$ Anschläge pro Minute.' if d[11] != med else 'Das arithmetische Mittel ist gleich dem Median.')
    one_of_five(V, true, false, **{f'z{i}': x for i, x in enumerate(d)})
    if len(V) >= 60:
        break
G.mc('tippwettbewerb-aussagen-kennzahlen', ref('Zehnfingersystem', 'b'), 'Zehnfingersystem', 2, 3, TAGS + ['median', 'spannweite', 'relative-haeufigkeit'], V, 44, 'Zehnfingersystem', CB,
     '''In einer Klasse mit $24$ Schülerinnen und Schülern wird ein Tippwettbewerb veranstaltet. Die Platzierungen werden nach der durchschnittlichen Tippgeschwindigkeit (in Anschlägen pro Minute) vergeben (siehe Säulendiagramm).

Kreuzen Sie die auf diesen Tippwettbewerb zutreffende Aussage an.''',
     'Median bei $24$ Werten: Mittel aus dem $12.$ und $13.$ Wert. Eine Änderung des größten Werts ändert den Median nicht.',
     'Richtig ist: [[o.A]]', calc=False, keys='ABCDE',
     figs=barsfig(list(range(1, 25)), [f'z{i}' for i in range(24)], 'Säulendiagramm der Tippgeschwindigkeiten nach Platzierung 1 bis 24: ' + ', '.join(f'[[o.z{i}]]' for i in range(24)) + '.'))

# ---------------------------------------------------------------- Feinstaub c)
V = []
for mn, med, q3, sp, iqr in itertools.product([23, 20, 25, 18], [44, 40, 46], [59, 55, 62], [49, 52, 45], [26, 24, 22]):
    q1 = q3 - iqr
    mx = mn + sp
    if not (mn < q1 < med < q3 < mx):
        continue
    addgap(V, [f'${q1}$', f'${q3 - iqr // 2}$', f'${med - iqr}$'] if q3 - iqr // 2 != med - iqr else [f'${q1}$', f'${q1 + 2}$', f'${med - iqr}$'],
           [f'${mx}$', f'${q3 + sp}$', f'${sp}$'], mn=mn, med=med, q3=q3, sp=sp, iqr=iqr)
G.gap('feinstaub-boxplot-vervollstaendigen', ref('Feinstaub', 'c'), 'Feinstaub', 1, 2, TAGS + ['boxplot', 'quartile', 'spannweite'], V, 45, 'Feinstaub', CB,
      f'''Messwerte der Feinstaubbelastung (in µg/m³) sollen als Boxplot dargestellt werden. Bekannt sind: Minimum $[[o.mn]]$, Median $[[o.med]]$, 3. Quartil $[[o.q3]]$, Spannweite $[[o.sp]]$, Interquartilsabstand $[[o.iqr]]$.

{GAPTXT}

Das 1. Quartil liegt bei **(1)** µg/m³, das Maximum bei **(2)** µg/m³.''',
      'Interquartilsabstand $= q_3 - q_1$, Spannweite $=$ Maximum $-$ Minimum.',
      '(1) [[o.g1a]], (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Hitzeindex c)
DAYS = ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So']
V = []
for _ in range(800):
    k = R.sample(range(30, 43), 5)
    s5 = sorted(k)
    ia, ib = R.sample(range(7), 2)
    row = []
    it = iter(k)
    for i in range(7):
        row.append('$a$' if i == ia else '$b$' if i == ib else f'${next(it)}$')
    vals = [s5[2], round(st.mean(k), 1), s5[1], s5[3]]
    if len({r(x, 1) for x in vals}) == 4:
        addmc(V, [f'${r(x, 1)}$ °C' for x in vals], **{f'd{i}': row[i] for i in range(7)})
    if len(V) >= 60:
        break
G.mc('hitzeindex-median-mit-unbekannten', ref('Hitzeindex', 'c'), 'Hitzeindex', 1, 2, TAGS + ['median'], V, 48, 'Hitzeindex', CB,
     '''In einer bestimmten Woche im Sommer wurde für jeden Tag der Hitzeindex um 12 Uhr mittags ermittelt (siehe Tabelle). Der Wert $a$ ist der kleinste Hitzeindex in dieser Woche, der Wert $b$ der größte.

Kreuzen Sie den Median der $7$ Werte an.''',
     'Geordnet: $a$, dann die $5$ bekannten Werte, dann $b$. Der Median ist der $4.$ Wert.',
     'Richtig ist [[o.A]]', calc=False,
     figs=tablefig(['Wochentag'] + DAYS, [['Hitzeindex in °C'] + [f'[[o.d{i}]]' for i in range(7)]]))

# ---------------------------------------------------------------- Fußball-WM der Frauen a)
JW = [1999, 2003, 2007, 2011, 2015, 2019, 2023]
V = []
for _ in range(1500):
    z = [round(R.uniform(0.6, 2.0), 3) for _ in range(7)]
    if len(set(z)) < 7:
        continue
    mean, med, sp = st.mean(z), st.median(z), max(z) - min(z)
    def medw(i):
        return st.median(z[:i] + z[i + 1:])
    def spw(i):
        rest = z[:i] + z[i + 1:]
        return max(rest) - min(rest)
    f = lambda x: dm(round(x, 3))
    true, false = [], []
    (true if mean > 1 else false).append('Das arithmetische Mittel beträgt mehr als $1$ Million.')
    (true if mean <= 1 else false).append('Das arithmetische Mittel beträgt höchstens $1$ Million.')
    true.append(f'Der Median beträgt ${f(med)}$ Millionen.')
    false.append(f'Der Median beträgt ${f(z[3])}$ Millionen.' if z[3] != med else f'Der Median beträgt ${f(mean)}$ Millionen.')
    i0 = 0
    (true if medw(0) > med else false).append(f'Wird die Zuschauerzahl des Jahres ${JW[0]}$ weggelassen, vergrößert sich der Median.')
    (true if medw(0) < med else false).append(f'Wird die Zuschauerzahl des Jahres ${JW[0]}$ weggelassen, verkleinert sich der Median.')
    (true if sp > 1 else false).append('Die Spannweite beträgt mehr als $1$ Million.')
    (true if sp <= 1 else false).append('Die Spannweite beträgt höchstens $1$ Million.')
    (true if spw(6) < sp else false).append(f'Wird die Zuschauerzahl des Jahres ${JW[6]}$ weggelassen, verkleinert sich die Spannweite.')
    (true if spw(6) == sp else false).append(f'Wird die Zuschauerzahl des Jahres ${JW[6]}$ weggelassen, bleibt die Spannweite gleich.')
    four_of_five_true(V, true, false, **{f'z{i}': f'${f(x)}$' for i, x in enumerate(z)})
    if len(V) >= 60:
        break
G.mc('frauen-wm-zuschauer-nicht-zutreffend', ref('Fußball-WM der Frauen', 'a'), 'Fußball-WM der Frauen', 2, 3, TAGS + ['median', 'arithmetisches-mittel', 'spannweite'], V, 50, 'Fußball-WM der Frauen', CB,
     '''In der nachstehenden Tabelle sind die Zuschauerzahlen in den Stadien für jede Fußball-WM der Frauen von 1999 bis 2023 angegeben (modellhafte Werte, in Millionen).

Kreuzen Sie die auf diese Zuschauerzahlen **nicht** zutreffende Aussage an.''',
     'Median der $7$ Werte: $4.$ Wert der geordneten Liste. Beim Weglassen eines Werts: Median der verbleibenden $6$ Werte ist das Mittel der beiden mittleren.',
     'Nicht zutreffend: [[o.A]]', calc=True, keys='ABCDE',
     figs=tablefig(['Jahr'] + [str(y) for y in JW], [['Zuschauerzahl in Millionen'] + [f'[[o.z{i}]]' for i in range(7)]]))
