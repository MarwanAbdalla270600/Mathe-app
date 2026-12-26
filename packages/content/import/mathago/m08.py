"""Mathago Wahrscheinlichkeit / Wahrscheinlichkeitsverteilung (AHS Teil 1): 1_825, 1_585, 1_498, 1_730, 1_546, 1_376, 1_587, 1_423, 1_399, 1_327."""
import sys, pathlib, itertools, math
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Wahrscheinlichkeit', fmt='AHS_TYP_1', area='ws', grade=11, seed=9801)
R = G.R
TAGS = ['wahrscheinlichkeit']


def fr(x):
    x = Fr(x).limit_denominator(10000)
    return f'\\frac{{{x.numerator}}}{{{x.denominator}}}' if x.denominator != 1 else str(x.numerator)


# ---------------------------------------------------------------- 1_825 Schätzwert (1 aus 4)
CTX = ['Bei einem bestimmten Zufallsversuch tritt das Ereignis $E$ mit der Wahrscheinlichkeit $P(E)$ auf.',
       'Ein Reißnagel wird geworfen; das Ereignis $E$ „Spitze zeigt nach oben“ tritt mit der Wahrscheinlichkeit $P(E)$ auf.',
       'Bei einem Glücksrad mit ungleich großen Sektoren tritt das Ereignis $E$ „rot“ mit der Wahrscheinlichkeit $P(E)$ auf.',
       'In einer Produktion ist ein Stück mit der Wahrscheinlichkeit $P(E)$ fehlerhaft (Ereignis $E$).']
V = []
for ctx, (a, b), k in G.grid(CTX, [('a', 'b'), ('n', 'k'), ('N', 'h'), ('m', 'x'), ('s', 't')], range(4), n=80):
    pool = [f'$p = \\frac{{{a}}}{{{b}}}$', f'$p = \\frac{{{b}}}{{{a} + {b}}}$', f'$p = \\frac{{{a} - {b}}}{{{a}}}$', f'$p = {a} \\cdot {b}$', f'$p = \\frac{{1}}{{{a}}}$']
    w = [pool[(k + j) % 5] for j in range(3)]
    addmc(V, [f'$p = \\frac{{{b}}}{{{a}}}$'] + w, ctx=ctx, a=a, b=b)
G.mc('schaetzwert-relative-haeufigkeit-formel', '1_825', 'Schätzwert', 1, 1, TAGS + ['relative-haeufigkeit', 'schaetzwert'], V, 5, 'Schätzwert', 'WS 2.2',
     '''[[o.ctx]]

Im Rahmen einer Versuchsreihe wird dieser Zufallsversuch $[[o.a]]$-mal durchgeführt ($[[o.a]] \\in \\mathbb{N}$ und $[[o.a]] > 1$). Dabei tritt das Ereignis $E$ insgesamt $[[o.b]]$-mal auf ($[[o.b]] \\in \\mathbb{N}$).

Für die unbekannte Wahrscheinlichkeit $P(E)$ soll ein Schätzwert $p$ bestimmt werden. Kreuzen Sie die passende Formel an.''',
     'Als Schätzwert für eine Wahrscheinlichkeit verwendet man die relative Häufigkeit: Anzahl der Treffer durch Anzahl der Versuche.',
     'Relative Häufigkeit: [[o.A]].')

# ---------------------------------------------------------------- 1_585 Schätzwert für die Wahrscheinlichkeit (1 aus 4)
V = []
for n, ds, item in G.grid([100, 50, 200, 80], [(6, 3, 4), (2, 5, 8), (7, 1, 4), (3, 3, 9), (5, 8, 2), (10, 4, 7), (1, 6, 2)], [('Packung', 'Stück', 'In der ersten Packung', 'in der zweiten', 'in der dritten'), ('Kiste', 'Flaschen', 'In der ersten Kiste', 'in der zweiten', 'in der dritten'), ('Karton', 'Teile', 'Im ersten Karton', 'im zweiten', 'im dritten')], n=84):
    if max(ds) >= n // 2:
        continue
    S, N = sum(ds), 3 * n
    cand = [S / N, ds[2] / n, max(ds) / n, S / n, sorted(ds)[1] / n]
    lab = list(dict.fromkeys(f'$p = {r(c, 4)}$' for c in cand))
    if len(lab) < 4:
        continue
    addmc(V, lab[:1] + R.sample(lab[1:], 3), n=n, d0=ds[0], d1=ds[1], d2=ds[2], cont=item[0], it=item[1], i1=item[2], i2=item[3], i3=item[4], S=S, N=N, p=r(S / N, 4))
