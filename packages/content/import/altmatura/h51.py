"""Altmatura BHS – Teil B 2019-PT2/PT3, Teile ohne SRDP-Gegenstück: Roborowski-Zwerghamster BAfEP (a2, b, c2), Regenschirm BAfEP (a), Wasserski-Wettbewerb HTL (c).
Internet BAfEP 2019-PT2: a und c im SRDP-Pool, b1 ist eine reine Einheitenumrechnung."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid

seed(32151)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Roborowski-Zwerghamster (BAfEP)
T = Alt('bhs-2019-PT3-B-BAFEP-roborowski zwerghamster', 'zwerghamster-wendestelle-nahrungsmenge-logarithmus-boxplot', 'Roborowski-Zwerghamster: Wendestelle deuten, Logarithmusformel umformen und Boxplot beurteilen',
        ['teil b', 'wendestelle', 'logarithmus', 'formel-umformen', 'boxplot'], grade=11, diff=2, mins=15)
T.context = 'Die Körpermasse von Zwerghamstern in den ersten Lebenswochen wird durch eine Polynomfunktion 3. Grades $f$ beschrieben ($t$ in Wochen, $f(t)$ in g).'
T.mc('a2', ['B-BAFEP 3.1', 'A4 4.3'], 'Zur Zeit $t_1$ gilt $f\'\'(t_1) = 0$ und $f\'(t_1) > 0$. Was bedeutet $t_1$ im Sachzusammenhang?', 'Wendestelle mit positiver Steigung', '[[o.a2A]]')
T.mc('b1', ['B-BAFEP 3.3', 'A3 3.2'], 'Für die täglich aufgenommene Nahrungsmenge $N$ (in g) eines Hamsters mit der Körpermasse $M$ (in g) gilt $N = [[o.p]] \\cdot \\ln(M) - [[o.q]]$. Wie viel Nahrung nimmt ein Hamster mit [[o.M]] g täglich auf?', '$\\ln$ ist der natürliche Logarithmus.', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.3', 'A2 2.1'], 'Wie lautet die Formel nach $M$ umgeformt?', 'Zuerst $\\ln(M)$ isolieren, dann $e^{\\ldots}$', '[[o.b2A]]')
T.mc('c2', ['A5 5.3'], 'Im Boxplot der Kopf-Rumpf-Längen einer Hamsterpopulation liegt [[o.kw]] bei [[o.L]] cm. Jemand behauptet: „Es gibt mindestens 1 Hamster mit genau [[o.L]] cm.“ Warum muss das nicht stimmen?', 'Wie werden Quartile bei gerader Anzahl berechnet?', '[[o.c2A]]')
V = []
for (p, q), M, (kw, L) in grid([(1.422, 1.78), (1.5, 2.1), (1.3, 1.5), (1.6, 2.4), (1.2, 1.2)], [25, 30, 35, 40, 45], [('der Median', 7), ('das 1. Quartil', 6.5), ('das 3. Quartil', 7.5), ('der Median', 6.8)]):
    o = dict(p=dm(p), q=dm(q), M=M, kw=kw, L=de(L))
    o.update(four('a2', 'Zu diesem Zeitpunkt nimmt die Körpermasse am stärksten zu (maximale Zunahmerate).',
                  ['Zu diesem Zeitpunkt ist die Körpermasse am größten.', 'Ab diesem Zeitpunkt nimmt die Körpermasse ab.', 'Zu diesem Zeitpunkt nimmt die Körpermasse am schwächsten zu.',
                   'Zu diesem Zeitpunkt ist die Körpermasse halb so groß wie bei einem ausgewachsenen Hamster.']))
    N = p * math.log(M) - q
    g = lambda x: f'rund {de(round(x, 2))} g'
    o.update(four('b1', g(N), [g(p * math.log10(M) - q), g(p * math.log(M - q)), g(p * math.log(M) + q), g(math.log(p * M) - q)]))
    fm = lambda s: f'$M = {s}$'
    o.update(four('b2', fm(f'e^{{\\frac{{N + {dm(q)}}}{{{dm(p)}}}}}'), [fm(f'e^{{\\frac{{N - {dm(q)}}}{{{dm(p)}}}}}'), fm(f'\\ln\\left(\\frac{{N + {dm(q)}}}{{{dm(p)}}}\\right)'),
                                                                     fm(f'\\frac{{e^N + {dm(q)}}}{{{dm(p)}}}'), fm(f'10^{{\\frac{{N + {dm(q)}}}{{{dm(p)}}}}}')]))
    o.update(four('c2', f'{kw[0].upper() + kw[1:]} kann ein Mittelwert zweier Messwerte sein, der selbst nicht in den Daten vorkommt.',
                  ['Im Boxplot sind nur die Extremwerte echte Messwerte, alle anderen Kennzahlen sind geschätzt.', f'Weil {L} cm innerhalb der Box liegt, kann kein Hamster genau so lang sein.',
                   'Ein Boxplot zeigt nur relative Häufigkeiten, keine Längen.', f'Weil {kw} immer kleiner als das arithmetische Mittel ist.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Regenschirm (BAfEP)
T = Alt('bhs-2019-PT3-B-BAFEP-regenschirm', 'regenschirm-schnur-cosinussatz-rechter-winkel', 'Regenschirm: Aufhängung mit Cosinussatz und mit rechtem Winkel',
        ['teil b', 'trigonometrie', 'cosinussatz', 'pythagoras', 'quadratische-gleichung'], grade=11, diff=2, mins=15)
T.context = 'An den Enden $A$ und $B$ eines Regenschirms ist eine [[o.S]] cm lange Schnur befestigt; der Schirm hängt mit der Schnur an einem Haken $C$.'
T.mc('a1', ['B-BAFEP 2.2', 'A2 2.12'], 'Die beiden Schnurabschnitte schließen einen Winkel von [[o.g]]° ein, und $A$ ist [[o.a]] cm vom Haken entfernt. Wie lang ist der Schirm $\\overline{AB}$?', 'Cosinussatz mit $\\overline{AC} = [[o.a]]$ und $\\overline{BC} = [[o.S]] - [[o.a]]$', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 2.2', 'A2 2.6'], 'Derselbe Schirm wird so aufgehängt, dass die Schnurabschnitte einen rechten Winkel einschließen. Welche Entfernungen kann $A$ dann vom Haken haben?', '$x^2 + ([[o.S]] - x)^2 = \\overline{AB}^2$', '[[o.a2A]]')
V = []
for S, g, a in grid([110, 100, 120, 90, 130], [120, 110, 130, 115], [25, 20, 30, 35]):
    b = S - a
    ab = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(g)))
    D = 2 * ab * ab - S * S
    if D <= 0:
        continue
    x1, x2 = (S - math.sqrt(D)) / 2, (S + math.sqrt(D)) / 2
    o = dict(S=S, g=g, a=a)
    cm = lambda x: f'rund {de(round(x, 2))} cm'
    o.update(four('a1', cm(ab), [cm(math.sqrt(a * a + b * b + 2 * a * b * math.cos(math.radians(g)))), cm(math.sqrt(a * a + b * b)), cm(a + b), cm(math.sqrt(a * a + b * b - 2 * a * b * math.sin(math.radians(g))))]))
    tw = lambda u, v: f'rund {de(round(u, 2))} cm oder rund {de(round(v, 2))} cm'
    o.update(four('a2', tw(x1, x2), [tw(S / 2, S / 2), tw(ab / math.sqrt(2), S - ab / math.sqrt(2)), tw(x1 / 2, S - x1 / 2), tw(a, b)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wasserski-Wettbewerb (HTL)
T = Alt('bhs-2019-PT3-B-HTL-wasserski wettbewerb', 'wasserski-reifen-tangentialvektor-aufprallpunkt', 'Wasserski-Wettbewerb: Tangentialrichtung am Kreis und Aufprallpunkt des Reifenfahrers',
        ['teil b', 'vektoren', 'skalarprodukt', 'kreis', 'einheitsvektor'], grade=12, diff=2, mins=10)
T.context = 'Ein Reifen wird von einem Motorboot gezogen. Sein Weg von $B$ nach $C$ ist kreisförmig mit dem Mittelpunkt $M = ([[o.mx]] \\mid [[o.my]])$; in $C = ([[o.cx]] \\mid [[o.cy]])$ wird der Reifenfahrer in tangentialer Richtung $\\vec{a}$ (nach links oben) aus dem Reifen geschleudert ($x$, $y$ in m).'
T.mc('c1', ['B-HTL 2.1', 'A2 2.11'], 'Warum gilt $\\vec{a} \\cdot \\overrightarrow{MC} = 0$?', 'Tangente und Radius am Berührpunkt', '[[o.c1A]]')
T.mc('c2', ['B-HTL 2.1', 'A2 2.11'], 'Der Reifenfahrer fällt [[o.d]] m vom Punkt $C$ entfernt ins Wasser. In welchem Punkt?', '$C + [[o.d]] \\cdot \\vec{a}_0$ mit dem Einheitsvektor $\\vec{a}_0$ von $\\vec{a}$', '[[o.c2A]]')
V = []
for (mx, my), (ux, uy), d in grid([(130, 80), (100, 60), (150, 90), (120, 70), (90, 50)], [(40, 20), (30, 40), (20, 30), (36, 15), (24, 32)], [2, 3, 4, 5]):
    cx, cy = mx + ux, my + uy
    ax, ay = -uy, ux
    n = math.hypot(ax, ay)
    px, py = cx + d * ax / n, cy + d * ay / n
    o = dict(mx=mx, my=my, cx=cx, cy=cy, d=d)
    o.update(four('c1', 'Die Tangente an einen Kreis steht im Berührpunkt normal auf den Radius $MC$; das Skalarprodukt normaler Vektoren ist 0.',
                  ['$\\vec{a}$ und $\\overrightarrow{MC}$ sind parallel; das Skalarprodukt paralleler Vektoren ist 0.', 'Beide Vektoren haben die Länge 1.',
                   '$\\vec{a}$ zeigt zum Mittelpunkt $M$, daher heben sich die Vektoren auf.', 'Das Skalarprodukt zweier Vektoren in der Ebene ist immer 0.']))
    pt = lambda x, y: f'$({dm(round(x, 2))} \\mid {dm(round(y, 2))})$'
    o.update(four('c2', pt(px, py), [pt(cx + ax / n, cy + ay / n), pt(cx - d * ax / n, cy - d * ay / n), pt(cx + d * ux / math.hypot(ux, uy), cy + d * uy / math.hypot(ux, uy)), pt(cx + d * ay / n, cy + d * ax / n)]))
    V.append(o)
T.write(V)

skip('bhs-2019-PT2-B-BAFEP-internet', 'im-srdp-pool', 'a im SRDP-Pool (srdp-bhs-a-internet-nutzer-exponentielle-regression), c (srdp-bhs-b-modem-kabel-mobilfunk); b1 reine Einheitenumrechnung')
