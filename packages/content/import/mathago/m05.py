"""Mathago Statistik (AHS Teil 1), Teil 2: 1_427, 1_403, 1_379, 1_355, 1_331."""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Statistik', fmt='AHS_TYP_1', area='ws', grade=10, seed=9501)
R = G.R
TAGS = ['statistik', 'daten-interpretieren']


def uniq(true, false):
    true = list(dict.fromkeys(true))
    return true, [f for f in dict.fromkeys(false) if f not in true]


# ---------------------------------------------------------------- 1_427 Entwicklung der Landwirtschaft (2 aus 5)
V = []
tries = 0
while len(V) < 60 and tries < 5000:
    tries += 1
    y = sorted(R.sample([1990, 1995, 1999, 2003, 2005, 2010, 2013, 2016, 2020], 3))
    N = [R.randrange(150, 260) * 1000 + R.randrange(1000)]
    N.append(N[0] - R.randrange(5, 30) * 1000 - R.randrange(1000))
    N.append(N[1] - R.randrange(15, 60) * 1000 - R.randrange(1000))
    A = [R.randrange(250, 340) / 10]
    A.append(round(A[0] + R.randrange(10, 60) / 10, 1))
    A.append(round(A[1] + R.randrange(20, 110) / 10, 1))
    r01, r12 = (A[1] - A[0]) / (y[1] - y[0]), (A[2] - A[1]) / (y[2] - y[1])
    if abs(r01 - r12) < 0.05:
        continue
    true, false = [], []
    s = f'Die durchschnittliche Betriebsgröße hat von {y[0]} bis {y[1]} im Jahresdurchschnitt um mehr Hektar zugenommen als von {y[1]} bis {y[2]}.'
    (true if r01 > r12 else false).append(s)
    s = f'Die durchschnittliche Betriebsgröße hat von {y[1]} bis {y[2]} im Jahresdurchschnitt um mehr Hektar zugenommen als von {y[0]} bis {y[1]}.'
    (true if r12 > r01 else false).append(s)
    false.append(f'Die durchschnittliche Betriebsgröße hat von {y[0]} bis {y[1]} um durchschnittlich ${r(r01, 2)}$ ha pro Jahr abgenommen.')
    true.append(f'Die durchschnittliche Betriebsgröße hat von {y[0]} bis {y[1]} um durchschnittlich rund ${r(r01, 2)}$ ha pro Jahr zugenommen.')
    false.append(f'Die Anzahl der Betriebe ist im Zeitraum von {y[0]} bis {y[2]} in jedem Jahr um die gleiche Zahl gesunken.')
    F = [n * a for n, a in zip(N, A)]
    for i, j in [(0, 2), (0, 1), (1, 2)]:
        if abs(F[j] - F[i]) / F[i] > 0.02:
            (true if F[j] < F[i] else false).append(f'Die gesamte land- und forstwirtschaftlich genutzte Fläche hat von {y[i]} bis {y[j]} abgenommen.')
            (true if F[j] > F[i] else false).append(f'Die gesamte land- und forstwirtschaftlich genutzte Fläche hat von {y[i]} bis {y[j]} zugenommen.')
    drop = (N[0] - N[2]) / N[0]
    for frac, name in [(1 / 3, 'ein Drittel'), (1 / 4, 'ein Viertel'), (1 / 5, 'ein Fünftel'), (1 / 10, 'ein Zehntel')]:
        if abs(drop - frac) > 0.015:
            (true if drop > frac else false).append(f'Die Anzahl der Betriebe ist im Zeitraum von {y[0]} bis {y[2]} um mehr als {name} gesunken.')
    true, false = uniq(true, false)
    add2(V, R, true, false, y0=y[0], y1=y[1], y2=y[2], n0=th(N[0]), n1=th(N[1]), n2=th(N[2]), a0=dm(A[0]), a1=dm(A[1]), a2=dm(A[2]))
FIG = tablefig(['Jahr', '[[o.y0]]', '[[o.y1]]', '[[o.y2]]'],
               [['Anzahl der land- und forstwirtschaftlichen Betriebe insgesamt', '$[[o.n0]]$', '$[[o.n1]]$', '$[[o.n2]]$'],
                ['durchschnittliche Betriebsgröße in Hektar', '$[[o.a0]]$', '$[[o.a1]]$', '$[[o.a2]]$']])
