"""Mathago BHS Teil A – restliche Einträge: A_171, A_128, A_254, A_104, A_098, A_152, A_138, A_205, A_148, A_111,
A_112, A_204, A_102, A_125, A_191."""
import sys, pathlib, math, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

LN = math.log
DEG = math.degrees


def deg(x, d=2):
    return f'$\\approx {r(x, d)}^\\circ$'


# ---------------------------------------------------------------- Betonschutzwand d)
G = Gen('Gleichungssysteme', fmt='BHS_TEIL_A', grade=9, seed=11501)
V = []
for a, b, (n1, m1, n2) in G.grid([2.5, 3, 4, 2, 3.5], [3.5, 2.8, 1.5, 4.5, 2.4], [(14, 10, 7), (10, 6, 4), (8, 12, 14), (12, 5, 6), (6, 9, 15)], n=125):
    if a == b:
        continue
    L = n1 * a + m1 * b
    m2 = (L - n2 * a) / b
    if m2 <= 0 or abs(m2 - round(m2)) > 1e-9:
        continue
    m2 = int(round(m2))
    g1 = [f'${n1}a + {m1}b = {dm(L)}$ und ${n2}a + {m2}b = {dm(L)}$', f'${n1}a + {n2}b = {dm(L)}$ und ${m1}a + {m2}b = {dm(L)}$',
          f'${n1}a + {m1}b = {dm(L)}$ und ${n2}a + {m2}b = {dm(2 * L)}$']
    g2 = [f'$a = {dm(a)}$ m und $b = {dm(b)}$ m', f'$a = {dm(b)}$ m und $b = {dm(a)}$ m', f'$a = {r(L / (n1 + m1), 2)}$ m und $b = {r(L / (n2 + m2), 2)}$ m']
    addgap(V, g1, g2, n1=n1, m1=m1, n2=n2, m2=m2, L=dm(L))
