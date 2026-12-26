"""Grafikgebundene Altmatura-Aufgaben (AHS Teil 1), jetzt mit gerenderten Graphen und Zeichenaufgaben:
Vektorpfeile einzeichnen, Punkte/Nullstellen markieren, Intervalle markieren und „Welcher Graph passt?“."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import dm  # noqa: E402
from grafik import GAlt, L, ffig, fn, place_graphs, yrange  # noqa: E402

R = random.Random(8080)


def grid(*lists, n=400):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def cubic_with_extrema(p, q, a, c):
    """f mit f'(x) = a·(x − p)(x − q): f(x) = a(x³/3 − (p+q)x²/2 + p q x) + c."""
    f = lambda x: a * (x ** 3 / 3 - (p + q) * x ** 2 / 2 + p * q * x) + c  # noqa: E731
    tex = f'{L(a / 3)} \\cdot x^3 + {L(-a * (p + q) / 2)} \\cdot x^2 + {L(a * p * q)} \\cdot x + {L(c)}'
    return f, tex


# ---------------------------------------------------------------- Vektorkonstruktion (a − b einzeichnen)
T = GAlt('ahs-2014-PT1-1-04', 'vektorkonstruktion-differenz-einzeichnen', 'Vektorkonstruktion',
         ['vektoren', 'vektorsubtraktion', 'zeichnen', 'grafik'], grade=9, diff=2, mins=3, calc=False)
T.construct('a1', 'AG 3.3', 'Die Abbildung zeigt zwei als Pfeile dargestellte Vektoren $\\vec{a}$ und $\\vec{b}$ und einen Punkt $P$.\n\n'
            'Zeichnen Sie einen Pfeil ein, der vom Punkt $P$ ausgeht und den Vektor $\\vec{a} - \\vec{b}$ darstellt. '
            'Setzen Sie dazu den Endpunkt des Pfeils.',
            '$\\vec{a} - \\vec{b} = \\vec{a} + (-\\vec{b})$: zuerst $\\vec{a}$ an $P$ anhängen, dann den Gegenvektor von $\\vec{b}$.',
            'Aus der Abbildung: $\\vec{a} = [[o.av]]$, $\\vec{b} = [[o.bv]]$, also $\\vec{a} - \\vec{b} = [[o.dv]]$. '
            'Der Pfeil führt von $P = ([[o.Px]] \\mid [[o.Py]])$ zum Punkt $([[o.a1x1]] \\mid [[o.a1y1]])$.',
            '    figures:\n' + ffig([], (-7, 7), (-7, 7),
                                    'Koordinatensystem mit dem Pfeil a von ([[o.Ax]]|[[o.Ay]]) nach ([[o.Ex]]|[[o.Ey]]), dem Pfeil b von ([[o.Bx]]|[[o.By]]) nach ([[o.Fx]]|[[o.Fy]]) und dem Punkt P = ([[o.Px]]|[[o.Py]]).',
                                    points=[('o.Px', 'o.Py', 'P')],
                                    arrows=[('o.Ax', 'o.Ay', 'o.Ex', 'o.Ey', 'a'), ('o.Bx', 'o.By', 'o.Fx', 'o.Fy', 'b')]),
            tol=0.35, snap=1, frm=('o.Px', 'o.Py'),
            mist=None)


def vec(x, y):
    return f'\\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}'


