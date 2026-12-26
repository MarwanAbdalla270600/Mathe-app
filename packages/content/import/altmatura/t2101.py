"""Altmatura AHS, Haupttermin 2021 (Mai 2021) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(21011)
P = 'ahs-2021-PT1-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))

# ---------------------------------------------------------------- 01 Rationale Zahlen
T = Alt(P + '01', 'rationale-zahlen-aussagen-rechenregeln', 'Rationale Zahlen', ['typ 1', 'zahlenmengen', 'rationale-zahlen'], grade=9, diff=2)
T.mc2('a1', 'AG 1.1', 'Nachstehend sind Aussagen über rationale Zahlen gegeben.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Prüfen Sie Allaussagen mit Gegenbeispielen (z. B. negative Zahlen, Zahlen zwischen $0$ und $1$); für Existenzaussagen genügt ein Beispiel.', '[[o.a1R1]] und [[o.a1R2]]')
TR = ['Zu jeder rationalen Zahl $a$ gibt es eine rationale Zahl $b$ so, dass gilt: $a + b = 0$.', 'Es gibt rationale Zahlen $a$ und $b$ mit $a \\cdot b < b$.',
      'Zu jeder rationalen Zahl $a \\neq 0$ gibt es eine rationale Zahl $b$ so, dass gilt: $a \\cdot b = 1$.', 'Für alle rationalen Zahlen $a$ und $b$ mit $b \\neq 0$ ist der Quotient $\\frac{a}{b}$ eine rationale Zahl.',
      'Zwischen zwei verschiedenen rationalen Zahlen liegt stets eine weitere rationale Zahl.', 'Es gibt rationale Zahlen $a$ und $b$ mit $a + b < a$.']
FA = ['Für alle rationalen Zahlen $a$ und $b$ gilt: $a + b \\geq 0$.', 'Wenn von den beiden rationalen Zahlen $a$ und $b$, $b \\neq 0$, genau eine positiv ist, dann ist der Quotient $\\frac{a}{b}$ auf jeden Fall positiv.',
      'Wenn von den beiden rationalen Zahlen $a$ und $b$ mindestens eine negativ ist, dann ist das Produkt $a \\cdot b$ auf jeden Fall negativ.', 'Für alle rationalen Zahlen $a$ gilt: $a^2 > a$.',
      'Für alle rationalen Zahlen $a$ und $b$ gilt: $a \\cdot b \\geq a$.', 'Jede rationale Zahl ist eine ganze Zahl.', 'Zu jeder rationalen Zahl $a$ gibt es eine rationale Zahl $b$ so, dass gilt: $b^2 = a$.']
V = [dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]) for t2, f3 in grid(list(itertools.combinations(TR, 2)), list(itertools.combinations(FA, 3)), n=120)]
T.write(V)

# ---------------------------------------------------------------- 02 Kleidungsstück
T = Alt(P + '02', 'preisaenderung-prozent-geldbetrag-rueckrechnen', 'Kleidungsstück', ['typ 1', 'prozentrechnung', 'grundwert', 'preis'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Am Ende des Jahres [[o.y]] lag der Preis [[o.obj]] bei € $[[o.P1]]$. Damit war [[o.es]] um $[[o.p]]$ % [[o.dir]] als zu Beginn des Jahres [[o.y]].\n\n'
     'Kreuzen Sie an, um welchen Geldbetrag [[o.es]] im Laufe des Jahres [[o.y]] [[o.dir2]] ist.', 'Der Prozentsatz bezieht sich auf den Preis zu Beginn des Jahres (Grundwert), nicht auf den Endpreis.', 'Anfangspreis: € $[[o.P0]]$, also [[o.a1A]]')
V = []
for (obj, es), y, P1, p, up in grid([('eines bestimmten Kleidungsstücks', 'es'), ('eines bestimmten Fahrrads', 'es'), ('einer bestimmten Jacke', 'sie'), ('eines bestimmten Paars Schuhe', 'es'), ('einer bestimmten Uhr', 'sie')],
                                    [2017, 2018, 2019, 2022], [49.90, 89.90, 129.00, 24.95, 359.00], [17.8, 12.5, 8.4, 22.0, 15.0], [True, False]):
    P0 = P1 / (1 + p / 100) if up else P1 / (1 - p / 100)
    amt = abs(P1 - P0)
    vals = [amt, P1 * p / 100, P0, P1 * (1 + p / 100)]
    vals = [round(v, 2) for v in vals]
    if len(set(vals)) < 4:
        continue
    o = [f'€ ${eu(v)}$' for v in vals]
    V.append(dict(obj=obj, es=es, y=y, P1=eu(P1), p=dm(p), dir='teurer' if up else 'billiger', dir2='teurer geworden' if up else 'billiger geworden', P0=eu(P0), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 03 im SRDP-Pool
skip(P + '03', 'im-srdp-pool', 'srdp-ag-schulsportwoche-gleichungssystem-aussagen')

# ---------------------------------------------------------------- 04 Parameterdarstellung von Geraden
T = Alt(P + '04', 'geraden-parameterdarstellung-punkte-richtungsvektoren', 'Parameterdarstellung von Geraden', ['typ 1', 'vektoren', 'gerade', 'parameterdarstellung'], grade=10, diff=3)
T.mc2('a1', 'AG 3.4', 'Die beiden Geraden $g$ und $h$ in der Ebene schneiden einander im Punkt $[[o.B]]$. Die Punkte $[[o.A]]$ und $[[o.P]]$ liegen auf $g$, die Punkte $[[o.C]]$ und $[[o.Q]]$ liegen auf $h$ (alle fünf Punkte sind voneinander verschieden). '
      'Der Vektor $\\vec{[[o.v]]}$ ist ein Richtungsvektor von $g$, der Vektor $\\vec{[[o.w]]}$ ein Richtungsvektor von $h$.\n\n'
      'Kreuzen Sie die beiden Aussagen an, bei denen $s, t \\in \\mathbb{R}$ mit $s \\neq 0$ und $t \\neq 0$ so gewählt werden können, dass die jeweilige Aussage wahr ist.',
      'Ein Vielfaches von $\\vec{[[o.v]]}$ führt nur entlang von $g$, ein Vielfaches von $\\vec{[[o.w]]}$ nur entlang von $h$. Von einem Punkt einer Geraden zu einem Punkt der anderen Geraden (außer dem Schnittpunkt) braucht man beide Richtungen.', '[[o.a1R1]] und [[o.a1R2]]')
CO = {'A': (-2, 0), 'P': (1.5, 0), 'B': (0, 0), 'C': (0, 2), 'Q': (0, -1)}
STM = []
for X, Y in itertools.permutations(CO, 2):
    dv, dw = CO[X][0] - CO[Y][0], CO[X][1] - CO[Y][1]
    STM.append((X, Y, 'v', dw == 0 and dv != 0))
    STM.append((X, Y, 'w', dv == 0 and dw != 0))
    STM.append((X, Y, 'vw', dv != 0 and dw != 0))
V = []
for names, (vn, wn) in grid([dict(A='A', P='P', B='B', C='C', Q='Q'), dict(A='P', P='R', B='S', C='Q', Q='T'), dict(A='A', P='D', B='S', C='C', Q='E'), dict(A='K', P='L', B='M', C='N', Q='O')], [('v', 'w'), ('a', 'b'), ('u', 'v')], n=12):
    def txt(X, Y, k):
        tail = {'v': f's \\cdot \\vec{{{vn}}}', 'w': f't \\cdot \\vec{{{wn}}}', 'vw': f's \\cdot \\vec{{{vn}}} + t \\cdot \\vec{{{wn}}}'}[k]
        return f'${names[X]} = {names[Y]} + {tail}$'
    tr = [txt(X, Y, k) for X, Y, k, ok in STM if ok]
    fa = [txt(X, Y, k) for X, Y, k, ok in STM if not ok]
    for _ in range(4):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        V.append(dict(v=vn, w=wn, **{k: names[k] for k in CO}, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 05–06 im SRDP-Pool
skip(P + '05', 'im-srdp-pool', 'srdp-ag-quadrat-eckpunkte-aus-mittelpunkt')
skip(P + '06', 'im-srdp-pool', 'srdp-ag-rampe-winkelfunktionen')

# ---------------------------------------------------------------- 07 Ideales Gas
T = Alt(P + '07', 'ideales-gas-formel-als-funktion-graph', 'Ideales Gas', ['typ 1', 'formel', 'proportionalität', 'funktionsgraph'], grade=9, diff=2)
T.mc('a1', 'FA 1.2', 'Die Gleichung $p \\cdot V = n \\cdot R \\cdot T$ beschreibt modellhaft den Zusammenhang zwischen dem Druck $p$, dem Volumen $V$, der Stoffmenge $n$ und der absoluten Temperatur $T$ eines idealen Gases, wobei $R$ eine positive Konstante ist (alle Größen positiv).\n\n'
     'Die Funktion $[[o.y]]$ beschreibt in Abhängigkeit [[o.xn]] $[[o.x]]$ [[o.yn]] $[[o.y]]([[o.x]])$, wenn die anderen in der Gleichung vorkommenden Größen konstant bleiben.\n\nKreuzen Sie die zutreffende Beschreibung des Graphen von $[[o.y]]$ an.',
     'Formen Sie die Gleichung nach $[[o.y]]$ um und prüfen Sie, ob $[[o.x]]$ im Zähler oder im Nenner steht.', '$[[o.y]] = [[o.form]]$, also: [[o.a1A]]')
NM = {'p': ('vom Druck', 'den Druck'), 'V': ('vom Volumen', 'das Volumen'), 'n': ('von der Stoffmenge', 'die Stoffmenge'), 'T': ('von der Temperatur', 'die Temperatur')}
G = ['Der Graph ist Teil einer Geraden durch den Koordinatenursprung mit positiver Steigung.', 'Der Graph ist Teil einer Hyperbel: Verdoppelt man das Argument, so halbiert sich der Funktionswert.',
     'Der Graph ist Teil einer Geraden mit positiver Steigung, die nicht durch den Koordinatenursprung verläuft.', 'Der Graph ist Teil einer Geraden mit negativer Steigung.',
     'Der Graph ist Teil einer nach oben offenen Parabel mit dem Scheitel im Koordinatenursprung.', 'Der Graph ist eine waagrechte Halbgerade.']
LHS = {'p': 'V', 'V': 'p', 'n': 'RT', 'T': 'nR'}
def form(y, x):
    num_ = {'p': ['n', 'R', 'T'], 'V': ['n', 'R', 'T'], 'n': ['p', 'V'], 'T': ['p', 'V']}[y]
    den = {'p': ['V'], 'V': ['p'], 'n': ['R', 'T'], 'T': ['n', 'R']}[y]
    return f'\\frac{{{" \\cdot ".join(num_)}}}{{{" \\cdot ".join(den)}}}', x in num_
V = []
for (y, x), k in grid([(a, b) for a in 'pVnT' for b in 'pVnT' if a != b], range(4), n=60):
    f, direct = form(y, x)
    ok = G[0] if direct else G[1]
    rest = [g for g in G[1:] if g != ok] if direct else [G[0]] + G[2:]
    w = list(itertools.combinations(rest, 3))[k * 2 % len(list(itertools.combinations(rest, 3)))]
    V.append(dict(y=y, x=x, xn=NM[x][0], yn=NM[y][1], form=f, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 08 Funktionstypen (Wertetabellen)
T = Alt(P + '08', 'funktionstypen-wertetabellen-zuordnen', 'Funktionstypen', ['typ 1', 'funktionstypen', 'wertetabelle', 'zuordnen'], grade=10, diff=2)
T.match('a1', 'FA 1.3', 'Gegeben sind vier Funktionstypen sowie sechs Wertetabellen (für $x = -2, -1, 0, 1, 2$) der Funktionen $f_1$ bis $f_6$, die jeweils einem bestimmten Funktionstyp angehören. Gerundete Werte sind auf zwei Dezimalstellen gerundet.\n\n'
        'Ordnen Sie jedem der vier Funktionstypen die entsprechende Wertetabelle aus A bis F zu.',
        'Lineare Funktion: konstante Differenzen. Quadratische Funktion: symmetrisch, zweite Differenzen konstant. Exponentialfunktion: konstante Quotienten. Sinusfunktion: punktsymmetrisch und beschränkt.', '[[o.sol]]')
XS = [-2, -1, 0, 1, 2]
def tab(i, vals):
    return ', '.join('n. def.' if v is None else f'${num(v)}$' for v in vals)
V = []
for a, b, c, combo in grid([2, 3, 1, 4], [2, 3, Fr(1, 2)], [1, -1, 3, -2], [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)], n=60):
    T6 = [('lineare Funktion', [a * x + c for x in XS]), ('quadratische Funktion', [a * x * x for x in XS]), ('Exponentialfunktion', [Fr(b) ** x if Fr(b) ** x == round(float(Fr(b) ** x), 2) else round(float(Fr(b) ** x), 2) for x in XS]),
          ('Sinusfunktion', [round(a * math.sin(x), 2) + 0.0 for x in XS]), ('Polynomfunktion 3. Grades', [x ** 3 + (x if c > 0 else -x) * (1 if a < 3 else 2) for x in XS]), ('indirekte Proportionalität', [None if x == 0 else Fr(a, x) for x in XS])]
    if T6[4][1] == T6[0][1]:
        continue
    order = list(range(6)); R.shuffle(order)  # Position der Tabellen
    d = {}
    types = [T6[i][0] for i in range(4)]
    for n_, i in enumerate(combo, 1):
        d[f'a1l{n_}'] = types[i]
    # rechte Seite: r1..r4 korrekt zu l1..l4, r5/r6 Distraktoren
    rights = [i for i in combo] + [4, 5]
    for j, i in enumerate(rights, 1):
        d[f'a1r{j}'] = tab(j, T6[i][1])
    d['sol'] = '; '.join(f'{types[i]}: {tab(n_, T6[i][1])}' for n_, i in enumerate(combo, 1))
    V.append(d)
T.write(V)

# ---------------------------------------------------------------- 09–13 im SRDP-Pool
skip(P + '09', 'im-srdp-pool', 'srdp-fa-direkte-proportionalitaet-punkt')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-gespiegelte-parabeln-aussagen')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-halbwertszeiten-vergleichen')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-funktionsterm-prozentuelle-zunahme')
skip(P + '13', 'im-srdp-pool', 'srdp-an-diaet-absolute-relative-aenderung')

# ---------------------------------------------------------------- 14 Änderungsraten einer Polynomfunktion
T = Alt(P + '14', 'differenzenquotient-null-differenzialquotient-negativ-tabelle', 'Änderungsraten einer Polynomfunktion', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'wertetabelle'], grade=11, diff=3)
T.mc('a1', 'AN 1.3', 'Von einer Polynomfunktion $f$ sind die folgenden Funktionswerte und Werte der Ableitungsfunktion $f\'$ bekannt:\n\n[[o.tab]]\n\nFür eine Stelle $x_2 > [[o.x1]]$ gelten folgende Bedingungen:\n\n'
     '- Der Differenzialquotient von $f$ an der Stelle $x_2$ ist negativ.\n- Der Differenzenquotient von $f$ im Intervall $\\lbrack [[o.x1]]; x_2 \\rbrack$ ist null.\n\nKreuzen Sie die Stelle $x_2$ an, an der beide Bedingungen erfüllt sind.',
     'Der Differenzenquotient ist null, wenn $f(x_2) = f([[o.x1]])$ gilt. Der Differenzialquotient ist $f\'(x_2)$.', '$f([[o.a1v]]) = f([[o.x1]])$ und $f\'([[o.a1v]]) < 0$, also [[o.a1A]]')
V = []
for (r1, r2, r3), k, s in grid([(-2, 0, 3), (-3, -1, 2), (-1, 1, 4), (-2, 1, 3), (0, 2, 5), (-3, 0, 2), (-4, -1, 1)], [1, 4, -2, 6], [1, 2]):
    f = lambda x: -s * (x - r1) * (x - r2) * (x - r3) + k
    fp = lambda x: -s * ((x - r2) * (x - r3) + (x - r1) * (x - r3) + (x - r1) * (x - r2))
    xs = list(range(r1, r3 + 2))
    rows = '| $x$ | ' + ' | '.join(f'${x}$' for x in xs) + ' |\n|' + '---|' * (len(xs) + 1) + '\n| $f(x)$ | ' + ' | '.join(f'${f(x)}$' for x in xs) + ' |\n| $f\'(x)$ | ' + ' | '.join(f'${fp(x)}$' for x in xs) + ' |'
    cand = [x for x in xs if x > r1 and x not in (r2, r3)]
    for w in itertools.combinations(cand, 2):
        o = [r3, r2] + list(w)
        V.append(dict(tab=rows, x1=r1, a1v=r3, a1A=f'$x_2 = {o[0]}$', a1B=f'$x_2 = {o[1]}$', a1C=f'$x_2 = {o[2]}$', a1D=f'$x_2 = {o[3]}$'))
V = R.sample(V, min(len(V), 120))
T.write(V)

# ---------------------------------------------------------------- 15 Karpfen
T = Alt(P + '15', 'beschraenktes-wachstum-differenzengleichung-waehlen', 'Karpfen', ['typ 1', 'differenzengleichung', 'beschränktes-wachstum', 'modellierung'], grade=11, diff=2)
T.mc('a1', 'AN 1.4', '[[o.ctx]]\n\nKreuzen Sie diejenige Differenzengleichung an, die diese Entwicklung zutreffend beschreibt.',
     'Die Zunahme von einem Jahr zum nächsten ist $F(n + 1) - F(n)$; sie soll $[[o.r]]$ % der Differenz zur Grenze betragen.', '[[o.a1A]]', keys='ABCDEF')
V = []
for (ctx, F), S, r, F0 in grid([('Die Anzahl der Karpfen in einem Teich soll auf $[[S]]$ Karpfen beschränkt sein. Modellhaft wird angenommen, dass der Karpfenbestand in jedem Jahr um $[[r]]$ % der Differenz zum maximalen Bestand von $[[S]]$ Karpfen zunimmt. Die Anzahl der Karpfen nach $n$ Jahren wird mit $F(n)$ bezeichnet; es gilt $F(0) = [[F0]]$.', 'F'),
                                ('In einer Gemeinde mit $[[S]]$ Haushalten haben anfangs $[[F0]]$ Haushalte einen Glasfaseranschluss. Modellhaft wird angenommen, dass die Anzahl der angeschlossenen Haushalte in jedem Jahr um $[[r]]$ % der Anzahl der noch nicht angeschlossenen Haushalte zunimmt. $H(n)$ bezeichnet die Anzahl der angeschlossenen Haushalte nach $n$ Jahren.', 'H'),
                                ('Ein Wald bietet Platz für höchstens $[[S]]$ Rehe. Modellhaft wird angenommen, dass der Rehbestand jedes Jahr um $[[r]]$ % der Differenz zum Höchstbestand von $[[S]]$ Rehen zunimmt. $B(n)$ bezeichnet den Bestand nach $n$ Jahren; es gilt $B(0) = [[F0]]$.', 'B')],
                               [800, 1200, 500, 2000], [7, 5, 12, 20, 15], [100, 300]):
    q = dm(r / 100)
    q1 = dm(1 + r / 100)
    o = [f'${F}(n + 1) = {F}(n) + {q} \\cdot ({S} - {F}(n))$', f'${F}(n) = {F}(n + 1) + {q} \\cdot ({S} - {F}(n + 1))$', f'${F}(n + 1) = {F}(n) + {q1} \\cdot ({S} - {F}(n))$',
         f'${F}(n + 1) = {F}(n) + {q} \\cdot ({F}(n) - {S})$', f'${F}(n + 1) = {S} - {q} \\cdot {F}(n)$', f'${F}(n + 1) = {q1} \\cdot {F}(n)$']
    V.append(dict(ctx=ctx.replace('[[S]]', eu(S, 0)).replace('[[r]]', str(r)).replace('[[F0]]', str(F0)), r=r, **{f'a1{L}': o[i] for i, L in enumerate('ABCDEF')}))
T.write(V)

# ---------------------------------------------------------------- 16–21 im SRDP-Pool
skip(P + '16', 'im-srdp-pool', 'srdp-an-bestimmtes-integral-ausdruck')
skip(P + '17', 'im-srdp-pool', 'srdp-an-funktionseigenschaften-aus-ableitungsgraph')
skip(P + '18', 'im-srdp-pool', 'srdp-an-wasserzufluss-linear')
skip(P + '19', 'im-srdp-pool', 'srdp-ws-aufnahmetest-boxplot-quartile')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-gehaelter-median-unveraendert')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-muenzwurf-mindestens')

# ---------------------------------------------------------------- 22 Wahrscheinlichkeiten einer Zufallsvariablen
T = Alt(P + '22', 'zufallsvariable-wahrscheinlichkeiten-aus-erwartungswert', 'Wahrscheinlichkeiten einer Zufallsvariablen', ['typ 1', 'erwartungswert', 'wahrscheinlichkeitsverteilung', 'zufallsvariable'], grade=11, diff=2)
T.mc('a1', 'WS 3.1', 'Eine bestimmte Zufallsvariable $X$ kann nur die Werte $[[o.x1]]$, $0$ und $[[o.x3]]$ annehmen. Für die Wahrscheinlichkeiten gilt:\n\n$P(X = [[o.x1]]) = [[o.p1]]$, $P(X = 0) = a$, $P(X = [[o.x3]]) = b$ mit $a, b > 0$.\n\n'
     'Der Erwartungswert von $X$ ist $[[o.E]]$.\n\nKreuzen Sie die zutreffenden Werte von $a$ und $b$ an.', 'Verwenden Sie $E(X) = \\sum x_i \\cdot P(X = x_i)$ und die Summe aller Wahrscheinlichkeiten $= 1$.', '[[o.calc]], also [[o.a1A]]')
V = []
for x1, x3, p1, E in grid([-4, -2, -6, -3, -5], [2, 3, 4, 5, 6], [0.3, 0.2, 0.1, 0.25, 0.4], [0, 0.4, -0.2]):
    b = (E - x1 * p1) / x3
    a = 1 - p1 - b
    if b <= 0 or a <= 0 or abs(round(b, 3) - b) > 1e-9:
        continue
    pair = lambda u, v: f'$a = {dm(round(u, 3))}$, $b = {dm(round(v, 3))}$'
    b2 = (-x1 * p1) / x3 if E != 0 else (E - x1 * p1) / x3 + 0.1
    cand = [(a, b), (b, a), (1 - p1 - b2, b2), (a - b, 2 * b) if a - b > 0 else (round(1 - p1, 3) / 2, round(1 - p1, 3) / 2)]
    o = [pair(*c) for c in cand]
    if len(set(o)) < 4 or any(c[0] <= 0 or c[1] <= 0 for c in cand):
        continue
    V.append(dict(x1=x1, x3=x3, p1=dm(p1), E=dm(E), calc=f'${x1} \\cdot {dm(p1)} + {x3} \\cdot b = {dm(E)}$ liefert $b = {dm(round(b, 3))}$; $a = 1 - {dm(p1)} - b = {dm(round(a, 3))}$', a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 23 im SRDP-Pool
skip(P + '23', 'im-srdp-pool', 'srdp-ws-binomialterm-deuten-genau-k')

# ---------------------------------------------------------------- 24 Korkender Wein
T = Alt(P + '24', 'konfidenzintervall-anteil-symmetrisch-angeben', 'Korkender Wein', ['typ 1', 'konfidenzintervall', 'anteil', 'stichprobe'], grade=12, diff=3)
T.mc('a1', 'WS 4.1', '[[o.ctx]] In einer Zufallsstichprobe von $[[o.n]]$ [[o.obj]] stellt sich heraus, dass $[[o.k]]$ davon [[o.prop]].\n\n'
     'Der relative Anteil in der Stichprobe wird mit $h$ bezeichnet. Kreuzen Sie das um $h$ symmetrische [[o.g]]-%-Konfidenzintervall für den unbekannten Anteil in der Grundgesamtheit an (Grenzen auf drei Dezimalstellen gerundet).',
     'Verwenden Sie $h \\pm z \\cdot \\sqrt{\\frac{h \\cdot (1 - h)}{n}}$ mit $z \\approx [[o.z]]$ für [[o.g]] %.', '$h = [[o.h]]$, $[[o.z]] \\cdot \\sqrt{\\frac{[[o.h]] \\cdot (1 - [[o.h]])}{[[o.n]]}} \\approx [[o.e]]$, also [[o.a1A]]')
Z = {90: 1.645, 95: 1.96, 99: 2.576}
V = []
for (ctx, obj, prop), n, kk, g in grid([('In einem Weinbaubetrieb werden alle Flaschen eines Jahrgangs mit Korken aus derselben Produktion verschlossen.', 'Weinflaschen', 'korken'),
                                       ('Ein Elektronikhändler erhält eine große Lieferung von Ladegeräten.', 'Ladegeräten', 'defekt sind'),
                                       ('Vor einer Gemeinderatswahl wird eine Umfrage durchgeführt.', 'Wahlberechtigten', 'eine bestimmte Partei wählen wollen'),
                                       ('Eine Bäckerei untersucht die Kundenzufriedenheit.', 'Kundinnen und Kunden', 'mit dem Service unzufrieden sind')],
                                      [200, 400, 500, 300, 250, 1000], [0.06, 0.1, 0.15, 0.2, 0.3, 0.08], [95, 90, 99]):
    k = round(n * kk)
    h = k / n
    se = math.sqrt(h * (1 - h) / n)
    ivs = [(h - Z[g] * se, h + Z[g] * se)] + [(h - Z[z] * se, h + Z[z] * se) for z in Z if z != g] + [(h - Z[g] * se * math.sqrt(2), h + Z[g] * se * math.sqrt(2))]
    o = [f'$\\lbrack {dm(round(lo, 3), 3)}; {dm(round(hi, 3), 3)} \\rbrack$' for lo, hi in ivs]
    if len(set(o)) < 4 or ivs[-1][0] <= 0:
        continue
    V.append(dict(ctx=ctx, obj=obj, prop=prop, n=n, k=k, g=g, z=dm(Z[g]), h=dm(round(h, 4)), e=dm(round(Z[g] * se, 3), 3), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)
