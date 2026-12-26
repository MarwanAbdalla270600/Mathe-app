"""Altmatura BHS – Teil B 2022-PT2, Teile ohne SRDP-Gegenstück: Erneuerbare Energie BAfEP (a, c, d), Distelsamen HTL (a), Küchengerät HAK/HUM (b, c),
Ballonfahren HTL (b), Der Grazbach BAfEP (a), Esszimmereinrichtung HAK/HUM (a2, b3), Sandfang HTL (c); Holzzug und Tischplatte im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, zq, linreg

seed(33467)
T975 = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201}


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Erneuerbare Energie (BAfEP)
T = Alt('bhs-2022-PT2-B-BAFEP-erneuerbare energie in österreich', 'erneuerbare-energie-kreissektor-saeulendiagramm-windgeschwindigkeit-ln', 'Erneuerbare Energie: Kreissektor, irreführendes Säulendiagramm und Windgeschwindigkeit mit ln',
        ['teil b', 'kreisdiagramm', 'diagramme-interpretieren', 'logarithmusfunktion', 'gleichung-loesen'], grade=11, diff=1, mins=10)
T.context = 'In Österreich wird Energie aus verschiedenen erneuerbaren Energieträgern gewonnen.'
T.mc('a1', ['B-BAFEP 1.1', 'A1 1.4'], 'Der Anteil der Wasserkraft an der Energieproduktion aus erneuerbaren Energieträgern betrug [[o.p]] %. Wie groß ist der Mittelpunktswinkel des zugehörigen Sektors im Kreisdiagramm?', 'Anteil mal $360°$', '[[o.a1A]]')
T.mc('c1', ['A5 5.1'], 'In einem Säulendiagramm beginnt die senkrechte Achse bei [[o.y0]] TJ. Jemand behauptet: „Im Jahr [[o.j2]] wurde rund doppelt so viel Energie gewonnen wie im Jahr [[o.j1]], weil die Säule doppelt so hoch ist.“ Warum ist diese Argumentation falsch?', 'Wo beginnt die Achse?', '[[o.c1A]]')
T.mc('d2', ['B-BAFEP 3.3', 'A3 3.3'], 'Die Windgeschwindigkeit in der Höhe $h$ (in m) wird durch $v(h) = [[o.k]] \\cdot \\ln(h)$ mit $h \\geq 1$ beschrieben ($v$ in m/s). In welcher Höhe beträgt sie [[o.v]] m/s?', '$h = e^{\\frac{v}{[[o.k]]}}$', '[[o.d2A]]')
V = []
for p, y0, k, v in grid([37.3, 35.8, 39.1, 41.2, 33.6], [300000, 250000, 350000], [2.5, 2, 3, 2.2], [8, 7, 9, 10]):
    h = math.exp(v / k)
    if h > 500:
        continue
    o = dict(p=de(p), y0=et(y0, 0), j1=2011, j2=2013, k=dm(k), v=v)
    w = lambda x: f'rund ${dm(round(x, 1))}°$'
    o.update(four('a1', w(p * 3.6), [w(p), w(360 / p), w(p * 1.8), w(360 - p * 3.6)]))
    o.update(four('c1', f'Die senkrechte Achse beginnt nicht bei 0, sondern bei {et(y0, 0)} TJ; die Säulenhöhen sind daher nicht proportional zu den Werten.',
                  ['Die Säulen sind unterschiedlich breit.', 'Säulendiagramme zeigen nur relative Häufigkeiten.', 'Zwischen 2011 und 2013 liegen zwei Jahre; man müsste durch 2 dividieren.', 'Die Argumentation ist richtig, das Diagramm ist korrekt gelesen.']))
    m = lambda x: f'in rund ${dm(round(x, 1))}$ m Höhe'
    o.update(four('d2', m(h), [m(10 ** (v / k)), m(v / k), m(math.log(v) * k), m(math.exp(v * k) if v * k < 7 else math.exp(v / k) * 2)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Distelsamen (HTL)
T = Alt('bhs-2022-PT2-B-HTL-distelsamen', 'distelsamen-masse-stichprobe-konfidenzintervall', 'Distelsamen: Stichprobenkennzahlen und t-Konfidenzintervall für die Masse',
        ['teil b', 'standardabweichung', 'konfidenzintervall', 't-verteilung'], grade=13, diff=2, mins=10)
T.context = 'Zur Bestimmung der Masse von Distelsamen wird eine Zufallsstichprobe von [[o.n]] Samen untersucht; die Masse ist annähernd normalverteilt. Messergebnisse (in mg): [[o.smp]].'
T.mc('a1', ['B-HTL 5.3', 'A5 5.2'], 'Wie groß sind Stichprobenmittelwert $\\bar{x}$ und Stichprobenstandardabweichung $s_{n-1}$?', '$s_{n-1} = \\sqrt{\\frac{1}{n-1}\\sum (x_i - \\bar{x})^2}$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 5.3', 'A5 5.6'], 'Welches ist das zweiseitige [[o.g]]-%-Konfidenzintervall für den Erwartungswert $\\mu$?', '$\\bar{x} \\pm t_{n-1} \\cdot \\frac{s_{n-1}}{\\sqrt{n}}$', '[[o.a2A]]')
T99 = {5: 4.032, 6: 3.707, 7: 3.499, 8: 3.355, 9: 3.250, 10: 3.169, 11: 3.106}
for_ = None
V = []
for n, mu, g in grid([8, 7, 9, 10, 6], [0.82, 0.76, 0.9, 1.05, 0.68], [95, 99]):
    smp = [round(R.gauss(mu, 0.015), 2) for _ in range(n)]
    x = sum(smp) / n
    sd = math.sqrt(sum((v - x) ** 2 for v in smp) / (n - 1))
    if sd < 0.005:
        continue
    sdn = math.sqrt(sum((v - x) ** 2 for v in smp) / n)
    t = (T975 if g == 95 else T99)[n - 1]
    o = dict(n=n, smp='; '.join(f'{v:.2f}'.replace('.', ',') for v in smp), g=g)
    r = lambda a, b: f'$\\bar{{x}} \\approx {dm(round(a, 4))}$ mg, $s_{{n-1}} \\approx {dm(round(b, 4))}$ mg'
    o.update(four('a1', r(x, sd), [r(x, sdn), r(x, sd * sd), r(sorted(smp)[n // 2], sd), r(x, sd / math.sqrt(n))]))
    iv = lambda w: f'$\\lbrack {dm(round(x - w, 4))};\\ {dm(round(x + w, 4))} \\rbrack$'
    zz = zq((1 + g / 100) / 2)
    o.update(four('a2', iv(t * sd / math.sqrt(n)), [iv(zz * sd / math.sqrt(n)), iv(t * sd), iv(t * sd / n), iv(t * sdn / math.sqrt(n) * 0.8)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Küchengerät (HAK, HUM)
T = Alt('bhs-2022-PT2-B-HAK-küchengerät', 'kuechengeraet-lebensdauer-sigma-break-even-exponentielle-preisfunktion', 'Küchengerät: Standardabweichung der Lebensdauer, Break-even-Prüfung und exponentielle Preis-Absatz-Funktion',
        ['teil b', 'normalverteilung', 'break-even-point', 'exponentielle-regression', 'saettigungsmenge'], grade=12, diff=2, mins=18, also=['bhs-2022-PT2-B-HUM-küchengerät'])
T.context = 'Ein neues Küchengerät wird auf den Markt gebracht.'
T.mc('b2', ['B-HAK 5.3', 'B-HUM 5.3', 'A5 5.5'], 'Die Lebensdauer ist normalverteilt mit $\\mu = [[o.mu]]$ Jahren. Mit [[o.p]] % Wahrscheinlichkeit beträgt sie höchstens [[o.x]] Jahre. Wie groß ist die Standardabweichung?', '$\\sigma = \\frac{x - \\mu}{z}$ mit $\\Phi(z) = [[o.pp]]$', '[[o.b2A]]')
T.mc('c1', ['B-HAK 4.2', 'B-HUM 4.2'], 'Die Kosten für die Produktion von [[o.x0]] Stück betragen € [[o.K0]]; diese Menge wird zu € [[o.p0]] pro Stück abgesetzt. Wird der Break-even-Point (bei streng monoton steigenden Kosten und anfänglichem Verlust) bei weniger als [[o.x0]] Stück erreicht?', 'Erlös und Kosten bei [[o.x0]] Stück vergleichen', '[[o.c1A]]')
T.mc('c2', ['B-HAK 4.1', 'B-HUM 4.1', 'A3 3.3'], 'Marktforschung (Menge in Stück | Preis in €/Stück): [[o.tab]]. Mit exponentieller Regression wird $p(x) = a \\cdot e^{-\\lambda x}$ ermittelt. Welche Funktion ergibt sich, und warum gibt es keine Sättigungsmenge?', 'Regression mit $\\ln(p)$; $e^{-\\lambda x} > 0$', '[[o.c2A]]')
V = []
for (mu, x, p), (x0, K0, p0), (a0, lam) in grid([(10, 7, 12), (12, 8, 10), (9, 6, 15), (11, 7, 8)], [(1430, 28000, 20), (1200, 25000, 22), (1500, 31000, 20), (1000, 18000, 17)], [(65, 0.0008), (72, 0.001), (58, 0.0006)]):
    z = zq(p / 100)
    s = (x - mu) / z
    xs = [210, 420, 1430, 1760]
    ps = [round(a0 * math.exp(-lam * v) * R.uniform(0.97, 1.03)) for v in xs]
    k, d = linreg(xs, [math.log(v) for v in ps])
    o = dict(mu=mu, x=x, p=p, pp=dm(p / 100), x0=et(x0, 0), K0=et(K0, 0), p0=p0, tab='; '.join(f'$({v} \\mid {q})$' for v, q in zip(xs, ps)))
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 2))}$ Jahre'
    o.update(four('b2', sg(s), [sg(s * 1.5), sg((mu - x) / zq(1 - p / 100) * 1.25), sg(mu - x), sg((mu - x) / (p / 100 * 10))]))
    E = x0 * p0
    if E == K0:
        continue
    yes = E > K0
    o.update(four('c1', f'{"Ja" if yes else "Nein"}: Der Erlös beträgt € {et(E, 0)} und ist {"größer" if yes else "kleiner"} als die Kosten von € {et(K0, 0)}.',
                  [f'{"Nein" if yes else "Ja"}: Der Erlös beträgt € {et(E, 0)} und ist {"größer" if yes else "kleiner"} als die Kosten von € {et(K0, 0)}.', f'{"Ja" if yes else "Nein"}: Der Stückpreis € {p0} ist größer als die Stückkosten.' if not yes else f'Nein: Der Gewinn ist bei {et(x0, 0)} Stück negativ.',
                   'Das lässt sich ohne Kostenfunktion nicht entscheiden.', f'{"Nein" if yes else "Ja"}: Der Break-even-Point liegt genau bei {et(x0, 0)} Stück.']))
    a, l = math.exp(d), -k
    pf = lambda aa, ll: f'$p(x) \\approx {dm(round(aa, 2))} \\cdot e^{{-{dm(round(ll, 6))} x}}$'
    why = 'weil $p(x) > 0$ für alle $x$ gilt (keine Nullstelle)'
    o.update(four('c2', f'{pf(a, l)}; {why}', [f'{pf(a, -l * -1 * 10)}; {why}', f'{pf(math.log(a), l)}; {why}', f'{pf(a, l)}; weil $p$ streng monoton steigend ist', f'{pf(a, l)}; weil $p(0) = 0$ gilt']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Ballonfahren (HTL)
T = Alt('bhs-2022-PT2-B-HTL-ballonfahren', 'heissluftballon-durchmesser-tangente-rotationsvolumen', 'Heißluftballon: maximaler Durchmesser, Tangente und Rotationsvolumen',
        ['teil b', 'wurzelfunktion', 'tangente', 'rotationskoerper', 'volumen', 'integral'], grade=12, diff=3, mins=20)
T.context = 'Die Form eines Heißluftballons entsteht durch Rotation der Graphen von $f_1$ (für $0 \\leq x \\leq [[o.xP]]$) und $f_2(x) = [[o.k]] \\cdot \\sqrt{-x^2 + [[o.b]] \\cdot x - [[o.c]]}$ (für $[[o.xP]] \\leq x \\leq [[o.x2]]$) um die $x$-Achse ($x$, $y$ in m). Der Graph von $f_1$ ist die Tangente an den Graphen von $f_2$ im Punkt $P = ([[o.xP]] \\mid f_2([[o.xP]]))$.'
T.mc('b1', ['B-HTL 4.4', 'A4 4.4'], 'Wie groß ist der maximale Durchmesser $D$ des Ballons?', 'Maximum von $f_2$, dann verdoppeln', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.4', 'A4 4.3'], 'Welche Gleichung hat $f_1$?', '$f_1(x) = f_2\'([[o.xP]]) \\cdot (x - [[o.xP]]) + f_2([[o.xP]])$', '[[o.b2A]]')
T.mc('b3', ['B-HTL 4.5', 'A4 4.6'], 'Wie groß ist das Volumen des Ballons?', '$V = \\pi \\int_0^{[[o.xP]]} f_1(x)^2\\,dx + \\pi \\int_{[[o.xP]]}^{[[o.x2]]} f_2(x)^2\\,dx$', '[[o.b3A]]')
V = []
for k, (m, r), xP in grid([1.25, 1.2, 1.3, 1.15], [(10.4, 7.6), (10, 7), (11, 8), (9.6, 7.2)], [6.2, 5.8, 6.6, 6, 5.5]):
    if not m - r + 1 < xP < m - 1:
        continue
    b, c = 2 * m, m * m - r * r
    f2 = lambda x: k * math.sqrt(max(0, -x * x + b * x - c))
    d2 = lambda x: k * (-2 * x + b) / (2 * math.sqrt(-x * x + b * x - c))
    s, y = d2(xP), f2(xP)
    f1 = lambda x: s * (x - xP) + y
    if f1(0) <= 0:
        continue
    D = 2 * k * r
    Vol = math.pi * simpson(lambda x: f1(x) ** 2, 0, xP) + math.pi * simpson(lambda x: f2(x) ** 2, xP, m + r)
    o = dict(k=dm(k), b=dm(b), c=dm(round(c, 2)), xP=dm(xP), x2=dm(m + r))
    mm = lambda v: f'rund ${dm(round(v, 2))}$ m'
    o.update(four('b1', mm(D), [mm(D / 2), mm(2 * r), mm(f2(xP) * 2), mm(D * k)]))
    lf = lambda kk, dd: f'$f_1(x) \\approx {dm(round(kk, 4))} \\cdot x + {dm(round(dd, 3))}$'
    o.update(four('b2', lf(s, f1(0)), [lf(s, y), lf(-s, y + s * xP), lf(y / xP, 0.5), lf(s / k, f1(0))]))
    vv = lambda v: f'rund ${dm(round(v, 1))}$ m³'
    o.update(four('b3', vv(Vol), [vv(Vol / math.pi), vv(math.pi * simpson(lambda x: f2(x) ** 2, m - r, m + r)), vv(4 / 3 * math.pi * (k * r) ** 3), vv(math.pi * simpson(lambda x: f1(x), 0, xP) + math.pi * simpson(f2, xP, m + r))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Der Grazbach (BAfEP)
T = Alt('bhs-2022-PT2-B-BAFEP-der grazbach', 'grazbach-dreieckiger-platz-cosinussatz-flaeche-winkel', 'Der Grazbach: dreieckiger Platz mit Cosinussatz, Flächeninhalt und Winkelberechnung',
        ['teil b', 'cosinussatz', 'sinussatz', 'flaecheninhalt-dreieck'], grade=11, diff=2, mins=12)
T.context = 'Drei Straßen begrenzen einen dreieckigen Platz mit den Seitenlängen $a$, $b$ und $c$; der Winkel $\\alpha$ liegt der Seite $a$ gegenüber, $\\beta$ der Seite $b$.'
T.mc('a1', ['B-BAFEP 2.2', 'A2 2.11'], 'Welche Formel beschreibt $\\alpha$?', 'Cosinussatz nach $\\cos(\\alpha)$ umformen', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 2.2', 'A2 2.11'], 'Es gilt $c = [[o.c]]$ m, $b = [[o.b]]$ m und $\\alpha = [[o.al]]°$. Was wird mit $\\frac{[[o.c]] \\cdot [[o.b]] \\cdot \\sin([[o.al]]°)}{2} \\approx [[o.A]]$ berechnet?', 'Flächenformel mit zwei Seiten und eingeschlossenem Winkel', '[[o.a2A]]')
T.mc('a3', ['B-BAFEP 2.2', 'A2 2.11'], 'Wie groß ist der Winkel $\\beta$?', 'Zuerst $a$ mit dem Cosinussatz, dann Sinus- oder Cosinussatz', '[[o.a3A]]')
V = []
for c, b, al in grid([54, 48, 60, 45, 52], [39.6, 35.2, 42.8, 31.5], [51.8, 47.5, 58.2, 63.4]):
    a = math.sqrt(b * b + c * c - 2 * b * c * math.cos(math.radians(al)))
    be = math.degrees(math.acos((a * a + c * c - b * b) / (2 * a * c)))
    A = c * b * math.sin(math.radians(al)) / 2
    o = dict(c=dm(c), b=dm(b), al=dm(al), A=dm(round(A)))
    f = lambda s: f'$\\alpha = \\arccos\\left({s}\\right)$'
    o.update(four('a1', f('\\frac{b^2 + c^2 - a^2}{2 \\cdot b \\cdot c}'), [f('\\frac{a^2 + c^2 - b^2}{2 \\cdot a \\cdot c}'), f('\\frac{b^2 + c^2 + a^2}{2 \\cdot b \\cdot c}'), f('\\frac{a^2 - b^2 - c^2}{2 \\cdot b \\cdot c}'), f('\\frac{b^2 + c^2 - a^2}{b \\cdot c}')]))
    o.update(four('a2', f'der Flächeninhalt des Platzes in m² (rund {et(round(A), 0)} m²)',
                  [f'der Umfang des Platzes in m (rund {et(round(A), 0)} m)', f'die Länge der Seite $a$ in m (rund {et(round(A), 0)} m)', f'der Flächeninhalt des Platzes in m (rund {et(round(A), 0)} m)', f'die doppelte Fläche des Platzes in m² (rund {et(round(A), 0)} m²)']))
    w = lambda v: f'$\\beta \\approx {dm(round(v, 2))}°$'
    o.update(four('a3', w(be), [w(180 - al - be + (al - be)), w(180 - be), w(math.degrees(math.asin(min(1, b * math.sin(math.radians(al)) / c)))), w(90 - al / 2)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Esszimmereinrichtung (HAK, HUM)
T = Alt('bhs-2022-PT2-B-HAK-esszimmereinrichtung', 'esszimmer-sparziel-einzahlung-barwert-monatsraten', 'Esszimmereinrichtung: Einzahlung für ein Sparziel und Barwertgleichung für Monatsraten',
        ['teil b', 'zinseszins', 'barwert', 'rentenrechnung'], grade=12, diff=1, mins=8, also=['bhs-2022-PT2-B-HUM-esszimmereinrichtung'])
T.context = 'Petra möchte eine neue Esszimmereinrichtung kaufen.'
T.mc('a2', ['B-HAK 3.2', 'B-HUM 3.1'], 'Sie hat vor [[o.n1]] Jahren € [[o.B1]] und vor [[o.n2]] Jahr(en) den Betrag $X$ eingezahlt und hat nun € [[o.Z]] auf dem Konto (Jahreszinssatz $i$). Welche Formel gilt für $X$?', 'Alle Beträge auf heute beziehen', '[[o.a2A]]')
T.mc('b3', ['B-HAK 3.3', 'B-HUM 3.2'], 'Ein Möbelstück mit dem Verkaufspreis $W$ wird mit [[o.n]] nachschüssigen Monatsraten der Höhe $R$ bezahlt (monatlicher Aufzinsungsfaktor $q_{12}$). Welche Gleichung trifft zu?', 'Barwert der Raten = Verkaufspreis', '[[o.b3A]]')
V = []
for (n1, n2), B1, Z, n in grid([(3, 1), (4, 1), (5, 2), (4, 2), (6, 3)], [2000, 1500, 2500], [4000, 5000, 4500], [3, 4]):
    q = '(1 + i)'
    o = dict(n1=n1, n2=n2, B1=et(B1, 0), Z=et(Z, 0), n=n)
    pw = lambda e: q if e == 1 else f'{q}^{{{e}}}'
    X = lambda a, b: f'$X = \\frac{{{Z} - {B1} \\cdot {pw(a)}}}{{{pw(b)}}}$'
    o.update(four('a2', X(n1, n2), [X(n1 - n2, n2), X(n2, n1), f'$X = {Z} - {B1} \\cdot {pw(n1)}$', f'$X = \\frac{{{Z} - {B1}}}{{{pw(n2)}}}$']))
    terms = lambda s, e: ' + '.join(f'\\frac{{R}}{{q_{{12}}^{{{k}}}}}' if k > 1 else '\\frac{R}{q_{12}}' for k in range(s, e + 1))
    o.update(four('b3', f'$W = {terms(1, n)}$', [f'$W = R + {terms(1, n - 1)}$', f'$W \\cdot q_{{12}} = R + {terms(1, n - 1)}$' if n > 2 else '', f'$W = R \\cdot q_{{12}} + R \\cdot q_{{12}}^2 + R \\cdot q_{{12}}^{{3}}$',
                                                  f'$W \\cdot q_{{12}}^{{{n}}} = {terms(1, n)}$', f'$W = \\frac{{{n} \\cdot R}}{{q_{{12}}}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sandfang einer Kläranlage (HTL)
T = Alt('bhs-2022-PT2-B-HTL-sandfang einer kläranlage', 'sandfang-sinkgeschwindigkeit-dgl-grenzwert-monotonie', 'Sandfang: Differenzialgleichung der Sinkgeschwindigkeit, Grenzgeschwindigkeit und Monotonie',
        ['teil b', 'differenzialgleichung', 'trennen-der-variablen', 'monotonie', 'grenzwert'], grade=13, diff=2, mins=12)
T.context = 'Die Sinkgeschwindigkeit $v(t) \\geq 0$ eines Steinchens in einer Flüssigkeit wird durch $\\frac{dv}{dt} = g - k \\cdot v$ mit positiven Konstanten $g$, $k$ beschrieben.'
T.mc('c1', ['B-HTL 4.6'], 'Welche Funktion ist die allgemeine Lösung (mit $C \\in \\mathbb{R}$), und welchem Wert $v_E$ nähert sich die Geschwindigkeit?', 'Trennen der Variablen; $t \\to \\infty$', '[[o.c1A]]')
T.mc('c3', ['B-HTL 4.6', 'A4 4.4'], 'Was gilt für $v$ und die Beschleunigung $a = v\'$ bei der Anfangsbedingung $v(0) = [[o.v0]]$?', 'Vorzeichen von $C$ bestimmen', '[[o.c3A]]')
V = []
starts = [('0', 'up'), ('2 \\cdot \\frac{g}{k}', 'down'), ('\\frac{g}{2k}', 'up'), ('3 \\cdot \\frac{g}{k}', 'down'), ('\\frac{g}{3k}', 'up'), ('\\frac{3g}{2k}', 'down')]
for (v0, dirn), form in grid(starts, [0, 1, 2, 3]):
    o = dict(v0=v0)
    sols = ['v(t) = \\frac{g}{k} - C \\cdot e^{-k t}', 'v(t) = \\frac{g}{k} + C \\cdot e^{-k t}', 'v(t) = \\frac{g}{k} - C \\cdot e^{-k t}', 'v(t) = \\frac{g}{k} + C \\cdot e^{-k t}']
    s = sols[form]
    o.update(four('c1', f'${s}$; $v_E = \\frac{{g}}{{k}}$', [f'${s.replace("e^{-k t}", "e^{k t}")}$; $v_E = \\frac{{g}}{{k}}$', f'${s}$; $v_E = g$', f'$v(t) = g - C \\cdot e^{{-k t}}$; $v_E = g$', f'${s}$; $v_E = \\frac{{k}}{{g}}$']))
    up = '$v$ ist streng monoton steigend und $a$ streng monoton fallend.'
    down = '$v$ ist streng monoton fallend und $a$ streng monoton steigend.'
    o.update(four('c3', up if dirn == 'up' else down, [down if dirn == 'up' else up, '$v$ und $a$ sind streng monoton steigend.', '$v$ und $a$ sind streng monoton fallend.', '$v$ ist konstant und $a = 0$.']))
    V.append(o)
T.write(V)
skip('bhs-2022-PT2-B-BAFEP-holzzug', 'im-srdp-pool', 'a und d im SRDP-Pool; b grafikgebunden, c nur eine Prozentsteigung')
skip('bhs-2022-PT2-B-HTL-tischplatte', 'im-srdp-pool', 'b und c im SRDP-Pool; a grafikgebunden')
