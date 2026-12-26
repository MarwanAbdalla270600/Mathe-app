"""Altmatura BHS – Teil B 2022-PT3, Teile ohne SRDP-Gegenstück: Fahrzeugtests HTL (a, b2–b3), Getränke HTL (a, b, c),
Flugzeuge HTL (a3, c1), Smartphone-Akkus HTL (b1, b3)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, zq, solve

seed(33470)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- Fahrzeugtests (HTL)
T = Alt('bhs-2022-PT3-B-HTL-fahrzeugtests', 'fahrzeugtests-markierungslinie-bogenlaenge-phase-elektroauto-weg', 'Fahrzeugtests: Markierungslinie (Bogenlänge, Phasenverschiebung) und Weg eines Elektroautos',
        ['teil b', 'winkelfunktionen', 'bogenlaenge', 'integral', 'exponentialfunktion', 'weg-geschwindigkeit'], grade=12, diff=2, mins=14)
T.context = 'Auf einer Teststrecke werden Fahrzeuge getestet.'
T.mc('a2', ['B-HTL 4.5'], 'Eine Markierungslinie wird durch $f(x) = -\\cos\\left(\\frac{\\pi}{[[o.p]]} \\cdot x\\right)$ beschrieben ($x$, $f(x)$ in m). Was wird mit $\\int_{[[o.x1]]}^{[[o.x2]]} \\sqrt{1 + \\left(\\frac{\\pi}{[[o.p]]} \\cdot \\sin\\left(\\frac{\\pi}{[[o.p]]} \\cdot x\\right)\\right)^2}\\,dx$ berechnet?', 'Formel für die Bogenlänge: $\\int \\sqrt{1 + f\'(x)^2}\\,dx$', '[[o.a2A]]')
T.mc('a3', ['A3 3.4'], 'Die Funktion $f(x) = -\\cos\\left(\\frac{\\pi}{[[o.p]]} \\cdot x\\right)$ kann auch als $f(x) = \\sin\\left(\\frac{\\pi}{[[o.p]]} \\cdot x + c\\right)$ geschrieben werden. Welcher Wert von $c$ ist richtig?', '$\\sin(u - \\frac{\\pi}{2}) = -\\cos(u)$', '[[o.a3A]]')
T.mc('b2', ['B-HTL 4.5', 'A4 4.6'], 'Die Geschwindigkeit eines Elektroautos beim Beschleunigungstest ist $v(t) = [[o.vm]] \\cdot (1 - e^{-[[o.k]] \\cdot t})$ ($t$ in s, $v(t)$ in m/s). Wie groß ist der Inhalt der Fläche zwischen dem Graphen von $v$ und der Zeitachse im Intervall $[0;\\ [[o.T]]]$, und was bedeutet er?', 'Integral der Geschwindigkeit', '[[o.b2A]]')
V = []
for p, (x1, x2), (vm, k), Tt in grid([10, 8, 12, 6], [(0, 1), (0, 2), (1, 3)], [(50, 0.1123), (45, 0.13), (55, 0.1)], [10, 8, 12]):
    X1, X2 = x1 * p, x2 * p
    o = dict(p=p, x1=X1, x2=X2, vm=vm, k=dm(k), T=Tt)
    o.update(four('a2', f'die Länge der Markierungslinie zwischen $x = {X1}$ und $x = {X2}$ in m',
                  [f'den Inhalt der Fläche unter der Markierungslinie zwischen $x = {X1}$ und $x = {X2}$ in m²', f'den horizontalen Abstand der Punkte bei $x = {X1}$ und $x = {X2}$ in m', f'die mittlere Steigung der Markierungslinie zwischen $x = {X1}$ und $x = {X2}$', f'das Volumen des Drehkörpers zwischen $x = {X1}$ und $x = {X2}$ in m³']))
    c = lambda s: f'$c = {s}$'
    o.update(four('a3', c('-\\frac{\\pi}{2}'), [c('\\frac{\\pi}{2}'), c('\\pi'), c(f'-\\frac{{\\pi}}{{{2 * p}}}'), c('-\\pi')]))
    A = vm * (Tt - (1 - math.exp(-k * Tt)) / k)
    u = lambda v, e: f'rund ${dm(round(v, 1))}$ {e}'
    o.update(four('b2', u(A, 'm; der in den ersten ' + str(Tt) + ' Sekunden zurückgelegte Weg'),
                  [u(A, 'm/s; die mittlere Geschwindigkeit in den ersten ' + str(Tt) + ' Sekunden'), u(vm * (1 - math.exp(-k * Tt)), 'm; der in den ersten ' + str(Tt) + ' Sekunden zurückgelegte Weg'),
                   u(A, 'm/s²; die Beschleunigung nach ' + str(Tt) + ' Sekunden'), u(vm * Tt, 'm; der in den ersten ' + str(Tt) + ' Sekunden zurückgelegte Weg')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Getränke (HTL)
T = Alt('bhs-2022-PT3-B-HTL-getränke', 'getraenke-lineare-nachfrage-maximaler-erloes-kostenverlauf-flasche-fuellhoehe', 'Getränke: lineare Nachfragefunktion, maximaler Erlös, Kostenverläufe und Füllhöhe einer Flasche',
        ['teil b', 'preisfunktion-nachfrage', 'erloesfunktion', 'kostenfunktion', 'stueckkosten', 'rotationskoerper', 'volumen'], grade=12, diff=2, mins=16)
T.context = 'Ein Getränkehersteller analysiert Absatz, Kosten und Verpackung.'
T.mc('a1', ['B-HTL 3.3', 'A3 3.2'], 'Bei einem Preis von € [[o.p0]] pro Stück werden [[o.x0]] Stück eines Dosengetränks verkauft. Eine Preissenkung um € [[o.dp]] pro Stück würde die Verkaufsmenge um [[o.dx]] Stück erhöhen. Welche lineare Preisfunktion der Nachfrage ergibt sich, und wie hoch ist der maximale Erlös?', '$E(x) = x \\cdot p_N(x)$, Scheitel der Parabel', '[[o.a1A]]')
T.mc('b1', ['A4 4.3'], 'Die Kosten sind $K(x) = [[o.K]]$ mit $x \\geq 0$ ($x$ in Stück, $K(x)$ in €). Welche Eigenschaften haben die Kostenfunktion $K$ und die Stückkostenfunktion $\\bar{K}$?', '$K\'(x) > 0$? Verhalten von $\\bar{K}(x) = \\frac{K(x)}{x}$ für $x \\to 0$', '[[o.b1A]]')
T.mc('c2', ['B-HTL 4.5', 'A4 4.6'], 'Die Form einer Glasflasche entsteht durch Rotation des Graphen von $f(x) = [[o.f]]$ mit $0 \\leq x \\leq 16$ um die $x$-Achse ($x$, $f(x)$ in cm; der Boden liegt bei $x = 0$). Bei welcher Füllhöhe $h$ beträgt das Füllvolumen [[o.Vz]] ml?', '$\\pi \\int_0^h f(x)^2\\,dx = [[o.Vz]]$', '[[o.c2A]]')
V = []
for (p0, x0, dp, dx), (a, b, c), Vz in grid([(2.8, 2000, 0.2, 200), (2.5, 3000, 0.1, 200), (3.2, 1500, 0.4, 300), (2, 4000, 0.1, 400)], [(0.006, 0.102, 3.4), (0.005, 0.09, 3.2), (0.007, 0.11, 3.6)], [450, 400, 350]):
    k = -dp / dx
    d = p0 - k * x0
    xm = -d / (2 * k)
    Em = xm * (k * xm + d)
    f = lambda x: a * x * x - b * x + c
    Vtot = math.pi * simpson(lambda x: f(x) ** 2, 0, 16)
    if Vtot <= Vz:
        continue
    h = solve(lambda t: math.pi * simpson(lambda x: f(x) ** 2, 0, t, 200) - Vz, 0.1, 16)
    Kt = '2 \\cdot 10^{-7} \\cdot x^3 - 0{,}001 \\cdot x^2 + 2 \\cdot x + 2000'
    o = dict(p0=et(p0, 2), x0=et(x0, 0), dp=et(dp, 2), dx=dx, K=Kt, f=f'{dm(a)} \\cdot x^2 - {dm(b)} \\cdot x + {dm(c)}', Vz=Vz)
    r = lambda kk, dd, e: f'$p_N(x) = {dm(round(kk, 4))} \\cdot x + {dm(round(dd, 2))}$; maximaler Erlös rund € {et(round(e), 0)}'
    o.update(four('a1', r(k, d, Em), [r(k, d, (k * x0 + d) * x0), r(-k, p0 + k * x0, Em), r(k / 10, p0 - k / 10 * x0, Em * 2), r(k, d, d * d / (-2 * k))]))
    o.update(four('b1', '$K$ ist im gesamten Definitionsbereich streng monoton steigend; beim Graphen von $\\bar{K}$ ist die $y$-Achse eine Asymptote.',
                  ['$K$ ist im gesamten Definitionsbereich negativ gekrümmt; $\\bar{K}$ ist konstant.', '$K$ ist im gesamten Definitionsbereich streng monoton steigend; $\\bar{K}$ ist konstant.',
                   'Beim Graphen von $K$ ist die $y$-Achse eine Asymptote; $\\bar{K}$ ist streng monoton steigend.', '$K$ ist im gesamten Definitionsbereich negativ gekrümmt; beim Graphen von $\\bar{K}$ ist die $y$-Achse eine Asymptote.']))
    hh = lambda v: f'$h \\approx {dm(round(v, 2))}$ cm'
    h2 = solve(lambda t: simpson(lambda x: f(x) ** 2, 0, t, 200) - Vz / 10, 0.1, 16) if simpson(lambda x: f(x) ** 2, 0, 16) > Vz / 10 else h * 0.7
    o.update(four('c2', hh(h), [hh(h2), hh(Vz / (math.pi * c * c)), hh(h * 1.18), hh(16 * Vz / Vtot * 0.85)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Flugzeuge (HTL)
T = Alt('bhs-2022-PT3-B-HTL-flugzeuge', 'flugzeuge-tankfuellungen-treibstoffvorrat-seitenwind-resultierende', 'Flugzeuge: Anzahl der Tankfüllungen aus einem Treibstoffvorrat und resultierende Geschwindigkeit bei Seitenwind',
        ['teil b', 'integral', 'flaeche-zwischen-kurven', 'volumen', 'vektoren', 'cosinussatz'], grade=12, diff=2, mins=12)
T.context = 'Ein Kleinflugzeug hat in jedem der beiden Flügel einen gleich großen Tank.'
T.mc('a3', ['B-HTL 4.5', 'A4 4.6'], 'Der Querschnitt eines Flügels wird oben durch $f_1(x) = \\frac{50}{3} x^3 - 10 x^2 + \\frac{28}{15} x$ ($0 \\leq x \\leq 0{,}2$) und $f_2(x) = \\frac{2}{15}(1 - x)$ ($0{,}2 \\leq x \\leq 1$), unten durch $g(x) = 0{,}051 x^4 - 0{,}142 x^3 + 0{,}176 x^2 + 0{,}063 x - 0{,}148 \\sqrt{x}$ begrenzt (in m). Der Tank reicht von $x_1 = [[o.x1]]$ bis $x_2 = [[o.x2]]$ und hat die Länge $L = [[o.L]]$ m. Wie oft könnte man mit [[o.Vv]] L Treibstoff beide Tanks vollständig befüllen?', 'Tankvolumen = Querschnittsfläche mal $L$; $1$ m³ = $1000$ L', '[[o.a3A]]')
T.mc('c1', ['B-HTL 2.1', 'A2 2.11'], 'Die Eigengeschwindigkeit $\\vec{v}_E$ und die Windgeschwindigkeit $\\vec{v}_{\\text{Wind}}$ schließen den Winkel $\\alpha$ ein; $\\vec{v}_{\\text{Res}} = \\vec{v}_E + \\vec{v}_{\\text{Wind}}$ ist die Diagonale des Parallelogramms. Welche Formel gilt für $v_{\\text{Res}} = |\\vec{v}_{\\text{Res}}|$?', 'Im Dreieck liegt $v_{\\text{Res}}$ der Winkel $180° - \\alpha$ gegenüber.', '[[o.c1A]]')
f1 = lambda x: 50 / 3 * x ** 3 - 10 * x ** 2 + 28 / 15 * x
f2 = lambda x: 2 / 15 * (1 - x)
g = lambda x: 0.051 * x ** 4 - 0.142 * x ** 3 + 0.176 * x ** 2 + 0.063 * x - 0.148 * math.sqrt(x)
top = lambda x: f1(x) if x <= 0.2 else f2(x)
V = []
for (x1, x2), L, Vv in grid([(0.1, 0.7), (0.15, 0.65), (0.1, 0.6), (0.2, 0.7), (0.05, 0.6)], [5, 4.5, 4], [210000, 150000, 180000]):
    A = simpson(lambda x: top(x) - g(x), x1, x2, 4000)
    vt = A * L * 1000
    n = math.floor(Vv / (2 * vt))
    o = dict(x1=dm(x1), x2=dm(x2), L=dm(L), Vv=et(Vv, 0))
    w = lambda m, v: f'{m}-mal (ein Tank fasst rund {et(round(v), 0)} L)'
    o.update(four('a3', w(n, vt), [w(math.floor(Vv / vt), vt), w(math.floor(Vv / (4 * vt)), 2 * vt), w(math.floor(Vv / (2 * simpson(lambda x: top(x), x1, x2) * L * 1000)), simpson(lambda x: top(x), x1, x2) * L * 1000), w(n + 1, vt)]))
    r = lambda s: f'$v_{{\\text{{Res}}}} = \\sqrt{{v_E^2 + v_{{\\text{{Wind}}}}^2 {s}}}$'
    o.update(four('c1', r('+ 2 \\cdot v_E \\cdot v_{\\text{Wind}} \\cdot \\cos(\\alpha)'), [r('- 2 \\cdot v_E \\cdot v_{\\text{Wind}} \\cdot \\cos(\\alpha)'), r('+ 2 \\cdot v_E \\cdot v_{\\text{Wind}} \\cdot \\sin(\\alpha)'), r(''), '$v_{\\text{Res}} = v_E + v_{\\text{Wind}} \\cdot \\cos(\\alpha)$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Smartphone-Akkus (HTL)
T = Alt('bhs-2022-PT3-B-HTL-smartphone akkus', 'smartphone-akku-ladedauer-dichte-kruemmung-sigma', 'Smartphone-Akkus: Krümmung der Dichtefunktion und Standardabweichung der Ladedauer',
        ['teil b', 'normalverteilung', 'dichtefunktion', 'wendepunkt', 'standardabweichung'], grade=13, diff=2, mins=8)
T.context = 'Die Dauer eines Ladevorgangs bei einem bestimmten Akkutyp ist annähernd normalverteilt mit dem Erwartungswert $\\mu$ und der Standardabweichung $\\sigma$.'
T.mc('b1', ['B-HTL 5.1'], 'In welchem Intervall ist die Dichtefunktion negativ gekrümmt?', 'Die Wendestellen der Gauß\'schen Glockenkurve liegen bei $\\mu \\pm \\sigma$.', '[[o.b1A]]')
T.mc('b3', ['B-HTL 5.1', 'A5 5.5'], 'Es gilt $\\mu = [[o.mu]]$ min und $F([[o.x]]) = [[o.p]]$ ($F$ … Verteilungsfunktion). Wie groß ist $\\sigma$?', '$\\frac{x - \\mu}{\\sigma} = z$ mit $\\Phi(z) = [[o.p]]$', '[[o.b3A]]')
iv = lambda a, b: f'$\\left] {a};\\ {b} \\right[$'
b1opts = [iv('\\mu - \\sigma', '\\mu + \\sigma'), iv('\\mu - 2\\sigma', '\\mu + 2\\sigma'), iv('-\\infty', '\\mu'), iv('\\mu - \\sigma', '\\mu'), iv('\\mu', '\\mu + \\sigma'), iv('\\mu + \\sigma', '\\infty')]
V = []
for mu, dx, p in grid([92, 85, 110, 75, 120, 100], [6, 8, 10, -5], [0.12, 0.1, 0.2, 0.88, 0.9]):
    x = mu - dx if p < 0.5 else mu + abs(dx)
    if (p < 0.5) != (x < mu):
        continue
    z = zq(p)
    s = (x - mu) / z
    o = dict(mu=mu, x=x, p=dm(p))
    o.update(four('b1', b1opts[0], b1opts[1:]))
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 2))}$ min'
    o.update(four('b3', sg(s), [sg(abs(x - mu)), sg(abs(x - mu) / zq(1 - p / 2) if p < 0.5 else abs(x - mu) / zq((1 + p) / 2)), sg(abs(x - mu) * abs(z)), sg(s * 1.3)]))
    V.append(o)
T.write(V)
