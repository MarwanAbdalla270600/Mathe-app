"""Altmatura-Aufgaben, die im Original Zeichenaufgaben sind und bisher als Auswahl umgedeutet waren –
jetzt wieder als Zeichenaufgabe (Gerade einzeichnen, Vektorpfeil einzeichnen). Die Dateien werden
markiert (`# grafik:`), damit die alten Generatoren (t1903.py, t2502.py) sie nicht zurückbauen."""
import math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import dm  # noqa: E402
from grafik import GAlt, ffig  # noqa: E402

R = random.Random(8083)
LOCK = 'altmatura/g03.py'

# ---------------------------------------------------------------- Graph zeichnen (lineare Funktion, Gerade einzeichnen)
T = GAlt('ahs-2019-PT3-1-09', 'lineare-funktion-aus-steigung-und-punkt', 'Graph zeichnen',
         ['typ 1', 'lineare-funktion', 'funktionsgleichung', 'steigung', 'zeichnen', 'grafik'], grade=9, diff=1, calc=False)
T.lock = LOCK
T.version = 2
T.construct('a1', 'FA 2.2', 'Von einer linearen Funktion $f$ sind folgende Eigenschaften bekannt:\n\n'
            '- Die Steigung von $f$ ist $[[o.k]]$.\n- Der Funktionswert von $f$ an der Stelle $[[o.x0]]$ ist $[[o.y0]]$.\n\n'
            'Zeichnen Sie den Graphen von $f$ im Koordinatensystem ein. Setzen Sie dazu zwei Punkte, durch die der Graph verläuft.',
            'Der Punkt $([[o.x0]] \\mid [[o.y0]])$ liegt auf dem Graphen. Von dort aus: [[o.step]].',
            'Der Graph verläuft durch $([[o.x0]] \\mid [[o.y0]])$ und – mit der Steigung $[[o.k]]$ – z. B. durch $([[o.x2]] \\mid [[o.y2]])$. '
            'Funktionsgleichung: $f(x) = [[o.k]] \\cdot x [[o.ds]]$.',
            '    figures:\n' + ffig([], (-7, 7), (-7, 7), 'Leeres Koordinatensystem von −7 bis 7 auf beiden Achsen.'),
            mode='line', tol=0.35, snap=0.5)
V = []
for p, q in [(1, 1), (-1, 1), (2, 1), (-2, 1), (1, 2), (-1, 2), (3, 2), (-3, 2), (1, 4), (-1, 4), (3, 4), (-3, 4), (2, 5), (-2, 5), (1, 3), (-1, 3), (2, 3), (-2, 3)]:
    k = p / q
    for _ in range(8):
        x0, y0 = R.randint(-4, 4), R.randint(-4, 4)
        d = y0 - k * x0
        xs = [x for x in range(-7, 8) if abs(k * x + d) <= 6.5 and (x - x0) % q == 0]
        if len(xs) < 2 or xs[-1] - xs[0] < 4:
            continue
        a, b = xs[0], xs[-1]
        x2 = x0 + q if x0 + q <= 7 and abs(k * (x0 + q) + d) <= 7 else x0 - q
        ktx = dm(k) if q in (1, 2, 4, 5) else f'\\frac{{{p}}}{{{q}}}' if p > 0 else f'-\\frac{{{-p}}}{{{q}}}'
        step = (f'{q} nach rechts und {abs(p)} nach {"oben" if p > 0 else "unten"}' if q > 1
                else f'1 nach rechts und {abs(p)} nach {"oben" if p > 0 else "unten"}')
        ds = '' if abs(d) < 1e-9 else (f'+ {dm(round(d, 3))}' if d > 0 else f'- {dm(round(-d, 3))}')
        if q == 3 and abs(d * 3 - round(d * 3)) < 1e-9 and abs(d - round(d)) > 1e-9:
            ds = ('+ ' if d > 0 else '- ') + f'\\frac{{{abs(round(d * 3))}}}{{3}}'
        V.append(dict(k=ktx, x0=x0, y0=y0, x2=x2, y2=dm(round(k * x2 + d, 3)), step=step, ds=ds,
                      a1x1=a, a1y1=round(k * a + d, 6), a1x2=b, a1y2=round(k * b + d, 6)))