G.mc2('landwirtschaft-betriebe-tabelle-aussagen', '1_427', 'Entwicklung der Landwirtschaft', 2, 3, TAGS + ['tabelle', 'mittlere-aenderungsrate'], V, 11, 'Entwicklung der Landwirtschaft', 'WS 1.1',
      '''Die nachstehende Tabelle zeigt die Entwicklung der Agrarstruktur eines Landes.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Gesamtfläche $=$ Anzahl der Betriebe $\\cdot$ durchschnittliche Betriebsgröße. Durchschnittliche Zunahme pro Jahr: Zunahme durch die Anzahl der Jahre. Aus drei Zeitpunkten lässt sich nichts über einzelne Jahre dazwischen sagen.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, figs=FIG)

# ---------------------------------------------------------------- 1_403 Internetplattform (2 aus 5, zwei Boxplots)
Q = ['mi', 'q1', 'md', 'q3', 'ma']


def share_bounds(b, X):
    """Schranken für den Anteil der Werte > X aus den fünf Kennzahlen."""
    mi, q1, md, q3, ma = b
    lo = 0.75 if X < q1 else 0.5 if X < md else 0.25 if X < q3 else (0.0001 if X < ma else 0)
    hi = 0 if X >= ma else 0.25 if X >= q3 else 0.5 if X >= md else 0.75 if X >= q1 else 1
    return lo, hi


V = []
tries = 0
while len(V) < 60 and tries < 6000:
    tries += 1
    B = sorted(R.sample(range(0, 41), 5))
    M = sorted(R.sample(range(0, 41), 5))
    if B[2] == M[2] or B[4] - B[0] == M[4] - M[0] or B[1] == B[2] or M[1] == M[2] or B[2] == B[3] or M[2] == M[3]:
        continue
    true, false = [], []
    (true if B[2] > M[2] else false).append('Der Median der Anzahl der Besuche pro Woche ist bei den Burschen höher als bei den Mädchen.')
    (true if B[2] < M[2] else false).append('Der Median der Anzahl der Besuche pro Woche ist bei den Mädchen höher als bei den Burschen.')
    (true if B[4] - B[0] > M[4] - M[0] else false).append('Die Spannweite der wöchentlichen Nutzung der Plattform ist bei den Burschen größer als bei den Mädchen.')
    (true if B[4] - B[0] < M[4] - M[0] else false).append('Die Spannweite der wöchentlichen Nutzung der Plattform ist bei den Mädchen größer als bei den Burschen.')
    false.append('Aus der Grafik kann man ablesen, dass genauso viele Mädchen wie Burschen die Plattform wöchentlich besuchen.')
    for X in sorted(set(B[1:4] + M[1:4])):
        lb, ub = share_bounds(B, X)
        lm, um = share_bounds(M, X)
        s = f'Der Anteil der Burschen, die mehr als ${X}$-mal pro Woche die Plattform nützen, ist zumindest gleich groß wie jener der Mädchen.'
        if lb >= um:
            true.append(s)
        elif ub < lm:
            false.append(s)
    true.append(f'Mindestens $75\\,\\%$ der Burschen besuchen die Plattform mindestens ${B[1]}$-mal pro Woche.')
    true.append(f'Höchstens $25\\,\\%$ der Mädchen besuchen die Plattform mehr als ${M[3]}$-mal pro Woche.')
    false.append(f'Mindestens $75\\,\\%$ der Mädchen besuchen die Plattform mehr als ${M[2]}$-mal pro Woche.')
    false.append(f'Ca. $75\\,\\%$ der Burschen nützen die Plattform genau ${B[3]}$-mal pro Woche.')
    true, false = uniq(true, false)
    kw = {f'b{q}': v for q, v in zip(Q, B)}
    kw.update({f'm{q}': v for q, v in zip(Q, M)})
    add2(V, R, true, false, **kw)
G.mc2('internetplattform-zwei-boxplots-aussagen', '1_403', 'Internetplattform', 2, 3, TAGS + ['boxplot', 'quartile'], V, 11, 'Internetplattform', 'WS 1.1',
      '''Die Nutzung einer bestimmten Internetplattform durch Jugendliche wird für Mädchen und Burschen getrennt untersucht. Dabei wird erfasst, wie oft die befragten Jugendlichen diese Plattform pro Woche besuchen. Die nachstehenden Kastenschaubilder (Boxplots) zeigen das Ergebnis der Untersuchung.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Unterhalb des 1. Quartils liegen höchstens $25\\,\\%$, unterhalb des Medians höchstens $50\\,\\%$ der Werte. Über die Anzahl der Befragten sagt ein Boxplot nichts aus.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=boxfig([('Burschen', 'b'), ('Mädchen', 'm')], ('0', '40'), 5, 'Zwei Boxplots (Besuche pro Woche): Burschen mit Minimum [[o.bmi]], Quartilen [[o.bq1]], [[o.bmd]], [[o.bq3]] und Maximum [[o.bma]]; Mädchen mit Minimum [[o.mmi]], Quartilen [[o.mq1]], [[o.mmd]], [[o.mq3]] und Maximum [[o.mma]].'))