G.mc('schaetzwert-fehlerwahrscheinlichkeit-packungen', '1_585', 'Schätzwert für die Wahrscheinlichkeit', 1, 2, TAGS + ['relative-haeufigkeit', 'schaetzwert'], V, 6, 'Schätzwert für die Wahrscheinlichkeit', 'WS 2.2',
     '''In einer Fabrik wird mithilfe einer Maschine ein Produkt erzeugt, von dem jeweils $[[o.n]]$ [[o.it]] in eine Verpackungseinheit ([[o.cont]]) kommen.

Im Anschluss an eine Neueinstellung der Maschine werden drei Einheiten erzeugt und kontrolliert: [[o.i1]] sind $[[o.d0]]$, [[o.i2]] $[[o.d1]]$ und [[o.i3]] $[[o.d2]]$ fehlerhafte [[o.it]].

Kreuzen Sie den auf diesen Daten basierenden, möglichst zuverlässigen Schätzwert für die Wahrscheinlichkeit $p$ an, dass ein von der neu eingestellten Maschine erzeugtes Stück fehlerhaft ist.''',
     'Je mehr Daten verwendet werden, desto zuverlässiger ist der Schätzwert: alle kontrollierten Stücke zusammenfassen.',
     '$p = \\frac{[[o.S]]}{[[o.N]]} = [[o.p]]$', calc=True)

# ---------------------------------------------------------------- 1_498 Mädchengeburt (1 aus 4)
V = []
for (B, M), y in G.grid([(42162, 39560), (44210, 41870), (43605, 41022), (40118, 38251), (45380, 42967), (41377, 39004), (39920, 37711)], [2014, 2016, 2018, 2021], n=40):
    cand = [M / (B + M), M / B, B / (B + M), (B - M) / (B + M) + 0.5]
    lab = list(dict.fromkeys(f'$p \\approx {r(c, 3)}$' for c in cand))
    if len(lab) < 4:
        continue
    addmc(V, lab, nb=th(B), nm=th(M), y=y, p=r(M / (B + M), 3))
G.mc('maedchengeburt-schaetzwert', '1_498', 'Wahrscheinlichkeit für eine Mädchengeburt', 1, 2, TAGS + ['relative-haeufigkeit', 'schaetzwert'], V, 6, 'Wahrscheinlichkeit für eine Mädchengeburt', 'WS 2.2',
     '''Im Jahr [[o.y]] wurden in einem Land $[[o.nb]]$ Buben und $[[o.nm]]$ Mädchen geboren.

Kreuzen Sie anhand dieser Daten den Schätzwert für die Wahrscheinlichkeit $p$ an, dass ein in diesem Land geborenes Kind ein Mädchen ist.''',
     'Relative Häufigkeit: Anzahl der Mädchen durch die Anzahl aller Geburten.',
     '$p = \\frac{[[o.nm]]}{[[o.nb]] + [[o.nm]]} \\approx [[o.p]]$', calc=True)

# ---------------------------------------------------------------- 1_730 Ziehungswahrscheinlichkeit (1 aus 4)
V = []
for n, k, (c1, c2) in G.grid([5, 6, 7, 8, 9, 10], [2, 3, 4], [('blau', 'rot'), ('grün', 'gelb'), ('weiß', 'schwarz')], n=60):
    if k >= n:
        continue
    cand = [Fr(k, n), Fr(k - 1, n - 1), Fr(k, n) * Fr(k - 1, n - 1), Fr(k, n - 1), Fr(n - k, n) * Fr(k, n - 1)]
    lab = list(dict.fromkeys(f'$p = {fr(c)}$' for c in cand))
    if lab[0] in lab[1:] or len(lab) < 4:
        continue
    addmc(V, lab[:1] + R.sample(lab[1:], 3), n=n, k=k, c1=c1, c2=c2, m=n - k, p=fr(Fr(k, n)))
