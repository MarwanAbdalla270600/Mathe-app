"""Altmatura-Aufgaben, die im Original Markier- bzw. Zeichenaufgaben sind („Kennzeichnen/Markieren Sie …“,
„Zeichnen Sie … ein“) und bisher als Auswahl umgedeutet waren – jetzt wieder im Koordinatensystem bzw. am
Einheitskreis. Markiert mit `# grafik:`, damit die alten Generatoren sie nicht zurückbauen."""
import math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import dm  # noqa: E402
from grafik import GAlt, ffig, fn, L, yrange  # noqa: E402

R = random.Random(8085)
LOCK = 'altmatura/g05.py'


def task(ref, slug, title, tags, grade, diff):
    T = GAlt(ref, slug, title, tags + ['zeichnen', 'grafik'], grade=grade, diff=diff, calc=False)
    T.lock = LOCK
    T.version = 2
    return T


def num(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else dm(float(x))


def poly(cs, v='x'):
    """Polynom mit Koeffizienten (höchster Grad zuerst) als LaTeX."""
    n = len(cs) - 1
    out = []
    for i, c in enumerate(cs):
        e = n - i
        if c == 0:
            continue
        a = abs(c)
        s = dm(a) if not (a == 1 and e > 0) else ''
        if e == 1:
            s += v
        elif e > 1:
            s += f'{v}^{e}'
        out.append(('- ' if c < 0 else '+ ') + s)
    t = ' '.join(out) or '0'
    return t[2:] if t.startswith('+ ') else '-' + t[2:]


def ltx(cs):
    """Polynom als Plot-Ausdruck."""
    n = len(cs) - 1
    return ' + '.join(f'{L(c)} \\cdot x^{n - i}' if n - i > 1 else (f'{L(c)} \\cdot x' if n - i == 1 else L(c)) for i, c in enumerate(cs) if c) or '0'


# ---------------------------------------------------------------- 2024-PT1-15 Fallschirmsprung (Zeitpunkt am Graphen kennzeichnen)
T = task('ahs-2024-PT1-1-15', 'fallschirmsprung-zeitpunkt-bestimmter-beschleunigung', 'Fallschirmsprung',
         ['typ 1', 'ableitung', 'beschleunigung', 'exponentialfunktion'], 11, 3)
T.construct('a1', 'AN 1.3', 'Die Geschwindigkeit einer Fallschirmspringerin lässt sich im Intervall $\\lbrack 0; 14 \\rbrack$ durch die Funktion $v$ mit '
            '$v(t) = [[o.c]] \\cdot (1 - e^{-[[o.k]] \\cdot t})$ modellieren ($t$ in s, $v(t)$ in m/s). Im nachstehenden Koordinatensystem ist der Graph von $v$ dargestellt.\n\n'
            'Kennzeichnen Sie auf dem Graphen von $v$ den Punkt zum Zeitpunkt $t_1$, zu dem die Beschleunigung der Fallschirmspringerin $[[o.a]]$ m/s² beträgt.',
            'Die Beschleunigung ist $v\'(t) = [[o.c]] \\cdot [[o.k]] \\cdot e^{-[[o.k]] \\cdot t}$. Setzen Sie $v\'(t_1) = [[o.a]]$.',
            '$[[o.ck]] \\cdot e^{-[[o.k]] \\cdot t_1} = [[o.a]]$ ergibt $t_1 = \\frac{\\ln([[o.ck]] / [[o.a]])}{[[o.k]]} \\approx [[o.t1]]$ s. '
            'Der gesuchte Punkt ist $([[o.t1]] \\mid [[o.v1]])$ – dort ist die Tangente an den Graphen von $v$ so steil, dass sie pro Sekunde um $[[o.a]]$ m/s steigt.',
            '    figures:\n' + ffig([fn('[[o.c]]\\cdot(1-e^{-[[o.kd]]\\cdot x})', 'v', domain=(0, 14))], (0, 14), (0, 'o.ym'),
                                    'Graph der Geschwindigkeit v: steigt von (0|0) zunächst steil, dann immer flacher und nähert sich [[o.c]] m/s.',
                                    xlabel='t in s', ylabel='v(t) in m/s'),
            tol=0.45, snap=0.25, toly=3, snapy=0.5)
V = []
for c in [40, 45, 50, 55, 60]:
    for k in [Fr(1, 5), Fr(1, 4), Fr(3, 10), Fr(1, 10)]:
        for a in [2, 3, 4, 5, 6]:
            ck = c * k
            if ck <= a:
                continue
            t1 = math.log(float(ck) / a) / float(k)
            if not 1 <= t1 <= 13:
                continue
            v1 = c * (1 - math.exp(-float(k) * t1))
            V.append(dict(c=c, k=num(k), kd=repr(float(k)), a=a, ck=num(ck), t1=dm(round(t1, 2)), v1=dm(round(v1, 1)),
                          ym=10 * math.ceil((c + 5) / 10), a1x1=round(t1, 3), a1y1=round(v1, 3)))
T.write(V)

# ---------------------------------------------------------------- 2025-PT2-17 Größter Funktionswert (Stelle am Graphen von g′ markieren)
T = task('ahs-2025-PT2-1-17', 'groesster-funktionswert-aus-ableitung', 'Größter Funktionswert in einem Intervall',
         ['typ 1', 'ableitung', 'extremstelle', 'randextremum'], 11, 3)
T.construct('a1', 'AN 3.3', 'Gegeben ist die differenzierbare Funktion $g\\colon \\lbrack 0; [[o.b]] \\rbrack \\to \\mathbb{R}$. '
            'Im nachstehenden Koordinatensystem ist der Graph ihrer Ableitungsfunktion $g\'$ mit $g\'(t) = [[o.gs]]$ dargestellt.\n\n'
            'An der Stelle $t_1$ nimmt $g$ den größten Funktionswert im Intervall $\\lbrack 0; [[o.b]] \\rbrack$ an. '
            'Markieren Sie die Stelle $t_1$ auf der $t$-Achse.',
            'Wo $g\' > 0$ ist, steigt $g$; wo $g\' < 0$ ist, fällt $g$. Vergleichen Sie lokale Maxima und Randwerte – die Fläche zwischen $g\'$ und der Achse zeigt, wie viel $g$ zu- bzw. abnimmt.',
            '[[o.why]] Also $t_1 = [[o.t1]]$, der Punkt $([[o.t1]] \\mid 0)$.',
            '    figures:\n' + ffig([fn('[[o.ge]]', "g'", domain=(0, 'o.b'))], (0, 'o.b'), ('o.y0', 'o.y1'),
                                    'Graph von g′ im Intervall [0; [[o.b]]] mit Nullstellen bei [[o.p]] und [[o.q]].', xlabel='t', ylabel="g'(t)"),
            tol=0.25, snap=0.5, toly='o.ty', snapy='o.sy')
V = []
for (p, q) in [(1, 4), (2, 5), (1, 3), (2, 6), (3, 5), (1, 5), (2, 4)]:
    for k in [1, -1, 2, -2, Fr(1, 2), -Fr(1, 2)]:
        for b in [6, 7, 8]:
            if q >= b:
                continue
            kf = float(k)
            gp = lambda t: kf * (t - p) * (t - q)
            G = lambda t: kf * (t ** 3 / 3 - (p + q) * t ** 2 / 2 + p * q * t)
            cand = [0, p, q, b]
            vals = sorted(G(x) for x in cand)
            t1 = max(cand, key=G)
            if vals[-1] - vals[-2] < 0.3:
                continue
            cs = [k, -k * (p + q), k * p * q]
            gs = poly([float(c) if Fr(c).denominator != 1 else int(c) for c in cs], 't')
            y0, y1 = yrange(gp, 0, b)
            if t1 in (0, b):
                why = f'Der größte Wert liegt am Rand: $g({t1}) > g({p if gp(0.5 * p) > 0 else q})$, weil die Fläche zwischen $g\'$ und der Achse {"vor" if t1 == b else "nach"} dem lokalen Maximum überwiegt.'
            else:
                why = f'Bei $t = {t1}$ wechselt $g\'$ das Vorzeichen von $+$ nach $-$ (lokales Maximum von $g$), und dieser Wert ist größer als die Randwerte.'
            V.append(dict(b=b, gs=gs, ge=ltx([float(c) for c in cs]), p=p, q=q, t1=t1, y0=y0, y1=y1, why=why, ty=round((y1 - y0) / 25, 2), sy=0.5 if y1 - y0 < 20 else 1, a1x1=t1, a1y1=0))
T.write(V)

# ---------------------------------------------------------------- 2025-PT3-13 Differenzen- und Differenzialquotient (Punkt P markieren)
T = task('ahs-2025-PT3-1-13', 'mittelwertsatz-stelle-tangente-parallel-sekante', 'Differenzen- und Differenzialquotient',
         ['typ 1', 'differenzenquotient', 'differenzialquotient', 'sekante', 'tangente'], 11, 3)
T.construct('a1', 'AN 1.2', 'Im nachstehenden Koordinatensystem ist der Graph der Polynomfunktion $f$ mit $f(x) = [[o.f]]$ dargestellt. '
            'Auf dem Graphen liegen die Punkte $A = ([[o.xa]] \\mid f([[o.xa]]))$ und $B = ([[o.xb]] \\mid f([[o.xb]]))$.\n\n'
            'Für den Punkt $P = (x_P \\mid f(x_P))$ mit $[[o.xa]] < x_P < [[o.xb]]$ gilt: $f\'(x_P) = \\frac{f(x_B) - f(x_A)}{x_B - x_A}$.\n\n'
            'Markieren Sie den Punkt $P$ auf dem Graphen von $f$.',
            'Im Punkt $P$ ist die Tangente parallel zur Sekante durch $A$ und $B$.',
            'Sekantensteigung $[[o.k]]$; $f\'(x_P) = [[o.k]]$ liefert $x_P \\approx [[o.xp]]$, also $P \\approx ([[o.xp]] \\mid [[o.yp]])$.',
            '    figures:\n' + ffig([fn('[[o.fe]]', 'f')], ('o.x0', 'o.x1'), ('o.y0', 'o.y1'),
                                    'Graph von f mit den Punkten A (bei x = [[o.xa]]) und B (bei x = [[o.xb]]), dazwischen die Sekante AB.',
                                    points=[('o.xa', 'o.ya', 'A'), ('o.xb', 'o.yb', 'B')],
                                    segments=[('o.xa', 'o.ya', 'o.xb', 'o.yb')]),
            tol=0.25, snap=0.25, toly='o.ty', snapy='o.sy')
V = []
for cs in [(1, 0, -3, 1), (-1, 3, 0, 2), (0.5, -1, 0, 0), (1, -6, 9, 0), (-0.5, 0, 4, 1), (0, 1, -2, 3), (0, -2, 8, 0), (0.25, 0, -2, 1), (-1, 0, 6, 0)]:
    for (xa, xb) in [(0, 3), (-1, 2), (1, 4), (-2, 1), (0, 2), (-3, 0), (1, 3), (2, 5)]:
        f = lambda x: cs[0] * x ** 3 + cs[1] * x ** 2 + cs[2] * x + cs[3]
        df = lambda x: 3 * cs[0] * x ** 2 + 2 * cs[1] * x + cs[2]
        k = (f(xb) - f(xa)) / (xb - xa)
        xs = [xa + (xb - xa) * i / 4000 for i in range(1, 4000)]
        rr = [x for x, y in zip(xs, xs[1:]) if (df(x) - k) * (df(y) - k) <= 0]
        if len(rr) != 1:
            continue
        xp = rr[0]
        if min(xp - xa, xb - xp) < 0.4:
            continue
        y0, y1 = yrange(f, xa - 1, xb + 1)
        if y1 - y0 > 40:
            continue
        V.append(dict(f=poly([c if not float(c).is_integer() else int(c) for c in cs]), fe=ltx(cs), xa=xa, xb=xb, ya=round(f(xa), 3),
                      yb=round(f(xb), 3), k=dm(round(k, 3)), xp=dm(round(xp, 2)), yp=dm(round(f(xp), 2)),
                      x0=xa - 1, x1=xb + 1, y0=y0, y1=y1, ty=round(max(0.4, (y1 - y0) / 25), 2), sy=0.25 if y1 - y0 < 12 else 0.5, a1x1=round(xp, 3), a1y1=round(f(xp), 3)))
T.write(V)

# ---------------------------------------------------------------- Einheitskreis-Bausteine
CIRCLE = [fn('\\sqrt{1-x^2}', ' ', domain=(-1, 1)), fn('-\\sqrt{1-x^2}', ' ', domain=(-1, 1))]
UNIT = dict(tol=0.1, snap=0.05)


def ucirc(desc, points, segments):
    return ffig(CIRCLE, (-1.8, 1.8), (-1.2, 1.2), desc, points=points, segments=segments)


def cs(deg):
    r = math.radians(deg)
    return round(math.cos(r), 4), round(math.sin(r), 4)


# ---------------------------------------------------------------- 2026-PT2-06 Sinus im Einheitskreis (Winkel einzeichnen)
T = task('ahs-2026-PT2-1-06', 'sinus-cosinus-einheitskreis-winkel', 'Sinus im Einheitskreis',
         ['typ 1', 'einheitskreis', 'sinus', 'cosinus', 'winkel'], 10, 2)
T.construct('a1', 'AG 4.2', 'Im nachstehenden Einheitskreis ist der Winkel $[[o.t]]°$ durch den Punkt $P$ festgelegt (gemessen von der positiven $x$-Achse gegen den Uhrzeigersinn).\n\n'
            'Für den Winkel $\\alpha$ mit $90° < \\alpha < 360°$ gilt: $\\[[o.fn]](\\alpha) = \\[[o.fn]]([[o.t]]°)$\n\n'
            'Zeichnen Sie den Winkel $\\alpha$ ein, indem Sie den zugehörigen Punkt $Q$ auf dem Einheitskreis setzen.',
            '[[o.hint]]', '$\\alpha = [[o.al]]°$, also $Q = (\\cos([[o.al]]°) \\mid \\sin([[o.al]]°)) \\approx ([[o.qx]] \\mid [[o.qy]])$ – [[o.why]].',
            '    figures:\n' + ucirc('Einheitskreis mit dem Punkt P zum Winkel [[o.t]]° und der Strecke vom Ursprung zu P.',
                                    [(0, 0, ''), ('o.px', 'o.py', 'P')], [(0, 0, 'o.px', 'o.py')]), **UNIT)
V = []
for f in ['sin', 'cos']:
    for t in [73, 25, 40, 12, 58, 66, 35, 81, 19, 47, 8, 54]:
        al = 180 - t if f == 'sin' else 360 - t
        hint = ('Punkte mit gleichem Sinuswert haben die gleiche $y$-Koordinate: Sie liegen symmetrisch zur $y$-Achse.' if f == 'sin'
                else 'Punkte mit gleichem Cosinuswert haben die gleiche $x$-Koordinate: Sie liegen symmetrisch zur $x$-Achse.')
        why = 'Spiegelung von $P$ an der $y$-Achse' if f == 'sin' else 'Spiegelung von $P$ an der $x$-Achse'
        P, Q = cs(t), cs(al)
        V.append(dict(fn=f, t=t, al=al, hint=hint, why=why, px=P[0], py=P[1], qx=dm(round(Q[0], 2)), qy=dm(round(Q[1], 2)), a1x1=Q[0], a1y1=Q[1]))
T.write(V)

# ---------------------------------------------------------------- 2018-PT1-06 Sinus und Cosinus (Punkt Q einzeichnen)
T = task('ahs-2018-PT1-1-06', 'einheitskreis-winkel-aus-sinus-cosinus-beziehung', 'Sinus und Cosinus',
         ['typ 1', 'einheitskreis', 'sinus', 'cosinus', 'winkel'], 10, 2)
T.construct('a1', 'AG 4.2', 'Im nachstehenden Einheitskreis legt der Punkt $P$ den Winkel $\\alpha = [[o.al]]°$ fest (gemessen von der positiven $x$-Achse gegen den Uhrzeigersinn). '
            'Ein Punkt $Q$ auf dem Einheitskreis soll in analoger Weise einen Winkel $\\beta \\in \\lbrack 0°; 360° \\lbrack$ festlegen, für den gilt:\n\n'
            '$\\sin(\\beta) = [[o.s]]$ und $\\cos(\\beta) = [[o.c]]$\n\n'
            'Zeichnen Sie den Punkt $Q$ auf dem Einheitskreis ein.',
            'Die Beziehungen beschreiben eine Spiegelung des Punktes $P$ an einer Koordinatenachse bzw. am Ursprung.',
            '[[o.why]] liefert $\\beta = [[o.b]]°$, also $Q \\approx ([[o.qx]] \\mid [[o.qy]])$.',
            '    figures:\n' + ucirc('Einheitskreis mit dem Punkt P zum Winkel [[o.al]]° und der Strecke vom Ursprung zu P.',
                                    [(0, 0, ''), ('o.px', 'o.py', 'P')], [(0, 0, 'o.px', 'o.py')]), **UNIT)
REL = [('-\\sin(\\alpha)', '\\cos(\\alpha)', lambda a: (360 - a) % 360, 'Spiegelung an der $x$-Achse'),
       ('\\sin(\\alpha)', '-\\cos(\\alpha)', lambda a: (180 - a) % 360, 'Spiegelung an der $y$-Achse'),
       ('-\\sin(\\alpha)', '-\\cos(\\alpha)', lambda a: (180 + a) % 360, 'Spiegelung am Ursprung')]
V = []
for al in [20, 35, 50, 65, 70, 110, 130, 145, 160, 200, 215, 240, 250, 290, 310, 335]:
    for s, c, g, why in REL:
        b = g(al)
        P, Q = cs(al), cs(b)
        V.append(dict(al=al, s=s, c=c, why=why, b=b, px=P[0], py=P[1], qx=dm(round(Q[0], 2)), qy=dm(round(Q[1], 2)), a1x1=Q[0], a1y1=Q[1]))
T.write(V)

# ---------------------------------------------------------------- 2018-PT2-07 Grafisches Lösen einer quadratischen Gleichung (Graph von g einzeichnen)
T = task('ahs-2018-PT2-1-07', 'quadratische-gleichung-grafisch-zweite-funktion-waehlen', 'Grafisches Lösen einer quadratischen Gleichung',
         ['typ 1', 'quadratische gleichung', 'grafisches lösen', 'funktionen'], 9, 2)
T.construct('a1', 'FA 1.4', 'Gegeben ist die quadratische Gleichung $[[o.eq]] = 0$.\n\n'
            'Man kann diese Gleichung grafisch lösen, indem man die Gleichung $f(x) = g(x)$ betrachtet und die Schnittstellen der Graphen von $f$ und $g$ bestimmt. '
            'Im nachstehenden Koordinatensystem ist der Graph der Funktion $f$ mit $f(x) = [[o.f]]$ dargestellt.\n\n'
            'Zeichnen Sie den Graphen der linearen Funktion $g$ ein, mit der dies möglich ist. Setzen Sie dazu zwei Punkte, durch die der Graph verläuft.',
            'Formen Sie die Gleichung so um, dass auf der linken Seite $[[o.f]]$ steht.',
            '$[[o.eq]] = 0 \\iff [[o.f]] = [[o.g]]$, also $g(x) = [[o.g]]$: die Gerade durch $([[o.a1x1]] \\mid [[o.a1y1]])$ und $([[o.a1x2]] \\mid [[o.a1y2]])$. '
            'Die Schnittstellen der beiden Graphen sind die Lösungen der Gleichung.',
            '    figures:\n' + ffig([fn('[[o.fe]]', 'f')], (-6, 6), (-8, 'o.ym'), 'Graph der Funktion f mit f(x) = [[o.fd]].'),
            mode='line', tol=0.3, snap=0.5)
V = []
for p in [1, -1, 2, -2, 3, -3, 4, -4, 5]:
    for q in [-2, -3, -6, 1, 2, 4, -8, -5]:
        for mode in ['x2', 'x2p', 'x2q']:
            eq = poly([1, p, q])
            if mode == 'x2':
                f, fc, gc = 'x^2', [1, 0, 0], [-p, -q]
            elif mode == 'x2p':
                f, fc, gc = poly([1, p, 0]), [1, p, 0], [0, -q]
            else:
                f, fc, gc = poly([1, 0, q]), [1, 0, q], [-p, 0]
            gx = lambda x: gc[0] * x + gc[1]
            pts = [x for x in range(-5, 6) if -7 <= gx(x) <= 10]
            if len(pts) < 2:
                continue
            x1, x2 = pts[0], pts[-1]
            if x2 - x1 < 2:
                continue
            V.append(dict(eq=eq, f=f, fd=f.replace('^2', '²'), fe=ltx(fc), g=poly(gc), ym=12, a1x1=x1, a1y1=gx(x1), a1x2=x2, a1y2=gx(x2)))
T.write(V)