# ---------------------------------------------------------------- 1_379 Temperaturaufzeichnungen (2 aus 5, fünf Boxplots)
V = []
tries = 0
while len(V) < 60 and tries < 8000:
    tries += 1
    y0 = R.choice([2002, 2008, 2012, 2016])
    yrs = list(range(y0, y0 + 5))
    bx = []
    for _ in range(5):
        md = R.randrange(7, 14)
        q1 = md - R.randrange(3, 8)
        q3 = md + R.randrange(3, 8)
        bx.append([q1 - R.randrange(8, 16), q1, md, q3, q3 + R.randrange(7, 14)])
    meds = [b[2] for b in bx]
    spans = [b[4] - b[0] for b in bx]
    if len(set(meds)) < 4 or len(set(spans)) < 5:
        continue
    true, false = [], []
    for a, c in R.sample([(7, 13), (8, 12), (6, 14), (9, 13)], 2):
        ok = all(a <= m <= c for m in meds)
        (true if ok else false).append(f'Im dargestellten Zeitraum lag der Median der Tagesmitteltemperaturen jedes Jahr im Intervall $[{a}\\,°\\text{{C}}; {c}\\,°\\text{{C}}]$.')
    for i in R.sample(range(5), 3):
        q1 = bx[i][1]
        if q1 < 0:
            true.append(f'Im Jahr {yrs[i]} lagen mindestens $25\\,\\%$ der Tagesmitteltemperaturen unter $0\\,°\\text{{C}}$.')
        elif q1 > 0:
            false.append(f'Im Jahr {yrs[i]} lagen mindestens $25\\,\\%$ der Tagesmitteltemperaturen unter $0\\,°\\text{{C}}$.')
    im, isp = meds.index(max(meds)), spans.index(max(spans))
    for i in range(5):
        if meds.count(max(meds)) == 1:
            (true if i == im else false).append(f'Das Jahr {yrs[i]} wies den größten Median der Tagesmitteltemperaturen auf.')
        (true if i == isp else false).append(f'Das Jahr {yrs[i]} wies die größte Spannweite der Tagesmitteltemperaturen auf.')
    i = R.randrange(5)
    true.append(f'Im Jahr {yrs[i]} betrug die Spannweite der Tagesmitteltemperaturen ${spans[i]}\\,°\\text{{C}}$.')
    false.append(f'Im Jahr {yrs[i]} betrug die Spannweite der Tagesmitteltemperaturen ${bx[i][3] - bx[i][1]}\\,°\\text{{C}}$.')
    true, false = uniq(true, false)
    kw = {f'y{i}': yrs[i] for i in range(5)}
    for i in range(5):
        kw.update({f'x{i}{q}': v for q, v in zip(Q, bx[i])})
    add2(V, R, true, false, **kw)