G.mc('ziehen-ohne-zuruecklegen-zweiter-zug', '1_730', 'Ziehungswahrscheinlichkeit', 2, 2, TAGS + ['baumdiagramm', 'ohne-zuruecklegen'], V, 7, 'Ziehungswahrscheinlichkeit', 'WS 2.3',
     '''In einem Behälter befinden sich $[[o.n]]$ Kugeln. Zwei Kugeln werden nacheinander ohne Zurücklegen gezogen (dabei wird angenommen, dass jede Ziehung von zwei Kugeln die gleiche Wahrscheinlichkeit hat). $[[o.k]]$ der $[[o.n]]$ Kugeln im Behälter sind [[o.c1]], die anderen Kugeln sind [[o.c2]]. Mit $p$ wird die Wahrscheinlichkeit bezeichnet, beim zweiten Zug eine [[o.c1]]e Kugel zu ziehen.

Kreuzen Sie die Wahrscheinlichkeit $p$ an.''',
     'Summe der beiden Pfade „erster Zug beliebig, zweiter Zug [[o.c1]]“ im Baumdiagramm – oder Symmetrieüberlegung: Jede Kugel ist mit gleicher Wahrscheinlichkeit die zweite gezogene.',
     '$p = \\frac{[[o.k]]}{[[o.n]]} \\cdot \\frac{[[o.k]] - 1}{[[o.n]] - 1} + \\frac{[[o.m]]}{[[o.n]]} \\cdot \\frac{[[o.k]]}{[[o.n]] - 1} = [[o.p]]$')

# ---------------------------------------------------------------- 1_546 Alarmanlagen (1 aus 4)
CTX = [('Eine bestimmte Alarmanlage löst jeweils mit der Wahrscheinlichkeit {p} im Einbruchsfall Alarm aus.', 'dieser Anlagen in ihr Haus so einbauen, dass sie unabhängig voneinander Alarm auslösen', 'Eine Familie lässt', 'im Einbruchsfall mindestens eine der Anlagen Alarm auslöst'),
       ('Ein Rauchmelder schlägt im Brandfall mit der Wahrscheinlichkeit {p} Alarm.', 'dieser Rauchmelder so in einem Raum, dass sie unabhängig voneinander Alarm schlagen', 'Ein Hotel installiert', 'im Brandfall mindestens einer der Rauchmelder Alarm schlägt'),
       ('Eine Pumpe springt im Bedarfsfall mit der Wahrscheinlichkeit {p} an.', 'dieser Pumpen, die unabhängig voneinander anspringen', 'Ein Betrieb verwendet', 'im Bedarfsfall mindestens eine der Pumpen anspringt')]
V = []
for (intro, mid, who, ev), p, n in G.grid(CTX, [0.9, 0.8, 0.95, 0.85, 0.7, 0.75], [2, 3], n=60):
    q = 1 - p
    cand = [1 - q ** n, p ** n, 1 - p ** n, n * p * q ** (n - 1), p]
    lab = list(dict.fromkeys(f'${r(c, 4)}$' for c in cand))
    if len(lab) < 4:
        continue
    addmc(V, lab[:1] + R.sample(lab[1:], 3), intro=intro.format(p=f'${dm(p)}$'), mid=mid, who=who, ev=ev, n=['', '', 'zwei', 'drei'][n], nn=n, q=dm(round(q, 2)), P=r(1 - q ** n, 4))
G.mc('mindestens-eine-anlage-gegenereignis', '1_546', 'Alarmanlagen', 1, 2, TAGS + ['gegenereignis', 'unabhaengigkeit'], V, 8, 'Alarmanlagen', 'WS 2.3',
     '''[[o.intro]]

[[o.who]] [[o.n]] [[o.mid]].

Kreuzen Sie die Wahrscheinlichkeit an, dass [[o.ev]].''',
     'Gegenereignis von „mindestens eine“ ist „keine“: $P(\\text{mindestens eine}) = 1 - P(\\text{keine})$.',
     '$1 - [[o.q]]^{[[o.nn]]} = [[o.P]]$', calc=True)

