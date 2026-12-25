"""Altmatura BHS, Haupttermin 2016 (2016-PT1) – Teil B Cluster HUM (Aufgaben 7–9). Grafiken (Stückkosten, Lösungsbereiche)
werden durch Funktionsgleichungen bzw. Ungleichungen ersetzt."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(16071)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def eu(x, d=2):
    """Eurobetrag im Mathemodus mit Tausendertrennung"""
    s = f'{x:,.{d}f}'.replace(',', ' ').replace('.', '{,}').replace(' ', '\\,')
    return s


def et(x, d=2):
    """Eurobetrag im Fließtext"""
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')


def solve(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if (f(lo) > 0) == (f(m) > 0):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def sx(c, var='x', first=False):
    if c == 0:
        return ''
    s = dm(abs(c))
    s = '' if s == '1' else s + ' '
    sign = ('-' if c < 0 else '') if first else (' - ' if c < 0 else ' + ')
    return f'{sign}{s}{var}'


# ---------------------------------------------------------------- 7 Sportartikel
T = Alt('bhs-2016-PT1-B-HUM-sportartikel', 'sportartikel-kosten-gewinn', 'Sportartikel: Kosten, Gewinn und Betriebsoptimum',
        ['teil b', 'kostenfunktion', 'gewinn', 'gleichungssystem', 'stammfunktion', 'betriebsoptimum'], grade=12, diff=3, mins=30)
T.context = 'Ein Unternehmen produziert verschiedene Sportartikel ($x$ in Mengeneinheiten ME, Kosten und Erlöse in Geldeinheiten GE).'
T.mc('a1', 'B-HUM 4.2', 'Die Kosten eines Sportartikels sind $K(x) = [[o.kv]] x + [[o.F]]$, die Kapazitätsgrenze liegt bei [[o.cap]] ME, der Preis beträgt [[o.p]] GE/ME. Wie groß ist der maximale Gewinn?',
     'Die Gewinnfunktion ist linear – wo liegt ihr Maximum?', '$G(x) = [[o.p]] x - ([[o.kv]] x + [[o.F]])$ ist streng monoton steigend, also Maximum am Rand: $G([[o.cap]]) = [[o.G]]$ GE.')
T.mc('b1', 'B-HUM 4.1', 'Für einen anderen Sportartikel gilt: Fixkosten [[o.d]] GE, Kostenkehre bei [[o.w]] ME, $K([[o.w]]) = [[o.Kw]]$ GE und $K([[o.x2]]) = [[o.K2]]$ GE. Welches Gleichungssystem bestimmt $K(x) = a x^3 + b x^2 + c x + d$?',
     'Kostenkehre = Wendestelle.', '$K(0) = [[o.d]]$, $K\'\'([[o.w]]) = 0$, $K([[o.w]]) = [[o.Kw]]$, $K([[o.x2]]) = [[o.K2]]$')
T.mc('b2', 'B-HUM 4.1', 'Welche Koeffizienten ergeben sich aus diesem Gleichungssystem?', 'Mit Technologie lösen.', '$a = [[o.a]]$, $b = [[o.b]]$, $c = [[o.c]]$, $d = [[o.d]]$')
T.mc('c1', 'B-HUM 4.4', 'Für einen dritten Sportartikel gilt $K\'(x) = [[o.ga]] x^2 - [[o.gb]] x + [[o.gc]]$, die Fixkosten betragen [[o.F3]] GE. Welche Kostenfunktion gehört dazu?',
     'Stammfunktion mit $K(0) = [[o.F3]]$.', '$K(x) = [[o.ka]] x^3 - [[o.kb]] x^2 + [[o.gc]] x + [[o.F3]]$')
T.mc('c2', 'B-HUM 4.3', 'Bei welcher Produktionsmenge liegt das Betriebsoptimum dieses dritten Sportartikels?', 'Minimum der Stückkostenfunktion $\\overline{K}(x) = \\frac{K(x)}{x}$.',
     '$\\overline{K}\'(x) = 0 \\Rightarrow x \\approx [[o.xo]]$ ME')
V = []
for (kv, F, p, cap), (a, w, c, d, x2), (ga, gb, gc, F3) in grid([(25, 300, 40, 50), (18, 500, 30, 60), (12, 800, 20, 150), (30, 400, 45, 40)],
                                                               [(0.2, 5, 50, 2900, 9), (0.1, 6, 40, 2000, 10), (0.5, 4, 60, 1500, 8), (0.25, 4, 30, 1200, 10), (0.2, 6, 45, 2500, 11)],
                                                               [(0.15, 0.6, 5, 30), (0.03, 0.6, 8, 120), (0.06, 0.9, 6, 80), (0.12, 1.2, 10, 50)]):
    b = -3 * a * w
    K = lambda x: a * x ** 3 + b * x ** 2 + c * x + d
    G = (p - kv) * cap - F
    ka, kb = ga / 3, gb / 2
    K3 = lambda x: ka * x ** 3 - kb * x ** 2 + gc * x + F3
    xo = solve(lambda x: (3 * ka * x ** 2 - 2 * kb * x + gc) * x - K3(x), 0.5, 200)
    xw = kb / (3 * ka)
    V.append(dict(kv=kv, F=F, p=p, cap=cap, G=G, d=d, w=w, Kw=dm(round(K(w), 2)), x2=x2, K2=dm(round(K(x2), 2)), a=dm(a), b=dm(b), c=c,
                  ga=dm(ga), gb=dm(gb), gc=gc, F3=F3, ka=dm(round(ka, 4)), kb=dm(kb), xo=dm(round(xo, 1)),
                  a1A=f'${G}$ GE (bei {cap} ME)', a1B=f'${p * cap}$ GE (bei {cap} ME)', a1C=f'${p - kv}$ GE (bei 1 ME)', a1D=f'${(p - kv) * cap}$ GE (bei {cap} ME)',
                  b1A=f'$K(0) = {d}$, $K\'\'({w}) = 0$, $K({w}) = {dm(round(K(w), 2))}$, $K({x2}) = {dm(round(K(x2), 2))}$',
                  b1B=f'$K(0) = {d}$, $K\'({w}) = 0$, $K({w}) = {dm(round(K(w), 2))}$, $K({x2}) = {dm(round(K(x2), 2))}$',
                  b1C=f'$K(0) = 0$, $K\'\'({w}) = 0$, $K({w}) = {dm(round(K(w), 2))}$, $K({x2}) = {dm(round(K(x2), 2))}$',
                  b1D=f'$K({d}) = 0$, $K\'\'({w}) = 0$, $K\'({w}) = {dm(round(K(w), 2))}$, $K({x2}) = {dm(round(K(x2), 2))}$',
                  b2A=f'$a = {dm(a)}$, $b = {dm(b)}$, $c = {c}$', b2B=f'$a = {dm(a)}$, $b = {dm(-b)}$, $c = {c}$', b2C=f'$a = {dm(-a)}$, $b = {dm(b)}$, $c = {c}$',
                  b2D=f'$a = {dm(a)}$, $b = {dm(round(-2 * a * w, 3))}$, $c = {c}$',
                  c1A=f'$K(x) = {dm(round(ka, 4))} x^3 - {dm(kb)} x^2 + {gc} x + {F3}$', c1B=f'$K(x) = {dm(ga)} x^3 - {dm(gb)} x^2 + {gc} x + {F3}$',
                  c1C=f'$K(x) = {dm(round(ka, 4))} x^3 - {dm(kb)} x^2 + {gc} x$', c1D=f'$K(x) = {dm(round(2 * ga, 4))} x - {dm(gb)} + {F3}$',
                  c2A=f'$\\approx {dm(round(xo, 1))}$ ME', c2B=f'$\\approx {dm(round(xw, 1))}$ ME', c2C=f'$\\approx {dm(round(xo * 2, 1))}$ ME', c2D=f'$\\approx {dm(round(xo / 2, 1))}$ ME'))
T.write(V)

# ---------------------------------------------------------------- 8 Renovierungskredit
T = Alt('bhs-2016-PT1-B-HUM-renovierungskredit', 'renovierungskredit-raten-zinssatz', 'Renovierungskredit: Raten, Zinssatz und Annuitätenzuschuss',
        ['teil b', 'finanzmathematik', 'kredit', 'rentenrechnung', 'effektivzinssatz', 'tilgungsplan'], grade=12, diff=4, mins=35)
T.context = 'Für eine Wohnungsrenovierung wird ein Kredit in Höhe von € [[o.St]] benötigt (Spesen und Gebühren bleiben unberücksichtigt).'
T.mc('a1', 'B-HUM 3.2', 'Privat wird der Kredit zu $[[o.ia]] \\%$ p. a. angeboten. Zurückgezahlt werden € [[o.A1t]] nach einem Jahr und zwei gleich hohe Raten nach 3 und nach 4 Jahren. Wie hoch ist eine Rate?',
     'Barwerte aller Zahlungen = Kreditsumme.', '$[[o.S]] = [[o.A1]] \\cdot [[o.qa]]^{-1} + R \\cdot [[o.qa]]^{-3} + R \\cdot [[o.qa]]^{-4} \\Rightarrow R \\approx [[o.Ra]]$ €')
T.mc('a2', 'B-HUM 3.4', 'Warum wird die Rate kleiner, wenn beide Raten früher bezahlt werden?', 'Wie lange wird die Restschuld verzinst?',
     'Die ausstehende Schuld wird über eine kürzere Zeitspanne verzinst, daher reichen niedrigere Raten.')
T.mc('b1', 'B-HUM 3.3', 'Eine Bank bietet [[o.n]] Monatsraten zu je € [[o.Rmt]] bei $[[o.ib]] \\%$ p. a. Welcher äquivalente Monatszinssatz gehört dazu, und sind die Raten vor- oder nachschüssig?',
     '$i_{12} = \\sqrt[12]{1 + i} - 1$; Barwert der Raten mit der Kreditsumme vergleichen.', '$i_{12} \\approx [[o.i12]] \\%$; [[o.wie]] ergibt die Kreditsumme: [[o.art]].')
T.mc('c1', 'B-HUM 3.4', 'Ein Kredit über die gesamte Summe wird mit [[o.m]] nachschüssigen Halbjahresraten zu je € [[o.Hht]] getilgt; das Land übernimmt $[[o.z]] \\%$ jeder Rate. Wie hoch ist der effektive Jahreszinssatz für die Kreditnehmerin?',
     'Eigene Rate $= [[o.Hh]] \\cdot [[o.zf]]$; Barwertgleichung nach $i_2$ lösen.', 'Rate € $[[o.Hz]]$; $i_2 \\approx [[o.i2]] \\%$, also $i = (1 + i_2)^2 - 1 \\approx [[o.ie]] \\%$')
T.mc('c2', 'B-HUM 3.4', 'Wie hoch müsste der Zuschuss pro Halbjahresrate sein, damit sich ein effektiver Jahreszinssatz von $0 \\%$ ergibt?', 'Ohne Zinsen: Summe der Raten = Kreditsumme.',
     '$\\frac{[[o.S]]}{[[o.m]]} = [[o.R0]]$ €, also Zuschuss $[[o.Hh]] - [[o.R0]] = [[o.Z0]]$ €')
T.mc('d1', 'B-HUM 3.4', 'In einem Tilgungsplan steht im 1. Semester als Annuität € 0,00 und im 2. Semester als Tilgungsanteil € 0,00. Was bedeutet das?', 'Was wird jeweils zurückgezahlt?',
     'Im 1. Semester wird nichts zurückgezahlt (die Zinsen erhöhen die Schuld), im 2. Semester werden nur die Zinsen bezahlt.')
V = []
for S, (ia, A1), (n, ib), (m, z) in grid([30000, 20000, 40000, 25000], [(2, 8000), (1.5, 6000), (2.5, 10000), (3, 5000)], [(60, 4.58), (48, 3.9), (72, 5.2), (36, 4.2)],
                                         [(10, 10), (12, 15), (8, 10), (10, 20)]):
    qa = 1 + ia / 100
    Ra = (S - A1 / qa) / (qa ** -3 + qa ** -4)
    i12 = (1 + ib / 100) ** (1 / 12) - 1
    vor = R.random() < 0.5
    Rm = S * i12 / (1 - (1 + i12) ** -n) / ((1 + i12) if vor else 1)
    Rm = round(Rm, 2)
    Bn = Rm * (1 - (1 + i12) ** -n) / i12
    Hh = round(S / m * 1.16 / 10) * 10
    Hz = Hh * (1 - z / 100)
    if Hz * m <= S:
        continue
    i2 = solve(lambda x: Hz * (1 - (1 + x) ** -m) / x - S, 1e-6, 0.2)
    ie = (1 + i2) ** 2 - 1
    R0 = S / m
    V.append(dict(St=et(S, 0), S=eu(S, 0), ia=dm(ia), qa=dm(qa), A1t=et(A1, 0), A1=eu(A1, 0), Ra=eu(Ra), n=n, Rmt=et(Rm), ib=dm(ib), i12=dm(round(i12 * 100, 4)),
                  wie='der nachschüssige Barwert der Raten' if not vor else 'erst der vorschüssige Barwert der Raten', art='nachschüssig' if not vor else 'vorschüssig',
                  m=m, Hht=et(Hh, 0), Hh=eu(Hh, 0), z=z, zf=dm(1 - z / 100), Hz=eu(Hz), i2=dm(round(i2 * 100, 3)), ie=dm(round(ie * 100, 2)), R0=eu(R0), Z0=eu(Hh - R0),
                  a1A=f'$\\approx {eu(Ra)}$ €', a1B=f'$\\approx {eu((S - A1) / 2)}$ €', a1C=f'$\\approx {eu((S * qa ** 4 - A1 * qa ** 3) / 2)}$ €', a1D=f'$\\approx {eu((S - A1) / (qa ** -1 + qa ** -2))}$ €',
                  a2A='kürzere Verzinsung der Restschuld', a2B='höherer Zinssatz bei früherer Zahlung', a2C='Die erste Rate wird dadurch kleiner.', a2D='Frühere Raten werden abgezinst und zählen dadurch weniger.',
                  b1A=f'$\\approx {dm(round(i12 * 100, 4))} \\%$; {"vorschüssig" if vor else "nachschüssig"}', b1B=f'$\\approx {dm(round(i12 * 100, 4))} \\%$; {"nachschüssig" if vor else "vorschüssig"}',
                  b1C=f'$\\approx {dm(round(ib / 12, 4))} \\%$; {"vorschüssig" if vor else "nachschüssig"}', b1D=f'$\\approx {dm(round(ib / 12, 4))} \\%$; {"nachschüssig" if vor else "vorschüssig"}',
                  c1A=f'$\\approx {dm(round(ie * 100, 2))} \\%$', c1B=f'$\\approx {dm(round(i2 * 100, 2))} \\%$', c1C=f'$\\approx {dm(round(i2 * 200, 2))} \\%$' if abs(i2 * 200 - ie * 100) > 0.01 else f'$\\approx {dm(round(ie * 100 + 1, 2))} \\%$',
                  c1D=f'$\\approx {dm(round(solve(lambda x: Hh * (1 - (1 + x) ** -m) / x - S, 1e-6, 0.3) * 100, 2))} \\%$',
                  c2A=f'$\\approx {eu(Hh - R0)}$ €', c2B=f'$\\approx {eu(R0)}$ €', c2C=f'$\\approx {eu(Hh * z / 100)}$ €', c2D=f'$\\approx {eu(Hh * m - S)}$ €',
                  d1A='Sem. 1: keine Zahlung; Sem. 2: nur Zinsen', d1B='Sem. 1: nur Zinsen; Sem. 2: keine Zahlung', d1C='In beiden Semestern ist der Kredit zinsfrei.', d1D='Die Restschuld ist in beiden Semestern null.'))
T.write(V)

# ---------------------------------------------------------------- 9 Gürtelproduktion
T = Alt('bhs-2016-PT1-B-HUM-gürtelproduktion', 'guertelproduktion-lineare-optimierung', 'Gürtelproduktion: Lineare Optimierung', ['teil b', 'lineare-optimierung', 'ungleichungen', 'zielfunktion'],
        grade=11, diff=3, mins=25)
T.context = 'Ein Unternehmen stellt verschiedene Ledergürtel her. $x$ und $y$ bezeichnen die pro Tag produzierten Stückzahlen zweier Marken.'
T.mc('a1', 'B-HUM 2.1', 'Ein Gürtel der Marke A braucht [[o.ta]] min, einer der Marke B [[o.tb]] min; pro Tag stehen höchstens [[o.T]] min zur Verfügung. Es können maximal [[o.M]] Gürtel pro Tag produziert werden. Welche Ungleichungen gelten?',
     'Zeit- und Stückzahlbeschränkung.', '$[[o.ta]] x + [[o.tb]] y \\le [[o.T]]$ und $x + y \\le [[o.M]]$')
T.mc('b1', 'B-HUM 2.1', 'Eine Begrenzungsgerade des Lösungsbereichs geht durch $(0 \\mid [[o.y0]])$ und $([[o.x0]] \\mid 0)$. Welche Gleichung hat sie?', 'Steigung $= -\\frac{[[o.y0]]}{[[o.x0]]}$.',
     '$y = [[o.k]] x + [[o.y0]]$')
T.mc('c1', 'B-HUM 2.2', 'Lösungsbereich: $x \\ge 0$, $y \\ge 0$, $x \\le [[o.xm]]$, $y \\le [[o.ym]]$, $x + y \\le [[o.s]]$. Der Gewinn $Z(x, y) = [[o.p]] x + [[o.q]] y$ (in €) soll maximal werden. Welche Mengen sind optimal?',
     'Eckpunkte des Lösungsbereichs in $Z$ einsetzen.', 'Optimum im Eckpunkt $([[o.xo]] \\mid [[o.yo]])$: $Z = [[o.Zo]]$ €')
T.mc('d1', 'B-HUM 2.2', 'Jemand behauptet, der maximale Gewinn werde in einem Punkt im Inneren des Lösungsbereichs erreicht. Warum ist das – unabhängig von der Zielfunktion – falsch?', 'Wo liegt das Optimum einer linearen Zielfunktion?',
     'Das Optimum einer linearen Zielfunktion liegt immer am Rand des Lösungsbereichs (in einem Eckpunkt bzw. auf einer Randkante).')
V = []
for (ta, tb, T_, M), (y0, x0), (xm, ym, s), (p, q) in grid([(5, 2, 600, 200), (4, 3, 720, 200), (6, 2, 900, 250), (3, 2, 480, 180)], [(100, 200), (120, 160), (60, 240), (150, 100)],
                                                         [(100, 60, 120), (80, 70, 110), (90, 50, 120), (120, 80, 160)], [(2, 3), (3, 2), (4, 5), (5, 3)]):
    verts = [(0, 0), (xm, 0), (xm, s - xm), (s - ym, ym), (0, ym)]
    best = max(verts, key=lambda v: p * v[0] + q * v[1])
    Zo = p * best[0] + q * best[1]
    alt = sorted({v for v in verts if v != best}, key=lambda v: -(p * v[0] + q * v[1]))
    k = -y0 / x0
    V.append(dict(ta=ta, tb=tb, T=T_, M=M, y0=y0, x0=x0, k=dm(round(k, 4)) if abs(k * 1000 - round(k * 1000)) < 1e-9 else f'-\\frac{{{y0}}}{{{x0}}}', xm=xm, ym=ym, s=s, p=p, q=q,
                  xo=best[0], yo=best[1], Zo=Zo,
                  a1A=f'${ta} x + {tb} y \\le {T_}$, $x + y \\le {M}$', a1B=f'${tb} x + {ta} y \\le {T_}$, $x + y \\le {M}$', a1C=f'${ta} x + {tb} y \\ge {T_}$, $x + y \\ge {M}$',
                  a1D=f'${ta} x + {tb} y \\le {M}$, $x + y \\le {T_}$',
                  b1A=f'$y = {dm(round(k, 4))} x + {y0}$', b1B=f'$y = {dm(round(-x0 / y0, 4))} x + {y0}$', b1C=f'$y = {dm(round(-k, 4))} x + {y0}$', b1D=f'$y = {dm(round(k, 4))} x + {x0}$',
                  c1A=f'$x = {best[0]}$, $y = {best[1]}$; $Z = {Zo}$ €', c1B=f'$x = {alt[0][0]}$, $y = {alt[0][1]}$; $Z = {p * alt[0][0] + q * alt[0][1]}$ €',
                  c1C=f'$x = {alt[1][0]}$, $y = {alt[1][1]}$; $Z = {p * alt[1][0] + q * alt[1][1]}$ €', c1D=f'$x = {xm}$, $y = {ym}$; $Z = {p * xm + q * ym}$ €',
                  d1A='Das Optimum liegt immer am Rand.', d1B='Das Optimum liegt immer im Ursprung.', d1C='Im Inneren ist die Zielfunktion konstant.', d1D='Innere Punkte erfüllen die Ungleichungen nicht.'))
for v in V:
    v['b1A'] = f'$y = {v["k"]} x + {v["y0"]}$'
T.write(V)
