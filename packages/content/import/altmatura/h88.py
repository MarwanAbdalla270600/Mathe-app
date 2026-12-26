"""Altmatura BHS – Teil B 2025-PT2, Teile ohne SRDP-Gegenstück: Liegestuhl HTL (b1), Federelemente HTL (a1, a2),
Städtebausimulation BAfEP (a1, b1, b3), Elektroautos HUM (c1, c2), Brücke von Millau HTL (a1, a2, a4, b1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, zq

seed(33488)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=600):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


vec = lambda x, y: f'\\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}'

# ---------------------------------------------------------------- Liegestuhl (HTL)
T = Alt('bhs-2025-PT2-B-HTL-liegestuhl', 'liegestuhl-stoffbahn-bogenlaenge', 'Liegestuhl: Länge der Stoffbahn als Bogenlänge',
        ['teil b', 'bogenlaenge', 'integral', 'quadratische funktion'], grade=12, diff=2, mins=5)
T.context = 'Die Stoffbahn eines Liegestuhls verläuft in der Seitenansicht entlang des Graphen von $f(x) = \\frac{x^2}{[[o.q]]} - \\frac{x}{[[o.r]]} + [[o.c]]$ für $[[o.x0]] \\leq x \\leq [[o.x1]]$ ($x$, $f(x)$ in cm).'
T.mc('b1', ['B-HTL 4.5'], 'Wie lang ist die Stoffbahn?', '$L = \\int_{[[o.x0]]}^{[[o.x1]]} \\sqrt{1 + (f\'(x))^2}\\,dx$', '[[o.b1A]]')
V = []
for (q, r, c), (x0, x1) in grid([(100, 2, 35), (120, 3, 40), (90, 2, 30), (110, 2.5, 38), (80, 1.5, 32)], [(2, 100), (5, 95), (0, 90), (3, 110), (10, 100)]):
    fp = lambda x: 2 * x / q - 1 / r
    f = lambda x: x * x / q - x / r + c
    L = simpson(lambda x: math.sqrt(1 + fp(x) ** 2), x0, x1)
    o = dict(q=q, r=dm(r), c=c, x0=x0, x1=x1)
    ll = lambda v: f'rund ${dm(round(v, 1))}$ cm'
    o.update(four('b1', ll(L), [ll(x1 - x0), ll(math.hypot(x1 - x0, f(x1) - f(x0))), ll(simpson(lambda x: 1 + fp(x) ** 2, x0, x1)), ll(simpson(f, x0, x1) / 10)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Federelemente (HTL)
T = Alt('bhs-2025-PT2-B-HTL-federelemente', 'federelemente-charakteristische-gleichung-diskriminante-komplexe-loesungen', 'Federelemente: Lösungsart der charakteristischen Gleichung und komplexe Lösungen',
        ['teil b', 'komplexe zahlen', 'quadratische gleichung', 'diskriminante'], grade=12, diff=2, mins=6)
T.context = 'Im Feder-Masse-Modell tritt die Gleichung $\\lambda^2 + b \\cdot \\lambda + d = 0$ mit $b, d > 0$ auf.'
T.mc('a1', ['B-HTL 2.4'], 'Unter welcher Voraussetzung hat die Gleichung [[o.kind]]?', '$\\lambda_{1,2} = -\\frac{b}{2} \\pm \\sqrt{\\frac{b^2}{4} - d}$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 2.4'], 'Für ein Federelement gilt $b = [[o.b]]$ und $d = [[o.d]]$. Wie lauten die Lösungen?', 'Diskriminante negativ: $\\sqrt{-k} = i\\sqrt{k}$', '[[o.a2A]]')
kinds = [('zwei verschiedene reelle Lösungen', '$\\frac{b^2}{4} > d$'), ('zwei zueinander konjugiert komplexe Lösungen', '$\\frac{b^2}{4} < d$'), ('genau eine (doppelte) reelle Lösung', '$b^2 = 4 \\cdot d$')]
V = []
for (kind, ok), (b, d) in grid(kinds, [(2, 10), (4, 13), (6, 25), (2, 5), (4, 20), (6, 34), (8, 25), (2, 17)]):
    re, im = -b / 2, math.sqrt(d - b * b / 4)
    o = dict(kind=kind, b=b, d=d)
    o.update(four('a1', ok, [k[1] for k in kinds if k[1] != ok] + ['$b = \\sqrt{d}$']))
    sol = lambda r_, i_: f'$\\lambda_{{1,2}} = {dm(r_)} \\pm {dm(round(i_, 3))} i$'
    o.update(four('a2', sol(re, im), [sol(-re, im), sol(re, math.sqrt(d + b * b / 4)), sol(-b, math.sqrt(d - b * b)) if d > b * b else sol(re, im * im), f'$\\lambda_{{1,2}} = {dm(re)} \\pm {dm(round(im, 3))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Städtebausimulation (BAfEP)
T = Alt('bhs-2025-PT2-B-BAFEP-städtebausimulation', 'staedtebausimulation-winkelformel-einheitsvektor-winkel-zwischen-vektoren', 'Städtebausimulation: Winkel im Bezirk, Einheitsvektor und Winkel zwischen Kanalabschnitten',
        ['teil b', 'cosinussatz', 'vektoren', 'einheitsvektor', 'winkel'], grade=10, diff=2, mins=9)
T.context = 'In einem Computerspiel werden Bezirke und eine Kanalisation geplant (Koordinaten in km).'
T.mc('a1', ['B-BAFEP 2.2'], 'Ein dreieckiger Bezirk hat die Seiten $a$, $e$ und $b$; der Winkel $\\varphi$ liegt zwischen $a$ und $e$. Welche Formel trifft zu?', 'Cosinussatz: $b^2 = a^2 + e^2 - 2ae\\cos\\varphi$', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 2.1'], 'Der Kanalabschnitt von $A$ nach $B$ wird durch $\\vec a = [[o.a]]$ beschrieben. Wie lautet der Einheitsvektor $\\vec a_0$?', '$\\vec a_0 = \\frac{1}{|\\vec a|} \\cdot \\vec a$', '[[o.b1A]]')
T.mc('b3', ['B-BAFEP 2.1'], 'Für zwei weitere Kanalabschnitte gilt $\\vec b = [[o.b]]$ und $\\vec c = [[o.c]]$. Welchen Winkel schließen sie ein?', '$\\cos\\alpha = \\frac{\\vec b \\cdot \\vec c}{|\\vec b| \\cdot |\\vec c|}$', '[[o.b3A]]')
V = []
for (ax, ay), (b, c) in grid([(6, 1), (3, 4), (5, 2), (4, -1), (2, 3)], [((3, 1), (-1, 2)), ((4, 1), (1, 3)), ((2, -1), (3, 2)), ((5, 2), (-2, 3)), ((1, 4), (3, 1))]):
    L = math.hypot(ax, ay)
    o = dict(a=vec(ax, ay), b=vec(*b), c=vec(*c))
    o.update(four('a1', '$\\varphi = \\arccos\\left(\\frac{a^2 + e^2 - b^2}{2 \\cdot a \\cdot e}\\right)$',
                  ['$\\varphi = \\arccos\\left(\\frac{a^2 + b^2 - e^2}{2 \\cdot a \\cdot b}\\right)$', '$\\varphi = \\arccos\\left(\\frac{b^2 - a^2 - e^2}{2 \\cdot a \\cdot e}\\right)$',
                   '$\\varphi = \\arcsin\\left(\\frac{b}{a \\cdot e}\\right)$', '$\\varphi = \\arctan\\left(\\frac{b}{a}\\right)$']))
    u = lambda x, y: f'$\\vec a_0 \\approx {vec(dm(round(x, 3)), dm(round(y, 3)))}$'
    o.update(four('b1', u(ax / L, ay / L), [u(ax / (abs(ax) + abs(ay)), ay / (abs(ax) + abs(ay))), u(ax / L ** 2, ay / L ** 2), u(ay / L, ax / L), u(ax * L / 10, ay * L / 10)]))
    cosv = (b[0] * c[0] + b[1] * c[1]) / (math.hypot(*b) * math.hypot(*c))
    al = math.degrees(math.acos(cosv))
    ang = lambda v: f'rund ${dm(round(v, 1))}°$'
    o.update(four('b3', ang(al), [ang(180 - al), ang(90 - al) if al < 90 else ang(al - 90), ang(math.degrees(math.acos(min(1, abs(b[0] * c[0] + b[1] * c[1]) / 10)))), ang(al / 2)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Elektroautos (HUM)
T = Alt('bhs-2025-PT2-B-HUM-elektroautos', 'elektroautos-reichweite-standardabweichung-dichtefunktionen-vergleich', 'Elektroautos: Standardabweichung der Reichweite und Vergleich zweier Dichtefunktionen',
        ['teil b', 'normalverteilung', 'standardabweichung', 'dichtefunktion'], grade=12, diff=2, mins=6)
T.context = 'Die Reichweite eines Elektroautos mit Batterie A ist normalverteilt mit $\\mu = [[o.mu]]$ km.'
T.mc('c1', ['B-HUM 5.1'], 'Bei [[o.p]] % aller Fahrten wird eine Reichweite von mindestens [[o.x]] km erreicht. Wie groß ist $\\sigma$?', '$P(X \\geq [[o.x]]) = [[o.pp]] \\Rightarrow \\frac{[[o.x]] - \\mu}{\\sigma} = z_{1 - [[o.pp]]}$', '[[o.c1A]]')
T.mc('c2', ['B-HUM 5.1'], 'Für Batterie B sind [[o.cmp]]. Wie unterscheidet sich der Graph der Dichtefunktion von B von dem von A?', '$\\mu$ bestimmt die Lage des Maximums, $\\sigma$ Breite und Höhe', '[[o.c2A]]')
cmps = [('sowohl der Erwartungswert als auch die Standardabweichung größer', 'Das Maximum liegt weiter rechts und ist niedriger; der Graph ist breiter.'),
        ('der Erwartungswert größer und die Standardabweichung kleiner', 'Das Maximum liegt weiter rechts und ist höher; der Graph ist schmäler.'),
        ('der Erwartungswert kleiner und die Standardabweichung größer', 'Das Maximum liegt weiter links und ist niedriger; der Graph ist breiter.'),
        ('der Erwartungswert gleich und die Standardabweichung kleiner', 'Das Maximum liegt an derselben Stelle und ist höher; der Graph ist schmäler.')]
allc = [c[1] for c in cmps] + ['Das Maximum liegt weiter rechts und ist gleich hoch; der Graph ist gleich breit.']
V = []
for (mu, x, p), (cmp, ok) in grid([(290, 315, 10), (350, 380, 5), (420, 450, 8), (260, 280, 15), (310, 340, 12), (380, 400, 20)], cmps):
    s = (x - mu) / zq(1 - p / 100)
    o = dict(mu=mu, x=x, p=p, pp=dm(p / 100), cmp=cmp)
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 2))}$ km'
    o.update(four('c1', sg(s), [sg((x - mu) / zq(1 - p / 200)), sg((x - mu) * zq(1 - p / 100)), sg((x - mu) / 1.96), sg(x / zq(1 - p / 100) / 10)]))
    o.update(four('c2', ok, [c for c in allc if c != ok]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Die Brücke von Millau (HTL)
T = Alt('bhs-2025-PT2-B-HTL-die brücke von millau', 'bruecke-millau-seilgerade-schnittpunkt-fahrbahn-vektoren-schweissnaht', 'Die Brücke von Millau: Seilgerade, Schnittpunkt mit der Fahrbahn, Vektoraussagen und Schweißnaht-Fläche',
        ['teil b', 'lineare funktion', 'steigungswinkel', 'schnittpunkt', 'vektoren', 'integral'], grade=12, diff=2, mins=12)
T.context = 'Ein Seil einer Schrägseilbrücke verläuft geradlinig vom Punkt $A = (0 \\mid [[o.h]])$ an der senkrechten Stütze ($y$-Achse) nach rechts unten und schließt mit der Stütze den Winkel $\\alpha = [[o.al]]°$ ein ($x$, $y$ in m).'
T.mc('a1', ['B-HTL 3.2'], 'Welche Gleichung hat die Gerade $g$, entlang der das Seil verläuft?', 'Winkel zur Horizontalen: $90° - \\alpha$; Gefälle → negative Steigung', '[[o.a1A]]')
T.mc('a2', ['B-HTL 3.2'], 'Die Fahrbahn hat ein konstantes Gefälle von [[o.s]] % und verläuft durch den Ursprung. In welchem Punkt $P$ trifft das Seil auf die Fahrbahn?', '$g(x) = -[[o.sd]] \\cdot x$ lösen', '[[o.a2A]]')
T.mc('a4', ['B-HTL 2.3'], 'Vom Punkt $T = (0 \\mid [[o.t]])$ der Stütze verlaufen zwei Seile zu den Punkten $R$ und $S$ der Fahrbahn: $\\vec a = \\overrightarrow{TR}$, $\\vec b = \\overrightarrow{TS}$ mit den Einheitsvektoren $\\vec a_0$, $\\vec b_0$. Welche Aussage trifft **nicht** zu?', 'Auf Vektor- und Zahlgleichheit achten', '[[o.a4A]]')
T.mc('b1', ['B-HTL 4.5'], 'Der Querschnitt einer Schweißnaht wird vom streng monoton fallenden Graphen von $f$, der Waagrechten $y = f(b)$ und der Senkrechten $x = a$ begrenzt ($a < b$). Welche Formel liefert den Flächeninhalt $A$?', 'Fläche unter $f$ minus Rechteck unter $y = f(b)$', '[[o.b1A]]')
V = []
for (h, al), s, t in grid([(70, 64), (80, 60), (65, 70), (90, 58), (75, 66)], [3, 2.5, 4, 2], [41.48, 38.2, 45.6, 36.9]):
    m = -1 / math.tan(math.radians(al))
    sd = s / 100
    o = dict(h=h, al=al, s=de(s), sd=dm(sd), t=dm(t))
    gg = lambda k: f'$g(x) = {dm(round(k, 3))} \\cdot x + {h}$'
    o.update(four('a1', gg(m), [gg(-math.tan(math.radians(al))), gg(-m), gg(-math.sin(math.radians(90 - al))), gg(-1 / math.sin(math.radians(al)))]))
    xp = h / (-m - sd)
    pt = lambda x_: f'$P \\approx ({dm(round(x_, 2))} \\mid {dm(round(-sd * x_, 2))})$'
    xw = h / (-m + sd)
    o.update(four('a2', pt(xp), [pt(xw), pt(h / -m), pt(h / (math.tan(math.radians(al)) - sd)) if math.tan(math.radians(al)) > sd else pt(xp * 2), pt(xp / 2)]))
    tv = vec(0, dm(t))
    o.update(four('a4', f'$\\frac{{1}}{{2}} \\cdot (\\vec a + \\vec b) = {dm(t)}$',
                  [f'$\\overrightarrow{{OS}} - \\vec b = {tv}$', f'$\\overrightarrow{{OR}} - \\vec a = {tv}$', '$|\\vec a_0| = |\\vec b_0|$', '$\\vec a + \\overrightarrow{RS} = \\vec b$']))
    o.update(four('b1', '$A = \\int_a^b f(x)\\,dx - f(b) \\cdot (b - a)$', ['$A = \\int_a^b f(x)\\,dx$', '$A = \\int_a^b f(x)\\,dx - f(a) \\cdot (b - a)$', '$A = f(b) \\cdot (b - a) - \\int_a^b f(x)\\,dx$', '$A = \\int_a^b (f(x) - f(a))\\,dx$']))
    V.append(o)
T.write(V)
