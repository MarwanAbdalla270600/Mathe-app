"""Altmatura BHS – Teil B 2022-PT3, Teile ohne SRDP-Gegenstück: Wasserpark HTL (a3, b), Müsliriegel HAK (a2–a4), Müsli HUM (a, c);
Spielshow BAfEP im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et

seed(33469)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def mat(M):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(dm(v) for v in row) for row in M) + ' \\end{pmatrix}'


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


# ---------------------------------------------------------------- Wasserpark (HTL)
T = Alt('bhs-2022-PT3-B-HTL-wasserpark', 'wasserpark-steigungswinkel-parabel-viereck-flaeche-winkel', 'Wasserpark: Steigungswinkel eines Wasserstrahls und viereckiges Becken',
        ['teil b', 'quadratische-funktion', 'steigungswinkel', 'cosinussatz', 'flaecheninhalt-dreieck', 'viereck'], grade=11, diff=2, mins=12)
T.context = 'In einem Wasserpark gibt es einen Springbrunnen und ein Becken.'
T.mc('a3', ['B-HTL 4.1', 'A4 4.3'], 'Ein Wasserstrahl wird durch die quadratische Funktion $f$ mit dem Hochpunkt $(0 \\mid [[o.H]])$ und den Nullstellen $\\pm [[o.w]]$ beschrieben ($x$, $f(x)$ in m). Wie groß ist der Steigungswinkel von $f$ an der Stelle $x = [[o.x0]]$?', '$f(x) = -\\frac{H}{w^2} x^2 + H$, $\\tan(\\varphi) = f\'(x_0)$', '[[o.a3A]]')
T.mc('b1', ['B-HTL 2.1', 'A2 2.11'], 'Die Grundfläche des Beckens ist das Viereck $ABCD$ mit $a = \\overline{AB}$, $b = \\overline{BC}$, $c = \\overline{CD}$, $d = \\overline{DA}$, dem Winkel $\\beta$ bei $B$ und dem Winkel $\\delta$ bei $D$. Welche Formel beschreibt den Flächeninhalt $F$?', 'Zerlegung entlang der Diagonale $AC$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 2.1', 'A2 2.11'], 'Es gilt $a = [[o.a]]$ m, $b = [[o.b]]$ m, $c = [[o.c]]$ m, $d = [[o.d]]$ m und $\\beta = [[o.be]]°$. Wie groß ist der Winkel $\\delta$?', 'Zuerst $\\overline{AC}$ im Dreieck $ABC$, dann Cosinussatz im Dreieck $ACD$', '[[o.b2A]]')
V = []
for (H, w), x0, (a, b, c, d, be) in grid([(3.5, 1.5), (4, 1.2), (2.5, 1.5), (3, 2), (4.5, 2.5)], [-1, -0.5, 1], [(3, 1.2, 1.9, 2.4, 113), (3.5, 1.5, 2.2, 2.6, 105), (4, 1.8, 2.5, 3, 110), (2.8, 1.4, 1.6, 2.2, 118), (3.2, 1.6, 2.1, 2.5, 100)]):
    if abs(x0) >= w:
        continue
    k = H / w ** 2
    s = -2 * k * x0
    phi = math.degrees(math.atan(s))
    e2 = a * a + b * b - 2 * a * b * math.cos(math.radians(be))
    cd = (c * c + d * d - e2) / (2 * c * d)
    if abs(cd) >= 1:
        continue
    de_ = math.degrees(math.acos(cd))
    o = dict(H=dm(H), w=dm(w), x0=dm(x0), a=dm(a), b=dm(b), c=dm(c), d=dm(d), be=be)
    g = lambda v: f'rund ${dm(round(v, 1))}°$'
    o.update(four('a3', g(phi), [g(math.degrees(math.atan(k))), g(-phi + 180 if phi < 0 else 90 - phi), g(math.degrees(math.atan(H + s))), g(math.degrees(math.atan(s / 2)))]))
    F = lambda s1, s2: f'$F = \\frac{{{s1}}}{{2}} + \\frac{{{s2}}}{{2}}$'
    o.update(four('b1', F('a \\cdot b \\cdot \\sin(\\beta)', 'c \\cdot d \\cdot \\sin(\\delta)'), [F('a \\cdot d \\cdot \\sin(\\beta)', 'b \\cdot c \\cdot \\sin(\\delta)'), F('a \\cdot b \\cdot \\cos(\\beta)', 'c \\cdot d \\cdot \\cos(\\delta)'),
                                                                                              '$F = a \\cdot b \\cdot \\sin(\\beta) + c \\cdot d \\cdot \\sin(\\delta)$', F('a \\cdot c \\cdot \\sin(\\beta)', 'b \\cdot d \\cdot \\sin(\\delta)')]))
    o.update(four('b2', g(de_), [g(180 - de_), g(360 - be - de_ - 60), g(math.degrees(math.acos(max(-1, min(1, (c * c + d * d - (a * a + b * b)) / (2 * c * d)))))), g(be)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Müsliriegel (HAK)
T = Alt('bhs-2022-PT3-B-HAK-müsliriegel', 'muesliriegel-bedarfsmatrix-packungen-element-deuten-rohstoffvorrat', 'Müsliriegel: Rohstoffbedarf der Packungen per Matrizenmultiplikation, Element deuten, Vorrat prüfen',
        ['teil b', 'matrizen', 'gozinto', 'matrizenmultiplikation', 'bedarfsrechnung'], grade=12, diff=2, mins=12)
T.context = 'Aus den Rohstoffen Haferflocken ($R_1$), Früchte ($R_2$), Nüsse ($R_3$) und Schokolade ($R_4$) werden Müsliriegel der Sorten Crunchy ($Z_1$), Fruity ($Z_2$) und Sweety ($Z_3$) hergestellt. Die Matrix $\\mathbf{R}$ gibt den Bedarf in Gramm pro Riegel an (Zeilen $R_1$ bis $R_4$, Spalten $Z_1$ bis $Z_3$), die Matrix $\\mathbf{P}$ die Anzahl der Riegel pro Packung (Zeilen $Z_1$ bis $Z_3$, Spalten: [[o.s1]]er-Packung $E_1$, [[o.s2]]er-Packung $E_2$, [[o.s3]]er-Box $E_3$):\n\n$\\mathbf{R} = [[o.R]]$, $\\quad \\mathbf{P} = [[o.P]]$'
T.mc('a2', ['B-HAK 2.2', 'A2 2.10'], 'Die Matrix $\\mathbf{V}$ beschreibt den Rohstoffbedarf in Gramm pro Packung. Wie lautet die [[o.zeile]]. Zeile von $\\mathbf{V}$ (Rohstoff $R_{[[o.zeile]]}$)?', '$\\mathbf{V} = \\mathbf{R} \\cdot \\mathbf{P}$', '[[o.a2A]]')
T.mc('a3', ['B-HAK 2.2'], 'Was gibt das Element $v_{[[o.i]][[o.j]]}$ der Matrix $\\mathbf{V}$ an?', 'Zeile = Rohstoff, Spalte = Packung', '[[o.a3A]]')
T.mc('a4', ['B-HAK 2.2'], 'Nachgefragt werden [[o.n1]] Packungen $E_1$, [[o.n2]] Packungen $E_2$ und [[o.n3]] Packungen $E_3$. Es stehen [[o.kg]] kg Haferflocken zur Verfügung. Reicht das?', 'Erste Zeile von $\\mathbf{V}$ mal Nachfragevektor', '[[o.a4A]]')
names = ['Haferflocken', 'Früchte', 'Nüssen', 'Schokolade']
packs = lambda s: [f'{s[0]}er-Packung', f'{s[1]}er-Packung', f'{s[2]}er-Box']
V = []
for h, Pm, (n1, n2, n3), zeile in grid([(20, 10, 15), (15, 15, 10), (25, 10, 5), (20, 5, 10)],
                                       [[[2, 2, 10], [2, 4, 4], [2, 6, 4]], [[3, 4, 6], [2, 4, 6], [1, 4, 6]], [[2, 6, 8], [2, 3, 6], [2, 3, 4]]],
                                       [(50, 30, 20), (40, 40, 25), (60, 20, 30)], [1, 2, 3, 4]):
    Rm = [list(h), [5, 20, 0], [5, 10, 10], [5, 0, 20]]
    Vm = mul(Rm, Pm)
    s = [sum(Pm[r][c] for r in range(3)) for c in range(3)]
    need = (Vm[0][0] * n1 + Vm[0][1] * n2 + Vm[0][2] * n3) / 1000
    kg = R.choice([math.floor(need) - 2, math.ceil(need) + 2, 40]) if abs(need - 40) > 1 else math.ceil(need) + 3
    i, j = R.randint(1, 4), R.randint(1, 3)
    o = dict(s1=s[0], s2=s[1], s3=s[2], R=mat(Rm), P=mat(Pm), zeile=zeile, n1=n1, n2=n2, n3=n3, kg=kg, i=i, j=j)
    row = lambda v: '$(' + ' \\mid '.join(dm(x) for x in v) + ')$'
    o.update(four('a2', row(Vm[zeile - 1]), [row([sum(Rm[zeile - 1][k] * Pm[c][k] for k in range(3)) for c in range(3)]), row([Rm[zeile - 1][c] * Pm[c][c] for c in range(3)]),
                                             row([sum(Rm[zeile - 1]) * x for x in s][:3]), row([Vm[zeile - 1][c] + Rm[zeile - 1][c] for c in range(3)])]))
    pk = packs(s)
    o.update(four('a3', f'die Masse an {names[i - 1]} in Gramm, die für eine {pk[j - 1]} benötigt wird ({dm(Vm[i - 1][j - 1])} g)',
                  [f'die Anzahl der Riegel in einer {pk[j - 1]} ({dm(Vm[i - 1][j - 1])} Stück)', f'die Masse an {names[i - 1]} in Gramm, die für einen Riegel benötigt wird ({dm(Vm[i - 1][j - 1])} g)',
                   f'die Masse an {names[i % 4]} in Gramm, die für eine {pk[j - 1]} benötigt wird ({dm(Vm[i - 1][j - 1])} g)', f'die Gesamtmasse einer {pk[j - 1]} in Gramm ({dm(Vm[i - 1][j - 1])} g)']))
    yes = need <= kg
    o.update(four('a4', f'{"Ja" if yes else "Nein"}: Benötigt werden {de(need)} kg Haferflocken.',
                  [f'{"Nein" if yes else "Ja"}: Benötigt werden {de(need)} kg Haferflocken.', f'Ja: Benötigt werden {de(round(sum(h) * (n1 + n2 + n3) / 1000, 2))} kg Haferflocken.',
                   f'Nein: Benötigt werden {de(round(need * 1.5, 2))} kg Haferflocken.', f'Ja: Benötigt werden {de(round(need / 3, 2))} kg Haferflocken.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Müsli (HUM)
T = Alt('bhs-2022-PT3-B-HUM-müsli', 'muesli-ungleichungssystem-aufstellen-verhaeltnis-ungleichungen', 'Müsli: Ungleichungssystem aufstellen und Verhältnisaussagen als Ungleichungen',
        ['teil b', 'lineare-optimierung', 'ungleichungssystem', 'ungleichungen'], grade=12, diff=2, mins=8)
T.context = 'Ein kleiner Betrieb produziert $x$ Packungen der Sorte [[o.A]] und $y$ Packungen der Sorte [[o.B]].'
T.mc('a1', ['B-HUM 2.2'], 'Für eine Packung [[o.A]] werden [[o.f1]] g Fruchtmischung und [[o.g1]] g Getreideflocken benötigt, für eine Packung [[o.B]] [[o.f2]] g Fruchtmischung und [[o.g2]] g Getreideflocken. Es können maximal [[o.F]] kg Fruchtmischung und [[o.G]] kg Getreideflocken verarbeitet werden. Es sollen mindestens [[o.m]] Packungen [[o.B]] und insgesamt höchstens [[o.N]] Packungen hergestellt werden. Welches Ungleichungssystem beschreibt das (zusätzlich $x \\geq 0$)?', 'Einheiten angleichen: kg in g', '[[o.a1A]]')
T.mc('c1', ['B-HUM 2.2'], 'Welche Ungleichung beschreibt die Aussage: „Von [[o.A]] werden [[o.stmt]] Packungen wie von [[o.B]] verkauft.“?', 'Doppelt so viele: $x$ mit $2y$ vergleichen; halb so viele: $2x$ mit $y$ vergleichen', '[[o.c1A]]')
stmts = {'mindestens doppelt so viele': '$x \\geq 2 \\cdot y$', 'höchstens doppelt so viele': '$x \\leq 2 \\cdot y$', 'höchstens halb so viele': '$2 \\cdot x \\leq y$', 'mindestens halb so viele': '$2 \\cdot x \\geq y$'}
alls = list(stmts.values()) + ['$y \\leq 2 \\cdot x$', '$y \\geq 2 \\cdot x$']
V = []
for (A, B), (f1, g1, f2, g2), (F, G), (m, N), stmt in grid([('Fruchtgenuss', 'Knabbertraum'), ('Knusperkorn', 'Fruchtstart')], [(250, 235, 175, 300), (200, 250, 150, 320), (240, 200, 180, 280)], [(22, 28), (20, 30), (25, 26)], [(20, 100), (15, 90), (25, 110)], list(stmts)):
    o = dict(A=A, B=B, f1=f1, g1=g1, f2=f2, g2=g2, F=F, G=G, m=m, N=N, stmt=stmt)
    sy = lambda a, b, c, d: f'${f1} x + {f2} y \\leq {a}$; $\\ {g1} x + {g2} y \\leq {b}$; $\\ y {c} {m}$; $\\ x + y {d} {N}$'
    o.update(four('a1', sy(F * 1000, G * 1000, '\\geq', '\\leq'), [sy(F, G, '\\geq', '\\leq'), sy(F * 1000, G * 1000, '\\leq', '\\leq'), sy(F * 1000, G * 1000, '\\geq', '\\geq'),
                                                                   f'${f1} x + {g1} y \\leq {F * 1000}$; $\\ {f2} x + {g2} y \\leq {G * 1000}$; $\\ y \\geq {m}$; $\\ x + y \\leq {N}$']))
    o.update(four('c1', stmts[stmt], alls))
    V.append(o)
T.write(V)
skip('bhs-2022-PT3-B-BAFEP-spielshow', 'im-srdp-pool', 'a und c im SRDP-Pool; b nur grafisch veranschaulichen')
