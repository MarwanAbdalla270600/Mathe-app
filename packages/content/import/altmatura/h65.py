"""Altmatura BHS – Teil B 2022-PT1, Teile ohne SRDP-Gegenstück: Fässer HTL (b, c), Sedimente HTL (a), Seminarprüfungen HAK (a, b);
Kinderrätsel BAfEP bis auf ein kurzes Gleichungssystem im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid

seed(33265)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Fässer (HTL)
T = Alt('bhs-2022-PT1-B-HTL-fässer', 'faesser-rotationsvolumen-zylinder-behauptung-laengenabschaetzung', 'Fässer: Rotationsvolumen, Behauptung zum Ersatzzylinder und Abschätzung der Bogenlänge',
        ['teil b', 'rotationskoerper', 'volumen', 'integral', 'bogenlaenge', 'relativer-fehler'], grade=12, diff=2, mins=15)
T.context = 'Ein Fass entsteht durch Rotation des Graphen von $f(x) = -\\frac{1}{[[o.k]]} \\cdot x^2 + [[o.R]]$ mit $-[[o.h2]] \\leq x \\leq [[o.h2]]$ um die $x$-Achse ($x$, $f(x)$ in dm). $R$ ist der Radius in der Mitte, $r$ der Radius an Boden und Deckel, $h$ die Höhe.'
T.mc('b1', ['B-HTL 4.5', 'A4 4.6'], 'Wie groß ist das Volumen des Fasses?', '$V = \\pi \\int_{-[[o.h2]]}^{[[o.h2]]} f(x)^2\\,dx$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.5', 'A4 4.6'], 'Jemand behauptet: „Das Volumen lässt sich auch als Volumen eines Zylinders mit der Höhe $h$ berechnen, dessen Radius das arithmetische Mittel aus $r$ und $R$ ist.“ Was trifft zu?', 'Zylindervolumen $\\pi \\cdot \\left(\\frac{r + R}{2}\\right)^2 \\cdot h$ berechnen und vergleichen', '[[o.b2A]]')
T.mc('c1', ['B-HTL 2.1', 'A2 2.11'], 'Die Länge $L$ des Graphen wird durch die Gesamtlänge $L_1$ der beiden Strecken von $(-\\frac{h}{2} \\mid r)$ nach $(0 \\mid R)$ und von $(0 \\mid R)$ nach $(\\frac{h}{2} \\mid r)$ abgeschätzt. Welche Formel gilt?', 'Pythagoras', '[[o.c1A]]')
T.mc('c2', ['B-HTL 4.5', 'A1 1.6'], 'Für ein Fass ergibt sich $\\frac{L_1}{L} - 1 = [[o.e]]$. Was bedeutet das?', 'Relativer Fehler mit Vorzeichen', '[[o.c2A]]')
V = []
for (k, Rr, h2), e in grid([(16, 3, 4), (20, 3.2, 4), (12, 2.8, 3), (25, 3.5, 5), (18, 3, 3.5), (10, 2.5, 2.5)], [-0.015, -0.008, -0.012, -0.02]):
    f = lambda x: -x * x / k + Rr
    r = f(h2)
    n = 2000
    hh = 2 * h2 / n
    Vf = math.pi * hh / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(-h2 + i * hh) ** 2 for i in range(n + 1))
    Vz = math.pi * ((r + Rr) / 2) ** 2 * 2 * h2
    o = dict(k=k, R=dm(Rr), h2=dm(h2), e=dm(e))
    v = lambda x: f'rund ${dm(round(x, 2))}$ dm³'
    o.update(four('b1', v(Vf), [v(Vf / math.pi), v(math.pi * Rr ** 2 * 2 * h2), v(math.pi * 2 * h2 * (Rr * 2 + r) / 3), v(Vz)]))
    o.update(four('b2', f'Die Behauptung ist falsch: Das Zylindervolumen beträgt rund ${dm(round(Vz, 2))}$ dm³, das Fassvolumen rund ${dm(round(Vf, 2))}$ dm³.',
                  [f'Die Behauptung ist richtig: Beide Volumina betragen rund ${dm(round(Vf, 2))}$ dm³.', 'Die Behauptung ist richtig, weil $f$ eine quadratische Funktion ist.',
                   f'Die Behauptung ist falsch: Das Zylindervolumen ist mit rund ${dm(round(Vz * 1.3, 2))}$ dm³ größer.', 'Die Behauptung lässt sich ohne Kenntnis von $h$ nicht überprüfen.']))
    L = lambda s: f'$L_1 = {s}$'
    o.update(four('c1', L('2 \\cdot \\sqrt{\\left(\\frac{h}{2}\\right)^2 + (R - r)^2}'), [L('\\sqrt{h^2 + (R - r)^2}'), L('2 \\cdot \\sqrt{h^2 + (R - r)^2}'), L('2 \\cdot \\left(\\frac{h}{2} + R - r\\right)'), L('2 \\cdot \\sqrt{\\left(\\frac{h}{2}\\right)^2 + (R + r)^2}')]))
    p = de(abs(e) * 100)
    o.update(four('c2', f'Die Abschätzung $L_1$ ist um {p} % kürzer als die tatsächliche Länge $L$.',
                  [f'Die Abschätzung $L_1$ ist um {p} % länger als die tatsächliche Länge $L$.', f'Die tatsächliche Länge $L$ ist um {p} % kürzer als $L_1$.', f'Die Abschätzung weicht um {de(abs(e))} dm von $L$ ab.', f'Die Abschätzung $L_1$ ist um {de(abs(e))} % kürzer als $L$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sedimente (HTL)
T = Alt('bhs-2022-PT1-B-HTL-sedimente', 'sedimente-sinkgeschwindigkeit-dgl-gleichgewicht-loesung', 'Sedimente: Sinkgeschwindigkeit als Differenzialgleichung (Gleichgewicht, allgemeine und spezielle Lösung)',
        ['teil b', 'differenzialgleichung', 'trennen-der-variablen', 'anfangswertproblem'], grade=13, diff=2, mins=12)
T.context = 'Die Sinkgeschwindigkeit $v$ (in m/s) eines Teilchens in einer Flüssigkeit wird durch $\\frac{dv}{dt} = [[o.a]] - [[o.b]] \\cdot v$ beschrieben ($t$ in s).'
T.mc('a1', ['B-HTL 4.6', 'A4 4.3'], 'Bei welcher Sinkgeschwindigkeit ist die Beschleunigung null?', '$\\frac{dv}{dt} = 0$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.6'], 'Welche Funktion ist die allgemeine Lösung (mit $C \\in \\mathbb{R}$)?', '$\\int \\frac{dv}{[[o.a]] - [[o.b]] v} = \\int dt$', '[[o.a2A]]')
T.mc('a3', ['B-HTL 4.6'], 'Welche Lösung erfüllt $v(0) = [[o.v0]]$?', 'Anfangsbedingung einsetzen', '[[o.a3A]]')
V = []
for a, b, v0 in grid([10, 6, 12, 8, 15], [20, 15, 30, 25, 40], [0.2, 0.1, 0.8, 0, 1]):
    ve = a / b
    if abs(v0 - ve) < 1e-9:
        continue
    o = dict(a=a, b=b, v0=dm(v0))
    m = lambda x: f'${dm(round(x, 4))}$ m/s'
    o.update(four('a1', m(ve), [m(b / a), m(a), m(2 * a / b), m(a * b / 100)]))
    g = lambda s: f'$v(t) = {s}$'
    o.update(four('a2', g(f'{dm(round(ve, 4))} + C \\cdot e^{{-{b} t}}'), [g(f'{dm(round(ve, 4))} + C \\cdot e^{{{b} t}}'), g(f'{a} + C \\cdot e^{{-{b} t}}'), g(f'C \\cdot e^{{-{b} t}}'), g(f'{dm(round(ve, 4))} \\cdot t + C')]))
    C = v0 - ve
    sp = lambda c: g(f'{dm(round(ve, 4))} {"+" if c >= 0 else "-"} {dm(round(abs(c), 4))} \\cdot e^{{-{b} t}}')
    o.update(four('a3', sp(C), [sp(-C), sp(v0), sp(v0 + ve), g(f'{dm(round(ve, 4))} \\cdot e^{{-{b} t}} + {dm(v0)}')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Seminarprüfungen (HAK)
T = Alt('bhs-2022-PT1-B-HAK-seminarprüfungen', 'seminarpruefungen-gozinto-bedarfsvektor-vorbereitungszeit-matrixformate', 'Seminarprüfungen: Gozinto-Verflechtung, Bedarfsvektor, Vorbereitungszeit und Matrixformate',
        ['teil b', 'matrizen', 'gozinto-graph', 'bedarfsrechnung', 'matrizenmultiplikation'], grade=12, diff=2, mins=15)
T.context = 'Eine Professorin stellt Prüfungen aus leichten (L), mittleren (M) und schwierigen (S) Fragen zusammen (Niveaustufen A, B) und setzt sie in Einführungsseminaren (E) und Hauptseminaren (H) ein. $V_1 = [[o.V1]]$ (Zeilen L, M, S; Spalten A, B) gibt die Fragen je Prüfung an, $V_2 = [[o.V2]]$ (Zeilen A, B; Spalten E, H) die Prüfungen je Seminar.'
T.mc('a1', ['B-HAK 2.3'], 'Im Gozinto-Graphen gibt es keinen Pfeil von [[o.fr]] nach [[o.to]]. Was bedeutet das?', 'Eintrag 0 in $V_1$', '[[o.a1A]]')
T.mc('a3', ['B-HAK 2.1', 'B-HAK 2.3'], 'Im aktuellen Semester gibt es [[o.nE]] Einführungs- und [[o.nH]] Hauptseminare. Welcher Vektor $\\vec{a}$ beschreibt den Bedarf an leichten, mittleren und schwierigen Fragen?', '$\\vec{a} = V_1 \\cdot V_2 \\cdot \\begin{pmatrix} [[o.nE]] \\\\ [[o.nH]] \\end{pmatrix}$', '[[o.a3A]]')
T.mc('a4', ['B-HAK 2.1'], 'Die Vorbereitung einer leichten, mittleren bzw. schwierigen Frage dauert $t_1$, $t_2$ bzw. $t_3$ Minuten. Mit welcher Formel berechnet man die gesamte Vorbereitungszeit $t$?', 'Zeilenvektor mal Bedarfsvektor', '[[o.a4A]]')
T.mc('b1', ['B-HAK 2.2'], '$R$ ist eine $3 \\times 3$-, $S$ eine $2 \\times 3$- und $T$ eine $3 \\times 2$-Matrix. Welche Aussage trifft zu?', 'Spaltenanzahl links = Zeilenanzahl rechts', '[[o.b1A]]')
V = []
mx = lambda M: '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(str(v) for v in r) for r in M) + ' \\end{pmatrix}'
cv = lambda v: '\\begin{pmatrix} ' + ' \\\\ '.join(str(x) for x in v) + ' \\end{pmatrix}'
names = {'L': 'leichte', 'M': 'mittlere', 'S': 'schwierige'}
for V1, V2, (nE, nH) in grid([[[2, 1], [3, 2], [0, 2]], [[3, 1], [2, 2], [0, 3]], [[1, 0], [2, 1], [1, 3]], [[4, 2], [1, 3], [0, 1]]], [[[2, 3], [1, 3]], [[1, 2], [2, 2]], [[3, 1], [1, 2]]], [(4, 2), (3, 2), (5, 1), (2, 3)]):
    zero = [(i, j) for i in range(3) for j in range(2) if V1[i][j] == 0]
    if not zero:
        continue
    i, j = zero[0]
    fr, to = 'LMS'[i], 'AB'[j]
    A = [[sum(V1[r][k] * V2[k][c] for k in range(2)) for c in range(2)] for r in range(3)]
    a = [A[r][0] * nE + A[r][1] * nH for r in range(3)]
    o = dict(V1=mx(V1), V2=mx(V2), fr=fr, to=to, nE=nE, nH=nH)
    o.update(four('a1', f'Prüfungen der Niveaustufe {to} enthalten keine {names[fr]}n Fragen.',
                  [f'Es gibt keine {names[fr]}n Fragen.', f'Prüfungen der Niveaustufe {to} enthalten nur {names[fr]} Fragen.', f'{names[fr].capitalize()} Fragen werden nur in Hauptseminaren verwendet.', f'Prüfungen der Niveaustufe {to} werden in keinem Seminar eingesetzt.']))
    wrong_a = [[A[r][0] * nH + A[r][1] * nE for r in range(3)], [A[r][0] + A[r][1] for r in range(3)], [V1[r][0] * nE + V1[r][1] * nH for r in range(3)], [x + 2 for x in a]]
    o.update(four('a3', f'$\\vec{{a}} = {cv(a)}$', [f'$\\vec{{a}} = {cv(w)}$' for w in wrong_a]))
    o.update(four('a4', '$t = (t_1, t_2, t_3) \\cdot \\vec{a}$', ['$t = \\vec{a} \\cdot (t_1, t_2, t_3)$', '$t = (t_1 + t_2 + t_3) \\cdot \\vec{a}$', '$t = V_1 \\cdot (t_1, t_2, t_3)$', '$t = \\vec{a}^{\\,T} \\cdot \\vec{a} \\cdot (t_1 + t_2 + t_3)$']))
    o.update(four('b1', '$T \\cdot S$ ist eine $3 \\times 3$-Matrix.', ['$R \\cdot S$ ist eine $3 \\times 2$-Matrix.', '$R \\cdot T$ ist eine $2 \\times 3$-Matrix.', '$S \\cdot R$ ist eine $3 \\times 2$-Matrix.', '$S \\cdot T$ ist eine $3 \\times 3$-Matrix.']))
    V.append(o)
T.write(V)
skip('bhs-2022-PT1-B-BAFEP-kinderrätsel', 'im-srdp-pool', 'a und b im SRDP-Pool; c nur ein kurzes Gleichungssystem')