G.gap('betonschutzwand-gleichungssystem', 'A_171', 'Betonschutzwand', 1, 3, ['gleichungssystem', 'lineare-gleichungen'], V, 6, 'Betonschutzwand', ['A2 2.7'],
      f'''Auf einer Baustelle stehen zwei verschieden lange Elemente $A$ und $B$ einer Betonschutzwand zur Verfügung. Für die Abgrenzung mit einer Länge von $[[o.L]]$ m können entweder $[[o.n1]]$ Elemente $A$ und $[[o.m1]]$ Elemente $B$ oder $[[o.n2]]$ Elemente $A$ und $[[o.m2]]$ Elemente $B$ verwendet werden ($a$, $b$ … Länge eines Elements $A$ bzw. $B$ in m).

{GAPTXT}

Das Gleichungssystem lautet **(1)**; seine Lösung ist **(2)**.''',
      'Jede Variante muss zusammen genau $[[o.L]]$ m ergeben.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Ernteertrag a) (Stammfunktion mit Anfangswert)
G = Gen('Integral', fmt='BHS_TEIL_A', grade=12, seed=11502)
V = []
for a, b, E0 in G.grid([891, 600, 750, 960, 540], [297, 240, 300, 360, 180], [2.5, 3, 2, 1.8, 3.2], n=125):
    A3, B2 = r(a / 3, 3), r(b / 2, 3)
    addmc(V, [f'$E(x) = -{A3} x^3 + {B2} x^2 + {dm(E0)}$', f'$E(x) = -{A3} x^3 + {B2} x^2$', f'$E(x) = -{2 * a} x + {b} + {dm(E0)}$',
              f'$E(x) = -{3 * a} x^3 + {2 * b} x^2 + {dm(E0)}$'], a=a, b=b, E0=dm(E0))
G.mc('ernteertrag-stammfunktion', 'A_128', 'Ernteertrag', 2, 3, ['stammfunktion', 'integral', 'anfangswert'], V, 23, 'Ernteertrag', ['A4 4.6'],
     '''Die Ableitungsfunktion $E\'$ der Ertragsfunktion $E$ lautet:
$$E\'(x) = -[[o.a]] \\cdot x^2 + [[o.b]] \\cdot x$$
$x$ … Düngermenge in kg pro m², $E\'(x)$ … lokale Ertragsänderungsrate bei der Düngermenge $x$

Ohne Düngemittel erntet der Landwirt durchschnittlich $[[o.E0]]$ kg Gemüse pro Quadratmeter. Kreuzen Sie die Funktionsgleichung der Ertragsfunktion $E$ an.''',
     'Stammfunktion bilden ($x^n \\to \\frac{x^{n+1}}{n+1}$); die Integrationskonstante folgt aus $E(0) = [[o.E0]]$.',
     '[[o.A]]', calc=False)

# ---------------------------------------------------------------- Lineare Funktionen
G = Gen('Lineare_Funktionen', fmt='BHS_TEIL_A', grade=9, seed=11503)
R = G.R

# Alles für die Torte b)
V = []
for m, q, p in G.grid([0.015, 0.02, 0.01, 0.025, 0.012], [6.45, 7.2, 5.9, 8.1], [4.2, 3.5, 4.8, 5.1, 3.9], n=100):
    x = (q - p) / m
    if x <= 0 or abs(x - round(x)) > 1e-6:
        continue
    x = round(x)
    g1 = [f'${x}$ Stück', f'${round(p / m)}$ Stück', f'${round(q / m)}$ Stück']
    g2 = [f'${r(p * x, 2)}$ €', f'${r(q * x, 2)}$ €', f'${r(x / p, 2)}$ €']
    addgap(V, g1, g2, m=dm(m), q=dm(q), p=dm(p))
G.gap('torte-preisfunktion-nachfrage-erloes', 'A_254', 'Alles für die Torte', 2, 3, ['lineare-funktion', 'preisfunktion', 'erloes'], V, 16, 'Alles für die Torte', ['A3 3.2'],
      f'''Der Preis für Tortenstücke in Abhängigkeit von der nachgefragten Menge kann modellhaft durch die Funktion $f$ beschrieben werden:
$$f(x) = -[[o.m]] \\cdot x + [[o.q]]$$
$x$ … Anzahl der nachgefragten Tortenstücke, $f(x)$ … Preis bei $x$ nachgefragten Stücken in € pro Stück

Ein Tortenstück wird um € $[[o.p]]$ angeboten.

{GAPTXT}

Nachgefragt werden **(1)**; der entsprechende Erlös beträgt **(2)**.''',
      'Lösen Sie $f(x) = [[o.p]]$. Erlös $=$ Preis $\\cdot$ Menge.',
      '(1) $-[[o.m]] x + [[o.q]] = [[o.p]]$ liefert [[o.g1a]]; (2) $[[o.p]] \\cdot x =$ [[o.g2a]]', calc=True)

# Tauchen_1 a)
V = []
for d0, d in G.grid([30, 20, 40, 50], [32.5, 12, 18.5, 27, 35, 44, 8.5, 15, 22.5, 47], n=40):
    addmc(V, [f'${r(1 + d / 10, 3)}$ bar', f'${r(d / 10, 3)}$ bar', f'${r(1 + d0 / 10 + d / 10, 3)}$ bar', f'${r((1 + d0 / 10) * d / d0, 3)}$ bar'],
          d0=d0, p0=r(1 + d0 / 10, 1), d=dm(d))
G.mc('tauchen-druck-lineares-modell', 'A_104', 'Tauchen_1', 1, 2, ['lineare-funktion', 'modellieren'], V, 17, 'Tauchen_1', ['A3 3.2'],
     '''Je tiefer man taucht, desto höher wird der Druck auf die Lunge. Alle $10$ Meter nimmt der Druck um $1$ bar zu. In $[[o.d0]]$ Metern Tiefe beträgt er $[[o.p0]]$ bar.
($n$ … Tauchtiefe in m, $P(n)$ … Druck in bar in $n$ Metern Tiefe)

Kreuzen Sie den Druck auf die Lunge in einer Tiefe von $[[o.d]]$ Metern an.''',
     'Lineares Modell $P(n) = k \\cdot n + d$ mit $k = 0{,}1$ bar pro Meter; $d$ aus dem gegebenen Punkt.',
     '$P(n) = 0{,}1 \\cdot n + 1$, also $P([[o.d]]) =$ [[o.A]]', calc=False)

# Entwicklung von Katzen und Hunden a)
V = []
for (t1, K1), (t2, K2) in G.grid([(2, 25), (3, 29), (4, 33)], [(10, 56), (12, 64), (16, 80), (20, 95), (14, 72), (18, 88)], n=18):
    k = (K2 - K1) / (t2 - t1)
    d = K1 - k * t1
    addmc(V, [f'$K(t) = {r(k, 2)} \\cdot t + {r(d, 2)}$', f'$K(t) = {r(1 / k, 3)} \\cdot t + {r(d, 2)}$', f'$K(t) = {r(k, 2)} \\cdot t + {K1}$',
              f'$K(t) = {r(K2 / t2, 2)} \\cdot t$'], t1=t1, K1=K1, t2=t2, K2=K2)
for (t1, K1), (t2, K2) in G.grid([(2, 24), (3, 28), (5, 36)], [(11, 60), (15, 76), (19, 92)], n=9):
    k = (K2 - K1) / (t2 - t1)
    d = K1 - k * t1
    addmc(V, [f'$K(t) = {r(k, 2)} \\cdot t + {r(d, 2)}$', f'$K(t) = {r(1 / k, 3)} \\cdot t + {r(d, 2)}$', f'$K(t) = {r(k, 2)} \\cdot t + {K1}$',
              f'$K(t) = {r(K2 / t2, 2)} \\cdot t$'], t1=t1, K1=K1, t2=t2, K2=K2)
G.mc('katzenalter-lineare-funktion', 'A_098', 'Entwicklung von Katzen und Hunden', 1, 2, ['lineare-funktion', 'zwei-punkte'], V, 19, 'Entwicklung von Katzen und Hunden', ['A3 3.2'],
     '''Viele Tiere altern schneller als Menschen. Für eine Katze kann der Zusammenhang zwischen dem Tieralter und dem Menschenalter (jeweils in Jahren) für $t \\ge 2$ durch eine lineare Funktion $K$ mit $K(t) = k \\cdot t + d$ beschrieben werden. Aus einer Grafik entnimmt man die Punkte $([[o.t1]] \\mid [[o.K1]])$ und $([[o.t2]] \\mid [[o.K2]])$.

Kreuzen Sie die Gleichung der linearen Funktion $K$ an.''',
     'Steigung $k = \\frac{[[o.K2]] - [[o.K1]]}{[[o.t2]] - [[o.t1]]}$, dann $d$ durch Einsetzen eines Punkts.',
     '[[o.A]]', calc=True)

# ---------------------------------------------------------------- Logarithmusgesetze
G = Gen('Logarithmusgesetze', fmt='BHS_TEIL_A', grade=10, seed=11504)
V = []
for a, b, v in G.grid([8, 5, 12, 3, 20, 7], ['1{,}02', '1{,}05', '0{,}97', '1{,}12', '0{,}85'], ['N', 'B'], n=60):
    addmc(V, [f'$\\ln({v}) = \\ln({a}) + t \\cdot \\ln({b})$', f'$\\ln({v}) = \\ln({a}) \\cdot t \\cdot \\ln({b})$', f'$\\ln({v}) = t \\cdot \\ln({a} \\cdot {b})$',
              f'$\\ln({v}) = \\ln({a}) + \\ln(t) \\cdot \\ln({b})$'], a=a, b=b, v=v)
G.mc('logarithmieren-produkt-potenz', 'A_152', 'Bevölkerungswachstum und -abnahme', 1, 2, ['logarithmusgesetze', 'exponentialgleichung'], V, 3, 'Bevölkerungswachstum und -abnahme', ['A2 2.3'],
     '''Die Gleichung $[[o.v]] = [[o.a]] \\cdot [[o.b]]^t$ soll logarithmiert werden.

Kreuzen Sie die richtig logarithmierte Gleichung an.''',
     '$\\ln(u \\cdot w) = \\ln(u) + \\ln(w)$ und $\\ln(w^t) = t \\cdot \\ln(w)$.',
     '[[o.A]]', calc=False)

V = []
for a, b, T in G.grid([20, 15, 25, 30, 12], [1.02337, 1.0185, 1.031, 1.0256, 1.0412], [60, 90, 45, 120], n=100):
    m = a * b ** T * 1e-6
    ex = math.floor(math.log10(m))
    mant = m / 10 ** ex
    g1 = [f'$\\approx {r((b - 1) * 100, 3)}\\,\\%$', f'$\\approx {r(b * 100, 3)}\\,\\%$', f'$\\approx {r((b - 1) * 10, 4)}\\,\\%$']
    g2 = [f'$\\approx {r(mant, 2)} \\cdot 10^{{{ex}}}$ g', f'$\\approx {r(mant, 2)} \\cdot 10^{{{ex + 3}}}$ g', f'$\\approx {r(mant, 2)} \\cdot 10^{{{ex + 6}}}$ g']
    addgap(V, g1, g2, a=a, b=dm(b), T=T, h=dm(T / 60))
G.gap('joghurt-bakterien-wachstum-gleitkomma', 'A_138', 'Joghurt', 2, 3, ['exponentialfunktion', 'prozent', 'gleitkommadarstellung'], V, 3, 'Joghurt', ['A3 3.5', 'A1 1.2'],
      f'''Das Wachstum von Milchsäurebakterien kann durch die Funktion $N$ mit $N(t) = [[o.a]] \\cdot [[o.b]]^t$ beschrieben werden ($t$ … Zeit in Minuten, $N(t)$ … Bakterienmasse in Mikrogramm (µg) nach $t$ Minuten).

{GAPTXT}

Das prozentuelle Wachstum pro Minute beträgt **(1)**; die Masse der Bakterien nach $[[o.T]]$ Minuten beträgt in Gleitkommadarstellung **(2)**.''',
      'Wachstumsfaktor $1 + \\frac{p}{100}$. $1\\,\\mu\\text{g} = 10^{-6}$ g.',
      '(1) [[o.g1a]]; (2) $N([[o.T]])$ in µg mal $10^{-6}$: [[o.g2a]]')

# ---------------------------------------------------------------- Body-Mass-Index c)
G = Gen('Potenzfunktionenen', fmt='BHS_TEIL_A', grade=10, seed=11505)
R = G.R
V = []
for m, (k, kt) in G.grid([70, 60, 80, 55, 90, 65], [(2, '2'), (3, '3'), (0.5, '\\frac{1}{2}'), (1.5, '1{,}5')], n=24):
    fk = lambda v: f'$\\frac{{1}}{{{dm(round(1 / v, 2))}}}$' if v < 1 else f'${dm(round(v, 4))}$'
    true = ['Bei gleicher Masse nimmt der BMI mit zunehmender Körpergröße ab.',
            f'Wird die Körpergröße mit dem Faktor ${kt}$ multipliziert, so ändert sich der BMI um den Faktor {fk(1 / k ** 2)}.',
            'Der Graph nähert sich für große Körpergrößen der waagrechten Achse an, ohne sie zu erreichen.',
            f'Für $l = 2$ m gilt $g(2) = {dm(m / 4)}$.']
    false = [f'Wird die Körpergröße mit dem Faktor ${kt}$ multipliziert, so ändert sich der BMI um den Faktor {fk(1 / k)}.',
             'Der BMI nimmt mit zunehmender Körpergröße linear ab.', 'Der Graph schneidet die waagrechte Achse.',
             f'Für $l = 2$ m gilt $g(2) = {dm(m / 2)}$.', 'Bei gleicher Masse nimmt der BMI mit zunehmender Körpergröße zu.']
    for _ in range(2):
        add2(V, R, true, false, m=m)
G.mc2('bmi-potenzfunktion-graph', 'A_205', 'Body-Mass-Index', 1, 2, ['potenzfunktion', 'indirekte-proportionalitaet'], V, 13, 'Body-Mass-Index', ['A3 3.3'],
      '''Die Formel für den Body-Mass-Index lautet $BMI = \\frac{m}{l^2}$ ($m$ … Masse in kg, $l$ … Körpergröße in m). Für eine Person mit der Masse $m = [[o.m]]$ kg wird die Abhängigkeit des BMI von der Körpergröße durch die Funktion $g$ mit $g(l) = \\frac{[[o.m]]}{l^2}$ beschrieben.

Kreuzen Sie die beiden zutreffenden Aussagen über $g$ an.''',
      '$g(l) = [[o.m]] \\cdot l^{-2}$ ist eine Potenzfunktion mit negativem Exponenten.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=False)

# ---------------------------------------------------------------- Statistik
G = Gen('Statistik', fmt='BHS_TEIL_A', grade=9, seed=11506)
R = G.R
V = []
CMB = ['beim arithmetischen Mittel und beim Median', 'nur beim arithmetischen Mittel', 'nur beim Median', 'bei keiner der beiden Kennzahlen']
for _ in range(400):
    M = R.choice([55, 52, 58, 50])
    xs = sorted(R.sample(range(34, 72), 12))
    mu, md = sum(xs) / 12, statistics.median(xs)
    if abs(mu - M) < 0.5 or abs(md - M) < 0.5:
        continue
    t = {(True, True): 0, (True, False): 1, (False, True): 2, (False, False): 3}[(mu > M, md > M)]
    addmc(V, [CMB[t]] + [c for i, c in enumerate(CMB) if i != t], M=M, xs='; '.join(map(str, xs)), mu=r(mu, 2), md=dm(md))
G.mc('mathematikwettbewerb-mittel-median-vergleich', 'A_148', 'Mathematikwettbewerb', 1, 3, ['arithmetisches-mittel', 'median'], V[:60], 31, 'Mathematikwettbewerb', ['A5 5.2'],
     '''Das arithmetische Mittel und der Median der Punktezahlen der Burschen einer Schülergruppe betragen jeweils $[[o.M]]$ Punkte. Die $12$ Mädchen der Gruppe haben folgende Punktezahlen erreicht:

$[[o.xs]]$

Kreuzen Sie an, bei welchen Kennzahlen die Mädchen eine größere Punktezahl als die Burschen erreicht haben.''',
     'Median bei $12$ Werten: Mittelwert des 6. und 7. Werts der geordneten Liste.',
     'Mädchen: $\\bar{x} = [[o.mu]]$, Median $= [[o.md]]$. Zutreffend: [[o.A]].', calc=True)

V = []
for _ in range(300):
    xs = [round(R.uniform(2.2, 4.9), 2) for _ in range(12)]
    mu, sd, md = statistics.mean(xs), statistics.pstdev(xs), statistics.median(xs)
    o = lambda a, b: f'$\\bar{{x}} \\approx {r(a, 2)}$ m, $\\sigma \\approx {r(b, 2)}$ m'
    addmc(V, [o(mu, sd), o(md, sd), o(mu, sd ** 2), o(mu, (max(xs) - min(xs)) / 2)],
          xs='; '.join(dm(x) for x in xs))
G.mc('weitsprung-mittelwert-standardabweichung', 'A_111', 'Weitsprung (1)', 1, 3, ['arithmetisches-mittel', 'standardabweichung'], V[:60], 31, 'Weitsprung (1)', ['A5 5.2'],
     '''Bei einem Weitsprungwettbewerb einer Schulklasse werden die Sprungweiten (in Metern) von $12$ Mädchen aufgezeichnet:

$[[o.xs]]$

Kreuzen Sie den arithmetischen Mittelwert $\\bar{x}$ und die Standardabweichung $\\sigma$ (Division durch $n$) der Sprungweiten an.''',
     '$\\bar{x} = \\frac{1}{12}\\sum x_i$, $\\sigma = \\sqrt{\\frac{1}{12}\\sum (x_i - \\bar{x})^2}$ – Technologie verwenden.',
     '[[o.A]]', calc=True)

# ---------------------------------------------------------------- Trigonometrie
G = Gen('Trigonometrie_Rechtwinkeliges_Dreieck', fmt='BHS_TEIL_A', grade=10, seed=11507)
R = G.R

V = []
for h, u, b in G.grid([27.37, 55.86, 31.5, 44.2, 22.8], [2.47, 3.9, 1.85, 4.6, 2.1], [4, 3.5, 5, 4.5, 3], n=125):
    a = DEG(math.atan(u / h))
    if abs(a - b) < 0.3:
        continue
    g1 = [deg(a), deg(90 - a), deg(DEG(math.acos(h / (h + u))))]
    g2 = ['Turm $A$', 'Turm $B$', 'keiner der beiden Türme']
    if a < b:
        g2 = [g2[1], g2[0], g2[2]]
    addgap(V, g1, g2, h=dm(h), u=dm(u), b=dm(b))
G.gap('schiefe-tuerme-neigungswinkel', 'A_112', 'Schiefe Türme', 1, 2, ['tangens', 'neigungswinkel'], V, 19, 'Schiefe Türme', ['A2 2.12'],
      f'''Ein schiefer Turm $A$ hat eine vertikale Höhe von $[[o.h]]$ m und einen Überhang von $[[o.u]]$ m. Der Neigungswinkel wird zwischen der Turmachse und der Senkrechten gemessen. Ein schiefer Turm $B$ hat einen Neigungswinkel von rund $[[o.b]]^\\circ$.

{GAPTXT}

Der Neigungswinkel von Turm $A$ beträgt **(1)**; einen größeren Neigungswinkel hat **(2)**.''',
      'Im rechtwinkeligen Dreieck aus Höhe und Überhang gilt $\\tan(\\text{Neigungswinkel}) = \\frac{\\text{Überhang}}{\\text{Höhe}}$.',
      '(1) $\\arctan\\left(\\frac{[[o.u]]}{[[o.h]]}\\right)$ [[o.g1a]]; (2) [[o.g2a]]')

V = []
for p, hc in G.grid([6.5, 6, 5, 8, 10, 4, 7], [45, 30, 60, 25, 50, 36], n=42):
    al = DEG(math.atan(p / 100))
    L = hc / 100 / math.sin(math.radians(al))
    g1 = [deg(al), deg(p), deg(90 - al)]
    g2 = [f'$\\approx {r(L, 2)}$ m', f'$\\approx {r(hc / 100 / math.sin(math.radians(p)), 2)}$ m', f'$\\approx {r(hc / 100 / math.cos(math.radians(al)), 2)}$ m']
    addgap(V, g1, g2, p=dm(p), hc=hc)
G.gap('rampe-rollstuhl-steigungswinkel-laenge', 'A_204', 'Rampe für Rollstühle', 1, 3, ['steigung', 'tangens', 'sinus'], V, 22, 'Rampe für Rollstühle', ['A2 2.12'],
      f'''Eine Rampe für Rollstühle soll nicht steiler als $[[o.p]]\\,\\%$ sein.

{GAPTXT}

Der maximal erlaubte Steigungswinkel beträgt **(1)**; um einen Höhenunterschied von $[[o.hc]]$ cm zu überwinden, muss man mit dem Rollstuhl auf der Rampe mindestens **(2)** zurücklegen.''',
      'Steigung in Prozent $= 100 \\cdot \\tan(\\alpha)$. Auf der Rampe: $\\sin(\\alpha) = \\frac{\\text{Höhe}}{\\text{Rampenlänge}}$.',
      '(1) $\\alpha = \\arctan([[o.p]] / 100)$ [[o.g1a]]; (2) $\\frac{[[o.hc]] / 100}{\\sin(\\alpha)}$ [[o.g2a]]')

V = []
for h, a1, a2 in G.grid([108, 85, 120, 64, 95], [38.45, 42.5, 33.2, 47.8], [27.73, 22.4, 30.6, 18.9], n=80):
    d1, d2 = h / math.tan(math.radians(a1)), h / math.tan(math.radians(a2))
    m = lambda v: f'$\\approx {r(v, 1)}$ m'
    addmc(V, [m(math.hypot(d1, d2)), m(d1 + d2), m(abs(d2 - d1)), m(math.hypot(h * math.tan(math.radians(a1)), h * math.tan(math.radians(a2))))],
          h=h, a1=dm(a1), a2=dm(a2))
G.mc('leuchtturm-tiefenwinkel-abstand-boote', 'A_102', 'Leuchtturm', 2, 4, ['tangens', 'tiefenwinkel', 'pythagoras'], V, 23, 'Leuchtturm', ['A2 2.12'],
     '''Von der Spitze eines Leuchtturms in $[[o.h]]$ m Höhe über dem Meeresspiegel sieht man eine Motoryacht genau im Osten unter dem Tiefenwinkel $[[o.a1]]^\\circ$ und ein Segelboot genau im Norden unter dem Tiefenwinkel $[[o.a2]]^\\circ$.

Kreuzen Sie die Entfernung der beiden Boote zueinander an.''',
     'Horizontale Entfernung vom Fußpunkt: $d = \\frac{h}{\\tan(\\text{Tiefenwinkel})}$. Osten und Norden stehen normal aufeinander.',
     '$d_1 = \\frac{[[o.h]]}{\\tan([[o.a1]]^\\circ)}$, $d_2 = \\frac{[[o.h]]}{\\tan([[o.a2]]^\\circ)}$, Entfernung $\\sqrt{d_1^2 + d_2^2}$ [[o.A]]')

# ---------------------------------------------------------------- Helligkeit c)
G = Gen('Wachstum_Zerfall', fmt='BHS_TEIL_A', grade=10, seed=11508)
V = []
for p, q in G.grid([7, 5, 8, 10, 6, 4, 12], [0.65, 0.5, 0.4, 0.8, 0.7, 0.3], n=42):
    f = 1 - p / 100
    m = lambda v: f'$\\approx {r(v, 2)}$ m'
    addmc(V, [m(LN(q) / LN(f)), m((1 - q) / (p / 100)), m(LN(f) / LN(q)), m(LN(q) / LN(p / 100))],
          p=p, q=dm(q))
G.mc('helligkeit-unter-wasser-tiefe', 'A_125', 'Helligkeit', 2, 3, ['exponentialfunktion', 'abnahme', 'logarithmus'], V, 28, 'Helligkeit', ['A3 3.5', 'A2 2.10'],
     '''Unter bestimmten Bedingungen nimmt die wahrgenommene Helligkeit unter Wasser pro Meter Tiefe um $[[o.p]]\\,\\%$ des vorherigen Wertes ab. Die wahrgenommene Helligkeit an der Wasseroberfläche ist $H_0$.

Kreuzen Sie an, in welcher Wassertiefe die Helligkeit nur mehr $[[o.q]] \\cdot H_0$ beträgt.''',
     'Ansatz: $H_0 \\cdot (1 - \\frac{[[o.p]]}{100})^x = [[o.q]] \\cdot H_0$, dann logarithmieren.',
     '$x = \\frac{\\ln([[o.q]])}{\\ln(1 - [[o.p]] / 100)}$ [[o.A]]')

# ---------------------------------------------------------------- Würfelspiele a)
G = Gen('Wahrscheinlichkeit', fmt='BHS_TEIL_A', grade=10, seed=11509)
V = []
EVT = [(1 / 6, 'ein Sechser', 'kein Sechser', '\\frac{5}{6}', '\\frac{1}{6}'), (1 / 3, 'eine Augenzahl größer als 4', 'keine Augenzahl größer als 4', '\\frac{2}{3}', '\\frac{1}{3}'),
       (1 / 2, 'eine gerade Augenzahl', 'keine gerade Augenzahl', '\\frac{1}{2}', '\\frac{1}{2}')]
for n, (p, ev, nev, qt, pt), neg in G.grid([2, 3, 4, 5, 6, 7, 8], EVT, [0, 1], n=42):
    q = 1 - p
    pc = lambda v: f'$\\approx {r(100 * v, 2)}\\,\\%$'
    vals = [q ** n, 1 - q ** n, 1 - p ** n, p ** n] if neg else [1 - q ** n, q ** n, min(1, n * p), 1 - p ** n]
    addmc(V, [pc(v) for v in vals], n=n, ev=(f'mindestens {ev}' if not neg else nev), qt=f'\\left({qt}\\right)')
G.mc('wuerfel-mindestens-einmal', 'A_191', 'Würfelspiele', 1, 2, ['gegenereignis', 'mehrstufig'], V, 22, 'Würfelspiele', ['A5 5.4'],
     '''Bei einem Würfelspiel wird mit einem fairen Spielwürfel (Augenzahlen $1$ bis $6$ gleich wahrscheinlich) $[[o.n]]$-mal gewürfelt.

Kreuzen Sie die Wahrscheinlichkeit an, dass bei $[[o.n]]$-maligem Würfeln [[o.ev]] auftritt.''',
     'Gegenereignis von „mindestens einmal“ ist „kein einziges Mal“; die Würfe sind unabhängig.',
     '[[o.A]] (Rechnung über $[[o.qt]]^{[[o.n]]}$ und gegebenenfalls das Gegenereignis.)')