V = []
vs = [(x, y) for x in range(-4, 5) for y in range(-4, 5) if abs(x) + abs(y) >= 2 and (x, y) != (0, 0)]
for _ in range(4000):
    a, b = R.choice(vs), R.choice(vs)
    if a[0] * b[1] == a[1] * b[0]:
        continue
    d = (a[0] - b[0], a[1] - b[1])
    if abs(d[0]) + abs(d[1]) < 2:
        continue
    A = (R.randint(-6, 6), R.randint(-6, 6))
    B = (R.randint(-6, 6), R.randint(-6, 6))
    P = (R.randint(-6, 6), R.randint(-6, 6))
    E, F, Z = (A[0] + a[0], A[1] + a[1]), (B[0] + b[0], B[1] + b[1]), (P[0] + d[0], P[1] + d[1])
    pts = [A, B, P, E, F, Z]
    if any(abs(c) > 6 for p in pts for c in p) or len(set(pts)) < 6:
        continue
    # Pfeile sollen sich nicht überdecken: Startpunkte auseinander
    if math.dist(A, B) < 3 or math.dist(A, P) < 2 or math.dist(B, P) < 2:
        continue
    V.append(dict(Ax=A[0], Ay=A[1], Ex=E[0], Ey=E[1], Bx=B[0], By=B[1], Fx=F[0], Fy=F[1], Px=P[0], Py=P[1],
                  a1x1=Z[0], a1y1=Z[1], av=vec(*a), bv=vec(*b), dv=vec(*d)))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Vektoraddition (k·a + m·b einzeichnen)
T = GAlt('ahs-2014-PT2-1-04', 'vektoraddition-pfeil-einzeichnen', 'Vektoraddition',
         ['vektoren', 'vektoraddition', 'skalarmultiplikation', 'zeichnen', 'grafik'], grade=9, diff=2, mins=3, calc=False)
T.construct('a1', 'AG 3.3', 'Gegeben sind die beiden als Pfeile dargestellten Vektoren $\\vec{a}$ und $\\vec{b}$.\n\n'
            'Stellen Sie den Vektor $\\vec{s} = [[o.term]]$ als Pfeil dar, der im Punkt $S$ beginnt. Setzen Sie dazu den Endpunkt des Pfeils.',
            'Pfeile aneinanderhängen: $[[o.term]]$ – zuerst die Vielfachen von $\\vec{a}$, dann von $\\vec{b}$ an den jeweils letzten Endpunkt.',
            'Aus der Abbildung: $\\vec{a} = [[o.av]]$, $\\vec{b} = [[o.bv]]$, also $\\vec{s} = [[o.sv]]$. '
            'Der Pfeil führt von $S = ([[o.Sx]] \\mid [[o.Sy]])$ zum Punkt $([[o.a1x1]] \\mid [[o.a1y1]])$.',
            '    figures:\n' + ffig([], (-7, 7), (-7, 7),
                                    'Koordinatensystem mit dem Pfeil a von ([[o.Ax]]|[[o.Ay]]) nach ([[o.Ex]]|[[o.Ey]]), dem Pfeil b von ([[o.Bx]]|[[o.By]]) nach ([[o.Fx]]|[[o.Fy]]) und dem Startpunkt S = ([[o.Sx]]|[[o.Sy]]).',
                                    points=[('o.Sx', 'o.Sy', 'S')],
                                    arrows=[('o.Ax', 'o.Ay', 'o.Ex', 'o.Ey', 'a'), ('o.Bx', 'o.By', 'o.Fx', 'o.Fy', 'b')]),
            tol=0.35, snap=1, frm=('o.Sx', 'o.Sy'))
V = []
coefs = [(2, 1, '2 \\cdot \\vec{a} + \\vec{b}'), (1, 2, '\\vec{a} + 2 \\cdot \\vec{b}'), (2, -1, '2 \\cdot \\vec{a} - \\vec{b}'),
         (1, -2, '\\vec{a} - 2 \\cdot \\vec{b}'), (-1, 2, '2 \\cdot \\vec{b} - \\vec{a}'), (3, 1, '3 \\cdot \\vec{a} + \\vec{b}'),
         (-2, -1, '-2 \\cdot \\vec{a} - \\vec{b}'), (1, 3, '\\vec{a} + 3 \\cdot \\vec{b}')]
