"""Altmatura AHS, 1. Nebentermin 2021 (September 2021) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(21021)
P = 'ahs-2021-PT2-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))

# ---------------------------------------------------------------- 01 Differenz zwischen zwei natürlichen Zahlen
T = Alt(P + '01', 'natuerliche-zahlen-differenz-quotient-bedingung', 'Differenz zwischen zwei natürlichen Zahlen', ['typ 1', 'zahlenmengen', 'natürliche-zahlen'], grade=9, diff=1)
T.mc('a1', 'AG 1.2', 'Für zwei natürliche Zahlen $[[o.n]]$ und $[[o.m]]$ gilt: $[[o.n]] \\neq [[o.m]]$[[o.extra]].\n\nDamit [[o.what]] eine natürliche Zahl ist, muss eine bestimmte Beziehung zwischen $[[o.n]]$ und $[[o.m]]$ gelten.\n\nKreuzen Sie diese Beziehung an.',
     '[[o.hint]]', '[[o.a1A]]')
V = []
for (n, m), kind in grid([('n', 'm'), ('a', 'b'), ('p', 'q'), ('x', 'y'), ('k', 'l')], range(3)):
    if kind == 0:
        what, extra, hint, ok = f'die Differenz ${n} - {m}$', '', 'Die Differenz zweier natürlicher Zahlen ist nur dann wieder natürlich, wenn nicht von einer kleineren Zahl eine größere abgezogen wird.', f'${n} > {m}$'
        pool = [f'${n} < {m}$', f'${n} \\cdot {m} > 0$', f'${n} + {m} > {m}$', f'${n}$ ist ein Vielfaches von ${m}$']
    elif kind == 1:
        what, extra, hint, ok = f'die Differenz ${m} - {n}$', '', 'Die Differenz zweier natürlicher Zahlen ist nur dann wieder natürlich, wenn nicht von einer kleineren Zahl eine größere abgezogen wird.', f'${m} > {n}$'
        pool = [f'${n} > {m}$', f'${n} \\cdot {m} > 0$', f'${m} + {n} > {n}$', f'${m}$ ist ein Vielfaches von ${n}$']
    else:
        what, extra, hint, ok = f'der Quotient ${n} : {m}$', f' und ${m} \\neq 0$', 'Ein Quotient natürlicher Zahlen ist natürlich, wenn die Division ohne Rest aufgeht.', f'${n}$ ist ein Vielfaches von ${m}$'
        pool = [f'${m}$ ist ein Vielfaches von ${n}$', f'${n} > {m}$', f'${n} < {m}$', f'${n}$ und ${m}$ sind gerade Zahlen']
    for w in itertools.combinations(pool, 3):
        V.append(dict(n=n, m=m, what=what, extra=extra, hint=hint, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Quadratische Gleichung
T = Alt(P + '02', 'quadratische-gleichung-parameter-c-loesungsanzahl', 'Quadratische Gleichung', ['typ 1', 'quadratische-gleichung', 'diskriminante', 'parameter'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Gegeben ist die quadratische Gleichung $[[o.eq]] = 0$ mit $c \\in \\mathbb{R}$.\n\nKreuzen Sie diejenige Bedingung an, unter der die Gleichung [[o.what]].',
     'Bringen Sie die Gleichung auf die Form $x^2 + p \\cdot x + q = 0$; entscheidend ist das Vorzeichen von $\\frac{p^2}{4} - q$.', '$[[o.calc]]$, also [[o.a1A]]')
V = []
WH = {'>': 'keine reelle Lösung hat', '=': 'genau eine reelle Lösung hat', '<': 'zwei verschiedene reelle Lösungen hat'}
for a, b, rel in grid([1, 2, 3], [2, 4, 6, 8, 10, 12], ['>', '=', '<']):
    # a x^2 - a b x + c = 0  ->  x^2 - b x + c/a = 0;  D = b^2/4 - c/a
    cc = a * b * b // 4
    eq = f'{"" if a == 1 else str(a) + " \\cdot "}x^2 - {a * b} \\cdot x + c'
    sym = {'>': '>', '=': '=', '<': '<'}[rel]
    ops = [f'$c {s} {v}$' for s, v in [(sym, cc), ({'>': '<', '=': '>', '<': '>'}[rel], cc), (sym, b * b // 4 if a > 1 else b), (sym, (a * b) ** 2 // 4 if a > 1 else b * b)]]
    if len(set(ops)) < 4:
        continue
    V.append(dict(eq=eq, what=WH[rel], calc=f'\\frac{{{b}^2}}{{4}} - \\frac{{c}}{{{a}}} {"<" if rel == ">" else ("=" if rel == "=" else ">")} 0' if a > 1 else f'\\frac{{{b}^2}}{{4}} - c {"<" if rel == ">" else ("=" if rel == "=" else ">")} 0',
                  a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 03 Körpergröße
T = Alt(P + '03', 'vektoren-messwerte-differenz-interpretieren', 'Körpergröße', ['typ 1', 'vektoren', 'interpretation', 'sachzusammenhang'], grade=10, diff=2)
T.mc('a1', 'AG 3.1', 'Die Komponenten des Vektors $\\vec{[[o.L]]}_1$ geben [[o.what]] zu Beginn an. Die Komponenten des Vektors $\\vec{[[o.L]]}_2$ geben [[o.what2]] $n$ [[o.unit]] später an ($n \\in \\mathbb{N} \\setminus \\{0\\}$). '
     '(In beiden Vektoren ist dieselbe Reihenfolge [[o.order]] eingehalten.)\n\nKreuzen Sie die zutreffende Interpretation des Vektors $[[o.expr]]$ im gegebenen Sachzusammenhang an.', 'Die Rechnung erfolgt komponentenweise, d. h. für jedes einzelne Objekt.', '[[o.a1A]]')
CTX = [('K', 'die Körpergrößen der Kinder einer bestimmten Schulklasse (in cm)', 'die Körpergrößen dieser Kinder (in cm)', 'Monate', 'der Namen', 'Körpergröße', 'cm', 'Monat', 'jedes Kind', 'aller Kinder der Klasse'),
       ('M', 'die Körpermassen der Tiere in einem Gehege (in kg)', 'die Körpermassen dieser Tiere (in kg)', 'Wochen', 'der Tiere', 'Körpermasse', 'kg', 'Woche', 'jedes Tier', 'aller Tiere im Gehege'),
       ('P', 'die Preise bestimmter Produkte eines Geschäfts (in €)', 'die Preise dieser Produkte (in €)', 'Jahre', 'der Produkte', 'Preis', '€', 'Jahr', 'jedes Produkt', 'aller Produkte'),
       ('H', 'die Höhen der Bäume einer Baumreihe (in m)', 'die Höhen dieser Bäume (in m)', 'Jahre', 'der Bäume', 'Höhe', 'm', 'Jahr', 'jeden Baum', 'aller Bäume'),
       ('S', 'die Kontostände bestimmter Sparkonten (in €)', 'die Kontostände dieser Sparkonten (in €)', 'Monate', 'der Konten', 'Kontostand', '€', 'Monat', 'jedes Konto', 'aller Konten')]
V = []
for (L, w1, w2, un, order, gr, eh, u1, each, allx), e in grid(CTX, range(3)):
    I = [f'Er gibt für {each} die mittlere Zunahme der {gr} pro {u1} (in {eh} pro {u1}) an.',
         f'Er gibt für {each} die Zunahme der {gr} in den $n$ {un.replace('Monate','Monaten').replace('Jahre','Jahren')} (in {eh}) an.',
         f'Er gibt für {each} den Mittelwert der beiden gemessenen Werte der {gr} (in {eh}) an.',
         f'Er gibt die mittlere {gr} {allx} nach $n$ {un.replace('Monate','Monaten').replace('Jahre','Jahren')} (in {eh}) an.',
         f'Er gibt für {each} die {gr} nach $n$ {un.replace('Monate','Monaten').replace('Jahre','Jahren')} (in {eh}) an.']
    expr = [f'\\frac{{1}}{{n}} \\cdot (\\vec{{{L}}}_2 - \\vec{{{L}}}_1)', f'\\vec{{{L}}}_2 - \\vec{{{L}}}_1', f'\\frac{{1}}{{2}} \\cdot (\\vec{{{L}}}_1 + \\vec{{{L}}}_2)'][e]
    ok = I[e]
    rest = [x for i, x in enumerate(I) if i != e]
    for w in R.sample(list(itertools.combinations(rest, 3)), 2):
        V.append(dict(L=L, what=w1, what2=w2, unit=un, order=order, expr=expr, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 04–06 im SRDP-Pool
skip(P + '04', 'im-srdp-pool', 'srdp-ag-wuerfel-und-vektor-richtung')
skip(P + '05', 'im-srdp-pool', 'srdp-ag-vektoren-linearkombination-vektor-b')
skip(P + '06', 'im-srdp-pool', 'srdp-ag-winkel-und-seiten-rechtwinkeliges-dreieck')

# ---------------------------------------------------------------- 07 Trikots
T = Alt(P + '07', 'kosten-erloes-schnittpunkt-fixkosten-aussagen', 'Trikots', ['typ 1', 'lineare-funktion', 'kostenfunktion', 'erlösfunktion', 'gewinn'], grade=9, diff=2)
T.mc2('a1', 'FA 2.2', 'Ein Unternehmen produziert und verkauft [[o.prod]]. Die lineare Funktion $K$ beschreibt die Kosten $K(x)$ in Euro in Abhängigkeit von der produzierten Stückzahl $x$, die lineare Funktion $E$ den Erlös $E(x)$ in Euro in Abhängigkeit von der verkauften Stückzahl $x$.\n\n'
      'Die Graphen von $K$ und $E$ schneiden einander im Punkt $([[o.x0]] \\mid [[o.E0]])$, und es gilt: $K(0) = [[o.F]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      '$E$ verläuft durch den Ursprung, daraus folgt der Verkaufspreis. Die Steigung von $K$ sind die Kosten pro Stück, $K(0)$ sind die Fixkosten.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for prod, x0, p, d in grid([('Trikots', 'eines Trikots'), ('Rucksäcke', 'eines Rucksacks'), ('Lampen', 'einer Lampe'), ('Kappen', 'einer Kappe')], [200, 100, 250, 400, 150], [60, 40, 30, 50, 80], [30, 20, 10, 25]):
    if d >= p:
        continue
    F, E0, k = x0 * d, p * x0, p - d
    G2 = (p - k) * 2 * x0 - F
    one = prod[1]
    tr = [f'Der Verkaufspreis {one} beträgt € ${p}$.', f'Die Produktion {one} kostet (ohne Fixkosten) € ${k}$.', f'Wenn das Unternehmen ${2 * x0}$ Stück produziert und verkauft, wird ein Gewinn von € ${eu(G2, 0)}$ erzielt.',
          f'Die Fixkosten betragen € ${eu(F, 0)}$.', f'Wenn das Unternehmen mehr als ${x0}$ Stück produziert und verkauft, wird ein Gewinn erzielt.']
    fa = [f'Der Verkaufspreis {one} beträgt € ${k}$.', f'Die Produktion {one} kostet (ohne Fixkosten) € ${p}$.', 'Bei der Produktion fallen keine Fixkosten an.',
          f'Wenn das Unternehmen weniger als ${x0}$ Stück produziert und verkauft, wird ein Gewinn erzielt.', f'Wenn das Unternehmen ${2 * x0}$ Stück produziert und verkauft, wird ein Gewinn von € ${eu(E0, 0)}$ erzielt.']
    t2 = R.sample(tr, 2); f3 = R.sample(fa, 3)
    V.append(dict(prod=prod[0], x0=x0, E0=eu(E0, 0), F=eu(F, 0), a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 08 im SRDP-Pool
skip(P + '08', 'im-srdp-pool', 'srdp-fa-erloesfunktion-aus-preisfunktion')

# ---------------------------------------------------------------- 09 Längenausdehnung einer Brücke
T = Alt(P + '09', 'laengenausdehnung-lineare-funktion-aufstellen', 'Längenausdehnung einer Brücke', ['typ 1', 'lineare-funktion', 'funktionsgleichung', 'modellierung'], grade=9, diff=2)
T.mc('a1', 'FA 2.2', 'Die Länge [[o.obj]] ist abhängig von [[o.ihr]] Temperatur. Bei einer Temperatur von $[[o.T0]]$ °C ist [[o.sie]] $[[o.L0]]$ m lang. Bei einer Erwärmung um $[[o.dT]]$ °C dehnt [[o.sie]] sich um $[[o.d]]$ m aus.\n\n'
     'Die lineare Funktion $l$ beschreibt modellhaft die Länge in Abhängigkeit von der Temperatur $T$ ($T$ in °C, $l(T)$ in m).\n\nKreuzen Sie die zutreffende Funktionsgleichung an.',
     'Steigung: Längenänderung pro °C. Der Funktionswert an der Stelle $[[o.T0]]$ muss $[[o.L0]]$ sein.', 'Steigung $\\frac{[[o.d]]}{[[o.dT]]} = [[o.k]]$; [[o.a1A]]')
V = []
for (obj, ihr, sie), L0, T0, (dT, d) in grid([('einer bestimmten Brücke', 'ihrer', 'sie'), ('eines bestimmten Eisenbahngleises', 'seiner', 'es'), ('einer bestimmten Stahlschiene', 'ihrer', 'sie'), ('eines bestimmten Rohrs', 'seiner', 'es')],
                                             [300, 250, 400, 500, 120], [-14, -10, -20, -5, 5], [(25, 0.1), (20, 0.1), (10, 0.03), (40, 0.24), (50, 0.15)]):
    k = round(d / dT, 6)
    q = round(L0 - k * T0, 6)
    sg = lambda v: f'+ {num(v)}' if v >= 0 else f'- {num(-v)}'
    ops = [f'$l(T) = {num(k)} \\cdot T {sg(q)}$', f'$l(T) = {num(k)} \\cdot T + {L0}$', f'$l(T) = {num(k)} \\cdot T {sg(round(L0 + k * T0, 6))}$', f'$l(T) = {num(d)} \\cdot T {sg(round(L0 - d * T0, 6))}$']
    if len(set(ops)) < 4:
        continue
    V.append(dict(obj=obj, ihr=ihr, sie=sie, L0=L0, T0=T0, dT=dT, d=num(d), k=num(k), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 10 Zwei quadratische Funktionen
T = Alt(P + '10', 'zwei-quadratische-funktionen-koeffizienten-vergleichen', 'Zwei quadratische Funktionen', ['typ 1', 'quadratische-funktion', 'parameter', 'koeffizienten'], grade=10, diff=2)
T.gap('a1', 'FA 4.3', 'Gegeben sind die quadratischen Funktionen\n\n$f_1\\colon [-4; 4] \\to \\mathbb{R}, x \\mapsto a \\cdot x^2 + b$ und $f_2\\colon [-4; 4] \\to \\mathbb{R}, x \\mapsto c \\cdot x^2 + d$ mit $a, b, c, d \\in \\mathbb{R}$.\n\n'
      'Der Graph von $f_1$ verläuft durch die Punkte $(0 \\mid [[o.y1]])$ und $(4 \\mid [[o.y2]])$, der Graph von $f_2$ durch die Punkte $(0 \\mid [[o.y3]])$ und $(4 \\mid [[o.y4]])$.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt: $a$ **(1)** $c$ und $b$ **(2)** $d$.',
      '$f(0)$ liefert den konstanten Term; aus $f(4) = 16 \\cdot a + b$ folgt der Koeffizient von $x^2$.', '$a = [[o.a]]$, $c = [[o.c]]$, $b = [[o.y1]]$, $d = [[o.y3]]$: [[o.a1g1a]] und [[o.a1g2a]]')
V = []
SY = ['<', '=', '>']
for a16, c16, b, d in grid([-4, -3, -2, 2, 3, 4, 0, -1], [-4, -2, 2, 4, 1, -3, 0], [-2, 0, 1, 2, 3, 4], [-3, -1, 0, 2, 3]):
    s1 = SY[(a16 > c16) - (a16 < c16) + 1]
    s2 = SY[(b > d) - (b < d) + 1]
    g1 = [s1] + [s for s in SY if s != s1]
    g2 = [s2] + [s for s in SY if s != s2]
    V.append(dict(y1=b, y2=b + a16, y3=d, y4=d + c16, a=frac(Fr(a16, 16)), c=frac(Fr(c16, 16)),
                  a1g1a=f'${g1[0]}$', a1g1b=f'${g1[1]}$', a1g1c=f'${g1[2]}$', a1g2a=f'${g2[0]}$', a1g2b=f'${g2[1]}$', a1g2c=f'${g2[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 11 Medikament (SRDP nur BHS-A)
T = Alt(P + '11', 'medikament-exponentieller-abbau-zeit-berechnen', 'Medikament', ['typ 1', 'exponentialfunktion', 'abnahme', 'logarithmus'], grade=10, diff=2)
T.mc('a1', 'FA 5.2', 'Der Wirkstoff eines Medikaments wird im Körper eines bestimmten Patienten annähernd exponentiell abgebaut. Dabei nimmt die Wirkstoffmenge pro Stunde um $[[o.p]]$ % ab. Zum Zeitpunkt $t = 0$ beträgt die Wirkstoffmenge $[[o.M0]]$ Mikrogramm.\n\n'
     'Kreuzen Sie an, nach welcher Zeit die Wirkstoffmenge auf $[[o.M1]]$ Mikrogramm gesunken ist.', 'Ansatz: $[[o.M1]] = [[o.M0]] \\cdot [[o.q]]^t$, dann logarithmieren.', '$t = \\frac{\\ln([[o.M1]] / [[o.M0]])}{\\ln([[o.q]])}$, also [[o.a1A]]')
V = []
for M0, p, M1 in grid([700, 500, 800, 600, 1000, 400], [8, 5, 10, 12, 15, 6], [100, 200, 50, 150]):
    if M1 >= M0 / 1.5:
        continue
    q = 1 - p / 100
    vals = [math.log(M1 / M0) / math.log(q), (M0 - M1) / (M0 * p / 100), math.log(M0 / M1) / math.log(1 + p / 100), (M0 / M1) / (p / 100) / 10]
    vals = [round(v, 1) for v in vals]
    if len(set(vals)) < 4 or min(abs(vals[0] - v) for v in vals[1:]) < 0.5:
        continue
    o = [f'$t \\approx {dm(v)}$ h' for v in vals]
    V.append(dict(M0=M0, p=p, M1=M1, q=dm(round(q, 2)), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 12 im SRDP-Pool
skip(P + '12', 'im-srdp-pool', 'srdp-fa-halbwertszeit-graph-ablesen')

# ---------------------------------------------------------------- 13 Abkühlung
T = Alt(P + '13', 'abkuehlung-momentane-und-mittlere-aenderungsrate', 'Abkühlung', ['typ 1', 'änderungsrate', 'differenzenquotient', 'ableitung'], grade=11, diff=3)
T.mc2('a1', 'AN 1.3', 'Die differenzierbare Funktion $T$ ordnet der Zeit $t \\geq 0$ die Temperatur $T(t)$ eines Körpers zu ($t$ in h, $T(t)$ in °C). Der Körper kühlt ab, wobei die Abkühlung immer langsamer erfolgt: '
      '$T$ ist streng monoton fallend und der Graph von $T$ ist linksgekrümmt.\n\nEs gilt: $T\'([[o.t1]]) = -[[o.r]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      '$T\'$ ist die momentane Änderungsrate. Bei Linkskrümmung wird $T\'$ größer (die Abkühlung langsamer), daher ist die mittlere Änderungsrate nach $t = [[o.t1]]$ größer als $-[[o.r]]$ und davor kleiner.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for t1, r in grid([1, 2, 3], [15, 12, 20, 8, 10, 6]):
    tr = [f'Zum Zeitpunkt $t = {t1}$ beträgt die momentane Änderungsrate der Temperatur $-{r}$ °C/h.', f'Es gilt: $\\frac{{T({t1 + 2}) - T({t1})}}{{2}} > -{r}$.',
          f'Zum Zeitpunkt $t = {t1 + 1}$ ist die momentane Änderungsrate der Temperatur größer als $-{r}$ °C/h.', f'Es gilt: $T({t1 - 1}) - T({t1}) > {r}$.']
    fa = [f'Zum Zeitpunkt $t = {t1 + 1}$ ist die momentane Änderungsrate der Temperatur kleiner als $-{r}$ °C/h.', f'Die Temperatur des Körpers ist zum Zeitpunkt $t = {t1}$ um ${r}$ °C niedriger als zum Zeitpunkt $t = 0$.',
          f'Im Verlauf der Stunde nach $t = {t1}$ sinkt die Temperatur um genau ${r}$ °C.', f'Es gilt: $\\frac{{T({t1 + 2}) - T({t1})}}{{2}} < -{r}$.', f'Zum Zeitpunkt $t = {t1}$ beträgt die Temperatur des Körpers $-{r}$ °C.']
    for t2, f3 in grid(list(itertools.combinations(tr, 2)), list(itertools.combinations(fa, 3)), n=3):
        V.append(dict(t1=t1, r=r, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 14 Differenzengleichung
T = Alt(P + '14', 'differenzengleichung-glied-durch-startwert', 'Differenzengleichung', ['typ 1', 'differenzengleichung', 'rekursion', 'folge'], grade=10, diff=2)
T.mc('a1', 'AN 1.4', 'Gegeben ist für $n \\in \\mathbb{N}$ die Differenzengleichung $x_{n+1} = [[o.q]] \\cdot x_n [[o.cs]]$ mit dem Startwert $x_0 \\in \\mathbb{R}$.\n\nKreuzen Sie die zutreffende Formel zur Berechnung von $x_{[[o.k]]}$ an.',
     'Setzen Sie die Gleichung mehrfach ineinander ein: $x_1 = [[o.q]] \\cdot x_0 [[o.cs]]$, $x_2 = [[o.q]] \\cdot x_1 [[o.cs]]$ usw.', '[[o.a1A]]')
V = []
for q, c, k in grid([1.2, 1.1, 0.8, 0.9, 1.5, 0.5, 2, 3], [-2, 3, -5, 4, 10, -1], [2, 3]):
    sg = lambda v: f'+ {num(round(v, 6))}' if v >= 0 else f'- {num(round(-v, 6))}'
    f = lambda a, b: f'$x_{k} = {num(round(a, 6))} \\cdot x_0 {sg(b)}$'
    qk = q ** k
    good = c * sum(q ** i for i in range(k))
    ops = [f(qk, good), f(qk, k * c), f(q * k, k * c), f(qk, c * q ** (k - 1))]
    if len(set(ops)) < 4:
        continue
    V.append(dict(q=num(q), cs=sg(c), k=k, a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 15–16 im SRDP-Pool
skip(P + '15', 'im-srdp-pool', 'srdp-an-stammfunktion-aussagen-steigung')
skip(P + '16', 'im-srdp-pool', 'srdp-an-ableitungen-an-markanten-stellen')

# ---------------------------------------------------------------- 17 Benzinverbrauch
T = Alt(P + '17', 'integral-durch-intervalllaenge-interpretieren', 'Benzinverbrauch bei der Fahrt auf einer Landstraße', ['typ 1', 'integral', 'mittelwert', 'interpretation'], grade=12, diff=2)
T.mc('a1', 'AN 4.1', '[[o.ctx]]\n\nDer Ausdruck $V$ wird mithilfe der Formel $V = [[o.expr]]$ berechnet.\n\nKreuzen Sie die zutreffende Interpretation von $V$ im gegebenen Sachzusammenhang an.',
     'Das Integral einer Rate ergibt die Gesamtmenge; dividiert durch die Länge des Intervalls ergibt sich der Mittelwert der Rate.', '[[o.a1A]]')
CTX = [('Maria fährt mit ihrem Auto auf einer Landstraße eine Strecke von $[[L]]$ km. Die Funktion $b$ gibt den momentanen Benzinverbrauch $b(s)$ (in L/km) in Abhängigkeit von der zurückgelegten Strecke $s$ (in km) seit Beginn der Fahrt an.',
        'b(s)', 's', ['den durchschnittlichen Benzinverbrauch (in L/km) während der Fahrt', 'den gesamten Benzinverbrauch (in L) während der Fahrt', 'den momentanen Benzinverbrauch (in L/km) in der Mitte der Strecke', 'den größten momentanen Benzinverbrauch (in L/km) während der Fahrt', 'die Länge der Strecke (in km), die mit einem Liter Benzin gefahren werden kann'], [10, 20, 40, 15]),
       ('In ein Becken fließt $[[L]]$ Minuten lang Wasser. Die Funktion $z$ gibt die momentane Zuflussrate $z(t)$ (in L/min) in Abhängigkeit von der Zeit $t$ (in min) an.',
        'z(t)', 't', ['die durchschnittliche Zuflussrate (in L/min) in diesem Zeitraum', 'die gesamte zugeflossene Wassermenge (in L) in diesem Zeitraum', 'die momentane Zuflussrate (in L/min) zur Hälfte des Zeitraums', 'die größte Zuflussrate (in L/min) in diesem Zeitraum', 'die Zunahme der Zuflussrate (in L/min) in diesem Zeitraum'], [30, 60, 20, 45]),
       ('Die Funktion $p$ beschreibt die momentane elektrische Leistung $p(t)$ (in kW), die ein Haushalt in einem Zeitraum von $[[L]]$ Stunden aufnimmt ($t$ in h).',
        'p(t)', 't', ['die durchschnittliche Leistung (in kW) in diesem Zeitraum', 'die gesamte aufgenommene elektrische Energie (in kWh) in diesem Zeitraum', 'die momentane Leistung (in kW) zur Hälfte des Zeitraums', 'die größte Leistung (in kW) in diesem Zeitraum', 'die Zunahme der Leistung (in kW) in diesem Zeitraum'], [24, 12, 8, 6]),
       ('Die Funktion $n$ beschreibt die momentane Niederschlagsrate $n(t)$ (in mm/h) während eines $[[L]]$ Stunden dauernden Regens ($t$ in h).',
        'n(t)', 't', ['die durchschnittliche Niederschlagsrate (in mm/h) während des Regens', 'die gesamte Niederschlagsmenge (in mm) während des Regens', 'die momentane Niederschlagsrate (in mm/h) zur Hälfte der Regendauer', 'die größte Niederschlagsrate (in mm/h) während des Regens', 'die Zunahme der Niederschlagsrate (in mm/h) während des Regens'], [3, 5, 6, 4])]
V = []
for (ctx, fx, var, I, Ls), e in grid(CTX, range(2)):
    for L in Ls:
        expr = (f'\\frac{{1}}{{{L}}} \\cdot ' if e == 0 else '') + f'\\int_0^{{{L}}} {fx} \\,\\mathrm{{d}}{var}'
        ok = 'Der Ausdruck gibt ' + I[e] + ' an.'
        rest = ['Der Ausdruck gibt ' + x + ' an.' for i, x in enumerate(I) if i != e]
        w = R.sample(rest, 3)
        V.append(dict(ctx=ctx.replace('[[L]]', str(L)), expr=expr, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 18–21 im SRDP-Pool
skip(P + '18', 'im-srdp-pool', 'srdp-an-aussagen-bestimmte-integrale-graph')
skip(P + '19', 'im-srdp-pool', 'srdp-ws-schularbeit-boxplot-staengel-blatt')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-veraenderung-von-zahlen-mittel-spannweite')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-zweistufiges-zufallsexperiment')

# ---------------------------------------------------------------- 22 Auswahlmöglichkeiten
T = Alt(P + '22', 'auswahlmoeglichkeiten-binomialkoeffizient-gewinner', 'Auswahlmöglichkeiten', ['typ 1', 'binomialkoeffizient', 'kombinatorik'], grade=11, diff=2)
T.mc('a1', 'WS 2.4', 'Bei [[o.ctx]] haben $[[o.N]]$ Personen jeweils 1-mal teilgenommen. Als Gewinner/innen werden $[[o.k]]$ Personen nach dem Zufallsprinzip ausgewählt (die Reihenfolge der Auswahl spielt keine Rolle).\n\n'
     'Kreuzen Sie die Anzahl der Möglichkeiten an, diese $[[o.k]]$ Personen auszuwählen.', 'Gesucht ist die Anzahl der $[[o.k]]$-elementigen Teilmengen einer $[[o.N]]$-elementigen Menge.', '$\\binom{[[o.N]]}{[[o.k]]}$, also [[o.a1A]]')
V = []
for ctx, N, k in grid(['einem Preisausschreiben für Jahrestickets im Zoo', 'einem Gewinnspiel eines Radiosenders', 'einer Verlosung von Konzertkarten', 'einem Schulquiz'], [1000, 500, 200, 800, 300, 50, 40, 120], [2, 3]):
    comb, perm = math.comb(N, k), math.perm(N, k)
    vals = [comb, perm, N ** k, N * k]
    if len(set(vals)) < 4 or comb > 10 ** 9:
        continue
    o = [f'${eu(v, 0)}$' for v in vals]
    V.append(dict(ctx=ctx, N=eu(N, 0), k=k, a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 23 Kurzsichtigkeit
T = Alt(P + '23', 'normalverteilung-flaeche-symmetrie-wahrscheinlichkeit', 'Kurzsichtigkeit', ['typ 1', 'normalverteilung', 'dichtefunktion', 'symmetrie'], grade=12, diff=2)
T.mc('a1', 'WS 3.4', 'Die annähernd normalverteilte Zufallsvariable $X$ beschreibt [[o.what]]. Die Dichtefunktion $f$ von $X$ hat an der Stelle $x = [[o.mu]]$ ihr Maximum.\n\n'
     'Der Inhalt des Flächenstücks, das der Graph von $f$ im Intervall $\\lbrack [[o.mu]]; [[o.b]] \\rbrack$ mit der $x$-Achse einschließt, beträgt $[[o.A]]$.\n\nKreuzen Sie den Wert von $[[o.ask]]$ an.',
     'Die Gesamtfläche unter $f$ ist $1$; $f$ ist symmetrisch bezüglich $x = [[o.mu]]$, links und rechts davon liegt jeweils die Fläche $0{,}5$.', '[[o.a1A]]')
V = []
for (what, mu, h), A, ask in grid([('die Anzahl der kurzsichtigen Personen in einer Stichprobe', 2000, 60), ('die Füllmenge von Saftflaschen (in mL)', 500, 6), ('die Masse von Äpfeln einer Ernte (in g)', 180, 25), ('die Körpergröße von Erwachsenen einer Region (in cm)', 172, 12), ('die Anzahl der Sechsen bei vielen Würfen', 300, 20)],
                                  [0.46, 0.34, 0.41, 0.48, 0.3, 0.25, 0.44, 0.38], range(4)):
    b, a = mu + h, mu - h
    P_ = [(f'P(X \\geq {b})', 0.5 - A), (f'P(X \\leq {a})', 0.5 - A), (f'P({a} \\leq X \\leq {b})', 2 * A), (f'P(X \\leq {b})', 0.5 + A)][ask]
    vals = [P_[1]] + [v for v in [0.5 - A, 2 * A, 0.5 + A, 1 - A, A] if abs(v - P_[1]) > 1e-9]
    vals = [round(v, 2) for v in vals[:4]]
    if len(set(vals)) < 4:
        continue
    V.append(dict(what=what, mu=mu, b=b, A=dm(A), ask=P_[0], a1A=f'${dm(vals[0])}$', a1B=f'${dm(vals[1])}$', a1C=f'${dm(vals[2])}$', a1D=f'${dm(vals[3])}$'))
T.write(V)

# ---------------------------------------------------------------- 24 im SRDP-Pool
skip(P + '24', 'im-srdp-pool', 'srdp-ws-binomial-p-und-sigma-aus-erwartungswert')
