"""Altmatura-Aufgaben, die im Original Zeichenaufgaben sind („Zeichnen Sie … ein“) und bisher als
Auswahl umgedeutet waren – jetzt wieder im Koordinatensystem: Punkt setzen, Pfeil einzeichnen,
Graph (Gerade) einzeichnen. Markiert mit `# grafik:`, damit die alten Generatoren sie nicht zurückbauen."""
import math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import dm  # noqa: E402
from grafik import GAlt, ffig, fn  # noqa: E402

R = random.Random(8084)
LOCK = 'altmatura/g04.py'


def vec(x, y):
    return f'\\begin{{pmatrix}} {dm(x)} \\\\ {dm(y)} \\end{{pmatrix}}'


def task(ref, slug, title, tags, grade, diff):
    T = GAlt(ref, slug, title, tags + ['zeichnen', 'grafik'], grade=grade, diff=diff, calc=False)
    T.lock = LOCK
    T.version = 2
    return T


# ---------------------------------------------------------------- 2026-PT1-08 Geschwindigkeit eines Körpers (Punkt einzeichnen)
T = task('ahs-2026-PT1-1-08', 'geschwindigkeit-lineare-funktion-zwischenwert', 'Geschwindigkeit eines Körpers',
         ['typ 1', 'lineare-funktion', 'geschwindigkeit', 'funktionswert'], 9, 1)
T.construct('a1', 'FA 2.2', 'Die Geschwindigkeit eines bestimmten Körpers in Abhängigkeit von der Zeit $t$ kann modellhaft durch die lineare Funktion $v$ '
            'mit $v(t) = a \\cdot t + b$ mit $a, b \\in \\mathbb{R}$ beschrieben werden ($t$ in s mit $t = 0$ für den Beginn der Bewegung, $v(t)$ in m/s).\n\n'
            '- Nach $[[o.t1]]$ s hat der Körper eine Geschwindigkeit von $[[o.v1]]$ m/s.\n- Nach $[[o.t2]]$ s hat der Körper eine Geschwindigkeit von $[[o.v2]]$ m/s.\n\n'
            'Zeichnen Sie im nachstehenden Koordinatensystem den Punkt $P = ([[o.t3]] \\mid v([[o.t3]]))$ ein.',
            'Die Geschwindigkeit ändert sich pro Sekunde um $\\frac{[[o.v2]] - [[o.v1]]}{[[o.t2]] - [[o.t1]]}$ m/s.',
            '$a = \\frac{[[o.v2]] - [[o.v1]]}{[[o.t2]] - [[o.t1]]} = [[o.a]]$, $b = [[o.b]]$, also $v([[o.t3]]) = [[o.a1y1]]$ und $P = ([[o.t3]] \\mid [[o.a1y1]])$.',
            '    figures:\n' + ffig([], (0, 5), (0, 'o.ym'), 'Leeres Koordinatensystem: t in s von 0 bis 5, v(t) in m/s von 0 bis [[o.ym]].',
                                    xlabel='t in s', ylabel='v(t) in m/s'),
            tol=0.15, snap=0.5, toly=0.6, snapy=1)
V = []
for t1 in range(0, 4):
    for t2 in range(t1 + 1, 6):
        for a in [1, 2, 3, 4, 1.5, 2.5, -1, -2, -3]:
            for b in range(4, 26, 2):
                for t3 in [x / 2 for x in range(1, 11)]:
                    v1, v2, v3 = b + a * t1, b + a * t2, b + a * t3
                    if t3 in (t1, t2) or min(v1, v2, v3, b, b + 5 * a) < 1 or not float(v3).is_integer() or not float(v1).is_integer() or not float(v2).is_integer():
                        continue
                    ym = 5 * math.ceil((max(b, b + 5 * a) + 3) / 5)
                    if ym > 45:
                        continue
                    V.append(dict(t1=t1, t2=t2, v1=int(v1), v2=int(v2), t3=dm(t3), a=dm(a), b=b, ym=ym, a1x1=t3, a1y1=int(v3)))
R.shuffle(V)
T.write(V[:300])