# ---------------------------------------------------------------- 1_376 Baumdiagramm (1 aus 4)
V = []
for nr, nb, ng in G.grid([10, 6, 8, 5, 12, 9], [15, 10, 12, 8, 6], [5, 4, 6, 3, 2], n=150):
    N = nr + nb + ng
    cnt = [nr, nb, ng]
    first = [Fr(c, N) for c in cnt]
    sec = [[Fr(cnt[j] - (i == j), N - 1) for j in range(3)] for i in range(3)]
    same = sum(first[i] * sec[i][i] for i in range(3))
    cand = [same, sum(f * f for f in first), sum(first[i] * sec[i][i] for i in range(2)), 1 - same, first[0] * sec[0][0]]
    lab = list(dict.fromkeys(f'${fr(c)}$' for c in cand))
    if lab[0] in lab[1:] or len(lab) < 4:
        continue
    kw = {f'f{i}': fr(first[i]) for i in range(3)}
    kw.update({f's{i}{j}': fr(sec[i][j]) for i in range(3) for j in range(3)})
    addmc(V, lab[:1] + R.sample(lab[1:], 3), P=fr(same), **kw)
COL = ['R', 'B', 'G']
FIG = '''    figures:
      - kind: tree
        root:
          children:
''' + ''.join(f'''            - label: {COL[i]}
              edge: '[[o.f{i}]]'
              children:
''' + ''.join(f"                - {{ label: {COL[j]}, edge: '[[o.s{i}{j}]]' }}\n" for j in range(3)) for i in range(3)) + '''        description: 'Baumdiagramm mit zwei Stufen: erster Zug R, B oder G, zweiter Zug jeweils R, B oder G, mit den Wahrscheinlichkeiten an den Ästen.'
'''
G.mc('baumdiagramm-zwei-kugeln-gleiche-farbe', '1_376', 'Baumdiagramm', 2, 2, TAGS + ['baumdiagramm', 'pfadregeln'], V, 11, 'Baumdiagramm', 'WS 2.3',
     '''In einem Gefäß befinden sich rote, blaue und grüne Kugeln. Es werden zwei Kugeln gezogen. Das folgende Baumdiagramm veranschaulicht die möglichen Ergebnisse des Zufallsversuchs (R … rote Kugel, B … blaue Kugel, G … grüne Kugel).

Kreuzen Sie die Wahrscheinlichkeit an, dass zwei Kugeln gleicher Farbe gezogen werden.''',
     'Pfadregeln: entlang eines Pfades multiplizieren, die Pfade R-R, B-B und G-G addieren.',
     '$P = [[o.f0]] \\cdot [[o.s00]] + [[o.f1]] \\cdot [[o.s11]] + [[o.f2]] \\cdot [[o.s22]] = [[o.P]]$', figs=FIG)

# ---------------------------------------------------------------- 1_587 Wahrscheinlichkeit bestimmen (1 aus 4, Tabelle)
G = Gen('Wahrscheinlichkeitsverteilung', fmt='AHS_TYP_1', area='ws', grade=11, seed=9802)
R = G.R
V = []
tries = 0
while len(V) < 60 and tries < 3000:
    tries += 1
    n, p = R.choice([(10, 0.4), (10, 0.35), (10, 0.5), (8, 0.5), (10, 0.3), (8, 0.4), (10, 0.45)])
    P = [round(math.comb(n, k) * p ** k * (1 - p) ** (n - k), 2) for k in range(n + 1)]
    P[max(range(n + 1), key=lambda k: P[k])] += round(1 - sum(P), 2)
    a = R.randrange(2, n - 3)
    b = a + R.choice([2, 3])
    cand = [sum(P[a:b]), sum(P[a:b + 1]), sum(P[a + 1:b]), sum(P[a + 1:b + 1]), sum(P[:b])]
    lab = list(dict.fromkeys(f'${r(c, 2)}$' for c in cand))
    if lab[0] in lab[1:] or len(lab) < 4 or min(P) < 0:
        continue
    kw = {f'p{k}': dm(P[k]) if k <= n else '–' for k in range(11)}
    kw.update({f'k{k}': k if k <= n else '–' for k in range(11)})
    addmc(V, lab[:1] + R.sample(lab[1:], 3), a=a, b=b, n=n, **kw)
