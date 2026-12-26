"""Mathago Stochastik (BHS Teil B, teils mit Teil-A-Kompetenzen): B_210, B_180, B_221, B_216, B_198, B_168, B_253, B_140, B_366, B_315,
B_235, B_078, B_034, B_119, B_329, B_069, B_422, B_029, B_274."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

C_BED = ['B-HAK 5.4']
C_NORM = ['B-HAK 5.1', 'B-HUM 5.1', 'B-HTL 5.1']
C_MITTEL = ['B-HTL 5.2']
C_KONF = ['B-HTL 5.3']


def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def zq(p):
    lo, hi = -10, 10
    for _ in range(200):
        m = (lo + hi) / 2
        if Phi(m) < p:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def bincdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


T975 = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179}


def pr(x, d=4):
    return f'$\\approx {r(x, d)}$'


def pc(x, d=2):
    return f'$\\approx {r(100 * x, d)}\\,\\%$'


# ================================================================ Bedingte Wahrscheinlichkeit (Teil B, HAK)
G = Gen('Bedingte_Wahrscheinlichkeit', fmt='BHS_TEIL_B', grade=12, seed=12401)
R = G.R

V = []
for (zr, nr, rt), pR, pN in G.grid([(1, 4, 'Ein Viertel'), (1, 5, 'Ein Fünftel'), (1, 3, 'Ein Drittel'), (2, 5, 'Zwei Fünftel')],
                                   [(2, 3, 'zwei Drittel'), (3, 4, 'drei Viertel'), (1, 2, 'die Hälfte'), (3, 5, 'drei Fünftel')], [40, 30, 50, 25, 35], n=80):
    a = zr / nr
    b = pR[0] / pR[1]
    c = pN / 100
    P = a * b + (1 - a) * c
    g1 = [pc(P), pc(a * b + c), pc((b + c) / 2)]
    g2 = [pc((1 - a) * c / P), pc((1 - a) * c), pc(c)]
    addgap(V, g1, g2, rt=rt, pt=pR[2], pN=pN)
G.gap('hotel-renovierung-baumdiagramm-bedingt', 'B_210', 'Hotelrenovierung', 2, 3, ['bedingte-wahrscheinlichkeit', 'baumdiagramm'], V, 3, 'Hotelrenovierung', C_BED,
      f'''[[o.rt]] aller Hotelzimmer wird als Raucherzimmer angeboten. Bei der Renovierung wurden [[o.pt]] aller Raucherzimmer und $[[o.pN]]\\,\\%$ aller Nichtraucherzimmer erneuert.

{GAPTXT}

Ein zufällig ausgewähltes Zimmer wurde mit einer Wahrscheinlichkeit von **(1)** renoviert; ein zufällig ausgewähltes renoviertes Zimmer ist mit einer Wahrscheinlichkeit von **(2)** ein Nichtraucherzimmer.''',
      'Baumdiagramm: 1. Stufe Raucher/Nichtraucher, 2. Stufe renoviert/nicht renoviert. (2) ist eine bedingte Wahrscheinlichkeit $P(N \\mid \\text{ren.})$.',
      '(1) Summe der Pfade „renoviert“: [[o.g1a]]; (2) $\\frac{P(N \\cap \\text{ren.})}{P(\\text{ren.})}$ [[o.g2a]]')

V = []
for n, p, k in G.grid([50, 40, 60, 30, 45], [12, 10, 8, 15, 6], [2, 3], n=40):
    q = 100 - p
    pp, qq = dm(p / 100), dm(q / 100)
    t = lambda i, a, b: f'\\binom{{{n}}}{{{i}}} \\cdot {a}^{{{i}}} \\cdot {b}^{{{n - i}}}'
    corr = '1 - ' + ' - '.join(t(i, pp, qq) for i in range(k))
    w1 = '1 - ' + ' - '.join(t(i, pp, qq) for i in range(1, k + 1))
    w2 = '1 - ' + ' - '.join(t(i, qq, pp) for i in range(k))
    w3 = '1 - ' + t(0, pp, qq) + ' + ' + ' + '.join(t(i, pp, qq) for i in range(1, k))
    addmc(V, [f'${corr}$', f'${w1}$', f'${w2}$', f'${w3}$'], n=n, p=p, k=k)
G.mc('buchungen-stornierung-binomialausdruck', 'B_210', 'Hotelrenovierung', 2, 2, ['binomialverteilung', 'gegenwahrscheinlichkeit'], V, 13, 'Hotelrenovierung', C_BED + ['B-HTL 5.1'],
     '''Ein Hotel nimmt mehr Buchungen an, als Zimmer zur Verfügung stehen. Erfahrungsgemäß werden $[[o.p]]\\,\\%$ aller Buchungen kurzfristig storniert; die Stornierungen sind voneinander unabhängig.

Kreuzen Sie den Ausdruck an, mit dem die Wahrscheinlichkeit berechnet wird, dass bei $[[o.n]]$ Buchungen mindestens $[[o.k]]$ storniert werden.''',
     'Gegenereignis: weniger als $[[o.k]]$ Stornierungen, also $0$ bis $[[o.k]] - 1$.',
     'Richtig ist [[o.A]].', calc=False)
merge('BHS_TEIL_B', ['hotel-renovierung-baumdiagramm-bedingt', 'buchungen-stornierung-binomialausdruck'])

V = []
for pT, pA, al, sp, fr in G.grid([85, 80, 90, 75], [65, 60, 70, 55], [30, 25, 40, 20], [65, 60, 70], [(1, 6, 'Ein Sechstel'), (1, 4, 'Ein Viertel'), (1, 5, 'Ein Fünftel'), (1, 3, 'Ein Drittel')], n=200):
    a, b = pT / 100, pA / 100
    g1 = [pc(a * (1 - b) + (1 - a) * b), pc(a * b), pc(1 - (1 - a) * (1 - b))]
    g2 = [pc(1 - a * b), pc((1 - a) * (1 - b)), pc(1 - a - b + 2 * a * b)]
    if not (distinct(*g1) and distinct(*g2)):
        continue
    addgap(V, g1, g2, pT=pT, pA=pA)
G.gap('oelbohrungen-genau-eine-hoechstens-eine', 'B_221', 'Ölbohrungen', 2, 3, ['unabhaengigkeit', 'gegenwahrscheinlichkeit'], V, 21, 'Ölbohrungen', C_BED + ['A5 5.4'],
      f'''Eine Ölgesellschaft führt Probebohrungen in Texas und in Alaska durch. Erfahrungsgemäß findet man bei einer Bohrung in Texas mit einer Wahrscheinlichkeit von $[[o.pT]]\\,\\%$ und in Alaska mit $[[o.pA]]\\,\\%$ Öl. Die beiden Bohrungen sind voneinander unabhängig.

{GAPTXT}

Die Wahrscheinlichkeit, dass nur in Texas oder nur in Alaska Öl gefunden wird, beträgt **(1)**; die Wahrscheinlichkeit, in höchstens einem der beiden Staaten Öl zu finden, beträgt **(2)**.''',
      '(1) zwei Pfade addieren; (2) Gegenereignis „in beiden Staaten Öl“.',
      '(1) $[[o.pT]]\\,\\% \\cdot (1 - [[o.pA]]\\,\\%) + (1 - [[o.pT]]\\,\\%) \\cdot [[o.pA]]\\,\\%$: [[o.g1a]]; (2) $1 - [[o.pT]]\\,\\% \\cdot [[o.pA]]\\,\\%$: [[o.g2a]]')

V = []
for al, sp, (z, nn, t) in G.grid([30, 25, 40, 20, 35], [65, 60, 70, 55], [(1, 6, 'Ein Sechstel'), (1, 4, 'Ein Viertel'), (1, 5, 'Ein Fünftel'), (1, 3, 'Ein Drittel')], n=80):
    A, S = al / 100, sp / 100
    AS = A * z / nn
    TS = S - AS
    if TS <= 0 or TS >= 1 - A:
        continue
    addmc(V, [pc(TS / (1 - A)), pc(TS), pc(TS / S), pc(S - z / nn)], al=al, sp=sp, t=t)
G.mc('oelbohrungen-vierfeldertafel-spanisch', 'B_221', 'Ölbohrungen', 2, 3, ['vierfeldertafel', 'bedingte-wahrscheinlichkeit'], V, 3, 'Ölbohrungen', C_BED,
     '''Von allen Arbeiterinnen und Arbeitern einer anderen Ölgesellschaft arbeiten $[[o.al]]\\,\\%$ in Alaska, die übrigen bei Bohrungen in Texas. Insgesamt sprechen $[[o.sp]]\\,\\%$ aller Arbeiter/innen Spanisch. [[o.t]] aller in Alaska tätigen Arbeiter/innen spricht Spanisch.

Kreuzen Sie an, wie viel Prozent der in Texas tätigen Arbeiter/innen Spanisch sprechen.''',
     'Vierfeldertafel: Anteil „Alaska und Spanisch“ $= [[o.al]]\\,\\% \\cdot$ Bruchteil; „Texas und Spanisch“ ist der Rest der Spanischsprechenden.',
     'Anteil „Texas und Spanisch“ geteilt durch den Texas-Anteil: [[o.A]].')
merge('BHS_TEIL_B', ['oelbohrungen-genau-eine-hoechstens-eine', 'oelbohrungen-vierfeldertafel-spanisch'])

V = []
for N, F, I, M in G.grid([5000, 4000, 6000, 8000], [3000, 2200, 3500, 4000], [3450, 2600, 3000, 4500], [1050, 900, 1200, 800], n=200):
    W = I - M
    if not (0 < W < F and M < N - F) or abs(W / I - W / F) < 0.04:
        continue
    g1 = ['der Frauen, die im Internet einkaufen', 'der Internetkäufer/innen, die Frauen sind', 'aller Befragten, die weibliche Internetkäuferinnen sind']
    g2 = [pc(W / I), pc(W / F), pc(W / N)]
    addgap(V, g1, g2, N=num(N), F=num(F), I=num(I), M=num(M), q=r(100 * W / F, 1))
G.gap('umfrage-interneteinkaeufe-bedingt', 'B_216', 'Interneteinkäufe', 2, 3, ['bedingte-wahrscheinlichkeit', 'vierfeldertafel'], V, 5, 'Interneteinkäufe', C_BED,
      f'''Ein Marktforschungsinstitut befragte $[[o.N]]$ Personen über ihr Einkaufsverhalten, darunter $[[o.F]]$ Frauen. $[[o.I]]$ aller Befragten, davon $[[o.M]]$ Männer, erledigen Einkäufe im Internet.

{GAPTXT}

Der Wert $\\frac{{[[o.I]] - [[o.M]]}}{{[[o.F]]}} \\approx [[o.q]]\\,\\%$ ist der Anteil **(1)**; eine zufällig ausgewählte befragte Person, die im Internet einkauft, ist mit einer Wahrscheinlichkeit von **(2)** eine Frau.''',
      'Im Zähler steht die Anzahl der Frauen, die im Internet einkaufen; worauf bezieht sich der Nenner?',
      '(1) [[o.g1a]]; (2) $\\frac{[[o.I]] - [[o.M]]}{[[o.I]]}$ [[o.g2a]]')

V = []
for k, s, b, se, pv, fp in G.grid([2, 3, 4], [1, 2, 1.5], [0.2, 0.5, 0.3], [99, 98, 95], [10, 5, 8, 12], [2, 3, 1], n=300):
    if b >= min(k, s):
        continue
    g1 = [pc((k + s - b) / 100), pc((k + s) / 100), pc((k + s - 2 * b) / 100)]
    P = pv / 100 * se / 100 + (1 - pv / 100) * fp / 100
    g2 = [pc((1 - pv / 100) * fp / 100 / P), pc(fp / 100), pc((1 - pv / 100) * fp / 100)]
    addgap(V, g1, g2, k=dm(k), s=dm(s), b=dm(b), se=se, pv=pv, fp=fp)
G.gap('virus-nebenwirkungen-test-bayes', 'B_198', 'Viruserkrankung', 3, 4, ['additionssatz', 'bedingte-wahrscheinlichkeit', 'satz-von-bayes'], V, 7, 'Viruserkrankung', C_BED,
      f'''Ein Medikament hat Nebenwirkungen: $[[o.k]]\\,\\%$ der Behandelten leiden an Kopfschmerzen, $[[o.s]]\\,\\%$ an Schwindelanfällen, $[[o.b]]\\,\\%$ weisen beide Symptome auf.

Ein Virustest erkennt $[[o.se]]\\,\\%$ der Virusträger/innen; $[[o.pv]]\\,\\%$ der Untersuchten sind tatsächlich Virusträger/innen. Der Test zeigt aber auch bei $[[o.fp]]\\,\\%$ der gesunden Personen eine Infektion an.

{GAPTXT}

Mindestens eine der Nebenwirkungen tritt mit einer Wahrscheinlichkeit von **(1)** auf; eine Person mit positivem Testergebnis ist mit einer Wahrscheinlichkeit von **(2)** gesund.''',
      '(1) Additionssatz: $P(K \\cup S) = P(K) + P(S) - P(K \\cap S)$. (2) $P(\\text{gesund} \\mid \\text{positiv}) = \\frac{P(\\text{gesund} \\cap \\text{positiv})}{P(\\text{positiv})}$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')

# ================================================================ Normalverteilung (Teil B)
G2 = Gen('Normalverteilung_Umkehraufgaben', fmt='BHS_TEIL_B', grade=12, seed=12402)

V = []
for n, p, k in G2.grid([20, 25, 18, 30], [93, 90, 95, 88], [15, 20, 16, 22, 17], n=100):
    if k >= n - 1 or k < n * 0.6:
        continue
    P = 1 - bincdf(k - 1, n, p / 100)
    addmc(V, [pc(P), pc(1 - bincdf(k, n, p / 100)), pc(bincdf(k, n, p / 100)), pc(math.comb(n, k) * (p / 100) ** k * (1 - p / 100) ** (n - k))], n=n, p=p, k=k)
G2.mc('schweine-rueckenspeck-binomial', 'B_168', 'Schweinezucht', 1, 2, ['binomialverteilung'], V, 11, 'Schweinezucht', C_NORM,
      '''In einem Stall gibt es $[[o.n]]$ Schweine. Die Wahrscheinlichkeit dafür, dass ein Schwein eine „ideale Rückenspeckdicke“ hat, liegt bei $[[o.p]]\\,\\%$.

Kreuzen Sie die Wahrscheinlichkeit an, dass in diesem Stall mindestens $[[o.k]]$ Schweine mit idealer Rückenspeckdicke zu finden sind.''',
      'Binomialverteilung mit $n = [[o.n]]$, $p = [[o.p]]\\,\\%$; $P(X \\ge [[o.k]]) = 1 - P(X \\le [[o.k]] - 1)$.',
      '$P(X \\ge [[o.k]])$ [[o.A]].')

V = []
for mu, a, q in G2.grid([11.5, 12, 10.5, 13], [2.5, 2, 3, 1.5], [90, 95, 80, 85], n=64):
    z = zq(0.5 + q / 200)
    sg = a / z
    addmc(V, [f'$\\sigma \\approx {r(sg, 3)}$ mm', f'$\\sigma \\approx {r(a / zq(q / 100), 3)}$ mm', f'$\\sigma \\approx {r(2 * a / z, 3)}$ mm', f'$\\sigma \\approx {r(a * z, 3)}$ mm'],
          mu=dm(mu), lo=dm(mu - a), hi=dm(mu + a), q=q)
G2.mc('rueckenspeck-normal-sigma', 'B_168', 'Schweinezucht', 2, 3, ['normalverteilung', 'standardabweichung'], V, 6, 'Schweinezucht', C_NORM,
      '''In einem anderen Betrieb wird angenommen, dass die Rückenspeckdicke normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ mm ist. Eine Dicke zwischen $[[o.lo]]$ mm und $[[o.hi]]$ mm gilt als ideal; $[[o.q]]\\,\\%$ der Schweine liegen im idealen Bereich.

Kreuzen Sie die Standardabweichung $\\sigma$ an.''',
      'Symmetrischer Bereich: $P(\\mu - a \\le X \\le \\mu + a) = [[o.q]]\\,\\%$ $\\Rightarrow$ $\\frac{a}{\\sigma} = z$ mit $\\Phi(z) = 0{,}5 + \\frac{[[o.q]]}{200}$.',
      '$\\sigma = \\frac{a}{z}$ [[o.A]].')
merge('BHS_TEIL_B', ['schweine-rueckenspeck-binomial', 'rueckenspeck-normal-sigma'])

V = []
for mu, lo, q, a, b in G2.grid([170, 160, 180, 200], [5, 4, 6, 8], [97, 95, 98, 90], [2, 3, 1], [0, 1], n=200):
    sg = lo / -zq(1 - q / 100)
    P = Phi(b / sg) - Phi(-a / sg)
    g1 = [f'$\\sigma \\approx {r(sg, 3)}$ g/m²', f'$\\sigma \\approx {r(lo / zq(0.5 + q / 200), 3)}$ g/m²', f'$\\sigma \\approx {r(lo * zq(q / 100), 3)}$ g/m²']
    g2 = [pc(P), pc(Phi(b / sg)), pc(2 * P)]
    if g1[0] == g1[1]:
        continue
    addgap(V, g1, g2, mu=mu, mlo=mu - lo, q=q, a1=mu - a, b1=mu + b)
G2.gap('papier-flaechenmasse-sigma-wahrscheinlichkeit', 'B_366', 'Schwimmverein', 2, 3, ['normalverteilung', 'standardabweichung'], V, 5, 'Schwimmverein', C_NORM,
       f'''Die flächenbezogene Masse eines Papiers ist annähernd normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ g/m². $[[o.q]]\\,\\%$ des verwendeten Papiers weisen eine flächenbezogene Masse von mindestens $[[o.mlo]]$ g/m² auf.

{GAPTXT}

Die Standardabweichung beträgt **(1)**; ein Papierbogen hat mit einer Wahrscheinlichkeit von **(2)** eine flächenbezogene Masse zwischen $[[o.a1]]$ g/m² und $[[o.b1]]$ g/m².''',
       '$P(X \\ge [[o.mlo]]) = [[o.q]]\\,\\%$ bedeutet $P(X < [[o.mlo]]) = 1 - [[o.q]]\\,\\%$; mit dem zugehörigen $z$-Wert $\\sigma$ bestimmen.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]')

V = []
for lo, hi, q, x in G2.grid([780, 800, 700, 820, 760], [1140, 1100, 1060, 1180, 1200], [95, 90, 99], [900, 850, 1000, 1050], n=200):
    mu = (lo + hi) / 2
    z = zq(0.5 + q / 200)
    sg = (hi - mu) / z
    g1 = [f'$\\mu = {r(mu, 1)}$ lm, $\\sigma \\approx {r(sg, 2)}$ lm', f'$\\mu = {r(mu, 1)}$ lm, $\\sigma \\approx {r((hi - lo) / z, 2)}$ lm', f'$\\mu = {r(mu, 1)}$ lm, $\\sigma \\approx {r((hi - mu) / zq(q / 100), 2)}$ lm']
    g2 = [pc(Phi((x - mu) / sg)), pc(1 - Phi((x - mu) / sg)), pc(Phi((x - mu) / sg) - 0.5)]
    addgap(V, g1, g2, lo=lo, hi=num(hi), q=q, x=num(x))
G2.gap('led-lichtstrom-mu-sigma-aus-intervall', 'B_315', 'LED-Lampen', 2, 3, ['normalverteilung', 'standardabweichung'], V, 6, 'LED-Lampen', C_NORM,
       f'''Der Lichtstrom von 12-Watt-LED-Lampen ist annähernd normalverteilt. $[[o.q]]\\,\\%$ der Lichtstromwerte liegen in dem um $\\mu$ symmetrischen Intervall von $[[o.lo]]$ Lumen bis $[[o.hi]]$ Lumen.

{GAPTXT}

Für die Parameter gilt **(1)**; eine zufällig ausgewählte Lampe hat mit einer Wahrscheinlichkeit von **(2)** einen Lichtstrom von höchstens $[[o.x]]$ Lumen.''',
       '$\\mu$ ist die Intervallmitte. Halbe Intervallbreite $= z \\cdot \\sigma$ mit $\\Phi(z) = 0{,}5 + \\frac{[[o.q]]}{200}$.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]')

G3 = Gen('Normalverteilung', fmt='BHS_TEIL_B', grade=12, seed=12403)
V = []
for mu, sg, x in G3.grid([15, 12, 18, 20, 10], [3.9, 3, 4.5, 2.5], [20, 18, 22, 25, 14], n=100):
    if x <= mu:
        continue
    z = (x - mu) / sg
    addmc(V, [pc(Phi(z)), pc(1 - Phi(z)), pc(Phi(z) - 0.5), pc(Phi((x - mu) / sg ** 2))], mu=mu, sg=dm(sg), x=x)
G3.mc('gamecontroller-defekte-hoechstens', 'B_140', 'Elektronikhersteller', 1, 2, ['normalverteilung'], V, 5, 'Elektronikhersteller', C_NORM,
      '''Die Menge der defekten Gamecontroller pro Tag ist annähernd normalverteilt mit dem Erwartungswert $[[o.mu]]$ ME und der Standardabweichung $[[o.sg]]$ ME.

Kreuzen Sie die Wahrscheinlichkeit an, dass höchstens $[[o.x]]$ ME einer Tagesproduktion defekt sind.''',
      'Gesucht ist $P(X \\le [[o.x]])$ – die Fläche links von $[[o.x]]$ unter der Dichtefunktion.',
      '$P(X \\le [[o.x]]) = \\Phi\\left(\\frac{[[o.x]] - [[o.mu]]}{[[o.sg]]}\\right)$ [[o.A]].')

# ================================================================ Konfidenzintervalle, Zufallsstreubereich (HTL)
G4 = Gen('Zufallsstreubereich', fmt='BHS_TEIL_B', grade=13, seed=12404)
R4 = G4.R


def ci_t(xs):
    n = len(xs)
    m = sum(xs) / n
    s = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    h = T975[n - 1] * s / math.sqrt(n)
    return m, s, h


V = []
for _ in range(80):
    mu0 = R4.choice([120, 100, 150, 80])
    xs = [round((mu0 - R4.choice([0, 1, 1.5]) + R4.uniform(-2.5, 2.5)) * 2) / 2 for _ in range(8)]
    m, s, h = ci_t(xs)
    inside = m - h <= mu0 <= m + h
    hz = 1.96 * s / math.sqrt(8)
    g1 = [f'$[{r(m - h, 2)};\\, {r(m + h, 2)}]$', f'$[{r(m - hz, 2)};\\, {r(m + hz, 2)}]$', f'$[{r(m - T975[7] * s, 2)};\\, {r(m + T975[7] * s, 2)}]$']
    g2 = ['untermauert' if inside else 'nicht untermauert', 'nicht untermauert' if inside else 'untermauert', 'weder untermauert noch widerlegt, weil $s$ unbekannt ist']
    addgap(V, g1, g2, mu0=mu0, **{f'x{i}': dm(xs[i]) for i in range(8)})
G4.gap('bauteile-belastung-t-konfidenzintervall', 'B_069', 'Belastung von Bauteilen', 2, 4, ['konfidenzintervall', 't-verteilung'], V, 3, 'Belastung von Bauteilen', C_KONF,
       f'''Ein Unternehmen behauptet, dass der Erwartungswert der Belastung, der seine Bauteile standhalten, $\\mu = [[o.mu0]]$ N beträgt. Eine Stichprobe ergab die in der Tabelle angegebenen Werte (in N); die Belastbarkeit ist annähernd normalverteilt, $\\sigma$ ist unbekannt.

{GAPTXT}

Der 95-%-Vertrauensbereich für $\\mu$ ist **(1)**; die Behauptung des Unternehmens wird dadurch **(2)**.''',
       'Stichprobenmittelwert $\\bar x$ und Stichprobenstandardabweichung $s$ berechnen; Intervall $\\bar x \\pm t_{7;\\,0{,}975} \\cdot \\frac{s}{\\sqrt{8}}$ mit $t_{7;\\,0{,}975} \\approx 2{,}365$.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]', figs=tablefig(['Messung'] + [str(i) for i in range(1, 9)], [['Belastung in N'] + [f'$[[o.x{i}]]$' for i in range(8)]]))

V = []
for _ in range(80):
    mu0 = R4.choice([10000, 8000, 12000, 9500])
    xs = [round(mu0 + R4.gauss(0, mu0 * 0.04)) for _ in range(10)]
    m, s, h = ci_t(xs)
    hz = 1.96 * s / math.sqrt(10)
    opts = [f'$[{r(m - h, 0)};\\, {r(m + h, 0)}]$', f'$[{r(m - hz, 0)};\\, {r(m + hz, 0)}]$', f'$[{r(m - T975[9] * s, 0)};\\, {r(m + T975[9] * s, 0)}]$', f'$[{r(m - h / 2, 0)};\\, {r(m + h / 2, 0)}]$']
    addmc(V, opts, **{f'x{i}': num(xs[i]) for i in range(10)})
G4.mc('website-zugriffe-konfidenzintervall', 'B_422', 'Benutzerfreundlichkeit von Websites', 2, 3, ['konfidenzintervall', 't-verteilung'], V, 3, 'Benutzerfreundlichkeit von Websites', C_KONF,
      '''Die Anzahl der täglichen Zugriffe auf eine bestimmte Website kann als annähernd normalverteilt angenommen werden. Eine Zufallsstichprobe von $10$ Werten wurde erhoben (siehe Tabelle).

Kreuzen Sie das 95-%-Konfidenzintervall für den Erwartungswert $\\mu$ an (Grenzen gerundet).''',
      '$\\sigma$ ist unbekannt: $\\bar x \\pm t_{9;\\,0{,}975} \\cdot \\frac{s}{\\sqrt{10}}$ mit $t_{9;\\,0{,}975} \\approx 2{,}262$.',
      'Mit $\\bar x$, $s$ und der $t$-Verteilung ergibt sich [[o.A]].',
      figs=tablefig(['Tag'] + [str(i) for i in range(1, 11)], [['Zugriffe'] + [f'$[[o.x{i}]]$' for i in range(10)]]))

V = []
for sg, n, xb, g in G4.grid([3.5, 3, 4, 2.5], [20, 25, 16, 30], [3998.9, 3997.5, 4001.2, 3998.2, 4002.1], [98, 95, 99], n=200):
    z = zq(0.5 + g / 200)
    h = z * sg / math.sqrt(n)
    inside = xb - h <= 4000 <= xb + h
    g1 = [f'$[{r(xb - h, 2)};\\, {r(xb + h, 2)}]$', f'$[{r(xb - z * sg, 2)};\\, {r(xb + z * sg, 2)}]$', f'$[{r(xb - zq(g / 100) * sg / math.sqrt(n), 2)};\\, {r(xb + zq(g / 100) * sg / math.sqrt(n), 2)}]$']
    g2 = ['verträglich, weil $4\\,000$ im Intervall liegt' if inside else 'nicht verträglich, weil $4\\,000$ nicht im Intervall liegt',
          'nicht verträglich, weil $4\\,000$ nicht im Intervall liegt' if inside else 'verträglich, weil $4\\,000$ im Intervall liegt',
          'nicht beurteilbar, weil $\\sigma$ bekannt ist']
    addgap(V, g1, g2, sg=dm(sg), n=n, xb=dm(xb), g=g)
G4.gap('laermschutzwand-konfidenzintervall-sigma-bekannt', 'B_029', 'Schallschutzwände', 2, 3, ['konfidenzintervall', 'normalverteilung'], V, 3, 'Schallschutzwände', C_KONF,
       f'''Die Längen von Lärmschutzwänden eines Herstellers sind normalverteilt mit der Standardabweichung $\\sigma = [[o.sg]]$ mm. Bei einer Stichprobe von $[[o.n]]$ Stück wird eine mittlere Länge von $\\bar x = [[o.xb]]$ mm festgestellt. Der Hersteller gibt eine Länge von $\\mu = 4\\,000$ mm an.

{GAPTXT}

Das $[[o.g]]$-%-Konfidenzintervall für $\\mu$ ist **(1)**; die Herstellerangabe ist damit **(2)**.''',
       '$\\sigma$ bekannt: $\\bar x \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$ mit $\\Phi(z) = 0{,}5 + \\frac{[[o.g]]}{200}$.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]')

V = []
for mu, sg, n, g in G4.grid([5.5, 6, 4.8, 10, 7.2], [0.5, 0.4, 0.3, 0.6], [20, 25, 30, 16, 40], [95, 99], n=200):
    z = zq(0.5 + g / 200)
    h = z * sg / math.sqrt(n)
    addmc(V, [f'$[{r(mu - h, 3)};\\, {r(mu + h, 3)}]$', f'$[{r(mu - z * sg, 3)};\\, {r(mu + z * sg, 3)}]$', f'$[{r(mu - z * sg / n, 3)};\\, {r(mu + z * sg / n, 3)}]$',
              f'$[{r(mu - zq(g / 100) * sg / math.sqrt(n), 3)};\\, {r(mu + zq(g / 100) * sg / math.sqrt(n), 3)}]$'], mu=dm(mu), sg=dm(sg), n=n, g=g)
G4.mc('verbinder-zufallsstreubereich-mittelwert', 'B_274', 'Verbinder', 2, 3, ['zufallsstreubereich', 'stichprobenmittelwert'], V, 7, 'Verbinder', C_MITTEL,
      '''Die Breiten der Verbinder eines Herstellers sind normalverteilt mit $\\mu = [[o.mu]]$ mm und $\\sigma = [[o.sg]]$ mm. Einer umfangreichen Lieferung werden Zufallsstichproben vom Umfang $n = [[o.n]]$ entnommen und die Stichprobenmittelwerte ermittelt.

Kreuzen Sie den zum Erwartungswert symmetrischen Zufallsstreubereich an, in dem erwartungsgemäß $[[o.g]]\\,\\%$ aller Stichprobenmittelwerte liegen.''',
      'Die Stichprobenmittelwerte sind normalverteilt mit $\\mu$ und $\\frac{\\sigma}{\\sqrt{n}}$.',
      '$\\mu \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$ ergibt [[o.A]].')

# ================================================================ Teil-A-Kompetenzen (Grundlagen der Wahrscheinlichkeit)
GA = Gen('Wahrscheinlichkeit', fmt='BHS_TEIL_A', grade=11, seed=12405)
RA = GA.R

V = []
for (zr, nr, rt), pR, pN in GA.grid([(1, 4, 'Ein Viertel'), (1, 5, 'Ein Fünftel'), (1, 3, 'Ein Drittel'), (2, 5, 'Zwei Fünftel'), (3, 10, '30 %')],
                                    [(2, 3, 'zwei Drittel'), (3, 4, 'drei Viertel'), (1, 2, 'die Hälfte'), (4, 5, 'vier Fünftel')], [40, 30, 20, 25], n=80):
    a, b, c = zr / nr, pR[0] / pR[1], pN / 100
    P = a * b + (1 - a) * c
    addmc(V, [pc(P), pc(a * b + c), pc((b + c) / 2), pc(a * b)], rt=rt, pt=pR[2], pN=pN)
GA.mc('hotelzimmer-renoviert-pfadregeln', 'B_180', 'Hotelrenovierung', 1, 2, ['baumdiagramm', 'pfadregeln'], V, 16, 'Hotelrenovierung', ['A5 5.4'],
      '''In einem Hotel wird [[o.rt]] aller Zimmer als Familienzimmer angeboten. Bei einer Renovierung wurden [[o.pt]] aller Familienzimmer und $[[o.pN]]\\,\\%$ aller übrigen Zimmer erneuert.

Kreuzen Sie die Wahrscheinlichkeit an, mit der ein zufällig ausgewähltes Zimmer renoviert wurde.''',
      'Baumdiagramm mit zwei Stufen; Pfade mit „renoviert“ multiplizieren und addieren.',
      'Summe der beiden Pfade: [[o.A]].')

V = []
TRUE2 = [('$P(X = 7)$ ist größer als jede andere Wahrscheinlichkeit $P(X = k)$.'), ('$P(X = 6) = P(X = 8)$'), ('$P(X = 3) = P(X = 11)$'),
                 ('$P(X = 2) = \\frac{1}{36}$'), ('$P(X \\ge 4) = 1 - P(X \\le 3)$'), ('$P(X = 5) = P(X = 9)$'), ('$P(X = 12) = \\frac{1}{36}$'), ('$P(X = 4) = \\frac{3}{36}$'),
                 ('$P(X \\le 3) = \\frac{3}{36}$'), ('$P(X = 10) = \\frac{3}{36}$')]
FALSE2 = [('Die Wahrscheinlichkeit, die Augensumme $8$ zu werfen, ist am größten.'), ('$P(X = 6) = P(X = 9)$'), ('$P(X \\ge 4) = 1 - P(X < 5)$'),
                  ('$P(X = 2) = \\frac{2}{36}$'), ('$P(X = 3) = P(X = 10)$'), ('$P(X = 7) = \\frac{7}{36}$'), ('$P(X = 12) = \\frac{2}{36}$'), ('$P(X = 1) = \\frac{1}{36}$'),
                  ('$P(X \\le 3) = \\frac{2}{36}$'), ('$P(X = 4) = P(X = 9)$'), ('$P(X > 7) = P(X \\ge 7)$')]
for _ in range(120):
    t = RA.choice(TRUE2)
    f = RA.sample(FALSE2, 3)
    addmc(V, [t] + f)
GA.mc('zwei-wuerfel-augensumme-aussage', 'B_078', 'Würfel', 1, 2, ['laplace', 'zufallsvariable'], V, 17, 'Würfel', ['A5 5.3'],
      '''Bei einem Spiel wird mit zwei fairen 6-seitigen Würfeln gewürfelt. Die Zufallsvariable $X$ ist die Summe der gewürfelten Augenzahlen.

Kreuzen Sie die zutreffende Aussage an.''',
      'Es gibt $36$ gleich wahrscheinliche Paare; Augensumme $k$ hat für $k \\le 7$ genau $k - 1$ günstige Paare, für $k \\ge 7$ genau $13 - k$.',
      'Zutreffend ist: [[o.A]]', calc=False)

V = []
for a, b, c, d in GA.grid([11, 10, 12, 8], [9, 7, 8, 10], [12, 14, 11, 9], [15, 13, 16, 12], n=200):
    N = a + b + c + d
    P = sum(math.comb(x, 2) for x in (a, b, c, d)) / math.comb(N, 2)
    addmc(V, [pc(P), pc(sum((x / N) ** 2 for x in (a, b, c, d))), pc(1 - P), pc(sum(math.comb(x, 2) for x in (a, b, c, d)) / (N * N))], a=a, b=b, c=c, d=d, N=N)
GA.mc('puzzle-zwei-teile-gleiche-farbe', 'B_034', 'Puzzle', 2, 3, ['ziehen-ohne-zuruecklegen', 'baumdiagramm'], V, 21, 'Puzzle', ['A5 5.4'],
      '''Eine Puzzle-Spielmatte besteht aus $[[o.N]]$ Einzelteilen: $[[o.a]]$ gelbe, $[[o.b]]$ blaue, $[[o.c]]$ rote und $[[o.d]]$ grüne Teile.

Kreuzen Sie die Wahrscheinlichkeit an, dass zwei zufällig entnommene Puzzleteile dieselbe Farbe haben.''',
      'Ziehen ohne Zurücklegen: für jede Farbe $\\frac{n_i}{[[o.N]]} \\cdot \\frac{n_i - 1}{[[o.N]] - 1}$, dann addieren.',
      'Summe über die vier Farben: [[o.A]].')

V = []
for a, b, c, d, k in GA.grid([11, 10, 12, 8], [9, 7, 8, 10], [12, 14, 11, 9], [15, 13, 16, 12], [3, 2, 4], n=150):
    N = a + b + c + d
    fr = ' \\cdot '.join(f'\\frac{{{b - i}}}{{{N - i}}}' for i in range(k))
    addmc(V, [f'dass von ${k}$ zufällig entnommenen Teilen mindestens eines nicht blau ist.', f'dass von ${k}$ zufällig entnommenen Teilen keines blau ist.',
              f'dass von ${k}$ zufällig entnommenen Teilen genau eines nicht blau ist.', f'dass von ${k}$ zufällig entnommenen Teilen alle blau sind.'],
          N=N, b=b, fr=fr, k=k)
GA.mc('puzzle-gegenwahrscheinlichkeit-deuten', 'B_034', 'Puzzle', 2, 2, ['gegenwahrscheinlichkeit', 'interpretation'], V, 21, 'Puzzle', ['A5 5.4'],
      '''Eine andere Puzzle-Spielmatte besteht aus $[[o.N]]$ Teilen, davon $[[o.b]]$ blaue. Teile werden ohne Zurücklegen zufällig entnommen. Es wird berechnet:
$$P = 1 - [[o.fr]]$$

Kreuzen Sie an, welche Wahrscheinlichkeit damit berechnet wird. Es ist die Wahrscheinlichkeit, …''',
      'Das Produkt ist die Wahrscheinlichkeit, dass alle entnommenen Teile blau sind. Was ist das Gegenereignis?',
      'Gegenereignis zu „alle blau“: [[o.A]]', calc=False)
merge('BHS_TEIL_A', ['puzzle-zwei-teile-gleiche-farbe', 'puzzle-gegenwahrscheinlichkeit-deuten'])

V = []
for p, n in GA.grid([0.09, 0.12, 0.15, 0.08, 0.2, 0.05, 0.3], [3, 4, 5, 6], n=28):
    q = p / 100
    addmc(V, [pc(1 - (1 - q) ** n, 4), pc((1 - q) ** n, 3), pc(1 - (1 - q) ** (n - 1), 4), pc(q, 4)], p=dm(p), n=n)
GA.mc('lebensversicherung-auszahlung-jahre', 'B_119', 'Lebensversicherung', 2, 2, ['gegenwahrscheinlichkeit', 'baumdiagramm'], V, 21, 'Lebensversicherung', ['A5 5.4'],
      '''Die altersbedingte Sterbewahrscheinlichkeit eines Versicherungsnehmers wird modellhaft für jedes Jahr konstant mit $[[o.p]]\\,\\%$ angenommen. Er schließt eine Lebensversicherung ab, die im Falle seines Ablebens an seine Angehörigen ausbezahlt wird.

Kreuzen Sie die Wahrscheinlichkeit an, dass die Versicherung innerhalb der ersten $[[o.n]]$ Jahre nach Vertragsabschluss ausbezahlen muss.''',
      'Gegenereignis: Er überlebt alle $[[o.n]]$ Jahre.',
      '$1 - (1 - [[o.p]]\\,\\%)^{[[o.n]]}$ [[o.A]].')

V = []
for rt, ge, gr, gb in GA.grid([30, 25, 35, 40], [3, 4, 2], [20, 25, 30, 15], [4, 3, 5, 0], n=150):
    T = rt + ge + gr + gb
    g1 = [f'$\\frac{{{ge}}}{{{T}}} \\approx {r(ge / T, 4)}$', f'$\\frac{{{ge}}}{{{rt + gr}}} \\approx {r(ge / (rt + gr), 4)}$', f'$\\frac{{1}}{{4}}$' if gb else '$\\frac{1}{3}$']
    g2 = [f'die Ampel bei $n$ Ankünften kein einziges Mal Rot zeigt', f'die Ampel bei $n$ Ankünften genau einmal Rot zeigt', f'die Ampel bei $n$ Ankünften jedes Mal Rot zeigt']
    phases = f'Rot ${rt}$ s, Gelb ${ge}$ s, Grün ${gr}$ s' + (f', Grün blinkend ${gb}$ s' if gb else '')
    addgap(V, g1, g2, rt=rt, T=T, ph=phases)
GA.gap('ampel-gelbphase-wahrscheinlichkeit', 'B_329', 'Ampelschaltung', 1, 2, ['laplace', 'gegenwahrscheinlichkeit'], V, 21, 'Ampelschaltung', ['A5 5.3', 'A5 5.4'],
       f'''Eine Ampel hat folgendes Anzeigeprogramm (in einem Zyklus): [[o.ph]]. Man kommt zu einem zufälligen Zeitpunkt zur Ampel.

{GAPTXT}

Die Wahrscheinlichkeit, die Ampel bei einer Gelbphase anzutreffen, beträgt **(1)**; der Ausdruck $\\left(1 - \\frac{{[[o.rt]]}}{{[[o.T]]}}\\right)^n$ beschreibt die Wahrscheinlichkeit, dass **(2)**.''',
       'Wahrscheinlichkeit $=$ Dauer der Phase $:$ Dauer des ganzen Zyklus.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]')

GB = Gen('Binomialverteilung', fmt='BHS_TEIL_A', grade=11, seed=12406)
V = []
MON = [('Juni', 30, [15.2, 14, 16.5]), ('Juli', 31, [13.8, 12.4, 15]), ('August', 31, [12.3, 11, 13.6]), ('September', 30, [11, 9.6, 12])]
for (mo, dd, rs), d, k in GB.grid(MON, [5, 7, 4, 6], [1, 2], n=32):
    for rv in rs:
        p = rv / dd
        addmc(V, [pc(bincdf(k, d, p)), pc(1 - bincdf(k, d, p)), pc(bincdf(k - 1, d, p)), pc(math.comb(d, k) * p ** k * (1 - p) ** (d - k))], mo=mo, dd=dd, rv=dm(rv), d=d, k=k)
GB.mc('regentage-urlaub-binomial', 'B_253', 'Regentage', 2, 3, ['binomialverteilung'], V, 13, 'Regentage', ['A5 5.5'],
      '''In einem Urlaubsort gibt es im Monat [[o.mo]] ($[[o.dd]]$ Tage) durchschnittlich $[[o.rv]]$ Regentage. Eine Familie macht im [[o.mo]] dort Urlaub und bleibt $[[o.d]]$ Tage. Die Regentage werden als voneinander unabhängig angenommen.

Kreuzen Sie die Wahrscheinlichkeit an, dass während der Urlaubstage nicht mehr als $[[o.k]]$ Regentag(e) vorkommt bzw. vorkommen.''',
      'Binomialverteilung mit $n = [[o.d]]$ und $p = \\frac{[[o.rv]]}{[[o.dd]]}$; gesucht ist $P(X \\le [[o.k]])$.',
      '$P(X \\le [[o.k]])$ [[o.A]].')

GS = Gen('Statistik', fmt='BHS_TEIL_A', grade=10, seed=12407)
RS = GS.R
V = []
for _ in range(150):
    mi = RS.choice([92, 94, 96, 98])
    q1 = mi + RS.choice([3, 4, 4.5, 5])
    md = q1 + RS.choice([2, 2.5, 3, 4])
    q3 = md + RS.choice([3, 4, 5, 6])
    ma = q3 + RS.choice([3, 4, 5])
    t = [f'Mindestens $50\\,\\%$ der Kinder sind höchstens ${dm(md)}$ cm groß.', f'Die Spannweite beträgt ${dm(ma - mi)}$ cm.',
         f'Der Quartilsabstand beträgt ${dm(q3 - q1)}$ cm.', f'Mindestens $75\\,\\%$ der Kinder sind mindestens ${dm(q1)}$ cm groß.',
         f'Höchstens $25\\,\\%$ der Kinder sind größer als ${dm(q3)}$ cm.']
    f = [f'Mindestens $50\\,\\%$ der Kinder sind höchstens ${dm((mi + ma) / 2)}$ cm groß.' if (mi + ma) / 2 != md else f'Genau $50\\,\\%$ der Kinder sind kleiner als ${dm(q1)}$ cm.',
         f'Die Spannweite beträgt ${dm(q3 - q1)}$ cm.', f'Der Quartilsabstand beträgt ${dm(ma - mi)}$ cm.', f'Mindestens $75\\,\\%$ der Kinder sind höchstens ${dm(q1)}$ cm groß.',
         f'Die mittlere Körpergröße beträgt genau ${dm(md)}$ cm.']
    add2(V, RS, t, f, nR=2, nF=3, mi=mi, q1=dm(q1), md=dm(md), q3=dm(q3), ma=ma)
GS.mc2('kindergarten-koerpergroesse-kennzahlen', 'B_235', 'Körpergröße von Kindergartenkindern', 1, 2, ['boxplot', 'quartile'], V, 31, 'Körpergröße von Kindergartenkindern', ['A5 5.2'],
       '''Die gemessenen Körpergrößen von 4-jährigen Kindern haben folgende Kennzahlen geliefert: Minimum $[[o.mi]]$ cm, 1. Quartil $[[o.q1]]$ cm, Median $[[o.md]]$ cm, 3. Quartil $[[o.q3]]$ cm, Maximum $[[o.ma]]$ cm. Mit diesen Kennzahlen wird ein Boxplot erstellt.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
       'Spannweite $=$ Maximum $-$ Minimum, Quartilsabstand $= q_3 - q_1$; unterhalb des Medians liegen mindestens $50\\,\\%$ der Werte.',
       'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=False)