# ---------------------------------------------------------------- 2026-PT1-04 Addition von Vektoren (Kraftpfeil einzeichnen)
T = task('ahs-2026-PT1-1-04', 'addition-von-vektoren-kraefte', 'Addition von Vektoren', ['typ 1', 'vektoren', 'vektoraddition', 'kraefte'], 10, 1)
T.construct('a1', 'AG 3.3', 'Die nachstehende Abbildung zeigt einen Körper mit dem Massenmittelpunkt $M$, der auf einer schrägen Unterlage liegt. '
            'Auf den Körper wirken die Schwerkraft $\\vec{F_G}$ und die Normalkraft $\\vec{F_N}$.\n\n'
            'Die Kraft $\\vec{F_S}$ ist die Summe der Schwerkraft und der Normalkraft.\n\n'
            'Zeichnen Sie den Vektor der Kraft $\\vec{F_S}$ ausgehend vom Punkt $M$ ein. Setzen Sie dazu den Endpunkt des Pfeils.',
            'Vektoren addieren: Pfeil von $\\vec{F_N}$ an die Spitze von $\\vec{F_G}$ hängen (oder komponentenweise addieren).',
            'Aus der Abbildung: $\\vec{F_G} = [[o.G]]$, $\\vec{F_N} = [[o.N]]$, also $\\vec{F_S} = [[o.S]]$. '
            'Der Pfeil führt von $M = ([[o.Mx]] \\mid [[o.My]])$ zum Punkt $([[o.a1x1]] \\mid [[o.a1y1]])$ – er zeigt entlang der schrägen Unterlage nach unten.',
            '    figures:\n' + ffig([], (-7, 7), (-7, 7),
                                    'Schräge Unterlage als Strecke, darauf der Punkt M = ([[o.Mx]]|[[o.My]]) mit dem Pfeil F_G nach unten bis ([[o.Gx]]|[[o.Gy]]) '
                                    'und dem Pfeil F_N normal zur Unterlage bis ([[o.Nx]]|[[o.Ny]]).',
                                    points=[('o.Mx', 'o.My', 'M')],
                                    arrows=[('o.Mx', 'o.My', 'o.Gx', 'o.Gy', 'FG'), ('o.Mx', 'o.My', 'o.Nx', 'o.Ny', 'FN')],
                                    segments=[('o.Ux', 'o.Uy', 'o.Wx', 'o.Wy')]),
            tol=0.35, snap=1, frm=('o.Mx', 'o.My'))
V = []
shapes = []
for (dx, dy), g in [((1, 1), 4), ((1, 1), 6), ((2, 1), 5), ((1, 2), 5), ((2, 1), 10)]:
    nn = dx * dx + dy * dy
    k = g * dx / nn  # F_N = k·(−dy, dx)
    N = (-dy * k, dx * k)
    if not all(float(c).is_integer() for c in N):
        continue
    for side in (1, -1):  # Unterlage fällt nach links bzw. rechts ab
        shapes.append(((side * dx, dy), (0, -g), (side * N[0], N[1])))
for _ in range(6000):
    d, G, N = R.choice(shapes)
    S = (G[0] + N[0], G[1] + N[1])
    M = (R.randint(-4, 4), R.randint(-2, 4))
    pts = [M, (M[0] + G[0], M[1] + G[1]), (M[0] + N[0], M[1] + N[1]), (M[0] + S[0], M[1] + S[1])]
    if any(abs(c) > 6.5 for p in pts for c in p):
        continue
    # Unterlage: Strecke durch M entlang d, auf die Zeichenfläche [−7; 7]² beschnitten
    lo, hi = -1e9, 1e9
    for m, dd in ((M[0], d[0]), (M[1], d[1])):
        if dd:
            t1, t2 = (-7 - m) / dd, (7 - m) / dd
            lo, hi = max(lo, min(t1, t2)), min(hi, max(t1, t2))
    U = (round(M[0] + lo * d[0], 3), round(M[1] + lo * d[1], 3))
    W = (round(M[0] + hi * d[0], 3), round(M[1] + hi * d[1], 3))
    V.append(dict(Mx=M[0], My=M[1], Gx=pts[1][0], Gy=pts[1][1], Nx=int(pts[2][0]), Ny=int(pts[2][1]),
                  Ux=U[0], Uy=U[1], Wx=W[0], Wy=W[1],
                  G=vec(*G), N=vec(int(N[0]), int(N[1])), S=vec(int(S[0]), int(S[1])), a1x1=int(pts[3][0]), a1y1=int(pts[3][1])))
T.write(V)