FIG = tablefig(['$k$'] + [f'[[o.k{k}]]' for k in range(11)], [['$P(X = k)$'] + [f'$[[o.p{k}]]$' for k in range(11)]])
G.mc('wahrscheinlichkeitsverteilung-intervall-summe', '1_587', 'Wahrscheinlichkeit bestimmen', 1, 2, ['zufallsvariable', 'wahrscheinlichkeitsverteilung'], V, 5, 'Wahrscheinlichkeit bestimmen', 'WS 3.1',
     '''Die nachstehende Tabelle zeigt die (gerundete) Wahrscheinlichkeitsverteilung einer Zufallsvariablen $X$, die die Werte $0$ bis $[[o.n]]$ annehmen kann.

Kreuzen Sie den Näherungswert für die Wahrscheinlichkeit $P([[o.a]] \\leq X < [[o.b]])$ an.''',
     'Addieren Sie die Wahrscheinlichkeiten aller $k$, die die Ungleichung erfüllen. Achten Sie auf $\\leq$ und $<$.',
     '$P([[o.a]] \\leq X < [[o.b]])$ ist die Summe der Wahrscheinlichkeiten für $k = [[o.a]]$ bis $k = [[o.b]] - 1$: [[o.A]].', figs=FIG)

# ---------------------------------------------------------------- 1_423 Gewinn beim Glücksrad (1 aus 4)
V = []
tries = 0
while len(V) < 60 and tries < 3000:
    tries += 1
    m = R.choice([6, 8, 10])
    secs = [R.choice([0, 0, 0, 2, 5, 5, 10, 15, 20]) for _ in range(m)]
    E = R.choice([3, 4, 5, 6])
    pay = sum(secs) / m
    g = E - pay
    cand = [g, pay - E, pay, E - sum(set(secs)) / len(set(secs))]
    lab = list(dict.fromkeys(f'$E(G) = {r(c, 3)}$ €' for c in cand))
    if len(lab) < 4 or abs(g) < 0.1:
        continue
    vals = sorted(set(secs))
    desc = ', '.join(f'{secs.count(v)}-mal {v} €' for v in vals)
    addmc(V, lab, m=m, E=E, desc=desc, pay=r(pay, 3), g=r(g, 3))
G.mc('gluecksrad-erwartungswert-reingewinn-betreiber', '1_423', 'Gewinn beim Glücksrad', 2, 2, ['zufallsvariable', 'erwartungswert'], V, 8, 'Gewinn beim Glücksrad', 'WS 3.1',
     '''Ein Glücksrad ist in $[[o.m]]$ gleich große Sektoren unterteilt, die mit gleicher Wahrscheinlichkeit auftreten. Für einmaliges Drehen des Glücksrades muss ein Einsatz von $[[o.E]]$ € gezahlt werden. Die Auszahlungsbeträge der Sektoren sind: [[o.desc]].

Das Glücksrad wird einmal gedreht. Kreuzen Sie den Erwartungswert des Reingewinns $G$ (in Euro) aus der Sicht des Betreibers des Glücksrades an. Der Reingewinn ist die Differenz aus Einsatz und Auszahlungsbetrag.''',
     'Erwartete Auszahlung $=$ Summe aller Auszahlungen durch die Anzahl der Sektoren; Reingewinn des Betreibers $=$ Einsatz minus Auszahlung.',
     'Erwartete Auszahlung: $[[o.pay]]$ €, also $E(G) = [[o.E]] - [[o.pay]] = [[o.g]]$ €.', calc=True)

