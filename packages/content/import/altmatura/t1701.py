"""Altmatura AHS, Haupttermin 2017 (Mai 2017) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(17011)
P = 'ahs-2017-PT1-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'
v3 = lambda v: f'\\begin{{pmatrix}} {v[0]} \\\\ {v[1]} \\\\ {v[2]} \\end{{pmatrix}}'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- 01 Ganze Zahlen
T = Alt(P + '01', 'ausdruecke-mit-ganzer-zahl-stets-ganzzahlig', 'Ganze Zahlen', ['typ 1', 'zahlenmengen', 'ganze zahlen', 'potenzen'], grade=9, diff=1)
T.mc2('a1', 'AG 1.1', 'Es sei $a$ eine [[o.desc]].\n\nKreuzen Sie die beiden Ausdrücke an, die für jedes solche $a$ stets eine [[o.tgt]] ergeben.',
      'Setzen Sie verschiedene Werte für $a$ ein, z. B. $a = [[o.ex]]$, und suchen Sie nach Gegenbeispielen.', SOL2)
EX = [('a^{-1}', lambda a: Fr(1, a)), ('a^2', lambda a: Fr(a * a)), ('\\sqrt{a}', lambda a: Fr(math.isqrt(a)) if a >= 0 and math.isqrt(a) ** 2 == a else None),
      ('3 \\cdot a', lambda a: Fr(3 * a)), ('\\frac{a}{3}', lambda a: Fr(a, 3)), ('(-a)^3', lambda a: Fr(-a) ** 3), ('\\frac{a^2}{a}', lambda a: Fr(a)), ('\\frac{1}{a^2}', lambda a: Fr(1, a * a)),
      ('a - 7', lambda a: Fr(a - 7)), ('2^a', lambda a: Fr(2) ** a), ('2^{-a}', lambda a: Fr(2) ** (-a)), ('\\frac{a + 1}{2}', lambda a: Fr(a + 1, 2)), ('a^2 + a', lambda a: Fr(a * a + a))]
V = []
for desc, dom, tgt, test in [('positive ganze Zahl ($a \\in \\mathbb{Z}^+$)', range(1, 30), 'ganze Zahl', lambda v: v is not None and v.denominator == 1),
                             ('negative ganze Zahl ($a \\in \\mathbb{Z}^-$)', range(-29, 0), 'ganze Zahl', lambda v: v is not None and v.denominator == 1),
                             ('positive ganze Zahl ($a \\in \\mathbb{Z}^+$)', range(1, 30), 'natürliche Zahl', lambda v: v is not None and v.denominator == 1 and v >= 0),
                             ('negative ganze Zahl ($a \\in \\mathbb{Z}^-$)', range(-29, 0), 'natürliche Zahl', lambda v: v is not None and v.denominator == 1 and v >= 0)]:
    tr, fa = [], []
    for e, f in EX:
        (tr if all(test(f(a)) for a in dom) else fa).append(f'${e}$')
    V += [dict(desc=desc, tgt=tgt, ex=list(dom)[1], **d) for d in pick(tr, fa, 12)]
T.write(V)

# ---------------------------------------------------------------- 02 Kapital
T = Alt(P + '02', 'zinseszins-term-deuten', 'Kapital', ['typ 1', 'terme', 'zinseszins', 'deutung'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Ein Kapital $K$ wird $[[o.n]]$ Jahre lang mit einem jährlichen Zinssatz von $[[o.i]]\\,\\%$ verzinst (Zinseszinsen).\n\nKreuzen Sie die zutreffende Bedeutung des Terms $[[o.term]]$ an.',
     'Der Faktor $[[o.q]]$ beschreibt die Verzinsung in einem Jahr; Potenzen davon beschreiben mehrere Jahre.', '[[o.a1A]]')
V = []
for n, i, kind in grid([3, 4, 5, 6, 8, 10], [Fr(12, 10), Fr(15, 10), Fr(2), Fr(25, 10), Fr(3), Fr(8, 10)], ['zins', 'end', 'zins1', 'rel']):
    q = dm(float(1 + i / 100))
    terms = {'zins': f'K \\cdot {q}^{{{n}}} - K', 'end': f'K \\cdot {q}^{{{n}}}', 'zins1': f'K \\cdot {q} - K', 'rel': f'\\frac{{K \\cdot {q}^{{{n}}} - K}}{{K}}'}
    texts = {'zins': f'die gesamten Zinsen (in Euro) nach ${n}$ Jahren', 'end': f'das Kapital (in Euro) nach ${n}$ Jahren', 'zins1': 'die Zinsen (in Euro) im ersten Jahr',
             'rel': f'die relative Zunahme des Kapitals in ${n}$ Jahren', 'x1': f'die Zinsen (in Euro) im ${n}$. Jahr', 'x2': f'die durchschnittlichen Zinsen pro Jahr (in Euro) in ${n}$ Jahren',
             'x3': f'das Kapital (in Euro) vor ${n}$ Jahren'}
    pre = 'Der Term gibt '
    V.append(dict(n=n, i=dm(float(i)), q=q, term=terms[kind], **four(pre + texts[kind] + ' an.', [pre + texts[x] + ' an.' for x in texts if x != kind])))
T.write(V)

skip(P + '03', 'im-srdp-pool', 'srdp-ag-futtermittel-mischung-gleichungen')
skip(P + '04', 'im-srdp-pool', 'srdp-ag-quader-vektor-zwischen-eckpunkten')

# ---------------------------------------------------------------- 05 Parallelität von Geraden
T = Alt(P + '05', 'parallele-geraden-richtungsvektor-ergaenzen-r3', 'Parallelität von Geraden', ['typ 1', 'vektoren', 'parameterdarstellung', 'parallel'], grade=10, diff=1)
T.mc('a1', 'AG 3.4', 'Gegeben sind die Geraden $g\\colon X = [[o.P]] + t \\cdot [[o.u]]$ mit $t \\in \\mathbb{R}$ und $h\\colon X = [[o.Q]] + s \\cdot \\begin{pmatrix} [[o.hx]] \\\\ h_y \\\\ h_z \\end{pmatrix}$ mit $s \\in \\mathbb{R}$.\n\nKreuzen Sie die Werte von $h_y$ und $h_z$ an, für die $h$ parallel zu $g$ ist.',
     'Die Richtungsvektoren müssen Vielfache voneinander sein. Bestimmen Sie den Faktor aus der ersten Koordinate.', 'Der Faktor ist $[[o.k]]$, also [[o.a1A]]')
V = []
for u, k in grid([(1, -3, 2), (2, 1, -4), (-1, 2, 3), (3, -2, 1), (1, 4, -2), (2, -3, 5)], [2, 3, -2, Fr(1, 2), -1, 4]):
    hx = k * u[0]
    if Fr(hx).denominator != 1:
        continue
    ok = (k * u[1], k * u[2])
    wr = [(u[1], u[2]), (-ok[0], ok[1]), (ok[1], ok[0]), (k + u[1], k + u[2]), (ok[0], -ok[1])]
    o = four(f'$h_y = {fr(ok[0])}$, $h_z = {fr(ok[1])}$', [f'$h_y = {fr(w[0])}$, $h_z = {fr(w[1])}$' for w in wr])
    if o:
        V.append(dict(P=v3((1, 0, 2)), Q=v3((3, -1, 4)), u=v3(u), hx=fr(hx), k=fr(k), **o))
T.write(V)

# ---------------------------------------------------------------- 06 Koordinaten eines Punktes
T = Alt(P + '06', 'punkt-polarwinkel-berechnen', 'Koordinaten eines Punktes', ['typ 1', 'trigonometrie', 'polarkoordinaten', 'winkel'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Gegeben ist der Punkt $P = ([[o.x]] \\mid [[o.y]])$. Seine Lage kann auch durch den Abstand $r = \\overline{OP}$ und den Winkel $\\varphi \\in \\lbrack 0°; 360° \\lbrack$ festgelegt werden, den der Strahl $OP$ mit der positiven $x$-Achse (gegen den Uhrzeigersinn gemessen) einschließt.\n\nKreuzen Sie die Größe des Winkels $\\varphi$ an.',
     'Berechnen Sie zuerst den spitzen Winkel $\\alpha$ mit $\\tan(\\alpha) = \\left|\\frac{y}{x}\\right|$ und überlegen Sie, in welchem Quadranten $P$ liegt.', '$\\alpha = \\arctan\\left(\\frac{[[o.ay]]}{[[o.ax]]}\\right) \\approx [[o.al]]°$, also [[o.a1A]]')
V = []
for x, y in grid([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5], [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]):
    if abs(x) == abs(y):
        continue
    al = math.degrees(math.atan(abs(y) / abs(x)))
    phi = math.degrees(math.atan2(y, x)) % 360
    vals = [phi, al, 180 - al, 180 + al, 360 - al, 90 - al, 90 + al]
    vals = list(dict.fromkeys(round(v, 2) for v in vals))
    o = four(f'$\\varphi \\approx {dm(vals[0])}°$', [f'$\\varphi \\approx {dm(v)}°$' for v in vals[1:]])
    if o:
        V.append(dict(x=x, y=y, ax=abs(x), ay=abs(y), al=dm(round(al, 2)), **o))
T.write(V)

skip(P + '07', 'dublette', 'am-ahs1-volumen-zylinder-kegel-radius-hoehe-skalieren-faktor')

# ---------------------------------------------------------------- 08 Krümmungsverhalten einer Polynomfunktion
T = Alt(P + '08', 'polynom-dritten-grades-kruemmungsintervall-aus-extrempunkten', 'Krümmungsverhalten einer Polynomfunktion', ['typ 1', 'polynomfunktion', 'krümmung', 'wendepunkt'], grade=11, diff=2)
T.mc('a1', 'FA 4.3', 'Der Graph einer Polynomfunktion dritten Grades hat im Punkt $T = [[o.T]]$ ein lokales Minimum, im Punkt $H = [[o.H]]$ ein lokales Maximum und im Punkt $W = [[o.W]]$ einen Wendepunkt.\n\nKreuzen Sie das Intervall an, in dem diese Funktion [[o.kr]] ist.',
     'Bei einem lokalen Minimum ist der Graph linksgekrümmt, bei einem lokalen Maximum rechtsgekrümmt. Die Krümmung ändert sich nur an der Wendestelle.', 'Die Wendestelle ist $[[o.w]]$; [[o.why]], also [[o.a1A]]')
pt = lambda a, b: f'({a} \\mid {b})'
V = []
for xt, d, yt, h, kr in grid([-4, -3, -1, 0, 1, 2], [2, -2, 4, -4], [-2, 1, 3], [2, 4], ['links', 'rechts']):
    xh = xt + d; w = Fr(xt + xh, 2)
    if w.denominator != 1:
        continue
    w = int(w)
    left_convex = xt < xh  # Minimum links -> linksgekrümmt links von w
    want_left = (kr == 'links') == left_convex
    ok = f'(-\\infty; {w})' if want_left else f'({w}; \\infty)'
    cands = [f'(-\\infty; {w})', f'({w}; \\infty)', f'({min(xt, xh)}; {max(xt, xh)})', f'(-\\infty; {-w})' if w else '(-\\infty; 1)', f'({-w}; \\infty)' if w else '(1; \\infty)', f'({min(xt, xh)}; \\infty)']
    why = f'das Minimum liegt {"links" if left_convex else "rechts"} von der Wendestelle'
    V.append(dict(T=pt(xt, yt), H=pt(xh, yt + h), W=pt(w, yt + h // 2), w=w, kr=f'{kr}sgekrümmt ({"positiv" if kr == "links" else "negativ"} gekrümmt)'.replace('linkssg', 'linksg').replace('rechtssg', 'rechtsg'),
                  why=why, **four(f'${ok}$', [f'${c}$' for c in cands])))
T.write(V)

skip(P + '09', 'grafikgebunden', 'Zeitintervalle müssen aus den abgebildeten Graphen R und B abgelesen werden')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-lineare-funktionen-parameter-vorzeichen')

# ---------------------------------------------------------------- 11 Negative Funktionswerte
T = Alt(P + '11', 'quadratische-ungleichung-negative-funktionswerte', 'Negative Funktionswerte', ['typ 1', 'quadratische funktion', 'ungleichung', 'nullstellen'], grade=9, diff=2)
T.mc('a1', 'FA 1.7', 'Gegeben ist die reelle Funktion $f$ mit $f(x) = [[o.f]]$.\n\nKreuzen Sie die Menge aller $x \\in \\mathbb{R}$ an, deren Funktionswert $f(x)$ [[o.wt]] ist.',
     'Bestimmen Sie die Nullstellen von $f$ und überlegen Sie, ob die Parabel nach oben oder nach unten offen ist.', 'Nullstellen: $[[o.r1]]$ und $[[o.r2]]$; [[o.why]], also [[o.a1A]]')
V = []
for r1, r2, a, neg in grid(range(-6, 3), range(-2, 7), [1, -1, 2], [True, False]):
    if r2 <= r1:
        continue
    f = poly([a, -a * (r1 + r2), a * r1 * r2])
    inside = (a > 0) == neg
    O, C = '\\rbrack', '\\lbrack'
    i_in = f'$x \\in {O} {r1}; {r2} {C}$'; i_out = f'$x < {r1}$ oder $x > {r2}$'
    ok = i_in if inside else i_out
    wr = [i_out if inside else i_in, f'$x \\in \\lbrack {r1}; {r2} \\rbrack$', f'$x \\in {O} {-r2}; {-r1} {C}$', f'$x < {-r2}$ oder $x > {-r1}$', f'$x \\leq {r1}$ oder $x \\geq {r2}$']
    why = f'die Parabel ist nach {"oben" if a > 0 else "unten"} offen'
    o = four(ok, [w for w in wr if w != ok and not (r1 == -r2)])
    if o:
        V.append(dict(f=f, wt='negativ' if neg else 'positiv', r1=r1, r2=r2, why=why, **o))
T.write(V)

# ---------------------------------------------------------------- 12 Halbwertszeit von Cobalt-60
T = Alt(P + '12', 'halbwertszeit-aus-zerfallskonstante', 'Halbwertszeit von Cobalt-60', ['typ 1', 'exponentialfunktion', 'halbwertszeit', 'logarithmus'], grade=10, diff=1)
T.mc('a1', 'FA 5.5', 'Das Zerfallsgesetz für [[o.iso]] lautet $N(t) = N_0 \\cdot \\mathrm{e}^{-[[o.l]] \\cdot t}$ mit $t$ in [[o.u]]; $N_0$ ist die Menge zum Zeitpunkt $t = 0$.\n\nKreuzen Sie die Halbwertszeit von [[o.iso]] an.',
     'Lösen Sie $\\mathrm{e}^{-[[o.l]] \\cdot t} = \\frac{1}{2}$ nach $t$.', '$t = \\frac{\\ln(2)}{[[o.l]]} \\approx [[o.th]]$, also [[o.a1A]]')
ISO = [('Cobalt-60', 0.13149, 'Jahren', 'Jahre'), ('Iod-131', 0.0862, 'Tagen', 'Tage'), ('Caesium-137', 0.02302, 'Jahren', 'Jahre'), ('Strontium-90', 0.02408, 'Jahren', 'Jahre'),
       ('Radon-222', 0.1813, 'Tagen', 'Tage'), ('Technetium-99m', 0.1155, 'Stunden', 'h'), ('Phosphor-32', 0.04847, 'Tagen', 'Tage'), ('Kohlenstoff-14', 0.000121, 'Jahren', 'Jahre')]
V = []
for (iso, l, u, ud), rep in grid(ISO, range(4)):
    th = math.log(2) / l
    vals = [th, 1 / l, 0.5 / l, math.log(2) * l, math.log(0.5) / l * -1 / 2, 2 / l]
    vals = [round(v, 2) if v > 1 else round(v, 4) for v in vals]
    o = four(f'$\\approx {eu(vals[0], 2) if vals[0] >= 1000 else dm(vals[0])}$ {ud}', [f'$\\approx {eu(v, 2) if v >= 1000 else dm(v)}$ {ud}' for v in vals[1:]])
    if o:
        V.append(dict(iso=iso, l=dm(l), u=u, th=dm(round(th, 2)), **o))
T.write(V)

# ---------------------------------------------------------------- 13 Leistungsverbesserung
T = Alt(P + '13', 'absolute-relative-aenderung-personen-vergleichen', 'Leistungsverbesserung', ['typ 1', 'änderungsmaße', 'relative änderung', 'absolute änderung'], grade=10, diff=2)
T.mc('a1', 'AN 1.1', 'Drei Personen A, B und C absolvieren vor und nach einem Spezialtraining denselben Test:\n\n| | Person A | Person B | Person C |\n|---|---|---|---|\n| Punkte vorher | $[[o.a0]]$ | $[[o.b0]]$ | $[[o.c0]]$ |\n| Punkte nachher | $[[o.a1]]$ | $[[o.b1]]$ | $[[o.c1]]$ |\n\nGesucht sind zwei Personen: Bei der ersten Person ist die absolute Änderung der Punktezahl größer als bei der zweiten, bei der zweiten Person ist die relative Änderung größer als bei der ersten.\n\nKreuzen Sie die zutreffende Auswahl an.',
     'Berechnen Sie für jede Person die absolute Änderung (nachher minus vorher) und die relative Änderung (absolute Änderung durch vorher).', 'Absolute Änderungen: [[o.abs]]; relative Änderungen: [[o.rel]]. Also [[o.a1A]]')
V = []
for _ in range(3000):
    pre = [R.randint(4, 30) for _ in range(3)]; post = [p + R.randint(1, 20) for p in pre]
    ab = [b - a for a, b in zip(pre, post)]; rl = [Fr(b - a, a) for a, b in zip(pre, post)]
    if len(set(ab)) < 3 or len(set(rl)) < 3:
        continue
    pairs = [(i, j) for i in range(3) for j in range(3) if i != j and ab[i] > ab[j] and rl[j] > rl[i]]
    if len(pairs) != 1:
        continue
    i, j = pairs[0]; L = 'ABC'
    lab = lambda x, y: f'erste Person: {L[x]}, zweite Person: {L[y]}'
    wr = [lab(x, y) for x in range(3) for y in range(3) if x != y and (x, y) != (i, j)]
    V.append(dict(a0=pre[0], b0=pre[1], c0=pre[2], a1=post[0], b1=post[1], c1=post[2], abs=', '.join(f'{L[k]}: ${ab[k]}$' for k in range(3)),
                  rel=', '.join(f'{L[k]}: $\\approx {dm(round(float(rl[k]), 3))}$' for k in range(3)), **four(lab(i, j), wr)))
    if len(V) >= 40:
        break
T.write(V)

# ---------------------------------------------------------------- 14 Finanzschulden
T = Alt(P + '14', 'differenzenquotient-zehn-jahre-deuten', 'Finanzschulden', ['typ 1', 'änderungsmaße', 'differenzenquotient', 'deutung'], grade=10, diff=1)
T.mc('a1', 'AN 1.3', '[[o.what]] [[o.verb]] im Zeitraum $[[o.y0]]$ bis $[[o.y1]]$ zugenommen. Im Jahr $[[o.y0]]$ betrug der Wert $W_0$, im Jahr $[[o.y1]]$ betrug er $W_1$ (jeweils in [[o.U]]).\n\nKreuzen Sie die zutreffende Interpretation des Ausdrucks $[[o.ex]]$ an.',
     'Unterscheiden Sie: Differenz (absolute Änderung), Differenz durch Zeitspanne (mittlere jährliche Änderung), Differenz durch Ausgangswert (relative Änderung).', '[[o.a1A]]')
CT = [('Die Finanzschulden eines Landes', 'haben', 'Milliarden Euro'), ('Die Einwohnerzahl einer Stadt', 'hat', 'Personen'), ('Der Jahresumsatz eines Unternehmens', 'hat', 'Millionen Euro'), ('Die Anzahl der Nächtigungen in einer Region', 'hat', 'Nächtigungen')]
V = []
for (what, verb, U), y0, n, kind in grid(CT, [2000, 2004, 2010], [5, 8, 10], ['mean', 'abs', 'rel']):
    ex = {'mean': f'\\frac{{W_1 - W_0}}{{{n}}}', 'abs': 'W_1 - W_0', 'rel': '\\frac{W_1 - W_0}{W_0}'}[kind]
    T_ = {'mean': f'die durchschnittliche jährliche Zunahme (in {U} pro Jahr) im Zeitraum $[{y0}; {y0 + n}]$', 'abs': f'die gesamte Zunahme (in {U}) im Zeitraum $[{y0}; {y0 + n}]$',
          'rel': f'die relative (prozentuelle) Zunahme im Zeitraum $[{y0}; {y0 + n}]$', 'x1': f'die momentane Änderungsrate im Jahr ${y0 + n}$', 'x2': f'den durchschnittlichen Wert (in {U}) im Zeitraum $[{y0}; {y0 + n}]$',
          'x3': f'die jährliche prozentuelle Zunahme im Zeitraum $[{y0}; {y0 + n}]$'}
    pre = 'Der Ausdruck beschreibt '
    V.append(dict(what=what, verb=verb, U=U, y0=y0, y1=y0 + n, ex=ex, **four(pre + T_[kind] + '.', [pre + T_[x] + '.' for x in T_ if x != kind])))
T.write(V)

# ---------------------------------------------------------------- 15 Differenzengleichung
T = Alt(P + '15', 'differenzengleichung-parameter-aus-tabelle', 'Differenzengleichung', ['typ 1', 'differenzengleichung', 'parameter', 'tabelle'], grade=10, diff=2)
T.mc('a1', 'FA 5.4', 'Die nachstehende Tabelle enthält Werte einer Größe zum Zeitpunkt $n$ ($n \\in \\mathbb{N}$):\n\n| $n$ | $0$ | $1$ | $2$ | $3$ |\n|---|---|---|---|---|\n| $x_n$ | [[o.xs]] |\n\nDie Entwicklung kann durch eine Differenzengleichung der Form $x_{n+1} = a \\cdot x_n + b$ beschrieben werden.\n\nKreuzen Sie die zutreffenden Werte von $a$ und $b$ an.',
     'Stellen Sie mit zwei aufeinanderfolgenden Übergängen ein Gleichungssystem für $a$ und $b$ auf.', '$[[o.x1]] = a \\cdot [[o.x0]] + b$ und $[[o.x2]] = a \\cdot [[o.x1]] + b$ liefern [[o.a1A]]')
V = []
for a, b, x0 in grid([2, 3, Fr(1, 2), -1, Fr(3, 2), 1], [1, -2, 3, 4, -5, 6], [1, 2, 4, 6, 10]):
    xs = [Fr(x0)]
    for _ in range(3):
        xs.append(a * xs[-1] + b)
    if any(x.denominator != 1 for x in xs) or len(set(xs)) < 4:
        continue
    wr = [(b, a), (a, -b), (1, xs[1] - xs[0]), (xs[1] / xs[0] if xs[0] else 2, 0), (a + 1, b - x0)]
    o = four(f'$a = {fr(a)}$, $b = {fr(b)}$', [f'$a = {fr(w[0])}$, $b = {fr(w[1])}$' for w in wr])
    if o:
        V.append(dict(xs=' | '.join(f'${fr(x)}$' for x in xs), x0=fr(xs[0]), x1=fr(xs[1]) if xs[1] >= 0 else f'({fr(xs[1])})', x2=fr(xs[2]), **o))
T.write(V)

# ---------------------------------------------------------------- 16 Tiefe eines Gerinnes
T = Alt(P + '16', 'momentane-aenderungsrate-polynom-ableiten-kontext', 'Tiefe eines Gerinnes', ['typ 1', 'ableitung', 'momentane änderungsrate', 'polynomfunktion'], grade=11, diff=1)
T.mc('a1', 'AN 2.1', 'Die Funktion $f$ beschreibt [[o.what]] in Abhängigkeit von der Zeit $t$ mit $f(t) = [[o.f]]$ für $t \\in \\lbrack 0; [[o.T]] \\rbrack$ ($f(t)$ in [[o.U]], $t$ in [[o.tu]]).\n\nKreuzen Sie die Gleichung der Funktion $g$ an, die die momentane Änderungsrate von $f$ in Abhängigkeit von $t$ beschreibt.',
     'Die momentane Änderungsrate ist die erste Ableitung.', '[[o.a1A]]')
V = []
for c3, c2, c1, c0, (what, U, tu) in grid([1, 2, -1], [6, 3, -4, 9, 0], [12, 5, -2, 8], [8, 2, 10], [('die Wassertiefe eines Gerinnes', 'dm', 'Tagen'), ('die Höhe eines Ballons', 'm', 'Minuten'), ('die Temperatur einer Flüssigkeit', '°C', 'Minuten')]):
    f = poly([c3, c2, c1, c0]); ok = poly([3 * c3, 2 * c2, c1])
    wr = [poly([c3, c2, c1]), poly([3 * c3, 2 * c2, c1, c0]), poly([3 * c3, c2, c1]), poly([6 * c3, 2 * c2]), poly([3 * c3, 2 * c2, c1 + c0])]
    o = four(f'$g(t) = {ok}$', [f'$g(t) = {w}$' for w in wr])
    if o:
        V.append(dict(what=what, U=U, tu=tu, T=2, f=f.replace('x', 't'), **{k: v.replace('x', 't') for k, v in o.items()}))
T.write(V)

skip(P + '17', 'grafikgebunden', 'Skizze des Ableitungsgraphen zu einem nur grafisch gegebenen Polynom')
skip(P + '18', 'dublette', 'am-ahs1-aenderungsrate-volumen-tabelle-aussagen')
skip(P + '19', 'grafikgebunden', 'Aussagen über ein Diagramm mit realen Daten (Wanderungsbilanz 1961–2012)')
skip(P + '20', 'dublette', 'am-ahs1-hoechstens-n-versuche-mindestens-ein-erfolg')

# ---------------------------------------------------------------- 21 Jugendgruppe
T = Alt(P + '21', 'binomialkoeffizient-bedeutung-und-wert', 'Jugendgruppe', ['typ 1', 'kombinatorik', 'binomialkoeffizient'], grade=11, diff=1)
T.gap('a1', 'WS 3.2', 'Eine [[o.grp]] besteht aus $[[o.n]]$ [[o.who]].\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\nDer Binomialkoeffizient $\\binom{[[o.n]]}{[[o.k]]}$ gibt an, **(1)**; sein Wert beträgt **(2)**.',
      '$\\binom{n}{k}$ zählt die Auswahlen von $k$ aus $n$ ohne Beachtung der Reihenfolge.', '[[o.a1g1a]], [[o.a1g2a]]')
V = []
for (grp, who, team, gen), n, k in grid([('Jugendgruppe', 'Jugendlichen', 'Team', 'Jugendlichen'), ('Schulklasse', 'Schülerinnen und Schülern', 'Gruppe', 'Schülerinnen und Schüler'), ('Sportverein', 'Mitgliedern', 'Mannschaft', 'Mitglieder')], [12, 15, 18, 20, 21, 25], [2, 3, 4]):
    c = math.comb(n, k)
    g1 = [f'wie viele verschiedene Möglichkeiten es gibt, aus den ${n}$ {who} ${k}$ Personen für eine {team} auszuwählen',
          f'wie viele der ${n}$ {gen} in einer {team} sind, wenn man ${k}$ gleich große Gruppen bildet',
          f'auf wie viele Arten ${k}$ unterschiedliche Aufgaben auf ${k}$ Mitglieder verteilt werden können, wobei die Reihenfolge zählt']
    g2 = [f'${eu(c, 0)}$', f'${eu(math.perm(n, k), 0)}$', f'${eu(n * k, 0)}$' if n * k != c else f'${eu(c * 2, 0)}$']
    V.append(dict(grp=grp, who=who, n=n, k=k, a1g1a=g1[0],
                  a1g1b=g1[1], a1g1c=g1[2], a1g2a=g2[0], a1g2b=g2[1], a1g2c=g2[2]))
T.write(V)

# ---------------------------------------------------------------- 22 Aussagen zu einer Zufallsvariablen
T = Alt(P + '22', 'symmetrische-verteilung-drei-werte-aussagen', 'Aussagen zu einer Zufallsvariablen', ['typ 1', 'zufallsvariable', 'erwartungswert', 'wahrscheinlichkeitsverteilung'], grade=11, diff=2)
T.mc2('a1', 'WS 3.1', 'Die Zufallsvariable $X$ kann nur die Werte $[[o.x1]]$, $[[o.x2]]$ und $[[o.x3]]$ annehmen. Für die Wahrscheinlichkeitsverteilung gilt mit positiven reellen Zahlen $a$ und $b$:\n\n| $k$ | $[[o.x1]]$ | $[[o.x2]]$ | $[[o.x3]]$ |\n|---|---|---|---|\n| $P(X = k)$ | $a$ | $b$ | $a$ |\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Die Verteilung ist symmetrisch um den mittleren Wert; die Summe aller Wahrscheinlichkeiten ist $1$.', SOL2)
V = []
for m, d in grid([10, 20, 30, 50, 100, 5], [5, 10, 20, 2]):
    if m - d <= 0:
        continue
    x1, x2, x3 = m - d, m, m + d
    st = [(f'Der Erwartungswert von $X$ ist ${x2}$.', True), (f'Die Standardabweichung von $X$ ist ${x2}$.', False), ('$a + b = 1$', False), ('$2 \\cdot a + b = 1$', True),
          (f'$P({x1} \\leq X \\leq {x3}) = 1$', True), (f'$P(X \\leq {x1}) = P(X \\geq {x1})$', False), (f'$P(X < {x2}) = P(X > {x2})$', True),
          (f'Der Erwartungswert von $X$ ist ${x3}$.', False), (f'$P(X = {x2}) = 1 - a$', False)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    V += [dict(x1=x1, x2=x2, x3=x3, **dd) for dd in pick(tr, fa, 3)]
T.write(V)

skip(P + '23', 'grafikgebunden', 'Fläche unter der Dichtefunktion nur aus der Abbildung erkennbar')

# ---------------------------------------------------------------- 24 Wahlprognose
T = Alt(P + '24', 'konfidenzintervall-wahlprognose-aussagen', 'Wahlprognose', ['typ 1', 'konfidenzintervall', 'interpretation', 'schätzen'], grade=12, diff=2)
T.mc2('a1', 'WS 4.1', 'Um den Stimmenanteil einer Partei A in der Grundgesamtheit zu schätzen, wird eine zufällig ausgewählte Personengruppe befragt. Die Umfrage ergibt für den Stimmenanteil ein $[[o.g]]$-%-Konfidenzintervall von $\\lbrack [[o.lo]]\\,\\%; [[o.hi]]\\,\\% \\rbrack$.\n\nKreuzen Sie die beiden Aussagen an, die in diesem Zusammenhang auf jeden Fall korrekt sind.',
      'Ein Konfidenzintervall ist eine Aussage über das Verfahren: Bei vielen Wiederholungen überdecken etwa $[[o.g]]\\,\\%$ der Intervalle den wahren Anteil.', SOL2)
V = []
for g, mid, w in grid([90, 95, 99], [11, 18, 25, 32, 40, 8], [Fr(12, 10), Fr(2), Fr(3), Fr(25, 10)]):
    lo, hi = dm(float(mid - w)), dm(float(mid + w))
    gl = {90: 80, 95: 90, 99: 95}[g]; gh = {90: 95, 95: 99, 99: 99.9}[g]
    st = [(f'Ein anhand derselben Daten ermitteltes ${dm(gl)}$-%-Konfidenzintervall hätte eine geringere Breite.', True),
          (f'Ein anhand derselben Daten ermitteltes ${dm(gh)}$-%-Konfidenzintervall hätte eine geringere Breite.', False),
          (f'Bei gleichem Anteil in der Stichprobe würde eine Vergrößerung der Stichprobe zu einem schmäleren ${g}$-%-Konfidenzintervall führen.', True),
          (f'Der relative Anteil der Partei-A-Wähler/innen in der Stichprobe beträgt ${dm(mid)}\\,\\%$.', True),
          (f'Die Wahrscheinlichkeit, dass eine zufällig ausgewählte wahlberechtigte Person die Partei A wählt, liegt sicher zwischen ${lo}\\,\\%$ und ${hi}\\,\\%$.', False),
          (f'${g}$ von $100$ Personen geben an, die Partei A mit einer Wahrscheinlichkeit von ${dm(mid)}\\,\\%$ zu wählen.', False),
          (f'Die Wahrscheinlichkeit, dass die Partei A einen Stimmenanteil von mehr als ${hi}\\,\\%$ erhält, beträgt ${dm(100 - g)}\\,\\%$.', False),
          (f'Bei gleichem Anteil in der Stichprobe würde eine Vergrößerung der Stichprobe zu einem breiteren ${g}$-%-Konfidenzintervall führen.', False)]
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    V += [dict(g=g, lo=lo, hi=hi, **dd) for dd in pick(tr, fa, 1)]
T.write(V)
