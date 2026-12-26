"""Mathago Statistik (AHS Teil 1), Teil 1: 1_680, 1_632, 1_547, 1_499, 1_451."""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Statistik', fmt='AHS_TYP_1', area='ws', grade=10, seed=9401)
R = G.R
TAGS = ['statistik', 'daten-interpretieren']

# ---------------------------------------------------------------- 1_680 Erwerbstätige (2 aus 5, Tabelle statt Säulendiagramm)
REG = ['A', 'B', 'C', 'D', 'E', 'F']
SECT = [('Industrie', 'in der Industrie'), ('Bau', 'im Bau'), ('Handel', 'im Handel')]
V = []
tries = 0
while len(V) < 60 and tries < 5000:
    tries += 1
    n = R.choice([5, 6])
    regs = REG[:n]
    data = {g: [R.randrange(10, 180) * 1000, R.randrange(8, 80) * 1000, R.randrange(15, 130) * 1000] for g in regs}
    vals = [v for g in regs for v in data[g]]
    if len(set(vals)) < len(vals):
        continue
    true, false = [], []
    for si, (sn, sin) in enumerate(SECT):
        best = max(regs, key=lambda g: data[g][si])
        second = sorted((data[g][si] for g in regs), reverse=True)[1]
        if data[best][si] - second < 4000:
            continue
        for g in R.sample(regs, 3):
            (true if g == best else false).append(f'{sin[0].upper() + sin[1:]} hatte Region {g} mehr Erwerbstätige als jede andere Region.')
    for a, b in [(2, 1), (0, 1), (2, 0)]:
        ok = all(data[g][a] > data[g][b] for g in regs)
        near = any(abs(data[g][a] - data[g][b]) < 3000 for g in regs)
        if not near:
            (true if ok else false).append(f'In jeder Region gab es mehr Erwerbstätige {SECT[a][1]} als {SECT[b][1]}.')
    for g in R.sample(regs, 3):
        d = data[g][2] - data[g][0] - data[g][1]
        if abs(d) > 3000:
            (true if d > 0 else false).append(f'Region {g} hatte mehr Erwerbstätige im Handel als in Industrie und Bau zusammen.')
    for g, h in R.sample(list(itertools.permutations(regs, 2)), 4):
        d = sum(data[g]) - data[h][0]
        if abs(d) > 3000:
            (true if d > 0 else false).append(f'Region {g} hatte in allen drei Bereichen zusammen mehr Erwerbstätige als Region {h} allein in der Industrie.')
    true, false = list(dict.fromkeys(true)), list(dict.fromkeys(false))
    rows = {f'r{i}': g for i, g in enumerate(regs)}
    cells = {f'c{i}{j}': th(data[g][j]) for i, g in enumerate(regs) for j in range(3)}
    if n == 5:
        cells.update({f'c5{j}': '–' for j in range(3)})
        rows['r5'] = '–'
    add2(V, R, true, false, **rows, **cells)
FIG = tablefig(['Region', 'Industrie', 'Bau', 'Handel'], [[f'[[o.r{i}]]'] + [f'$[[o.c{i}{j}]]$' for j in range(3)] for i in range(6)])
G.mc2('erwerbstaetige-regionen-tabelle-aussagen', '1_680', 'Erwerbstätige', 1, 3, TAGS + ['tabelle'], V, 6, 'Erwerbstätige', 'WS 1.1',
      '''Die nachstehende Tabelle zeigt die Anzahl der Erwerbstätigen in drei Wirtschaftsbereichen für die Regionen eines Landes in einem bestimmten Jahr (Regionen ohne Eintrag gibt es nicht).

Kreuzen Sie die beiden Aussagen an, die sich aus der Tabelle ableiten lassen.''',
      'Vergleichen Sie für jede Aussage genau die genannten Werte; bei „jede Region“ muss die Aussage für alle Zeilen gelten.',
      'Richtig sind: [[o.R1]] [[o.R2]] Die übrigen Aussagen widersprechen mindestens einem Tabellenwert.', nR=2, nF=3, figs=FIG)