small = [(x, y) for x in range(-3, 4) for y in range(-3, 4) if 1 <= abs(x) + abs(y) <= 4]
for _ in range(6000):
    a, b = R.choice(small), R.choice(small)
    if a[0] * b[1] == a[1] * b[0]:
        continue
    k, m, term = R.choice(coefs)
    s = (k * a[0] + m * b[0], k * a[1] + m * b[1])
    if abs(s[0]) + abs(s[1]) < 2:
        continue
    A, B, S = [(R.randint(-6, 6), R.randint(-6, 6)) for _ in range(3)]
    E, F, Z = (A[0] + a[0], A[1] + a[1]), (B[0] + b[0], B[1] + b[1]), (S[0] + s[0], S[1] + s[1])
    pts = [A, B, S, E, F, Z]
    if any(abs(c) > 6 for p in pts for c in p) or len(set(pts)) < 6:
        continue
    if math.dist(A, B) < 3 or math.dist(A, S) < 2 or math.dist(B, S) < 2:
        continue
    V.append(dict(Ax=A[0], Ay=A[1], Ex=E[0], Ey=E[1], Bx=B[0], By=B[1], Fx=F[0], Fy=F[1], Sx=S[0], Sy=S[1],
                  a1x1=Z[0], a1y1=Z[1], term=term, av=vec(*a), bv=vec(*b), sv=vec(*s)))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Schnittpunkt zweier Funktionsgraphen
T = GAlt('ahs-2014-PT3-1-07', 'schnittpunkt-graph-und-gerade-markieren', 'Schnittpunkt zweier Funktionsgraphen',
         ['schnittpunkt', 'lineare funktion', 'quadratische funktion', 'zeichnen', 'grafik'], grade=9, diff=2, mins=3, calc=False)
T.construct('a1', 'FA 1.7', 'Gegeben sind der Graph einer Funktion $f$ und die Funktion $g$ mit der Gleichung $g(x) = [[o.gt]]$.\n\n'
            'Markieren Sie den Schnittpunkt der Graphen von $f$ und $g$ in der Abbildung.',
            'Zeichnen Sie den Graphen von $g$ (Achsenabschnitt und Steigung) gedanklich ein oder prüfen Sie die ganzzahligen Punkte von $f$, ob sie $g(x) = f(x)$ erfüllen.',
            'Der Punkt $([[o.a1x1]] \\mid [[o.a1y1]])$ liegt auf dem Graphen von $f$, und es gilt $g([[o.a1x1]]) = [[o.a1y1]]$. Er ist der einzige gemeinsame Punkt im dargestellten Bereich.',
            '    figures:\n' + ffig([fn('[[o.fx]]', 'f', domain=('o.d1', 'o.d2'))], ('o.x0', 'o.x1'), ('o.y0', 'o.y1'),
                                    'Graph der quadratischen Funktion f mit dem Scheitel ([[o.h]]|[[o.k]]), gezeichnet für [[o.d1]] ≤ x ≤ [[o.d2]].'),
            tol=0.3, snap=0.5)
V = []
for p, h, k, m, c in grid([0.5, 1, -0.5, -1], range(-3, 4), range(-2, 6), [-2, -1, 1, 2, 0.5, -0.5], range(-2, 7), n=20000):
    f = lambda x: p * (x - h) ** 2 + k  # noqa: E731
    # Schnittpunkte p(x-h)²+k = m x + c
    A, B, C = p, -2 * p * h - m, p * h * h + k - c
    D = B * B - 4 * A * C
    if D <= 0:
        continue
    roots = sorted([(-B - math.sqrt(D)) / (2 * A), (-B + math.sqrt(D)) / (2 * A)])
    ints = [r for r in roots if abs(r - round(r)) < 1e-9]
    if not ints:
        continue
    xs = round(R.choice(ints))
    other = roots[1] if abs(roots[0] - xs) < 1e-9 else roots[0]
    ys = m * xs + c
    if abs(ys - round(ys)) > 1e-9 or abs(other - xs) < 2 or xs == h:
        continue
    # Definitionsbereich: xs enthalten, anderer Schnittpunkt ausgeschlossen
    if other > xs:
        d1, d2 = xs - 3, min(xs + 2, math.floor(other - 0.6))
    else:
        d1, d2 = max(xs - 2, math.ceil(other + 0.6)), xs + 3
    if d2 - d1 < 3:
        continue
    y0, y1 = yrange(f, d1, d2, lo=min(0, ys), hi=max(0, ys), pad=0.08)
    if y1 - y0 > 15:
        continue
    gt = (f'{dm(m)} \\cdot x' if m not in (1, -1) else ('x' if m == 1 else '-x')) + (f' + {c}' if c > 0 else f' - {-c}' if c < 0 else '')
    fx = f'{L(p)} \\cdot (x - {L(h)})^2 + {L(k)}'
    V.append(dict(fx=fx, h=h, k=k, d1=d1, d2=d2, x0=min(d1, 0) - 1, x1=max(d2, 0) + 1, y0=y0, y1=y1, gt=gt, a1x1=xs, a1y1=round(ys)))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Negative erste Ableitung (Intervall markieren)