# ---------------------------------------------------------------- 2025-PT3-04 Vektoren in der Ebene (w = a·u − b·v einzeichnen)
T = task('ahs-2025-PT3-1-04', 'vektoren-ebene-linearkombination', 'Vektoren in der Ebene', ['typ 1', 'vektoren', 'linearkombination', 'pfeil'], 9, 1)
T.construct('a1', 'AG 3.3', 'In der Abbildung sind die Vektoren $\\vec{u}$ und $\\vec{v}$ mit $\\vec{u}, \\vec{v} \\in \\mathbb{R}^2$ sowie der Punkt $A$ dargestellt.\n\n'
            'Es gilt: $\\vec{w} = [[o.a]] \\cdot \\vec{u} - [[o.b]] \\cdot \\vec{v}$\n\n'
            'Zeichnen Sie den Vektor $\\vec{w}$ ausgehend vom Punkt $A$ ein. Setzen Sie dazu den Endpunkt des Pfeils.',
            'Lesen Sie $\\vec{u}$ und $\\vec{v}$ aus der Abbildung ab (Kästchen zählen) und rechnen Sie komponentenweise.',
            'Aus der Abbildung: $\\vec{u} = [[o.u]]$, $\\vec{v} = [[o.v]]$, also $\\vec{w} = [[o.w]]$. '
            'Der Pfeil führt von $A = ([[o.ax]] \\mid [[o.ay]])$ zum Punkt $([[o.a1x1]] \\mid [[o.a1y1]])$.',
            '    figures:\n' + ffig([], (0, 15), (0, 11),
                                    'Koordinatensystem von 0 bis 15 bzw. 0 bis 11 mit den Pfeilen u von ([[o.Ux]]|[[o.Uy]]) nach ([[o.Ex]]|[[o.Ey]]), '
                                    'v von ([[o.Vx]]|[[o.Vy]]) nach ([[o.Fx]]|[[o.Fy]]) und dem Punkt A = ([[o.ax]]|[[o.ay]]).',
                                    points=[('o.ax', 'o.ay', 'A')],
                                    arrows=[('o.Ux', 'o.Uy', 'o.Ex', 'o.Ey', 'u'), ('o.Vx', 'o.Vy', 'o.Fx', 'o.Fy', 'v')]),
            tol=0.35, snap=1, frm=('o.ax', 'o.ay'))
V = []
vs = [(x, y) for x in range(-3, 4) for y in range(-3, 4) if abs(x) + abs(y) >= 2]
for _ in range(20000):
    u, v = R.choice(vs), R.choice(vs)
    a, b = R.choice([1, 2, 3]), R.choice([1, 2])
    if u[0] * v[1] == u[1] * v[0]:
        continue
    w = (a * u[0] - b * v[0], a * u[1] - b * v[1])
    A = (R.randint(1, 14), R.randint(1, 10))
    Z = (A[0] + w[0], A[1] + w[1])
    Us = (R.randint(1, 13), R.randint(1, 9))
    Vs = (R.randint(1, 13), R.randint(1, 9))
    E, F = (Us[0] + u[0], Us[1] + u[1]), (Vs[0] + v[0], Vs[1] + v[1])
    pts = [A, Z, Us, Vs, E, F]
    if not all(0.5 <= p[0] <= 14.5 and 0.5 <= p[1] <= 10.5 for p in pts) or abs(w[0]) + abs(w[1]) < 3:
        continue
    if min(math.dist(A, Us), math.dist(A, Vs), math.dist(Us, Vs)) < 3 or len(set(pts)) < 6:
        continue
    V.append(dict(a=a, b=b, u=vec(*u), v=vec(*v), w=vec(*w), ax=A[0], ay=A[1], Ux=Us[0], Uy=Us[1], Ex=E[0], Ey=E[1],
                  Vx=Vs[0], Vy=Vs[1], Fx=F[0], Fy=F[1], a1x1=Z[0], a1y1=Z[1]))
    if len(V) >= 80:
        break
T.write(V)

