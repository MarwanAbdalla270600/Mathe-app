"""Mathago Lineare Optimierung (BHS Teil B, Cluster HUM/BAFEP): B_147, B_184, B_317, B_138, B_121, B_141, B_174, B_124, B_133."""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Lineare_Optimierung', fmt='BHS_TEIL_B', grade=12, seed=11901)
R = G.R
TAGS = ['lineare-optimierung']
C_UNG = ['B-HUM 2.1']
C_OPT = ['B-HUM 2.2']


def co(a, var, first):
    if a == 0:
        return ''
    s = '' if abs(a) == 1 else dm(abs(a)) + ' \\cdot '
    sign = ('-' if a < 0 else '') if first else (' - ' if a < 0 else ' + ')
    return sign + s + var


def lin(a, b):
    return (co(a, 'x', True) + co(b, 'y', a == 0)).strip()


def ineq(a, b, op, c):
    return f'{lin(a, b)} {op} {dm(c)}'


def verts(cons):
    """cons: (a, b, c) für a·x + b·y <= c. Liefert die Eckpunkte des Bereichs."""
    pts = []
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(cons, 2):
        d = a1 * b2 - a2 * b1
        if abs(d) < 1e-12:
            continue
        x, y = (c1 * b2 - c2 * b1) / d, (a1 * c2 - a2 * c1) / d
        if all(a * x + b * y <= c + 1e-7 for a, b, c in cons):
            p = (round(x, 6) + 0.0, round(y, 6) + 0.0)
            if p not in pts:
                pts.append(p)
    return pts


def pt(p):
    return f'$x = {r(p[0], 1)}$, $y = {r(p[1], 1)}$'


def best(pts, f, mx=True):
    s = sorted([p for p in pts if p != (0.0, 0.0)], key=f, reverse=mx)
    if len(s) > 1 and abs(f(s[0]) - f(s[1])) < 0.01 * max(1, abs(f(s[0]))) * 0.01:
        return None
    return s


def eur(x):
    s = f'{x:,.2f}'.replace(',', 'X').replace('.', '{,}').replace('X', '\\,')
    return f'€ ${s}$'


# ---------------------------------------------------------------- B_147 a) Ungleichungssystem Nektar, b) Kostenminimum
V = []
for k1, a1, k2, a2, K, A in G.grid([0.6, 0.5, 0.7, 0.55], [0.25, 0.3, 0.2], [0.4, 0.35, 0.3, 0.45], [0.45, 0.5, 0.55], [400, 350, 500, 450], [310, 280, 360], n=200):
    s = lambda p, q, op, c: f'${ineq(p, q, op, c)}$'
    ok = f'{s(k1, k2, "\\le", K)} und {s(a1, a2, "\\le", A)}'
    w1 = f'{s(k1, a1, "\\le", K)} und {s(k2, a2, "\\le", A)}'
    w2 = f'{s(k1, k2, "\\ge", K)} und {s(a1, a2, "\\ge", A)}'
    w3 = f'{s(k1, k2, "\\le", A)} und {s(a1, a2, "\\le", K)}'
    addmc(V, [ok, w1, w2, w3], p1=round(k1 * 100), q1=round(a1 * 100), p2=round(k2 * 100), q2=round(a2 * 100), K=K, Am=A)
G.mc('nektar-ungleichungssystem', 'B_147', 'Getränkeproduktion', 1, 3, TAGS + ['ungleichungssystem'], V, 3, 'Getränkeproduktion', C_UNG,
     '''Ein Unternehmen stellt zwei Sorten von Nektar her. Sorte 1 enthält $[[o.p1]]\\,\\%$ Kirschsaft und $[[o.q1]]\\,\\%$ Apfelsaft, Sorte 2 enthält $[[o.p2]]\\,\\%$ Kirschsaft und $[[o.q2]]\\,\\%$ Apfelsaft. Man hat maximal $[[o.K]]$ Hektoliter (hl) Kirschsaft und $[[o.Am]]$ hl Apfelsaft zur Verfügung.

$x$ … Menge von Sorte 1 in hl, $y$ … Menge von Sorte 2 in hl ($x \\ge 0$, $y \\ge 0$)

Kreuzen Sie die beiden Ungleichungen an, die den Bereich der möglichen Herstellungsmengen (zusammen mit $x \\ge 0$, $y \\ge 0$) beschreiben.''',
     'Pro Saftsorte: Anteil in Sorte 1 mal $x$ plus Anteil in Sorte 2 mal $y$ darf die verfügbare Menge nicht überschreiten.',
     'Kirschsaft und Apfelsaft getrennt: [[o.A]]', calc=False)

