"""Altmatura AHS, Haupttermin 2019 (Mai 2019) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(19011)
P = 'ahs-2019-PT1-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
fr = lambda q: frac(Fr(q).limit_denominator(1000))
cv = lambda v: f'\\begin{{pmatrix}} {v[0]} \\\\ {v[1]} \\end{{pmatrix}}'
pt = lambda p: f'({p[0]} \\mid {p[1]})'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


# ---------------------------------------------------------------- 01 Rechenoperationen
T = Alt(P + '01', 'negative-ganze-zahlen-vielfaches-natuerliches-ergebnis', 'Rechenoperationen', ['typ 1', 'zahlenmengen', 'ganze zahlen', 'rechenoperationen'], grade=9, diff=2)
T.mc2('a1', 'AG 1.1', 'Für zwei ganze Zahlen $a$ und $b$ gilt: [[o.cond]].\n\nKreuzen Sie die beiden Berechnungen an, die stets eine natürliche Zahl als Ergebnis haben.',
      'Setzen Sie konkrete Zahlen ein, die die Bedingungen erfüllen, und prüfen Sie Vorzeichen und Teilbarkeit.', 'Zum Beispiel für [[o.ex]] ergibt sich: [[o.chk]]. Zutreffend sind [[o.a1R1]] und [[o.a1R2]].')
EXPR = [('a + b', lambda a, b: a + b), ('b - a', lambda a, b: b - a), ('a - b', lambda a, b: a - b), ('a \\cdot b', lambda a, b: a * b),
        ('b : a', lambda a, b: Fr(b, a)), ('a : b', lambda a, b: Fr(a, b)), ('a^2 + b', lambda a, b: a * a + b), ('-a - b', lambda a, b: -a - b),
        ('a + 2 \\cdot b', lambda a, b: a + 2 * b), ('b^2 : a', lambda a, b: Fr(b * b, a)), ('(a + b) : a', lambda a, b: Fr(a + b, a)), ('a \\cdot b : (b - a)', lambda a, b: Fr(a * b, b - a) if b != a else Fr(1, 3))]
V = []
for sg, k in grid(['neg', 'pos'], [2, 3, 4, 5], n=200):
    if sg == 'neg':
        cond, samples = f'$a < 0$ und $b < 0$ mit $b = {k} \\cdot a$', [(a, k * a) for a in range(-1, -9, -1)]
    else:
        cond, samples = f'$a > 0$ und $b < 0$ mit $b = -{k} \\cdot a$', [(a, -k * a) for a in range(1, 9)]
    tr, fa = [], []
    for e, f in EXPR:
        ok = all(Fr(f(a, b)).denominator == 1 and f(a, b) > 0 for a, b in samples)
        (tr if ok else fa).append(f'${e}$')
    if len(tr) < 2 or len(fa) < 3:
        continue
    a0, b0 = samples[1]
    val = {f'${e}$': f(a0, b0) for e, f in EXPR}
    for d in pick(tr, fa, 6):
        chk = ' und '.join(f"{x[:-1]} = {fr(val[x])}$" for x in [d['a1R1'], d['a1R2']])
        V.append(dict(cond=cond, ex=f'$a = {a0}$, $b = {b0}$', chk=chk, **d))
T.write(V)

# ---------------------------------------------------------------- 02 Anhalteweg
T = Alt(P + '02', 'anhalteweg-maximale-geschwindigkeit-sichtweite', 'Anhalteweg', ['typ 1', 'formeln', 'quadratische gleichung', 'anhalteweg'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Schülerinnen und Schüler einer Fahrschule lernen die Formel $s = \\frac{v}{10} \\cdot [[o.c]] + \\left(\\frac{v}{10}\\right)^2$ für die näherungsweise Berechnung des Anhaltewegs $s$ (in m) bei der Geschwindigkeit $v$ (in km/h).\n\nBei „Fahren auf Sicht“ muss die Geschwindigkeit so gewählt werden, dass man innerhalb der Sichtweite anhalten kann.\n\nKreuzen Sie die maximal zulässige Geschwindigkeit bei einer Sichtweite von $[[o.d]]$ m an.',
     'Setzen Sie $s = [[o.d]]$ und $u = \\frac{v}{10}$. Lösen Sie die quadratische Gleichung $u^2 + [[o.c]] \\cdot u - [[o.d]] = 0$.', '$u = \\frac{-[[o.c]] + \\sqrt{[[o.c]]^2 + 4 \\cdot [[o.d]]}}{2} \\approx [[o.u]]$, also [[o.a1A]]')
V = []
for c, d in grid([2, 3, 4], range(12, 130, 3)):
    u = (-c + math.sqrt(c * c + 4 * d)) / 2
    cand = [10 * math.sqrt(d), 10 * d / c, 10 * (-c + math.sqrt(c * c + d)) / 2, 10 * (c + math.sqrt(c * c + 4 * d)) / 2, 10 * (-c + math.sqrt(c * c + 4 * d))]
    cand = [x for x in cand if abs(x - 10 * u) > 1.5]
    vals = [round(10 * u, 1)] + R.sample(sorted(set(round(x, 1) for x in cand)), 3)
    if len(set(vals)) < 4:
        continue
    V.append(dict(c=c, d=d, u=dm(round(u, 3)), **{f'a1{k}': f'$v \\approx {dm(x)}$ km/h' for k, x in zip('ABCD', vals)}))
T.write(V)

# ---------------------------------------------------------------- 03 Ungleichungen lösen
T = Alt(P + '03', 'zwei-lineare-ungleichungen-loesungsintervall', 'Ungleichungen lösen', ['typ 1', 'ungleichungen', 'intervall', 'lineare ungleichung'], grade=9, diff=1)
T.mc('a1', 'AG 2.4', 'Gegeben sind zwei lineare Ungleichungen.\n\n$\\text{I: } [[o.I]]$\n\n$\\text{II: } [[o.II]]$\n\nKreuzen Sie die Menge aller reellen Zahlen $x$ an, die beide Ungleichungen erfüllen.',
     'Lösen Sie jede Ungleichung nach $x$ auf. Achten Sie darauf, dass sich das Ungleichheitszeichen bei Division durch eine negative Zahl umkehrt.', 'I liefert $x [[o.r1]]$, II liefert $x [[o.r2]]$, also [[o.a1A]]')
lin = lambda a, b: (f'{a} \\cdot x' if a not in (1, -1) else ('x' if a == 1 else '-x')) + (f' + {b}' if b > 0 else f' - {-b}' if b < 0 else '')
iv = lambda lo, hi, l, r: f'$x \\in {l} {lo}; {hi} {r}$'
V = []
for p, q, a1, a2 in grid(range(-15, 10), range(2, 9), [2, 3, 5, 7], [-2, -3, -4, -5, -6]):
    lo, hi = p, p + q
    b1 = R.choice([-30, -17, 4, 11, 25, 67]); c1 = a1 * lo + b1
    b2 = R.choice([-25, -9, 6, 13, 40]); c2 = a2 * hi + b2
    I = f'{lin(a1, b1)} > {c1}'; II = f'{lin(a2, b2)} > {c2}'
    O, Cl = '\\rbrack', '\\lbrack'
    opts = [iv(lo, hi, O, Cl), iv(lo, hi, Cl, O), iv(lo, hi, O, O), iv(-hi, -lo, O, Cl)] if lo != -hi else []
    if len(set(opts)) < 4:
        continue
    V.append(dict(I=I, II=II, r1=f'> {lo}', r2=f'< {hi}', **{f'a1{k}': o for k, o in zip('ABCD', opts)}))
T.write(V)

# ---------------------------------------------------------------- 04 Eckpunkte eines Quaders
T = Alt(P + '04', 'quader-eckpunkte-vektorsumme-bestimmen', 'Eckpunkte eines Quaders', ['typ 1', 'vektoren', 'quader', 'eckpunkte'], grade=10, diff=2)
T.mc('a1', 'AG 3.3', 'Gegeben ist ein Quader $ABCDEFGH$ mit der Grundfläche $ABCD$ und der Deckfläche $EFGH$. Dabei liegt $E$ direkt über $A$, $F$ über $B$, $G$ über $C$ und $H$ über $D$.\n\nFür einen weiteren Punkt gilt: $[[o.X]] = [[o.expr]]$.\n\nKreuzen Sie an, welcher Eckpunkt des Quaders der Punkt $[[o.X]]$ ist.',
     'Ersetzen Sie jeden Vektor durch eine der drei Kantenrichtungen $\\overrightarrow{AB}$, $\\overrightarrow{AD}$ und $\\overrightarrow{AE}$ und gehen Sie vom Startpunkt aus.', '$[[o.X]] = [[o.red]]$, das ist [[o.a1A]]')
CO = {'A': (0, 0, 0), 'B': (1, 0, 0), 'C': (1, 1, 0), 'D': (0, 1, 0), 'E': (0, 0, 1), 'F': (1, 0, 1), 'G': (1, 1, 1), 'H': (0, 1, 1)}
INV = {v: k for k, v in CO.items()}
EDGES = ['AB', 'BC', 'AE', 'DC', 'AD', 'EH', 'CG', 'FG', 'HG', 'BF', 'EF', 'DH']
BASE = {(1, 0, 0): '\\overrightarrow{AB}', (0, 1, 0): '\\overrightarrow{AD}', (0, 0, 1): '\\overrightarrow{AE}'}
V = []
for X, start, es in grid(['R', 'S', 'T', 'P', 'Q'], list(CO), list(itertools.combinations(EDGES, 2)), n=600):
    sg = [R.choice([1, -1]) for _ in es]
    if len(es) == 2 and R.random() < .4:
        es, sg = es[:1], sg[:1]
    pos = list(CO[start]); tot = [0, 0, 0]
    for e, s in zip(es, sg):
        d = [CO[e[1]][i] - CO[e[0]][i] for i in range(3)]
        tot = [tot[i] + s * d[i] for i in range(3)]
    pos = tuple(pos[i] + tot[i] for i in range(3))
    if pos not in INV or pos == CO[start] or all(t == 0 for t in tot):
        continue
    expr = start + ''.join((' + ' if s > 0 else ' - ') + f'\\overrightarrow{{{e}}}' for e, s in zip(es, sg))
    red = start + ''.join((' + ' if t > 0 else ' - ') + BASE[tuple(int(i == j) for j in range(3))] for i, t in enumerate(tot) if t)
    ans = INV[pos]
    wrong = R.sample([k for k in CO if k not in (ans, start)], 3)
    V.append(dict(X=X, expr=expr, red=red, a1A=f'$[[o.X]] = {ans}$'.replace('[[o.X]]', X), **{f'a1{k}': f'${X} = {w}$' for k, w in zip('BCD', wrong)}))
T.write(V)

# ---------------------------------------------------------------- 05 Parameterdarstellung einer Geraden
T = Alt(P + '05', 'parameterdarstellung-gerade-fehlende-koordinaten', 'Parameterdarstellung einer Geraden', ['typ 1', 'vektoren', 'parameterdarstellung', 'gerade'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Eine Gerade $g$ verläuft durch die Punkte $P = [[o.P]]$ und $Q = [[o.Q]]$.\n\nDie Gerade soll in der Form $g\\colon X = \\begin{pmatrix} a \\\\ [[o.y0]] \\end{pmatrix} + t \\cdot \\begin{pmatrix} [[o.dx]] \\\\ b \\end{pmatrix}$ mit $t \\in \\mathbb{R}$ dargestellt werden.\n\nKreuzen Sie die zutreffenden Werte für $a$ und $b$ an.',
     'Der Richtungsvektor muss parallel zu $\\overrightarrow{PQ}$ sein. Der Punkt mit der $y$-Koordinate $[[o.y0]]$ muss auf $g$ liegen.', '$\\overrightarrow{PQ} = [[o.PQ]]$ ist parallel zu $\\begin{pmatrix} [[o.dx]] \\\\ [[o.b]] \\end{pmatrix}$; der Punkt $([[o.a]] \\mid [[o.y0]])$ liegt auf $g$. Also [[o.a1A]]')
V = []
for a, y0, dx, b, s1, s2 in grid(range(-4, 6), range(-3, 5), [2, 3, 4], [-4, -3, -2, -1, 1, 2, 3, 5], [-1, 1, 2], [-2, 1, 3], n=400):
    if s1 == s2:
        continue
    Pp, Qp = (a + s1 * dx, y0 + s1 * b), (a + s2 * dx, y0 + s2 * b)
    if Pp[1] == y0 or Qp[1] == y0:
        continue
    opts = [(a, b), (a, -b), (a + dx, b), (y0, b) if y0 != a else (a - dx, b), (a, dx)]
    seen = []
    for o in opts:
        if o not in seen:
            seen.append(o)
    if len(seen) < 4:
        continue
    o4 = [seen[0]] + R.sample(seen[1:], 3)
    V.append(dict(P=pt(Pp), Q=pt(Qp), y0=y0, dx=dx, a=a, b=b, PQ=cv((Qp[0] - Pp[0], Qp[1] - Pp[1])), **{f'a1{k}': f'$a = {o[0]}$, $b = {o[1]}$' for k, o in zip('ABCD', o4)}))
T.write(V)

skip(P + '06', 'im-srdp-pool', 'srdp-ag-dreieck-winkelfunktionen-seitenverhaeltnisse')

# ---------------------------------------------------------------- 07 Funktionen zuordnen
T = Alt(P + '07', 'formel-variable-lineare-funktion-erkennen', 'Funktionen zuordnen', ['typ 1', 'funktionsbegriff', 'lineare funktion', 'formeln'], grade=9, diff=2)
T.mc2('a1', 'FA 1.2', 'Gegeben ist die Formel $F = [[o.F]]$ mit [[o.dom]].\n\nNimmt man an, dass eine der vorkommenden Größen variabel ist und die anderen konstant sind, so kann $F$ als Funktion in Abhängigkeit von der variablen Größe interpretiert werden.\n\nKreuzen Sie die beiden Zuordnungen an, die (mit geeignetem Definitions- und Wertebereich) eine lineare Funktion beschreiben.',
      'Eine Funktion ist linear, wenn die Variable nur in der ersten Potenz und nicht im Nenner, unter einer Wurzel oder im Exponenten vorkommt.', 'Linear sind die Zuordnungen für [[o.lin]].')
V = []
NUM = {'1': ('{}', True), '2': ('{}^2', False), '3': ('{}^3', False), 'w': ('\\sqrt{{{}}}', False)}
ADD = {'1': ('{}', True), '2': ('{}^2', False), 'w': ('\\sqrt{{{}}}', False)}
for ln in grid(list(itertools.permutations('abcdkmrs', 5)), n=300):
    x, y, z, nn, w = ln[0]
    for px, py, pw in [('2', '1', '1'), ('1', '2', '1'), ('w', '1', '1'), ('1', '3', '1'), ('1', '1', '2'), ('1', '1', 'w'), ('3', '1', '1')]:
        terms = [(x, NUM[px]), (y, NUM[py])]
        num_ = ' \\cdot '.join(t[1][0].format(t[0]) for t in terms)
        F = f'\\frac{{{num_}}}{{{z}^{{{nn}}}}} + {ADD[pw][0].format(w)}'
        roles = {x: NUM[px][1], y: NUM[py][1], z: False, nn: False, w: ADD[pw][1]}
        if sum(roles.values()) != 2:
            continue
        mp = {v: f'${v} \\mapsto {F}$' for v in roles}
        tr = [mp[v] for v in roles if roles[v]]
        fa = [mp[v] for v in roles if not roles[v]]
        lins = sorted(v for v in roles if roles[v])
        dom = f'${", ".join(sorted([x, y, z, w]))} \\in \\mathbb{{R}}$, ${nn} \\in \\mathbb{{N}}$, ${z} \\neq 0$, ${nn} \\neq 0$' + (f' und ${w} \\geq 0$' if pw == 'w' else '') + (f' und ${x} \\geq 0$' if px == 'w' else '')
        V.append(dict(F=F, dom=dom, lin=f'${lins[0]}$ und ${lins[1]}$', a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

# ---------------------------------------------------------------- 08 Arbeitslosenrate
T = Alt(P + '08', 'politikeraussagen-monotonie-kruemmung-ableitungen', 'Arbeitslosenrate', ['typ 1', 'monotonie', 'krümmung', 'ableitung', 'änderungsrate'], grade=11, diff=2)
T.mc('a1', 'FA 1.5', 'Die Entwicklung [[o.gen]] während eines Jahres wird durch eine (zweimal differenzierbare) Funktion $f$ in Abhängigkeit von der Zeit $t$ modelliert.\n\nPerson A sagt: „[[o.s1]]“\n\nPerson B sagt: „[[o.s2]]“\n\nKreuzen Sie an, welche Eigenschaften $f$ während des ganzen Jahres hat, wenn beide Aussagen zutreffen.',
     'Die Aussage über Zunahme bzw. Abnahme betrifft das Vorzeichen von $f\'$; die Aussage, wie sich diese Zunahme bzw. Abnahme verändert, betrifft das Vorzeichen von $f\'\'$.', '[[o.why]] Also [[o.a1A]]')
CTX = [('der Arbeitslosenrate', 'die Arbeitslosenrate'), ('der Inflationsrate', 'die Inflationsrate'), ('der Einwohnerzahl einer Stadt', 'die Einwohnerzahl'),
       ('des Schuldenstands eines Landes', 'der Schuldenstand'), ('der Anzahl der Mitglieder eines Vereins', 'die Mitgliederzahl'), ('des Wasserstands eines Sees', 'der Wasserstand')]
CASES = [(1, -1, 'Die Zunahme {x} verringerte sich während des ganzen Jahres.', '{X} ist während des ganzen Jahres gestiegen.'),
         (1, 1, 'Die Zunahme {x} wurde während des ganzen Jahres immer stärker.', '{X} ist während des ganzen Jahres gestiegen.'),
         (-1, -1, 'Die Abnahme {x} wurde während des ganzen Jahres immer stärker.', '{X} ist während des ganzen Jahres gesunken.'),
         (-1, 1, 'Die Abnahme {x} verlangsamte sich während des ganzen Jahres.', '{X} ist während des ganzen Jahres gesunken.')]
sgn = lambda s: '> 0' if s > 0 else '< 0'
V = []
for (gen, x), (s1, s2, A, B), sw in grid(CTX, CASES, [0, 1]):
    X = x[0].upper() + x[1:]
    xd = 'der ' + x[4:] if x.startswith('die ') else 'des ' + x[4:] + 's'
    a, b = A.format(x=xd), B.format(X=X)
    if sw:
        a, b = b, a
    opts = [(s1, s2), (s1, -s2), (-s1, s2), (-s1, -s2)]
    why = f"Da $f$ {'steigt' if s1 > 0 else 'fällt'}, gilt $f'(t) {sgn(s1)}$. Da $f'$ dabei {'zunimmt' if s2 > 0 else 'abnimmt'}, gilt $f''(t) {sgn(s2)}$."
    V.append(dict(gen=gen, s1=a, s2=b, why=why, **{f'a1{k}': f"$f'(t) {sgn(o[0])}$ und $f''(t) {sgn(o[1])}$ für alle $t$" for k, o in zip('ABCD', opts)}))
T.write(V, minv=22)

# ---------------------------------------------------------------- 09 Wasserbehälter
T = Alt(P + '09', 'abfluss-lineare-funktion-k-und-d', 'Wasserbehälter', ['typ 1', 'lineare funktion', 'parameter', 'modellierung'], grade=9, diff=1)
T.mc('a1', 'FA 2.2', 'In einem quaderförmigen Behälter steht eine Flüssigkeit $[[o.h]]$ cm hoch. Diese Flüssigkeit fließt ab dem Öffnen des Ablaufs in $[[o.T]]$ Minuten gleichmäßig vollständig ab.\n\nDie lineare Funktion $h$ mit $h(t) = k \\cdot t + d$ beschreibt für $t \\in \\lbrack 0; [[o.T]] \\rbrack$ die Höhe des Flüssigkeitspegels (in cm) $t$ Minuten ab dem Öffnen des Ablaufs.\n\nKreuzen Sie die zutreffenden Werte von $k$ und $d$ an.',
     '$d$ ist die Höhe zum Zeitpunkt $t = 0$. Zum Zeitpunkt $t = [[o.T]]$ ist die Höhe $0$.', '$h(0) = [[o.h]]$ und $h([[o.T]]) = 0$, also [[o.a1A]]')
V = []
for h, Tm in grid(range(20, 101, 5), range(3, 13)):
    k = Fr(-h, Tm)
    opts = [(k, h), (-k, h), (Fr(-Tm, h), h), (k, Tm)]
    if len(set(opts)) < 4:
        continue
    V.append(dict(h=h, T=Tm, **{f'a1{c}': f'$k = {fr(o[0])}$, $d = {o[1]}$' for c, o in zip('ABCD', opts)}))
T.write(V)

skip(P + '10', 'im-srdp-pool', 'srdp-fa-vierten-grades-drei-nullstellen')

# ---------------------------------------------------------------- 11 Wirkstoff
T = Alt(P + '11', 'wirkstoffabbau-exponentiell-restanteil-nach-stunden', 'Wirkstoff', ['typ 1', 'exponentialfunktion', 'prozent', 'abnahme'], grade=10, diff=2)
T.mc('a1', 'FA 5.2', 'Die Abnahme der Menge eines Wirkstoffs im Blut lässt sich durch eine Exponentialfunktion modellieren. Nach einer Stunde sind $[[o.p]]\\,\\%$ der Anfangsmenge des Wirkstoffs abgebaut worden.\n\nKreuzen Sie an, wie viel Prozent der Anfangsmenge nach insgesamt $[[o.n]]$ Stunden noch im Blut vorhanden sind.',
     'Pro Stunde bleibt jeweils derselbe Anteil der vorhandenen Menge übrig.', 'Pro Stunde bleiben $[[o.q]]$ der Menge übrig: $[[o.q]]^{[[o.n]]} \\approx [[o.r]]$, also [[o.a1A]]')
V = []
for p, n in grid(range(4, 31, 2), range(2, 8)):
    q = 1 - p / 100
    vals = [100 * q ** n, 100 - n * p, 100 * q ** (n + 1), 100 * (1 - q ** n), 100 * q ** (n - 1)]
    vals = [round(v, 2) for v in vals if v > 0]
    if len(vals) < 4 or len(set(vals)) != len(vals):
        continue
    four = [vals[0]] + R.sample(vals[1:], 3)
    V.append(dict(p=p, n=n, q=dm(q), r=dm(round(q ** n, 4)), **{f'a1{k}': f'$\\approx {dm(v)}\\,\\%$' for k, v in zip('ABCD', four)}))
T.write(V)

skip(P + '12', 'im-srdp-pool', 'srdp-fa-graphen-zweier-winkelfunktionen-parametervergleich')

# ---------------------------------------------------------------- 13 Kriminalstatistik
T = Alt(P + '13', 'kriminalstatistik-relative-absolute-aenderung', 'Kriminalstatistik 2010–2011', ['typ 1', 'änderungsmaße', 'relative änderung', 'tabelle'], grade=10, diff=1)
T.mc('a1', 'AN 1.1', 'Die nachstehende Tabelle gibt an, wie viele Kriminalfälle in den Bundesländern Österreichs in den Jahren 2010 und 2011 angezeigt wurden.\n\n| Bundesland | 2010 | 2011 |\n|---|---|---|\n[[o.tab]]\n\nKreuzen Sie [[o.q]] an.',
     'Die relative Änderung ist die absolute Änderung dividiert durch den Ausgangswert.', '[[o.calc]], also [[o.a1A]]')
DATA = [('Burgenland', 9306, 10391), ('Kärnten', 30192, 29710), ('Niederösterreich', 73146, 78634), ('Oberösterreich', 66141, 67477), ('Salzburg', 29382, 30948),
        ('Steiermark', 55167, 55472), ('Tirol', 44185, 45944), ('Vorarlberg', 20662, 20611), ('Wien', 207564, 200820)]
tab = '\n'.join(f'| {n} | ${eu(a, 0)}$ | ${eu(b, 0)}$ |' for n, a, b in DATA)
pc = lambda x: f'$\\approx {dm(round(100 * x, 2))}\\,\\%$'
V = []
for (nm, a, b), mode in grid(DATA, ['rel', 'abs', 'inv']):
    if mode == 'rel':
        q = f'die relative Änderung der angezeigten Kriminalfälle im Bundesland {nm} im Jahr 2011 im Vergleich zum Jahr 2010'
        c = (b - a) / a
        opts = [pc(c), pc((b - a) / b), pc(b / a), f'${eu(b - a, 0)}$']
        calc = f'$\\frac{{{eu(b, 0)} - {eu(a, 0)}}}{{{eu(a, 0)}}} \\approx {dm(round(c, 4))}$'
    elif mode == 'inv':
        q = f'die relative Änderung der angezeigten Kriminalfälle im Bundesland {nm} im Jahr 2010 im Vergleich zum Jahr 2011'
        c = (a - b) / b
        opts = [pc(c), pc((a - b) / a), pc(a / b), pc((b - a) / b)]
        calc = f'$\\frac{{{eu(a, 0)} - {eu(b, 0)}}}{{{eu(b, 0)}}} \\approx {dm(round(c, 4))}$'
    else:
        q = f'die absolute Änderung der angezeigten Kriminalfälle im Bundesland {nm} von 2010 auf 2011'
        opts = [f'${eu(b - a, 0)}$', f'${eu(a - b, 0)}$', pc((b - a) / a), f'${eu(a + b, 0)}$']
        calc = f'${eu(b, 0)} - {eu(a, 0)} = {eu(b - a, 0)}$'
    if len(set(opts)) < 4:
        continue
    V.append(dict(tab=tab, q=q, calc=calc, **{f'a1{k}': o for k, o in zip('ABCD', opts)}))
T.write(V, minv=22)

# ---------------------------------------------------------------- 14 Kapitalwachstum
T = Alt(P + '14', 'kapital-differenzengleichung-aus-tabelle', 'Kapitalwachstum', ['typ 1', 'differenzengleichung', 'zinsen', 'exponentielles wachstum'], grade=10, diff=2)
T.mc('a1', 'FA 5.4', 'Ein Kapital von $[[o.K]]$ Euro wird mit einem fixen jährlichen Zinssatz angelegt. Die nachstehende Tabelle zeigt den Verlauf des Kapitals in den ersten drei Jahren. Dabei beschreibt $x_n$ das Kapital nach $n$ Jahren ($n \\in \\mathbb{N}$).\n\n| $n$ in Jahren | $x_n$ in Euro |\n|---|---|\n[[o.tab]]\n\nKreuzen Sie die Gleichung an, mit der man das Kapital $x_{n+1}$ aus dem Kapital $x_n$ berechnen kann.',
     'Berechnen Sie den Quotienten zweier aufeinanderfolgender Tabellenwerte.', '$\\frac{x_1}{x_0} = [[o.f]]$, also [[o.a1A]]')
V = []
for K, i in grid([10000, 20000, 50000, 100000, 80000, 25000], [Fr(1, 100), Fr(3, 200), Fr(2, 100), Fr(5, 200), Fr(3, 100), Fr(4, 100), Fr(5, 100)]):
    xs = [K * (1 + i) ** n for n in range(4)]
    f = dm(float(1 + i)); z = int(K * i)
    tab = '\n'.join(f'| ${n}$ | ${eu(round(float(x), 2), 2)}$ |' for n, x in enumerate(xs))
    opts = [f'$x_{{n+1}} = x_n \\cdot {f}$', f'$x_{{n+1}} = x_n + {eu(z, 0)}$', f'$x_{{n+1}} = x_n \\cdot {dm(float(i))}$', f'$x_{{n+1}} = x_n + {dm(float(i))}$']
    V.append(dict(K=eu(K, 0), tab=tab, f=f, **{f'a1{k}': o for k, o in zip('ABCD', opts)}))
T.write(V, minv=22)

# ---------------------------------------------------------------- 15 Werte einer Ableitungsfunktion
T = Alt(P + '15', 'exponentialfunktion-ableitung-aussagen', 'Werte einer Ableitungsfunktion', ['typ 1', 'ableitung', 'exponentialfunktion', 'aussagen'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', 'Gegeben ist die Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ mit $f(x) = [[o.fx]]$.\n\nDie nachstehenden Aussagen beziehen sich auf Eigenschaften der Funktion $f$ bzw. ihrer Ableitungsfunktion $f\'$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Bestimmen Sie $f\'(x)$ und überlegen Sie, welches Vorzeichen $f\'(x)$ hat und ob $f\'$ steigt oder fällt.', '$f\'(x) = [[o.fd]]$. Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“')
V = []
for c, k in grid([2, 3, 4, 5, -2, -3, -4], [1, 2, 3, -1, -2, Fr(1, 2)]):
    ck = c * k
    ex = 'x' if k == 1 else '-x' if k == -1 else f'{fr(k)} \\cdot x' if k.__class__ is Fr else f'{k} \\cdot x'
    fx = f'{c} \\cdot \\mathrm{{e}}^{{{ex}}}'
    fd = f'{fr(ck)} \\cdot \\mathrm{{e}}^{{{ex}}}'
    e = math.e ** float(k)
    S = [(f"Es gibt eine Stelle $x \\in \\mathbb{{R}}$ mit $f'(x) = {v}$.", ck * v > 0) for v in (2, -2)]
    S += [("Für alle $x \\in \\mathbb{R}$ gilt: $f'(x) > f'(x + 1)$.", ck * (1 - e) > 0),
          ("Für alle $x \\in \\mathbb{R}$ gilt: $f'(x) < f'(x + 1)$.", ck * (1 - e) < 0),
          (f"Für alle $x \\in \\mathbb{{R}}$ gilt: $f'(x) = {fr(k)} \\cdot f(x)$.", True) if k != 1 else ("Für alle $x \\in \\mathbb{R}$ gilt: $f'(x) = f(x)$.", True),
          (f"Für alle $x \\in \\mathbb{{R}}$ gilt: $f'(x) = {c} \\cdot f(x)$.", False) if c != k else (f"Für alle $x \\in \\mathbb{{R}}$ gilt: $f(x) = {c} \\cdot f'(x)$.", False),
          ("Es gibt eine Stelle $x \\in \\mathbb{R}$ mit $f'(x) = 0$.", False),
          ("Für alle $x \\in \\mathbb{R}$ gilt: $f'(x) \\geq 0$.", ck > 0),
          ("Für alle $x \\in \\mathbb{R}$ gilt: $f''(x) > 0$.", c * k * k > 0)]
    tr = [s for s, t in S if t]; fa = [s for s, t in S if not t]
    if len(tr) < 2 or len(fa) < 3:
        continue
    for d in pick(tr, fa, 3):
        V.append(dict(fx=fx, fd=fd, **d))
T.write(V)

skip(P + '16', 'im-srdp-pool', 'srdp-an-stammfunktion-koeffizient')

# ---------------------------------------------------------------- 17 Polynomfunktion
T = Alt(P + '17', 'polynom-dritten-grades-extremstellen-ableitungsaussagen', 'Polynomfunktion', ['typ 1', 'polynomfunktion', 'ableitung', 'extremstellen', 'wendestelle'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', 'Eine Polynomfunktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ vom Grad $3$ hat an der Stelle $x = [[o.p]]$ ein lokales [[o.e1]] und an der Stelle $x = [[o.q]]$ ein lokales [[o.e2]]. Weitere lokale Extremstellen gibt es nicht.\n\nKreuzen Sie die beiden auf die Funktion $f$ zutreffenden Aussagen an.',
      "$f'$ ist eine quadratische Funktion mit den Nullstellen $[[o.p]]$ und $[[o.q]]$, $f''$ ist linear mit der Nullstelle in der Mitte (Wendestelle).", "Die Wendestelle liegt bei $x = [[o.w]]$. Zutreffend sind [[o.a1R1]] und [[o.a1R2]].")
V = []
for p, h, mx in grid(range(-3, 4), [2, 4, 6], [True, False]):
    q = p + h; w = p + h // 2
    a = -1 if mx else 1  # f'(x) = -a... : Maximum zuerst -> f' > 0 links -> f'(x)=(x-p)(x-q)
    s = 1 if mx else -1
    f1 = lambda x: s * (x - p) * (x - q)
    f2 = lambda x: s * (2 * x - p - q)
    cand = [(f"$f''({w}) = 0$", True), (f"$f'({w}) = 0$", False), (f"$f'({p}) = 0$", True), (f"$f'({q}) = 0$", True),
            (f"$f'({w}) < 0$", f1(w) < 0), (f"$f'({w}) > 0$", f1(w) > 0), (f"$f''({p}) > 0$", f2(p) > 0), (f"$f''({q}) > 0$", f2(q) > 0),
            (f"$f'({p - 1}) > f'({w})$", f1(p - 1) > f1(w)), (f"$f''({p}) = f''({q})$", False), (f"$f'({p - 1}) = f'({q + 1})$", True),
            (f"$f''({p - 1}) > f''({q})$", f2(p - 1) > f2(q))]
    tr = [c for c, t in cand if t]; fa = [c for c, t in cand if not t]
    for d in pick(tr, fa, 3):
        V.append(dict(p=p, q=q, w=w, e1='Maximum' if mx else 'Minimum', e2='Minimum' if mx else 'Maximum', **d))
T.write(V)

# ---------------------------------------------------------------- 18 Flächeninhalte
T = Alt(P + '18', 'bestimmtes-integral-aus-flaecheninhalten-vorzeichen', 'Flächeninhalte', ['typ 1', 'integral', 'flächeninhalt', 'orientierter flächeninhalt'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Der Graph der Funktion $[[o.g]]$ verläuft so, dass gilt: [[o.desc]]\n\n[[o.areas]]\n\nKreuzen Sie den Ausdruck an, der dem bestimmten Integral $\\int_{[[o.lo]]}^{[[o.hi]]} [[o.g]](x) \\, \\mathrm{d}x$ entspricht.',
     'Flächenstücke unterhalb der $x$-Achse liefern einen negativen Beitrag zum Integral. Vertauschte Integrationsgrenzen ändern das Vorzeichen.', '[[o.why]] Also [[o.a1A]]')
V = []
names = ['a', 'x_1', 'x_2', 'x_3', 'b']
for g, k, s0, (i, j), rev in grid(['f', 'g', 'h', 'p'], [2, 3], [1, -1], [(0, 2), (1, 3), (0, 3), (0, 1), (1, 2)], [False, True]):
    if j > k or j - i < 2 and k == 2:
        continue
    bd = ['a'] + [f'x_{t}' for t in range(1, k)] + ['b']
    sg = [s0 * (-1) ** t for t in range(k)]
    pos = lambda s: 'oberhalb' if s > 0 else 'unterhalb'
    zs = ' und '.join(f'${z}$' for z in bd[1:-1])
    desc = f'Mit $a < {" < ".join(bd[1:-1])} < b$ {'ist' if k == 2 else 'sind'} {zs} {'die einzige Nullstelle' if k == 2 else 'die einzigen Nullstellen'} von ${g}$ im Intervall $\\lbrack a; b \\rbrack$. ' + ', '.join(f'{"Zwischen" if t == 0 else "zwischen"} ${bd[t]}$ und ${bd[t+1]}$ liegt der Graph {pos(sg[t])} der $x$-Achse' for t in range(k)) + '.'
    areas = 'Die Flächenstücke zwischen Graph und $x$-Achse auf diesen Teilintervallen haben (von links nach rechts) die Inhalte ' + ', '.join(f'$A_{t+1}$' for t in range(k)) + '.'
    coef = [sg[t] * (-1 if rev else 1) for t in range(i, j)]
    expr = lambda cs: ' '.join(('- ' if c < 0 else ('+ ' if n else '')) + f'A_{i + n + 1}' for n, c in enumerate(cs)).strip()
    alts = [list(c) for c in itertools.product([1, -1], repeat=j - i) if list(c) != coef]
    if len(alts) < 3:
        continue
    wrong = R.sample(alts, 3)
    lo, hi = (bd[j], bd[i]) if rev else (bd[i], bd[j])
    why = 'Beiträge: ' + ', '.join(f'$A_{i + n + 1}$ zählt {"positiv" if c > 0 else "negativ"}' for n, c in enumerate(coef)) + '.'
    V.append(dict(g=g, desc=desc, areas=areas, lo=lo, hi=hi, why=why, a1A=f'${expr(coef)}$', **{f'a1{c}': f'${expr(w)}$' for c, w in zip('BCD', wrong)}))
T.write(V)

# ---------------------------------------------------------------- 19 Freizeitverhalten
T = Alt(P + '19', 'vierfeldertafel-weder-noch-relative-haeufigkeit', 'Freizeitverhalten von Jugendlichen', ['typ 1', 'relative häufigkeit', 'vierfeldertafel', 'statistik'], grade=10, diff=1)
T.mc('a1', 'WS 1.3', 'Es wurden $[[o.N]]$ [[o.who]] befragt. $[[o.A]]$ gaben an, [[o.a]], $[[o.B]]$ gaben an, [[o.b]], und $[[o.AB]]$ gaben an, beides zu tun.\n\nKreuzen Sie die relative Häufigkeit $h$ der Befragten an, die weder [[o.na]] noch [[o.nb]].',
     'Bestimmen Sie die Anzahl derer, die mindestens eines der beiden Merkmale haben: $[[o.A]] + [[o.B]] - [[o.AB]]$.', '$[[o.N]] - ([[o.A]] + [[o.B]] - [[o.AB]]) = [[o.n0]]$, $h = \\frac{[[o.n0]]}{[[o.N]]} = [[o.h]]$, also [[o.a1A]]')
CT = [('Jugendliche', 'Mitglied in einem Sportverein zu sein', 'ein Instrument zu spielen', 'Mitglied in einem Sportverein sind', 'ein Instrument spielen'),
      ('Studierende', 'regelmäßig Sport zu betreiben', 'ein Haustier zu besitzen', 'regelmäßig Sport betreiben', 'ein Haustier besitzen'),
      ('Erwachsene', 'ein Auto zu besitzen', 'ein Fahrrad zu besitzen', 'ein Auto besitzen', 'ein Fahrrad besitzen'),
      ('Schülerinnen und Schüler', 'eine Fremdsprache außerhalb der Schule zu lernen', 'ein Instrument zu spielen', 'eine Fremdsprache außerhalb der Schule lernen', 'ein Instrument spielen')]
V = []
for (who, a, b, na, nb), N, rA, rB, rAB in grid(CT, [200, 250, 400, 500, 800], [.45, .6, .7, .8], [.25, .35, .4, .5], [.1, .15, .2, .25], n=300):
    A, B, AB = int(N * rA), int(N * rB), int(N * rAB)
    n0 = N - A - B + AB
    if AB > min(A, B) or n0 <= 0:
        continue
    vals = [Fr(n0, N), Fr(B - AB, N), Fr(A - AB, N), Fr(AB, N), Fr(N - A, N)]
    if len(set(vals)) < 5:
        continue
    four = [vals[0]] + R.sample(vals[1:], 3)
    V.append(dict(N=N, who=who, a=a, b=b, na=na, nb=nb, A=A, B=B, AB=AB, n0=n0, h=dm(float(vals[0])), **{f'a1{k}': f'$h = {dm(float(v))}$' for k, v in zip('ABCD', four)}))
T.write(V)

# ---------------------------------------------------------------- 20 Lawinengefahr
T = Alt(P + '20', 'kreisdiagramm-zentriwinkel-median-gefahrenstufe', 'Lawinengefahr', ['typ 1', 'median', 'kreisdiagramm', 'statistik'], grade=10, diff=2)
T.mc('a1', 'WS 1.4', 'Ein Lawinenwarndienst veröffentlicht täglich eine Einschätzung der Lawinengefahr in Gefahrenstufen. In einer Region wurden in einem Winter alle Tage mit den Gefahrenstufen $1$ bis $4$ in einer Datenliste erfasst.\n\nIn einem Kreisdiagramm zu dieser Datenliste haben die Sektoren folgende Zentriwinkel:\n\n| Gefahrenstufe | $1$ | $2$ | $3$ | $4$ |\n|---|---|---|---|---|\n| Zentriwinkel | $[[o.w1]]°$ | $[[o.w2]]°$ | $[[o.w3]]°$ | $[[o.w4]]°$ |\n\nKreuzen Sie den Median der Datenliste an.',
     'Der Median ist der Wert, bei dem die aufsteigend geordnete Liste erstmals $50\\,\\%$ (also $180°$) erreicht bzw. überschreitet.', 'Kumulierte Winkel: [[o.cum]]. Die $180°$-Marke wird bei Stufe $[[o.m]]$ überschritten, also [[o.a1A]]')
V = []
for w1, w2, w3 in grid(range(20, 200, 12), range(30, 220, 14), range(10, 120, 9), n=600):
    w4 = 360 - w1 - w2 - w3
    if w4 < 6:
        continue
    cs = list(itertools.accumulate([w1, w2, w3, w4]))
    if 180 in cs:
        continue
    m = next(t + 1 for t, c in enumerate(cs) if c > 180)
    if m == 4:
        continue
    wr = [s for s in (1, 2, 3, 4) if s != m]
    V.append(dict(w1=w1, w2=w2, w3=w3, w4=w4, m=m, cum=', '.join(f'${c}°$' for c in cs), a1A=f'Gefahrenstufe ${m}$', **{f'a1{k}': f'Gefahrenstufe ${s}$' for k, s in zip('BCD', wr)}))
T.write(V)

skip(P + '21', 'im-srdp-pool', 'srdp-ws-spielwuerfel')

# ---------------------------------------------------------------- 22 Nebenwirkungen
T = Alt(P + '22', 'nebenwirkungen-haeufigkeitsangabe-erwartungswert', 'Häufigkeit von Nebenwirkungen', ['typ 1', 'erwartungswert', 'wahrscheinlichkeit', 'binomialverteilung'], grade=11, diff=2)
T.mc('a1', 'WS 3.1', 'Im Beipackzettel eines Medikaments werden Nebenwirkungen nach folgenden Kategorien angegeben:\n\n| Häufigkeitsangabe | Auftreten |\n|---|---|\n| häufig | bei $1$ bis $10$ Behandelten von $100$ |\n| gelegentlich | bei $1$ bis $10$ Behandelten von $1000$ |\n| selten | bei $1$ bis $10$ Behandelten von $10000$ |\n\nEine bestimmte Nebenwirkung ist mit der Häufigkeitsangabe „[[o.cat]]“ kategorisiert. Es werden $[[o.N]]$ Personen unabhängig voneinander mit diesem Medikament behandelt.\n\nVerwenden Sie die Häufigkeitsangaben als Wahrscheinlichkeiten. Kreuzen Sie an, wie groß die erwartete Anzahl an betroffenen Personen [[o.mm]] ist.',
     'Der Erwartungswert ist $n \\cdot p$. Verwenden Sie die [[o.gr]] Wahrscheinlichkeit der Kategorie.', '$[[o.N]] \\cdot [[o.p]] = [[o.E]]$, also [[o.a1A]]')
V = []
for (cat, base), N, mn in grid([('häufig', 100), ('gelegentlich', 1000), ('selten', 10000)], [20000, 30000, 50000, 80000, 120000, 200000, 400000], [True, False]):
    p = Fr(1 if mn else 10, base)
    E = N * p
    if E.denominator != 1 or E < 1:
        continue
    E = int(E)
    vals = [E, E * 10 if mn else E // 10, E * 10 if not mn else E // 10, E * 100 if mn else E // 100]
    vals = list(dict.fromkeys(v for v in vals if v > 0))
    extra = [E * 2, E // 2, E + N // base]
    for x in extra:
        if len(vals) < 4 and x > 0 and x not in vals:
            vals.append(x)
    if len(vals) < 4:
        continue
    V.append(dict(cat=cat, N=eu(N, 0), mm='mindestens' if mn else 'höchstens', gr='kleinste' if mn else 'größte', p=dm(float(p)), E=eu(E, 0), **{f'a1{k}': f'${eu(v, 0)}$' for k, v in zip('ABCD', vals[:4])}))
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-trefferwahrscheinlichkeit-terme-zuordnen')

# ---------------------------------------------------------------- 24 Konfidenzintervall
T = Alt(P + '24', 'konfidenzintervalle-erwartete-anzahl-ueberdeckung', 'Konfidenzintervall', ['typ 1', 'konfidenzintervall', 'erwartungswert', 'schätzen'], grade=12, diff=2)
T.mc('a1', 'WS 4.1', 'Ein Meinungsforschungsinstitut soll den unbekannten Anteil $p$ derjenigen Personen schätzen, die [[o.ctx]]. Dazu werden $[[o.m]]$ Stichproben mit jeweils gleichem Umfang erhoben, und für jede Stichprobe wird das $[[o.g]]$-%-Konfidenzintervall berechnet.\n\nKreuzen Sie die erwartete Anzahl derjenigen Intervalle an, die den unbekannten Anteil $p$ [[o.inc]].',
     'Ein $[[o.g]]$-%-Konfidenzintervall überdeckt den wahren Anteil mit einer Wahrscheinlichkeit von $[[o.gd]]$.', '$[[o.m]] \\cdot [[o.pp]] = [[o.E]]$, also [[o.a1A]]')
CX = ['bei einer Wahl für den Kandidaten A stimmen werden', 'ein bestimmtes Produkt kennen', 'täglich mit öffentlichen Verkehrsmitteln fahren', 'eine bestimmte Partei bevorzugen']
V = []
for ctx, m, g, inc in grid(CX, [100, 200, 300, 400, 500, 600, 1000], [90, 95, 99], [True, False]):
    pr = Fr(g, 100) if inc else Fr(100 - g, 100)
    E = m * pr
    if E.denominator != 1:
        continue
    cands = [m * Fr(x, 100) for x in (90, 95, 99, 10, 5, 1, 50)]
    cands = [int(c) for c in dict.fromkeys(cands) if c != E and c.denominator == 1]
    if len(cands) < 3:
        continue
    vals = [int(E)] + R.sample(cands, 3)
    V.append(dict(ctx=ctx, m=m, g=g, gd=dm(g / 100), inc='enthalten' if inc else 'nicht enthalten', pp=dm(float(pr)), E=int(E), **{f'a1{k}': f'${v}$' for k, v in zip('ABCD', vals)}))
T.write(V)
