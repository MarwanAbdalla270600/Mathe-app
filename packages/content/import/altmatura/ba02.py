"""Altmatura BHS – Teil A (alle Cluster) 2017: Medikamentenabbau, Rohmilchproduktion (PT1), Wellness, Wechselkurse,
Äpfel, Maibaum aufstellen, Buchsbäume (PT2), Bevölkerungsentwicklung (PT3).
Zeichen- und Grafikteile werden weggelassen oder durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, zq, Phi, r0, r1, r2, r3, r4

seed(40202)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def add(o, d):
    if d is None:
        return False
    o.update(d)
    return True


# ---------------------------------------------------------------- Medikamentenabbau (2017-PT1)
T = Alt('bhs-2017-PT1-A-medikamentenabbau', 'medikamentenabbau-tabelle-halbwertszeit-wiederverabreichung', 'Medikamentenabbau: Exponentialmodell, Halbwertszeit und Wiederverabreichung',
        ['teil a', 'exponentialfunktion', 'halbwertszeit', 'exponentialgleichung'], grade=10, diff=2)
T.context = 'Der Abbau von Medikamenten im Körper kann näherungsweise durch exponentielle Modelle beschrieben werden ($t$ in h, $N(t)$ in mg).'
T.mc('a1', 'A3 3.5', 'Von einem Medikament sind zu den Zeitpunkten $t = 0$, $t = 2$ und $t = 4$ noch [[o.n0]] mg, [[o.n2]] mg und [[o.n4]] mg im Körper vorhanden. Welche Exponentialfunktion beschreibt den Abbau, und wie viel ist bei $t = 3$ vorhanden?',
     'Gleiche Zeitschritte, gleicher Faktor: $\\frac{N(2)}{N(0)} = \\frac{N(4)}{N(2)} = a^2$.', '[[o.a1A]]')
T.mc('c1', 'A3 3.5', 'Ein Medikament hat im Körper die Halbwertszeit $T_{1/2}$. Welche Aussage ist richtig?',
     'Nach jeder Halbwertszeit halbiert sich die vorhandene Menge: nach $m$ Halbwertszeiten ist noch $(\\frac{1}{2})^m$ vorhanden.', '[[o.c1A]]')
T.mc('d1', ['A3 3.5', 'A2 2.10'], 'Der Abbau eines anderen Medikaments wird durch $N(t) = [[o.N0]] \\cdot e^{-[[o.k]] \\cdot t}$ beschrieben. Das Medikament muss wieder verabreicht werden, sobald nur noch [[o.p]] % der Ausgangsmenge im Körper vorhanden sind. Wann ist das?',
     '$e^{-k t} = \\frac{p}{100}$ nach $t$ auflösen: $t = \\frac{\\ln(p/100)}{-k}$.', '[[o.d1A]]')
V = []
for (n0, q2), m, (N0, k, p) in grid([(100, 0.6), (80, 0.5), (200, 0.64), (150, 0.8), (120, 0.7), (250, 0.36)], [2, 3, 4, 5],
                                    [(200, 0.3, 15), (150, 0.25, 20), (300, 0.4, 10), (100, 0.2, 25), (250, 0.35, 12)]):
    a = math.sqrt(q2)
    o = dict(n0=n0, n2=de(round(n0 * q2, 2)), n4=de(round(n0 * q2 ** 2, 2)), N0=N0, k=dm(k), p=p)
    add(o, four('a1', f'$N(t) = {n0} \\cdot {r4(a)}^t$; $N(3) \\approx {r1(n0 * a ** 3)}$ mg', [
        f'$N(t) = {n0} \\cdot {r4(q2)}^t$; $N(3) \\approx {r1(n0 * q2 ** 3)}$ mg', f'$N(t) = {n0} \\cdot {r4(a)}^t$; $N(3) \\approx {r1((n0 * q2 + n0 * q2 ** 2) / 2)}$ mg',
        f'$N(t) = {n0} \\cdot {r4(1 - a)}^t$; $N(3) \\approx {r1(n0 * (1 - a) ** 3)}$ mg', f'$N(t) = {n0} - {r2(n0 * (1 - q2) / 2)} \\cdot t$; $N(3) \\approx {r1(n0 - 1.5 * n0 * (1 - q2))}$ mg']))
    f = 2 ** m
    add(o, four('c1', f'Nach einer Zeitdauer von ${m} \\cdot T_{{1/2}}$ ist $\\frac{{1}}{{{f}}}$ der Ausgangsmenge vorhanden.', [
        f'Nach einer Zeitdauer von ${m} \\cdot T_{{1/2}}$ ist $\\frac{{1}}{{{f}}}$ der Ausgangsmenge abgebaut.', f'Nach einer Zeitdauer von ${m} \\cdot T_{{1/2}}$ ist $\\frac{{1}}{{{2 * m + (1 if 2 * m == f else 0)}}}$ der Ausgangsmenge vorhanden.',
        f'Nach einer Zeitdauer von ${m} \\cdot T_{{1/2}}$ sind ${dm(round(100 / f, 2))}\\,\\%$ der Ausgangsmenge abgebaut.', f'Nach einer Zeitdauer von ${m} \\cdot T_{{1/2}}$ sind ${dm(round(100 - 50 / m, 2)) if m > 2 else 50}\\,\\%$ der Ausgangsmenge vorhanden.']))
    add(o, four('d1', f'nach rund {de(round(math.log(p / 100) / -k, 2))} h', [f'nach rund {de(round(-math.log(1 - p / 100) / k, 2))} h', f'nach rund {de(round((1 - p / 100) / k, 2))} h',
                                                                         f'nach rund {de(round(math.log(N0 * p / 100) / k, 2))} h', f'nach rund {de(round(math.log(100 / p) * k, 2))} h']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Rohmilchproduktion (2017-PT1)
T = Alt('bhs-2017-PT1-A-rohmilchproduktion', 'rohmilchproduktion-lineares-modell-prozent-keime', 'Rohmilchproduktion: lineares Modell, Prozentvergleich und Keimwachstum',
        ['teil a', 'lineare-funktion', 'prozent', 'exponentielles-wachstum'], grade=10, diff=1)
T.context = 'Österreichische Milchbäuerinnen und Milchbauern liefern Rohmilch an Molkereien.'
T.mc('a1', 'A3 3.2', 'Im Jahr [[o.y0]] betrug die Rohmilchproduktion in Österreich [[o.m0]] Millionen Tonnen, im Jahr [[o.y1]] [[o.m1]] Millionen Tonnen. Die jährliche absolute Zunahme wird als konstant angenommen ($t = 0$ für [[o.y0]]). Welche Funktion $f$ beschreibt die Produktion, und welcher Wert ergibt sich für [[o.Y]]?',
     'Steigung = Zunahme : Anzahl der Jahre; dann $f(t)$ für $t = [[o.Y]] - [[o.y0]]$ berechnen.', '[[o.a1A]]')
T.mc('b1', 'A1 1.5', 'Die durchschnittliche Jahresmilchleistung pro Kuh betrug in [[o.c1]] [[o.A]] kg und in [[o.c2]] [[o.B]] kg. Um wie viel Prozent war sie in [[o.c1]] höher als in [[o.c2]]?',
     'Prozentuelle Differenz bezogen auf den Vergleichswert: $\\frac{A - B}{B} \\cdot 100\\,\\%$.', '[[o.b1A]]')
T.mc('c1', 'A3 3.6', 'Rohmilch enthält unmittelbar nach dem Melken durchschnittlich [[o.K]] Keime pro ml. Ein Modell geht davon aus, dass sich die Anzahl der Keime alle [[o.d]] Minuten verdoppelt. Warum entspricht $N(t) = [[o.Km]] + [[o.c]] \\cdot t$ ($t$ in min) nicht diesem Modell?',
     'Verdopplung in gleichen Zeitabständen bedeutet einen konstanten Wachstumsfaktor, also ein exponentielles Modell.', '[[o.c1A]]')
V = []
for (y0, m0, y1, m1, Y), (c1, A, c2, B), (K, d, c) in grid([(1995, 2.948, 2013, 3.393, 2017), (2000, 3.233, 2014, 3.494, 2020), (1998, 3.105, 2012, 3.382, 2018), (2005, 3.140, 2015, 3.539, 2022), (2002, 3.180, 2016, 3.596, 2019)],
                                                         [('Dänemark', 8701, 'Rumänien', 3429), ('Tschechien', 7705, 'Italien', 5650), ('Deutschland', 7280, 'Österreich', 6418), ('Ungarn', 7184, 'Rumänien', 3429), ('Dänemark', 8701, 'Slowakei', 6501)],
                                                         [('20.000', 25, 800), ('15.000', 30, 500), ('25.000', 20, 1250), ('10.000', 40, 250)]):
    k = (m1 - m0) / (y1 - y0)
    o = dict(y0=y0, m0=de(m0), y1=y1, m1=de(m1), Y=Y, c1=c1, A=et(A, 0), c2={'Slowakei': 'der Slowakei'}.get(c2, c2), B=et(B, 0), K=K, Km=K.replace('.', '\\,'), d=d, c=c)
    add(o, four('a1', f'$f(t) = {r4(k)} \\cdot t + {dm(m0)}$; rund {de(round(m0 + k * (Y - y0), 3))} Mio. t', [
        f'$f(t) = {r4(k)} \\cdot t + {dm(m0)}$; rund {de(round(m1 + k * (Y - y0), 3))} Mio. t', f'$f(t) = {r4(m1 - m0)} \\cdot t + {dm(m0)}$; rund {de(round(m0 + (m1 - m0) * (Y - y0), 3))} Mio. t',
        f'$f(t) = {dm(m0)} \\cdot {r4((m1 / m0) ** (1 / (y1 - y0)))}^t$; rund {de(round(m0 * (m1 / m0) ** ((Y - y0) / (y1 - y0)), 3))} Mio. t',
        f'$f(t) = {r4(k)} \\cdot t + {dm(m0)}$; rund {de(round(m0 + k * (Y - y1), 3))} Mio. t']))
    add(o, four('b1', f'um rund {de(round((A - B) / B * 100, 1))} %', [f'um rund {de(round((A - B) / A * 100, 1))} %', f'um rund {de(round(A / B * 100, 1))} %', f'um rund {de(round(B / A * 100, 1))} %', f'um rund {de(round((A - B) / 100, 1))} %']))
    add(o, four('c1', f'$N$ nimmt pro Minute um den konstanten Wert {c} zu (lineares Wachstum); eine Verdopplung alle {d} Minuten erfordert aber einen konstanten Faktor (exponentielles Wachstum).', [
        f'$N$ verdoppelt sich alle {d} Minuten, aber der Startwert {K} ist falsch.', f'$N$ nimmt pro Minute um {c} % zu; für eine Verdopplung alle {d} Minuten müsste die Zunahme {de(round(100 / d, 2))} % betragen.',
        f'$N$ ist eine Exponentialfunktion mit falschem Wachstumsfaktor {c}.', f'$N$ nimmt ab, da die Steigung kleiner als der Startwert ist.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wellness (2017-PT2)
T = Alt('bhs-2017-PT2-A-wellness', 'wellness-sanduhr-fliesen-umsatzsteuer-rabatt', 'Wellness: Sanduhr und Fliesenkosten mit Umsatzsteuer und Rabatt',
        ['teil a', 'lineare-funktion', 'prozent', 'umsatzsteuer'], grade=9, diff=1)
T.context = 'In einer Wellnessanlage werden Saunen betrieben und eine neue Terrasse gebaut.'
T.mc('a1', 'A3 3.2', 'Der Sand in einer Sauna-Sanduhr benötigt [[o.D]] Minuten, bis er vollständig von oben nach unten durchgerieselt ist. Pro Minute rieseln [[o.g]] Gramm Sand. Zu Beginn ($t = 0$) befindet sich der gesamte Sand oben. Welche Funktion gibt die Sandmenge $S(t)$ im oberen Teil in Gramm an ($t$ in min)?',
     'Gesamtmenge = Dauer · Rieselmenge pro Minute; die Menge oben nimmt linear ab.', '[[o.a1A]]')
T.mc('b1', 'A1 1.5', 'Für die Terrasse werden [[o.F]] m² Sandsteinfliesen eingekauft. Sie kosten netto (ohne 20 % Umsatzsteuer) € [[o.P]] pro m². Wie hoch sind die Gesamtkosten inklusive Umsatzsteuer, wenn ein Preisnachlass von [[o.r]] % gewährt wird?',
     'Nettobetrag · 1,2 (Umsatzsteuer) · $(1 - \\frac{r}{100})$ (Rabatt); die Reihenfolge der Faktoren ist egal.', '[[o.b1A]]')
V = []
for (D, g), (F, P), r in grid([(15, 4), (10, 6), (12, 5), (20, 3), (8, 7)], [(90, 56), (75, 48), (120, 42), (60, 65), (100, 39)], [3, 5, 2, 4]):
    G = D * g
    net = F * P
    o = dict(D=D, g=g, F=F, P=P, r=r)
    add(o, four('a1', f'$S(t) = {G} - {g} \\cdot t$', [f'$S(t) = {g} \\cdot t$', f'$S(t) = {D} - {g} \\cdot t$', f'$S(t) = {G} - {D} \\cdot t$', f'$S(t) = {G} + {g} \\cdot t$']))
    add(o, four('b1', f'€ ${eu(net * 1.2 * (1 - r / 100))}$', [f'€ ${eu(net * (1.2 - r / 100))}$', f'€ ${eu(net * 1.2)}$', f'€ ${eu(net * (1 - r / 100) / 1.2)}$', f'€ ${eu(net * 0.8 * (1 - r / 100))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wechselkurse (2017-PT2)
T = Alt('bhs-2017-PT2-A-wechselkurse', 'wechselkurse-gebuehr-vergleich-achsenskalierung', 'Wechselkurse: Wechselgebühr, Kostenvergleich und irreführende Diagramme',
        ['teil a', 'formel', 'lineare-funktion', 'ungleichung', 'diagramm'], grade=9, diff=1)
T.context = 'Für einen Urlaub außerhalb der Eurozone muss Geld in die entsprechende Landeswährung gewechselt werden.'
T.mc('a1', 'A2 2.6', 'Vom zu wechselnden Betrag $B$ in Euro wird eine fixe Gebühr $G$ in Euro abgezogen, der Rest wird mit dem Wechselkurs $w$ multipliziert. Man erhält den Betrag $F$ in der Fremdwährung. Welche Formel gilt, und wie viel erhält man für $B = [[o.B]]$, $G = [[o.G]]$ und $w = [[o.w]]$?',
     'Zuerst die Gebühr abziehen, dann den Rest mit dem Kurs multiplizieren: Klammer setzen!', '[[o.a1A]]')
T.mc('b1', ['A3 3.8', 'A2 2.4'], 'Zur Umrechnung eines Fremdwährungsbetrags $F$ in Euro stehen zwei Möglichkeiten zur Verfügung: $E_A(F) = [[o.a1]] \\cdot F + [[o.b1]]$ und $E_B(F) = [[o.a2]] \\cdot F + [[o.b2]]$. Für welche Beträge ist Möglichkeit A für die Urlauberin günstiger?',
     'Günstiger heißt: weniger Euro. Ungleichung $E_A(F) < E_B(F)$ nach $F$ lösen.', '[[o.b1A]]')
T.mc('c1', 'A5 5.1', 'In einem Säulendiagramm der Monatsmittel eines Wechselkurses beginnt die senkrechte Achse bei [[o.s]]. Das Monatsmittel im [[o.m1]] beträgt [[o.v1]], jenes im [[o.m2]] [[o.v2]]. Jemand behauptet, das Monatsmittel im [[o.m2]] sei etwa doppelt so groß wie im [[o.m1]], weil die Säule doppelt so hoch ist. Was ist richtig?',
     'Säulenhöhen sind nur dann proportional zu den Werten, wenn die Achse bei 0 beginnt.', '[[o.c1A]]')
V = []
for (B, G, w), (a1, b1, a2, b2), (s, v1, v2, m1, m2) in grid([(500, 5, 7.46), (800, 8, 1.09), (300, 4.5, 26.3), (1200, 10, 4.32), (650, 6, 10.58)],
                                                           [(0.134, 3.83, 0.135, 2.02), (0.091, 4.5, 0.093, 1.8), (0.25, 2.9, 0.253, 1.5), (0.038, 3.2, 0.0385, 1.1), (0.106, 5, 0.108, 2.6)],
                                                           [(7.56, 7.58, 7.6, 'September', 'Oktober'), (1.08, 1.1, 1.12, 'März', 'April'), (26.2, 26.25, 26.3, 'Mai', 'Juni'), (4.3, 4.31, 4.32, 'Jänner', 'Februar'), (10.5, 10.55, 10.6, 'Juli', 'August')]):
    th = (b1 - b2) / (a2 - a1)
    o = dict(B=B, G=dm(G), w=dm(w), a1=dm(a1), b1=dm(b1), a2=dm(a2), b2=dm(b2), s=f'{s:.2f}'.replace('.', ','), v1=f'{v1:.2f}'.replace('.', ','), v2=f'{v2:.2f}'.replace('.', ','), m1=m1, m2=m2)
    add(o, four('a1', f'$F = (B - G) \\cdot w$; $F \\approx {r2((B - G) * w)}$', [f'$F = B \\cdot w - G$; $F \\approx {r2(B * w - G)}$', f'$F = \\frac{{B - G}}{{w}}$; $F \\approx {r2((B - G) / w)}$', f'$F = B - G \\cdot w$; $F \\approx {r2(B - G * w)}$', f'$F = (B + G) \\cdot w$; $F \\approx {r2((B + G) * w)}$']))
    add(o, four('b1', f'für $F > {r1(th)}$', [f'für $F < {r1(th)}$', f'für $F > {r1((b1 + b2) / (a2 - a1))}$', f'für $F > {r1((b1 - b2) / (a2 + a1))}$', f'für $F < {r1((b1 - b2) * (a2 - a1) * 1e4)}$']))
    pc = (v2 / v1 - 1) * 100
    add(o, four('c1', f'Die Behauptung ist falsch: Die Achse beginnt bei {de(s)} und nicht bei 0. Tatsächlich ist der Wert im {m2} nur um rund {de(round(pc, 2))} % größer.', [
        f'Die Behauptung ist richtig: Der Wert im {m2} ist um rund 100 % größer.', f'Die Behauptung ist falsch: Die Achse beginnt bei {de(s)} und nicht bei 0. Tatsächlich ist der Wert im {m2} um rund {de(round((v2 - s) / (v1 - s) * 100 - 100, 2))} % größer.',
        f'Die Behauptung ist falsch: Der Wert im {m2} ist um rund {de(round(pc * 10, 2))} % größer.', f'Die Behauptung ist falsch: Der Wert im {m2} ist um rund {de(round(100 - pc, 2))} % kleiner.']))
    V.append(o)
T.write(V)


def bincdf(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


# ---------------------------------------------------------------- Äpfel (2017-PT2)
T = Alt('bhs-2017-PT2-A-äpfel', 'aepfel-ausreisser-normalverteilung-binomial', 'Äpfel: Ausreißer im Boxplot, Normalverteilung und wurmstichige Äpfel',
        ['teil a', 'boxplot', 'normalverteilung', 'binomialverteilung'], grade=12, diff=2)
T.context = 'Äpfel werden in Großlieferungen gewogen und kontrolliert.'
T.mc('a1', 'A5 5.2', 'Im Boxplot der Masse der Äpfel einer Lieferung liegt das 1. Quartil bei [[o.q1]] g, der Median bei [[o.me]] g und das 3. Quartil bei [[o.q3]] g. Ein Wert gilt als „Ausreißer nach oben“, wenn er weiter als das 1,5-Fache des Interquartilsabstands rechts vom 3. Quartil liegt. Ab welcher Masse ist ein Apfel ein Ausreißer nach oben?',
     'Interquartilsabstand $= q_3 - q_1$; Grenze $= q_3 + 1{,}5 \\cdot (q_3 - q_1)$.', '[[o.a1A]]')
T.mc('b1', 'A5 5.6', 'Die Masse von Äpfeln einer Sorte ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.sg]]$ g. In welchem um $\\mu$ symmetrischen Intervall liegt die Masse eines zufällig ausgewählten Apfels mit [[o.P]] % Wahrscheinlichkeit?',
     'Für die Wahrscheinlichkeit $P$ gilt $[\\mu - z \\cdot \\sigma; \\mu + z \\cdot \\sigma]$ mit $\\Phi(z) = \\frac{1 + P}{2}$.', '[[o.b1A]]')
T.mc('d1', 'A5 5.5', 'Erfahrungsgemäß ist $\\frac{1}{[[o.q]]}$ aller Äpfel einer Lieferung wurmstichig. Wie groß ist die Wahrscheinlichkeit, dass in einer Zufallsstichprobe von [[o.n]] Äpfeln höchstens [[o.k]] wurmstichig sind?',
     'Binomialverteilung mit $n = [[o.n]]$ und $p = \\frac{1}{[[o.q]]}$: $P(X \\leq [[o.k]])$ mit Technologie.', '[[o.d1A]]')
V = []
for (q1, me, q3), (mu, sg, P), (q, n, k) in grid([(195, 205, 220), (180, 192, 210), (200, 212, 225), (170, 185, 196), (205, 215, 232)], [(200, 50, 90), (180, 25, 95), (220, 30, 80), (190, 20, 90), (210, 40, 95)],
                                                [(30, 200, 5), (25, 150, 4), (40, 300, 6), (20, 100, 3), (50, 400, 10)]):
    iqr = q3 - q1
    z = zq((1 + P / 100) / 2)
    o = dict(q1=q1, me=me, q3=q3, mu=mu, sg=sg, P=P, q=q, n=n, k=k)
    add(o, four('a1', f'ab {de(q3 + 1.5 * iqr)} g', [f'ab {de(me + 1.5 * iqr)} g', f'ab {de(q3 + iqr)} g', f'ab {de(q3 + 1.5 * (q3 - me))} g', f'ab {de(1.5 * q3)} g']))
    zw = {80: zq(0.8), 90: zq(0.9), 95: zq(0.95)}[P]
    add(o, four('b1', f'$[{r1(mu - z * sg)}; {r1(mu + z * sg)}]$', [f'$[{r1(mu - zw * sg)}; {r1(mu + zw * sg)}]$', f'$[{r1(mu - P / 100 * sg)}; {r1(mu + P / 100 * sg)}]$', f'$[{r1(mu - 2 * z * sg)}; {r1(mu + 2 * z * sg)}]$', f'$[{r1(mu - sg)}; {r1(mu + sg)}]$']))
    p = 1 / q
    add(o, four('d1', f'$\\approx {r4(bincdf(n, p, k))}$', [f'$\\approx {r4(bincdf(n, p, k - 1))}$', f'$\\approx {r4(math.comb(n, k) * p ** k * (1 - p) ** (n - k))}$', f'$\\approx {r4(1 - bincdf(n, p, k))}$', f'$\\approx {r4(1 - bincdf(n, p, k - 1))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Maibaum aufstellen (2017-PT2)
T = Alt('bhs-2017-PT2-A-maibaum aufstellen', 'maibaum-hoehenwinkel-schatten-verdopplung', 'Maibaum: Höhenwinkel aus Schatten und Entfernung',
        ['teil a', 'trigonometrie', 'hoehenwinkel', 'tangens'], grade=10, diff=2)
T.context = 'Ein Maibaum steht senkrecht auf einem horizontalen Gelände.'
T.mc('a1', 'A2 2.12', 'Der Maibaum wirft einen [[o.L]] m langen Schatten. [[o.who]] ([[o.h]] m groß) stellt sich [[o.d]] m vom Maibaum entfernt so hin, dass der eigene Schatten an derselben Stelle endet wie jener des Maibaums. Wie groß ist der Höhenwinkel $\\alpha$ der Sonne?',
     'Der Schatten der Person ist $L - d$ lang; im rechtwinkeligen Dreieck gilt $\\tan(\\alpha) = \\frac{h}{L - d}$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'In [[o.D]] m horizontaler Entfernung vom Maibaum misst man den Höhenwinkel $\\beta = [[o.b]]°$ zur Spitze. Halbiert man die Entfernung, so verdoppelt sich der Höhenwinkel, wird behauptet. Was ist richtig?',
     'Höhe $H = D \\cdot \\tan(\\beta)$; neuer Winkel aus $\\tan(\\beta_2) = \\frac{H}{D/2}$.', '[[o.b1A]]')
V = []
for (L, h, d, who), (D, b) in grid([(10, 1.76, 8.5, 'Hans'), (12, 1.82, 10, 'Lukas'), (15, 1.68, 13, 'Anna'), (9, 1.6, 7.4, 'Mia'), (14, 1.9, 11.5, 'Jakob')], [(50, 26.6), (40, 30), (60, 20), (30, 35), (45, 25)]):
    al = math.degrees(math.atan(h / (L - d)))
    H = D * math.tan(math.radians(b))
    b2 = math.degrees(math.atan(2 * H / D))
    o = dict(L=de(L), h=de(h), d=de(d), who=who, D=D, b=de(b))
    add(o, four('a1', f'$\\alpha \\approx {r2(al)}°$', [f'$\\alpha \\approx {r2(math.degrees(math.atan(h / L)))}°$', f'$\\alpha \\approx {r2(math.degrees(math.atan(h / d)))}°$', f'$\\alpha \\approx {r2(math.degrees(math.atan((L - d) / h)))}°$', f'$\\alpha \\approx {r2(math.degrees(math.asin(h / L)))}°$']))
    add(o, four('b1', f'Die Behauptung ist falsch: Der neue Höhenwinkel beträgt rund ${r1(b2)}°$, nicht ${dm(2 * b)}°$.', [
        f'Die Behauptung ist richtig: Der neue Höhenwinkel beträgt ${dm(2 * b)}°$.', f'Die Behauptung ist falsch: Der neue Höhenwinkel beträgt rund ${r1(math.degrees(math.atan(H / (2 * D))))}°$, nicht ${dm(2 * b)}°$.',
        f'Die Behauptung ist falsch: Der Höhenwinkel bleibt gleich ${dm(b)}°$, da die Höhe gleich bleibt.', f'Die Behauptung ist falsch: Der neue Höhenwinkel beträgt rund ${r1(math.degrees(math.atan(4 * H / D)))}°$, nicht ${dm(2 * b)}°$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Buchsbäume (2017-PT2)
T = Alt('bhs-2017-PT2-A-buchsbäume', 'buchsbaeume-lineares-wachstum-wendestelle-zunahme', 'Buchsbäume: lineares Wachstum, stärkstes Wachstum und Höhenzunahme',
        ['teil a', 'lineare-funktion', 'polynomfunktion', 'wendestelle', 'interpretation'], grade=11, diff=2)
T.context = 'Buchsbäume werden in verschiedenen Sorten mit unterschiedlichem Höhenwachstum angeboten ($t$ in Jahren nach der Auspflanzung, Höhe in cm).'
T.mc('a1', 'A3 3.2', 'Ein Buchsbaum der Sorte A wuchs in den ersten 10 Jahren jeweils [[o.c]] cm pro Jahr. [[o.T]] Jahre nach der Auspflanzung war er [[o.hT]] cm hoch. Die Höhe wird durch eine lineare Funktion $f$ beschrieben. Welche Werte haben $f(0)$ und $f(10)$?',
     'Steigung $[[o.c]]$; von $t = [[o.T]]$ aus zurück- bzw. vorrechnen.', '[[o.a1A]]')
T.mc('b1', 'A4 4.4', 'Die Höhe eines Buchsbaums der Sorte B wird durch $g(t) = -[[o.a]] \\cdot t^3 + [[o.b]] \\cdot t^2 + [[o.cc]] \\cdot t + 40$ mit $0 \\leq t \\leq 12$ beschrieben. Zu welchem Zeitpunkt ist das Höhenwachstum am stärksten?',
     'Stärkstes Wachstum: Maximum von $g\'$, also Nullstelle von $g\'\'$ (Wendestelle).', '[[o.b1A]]')
T.mc('b2', 'A4 4.2', 'Was wird mit dem Ausdruck $g([[o.m]]) - g(0)$ im Sachzusammenhang berechnet (Funktion $g$ wie oben)?',
     'Differenz zweier Höhen: Zunahme im betrachteten Zeitraum.', '[[o.b2A]]')
V = []
for (c, T_, hT), (a, b, cc), m in grid([(3, 4, 42), (4, 3, 35), (2, 5, 28), (5, 2, 30), (3, 6, 50)], [(0.053, 0.98, 0.872), (0.05, 0.9, 1.2), (0.06, 1.08, 0.5), (0.04, 0.72, 1.0), (0.07, 1.47, 0.6)], [5, 3, 4, 6]):
    f0 = hT - c * T_
    tw = b / (3 * a)
    ext = (2 * b + math.sqrt(4 * b * b + 12 * a * cc)) / (6 * a)
    g = lambda t: -a * t ** 3 + b * t * t + cc * t + 40
    dg = g(m) - g(0)
    o = dict(c=c, T=T_, hT=hT, a=dm(a), b=dm(b), cc=dm(cc), m=m)
    add(o, four('a1', f'$f(0) = {f0}$, $f(10) = {f0 + 10 * c}$', [f'$f(0) = {hT}$, $f(10) = {hT + 10 * c}$', f'$f(0) = {f0}$, $f(10) = {hT + 10 * c}$', f'$f(0) = {hT - T_}$, $f(10) = {hT - T_ + 10 * c}$', f'$f(0) = 0$, $f(10) = {10 * c}$']))
    e2 = ext if ext <= 12 else (tw + 12) / 2
    add(o, four('b1', f'bei $t \\approx {r2(tw)}$ Jahren', [f'bei $t \\approx {r2(e2)}$ Jahren', 'bei $t = 12$ Jahren', f'bei $t \\approx {r2(tw / 2)}$ Jahren', 'bei $t = 0$ Jahren']))
    add(o, four('b2', f'die Höhenzunahme in den ersten {m} Jahren nach der Auspflanzung (rund {de(round(dg, 1))} cm)', [
        f'die mittlere jährliche Höhenzunahme in den ersten {m} Jahren (rund {de(round(dg, 1))} cm pro Jahr)', f'die Höhe {m} Jahre nach der Auspflanzung (rund {de(round(dg, 1))} cm)',
        f'die Höhenzunahme im {m}. Jahr nach der Auspflanzung (rund {de(round(dg, 1))} cm)', f'die momentane Wachstumsgeschwindigkeit {m} Jahre nach der Auspflanzung (rund {de(round(dg, 1))} cm pro Jahr)']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bevölkerungsentwicklung (2017-PT3)
T = Alt('bhs-2017-PT3-A-bevölkerungsentwicklung', 'bevoelkerungsentwicklung-linear-exponentiell-prognose', 'Bevölkerungsentwicklung: lineares und exponentielles Abnahmemodell',
        ['teil a', 'lineare-funktion', 'exponentialfunktion', 'prognose'], grade=10, diff=2)
T.context = 'In manchen Gemeinden Österreichs nimmt die Bevölkerungszahl ab. Zur Beschreibung können verschiedene Modelle verwendet werden ($t$ in Jahren).'
T.mc('a1', 'A3 3.2', 'Zu Beginn des Jahres [[o.y0]] lebten in einer Gemeinde [[o.N0]] Menschen, zu Beginn des Jahres [[o.y1]] waren es [[o.N1]]. Die Entwicklung wird durch eine lineare Funktion $N_1$ beschrieben ($t = 0$ für [[o.y0]]). Welche Gleichung hat $N_1$, und was bedeutet ihre Steigung?',
     'Steigung = Änderung der Bevölkerungszahl : Anzahl der Jahre; sie gibt die Änderung pro Jahr an.', '[[o.a1A]]')
T.mc('c1', 'A3 3.5', 'Zu Beginn des Jahres [[o.Y0]] lebten in der Gemeinde [[o.A]] Menschen, zu Beginn des Jahres [[o.Y1]] [[o.B]]. Die Entwicklung wird durch eine Exponentialfunktion $N_3$ beschrieben ($t = 0$ für [[o.Y0]]). Welche Gleichung hat $N_3$, und welche Bevölkerungszahl ist demnach zu Beginn des Jahres [[o.Yp]] zu erwarten?',
     '$N_3(t) = N_3(0) \\cdot a^t$ mit $a = (\\frac{N_3(t_1)}{N_3(0)})^{1/t_1}$; dann $t = [[o.Yp]] - [[o.Y0]]$ einsetzen.', '[[o.c1A]]')
V = []
for (y0, N0, y1, N1), (Y0, A, Y1, B, Yp) in grid([(1992, 7965, 2014, 4524), (1990, 6120, 2015, 4380), (1995, 12480, 2016, 9870), (1988, 3410, 2012, 2575), (2000, 8930, 2020, 7210)],
                                                 [(1981, 10068, 2014, 4524, 2030), (1985, 8240, 2015, 5610, 2035), (1980, 15300, 2010, 11200, 2030), (1991, 4720, 2016, 3480, 2032), (1975, 9900, 2005, 6100, 2025)]):
    k = (N1 - N0) / (y1 - y0)
    a = (B / A) ** (1 / (Y1 - Y0))
    o = dict(y0=y0, N0=et(N0, 0), y1=y1, N1=et(N1, 0), Y0=Y0, A=et(A, 0), Y1=Y1, B=et(B, 0), Yp=Yp)
    add(o, four('a1', f'$N_1(t) = {r1(k)} \\cdot t + {eu(N0, 0)}$; die Bevölkerungszahl nimmt pro Jahr um rund {de(round(-k, 1))} Personen ab.', [
        f'$N_1(t) = {r1(k)} \\cdot t + {eu(N0, 0)}$; die Bevölkerungszahl nimmt pro Jahr um rund {de(round(-k, 1))} % ab.', f'$N_1(t) = {r1(k)} \\cdot t + {eu(N1, 0)}$; die Bevölkerungszahl nimmt pro Jahr um rund {de(round(-k, 1))} Personen ab.',
        f'$N_1(t) = {eu(N1 - N0, 0)} \\cdot t + {eu(N0, 0)}$; die Bevölkerungszahl nimmt insgesamt um {et(N0 - N1, 0)} Personen ab.', f'$N_1(t) = {r1(k)} \\cdot t + {eu(N0, 0)}$; nach rund {de(round(-k, 1))} Jahren hat die Gemeinde keine Einwohner mehr.']))
    add(o, four('c1', f'$N_3(t) = {eu(A, 0)} \\cdot {r4(a)}^t$; rund {et(round(A * a ** (Yp - Y0)), 0)} Menschen', [
        f'$N_3(t) = {eu(A, 0)} \\cdot {r4(a)}^t$; rund {et(round(A * a ** (Yp - Y1)), 0)} Menschen', f'$N_3(t) = {eu(A, 0)} \\cdot {r4(B / A / (Y1 - Y0) + 1 - 1 / (Y1 - Y0))}^t$; rund {et(round(A * (B / A / (Y1 - Y0) + 1 - 1 / (Y1 - Y0)) ** (Yp - Y0)), 0)} Menschen',
        f'$N_3(t) = {eu(A, 0)} - {r1((A - B) / (Y1 - Y0))} \\cdot t$; rund {et(round(A - (A - B) / (Y1 - Y0) * (Yp - Y0)), 0)} Menschen', f'$N_3(t) = {eu(A, 0)} \\cdot {r4((B / A) ** (1 / (Yp - Y0)))}^t$; rund {et(round(B), 0)} Menschen']))
    V.append(o)
T.write(V)