T = GAlt('ahs-2014-PT3-1-16', 'negative-erste-ableitung-intervall-markieren', 'Negative erste Ableitung',
         ['ableitung', 'monotonie', 'intervall', 'zeichnen', 'grafik'], grade=11, diff=2, mins=3, calc=False)
T.construct('a1', 'AN 3.3', 'In der Abbildung ist der Graph einer Funktion $f$ im Intervall $[ [[o.d1]]; [[o.d2]] ]$ dargestellt. '
            'An der Stelle $x = [[o.q]]$ hat $f$ ein lokales Minimum.\n\n'
            'Markieren Sie auf der $x$-Achse das Intervall aller Stellen $x$, für die $f\'(x) < 0$ gilt.',
            '$f\'(x) < 0$ bedeutet: $f$ ist dort streng monoton fallend. Von welcher Stelle bis zu welcher Stelle fällt der Graph?',
            '$f$ fällt zwischen dem lokalen Maximum bei $x = [[o.a1x1]]$ und dem lokalen Minimum bei $x = [[o.a1x2]]$, also $f\'(x) < 0$ für $x \\in ( [[o.a1x1]]; [[o.a1x2]] )$.',
            '    figures:\n' + ffig([fn('[[o.fx]]', 'f', domain=('o.d1', 'o.d2'))], ('o.x0', 'o.x1'), ('o.y0', 'o.y1'),
                                    'Graph von f für [[o.d1]] ≤ x ≤ [[o.d2]] mit einem lokalen Maximum bei x = [[o.a1x1]] und einem lokalen Minimum bei x = [[o.q]].'),
            mode='interval', tol=0.4, snap=0.5)
V = []
for p, w, a, c in grid(range(-4, 5), [3, 4, 5, 6], [0.15, 0.2, 0.25, 0.3, 0.4, 0.5], range(-2, 4)):
    q = p + w
    a = a * (6 / w) ** 2 / 4
    f, tex = cubic_with_extrema(p, q, a, c)
    d1, d2 = p - R.choice([2, 3]), q + R.choice([2, 3])
    y0, y1 = yrange(f, d1, d2, lo=0)
    if y1 - y0 > 14 or y1 - y0 < 4:
        continue
    V.append(dict(fx=tex, p=p, q=q, d1=d1, d2=d2, x0=min(d1, 0) - 1, x1=max(d2, 0) + 1, y0=y0, y1=y1,
                  a1x1=p, a1y1=0, a1x2=q, a1y2=0))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Grafisch differenzieren (Nullstellen von f′ markieren)
T = GAlt('ahs-2017-PT1-1-17', 'grafisch-differenzieren-nullstellen-ableitung', 'Grafisch differenzieren',
         ['ableitung', 'grafisch differenzieren', 'extremstellen', 'zeichnen', 'grafik'], grade=11, diff=2, mins=3, calc=False)
