"""Altmatura BHS – Teil B 2024-PT3, Teile ohne SRDP-Gegenstück: Märchenbücher BAfEP (a2, a3, b1), Sonnenbrillen HAK/HUM (a2, b1),
Weltbevölkerung HAK/HUM (a1, a2, c1), Zaha Hadid HTL (b1–b3); Pfadfinder übersprungen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid

seed(33483)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Märchenbücher (BAfEP)
T = Alt('bhs-2024-PT3-B-BAFEP-märchenbücher', 'maerchenbuecher-mengensymbolik-deutung-explizites-bildungsgesetz', 'Märchenbücher: Mengensymbolik, Deutung einer Differenzmenge und explizites Bildungsgesetz',
        ['teil b', 'mengen', 'venn-diagramm', 'arithmetische folge', 'bildungsgesetz'], grade=10, diff=1, mins=8)
T.context = '$M$ … Menge aller Märchen eines Buches, $P$ … Märchen über Prinzessinnen, $H$ … Märchen über Hexen, $T$ … Märchen über Tiere.'
T.mc('a2', ['B-BAFEP 1.1'], 'Die Menge $S$ enthält alle Märchen, die [[o.desc]]. Wie lautet $S$ in Mengensymbolik?', '„oder“ ↔ $\\cup$, „und“ ↔ $\\cap$, „aber nicht“ ↔ $\\setminus$', '[[o.a2A]]')
T.mc('a3', ['B-BAFEP 1.1'], 'Was beschreibt die Menge $[[o.expr]]$ im Sachzusammenhang?', 'Von innen nach außen lesen', '[[o.a3A]]')
T.mc('b1', ['B-BAFEP 3.2'], 'In einem Buch für Leseanfänger hat das erste Märchen [[o.a1]] Zeilen, jedes weitere um [[o.d]] Zeilen mehr als das davorstehende. Welches explizite Bildungsgesetz hat die Zeilenanzahl $a_n$ des $n$-ten Märchens?', '$a_n = a_1 + (n - 1) \\cdot d$', '[[o.b1A]]')
N = {'P': 'Prinzessinnen', 'H': 'Hexen', 'T': 'Tiere'}
descs = [('von Tieren oder Prinzessinnen, aber nicht von Hexen handeln', '(T \\cup P) \\setminus H'),
         ('von Hexen und von Tieren, aber nicht von Prinzessinnen handeln', '(H \\cap T) \\setminus P'),
         ('von Prinzessinnen oder Hexen, aber nicht von Tieren handeln', '(P \\cup H) \\setminus T'),
         ('von Prinzessinnen und Hexen handeln', 'P \\cap H'),
         ('nur von Tieren handeln', 'T \\setminus (P \\cup H)'),
         ('von keinem der drei Themen handeln', 'M \\setminus (P \\cup H \\cup T)')]
interp = [('M \\setminus (P \\cup T)', 'Märchen, die weder von Prinzessinnen noch von Tieren handeln', ['Märchen, die von Prinzessinnen, aber nicht von Tieren handeln', 'Märchen, die von Prinzessinnen und von Tieren handeln', 'Märchen, die nur von Hexen handeln', 'Märchen, die nicht von Prinzessinnen und Tieren gleichzeitig handeln']),
          ('M \\setminus (H \\cap T)', 'Märchen, die nicht gleichzeitig von Hexen und Tieren handeln', ['Märchen, die weder von Hexen noch von Tieren handeln', 'Märchen, die von Hexen und Tieren handeln', 'Märchen, die nur von Prinzessinnen handeln', 'Märchen, die von Hexen oder Tieren handeln']),
          ('(P \\cap T) \\setminus H', 'Märchen, die von Prinzessinnen und Tieren, aber nicht von Hexen handeln', ['Märchen, die von Prinzessinnen oder Tieren, aber nicht von Hexen handeln', 'Märchen, die von allen drei Themen handeln', 'Märchen, die nur von Hexen handeln', 'Märchen, die von Prinzessinnen, Tieren oder Hexen handeln']),
          ('H \\setminus (P \\cup T)', 'Märchen, die nur von Hexen handeln', ['Märchen, die von Hexen, Prinzessinnen und Tieren handeln', 'Märchen, die von keinem der drei Themen handeln', 'Märchen, die von Hexen oder Prinzessinnen handeln', 'Märchen, die nicht von Hexen handeln'])]
V = []
for (desc, ok), (ex, iok, iw), (a1, d) in grid(descs, interp, [(10, 3), (8, 4), (12, 2), (6, 5), (15, 3)]):
    o = dict(desc=desc, expr=ex, a1=a1, d=d)
    o.update(four('a2', f'${ok}$', [f'${e}$' for _, e in descs if e != ok] + ['$T \\cup P \\cap H$']))
    o.update(four('a3', iok, iw))
    ex_ = lambda a, b: f'$a_n = {a} + {b} \\cdot (n - 1)$'
    o.update(four('b1', ex_(a1, d), [f'$a_n = {a1} + {d} \\cdot n$', ex_(d, a1), f'$a_n = {a1} \\cdot {d}^{{n - 1}}$', f'$a_n = a_{{n-1}} + {d}$ mit $a_0 = {a1}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sonnenbrillen (HAK, HUM)
T = Alt('bhs-2024-PT3-B-HAK-sonnenbrillen', 'sonnenbrillen-fixkosten-widerspruch-mindesterloes-quadratisch', 'Sonnenbrillen: Fixkosten im Widerspruch zum Gewinn und kleinste Absatzmenge für einen Mindesterlös',
        ['teil b', 'kostenfunktion', 'erloesfunktion', 'quadratische gleichung', 'fixkosten'], grade=11, diff=2, mins=8, also=['bhs-2024-PT3-B-HUM-sonnenbrillen'])
T.context = 'Ein Betrieb produziert Sonnenbrillen ($x$ … Menge in ME, Geldbeträge in GE).'
T.mc('a2', ['B-HAK 4.2', 'B-HUM 4.2'], 'Für Brillen des Typs A gilt laut Graph der Gewinnfunktion $G(0) = -[[o.F]]$. Jemand behauptet, $K(x) = [[o.K]]$ sei die zugehörige Kostenfunktion. Warum kann das nicht stimmen?', 'Bei $x = 0$ gibt es keinen Erlös: $G(0) = -K(0)$', '[[o.a2A]]')
T.mc('b1', ['B-HAK 4.1', 'B-HUM 4.1'], 'Für Typ B gilt $E(x) = -[[o.a]] \\cdot x^2 + [[o.b]] \\cdot x$. Wie groß ist die kleinste Absatzmenge, bei der ein Erlös von mindestens [[o.E0]] GE erreicht wird?', '$E(x) = [[o.E0]]$ lösen, kleinere Lösung wählen', '[[o.b1A]]')
V = []
for (F, Kf), (a, b, E0) in grid([(80, 120), (60, 100), (150, 120), (90, 140), (50, 75)], [(0.08, 10, 200), (0.05, 8, 240), (0.1, 12, 300), (0.04, 6, 150), (0.08, 10, 250), (0.06, 9, 280)]):
    disc = b * b - 4 * a * E0
    if disc <= 0:
        continue
    x1 = (b - math.sqrt(disc)) / (2 * a)
    x2 = (b + math.sqrt(disc)) / (2 * a)
    o = dict(F=F, K=f'0{{,}}00003 \\cdot x^3 - 0{{,}}008 \\cdot x^2 + 1{{,}}194 \\cdot x + {Kf}', a=dm(a), b=b, E0=E0)
    o.update(four('a2', f'Es müsste $K(0) = {F}$ gelten, aber $K(0) = {Kf}$.',
                  [f'$K$ hat keine Nullstelle, eine Kostenfunktion braucht aber eine.', f'$K$ ist eine Polynomfunktion 3. Grades; Kostenfunktionen müssen quadratisch sein.',
                   f'$K$ ist nicht überall streng monoton steigend.', f'Es müsste $K(0) = 0$ gelten, aber $K(0) = {Kf}$.']))
    m = lambda v: f'$x \\approx {dm(round(v, 2))}$ ME'
    o.update(four('b1', m(x1), [m(x2), m(b / (2 * a)), m(E0 / b), m(x1 / 2 + 1)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Weltbevölkerung (HAK, HUM)
T = Alt('bhs-2024-PT3-B-HAK-weltbevölkerung', 'weltbevoelkerung-exponentialmodell-verdopplungszeit-fertilitaet-grenzwert', 'Weltbevölkerung: Exponentialmodell, Verdopplungszeit und Grenzwert der Fertilitätsrate',
        ['teil b', 'exponentialfunktion', 'verdopplungszeit', 'asymptote', 'wachstum'], grade=11, diff=2, mins=9, also=['bhs-2024-PT3-B-HUM-weltbevölkerung'])
T.context = 'Im Jahr [[o.y0]] betrug die Weltbevölkerung [[o.N0]] Milliarden Menschen. In einem Modell wächst sie um jeweils [[o.p]] % pro Jahr im Vergleich zum Vorjahr ($t$ … Zeit in Jahren ab [[o.y0]]).'
T.mc('a1', ['B-HAK 3.5', 'B-HUM 3.5'], 'Welche Gleichung beschreibt die Bevölkerung $N_1(t)$ in Milliarden?', 'Wachstumsfaktor $1 + \\frac{p}{100}$', '[[o.a1A]]')
T.mc('a2', ['B-HAK 3.5', 'B-HUM 3.5'], 'Nach welchem Zeitraum verdoppelt sich die Bevölkerung gemäß diesem Modell jeweils?', '$a^t = 2 \\Rightarrow t = \\frac{\\ln 2}{\\ln a}$', '[[o.a2A]]')
T.mc('c1', ['B-HAK 3.5', 'B-HUM 3.5'], 'Die Fertilitätsrate wird durch $f(t) = [[o.c]] + b \\cdot e^{-\\lambda t}$ mit $b, \\lambda > 0$ beschrieben. Welche Begründung zeigt, dass sie sich für $t \\to \\infty$ dem Wert $[[o.c]]$ beliebig nähert?', 'Verhalten von $e^{-\\lambda t}$ für große $t$', '[[o.c1A]]')
V = []
for (y0, N0), p, c in grid([(1950, 2536), (1960, 3018), (1970, 3700), (1955, 2773)], [1.9, 1.6, 2.1, 1.4, 2.4, 1.2], ['2', '1{,}8', '2{,}1']):
    a = 1 + p / 100
    td = math.log(2) / math.log(a)
    Nb = dm(N0 / 1000)
    o = dict(y0=y0, N0=f'${Nb}$', p=de(p), c=c)
    eq = lambda s: f'$N_1(t) = {Nb} \\cdot {s}$'
    o.update(four('a1', eq(f'{dm(a)}^t'), [eq(f'{dm(p)}^t'), eq(f'{dm(p / 100)}^t'), f'$N_1(t) = {Nb} + {dm(round(p / 100 * N0 / 1000, 4))} \\cdot t$', eq(f'e^{{{dm(a)} t}}')]))
    yr = lambda v: f'rund ${dm(round(v, 1))}$ Jahre'
    o.update(four('a2', yr(td), [yr(100 / p), yr(math.log(2) / math.log(p) if p > 1.05 else 2 / p), yr(2 / (p / 100) / 10), yr(td * 2)]))
    o.update(four('c1', f'Für $t \\to \\infty$ gilt $e^{{-\\lambda t}} \\to 0$, also $b \\cdot e^{{-\\lambda t}} \\to 0$ und $f(t) \\to {c}$.',
                  [f'Weil $b > 0$ ist, wird $b \\cdot e^{{-\\lambda t}}$ immer größer, und $f(t)$ wächst über ${c}$ hinaus.', f'Für $t \\to \\infty$ gilt $e^{{-\\lambda t}} \\to 1$, also $f(t) \\to {c} + b$.',
                   f'Die Funktion ist linear mit Steigung $-\\lambda$ und erreicht ${c}$ nach endlicher Zeit.', f'Für $t = 0$ gilt $f(0) = {c}$, und $f$ ist konstant.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Zaha Hadid (HTL)
T = Alt('bhs-2024-PT3-B-HTL-zaha hadid', 'zaha-hadid-skisprungschanze-bogenlaenge-kreisbogen-neigung-hoehenunterschied', 'Zaha Hadid: Skisprungschanze – Bogenlänge deuten, Punkt mit vorgegebener Neigung, Höhenunterschied',
        ['teil b', 'bogenlaenge', 'ableitung', 'steigungswinkel', 'trigonometrie'], grade=12, diff=2, mins=10)
T.context = 'Die Anlaufspur einer Skisprungschanze verläuft von $A$ bis $B$ geradlinig (Funktion $g$), von $B$ bis $C$ entlang des Graphen von $f(x) = [[o.yM]] - \\sqrt{[[o.r]]^2 - (x - [[o.xM]])^2}$ und von $C$ bis $D$ wieder geradlinig ($x$, $f(x)$ in m).'
T.mc('b1', ['B-HTL 4.5'], 'Was wird durch $\\sqrt{(x_A - x_B)^2 + (y_A - y_B)^2} + \\int_{x_B}^{x_C} \\sqrt{1 + (f\'(x))^2}\\,dx$ berechnet?', 'Strecke plus Bogenlänge', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.4'], 'Der Neigungswinkel der Anlaufspur im Punkt $B$ (Gefälle nach rechts) beträgt $\\gamma = [[o.g]]°$. Welche Koordinate $x_B$ hat $B$?', '$f\'(x_B) = \\tan(-\\gamma)$', '[[o.b2A]]')
T.mc('b3', ['B-HTL 2.1'], 'Von $C$ bis $D$ fällt die Spur mit dem Neigungswinkel $\\alpha = [[o.al]]°$, die Länge der Strecke $CD$ beträgt $[[o.cd]]$ m. Wie groß ist der Höhenunterschied zwischen $C$ und $D$?', '$\\Delta h = \\overline{CD} \\cdot \\sin\\alpha$', '[[o.b3A]]')
V = []
for (r, xM, yM), g, (al, cd) in grid([(100, 12.3, 102.5), (80, 10, 85), (120, 15.5, 125), (90, 8.4, 96)], [35, 30, 38, 32, 28], [(10.75, 6.5), (8.5, 7.2), (12, 5.8), (9.25, 8)]):
    xb = xM - r * math.sin(math.radians(g))
    o = dict(r=r, xM=dm(xM), yM=dm(yM), g=g, al=dm(al), cd=dm(cd))
    o.update(four('b1', 'die Länge der Anlaufspur zwischen den Punkten $A$ und $C$',
                  ['die Länge der Anlaufspur zwischen den Punkten $A$ und $D$', 'der Höhenunterschied zwischen $A$ und $C$', 'der Inhalt der Fläche unter der Anlaufspur von $A$ bis $C$', 'die mittlere Steigung der Anlaufspur zwischen $A$ und $C$']))
    xm = lambda v: f'$x_B \\approx {dm(round(v, 2))}$ m'
    o.update(four('b2', xm(xb), [xm(xM + r * math.sin(math.radians(g))), xm(xM - r * math.cos(math.radians(g))), xm(xM - r * math.tan(math.radians(g))), xm(xM - r * math.radians(g))]))
    hh = lambda v: f'rund ${dm(round(v, 2))}$ m'
    o.update(four('b3', hh(cd * math.sin(math.radians(al))), [hh(cd * math.cos(math.radians(al))), hh(cd * (1 - math.cos(math.radians(al)))), hh(cd * al / 90), hh(cd / math.sin(math.radians(al)) / 10)]))
    V.append(o)
T.write(V)

skip('bhs-2024-PT3-B-BAFEP-pfadfinder innen', 'im-srdp-pool', 'Halstuch-Winkel/Fläche und Regression im SRDP-Pool; Rest nur Zeichnen bzw. Einzeiler')
