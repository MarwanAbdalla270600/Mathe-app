"""Altmatura BHS – Teil A (alle Cluster) 2019–2020: Die Adria-Wien-Pipeline (2019-PT1), Luftverschmutzung (2019-PT2),
Lieblingsfarbe (2019-PT3), Eiffelturm (2020-PT1). Grafikteile werden durch Zahlenangaben ersetzt."""
import math, statistics, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(40404)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bpmf(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def sci(x):
    e = math.floor(math.log10(abs(x)))
    m = x / 10 ** e
    return f'{dm(round(m, 2))} \\cdot 10^{{{e}}}'


# ---------------------------------------------------------------- Die Adria-Wien-Pipeline (2019-PT1)
T = Alt('bhs-2019-PT1-A-die adria wien pipeline', 'adria-wien-pipeline-mittelwert-zylindervolumen-barrel', 'Die Adria-Wien-Pipeline: Mittelwert, Standardabweichung und Volumen in Barrel',
        ['teil a', 'mittelwert', 'standardabweichung', 'zylinder', 'einheiten'], grade=10, diff=2)
T.context = 'Österreich importiert einen Großteil seines Rohöls über die Adria-Wien-Pipeline von Triest nach Wien-Schwechat.'
T.mc('a1', 'A5 5.2', 'Die nach Österreich importierten Rohölmengen (in Millionen Tonnen) betrugen in [[o.n]] aufeinanderfolgenden Jahren: [[o.data]]. Wie groß sind arithmetisches Mittel $\\bar{x}$ und Standardabweichung $s$ (Stichprobe, Nenner $n - 1$)?',
     'Mittelwert und Standardabweichung mit Technologie berechnen; bei der Stichprobenstandardabweichung durch $n - 1$ dividieren.', '[[o.a1A]]')
T.mc('b1', ['A2 2.5', 'A1 1.3'], 'Modellhaft ist eine Pipeline ein Drehzylinder mit dem Innendurchmesser $d = [[o.d]]$ mm und der Länge $l = [[o.l]]$ km. Es gilt 1 Barrel ≈ 0,159 m³. Wie viele Barrel Rohöl fasst die vollständig befüllte Pipeline?',
     'Alle Längen in m umrechnen, $V = \\frac{d^2 \\pi}{4} \\cdot l$ in m³ berechnen und durch 0,159 dividieren.', '[[o.b1A]]')
T.mc('c1', ['A3 3.2', 'A4 4.2'], 'Das Gesamtvolumen an Rohöl, das im Zeitintervall $[0; t]$ einen Kontrollpunkt passiert, wird durch eine lineare Funktion $R$ mit $R(0) = 0$ und $R([[o.t1]]) = [[o.R1]]$ beschrieben ($t$ in h, $R(t)$ in m³). Die Durchflussrate $D(t)$ ist die momentane Änderungsrate von $R$. Was gilt für $D$?',
     'Die Ableitung einer linearen Funktion ist konstant und gleich ihrer Steigung.', '[[o.c1A]]')
V = []
base = [7.7, 7.6, 7.9, 7.4, 6.8, 7.3, 7.4, 7.8, 7.5]
for shift, (d, l), (t1, R1) in grid([0, 0.3, -0.4, 0.6, 1.1, -0.9], [(457.2, 416), (500, 380), (406.4, 450), (610, 300), (350, 520)], [(8, 9600), (5, 6000), (6, 8100), (9, 9900), (4, 5200)]):
    data = [round(x + shift + (0.1 if i % 3 == 0 and shift else 0), 1) for i, x in enumerate(base)]
    mu = statistics.mean(data)
    s = statistics.stdev(data)
    sp = statistics.pstdev(data)
    V_ = (d / 1000) ** 2 * math.pi / 4 * l * 1000
    bar = V_ / 0.159
    k = R1 / t1
    o = dict(n=len(data), data='; '.join(de(x) for x in data), d=de(d), l=l, t1=t1, R1=et(R1, 0))
    o.update(four('a1', f'$\\bar{{x}} \\approx {r2(mu)}$, $s \\approx {r3(s)}$', [f'$\\bar{{x}} \\approx {r2(mu)}$, $s \\approx {r3(s * s)}$', f'$\\bar{{x}} \\approx {r2(statistics.median(data))}$, $s \\approx {r3(s)}$' if abs(statistics.median(data) - mu) > 0.005 else f'$\\bar{{x}} \\approx {r2(mu + 0.1)}$, $s \\approx {r3(s)}$',
                                                                               f'$\\bar{{x}} \\approx {r2(mu)}$, $s \\approx {r3(max(data) - min(data))}$', f'$\\bar{{x}} \\approx {r2(sum(data) / (len(data) - 1))}$, $s \\approx {r3(sp)}$']))
    o.update(four('b1', f'rund ${eu(bar, 0)}$ Barrel', [f'rund ${eu(bar * 4, 0)}$ Barrel', f'rund ${eu(V_ * 0.159, 0)}$ Barrel', f'rund ${eu(bar / 1000, 0)}$ Barrel', f'rund ${eu(bar * 1000, 0)}$ Barrel']))
    o.update(four('c1', f'$D(t) = {eu(k, 0)}$ m³/h für alle $t$ (konstante Funktion)', [f'$D(t) = {eu(k, 0)} \\cdot t$ m³/h (lineare Funktion durch den Ursprung)', f'$D(t) = {eu(R1, 0)}$ m³/h für alle $t$ (konstante Funktion)',
                                                                                     f'$D(t) = {eu(k, 0)} \\cdot t^2$ m³/h', f'$D(t) = {r4(t1 / R1)}$ m³/h für alle $t$ (konstante Funktion)']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Luftverschmutzung (2019-PT2)
T = Alt('bhs-2019-PT2-A-luftverschmutzung', 'luftverschmutzung-prozent-ueberschreitung-lineares-modell-exponentiell', 'Luftverschmutzung: Grenzwertüberschreitung, lineares und exponentielles Modell',
        ['teil a', 'prozent', 'lineare-funktion', 'exponentialfunktion', 'modellgrenzen'], grade=10, diff=2)
T.context = 'Die Luftqualität in österreichischen Städten hat sich seit den 1980er-Jahren stark verbessert.'
T.mc('a1', 'A1 1.5', 'Als Obergrenze für den Schwefeldioxidgehalt der Luft gilt ein Tagesmittelwert von [[o.G]] μg/m³. An einem Tag wurde dieser Wert um [[o.u]] % überschritten. Wie groß war der Tagesmittelwert an diesem Tag?',
     'Überschreitung um $u$ % heißt: Grenzwert $\\cdot (1 + \\frac{u}{100})$.', '[[o.a1A]]')
T.mc('b1', ['A3 3.2', 'A3 3.6'], 'Im Jahr [[o.y0]] wurde die Luft in einer Stadt mit [[o.S0]] t Staub belastet, im Jahr [[o.y1]] mit [[o.S1]] t. Die Staubbelastung wird durch eine lineare Funktion $S$ beschrieben ($t = 0$ für [[o.y0]]). Welchen Wert liefert das Modell für [[o.Y]], und wie ist er zu beurteilen?',
     'Steigung aus den beiden Datenpunkten; $S([[o.Y]] - [[o.y0]])$ berechnen und das Vorzeichen prüfen.', '[[o.b1A]]')
T.mc('c1', 'A3 3.5', 'Der Kohlenstoffmonoxidausstoß in einer Region wird durch $c(t) = [[o.c0]] \\cdot [[o.a]]^t$ beschrieben ($t$ in Jahren, $c(t)$ in Tonnen). Welche Aussage trifft zu?',
     'Faktor $a < 1$: Abnahme um $(1 - a) \\cdot 100\\,\\%$ pro Jahr; Faktor $a > 1$: Zunahme um $(a - 1) \\cdot 100\\,\\%$.', '[[o.c1A]]')
V = []
for (G, u), (y0, S0, y1, S1, Y), (c0, a) in grid([(120, 857), (200, 340), (350, 125), (80, 615), (150, 480)], [(1985, 11000, 1996, 3000, 2001), (1990, 9000, 2000, 4000, 2010), (1988, 14000, 1998, 6000, 2006), (1992, 7500, 2002, 2500, 2009), (1980, 12000, 1995, 4500, 2012)],
                                                 [(1.29, 0.9659), (2.4, 0.952), (0.85, 1.023), (3.1, 0.978), (1.7, 1.041)]):
    k = (S1 - S0) / (y1 - y0)
    val = S0 + k * (Y - y0)
    o = dict(G=G, u=u, y0=y0, S0=et(S0, 0), y1=y1, S1=et(S1, 0), Y=Y, c0=dm(c0), a=dm(a))
    o.update(four('a1', f'{et(G * (1 + u / 100), 1)} μg/m³', [f'{et(G * u / 100, 1)} μg/m³', f'{et(G + u, 1)} μg/m³', f'{et(G / (1 - u / 100) if u != 100 else G, 1)} μg/m³'.replace('-', '−') if False else f'{et(G * (1 + u / 1000), 1)} μg/m³', f'{et(G * u, 1)} μg/m³']))
    if val < 0:
        ok = f'$S \\approx {eu(val, 0)}$ t; nicht sinnvoll, da eine Staubbelastung nicht negativ sein kann.'
        wr = [f'$S \\approx {eu(val, 0)}$ t; sinnvoll, da die Staubbelastung weiter linear abnimmt.', f'$S \\approx {eu(S1 + k * (Y - y1) - k * (y1 - y0), 0)}$ t; sinnvoll, da der Wert in der Nähe der Messdaten liegt.' if False else f'$S \\approx {eu(-val, 0)}$ t; sinnvoll, da der Wert positiv ist.',
              f'$S \\approx {eu(S0 * (S1 / S0) ** ((Y - y0) / (y1 - y0)), 0)}$ t; sinnvoll, da exponentielle Modelle nie negativ werden.', f'$S \\approx {eu(val, 0)}$ t; nicht sinnvoll, da das Modell nur bis {y0 + 5} gilt.']
    else:
        ok = f'$S \\approx {eu(val, 0)}$ t; mit Vorsicht zu beurteilen, da der Wert außerhalb des Datenbereichs extrapoliert wurde und das Modell bald negative Werte liefert.'
        wr = [f'$S \\approx {eu(val, 0)}$ t; sicher korrekt, da lineare Modelle beliebig extrapoliert werden dürfen.', f'$S \\approx {eu(S0 + k * (Y - y1), 0)}$ t; mit Vorsicht zu beurteilen, da der Wert außerhalb des Datenbereichs liegt.',
              f'$S \\approx {eu(S0 - k * (Y - y0), 0)}$ t; nicht sinnvoll, da die Belastung zunimmt.', f'$S \\approx {eu(S0 * (S1 / S0) ** ((Y - y0) / (y1 - y0)), 0)}$ t; mit Vorsicht zu beurteilen, da der Wert außerhalb des Datenbereichs liegt.']
    o.update(four('b1', ok, wr))
    p = abs(1 - a) * 100
    trend = 'ab' if a < 1 else 'zu'
    anti = 'zu' if a < 1 else 'ab'
    o.update(four('c1', f'Der Ausstoß nimmt um {de(round(p, 2))} % pro Jahr {trend}.', [f'Der Ausstoß nimmt um {de(round(p, 2))} % pro Jahr {anti}.', f'Der Ausstoß nimmt um {de(round(a * 100, 2))} % pro Jahr {trend}.',
                                                                                    f'Der Ausstoß nimmt linear um {de(c0)} t pro Jahr {trend}.', f'Der Ausstoß nimmt um {de(round(abs(c0 - 1) * 100, 2))} % pro Jahr {"zu" if c0 > 1 else "ab"}.' if abs(c0 - 1) * 100 != p else f'Der Ausstoß nimmt im Laufe der Zeit immer schneller {trend}.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Lieblingsfarbe (2019-PT3)
T = Alt('bhs-2019-PT3-A-lieblingsfarbe', 'lieblingsfarbe-binomial-mindestanzahl-mehrfachnennung', 'Lieblingsfarbe: Binomialverteilung, Mindestanzahl und Mehrfachnennungen',
        ['teil a', 'binomialverteilung', 'gegenwahrscheinlichkeit', 'diagramm'], grade=11, diff=2)
T.context = 'Personen werden nach ihrer Lieblingsfarbe gefragt.'
T.mc('a1', 'A5 5.5', 'Die Wahrscheinlichkeit, dass eine zufällig ausgewählte Person [[o.f1]] als Lieblingsfarbe nennt, beträgt [[o.p1]] %. Es werden [[o.n1]] zufällig ausgewählte Personen befragt. Wie groß ist die Wahrscheinlichkeit, dass genau [[o.k1]] von ihnen [[o.f1]] nennen?',
     'Binomialverteilung: $\\binom{n}{k} p^k (1 - p)^{n - k}$.', '[[o.a1A]]')
T.mc('b1', ['A5 5.5', 'A2 2.10'], 'Die Wahrscheinlichkeit, dass eine Person [[o.f2]] als Lieblingsfarbe nennt, beträgt [[o.p2]] %. Unter $n$ Befragten soll mit mindestens [[o.P]] % Wahrscheinlichkeit mindestens 1 Person [[o.f2]] nennen. Wie viele Personen müssen mindestens befragt werden?',
     '$1 - (1 - p)^n \\geq P$ nach $n$ auflösen und aufrunden.', '[[o.b1A]]')
T.mc('c1', 'A5 5.5', 'Die binomialverteilte Zufallsvariable $X$ beschreibt die Anzahl der Personen unter 10 Befragten, die Lila nennen. Es gilt $P(X = 0) \\approx [[o.q0]]$, $P(X = 1) \\approx [[o.q1]]$, $P(X = 3) \\approx [[o.q3]]$ und $P(X \\leq 3) \\approx [[o.q03]]$. Wie groß ist $P(X = 2)$?',
     '$P(X \\leq 3) = P(X = 0) + P(X = 1) + P(X = 2) + P(X = 3)$.', '[[o.c1A]]')
T.mc('d1', 'A5 5.1', 'In einer Schulumfrage nannten [[o.pcs]] der Befragten die Farben Blau, Rot, Grün, Schwarz bzw. Gelb als Lieblingsfarbe. Woran erkennt man, dass auch mehr als eine Lieblingsfarbe genannt werden durfte?',
     'Bei genau einer Nennung pro Person ergeben die Anteile zusammen höchstens 100 %.', '[[o.d1A]]')
V = []
for (f1, p1, n1, k1), (f2, p2, P), pl, pcs in grid([('Rosa', 13, 25, 3), ('Türkis', 8, 30, 2), ('Braun', 5, 40, 1), ('Weiß', 11, 20, 4), ('Violett', 16, 15, 3)], [('Orange', 7, 90), ('Grau', 4, 95), ('Gold', 3, 80), ('Silber', 9, 99), ('Beige', 6, 85)],
                                                  [0.1, 0.12, 0.08, 0.15, 0.05], [(40, 19, 18, 16, 11), (35, 22, 20, 15, 12), (38, 25, 17, 14, 10), (30, 28, 21, 13, 9)]):
    pa = bpmf(n1, p1 / 100, k1)
    q = 1 - p2 / 100
    nmin = math.ceil(math.log(1 - P / 100) / math.log(q))
    qs = [round(bpmf(10, pl, i), 2) for i in range(4)]
    q03 = round(sum(bpmf(10, pl, i) for i in range(4)), 2)
    q2 = round(q03 - qs[0] - qs[1] - qs[3], 2)
    tot = sum(pcs)
    o = dict(f1=f1, p1=p1, n1=n1, k1=k1, f2=f2, p2=p2, P=P, q0=dm(qs[0]), q1=dm(qs[1]), q3=dm(qs[3]), q03=dm(q03), pcs=', '.join(f'{x} %' for x in pcs[:-1]) + f' und {pcs[-1]} %')
    o.update(four('a1', f'$\\approx {r4(pa)}$', [f'$\\approx {r4(sum(bpmf(n1, p1 / 100, i) for i in range(k1 + 1)))}$', f'$\\approx {r4((p1 / 100) ** k1 * (1 - p1 / 100) ** (n1 - k1))}$', f'$\\approx {r4(bpmf(n1, 1 - p1 / 100, k1))}$' if bpmf(n1, 1 - p1 / 100, k1) > 5e-5 else f'$\\approx {r4(1 - pa)}$', f'$\\approx {r4(k1 / n1)}$']))
    o.update(four('b1', f'mindestens {nmin} Personen', [f'mindestens {math.ceil(math.log(P / 100) / math.log(1 - q)) if math.log(P / 100) / math.log(1 - q) >= 1 else 1} Personen' if False else f'mindestens {nmin - 1} Personen', f'mindestens {math.ceil(P / p2)} Personen', f'mindestens {math.ceil(math.log(1 - P / 100) / math.log(q) / 2)} Personen', f'mindestens {math.ceil(100 / p2)} Personen']))
    o.update(four('c1', f'$P(X = 2) \\approx {dm(q2)}$', [f'$P(X = 2) \\approx {dm(round(1 - q03, 2))}$', f'$P(X = 2) \\approx {dm(round(q03 - qs[0] - qs[1], 2))}$', f'$P(X = 2) \\approx {dm(round((qs[1] + qs[3]) / 2, 2))}$', f'$P(X = 2) \\approx {dm(round(q03 - qs[3], 2))}$']))
    o.update(four('d1', f'Die Prozentwerte ergeben zusammen {tot} %, also mehr als 100 %.', [f'Die Prozentwerte ergeben zusammen {tot} %, also weniger als 100 %, daher fehlen Nennungen.', f'Blau wurde von {pcs[0]} % genannt, das ist mehr als die Hälfte.' if pcs[0] > 50 else f'Der größte Anteil ({pcs[0]} %) ist größer als die Summe der beiden kleinsten.',
                                                                                         'Die Balken sind nach Größe geordnet.', f'Es wurden genau 5 Farben genannt, daher muss jede Person 5 Farben genannt haben.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Eiffelturm (2020-PT1)
T = Alt('bhs-2020-PT1-A-eiffelturm', 'eiffelturm-gleitkomma-quaderhoehe-lineares-modell-hoehenwinkel', 'Eiffelturm: Gleitkommadarstellung, Quaderhöhe, lineares Modell und Höhenwinkel',
        ['teil a', 'zehnerpotenzen', 'volumen', 'lineare-funktion', 'trigonometrie'], grade=10, diff=2)
T.context = 'Der Eiffelturm ist ein Wahrzeichen der Stadt Paris.'
T.mc('a1', ['A1 1.2', 'A2 2.5'], 'Eine Metallkonstruktion hat eine Masse von [[o.mt]] Tonnen und die Dichte [[o.rho]] kg/m³ ($m = \\varrho \\cdot V$). Sie wird eingeschmolzen und zu einem Quader mit quadratischer Grundfläche der Seitenlänge [[o.a]] m gegossen. Wie lautet die Masse in Gleitkommadarstellung, und wie hoch ist der Quader?',
     '1 t = $10^3$ kg; $V = \\frac{m}{\\varrho}$, Höhe $= \\frac{V}{a^2}$, dann in cm umrechnen.', '[[o.a1A]]')
T.mc('b1', 'A3 3.2', 'Im Jahr [[o.y0]] besuchten rund [[o.B0]] Personen den Eiffelturm, im Jahr [[o.y1]] rund [[o.B1]] Personen. Die Besucherzahl pro Jahr wird durch eine lineare Funktion $b$ beschrieben ($t = 0$ für [[o.y0]]). Welche Gleichung hat $b$?',
     'Steigung = Zunahme der Besucherzahl : Anzahl der Jahre; $b(0)$ ist der Wert von [[o.y0]].', '[[o.b1A]]')
T.mc('c1', 'A2 2.12', 'Von einem Punkt $P$ in der horizontalen Entfernung $d$ vom Fußpunkt sieht man den höchsten Punkt des $H$ Meter hohen Turms unter dem Höhenwinkel $\\alpha$ und die $h$ Meter hohe Spitze unter dem Sehwinkel $\\beta$ (die Spitze bildet den obersten Teil des Turms). [[o.q]]',
     'Der untere Endpunkt der Spitze liegt in der Höhe $H - h$ und wird unter dem Winkel $\\alpha - \\beta$ gesehen.', '[[o.c1A]]')
V = []
for (mt, rho, a), (y0, B0, y1, B1), qk in grid([(7300, 7800, 125), (10100, 7850, 90), (5400, 7900, 80), (8600, 7800, 110), (12500, 7870, 140)],
                                              [(1950, 1027000, 1980, 3594000), (1960, 1450000, 1990, 5700000), (1955, 1210000, 1975, 2950000), (1970, 2700000, 2000, 6300000), (1965, 1700000, 1985, 4300000)], ['Hh', 'd', 'h']):
    m = mt * 1000
    hcm = m / rho / a ** 2 * 100
    k = (B1 - B0) / (y1 - y0)
    o = dict(mt=et(mt, 0), rho=et(rho, 0), a=a, y0=y0, B0=et(B0, 0), y1=y1, B1=et(B1, 0))
    o.update(four('a1', f'${sci(m)}$ kg; Höhe rund {de(round(hcm, 1))} cm', [f'${sci(mt)}$ kg; Höhe rund {de(round(hcm, 1))} cm', f'${sci(m)}$ kg; Höhe rund {de(round(hcm / 100, 3))} cm', f'${sci(m)}$ kg; Höhe rund {de(round(m * rho / a ** 2 / 1e6, 1))} cm',
                                                                            f'${sci(m * 1000)}$ kg; Höhe rund {de(round(hcm * 1000, 1))} cm']))
    o.update(four('b1', f'$b(t) = {eu(k, 0)} \\cdot t + {eu(B0, 0)}$', [f'$b(t) = {eu(B1 - B0, 0)} \\cdot t + {eu(B0, 0)}$', f'$b(t) = {eu(k, 0)} \\cdot t + {eu(B1, 0)}$', f'$b(t) = {eu(B0, 0)} \\cdot t + {eu(k, 0)}$', f'$b(t) = {eu((B1 + B0) / (y1 - y0), 0)} \\cdot t + {eu(B0, 0)}$']))
    if qk == 'Hh':
        o['q'] = 'Welcher Ausdruck gibt $H - h$ an?'
        o.update(four('c1', '$H - h = d \\cdot \\tan(\\alpha - \\beta)$', ['$H - h = d \\cdot \\tan(\\alpha + \\beta)$', '$H - h = d \\cdot \\tan(\\beta)$', '$H - h = d \\cdot \\tan(\\alpha) - \\tan(\\beta)$', '$H - h = \\frac{d}{\\tan(\\alpha - \\beta)}$']))
    elif qk == 'd':
        o['q'] = 'Welcher Ausdruck gibt $d$ an?'
        o.update(four('c1', '$d = \\frac{H}{\\tan(\\alpha)}$', ['$d = H \\cdot \\tan(\\alpha)$', '$d = \\frac{H}{\\tan(\\beta)}$', '$d = \\frac{H - h}{\\tan(\\alpha)}$', '$d = \\frac{h}{\\tan(\\alpha - \\beta)}$']))
    else:
        o['q'] = 'Welcher Ausdruck gibt die Höhe $h$ der Spitze an?'
        o.update(four('c1', '$h = d \\cdot \\tan(\\alpha) - d \\cdot \\tan(\\alpha - \\beta)$', ['$h = d \\cdot \\tan(\\beta)$', '$h = d \\cdot \\tan(\\alpha) + d \\cdot \\tan(\\alpha - \\beta)$', '$h = d \\cdot \\tan(\\alpha - \\beta)$', '$h = d \\cdot \\tan(\\alpha + \\beta) - d \\cdot \\tan(\\alpha)$']))
    V.append(o)
T.write(V)