T.construct('a1', 'AN 3.2', 'Gegeben ist der Graph einer Polynomfunktion dritten Grades $f$.\n\n'
            'Markieren Sie in der Abbildung die Nullstellen der Ableitungsfunktion $f\'$ (als Punkte auf der $x$-Achse).',
            'An den Nullstellen von $f\'$ hat der Graph von $f$ eine waagrechte Tangente.',
            'Der Graph von $f$ hat bei $x = [[o.a1x1]]$ und $x = [[o.a1x2]]$ lokale Extrempunkte (waagrechte Tangente). '
            'Daher sind $([[o.a1x1]] \\mid 0)$ und $([[o.a1x2]] \\mid 0)$ die Nullstellen von $f\'$.',
            '    figures:\n' + ffig([fn('[[o.fx]]', 'f')], ('o.x0', 'o.x1'), ('o.y0', 'o.y1'),
                                    'Graph einer Polynomfunktion dritten Grades mit lokalen Extremstellen bei x = [[o.a1x1]] und x = [[o.a1x2]].'),
            n=2, tol=0.35, snap=0.5)
V = []
for p, w, a, c in grid(range(-4, 3), [2, 3, 4, 5], [0.3, 0.5, -0.3, -0.5, 0.8, -0.8], range(-3, 4)):
    q = p + w
    a = a * (4 / w) ** 2
    f, tex = cubic_with_extrema(p, q, a, c)
    x0, x1 = min(p - 2, -1), max(q + 2, 1)
    y0, y1 = yrange(lambda x: max(min(f(x), 8), -8), x0, x1, lo=0)
    V.append(dict(fx=tex, x0=x0, x1=x1, y0=y0, y1=y1, a1x1=p, a1y1=0, a1x2=q, a1y2=0))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Graph einer Ableitungsfunktion (Auswahl)
T = GAlt('ahs-2014-PT3-1-15', 'graph-ableitungsfunktion-auswaehlen', 'Graph einer Ableitungsfunktion',
         ['ableitung', 'grafisch differenzieren', 'wendepunkt', 'graph', 'grafik'], grade=11, diff=3, mins=3, calc=False)
T.graphmc('a1', 'AN 3.2', 'Die erste Abbildung zeigt den Graphen einer Polynomfunktion $f$ dritten Grades mit dem Wendepunkt $W$.\n\n'
          'Welcher der Graphen 1 bis 4 ist der Graph der Ableitungsfunktion $f\'$? Kreuzen Sie den zutreffenden Graphen an.',
          'An Extremstellen von $f$ ist $f\' = 0$; an der Wendestelle hat $f\'$ einen Extremwert. Wo $f$ steigt, ist $f\' > 0$.',
          '$f\'$ hat Nullstellen an den Extremstellen von $f$ und einen Extremwert an der Wendestelle $x = [[o.w]]$; daher passt [[o.a1A]].',
          ffig([fn('[[o.fx]]', 'f')], ('o.x0', 'o.x1'), ('o.y0', 'o.y1'), 'Graph von f mit Wendepunkt W = ([[o.w]]|[[o.c]]).',
               points=[('o.w', 'o.c', 'W')]),
          ('o.x0', 'o.x1'), ('o.gy0', 'o.gy1'), 'Möglicher Graph der Ableitungsfunktion', label="f'")
