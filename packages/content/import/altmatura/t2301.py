"""Altmatura AHS, Haupttermin 2023 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(23011)
P = 'ahs-2023-PT1-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))

# ---------------------------------------------------------------- 01 Zahlen und Zahlenmengen
T = Alt(P + '01', 'zahlen-zahlenmengen-aussagen-wurzeln', 'Zahlen und Zahlenmengen', ['typ 1', 'zahlenmengen', 'wurzel', 'irrationale-zahlen'], grade=9, diff=2)
T.mc2('a1', 'AG 1.1', 'Gegeben sind fünf Aussagen zu Zahlen und Zahlenmengen.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Vereinfachen Sie Wurzeln aus Quadratzahlen. Wurzeln aus Nicht-Quadratzahlen sind irrational, Wurzeln aus negativen Zahlen sind nicht reell.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for m, n, k in grid([10, 3, 4, 5, 6, 7, 8, 9], [15, 2, 3, 5, 7, 10, 11], [2, 4, 5, 7]):
    if math.gcd(m, k) == k:
        continue
    tr = [f'$-\\sqrt{{{m * m}}}$ ist eine ganze Zahl.', f'$\\frac{{\\sqrt{{{m * m}}}}}{{{k}}}$ ist eine rationale Zahl.', 'Jede rationale Zahl ist auch eine reelle Zahl.',
          'Jede natürliche Zahl ist auch eine ganze Zahl.', f'$\\sqrt{{{m * m}}} - {m + 2}$ ist eine ganze Zahl.']
    fa = [f'$\\sqrt{{{n}}}$ ist eine endliche, nichtperiodische Dezimalzahl.', f'$\\sqrt{{-{m * m}}}$ ist eine reelle Zahl.', f'$\\sqrt{{\\frac{{{m * m}}}{{{n}}}}}$ ist eine rationale Zahl.',
          'Jede reelle Zahl ist auch eine rationale Zahl.', f'$-\\sqrt{{{m * m}}}$ ist eine natürliche Zahl.', f'$\\frac{{{m * m}}}{{{k}}}$ ist eine irrationale Zahl.']
    t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
    V.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Flugtickets
T = Alt(P + '02', 'flugtickets-durchschnittspreis-term', 'Flugtickets', ['typ 1', 'term', 'prozent', 'gewichtetes-mittel'], grade=9, diff=3)
T.mc('a1', 'AG 2.1', '[[o.anteil]] der Tickets für einen bestimmten Flug wird an Privatpersonen vergeben, der Rest an Reiseunternehmen. Jedes Ticket für ein Reiseunternehmen ist um [[o.p]] % billiger als ein Ticket für eine Privatperson. '
     'Die Variable $x$ gibt den Preis pro Ticket für eine Privatperson an.\n\nKreuzen Sie den Term an, der den durchschnittlichen Preis pro Ticket in Abhängigkeit von $x$ angibt.',
     'Gewichten Sie die beiden Preise $x$ und $[[o.f]] \\cdot x$ mit den Anteilen der Tickets.', '$[[o.q]] \\cdot x + [[o.r]] \\cdot [[o.f]] \\cdot x = [[o.res]] \\cdot x$, also [[o.a1A]]')
NAME = {Fr(1, 5): 'Ein Fünftel', Fr(1, 4): 'Ein Viertel', Fr(2, 5): 'Zwei Fünftel', Fr(1, 10): 'Ein Zehntel', Fr(3, 10): 'Drei Zehntel'}
V = []
for q, p in grid(list(NAME), [5, 10, 20, 15, 8]):
    f = 1 - Fr(p, 100)
    res = q + (1 - q) * f
    w1 = (1 + f) / 2
    w2 = q * f + (1 - q)
    w3 = f
    ops = [res, w1, w2, w3]
    if len(set(ops)) < 4:
        continue
    t = lambda c: f'${num(c)} \\cdot x$'
    V.append(dict(anteil=NAME[q], p=p, f=num(f), q=num(q), r=num(1 - q), res=num(res), a1A=t(res), a1B=t(w1), a1C=t(w2), a1D=t(w3)))
T.write(V)

# ---------------------------------------------------------------- 03, 04, 06 im SRDP-Pool
skip(P + '03', 'im-srdp-pool', 'srdp-ag-smoothie-mischung-vitamin-c')
skip(P + '04', 'im-srdp-pool', 'srdp-ag-grafische-darstellung-vektoraddition')
skip(P + '06', 'im-srdp-pool', 'srdp-ag-dreieck-winkelfunktionen-seitenverhaeltnisse')

# ---------------------------------------------------------------- 05 Geradengleichungen
T = Alt(P + '05', 'identische-geraden-parameter-bestimmen', 'Geradengleichungen', ['typ 1', 'gerade', 'parameterdarstellung', 'parameter'], grade=10, diff=2)
T.gap('a1', 'AG 3.4', 'Gegeben sind die Geraden $g$ und $h$ in $\\mathbb{R}^2$:\n\n$g\\colon X = [[o.P]] + t \\cdot [[o.v]]$ mit $t \\in \\mathbb{R}$ und $h\\colon X = [[o.Q]] + s \\cdot [[o.w]]$ mit $s \\in \\mathbb{R}$\n\n'
      'Die Geraden $g$ und $h$ sind identisch.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt **(1)** und **(2)**.',
      'Die Richtungsvektoren müssen parallel sein, und der Punkt von $h$ muss auf $g$ liegen.', 'Der Richtungsvektor von $h$ ist das $[[o.k]]$-Fache von $[[o.v]]$; der Punkt liegt bei $t = [[o.t]]$ auf $g$: [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for Pp, v, t, c in grid([(1, 0), (2, -1), (0, 3), (-1, 2), (3, 1)], [(1, 1), (2, 1), (1, -2), (3, 2), (1, 3)], [1, 2, -1, 3], [2, 4, -2, 6, 3]):
    if Fr(c, v[1]).denominator != 1 and Fr(c, v[1]) * v[0] != int(Fr(c, v[1]) * v[0]):
        continue
    k = Fr(c, v[1])
    a = k * v[0]
    if a.denominator != 1:
        continue
    x0 = Pp[0] + t * v[0]
    b = Pp[1] + t * v[1]
    ga = [f'$a = {int(a)}$', f'$a = {v[0]}$' if v[0] != a else f'$a = {int(a) + 1}$', f'$a = {-int(a)}$' if a else f'$a = {c}$']
    gb = [f'$b = {b}$', f'$b = {Pp[1]}$' if Pp[1] != b else f'$b = {b + 1}$', f'$b = {b + v[1]}$']
    V.append(dict(P=col(*Pp), v=col(*v), Q=f'\\begin{{pmatrix}} {x0} \\\\ b \\end{{pmatrix}}', w=f'\\begin{{pmatrix}} a \\\\ {c} \\end{{pmatrix}}', k=frac(k), t=t,
                  a1g1a=ga[0], a1g1b=ga[1], a1g1c=ga[2], a1g2a=gb[0], a1g2b=gb[1], a1g2c=gb[2]))
T.write(V)

# ---------------------------------------------------------------- 07 Graph einer Polynomfunktion
T = Alt(P + '07', 'polynom-4-grades-symmetrie-maximum', 'Graph einer Polynomfunktion', ['typ 1', 'polynomfunktion', 'symmetrie', 'extremstelle'], grade=11, diff=3)
T.mc('a1', 'AN 3.3', 'Eine Polynomfunktion 4. Grades $f$ hat folgende Eigenschaften:\n\n- $f$ hat an der Stelle $x = [[o.m]]$ ein lokales [[o.art]].\n- Der Graph von $f$ ist symmetrisch bezüglich der senkrechten Achse.\n\nKreuzen Sie diejenige Funktion an, die diese Eigenschaften hat.',
     'Symmetrie zur senkrechten Achse: nur gerade Hochzahlen. Prüfen Sie dann $f\'([[o.m]]) = 0$ und das Vorzeichen von $f\'\'([[o.m]])$.', '$f\'(x) = [[o.d]]$ ist bei $x = [[o.m]]$ null und $f\'\'([[o.m]]) [[o.rel]] 0$: [[o.a1A]]')
V = []
for m, a, c, mx in grid([-3, -2, -1, -4, 3, 2], [1, Fr(1, 2), 2], [0, 1, 4, -2], [True, False]):
    s = -1 if mx else 1
    cs = [s * a, 0, -s * 2 * a * m * m, 0, c]
    if any(Fr(x).denominator != 1 for x in cs):
        continue
    cs = [int(x) for x in cs]
    f = lambda cc: '$f(x) = ' + poly(cc) + '$'
    w1 = [-x for x in cs[:4]] + [c]
    w2 = [cs[0], 0, cs[2] // 2 if cs[2] % 2 == 0 else cs[2] + s, 0, c]
    w3 = [cs[0], cs[2], 0, 0, c]
    ops = [f(cs), f(w1), f(w2), f(w3)]
    if len(set(ops)) < 4:
        continue
    d = poly([4 * cs[0], 0, 2 * cs[2], 0])
    V.append(dict(m=m, art='Maximum' if mx else 'Minimum', rel='<' if mx else '>', d=d, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 08 Länge einer Kerze
T = Alt(P + '08', 'kerze-laenge-lineare-funktion', 'Länge einer Kerze', ['typ 1', 'lineare-funktion', 'funktionsgleichung', 'kontext'], grade=9, diff=1)
T.mc('a1', 'FA 2.2', 'Eine zylinderförmige Kerze hat zum Zeitpunkt $t = 0$ eine Länge von $[[o.L0]]$ cm. Nach einer Brenndauer von $[[o.T]]$ min hat die Kerze eine Länge von $[[o.L1]]$ cm.\n\n'
     'Die lineare Funktion $L$ beschreibt modellhaft die Länge der Kerze in Abhängigkeit von der Brenndauer $t$ ($t$ in min, $L(t)$ in cm).\n\nKreuzen Sie die zutreffende Funktionsgleichung an.',
     'Die Kerze wird in $[[o.T]]$ min um $[[o.dl]]$ cm kürzer. Daraus folgt die Steigung.', '$k = -\\frac{[[o.dl]]}{[[o.T]]} = -[[o.k]]$, also [[o.a1A]]')
V = []
for L0, L1, T_ in grid([10, 12, 15, 20, 18, 25], [4, 6, 3, 8, 5], [120, 60, 100, 150, 80, 200]):
    if L1 >= L0:
        continue
    k = Fr(L0 - L1, T_)
    if Fr(k * 10000).denominator != 1:
        continue
    lin = lambda kk, d: f'$L(t) = {d} - {num(kk)} \\cdot t$'
    ops = [lin(k, L0), lin(k, L1), f'$L(t) = {L0} + {num(k)} \\cdot t$', lin(Fr(L1, T_), L0) if Fr(L1, T_) != k else lin(Fr(L0, T_), L0)]
    if len(set(ops)) < 4:
        continue
    V.append(dict(L0=L0, L1=L1, T=T_, dl=L0 - L1, k=num(k), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 09, 10, 12 im SRDP-Pool
skip(P + '09', 'im-srdp-pool', 'srdp-fa-parameter-scheitel-und-punkt')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-grad-nullstellen-extremstellen-aussagen')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-windrad-durchmesser-umdrehungszeit')

# ---------------------------------------------------------------- 11 Jahreszinssatz
T = Alt(P + '11', 'jahreszinssatz-aus-gesamtzunahme', 'Jahreszinssatz', ['typ 1', 'exponentialfunktion', 'zinsen', 'prozent'], grade=10, diff=3)
T.mc('a1', 'FA 5.1', 'Das Kapital $K_0$ wächst exponentiell mit dem gleichbleibenden Jahreszinssatz $i$. Nach $n$ Jahren erreicht das Kapital den Wert $K_n = K_0 \\cdot (1 + i)^n$ mit $n \\in \\mathbb{N}$.\n\n'
     'Nach $[[o.n]]$ Jahren hat das Kapital $K_0$ um insgesamt $[[o.g]]$ % zugenommen.\n\nKreuzen Sie den zutreffenden Jahreszinssatz $i$ an.', 'Es gilt $(1 + i)^{[[o.n]]} = [[o.f]]$. Ziehen Sie die $[[o.n]]$-te Wurzel.',
     '$i = [[o.f]]^{\\frac{1}{[[o.n]]}} - 1 \\approx [[o.ip]]$, also [[o.a1A]]')
V = []
for n, i in grid([6, 5, 8, 10, 4, 3], [0.0139, 0.02, 0.015, 0.025, 0.012, 0.03, 0.0175]):
    g = round(((1 + i) ** n - 1) * 100, 2)
    f = 1 + g / 100
    ic = f ** (1 / n) - 1
    w1 = g / n / 100
    w2 = math.log(f) / n
    w3 = f ** (1 / (n + 1)) - 1
    ops = [round(ic * 100, 2), round(w1 * 100, 2), round(w2 * 100, 2), round(w3 * 100, 2)]
    if len(set(ops)) < 4:
        continue
    pc = lambda x: f'$i \\approx {dm(x)}\\,\\%$'
    V.append(dict(n=n, g=dm(g), f=dm(round(f, 4)), ip=dm(round(ic, 4)), a1A=pc(ops[0]), a1B=pc(ops[1]), a1C=pc(ops[2]), a1D=pc(ops[3])))
T.write(V)

# ---------------------------------------------------------------- 13 Tangentensteigung
T = Alt(P + '13', 'tangentensteigung-grenzwerte-erkennen', 'Tangentensteigung', ['typ 1', 'differenzialquotient', 'grenzwert', 'tangente'], grade=11, diff=3)
T.mc2('a1', 'AN 1.2', 'Die Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ ist eine Polynomfunktion vom Grad $n$ mit $n \\geq 2$.\n\nKreuzen Sie die beiden Grenzwerte an, die jedenfalls gleich der Steigung der Tangente an den Graphen von $f$ an der Stelle $x = [[o.x]]$ sind.',
      'Der Differenzialquotient ist der Grenzwert des Differenzenquotienten: Zähler und Nenner müssen dieselbe Differenz (in derselben Reihenfolge) beschreiben, und die Differenz im Nenner muss gegen 0 gehen.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for x, (u, h) in grid([5, 2, 3, -1, 4, 1], [('x_1', 'h'), ('z', 'h'), ('x', 'h'), ('x_1', '\\Delta x')]):
    L = lambda var, to, body: f'$\\lim\\limits_{{{var} \\to {to}}} {body}$'
    X = f'({x})' if x < 0 else str(x)
    xm = f'{u} - {X}'
    tr = [L(h, 0, f'\\frac{{f({x} + {h}) - f({x})}}{{{h}}}'), L(u, x, f'\\frac{{f({u}) - f({x})}}{{{xm}}}'), L(h, 0, f'\\frac{{f({x}) - f({x} - {h})}}{{{h}}}'),
          L(u, x, f'\\frac{{f({x}) - f({u})}}{{{X} - {u}}}')]
    fa = [L(u, x, f'\\frac{{f({u}) - f({x})}}{{{X} - {u}}}'), L(h, 0, f'\\frac{{f({x} + {h}) - f({x})}}{{{x} + {h}}}'), L(h, x, f'\\frac{{f({x} + {h}) - f({x})}}{{{h}}}'),
          L(h, 0, f'(f({x} + {h}) - f({x}))'), L(h, 0, f'\\frac{{f({x} + {h}) - f({x} - {h})}}{{{h}}}')]
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=3):
        V.append(dict(x=x, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 14 Radfahrerin
T = Alt(P + '14', 'geschwindigkeit-ungleichung-im-kontext', 'Radfahrerin', ['typ 1', 'ableitung', 'geschwindigkeit', 'interpretation'], grade=11, diff=2)
T.mc('a1', 'AN 1.3', 'Die differenzierbare Funktion $v\\colon \\mathbb{R}_0^+ \\to \\mathbb{R}_0^+$ beschreibt modellhaft die Geschwindigkeit [[o.wer]] in Abhängigkeit von der Zeit ($t$ in s, $v(t)$ in m/s). '
     'Für alle $t \\in \\lbrack 0; [[o.T]] \\rbrack$ gilt: $[[o.ineq]]$\n\nKreuzen Sie die zutreffende Bedeutung dieser Aussage im gegebenen Sachzusammenhang an.', '$v\'$ beschreibt die momentane Änderungsrate der Geschwindigkeit, also die Beschleunigung.', '[[o.a1A]]')
IN = {"v'(t) > 0": 'Die Geschwindigkeit nimmt in den ersten [[T]] Sekunden zu.', "v'(t) < 0": 'Die Geschwindigkeit nimmt in den ersten [[T]] Sekunden ab.',
      "v'(t) = 0": 'Die Geschwindigkeit ist in den ersten [[T]] Sekunden konstant.', 'v(t) > 0': 'Die Geschwindigkeit ist in den ersten [[T]] Sekunden größer als 0 m/s.'}
EXTRA = ['Der zurückgelegte Weg nimmt in den ersten [[T]] Sekunden ab.', 'Die Beschleunigung nimmt in den ersten [[T]] Sekunden zu.', 'Die Beschleunigung ist in den ersten [[T]] Sekunden negativ.']
V = []
for wer, T_, ineq in grid(['einer Radfahrerin auf ihrer Fahrt zur Schule', 'eines Läufers bei einem Training', 'eines Zuges nach der Abfahrt', 'einer Skifahrerin bei einer Abfahrt'], [6, 5, 10, 8], list(IN)):
    others = [IN[k] for k in IN if k != ineq] + EXTRA
    w = R.sample(others, 3)
    s = lambda x: x.replace('[[T]]', str(T_))
    V.append(dict(wer=wer, T=T_, ineq=ineq, a1A=s(IN[ineq]), a1B=s(w[0]), a1C=s(w[1]), a1D=s(w[2])))
T.write(V)

# ---------------------------------------------------------------- 15 Produktionskosten
T = Alt(P + '15', 'kostenfunktion-aus-grenzkosten-fixkosten', 'Produktionskosten', ['typ 1', 'stammfunktion', 'kostenfunktion', 'grenzkosten'], grade=12, diff=2)
T.mc('a1', 'AN 3.1', 'Die monatlichen Fixkosten eines Betriebs betragen € [[o.Ft]]. Die Funktion $K$ beschreibt die monatlichen Gesamtkosten (in Euro) in Abhängigkeit von der Produktionsmenge $x$. Die Grenzkosten werden durch die Funktion $K\'$ beschrieben:\n\n'
     '$K\'(x) = [[o.Kd]]$ ($x$ in Mengeneinheiten, $K\'(x)$ in Euro pro Mengeneinheit)\n\nKreuzen Sie die zutreffende Funktionsgleichung von $K$ an.', '$K$ ist diejenige Stammfunktion von $K\'$, für die $K(0)$ gleich den Fixkosten ist.', '[[o.a1A]]')
V = []
for (a, b, c), F in grid([(Fr(3, 1000), -6, 3500), (Fr(3, 100), -3, 120), (Fr(6, 1000), -3, 800), (Fr(3, 500), -9, 2000), (Fr(9, 1000), -2, 300)], [200000, 50000, 120000, 80000, 15000]):
    nm = lambda x: int(x) if Fr(x).denominator == 1 else float(x)
    K = lambda cs: '$K(x) = ' + poly([nm(z) for z in cs]) + '$'
    ops = [K([a / 3, Fr(b, 2), c, F]), K([a / 3, Fr(b, 2), c, 0]), K([a, b, c, F]), K([2 * a, b, 0, F])]
    if len(set(ops)) < 4 or Fr(a / 3 * 10 ** 6).denominator != 1:
        continue
    V.append(dict(Ft=f'{F:,}'.replace(',', '.'), Kd=poly([nm(a), nm(b), nm(c)]), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 16–23 im SRDP-Pool
skip(P + '16', 'im-srdp-pool', 'srdp-an-ableitungsfunktion-vierten-grades-sattelpunkt')
skip(P + '17', 'im-srdp-pool', 'srdp-an-punkte-auf-einem-graphen-ableitungsvorzeichen')
skip(P + '18', 'im-srdp-pool', 'srdp-an-flaecheninhalt-symmetrische-bereiche')
skip(P + '19', 'im-srdp-pool', 'srdp-ws-monatsgehaelter-zwei-abteilungen')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-zufallsversuch')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-kartenspiel')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-bit-kombinationen')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-gluecksrad-erwartungswert-preise')

# ---------------------------------------------------------------- 24 Binomialverteilung
T = Alt(P + '24', 'binomialverteilung-tabellen-erkennen', 'Binomialverteilung', ['typ 1', 'binomialverteilung', 'wahrscheinlichkeitsverteilung', 'tabelle'], grade=11, diff=3)
T.mc2('a1', 'WS 3.2', 'Gegeben sind die Wahrscheinlichkeitsverteilungen von fünf Zufallsvariablen, die nur ganzzahlige Werte von $0$ bis $[[o.n]]$ annehmen. Angegeben sind jeweils $P(X = 0), P(X = 1), \\ldots, P(X = [[o.n]])$ (auf drei Nachkommastellen gerundet).\n\n'
      'Kreuzen Sie die beiden Verteilungen an, die einer Binomialverteilung entsprechen können.', 'Bei einer Binomialverteilung mit $0 < p < 1$ sind alle Wahrscheinlichkeiten positiv, ihre Summe ist $1$, und die Werte steigen bis zu einem Höchstwert und fallen danach (eingipfelig).', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for n, (p1, p2), sh in grid([5, 6, 4], [(0.3, 0.6), (0.2, 0.5), (0.5, 0.8), (0.4, 0.7), (0.25, 0.6), (0.1, 0.45)], range(3)):
    B = lambda p: [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
    tab = lambda xs: '$' + ';\\ '.join(dm(round(x, 3)) for x in xs) + '$'
    b1, b2 = B(p1), B(p2)
    if min(round(x, 3) for x in b1 + b2 + B([0.35, 0.5, 0.65][sh])) == 0:
        continue
    pd = [0.35, 0.5, 0.65][sh]
    bd = B(pd)
    m = max(range(n + 1), key=lambda k: bd[k])
    j = (m + 2) % (n + 1) if (m + 2) % (n + 1) != m else (m + 1) % (n + 1)
    f1 = bd[:]
    f1[m], f1[j] = f1[j], f1[m]  # zweigipfelig bzw. nicht eingipfelig
    f2 = [0] + [x / (1 - bd[0]) for x in bd[1:]]  # P(X = 0) = 0, Rest positiv
    f3 = [x * 0.85 for x in bd]  # Summe ungleich 1
    f4 = [1 / (n + 1)] * (n + 1)  # Gleichverteilung
    fa = [f1, f2, f3, f4]
    R.shuffle(fa)
    V.append(dict(n=n, a1R1=tab(b1), a1R2=tab(b2), a1F1=tab(fa[0]), a1F2=tab(fa[1]), a1F3=tab(fa[2])))
T.write(V)
