"""Altmatura BHS, Haupttermin 2016 (2016-PT1) – Teil B Cluster HTL (HTL 1: Aufgaben 7–10, HTL 2: Aufgaben 7 und 9).
Diagramme werden durch Funktionsgleichungen bzw. Kennwerte ersetzt; Atemvolumen (HTL 2, Aufgabe 8) ist im SRDP-Pool."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(16072)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def gauss(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def solve(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if (f(lo) > 0) == (f(m) > 0):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


skip('bhs-2016-PT1-B-HTL-atemvolumen', 'im-srdp-pool', 'srdp-bhs-a-atemvolumen-sinus-parameter, srdp-bhs-a-atemvolumen-quadratische-ausgleichsfunktion')

# ---------------------------------------------------------------- 7 Grußkarte
T = Alt('bhs-2016-PT1-B-HTL-grußkarte', 'grusskarte-polynom-flaeche', 'Grußkarte: Polynomfunktion und Flächennäherung',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'flaecheninhalt', 'relativer-fehler'], grade=12, diff=3, mins=25)
T.context = ('Der gewellte obere Rand einer Grußkarte wird durch $f(x) = a x^4 + b x^3 + c x^2 + d x + e$ beschrieben ($x$, $f(x)$ in cm). Der Graph verläuft durch '
             '$A = (0 \\mid [[o.yA]])$, $B = (2 \\mid [[o.yB]])$, $C = (4{,}36 \\mid [[o.yC]])$ und $D = ([[o.xD]] \\mid [[o.yD]])$; in $D$ hat er eine waagrechte Tangente.')
T.mc('a1', 'B-HTL 3.3', 'Welches Gleichungssystem bestimmt die Koeffizienten von $f$?', 'Vier Punkte und eine Bedingung an die Ableitung.',
     '$f(0) = [[o.yA]]$, $f(2) = [[o.yB]]$, $f(4{,}36) = [[o.yC]]$, $f([[o.xD]]) = [[o.yD]]$, $f\'([[o.xD]]) = 0$')
T.mc('a2', 'A2 2.8', 'Welche Koeffizienten ergeben sich (gerundet)?', 'Gleichungssystem mit Technologie lösen.', '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c \\approx [[o.c]]$, $d \\approx [[o.d]]$, $e = [[o.yA]]$')
T.mc('b1', 'B-HTL 1.1', 'Die Karte ist symmetrisch, ihre untere Kante ist $[[o.L]]$ cm lang und ihr Flächeninhalt beträgt $[[o.Aex]]$ cm². Näherungsweise wird links ein Trapez (Höhen $[[o.yA]]$ und $[[o.yD]]$, Breite $[[o.xD]]$) und rechts ein Rechteck (Höhe $[[o.yD]]$) verwendet. Wie groß ist der Betrag des relativen Fehlers der Näherung?',
     '$A_N = \\frac{[[o.yA]] + [[o.yD]]}{2} \\cdot [[o.xD]] + [[o.yD]] \\cdot [[o.xD]]$.', '$A_N \\approx [[o.AN]]$ cm², $\\left|\\frac{A_N - [[o.Aex]]}{[[o.Aex]]}\\right| \\approx [[o.rf]]$')
T.mc('c1', 'B-HTL 3.3', 'Woran erkennt man im Kosten-Erlös-Diagramm, dass der Gewinn bei einer Stückzahl größer ist als bei einer anderen?', 'Gewinn $= E - K$.',
     'Der senkrechte Abstand zwischen Erlös- und Kostengraph (Erlös oberhalb) ist dort größer.')
V = []
for yB, yC, (xD, yD) in grid([15.5, 16, 16.5], [14.8, 15.1, 15.4], [(9.42, 20.35), (9.42, 20.0), (9.42, 20.7), (9.5, 20.35)]):
    yA = 13
    pts = [(0, yA), (2, yB), (4.36, yC), (xD, yD)]
    A = [[x ** 4, x ** 3, x ** 2, x, 1] for x, _ in pts] + [[4 * xD ** 3, 3 * xD ** 2, 2 * xD, 1, 0]]
    co = gauss(A, [y for _, y in pts] + [0])
    AN = (yA + yD) / 2 * xD + yD * xD
    Aex = round(AN * (1 - 0.0055) / 0.05) * 0.05
    rf = abs(AN - Aex) / Aex
    r = lambda v: dm(round(v, 3))
    V.append(dict(yA=yA, yB=dm(yB), yC=dm(yC), xD=dm(xD), yD=dm(yD), a=r(co[0]), b=r(co[1]), c=r(co[2]), d=r(co[3]), L=dm(round(2 * xD, 2)), Aex=dm(round(Aex, 2)), AN=dm(round(AN, 2)),
                  rf=dm(round(rf, 5)),
                  a1A=f'$f(0) = 13$, $f(2) = {dm(yB)}$, $f(4{{,}}36) = {dm(yC)}$, $f({dm(xD)}) = {dm(yD)}$, $f\'({dm(xD)}) = 0$',
                  a1B=f'$f(0) = 13$, $f(2) = {dm(yB)}$, $f(4{{,}}36) = {dm(yC)}$, $f({dm(xD)}) = {dm(yD)}$, $f\'\'({dm(xD)}) = 0$',
                  a1C=f'$f(0) = 13$, $f(2) = {dm(yB)}$, $f(4{{,}}36) = {dm(yC)}$, $f({dm(xD)}) = 0$, $f\'({dm(xD)}) = {dm(yD)}$',
                  a1D=f'$f(13) = 0$, $f({dm(yB)}) = 2$, $f({dm(yC)}) = 4{{,}}36$, $f({dm(yD)}) = {dm(xD)}$, $f\'({dm(xD)}) = 0$',
                  a2A=f'$a \\approx {r(co[0])}$, $b \\approx {r(co[1])}$, $c \\approx {r(co[2])}$, $d \\approx {r(co[3])}$',
                  a2B=f'$a \\approx {r(-co[0])}$, $b \\approx {r(-co[1])}$, $c \\approx {r(co[2])}$, $d \\approx {r(co[3])}$',
                  a2C=f'$a \\approx {r(co[0])}$, $b \\approx {r(co[1])}$, $c \\approx {r(-co[2])}$, $d \\approx {r(-co[3])}$',
                  a2D=f'$a \\approx {r(co[1])}$, $b \\approx {r(co[0])}$, $c \\approx {r(co[3])}$, $d \\approx {r(co[2])}$',
                  b1A=f'$\\approx {dm(round(rf, 5))}$', b1B=f'$\\approx {dm(round(abs(AN - Aex), 2))}$', b1C=f'$\\approx {dm(round(abs(AN - Aex) / AN * 10, 5))}$', b1D=f'$\\approx {dm(round(Aex / AN, 5))}$',
                  c1A='größerer senkrechter Abstand $E(x) - K(x)$', c1B='größere Steigung von $K$', c1C='größerer Erlös $E(x)$ allein', c1D='kleinere Kosten $K(x)$ allein'))
T.write(V)

# ---------------------------------------------------------------- 8 LKW-Test
T = Alt('bhs-2016-PT1-B-HTL-lkw test', 'lkw-test-geschwindigkeit-weg', 'LKW-Test: Geschwindigkeit, Weg und Bremsbeginn',
        ['teil b', 'geschwindigkeit', 'weg', 'beschleunigung', 'wendestelle', 'sinusfunktion'], grade=12, diff=3, mins=25)
T.context = ('Ein LKW wird getestet. Bei einer ersten Fahrt beschleunigt er aus dem Stand gleichmäßig in [[o.t1]] s auf [[o.v1]] m/s und fährt danach bis $t = 10$ s mit konstanter Geschwindigkeit. '
             'Bei einer zweiten Fahrt wird er beschleunigt und unmittelbar danach abgebremst; der zurückgelegte Weg ist $s(t) = [[o.A]] \\cdot \\sin([[o.k]] t - [[o.ph]]) + [[o.A]]$ ($t$ in s, $s$ in m).')
T.mc('a1', 'A4 4.5', 'Welchen Weg legt der LKW bei der ersten Fahrt in den ersten 10 Sekunden zurück?', 'Fläche unter dem Geschwindigkeit-Zeit-Graphen.', '$\\frac{[[o.t1]] \\cdot [[o.v1]]}{2} + [[o.v1]] \\cdot [[o.r]] = [[o.s10]]$ m')
T.mc('a2', 'A4 4.2', 'Welche Beschleunigung hat der LKW bei der ersten Fahrt in den Zeitintervallen $]0; [[o.t1]][$ und $][[o.t1]]; 10[$?', 'Steigung des Geschwindigkeitsgraphen.',
     '$\\frac{[[o.v1]]}{[[o.t1]]} \\approx [[o.acc]]$ m/s² bzw. $0$ m/s² (konstante Geschwindigkeit)')
T.mc('b1', 'B-HTL 4.4', 'Warum gibt die Wendestelle von $s$ den Beginn des Bremsvorgangs an?', 'Die Geschwindigkeit ist $s\'$.', 'Bis zur Wendestelle nimmt $s\'$ (die Geschwindigkeit) zu, danach ab: dort beginnt das Bremsen.')
T.mc('b2', 'B-HTL 4.2', 'Zu welchem Zeitpunkt beginnt der Bremsvorgang, und wie groß ist die Geschwindigkeit dann?', '$s\'\'(t) = 0$.',
     '$[[o.k]] t - [[o.ph]] = 0 \\Rightarrow t = [[o.tw]]$ s; $s\'([[o.tw]]) = [[o.A]] \\cdot [[o.k]] = [[o.vmax]]$ m/s')
V = []
for (v1, t1), (A, k, ph) in grid([(7, 7), (6, 5), (8, 6), (9, 6), (6, 4), (10, 8)], [(42, 0.25, 1.5), (40, 0.2, 1.5), (45, 0.3, 1.5), (42, 0.25, 1.2), (36, 0.3, 1.8)]):
    s10 = t1 * v1 / 2 + v1 * (10 - t1)
    tw = ph / k
    V.append(dict(v1=v1, t1=t1, r=10 - t1, s10=dm(s10), acc=dm(round(v1 / t1, 2)), A=A, k=dm(k), ph=dm(ph), tw=dm(round(tw, 2)), vmax=dm(round(A * k, 2)),
                  a1A=f'${dm(s10)}$ m', a1B=f'${dm(v1 * 10)}$ m', a1C=f'${dm(v1 * 10 / 2)}$ m', a1D=f'${dm(t1 * v1 + v1 * (10 - t1) / 2)}$ m',
                  a2A=f'$\\approx {dm(round(v1 / t1, 2))}$ m/s² bzw. $0$ m/s²', a2B=f'$\\approx {dm(round(v1 / t1, 2))}$ m/s² bzw. ${v1}$ m/s²',
                  a2C=f'${v1}$ m/s² bzw. $0$ m/s²', a2D=f'$\\approx {dm(round(v1 / t1 / 2, 2))}$ m/s² bzw. $0$ m/s²',
                  b1A='Bis dorthin wächst $s\'$, danach fällt $s\'$.', b1B='Dort ist der Weg maximal.', b1C='Dort ist die Geschwindigkeit null.', b1D='Dort ist die Beschleunigung maximal.',
                  b2A=f'$t = {dm(round(tw, 2))}$ s; ${dm(round(A * k, 2))}$ m/s', b2B=f'$t = {dm(round(tw, 2))}$ s; ${dm(round(A, 2))}$ m/s',
                  b2C=f'$t = {dm(round(ph * k, 3))}$ s; ${dm(round(A * k, 2))}$ m/s', b2D=f'$t = {dm(round((ph + math.pi / 2) / k, 2))}$ s; $0$ m/s'))
T.write(V)

# ---------------------------------------------------------------- 9 Abbau von Arzneimitteln
T = Alt('bhs-2016-PT1-B-HTL-abbau von arzneimitteln', 'arzneimittel-abbau-modelle', 'Abbau von Arzneimitteln', ['teil b', 'exponentialfunktion', 'ableitung', 'kruemmung', 'halbwertszeit', 'lineares-modell'],
        grade=12, diff=3, mins=25)
T.context = ('Nach Einnahme einer Tablette wird die Wirkstoffmenge im Blut durch $m(t) = [[o.M]] \\cdot \\left(1 - e^{-[[o.l]] t}\\right) - [[o.be]] t$ beschrieben ($t$ in min, $m$ in mg). '
             'Bei einem anderen Medikament sind zu Beginn [[o.W0]] mg im Blut, nach [[o.Tb]] Minuten nur noch [[o.fr]] dieser Menge.')
T.mc('a1', 'B-HTL 2.2', 'Zu welchem Zeitpunkt ist der Wirkstoff vollständig abgebaut?', '$m(t) = 0$ mit $t > 0$ (Technologie).', '$t \\approx [[o.t0]]$ min')
T.mc('a2', 'B-HTL 4.2', 'Zu welchem Zeitpunkt beträgt die momentane Änderungsrate $[[o.r]]$ mg/min?', '$m\'(t) = [[o.Ml]] \\cdot e^{-[[o.l]] t} - [[o.be]]$.', '$t = \\frac{\\ln\\left(\\frac{[[o.Ml]]}{[[o.r]] + [[o.be]]}\\right)}{[[o.l]]} \\approx [[o.tr]]$ min')
T.mc('a3', 'B-HTL 4.4', 'Warum ist $m$ überall negativ gekrümmt?', '$m\'\'(t)$ bestimmen.', '$m\'\'(t) = -[[o.Ml2]] \\cdot e^{-[[o.l]] t} < 0$ für alle $t$.')
T.mc('b1', 'B-HTL 2.2', 'Welche Halbwertszeit hat das exponentielle Modell für das zweite Medikament?', '$[[o.fr]] = \\left(\\frac{1}{2}\\right)^{[[o.kk]]}$.', '$[[o.kk]] \\cdot T_{1/2} = [[o.Tb]] \\Rightarrow T_{1/2} = [[o.th]]$ min')
T.mc('b2', 'A3 3.6', 'Für welches Modell des zweiten Medikaments gilt zu jedem Zeitpunkt $\\frac{\\mathrm{d}W}{\\mathrm{d}t} = [[o.sl]]$?', 'Konstante Änderungsrate.',
     'Für das lineare Modell: $\\frac{[[o.W1]] - [[o.W0]]}{[[o.Tb]]} = [[o.sl]]$ mg/min')
FR = {2: '\\frac{1}{4}', 3: '\\frac{1}{8}', 4: '\\frac{1}{16}'}
FRT = {2: 'ein Viertel', 3: 'ein Achtel', 4: 'ein Sechzehntel'}
V = []
for (M, l, be), r, (W0, Tb, kk) in grid([(20, 0.05, 0.125), (25, 0.04, 0.1), (30, 0.05, 0.15), (20, 0.06, 0.1), (24, 0.05, 0.12)], [0.5, 0.3, 0.2],
                                         [(200, 120, 3), (160, 90, 3), (240, 100, 2), (320, 160, 4), (200, 80, 2)]):
    m = lambda t: M * (1 - math.exp(-l * t)) - be * t
    t0 = solve(m, 20, 2000)
    Ml = M * l
    if r + be >= Ml:
        continue
    tr = math.log(Ml / (r + be)) / l
    W1 = W0 / 2 ** kk
    sl = (W1 - W0) / Tb
    V.append(dict(M=M, l=dm(l), be=dm(be), t0=dm(round(t0, 1)), r=dm(r), Ml=dm(round(Ml, 4)), Ml2=dm(round(Ml * l, 5)), tr=dm(round(tr, 2)), W0=W0, Tb=Tb, fr=FRT[kk],
                  kk=kk, th=dm(round(Tb / kk, 2)), W1=dm(W1), sl=dm(round(sl, 4)),
                  a1A=f'$\\approx {dm(round(t0, 1))}$ min', a1B=f'$\\approx {dm(round(math.log(Ml / be) / l, 1))}$ min', a1C=f'$\\approx {dm(round(math.log(2) / l, 1))}$ min', a1D=f'$\\approx {dm(round(1 / l, 1))}$ min',
                  a2A=f'$\\approx {dm(round(tr, 2))}$ min', a2B=f'$\\approx {dm(round(math.log(Ml / r) / l, 2))}$ min', a2C=f'$\\approx {dm(round(math.log(M / (r + be)) / l, 2))}$ min',
                  a2D=f'$\\approx {dm(round(math.log((r + be) / Ml) / l, 2))}$ min',
                  a3A='$m\'\' < 0$ überall', a3B='$m\' < 0$ überall', a3C='$m > 0$ überall', a3D='$m\'\'$ wechselt das Vorzeichen bei der Maximumstelle.',
                  b1A=f'${dm(round(Tb / kk, 2))}$ min', b1B=f'${dm(round(Tb / 2 ** kk, 2))}$ min', b1C=f'${dm(round(Tb / 2, 2))}$ min' if kk != 2 else f'${dm(round(Tb * 2, 2))}$ min',
                  b1D=f'${dm(round(Tb * math.log(2) / kk / 2, 2))}$ min',
                  b2A=f'linear, Steigung ${dm(round(sl, 4))}$', b2B=f'exponentiell, Halbwertszeit ${dm(round(Tb / kk, 2))}$ min', b2C='für beide Modelle', b2D='für keines der beiden Modelle'))
T.write(V)

# ---------------------------------------------------------------- 10 Fertigbetonelement
T = Alt('bhs-2016-PT1-B-HTL-fertigbetonelement mit dreieckiger grundfläche', 'fertigbetonelement-dreieck-kosten', 'Fertigbetonelement: Dreieck und Gewinnbereich',
        ['teil b', 'gleichungssystem', 'cosinussatz', 'kostenfunktion', 'erloesfunktion'], grade=11, diff=3, mins=25)
T.context = ('Die Grundfläche eines Fertigbetonelements ist ein Dreieck mit den Seiten $a$, $b$, $c$: Der Umfang beträgt [[o.P]] cm, $c$ ist [[o.mw]] so lang wie $a$, und $b$ ist um [[o.dd]] cm länger als $a$. '
             'Für die Produktion gilt $K(x) = [[o.k3]] x^3 - [[o.k2]] x^2 + [[o.k1]] x + [[o.k0]]$ ($x$ in ME, $K$ in GE); verkauft wird zu einem fixen Preis pro ME.')
T.mc('a1', 'A2 2.8', 'Wie lang sind die drei Seiten?', '$a + b + c = [[o.P]]$, $c = [[o.mm]] a$, $b = a + [[o.dd]]$.', '$a = [[o.a]]$ cm, $b = [[o.b]]$ cm, $c = [[o.c]]$ cm')
T.mc('a2', 'B-HTL 2.1', 'Wie groß ist der größte Winkel des Dreiecks?', 'Er liegt der längsten Seite $c$ gegenüber; Cosinussatz.', '$\\cos \\gamma = \\frac{a^2 + b^2 - c^2}{2 a b} \\Rightarrow \\gamma \\approx [[o.g]]°$')
T.mc('b1', 'A3 3.9', 'Warum ist die Stelle des maximalen Gewinns unabhängig von den Fixkosten?', 'Was bewirkt eine Änderung der Fixkosten am Graphen von $G$?',
     'Fixkosten verschieben den Graphen der Gewinnfunktion nur senkrecht; die Extremstelle bleibt gleich.')
T.mc('c1', 'A3 3.8', 'Zu welchem Preis pro ME muss verkauft werden, damit die untere Grenze des Gewinnbereichs bei $[[o.xg]]$ ME liegt?', '$E([[o.xg]]) = K([[o.xg]])$ mit $E(x) = p x$.',
     '$p = \\frac{K([[o.xg]])}{[[o.xg]]} \\approx [[o.p]]$ GE/ME')
V = []
for (P, mm, dd), (k3, k2, k1, k0), xg in grid([(150, 2, 10), (120, 2, 8), (180, 1.5, 12), (140, 1.5, 6), (160, 2, 16)], [(0.04, 0.5, 2.2, 1.5), (0.05, 0.6, 2.5, 2), (0.03, 0.4, 2, 1)],
                                               [3.5, 3, 4]):
    a = (P - dd) / (2 + mm)
    b = a + dd
    c = mm * a
    g = math.degrees(math.acos((a * a + b * b - c * c) / (2 * a * b)))
    K = lambda x: k3 * x ** 3 - k2 * x ** 2 + k1 * x + k0
    p = K(xg) / xg
    V.append(dict(P=P, mm=dm(mm), mw='doppelt' if mm == 2 else 'eineinhalbmal', dd=dd, a=dm(round(a, 2)), b=dm(round(b, 2)), c=dm(round(c, 2)), g=dm(round(g, 2)),
                  k3=dm(k3), k2=dm(k2), k1=dm(k1), k0=dm(k0), xg=dm(xg), p=dm(round(p, 3)),
                  a1A=f'$a = {dm(round(a, 2))}$, $b = {dm(round(b, 2))}$, $c = {dm(round(c, 2))}$', a1B=f'$a = {dm(round(P / 3, 2))}$, $b = {dm(round(P / 3 + dd, 2))}$, $c = {dm(round(mm * P / 3, 2))}$',
                  a1C=f'$a = {dm(round((P + dd) / (2 + mm), 2))}$, $b = {dm(round((P + dd) / (2 + mm) + dd, 2))}$, $c = {dm(round(mm * (P + dd) / (2 + mm), 2))}$',
                  a1D=f'$a = {dm(round(P / (2 + mm), 2))}$, $b = {dm(round(P / (2 + mm) + dd, 2))}$, $c = {dm(round(mm * P / (2 + mm), 2))}$',
                  a2A=f'$\\approx {dm(round(g, 2))}°$', a2B=f'$\\approx {dm(round(180 - g, 2))}°$', a2C=f'$\\approx {dm(round(math.degrees(math.acos((a * a + c * c - b * b) / (2 * a * c))), 2))}°$',
                  a2D=f'$\\approx {dm(round(math.degrees(math.atan(c / b)), 2))}°$',
                  b1A='Fixkosten verschieben $G$ nur senkrecht.', b1B='Fixkosten sind bei der Produktion vernachlässigbar.', b1C='Fixkosten verändern nur den Preis.',
                  b1D='Fixkosten verschieben $G$ waagrecht.',
                  c1A=f'$\\approx {dm(round(p, 3))}$ GE/ME', c1B=f'$\\approx {dm(round(K(xg), 3))}$ GE/ME', c1C=f'$\\approx {dm(round(3 * k3 * xg ** 2 - 2 * k2 * xg + k1, 3))}$ GE/ME',
                  c1D=f'$\\approx {dm(round((K(xg) - k0) / xg, 3))}$ GE/ME'))
T.write(V)

# ---------------------------------------------------------------- HTL 2, 7 Förderbänder
T = Alt('bhs-2016-PT1-B-HTL-förderbänder', 'foerderbaender-bewegung-ableitung', 'Förderbänder: Bewegung von Werkstücken', ['teil b', 'exponentialfunktion', 'ableitung', 'geschwindigkeit', 'kettenregel'],
        grade=12, diff=3, mins=20)
T.context = ('Ein Werkstück bewegt sich auf einem Förderband; seine Entfernung zu einem Bezugspunkt ist $s(t) = [[o.al]] \\cdot e^{-4t} - [[o.be]] \\cdot e^{-t} + [[o.ga]]$ ($t$ in s, $s$ in m). '
             'Die Geschwindigkeit eines anderen Werkstücks ist $v(t) = [[o.A]] \\cdot \\sin([[o.w]] t)$ (in m/s).')
T.mc('a1', 'B-HTL 4.2', 'Was gibt $s\'(0)$ an, und welchen Wert hat es?', '$s\'(t) = -[[o.al4]] e^{-4t} + [[o.be]] e^{-t}$.', 'Die Geschwindigkeit zu Beginn: $s\'(0) = [[o.v0]]$ m/s')
T.mc('a2', 'B-HTL 4.4', 'Welche Geschwindigkeit hat das Werkstück zu dem Zeitpunkt, zu dem die Beschleunigung null ist?', '$s\'\'(t) = [[o.al16]] e^{-4t} - [[o.be]] e^{-t} = 0$.',
     '$t = \\frac{1}{3} \\ln\\left(\\frac{[[o.al16]]}{[[o.be]]}\\right) \\approx [[o.tz]]$ s; $s\'([[o.tz]]) \\approx [[o.vz]]$ m/s')
T.mc('b1', 'A4 4.5', 'Was bedeutet der Flächeninhalt unter dem Graphen der Beschleunigung $a$ im Intervall $\\lbrack t_1; t_2 \\rbrack$?', '$\\int a(t)\\,\\mathrm{d}t$.',
     'Die Zunahme der Geschwindigkeit des Werkstücks in diesem Zeitintervall.')
T.mc('c1', 'B-HTL 4.2', 'Wie lautet $v\'(t)$, und wodurch entsteht der Vorfaktor?', 'Kettenregel.', '$v\'(t) = [[o.Aw]] \\cdot \\cos([[o.w]] t)$: Der Faktor $[[o.A]] \\cdot [[o.w]]$ entsteht durch die innere Ableitung (Kettenregel).')
V = []
for (al, be, ga), (A, w) in grid([(0.4, 0.1, 0.5), (0.3, 0.2, 0.6), (0.5, 0.1, 0.4), (0.4, 0.2, 0.5), (0.6, 0.15, 0.3)], [(1.3, 20), (1.5, 10), (0.8, 25), (2, 15), (1.2, 30)]):
    ds = lambda t: -4 * al * math.exp(-4 * t) + be * math.exp(-t)
    tz = math.log(16 * al / be) / 3
    V.append(dict(al=dm(al), be=dm(be), ga=dm(ga), al4=dm(round(4 * al, 2)), al16=dm(round(16 * al, 2)), v0=dm(round(ds(0), 2)), tz=dm(round(tz, 3)), vz=dm(round(ds(tz), 4)),
                  A=dm(A), w=w, Aw=dm(round(A * w, 2)),
                  a1A=f'Anfangsgeschwindigkeit: ${dm(round(ds(0), 2))}$ m/s', a1B=f'Anfangsposition: ${dm(round(al - be + ga, 2))}$ m', a1C=f'Anfangsbeschleunigung: ${dm(round(16 * al - be, 2))}$ m/s²',
                  a1D=f'Anfangsgeschwindigkeit: ${dm(round(4 * al - be, 2))}$ m/s',
                  a2A=f'$\\approx {dm(round(ds(tz), 4))}$ m/s', a2B=f'$\\approx {dm(round(ds(0), 4))}$ m/s', a2C=f'$\\approx {dm(round(ds(math.log(4 * al / be) / 3), 4))}$ m/s',
                  a2D='$0$ m/s',
                  b1A='Zunahme der Geschwindigkeit', b1B='zurückgelegter Weg', b1C='mittlere Beschleunigung', b1D='Endposition des Werkstücks',
                  c1A=f'$v\'(t) = {dm(round(A * w, 2))} \\cos({w} t)$ (Kettenregel)', c1B=f'$v\'(t) = {dm(A)} \\cos({w} t)$ (Faktorregel)', c1C=f'$v\'(t) = -{dm(round(A * w, 2))} \\cos({w} t)$ (Kettenregel)',
                  c1D=f'$v\'(t) = {dm(round(A / w, 4))} \\cos({w} t)$ (Kettenregel)'))
T.write(V)

# ---------------------------------------------------------------- HTL 2, 9 Kondensatoren
T = Alt('bhs-2016-PT1-B-HTL-kondensatoren', 'kondensatoren-entladung-dgl', 'Kondensatoren: Entladung, Ladung und Differentialgleichung',
        ['teil b', 'exponentialfunktion', 'tangente', 'integral', 'differentialgleichung', 'komplexe-zahlen'], grade=13, diff=4, mins=30)
T.context = ('Beim Entladen eines Kondensators gilt $u_C(t) = [[o.U]] \\cdot e^{-t/[[o.tau]]}$ ($t$ in ms, $u_C$ in V). Für den Entladestrom über einen Widerstand gilt $i_C(t) = \\frac{U_0}{R} \\cdot e^{-\\frac{t}{RC}}$.')
T.mc('a1', 'B-HTL 4.2', 'Welche Gleichung hat die Tangente an $u_C$ bei $t = [[o.tau]]$, und wo schneidet sie die $t$-Achse?', 'Punkt $([[o.tau]] \\mid [[o.U]] e^{-1})$, Steigung $-\\frac{[[o.U]]}{[[o.tau]]} e^{-1}$.',
     '$y = [[o.kt]] \\cdot t + [[o.dt]]$; Nullstelle bei $t = 2 \\cdot [[o.tau]] = [[o.t2]]$ ms')
T.mc('b1', 'B-HTL 4.3', 'Welche Ladung $q(\\tau) = \\int_0^{\\tau} i_C(t)\\,\\mathrm{d}t$ fließt bis $\\tau = RC$ ab, wenn $U_0 = [[o.U0]]$ V und $C = [[o.Cm]]$ mF?', 'Stammfunktion: $-U_0 C \\cdot e^{-\\frac{t}{RC}}$.',
     '$q(\\tau) = U_0 C \\left(1 - e^{-1}\\right) \\approx [[o.q]]$ C')
T.mc('c1', 'B-HTL 1.2', 'Für ein RC-Glied gilt $G(\\omega) = \\frac{1}{1 + j \\omega R C}$. Welchen Wert hat $\\varphi = \\arg(G)$ für $\\omega R C = [[o.wrc]]$?', 'Argument des Nenners mit negativem Vorzeichen.',
     '$\\varphi = -\\arctan([[o.wrc]]) \\approx [[o.ph]]°$ – negativ für alle $\\omega > 0$.')
T.mc('d1', 'B-HTL 4.7', 'Beim Einschalten gilt $\\frac{\\mathrm{d}u_C}{\\mathrm{d}t} + \\frac{u_C}{[[o.tau]]} = \\frac{[[o.Ue]]}{[[o.tau]]}$ mit $u_C(0) = 2$ V. Welche spezielle Lösung ergibt sich?',
     'Allgemeine Lösung $u_C(t) = U_0 - K e^{-t/\\tau}$.', '$u_C(t) = [[o.Ue]] - [[o.Kd]] \\cdot e^{-t/[[o.tau]]}$')
V = []
for (U, tau), (U0, Cm), wrc, Ue in grid([(12, 4), (10, 5), (24, 2), (9, 3), (15, 6)], [(12, 2), (10, 4.7), (24, 1), (5, 10)], [0.5, 1, 2, 3], [10, 12, 5, 1]):
    kt = -U / tau / math.e
    dt = 2 * U / math.e
    q = U0 * Cm / 1000 * (1 - 1 / math.e)
    ph = -math.degrees(math.atan(wrc))
    Kd = Ue - 2
    V.append(dict(U=U, tau=tau, kt=dm(round(kt, 3)), dt=dm(round(dt, 3)), t2=2 * tau, U0=U0, Cm=dm(Cm), q=dm(round(q, 5)), wrc=dm(wrc), ph=dm(round(ph, 2)), Ue=Ue,
                  Kd=dm(Kd) if Kd >= 0 else f'({dm(Kd)})',
                  a1A=f'$y = {dm(round(kt, 3))} t + {dm(round(dt, 3))}$; $t = {2 * tau}$', a1B=f'$y = {dm(round(kt, 3))} t + {dm(round(U / math.e, 3))}$; $t = {tau}$',
                  a1C=f'$y = {dm(round(-U / tau, 3))} t + {dm(round(2 * U, 3))}$; $t = {2 * tau}$', a1D=f'$y = {dm(round(-kt, 3))} t$; $t = 0$',
                  b1A=f'$\\approx {dm(round(q, 5))}$ C', b1B=f'$\\approx {dm(round(U0 * Cm / 1000, 5))}$ C', b1C=f'$\\approx {dm(round(U0 * Cm / 1000 / math.e, 5))}$ C',
                  b1D=f'$\\approx {dm(round(U0 * Cm * (1 - 1 / math.e), 3))}$ C',
                  c1A=f'$\\approx {dm(round(ph, 2))}°$', c1B=f'$\\approx {dm(round(-ph, 2))}°$', c1C=f'$\\approx {dm(round(-math.degrees(math.atan(1 / wrc)), 2))}°$' if wrc != 1 else '$\\approx -90°$',
                  c1D=f'$\\approx {dm(round(-math.degrees(math.atan(wrc)) / 2, 2))}°$',
                  d1A=f'$u_C(t) = {Ue} - {dm(Kd) if Kd >= 0 else "(" + dm(Kd) + ")"} e^{{-t/{tau}}}$', d1B=f'$u_C(t) = {Ue} - {Ue} e^{{-t/{tau}}}$',
                  d1C=f'$u_C(t) = 2 - {Ue} e^{{-t/{tau}}}$', d1D=f'$u_C(t) = {Ue} + 2 e^{{-t/{tau}}}$'))
T.write(V)