V = []
for (X1, Y1), (X2, Y2), (X3, Y3), c1, c2 in G.grid([(300, 800), (250, 700), (350, 900)], [(400, 400), (450, 500), (500, 450)], [(700, 250), (650, 300), (800, 200)],
                                                   [300, 250, 200, 350], [150, 200, 120, 180], n=200):
    cons = [(-Y1, -X1, -X1 * Y1), (-Y2, -X2, -X2 * Y2), (-Y3, -X3, -X3 * Y3), (-1, 0, 0), (0, -1, 0), (1, 0, 900), (0, 1, 900)]
    pts = verts(cons)
    f = lambda p: c1 * p[0] + c2 * p[1]
    s = best(pts, f, mx=False)
    if not s or len(s) < 4:
        continue
    opts = [f'{pt(p)}, Kosten {eur(f(p))}' for p in s[:4]]
    m = lambda X, Y: f'\\frac{{x}}{{{X}}} + \\frac{{y}}{{{Y}}} \\ge 1'
    addmc(V, [opts[0], opts[1], opts[2], opts[3]], u1=m(X1, Y1), u2=m(X2, Y2), u3=m(X3, Y3), c1=c1, c2=c2)
G.mc('vitaminsaft-kostenminimum', 'B_147', 'Getränkeproduktion', 2, 4, TAGS + ['zielfunktion', 'minimum'], V, 3, 'Getränkeproduktion', C_OPT,
     '''Ein Unternehmen stellt aus $2$ hochwertigen Vitamingetränken eine neue Mischung her, die bestimmte Mindestmengen von $3$ Inhaltsstoffen enthalten muss. Für die Mengen $x$ (Vitaminsaft 1 in hl) und $y$ (Vitaminsaft 2 in hl) gilt:
$$[[o.u1]], \\quad [[o.u2]], \\quad [[o.u3]], \\quad 0 \\le x \\le 900, \\quad 0 \\le y \\le 900$$
Der 1. Vitaminsaft kostet dem Unternehmen € $[[o.c1]]$ pro hl, der 2. Saft € $[[o.c2]]$ pro hl. Die Mischung soll möglichst kostengünstig sein.

Kreuzen Sie die kostenminimale Mischung samt minimalen Kosten an.''',
     'Zielfunktion $K(x, y) = [[o.c1]] x + [[o.c2]] y$. Das Minimum wird in einem Eckpunkt des Lösungsbereichs angenommen.',
     'Eckpunkte berechnen und $K$ dort auswerten: Minimum bei [[o.A]].')
merge('BHS_TEIL_B', ['nektar-ungleichungssystem', 'vitaminsaft-kostenminimum'])

# ---------------------------------------------------------------- B_184 Hühnerfarm (welche Einkäufe sind möglich)
V = []
for (g6, m6), (g4, m4), p6, p4, Gm, Mm, B in G.grid([(3, 3), (4, 2), (2, 4)], [(1, 3), (2, 2)], [2.5, 2.8, 2.4], [1.7, 1.6, 1.9], [60, 50, 70], [80, 90, 70], [65, 70, 75, 60], n=300):
    ok = lambda x, y: g6 * x + g4 * y >= Gm and m6 * x + m4 * y >= Mm and p6 * x + p4 * y <= B + 1e-9
    tr, fa = [], []
    for x in range(0, 31, 2):
        for y in range(0, 41, 3):
            (tr if ok(x, y) else fa).append(f'$x = {x}$, $y = {y}$')
    if len(tr) < 4:
        continue
    add2(V, R, tr, fa, nR=2, nF=3, g6=g6, m6=m6, g4=g4, m4=m4, p6=dm(p6, 2), p4=dm(p4, 2), Gm=Gm, Mm=Mm, B=B)