# ---------------------------------------------------------------- 2018-PT1-04 Kräfte (vierten Kraftvektor einzeichnen)
T = task('ahs-2018-PT1-1-04', 'kraefte-gleichgewicht-vierter-vektor', 'Kräfte', ['typ 1', 'vektoren', 'vektoraddition', 'kräfte'], 10, 1)
T.construct('a1', 'AG 3.3', 'An einem Massenpunkt $M$ greifen drei Kräfte an. Diese sind durch die Vektoren $\\vec{a}$, $\\vec{b}$ und $\\vec{c}$ gegeben.\n\n'
            'Zeichnen Sie ausgehend von $M$ einen Kraftvektor $\\vec{d}$ so ein, dass die Summe aller vier Kräfte (in jeder Komponente) gleich null ist. '
            'Setzen Sie dazu den Endpunkt des Pfeils.',
            'Gesucht ist $\\vec{d} = -(\\vec{a} + \\vec{b} + \\vec{c})$: Pfeile aneinanderhängen und den Gegenvektor der Summe nehmen.',
            'Aus der Abbildung: $\\vec{a} = [[o.a]]$, $\\vec{b} = [[o.b]]$, $\\vec{c} = [[o.c]]$, also $\\vec{a} + \\vec{b} + \\vec{c} = [[o.s]]$ '
            'und $\\vec{d} = [[o.d]]$. Der Pfeil führt von $M = ([[o.Mx]] \\mid [[o.My]])$ zum Punkt $([[o.a1x1]] \\mid [[o.a1y1]])$.',
            '    figures:\n' + ffig([], (-7, 7), (-7, 7),
                                    'Massenpunkt M = ([[o.Mx]]|[[o.My]]) mit den Kraftpfeilen a bis ([[o.Ax]]|[[o.Ay]]), b bis ([[o.Bx]]|[[o.By]]) und c bis ([[o.Cx]]|[[o.Cy]]).',
                                    points=[('o.Mx', 'o.My', 'M')],
                                    arrows=[('o.Mx', 'o.My', 'o.Ax', 'o.Ay', 'a'), ('o.Mx', 'o.My', 'o.Bx', 'o.By', 'b'), ('o.Mx', 'o.My', 'o.Cx', 'o.Cy', 'c')]),
            tol=0.35, snap=1, frm=('o.Mx', 'o.My'))
V = []
vs = [(x, y) for x in range(-4, 5) for y in range(-4, 5) if abs(x) + abs(y) >= 2]
for _ in range(30000):
    a, b, c = R.choice(vs), R.choice(vs), R.choice(vs)
    s = (a[0] + b[0] + c[0], a[1] + b[1] + c[1])
    d = (-s[0], -s[1])
    if abs(d[0]) + abs(d[1]) < 2 or len({a, b, c, d}) < 4:
        continue
    # Pfeile sollen in verschiedene Richtungen zeigen
    ang = sorted(math.atan2(p[1], p[0]) for p in (a, b, c, d))
    if min(ang[i + 1] - ang[i] for i in range(3)) < 0.35:
        continue
    M = (R.randint(-2, 2), R.randint(-2, 2))
    ends = [(M[0] + p[0], M[1] + p[1]) for p in (a, b, c, d)]
    if any(abs(q) > 6.5 for e in ends for q in e):
        continue
    V.append(dict(Mx=M[0], My=M[1], Ax=ends[0][0], Ay=ends[0][1], Bx=ends[1][0], By=ends[1][1], Cx=ends[2][0], Cy=ends[2][1],
                  a=vec(*a), b=vec(*b), c=vec(*c), s=vec(*s), d=vec(*d), a1x1=ends[3][0], a1y1=ends[3][1]))
    if len(V) >= 80:
        break
T.write(V)

# ---------------------------------------------------------------- 2015-PT2-15 Stammfunktion einer konstanten Funktion (Graph von F einzeichnen)
T = task('ahs-2015-PT2-1-15', 'stammfunktion-konstante-funktion-durch-punkt', 'Stammfunktion einer konstanten Funktion',
         ['typ 1', 'stammfunktion', 'lineare funktion', 'integrationskonstante'], 12, 1)
T.context = 'In der nachstehenden Abbildung ist der Graph einer konstanten Funktion $f$ dargestellt.'
T.cfigs = ffig([fn('[[o.c]]', 'f')], (-4, 4), (-4, 4), 'Graph der konstanten Funktion f: waagrechte Gerade auf der Höhe [[o.cp]].', ylabel='f(x)', n=2)
T.construct('a1', 'AN 4.2', 'Der Graph einer Stammfunktion $F$ von $f$ verläuft durch den Punkt $P = ([[o.p]] \\mid [[o.q]])$.\n\n'
            'Zeichnen Sie den Graphen der Stammfunktion $F$ im nachstehenden Koordinatensystem ein. Setzen Sie dazu zwei Punkte, durch die der Graph verläuft.',
            'Eine Stammfunktion einer konstanten Funktion $f(x) = c$ ist linear: $F(x) = c \\cdot x + C$. Die Steigung von $F$ ist der Funktionswert von $f$.',
            'Aus der Abbildung: $f(x) = [[o.cd]]$. Also $F(x) = [[o.cd]] \\cdot x + C$; aus $F([[o.p]]) = [[o.q]]$ folgt $F(x) = [[o.Ft]]$. '
            'Der Graph ist die Gerade durch $P = ([[o.p]] \\mid [[o.q]])$ und $([[o.a1x2]] \\mid [[o.a1y2]])$.',
            '    figures:\n' + ffig([], (-4, 4), (-4, 4), 'Leeres Koordinatensystem für F von −4 bis 4 auf beiden Achsen.', ylabel='F(x)'),
            mode='line', tol=0.3, snap=0.5)
