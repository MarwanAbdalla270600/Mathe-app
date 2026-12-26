"""Altmatura BHS – Teil B 2020-PT1, Teile ohne SRDP-Gegenstück: Sozialausgaben HAK/HUM/BAfEP (a2, b2, d), Stand-up-Paddling BAfEP (a, b, c2, d),
W-LAN HTL (a, c2, d), Limnologie HTL (b, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, gauss, linreg

seed(32154)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Sozialausgaben (HAK, HUM, BAfEP)
T = Alt('bhs-2020-PT1-B-HAK-sozialausgaben', 'sozialausgaben-steigung-deuten-exponentielles-modell-kreisdiagramm', 'Sozialausgaben: Steigung deuten, exponentielles Modell aufstellen und Kreisdiagramm auswerten',
        ['teil b', 'lineare-regression', 'exponentialfunktion', 'kreisdiagramm', 'interpretation'], grade=11, diff=1, mins=15,
        also=['bhs-2020-PT1-B-HUM-sozialausgaben', 'bhs-2020-PT1-B-BAFEP-sozialausgaben'])
T.context = 'Sozialausgaben in Milliarden Euro (gerundet): [[o.tab]].'
T.mc('a2', ['B-HAK 5.2', 'B-HUM 5.2', 'B-BAFEP 5.1', 'A3 3.4'], 'Für die lineare Regressionsfunktion $S_1$ ($t$ in Jahren, $t = 0$ für [[o.j0]]) gilt $S_1(t) = [[o.k]] \\cdot t + [[o.d]]$. Was bedeutet die Steigung?', 'Änderung pro Jahr', '[[o.a2A]]')
T.mc('b2', ['B-HAK 3.5', 'B-HUM 3.5', 'B-BAFEP 3.3', 'A3 3.3'], 'Ab [[o.jE]] steigen die Sozialausgaben gemäß einer Annahme jährlich um [[o.p]] % bezogen auf das Vorjahr. Welche Gleichung beschreibt dieses Modell $S_2$ ($t$ in Jahren, $t = 0$ für [[o.jE]])?',
     'Exponentielles Wachstum mit dem Faktor $1 + \\frac{p}{100}$', '[[o.b2A]]')
T.mc('d', ['A1 1.4', 'A5 5.1'], 'Im Kreisdiagramm der Sozialausgaben von insgesamt [[o.tot]] Milliarden Euro hat der Sektor „Familie/Kinder“ einen Mittelpunktswinkel von [[o.w]]°. Wie viel wurde für diesen Bereich ausgegeben?', 'Anteil $= \\frac{[[o.w]]°}{360°}$', '[[o.dA]]')
V = []
data = [(1990, [35.5, 51.0, 59.8, 71.2, 87.8, 102.5]), (1992, [38.2, 49.5, 61.0, 73.4, 85.9, 99.1]), (1988, [31.4, 42.6, 55.3, 66.0, 80.2, 95.7])]
for (j0, ys), p, w in grid(data, [2.5, 2, 3, 1.5, 3.5], [35, 30, 40, 25, 45]):
    xs = [0, 5, 10, 15, 20, 25]
    k, d = linreg(xs, ys)
    jE = j0 + 25
    y0 = ys[-1]
    o = dict(tab='; '.join(f'{j0 + x}: ${dm(y)}$' for x, y in zip(xs, ys)), j0=j0, k=dm(round(k, 3)), d=dm(round(d, 2)), jE=jE, p=de(p), tot=de(y0), w=w)
    o.update(four('a2', f'Die Sozialausgaben steigen im Mittel um rund {de(round(k, 2))} Milliarden Euro pro Jahr.',
                  [f'Die Sozialausgaben steigen im Mittel um rund {de(round(k, 2))} % pro Jahr.', f'Die Sozialausgaben betragen im Jahr {j0} rund {de(round(k, 2))} Milliarden Euro.',
                   f'Die Sozialausgaben steigen alle 5 Jahre um rund {de(round(k, 2))} Milliarden Euro.', f'Die Sozialausgaben steigen im Mittel um rund {de(round(d, 2))} Milliarden Euro pro Jahr.']))
    q = 1 + p / 100
    s2 = lambda a, b: f'$S_2(t) = {a} \\cdot {b}^t$'
    o.update(four('b2', s2(dm(y0), dm(q)), [s2(dm(y0), dm(p / 100)), s2(dm(y0), dm(p)), f'$S_2(t) = {dm(y0)} + {dm(p / 100)} \\cdot t$', s2(dm(ys[0]), dm(q)), f'$S_2(t) = {dm(y0)} \\cdot (1 + {dm(p)} t)$']))
    m = lambda x: f'rund {de(round(x, 2))} Milliarden Euro'
    o.update(four('d', m(y0 * w / 360), [m(y0 * w / 100), m(y0 / w), m(y0 * w / 180), m(y0 * (360 - w) / 360)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Stand-up-Paddling (BAfEP)
T = Alt('bhs-2020-PT1-B-BAFEP-stand up paddling', 'stand-up-paddling-board-polynom-druckeinheiten-einnahmen-vektoren', 'Stand-up-Paddling: Boardumriss als Polynom, Druckeinheiten, Einnahmen und normale Vektoren',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'proportionalitaet', 'vektoren', 'skalarprodukt'], grade=11, diff=2, mins=20)
T.context = 'Stand-up-Paddling ist eine Wassersportart, bei der eine Person aufrecht auf einem Board steht und paddelt.'
T.mc('a1', ['B-BAFEP 4.1', 'A3 3.3'], 'Der Umriss des hinteren Teils eines Boards wird durch $f(x) = a x^4 + b x^2 + c$ beschrieben ($x$, $f(x)$ in cm). Der Graph hat den Hochpunkt $A = ([[o.xa]] \\mid [[o.ya]])$ und schneidet die $x$-Achse in $B = ([[o.xb]] \\mid 0)$. Welches Gleichungssystem liefert $a$, $b$, $c$?',
     '$f\'(x) = 4 a x^3 + 2 b x$', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 4.1', 'A3 3.3'], 'Welche Koeffizienten ergeben sich?', 'Gleichungssystem mit Technologie lösen', '[[o.a2A]]')
T.mc('b', 'A1 1.4', 'Die Druckeinheiten psi und bar sind direkt proportional; [[o.p1]] psi entsprechen [[o.b1]] bar. Wie viel bar entsprechen [[o.p2]] psi?', 'Schlussrechnung', '[[o.bA]]')
T.mc('c2', ['A1 1.3'], 'Ein Geschäft verkauft Boards der Größen S, M, L zu den Preisen $a$, $b$, $c$ (in €). Verkaufszahlen im Juli: [[o.j1]], [[o.j2]], [[o.j3]]; im August: [[o.u1]], [[o.u2]], [[o.u3]]. Was beschreibt der Ausdruck $[[o.expr]]$?', 'Preis mal Stückzahl', '[[o.c2A]]')
T.mc('d', ['B-BAFEP 2.2', 'A2 2.11'], 'Eine Trainingsstrecke führt von $A$ über $B$ nach $C$. Es gilt $\\overrightarrow{AB} \\cdot \\overrightarrow{BC} = 0$. Was bedeutet das geometrisch?', 'Skalarprodukt null', '[[o.dA]]')
V = []
for (xa, ya, xb), (p1, b1, p2), (j, u), mode in grid([(10, 12, 20), (12, 15, 24), (8, 10, 16), (15, 20, 30), (10, 9, 18)], [(8, 0.55, 15), (10, 0.69, 25), (20, 1.38, 30), (5, 0.34, 12)],
                                                    [((8, 20, 14), (10, 13, 25)), ((12, 18, 9), (15, 11, 20)), ((5, 22, 16), (9, 17, 21))], [0, 1, 2]):
    eq = lambda x: [x ** 4, x ** 2, 1]
    a, b, c = gauss([eq(xb), eq(xa), [4 * xa ** 3, 2 * xa, 0]], [0, ya, 0])
    o = dict(xa=xa, ya=ya, xb=xb, p1=p1, b1=de(b1), p2=p2, j1=j[0], j2=j[1], j3=j[2], u1=u[0], u2=u[1], u3=u[2])
    li = lambda co, r: ' + '.join(f'{dm(v)} {s}' if v != 1 else s for v, s in zip(co, 'abc') if v != 0) + f' = {dm(r)}'
    sy = lambda *e: '; '.join(f'${x}$' for x in e)
    o.update(four('a1', sy(li(eq(xb), 0), li(eq(xa), ya), li([4 * xa ** 3, 2 * xa, 0], 0)),
                  [sy(li(eq(xb), 0), li(eq(xa), ya), li(eq(xa), 0)), sy(li(eq(0), 0), li(eq(xa), ya), li([4 * xa ** 3, 2 * xa, 0], 0)),
                   sy(li(eq(xb), 0), li(eq(xa), ya), li([12 * xa ** 2, 2, 0], 0)), sy(li(eq(xa), 0), li(eq(xb), ya), li([4 * xb ** 3, 2 * xb, 0], 0))]))
    cf = lambda x, y, z: f'$a \\approx {dm(round(x, 6))}$, $b \\approx {dm(round(y, 4))}$, $c \\approx {dm(round(z, 2))}$'
    o.update(four('a2', cf(a, b, c), [cf(-a, -b, c), cf(a, b, ya), cf(a, -b, c), cf(a * 2, b, c - ya / 4), cf(a / 2, b / 2, ya)]))
    bb = lambda x: f'rund {de(round(x, 2))} bar'
    o.update(four('b', bb(b1 / p1 * p2), [bb(b1 * p2), bb(p1 / b1 / p2), bb(b1 + (p2 - p1)), bb(b1 / p2 * p1)]))
    exprs = [(f'a \\cdot {j[0] + u[0]} + b \\cdot {j[1] + u[1]} + c \\cdot {j[2] + u[2]}', 'die Gesamteinnahmen aus dem Verkauf der Boards in beiden Monaten'),
             (f'a \\cdot {u[0]} + b \\cdot {u[1]} + c \\cdot {u[2]}', 'die Gesamteinnahmen aus dem Verkauf der Boards im August'),
             (f'\\frac{{a \\cdot {u[0]} + b \\cdot {u[1]} + c \\cdot {u[2]}}}{{{sum(u)}}}', 'die durchschnittlichen Einnahmen pro Board im August')]
    e, ok = exprs[mode]
    o['expr'] = e
    o.update(four('c2', ok, [x for _, x in exprs if x != ok] + ['den Anteil der im August verkauften Boards an allen verkauften Boards', 'die Gesamteinnahmen aus dem Verkauf der Boards im Juli']))
    o.update(four('d', 'Die Strecken $AB$ und $BC$ stehen normal aufeinander (rechter Winkel bei $B$).',
                  ['Die Strecken $AB$ und $BC$ sind gleich lang.', '$A$, $B$ und $C$ liegen auf einer Geraden.', 'Der Punkt $C$ fällt mit dem Startpunkt $A$ zusammen.', 'Die Strecke $BC$ ist doppelt so lang wie $AB$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- W-LAN (HTL)
T = Alt('bhs-2020-PT1-B-HTL-w lan', 'wlan-regression-korrelation-vektorpunkt-downloadmenge', 'W-LAN: lineare Regression der Datenrate, Punkt per Vektorrechnung und Downloadmenge als Integral',
        ['teil b', 'lineare-regression', 'korrelationskoeffizient', 'vektoren', 'integral', 'monotonie'], grade=12, diff=2, mins=25)
T.context = 'In einer Fabrikshalle wird ein W-LAN eingerichtet. Die Datenübertragungsrate (in Mbit/s) hängt von der Entfernung zum Access-Point ab: [[o.tab]] (Entfernung in m | Rate in Mbit/s).'
T.mc('a1', ['B-HTL 5.4', 'A5 5.4'], 'Warum muss der Korrelationskoeffizient für einen linearen Zusammenhang negativ sein?', 'Wie verändert sich die Rate mit zunehmender Entfernung?', '[[o.a1A]]')
T.mc('a2', ['B-HTL 5.4', 'A3 3.3'], 'Welche Gleichung hat die lineare Regressionsfunktion, und was bedeutet ihre Steigung?', 'Lineare Regression mit Technologie', '[[o.a2A]]')
T.mc('c2', ['B-HTL 2.1', 'A2 2.11'], 'Laptops stehen in $P_1 = ([[o.p1x]] \\mid [[o.p1y]])$ und $P_2 = ([[o.p2x]] \\mid [[o.p2y]])$ (Koordinaten in m). Welche Koordinaten hat $P_3$ mit $\\overrightarrow{OP_3} = \\overrightarrow{OP_2} - \\frac{1}{3} \\cdot \\overrightarrow{P_1P_2}$?', '$\\overrightarrow{P_1P_2} = P_2 - P_1$', '[[o.c2A]]')
T.mc('d', ['B-HTL 4.5', 'A4 4.8'], 'Bei einem Download gilt $f(t) = [[o.F]] - [[o.G]] \\cdot e^{-[[o.k]] t}$ ($t$ in s, $f(t)$ in Mbit/s). Warum ist $f$ monoton steigend, und welche Datenmenge wird im Intervall $\\lbrack 0;\\ [[o.T]] \\rbrack$ heruntergeladen?',
     '$f\'(t) > 0$ zeigen; Datenmenge $= \\int_0^{[[o.T]]} f(t)\\,dt$', '[[o.dA]]')
V = []
base = [(2, 547), (8, 456), (16, 400), (30, 139), (39, 108), (46, 25)]
for sc, (p1, p2), (F, G, k, Tt) in grid([1, 0.9, 1.1, 0.8], [((20, 2), (45, 20)), ((10, 4), (40, 22)), ((15, 0), (36, 18)), ((12, 6), (42, 24))], [(15, 12, 0.3, 8), (20, 16, 0.25, 10), (12, 9, 0.4, 6), (18, 15, 0.2, 12)]):
    pts = [(x, round(y * sc * R.uniform(0.96, 1.04))) for x, y in base]
    xs, ys = zip(*pts)
    kk, dd = linreg(xs, ys)
    o = dict(tab='; '.join(f'$({x} \\mid {y})$' for x, y in pts), p1x=p1[0], p1y=p1[1], p2x=p2[0], p2y=p2[1], F=F, G=G, k=dm(k), T=Tt)
    o.update(four('a1', 'Mit zunehmender Entfernung nimmt die Datenübertragungsrate ab, daher hat die Regressionsgerade eine negative Steigung.',
                  ['Weil alle Messwerte positiv sind.', 'Weil die Datenübertragungsrate nie null wird.', 'Weil der Zusammenhang nicht exakt linear ist.', 'Weil die Entfernung in Metern gemessen wird.']))
    eq = lambda a, b, s: f'$y = {dm(round(a, 2))} \\cdot x + {dm(round(b, 1))}$; {s}'
    s_ok = f'pro Meter Entfernung nimmt die Rate um rund {de(round(-kk, 2))} Mbit/s ab'
    o.update(four('a2', eq(kk, dd, s_ok), [eq(kk, dd, f'pro Meter Entfernung nimmt die Rate um rund {de(round(-kk, 2))} % ab'), eq(-kk, dd, s_ok),
                                           eq(kk, dd, f'bei einer Entfernung von 0 m beträgt die Rate rund {de(round(-kk, 2))} Mbit/s'), eq(kk, ys[0], s_ok)]))
    P3 = (p2[0] - (p2[0] - p1[0]) / 3, p2[1] - (p2[1] - p1[1]) / 3)
    pt = lambda x, y: f'$P_3 = ({dm(round(x, 2))} \\mid {dm(round(y, 2))})$'
    o.update(four('c2', pt(*P3), [pt(p2[0] + (p2[0] - p1[0]) / 3, p2[1] + (p2[1] - p1[1]) / 3), pt(p1[0] + (p2[0] - p1[0]) / 3, p1[1] + (p2[1] - p1[1]) / 3), pt(p2[0] - p1[0] / 3, p2[1] - p1[1] / 3), pt((p2[0] - p1[0]) / 3, (p2[1] - p1[1]) / 3)]))
    D = F * Tt - G / k * (1 - math.exp(-k * Tt))
    tx = lambda why, v: f'{why}; rund {de(round(v, 1))} Mbit'
    why = f'$f\'(t) = {dm(round(G * k, 2))} \\cdot e^{{-{dm(k)} t}} > 0$'
    o.update(four('d', tx(why, D), [tx(why, F * Tt), tx(f'$f\'(t) = -{dm(round(G * k, 2))} \\cdot e^{{-{dm(k)} t}} < 0$', D), tx(why, F - G * math.exp(-k * Tt)), tx(why, F * Tt - G * k * (1 - math.exp(-k * Tt)))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Limnologie (HTL)
T = Alt('bhs-2020-PT1-B-HTL-limnologie', 'limnologie-funktionseigenschaften-dichte-scheitel-tangente-fehler', 'Limnologie: Eigenschaften einer Funktion und Dichte von Wasser (Scheitel, Tangente, Fehler)',
        ['teil b', 'quadratische-funktion', 'scheitelpunkt', 'tangente', 'absoluter-fehler'], grade=12, diff=2, mins=20)
T.context = 'Die Limnologie erforscht Kenngrößen stehender Gewässer. Die Dichte von Wasser in Abhängigkeit von der Temperatur wird durch $\\varrho(T) = a - b \\cdot (T - 4)^2$ mit $0 < T \\leq 10$ beschrieben ($T$ in °C, $\\varrho$ in kg/m³, $a, b > 0$).'
T.mc('b1', ['B-HTL 3.3', 'A3 3.4'], 'Für die Funktion $g(x) = a \\cdot \\left(1 - \\frac{x}{b}\\right)$ mit $a, b > 0$: Welche Aussage trifft **nicht** zu?', '$g$ ist linear mit Steigung $-\\frac{a}{b}$', '[[o.b1A]]')
T.mc('c1', ['B-HTL 3.3', 'A3 3.4'], 'Welche Koordinaten hat der Scheitelpunkt von $\\varrho$, und warum ist er ein Hochpunkt?', 'Scheitelform ablesen; Vorzeichen des quadratischen Terms', '[[o.c1A]]')
T.mc('c2', ['B-HTL 4.4', 'A4 4.4'], 'Für $a = [[o.a]]$ und $b = [[o.b]]$ ist $t(T) = [[o.m]] \\cdot T + d$ eine Tangente an den Graphen von $\\varrho$. Wie groß ist $d$?', 'Stelle mit $\\varrho\'(T) = [[o.m]]$ suchen, dann Punkt einsetzen', '[[o.c2A]]')
T.mc('c3', ['A1 1.6', 'A3 3.2'], 'Laut Tabelle beträgt die Dichte bei [[o.T]] °C [[o.tab]] kg/m³. Wie groß ist der Betrag des absoluten Fehlers bei Verwendung von $\\varrho$ (mit $a = [[o.a]]$, $b = [[o.b]]$)?', 'Absoluter Fehler $= |\\varrho([[o.T]]) - \\text{Tabellenwert}|$', '[[o.c3A]]')
V = []
for (a, b), m, (T_, tab) in grid([(999.972, 0.007), (999.97, 0.008), (999.975, 0.0065), (999.98, 0.0075)], [0.028, 0.042, 0.014, 0.056], [(10, 999.700), (8, 999.849), (9, 999.781), (7, 999.902)]):
    Tm = 4 - m / (2 * b)  # rho'(T) = -2b(T-4) = m
    if Tm <= 0:
        continue
    d = a - b * (Tm - 4) ** 2 - m * Tm
    o = dict(a=dm(a), b=dm(b), m=dm(m), T=T_, tab=de(tab))
    o.update(four('b1', 'Die Funktion $g$ hat eine Polstelle.', ['$g(0) = a$', '$g(b) = 0$', 'Für $0 < x < b$ gilt $g(x) < a$.', '$g$ ist monoton fallend.']))
    o.update(four('c1', '$S = (4 \\mid a)$; Hochpunkt, weil $-b \\cdot (T - 4)^2 \\leq 0$ ist (nach unten offene Parabel).',
                  ['$S = (-4 \\mid a)$; Hochpunkt, weil $b > 0$ ist.', '$S = (4 \\mid a)$; Tiefpunkt, weil $b > 0$ ist.', '$S = (a \\mid 4)$; Hochpunkt, weil die Parabel nach unten offen ist.',
                   '$S = (4 \\mid -b)$; Hochpunkt, weil $\\varrho\'(4) = 0$ ist.']))
    dd = lambda x: f'$d \\approx {dm(round(x, 4))}$'
    o.update(four('c2', dd(d), [dd(a - m * Tm), dd(a), dd(a - b * (Tm - 4) ** 2 + m * Tm), dd(d - m)]))
    err = abs(a - b * (T_ - 4) ** 2 - tab)
    ee = lambda x: f'rund ${dm(round(x, 4))}$ kg/m³'
    o.update(four('c3', ee(err), [ee(abs(a - b * T_ ** 2 - tab)), ee(abs(a - tab)), ee(err / tab), ee(abs(a - b * (T_ - 4) - tab))]))
    V.append(o)
T.write(V)