G.mc2('eier-packungen-zulaessige-einkaeufe', 'B_184', 'Hühnerfarm', 2, 4, TAGS + ['ungleichungssystem', 'loesungsbereich'], V, 3, 'Hühnerfarm', C_UNG,
      '''Eier werden in Sechserpackungen und Viererpackungen verkauft. Die Sechserpackung kostet € $[[o.p6]]$ und enthält $[[o.g6]]$ große und $[[o.m6]]$ mittlere Eier, die Viererpackung kostet € $[[o.p4]]$ und enthält $[[o.g4]]$ große und $[[o.m4]]$ mittlere Eier.

Für eine Großküche sollen mindestens $[[o.Gm]]$ große und $[[o.Mm]]$ mittlere Eier eingekauft werden; dafür stehen maximal € $[[o.B]]$ zur Verfügung.

$x$ … Anzahl der Sechserpackungen, $y$ … Anzahl der Viererpackungen

Kreuzen Sie die beiden Einkäufe an, die alle Bedingungen erfüllen.''',
      'Ungleichungssystem: große Eier $\\ge [[o.Gm]]$, mittlere Eier $\\ge [[o.Mm]]$, Preis $\\le [[o.B]]$ – jede Kombination einsetzen.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, calc=False)

# ---------------------------------------------------------------- B_317 Konditorei a) Ungleichungen, b) Zielfunktion, c) Maximum
V = []
for S, T, k in G.grid([10, 12, 8, 15, 9], [25, 30, 20, 28], [2, 3], n=40):
    w = {2: 'doppelt', 3: 'dreimal'}[k]
    addmc(V, [f'$x \\le {S}$, $y \\le {T}$, $y \\ge {k} x$', f'$x \\le {S}$, $y \\le {T}$, $x \\ge {k} y$',
              f'$x \\ge {S}$, $y \\ge {T}$, $y \\ge {k} x$', f'$x \\le {S}$, $y \\le {T}$, $y \\le {k} x$'], S=S, T=T, w=w)
G.mc('konditorei-ungleichungssystem', 'B_317', 'Konditorei', 1, 2, TAGS + ['ungleichungssystem'], V, 6, 'Konditorei', C_UNG,
     '''In einer Konditorei können täglich höchstens $[[o.S]]$ Sachertorten und höchstens $[[o.T]]$ Topfentorten hergestellt werden. Es werden täglich mindestens [[o.w]] so viele Topfentorten wie Sachertorten hergestellt.

$x$ … Anzahl der Sachertorten, $y$ … Anzahl der Topfentorten

Kreuzen Sie das Ungleichungssystem an, das diesen Sachverhalt (zusammen mit $x, y \\ge 0$) beschreibt.''',
     '„Mindestens [[o.w]] so viele Topfentorten wie Sachertorten“: die Anzahl der Sachertorten wird vervielfacht.',
     '[[o.A]]', calc=False)

V = []
for k1, k2, v1, v2 in G.grid([10.5, 9.8, 11.2, 12], [8, 7.5, 6.9, 8.4], [34, 32, 36, 30], [26, 24, 28, 25], n=200):
    g1, g2 = round(v1 - k1, 2), round(v2 - k2, 2)
    addmc(V, [f'$G(x, y) = {lin(g1, g2)}$', f'$G(x, y) = {lin(v1, v2)}$', f'$G(x, y) = {lin(round(v1 + k1, 2), round(v2 + k2, 2))}$', f'$G(x, y) = {lin(g2, g1)}$'],
          k1=dm(k1, 2), k2=dm(k2, 2), v1=dm(v1, 2), v2=dm(v2, 2))
G.mc('konditorei-zielfunktion-gewinn', 'B_317', 'Konditorei', 1, 2, TAGS + ['zielfunktion'], V, 6, 'Konditorei', C_OPT,
     '''In einer anderen Konditorei betragen die Fertigungskosten für eine Sachertorte € $[[o.k1]]$, jene für eine Topfentorte € $[[o.k2]]$. Der Verkaufspreis beträgt für eine Sachertorte € $[[o.v1]]$, für eine Topfentorte € $[[o.v2]]$. Es werden $x$ Sachertorten und $y$ Topfentorten verkauft.

Kreuzen Sie die Gleichung der Zielfunktion $G$ zur Beschreibung des Gewinns in Euro an.''',
     'Gewinn pro Stück $=$ Verkaufspreis $-$ Fertigungskosten.',
     '[[o.A]]', calc=False)

V = []
for X, Y, Sm, a, b in G.grid([30, 25, 35, 40], [20, 15, 25], [45, 40, 50, 55], [25, 20, 30, 18], [20, 24, 15, 28], n=200):
    cons = [(1, 0, X), (0, 1, Y), (1, 1, Sm), (-1, 0, 0), (0, -1, 0)]
    pts = verts(cons)
    f = lambda p: a * p[0] + b * p[1]
    s = best(pts, f)
    if not s or len(s) < 4 or Sm >= X + Y or Sm <= max(X, Y):
        continue
    addmc(V, [f'{pt(p)}, Gewinn {eur(f(p))}' for p in s[:4]], X=X, Y=Y, Sm=Sm, a=a, b=b)
G.mc('torten-maximaler-gewinn', 'B_317', 'Konditorei', 2, 3, TAGS + ['zielfunktion', 'maximum'], V, 7, 'Konditorei', C_OPT,
     '''Für die tägliche Produktion von $x$ Erdbeertorten und $y$ Linzer Torten gelten die Einschränkungen
$$x \\ge 0, \\quad y \\ge 0, \\quad x \\le [[o.X]], \\quad y \\le [[o.Y]], \\quad x + y \\le [[o.Sm]]$$
Die Zielfunktion $Z(x, y) = [[o.a]] x + [[o.b]] y$ beschreibt den täglichen Gewinn in Euro.

Kreuzen Sie die gewinnmaximale Produktion und den maximalen Gewinn an.''',
     'Eckpunkte des Lösungsbereichs bestimmen und $Z$ in jedem Eckpunkt auswerten.',
     'Der größte Wert von $Z$ wird angenommen bei [[o.A]].')
merge('BHS_TEIL_B', ['konditorei-ungleichungssystem', 'konditorei-zielfunktion-gewinn', 'torten-maximaler-gewinn'])

# ---------------------------------------------------------------- B_138 Hustensaft
V = []
for L, Xm, Ym, p1, p2 in G.grid([500, 400, 600, 450], [6000, 5000, 7000], [4000, 3000, 3500], [5.4, 5.9, 4.8, 5.2], [9.6, 11.2, 10.4, 8.6], n=200):
    cons = [(0.05, 0.1, L), (1, 0, Xm), (0, 1, Ym), (-1, 0, 0), (0, -1, 0)]
    pts = verts(cons)
    f = lambda p: p1 * p[0] + p2 * p[1]
    s = best(pts, f)
    if not s or len(s) < 4:
        continue
    addmc(V, [f'{pt(p)}, Erlös {eur(f(p))}' for p in s[:4]], L=L, Xm=Xm, Ym=Ym, p1=dm(p1, 2), p2=dm(p2, 2))
G.mc('hustensaft-maximaler-erloes', 'B_138', 'Hustensaft', 2, 3, TAGS + ['zielfunktion', 'maximum'], V, 7, 'Hustensaft', C_OPT,
     '''Ein Unternehmen füllt pro Tag höchstens $[[o.L]]$ Liter Hustensaft in $x$ Flaschen mit $50$ ml und $y$ Flaschen mit $100$ ml ab. Pro Tag können höchstens $[[o.Xm]]$ der kleinen und höchstens $[[o.Ym]]$ der großen Flaschen verkauft werden. Der Verkaufspreis für eine 50-ml-Flasche beträgt € $[[o.p1]]$, für eine 100-ml-Flasche € $[[o.p2]]$.

Kreuzen Sie an, wie viele Flaschen jeder Größe verkauft werden sollen, um einen maximalen Erlös zu erzielen.''',
     'Einschränkung durch die Abfüllmenge: $0{,}05 x + 0{,}1 y \\le [[o.L]]$. Zielfunktion $E(x, y) = [[o.p1]] x + [[o.p2]] y$.',
     'Auswertung von $E$ in den Eckpunkten liefert [[o.A]].')

# ---------------------------------------------------------------- B_121 Weinhandel
V = []
for Xm, Ym, S, a, b in G.grid([20, 25, 30, 15], [20, 25, 35, 18], [30, 35, 40, 45], [1.5, 2, 1.8, 2.4], [2.5, 3, 2.2, 1.6], n=200):
    if S >= Xm + Ym or S <= max(Xm, Ym):
        continue
    cons = [(1, 0, Xm), (0, 1, Ym), (1, 1, S), (-1, 0, 0), (0, -1, 0)]
    pts = verts(cons)
    f = lambda p: a * p[0] + b * p[1]
    s = best(pts, f)
    if not s or len(s) < 4:
        continue
    addmc(V, [f'{pt(p)}, Gewinn {eur(f(p))}' for p in s[:4]], Xm=Xm, Ym=Ym, S=S, a=dm(a, 2), b=dm(b, 2))
G.mc('weinhandel-maximaler-gewinn', 'B_121', 'Weinhandel', 2, 3, TAGS + ['ungleichungssystem', 'zielfunktion'], V, 8, 'Weinhandel', C_UNG + C_OPT,
     '''Ein Weinhändler kann bei einem Fest höchstens $[[o.Xm]]$ Flaschen Weißwein und höchstens $[[o.Ym]]$ Flaschen Rotwein verkaufen. Er kann an diesem Tag aber nur höchstens $[[o.S]]$ Flaschen bei seinem Verkaufsstand unterbringen. Der Gewinn beträgt bei einer Flasche Weißwein € $[[o.a]]$ und bei einer Flasche Rotwein € $[[o.b]]$.

$x$ … Anzahl der Weißweinflaschen, $y$ … Anzahl der Rotweinflaschen

Kreuzen Sie die Lieferung an, bei der der Händler maximalen Gewinn hat.''',
     'Ungleichungen $x \\le [[o.Xm]]$, $y \\le [[o.Ym]]$, $x + y \\le [[o.S]]$, $x, y \\ge 0$; Zielfunktion $G(x, y) = [[o.a]] x + [[o.b]] y$.',
     'Auswertung von $G$ in den Eckpunkten liefert [[o.A]].')

# ---------------------------------------------------------------- B_141 Kostenanalyse c)
V = []
for Xm, Ym, S, k1, k2, v1, v2 in G.grid([70, 60, 80], [100, 90, 110], [140, 130, 150, 160], [21, 18, 24], [15, 12, 17], [51, 45, 48], [39, 36, 33], n=300):
    if S >= Xm + Ym or S <= max(Xm, Ym):
        continue
    cons = [(1, 0, Xm), (0, 1, Ym), (1, 1, S), (-1, 0, 0), (0, -1, 0)]
    pts = verts(cons)
    a, b = v1 - k1, v2 - k2
    f = lambda p: a * p[0] + b * p[1]
    s = best(pts, f)
    if not s or len(s) < 4:
        continue
    g1 = [f'$G(x, y) = {lin(a, b)}$', f'$G(x, y) = {lin(v1, v2)}$', f'$G(x, y) = {lin(k1, k2)}$']
    g2 = [f'$x = {r(s[0][0], 0)}$ ME und $y = {r(s[0][1], 0)}$ ME', f'$x = {r(s[1][0], 0)}$ ME und $y = {r(s[1][1], 0)}$ ME', f'$x = {r(s[2][0], 0)}$ ME und $y = {r(s[2][1], 0)}$ ME']
    addgap(V, g1, g2, Xm=Xm, Ym=Ym, S=S, k1=k1, k2=k2, v1=v1, v2=v2)
G.gap('kostenanalyse-zielfunktion-optimum', 'B_141', 'Kostenanalyse', 2, 3, TAGS + ['zielfunktion', 'maximum'], V, 11, 'Kostenanalyse', C_OPT,
      f'''Ein Betrieb kann täglich $x$ ME des 1. Produkts und $y$ ME des 2. Produkts herstellen; es gilt
$$0 \\le x \\le [[o.Xm]], \\quad 0 \\le y \\le [[o.Ym]], \\quad x + y \\le [[o.S]]$$
Die Herstellungskosten betragen $[[o.k1]]$ GE/ME für das 1. und $[[o.k2]]$ GE/ME für das 2. Produkt, die Verkaufspreise $[[o.v1]]$ GE/ME bzw. $[[o.v2]]$ GE/ME. Es soll ein möglichst hoher Gewinn erwirtschaftet werden.

{GAPTXT}

Die Zielfunktion lautet **(1)**; der Gewinn ist maximal für **(2)**.''',
      'Stückgewinn $=$ Verkaufspreis $-$ Herstellungskosten. Optimum in einem Eckpunkt.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_174 Biogas a) Zielfunktion, b) Kostenminimum
V = []
for c1, c2, m1, m2 in G.grid([0.2, 0.18, 0.22, 0.24], [0.25, 0.28, 0.3, 0.26], [6400, 6000, 6800], [7000, 7400, 7200], n=150):
    z = lambda a, b: f'$Z(x, y) = {lin(a, b)}$'
    addmc(V, [z(round(c1 * m1, 2), round(c2 * m2, 2)), z(c1, c2), z(m1, m2), z(round(c1 * m2, 2), round(c2 * m1, 2))], c1=dm(c1), c2=dm(c2), m1=m1, m2=m2)
G.mc('biogas-zielfunktion-kosten', 'B_174', 'Biogas', 1, 2, TAGS + ['zielfunktion'], V, 12, 'Biogas', C_OPT,
     '''Eine Landwirtin baut auf $x$ ha Energiemais und auf $y$ ha Zuckerrüben zur Methanerzeugung an. Die Produktionskosten für Methan betragen bei Mais € $[[o.c1]]$ pro m³, bei Zuckerrüben € $[[o.c2]]$ pro m³. Der Methanertrag liegt bei $[[o.m1]]$ m³/ha (Mais) bzw. $[[o.m2]]$ m³/ha (Zuckerrüben).

Kreuzen Sie die Zielfunktion $Z$ für die Kosten in Euro an.''',
     'Kosten pro Hektar $=$ Kosten pro m³ $\\cdot$ Methanertrag pro ha.',
     '[[o.A]]', calc=False)

V = []
for x1, x2, y1, y2, (m1, n1), (m2, n2), a, b in G.grid([10, 5, 8], [62, 50, 60], [8, 6, 10], [60, 50, 55], [(0.75, 70), (0.8, 72), (0.7, 66)], [(0.52, 62), (0.5, 58), (0.45, 60)],
                                                         [1050, 900, 1200, 1500], [1500, 1400, 1800, 1000], n=300):
    cons = [(-1, 0, -x1), (1, 0, x2), (0, -1, -y1), (0, 1, y2), (-m1, -1, -n1), (-m2, -1, -n2)]
    pts = verts(cons)
    f = lambda p: a * p[0] + b * p[1]
    s = best(pts, f, mx=False)
    if not s or len(s) < 4:
        continue
    addmc(V, [f'{pt(p)}, Kosten {eur(f(p))}' for p in s[:4]], x1=x1, x2=x2, y1=y1, y2=y2, m1=dm(m1), n1=n1, m2=dm(m2), n2=n2, a=a, b=b)
G.mc('biogas-kostenminimum', 'B_174', 'Biogas', 2, 4, TAGS + ['zielfunktion', 'minimum'], V, 12, 'Biogas', C_OPT,
     '''Für einen anderen Landwirt werden die möglichen Ackerflächen $x$ (Mais, in ha) und $y$ (Zuckerrüben, in ha) durch folgende Ungleichungen beschrieben:
$$x \\ge [[o.x1]], \\quad x \\le [[o.x2]], \\quad y \\ge [[o.y1]], \\quad y \\le [[o.y2]], \\quad y \\ge -[[o.m1]] x + [[o.n1]], \\quad y \\ge -[[o.m2]] x + [[o.n2]]$$
Die Kosten in Euro werden durch die Zielfunktion $Z(x, y) = [[o.a]] x + [[o.b]] y$ beschrieben.

Kreuzen Sie die kostenminimalen Ackerflächen samt minimalen Kosten an.''',
     'Eckpunkte des Lösungsbereichs berechnen (Schnittpunkte der Randgeraden) und $Z$ dort auswerten.',
     'Minimum von $Z$ bei [[o.A]].')
merge('BHS_TEIL_B', ['biogas-zielfunktion-kosten', 'biogas-kostenminimum'])

# ---------------------------------------------------------------- B_124 Vitrinen a) Ungleichungen, c) maximaler Gewinn
V = []
for (a1, a2, a3), (b1, b2, b3), (T1, T2, T3) in G.grid([(6, 5, 1.5), (5, 4, 2), (7, 5, 1.2)], [(4.5, 1.2, 3.3), (4, 1.5, 3), (5, 1, 3.5)], [(650, 400, 320), (600, 380, 300), (700, 420, 350)], n=27):
    for g1, g2 in [(40, 70), (45, 65), (50, 60)]:
        s = lambda p, q, c: f'${ineq(p, q, "\\le", c)}$'
        ok = ', '.join([s(a1, b1, T1), s(a2, b2, T2), s(a3, b3, T3)])
        w1 = ', '.join([s(a1, a2, T1), s(a3, b1, T2), s(b2, b3, T3)])
        w2 = ', '.join([s(b1, a1, T1), s(b2, a2, T2), s(b3, a3, T3)])
        w3 = ', '.join([f'${ineq(a1, b1, "\\ge", T1)}$', f'${ineq(a2, b2, "\\ge", T2)}$', f'${ineq(a3, b3, "\\ge", T3)}$'])
        addmc(V, [ok, w1, w2, w3], a1=dm(a1), a2=dm(a2), a3=dm(a3), b1=dm(b1), b2=dm(b2), b3=dm(b3), T1=T1, T2=T2, T3=T3, g1=g1, g2=g2)
G.mc('vitrinen-maschinen-ungleichungen', 'B_124', 'Vitrinen', 1, 3, TAGS + ['ungleichungssystem'], V, 13, 'Vitrinen', C_UNG,
     '''Eine Firma stellt Vitrinen in den Modellen Roma ($x$ Stück pro Monat) und Vienna ($y$ Stück pro Monat) her. Der Stückgewinn beträgt bei Roma € $[[o.g1]]$, bei Vienna € $[[o.g2]]$. Beide Produkte werden von $3$ Maschinen gefertigt, die pro Monat maximal $[[o.T1]]$, $[[o.T2]]$ bzw. $[[o.T3]]$ Stunden verfügbar sind.

Der Bau einer Roma beansprucht $[[o.a1]]$ Stunden an der 1., $[[o.a2]]$ Stunden an der 2. und $[[o.a3]]$ Stunden an der 3. Maschine. Eine Vienna beansprucht $[[o.b1]]$ Stunden an der 1., $[[o.b2]]$ Stunden an der 2. und $[[o.b3]]$ Stunden an der 3. Maschine.

Kreuzen Sie die Ungleichungen an, die die Maschinenkapazitäten beschreiben.''',
     'Pro Maschine: Stunden für alle Roma plus Stunden für alle Vienna $\\le$ verfügbare Stunden.',
     '[[o.A]]', calc=False)

V = []
for (p1, q1, c1), (p2, q2, c2), (p3, q3, c3), a, b in G.grid([(3, 2.2, 170), (3, 2, 160), (3.5, 2.5, 200)], [(2.5, 1, 110), (2, 1, 100), (2.5, 1, 120)],
                                                           [(2, 2.8, 180), (1.5, 2.5, 160), (2, 3, 200)], [36, 30, 40, 45, 25], [40, 35, 50, 30, 45], n=300):
    cons = [(p1, q1, c1), (p2, q2, c2), (p3, q3, c3), (-1, 0, 0), (0, -1, 0)]
    pts = verts(cons)
    f = lambda p: a * p[0] + b * p[1]
    s = best(pts, f)
    if not s or len(s) < 4:
        continue
    u = ', \\quad '.join(ineq(p, q, '\\le', c) for p, q, c in [(p1, q1, c1), (p2, q2, c2), (p3, q3, c3)])
    addmc(V, [f'{pt(p)}, Gewinn {eur(f(p))}' for p in s[:4]], u=u, a=a, b=b)
G.mc('vitrinen-maximaler-gewinn', 'B_124', 'Vitrinen', 2, 4, TAGS + ['zielfunktion', 'maximum'], V, 13, 'Vitrinen', C_OPT,
     '''Für die Herstellung von $x$ Vitrinen Roma mini und $y$ Vitrinen Vienna mini gilt das Ungleichungssystem
$$[[o.u]], \\quad x \\ge 0, \\quad y \\ge 0$$
Für die Zielfunktion $Z$ für den Gewinn in Euro gilt $Z(x, y) = [[o.a]] x + [[o.b]] y$.

Kreuzen Sie die Produktion mit maximalem Gewinn an (ohne Berücksichtigung der Ganzzahligkeit).''',
     'Eckpunkte des Lösungsbereichs als Schnittpunkte der Randgeraden berechnen und $Z$ dort auswerten.',
     'Maximum von $Z$ bei [[o.A]].')
merge('BHS_TEIL_B', ['vitrinen-maschinen-ungleichungen', 'vitrinen-maximaler-gewinn'])

# ---------------------------------------------------------------- B_133 Weinbau a) Zielfunktion Erlös, b) optimale Aufteilung
V = []
for (wA, pA), (wB, pB) in G.grid([(3200, 2), (3000, 2.2), (3500, 1.8), (2800, 2.5)], [(4000, 1.8), (4200, 1.6), (3800, 2), (4500, 1.5)], n=16):
    for S in (30, 25, 35):
        z = lambda a, b: f'$E(x, y) = {lin(a, b)}$'
        addmc(V, [z(round(wA * pA), round(wB * pB)), z(wA, wB), z(round(wA * pB), round(wB * pA)), z(round(S * wA * pA), round(S * wB * pB))],
              wA=wA, wB=wB, pA=dm(pA), pB=dm(pB), S=S)
G.mc('weinbau-zielfunktion-erloes', 'B_133', 'Weinbau und Weinkonsum', 1, 2, TAGS + ['zielfunktion'], V, 14, 'Weinbau und Weinkonsum', C_OPT,
     '''Auf einer Fläche von höchstens $[[o.S]]$ ha werden die Rebsorten A ($x$ ha) und B ($y$ ha) angebaut. Pro Hektar wird bei Sorte A eine Weinmenge von $[[o.wA]]$ L, bei Sorte B von $[[o.wB]]$ L erwartet. Der Verkaufspreis beträgt bei Sorte A € $[[o.pA]]$ pro Liter, bei Sorte B € $[[o.pB]]$ pro Liter.

Kreuzen Sie die Zielfunktion $E$ für den Erlös in Euro an.''',
     'Erlös pro Hektar $=$ Weinmenge pro ha $\\cdot$ Preis pro Liter.',
     '[[o.A]]', calc=False)

V = []
for S, (p, q, c), (u, v, w), a, b in G.grid([32, 30, 35, 28], [(7, 5, 210), (6, 5, 190), (8, 5, 220)], [(400, 760, 21280), (400, 800, 20000), (500, 700, 20300)],
                                            [7200, 6800, 7500, 6000], [6400, 6000, 7000, 7200], n=300):
    cons = [(1, 1, S), (p, q, c), (u, v, w), (-1, 0, 0), (0, -1, 0)]
    pts = verts(cons)
    f = lambda pp: a * pp[0] + b * pp[1]
    s = best(pts, f)
    if not s or len(s) < 4:
        continue
    addmc(V, [f'{pt(pp)}, Erlös {eur(f(pp))}' for pp in s[:4]], S=S, u1=ineq(p, q, '\\le', c), u2=ineq(u, v, '\\le', w), a=a, b=b)
G.mc('weinbau-maximaler-erloes', 'B_133', 'Weinbau und Weinkonsum', 2, 4, TAGS + ['zielfunktion', 'maximum'], V, 14, 'Weinbau und Weinkonsum', C_OPT,
     '''Auf einer weiteren Anbaufläche sollen die Sorten C ($x$ ha) und D ($y$ ha) angebaut werden. Die Bedingungen für die Aufteilung werden durch
$$x \\ge 0, \\quad y \\ge 0, \\quad x + y \\le [[o.S]], \\quad [[o.u1]], \\quad [[o.u2]]$$
beschrieben. Der Erlös in Euro soll maximal sein und wird durch $E(x, y) = [[o.a]] x + [[o.b]] y$ beschrieben.

Kreuzen Sie die Aufteilung mit maximalem Erlös an.''',
     'Eckpunkte des Lösungsbereichs berechnen und $E$ in jedem Eckpunkt auswerten.',
     'Maximum von $E$ bei [[o.A]].')
merge('BHS_TEIL_B', ['weinbau-zielfunktion-erloes', 'weinbau-maximaler-erloes'])