# ---------------------------------------------------------------- 1_399 Erwartungswert des Gewinns (1 aus 4)
V = []
for N, price, prizes in G.grid([100, 200, 500, 50], [5, 2, 3, 10], [((1, 100), (2, 50), (5, 20)), ((1, 200), (4, 25), (10, 10)), ((1, 50), (3, 20), (6, 5)), ((2, 100), (5, 30), (20, 5))], n=64):
    pay = sum(c * v for c, v in prizes) / N
    g = pay - price
    cand = [g, price - pay, pay, (sum(v for c, v in prizes) - price * N) / N]
    lab = list(dict.fromkeys(f'${r(c, 2)}$ €' for c in cand))
    if len(lab) < 4:
        continue
    desc = ', '.join([f'für {"den Haupttreffer" if prizes[0][0] == 1 else f"{prizes[0][0]} Haupttreffer je"} € {prizes[0][1]}'] + [f'für {c} weitere Treffer je € {v}' for c, v in prizes[1:]])
    addmc(V, lab, N=N, price=price, desc=desc, pay=r(pay, 2), g=r(g, 2))
G.mc('lose-erwartungswert-gewinn', '1_399', 'Erwartungswert des Gewinns', 2, 2, ['zufallsvariable', 'erwartungswert'], V, 8, 'Erwartungswert des Gewinns', 'WS 3.1',
     '''Bei einem Gewinnspiel gibt es $[[o.N]]$ Lose. Der Lospreis beträgt € $[[o.price]]$. Ausgezahlt werden: [[o.desc]]. Für alle weiteren Lose wird nichts ausgezahlt. Unter *Gewinn* versteht man *Auszahlung minus Lospreis*.

Kreuzen Sie den Erwartungswert des Gewinns aus der Sicht einer Person an, die ein Los kauft.''',
     'Erwartete Auszahlung pro Los $=$ Summe aller Auszahlungen durch die Anzahl der Lose; davon den Lospreis abziehen.',
     'Erwartete Auszahlung: $[[o.pay]]$ €, Erwartungswert des Gewinns: $[[o.pay]] - [[o.price]] = [[o.g]]$ €.', calc=True)

# ---------------------------------------------------------------- 1_327 Diskrete Zufallsvariable (1 aus 6)
V = []
for a, b, top in G.grid(range(1, 7), range(3, 11), [12, 15, 20], n=150):
    if b - a < 2 or b >= top:
        continue
    opts = [f'$P({a} \\leq X \\leq {b})$', f'$P(X \\leq {b}) - P(X \\leq {a})$', f'$P(X \\geq {a}) + P(X \\leq {b})$', f'$1 - P(X \\leq {a - 1})$',
            f'$P(X \\leq {b}) - P(X < {a - 1})$', f'$P({a} < X < {b})$']
    V.append({'a': a, 'b': b, 'top': top, **dict(zip('ABCDEF', opts))})
G.mc('zufallsvariable-bereich-ausdruck', '1_327', 'Diskrete Zufallsvariable', 1, 2, ['zufallsvariable', 'wahrscheinlichkeitsverteilung'], V, 9, 'Diskrete Zufallsvariable', 'WS 3.1',
     '''Eine diskrete Zufallsvariable $X$ kann die Werte $0, 1, 2, \\ldots, [[o.top]]$ annehmen. In einem Histogramm ihrer Wahrscheinlichkeitsverteilung sind die Rechtecke über den Werten $k = [[o.a]]$ bis $k = [[o.b]]$ (jeweils einschließlich) schraffiert.

Kreuzen Sie den Ausdruck an, der die Wahrscheinlichkeit beschreibt, die dem Inhalt der schraffierten Fläche entspricht.''',
     'Die schraffierte Fläche entspricht der Summe $P(X = [[o.a]]) + \\ldots + P(X = [[o.b]])$. Prüfen Sie bei jedem Ausdruck, welche Werte genau erfasst werden.',
     'Gesucht ist [[o.A]]. $P(X \\leq [[o.b]]) - P(X \\leq [[o.a]])$ lässt $k = [[o.a]]$ weg.', keys='ABCDEF')
