"""Altmatura AHS, Haupttermin 2026 – Teil 1 (Aufgaben 1–24).
Offene Antworten und Zeichenaufgaben werden als Auswahlformate umgesetzt; Aufgaben, die (fast) wortgleich
schon über den SRDP-Import vorhanden sind, werden als im-srdp-pool markiert."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, roots, r0, r1, r2, r3, r4

seed(26011)
P = 'ahs-2026-PT1-1-'


def frac(q):
    q = Fr(q).limit_denominator(100000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


# ---------------------------------------------------------------- 01 Zahlen und deren Eigenschaften
T = Alt(P + '01', 'zahlen-eigenschaften-wurzeln', 'Zahlen und deren Eigenschaften', ['typ 1', 'zahlenmengen', 'wurzel', 'dezimaldarstellung'], grade=9, diff=2)
T.match('a1', 'AG 1.1', 'Gegeben sind vier Zahlen.\n\nOrdnen Sie den vier Zahlen jeweils die zutreffende Eigenschaft aus A bis F zu.',
        'Berechnen Sie zuerst $\\sqrt{[[o.s]]}$. Ein Bruch hat genau dann eine endliche Dezimaldarstellung, wenn der gekürzte Nenner nur die Primfaktoren 2 und 5 hat.',
        '$\\sqrt{[[o.s]]} = [[o.c]]$. Damit: [[o.sol]].')
CAT = {'E': 'positive rationale Zahl mit endlicher Dezimaldarstellung', 'B': 'irrationale Zahl', 'F': 'negative rationale Zahl mit endlicher Dezimaldarstellung',
       'D': 'positive rationale Zahl ohne endliche Dezimaldarstellung', 'A': 'keine reelle Zahl', 'C': 'negative rationale Zahl ohne endliche Dezimaldarstellung'}
V = []
for s, pick in grid(['1,44', '0,09', '1,21', '1,69', '2,25', '0,81', '0,49', '1,96', '2,89', '3,24', '0,36'], list(itertools.combinations('EBFDAC', 4)), n=400):
    sv = float(s.replace(',', '.'))
    c = math.sqrt(sv)
    ex = {'E': f'$\\sqrt{{{s.replace(",", "{,}")}}}$', 'B': f'$\\pi \\cdot \\sqrt{{{s.replace(",", "{,}")}}}$', 'F': f'$-\\sqrt{{{s.replace(",", "{,}")}}}$',
          'D': f'$\\frac{{1}}{{{s.replace(",", "{,}")}}}$', 'A': f'$\\sqrt{{-{s.replace(",", "{,}")}}}$', 'C': f'$-\\frac{{1}}{{{s.replace(",", "{,}")}}}$'}
    rest = [k for k in 'EBFDAC' if k not in pick]
    v = dict(s=s.replace(',', '{,}'), c=dm(round(c, 2)), sol='; '.join(f'{ex[k]}: {CAT[k]}' for k in pick))
    for i, k in enumerate(pick):
        v[f'a1l{i + 1}'], v[f'a1r{i + 1}'] = ex[k], CAT[k]
    v['a1r5'], v['a1r6'] = CAT[rest[0]], CAT[rest[1]]
    V.append(v)
T.write(V)

skip(P + '02', 'im-srdp-pool', 'srdp-ag-punkt-auf-einer-geraden-parameter')

# ---------------------------------------------------------------- 03 Fruchtsäfte
T = Alt(P + '03', 'fruchtsaefte-mischungsungleichung', 'Fruchtsäfte', ['typ 1', 'ungleichung', 'mischung', 'prozent'], grade=9, diff=2)
T.mc('a1', 'AG 2.4', 'Es sollen [[o.V]] Liter Fruchtsaft C mit einem Fruchtanteil von mindestens [[o.c]] % hergestellt werden. Dafür werden ausschließlich die Fruchtsäfte A (Fruchtanteil [[o.a]] %) '
     'und B (Fruchtanteil [[o.b]] %) verwendet. Für die Herstellung werden $x$ Liter von Fruchtsaft B verwendet.\n\nKreuzen Sie diejenige Ungleichung an, mit der alle möglichen Werte von $x$ berechnet werden können.',
     'Von Saft A werden $[[o.V]] - x$ Liter verwendet. Die Fruchtmenge der Mischung muss mindestens so groß sein wie die geforderte.',
     'Fruchtmenge aus A plus Fruchtmenge aus B mindestens gleich der geforderten Fruchtmenge: [[o.a1A]]', keys='ABCDEF')
V = []
for Vl, (a, b, c) in grid([20, 30, 40, 50, 60, 80, 100], [(20, 60, 40), (10, 50, 30), (30, 70, 45), (15, 45, 25), (25, 85, 50), (12, 48, 30), (35, 75, 60), (40, 90, 55)]):
    A, B, C = f'\\frac{{{a}}}{{100}}', f'\\frac{{{b}}}{{100}}', f'\\frac{{{c}}}{{100}}'
    V.append(dict(V=Vl, a=a, b=b, c=c,
                  a1A=f'${A} \\cdot ({Vl} - x) + {B} \\cdot x \\geq {C} \\cdot {Vl}$', a1B=f'${A} \\cdot ({Vl} - x) + {B} \\cdot x \\leq {C} \\cdot {Vl}$',
                  a1C=f'${A} \\cdot x + {B} \\cdot ({Vl} - x) \\geq {C} \\cdot {Vl}$', a1D=f'${A} \\cdot x + {B} \\cdot ({Vl} - x) \\leq {C} \\cdot {Vl}$',
                  a1E=f'${Vl} \\cdot \\left({A} \\cdot ({Vl} - x) + {B} \\cdot x\\right) \\geq {C}$', a1F=f'${Vl} \\cdot \\left({A} \\cdot x + {B} \\cdot ({Vl} - x)\\right) \\leq {C}$'))
T.write(V)

# ---------------------------------------------------------------- 04 Addition von Vektoren
T = Alt(P + '04', 'addition-von-vektoren-kraefte', 'Addition von Vektoren', ['typ 1', 'vektoren', 'vektoraddition', 'kraefte'], grade=10, diff=1)
T.mc('a1', 'AG 3.3', 'Auf einen Körper, der auf einer schrägen Unterlage liegt, wirken die Schwerkraft $\\vec{F_G} = [[o.G]]$ und die Normalkraft $\\vec{F_N} = [[o.N]]$ (Angaben in Newton). '
     'Die Kraft $\\vec{F_S}$ ist die Summe der Schwerkraft und der Normalkraft.\n\nKreuzen Sie den zutreffenden Vektor $\\vec{F_S}$ an.',
     'Vektoren werden komponentenweise addiert.', '$\\vec{F_S} = \\vec{F_G} + \\vec{F_N} = [[o.S]]$')


def vec(x, y):
    return f'\\begin{{pmatrix}} {dm(x)} \\\\ {dm(y)} \\end{{pmatrix}}'


V = []
for g, al, sc in grid([10, 20, 30, 40, 50], [20, 30, 35, 40, 45, 25], [1, 2]):
    G = (0, -g)
    n = round(g * math.cos(math.radians(al)), 1)
    N = (round(-n * math.sin(math.radians(al)), 1), round(n * math.cos(math.radians(al)), 1))
    if sc == 2:
        N = (-N[0], N[1])
    S = (round(G[0] + N[0], 1), round(G[1] + N[1], 1))
    V.append(dict(G=vec(*G), N=vec(*N), S=vec(*S), a1A=f'${vec(*S)}$', a1B=f'${vec(round(G[0] - N[0], 1), round(G[1] - N[1], 1))}$',
                  a1C=f'${vec(round(N[0] - G[0], 1), round(N[1] - G[1], 1))}$', a1D=f'${vec(S[1], S[0])}$'))
T.write(V)

# ---------------------------------------------------------------- 05 Parallele Geraden
T = Alt(P + '05', 'parallele-geraden-parameter', 'Parallele Geraden', ['typ 1', 'gerade', 'parameterdarstellung', 'parallelitaet', 'steigung'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Gegeben sind die Geraden $g\\colon y = [[o.k]] \\cdot x [[o.d]]$ und $h\\colon X = \\begin{pmatrix} [[o.p1]] \\\\ [[o.p2]] \\end{pmatrix} + t \\cdot \\begin{pmatrix} [[o.m]] \\\\ b \\end{pmatrix}$ mit $t, b \\in \\mathbb{R}$. '
     'Die Geraden $g$ und $h$ sind parallel zueinander.\n\nKreuzen Sie den zutreffenden Wert von $b$ an.',
     'Ein Richtungsvektor von $g$ ist $\\begin{pmatrix} 1 \\\\ k \\end{pmatrix}$. Parallele Geraden haben zueinander parallele Richtungsvektoren.', '$\\frac{b}{[[o.m]]} = [[o.k]]$, also $b = [[o.a1At]]$.')
V = []
for k, m, d, (p1, p2) in grid([2, 3, -2, -3, Fr(1, 2), Fr(3, 2), -Fr(1, 2), 4, Fr(2, 3)], [4, 2, 3, 6, -2, 5], [-6, 3, 1, -4], [(1, 1), (2, -1), (0, 3)]):
    b = k * m
    V.append(dict(k=frac(k), d=('+ ' + str(d)) if d > 0 else ('- ' + str(-d)), p1=p1, p2=p2, m=m, a1At=frac(b),
                  a1A=f'$b = {frac(b)}$', a1B=f'$b = {frac(Fr(m) / k)}$', a1C=f'$b = {frac(-Fr(m) / k)}$', a1D=f'$b = {frac(-b)}$'))
T.write(V)

skip(P + '06', 'im-srdp-pool', 'srdp-ag-sinuswert-eines-winkels-symmetrie-einheitskreis')

# ---------------------------------------------------------------- 07 Orangensaft
T = Alt(P + '07', 'orangensaft-gewinnintervall', 'Orangensaft', ['typ 1', 'polynomfunktion', 'gewinnfunktion', 'ungleichung', 'technologie'], grade=11, diff=2)
T.mc('a1', 'FA 4.3', 'Der wöchentliche Gewinn aus dem Verkauf von Orangensaft wird durch $G(x) = [[o.Gx]]$ modelliert ($x$ … verkaufte Menge in hl, $G(x)$ … Gewinn in €). '
     'Es können höchstens [[o.xm]] hl pro Woche verkauft werden.\n\nKreuzen Sie das größtmögliche Intervall für die verkaufte Menge an, für das der wöchentliche Gewinn mindestens € [[o.Gmt]] beträgt.',
     'Lösen Sie $G(x) = [[o.Gm]]$ mit Technologie und beachten Sie die Höchstmenge.', '[[o.a1A]]')
V = []
for (a, b, c, d), xm, Gm in grid([(-0.0001, 0.2, -75, -10000), (-0.0002, 0.3, -60, -5000), (-0.0001, 0.18, -50, -8000), (-0.00005, 0.12, -40, -6000)],
                                [800, 1000, 1100, 1200, 1500], [5000, 8000, 10000, 16000, 20000]):
    G = lambda x: a * x ** 3 + b * x ** 2 + c * x + d - Gm
    rr = [x for x in roots(G, 0, 3000)]
    if len(rr) < 2 or rr[0] >= xm:
        continue
    x1, x2 = rr[0], rr[1]
    hi = min(x2, xm)
    Gx = f'{dm(a)} \\cdot x^3 + {dm(b)} \\cdot x^2 - {dm(-c)} \\cdot x - {dm(-d)}'
    V.append(dict(Gx=Gx, xm=xm, Gm=dm(Gm), Gmt=f'{Gm:,}'.replace(',', '.'),
                  a1A=f'$\\lbrack {r1(x1)}; {r1(hi)} \\rbrack$', a1B=f'$\\lbrack {r1(x1)}; {r1(x2)} \\rbrack$' if x2 > xm else f'$\\lbrack {r1(x1)}; {xm} \\rbrack$',
                  a1C=f'$\\lbrack 0; {r1(x1)} \\rbrack$', a1D=f'$\\lbrack {r1(hi)}; {xm + 200} \\rbrack$'))
T.write(V)

skip(P + '08', 'im-srdp-pool', 'srdp-bhs-a-geschwindigkeit-eines-koerpers-linear')
# ---------------------------------------------------------------- 09 Lineare Funktion
T = Alt(P + '09', 'lineare-funktion-verschobene-argumente', 'Lineare Funktion', ['typ 1', 'lineare-funktion', 'steigung', 'funktionswerte'], grade=9, diff=3)
T.mc2('a1', 'FA 2.4', 'Gegeben ist eine lineare Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ mit $f(x) = a \\cdot x + b$ mit $a, b \\in \\mathbb{R} \\setminus \\{0\\}$ und $a \\neq b$.\n\n'
      'Kreuzen Sie die beiden Aussagen an, die auf alle $x \\in \\mathbb{R}$ zutreffen.',
      'Erhöht man das Argument um $m$, so ändert sich der Funktionswert um $m \\cdot a$.', 'Es gilt $f(x + m) = f(x) + m \\cdot a$ für jedes $m$: [[o.a1R1]] und [[o.a1R2]].')
V = []
for m, n, drop in grid([1, 2, 3, 4], [1, 2, 3], range(5)):
    sh = lambda k: f'x + {k}' if k > 0 else f'x - {-k}'
    tr = [f'$f({sh(m)}) = f(x) + {m if m > 1 else ""}{" \\cdot " if m > 1 else ""}a$', f'$f({sh(-n)}) = f(x) - {n if n > 1 else ""}{" \\cdot " if n > 1 else ""}a$']
    fa = [f'$f({sh(-n)}) = f(x) - f({n if n > 1 else 0})$', f'$f({sh(m + 1)}) = f(x) + {m + 1} \\cdot b$', f'$f({sh(m + 1)}) = f({sh(m)}) + f(1)$',
          f'$f({sh(m)}) = f(x) + f({m})$', f'$f({sh(-n)}) = f(x) - {n if n > 1 else ""}{" \\cdot " if n > 1 else ""}b$']
    fa.pop(drop)
    fa = fa[:3]
    V.append(dict(a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

# ---------------------------------------------------------------- 10 Potenzfunktion
T = Alt(P + '10', 'potenzfunktion-exponent-aus-bedingung', 'Potenzfunktion', ['typ 1', 'potenzfunktion', 'exponent', 'gleichung'], grade=10, diff=2)
T.mc('a1', 'FA 3.2', 'Gegeben ist eine Potenzfunktion $f$ mit $f(x) = x^z$ mit $z \\in \\mathbb{Z} \\setminus \\{0\\}$. Es gilt: $f([[o.a]]) = [[o.k]] \\cdot f([[o.b]])$\n\nKreuzen Sie den zutreffenden Wert von $z$ an.',
     'Setzen Sie ein: $[[o.a]]^z = [[o.k]] \\cdot [[o.b]]^z$, also $\\left(\\frac{[[o.a]]}{[[o.b]]}\\right)^z = [[o.k]]$.', '$z = [[o.z]]$')
V = []
for (a, b), z in grid([(1, 2), (1, 3), (2, 4), (1, 4), (3, 6), (2, 6), (1, 5), (3, 1), (2, 1), (4, 2)], [-1, -2, -3, 1, 2, 3]):
    k = Fr(a, b) ** z
    if k == 1:
        continue
    V.append(dict(a=a, b=b, k=frac(k), z=z, a1A=f'$z = {z}$', a1B=f'$z = {-z}$', a1C=f'$z = {z + 1 if z != -1 else z - 1}$', a1D=f'$z = {2 * z}$'))
T.write(V)

# ---------------------------------------------------------------- 11 Indirekte Proportionalität
T = Alt(P + '11', 'indirekte-proportionalitaet-formel', 'Indirekte Proportionalität', ['typ 1', 'indirekte-proportionalitaet', 'direkte-proportionalitaet', 'formel'], grade=9, diff=2)
T.mc2('a1', 'FA 3.4', 'Für [[o.was]] gilt: $[[o.f]]$\n\nWird eine der drei Variablen als konstant angenommen, beschreibt die Gleichung einen funktionalen Zusammenhang zwischen den beiden anderen.\n\n'
      'Kreuzen Sie die beiden Zuordnungen an, die eine indirekte Proportionalität beschreiben.',
      'Indirekt proportional sind zwei Größen, deren Produkt konstant ist.', 'Bei konstantem $[[o.X]]$ ist $[[o.Y]] \\cdot [[o.Z]]$ konstant, also sind $[[o.Y]]$ und $[[o.Z]]$ indirekt proportional: [[o.a1R1]] und [[o.a1R2]].')
FORM = [('die Mantelfläche $M$ eines Drehzylinders', 'M = 2 \\cdot \\pi \\cdot r \\cdot h', 'M', 'r', 'h'), ('den Flächeninhalt $A$ eines Rechtecks', 'A = a \\cdot b', 'A', 'a', 'b'),
        ('den Weg $s$ bei konstanter Geschwindigkeit', 's = v \\cdot t', 's', 'v', 't'), ('die Spannung $U$ an einem Widerstand', 'U = R \\cdot I', 'U', 'R', 'I'),
        ('die Arbeit $W$', 'W = F \\cdot s', 'W', 'F', 's'), ('die Masse $m$ eines Körpers', 'm = \\rho \\cdot V', 'm', '\\rho', 'V'),
        ('die elektrische Leistung $P$', 'P = U \\cdot I', 'P', 'U', 'I'), ('die Kraft $F$', 'F = m \\cdot a', 'F', 'm', 'a'), ('das Volumen $V$ eines Prismas', 'V = G \\cdot h', 'V', 'G', 'h')]
V = []
for (was, f, X, Y, Z), drop in grid(FORM, range(4)):
    mp = lambda u, w: f'${u} \\mapsto {w}({u})$'
    dire = [mp(X, Y), mp(Y, X), mp(X, Z), mp(Z, X)]
    dire.pop(drop)
    V.append(dict(was=was, f=f, X=X, Y=Y, Z=Z, a1R1=mp(Y, Z), a1R2=mp(Z, Y), a1F1=dire[0], a1F2=dire[1], a1F3=dire[2]))
T.write(V)

# ---------------------------------------------------------------- 12 Bakterienpopulation
T = Alt(P + '12', 'bakterienpopulation-prozent-pro-minute', 'Bakterienpopulation', ['typ 1', 'exponentialfunktion', 'wachstumsfaktor', 'prozent'], grade=10, diff=3)
T.mc('a1', 'FA 5.3', 'Die Anzahl der Bakterien einer Population wird durch $N(t) = N_0 \\cdot [[o.q]]^t$ mit $N_0 > 0$ beschrieben ($t$ … Zeit in [[o.u]]).\n\n'
     'Kreuzen Sie an, um wie viel Prozent sich die Anzahl der Bakterien pro [[o.u2]] erhöht.',
     'Eine [[o.u2]] entspricht $\\frac{1}{[[o.n]]}$ [[o.u]]; der Wachstumsfaktor dafür ist $[[o.q]]^{\\frac{1}{[[o.n]]}}$.', '$[[o.q]]^{\\frac{1}{[[o.n]]}} \\approx [[o.f]]$, also um rund [[o.p]] %.')
V = []
for q, (u, u2, n) in grid([1.8, 1.5, 2.2, 1.35, 2.5, 1.25, 3, 1.6], [('h', 'Minute', 60), ('Tagen', 'Stunde', 24), ('Jahren', 'Monat', 12), ('min', 'Sekunde', 60)]):
    f = q ** (1 / n)
    p = (f - 1) * 100
    d = 3 if p < 1 else 2
    rnd = lambda x: dm(round(x, d))
    V.append(dict(q=dm(q), u=u, u2=u2, n=n, f=dm(round(f, 5)), p=de(round(p, d)),
                  a1A=f'um ca. ${rnd(p)} \\, \\%$', a1B=f'um ca. ${rnd((q - 1) * 100 / n)} \\, \\%$', a1C=f'um ca. ${rnd(math.log(q) * 100 / n * 2)} \\, \\%$', a1D=f'um ca. ${rnd((q - 1) * 100)} \\, \\%$'))
T.write(V)

skip(P + '13', 'im-srdp-pool', 'srdp-an-relative-aenderung-term')

# ---------------------------------------------------------------- 14 Differenzen- und Differenzialquotient
T = Alt(P + '14', 'differenzen-differenzialquotient-vergleich', 'Differenzen- und Differenzialquotient', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'sekante', 'tangente'], grade=11, diff=2)
T.gap('a1', 'AN 1.2', 'Gegeben ist die Funktion $f$ mit $f(x) = [[o.fx]]$ sowie $x_1 = [[o.x1]]$ und $x_2 = [[o.x2]]$. Es gilt:\n\n'
      '$a = \\frac{f(x_2) - f(x_1)}{x_2 - x_1}$, $\\quad b = \\lim\\limits_{z \\to x_2} \\frac{f(z) - f(x_2)}{z - x_2}$, $\\quad c = \\lim\\limits_{\\Delta x \\to 0} \\frac{f(x_2 + \\Delta x) - f(x_2)}{\\Delta x}$\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt: **(1)** und **(2)**.',
      '$a$ ist die Sekantensteigung, $b$ und $c$ sind zwei Schreibweisen für die Tangentensteigung $f\'(x_2)$.',
      '$a = [[o.a]]$, $b = c = f\'([[o.x2]]) = [[o.b]]$, also [[o.a1g1a]] und $b = c$.')
V = []
for (fx, f, df), (x1, x2) in grid([('x^2', lambda x: x * x, lambda x: 2 * x), ('-x^2 + 4x', lambda x: -x * x + 4 * x, lambda x: -2 * x + 4), ('x^3', lambda x: x ** 3, lambda x: 3 * x * x),
                                   ('\\frac{1}{2} x^2 - 3x', lambda x: x * x / 2 - 3 * x, lambda x: x - 3), ('-x^3 + 6x', lambda x: -x ** 3 + 6 * x, lambda x: -3 * x * x + 6), ('2x + 1', lambda x: 2 * x + 1, lambda x: 2)],
                                  [(0, 2), (1, 3), (-1, 1), (-2, 0), (1, 2), (0, 3)]):
    a = (f(x2) - f(x1)) / (x2 - x1)
    b = df(x2)
    rel = 'a < b' if a < b - 1e-9 else ('a > b' if a > b + 1e-9 else 'a = b')
    others = [x for x in ['a < b', 'a = b', 'a > b'] if x != rel]
    V.append(dict(fx=fx, x1=x1, x2=x2, a=dm(round(a, 3)), b=dm(round(b, 3)), a1g1a=f'${rel}$', a1g1b=f'${others[0]}$', a1g1c=f'${others[1]}$',
                  a1g2a='$b = c$', a1g2b='$b < c$', a1g2c='$b > c$'))
T.write(V)

skip(P + '15', 'im-srdp-pool', 'srdp-bhs-a-autofahrt-ableitungen-deuten')
skip(P + '16', 'im-srdp-pool', 'srdp-bhs-a-rennwagen-weg-aus-beschleunigung')

# ---------------------------------------------------------------- 17 Näherung eines bestimmten Integrals
T = Alt(P + '17', 'naeherung-integral-streifensummen', 'Näherung eines bestimmten Integrals', ['typ 1', 'bestimmtes-integral', 'untersumme', 'obersumme', 'monotonie'], grade=12, diff=3)
T.gap('a1', 'AN 4.1', 'Die Polynomfunktion $f\\colon \\mathbb{R} \\to \\mathbb{R}_0^+$ ist auf dem Intervall $\\lbrack [[o.u]]; [[o.o]] \\rbrack$ streng monoton [[o.mono]]. Es gilt:\n\n'
      '$A = \\int_{[[o.u]]}^{[[o.o]]} f(x) \\, \\mathrm{d}x$, $\\quad A_1 = [[o.A1]]$, $\\quad A_2 = [[o.A2]]$\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es ist **(1)** und **(2)**.',
      'Beide Summen sind Rechteckssummen; die Funktionswerte werden am [[o.rand]] Rand der Streifen genommen. Je schmäler die Streifen, desto genauer die Näherung.',
      'Für eine [[o.mono2]] Funktion liefern Rechtecke mit Höhe am [[o.rand]] Rand eine [[o.art]]; feinere Streifen sind näher an $A$. Also [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for inc, left, (u, w), perm in grid([True, False], [True, False], [(0, 2), (1, 2), (0, 3), (2, 2), (0, 1)], [0, 1], n=400):
    o = u + 2 * w
    h = w / 2  # feine Streifenbreite
    xs_c = [u, u + w] if left else [u + w, u + 2 * w]
    xs_f = [u + i * h for i in range(4)] if left else [u + (i + 1) * h for i in range(4)]
    coarse = f'{dm(w)} \\cdot (' + ' + '.join(f'f({dm(x)})' for x in xs_c) + ')'
    fine = (f'{dm(h)} \\cdot (' if h != 1 else '') + ' + '.join(f'f({dm(x)})' for x in xs_f) + (')' if h != 1 else '')
    under = inc == left  # Untersumme
    # grob vs fein: Untersumme wächst bei Verfeinerung, Obersumme fällt
    rel1 = 'A_1 < A_2' if under else 'A_1 > A_2'
    rel2 = 'A > A_2' if under else 'A < A_2'
    if perm:  # Rollen von A_1 und A_2 tauschen
        A1, A2 = fine, coarse
        rel1 = {'A_1 < A_2': 'A_1 > A_2', 'A_1 > A_2': 'A_1 < A_2'}[rel1]
        rel2 = ('A > A_1' if under else 'A < A_1')
        g2 = ['A < A_1', 'A = A_1', 'A > A_1']
    else:
        A1, A2 = coarse, fine
        g2 = ['A < A_2', 'A = A_2', 'A > A_2']
    g1 = ['A_1 < A_2', 'A_1 = A_2', 'A_1 > A_2']
    o1 = [x for x in g1 if x != rel1]
    o2 = [x for x in g2 if x != rel2]
    V.append(dict(u=u, o=o, mono='steigend' if inc else 'fallend', mono2='steigende' if inc else 'fallende', A1=A1, A2=A2, rand='linken' if left else 'rechten',
                  art='Untersumme' if under else 'Obersumme',
                  a1g1a=f'${rel1}$', a1g1b=f'${o1[0]}$', a1g1c=f'${o1[1]}$', a1g2a=f'${rel2}$', a1g2b=f'${o2[0]}$', a1g2c=f'${o2[1]}$'))
T.write(V)

# ---------------------------------------------------------------- 18 Bestimmtes Integral
T = Alt(P + '18', 'bestimmtes-integral-streckenzug', 'Bestimmtes Integral', ['typ 1', 'bestimmtes-integral', 'flaecheninhalt', 'orientierte-flaeche'], grade=12, diff=2)
T.mc('a1', 'AN 4.2', 'Der Graph der Funktion $f$ ist ein Streckenzug durch die Punkte [[o.pts]].\n\nKreuzen Sie den Wert des bestimmten Integrals $\\int_{[[o.a]]}^{[[o.b]]} f(x) \\, \\mathrm{d}x$ an.',
     'Zerlegen Sie in Dreiecke und Trapeze; Flächen unterhalb der $x$-Achse zählen negativ.', '$\\int_{[[o.a]]}^{[[o.b]]} f(x) \\, \\mathrm{d}x = [[o.I]]$')
V = []
rng = R
for _ in range(400):
    xs = list(range(-3, 3))
    ys = [rng.choice([-3, -2, -1, 1, 2, 3, 0]) for _ in xs]
    I = sum((ys[i] + ys[i + 1]) / 2 for i in range(len(xs) - 1))
    def seg_abs(y0, y1):
        if y0 * y1 >= 0:
            return abs(y0 + y1) / 2
        t = abs(y0) / (abs(y0) + abs(y1))
        return (abs(y0) * t + abs(y1) * (1 - t)) / 2
    Aabs = sum(seg_abs(ys[i], ys[i + 1]) for i in range(len(xs) - 1))
    if abs(I - Aabs) < 1e-9 or I == 0:
        continue
    V.append(dict(pts=', '.join(f'$({x} \\mid {y})$' for x, y in zip(xs, ys)), a=xs[0], b=xs[-1], I=dm(I),
                  a1A=f'${dm(I)}$', a1B=f'${dm(round(Aabs, 2))}$', a1C=f'${dm(-I)}$', a1D=f'${dm(I + ys[-1])}$'))
T.write(V)

# ---------------------------------------------------------------- 19 Gartenprodukte
T = Alt(P + '19', 'gartenprodukte-prozentstreifen-saeule', 'Gartenprodukte', ['typ 1', 'prozentstreifen', 'saeulendiagramm', 'anteil'], grade=9, diff=1)
T.mc('a1', 'WS 1.2', 'In einer Erhebung über die Ausgaben privater Haushalte für Gartenprodukte entfielen [[o.p1]] % auf Gartenpflanzen, [[o.p2]] % auf Gartengeräte und [[o.p3]] % auf sonstige Gartenprodukte. '
     'In einem Säulendiagramm ist die Säule für Gartenpflanzen [[o.v1]] Millionen Euro hoch.\n\nKreuzen Sie an, wie hoch die Säule für „sonstige Gartenprodukte“ sein muss.',
     '[[o.p1]] % entsprechen [[o.v1]] Mio. €; daraus den Gesamtbetrag (100 %) berechnen.', 'Gesamt: [[o.tot]] Mio. €; davon [[o.p3]] %: [[o.v3]] Mio. €')
V = []
for (p1, p2, p3), tot in grid([(60, 15, 25), (50, 20, 30), (45, 35, 20), (40, 25, 35), (55, 30, 15), (70, 10, 20), (35, 40, 25)], [80, 60, 120, 40, 100, 200]):
    v1, v3 = tot * p1 / 100, tot * p3 / 100
    V.append(dict(p1=p1, p2=p2, p3=p3, v1=de(v1), tot=tot, v3=de(v3),
                  a1A=f'{de(v3)} Mio. €', a1B=f'{p3} Mio. €', a1C=f'{de(round(v1 * p3 / p2, 2))} Mio. €', a1D=f'{de(tot * p2 / 100)} Mio. €'))
T.write(V)

# ---------------------------------------------------------------- 20 Falsche Alarme
T = Alt(P + '20', 'falsche-alarme-relativer-anteil', 'Falsche Alarme', ['typ 1', 'relativer-anteil', 'prozent', 'bruch'], grade=9, diff=2)
T.mc('a1', 'WS 1.3', 'Die in einem Jahr bei der Feuerwehr gemeldeten Alarme wurden in echte und falsche Alarme eingeteilt, die falschen weiter in die Kategorien A, B und C.\n\n'
     '- Von den [[o.N]] erfassten Alarmen waren [[o.E]] echte Alarme.\n- Es wurden [[o.A]] falsche Alarme der Kategorie A erfasst.\n'
     '- Der Anteil der falschen Alarme der Kategorie B an allen falschen Alarmen betrug $[[o.fb]]$.\n\nKreuzen Sie den relativen Anteil der falschen Alarme der Kategorie C an allen erfassten Alarmen an.',
     'Zuerst die Anzahl der falschen Alarme, dann die der Kategorie B bestimmen.', 'Falsche Alarme: [[o.F]], Kategorie B: [[o.B]], Kategorie C: [[o.C]]; Anteil $\\frac{[[o.C]]}{[[o.N]]} \\approx [[o.r]]$')
V = []
for N, E, (num, den), sa in grid([735, 900, 640, 1020, 810, 560], [165, 120, 200, 240, 90], [(1, 19), (1, 10), (2, 15), (1, 6), (1, 12)], [0.6, 0.5, 0.7]):
    F = N - E
    if F % den:
        continue
    B = F * num // den
    A = round(F * sa)
    C = F - A - B
    if C <= 0:
        continue
    V.append(dict(N=N, E=E, A=A, fb=f'\\frac{{{num}}}{{{den}}}', F=F, B=B, C=C, r=dm(round(C / N, 4)),
                  a1A=f'$\\approx {dm(round(C / N, 4))}$', a1B=f'$\\approx {dm(round(C / F, 4))}$', a1C=f'$\\approx {dm(round((B + C) / N, 4))}$', a1D=f'$\\approx {dm(round(C / (N - A), 4))}$'))
T.write(V)

skip(P + '21', 'im-srdp-pool', 'srdp-ws-aenderung-einer-datenliste-mittel')
skip(P + '22', 'im-srdp-pool', 'srdp-ws-wahlumfrage')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-spielwuerfel')
skip(P + '24', 'im-srdp-pool', 'Fast-Duplikat von srdp-ws-binomialverteilung-graph-aussagen (gleiches Format, andere Parameter)')