V = []
for w, s, a, c in grid(range(-2, 3), [1, 1.5, 2, 2.5], [0.25, 0.5, -0.25, -0.5], range(-1, 3)):
    # f(x) = a (x−w)^3 − 3 a s² (x−w) + c  → Extrema bei w ± s, f'(x) = 3a((x−w)² − s²)
    f = lambda x: a * (x - w) ** 3 - 3 * a * s * s * (x - w) + c  # noqa: E731
    fx = f'{L(a)} \\cdot (x - {L(w)})^3 + {L(-3 * a * s * s)} \\cdot (x - {L(w)}) + {L(c)}'
    d = f'{L(3 * a)} \\cdot ((x - {L(w)})^2 - {L(s * s)})'
    wrong = [f'{L(-3 * a)} \\cdot ((x - {L(w)})^2 - {L(s * s)})',  # gespiegelt
             f'{L(6 * a)} \\cdot (x - {L(w)})',  # zweite Ableitung
             f'{L(3 * a)} \\cdot ((x - {L(w + R.choice([-2, 2]))})^2 - {L(s * s)})']  # verschobene Extremstelle
    x0, x1 = w - s - 2, w + s + 2
    y0, y1 = yrange(lambda x: max(min(f(x), 8), -8), x0, x1, lo=0)
    g = lambda x: 3 * a * ((x - w) ** 2 - s * s)  # noqa: E731
    gy0, gy1 = yrange(lambda x: max(min(g(x), 9), -9), x0, x1, lo=0)
    v = dict(fx=fx, w=w, c=c, x0=x0, x1=x1, y0=y0, y1=y1, gy0=gy0, gy1=gy1)
    V.append(place_graphs(v, 'a1', d, wrong, R))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Den Graphen einer Polynomfunktion skizzieren (Auswahl)
T = GAlt('ahs-2015-PT1-1-09', 'graph-polynomfunktion-aus-eigenschaften-auswaehlen', 'Den Graphen einer Polynomfunktion skizzieren',
         ['polynomfunktion', 'monotonie', 'extremstellen', 'graph', 'grafik'], grade=11, diff=2, mins=3, calc=False)
T.graphmc('a1', 'AN 3.3', 'Eine Polynomfunktion $f$ hat folgende Eigenschaften:\n\n'
          '- $f$ ist für $x \\leq 0$ streng monoton steigend.\n'
          '- $f$ ist im Intervall $[0; [[o.m]]]$ streng monoton fallend.\n'
          '- $f$ ist für $x \\geq [[o.m]]$ streng monoton steigend.\n'
          '- Der Punkt $P = (0 \\mid [[o.y0]])$ ist ein lokales Maximum (Hochpunkt).\n'
          '- Die Stelle $[[o.m]]$ ist eine Nullstelle.\n\n'
          'Welcher der Graphen 1 bis 4 passt zu allen Eigenschaften? Kreuzen Sie den zutreffenden Graphen an.',
          'Prüfen Sie für jeden Graphen: Hochpunkt genau bei $(0 \\mid [[o.y0]])$? Tiefpunkt bei $x = [[o.m]]$ auf der $x$-Achse?',
          'Nur [[o.a1A]] hat den Hochpunkt $(0 \\mid [[o.y0]])$, fällt bis $x = [[o.m]]$ und berührt dort die $x$-Achse (Tiefpunkt und Nullstelle).',
          '', ('o.x0', 'o.x1'), ('o.gy0', 'o.gy1'), 'Möglicher Graph von f')
V = []
for y0, m in grid([1, 2, 3, 1.5], [2, 3, 4]):
    base = lambda k, y=y0: f'{L(y)} \\cdot (2 \\cdot ((x)/{L(k)})^3 - 3 \\cdot ((x)/{L(k)})^2 + 1)'  # noqa: E731
    correct = base(m)
    pool = [base(m) + f' + {L(y0 / 2)}',  # Nullstelle fehlt
            base(m - 1),  # Tiefpunkt zu früh
            correct.replace('(x)', f'(x - 1)'),  # Hochpunkt verschoben
            f'{L(y0)} \\cdot (-2 \\cdot (x/{L(m)})^3 + 3 \\cdot (x/{L(m)})^2)']  # Tief- und Hochpunkt vertauscht
    for wrong in itertools.combinations(pool, 3):
        v = dict(y0=dm(y0), m=m, x0=-2, x1=m + 1, gy0=-3, gy1=math.ceil(y0) + 2)
        V.append(place_graphs(v, 'a1', correct, list(wrong), R))
T.write(V)