T.write(V)

# ---------------------------------------------------------------- Einzeichnen eines Vektors (normal, gleich lang)
T = GAlt('ahs-2025-PT2-1-05', 'normalvektor-gleich-lang-endpunkt', 'Einzeichnen eines Vektors',
         ['typ 1', 'vektoren', 'normalvektor', 'betrag', 'zeichnen', 'grafik'], grade=10, diff=2, calc=False)
T.lock = LOCK
T.version = 2
T.construct('a1', 'AG 3.5', 'In der Abbildung sind der Vektor $\\vec{a}$ sowie der Punkt $P$ dargestellt. Für einen Vektor $\\vec{b}$ gilt:\n\n'
            '- $\\vec{a}$ und $\\vec{b}$ haben die gleiche Länge.\n- $\\vec{a} \\cdot \\vec{b} = 0$\n\n'
            'Zeichnen Sie einen möglichen Vektor $\\vec{b}$ als Pfeil ausgehend von $P$ ein. Setzen Sie dazu den Endpunkt des Pfeils.',
            'Ein Normalvektor gleicher Länge zu $\\begin{pmatrix} a_1 \\\\ a_2 \\end{pmatrix}$ ist $\\begin{pmatrix} -a_2 \\\\ a_1 \\end{pmatrix}$ (oder sein Gegenvektor).',
            'Aus der Abbildung: $\\vec{a} = [[o.av]]$. Möglich sind $\\vec{b} = [[o.bv]]$ (Endpunkt $([[o.a1x1]] \\mid [[o.a1y1]])$) '
            'oder $\\vec{b} = [[o.cv]]$ (Endpunkt $([[o.a1ax1]] \\mid [[o.a1ay1]])$).',
            '    figures:\n' + ffig([], (-7, 7), (-7, 7),
                                    'Koordinatensystem mit dem Pfeil a von ([[o.Ax]]|[[o.Ay]]) nach ([[o.Ex]]|[[o.Ey]]) und dem Punkt P = ([[o.Px]]|[[o.Py]]).',
                                    points=[('o.Px', 'o.Py', 'P')], arrows=[('o.Ax', 'o.Ay', 'o.Ex', 'o.Ey', 'a')]),
            tol=0.35, snap=1, frm=('o.Px', 'o.Py'), alt=True)


def vec(x, y):
    return f'\\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}'


V = []
for _ in range(5000):
    a = (R.randint(-4, 4), R.randint(-4, 4))
    if abs(a[0]) + abs(a[1]) < 3 or 0 in a and abs(a[0] + a[1]) < 3:
        continue
    b, c = (-a[1], a[0]), (a[1], -a[0])
    A, P = (R.randint(-6, 6), R.randint(-6, 6)), (R.randint(-6, 6), R.randint(-6, 6))
    E, Z1, Z2 = (A[0] + a[0], A[1] + a[1]), (P[0] + b[0], P[1] + b[1]), (P[0] + c[0], P[1] + c[1])
    if any(abs(v) > 6 for pt in (A, E, P, Z1, Z2) for v in pt) or math.dist(A, P) < 3 or math.dist(E, P) < 2:
        continue
    V.append(dict(Ax=A[0], Ay=A[1], Ex=E[0], Ey=E[1], Px=P[0], Py=P[1], av=vec(*a), bv=vec(*b), cv=vec(*c),
                  a1x1=Z1[0], a1y1=Z1[1], a1ax1=Z2[0], a1ay1=Z2[1]))
    if len(V) >= 60:
        break
T.write(V)