# ---------------------------------------------------------------- 1_632 Hausübungen und Schularbeit (2 aus 5, Punktwolke)
V = []
tries = 0
while len(V) < 60 and tries < 5000:
    tries += 1
    hmax, pmax, n = R.choice([(15, 48), (12, 40), (20, 60), (10, 36)]) + (R.choice([16, 18, 20]),)
    pts = set()
    while len(pts) < n:
        x = R.randrange(1, hmax + 1)
        y = round(pmax * (0.25 + 0.7 * x / hmax) + R.gauss(0, pmax * 0.09))
        if 0 <= y <= pmax:
            pts.add((x, y))
    pts = sorted(pts)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    true, false = [], []
    ylo, yhi = min(ys), max(ys)
    at_lo = [x for x, y in pts if y == ylo]
    at_hi = [x for x, y in pts if y == yhi]
    if len(at_lo) == 1:
        (true if at_lo[0] == min(xs) and xs.count(min(xs)) == 1 else false).append('Die Schülerin mit der geringsten Punkteanzahl bei der Schularbeit hat die wenigsten Hausübungen abgegeben.')
    if len(at_hi) == 1:
        (true if at_hi[0] == hmax else false).append('Die Schülerin mit den meisten Punkten bei der Schularbeit hat alle Hausübungen abgegeben.')
    for hx in [hmax // 2, hmax * 2 // 3, hmax * 3 // 4]:
        for py in sorted({5 * round(pmax * f / 5) for f in (0.6, 0.7, 0.8)}):
            ok = all(x > hx for x, y in pts if y > py)
            if any(y > py for x, y in pts) and all(abs(y - py) > 1 for x, y in pts):
                (true if ok else false).append(f'Nur Schülerinnen, die mehr als ${hx}$ Hausübungen abgegeben haben, erreichten mehr als ${py}$ Punkte.')
        hi = [y for x, y in pts if x >= hx]
        lo = [y for x, y in pts if x < hx]
        if hi and lo:
            d = sum(hi) / len(hi) - sum(lo) / len(lo)
            s = f'Schülerinnen mit mindestens ${hx}$ abgegebenen Hausübungen haben bei der Schularbeit im Durchschnitt mehr Punkte erzielt als jene mit weniger als ${hx}$ abgegebenen Hausübungen.'
            if abs(d) > 1:
                (true if d > 0 else false).append(s)
    dup = any(ys.count(y) > 1 and len({x for x, yy in pts if yy == y}) > 1 for y in ys)
    if dup:
        false.append('Aus der Anzahl der bei der Schularbeit erreichten Punkte kann man eindeutig auf die Anzahl der abgegebenen Hausübungen schließen.')
    false.append(f'Jede Schülerin, die mehr Hausübungen abgegeben hat als eine andere, hat auch mehr Punkte erreicht.') if any(
        x1 < x2 and y1 >= y2 for (x1, y1), (x2, y2) in itertools.combinations(pts, 2)) else None
    true, false = list(dict.fromkeys(true)), list(dict.fromkeys(false))
    kw = {f'p{i}x': x for i, (x, y) in enumerate(pts)}
    kw.update({f'p{i}y': y for i, (x, y) in enumerate(pts)})
    for i in range(len(pts), 20):  # gleich viele Felder für alle Varianten
        kw[f'p{i}x'], kw[f'p{i}y'] = pts[-1]
    add2(V, R, true, false, hmax=hmax, pmax=pmax, n=n, xm=hmax + 1, ym=pmax + 2, **kw)
G.mc2('hausuebungen-schularbeit-punktwolke', '1_632', 'Hausübungen und Schularbeit', 2, 3, TAGS + ['punktwolke'], V, 8, 'Hausübungen und Schularbeit', 'WS 1.1',
      '''In einer Klasse, in der ausschließlich Mädchen sind, waren bis zu einer Schularbeit $[[o.hmax]]$ Hausübungen abzugeben. Bei der Schularbeit waren maximal $[[o.pmax]]$ Punkte zu erreichen.

Im nachstehenden Punktwolkendiagramm werden für jede der insgesamt $[[o.n]]$ Schülerinnen dieser Klasse die Anzahl der abgegebenen Hausübungen (waagrechte Achse) und die Anzahl der bei der Schularbeit erreichten Punkte (senkrechte Achse) dargestellt; keine zwei Schülerinnen haben dasselbe Wertepaar.

Kreuzen Sie die beiden Aussagen an, die das Punktwolkendiagramm korrekt interpretieren.''',
      'Prüfen Sie jede Aussage an den einzelnen Punkten: „nur“ bedeutet, dass es keinen Gegenbeispiel-Punkt geben darf; Durchschnitte grob abschätzen.',
      'Richtig sind: [[o.R1]] [[o.R2]] Eine Punktwolke zeigt einen Trend, aber keinen eindeutigen Zusammenhang zwischen den Merkmalen.', nR=2, nF=3,
      figs=scatterfig(20, ('0', 'o.xm'), ('0', 'o.ym'), 'Punktwolke: waagrecht die Anzahl der abgegebenen Hausübungen, senkrecht die erreichten Punkte bei der Schularbeit.', yl='Punkte'))

# ---------------------------------------------------------------- 1_547 Wanderungsbilanz (2 aus 5, Tabelle)
V = []
tries = 0
while len(V) < 60 and tries < 5000:
    tries += 1
    y0 = R.choice([2001, 2005, 2009, 2011])
    vals = [R.choice([-1, 1, 1, 1, 2, 2, 3]) * R.randrange(1, 9) * 5000 for _ in range(10)]
    if sum(v < 0 for v in vals) < 1 or len(set(vals)) < 8:
        continue
    yrs = list(range(y0, y0 + 10))
    true, false = [], []
    for i in R.sample(range(10), 3):
        v = vals[i]
        if v > 0:
            true.append(f'Im Jahr {yrs[i]} sind um ca. ${th(v)}$ Personen mehr zugewandert als abgewandert.')
            w = R.choice([x for x in vals if x != v and x > 0] or [v + 10000])
            false.append(f'Im Jahr {yrs[i]} sind um ca. ${th(w)}$ Personen mehr zugewandert als abgewandert.')
        else:
            true.append(f'Im Jahr {yrs[i]} sind um ca. ${th(-v)}$ Personen mehr abgewandert als zugewandert.')
            false.append(f'Im Jahr {yrs[i]} sind um ca. ${th(-v)}$ Personen mehr zugewandert als abgewandert.')
    neg = sum(v < 0 for v in vals)
    true.append(f'Im dargestellten Zeitraum gibt es {neg} Jahr{"e" if neg != 1 else ""}, in denen die Anzahl der Zuwanderungen geringer als die Anzahl der Abwanderungen war.')
    for k in (neg + 1, neg + 2, max(neg - 1, 0)):
        if k != neg:
            false.append(f'Im dargestellten Zeitraum gibt es {k} Jahr{"e" if k != 1 else ""}, in denen die Anzahl der Zuwanderungen geringer als die Anzahl der Abwanderungen war.')
    for i in range(9):
        a, b = vals[i], vals[i + 1]
        if a > 0 and b > 0 and a != b:
            p = (b - a) / a * 100
            if abs(p - round(p)) < 1e-9 and abs(p) >= 20:
                true.append(f'Die Veränderung der Wanderungsbilanz vom Jahr {yrs[i]} auf das Jahr {yrs[i + 1]} beträgt ${"+" if p > 0 else "-"}{r(abs(p), 0)}\\,\\%$.')
                false.append(f'Die Veränderung der Wanderungsbilanz vom Jahr {yrs[i]} auf das Jahr {yrs[i + 1]} beträgt ${"+" if p > 0 else "-"}{r(abs((b - a) / b * 100), 0)}\\,\\%$.') if abs(abs((b - a) / b) - abs(p / 100)) > 0.05 else None
    for i, j in itertools.permutations(range(10), 2):
        if vals[j] > 0 and vals[i] > 0:
            q = vals[i] / vals[j]
            s = f'Die Wanderungsbilanz des Jahres {yrs[i]} ist doppelt so groß wie die des Jahres {yrs[j]}.'
            if q == 2:
                true.append(s)
            elif 1.2 < q < 1.6 or 2.6 < q < 3.2:
                false.append(s)
    true, false = list(dict.fromkeys(true)), list(dict.fromkeys(false))
    kw = {f'y{i}': yrs[i] for i in range(10)}
    kw.update({f'w{i}': (('-' if vals[i] < 0 else '') + th(abs(vals[i]))) for i in range(10)})
    add2(V, R, true, false, **kw)
FIG = tablefig(['Jahr', 'Wanderungsbilanz (Personen)'], [[f'[[o.y{i}]]', f'$[[o.w{i}]]$'] for i in range(10)])
G.mc2('wanderungsbilanz-tabelle-aussagen', '1_547', 'Wanderungsbilanz', 2, 3, TAGS + ['tabelle', 'relative-aenderung'], V, 9, 'Wanderungsbilanz für Österreich', 'WS 1.1',
      '''Die Differenz aus der Anzahl der in einem bestimmten Zeitraum in ein Land zugewanderten Personen und der Anzahl der in diesem Zeitraum aus diesem Land abgewanderten Personen bezeichnet man als *Wanderungsbilanz*.

In der nachstehenden Tabelle ist die jährliche Wanderungsbilanz eines Landes über zehn Jahre (gerundet) dargestellt.

Kreuzen Sie die beiden Aussagen an, die eine korrekte Interpretation der Tabelle darstellen.''',
      'Positive Bilanz: mehr Zu- als Abwanderung, negative Bilanz: umgekehrt. Prozentuelle Veränderung: Differenz durch den Ausgangswert.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, figs=FIG)

# ---------------------------------------------------------------- 1_499 Verurteilungen Jugendlicher (1 aus 6)
CTX = [('Die Anzahl der Verurteilungen Jugendlicher betrug in einem Land im Jahr 2010', 'Verurteilungen je $100\\,000$ Jugendliche', 'Jugendliche'),
       ('Die Anzahl der Verkehrsunfälle mit Personenschaden betrug in einem Land in einem Jahr', 'Unfälle je $100\\,000$ Einwohner:innen', 'Einwohner:innen'),
       ('Die Anzahl der gemeldeten Grippefälle betrug in einem Bundesland in einer Woche', 'Fälle je $100\\,000$ Einwohner:innen', 'Einwohner:innen'),
       ('Die Anzahl der Studienabbrüche betrug an einer Universität in einem Jahr', 'Abbrüche je $100\\,000$ Studierende', 'Studierende')]
V = []
for (intro, per, who), A, rr in G.grid(CTX, [3063, 2460, 4180, 1875, 5320, 3640], [792, 615, 1240, 480, 960, 1530], n=200):
    N = A / rr * 100000
    if not 100000 < N < 2_000_000:
        continue
    cand = [round(N, -3), rr * 1000, A * 1000, (A + rr) * 1000, round(rr / A * 1e6, -3), round(rr / A * 1e7, -3)]
    lab = [f'${th(c)}$' for c in cand]
    if len(set(lab)) < 6:
        continue
    V.append({'intro': intro, 'per': per, 'who': who, 'abs': th(A), 'rr': th(rr), 'N': th(round(N, -3)),
              **dict(zip('ABCDEF', lab))})
G.mc('verurteilungen-je-100000-gesamtzahl', '1_499', 'Verurteilungen Jugendlicher', 2, 2, TAGS + ['relative-haeufigkeit'], V, 10, 'Verurteilungen Jugendlicher', 'WS 1.1',
     '''[[o.intro]] $[[o.abs]]$. Bezogen auf $100\\,000$ [[o.who]] entspricht das $[[o.rr]]$ [[o.per]].

Wie viele [[o.who]] gab es in etwa insgesamt? Kreuzen Sie die zutreffende Anzahl an.''',
     'Ansatz: $\\frac{\\text{absolute Anzahl}}{\\text{Gesamtzahl}} = \\frac{\\text{Anzahl je } 100\\,000}{100\\,000}$.',
     'Gesamtzahl $= \\frac{[[o.abs]]}{[[o.rr]]} \\cdot 100\\,000 \\approx [[o.N]]$.', keys='ABCDEF', calc=True)

# ---------------------------------------------------------------- 1_451 Körpergrößen (2 aus 5, Boxplot)
CTX = [('Die Körpergrößen der {n} Schüler:innen einer Schulstufe wurden in Zentimetern gemessen', 'Schüler:innen', 'eine Schülerin bzw. ein Schüler', 'cm', 'groß', 'kleiner', 'größer', [(164, 170, 178, 185, 2), (152, 158, 163, 171, 2), (158, 166, 171, 180, 2)]),
       ('Die Wartezeiten von {n} Kund:innen einer Servicehotline wurden in Minuten gemessen', 'Wartezeiten', 'eine Wartezeit', 'min', 'lang', 'kürzer', 'länger', [(2, 5, 8, 14, 1), (1, 4, 6, 12, 1), (3, 6, 10, 17, 1)]),
       ('Die Laufzeiten von {n} Teilnehmer:innen eines Volkslaufs wurden in Minuten gemessen', 'Laufzeiten', 'eine Laufzeit', 'min', 'lang', 'kürzer', 'länger', [(38, 44, 49, 58, 2), (42, 47, 53, 64, 2), (35, 41, 46, 55, 2)])]
V = []
for (intro, who, one, u, adj, less, more, shapes), n, si, sh in G.grid(CTX, [450, 200, 320, 160], range(3), [0, 1, 2, -1], n=200):
    q1, md, q3, mx, st = shapes[si]
    mi = q1 - st * 3
    q1, md, q3, mx, mi = q1 + sh * st, md + sh * st, q3 + sh * st, mx + sh * st, mi + sh * st
    mid = (mi + mx) / 2
    true = [f'Höchstens $50\\,\\%$ der {who} sind {less} als ${md}$ {u}.',
            f'Mindestens {one} ist genau ${mx}$ {u} {adj}.',
            f'Mindestens $75\\,\\%$ der {who} sind mindestens ${q1}$ {u} {adj}.',
            f'Höchstens $25\\,\\%$ der {who} sind {more} als ${q3}$ {u}.',
            f'Mindestens $50\\,\\%$ der {who} sind mindestens ${q1}$ {u} und höchstens ${q3}$ {u} {adj}.',
            f'Die Spannweite beträgt ${mx - mi}$ {u}.']
    false = [f'$60\\,\\%$ der {who} sind genau ${md + st}$ {u} {adj}.',
             f'Mindestens $75\\,\\%$ der {who} sind {more} als ${q3}$ {u}.',
             f'Höchstens $50\\,\\%$ der {who} sind mindestens ${mi}$ {u} und höchstens ${q3}$ {u} {adj}.',
             f'Mindestens $50\\,\\%$ der {who} sind {less} als ${q1}$ {u}.',
             f'Die Spannweite beträgt ${q3 - q1}$ {u}.',
             f'Genau $25\\,\\%$ der {who} sind genau ${q1}$ {u} {adj}.']
    if mid != md:
        false.append(f'Genau die Hälfte der {who} ist {more} als ${r(mid, 1)}$ {u}.')
    for _ in range(2):
        add2(V, R, true, false, intro=intro.format(n=n), u=u, bmi=mi, bq1=q1, bmd=md, bq3=q3, bma=mx, lo=mi - 2 * st, hi=mx + 2 * st, st=st)
G.mc2('boxplot-aussagen-quartile', '1_451', 'Körpergrößen', 1, 3, TAGS + ['boxplot', 'quartile'], V, 10, 'Körpergrößen', 'WS 1.1',
      '''[[o.intro]] und deren Verteilung wurde in einem Kastenschaubild (Boxplot) grafisch dargestellt.

Zur Interpretation dieses Kastenschaubilds werden verschiedene Aussagen getätigt. Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Im Boxplot liegen zwischen Minimum und 1. Quartil, 1. Quartil und Median, Median und 3. Quartil sowie 3. Quartil und Maximum jeweils etwa ein Viertel der Werte. Minimum und Maximum kommen sicher vor, andere Einzelwerte sind nicht ablesbar.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=boxfig([('', 'b')], ('o.lo', 'o.hi'), "{ calc: 'o.st' }", 'Boxplot: Minimum [[o.bmi]], 1. Quartil [[o.bq1]], Median [[o.bmd]], 3. Quartil [[o.bq3]], Maximum [[o.bma]] (Einheit [[o.u]]).'))
