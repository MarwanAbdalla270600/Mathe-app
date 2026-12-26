"""Mathago Investitionsrechnung und Angebot/Nachfrage (BHS Teil B, Cluster HAK/HUM): B_296, B_306, B_324,
B_276, B_218, B_207, B_190, B_200."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Investitionsrechnung', fmt='BHS_TEIL_B', grade=12, seed=11701)
R = G.R
C_INV = ['B-HAK 3.6']
C_MARKT = ['B-HAK 4.5']


def E(x, d=2):
    s = f'{x:,.{d}f}'.replace(',', 'X').replace('.', '{,}').replace('X', '\\,')
    return f'€ ${s}$'


def P(x, d=2):
    return f'$\\approx {r(100 * x, d)}\\,\\%$'


def solve(f, lo, hi):
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- B_296 Kapitalwert mit Restwert
V = []
for A, E0, In, W, n, i in G.grid([80000, 65000, 120000, 95000], [6000, 4500, 8000], [26000, 21000, 34000, 30000], [9000, 7500, 11000],
                                 [5, 6, 4], [4, 5, 3.5, 6], n=160):
    q = 1 + i / 100
    ann = sum((In - W) / q ** t for t in range(1, n + 1))
    C = -A - E0 + ann + 0.4 * A / q ** n
    addmc(V, [E(C, 0), E(-A - E0 + ann + 0.4 * A, 0), E(-A + ann + 0.4 * A / q ** n, 0), E(-A - E0 + n * (In - W) + 0.4 * A / q ** n, 0)],
          Ak=E(A, 0), E0=E(E0, 0), In=E(In, 0), W=E(W, 0), n=n, i=dm(i))
G.mc('maschine-kapitalwert-restwert', 'B_296', 'Neue Produktionsanlage', 2, 5, ['investitionsrechnung', 'kapitalwert', 'barwert'], V, 5,
     'Neue Produktionsanlage', C_INV,
     '''Ein Unternehmen überlegt, eine Produktionsanlage um [[o.Ak]] anzuschaffen. Zum Zeitpunkt der Anschaffung fallen zusätzlich einmalige Kosten für Aufbau und Einschulung in Höhe von [[o.E0]] an.

Während der Nutzungsdauer von $[[o.n]]$ Jahren werden jeweils am Jahresende Einnahmen von [[o.In]] und Ausgaben für Wartung und Personal von [[o.W]] erwartet. Am Ende der Nutzungsdauer kann die Anlage um $40\\,\\%$ des Anschaffungspreises verkauft werden.

Kreuzen Sie den Kapitalwert dieser Investition bei einem Kalkulationszinssatz von $[[o.i]]\\,\\%$ p. a. an.''',
     'Kapitalwert $=$ Summe der Barwerte aller Zahlungen: Auszahlungen zum Zeitpunkt $0$ negativ, Nettorückflüsse und Restwert abgezinst.',
     '$C_0 = -$[[o.Ak]] $-$ [[o.E0]] $+ \\sum_{t=1}^{[[o.n]]} \\frac{\\text{Einnahmen} - \\text{Ausgaben}}{q^t} + \\frac{0{,}4 \\cdot \\text{Anschaffungspreis}}{q^{[[o.n]]}}$ mit $q = 1 + \\frac{[[o.i]]}{100}$, das sind [[o.A]].')

# ---------------------------------------------------------------- B_306 Kapitalwert und modifizierter interner Zinssatz
V = []
for A, r1, r2, r3, r4, i in G.grid([50000, 42000, 60000], [12000, 15000, 9000], [16000, 14000, 18000], [17000, 20000, 15000], [13000, 11000, 19000],
                                   [3, 4, 5, 6], n=160):
    q = 1 + i / 100
    rs = [r1, r2, r3, r4]
    C = -A + sum(x / q ** (t + 1) for t, x in enumerate(rs))
    addmc(V, [E(C, 0), E(-A + sum(x / q ** t for t, x in enumerate(rs)), 0), E(-A + sum(rs) / q ** 4, 0), E(-A + sum(rs) / q, 0)],
          Ak=E(A, 0), r1=E(r1, 0), r2=E(r2, 0), r3=E(r3, 0), r4=E(r4, 0), i=dm(i))
FIG306 = tablefig(['Jahr', '0', '1', '2', '3', '4'], [['Zahlung', '$-$[[o.Ak]]', '[[o.r1]]', '[[o.r2]]', '[[o.r3]]', '[[o.r4]]']])
G.mc('investition-kapitalwert-rueckfluesse', 'B_306', 'Investitionsentscheidung', 2, 4, ['investitionsrechnung', 'kapitalwert', 'barwert'], V, 9,
     'Investitionsentscheidung', C_INV,
     '''Für eine Investition werden die in der nachstehenden Tabelle angegebenen Zahlungen (jeweils am Jahresende, Anschaffung zum Zeitpunkt $0$) erwartet.

Kreuzen Sie den Kapitalwert dieser Investition bei einem Kalkulationszinssatz von $[[o.i]]\\,\\%$ p. a. an.''',
     'Jeden Rückfluss um so viele Jahre abzinsen, wie er vom Zeitpunkt $0$ entfernt ist, und die Anschaffungsauszahlung abziehen.',
     '$C_0 = -A + \\frac{R_1}{q} + \\frac{R_2}{q^2} + \\frac{R_3}{q^3} + \\frac{R_4}{q^4}$ mit $q = 1 + \\frac{[[o.i]]}{100}$, das sind [[o.A]].', figs=FIG306)

V = []
for A, r1, r2, r3, r4, rr in G.grid([50000, 42000, 60000], [12000, 15000, 9000], [16000, 14000, 18000], [17000, 20000, 15000], [13000, 11000, 19000],
                                    [2, 2.5, 3, 3.5], n=160):
    q = 1 + rr / 100
    rs = [r1, r2, r3, r4]
    EW = sum(x * q ** (3 - t) for t, x in enumerate(rs))
    if EW <= A:
        continue
    m = (EW / A) ** 0.25 - 1
    addmc(V, [P(m), P((sum(rs) / A) ** 0.25 - 1), P(sum(x * q ** (4 - t) for t, x in enumerate(rs)) / A - 1), P((EW / A - 1) / 4)],
          Ak=E(A, 0), r1=E(r1, 0), r2=E(r2, 0), r3=E(r3, 0), r4=E(r4, 0), rr=dm(rr))
G.mc('investition-modifizierter-interner-zinssatz', 'B_306', 'Investitionsentscheidung', 3, 4,
     ['investitionsrechnung', 'modifizierter-interner-zinssatz', 'endwert'], V, 9, 'Investitionsentscheidung', C_INV,
     '''Bei einer anderen Investition werden zum Zeitpunkt $0$ [[o.Ak]] ausgezahlt. Am Ende der Jahre $1$ bis $4$ fließen [[o.r1]], [[o.r2]], [[o.r3]] und [[o.r4]] zurück. Die Rückflüsse können zu $[[o.rr]]\\,\\%$ p. a. wiederveranlagt werden.

Kreuzen Sie den modifizierten internen Zinssatz (MIRR) dieser Investition an.''',
     'Endwert aller Rückflüsse am Ende von Jahr $4$ mit dem Wiederveranlagungszinssatz berechnen; dann $A \\cdot (1 + \\text{MIRR})^4 = \\text{Endwert}$.',
     'Endwert $= R_1 \\cdot q^3 + R_2 \\cdot q^2 + R_3 \\cdot q + R_4$ mit $q = 1 + \\frac{[[o.rr]]}{100}$; $\\text{MIRR} = \\sqrt[4]{\\frac{\\text{Endwert}}{A}} - 1$ [[o.A]].')
merge('BHS_TEIL_B', ['investition-kapitalwert-rueckfluesse', 'investition-modifizierter-interner-zinssatz'])

# ---------------------------------------------------------------- B_324 Tabelle von Kapitalwerten zweier Maschinen
RATES = [2, 4, 6, 8, 10]
V = []
for A1, R1, A2, R2, n in G.grid([40000, 45000, 50000, 36000], [9500, 10500, 11800, 8800], [60000, 55000, 70000], [14500, 13000, 16500], [5, 6], n=200):
    ca = [-A1 + R1 * (1 - (1 + p / 100) ** -n) / (p / 100) for p in RATES]
    cb = [-A2 + R2 * (1 - (1 + p / 100) ** -n) / (p / 100) for p in RATES]
    if any(abs(a - b) < 300 for a, b in zip(ca, cb)) or not (ca[0] > 0 and cb[0] > 0):
        continue
    tr, fa = [], []
    for k, p in enumerate(RATES):
        better, worse = ('A', 'B') if ca[k] > cb[k] else ('B', 'A')
        tr.append(f'Bei einem Kalkulationszinssatz von ${p}\\,\\%$ ist Maschine {better} vorteilhafter als Maschine {worse}.')
        fa.append(f'Bei einem Kalkulationszinssatz von ${p}\\,\\%$ ist Maschine {worse} vorteilhafter als Maschine {better}.')
    for name, c in (('A', ca), ('B', cb)):
        for k in range(len(RATES) - 1):
            s = f'Der interne Zinssatz von Maschine {name} liegt zwischen ${RATES[k]}\\,\\%$ und ${RATES[k + 1]}\\,\\%$.'
            (tr if c[k] > 0 > c[k + 1] else fa).append(s)
        if c[-1] > 0:
            tr.append(f'Der interne Zinssatz von Maschine {name} ist größer als ${RATES[-1]}\\,\\%$.')
    fa.append('Der Kapitalwert beider Maschinen steigt mit dem Kalkulationszinssatz.')
    tr.append('Der Kapitalwert beider Maschinen nimmt mit steigendem Kalkulationszinssatz ab.')
    fa.append('Die Investition in Maschine A bringt bei jedem Zinssatz einen höheren Gewinn als Maschine B.' if any(a < b for a, b in zip(ca, cb))
              else 'Bei keinem der angegebenen Zinssätze ist Maschine A vorteilhafter als Maschine B.')
    kw = {f'a{k}': r(x / 1000, 1).replace('.', '{,}') for k, x in enumerate(ca)}
    kw.update({f'b{k}': r(x / 1000, 1).replace('.', '{,}') for k, x in enumerate(cb)})
    add2(V, R, tr, fa, nR=2, nF=3, **kw)
FIG324 = tablefig(['Kalkulationszinssatz'] + [f'{p} %' for p in RATES],
                  [['Kapitalwert A in 1 000 €'] + [f'$[[o.a{k}]]$' for k in range(5)], ['Kapitalwert B in 1 000 €'] + [f'$[[o.b{k}]]$' for k in range(5)]])
G.mc2('maschinen-kapitalwerttabelle-vergleich', 'B_324', 'Maschinenvergleich', 2, 3, ['investitionsrechnung', 'kapitalwert', 'interner-zinssatz'], V, 12,
      'Maschinenvergleich', C_INV,
      '''Ein Betrieb vergleicht zwei Maschinen A und B. Die nachstehende Tabelle zeigt die Kapitalwerte beider Investitionen (gerundet, in 1 000 Euro) für verschiedene Kalkulationszinssätze.

Kreuzen Sie die beiden Aussagen an, die aus der Tabelle eindeutig folgen.''',
      'Vorteilhafter ist die Maschine mit dem höheren Kapitalwert. Der interne Zinssatz liegt dort, wo der Kapitalwert das Vorzeichen wechselt.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, figs=FIG324, calc=False)

# ================================================================ Angebot und Nachfrage
G2 = Gen('Angebot_Nachfrage', fmt='BHS_TEIL_B', grade=12, seed=11702)

# ---------------------------------------------------------------- B_276 Marktgleichgewicht mit Wurzelfunktion
V = []
for a, s, c, b in G2.grid([18, 20, 16, 24, 22], [9, 10, 8, 12], [4.5, 3, 4, 2.5, 5], [1, 2, 1.5], n=150):
    pN = lambda x: a - a / s * x
    pA = lambda x: b + c * math.sqrt(x)
    x0 = solve(lambda x: pA(x) - pN(x), 0, s)
    p0 = pN(x0)
    xw = solve(lambda x: b + c * x - pN(x), 0, s)
    addmc(V, [f'$\\approx {r(p0, 2)}$ GE/ME', f'$\\approx {r(pN(xw), 2)}$ GE/ME', f'$\\approx {r(x0, 2)}$ GE/ME', f'$\\approx {r((a + b) / 2, 2)}$ GE/ME'],
          a=a, s=s, c=dm(c), b=dm(b), m=dm(r(a / s, 4)))
G2.mc('marktgleichgewicht-wurzel-angebot', 'B_276', 'Marktgleichgewicht', 2, 3, ['marktgleichgewicht', 'angebotsfunktion', 'nachfragefunktion'], V, 3,
      'Marktgleichgewicht', C_MARKT,
      '''Die Nachfragefunktion $p_N$ für ein Produkt ist linear; ihr Graph verläuft durch die Punkte $(0\\,|\\,[[o.a]])$ und $([[o.s]]\\,|\\,0)$. Die Angebotsfunktion lautet
$$p_A(x) = [[o.b]] + [[o.c]] \\cdot \\sqrt{x}$$
$x$ … Menge in ME, $p_N(x)$, $p_A(x)$ … Preis in GE/ME

Kreuzen Sie den Gleichgewichtspreis an.''',
      'Gleichung der Nachfragefunktion aufstellen, $p_A(x) = p_N(x)$ lösen und den Preis an dieser Stelle berechnen.',
      '$p_N(x) = [[o.a]] - [[o.m]] \\cdot x$; $p_A(x) = p_N(x)$ liefert die Gleichgewichtsmenge, der Gleichgewichtspreis ist [[o.A]].')

V = []
for a, s, p1, dp in G2.grid([18, 20, 16, 24, 22], [9, 10, 8, 12], [14, 12, 15, 13], [1, 2, 1.5, 3], n=150):
    p2 = p1 - dp
    if p1 >= a or p2 <= 0:
        continue
    x = lambda p: s * (a - p) / a
    d = p2 * x(p2) - p1 * x(p1)
    w = 'steigt' if d > 0 else 'sinkt'
    g1 = [w, 'sinkt' if d > 0 else 'steigt', 'bleibt gleich']
    g2 = [f'$\\approx {r(abs(d), 2)}$ GE', f'$\\approx {r(abs(dp * x(p1)), 2)}$ GE', f'$\\approx {r(abs(p2 * x(p2)), 2)}$ GE']
    addgap(V, g1, g2, a=a, s=s, p1=dm(p1), p2=dm(p2))
G2.gap('preissenkung-erloesaenderung-linear', 'B_276', 'Marktgleichgewicht', 2, 3, ['nachfragefunktion', 'erloes'], V, 3, 'Marktgleichgewicht', C_MARKT,
       f'''In einem anderen Markt verläuft der Graph der linearen Nachfragefunktion $p_N$ durch die Punkte $(0\\,|\\,[[o.a]])$ und $([[o.s]]\\,|\\,0)$ ($x$ in ME, $p_N(x)$ in GE/ME). Der Preis wird von $[[o.p1]]$ GE/ME auf $[[o.p2]]$ GE/ME gesenkt.

{GAPTXT}

Durch die Preissenkung **(1)** der Erlös um **(2)**.''',
       'Zu beiden Preisen die nachgefragte Menge berechnen, Erlös $=$ Preis $\\cdot$ Menge.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]')
merge('BHS_TEIL_B', ['marktgleichgewicht-wurzel-angebot', 'preissenkung-erloesaenderung-linear'])

# ---------------------------------------------------------------- B_218 Marktpreis aus Höchstpreis und Sättigungsmenge
V = []
for H, S, k, d in G2.grid([60, 48, 75, 90, 54], [300, 240, 400, 360], [0.1, 0.15, 0.08, 0.12], [6, 9, 12, 4], n=160):
    x0 = (H - d) / (k + H / S)
    p0 = k * x0 + d
    if x0 <= 0 or x0 >= S:
        continue
    xw = (H - d) / (k + S / H)
    addmc(V, [f'$\\approx {r(p0, 2)}$ GE/ME', f'$\\approx {r(k * xw + d, 2)}$ GE/ME', f'$\\approx {r(x0, 2)}$ GE/ME', f'$\\approx {r((H + d) / 2, 2)}$ GE/ME'],
          H=H, S=S, k=dm(k), d=d)
G2.mc('marktpreis-hoechstpreis-saettigungsmenge', 'B_218', 'Fahrradhelme', 1, 3, ['marktgleichgewicht', 'nachfragefunktion', 'lineare-funktion'], V, 5,
      'Fahrradhelme', C_MARKT,
      '''Für eine bestimmte Sorte Fahrradhelme wird die Nachfrage durch eine lineare Preisfunktion $p_N$ beschrieben. Der Höchstpreis beträgt $[[o.H]]$ GE/ME, die Sättigungsmenge $[[o.S]]$ ME. Für das Angebot gilt
$$p_A(x) = [[o.k]] \\cdot x + [[o.d]]$$
$x$ … Menge in ME, $p_A(x)$, $p_N(x)$ … Preis in GE/ME

Kreuzen Sie den Marktpreis an.''',
      'Höchstpreis $=$ Schnittpunkt mit der Preisachse, Sättigungsmenge $=$ Nullstelle. Marktpreis: $p_A(x) = p_N(x)$.',
      '$p_N(x) = [[o.H]] - \\frac{[[o.H]]}{[[o.S]]} \\cdot x$; $p_A(x) = p_N(x)$ liefert den Marktpreis [[o.A]].')

# ---------------------------------------------------------------- B_207 quadratische Angebotsfunktion
V = []
for k, b, a, m in G2.grid([10, 8, 12, 20, 16], [1, 2, 1.5, 0.5], [3, 2, 4, 2.5], [8, 10, 12, 9, 15], n=160):
    x0 = (-a + math.sqrt(a * a + 4 * (m - b) / k)) / (2 / k)
    if x0 <= 0:
        continue
    p0 = m - a * x0
    addmc(V, [f'$\\approx {r(p0, 2)}$ GE/ME', f'$\\approx {r(x0, 2)}$ GE/ME', f'$\\approx {r(m - a * (m - b) / (a + 1 / k), 2)}$ GE/ME', f'$\\approx {r(b + x0 * x0, 2)}$ GE/ME'],
          k=k, b=dm(b), a=dm(a), m=m)
G2.mc('angebot-quadratisch-gleichgewichtspreis', 'B_207', 'Marktgleichgewicht quadratisch', 2, 3, ['marktgleichgewicht', 'angebotsfunktion', 'quadratische-gleichung'], V, 7,
      'Marktgleichgewicht quadratisch', C_MARKT,
      '''Für ein Produkt gelten die Angebotsfunktion $p_A$ und die Nachfragefunktion $p_N$:
$$p_A(x) = \\frac{x^2}{[[o.k]]} + [[o.b]] \\qquad p_N(x) = -[[o.a]] \\cdot x + [[o.m]]$$
$x$ … Menge in ME, $p_A(x)$, $p_N(x)$ … Preis in GE/ME

Kreuzen Sie den Gleichgewichtspreis an.''',
      '$p_A(x) = p_N(x)$ ist eine quadratische Gleichung; nur die positive Lösung ist sinnvoll.',
      '$\\frac{x^2}{[[o.k]]} + [[o.b]] = -[[o.a]] x + [[o.m]]$ liefert die Gleichgewichtsmenge; eingesetzt in $p_N$ ergibt sich [[o.A]].')

V = []
for k, b, a, m in G2.grid([10, 8, 12, 20, 16], [1, 2, 1.5, 0.5, 3], [3, 2, 4, 2.5], [8, 10, 12, 9, 15], n=160):
    addmc(V, [f'Erst ab einem Preis von mehr als ${dm(b)}$ GE/ME wird das Produkt angeboten.',
              f'Bei einem Preis von ${dm(b)}$ GE/ME wird die größte Menge nachgefragt.',
              f'Die Anbieter verlangen höchstens ${dm(b)}$ GE/ME.',
              f'Bei einem Preis von ${m}$ GE/ME wird das Produkt nicht mehr angeboten.'], k=k, b=dm(b), a=dm(a), m=m)
G2.mc('angebot-quadratisch-bedeutung-achsenabschnitt', 'B_207', 'Marktgleichgewicht quadratisch', 1, 2, ['angebotsfunktion', 'interpretation'], V, 7,
      'Marktgleichgewicht quadratisch', C_MARKT,
      '''Für ein anderes Produkt lautet die Angebotsfunktion $p_A(x) = \\frac{x^2}{[[o.k]]} + [[o.b]]$, die Nachfragefunktion $p_N(x) = -[[o.a]] \\cdot x + [[o.m]]$ ($x$ in ME, Preise in GE/ME).

Kreuzen Sie die zutreffende Interpretation der Zahl $[[o.b]]$ im gegebenen Sachzusammenhang an.''',
      '$p_A(0) = [[o.b]]$: Was bedeutet die Angebotsmenge $0$?',
      '$p_A(0) = [[o.b]]$ ist der Mindestangebotspreis: [[o.A]]', calc=False)
merge('BHS_TEIL_B', ['angebot-quadratisch-gleichgewichtspreis', 'angebot-quadratisch-bedeutung-achsenabschnitt'])

# ---------------------------------------------------------------- B_190 Nachfragefunktion mit Wurzel
V = []
for c, x0 in G2.grid([4, 3, 5, 6, 2, 7], [10, 12, 9, 14, 11, 8, 13], n=60):
    D = (c + x0) ** 2 + x0 + x0 * x0
    p0 = c + x0
    addmc(V, [f'${p0}$ GE/ME', f'${x0}$ GE/ME', f'${p0 + c}$ GE/ME', f'${round(math.sqrt(D))}$ GE/ME'], c=c, Dd=D)
G2.mc('angebot-linear-nachfrage-wurzel-gleichgewicht', 'B_190', 'Marktgleichgewicht Wurzel', 2, 3, ['marktgleichgewicht', 'quadratische-gleichung'], V, 8,
      'Marktgleichgewicht Wurzel', C_MARKT,
      '''Für ein Produkt gelten die Angebotsfunktion $p_A$ und die Nachfragefunktion $p_N$:
$$p_A(x) = [[o.c]] + x \\qquad p_N(x) = \\sqrt{[[o.Dd]] - x - x^2}$$
$x$ … Menge in ME, $p_A(x)$, $p_N(x)$ … Preis in GE/ME

Kreuzen Sie den Gleichgewichtspreis an.''',
      'Gleichung $p_A(x) = p_N(x)$ quadrieren und die quadratische Gleichung lösen (positive Lösung).',
      '$([[o.c]] + x)^2 = [[o.Dd]] - x - x^2$ hat die positive Lösung $x_0$; $p_A(x_0) =$ [[o.A]].')

# ---------------------------------------------------------------- B_200 Rechteck unter dem Gleichgewichtspunkt
V = []
for x0, p0 in G2.grid([120, 150, 80, 200, 90, 240], [14, 18, 25, 12, 30, 9], n=36):
    addmc(V, [f'den Erlös von ${x0 * p0}$ GE im Marktgleichgewicht', f'den Gewinn von ${x0 * p0}$ GE im Marktgleichgewicht',
              f'die Gesamtkosten von ${x0 * p0}$ GE bei der Gleichgewichtsmenge', f'den Erlös von ${round(x0 * p0 / 2)}$ GE im Marktgleichgewicht'], x0=x0, p0=p0)
G2.mc('marktgleichgewicht-rechteck-erloes', 'B_200', 'Rechteck im Marktdiagramm', 1, 2, ['marktgleichgewicht', 'erloes', 'interpretation'], V, 9,
      'Rechteck im Marktdiagramm', C_MARKT,
      '''In einem Diagramm sind die Graphen einer Angebots- und einer Nachfragefunktion dargestellt; sie schneiden einander im Punkt $S = ([[o.x0]]\\,|\\,[[o.p0]])$ ($x$ in ME, Preis in GE/ME). Das Rechteck mit den Eckpunkten $(0\\,|\\,0)$, $([[o.x0]]\\,|\\,0)$, $S$ und $(0\\,|\\,[[o.p0]])$ wird markiert.

Kreuzen Sie an, was der Flächeninhalt dieses Rechtecks im Sachzusammenhang beschreibt.''',
      'Fläche $=$ Breite $\\cdot$ Höhe $=$ Menge $\\cdot$ Preis.',
      '$[[o.x0]] \\cdot [[o.p0]]$ ist Menge mal Preis, also [[o.A]].', calc=False)
