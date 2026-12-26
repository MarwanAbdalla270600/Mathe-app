"""Altmatura BHS – Teil B 2016-PT2, Teile ohne SRDP-Gegenstück: Waschmittel HTL (a3, b, c3), Angry Birds HTL/BAfEP (b–e).
Lieblingsspielformen (BAfEP) ist durch den SRDP-Pool abgedeckt (Rest: Diagramme zeichnen)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, gauss, r0, r1, r2, r3, r4

seed(32135)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def sgn(x, d=2):
    return f'+ {dm(round(x, d))}' if x >= 0 else f'- {dm(round(-x, d))}'


# ---------------------------------------------------------------- Waschmittel (HTL)
T = Alt('bhs-2016-PT2-B-HTL-waschmittel', 'waschmittel-saettigung-lambda-kostenfunktion-gewinn-quadratisch', 'Waschmittel: Einfluss von λ, Kostenfunktion 3. Grades und Art der Gewinnfunktion',
        ['teil b', 'saettigungsfunktion', 'kostenfunktion', 'gleichungssystem', 'gewinnfunktion'], grade=12, diff=2, mins=20)
T.context = 'Die Firma Blitzweiß produziert ein neues Waschmittel.'
T.mc('a3', ['B-HTL 4.1', 'A3 3.2'], 'Die Verkaufszahl in Abhängigkeit vom Werbeaufwand $x$ ist $V(x) = a - b \\cdot e^{-\\lambda x}$ mit $a > b > 0$. Wie ändert sich der Graph, wenn $\\lambda$ durch einen größeren Wert ersetzt wird ($a$, $b$ unverändert)?',
     'Je größer $\\lambda$, desto schneller geht $e^{-\\lambda x}$ gegen 0.', '[[o.a3A]]')
T.mc('b1', 'A3 3.3', 'Die Kostenfunktion $K(x) = a x^3 + b x^2 + c x + d$ ($x$ in ME, $K$ in GE) hat Fixkosten von [[o.F]] GE; außerdem gilt $K([[o.x1]]) = [[o.k1]]$, $K([[o.x2]]) = [[o.k2]]$ und $K([[o.x3]]) = [[o.k3]]$. Welche Koeffizienten ergeben sich?',
     'Fixkosten: $K(0) = d$. Die drei anderen Bedingungen liefern ein lineares Gleichungssystem für $a$, $b$, $c$.', '[[o.b1A]]')
T.mc('c3', 'A3 3.2', 'Die Kostenfunktion $K$ eines Produkts ist linear, die Erlösfunktion $E$ quadratisch. Warum ist die Gewinnfunktion quadratisch?', '$G = E - K$', '[[o.c3A]]')
V = []
for F, xs, co in grid([300, 400, 500, 600], [(20, 30, 50), (10, 25, 40), (20, 40, 60), (15, 30, 45), (10, 20, 50)], [(0.002, -0.08, 5), (0.003, -0.1, 4), (0.001, -0.05, 6), (0.004, -0.15, 3.5)]):
    a, b, c = co
    K = lambda x: a * x ** 3 + b * x ** 2 + c * x + F
    ks = [round(K(x), 2) for x in xs]
    sol = gauss([[x ** 3, x ** 2, x] for x in xs], [k - F for k in ks])
    o = dict(F=F, x1=xs[0], x2=xs[1], x3=xs[2], k1=dm(ks[0]), k2=dm(ks[1]), k3=dm(ks[2]))
    txt = ['Der Graph nähert sich schneller dem Wert $a$; der Startwert $a - b$ bleibt gleich.', 'Der Graph nähert sich langsamer dem Wert $a$; der Startwert $a - b$ bleibt gleich.',
           'Der Graph nähert sich schneller einem größeren Grenzwert.', 'Der Graph beginnt bei einem höheren Startwert und hat denselben Verlauf.', 'Der Graph nähert sich schneller dem Wert $a$, beginnt aber bei $a$.']
    o.update(four('a3', txt[0], txt[1:]))
    ct = lambda A, B, C, D: f'$a = {dm(round(A, 4))}$, $b = {dm(round(B, 3))}$, $c = {dm(round(C, 2))}$, $d = {D}$'
    o.update(four('b1', ct(*sol, F), [ct(*sol, 0), ct(sol[0], -sol[1], sol[2], F), ct(-sol[0], sol[1], sol[2], F), ct(sol[2], sol[1], sol[0], F)]))
    ok = 'Die Differenz einer quadratischen und einer linearen Funktion ist wieder eine quadratische Funktion (der quadratische Term bleibt erhalten).'
    wr = ['Weil der Gewinn zuerst steigt und dann fällt.', 'Weil Kosten und Erlös zwei Schnittpunkte haben.', 'Weil das Produkt aus einer linearen und einer quadratischen Funktion quadratisch ist.',
          'Weil die Kostenfunktion den Fixkostenanteil enthält.']
    o.update(four('c3', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Angry Birds (HTL, BAfEP)
T = Alt('bhs-2016-PT2-B-HTL-angry birds', 'angry-birds-tangente-polynom-bedingungen-abstand-flaeche', 'Angry Birds: Tangente, Polynom aus Bedingungen, Abstand und Fläche unter dem Geschwindigkeitsgraphen',
        ['teil b', 'tangente', 'polynomfunktion', 'gleichungssystem', 'pythagoras', 'flaeche-unter-kurve'], grade=12, diff=2, mins=25, also=['bhs-2016-PT2-B-BAFEP-angry birds'])
T.context = 'Im Computerspiel Angry Birds werden Vögel mit einer Schleuder abgeschossen (Koordinaten in Längeneinheiten LE, $x$ … horizontale Entfernung vom Abschusspunkt, Höhe über dem horizontalen Boden).'
T.mc('b1', 'A4 4.4', 'Die Flugbahn von Chuck ist zu Beginn $g(x) = -[[o.ga]] x^2 + [[o.gb]] x + [[o.gc]]$. Bei $x = [[o.x0]]$ fliegt der Vogel entlang der Tangente weiter. Wie lautet die Tangentengleichung im Punkt $P = ([[o.x0]] \\mid g([[o.x0]]))$?',
     'Tangente: $t(x) = g\'([[o.x0]]) \\cdot (x - [[o.x0]]) + g([[o.x0]])$.', '[[o.b1A]]')
T.mc('c1', ['B-HTL 3.3', 'B-BAFEP 4.1'], 'Die Flugbahn von Matilda ist der Graph einer Polynomfunktion 3. Grades $p(x) = a x^3 + b x^2 + c x + d$. Er schneidet die senkrechte Achse bei [[o.d]], verläuft durch $A = ([[o.ax]] \\mid [[o.ay]])$ und $B = ([[o.bx]] \\mid [[o.by]])$, und $A$ ist ein Hochpunkt. Welches Gleichungssystem liefert die Koeffizienten?',
     'Vier Bedingungen: $p(0)$, $p([[o.ax]])$, $p([[o.bx]])$ und $p\'([[o.ax]]) = 0$.', '[[o.c1A]]')
T.mc('d1', ['A2 2.12', 'A3 3.2'], 'Bei einem anderen Angriff gilt $h(x) = x^3 - [[o.h2]] x^2 + [[o.h1]] x + [[o.h0]]$. Ein Schwein befindet sich im Punkt $P = ([[o.px]] \\mid [[o.py]])$. Wie weit ist das Schwein vom Abschusspunkt $(0 \\mid 0)$ entfernt, und liegt $P$ auf der Flugbahn?',
     'Abstand mit dem Satz von Pythagoras; $h([[o.px]])$ mit $[[o.py]]$ vergleichen.', '[[o.d1A]]')
T.mc('e1', 'A4 4.8', 'Im Geschwindigkeit-Zeit-Diagramm eines Vogels ist die Fläche zwischen dem Graphen und der Zeitachse im Intervall $\\lbrack [[o.t1]];\\ [[o.t2]] \\rbrack$ markiert. Was gibt ihr Inhalt an?', 'Integral der Geschwindigkeit über die Zeit.', '[[o.e1A]]')
V = []
for (ga, gb, gc, x0), (d, ax, ay, bx, by), (h2, h1, h0, px), (t1, t2) in grid([(0.5, 5, 3, 3), (0.4, 4, 2, 2), (0.6, 6, 4, 4), (0.5, 4, 1, 2), (0.3, 3, 2, 3)], [(12, 1, 16, 5, 32), (10, 2, 18, 6, 30), (8, 1, 12, 4, 20), (15, 2, 22, 5, 35)],
                                                                         [(6, 7, 8, 5), (5, 6, 7, 4), (6, 10, 5, 5), (4, 5, 6, 3)], [(1, 3), (0.5, 2.5), (2, 3.5)]):
    g = lambda x: -ga * x * x + gb * x + gc
    k = -2 * ga * x0 + gb
    dd = g(x0) - k * x0
    tg = lambda kk, D: f'$t(x) = {dm(round(kk, 2))} x {sgn(D)}$'
    o = dict(ga=dm(ga), gb=dm(gb), gc=dm(gc), x0=x0, d=d, ax=ax, ay=ay, bx=bx, by=by, h2=h2, h1=h1, h0=h0, px=px, t1=dm(t1), t2=dm(t2))
    o.update(four('b1', tg(k, dd), [tg(k, g(x0)), tg(g(x0), dd), tg(-k, g(x0) + k * x0), tg(-2 * ga, gb)]))
    cf = lambda n: '' if n == 1 else str(n)
    sy = lambda *e: '; '.join(f'${x}$' for x in e)
    I, II, III, IV = f'd = {d}', f'{cf(ax ** 3)} a + {cf(ax ** 2)} b + {cf(ax)} c + d = {ay}', f'{bx ** 3} a + {bx ** 2} b + {bx} c + d = {by}', f'{3 * ax * ax} a + {2 * ax} b + c = 0'
    o.update(four('c1', sy(I, II, III, IV), [sy(I, II, III, f'{6 * ax} a + 2 b = 0'), sy(I, II, III, f'{3 * ax * ax} a + {2 * ax} b + c = {ay}'), sy(f'a = {d}', II, III, IV), sy(I, II, III, f'{3 * bx * bx} a + {2 * bx} b + c = 0')]))
    hx = px ** 3 - h2 * px * px + h1 * px + h0
    py = hx if (d + px) % 2 else hx + 2
    o['py'] = py
    dist = math.hypot(px, py)
    on = py == hx
    tx = lambda dd_, yes: f'Abstand rund {de(round(dd_, 2))} LE; $P$ liegt {"" if yes else "nicht "}auf der Flugbahn.'
    o.update(four('d1', tx(dist, on), [tx(dist, not on), tx(px + py, on), tx(math.sqrt(abs(py * py - px * px)), on), tx(math.hypot(px, hx + 3), on)]))
    o.update(four('e1', f'den Weg, den der Vogel zwischen $t = {dm(t1)}$ s und $t = {dm(t2)}$ s zurücklegt', [f'die mittlere Geschwindigkeit zwischen $t = {dm(t1)}$ s und $t = {dm(t2)}$ s',
                                                                                                      f'die Beschleunigung zwischen $t = {dm(t1)}$ s und $t = {dm(t2)}$ s', f'die Flughöhe des Vogels zum Zeitpunkt $t = {dm(t2)}$ s',
                                                                                                      f'die Änderung der Geschwindigkeit zwischen $t = {dm(t1)}$ s und $t = {dm(t2)}$ s']))
    V.append(o)
T.write(V)

skip('bhs-2016-PT2-B-BAFEP-lieblingsspielformen', 'im-srdp-pool', 'Rechnerische Teile im SRDP-Pool (srdp-bhs-b-lieblingsspielformen-kindergarten); Rest Diagramme zeichnen')
