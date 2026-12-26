"""Altmatura BHS – Teil B 2024-PT3, Teile ohne SRDP-Gegenstück: Forstwirtschaft HTL (a, b1, c), Trinkflasche HTL (a2, c1),
Kran HTL (b1, d), Lebensmittelautomaten HUM (b1, b2 mit Beschränkungen im Text)."""
import math, sys, pathlib
from fractions import Fraction
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm
from hlib import R, seed, grid

seed(33484)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- Forstwirtschaft (HTL)
T = Alt('bhs-2024-PT3-B-HTL-forstwirtschaft', 'forstwirtschaft-baumhoehe-dgl-aenderungsmasse-baumstamm-volumen', 'Forstwirtschaft: Baumhöhe mit Differenzialgleichung, Änderungsmaße und Volumen eines Baumstamms',
        ['teil b', 'differenzialgleichung', 'aenderungsrate', 'rotationskoerper', 'volumen', 'mittelwert'], grade=12, diff=2, mins=14)
T.context = 'Die Höhe eines Baumes erfüllt die Differenzialgleichung $\\frac{dh}{dt} = [[o.k]] \\cdot ([[o.H]] - h)$ ($t$ in Jahren, $h(t)$ in m).'
T.mc('a1', ['B-HTL 4.6'], 'Welche Aussage über $h(t) = [[o.H]] - [[o.c]] \\cdot e^{-[[o.k]] t}$ trifft zu?', '$h\'(t)$ berechnen und mit $[[o.k]] \\cdot ([[o.H]] - h(t))$ vergleichen; $h(0)$ einsetzen', '[[o.a1A]]')
T.mc('b1', ['B-HTL 3.2'], 'Für den Durchmesser $d(t)$ eines Baumes mit dem Alter $t$: Was gibt der Ausdruck $[[o.expr]]$ auf jeden Fall an?', 'Differenz, Differenzenquotient, Bezug auf Anfangswert', '[[o.b1A]]')
T.mc('c1', ['B-HTL 4.5'], 'Ein Baumstamm entsteht für $0 \\leq x \\leq [[o.xp]]$ durch Rotation von $f(x) = \\frac{1}{[[o.q]]} \\cdot (x - [[o.xp]])^2 + [[o.r]]$ um die $x$-Achse ($x$ … Höhe in m, $f(x)$ … Radius in m). Wie groß ist sein Volumen, und was gibt $\\frac{2}{[[o.xp]]} \\cdot \\int_0^{[[o.xp]]} f(x)\\,dx$ an?', '$V = \\pi \\int f(x)^2\\,dx$; Mittelwert des Radius, verdoppelt', '[[o.c1A]]')
exprs = [('\\frac{d(t_2) - d(t_1)}{d(t_1)}', 'die relative Änderung von $d$ im Intervall $[t_1; t_2]$'),
         ('\\frac{d(t_2) - d(t_1)}{t_2 - t_1}', 'die mittlere Änderungsrate von $d$ im Intervall $[t_1; t_2]$'),
         ('d(t_2) - d(t_1)', 'die absolute Änderung von $d$ im Intervall $[t_1; t_2]$')]
