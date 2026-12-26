"""Altmatura BHS – Teil B 2020-PT3, Teile ohne SRDP-Gegenstück: Wohnanlage HAK/HUM (a1, c), Kondensator HTL (a, d2),
Grünbrücken HTL (c2, c3), Asymmetrisches Satteldach BAfEP/HTL (a2, a3, b3, b4); BMX-Bahn bis auf Grafikteile im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, gauss

seed(32457)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Wohnanlage (HAK, HUM)
T = Alt('bhs-2020-PT3-B-HAK-wohnanlage', 'wohnanlage-kostenaufteilung-tilgungsplan-zinssatz', 'Wohnanlage: Sanierungskosten proportional aufteilen, Zinssatz und Tilgungsplan ergänzen',
        ['teil b', 'proportionalitaet', 'tilgungsplan', 'annuitaet', 'zinssatz'], grade=12, diff=2, mins=18, also=['bhs-2020-PT3-B-HUM-wohnanlage'])
T.context = 'Eine Wohnanlage wird saniert.'
T.mc('a1', ['B-HAK 3.4', 'B-HUM 3.3', 'A1 1.4'], 'Die Sanierungskosten von € [[o.C]] werden proportional zur Wohnungsgröße auf 4 Wohnungen mit [[o.sz]] m² aufgeteilt. Wie hoch ist der Anteil der größten Wohnung?', 'Kosten pro m² = Gesamtkosten : Gesamtfläche', '[[o.a1A]]')
T.mc('c1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Ein Kredit von € [[o.K]] wird bei fixem Jahreszinssatz mit der Annuität € [[o.A]] (letzte Zahlung kleiner) in 5 Jahren getilgt. Der Zinsanteil im 1. Jahr beträgt € [[o.Z1]]. Wie hoch ist der Jahreszinssatz?', '$i = \\frac{Z_1}{K}$', '[[o.c1A]]')
T.mc('c2', ['B-HAK 3.4', 'B-HUM 3.3'], 'Welche Werte stehen im Tilgungsplan in der Zeile für das 3. Jahr (Zinsanteil, Tilgungsanteil), und wie hoch ist die letzte Zahlung im 5. Jahr?', 'Restschuld nach dem 2. Jahr verzinsen; letzte Zahlung = Restschuld · $(1 + i)$', '[[o.c2A]]')
V = []
for C, sz, (K, i) in grid([52647.6, 48960, 61200, 44800], [[52, 60, 78, 102], [48, 64, 75, 93], [55, 68, 70, 107], [45, 58, 82, 115]], [(20000, 0.03), (24000, 0.025), (30000, 0.04), (18000, 0.035), (25000, 0.02)]):
    A = math.ceil(K * i / (1 - (1 + i) ** -5) / 100) * 100 + 100
    rs = [K]
    rows = []
    for y in range(1, 6):
        z = round(rs[-1] * i, 2)
        if y < 5:
            rows.append((z, round(A - z, 2)))
            rs.append(round(rs[-1] - (A - z), 2))
        else:
            last = round(rs[-1] + z, 2)
    if not (0 < rs[4] < A / (1 + i)):
        continue
    o = dict(C=et(C, 2), sz=', '.join(map(str, sz)), K=et(K, 0), A=et(A, 2), Z1=et(rows[0][0], 2))
    o.update(four('a1', eur(C * max(sz) / sum(sz)), [eur(C / 4), eur(C * max(sz) / 100), eur(C * min(sz) / sum(sz)), eur(C * max(sz) / (sum(sz) - max(sz)))]))
    pc = lambda v: f'${dm(round(v * 100, 2))}\\,\\%$'
    o.update(four('c1', pc(i), [pc(rows[0][0] / A), pc(A / K), pc(i * 2), pc(rows[0][0] / (K - A))]))
    z3, t3 = rows[2]
    r = lambda a, b, c: f'Zinsanteil {eur(a)}, Tilgungsanteil {eur(b)}; letzte Zahlung {eur(c)}'
    o.update(four('c2', r(z3, t3, last), [r(rows[0][0], A - rows[0][0], last), r(z3, t3, rs[4]), r(round(rs[3] * i, 2), round(A - rs[3] * i, 2), last), r(z3, t3, A)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kondensator (HTL)
T = Alt('bhs-2020-PT3-B-HTL-kondensator', 'kondensator-dgl-trennen-der-variablen-mittlere-spannung', 'Kondensator: Differenzialgleichung durch Trennen der Variablen lösen und mittlere Spannung deuten',
        ['teil b', 'differenzialgleichung', 'trennen-der-variablen', 'mittelwert', 'integral'], grade=13, diff=2, mins=15)
T.context = 'Beim Aufladen eines anfangs ungeladenen Kondensators gilt für die Kondensatorspannung $u$ (in V) die Differenzialgleichung $\\tau \\cdot \\frac{du}{dt} + u = U_0$ ($t$ in s, $U_0$ … Batteriespannung, $\\tau$ … Zeitkonstante).'
T.mc('a1', ['B-HTL 4.6', 'A4 4.8'], 'Welche Funktion ist die allgemeine Lösung dieser Differenzialgleichung (mit $C \\in \\mathbb{R}$)?', '$\\int \\frac{du}{U_0 - u} = \\int \\frac{dt}{\\tau}$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.6'], 'Für $U_0 = [[o.U]]$ V und $\\tau = [[o.tau]]$ s: Welche spezielle Lösung erfüllt die Anfangsbedingung $u(0) = 0$?', 'Anfangsbedingung einsetzen', '[[o.a2A]]')
T.mc('d2', ['B-HTL 4.5', 'A4 4.7'], 'Die Fläche unter dem Graphen von $u$ im Intervall $\\lbrack 0;\\ [[o.t1]] \\rbrack$ ist gleich groß wie ein Rechteck mit den Seiten $[[o.t1]]$ und $a$. Wie groß ist $a$, und was bedeutet $a$?', '$a = \\frac{1}{[[o.t1]]} \\int_0^{[[o.t1]]} u(t)\\,dt$', '[[o.d2A]]')
V = []
for U, tau, t1 in grid([20, 12, 9, 24, 15, 5], [2, 0.5, 4, 1.5, 3], [1, 2, 3, 5, 6]):
    if not 0.3 < t1 / tau < 4:
        continue
    o = dict(U=U, tau=dm(tau), t1=t1)
    g = lambda s: f'$u(t) = {s}$'
    o.update(four('a1', g('U_0 - C \\cdot e^{-\\frac{t}{\\tau}}'), [g('U_0 - C \\cdot e^{-\\tau t}'), g('C \\cdot e^{\\frac{t}{\\tau}} - U_0'), g('U_0 \\cdot t + C'), g('C \\cdot e^{-\\frac{t}{\\tau}}')]))
    ex = lambda a, b: f'$u(t) = {a} \\cdot (1 - e^{{-\\frac{{t}}{{{b}}}}})$'
    o.update(four('a2', ex(U, dm(tau)), [ex(U, dm(round(1 / tau, 3))), f'$u(t) = {U} \\cdot e^{{-\\frac{{t}}{{{dm(tau)}}}}}$', ex(-U, dm(tau)), f'$u(t) = {U} - e^{{-\\frac{{t}}{{{dm(tau)}}}}}$']))
    a = U - U * tau / t1 * (1 - math.exp(-t1 / tau))
    m = lambda v, s: f'$a \\approx {dm(round(v, 2))}$ V; {s}'
    ok = f'mittlere Kondensatorspannung im Zeitintervall von 0 bis {t1} s'
    o.update(four('d2', m(a, ok), [m(a, f'Kondensatorspannung zum Zeitpunkt {t1} s'), m(U * (1 - math.exp(-t1 / tau)), ok), m(U / 2, ok), m(a * t1, f'mittlere Änderungsrate der Spannung von 0 bis {t1} s')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Grünbrücken (HTL)
T = Alt('bhs-2020-PT3-B-HTL-grünbrücken', 'gruenbruecke-gelaender-parabel-bogenlaenge', 'Grünbrücken: Geländerlinie als Parabel und ihre Bogenlänge',
        ['teil b', 'quadratische-funktion', 'scheitelpunkt', 'bogenlaenge'], grade=12, diff=2, mins=10)
T.context = 'Als Geländer einer Grünbrücke ist eine Betonmauer geplant. Ihre obere Begrenzungslinie wird im Intervall $\\lbrack -[[o.L]];\\ [[o.L]] \\rbrack$ durch die quadratische Funktion $h$ beschrieben ($x$, $h(x)$ in m). Der Scheitelpunkt ist $A = (0 \\mid [[o.H]])$, außerdem verläuft der Graph durch $B = ([[o.L]] \\mid [[o.yB]])$.'
T.mc('c2', ['B-HTL 3.3', 'A3 3.4'], 'Welche Gleichung hat $h$?', '$h(x) = a \\cdot x^2 + [[o.H]]$', '[[o.c2A]]')
T.mc('c3', ['B-HTL 4.5', 'A4 4.6'], 'Wie lang ist der Graph von $h$ im Intervall $\\lbrack -[[o.L]];\\ [[o.L]] \\rbrack$?', '$s = \\int_{-[[o.L]]}^{[[o.L]]} \\sqrt{1 + (h\'(x))^2}\\,dx$', '[[o.c3A]]')
V = []
for H, yB, L in grid([14, 13, 15, 12, 16], [6, 5, 7, 8], [20, 18, 22, 25, 15]):
    if H - yB < 4:
        continue
    a = -(H - yB) / L ** 2
    o = dict(H=H, yB=yB, L=L)
    hh = lambda k, c: f'$h(x) = {dm(round(k, 5))} \\cdot x^2 + {c}$'
    o.update(four('c2', hh(a, H), [hh(-a, H), hh(a * L, H), hh(-(H - yB) / L, H), hh(-H / L ** 2, H)]))
    s = simpson(lambda x: math.sqrt(1 + (2 * a * x) ** 2), -L, L)
    m = lambda v: f'rund ${dm(round(v, 2))}$ m'
    o.update(four('c3', m(s), [m(2 * L), m(s / 2), m(simpson(lambda x: a * x * x + H, -L, L) / L), m(2 * math.hypot(L, H - yB)), m(s + 1)]))
    V.append(o)
T.write(V)
skip('bhs-2020-PT3-B-HTL-bmx bahn', 'im-srdp-pool', 'a und c im SRDP-Pool; b nur mit Profilgrafik (Punkt S, Periode) lösbar')

# ---------------------------------------------------------------- Asymmetrisches Satteldach (BAfEP, HTL)
T = Alt('bhs-2020-PT3-B-BAFEP-asymmetrisches satteldach', 'satteldach-spitzer-winkel-hausvolumen-querschnitt-integral', 'Asymmetrisches Satteldach: spitzer Winkel, Volumsformel und Querschnittsfläche mit Integral',
        ['teil b', 'trigonometrie', 'volumen', 'integral', 'relative-aenderung'], grade=12, diff=2, mins=18, also=['bhs-2020-PT3-B-HTL-asymmetrisches satteldach'])
T.context = 'Ein Haus mit rechteckiger Grundfläche (Breite $d$, Länge $b$) und lotrechten Wänden der Höhen $h_1$ und $h_2$ erhält ein asymmetrisches Satteldach. Im Querschnitt sind die Dachkanten $m$ und $n$ lang und schließen am First den Winkel $\\gamma$ ein.'
T.mc('a2', ['B-BAFEP 2.2', 'B-HTL 2.1', 'A2 2.11'], 'Im Dreieck aus den Dachkanten $m$, $n$ und der Verbindungsstrecke der Wandoberkanten gilt $\\gamma \\approx [[o.g]]°$. Warum muss der Winkel $\\alpha$ an der Wandoberkante ein spitzer Winkel sein?', 'Winkelsumme im Dreieck', '[[o.a2A]]')
T.mc('a3', ['B-BAFEP 2.2', 'B-HTL 2.1', 'A2 2.1'], 'Welche Formel beschreibt das Volumen $V$ des Hauses?', 'Querschnitt = Trapez + Dreieck, mal Länge $b$', '[[o.a3A]]')
T.mc('b3', ['B-BAFEP 3.1', 'B-HTL 4.5', 'A4 4.6'], 'In einem neuen Entwurf verläuft die obere Begrenzung des Querschnitts durch $A = (0 \\mid [[o.y0]])$, $B = ([[o.x1]] \\mid [[o.y1]])$ und $C = ([[o.x2]] \\mid [[o.y2]])$ und wird durch die quadratische Funktion $f$ beschrieben; der Querschnitt reicht von $x = 0$ bis $x = [[o.x2]]$ ($x$, $f(x)$ in m). Wie groß ist die Querschnittsfläche $Q_{\\text{neu}}$?',
     '$f$ aus drei Punkten bestimmen, dann $\\int_0^{[[o.x2]]} f(x)\\,dx$', '[[o.b3A]]')
T.mc('b4', ['A1 1.4', 'A3 3.2'], 'Für die Querschnittsfläche $Q_{\\text{alt}}$ des Erstentwurfs gilt $\\frac{Q_{\\text{neu}} - Q_{\\text{alt}}}{Q_{\\text{alt}}} \\approx [[o.r]]$. Was bedeutet das?', 'Relative Änderung', '[[o.b4A]]')
V = []
for g, (y0, x1, y1, x2, y2), r in grid([139, 125, 132, 145, 118], [(7.5, 7, 10, 12, 8), (7, 6, 9.5, 11, 7.5), (6.5, 8, 9.8, 13, 8.2), (8, 5, 10.2, 10, 8.5)], [0.046, 0.032, -0.025, 0.058, -0.04]):
    a, b, c = gauss([[0, 0, 1], [x1 * x1, x1, 1], [x2 * x2, x2, 1]], [y0, y1, y2])
    Q = a * x2 ** 3 / 3 + b * x2 ** 2 / 2 + c * x2
    o = dict(g=g, y0=dm(y0), x1=x1, y1=dm(y1), x2=x2, y2=dm(y2), r=dm(r))
    o.update(four('a2', f'Ein Dreieck kann höchstens einen stumpfen Winkel haben; da $\\gamma$ stumpf ist, müssen alle anderen Winkel spitz sein.',
                  ['Weil $\\alpha$ und $\\gamma$ zusammen $180°$ ergeben müssen.', 'Weil im Dreieck der größte Winkel immer der kürzesten Seite gegenüberliegt.', 'Weil $\\sin(\\alpha)$ für stumpfe Winkel negativ ist.', 'Weil das Dreieck gleichschenkelig ist.']))
    V_ = lambda s: f'$V = {s}$'
    o.update(four('a3', V_('b \\cdot \\left(d \\cdot \\frac{h_1 + h_2}{2} + \\frac{1}{2} \\cdot m \\cdot n \\cdot \\sin(\\gamma)\\right)'),
                  [V_('b \\cdot \\left(d \\cdot \\frac{h_1 + h_2}{2} + m \\cdot n \\cdot \\sin(\\gamma)\\right)'), V_('b \\cdot \\left(d \\cdot (h_1 + h_2) + \\frac{1}{2} \\cdot m \\cdot n \\cdot \\sin(\\gamma)\\right)'),
                   V_('b \\cdot d \\cdot \\frac{h_1 + h_2}{2} + \\frac{1}{2} \\cdot m \\cdot n \\cdot \\cos(\\gamma)'), V_('d \\cdot \\frac{h_1 + h_2}{2} + \\frac{1}{2} \\cdot m \\cdot n \\cdot \\sin(\\gamma)')]))
    q = lambda v: f'rund ${dm(round(v, 2))}$ m²'
    o.update(four('b3', q(Q), [q(x2 * (y0 + y2) / 2), q(x2 * y1), q(Q - x2 * min(y0, y2)), q(x1 * (y0 + y1) / 2 + (x2 - x1) * (y1 + y2) / 2 + 3)]))
    p = abs(r) * 100
    more, less = ('größer', 'kleiner') if r > 0 else ('kleiner', 'größer')
    o.update(four('b4', f'Die Querschnittsfläche des neuen Entwurfs ist um rund {de(round(p, 1))} % {more} als die des Erstentwurfs.',
                  [f'Die Querschnittsfläche des neuen Entwurfs ist um rund {de(round(p, 1))} % {less} als die des Erstentwurfs.', f'Die Querschnittsfläche des neuen Entwurfs ist um rund {de(abs(r))} m² {more} als die des Erstentwurfs.',
                   f'Die Querschnittsfläche des neuen Entwurfs beträgt rund {de(round(p, 1))} % der des Erstentwurfs.', f'Der Erstentwurf ist um rund {de(round(p, 1))} m² {more}.']))
    V.append(o)
T.write(V)
