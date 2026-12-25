"""Altmatura AHS, Herbsttermin 2014 (2014-PT2) – Teil 2 (Aufgaben 1–5). Diagramme (Gambia, Kosten/Erlös, Baumwachstum,
Lotto-Häufigkeiten) werden durch Kennzahlen bzw. Funktionsgleichungen ersetzt."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(20142)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def tm(n):
    return f'{n:,}'.replace(',', '\\,')


def tt(n):
    return f'{n:,}'.replace(',', '.')


# ---------------------------------------------------------------- 1 Länderporträt Gambia
T = Alt('ahs-2014-PT2-2-01', 'gambia-bevoelkerungsentwicklung', 'Länderporträt Gambia: Bevölkerungsentwicklung',
        ['typ 2', 'exponentielles-wachstum', 'prozent', 'bevoelkerungsdichte', 'logarithmus'], grade=11, diff=3, mins=20)
T.context = ('Gambia hat eine Fläche von rund 11.000 km². Im Jahr 2010 lebten dort etwa [[o.P]] Mio. Menschen, das jährliche Bevölkerungswachstum betrug [[o.r]] %. '
             'In Österreich lag die Bevölkerungsdichte 2010 bei 100 Einwohner/innen pro km².')
T.mc('a1', 'FA 5.2', 'Angenommen, die Wachstumsrate von 2010 bleibt konstant: Nach wie vielen Jahren übersteigt die Bevölkerungszahl [[o.Z]] Mio.?', '$[[o.Pm]] \\cdot [[o.q]]^t = [[o.Zm]]$.',
     '$t = \\frac{\\ln([[o.Zm]] / [[o.Pm]])}{\\ln [[o.q]]} \\approx [[o.t]]$, also nach rund [[o.tc]] Jahren.')
T.mc('a2', 'FA 5.3', 'Die jährlichen Wachstumsraten schwanken. In welchem Zeitraum lässt sich die Bevölkerung am besten durch eine einzige Exponentialfunktion beschreiben?',
     'Exponentiell: gleicher Prozentsatz pro Jahr.', 'In jenen aufeinanderfolgenden Jahren, in denen die jährliche Wachstumsrate (in %) annähernd konstant ist.')
T.mc('b1', 'FA 1.4', 'Um wie viel Prozent war die Bevölkerungsdichte Gambias 2010 größer als jene Österreichs?', 'Dichte: Einwohner/innen durch Fläche.',
     '$\\frac{[[o.Pm]] \\cdot 10^6}{11\\,000} \\approx [[o.d]]$ EW/km², also um rund $[[o.pc]] \\%$ größer.')
T.mc('b2', 'FA 5.3', 'Für 1950–1990 gilt annähernd $N(t) = [[o.n0]] \\cdot e^{[[o.k]] t}$ ($N$ in Mio., $t$ in Jahren ab 1950). Welche Bevölkerungsdichte ergibt das Modell für [[o.Y]]?',
     '$[[o.n0]]$ ist die Bevölkerungszahl 1950.', '$N([[o.tY]]) \\cdot \\frac{10^6}{11\\,000} \\approx [[o.dY]]$ EW/km²')
V = []
for P, r, Z, (n0, k), Y in grid([1.75, 1.8, 1.82, 1.85], [2.4, 2.6, 2.8, 3.0], [2.2, 2.5], [(0.2806, 0.03), (0.29, 0.031), (0.27, 0.032)], [1965, 1973, 1980, 1985]):
    q = 1 + r / 100
    t = math.log(Z / P) / math.log(q)
    d = P * 1e6 / 11000
    tY = Y - 1950
    dY = n0 * math.exp(k * tY) * 1e6 / 11000
    V.append(dict(P=de(P), Pm=dm(P), r=de(r), q=dm(q), Z=de(Z), Zm=dm(Z), t=dm(round(t, 2)), tc=math.ceil(t), d=dm(round(d, 1)), pc=dm(round(d - 100, 1)),
                  n0=dm(n0), k=dm(k), Y=Y, tY=tY, dY=dm(round(dY, 1)),
                  a1A=f'nach $\\approx {dm(round(t, 1))}$ Jahren', a1B=f'nach $\\approx {dm(round((Z - P) / (P * r / 100), 1))}$ Jahren',
                  a1C=f'nach $\\approx {dm(round(math.log(Z / P) / math.log(1 + r), 1))}$ Jahren', a1D=f'nach $\\approx {dm(round(t * 2, 1))}$ Jahren',
                  a2A='wo die jährliche Wachstumsrate annähernd konstant ist', a2B='wo die Bevölkerungszahl annähernd konstant ist',
                  a2C='wo die jährliche Wachstumsrate am stärksten steigt', a2D='wo die absolute Zunahme pro Jahr annähernd konstant ist',
                  b1A=f'um $\\approx {dm(round(d - 100, 1))} \\%$', b1B=f'um $\\approx {dm(round(d, 1))} \\%$', b1C=f'um $\\approx {dm(round((1 - 100 / d) * 100, 1))} \\%$',
                  b1D=f'um $\\approx {dm(round(d / 100, 2))} \\%$',
                  b2A=f'$\\approx {dm(round(dY, 1))}$ EW/km²', b2B=f'$\\approx {dm(round(n0 * 1e6 / 11000, 1))}$ EW/km²',
                  b2C=f'$\\approx {dm(round(n0 * (1 + k) ** tY * 1e6 / 11000 * 0.9, 1))}$ EW/km²', b2D=f'$\\approx {dm(round(n0 * math.exp(k * tY), 3))}$ EW/km²'))
T.write(V)

# ---------------------------------------------------------------- 2 Kosten und Erlös
T = Alt('ahs-2014-PT2-2-02', 'kosten-erloes-gewinnschwellen', 'Kosten und Erlös: Degression und Gewinnschwellen',
        ['typ 2', 'kostenfunktion', 'erloesfunktion', 'differenzenquotient', 'wendepunkt', 'gewinn'], grade=12, diff=3, mins=20)
T.context = ('Die Gesamtkosten (in GE) bei $x$ Mengeneinheiten (ME) sind $K(x) = [[o.a]] x^3 - [[o.b]] x^2 + [[o.c]] x + [[o.d]]$. Der Erlös $E$ ist linear; '
             'beim Verkauf von [[o.xe]] ME beträgt er [[o.Ee]] GE. Kostendegression: Der Kostenzuwachs pro zusätzlicher ME wird immer kleiner; Kostenprogression: Er wird immer größer.')
T.mc('a1', 'AN 1.3', 'Wie groß ist der durchschnittliche Kostenanstieg pro zusätzlicher ME im Intervall $\\lbrack [[o.x1]]; [[o.x2]] \\rbrack$?', 'Differenzenquotient.',
     '$\\frac{K([[o.x2]]) - K([[o.x1]])}{[[o.dx]]} = [[o.dq]]$ GE/ME')
T.mc('a2', 'AN 3.3', 'In welchem Intervall liegt ein degressiver Kostenverlauf vor?', 'Wo ist $K\'\'(x) < 0$?', '$K\'\'(x) = [[o.a6]] x - [[o.b2]] < 0$ für $x < [[o.w]]$: im Intervall $\\lbrack 0; [[o.w]])$')
T.mc('b1', 'FA 2.2', 'Welche Gleichung hat die Erlösfunktion $E$?', 'Verkaufspreis pro ME.', 'Preis $[[o.p]]$ GE/ME, also $E(x) = [[o.p]] x$')
T.mc('c1', 'AN 1.1', 'Was bedeuten die Stellen, an denen sich die Graphen von $K$ und $E$ schneiden, und der Bereich dazwischen?', 'Gewinn $= E - K$.',
     'Die Schnittstellen sind die Gewinnschwellen (Kosten = Erlös); dazwischen ist $E(x) > K(x)$, das Unternehmen macht Gewinn.')
T.mc('c2', 'AN 1.1', 'Wie groß ist der Gewinn bei [[o.x0]] produzierten und verkauften ME?', '$G = E - K$.', '$E([[o.x0]]) - K([[o.x0]]) = [[o.G]]$ GE')
V = []
for (a, w, m, d), (x1, x2), x0 in grid([(0.5, 4, 6, 100), (0.25, 6, 5, 120), (1, 3, 8, 80), (0.5, 5, 10, 150), (0.2, 8, 6, 200), (1, 4, 4, 60)], [(10, 14), (8, 12), (6, 10), (9, 13)],
                                       [8, 10, 12]):
    b = 3 * a * w
    c = 3 * a * w * w + m
    K = lambda x: a * x ** 3 - b * x ** 2 + c * x + d
    p = math.ceil(min(K(x) / x for x in range(1, 40)) * 1.35)
    xe = 5
    dq = (K(x2) - K(x1)) / (x2 - x1)
    G = p * x0 - K(x0)
    V.append(dict(a=dm(a), b=dm(b), c=dm(c), d=d, xe=xe, Ee=p * xe, x1=x1, x2=x2, dx=x2 - x1, dq=dm(round(dq, 2)), a6=dm(6 * a), b2=dm(2 * b), w=w, p=p, x0=x0, G=dm(round(G, 2)),
                  a1A=f'${dm(round(dq, 2))}$ GE/ME', a1B=f'${dm(round(K(x2) - K(x1), 2))}$ GE/ME', a1C=f'${dm(round(3 * a * x1 ** 2 - 2 * b * x1 + c, 2))}$ GE/ME',
                  a1D=f'${dm(round((K(x2) + K(x1)) / 2 / x2, 2))}$ GE/ME',
                  a2A=f'$\\lbrack 0; {w})$', a2B=f'$({w}; \\infty)$', a2C=f'$\\lbrack 0; {2 * w})$', a2D='$\\lbrack 0; \\infty)$',
                  b1A=f'$E(x) = {p} x$', b1B=f'$E(x) = {p * xe} x$', b1C=f'$E(x) = {p} x + {d}$', b1D=f'$E(x) = {dm(round(xe / (p * xe), 3))} x$',
                  c1A='Gewinnschwellen; dazwischen Gewinn', c1B='Gewinnschwellen; dazwischen Verlust', c1C='Kostenminima; dazwischen Degression', c1D='Wendepunkte; dazwischen Progression',
                  c2A=f'${dm(round(G, 2))}$ GE', c2B=f'${dm(round(-G, 2))}$ GE' if G != 0 else '$10$ GE', c2C=f'${dm(round(p * x0, 2))}$ GE', c2D=f'${dm(round(K(x0), 2))}$ GE'))
T.write(V)

# ---------------------------------------------------------------- 3 Bakterienkultur
T = Alt('ahs-2014-PT2-2-03', 'bakterienkultur-petrischale', 'Bakterienkultur in der Petrischale', ['typ 2', 'exponentialfunktion', 'verdopplungszeit', 'wachstumsgrenze', 'kreisflaeche'],
        grade=11, diff=2, mins=15)
T.context = 'In einer zylindrischen Petrischale (Durchmesser [[o.D]] mm) bedeckt eine Bakterienkultur nach $t$ Stunden die Fläche $A(t) = [[o.A0]] \\cdot [[o.q]]^t$ (in mm²).'
T.gap('a1', 'FA 5.3', 'Am Beginn bedecken die Bakterien eine Fläche von ___(1)___, und diese nimmt pro Stunde um ___(2)___ zu.', 'Anfangswert und Wachstumsfaktor ablesen.',
      'Anfangsfläche $A(0) = [[o.A0]]$ mm²; Zuwachs $[[o.pc]] \\%$ pro Stunde.')
T.mc('a2', 'FA 5.3', 'An welche Grenze stößt das exponentielle Modell?', 'Wie groß ist die Schale?', 'Die Fläche kann die Bodenfläche der Schale ($\\approx [[o.F]]$ mm²) nicht überschreiten.')
T.mc('b1', 'FA 5.5', 'Nach wie vielen Stunden hat sich die Fläche verdoppelt?', '$2 \\cdot [[o.A0]] = [[o.A0]] \\cdot [[o.q]]^t$.', '$t = \\frac{\\ln 2}{\\ln [[o.q]]} \\approx [[o.td]]$ h')
T.mc('b2', 'FA 5.5', 'Wie wirkt sich eine größere Anfangsfläche auf die Verdopplungszeit aus?', 'Kürzt sich $A(0)$ heraus?', 'Gar nicht: $A(0)$ kürzt sich in $2 A(0) = A(0) \\cdot [[o.q]]^t$ weg.')
V = []
for A0, q, D in grid([2, 3, 4, 5, 6], [1.04, 1.05, 1.06, 1.08, 1.1], [55, 60, 90]):
    pc = round((q - 1) * 100)
    td = math.log(2) / math.log(q)
    F = math.pi * (D / 2) ** 2
    V.append(dict(A0=A0, q=dm(q), D=D, pc=pc, td=dm(round(td, 2)), F=tm(round(F)),
                  a1g1a=f'${A0}$ mm²', a1g1b=f'${dm(q)}$ mm²', a1g1c=f'${A0} \\cdot {dm(q)}$ mm²',
                  a1g2a=f'${pc} \\%$', a1g2b=f'${dm(q)} \\%$', a1g2c=f'${A0} \\%$' if A0 != pc else f'${pc * 2} \\%$',
                  a2A=f'Bodenfläche der Schale $\\approx {tm(round(F))}$ mm²', a2B=f'Bodenfläche der Schale $\\approx {tm(round(math.pi * D ** 2))}$ mm²',
                  a2C='Es gibt keine Grenze, das Modell gilt unbeschränkt.', a2D=f'Umfang der Schale $\\approx {dm(round(math.pi * D, 1))}$ mm',
                  b1A=f'$\\approx {dm(round(td, 2))}$ h', b1B=f'$\\approx {dm(round(50 / pc, 2))}$ h',
                  b1C=f'$\\approx {dm(round(math.log(2 * A0) / math.log(q), 2))}$ h', b1D=f'$\\approx {dm(round(2 / (q - 1) / 10, 2))}$ h',
                  b2A='keine Auswirkung', b2B='Die Verdopplungszeit wird länger.', b2C='Die Verdopplungszeit wird kürzer.', b2D='Die Verdopplungszeit verdoppelt sich.'))
T.write(V)

# ---------------------------------------------------------------- 4 Baumwachstum
T = Alt('ahs-2014-PT2-2-04', 'baumwachstum-wachstumsgeschwindigkeit', 'Baumwachstum: Wachstumsgeschwindigkeit', ['typ 2', 'integral', 'ableitung', 'monotonie', 'extremstelle', 'exponentialfunktion'],
        grade=12, diff=4, mins=20)
T.context = ('Die Wachstumsgeschwindigkeit (Höhenzuwachs in m pro Jahr) eines Baumes im Alter $t$ (in Jahren) wird durch $i(t) = [[o.c]] \\cdot t \\cdot e^{-t/[[o.tau]]}$ modelliert. '
             'Man unterscheidet Jugend-, Haupt-, Alters- und Senilitätsphase.')
T.mc('a1', 'AN 4.3', 'Welcher Ausdruck beschreibt die Höhe des Baumes (Höhe 0 bei $t = 0$) zum Zeitpunkt $t_3 = [[o.t3]]$, und welchen Wert hat er?', 'Die Höhe ist die Summe der Zuwächse.',
     '$\\int_0^{[[o.t3]]} i(t)\\,\\mathrm{d}t \\approx [[o.H]]$ m')
T.mc('a2', 'AN 3.3', 'In welchem Fall nimmt die Höhe des Baumes über einen längeren Zeitraum annähernd linear zu?', 'Lineares Wachstum: konstanter Zuwachs.',
     'Wenn $i$ dort annähernd konstant ist (der Graph von $i$ verläuft fast waagrecht).')
T.mc('b1', 'AN 3.3', 'An welcher Stelle $t^*$ gilt $i\'(t^*) = 0$, und was bedeutet das?', '$i\'(t) = [[o.c]] \\cdot e^{-t/[[o.tau]]} \\cdot \\left(1 - \\frac{t}{[[o.tau]]}\\right)$.',
     '$t^* = [[o.tau]]$ Jahre: Dort wächst der Baum am schnellsten ($i([[o.tau]]) \\approx [[o.imax]]$ m/Jahr).')
T.mc('b2', 'AN 3.3', 'In der Jugendphase ist $i$ monoton steigend, in der Altersphase monoton fallend. Was bedeutet das für das Höhenwachstum?', 'Ableitung der Höhe ist $i$.',
     'Jugendphase: Der Baum wächst immer schneller; Altersphase: Er wächst zwar weiter, aber immer langsamer.')
V = []
for c, tau, t3 in grid([0.02, 0.03, 0.04, 0.05], [20, 25, 30, 40], [60, 80, 100, 120]):
    H = c * tau ** 2 * (1 - math.exp(-t3 / tau) * (1 + t3 / tau))
    imax = c * tau * math.exp(-1)
    V.append(dict(c=dm(c), tau=tau, t3=t3, H=dm(round(H, 1)), imax=dm(round(imax, 3)),
                  a1A=f'$\\int_0^{{{t3}}} i(t)\\,\\mathrm{{d}}t \\approx {dm(round(H, 1))}$ m', a1B=f'$i({t3}) \\approx {dm(round(c * t3 * math.exp(-t3 / tau), 2))}$ m',
                  a1C=f'$i\'({t3}) \\approx {dm(round(c * math.exp(-t3 / tau) * (1 - t3 / tau), 4))}$ m', a1D=f'$\\int_0^{{{t3}}} i(t)\\,\\mathrm{{d}}t \\approx {dm(round(c * tau ** 2, 1))}$ m',
                  a2A='wo $i$ annähernd konstant ist', a2B='wo $i$ annähernd linear steigt', a2C='wo $i$ maximal steigt', a2D='wo $i$ den Wert null hat',
                  b1A=f'$t^* = {tau}$: maximale Wachstumsgeschwindigkeit', b1B=f'$t^* = {tau}$: maximale Höhe', b1C=f'$t^* = {2 * tau}$: maximale Wachstumsgeschwindigkeit',
                  b1D=f'$t^* = {tau}$: Wachstum hört auf',
                  b2A='Jugend: immer schneller; Alter: immer langsamer', b2B='Jugend: Höhe nimmt zu; Alter: Höhe nimmt ab', b2C='Jugend: immer langsamer; Alter: immer schneller',
                  b2D='In beiden Phasen wächst der Baum gleich schnell.'))
T.write(V)

# ---------------------------------------------------------------- 5 Lottozahlen
T = Alt('ahs-2014-PT2-2-05', 'lottozahlen-gesetz-grosse-zahlen', 'Lottozahlen: Wahrscheinlichkeit und Gesetz der großen Zahlen',
        ['typ 2', 'wahrscheinlichkeit', 'relative-haeufigkeit', 'binomialverteilung', 'standardabweichung'], grade=11, diff=3, mins=20)
T.context = ('Bei einer Lotterie „[[o.k]] aus [[o.N]]“ werden zufällig und ohne Zurücklegen [[o.k]] von [[o.N]] nummerierten Kugeln gezogen. Eine bestimmte Zahl wird bei einer Ziehung '
             'mit Wahrscheinlichkeit $\\frac{[[o.k]]}{[[o.N]]}$ gezogen. Laut empirischem Gesetz der großen Zahlen stabilisieren sich relative Häufigkeiten bei vielen Durchführungen bei der Wahrscheinlichkeit.')
T.mc('a1', 'WS 2.2', 'Welche Aussage ist zutreffend?', 'Jede Ziehung ist unabhängig von früheren.', '[[o.a1A]]')
T.mc('b1', 'WS 1.3', 'Die Zahl [[o.z]] wurde in einem Jahr bei 104 Ziehungen [[o.h]]-mal gezogen, insgesamt bei [[o.nt]] Ziehungen [[o.Ht]]-mal. Welche Aussage passt?',
     'Relative Häufigkeiten mit $\\frac{[[o.k]]}{[[o.N]]} \\approx [[o.p]]$ vergleichen.', '[[o.b1A]]')
T.mc('c1', 'WS 3.3', 'Ab welchen absoluten Häufigkeiten weicht die Ziehungshäufigkeit einer Zahl bei [[o.nt]] Ziehungen um mehr als $2\\sigma$ vom Erwartungswert ab?',
     'Binomialverteilung: $\\mu = n p$, $\\sigma = \\sqrt{n p (1-p)}$.', '$\\mu \\approx [[o.mu]]$, $\\sigma \\approx [[o.sg]]$: unter $[[o.lo]]$ bzw. über $[[o.hi]]$')
T.mc('c2', 'WS 3.2', 'Warum ist hier die Binomialverteilung angemessen?', 'Bernoulli-Kette.', 'Es werden Anzahlen gezählt, pro Ziehung gibt es nur „gezogen/nicht gezogen“, und die Wahrscheinlichkeit bleibt von Ziehung zu Ziehung gleich.')
V = []
for (k, N), n in grid([(6, 45), (6, 49), (5, 50), (5, 35), (6, 42), (7, 35)], [2056, 1500, 3000, 1000]):
    rr = random.Random(k * 1000 + N + n)
    p = k / N
    mu = n * p
    sg = math.sqrt(n * p * (1 - p))
    z = rr.randint(1, N)
    h = round(104 * p + rr.choice([-1, 1]) * rr.randint(5, 8))
    H = round(mu + rr.randint(-int(sg), int(sg)))
    sec = rr.randint(2, k)
    V.append(dict(k=k, N=N, nt=tt(n), Ht=tt(H), z=z, h=h, p=dm(round(p, 3)), mu=dm(round(mu, 1)), sg=dm(round(sg, 1)), lo=dm(round(mu - 2 * sg, 1)), hi=dm(round(mu + 2 * sg, 1)),
                  a1A=f'Die Wahrscheinlichkeit, dass die Zahl {z} als erste Kugel gezogen wird, beträgt $\\frac{{1}}{{{N}}}$.',
                  a1B=f'Die Wahrscheinlichkeit, dass die Zahl {z} als {sec}. Kugel gezogen wird, beträgt $\\frac{{1}}{{{N - sec + 1}}}$.',
                  a1C=f'Eine eben gezogene Zahl wird bei der nächsten Ziehung mit einer Wahrscheinlichkeit kleiner als $\\frac{{{k}}}{{{N}}}$ gezogen.',
                  a1D=f'Die Kombination $1, 2, …, {k}$ ist unwahrscheinlicher als jede andere bestimmte Kombination.',
                  b1A=f'$\\frac{{{h}}}{{104}} \\approx {dm(round(h / 104, 3))}$ weicht stärker von ${dm(round(p, 3))}$ ab als $\\frac{{{tm(H)}}}{{{tm(n)}}} \\approx {dm(round(H / n, 3))}$: im Einklang mit dem Gesetz der großen Zahlen.',
                  b1B=f'$\\frac{{{h}}}{{104}} \\approx {dm(round(h / 104, 3))}$ zeigt, dass die Zahl {z} bevorzugt bzw. benachteiligt wird.',
                  b1C=f'Weil ${dm(round(H / n, 3))} \\neq {dm(round(p, 3))}$, widerspricht das dem Gesetz der großen Zahlen.',
                  b1D=f'Die relative Häufigkeit bei {tt(n)} Ziehungen muss genau ${dm(round(p, 3))}$ sein.',
                  c1A=f'unter $\\approx {dm(round(mu - 2 * sg, 1))}$ oder über $\\approx {dm(round(mu + 2 * sg, 1))}$',
                  c1B=f'unter $\\approx {dm(round(mu - sg, 1))}$ oder über $\\approx {dm(round(mu + sg, 1))}$',
                  c1C=f'unter $\\approx {dm(round(mu - 2 * sg * sg, 1))}$ oder über $\\approx {dm(round(mu + 2 * sg * sg, 1))}$',
                  c1D=f'unter $\\approx {dm(round(mu - 2 * math.sqrt(mu), 1)) if abs(math.sqrt(mu) - sg) > 0.2 else dm(round(mu - 3 * sg, 1))}$ oder über $\\approx {dm(round(mu + 2 * math.sqrt(mu), 1)) if abs(math.sqrt(mu) - sg) > 0.2 else dm(round(mu + 3 * sg, 1))}$',
                  c2A='Anzahlen; zwei Ausgänge; gleichbleibende Wahrscheinlichkeit', c2B='Die Ziehungen sind voneinander abhängig.',
                  c2C='Die Häufigkeiten sind stetig verteilt.', c2D='Jede Zahl wird genau gleich oft gezogen.'))
T.write(V)
