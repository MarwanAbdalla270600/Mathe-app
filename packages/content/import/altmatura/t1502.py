"""Altmatura AHS, 1. Nebentermin 2015 (September 2015) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, poly

seed(15021)
P = 'ahs-2015-PT2-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def vec(*xs):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(fr(x) for x in xs) + ' \\end{pmatrix}'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- 01 Gleichungen
T = Alt(P + '01', 'gleichungen-mit-und-ohne-reelle-loesung', 'Gleichungen', ['typ 1', 'gleichungen', 'lösbarkeit', 'reelle zahlen'], grade=9, diff=2)
T.mc2('a1', 'AG 2.3', 'Gegeben sind fünf Gleichungen in der Unbekannten $x \\in \\mathbb{R}$.\n\nKreuzen Sie die beiden Gleichungen an, die [[o.what]].',
      'Prüfen Sie jede Gleichung: Quadrate und Potenzen mit geradem Exponenten sind nie negativ, Exponentialterme sind stets positiv, und Gleichungen wie $x + 1 = x$ führen auf Widersprüche.', SOL2)
EQ = [('2 \\cdot x = 2 \\cdot x + 1', False), ('x = 2 \\cdot x', True), ('x^2 + 1 = 0', False), ('x^2 = -x', True), ('x^3 = -1', True), ('x^4 = -16', False), ('x^2 + 4 = 2', False),
      ('2^x = -4', False), ('2^x = 0{,}5', True), ('x^2 - 2 \\cdot x + 5 = 0', False), ('3 \\cdot (x - 1) = 3 \\cdot x - 3', True), ('x + 1 = x - 1', False), ('\\mathrm{e}^x = 0', False),
      ('\\sin(x) = 2', False), ('\\cos(x) = -1', True), ('x^2 - 6 \\cdot x + 9 = 0', True), ('x^5 = -32', True), ('\\sqrt{x} = 3', True), ('(x - 2)^2 = -1', False), ('x^2 = 0', True)]
V = []
for what, want in [('zumindest eine reelle Lösung besitzen', True), ('keine reelle Lösung besitzen', False)]:
    tr = [f'${e}$' for e, s in EQ if s == want]
    fa = [f'${e}$' for e, s in EQ if s != want]
    V += [dict(what=what, **x) for x in pick(tr, fa, 15)]
T.write(V)

skip(P + '02', 'im-srdp-pool', 'srdp-ag-gleichungssystem-gerade-aus-abbildung-loesungsfall')

# ---------------------------------------------------------------- 03 Vektoren
T = Alt(P + '03', 'linearkombination-dreier-vektoren-berechnen', 'Vektoren', ['typ 1', 'vektoren', 'linearkombination', 'vektorrechnung'], grade=10, diff=1)
T.mc('a1', 'AG 3.3', 'Gegeben sind die Vektoren $\\vec{a} = [[o.a]]$, $\\vec{b} = [[o.b]]$ und $\\vec{c} = [[o.c]]$.\n\nKreuzen Sie den Vektor $\\vec{d} = [[o.expr]]$ an.',
     'Multiplizieren Sie die Vektoren koordinatenweise mit den Faktoren und addieren Sie anschließend koordinatenweise.', '[[o.a1A]]')
V = []
for (al, be, ga), dim in grid([(1, 1, -2), (2, -1, 1), (1, -1, 3), (-1, 2, -1), (3, 1, -1), (1, 2, 2), (2, 1, -3)], [2, 2, 3, 2, 3]):
    a = [R.randint(-4, 5) for _ in range(dim)]
    b = [R.randint(-4, 5) for _ in range(dim)]
    c = [R.randint(-3, 4) for _ in range(dim)]
    lc = lambda x, y, z: [x * p + y * q + z * r for p, q, r in zip(a, b, c)]
    term = lambda k, s, first: ('' if first else (' + ' if k > 0 else ' - ')) + ('' if abs(k) == 1 else f'{abs(k)} \\cdot ') + s if not first else (('-' if k < 0 else '') + ('' if abs(k) == 1 else f'{abs(k)} \\cdot ') + s)
    expr = term(al, '\\vec{a}', True) + term(be, '\\vec{b}', False) + term(ga, '\\vec{c}', False)
    ok = lc(al, be, ga)
    wr = [lc(al, be, -ga), lc(al, -be, ga), lc(al, be, ga // abs(ga)), lc(-al, be, ga), lc(al + 1, be, ga), lc(al, be, 2 * ga)]
    o = four(f'$\\vec{{d}} = {vec(*ok)}$', [f'$\\vec{{d}} = {vec(*w)}$' for w in wr if w != ok])
    if o:
        V.append(dict(a=vec(*a), b=vec(*b), c=vec(*c), expr=expr, **o))
T.write(V)

# ---------------------------------------------------------------- 04 Schnittpunkt einer Geraden mit einer Achse
T = Alt(P + '04', 'gerade-parameterform-schnittpunkt-mit-achse', 'Schnittpunkt einer Geraden mit der x-Achse', ['typ 1', 'vektoren', 'parameterdarstellung', 'schnittpunkt'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Gegeben ist folgende Parameterdarstellung einer Geraden $g$:\n\n$g\\colon X = [[o.P]] + t \\cdot [[o.d]]$ mit $t \\in \\mathbb{R}$\n\nKreuzen Sie die Koordinaten des Schnittpunktes $S$ der Geraden $g$ mit der [[o.ax]] an.',
     'Für einen Punkt auf der [[o.ax]] gilt [[o.cond]]. Bestimmen Sie daraus den Parameter $t$ und setzen Sie ihn ein.', '$t = [[o.t]]$, also [[o.a1A]]')
V = []
for Pp, d, ax in grid([(3, -5), (1, 4), (-2, 6), (5, 2), (-4, -3), (2, -8)], [(2, 7), (1, 2), (3, -1), (-2, 4), (4, 1), (1, -3)], ['x', 'y']):
    if ax == 'x':
        if d[1] == 0:
            continue
        t = Fr(-Pp[1], d[1])
    else:
        if d[0] == 0:
            continue
        t = Fr(-Pp[0], d[0])
    S = (Pp[0] + t * d[0], Pp[1] + t * d[1])
    g = lambda X: f'$S = ({fr(X[0])} \\mid {fr(X[1])})$'
    wr = [(S[1], S[0]), (Pp[0] - t * d[0], 0) if ax == 'x' else (0, Pp[1] - t * d[1]), (Pp[0] + d[0], 0) if ax == 'x' else (0, Pp[1] + d[1]), (Fr(Pp[1], d[1]) if d[1] else 1, 0) if ax == 'x' else (0, Fr(Pp[0], d[0])), (Pp[0], 0) if ax == 'x' else (0, Pp[1])]
    o = four(g(S), [g(w) for w in wr if w != S])
    if o:
        V.append(dict(P=vec(*Pp), d=vec(*d), ax=f'${ax}$-Achse', cond='$y = 0$' if ax == 'x' else '$x = 0$', t=fr(t), **o))
T.write(V)

skip(P + '05', 'dublette', 'am-ahs1-normalvektor-gerade-durch-zwei-punkte')

# ---------------------------------------------------------------- 06 Sonnenhöhe
T = Alt(P + '06', 'sonnenhoehe-schattenlaenge-tangens', 'Sonnenhöhe', ['typ 1', 'trigonometrie', 'tangens', 'rechtwinkliges dreieck'], grade=10, diff=1)
T.mc('a1', 'AG 4.1', 'Unter der Sonnenhöhe $\\varphi$ versteht man denjenigen spitzen Winkel, den die einfallenden Sonnenstrahlen mit einer horizontalen Ebene einschließen. Die Schattenlänge $s$ eines Gebäudes der Höhe $h$ auf ebenem Boden hängt von der Sonnenhöhe $\\varphi$ ab ($s$, $h$ in Metern).\n\n[[o.ask]]',
     'Gebäude, Schatten und Sonnenstrahl bilden ein rechtwinkliges Dreieck. Die Höhe $h$ liegt dem Winkel $\\varphi$ gegenüber, der Schatten $s$ liegt an $\\varphi$ an.', '[[o.a1A]]')
V = []
FORMS = {'s': ('$s = \\frac{h}{\\tan(\\varphi)}$', ['$s = h \\cdot \\tan(\\varphi)$', '$s = \\frac{h}{\\sin(\\varphi)}$', '$s = h \\cdot \\cos(\\varphi)$', '$s = \\frac{\\tan(\\varphi)}{h}$', '$s = \\frac{h}{\\cos(\\varphi)}$']),
         'h': ('$h = s \\cdot \\tan(\\varphi)$', ['$h = \\frac{s}{\\tan(\\varphi)}$', '$h = s \\cdot \\sin(\\varphi)$', '$h = \\frac{s}{\\cos(\\varphi)}$', '$h = s \\cdot \\cos(\\varphi)$']),
         'phi': ('$\\varphi = \\arctan\\left(\\frac{h}{s}\\right)$', ['$\\varphi = \\arctan\\left(\\frac{s}{h}\\right)$', '$\\varphi = \\arcsin\\left(\\frac{h}{s}\\right)$', '$\\varphi = \\arccos\\left(\\frac{h}{s}\\right)$', '$\\varphi = \\frac{h}{s}$'])}
for tg, (ok, wr) in FORMS.items():
    name = {'s': 'die Schattenlänge $s$', 'h': 'die Gebäudehöhe $h$', 'phi': 'die Sonnenhöhe $\\varphi$'}[tg]
    for _ in range(3):
        V.append(dict(ask=f'Kreuzen Sie die Formel an, mit der {name} berechnet werden kann.', **four(ok, wr)))
for h, ph in grid([12, 20, 35, 8, 48], [25, 32, 40, 55, 18]):
    t = math.tan(math.radians(ph))
    s = h / t
    g = lambda x: f'$s \\approx {dm(round(x, 1), 1)}\\,\\text{{m}}$'
    o = four(g(s), [g(h * t), g(h / math.sin(math.radians(ph))), g(h * math.cos(math.radians(ph))), g(h / math.cos(math.radians(ph)))])
    if o:
        V.append(dict(ask=f'Ein Gebäude ist ${h}\\,\\text{{m}}$ hoch, die Sonnenhöhe beträgt $\\varphi = {ph}^\\circ$. Kreuzen Sie die gerundete Schattenlänge $s$ an.', **o))
T.write(V)

skip(P + '07', 'grafikgebunden', 'Zeit-Weg-Funktion zu beschriebenem Bewegungsablauf skizzieren')

# ---------------------------------------------------------------- 08 Modellierung
T = Alt(P + '08', 'sachverhalte-mit-linearer-funktion-modellierbar', 'Modellierung', ['typ 1', 'lineare funktion', 'modellierung', 'funktionstypen'], grade=9, diff=2)
T.mc2('a1', 'FA 2.5', 'Eine lineare Funktion $f$ wird allgemein durch eine Funktionsgleichung $f(x) = k \\cdot x + d$ mit $k, d \\in \\mathbb{R}$ dargestellt.\n\nKreuzen Sie die beiden Sachverhalte an, die mithilfe einer linearen Funktion modelliert werden können.',
      'Ein linearer Zusammenhang liegt vor, wenn gleiche Zunahmen der unabhängigen Größe stets gleiche (absolute) Änderungen der abhängigen Größe bewirken.', SOL2)
SC = [('Die Gesamtkosten einer Produktion setzen sich aus einmaligen Kosten von € 1.000 und € 8 pro erzeugtem Kilogramm zusammen (Gesamtkosten in Abhängigkeit von der erzeugten Menge).', True),
      ('Ein zinsenloses Darlehen von € 240.000 wird mit gleichbleibenden Jahresraten von € 6.000 zurückgezahlt (Restschuld in Abhängigkeit von der Anzahl der vergangenen Jahre).', True),
      ('Bei konstanter Spannung ist die elektrische Leistung direkt proportional zur Stromstärke (Leistung in Abhängigkeit von der Stromstärke).', True),
      ('Ein Taxiunternehmen verrechnet eine Grundgebühr von € 3,80 und € 1,40 pro gefahrenem Kilometer (Fahrpreis in Abhängigkeit von der Fahrtstrecke).', True),
      ('Ein Schwimmbecken wird mit konstanter Zuflussrate von 12 Litern pro Minute befüllt (Wassermenge in Abhängigkeit von der Zeit).', True),
      ('Eine Kerze ist 20 cm lang und brennt pro Stunde um 1,5 cm ab (Länge in Abhängigkeit von der Brenndauer).', True),
      ('Eine Bakterienkultur verdreifacht sich alle vier Stunden (Anzahl der Bakterien in Abhängigkeit von der Zeit).', False),
      ('Die Anziehungskraft zweier Körper ist indirekt proportional zum Quadrat ihres Abstands (Kraft in Abhängigkeit vom Abstand).', False),
      ('Ein Kapital wird jährlich mit 2 % Zinseszinsen verzinst (Kapital in Abhängigkeit von der Anzahl der Jahre).', False),
      ('Der Flächeninhalt eines Quadrats hängt von seiner Seitenlänge ab (Flächeninhalt in Abhängigkeit von der Seitenlänge).', False),
      ('Die Fahrzeit für eine 120 km lange Strecke hängt von der Durchschnittsgeschwindigkeit ab (Fahrzeit in Abhängigkeit von der Geschwindigkeit).', False),
      ('Die Masse eines radioaktiven Stoffes halbiert sich alle 30 Jahre (Masse in Abhängigkeit von der Zeit).', False),
      ('Die Temperatur im Tagesverlauf schwankt periodisch zwischen 12 °C und 24 °C (Temperatur in Abhängigkeit von der Uhrzeit).', False)]
tr = [s for s, t in SC if t]; fa = [s for s, t in SC if not t]
T.write(pick(tr, fa, 30))

# ---------------------------------------------------------------- 09 Potenzfunktion
T = Alt(P + '09', 'potenzfunktion-ganzzahliger-exponent-aus-punkten', 'Potenzfunktion', ['typ 1', 'potenzfunktion', 'negative exponenten', 'funktionsgleichung'], grade=10, diff=2)
T.mc('a1', 'FA 3.1', 'Der Graph einer Potenzfunktion $f$ vom Typ $f(x) = a \\cdot x^z$ mit $a \\in \\mathbb{R}$, $a \\neq 0$, $z \\in \\mathbb{Z}$ verläuft durch die Punkte $P = (1 \\mid [[o.y1]])$ und $Q = (2 \\mid [[o.y2]])$. [[o.extra]]\n\nKreuzen Sie die zutreffende Funktionsgleichung an.',
     'Aus $f(1) = a$ folgt der Parameter $a$. Der Quotient $\\frac{f(2)}{f(1)} = 2^z$ liefert den Exponenten $z$.', '[[o.a1A]]')
CAND = [(2, -4), (-1, -2), (-1, 2), (-1, -1), (1, -2), (1, -1), (2, -1), (-2, -2), (1, 3), (-1, 3), (3, -2), (-2, 1), (1, 2), (2, 2), (-3, -1)]
show = lambda a, z: f'$f(x) = {"" if a == 1 else ("-" if a == -1 else f"{a} \\cdot ")}x^{{{z}}}$'
V = []
for a, z in CAND:
    y2 = a * Fr(2) ** z
    sym = 'Der Graph ist symmetrisch bezüglich der senkrechten Achse.' if z % 2 == 0 else 'Der Graph ist punktsymmetrisch bezüglich des Koordinatenursprungs.'
    pole = ' Die Funktion ist an der Stelle $0$ nicht definiert.' if z < 0 else ''
    for _ in range(2):
        wr = [show(b, w) for b, w in CAND if (b, w) != (a, z)]
        wr = [x for x in wr if x != show(a, z)]
        near = [show(a, -z), show(-a, z), show(a, z - 1 if z - 1 != 0 else z + 2), show(a * 2 if abs(a) < 3 else 1, z)]
        o = four(show(a, z), near + R.sample(wr, 2))
        V.append(dict(y1=a, y2=fr(y2), extra=sym + pole if R.random() < 0.6 else '', **o))
T.write(V)

skip(P + '10', 'dublette', 'am-ahs1-polynomfunktionen-grad-3-und-4-existenzaussagen')

# ---------------------------------------------------------------- 11 Exponentialfunktion
T = Alt(P + '11', 'exponentialfunktion-aus-zwei-punkten-bestimmen', 'Exponentialfunktion', ['typ 1', 'exponentialfunktion', 'funktionsgleichung', 'wachstumsfaktor'], grade=10, diff=2)
T.mc('a1', 'FA 5.1', 'Der Graph einer Exponentialfunktion $f$ mit $f(x) = a \\cdot b^x$ mit $a, b \\in \\mathbb{R}^+$ verläuft durch die Punkte $P = (0 \\mid [[o.y0]])$ und $Q = ([[o.x1]] \\mid [[o.y1]])$.\n\nKreuzen Sie die zutreffende Funktionsgleichung an.',
     'Aus $f(0) = a$ folgt $a$. Dann gilt $b^{[[o.x1]]} = \\frac{f([[o.x1]])}{f(0)}$.', '[[o.a1A]]')
V = []
for a, b, x1 in grid([25, 40, 12, 80, 5, 200, 64], [Fr(4, 5), Fr(3, 2), Fr(1, 2), Fr(6, 5), Fr(9, 10), 2, Fr(3, 4)], [1, 1, 2]):
    y1 = a * b ** x1
    if y1.denominator != 1 if isinstance(y1, Fr) else False:
        continue
    g = lambda A, B: f'$f(x) = {fr(A)} \\cdot {dm(float(B))}^x$'
    wr = [(y1, Fr(a) / y1 if x1 == 1 else (Fr(a) / y1)), (a, Fr(y1) / a), (a, 1 + (Fr(y1) - a) / a / x1 if x1 > 1 else b + Fr(1, 10)), (y1, b), (a, Fr(y1 - a, 1) if abs(y1 - a) < 10 and y1 != a else 1 / b)]
    o = four(g(a, b), [g(A, B) for A, B in wr if B > 0 and (A, B) != (a, b) and Fr(B * 1000).denominator == 1])
    if o:
        V.append(dict(y0=a, x1=x1, y1=fr(y1), **o))
T.write(V)

# ---------------------------------------------------------------- 12 Sinusfunktion
T = Alt(P + '12', 'sinusfunktionen-amplitude-periode-zuordnen', 'Sinusfunktion', ['typ 1', 'sinusfunktion', 'amplitude', 'periode', 'zuordnen'], grade=11, diff=2)
T.match('a1', 'FA 6.3', 'Gegeben sind Beschreibungen der Graphen von vier Funktionen der Form $f(x) = a \\cdot \\sin(b \\cdot x)$ mit $a, b \\in \\mathbb{R}^+$ sowie sechs Funktionsterme.\n\nOrdnen Sie jeder Beschreibung den dazugehörigen Funktionsterm (aus A bis F) zu.',
        'Bei $f(x) = a \\cdot \\sin(b \\cdot x)$ ist $a$ der größte Funktionswert und $\\frac{2\\pi}{b}$ die kleinste Periode; benachbarte Nullstellen haben den Abstand $\\frac{\\pi}{b}$.', '1 – [[o.a1r1]], 2 – [[o.a1r2]], 3 – [[o.a1r3]], 4 – [[o.a1r4]]')
FS = [(Fr(1), Fr(1)), (Fr(3, 2), Fr(1)), (Fr(1), Fr(1, 2)), (Fr(3, 2), Fr(2)), (Fr(2), Fr(1, 2)), (Fr(2), Fr(3)), (Fr(1), Fr(2)), (Fr(1, 2), Fr(1)), (Fr(2), Fr(1)), (Fr(3), Fr(1, 2)), (Fr(1, 2), Fr(3))]


def term(a, b):
    A = '' if a == 1 else f'{dm(float(a))} \\cdot '
    B = 'x' if b == 1 else f'{dm(float(b))} \\cdot x'
    return f'${A}\\sin({B})$'


def pis(q):
    q = Fr(q)
    if q == 1:
        return '\\pi'
    if q.denominator == 1:
        return f'{q.numerator}\\pi'
    return f'\\frac{{{"" if q.numerator == 1 else q.numerator}\\pi}}{{{q.denominator}}}'


def desc(a, b):
    if R.random() < 0.5:
        return f'größter Funktionswert ${dm(float(a))}$, kleinste Periode ${pis(2 / b)}$'
    return f'Wertemenge $\\lbrack {dm(float(-a))}; {dm(float(a))} \\rbrack$, benachbarte Nullstellen im Abstand ${pis(1 / b)}$'


V = []
for _ in range(40):
    s = R.sample(FS, 6)
    d = {}
    for i, (a, b) in enumerate(s[:4]):
        d[f'a1l{i + 1}'] = desc(a, b)
        d[f'a1r{i + 1}'] = term(a, b)
    d['a1r5'], d['a1r6'] = term(*s[4]), term(*s[5])
    V.append(d)
T.write(V)

# ---------------------------------------------------------------- 13 Differenzen- und Differenzialquotient
T = Alt(P + '13', 'quadratische-funktion-sekante-tangente-aussagen', 'Differenzen- und Differenzialquotient', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'quadratische funktion'], grade=11, diff=3)
T.mc2('a1', 'AN 1.3', 'Gegeben ist eine Polynomfunktion $f$ zweiten Grades, deren Graph nach [[o.dir]] geöffnet ist. Die Stellen $x_0 = 0$ und $x_3 > 0$ sind die Nullstellen von $f$, $x_1$ ist die lokale Extremstelle von $f$. Die Tangente an den Graphen von $f$ im Punkt $(x_2 \\mid f(x_2))$ ist parallel zur Sekante durch die Punkte $(x_1 \\mid f(x_1))$ und $(x_3 \\mid f(x_3))$.\n\nKreuzen Sie die beiden für $f$ zutreffenden Aussagen an.',
      'Der Graph ist symmetrisch zur senkrechten Geraden durch die Extremstelle. Parallele Geraden haben dieselbe Steigung; die Steigung der Sekante ist ein Differenzenquotient.', SOL2)
V = []
for dir_ in ['oben', 'unten']:
    up = dir_ == 'oben'
    st = [("$f'(x_1) = 0$", True), ("$\\frac{f(x_3) - f(x_1)}{x_3 - x_1} = f'(x_2)$", True), ("$f'(x_0) = -f'(x_3)$", True), ('$x_2 = \\frac{x_1 + x_3}{2}$', True), ('$x_1 = \\frac{x_3}{2}$', True),
          ("$f'(x_0) = f'(x_3)$", False), ("$f'(x_0) = 0$", False), ("$f'(x_2) = 0$", False), ('$x_2 = x_1$', False),
          ("$\\frac{f(x_1) - f(x_3)}{x_1 - x_3} > 0$", up), ("$f'(x_2) > 0$", up), ("$f'(x_0) > 0$", not up), ('$f(x_1) > 0$', not up), ("$f'(x_3) > 0$", up)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    V += [dict(dir=dir_, **x) for x in pick(tr, fa, 14)]
T.write(V)

# ---------------------------------------------------------------- 14 Ableitung einer Winkelfunktion
T = Alt(P + '14', 'ableitung-summe-sinus-cosinus-kettenregel', 'Ableitung einer Winkelfunktion', ['typ 1', 'ableitung', 'winkelfunktionen', 'ableitungsregeln'], grade=11, diff=2)
T.mc('a1', 'AN 2.1', 'Eine Gleichung einer Funktion $f$ lautet $f(x) = [[o.f]]$.\n\nKreuzen Sie die Gleichung der Ableitungsfunktion $f\'$ an.',
     'Es gilt $\\sin\'(x) = \\cos(x)$ und $\\cos\'(x) = -\\sin(x)$. Bei $\\sin(k \\cdot x)$ bzw. $\\cos(k \\cdot x)$ kommt nach der Kettenregel der Faktor $k$ hinzu.', '[[o.a1A]]')


def tm(c, fn, k, first):
    if c == 0:
        return ''
    arg = 'x' if k == 1 else f'{k} \\cdot x'
    cs = '' if abs(c) == 1 else f'{abs(c)} \\cdot '
    sgn = ('-' if c < 0 else '') if first else (' - ' if c < 0 else ' + ')
    return f'{sgn}{cs}\\{fn}({arg})'


V = []
for a, b, c, d in grid([5, 2, 3, -4, 1], [1, 2], [1, 2, -3, 4], [3, 2, 1, 5]):
    f = tm(a, 'cos', b, True) + tm(c, 'sin', d, False)
    ok = tm(-a * b, 'sin', b, True) + tm(c * d, 'cos', d, False)
    w1 = tm(a * b, 'sin', b, True) + tm(c * d, 'cos', d, False)
    w2 = tm(-a, 'sin', b, True) + tm(c, 'cos', d, False)
    w3 = tm(-a * b, 'sin', b, True) + tm(-c * d, 'cos', d, False)
    w4 = tm(-a, 'sin', b, True) + tm(c * d, 'cos', d, False)
    w5 = tm(-a * b, 'sin', b, True) + tm(c, 'cos', d, False)
    o = four(f"$f'(x) = {ok}$", [f"$f'(x) = {w}$" for w in (w1, w2, w3, w4, w5)])
    if o:
        V.append(dict(f=f, **o))
T.write(V)

# ---------------------------------------------------------------- 15 Stammfunktion einer konstanten Funktion
T = Alt(P + '15', 'stammfunktion-konstante-funktion-durch-punkt', 'Stammfunktion einer konstanten Funktion', ['typ 1', 'stammfunktion', 'lineare funktion', 'integrationskonstante'], grade=12, diff=1)
T.mc('a1', 'AN 4.2', 'Gegeben ist die konstante Funktion $f$ mit $f(x) = [[o.c]]$. Der Graph einer Stammfunktion $F$ von $f$ verläuft durch den Punkt $P = ([[o.p]] \\mid [[o.q]])$.\n\nKreuzen Sie die Funktionsgleichung von $F$ an.',
     'Jede Stammfunktion einer konstanten Funktion $f(x) = c$ hat die Form $F(x) = c \\cdot x + C$. Bestimmen Sie $C$ aus $F([[o.p]]) = [[o.q]]$.', '[[o.a1A]]')
V = []
lf = lambda k, d: f'$F(x) = {"" if k == 1 else ("-" if k == -1 else f"{fr(k)} \\cdot ")}x' + ('' if d == 0 else (f' + {fr(d)}' if d > 0 else f' - {fr(-d)}')) + '$' if k != 0 else f'$F(x) = {fr(d)}$'
for c, p, q in grid([2, -1, 3, Fr(1, 2), -2, 4], [1, 2, -1, 3], [1, 0, 5, -2]):
    ok = lf(c, q - c * p)
    wr = [lf(c, q), lf(c, q + c * p), lf(q, c), lf(0, c) if c else lf(1, 0), lf(c, p - c * q), lf(-c, q + c * p)]
    o = four(ok, wr)
    if o:
        V.append(dict(c=fr(c), p=p, q=q, **o))
T.write(V)

skip(P + '16', 'im-srdp-pool', 'srdp-an-graph-einer-ableitungsfunktion-aussagen-ueber-f')
skip(P + '17', 'im-srdp-pool', 'srdp-an-integrationsregeln-gleichungen')
skip(P + '18', 'dublette', 'am-ahs1-durchflussgeschwindigkeit-integral-ausdruecke-deuten')
skip(P + '19', 'grafikgebunden', 'Aussagen über eine reale Datentabelle der Statistik Austria (Agrarstruktur)')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-datenliste-verschiebung-kennzahlen')
skip(P + '21', 'dublette', 'am-ahs1-grundraum-und-ereignisse-als-mengen-angeben')

# ---------------------------------------------------------------- 22 Augensumme beim Würfeln
T = Alt(P + '22', 'zwei-wuerfel-ereigniswahrscheinlichkeit-berechnen', 'Augensumme beim Würfeln', ['typ 1', 'wahrscheinlichkeit', 'laplace', 'würfel'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', 'Zwei unterscheidbare, faire Würfel mit den Augenzahlen $1$ bis $6$ werden gleichzeitig geworfen. Das Ereignis, dass [[o.ev]], wird mit $E$ bezeichnet.\n\nKreuzen Sie die Wahrscheinlichkeit des Ereignisses $E$ an.',
     'Es gibt $36$ gleich wahrscheinliche Paare. Zählen Sie die Paare, für die das Ereignis eintritt.', '[[o.cnt]] günstige von $36$ Ausgängen, also [[o.a1A]]')
EVS = []
for k in [3, 4, 5, 6, 7]:
    EVS.append((f'die Augensumme durch ${k}$ teilbar ist', lambda i, j, k=k: (i + j) % k == 0))
for m in [9, 10, 8, 11]:
    EVS.append((f'die Augensumme mindestens ${m}$ beträgt', lambda i, j, m=m: i + j >= m))
EVS += [('die Augensumme eine Primzahl ist', lambda i, j: i + j in (2, 3, 5, 7, 11)), ('das Produkt der Augenzahlen gerade ist', lambda i, j: (i * j) % 2 == 0),
        ('beide Augenzahlen gleich sind', lambda i, j: i == j), ('die beiden Augenzahlen sich um genau $2$ unterscheiden', lambda i, j: abs(i - j) == 2),
        ('das Produkt der Augenzahlen durch $3$ teilbar ist', lambda i, j: (i * j) % 3 == 0), ('die Augensumme höchstens $4$ beträgt', lambda i, j: i + j <= 4),
        ('mindestens eine Sechs geworfen wird', lambda i, j: 6 in (i, j)), ('die Augensumme ungerade ist', lambda i, j: (i + j) % 2 == 1)]
V = []
for ev, fn in EVS:
    c = sum(1 for i in range(1, 7) for j in range(1, 7) if fn(i, j))
    ok = Fr(c, 36)
    for _ in range(2):
        cands = [Fr(c, 21), Fr(c - 1, 36) if c > 1 else Fr(c + 2, 36), Fr(c + 1, 36), Fr(c, 12), Fr(c, 6) if c < 6 else Fr(c - 2, 36), Fr(c // 2, 36) if c > 1 else Fr(3, 36)]
        o = four(f'$P(E) = {fr(ok)}$', [f'$P(E) = {fr(x)}$' for x in cands if 0 < x < 1 and x != ok])
        if o:
            V.append(dict(ev=ev, cnt=f'${c}$', **o))
T.write(V)

skip(P + '23', 'dublette', 'am-ahs1-gluecksspiel-einsatz-aus-erwartungswert')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-ueberraschungseier-mindestens-eine-figur')