allm = [e[1] for e in exprs] + ['die momentane Änderungsrate von $d$ an der Stelle $t_1$']
V = []
for (k, H, h0), (ex, ok), (xp, q, r) in grid([(0.02, 60, 1), (0.03, 45, 2), (0.025, 50, 1.5), (0.015, 70, 0.5)], exprs, [(15, 1125, 0.3), (12, 720, 0.25), (18, 1620, 0.35), (10, 500, 0.2)]):
    c = H - h0
    o = dict(k=dm(k), H=H, c=dm(c), expr=ex, xp=xp, q=q, r=dm(r))
    o.update(four('a1', f'$h$ ist eine Lösung der Differenzialgleichung mit der Anfangsbedingung $h(0) = {dm(h0)}$.',
                  [f'$h$ ist eine Lösung mit der Anfangsbedingung $h(0) = {H}$.', f'$h$ ist eine Lösung mit der Anfangsbedingung $h(0) = {dm(c)}$.',
                   f'$h$ ist keine Lösung, weil $h\'(t) = -{dm(k * c)} \\cdot e^{{-{dm(k)} t}}$ negativ ist.', f'$h$ ist eine Lösung mit der Anfangsbedingung $h(0) = 0$.']))
    o.update(four('b1', ok, [m for m in allm if m != ok]))
    f = lambda x: (x - xp) ** 2 / q + r
    Vol = math.pi * simpson(lambda x: f(x) ** 2, 0, xp)
    mean = 2 / xp * simpson(f, 0, xp)
    ans = lambda v, w: f'$V \\approx {dm(round(v, 2))}$ m³; {w} von rund ${dm(round(mean, 2))}$ m'
    o.update(four('c1', ans(Vol, 'mittlerer Durchmesser'), [ans(Vol, 'mittlerer Radius'), ans(simpson(lambda x: f(x) ** 2, 0, xp), 'mittlerer Durchmesser'),
                                                          ans(math.pi * simpson(f, 0, xp), 'mittlerer Durchmesser'), ans(Vol, 'mittlere Höhe')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Trinkflasche (HTL)
T = Alt('bhs-2024-PT3-B-HTL-trinkflasche', 'trinkflasche-gesamtvolumen-formel-zylinder-hoehe-gleich-durchmesser', 'Trinkflasche: Formel für das Gesamtvolumen und Zylinder mit Höhe gleich Durchmesser',
        ['teil b', 'rotationskoerper', 'volumen', 'zylinder', 'integral'], grade=12, diff=2, mins=7)
T.context = 'Die Innenwand einer liegenden, $[[o.L]]$ cm hohen Trinkflasche entsteht durch Rotation von $f(x) = [[o.r1]]$ für $0 \\leq x \\leq [[o.x1]]$, $g(x) = a x^3 + b x^2 + c x + d$ für $[[o.x1]] \\leq x \\leq [[o.x2]]$ und $h(x) = [[o.r2]]$ für $[[o.x2]] \\leq x \\leq [[o.L]]$ um die $x$-Achse (Maße in cm).'
T.mc('a2', ['B-HTL 4.5'], 'Welche Formel liefert das gesamte Volumen $V$ der Flasche?', 'Zwei Zylinder plus Rotationsvolumen von $g$', '[[o.a2A]]')
T.mc('c1', ['B-HTL 3.2'], '[[o.W]] ml Wasser werden in einen leeren Zylinder mit [[o.W]] ml Volumen umgefüllt, dessen Durchmesser $D$ gleich seiner Höhe ist. Wie groß ist $D$?', '$\\pi \\cdot \\left(\\frac{D}{2}\\right)^2 \\cdot D = [[o.W]]$', '[[o.c1A]]')
V = []
for (r1, x1, x2, r2, L), W in grid([(3.5, 15, 21, 2, 24), (4, 14, 20, 2.5, 23), (3, 16, 22, 1.5, 25), (3.8, 12, 19, 2.2, 22)], [630, 500, 750, 800, 450, 1000]):
    o = dict(r1=dm(r1), x1=x1, x2=x2, r2=dm(r2), L=L, W=W)
    v = lambda a, b, c, e1, e2: f'$V = {dm(a)}^2 \\cdot \\pi \\cdot {e1} + \\pi \\cdot \\int_{{{x1}}}^{{{x2}}} {b} \\,dx + {dm(c)}^2 \\cdot \\pi \\cdot {e2}$'
    o.update(four('a2', v(r1, '(g(x))^2', r2, x1, L - x2), [v(r1, 'g(x)', r2, x1, L - x2), v(r1, '(g(x))^2', r2, x1, L), v(r2, '(g(x))^2', r1, x1, L - x2), v(r1, '(g(x))^2', r2, x2, L - x1)]))
    D = (4 * W / math.pi) ** (1 / 3)
    dd = lambda x: f'$D \\approx {dm(round(x, 2))}$ cm'
    o.update(four('c1', dd(D), [dd((W / math.pi) ** (1 / 3)), dd((2 * W / math.pi) ** (1 / 3)), dd(math.sqrt(4 * W / math.pi)), dd(W ** (1 / 3))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kran (HTL)
T = Alt('bhs-2024-PT3-B-HTL-kran', 'kran-parameterintervall-beschleunigung-geschwindigkeitszunahme', 'Kran: Parameterintervall einer Strecke, Beschleunigungsfunktion und Geschwindigkeitszunahme',
        ['teil b', 'vektoren', 'parameterform', 'beschleunigung', 'integral', 'mittelwert'], grade=12, diff=2, mins=9)
T.context = 'Ein Kran bewegt eine Last. Ihre Beschleunigung $a(t)$ (in m/s², $t$ in s) steigt von $0$ bei $t = 0$ linear auf $b$ bei $t = [[o.t1]]$, bleibt bis $t = [[o.t2]]$ konstant gleich $b$ und fällt dann linear auf $0$ bei $t = [[o.T]]$.'
T.mc('b1', ['B-HTL 2.3'], 'Eine Last wird geradlinig bewegt, die Gerade ist $g\\colon X = [[o.st]] + t \\cdot \\overrightarrow{PQ}$. Welches Parameterintervall entspricht der Bewegung [[o.mv]]?', 'Für welche $t$ erhält man Anfangs- und Endpunkt?', '[[o.b1A]]')
T.mc('d1', ['B-HTL 4.4'], 'Wie lautet $a(t)$ im Intervall $\\lbrack [[o.t2]]; [[o.T]] \\rbrack$?', 'Gerade durch $([[o.t2]] \\mid b)$ und $([[o.T]] \\mid 0)$', '[[o.d1A]]')
T.mc('d2', ['B-HTL 4.5'], 'Wie groß sind die Zunahme der Geschwindigkeit und die durchschnittliche Beschleunigung im Intervall $[0; [[o.T]]]$?', 'Zunahme $= \\int_0^{[[o.T]]} a(t)\\,dt$ (Trapezfläche); Durchschnitt $=$ Zunahme $: [[o.T]]$', '[[o.d2A]]')
V = []
moves = [('P', 'von $P$ nach $Q$', '$[0; 1]$'), ('Q', 'von $P$ nach $Q$', '$[-1; 0]$'), ('P', 'von $P$ zum Mittelpunkt der Strecke $PQ$', '$[0; 0{,}5]$'),
         ('P', 'von $P$ zum Punkt $R$ mit $\\overrightarrow{PR} = 2 \\cdot \\overrightarrow{PQ}$', '$[0; 2]$'), ('Q', 'von $Q$ nach $P$', '$[-1; 0]$')]
ivs = ['$[0; 1]$', '$[-1; 0]$', '$[0; 0{,}5]$', '$[0; 2]$', '$[0; \\infty[$', '$]-\\infty; 0]$', '$[-1; 1]$']
for (t1, t2, T_), (st, mv, iv) in grid([(2, 6, 8), (1, 5, 8), (2, 7, 10), (3, 6, 9), (1, 4, 6), (2, 8, 12), (4, 6, 8)], moves):
    o = dict(t1=t1, t2=t2, T=T_, st=st, mv=mv)
    o.update(four('b1', iv, ivs))
    w = T_ - t2
    def kb(q):  # Fraction q -> "q b" in LaTeX
        q = Fraction(q)
        if q == 1:
            return 'b'
        return f'{q.numerator} b' if q.denominator == 1 else f'\\frac{{{"" if q.numerator == 1 else q.numerator} b}}{{{q.denominator}}}'.replace('{ b}', '{b}')
    eqs = lambda m, c: f'$a(t) = -{kb(m)} \\cdot t + {kb(c)}$' if m > 0 else f'$a(t) = {kb(-m)} \\cdot t - {kb(-c)}$'
    ok = eqs(Fraction(1, w), Fraction(T_, w))
    o.update(four('d1', ok, [eqs(-Fraction(1, w), -Fraction(t2, w)), eqs(Fraction(1, w), 1), eqs(Fraction(1, T_), 1), eqs(Fraction(1, w), Fraction(t2, w)), eqs(1, T_)]))
    area = t1 / 2 + (t2 - t1) + w / 2
    cf = lambda x: 'b' if x == 1 else f'{dm(x)} b'
    ans = lambda z, m: f'Zunahme ${cf(z)}$ m/s; Durchschnitt ${cf(m)}$ m/s²'
    o.update(four('d2', ans(area, area / T_), [ans(t2, area / T_), ans(area, 1), ans(T_, 1), ans(area / T_, area), ans(t2 - t1, (t2 - t1) / T_)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Lebensmittelautomaten (HUM)
T = Alt('bhs-2024-PT3-B-HUM-lebensmittelautomaten', 'lebensmittelautomat-hoechste-produktanzahl-kombination-doppelt-so-viele', 'Lebensmittelautomaten: Höchste Produktanzahl und zulässige Kombination im Lösungsbereich',
        ['teil b', 'lineare optimierung', 'ungleichungen', 'loesungsbereich'], grade=11, diff=2, mins=8)
T.context = 'Ein Automat wird mit $x$ Getränken und $y$ Snacks befüllt. Es gilt: $x \\leq [[o.X]]$, $y \\leq [[o.Y]]$, $x + y \\leq [[o.S]]$, $x + [[o.m]] \\cdot y \\geq [[o.M]]$, $x, y \\geq 0$.'
T.mc('b1', ['B-HUM 2.2'], 'Mit wie vielen Produkten kann der Automat höchstens befüllt werden?', 'Zielfunktion $x + y$ maximieren; Eckpunkte prüfen', '[[o.b1A]]')
T.mc('b2', ['B-HUM 2.1'], 'Der Automat soll mit genau doppelt so vielen Getränken wie Snacks befüllt werden. Welche Kombination liegt im Lösungsbereich und erfüllt diese Bedingung?', '$x = 2y$ und alle Ungleichungen prüfen', '[[o.b2A]]')
V = []
for (X, Y, S), (m, M) in grid([(150, 100, 200), (120, 90, 180), (160, 80, 210), (140, 110, 220), (100, 70, 190), (180, 60, 260), (120, 50, 200)], [(2, 120), (3, 150), (2, 90), (4, 160)]):
    best = min(S, X + Y)
    feas = lambda x, y: x <= X and y <= Y and x + y <= S and x + m * y >= M and x >= 0 and y >= 0
    ymax = min(Y, X / 2, S / 3)
    ymin = M / (2 + m)
    if ymin > ymax:
        continue
    y = int(math.ceil(ymin)) + int((ymax - ymin) * 0.4)
    if not feas(2 * y, y):
        continue
    o = dict(X=X, Y=Y, S=S, m=m, M=M)
    nn = lambda v: f'${v}$ Produkte'
    o.update(four('b1', nn(best), [nn(X + Y), nn(max(X, Y)), nn(M), nn(S), nn(best - 10), nn(X + Y + S)]))
    cb = lambda gx, gy: f'{gx} Getränke und {gy} Snacks'
    cands = [(y, 2 * y), (2 * int(ymax) + 4, int(ymax) + 2), (2 * max(1, int(ymin) - 3), max(1, int(ymin) - 3)), (2 * y + 1, y), (2 * y, y + 20)]
    wrong = [cb(*c) for c in cands if c != (2 * y, y) and not (c[0] == 2 * c[1] and feas(*c))]
    o.update(four('b2', cb(2 * y, y), wrong))
    V.append(o)
T.write(V)
