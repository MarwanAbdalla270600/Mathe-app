"""Altmatura BHS – Teil B 2020-PT2, Teile ohne SRDP-Gegenstück: Schlafdauer HTL/BAfEP (a1, b1, c2), Strandbar HUM (a2, c2, c3),
Münzen BAfEP (a2, b1), Fitnessgymnastik BAfEP (a4, b2, b3, c2, c3)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, Phi

seed(32255)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Schlafdauer (HTL, BAfEP)
T = Alt('bhs-2020-PT2-B-HTL-schlafdauer', 'schlafdauer-mittelwert-normalverteilung-verschiebung', 'Schlafdauer: gewichtetes Mittel, Normalverteilung und verschobene Dichtefunktion',
        ['teil b', 'arithmetisches-mittel', 'normalverteilung', 'dichtefunktion'], grade=12, diff=1, mins=12, also=['bhs-2020-PT2-B-BAFEP-schlafdauer'])
T.context = 'Es wurden verschiedene Untersuchungen zur durchschnittlichen täglichen Schlafdauer unterschiedlicher Personengruppen durchgeführt.'
T.mc('a1', ['B-HTL 5.1', 'B-BAFEP 5.1', 'A5 5.1'], 'Eine Befragung von [[o.N]] Personen ergab (Schlafdauer in h: Anzahl): [[o.tab]]. Wie groß ist das arithmetische Mittel der Schlafdauer?', 'Gewichtetes Mittel: $\\frac{\\sum x_i \\cdot n_i}{\\sum n_i}$', '[[o.a1A]]')
T.mc('b1', ['B-HTL 5.1', 'A5 5.5'], 'Die durchschnittliche tägliche Schlafdauer $X$ älterer Personen ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ min und $\\sigma = [[o.sg]]$ min. Wie groß ist die Wahrscheinlichkeit für eine Schlafdauer zwischen [[o.lo]] min und [[o.hi]] min?', '$P([[o.lo]] \\leq X \\leq [[o.hi]])$ mit Technologie', '[[o.b1A]]')
T.mc('c2', ['B-HTL 5.1', 'A5 5.5'], 'Für eine Altersgruppe ist die Schlafdauer normalverteilt mit $\\mu = [[o.m1]]$ min. Für eine andere Altersgruppe beträgt der Erwartungswert [[o.m2]] min bei gleicher Standardabweichung. Wie unterscheidet sich der Graph der Dichtefunktion?', 'Nur $\\mu$ ändert sich', '[[o.c2A]]')
V = []
for cnt, (mu, sg, lo, hi), (m1, m2) in grid([[3, 16, 20, 10, 1], [2, 12, 22, 11, 3], [5, 14, 18, 9, 4], [4, 18, 17, 8, 3], [1, 10, 24, 12, 3]], [(364, 50, 300, 480), (380, 45, 320, 450), (350, 55, 280, 420), (372, 40, 330, 460)], [(429, 399), (420, 450), (435, 405), (410, 440)]):
    xs = [6, 7, 8, 9, 10]
    N = sum(cnt)
    mean = sum(x * n for x, n in zip(xs, cnt)) / N
    o = dict(N=N, tab='; '.join(f'{x}: {n}' for x, n in zip(xs, cnt)), mu=mu, sg=sg, lo=lo, hi=hi, m1=m1, m2=m2)
    h = lambda v: f'${dm(round(v, 2))}$ h'
    o.update(four('a1', h(mean), [h(sum(xs) / 5), h(sum(x * n for x, n in zip(xs, cnt)) / 5 / 10), h(xs[cnt.index(max(cnt))] + 0.5), h(mean + 0.3), h(N / 5)]))
    P = Phi((hi - mu) / sg) - Phi((lo - mu) / sg)
    pr = lambda v: f'rund ${dm(round(v * 100, 1))}\\,\\%$'
    o.update(four('b1', pr(P), [pr(Phi((hi - mu) / sg)), pr(1 - P), pr(Phi((hi - lo) / sg) - 0.5), pr(Phi((hi - mu) / sg) - Phi((mu - lo) / sg) if hi - mu != mu - lo else P / 2)]))
    d = abs(m2 - m1)
    dirn, other = ('rechts', 'links') if m2 > m1 else ('links', 'rechts')
    o.update(four('c2', f'Der Graph ist um {d} min nach {dirn} verschoben, Form und Höhe bleiben gleich.',
                  [f'Der Graph ist um {d} min nach {other} verschoben, Form und Höhe bleiben gleich.', f'Der Graph ist an derselben Stelle, aber breiter und niedriger.',
                   f'Der Graph ist um {d} min nach {dirn} verschoben und schmäler und höher.', f'Der Graph ist an derselben Stelle, aber schmäler und höher.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Strandbar (HUM)
T = Alt('bhs-2020-PT2-B-HUM-strandbar', 'strandbar-zulaessigkeit-zielfunktion-gewinnmaximum', 'Strandbar: Zulässigkeit prüfen, Zielfunktion aufstellen und Gewinnmaximum ermitteln',
        ['teil b', 'ungleichungssystem', 'lineare-optimierung', 'zielfunktion'], grade=11, diff=2, mins=15)
T.context = 'Eine kleine Strandbar bietet zwei Eisdesserts an: $x$ … Anzahl der Eiskaffees, $y$ … Anzahl der Bananensplits.'
T.mc('a2', ['B-HUM 2.1', 'A2 2.6'], 'Für einen Eiskaffee benötigt man $[[o.e1]]$ Kugeln Vanilleeis und $1$ Portion Obers, für ein Bananensplit $[[o.e2]]$ Kugeln und $1$ Portion Obers. Es gibt Vanilleeis für maximal $[[o.K]]$ Kugeln, der Obers reicht für maximal $[[o.O]]$ Desserts. Ist die Herstellung von $[[o.x]]$ Eiskaffees und $[[o.y]]$ Bananensplits möglich?',
     'Beide Ungleichungen einsetzen', '[[o.a2A]]')
T.mc('c2', ['B-HUM 2.2', 'A2 2.6'], 'Ein Eiskaffee wird um € $[[o.p1]]$, ein Bananensplit um € $[[o.p2]]$ verkauft; die Herstellung kostet € $[[o.k1]]$ bzw. € $[[o.k2]]$. Welche Zielfunktion beschreibt den Gewinn $G$ in Euro?', 'Gewinn pro Stück = Preis − Kosten', '[[o.c2A]]')
T.mc('c3', ['B-HUM 2.2'], 'Im nächsten Sommer gelten die Einschränkungen $[[o.c1]]$, $[[o.c2]]$, $x \\geq 0$, $y \\geq 0$. Bei welchen Verkaufsmengen ist der Gewinn $G$ aus der vorigen Teilaufgabe maximal?', 'Eckpunkte des Lösungsbereichs einsetzen', '[[o.c3A]]')
V = []
for (e1, e2, K, O), (x, y), (p1, p2, k1, k2), (a, M) in grid([(2, 3, 80, 30), (2, 4, 90, 30), (1, 3, 70, 35), (3, 4, 110, 32)], [(5, 25), (10, 20), (15, 15), (12, 14), (20, 8)],
                                                              [(4.6, 6.0, 1.1, 1.5), (4.2, 5.8, 1.2, 1.8), (5.0, 6.4, 1.3, 1.6), (3.9, 5.5, 0.9, 1.4)], [(2, 50), (3, 40), (2, 45), (4, 35)]):
    ok1, ok2 = e1 * x + e2 * y <= K, x + y <= O
    o = dict(e1=e1, e2=e2, K=K, O=O, x=x, y=y, p1=dm(p1), p2=dm(p2), k1=dm(k1), k2=dm(k2))
    v1 = f'${e1} \\cdot {x} + {e2} \\cdot {y} = {e1 * x + e2 * y} {"\\leq" if ok1 else ">"} {K}$'
    v2 = f'${x} + {y} = {x + y} {"\\leq" if ok2 else ">"} {O}$'
    res = 'möglich' if ok1 and ok2 else 'nicht möglich'
    fl = 'nicht möglich' if res == 'möglich' else 'möglich'
    o.update(four('a2', f'{res}, weil {v1} und {v2}', [f'{fl}, weil {v1} und {v2}', f'{res}, weil nur {v2} geprüft werden muss', f'{fl}, weil {x} + {y} Desserts mehr als die Hälfte des Vorrats sind',
                                                     f'{fl}, weil ${e1} \\cdot {y} + {e2} \\cdot {x} = {e1 * y + e2 * x}$ zu vergleichen ist']))
    g1, g2 = round(p1 - k1, 2), round(p2 - k2, 2)
    G = lambda u, v: f'$G(x, y) = {dm(u)} \\cdot x + {dm(v)} \\cdot y$'
    o.update(four('c2', G(g1, g2), [G(round(p1 + k1, 2), round(p2 + k2, 2)), G(p1, p2), G(round(k1 - p1, 2), round(k2 - p2, 2)), G(g2, g1)]))
    # neue Einschränkungen: x + a*y <= 80, x + y <= M
    c1, c2 = f'x + {a} \\cdot y \\leq 80', f'x + y \\leq {M}'
    ys_ = (80 - M) / (a - 1)
    verts = [(0, 0), (min(80, M), 0), (0, 80 / a)]
    if 0 < ys_ < M and 80 / a < M:
        verts.append((M - ys_, ys_))
    feas = [(vx, vy) for vx, vy in verts if vx + a * vy <= 80 + 1e-9 and vx + vy <= M + 1e-9]
    best = max(feas, key=lambda v: g1 * v[0] + g2 * v[1])
    if any(abs(g1 * v[0] + g2 * v[1] - g1 * best[0] - g2 * best[1]) < 1e-9 for v in feas if v != best) or best[0] % 1 or best[1] % 1:
        continue
    o.update(c1=c1, c2=c2)
    pt = lambda v: f'$x = {dm(round(v[0], 2))}$ Eiskaffees und $y = {dm(round(v[1], 2))}$ Bananensplits'
    wrong = [pt(v) for v in feas if v != best and v != (0, 0)] + [pt((best[1], best[0])), pt((M / 2, M / 2)), pt((0, M))]
    o.update(four('c3', pt(best), wrong))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Münzen (BAfEP)
T = Alt('bhs-2020-PT2-B-BAFEP-münzen', 'muenzen-geometrische-folge-gewinnrunde-vieleck-winkel', 'Münzen: geometrische Folge der Gewinnwahrscheinlichkeiten und Winkel bei Vieleck-Münzen',
        ['teil b', 'geometrische-folge', 'wahrscheinlichkeit', 'winkel', 'gleichschenkeliges-dreieck'], grade=11, diff=2, mins=12)
T.context = 'Münzen werden für Spiele und als Sammelobjekte verwendet.'
T.mc('a2', ['B-BAFEP 3.2', 'A3 3.2'], '[[o.n]] Personen werfen der Reihe nach eine faire Münze; wer zuerst „Kopf“ wirft, gewinnt. Bleibt eine Runde ohne „Kopf“, beginnt die nächste Runde wieder mit der ersten Person. Die Wahrscheinlichkeit $c_k$, dass die [[o.pos]] Person in Runde $k$ gewinnt, bildet eine geometrische Folge. Welches explizite Bildungsgesetz gilt?',
     '$c_k = c_1 \\cdot q^{k-1}$ mit $q = \\left(\\frac{1}{2}\\right)^{[[o.n]]}$', '[[o.a2A]]')
T.mc('b1', ['B-BAFEP 2.2', 'A2 2.11'], 'Eine Münze besteht – von oben betrachtet – aus $[[o.m]]$ gleich großen gleichschenkeligen Dreiecken mit gemeinsamer Spitze im Mittelpunkt. Zwei solche Münzen werden so aneinandergelegt, dass sie eine Ecke gemeinsam haben und an dieser Ecke je zwei Basiswinkel $\\alpha$ jeder Münze anliegen. Wie groß sind der Basiswinkel $\\alpha$ und der verbleibende Winkel $\\beta = 360° - 4\\alpha$ an dieser Ecke?',
     'Winkel an der Spitze: $\\frac{360°}{[[o.m]]}$', '[[o.b1A]]')
V = []
ords = ['erste', 'zweite', 'dritte', 'vierte']
for n, pos, m in grid([2, 3, 4], [0, 1, 2, 3], [12, 10, 9, 8, 15, 18, 20]):
    if pos >= n:
        continue
    q = 2 ** n
    c1 = 2 ** (pos + 1)
    o = dict(n=n, pos=ords[pos], m=m)
    f = lambda a, b: f'$c_k = \\frac{{1}}{{{a}}} \\cdot \\left(\\frac{{1}}{{{b}}}\\right)^{{k-1}}$'
    o.update(four('a2', f(c1, q), [f(q, c1), f(c1, 2), f(2, q), f(c1, 2 * n), f(c1, q * 2)]))
    alpha = (180 - 360 / m) / 2
    beta = 360 - 4 * alpha
    w = lambda a, b: f'$\\alpha = {dm(round(a, 2))}°$, $\\beta = {dm(round(b, 2))}°$'
    o.update(four('b1', w(alpha, beta), [w(360 / m, 360 - 4 * 360 / m), w(180 - 360 / m, 360 - 4 * (180 - 360 / m)) if 4 * (180 - 360 / m) < 360 else w(90 - 360 / m, 360 - 4 * (90 - 360 / m)),
                                         w(alpha, 180 - 2 * alpha), w(90 - 180 / m / 2, 360 - 4 * (90 - 180 / m / 2))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fitnessgymnastik (BAfEP)
T = Alt('bhs-2020-PT2-B-BAFEP-fitnessgymnastik', 'fitnessgymnastik-prozentsaetze-fitnessband-cosinussatz-vektor', 'Fitnessgymnastik: Prozentsätze vergleichen, Fitnessband mit Cosinussatz und Vektor',
        ['teil b', 'prozentrechnung', 'cosinussatz', 'vektoren', 'winkel'], grade=11, diff=2, mins=18)
T.context = 'In einem Fitnessgymnastik-Kurs wird mit dehnbaren Fitnessbändern geübt.'
T.mc('a4', ['B-BAFEP 1.1', 'A1 1.4'], 'Im Kurs sind [[o.W]] weibliche Personen, davon [[o.nw]] neu eingeschrieben, und [[o.Mm]] männliche Personen, davon [[o.nm]] neu eingeschrieben. $w$, $m$, $k$ sind die Prozentsätze der Neuen unter den weiblichen, den männlichen bzw. allen Personen. Welcher Zusammenhang trifft zu?',
     '$w$, $m$, $k$ berechnen und vergleichen', '[[o.a4A]]')
T.mc('b', ['B-BAFEP 2.2', 'A2 2.11'], 'Ein Fitnessband wird mit dem Fuß fixiert und mit dem gestreckten Arm (Armlänge $a = [[o.a]]$ m) nach oben gezogen; die Schulter liegt $s = [[o.s]]$ m senkrecht über dem Fuß, der Arm ist um $\\alpha = [[o.al]]°$ über die Waagrechte gehoben. Der Winkel zwischen Körper und Arm beträgt $90° + \\alpha$. Wie lang ist das gedehnte Band $x$?',
     '$x = \\sqrt{a^2 + s^2 - 2 a s \\cdot \\cos(90° + \\alpha)}$', '[[o.bA]]')
T.mc('c', ['B-BAFEP 2.2', 'A2 2.11'], 'Das ungedehnte Band wird durch $\\vec{b} = \\begin{pmatrix} [[o.bx]] \\\\ [[o.by]] \\end{pmatrix}$ beschrieben (Maße in m, Fuß im Ursprung). Welchen Winkel schließt $\\vec{b}$ mit der $y$-Achse ein, und wie lang ist das Band?', '$\\tan(\\varphi) = \\frac{b_x}{b_y}$, $|\\vec{b}| = \\sqrt{b_x^2 + b_y^2}$', '[[o.cA]]')
V = []
for (W, nw, Mm, nm), (a, s, al), (bx, by) in grid([(15, 3, 5, 2), (12, 3, 8, 4), (16, 4, 4, 2), (18, 3, 6, 3), (10, 2, 10, 6)], [(0.7, 1.5, 48), (0.65, 1.45, 40), (0.75, 1.6, 55), (0.6, 1.4, 35)], [(0.4, 1), (0.3, 0.9), (0.5, 1.2), (0.25, 0.8), (0.35, 1.1)]):
    w_, m_, k_ = nw / W, nm / Mm, (nw + nm) / (W + Mm)
    rels = {'w': w_, 'm': m_, 'k': k_}
    true, false = [], []
    for A in 'wmk':
        for B in 'wmk':
            if A == B:
                continue
            for f in [1.5, 2, 3]:
                (true if abs(rels[A] - f * rels[B]) < 1e-9 else false).append(f'${A} = {dm(f)} \\cdot {B}$')
    if len(true) != 1:
        continue
    o = dict(W=W, nw=nw, Mm=Mm, nm=nm, a=dm(a), s=dm(s), al=al, bx=dm(bx), by=dm(by))
    o.update(four('a4', true[0], R.sample(false, 4)))
    x = math.sqrt(a * a + s * s - 2 * a * s * math.cos(math.radians(90 + al)))
    L = lambda v: f'rund ${dm(round(v, 2))}$ m'
    o.update(four('b', L(x), [L(math.sqrt(a * a + s * s - 2 * a * s * math.cos(math.radians(al)))), L(math.sqrt(a * a + s * s)), L(math.sqrt(a * a + s * s - 2 * a * s * math.cos(math.radians(90 - al)))), L(a + s)]))
    phi = math.degrees(math.atan(bx / by))
    ln = math.hypot(bx, by)
    cc = lambda p, l: f'rund ${dm(round(p, 1))}°$; rund ${dm(round(l * 100))}$ cm'
    o.update(four('c', cc(phi, ln), [cc(90 - phi, ln), cc(phi, bx + by), cc(math.degrees(math.atan(by / bx)), bx + by), cc(phi, ln * ln)]))
    V.append(o)
T.write(V)