V = []
for c in [-3, -2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 3]:
    for p in range(-3, 4):
        for q in range(-3, 4):
            C = q - c * p
            xs = [x / 2 for x in range(-8, 9) if abs(c * x / 2 + C) <= 3.6]
            if len(xs) < 2 or xs[-1] - xs[0] < 1.5:
                continue
            x2 = max(xs, key=lambda x: abs(x - p))
            if abs(x2 - p) < 1:
                continue
            y2 = c * x2 + C
            Ft = (f'{dm(c)} \\cdot x' if c not in (1, -1) else ('x' if c == 1 else '-x')) + ('' if C == 0 else (f' + {dm(C)}' if C > 0 else f' - {dm(-C)}'))
            V.append(dict(c=dm(c).replace('{,}', '.'), cd=dm(c), cp=dm(c).replace('{,}', ','), p=p, q=q, Ft=Ft, a1x1=p, a1y1=q, a1x2=x2, a1y2=y2))
T.write(V)

# ---------------------------------------------------------------- 2023-PT2-08 Beschleunigung (Graph von v einzeichnen)
T = task('ahs-2023-PT2-1-08', 'gleichmaessige-beschleunigung-geschwindigkeitsgraph', 'Beschleunigung',
         ['typ 1', 'lineare-funktion', 'beschleunigung', 'geschwindigkeit'], 9, 1)
T.construct('a1', 'FA 2.2', 'Ein Fahrzeug bewegt sich mit einer Geschwindigkeit von $[[o.v0]]$ m/s auf einer geradlinig verlaufenden Strecke vorwärts. '
            'Ab dem Zeitpunkt $t = 0$ [[o.verb]] es $[[o.T]]$ s lang gleichmäßig mit $[[o.a]]$ m/s². Die Richtung der Bewegung bleibt unverändert.\n\n'
            'Die Funktion $v$ beschreibt die Geschwindigkeit des Fahrzeugs (in m/s) nach $t$ Sekunden im Zeitintervall $\\lbrack 0; [[o.T]] \\rbrack$.\n\n'
            'Zeichnen Sie im nachstehenden Koordinatensystem den Graphen von $v$ ein. Setzen Sie dazu zwei Punkte, durch die der Graph verläuft.',
            'Gleichmäßige Beschleunigung heißt: $v$ ist linear. Der Graph beginnt bei $(0 \\mid [[o.v0]])$; pro Sekunde ändert sich $v$ um $[[o.a]]$ m/s.',
            '$v(t) = [[o.v0]] [[o.pm]] [[o.a]] \\cdot t$. Der Graph ist die Strecke von $(0 \\mid [[o.v0]])$ bis $([[o.T]] \\mid [[o.a1y2]])$.',
            '    figures:\n' + ffig([], (0, 'o.T'), (0, 'o.ym'), 'Leeres Koordinatensystem: t in s von 0 bis [[o.T]], v(t) in m/s von 0 bis [[o.ym]].',
                                    xlabel='t in s', ylabel='v(t) in m/s'),
            mode='line', tol=0.12, snap=0.5, toly=0.8, snapy=1)
V = []
for v0 in range(8, 31, 2):
    for a in [1, 1.5, 2, 2.5, 3, 4]:
        for T_ in [4, 5, 6]:
            for acc in (True, False):
                v1 = v0 + a * T_ if acc else v0 - a * T_
                if v1 < 1 or not float(v1).is_integer():
                    continue
                ym = 5 * math.ceil((max(v0, v1) + 4) / 5)
                V.append(dict(v0=v0, a=dm(a), T=T_, verb='beschleunigt' if acc else 'bremst', pm='+' if acc else '-', ym=ym,
                              a1x1=0, a1y1=v0, a1x2=T_, a1y2=int(v1)))
T.write(V)