# ---------------------------------------------------------------- Bewegung (Zeit-Weg-Graph auswählen)
T = GAlt('ahs-2015-PT2-1-07', 'bewegung-zeit-weg-graph-auswaehlen', 'Bewegung',
         ['zeit-weg-funktion', 'beschleunigung', 'kruemmung', 'graph', 'grafik'], grade=11, diff=3, mins=4, calc=False)
pieces = lambda i: [fn(f'[[o.a1G{i}p{j}]]', 's', domain=dom) for j, dom in enumerate([(0, 3), (3, 6), (6, 10)], 1)]  # noqa: E731
gfigs = ''.join(ffig(pieces(i), (0, 10), (0, 'o.ymax'), f'Möglicher Zeit-Weg-Graph (Graph {i})', caption=f'Graph {i}', ylabel='s(t)')
                for i in range(1, 5))
T.mc('a1', 'AN 3.3', 'Ein Körper wird entlang einer Geraden bewegt. Die Entfernungen des Körpers (in Metern) vom Ausgangspunkt nach $t$ Sekunden sind:\n\n'
     '| Zeit (in s) | $0$ | $3$ | $6$ | $10$ |\n|---|---|---|---|---|\n| Weg (in m) | $0$ | $[[o.s1]]$ | $[[o.s2]]$ | $[[o.s3]]$ |\n\n'
     'Der Bewegungsablauf hat folgende Eigenschaften:\n\n'
     '- (positive) Beschleunigung im Zeitintervall $[0; 3)$ aus dem Stillstand bei $t = 0$\n'
     '- konstante Geschwindigkeit im Zeitintervall $[3; 6]$\n'
     '- Bremsen (negative Beschleunigung) im Zeitintervall $(6; 10]$ bis zum Stillstand bei $t = 10$\n\n'
     'Welcher der Graphen 1 bis 4 kann die Zeit-Weg-Funktion $s$ darstellen? Kreuzen Sie den zutreffenden Graphen an.',
     'Beschleunigen: Graph links gekrümmt (wird steiler). Konstante Geschwindigkeit: geradlinig. Bremsen: rechts gekrümmt, am Ende waagrecht.',
     '[[o.a1A]] geht durch alle Tabellenpunkte, ist zuerst links gekrümmt mit waagrechter Tangente bei $t = 0$, dann geradlinig und schließlich rechts gekrümmt mit waagrechter Tangente bei $t = 10$.',
     figs='    figures:\n' + gfigs)
V = []
for s1, v, s3add in grid([10, 15, 20, 25], [5, 8, 10, 12], [8, 10, 12, 15, 20]):
    s2, s3 = s1 + 3 * v, s1 + 3 * v + s3add
    conv1 = f'{L(s1 / 9)} \\cdot x^2'
    conc1 = f'{L(s1)} - {L(s1 / 9)} \\cdot (3 - x)^2'
    lin1 = f'{L(s1 / 3)} \\cdot x'
    mid = f'{L(s1)} + {L(v)} \\cdot (x - 3)'
    conc3 = f'{L(s3)} - {L((s3 - s2) / 16)} \\cdot (10 - x)^2'
    conv3 = f'{L(s2)} + {L((s3 - s2) / 16)} \\cdot (x - 6)^2'
    lin3 = f'{L(s2)} + {L((s3 - s2) / 4)} \\cdot (x - 6)'
    correct = (conv1, mid, conc3)
    wrong = [(conc1, mid, conv3), (lin1, mid, lin3), (conv1, mid, conv3), (conc1, mid, conc3)]
    for drop in range(4):
        ws = [w for i, w in enumerate(wrong) if i != drop]
        exprs = [correct] + ws
        order = list(range(4))
        R.shuffle(order)
        d = dict(s1=s1, s2=s2, s3=s3, ymax=s3 + 10)
        for slot, k in enumerate(order, 1):
            for j in range(3):
                d[f'a1G{slot}p{j + 1}'] = exprs[k][j]
        for k, key in enumerate('ABCD'):
            d[f'a1{key}'] = f'Graph {order.index(k) + 1}'
        V.append(d)
T.write(V)