G.mc2('temperaturen-fuenf-boxplots-aussagen', '1_379', 'Temperaturaufzeichnungen', 2, 3, TAGS + ['boxplot', 'spannweite', 'median'], V, 12, 'Temperaturaufzeichnungen', 'WS 1.1',
      '''Die nachstehende Grafik veranschaulicht die Tagesmitteltemperaturen (in °C) einer Stadt in fünf aufeinanderfolgenden Jahren mithilfe von Kastenschaubildern (Boxplots).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Median: Strich in der Box; Spannweite: Maximum minus Minimum; links vom 1. Quartil liegen mindestens $25\\,\\%$ der Werte.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=boxfig([(f'[[o.y{i}]]', f'x{i}') for i in range(5)], ('-20', '35'), 5,
                  'Fünf Boxplots der Tagesmitteltemperaturen, je einer pro Jahr ([[o.y0]] bis [[o.y4]]), mit Minimum, Quartilen und Maximum.', unit='°C'))

# ---------------------------------------------------------------- 1_355 Computer- und Videospiele (2 aus 5, Tabelle)
CAT = ['ohne Altersbeschränkung', 'ab 6 Jahren', 'ab 12 Jahren', 'ab 16 Jahren', 'keine Jugendfreigabe', 'keine Kennzeichnung']
V = []
tries = 0
while len(V) < 60 and tries < 8000:
    tries += 1
    def dist():
        p = [R.randrange(420, 560), R.randrange(110, 340), R.randrange(150, 220), R.randrange(80, 130), R.randrange(40, 70)]
        p.append(1000 - sum(p))
        return p if 5 <= p[5] <= 30 else None
    p1, p2 = dist(), dist()
    if not p1 or not p2:
        continue
    y = R.choice([2008, 2012, 2016, 2019])
    n2 = R.choice([3100, 2800, 3400, 2950])
    n1 = n2 - R.choice([114, 220, 75, 160, -120, -90])
    c1 = [n1 * x / 1000 for x in p1]
    c2 = [n2 * x / 1000 for x in p2]
    true, false = [], []
    for k in range(4):
        ch = (c2[k] - c1[k]) / c1[k] * 100
        if abs(ch) >= 6:
            w = 'verringert' if ch < 0 else 'erhöht'
            true.append(f'Die Anzahl der Spiele der Kategorie „{CAT[k]}“ hat sich von {y} auf {y + 1} um etwa ${r(abs(ch), 0)}\\,\\%$ {w}.')
            w2 = 'erhöht' if ch < 0 else 'verringert'
            false.append(f'Die Anzahl der Spiele der Kategorie „{CAT[k]}“ hat sich von {y} auf {y + 1} um etwa ${r(abs(ch), 0)}\\,\\%$ {w2}.')
        elif abs(ch) < 2:
            true.append(f'Die Anzahl der Spiele der Kategorie „{CAT[k]}“ ist in den beiden Jahren {y} und {y + 1} nahezu gleich.')
        if abs(ch) > 8:
            false.append(f'Die Anzahl der Spiele der Kategorie „{CAT[k]}“ ist in den beiden Jahren {y} und {y + 1} nahezu gleich.')
    for k, (pp, yy) in itertools.product(range(5), [(p1, y), (p2, y + 1)]):
        for nth, word in [(2, 'jedes zweite'), (3, 'jedes dritte'), (4, 'jedes vierte'), (5, 'jedes fünfte'), (10, 'jedes zehnte'), (20, 'jedes zwanzigste')]:
            d = pp[k] / 1000 - 1 / nth
            s = f'Im Jahr {yy} erhielt annähernd {word} Spiel die Einstufung „{CAT[k]}“.'
            if abs(d) < 0.006:
                true.append(s)
            elif abs(d) > 0.04 and abs(d) < 0.12:
                false.append(s)
    k = R.randrange(1, 4)
    lim = 100 * round(c2[k] / 100 + R.choice([-1, 1]) * 0.6)
    if abs(c2[k] - lim) > 20:
        (true if c2[k] < lim else false).append(f'Im Jahr {y + 1} wurden weniger als ${th(lim)}$ Spiele der Kategorie „{CAT[k]}“ zugeordnet.')
    true, false = uniq(true, false)
    kw = {f'a{i}': dm(p1[i] / 10) for i in range(6)}
    kw.update({f'b{i}': dm(p2[i] / 10) for i in range(6)})
    add2(V, R, true, false, y1=y, y2=y + 1, n1=th(n1), n2=th(n2), **kw)
FIG = tablefig(['Einstufung', 'Anteil [[o.y1]]', 'Anteil [[o.y2]]'], [[CAT[i], f'$[[o.a{i}]]\\,\\%$', f'$[[o.b{i}]]\\,\\%$'] for i in range(6)])
G.mc2('videospiele-altersfreigaben-anteile', '1_355', 'Computer- und Videospiele', 2, 3, TAGS + ['tabelle', 'relative-haeufigkeit', 'prozent'], V, 13, 'Computer- und Videospiele', 'WS 1.1',
      '''Computer- und Videospiele müssen vor ihrer Markteinführung ein Einstufungsverfahren durchlaufen, bei dem festgelegt wird, welches Mindestalter für den Erwerb des Spiels erreicht sein muss. Im Jahr [[o.y2]] wurden $[[o.n2]]$ Spiele dieser Einstufung unterzogen, im Jahr [[o.y1]] waren es $[[o.n1]]$ Spiele. Die nachstehende Tabelle zeigt die Verteilung der Einstufungen.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Absolute Anzahl $=$ Anteil $\\cdot$ Gesamtzahl des jeweiligen Jahres. „Jedes dritte Spiel“ entspricht einem Anteil von rund $33\\,\\%$.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, figs=FIG, calc=True)

