"""Mathago Grundlagen (Teil-B-Aufgaben mit Teil-A-Kompetenzen) und Regression (BHS Teil B):
B_283, B_105, B_266, B_172, B_291, B_026, B_036; B_093, B_236, B_346, B_304, B_135, B_193, B_374."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

# ================================================================ Grundlagen (Format Teil A wie bisherige Teil-B-Grundlagen)
G = Gen('Grundlagen', fmt='BHS_TEIL_A', grade=10, seed=12301)
R = G.R


def u(x, unit, d=2):
    return f'$\\approx {r(x, d)}$ {unit}'


def pc(x, d=2):
    return f'$\\approx {r(x, d)}\\,\\%$'


V = []
for n1, p1, n2, p2 in G.grid([8000, 6000, 10000, 5000, 12000], [2.2, 2.5, 1.9, 2.8], [200, 300, 500, 400, 150], [1.7, 1.2, 1.5, 0.9], n=200):
    e1, e2 = n1 * p1, n2 * p2
    addmc(V, [pc(100 * e2 / (e1 + e2)), pc(100 * n2 / (n1 + n2)), pc(100 * e2 / e1), pc(100 * p2 / (p1 + p2), 1)], n1=num(n1), p1=dm(p1, 2), n2=n2, p2=dm(p2, 2))
G.mc('ebooks-einnahmenanteil-prozent', 'B_283', 'Bücherwurm', 1, 2, ['prozent', 'anteil'], V, 6, 'Bücherwurm', ['A1 1.5'],
     '''Eine Autorin verkauft von einem Roman $[[o.n1]]$ gebundene Exemplare und $[[o.n2]]$ E-Books. Pro verkauftem gebundenen Exemplar nimmt sie € $[[o.p1]]$ ein, pro E-Book nur € $[[o.p2]]$.

Kreuzen Sie den Prozentanteil der Einnahmen aus dem E-Book-Verkauf an den Gesamteinnahmen an.''',
     'Der Anteil an der Stückzahl ist nicht der Anteil an den Einnahmen: Einnahmen getrennt berechnen.',
     '$\\frac{[[o.n2]] \\cdot [[o.p2]]}{[[o.n1]] \\cdot [[o.p1]] + [[o.n2]] \\cdot [[o.p2]]}$ [[o.A]]')

V = []
for Q, c in G.grid([1390, 1200, 950, 1600, 800, 2100], [0.13, 0.2, 0.08, 0.15, 0.11], n=30):
    t = Q * 1000 * c * 86400 / 1e9
    addmc(V, [u(t, 't'), u(t / 1000, 't', 4), u(Q * c * 86400 / 1e9, 't', 5), u(t * 24, 't', 1)], Q=num(Q), c=dm(c))
G.mc('fluss-ammonium-tonnen-pro-tag', 'B_105', 'Ammonium im Fluss', 2, 3, ['einheiten', 'umrechnen'], V, 9, 'Ammonium im Fluss', ['A1 1.3'],
     '''An einer bestimmten Stelle eines Flusses beträgt der Durchfluss $[[o.Q]]$ m³/s. Der mittlere Ammoniumgehalt beträgt $[[o.c]]$ mg/L.

Kreuzen Sie die Menge an Ammonium an, die pro Tag an dieser Stelle durchfließt.''',
     '$1$ m³ $= 1\\,000$ L, $1$ Tag $= 86\\,400$ s, $1$ t $= 10^9$ mg.',
     '$[[o.Q]] \\cdot 1\\,000 \\cdot [[o.c]] \\cdot 86\\,400$ mg, das sind [[o.A]].')

V = []
for MB, rate, dr in G.grid([500, 800, 1200, 300, 2000], [3, 4, 5, 2, 8], [10, 20, 25, 15], n=100):
    s = MB * 8 / rate
    hh, rem = divmod(round(s), 3600)
    mm, ss = divmod(rem, 60)
    tt = lambda h, m, x: (f'${h}$ h ' if h else '') + f'${m}$ min ${x}$ s'
    s2 = MB / rate
    h2, rem2 = divmod(round(s2), 3600)
    m2, x2 = divmod(rem2, 60)
    s3 = MB * 8 * rate
    h3, rem3 = divmod(round(s3 / 60), 3600)
    m3, x3 = divmod(rem3, 60)
    g1 = [tt(hh, mm, ss), tt(h2, m2, x2), tt(h3, m3, x3)]
    g2 = [f'$\\approx {r(1 / (1 - dr / 100), 3)}$', f'${r(1 + dr / 100, 2)}$', f'${r(1 - dr / 100, 2)}$']
    addgap(V, g1, g2, MB=num(MB), rate=rate, dr=dr)
G.gap('download-dauer-faktor', 'B_266', 'Datenübertragung', 1, 3, ['einheiten', 'indirekte-proportionalitaet'], V, 9, 'Datenübertragung', ['A1 1.3', 'A2 2.6'],
      f'''Der Download einer $[[o.MB]]$ MByte großen Datei wird mit einer Datenübertragungsrate von $[[o.rate]]$ MBit/s durchgeführt ($1$ Byte $= 8$ Bit).

{GAPTXT}

Der Download dauert **(1)**; sinkt die Datenübertragungsrate um $[[o.dr]]\\,\\%$, so erhöht sich die Downloadzeit um den Faktor **(2)**.''',
      'Zeit $= \\frac{\\text{Datenmenge in MBit}}{\\text{Rate}}$. Zeit und Rate sind indirekt proportional.',
      '(1) $\\frac{[[o.MB]] \\cdot 8}{[[o.rate]]}$ s, also [[o.g1a]]; (2) Faktor $\\frac{1}{1 - [[o.dr]] / 100}$: [[o.g2a]]')

V = []
for L, d, N in G.grid([2, 3, 1.5, 2.5], [0.9, 0.8, 1, 0.7, 1.2], [1, 2, 5, 3], n=80):
    Vb = math.pi * (d / 2) ** 2 * L
    p = Vb * N * 1e6 / 1e12 * 100
    addmc(V, [f'$\\approx {r(p * 1e4, 3)} \\cdot 10^{{-4}}\\,\\%$', f'$\\approx {r(p * 1e4 * 4, 3)} \\cdot 10^{{-4}}\\,\\%$', f'$\\approx {r(p * 1e7, 3)} \\cdot 10^{{-4}}\\,\\%$',
              f'$\\approx {r(p * 1e4 / 100, 3)} \\cdot 10^{{-4}}\\,\\%$'], L=dm(L), d=dm(d), N=N)
G.mc('milchsaeurebakterien-volumenanteil', 'B_172', 'Bakterien', 2, 3, ['volumen', 'zylinder', 'gleitkommadarstellung'], V, 10, 'Bakterien', ['A2 2.5', 'A1 1.2'],
     '''Milchsäurebakterien sind annähernd zylinderförmig mit einer Länge von ca. $[[o.L]]$ µm und einem Durchmesser von ca. $[[o.d]]$ µm. In $1$ ml saurer Milch wurden ca. $[[o.N]]$ Million(en) Bakterien gemessen.

Kreuzen Sie an, wie viel Prozent des Gesamtvolumens der Milch die Bakterien einnehmen.''',
     'Zylindervolumen $V = r^2 \\pi h$; $1$ ml $= 1$ cm³ $= 10^{12}$ µm³.',
     'Volumen aller Bakterien geteilt durch $10^{12}$ µm³, mal $100$: [[o.A]].')

FIB = [(144, 89), (89, 55), (233, 144), (55, 34), (377, 233), (610, 377), (987, 610), (34, 21)]
V = []
for (a, b), k in G.grid(FIB, [4, 3, 5, 6], n=32):
    sides = [b]
    x, y = a, b
    while len(sides) < k:
        x, y = y, x - y
        sides.append(y)
    L = math.pi / 2 * sum(sides)
    addmc(V, [u(L, 'cm', 1), u(math.pi * sum(sides), 'cm', 1), u(math.pi / 4 * sum(sides), 'cm', 1), u(math.pi / 2 * sum(sides[:-1]) + sides[-1], 'cm', 1)],
          a=a, b=b, k=k, rom=['I bis III', 'I bis IV', 'I bis V', 'I bis VI'][k - 3])
G.mc('goldene-spirale-laenge', 'B_291', 'Goldener Schnitt', 2, 3, ['kreisbogen', 'goldener-schnitt'], V, 29, 'Goldener Schnitt', ['A2 2.5'],
     '''Ein Goldenes Rechteck mit den Seitenlängen $a = [[o.a]]$ cm und $b = [[o.b]]$ cm wird fortlaufend durch Abtrennen eines Quadrats geteilt: Quadrat I hat die Seitenlänge $b$, jedes weitere Quadrat die Seitenlänge, die vom Rest übrig bleibt. In jedem Quadrat wird ein Viertelkreis mit der Quadratseite als Radius gezeichnet; so entsteht eine Goldene Spirale.

Kreuzen Sie die Länge der Spirale für die Quadrate [[o.rom]] an.''',
     'Seitenlängen: $b$, $a - b$, … Jeder Viertelkreisbogen hat die Länge $\\frac{1}{4} \\cdot 2 r \\pi$.',
     'Summe der Viertelkreisbögen $\\frac{\\pi}{2} \\cdot (r_1 + r_2 + \\dots)$: [[o.A]].')

V = []
for n, A in G.grid([5, 6, 7, 8, 4], [1, 2, 3, 4, 1.5], n=25):
    s = sum((-0.5) ** i for i in range(n))
    sw = sum(0.5 ** i for i in range(0, n, 2))
    addmc(V, [f'$\\approx {r(A * math.pi * s, 3)}$ dm²', f'$\\approx {r(A * math.pi * sw, 3)}$ dm²', f'$\\approx {r(A * math.pi / 2, 3)}$ dm²',
              f'$\\approx {r(A * math.pi * (1 - s) + A * math.pi * 0.5 ** n, 3)}$ dm²'], n=n, At=dm(A), Apie=('\\pi' if A == 1 else f'{dm(A)}\\pi'))
G.mc('herzmuster-flaechen-halbierung', 'B_026', 'Aufgaben mit Herz', 2, 3, ['flaecheninhalt', 'geometrische-folge'], V, 30, 'Aufgaben mit Herz', ['A2 2.5'],
     '''Ein Druckmuster besteht aus $[[o.n]]$ ineinanderliegenden Herzen. Das größte Herz hat den Flächeninhalt $[[o.Apie]]$ dm², jedes weitere Herz hat den halben Flächeninhalt des vorigen. Die Herzen sind abwechselnd schwarz und weiß gefärbt, beginnend mit dem größten Herz in Schwarz; jedes Herz verdeckt die inneren Teile des vorigen.

Kreuzen Sie den Flächeninhalt der insgesamt sichtbaren schwarzen Fläche an.''',
     'Sichtbar Schwarz: größtes Herz minus zweites plus drittes minus viertes …',
     '$[[o.Apie]] \\cdot (1 - \\frac{1}{2} + \\frac{1}{4} - \\dots)$ mit $[[o.n]]$ Summanden: [[o.A]].')

V = []
for h in [16, 12, 10, 14, 18, 20, 8, 15, 9, 11, 13, 17, 19, 21, 22, 24, 25, 6, 7, 5, 30, 28, 26]:
    rr = math.sqrt(3) * h
    addmc(V, [u(math.pi * rr * rr, 'm²', 1), u(math.pi * 4 * h * h, 'm²', 1), u(math.pi * h * h, 'm²', 1), u(math.pi * 2 * h * h, 'm²', 1)], h=h)
G.mc('kuppel-basiskreis-flaeche', 'B_036', 'Veranstaltungszentrum', 2, 2, ['pythagoras', 'kreis'], V, 30, 'Veranstaltungszentrum', ['A2 2.5'],
     '''Ein Gebäude hat eine aufgesetzte Kuppel in Form eines Kugelsegments. Die Höhe $h$ der Kuppel entspricht dem halben Kugelradius $R$, also $R = 2h$. $r$ ist der Radius des Basiskreises der Kuppel; der Mittelpunkt der Kugel liegt um $R - h = h$ unter dem Basiskreis.

Kreuzen Sie den Flächeninhalt des Basiskreises für eine Kuppelhöhe von $h = [[o.h]]$ m an.''',
     'Pythagoras: $r^2 + h^2 = R^2 = (2h)^2$.',
     '$r^2 = 3h^2$, Fläche $= r^2 \\pi = 3 \\cdot [[o.h]]^2 \\cdot \\pi$: [[o.A]].')

# ================================================================ Regression
G2 = Gen('Regression', fmt='BHS_TEIL_B', grade=12, seed=12302)
R2 = G2.R
C_LIN = ['B-HAK 5.2', 'B-HUM 5.2', 'B-HTL 5.4', 'B-BAFEP 5.1']
C_POLY = ['B-HAK 5.2', 'B-HUM 5.2', 'B-HTL 5.5', 'B-BAFEP 5.1']
C_KORR = ['B-HAK 5.3', 'B-HUM 5.3', 'B-HTL 5.4']


def gauss(M, y):
    n = len(M)
    A = [row[:] + [y[i]] for i, row in enumerate(M)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(A[i][c]))
        A[c], A[p] = A[p], A[c]
        for i in range(n):
            if i != c:
                f = A[i][c] / A[c][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]


def polyfit(xs, ys, deg):
    """Koeffizienten absteigend."""
    M = [[sum(x ** (i + j) for x in xs) for j in range(deg + 1)] for i in range(deg + 1)]
    y = [sum(yy * x ** i for x, yy in zip(xs, ys)) for i in range(deg + 1)]
    return gauss(M, y)[::-1]


def peval(cs, x):
    return sum(c * x ** (len(cs) - 1 - i) for i, c in enumerate(cs))


def corr(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


def lineq(m, q, f='y', v='x', dm_=3, dq=2):
    return f'${f} = {ptex([round(m, dm_), round(q, dq)], v)}$'


def tbl(xlab, ylab, xs, pre, n):
    return tablefig([xlab] + [str(x).replace('.', ',') for x in xs], [[ylab] + [f'$[[o.{pre}{i}]]$' for i in range(n)]])


# ---------------------------------------------------------------- B_093 Besucherzahlen (lineare Ausgleichsfunktion, Prognose)
V = []
for _ in range(60):
    q, m = R2.choice([520, 480, 600, 450]), R2.choice([-24, -20, -28, -16, -30])
    ys = [round(q + m * t + R2.uniform(-35, 35)) for t in range(10)]
    mm, qq = polyfit(list(range(10)), ys, 1)
    g1 = [lineq(mm, qq, 'f(t)', 't', 2), lineq(qq / 100, mm * 100, 'f(t)', 't', 2), lineq(mm, ys[0], 'f(t)', 't', 2)]
    g2 = [f'$\\approx {round(peval([mm, qq], 11))}\\,000$', f'$\\approx {round(peval([mm, qq], 9))}\\,000$', f'$\\approx {round(peval([mm, ys[0]], 11))}\\,000$']
    addgap(V, g1, g2, **{f'y{i}': ys[i] for i in range(10)})
G2.gap('messe-besucher-ausgleichsgerade-prognose', 'B_093', 'CeBIT', 1, 3, ['regression', 'lineare-funktion', 'prognose'], V, 4, 'CeBIT', C_LIN,
       f'''Die nachstehende Tabelle zeigt die Besucherzahlen einer Messe (in $1\\,000$) für die Jahre 2004 bis 2013. Es wird ein linearer Zusammenhang angenommen; $t = 0$ entspricht dem Jahr 2004.

{GAPTXT}

Die lineare Ausgleichsfunktion lautet **(1)**; nach diesem Modell werden im Jahr 2015 **(2)** Besucher/innen erwartet.''',
       'Lineare Regression mit Technologie, $t$-Werte $0$ bis $9$. Das Jahr 2015 entspricht $t = 11$.',
       '(1) [[o.g1a]]; (2) $f(11)$ [[o.g2a]]', figs=tbl('Jahr', 'Besucher in 1 000', list(range(2004, 2014)), 'y', 10))

# ---------------------------------------------------------------- B_236 IQ und Selbstbewusstsein
V = []
for _ in range(60):
    xs = R2.sample(range(88, 124), 10)
    ys = [max(1, min(5, round(0.1 * (x - 100) + 3 + R2.uniform(-1.2, 1.2)))) for x in xs]
    m, q = polyfit(xs, ys, 1)
    if m <= 0:
        continue
    x0 = R2.choice([110, 115, 95, 105])
    g1 = [lineq(m, q, 'y', 'x', 4), lineq(1 / m if m else 0, -q / m, 'y', 'x', 4), lineq(m, sum(ys) / 10, 'y', 'x', 4)]
    g2 = [f'$\\approx {r(peval([m, q], x0), 2)}$', f'$\\approx {r(peval([m, sum(ys) / 10], x0), 2)}$', f'$\\approx {r(x0 * m, 2)}$']
    addgap(V, g1, g2, iq=x0, **{f'x{i}': xs[i] for i in range(10)}, **{f'y{i}': ys[i] for i in range(10)})
G2.gap('iq-selbstbewusstsein-regressionsgerade', 'B_236', 'Intelligenzquotient', 1, 3, ['regression', 'lineare-funktion'], V, 4, 'Intelligenzquotient', C_LIN,
       f'''Eine Gruppe von $10$ Schülerinnen und Schülern machte einen Intelligenztest und füllte einen Fragebogen zum Selbstbewusstsein aus (je höher die Punktezahl, desto größer das Selbstbewusstsein). Die Ergebnisse stehen in der nachstehenden Tabelle.

{GAPTXT}

Die Regressionsgerade lautet **(1)**; für einen IQ von $[[o.iq]]$ liefert das Modell ein Selbstbewusstsein von **(2)**.''',
       'Lineare Regression mit Technologie: $x$ … IQ-Punkte, $y$ … Selbstbewusstsein.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]',
       figs=tablefig(['IQ-Punkte x'] + [f'[[o.x{i}]]' for i in range(10)], [['Selbstbewusstsein y'] + [f'[[o.y{i}]]' for i in range(10)]]))

# ---------------------------------------------------------------- B_346 LED-Lampen
V = []
XS = [3, 4, 5, 6, 9.5, 11, 17]
for _ in range(60):
    k, d = R2.choice([60, 55, 65, 70]), R2.choice([-20, 0, 20, -40])
    ys = [round((k * x + d + R2.uniform(-40, 40)) / 10) * 10 for x in XS]
    m, q = polyfit(XS, ys, 1)
    x0 = R2.choice([15, 13, 20, 8])
    g1 = [lineq(m, q, 'f(x)', 'x', 2), lineq(m, 0, 'f(x)', 'x', 2), lineq((ys[-1] - ys[0]) / (XS[-1] - XS[0]), ys[0] - 3 * (ys[-1] - ys[0]) / (XS[-1] - XS[0]), 'f(x)', 'x', 2)]
    g2 = [f'$\\approx {round(peval([m, q], x0))}$ Lumen', f'$\\approx {round(m * x0)}$ Lumen', f'$\\approx {round(peval([m, q], x0) * 1.15)}$ Lumen']
    addgap(V, g1, g2, x0=x0, **{f'y{i}': ys[i] for i in range(7)})
G2.gap('led-lichtstrom-lineare-regression', 'B_346', 'LED-Lampen', 1, 3, ['regression', 'lineare-funktion'], V, 6, 'LED-Lampen', C_LIN,
       f'''Für LED-Lampen verschiedener Leistung ist in der nachstehenden Tabelle der jeweilige Lichtstrom angegeben. Der Lichtstrom soll in Abhängigkeit von der Leistung durch eine lineare Regressionsfunktion $f$ beschrieben werden.

{GAPTXT}

Die Regressionsfunktion lautet **(1)**; für eine $[[o.x0]]$-Watt-LED-Lampe ist ein Lichtstrom von **(2)** zu erwarten.''',
       'Lineare Regression mit Technologie ($x$ … Leistung in W, $f(x)$ … Lichtstrom in Lumen).',
       '(1) [[o.g1a]]; (2) [[o.g2a]]', figs=tbl('Leistung in Watt', 'Lichtstrom in Lumen', XS, 'y', 7))

# ---------------------------------------------------------------- B_304 Marketingausgaben (Korrelation, Regression)
V = []
for _ in range(80):
    xs = [R2.randint(10, 28) for _ in range(10)]
    a, b = R2.choice([4, 5, 3.5, 6]), R2.choice([100, 90, 110, 80])
    ys = [round(a * x + b + R2.uniform(-15, 15)) for x in xs]
    rr = corr(xs, ys)
    m, q = polyfit(xs, ys, 1)
    if rr < 0.5:
        continue
    g1 = [f'$r \\approx {r(rr, 3)}$', f'$r \\approx {r(rr * rr, 3)}$', f'$r \\approx {r(-rr, 3)}$']
    g2 = [lineq(m, q, 'U', 'M', 3), lineq(1 / m, -q / m, 'U', 'M', 3), lineq(m, sum(ys) / 10, 'U', 'M', 3)]
    addgap(V, g1, g2, **{f'x{i}': xs[i] for i in range(10)}, **{f'y{i}': ys[i] for i in range(10)})
G2.gap('marketing-umsatz-korrelation-regression', 'B_304', 'Marketingausgaben', 2, 3, ['regression', 'korrelation'], V, 6, 'Marketingausgaben', C_KORR + ['B-HAK 5.2'],
       f'''Eine Handelskette vergleicht die monatlichen Marketingausgaben $M$ mit den Umsätzen $U$ von $10$ aufeinanderfolgenden Monaten (Beträge in $1\\,000$ Euro).

{GAPTXT}

Der Korrelationskoeffizient beträgt **(1)**; die Regressionsgerade, die den Umsatz in Abhängigkeit von den Marketingausgaben beschreibt, lautet **(2)**.''',
       'Lineare Regression mit Technologie: $M$ ist die unabhängige, $U$ die abhängige Variable.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]',
       figs=tablefig(['Monat'] + [str(i) for i in range(1, 11)], [['Marketingausgaben'] + [f'[[o.x{i}]]' for i in range(10)], ['Umsatz'] + [f'[[o.y{i}]]' for i in range(10)]]))

# ---------------------------------------------------------------- B_135 Jahresumsatz (quadratische Regression)
V = []
TS = [1, 5, 9, 13, 17, 21]
for _ in range(60):
    a, b, c = R2.choice([0.02, 0.025, 0.015, 0.03]), R2.choice([-0.3, -0.25, -0.35, -0.2]), R2.choice([14, 15, 13, 12])
    ys = [round(a * t * t + b * t + c + R2.uniform(-0.4, 0.4), 1) for t in TS]
    cs = polyfit(TS, ys, 2)
    lab = lambda k: f'$E(t) = {ptex([round(x, 4) for x in k], "t")}$'
    m, q = polyfit(TS, ys, 1)
    addmc(V, [lab(cs), lab([cs[0], -cs[1], cs[2]]), lab([0, m, q]), lab([cs[0] * 10, cs[1], cs[2]])], **{f'y{i}': dm(ys[i]) for i in range(6)})
G2.mc('jahresumsatz-quadratische-regression', 'B_135', 'Jahresumsatz', 1, 3, ['regression', 'quadratische-funktion'], V, 19, 'Jahresumsatz', C_POLY,
      '''Ein Unternehmen erzielt in den Jahren nach seiner Gründung die in der nachstehenden Tabelle angegebenen Jahresumsätze ($t$ … Jahre nach der Gründung, $E(t)$ … Erlös in Millionen Euro).

Kreuzen Sie die Polynomfunktion 2. Grades an, die man mithilfe der Regression erhält (Koeffizienten gerundet).''',
      'Quadratische Regression mit Technologie.',
      'Die Regression liefert [[o.A]].', figs=tbl('t in a', 'E(t) in Mio. €', TS, 'y', 6))

# ---------------------------------------------------------------- B_193 Reisekosten (kubische Regression, Prognose)
V = []
XK = [60, 190, 317, 572, 647, 770]
for _ in range(60):
    k = R2.choice([0.18, 0.2, 0.22, 0.16])
    ys = [round(70 * (1 - math.exp(-x / 350)) * (1 + k * R2.uniform(-0.15, 0.15)) + 5, 1) for x in XK]
    cs = polyfit(XK, ys, 3)
    x0 = R2.choice([400, 250, 500, 450, 700])
    c1 = polyfit(XK, ys, 1)
    c2 = polyfit(XK, ys, 2)
    vals = [peval(cs, x0), peval(c1, x0), peval(c2, x0), peval(cs, x0 / 10)]
    if abs(vals[0] - vals[2]) < 0.15:
        continue
    addmc(V, [f'€ $\\approx {r(v, 2)}$' for v in vals], x0=x0, **{f'y{i}': dm(ys[i], 2) for i in range(6)})
G2.mc('bahntarif-kubische-regression-prognose', 'B_193', 'Reisekosten', 2, 3, ['regression', 'polynomfunktion', 'prognose'], V, 20, 'Reisekosten', C_POLY,
      '''In der nachstehenden Tabelle sind Bahntarife $T$ in Euro für verschiedene Strecken $x$ in km angegeben. Die Abhängigkeit des Tarifs von der Strecke soll durch eine Polynomfunktion 3. Grades beschrieben werden, die mittels Regressionsrechnung bestimmt wird.

Kreuzen Sie den Tarif an, den dieses Modell für eine Strecke von $[[o.x0]]$ km liefert.''',
      'Kubische Regression mit Technologie, dann den Funktionswert an der Stelle $[[o.x0]]$ berechnen.',
      'Die kubische Regressionsfunktion liefert $T([[o.x0]])$ [[o.A]].', figs=tbl('Strecke x in km', 'Tarif T in €', XK, 'y', 6))

# ---------------------------------------------------------------- B_374 Arbeitsspeicher (exponentielle Regression)
V = []
JS = [1984, 1990, 1997, 2000, 2005, 2013]
for _ in range(60):
    a, b = R2.choice([2, 3, 1.5]), R2.choice([1.6, 1.55, 1.65, 1.5])
    ys = [round(a * b ** (j - 1984) * math.exp(R2.uniform(-0.5, 0.5)), 0) for j in JS]
    ys = [max(1, y) for y in ys]
    ts = [j - 1984 for j in JS]
    m, q = polyfit(ts, [math.log(y) for y in ys], 1)
    A, B = math.exp(q), math.exp(m)
    yr = R2.choice([2020, 2018, 2022])
    gb = A * B ** (yr - 1984) / 2 ** 20
    m2, q2 = polyfit(ts, ys, 1)
    addmc(V, [f'$\\approx {r(gb, 1)}$ GB', f'$\\approx {r(gb * 1024, 0)}$ GB', f'$\\approx {r(A * B ** (2013 - 1984) / 2 ** 20, 2)}$ GB', f'$\\approx {r(gb / 1024, 4)}$ GB'],
          yr=yr, **{f'y{i}': num(int(ys[i])) for i in range(6)})
G2.mc('arbeitsspeicher-exponentielle-regression', 'B_374', 'Computerspiele', 2, 3, ['regression', 'exponentialfunktion', 'prognose'], V, 20, 'Computerspiele', C_POLY,
      '''Die nachstehende Tabelle zeigt die Größe des Arbeitsspeichers (in Kilobyte) verschiedener Spielkonsolen. Für die Daten wird eine exponentielle Ausgleichsfunktion erstellt; $t = 0$ entspricht dem Jahr 1984.

Kreuzen Sie die auf Basis dieser Ausgleichsfunktion zu erwartende Größe des Arbeitsspeichers im Jahr $[[o.yr]]$ in Gigabyte an ($1$ GB $= 2^{20}$ kB).''',
      'Exponentielle Regression mit Technologie ($f(t) = a \\cdot b^t$), dann $f([[o.yr]] - 1984)$ in GB umrechnen.',
      'Mit der exponentiellen Ausgleichsfunktion ergibt sich [[o.A]].', figs=tbl('Jahr', 'Arbeitsspeicher in kB', JS, 'y', 6))