# ---------------------------------------------------------------- 1_331 Schulstatistik (2 aus 5, Tabelle)
V = []
tries = 0
while len(V) < 60 and tries < 8000:
    tries += 1
    n = 6
    regs = ['A', 'B', 'C', 'D', 'E', 'F']
    tot = [R.randrange(8, 65) * 1000 + R.randrange(0, 1000, 100) for _ in regs]
    ahs = [round(t * R.randrange(15, 55) / 100, -2) for t in tot]
    share = [a / t for a, t in zip(ahs, tot)]
    if len(set(tot)) < n or min(abs(a - b) for a, b in itertools.combinations(share, 2)) < 0.02:
        continue
    true, false = [], []
    for i, j in R.sample(list(itertools.permutations(range(n), 2)), 4):
        (true if share[i] > share[j] else false).append(f'In Region {regs[i]} ist der Anteil der Schüler:innen der AHS-Unterstufe größer als in Region {regs[j]}.')
    imax = tot.index(max(tot))
    for i in R.sample(range(n), 3):
        if sorted(tot)[-1] - sorted(tot)[-2] > 1500:
            (true if i == imax else false).append(f'In Region {regs[i]} gibt es die meisten Schüler:innen in den 1. bis 4. Klassen.')
    ismax = share.index(max(share))
    for i in R.sample(range(n), 2):
        (true if i == ismax else false).append(f'Der Anteil der Schüler:innen der AHS-Unterstufe ist in Region {regs[i]} höher als in allen anderen Regionen.')
    for i, j in R.sample(list(itertools.permutations(range(n), 2)), 3):
        if abs(ahs[i] - tot[j]) > 1500:
            (true if ahs[i] > tot[j] else false).append(f'In Region {regs[i]} gehen mehr Schüler:innen in die AHS-Unterstufe als in Region {regs[j]} in die 1. bis 4. Klasse insgesamt.')
    for i in R.sample(range(n), 2):
        k = (tot[i] - ahs[i]) / ahs[i]
        for m in (2, 3, 4):
            s = f'In Region {regs[i]} gehen ca. {m}-mal so viele Schüler:innen in die Mittelschule wie in die AHS-Unterstufe.'
            if abs(k - m) < 0.1:
                true.append(s)
            elif abs(k - m) > 0.6:
                false.append(s)
    true, false = uniq(true, false)
    kw = {f't{i}': th(tot[i]) for i in range(n)}
    kw.update({f'h{i}': th(ahs[i]) for i in range(n)})
    add2(V, R, true, false, **kw)
FIG = tablefig(['Region', 'AHS-Unterstufe', 'gesamt 1.–4. Klasse'], [[g, f'$[[o.h{i}]]$', f'$[[o.t{i}]]$'] for i, g in enumerate('ABCDEF')])
G.mc2('schulstatistik-anteile-regionen', '1_331', 'Schulstatistik', 2, 3, TAGS + ['tabelle', 'relative-haeufigkeit'], V, 14, 'Schulstatistik', 'WS 1.1',
      '''Die nachstehende Tabelle stellt für ein Schuljahr in sechs Regionen eines Landes folgende Daten dar:

- die Anzahl der Schüler:innen **nur** aus der AHS-Unterstufe
- die Gesamtanzahl der Schüler:innen der 1. bis 4. Klasse (Mittelschule **und** AHS-Unterstufe)

Kreuzen Sie die beiden Aussagen an, die aus der Tabelle gefolgert werden können.''',
      'Anteil $=$ AHS-Unterstufe durch Gesamtzahl; Mittelschule $=$ Gesamtzahl minus AHS-Unterstufe.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, figs=FIG, calc=True)
