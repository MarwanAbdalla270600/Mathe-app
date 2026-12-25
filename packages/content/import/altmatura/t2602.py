"""Altmatura AHS, 1. Nebentermin 2026 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Koordinaten, Termen oder Tabellen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2, r3, r4

seed(26021)
P = 'ahs-2026-PT2-1-'


def frac(q):
    q = Fr(q).limit_denominator(100000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def col(*xs):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(dm(x) for x in xs) + ' \\end{pmatrix}'


def others(correct, pool, k=2):
    o = [x for x in pool if x != correct]
    R.shuffle(o)
    return o[:k]


# ---------------------------------------------------------------- 01 Orangensaft (Mischung)
T = Alt(P + '01', 'mischung-gleichungssystem-zuckergehalt', 'Orangensaft', ['typ 1', 'gleichungssystem', 'mischung', 'modellieren'], grade=9, diff=2)
T.gap('a1', 'AG 2.5', '[[o.wer]] mischt $a$ Liter [[o.saft]] mit einem [[o.gehalt]] von [[o.s1]] [[o.u]] und $b$ Liter mit [[o.s2]] [[o.u]]. Dabei entstehen $c$ Liter Mischung mit [[o.sm]] [[o.u]] ($a, b, c \\in \\mathbb{R}^+$).\n\n'
      'Ergänzen Sie die Textlücken so, dass eine in jedem Fall richtige Aussage entsteht. Zur Berechnung von $a$ und $b$ bei gegebenem $c$ können die Gleichungen **(1)** und **(2)** verwendet werden.',
      'Eine Gleichung beschreibt die Gesamtmenge, die andere die Menge des Inhaltsstoffs.', 'Mengen: $a + b = c$, also [[o.a1g1a]]; Inhaltsstoff: [[o.a1g2a]].')
V = []
FORMS = [('b = c - a', ['b = a + c', 'b = [[sm]] + a']), ('a = c - b', ['a = b + c', 'a = [[sm]] - b']), ('c = a + b', ['c = a - b', 'c = [[sm]] \\cdot (a + b)'])]
for (wer, saft, gehalt, u), (s1, s2, sm), fi in grid([('Marc', 'Orangensaft', 'Zuckergehalt', 'g/L'), ('Lena', 'Apfelsaft', 'Zuckergehalt', 'g/L'), ('Tom', 'Sirup', 'Fruchtanteil', '%'), ('Aylin', 'Salzlösung', 'Salzgehalt', 'g/L')],
                                                     [(54, 136, 87), (40, 120, 70), (30, 90, 50), (60, 150, 100), (25, 75, 40), (12, 48, 30)], range(3)):
    f1, wrong = FORMS[fi]
    wrong = [w.replace('[[sm]]', str(sm)) for w in wrong]
    V.append(dict(wer=wer, saft=saft, gehalt=gehalt, u=u, s1=s1, s2=s2, sm=sm,
                  a1g1a=f'${f1}$', a1g1b=f'${wrong[0]}$', a1g1c=f'${wrong[1]}$',
                  a1g2a=f'${s1} \\cdot a + {s2} \\cdot b = {sm} \\cdot c$', a1g2b=f'${s1} \\cdot a + {s2} \\cdot b = c$',
                  a1g2c=f'$\\frac{{1}}{{{s1}}} \\cdot a + \\frac{{1}}{{{s2}}} \\cdot b = \\frac{{1}}{{{sm}}} \\cdot c$'))
T.write(V)

# ---------------------------------------------------------------- 02 Spiegeln
T = Alt(P + '02', 'spiegeln-an-gerade-koordinaten', 'Spiegeln', ['typ 1', 'vektoren', 'spiegelung', 'koordinaten'], grade=9, diff=2)
T.mc('a1', 'AG 3.2', 'Gegeben sind die Punkte $A = ([[o.ax]] \\mid [[o.ay]])$ und $B = ([[o.bx]] \\mid [[o.by]])$ sowie die Gerade $g\\colon [[o.g]]$. '
     'Die Punkte $A_1$ und $B_1$ sind symmetrisch zu $A$ bzw. $B$ bezüglich $g$.\n\nKreuzen Sie die zutreffenden Angaben für $A_1$ und $\\overrightarrow{BB_1}$ an.',
     'Der Spiegelpunkt liegt auf der Normalen zu $g$ durch den Punkt, gleich weit von $g$ entfernt.', '[[o.a1A]]')
V = []
for kind, c, (ax, ay), (bx, by) in grid(['x', 'y', 'diag'], [2, 3, 4, 5, 6, 7], [(9, 3), (4, 8), (10, 1), (1, 6), (8, 9)], [(2, 2), (5, 0), (3, 7), (11, 4)], n=400):
    if kind == 'x':
        g, m = f'x = {c}', lambda x, y: (2 * c - x, y)
    elif kind == 'y':
        g, m = f'y = {c}', lambda x, y: (x, 2 * c - y)
    else:
        g, m = f'y = x + {c}' if c else 'y = x', lambda x, y: (y - c, x + c)
    A1, B1 = m(ax, ay), m(bx, by)
    v = (B1[0] - bx, B1[1] - by)
    if v == (0, 0) or A1 == (ax, ay):
        continue
    t = lambda p, w: f'$A_1 = ({p[0]} \\mid {p[1]})$, $\\overrightarrow{{BB_1}} = {col(*w)}$'
    V.append(dict(ax=ax, ay=ay, bx=bx, by=by, g=g, a1A=t(A1, v), a1B=t(A1, (-v[0], -v[1])), a1C=t((A1[1], A1[0]), v), a1D=t((2 * ax - A1[0], 2 * ay - A1[1]), (v[0] // 2, v[1] // 2) if v[0] % 2 == 0 and v[1] % 2 == 0 and (v[0] // 2, v[1] // 2) != v else (v[1], v[0]))))
T.write(V)

# ---------------------------------------------------------------- 03 Vektoren im Raum
T = Alt(P + '03', 'vektoren-im-raum-parallel-laenge', 'Vektoren im Raum', ['typ 1', 'vektoren', 'parallelitaet', 'betrag'], grade=10, diff=2)
T.mc2('a1', 'AG 3.3', 'Gegeben ist der Vektor $\\vec{a} = [[o.a]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Parallel: Vielfaches von $\\vec{a}$. Länge: $|\\vec{v}| = \\sqrt{v_1^2 + v_2^2 + v_3^2}$.', '[[o.a1R1]] [[o.a1R2]]')
V = []
for (p, q, r), k in grid([(1, -2, 3), (2, 1, -4), (-3, 2, 1), (1, 4, -2), (2, -3, 5), (-1, 3, 2), (4, -1, 2)], [2, -2, 3, -3]):
    a = (p, q, r)
    L = math.sqrt(p * p + q * q + r * r)
    st = []
    def par(w):
        cr = (w[1] * r - w[2] * q, w[2] * p - w[0] * r, w[0] * q - w[1] * p)
        return cr == (0, 0, 0)
    ln = lambda w: math.sqrt(sum(x * x for x in w))
    cand = [(f'Der Vektor ${col(k * p, k * q, k * r)}$ ist parallel zum Vektor $\\vec{{a}}$.', par((k * p, k * q, k * r))),
            (f'Der Vektor ${col(-p, q, -r)}$ ist gleich lang wie der Vektor $\\vec{{a}}$.', True),
            (f'Der Vektor ${col(2 * p, 2 * q, 2 * r)}$ ist doppelt so lang wie der Vektor $\\vec{{a}}$.', True),
            (f'Der Vektor ${col(-p, q, r)}$ ist parallel zum Vektor $\\vec{{a}}$.', par((-p, q, r))),
            (f'Der Vektor ${col(p, q * q, r * r)}$ ist parallel zum Vektor $\\vec{{a}}$.', par((p, q * q, r * r))),
            (f'Der Vektor ${col(2 * p, q, 2 * r)}$ ist doppelt so lang wie der Vektor $\\vec{{a}}$.', abs(ln((2 * p, q, 2 * r)) - 2 * L) < 1e-9),
            (f'Der Vektor ${col(p + 1, q + 1, r + 1)}$ ist gleich lang wie der Vektor $\\vec{{a}}$.', abs(ln((p + 1, q + 1, r + 1)) - L) < 1e-9)]
    tr = [s for s, ok in cand if ok]
    fa = [s for s, ok in cand if not ok]
    if len(tr) < 2 or len(fa) < 3:
        continue
    for i in range(3):
        R.shuffle(tr); R.shuffle(fa)
        V.append(dict(a=col(*a), a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

# ---------------------------------------------------------------- 04 Normalvektor
T = Alt(P + '04', 'normalvektor-fehlende-koordinate', 'Normalvektor', ['typ 1', 'vektoren', 'normalvektor', 'skalarprodukt'], grade=10, diff=1)
T.mc('a1', 'AG 3.5', 'Gegeben sind die Vektoren $\\vec{a} = [[o.a]]$ und $\\vec{b} = \\begin{pmatrix} [[o.b1]] \\\\ b_2 \\end{pmatrix}$ mit $b_2 \\in \\mathbb{R}$. Die beiden Vektoren stehen normal aufeinander.\n\nKreuzen Sie den zutreffenden Wert von $b_2$ an.',
     'Normal stehende Vektoren haben das Skalarprodukt 0.', '$[[o.a1v]] \\cdot [[o.b1]] + [[o.a2v]] \\cdot b_2 = 0$, also $b_2 = [[o.res]]$.')
V = []
for (a1, a2), b1 in grid([(4, 2), (3, -1), (2, 5), (-6, 3), (5, 4), (1, -3), (6, 2), (-2, 7)], [-4, 3, 2, -6, 5, 8]):
    b2 = Fr(-a1 * b1, a2)
    V.append(dict(a=col(a1, a2), b1=b1, a1v=f'({a1})' if a1 < 0 else a1, a2v=f'({a2})' if a2 < 0 else a2, res=frac(b2),
                  a1A=f'$b_2 = {frac(b2)}$', a1B=f'$b_2 = {frac(-b2)}$', a1C=f'$b_2 = {frac(Fr(-a2 * b1, a1))}$', a1D=f'$b_2 = {frac(Fr(a1 * b1, a2) + 1)}$'))
T.write(V)

# ---------------------------------------------------------------- 05 Dreiecke
T = Alt(P + '05', 'zwei-rechtwinkelige-dreiecke-formel', 'Dreiecke', ['typ 1', 'trigonometrie', 'rechtwinkeliges-dreieck', 'formel'], grade=10, diff=3)
T.mc('a1', 'AG 4.1', 'Zwei rechtwinkelige Dreiecke haben die Seite $[[o.y]]$ gemeinsam. Im ersten Dreieck [[o.d1]]. Im zweiten Dreieck [[o.d2]].\n\n'
     'Kreuzen Sie die zutreffende Formel zur Berechnung von $[[o.x]]$ an.', 'Drücken Sie zuerst $[[o.y]]$ im ersten Dreieck durch $[[o.z]]$ und $\\beta$ aus.', '$[[o.y]] = [[o.yz]]$, daher [[o.a1A]]')
D1 = [('ist $\\beta$ der Gegenwinkel von {y}, und {z} ist die Ankathete von $\\beta$', '{z} \\cdot \\tan(\\beta)'),
      ('ist $\\beta$ der Gegenwinkel von {y}, und {z} ist die Hypotenuse', '{z} \\cdot \\sin(\\beta)'),
      ('ist {y} die Ankathete von $\\beta$, und {z} ist die Hypotenuse', '{z} \\cdot \\cos(\\beta)')]
D2 = [('ist $\\alpha$ der Gegenwinkel von {y}, und {x} ist die Ankathete von $\\alpha$', '\\tan(\\alpha)', 'frac'),
      ('ist $\\alpha$ der Gegenwinkel von {y}, und {x} ist die Hypotenuse', '\\sin(\\alpha)', 'frac'),
      ('ist {y} die Hypotenuse, und {x} ist die Ankathete von $\\alpha$', '\\cos(\\alpha)', 'mul')]
V = []
for i1, i2, (x, y, z) in grid(range(3), range(3), [('x', 'y', 'z'), ('a', 'b', 'c'), ('p', 'q', 'r')]):
    d1, yz = D1[i1]
    d2, tr, op = D2[i2]
    yz = yz.format(z=z)
    form = lambda num, t, o: f'{x} = \\frac{{{num}}}{{{t}}}' if o == 'frac' else f'{x} = {num} \\cdot {t}'
    ok = form(yz, tr, op)
    wrong_ops = [form(yz, tr, 'mul' if op == 'frac' else 'frac'), form(D1[(i1 + 1) % 3][1].format(z=z), tr, op), form(yz, D2[(i2 + 1) % 3][1], op)]
    V.append(dict(x=x, y=y, z=z, d1=d1.format(y=f'${y}$', z=f'${z}$'), d2=d2.format(y=f'${y}$', x=f'${x}$'), yz=yz,
                  a1A=f'${ok}$', a1B=f'${wrong_ops[0]}$', a1C=f'${wrong_ops[1]}$', a1D=f'${wrong_ops[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 06 Sinus im Einheitskreis
T = Alt(P + '06', 'sinus-cosinus-einheitskreis-winkel', 'Sinus im Einheitskreis', ['typ 1', 'einheitskreis', 'sinus', 'cosinus', 'winkel'], grade=10, diff=2)
T.mc('a1', 'AG 4.2', 'Für den Winkel $\\alpha$ mit $90° < \\alpha < 360°$ gilt: $\\[[o.fn]](\\alpha) = \\[[o.fn]]([[o.t]]°)$\n\nKreuzen Sie den zutreffenden Winkel $\\alpha$ an.',
     '[[o.hint]]', '$\\alpha = [[o.al]]°$')
V = []
for fn, t in grid(['sin', 'cos'], [73, 25, 40, 12, 58, 66, 35, 81, 19, 47, 8, 54]):
    al = 180 - t if fn == 'sin' else 360 - t
    hint = ('Punkte mit gleichem Sinuswert liegen symmetrisch zur $y$-Achse.' if fn == 'sin' else 'Punkte mit gleichem Cosinuswert liegen symmetrisch zur $x$-Achse.')
    opts = [180 - t, 180 + t, 360 - t, 90 + t]
    wrong = [o for o in opts if o != al]
    V.append(dict(fn=fn, t=t, al=al, hint=hint, a1A=f'${al}°$', a1B=f'${wrong[0]}°$', a1C=f'${wrong[1]}°$', a1D=f'${wrong[2]}°$'))
T.write(V)

# ---------------------------------------------------------------- 07 Eigenschaften von Funktionen
T = Alt(P + '07', 'eigenschaften-funktionstypen-zuordnen', 'Eigenschaften von Funktionen', ['typ 1', 'funktionstypen', 'eigenschaften', 'zuordnen'], grade=10, diff=2)
T.match('a1', 'FA 1.9', 'Gegeben sind Eigenschaften von Funktionstypen und Funktionsgleichungen mit Parametern.\n\nOrdnen Sie den vier Eigenschaften jeweils die zugehörige Funktionsgleichung aus A bis F zu.',
        'Überlegen Sie, wie sich der Funktionswert bei Zunahme des Arguments um 1 ändert, und welche Symmetrien der Graph hat.', '[[o.sol]]')
PROP = [('Alle Funktionen dieses Typs weisen bei Zunahme des Arguments um 1 eine konstante absolute Änderung der Funktionswerte auf.', '$f(x) = k \\cdot x + d$ mit $k \\neq 0$'),
        ('Alle Funktionen dieses Typs weisen bei Zunahme des Arguments um 1 eine konstante relative Änderung der Funktionswerte auf.', '$f(x) = a \\cdot b^x$ mit $a > 0$, $b > 1$'),
        ('Alle Funktionen dieses Typs sind periodisch.', '$f(x) = a \\cdot \\sin(x)$ mit $a \\neq 0$'),
        ('Die Graphen aller Funktionen dieses Typs sind symmetrisch bezüglich der senkrechten Achse.', '$f(x) = a \\cdot x^2 + c$ mit $a \\neq 0$'),
        ('Alle Funktionen dieses Typs sind auf $\\mathbb{R}$ nicht definiert, sondern nur auf $\\mathbb{R} \\setminus \\{0\\}$.', '$f(x) = \\frac{a}{x}$ mit $a \\neq 0$'),
        ('Die Graphen aller Funktionen dieses Typs haben genau einen Wendepunkt und keinen Extrempunkt.', '$f(x) = a \\cdot x^3 + c$ mit $a \\neq 0$')]
V = []
for pick, alt in grid(list(itertools.combinations(range(6), 4)), [0, 1]):
    pr = [list(x) for x in PROP]
    if alt:
        pr[1][1] = '$f(x) = a \\cdot b^x$ mit $a > 0$, $0 < b < 1$'
        pr[0][1] = '$f(x) = d - k \\cdot x$ mit $k \\neq 0$'
    rest = [i for i in range(6) if i not in pick]
    v = dict(sol='; '.join(f'{pr[i][0]} → {pr[i][1]}' for i in pick))
    for j, i in enumerate(pick):
        v[f'a1l{j + 1}'], v[f'a1r{j + 1}'] = pr[i][0], pr[i][1]
    v['a1r5'], v['a1r6'] = pr[rest[0]][1], pr[rest[1]][1]
    V.append(v)
T.write(V)

skip(P + '08', 'im-srdp-pool', 'srdp-fa-lineare-funktion-differenzenquotient (gleiche Aufgabenidee f(b) - f(a) = n·k)')

# ---------------------------------------------------------------- 09 Potenzfunktionen
T = Alt(P + '09', 'potenzfunktionen-parameter-vergleich', 'Potenzfunktionen', ['typ 1', 'potenzfunktion', 'parameter', 'funktionswerte'], grade=10, diff=2)
T.gap('a1', 'FA 3.2', 'Für die Potenzfunktionen $f(x) = a \\cdot x^4 + b$ und $g(x) = c \\cdot x^3 + d$ (alle Parameter ganzzahlig, $a, c \\neq 0$) gilt: '
      '$f(0) = [[o.f0]]$, $f(1) = [[o.f1]]$, $g(0) = [[o.g0]]$, $g(1) = [[o.g1]]$.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Für die Parameter gilt **(1)** und **(2)**.',
      '$f(0) = b$, $f(1) = a + b$; analog für $g$.', '$a = [[o.a]]$, $b = [[o.b]]$, $c = [[o.c]]$, $d = [[o.d]]$; also [[o.a1g1a]] und [[o.a1g2a]].')
V = []
REL1 = [('a = -2 \\cdot c', lambda c: -2 * c), ('a = 2 \\cdot c', lambda c: 2 * c), ('a = -c', lambda c: -c), ('a = 3 \\cdot c', lambda c: 3 * c)]
REL2 = [('b = d + 1', 1), ('b = d', 0), ('b = d - 1', -1), ('b = d + 2', 2)]
for i1, i2, c, d in grid(range(4), range(4), [1, -1, 2, -2], [-1, 0, 1, 2], n=400):
    a = REL1[i1][1](c)
    b = d + REL2[i2][1]
    o1 = others(REL1[i1][0], [x[0] for x in REL1])
    o2 = others(REL2[i2][0], [x[0] for x in REL2])
    V.append(dict(f0=b, f1=a + b, g0=d, g1=c + d, a=a, b=b, c=c, d=d, a1g1a=f'${REL1[i1][0]}$', a1g1b=f'${o1[0]}$', a1g1c=f'${o1[1]}$',
                  a1g2a=f'${REL2[i2][0]}$', a1g2b=f'${o2[0]}$', a1g2c=f'${o2[1]}$'))
T.write(V)

# ---------------------------------------------------------------- 10 Bakterienkulturen
T = Alt(P + '10', 'bakterienkulturen-darstellungen-zuordnen', 'Bakterienkulturen', ['typ 1', 'exponentialfunktion', 'verdopplungszeit', 'darstellungen'], grade=10, diff=3)
T.match('a1', 'FA 5.1', 'Die Anzahl der Bakterien von Bakterienkulturen wird durch Exponentialfunktionen $f$ modelliert ($t$ … Zeit in h, $f(t)$ … Anzahl der Bakterien).\n\n'
        'Ordnen Sie den vier Aussagen jeweils die zutreffende Darstellung aus A bis F zu.', 'Bestimmen Sie jeweils den Wachstumsfaktor pro Stunde.', '[[o.sol]]')
FACTS = [('Die Anzahl der Bakterien verdoppelt sich alle 20 Minuten.', 8), ('Die Anzahl der Bakterien verdoppelt sich alle 30 Minuten.', 4),
         ('Die Anzahl der Bakterien verneunfacht sich alle 2 Stunden.', 3), ('Die Anzahl der Bakterien erhöht sich jede Stunde um 100 %.', 2),
         ('Die Anzahl der Bakterien verfünffacht sich jede Stunde.', 5), ('Die Anzahl der Bakterien erhöht sich jede Stunde um 50 %.', 1.5),
         ('Die Anzahl der Bakterien wächst in 2 Stunden auf das 36-Fache.', 6), ('Die Anzahl der Bakterien verdoppelt sich alle 2 Stunden.', 2 ** 0.5)]


def rep(q, kind):
    names = {8: '8', 4: '4', 3: '3', 2: '2', 5: '5', 1.5: '1{,}5', 6: '6', 2 ** 0.5: '\\sqrt{2}', 7: '7', 10: '10'}
    if kind == 0 or q not in (8, 4, 3, 2, 5, 6, 7, 10):
        return f'$f(t) = f(0) \\cdot {names[q]}^t$'
    if q in (8, 4):
        return f'Tabelle: $t = 0$: $f(0)$; $t = {frac(Fr(1, 3) if q == 8 else Fr(1, 2))}$: $2 \\cdot f(0)$'
    return f'Tabelle: $t = 0$: $f(0)$; $t = 1$: ${q} \\cdot f(0)$'


V = []
for pick, kinds in grid(list(itertools.combinations(range(len(FACTS)), 4)), [(0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 1, 1)], n=400):
    qs = [FACTS[i][1] for i in pick]
    if len(set(qs)) < 4:
        continue
    dis = [q for q in (7, 10, 8, 4, 3, 5, 6) if q not in qs][:2]
    v = dict(sol='; '.join(f'{FACTS[i][0]} → Faktor {de(round(FACTS[i][1], 3))} pro Stunde' for i in pick))
    for j, i in enumerate(pick):
        v[f'a1l{j + 1}'], v[f'a1r{j + 1}'] = FACTS[i][0], rep(FACTS[i][1], kinds[j])
    v['a1r5'], v['a1r6'] = rep(dis[0], 0), rep(dis[1], 1)
    V.append(v)
T.write(V)

# ---------------------------------------------------------------- 11 Kapital
T = Alt(P + '11', 'kapital-anfangswert-aus-tabelle', 'Kapital', ['typ 1', 'exponentialfunktion', 'zinseszins', 'anfangswert'], grade=10, diff=2)
T.mc('a1', 'FA 5.2', 'Ein Kapital wächst jährlich um den gleichen Prozentsatz. Kapital in Euro: Jahr 0: $K_0$; Jahr [[o.n]]: [[o.K1]]; Jahr [[o.n2]]: [[o.K2]]; Jahr [[o.n3]]: [[o.K3]].\n\nKreuzen Sie den zutreffenden Wert von $K_0$ an.',
     'Der Quotient zweier aufeinanderfolgender Tabellenwerte ist der Faktor für [[o.n]] Jahre.', 'Faktor für [[o.n]] Jahre: $[[o.fq]]$; $K_0 = [[o.K0]]$ Euro')
V = []
eu2 = lambda x: f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
for K0, p, n in grid([12500, 8000, 20000, 5000, 15000, 10000], [10, 5, 4, 8, 3, 6], [2, 3]):
    q = 1 + p / 100
    K = [K0 * q ** (n * j) for j in (1, 2, 3)]
    V.append(dict(n=n, n2=2 * n, n3=3 * n, K1=eu2(K[0]), K2=eu2(K[1]), K3=eu2(K[2]), fq=dm(round(q ** n, 6)), K0=eu2(K0).replace(',', '{,}'),
                  a1A=f'$K_0 = {eu2(K0).replace(",", "{,}")}$ Euro', a1B=f'$K_0 = {eu2(K[0] / q).replace(",", "{,}")}$ Euro' if n > 1 else '',
                  a1C=f'$K_0 = {eu2(2 * K[0] - K[1]).replace(",", "{,}")}$ Euro', a1D=f'$K_0 = {eu2(K[0] - (K[1] - K[0]) / 2).replace(",", "{,}")}$ Euro'))
T.write(V)

# ---------------------------------------------------------------- 12 Halbwertszeit
T = Alt(P + '12', 'halbwertszeit-anzahl-aus-prozent', 'Halbwertszeit', ['typ 1', 'exponentialfunktion', 'halbwertszeit', 'logarithmus'], grade=10, diff=2)
T.mc('a1', 'FA 5.5', 'Die Menge einer radioaktiven Substanz nimmt exponentiell ab.\n\nKreuzen Sie an, nach wie vielen Halbwertszeiten die Menge auf [[o.p]] % der ursprünglichen Menge gesunken ist.',
     'Nach $n$ Halbwertszeiten ist noch der Anteil $0{,}5^n$ vorhanden.', '$0{,}5^n = [[o.pd]]$ ergibt $n = [[o.n]]$.')
V = []
for p in ['50', '25', '12,5', '6,25', '3,125', '1,5625', '10', '20', '5', '1', '30', '40', '15', '2', '60', '70', '80', '90', '35', '45', '75', '0,5', '8', '65', '55', '85', '4', '3', '12', '18', '22']:
    pv = float(p.replace(',', '.')) / 100
    n = math.log(pv) / math.log(0.5)
    rn = lambda x: dm(round(x, 2))
    V.append(dict(p=p, pd=dm(pv), n=rn(n), a1A=f'nach ${rn(n)}$ Halbwertszeiten', a1B=f'nach ${rn(100 * (1 - pv) / 50)}$ Halbwertszeiten',
                  a1C=f'nach ${rn(n + 1)}$ Halbwertszeiten', a1D=f'nach ${rn(1 / pv / 2)}$ Halbwertszeiten'))
T.write(V)

# ---------------------------------------------------------------- 13 Absolute und relative Änderung
T = Alt(P + '13', 'absolute-relative-aenderung-funktionswerte', 'Absolute und relative Änderung', ['typ 1', 'absolute-aenderung', 'relative-aenderung', 'funktionswerte'], grade=10, diff=2)
T.mc('a1', 'AN 1.1', 'Für eine Funktion $f$ gilt: Die absolute Änderung von $f$ im Intervall $\\lbrack a; b \\rbrack$ ist $[[o.d]]$, die relative Änderung ist $[[o.r]]$.\n\nKreuzen Sie die zutreffenden Funktionswerte an.',
     'Absolute Änderung $f(b) - f(a)$, relative Änderung $\\frac{f(b) - f(a)}{f(a)}$.', '$f(a) = \\frac{[[o.d]]}{[[o.r]]} = [[o.fa]]$, $f(b) = [[o.fb]]$')
V = []
for d, r in grid([2, 3, -2, 4, 6, -3, 1, 5], [Fr(1, 2), Fr(1, 4), Fr(3, 2), 2, Fr(1, 5), -Fr(1, 2)]):
    fa = Fr(d) / r
    fb = fa + d
    t = lambda x, y: f'$f(a) = {frac(x)}$, $f(b) = {frac(y)}$'
    V.append(dict(d=d, r=dm(float(r)), fa=frac(fa), fb=frac(fb), a1A=t(fa, fb), a1B=t(fb, fa), a1C=t(d * r, d * r + d), a1D=t(fa, fa * (1 + r) + 1)))
T.write(V)

# ---------------------------------------------------------------- 14 Wassertemperatur
T = Alt(P + '14', 'wassertemperatur-mittlere-aenderungsrate-term', 'Wassertemperatur', ['typ 1', 'mittlere-aenderungsrate', 'differenzenquotient', 'zeit'], grade=11, diff=2)
T.mc('a1', 'AN 1.3', 'Die Funktion $T$ gibt die Wassertemperatur eines Sees in Abhängigkeit von der Zeit $t$ an ($t$ in h mit $t = 0$ für 0:00 Uhr, $T(t)$ in °C).\n\n'
     'Kreuzen Sie den Term zur Berechnung der mittleren Änderungsrate der Wassertemperatur (in °C/h) im Zeitraum von [[o.z1]] Uhr bis [[o.z2]] Uhr an.',
     'Uhrzeiten in Dezimalstunden umrechnen: 30 Minuten sind 0,5 h.', '[[o.a1A]]')
V = []
for (h1, m1), (h2, m2) in grid([(6, 0), (8, 30), (10, 0), (12, 0), (9, 15), (7, 45)], [(14, 30), (15, 30), (16, 15), (18, 0), (17, 45)]):
    t1, t2 = h1 + m1 / 60, h2 + m2 / 60
    tm = lambda h, m: dm(h + m / 100) if m else str(h)
    V.append(dict(z1=f'{h1}:{m1:02d}', z2=f'{h2}:{m2:02d}',
                  a1A=f'$\\frac{{T({dm(t2)}) - T({dm(t1)})}}{{{dm(t2 - t1)}}}$', a1B=f'$T({dm(t2)}) - T({dm(t1)})$',
                  a1C=f'$\\frac{{T({tm(h2, m2)}) - T({tm(h1, m1)})}}{{{dm(round(h2 + m2 / 100 - h1 - m1 / 100, 2))}}}$' if (m1 or m2) else f'$\\frac{{T({dm(t2)}) - T({dm(t1)})}}{{{dm(t1)}}}$',
                  a1D=f'$\\frac{{T({dm(t2)}) - T({dm(t1)})}}{{{dm(t1)}}}$' if (m1 or m2) else f'$\\frac{{T({dm(t2)}) + T({dm(t1)})}}{{2}}$'))
T.write(V)

# ---------------------------------------------------------------- 15 Wert einer Stammfunktion
T = Alt(P + '15', 'wert-einer-stammfunktion-aus-integral', 'Wert einer Stammfunktion', ['typ 1', 'stammfunktion', 'bestimmtes-integral', 'hauptsatz'], grade=12, diff=2)
T.mc('a1', 'AN 4.2', 'Die Funktion $F$ ist eine Stammfunktion der Polynomfunktion $f$. Es gilt: $\\int_{[[o.u]]}^{[[o.o]]} f(x) \\, \\mathrm{d}x = [[o.I]]$ und $F([[o.g]]) = b$ mit $b \\in \\mathbb{R}$.\n\n'
     'Kreuzen Sie den Wert von $F([[o.s]])$ an.', '$\\int_u^o f(x) \\, \\mathrm{d}x = F(o) - F(u)$', '[[o.sol]]')
V = []
for (u, o), I, upper in grid([(1, 5), (0, 3), (-2, 2), (2, 6), (-1, 4), (3, 7)], [-4, 6, -3, 10, 2, -7], [True, False]):
    if upper:  # F(o) = b gegeben, F(u) gesucht
        g, s, res, sol = o, u, f'b - ({I})' if I < 0 else f'b - {I}', f'$F({u}) = F({o}) - {I if I >= 0 else f"({I})"} = b {"+" if I < 0 else "-"} {abs(I)}$'
        val = f'b {"+" if I < 0 else "-"} {abs(I)}'
        wrong = [f'b {"-" if I < 0 else "+"} {abs(I)}', f'{abs(I)} - b' if I > 0 else f'-b - {abs(I)}', f'-b {"-" if I < 0 else "+"} {abs(I)}']
    else:
        g, s = u, o
        val = f'b {"-" if I < 0 else "+"} {abs(I)}'
        sol = f'$F({o}) = F({u}) + {I if I >= 0 else f"({I})"} = {val}$'
        wrong = [f'b {"+" if I < 0 else "-"} {abs(I)}', f'{I} \\cdot b', f'-b {"-" if I < 0 else "+"} {abs(I)}']
    V.append(dict(u=u, o=o, I=I, g=g, s=s, sol=sol, a1A=f'${val}$', a1B=f'${wrong[0]}$', a1C=f'${wrong[1]}$', a1D=f'${wrong[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 16 Funktion und Ableitungsfunktion
T = Alt(P + '16', 'polynom-dritten-grades-ableitungen-aussagen', 'Zusammenhang zwischen Funktion und Ableitungsfunktion', ['typ 1', 'ableitung', 'polynomfunktion', 'nullstelle', 'kruemmung'], grade=11, diff=3)
T.mc('a1', 'AN 3.3', 'Gegeben ist die Polynomfunktion 3. Grades $f$ mit $f(x) = [[o.f]]$. Sie hat die zwei Nullstellen $a = [[o.a]]$ und $b = [[o.b]]$.\n\nKreuzen Sie die zutreffende Aussage an.',
     'An einer doppelten Nullstelle berührt der Graph die $x$-Achse ($f\' = 0$). Prüfen Sie die Aussagen mit $f\'$ und $f\'\'$.', '[[o.a1A]] trifft zu.', keys='ABCDEF')
V = []
for k, (a, b) in grid([1, -1, Fr(1, 2), -Fr(1, 2), 2], [(-4, -1), (-3, 1), (1, 4), (-2, 2), (-5, -2), (0, 3), (2, 5)]):
    for dbl in ('a', 'b'):
        if dbl == 'a':
            f = lambda x: k * (x - a) ** 2 * (x - b)
            fs = f'{frac(k) if k not in (1, -1) else ("-" if k == -1 else "")}(x {"-" if a >= 0 else "+"} {abs(a)})^2 \\cdot (x {"-" if b >= 0 else "+"} {abs(b)})'
        else:
            f = lambda x: k * (x - a) * (x - b) ** 2
            fs = f'{frac(k) if k not in (1, -1) else ("-" if k == -1 else "")}(x {"-" if a >= 0 else "+"} {abs(a)}) \\cdot (x {"-" if b >= 0 else "+"} {abs(b)})^2'
        fs = fs.replace('x + 0', 'x').replace('x - 0', 'x')
        h = 1e-4
        d1 = lambda x: (f(x + h) - f(x - h)) / (2 * h)
        d2 = lambda x: (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
        m = (a + b) / 2
        cand = [("$f''(0) > 0$", d2(0) > 1e-6), ("$f''(b) = 0$", abs(d2(b)) < 1e-4), ("$f(a) = f'(a)$", abs(d1(a)) < 1e-4), ("$f(b) = f'(b)$", abs(d1(b)) < 1e-4),
                ("$f'(b + 1) < 0$", d1(b + 1) < -1e-6), ("$f'\\left(\\frac{a + b}{2}\\right) > 0$", d1(m) > 1e-6), ("$f''(a) < 0$", d2(a) < -1e-6), ("$f(0) > 0$", f(0) > 1e-9)]
        tr = [s for s, ok in cand if ok]
        fa = [s for s, ok in cand if not ok]
        if not tr or len(fa) < 5:
            continue
        R.shuffle(fa)
        V.append(dict(f=fs, a=a, b=b, a1A=R.choice(tr), a1B=fa[0], a1C=fa[1], a1D=fa[2], a1E=fa[3], a1F=fa[4]))
T.write(V)

# ---------------------------------------------------------------- 17 Verlauf von Graphen
T = Alt(P + '17', 'positiv-gekruemmte-funktionen-erkennen', 'Verlauf von Graphen', ['typ 1', 'kruemmung', 'zweite-ableitung', 'funktionsgraph'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', 'Gegeben sind fünf reelle Funktionen, betrachtet im Intervall $\\lbrack [[o.u]]; [[o.o]] \\rbrack$.\n\nKreuzen Sie die beiden Funktionen an, die im gesamten Intervall positiv gekrümmt (linksgekrümmt) sind.',
      'Positiv gekrümmt bedeutet $f\'\'(x) > 0$.', '[[o.a1R1]] und [[o.a1R2]] haben im ganzen Intervall eine positive zweite Ableitung.')
CONV = ['$f(x) = x^2 - 3$', '$f(x) = e^x$', '$f(x) = 2^x + 1$', '$f(x) = (x - 1)^2$', '$f(x) = 0{,}5 \\cdot x^2 + 2x$', '$f(x) = e^{-x}$', '$f(x) = x^4 + 1$']
NONC = ['$f(x) = x^3$', '$f(x) = 4 - x^2$', '$f(x) = \\sin(x)$', '$f(x) = x^3 - 3x$', '$f(x) = -e^x$', '$f(x) = 2x + 5$', '$f(x) = -(x + 1)^2$']
V = []
for (c1, c2), n3, (u, o) in grid(list(itertools.combinations(CONV, 2)), list(itertools.combinations(NONC, 3)), [(-4, 5), (-3, 3), (-2, 4)], n=300):
    V.append(dict(u=u, o=o, a1R1=c1, a1R2=c2, a1F1=n3[0], a1F2=n3[1], a1F3=n3[2]))
T.write(V)

# ---------------------------------------------------------------- 18 Baumwachstum
T = Alt(P + '18', 'hoehenzunahme-integral-der-rate', 'Baumwachstum', ['typ 1', 'bestimmtes-integral', 'aenderungsrate', 'gesamtaenderung'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Die Funktion $[[o.w]]$ gibt [[o.ctx]] in Abhängigkeit von der Zeit $t$ an ($t$ in [[o.tu]], $[[o.w]](t)$ in [[o.wu]]).\n\n'
     'Kreuzen Sie den Ausdruck zur Berechnung [[o.ziel]] im Zeitintervall $\\lbrack [[o.t1]]; [[o.t2]] \\rbrack$ an.',
     'Die Gesamtänderung ist das bestimmte Integral der Änderungsrate.', '[[o.a1A]]')
CTX = [('w', 'die Wachstumsgeschwindigkeit eines Baumes', 'Jahren', 'm pro Jahr', 'der Höhenzunahme des Baumes'),
       ('z', 'die Zuflussrate von Wasser in ein Becken', 'min', 'Liter pro Minute', 'der zugeflossenen Wassermenge'),
       ('v', 'die Geschwindigkeit eines Fahrzeugs', 's', 'm/s', 'des zurückgelegten Weges'),
       ('r', 'die momentane Änderungsrate der Anzahl der Downloads einer App', 'Tagen', 'Downloads pro Tag', 'der Zunahme der Downloads')]
V = []
for (w, ctx, tu, wu, ziel), (t1, t2) in grid(CTX, [(10, 20), (0, 5), (2, 8), (5, 15), (3, 12), (1, 4), (20, 30)]):
    V.append(dict(w=w, ctx=ctx, tu=tu, wu=wu, ziel=ziel, t1=t1, t2=t2,
                  a1A=f'$\\int_{{{t1}}}^{{{t2}}} {w}(t) \\, \\mathrm{{d}}t$', a1B=f'${w}({t2}) - {w}({t1})$',
                  a1C=f'$\\frac{{{w}({t2}) - {w}({t1})}}{{{t2 - t1}}}$', a1D=f"$\\int_{{{t1}}}^{{{t2}}} {w}'(t) \\, \\mathrm{{d}}t$"))
T.write(V)

# ---------------------------------------------------------------- 19 Wahl
T = Alt(P + '19', 'wahl-prozentstreifen-saeulenhoehen', 'Wahl', ['typ 1', 'prozentstreifen', 'saeulendiagramm', 'absolute-haeufigkeit'], grade=9, diff=1)
T.mc('a1', 'WS 1.2', 'Bei einer Wahl mit den Personen A, B, C und D wurden [[o.N]] gültige Stimmen abgegeben. Laut Prozentstreifen erhielten A [[o.pa]] %, B [[o.pb]] %, C [[o.pc]] % und D [[o.pd]] % der Stimmen.\n\n'
     'Die Ergebnisse sollen als Säulendiagramm mit absoluten Häufigkeiten dargestellt werden. Kreuzen Sie die zutreffenden Säulenhöhen an.', 'Absolute Häufigkeit = Anteil · Gesamtzahl.', '[[o.a1A]]')
V = []
for (pa, pb, pc), N in grid([(20, 30, 10), (32, 24, 28), (10, 40, 25), (36, 12, 20), (15, 35, 30), (28, 22, 34)], [250, 200, 300, 150, 400]):
    pd = 100 - pa - pb - pc
    h = [N * x / 100 for x in (pa, pb, pc, pd)]
    t = lambda xs: 'A: ' + ', '.join(f'{n}: {de(x)}' for n, x in zip('ABCD', xs)).split(': ', 1)[1] if False else ', '.join(f'{n}: {de(round(x, 1))}' for n, x in zip('ABCD', xs))
    V.append(dict(N=N, pa=pa, pb=pb, pc=pc, pd=pd, a1A=t(h), a1B=t((pa, pb, pc, pd)), a1C=t([x * 0.8 for x in h]), a1D=t([h[1], h[0], h[3], h[2]])))
T.write(V)

# ---------------------------------------------------------------- 20 Statistische Kennzahlen
T = Alt(P + '20', 'kennzahlen-unbekannte-werte-datenliste', 'Statistische Kennzahlen', ['typ 1', 'spannweite', 'arithmetisches-mittel', 'median'], grade=9, diff=3)
T.mc('a1', 'WS 1.3', 'Gegeben ist eine geordnete Datenliste aus 10 Werten mit $a, b \\in \\mathbb{R}$:\n\n$[[o.lst]]$\n\nEs gilt: Die Spannweite ist genauso groß wie das Maximum, und das arithmetische Mittel ist genauso groß wie der Median.\n\n'
     'Kreuzen Sie die zutreffenden Werte von $a$ und $b$ an.', 'Spannweite = Maximum − Minimum. Der Median ist hier das Mittel aus dem 5. und 6. Wert.', 'Spannweite = Maximum ⇒ $a = 0$; Median $= [[o.med]]$; aus Summe $= 10 \\cdot [[o.med]]$ folgt $b = [[o.b]]$.')
V = []
for _ in range(50000):
    xs = sorted(R.sample(range(5, 40), 8))
    x2, x3, x4, x5, x6, x8, x9, x10 = xs  # Positionen 2..6, 8..10 (b an Position 7)
    med = (x5 + x6) / 2
    b = 10 * med - (x2 + x3 + x4 + x5 + x6 + x8 + x9 + x10)
    if not (x6 <= b <= x8) or b != int(b) or med != int(med):
        continue
    b = int(b)
    lst = ' \\quad '.join(['a'] + [str(x) for x in (x2, x3, x4, x5, x6)] + ['b'] + [str(x) for x in (x8, x9, x10)])
    t = lambda A, B: f'$a = {A}$, $b = {B}$'
    V.append(dict(lst=lst, med=int(med), b=b, a1A=t(0, b), a1B=t(x2, b), a1C=t(0, int(med)), a1D=t(0, b + 2)))
    if len(V) > 120:
        break
T.write(V)

# ---------------------------------------------------------------- 21 Ereignis und Gegenereignis
T = Alt(P + '21', 'ereignis-gegenereignis-zwei-zuege', 'Ereignis und Gegenereignis', ['typ 1', 'ereignis', 'gegenereignis', 'grundraum'], grade=10, diff=2)
T.gap('a1', 'WS 2.1', 'Aus einem [[o.beh]] mit mehreren [[o.c1]] und mehreren [[o.c2]] [[o.dinge]] werden nacheinander zwei [[o.dinge]] zufällig gezogen. '
      '$[[o.k1]]$ … [[o.C1]], $[[o.k2]]$ … [[o.C2]]; $([[o.k1]], [[o.k2]])$ bedeutet z. B.: zuerst [[o.c1s]], dann [[o.c2s]].\n\nDas Ereignis, dass [[o.ev]], wird mit $E$ bezeichnet.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. $E$ wird beschrieben durch **(1)**; das Gegenereignis von $E$ lautet: **(2)** der beiden gezogenen [[o.dinge]] ist [[o.end]].',
      'Schreiben Sie alle vier möglichen Ausgänge auf und streichen Sie die, die nicht zu $E$ gehören.', '$E = [[o.E]]$; Gegenereignis: [[o.comp]].')
V = []
COLS = [('rot', 'schwarz', 'r', 's'), ('weiß', 'blau', 'w', 'b'), ('gelb', 'grün', 'g', 'n'), ('rot', 'blau', 'r', 'b'), ('weiß', 'schwarz', 'w', 's')]
for (c1, c2, k1, k2), (beh, dinge) in grid(COLS, [('Kartenstapel', 'Karten'), ('Behälter', 'Kugeln')]):
    out = {'11': f'({k1}, {k1})', '12': f'({k1}, {k2})', '21': f'({k2}, {k1})', '22': f'({k2}, {k2})'}
    S = lambda ks: '\\{' + ', '.join(out[x] for x in ks) + '\\}'
    adj = lambda c: c if dinge == 'Karten' else c
    for ev, Eks, end, gap2 in [(f'höchstens 1 der beiden gezogenen {dinge} {c1} ist', ['12', '21', '22'], c2, 'Keine'),
                               (f'mindestens 1 der beiden gezogenen {dinge} {c1} ist', ['11', '12', '21'], c1, 'Keine'),
                               (f'höchstens 1 der beiden gezogenen {dinge} {c2} ist', ['11', '12', '21'], c1, 'Keine'),
                               (f'mindestens 1 der beiden gezogenen {dinge} {c2} ist', ['12', '21', '22'], c2, 'Keine')]:
        wrong1 = [S(['12', '21']), S([x for x in ['11', '12', '21', '22'] if x not in Eks][:1] + Eks[:1])]
        comp = 'beide ' + (c2 if '22' not in Eks else c1)
        V.append(dict(beh=beh, dinge=dinge, c1=c1 + 'en', c2=c2 + 'en', C1=f'Ziehen einer {c1}en', C2=f'Ziehen einer {c2}en', k1=k1, k2=k2, c1s=c1, c2s=c2, ev=ev, end=end,
                      E=S(Eks), comp=f'{gap2} der beiden gezogenen {dinge} ist {end} (also {comp})',
                      a1g1a=f'$E = {S(Eks)}$', a1g1b=f'$E = {wrong1[0]}$', a1g1c=f'$E = {wrong1[1]}$', a1g2a=gap2, a1g2b='Mindestens 1', a1g2c='Höchstens 1'))
T.write(V)

# ---------------------------------------------------------------- 22 Lotterie
T = Alt(P + '22', 'lotterie-restliche-zahlen-wahrscheinlichkeit', 'Lotterie', ['typ 1', 'laplace-wahrscheinlichkeit', 'binomialkoeffizient', 'kombinatorik'], grade=10, diff=3)
T.mc('a1', 'WS 2.3', 'Bei einer Lotterie werden aus den Zahlen 1 bis [[o.N]] zufällig [[o.z]] verschiedene Zahlen ohne Zurücklegen gezogen; die Reihenfolge spielt keine Rolle. '
     '[[o.name]] wettet auf [[o.z]] bestimmte Zahlen. Bei der Ziehung wurden bereits [[o.k]] dieser Zahlen gezogen, die restlichen [[o.r]] Zahlen wurden noch nicht gezogen.\n\n'
     'Kreuzen Sie die Wahrscheinlichkeit an, dass auch die übrigen [[o.r]] getippten Zahlen gezogen werden.', 'Es sind noch [[o.M]] Zahlen im Spiel; gezogen werden noch [[o.r]] davon.', '$\\frac{1}{\\binom{[[o.M]]}{[[o.r]]}} = [[o.P]]$')
V = []
for N, z, k, name in grid([45, 49, 42, 35, 40], [6, 5], [3, 4], ['Sofija', 'Jonas', 'Mira']):
    r = z - k
    M = N - k
    if r < 1:
        continue
    c = math.comb(M, r)
    V.append(dict(N=N, z=z, k=k, r=r, M=M, name=name, P=frac(Fr(1, c)),
                  a1A=f'$\\frac{{1}}{{{c}}}$', a1B=f'$\\frac{{1}}{{{M ** r}}}$', a1C=f'$\\frac{{{r}}}{{{M}}}$', a1D=f'$\\frac{{1}}{{{math.comb(N, r)}}}$'))
T.write(V)

# ---------------------------------------------------------------- 23 Glücksspiel
T = Alt(P + '23', 'gluecksspiel-einsatz-aus-erwartungswert', 'Glücksspiel', ['typ 1', 'erwartungswert', 'zufallsvariable', 'gewinn'], grade=11, diff=2)
T.mc('a1', 'WS 3.1', 'Für die Teilnahme an einem Glücksspiel muss ein Einsatz von $a$ Euro bezahlt werden. Die Zufallsvariable $X$ gibt den Auszahlungsbetrag in Euro an: '
     '$P(X = [[o.k1]]) = [[o.p1]]$, $P(X = [[o.k2]]) = [[o.p2]]$, $P(X = [[o.k3]]) = [[o.p3]]$.\n\nDer Erwartungswert des Reingewinns (Auszahlung minus Einsatz) beträgt $[[o.g]]$ Euro. Kreuzen Sie den Einsatz $a$ an.',
     '$E(X - a) = E(X) - a$', '$E(X) = [[o.EX]]$, also $a = [[o.EX]] - ([[o.g]]) = [[o.a]]$.')
V = []
for (k2, k3), (p1, p2, p3), g in grid([(5, 25), (2, 10), (4, 20), (10, 50), (3, 15)], [(0.5, 0.4, 0.1), (0.6, 0.3, 0.1), (0.7, 0.2, 0.1), (0.5, 0.3, 0.2)], [-0.5, -1, -0.25, -2]):
    EX = k2 * p2 + k3 * p3
    a = EX - g
    if a <= 0:
        continue
    V.append(dict(k1=0, k2=k2, k3=k3, p1=dm(p1), p2=dm(p2), p3=dm(p3), g=dm(g), EX=dm(round(EX, 2)), a=dm(round(a, 2)),
                  a1A=f'$a = {dm(round(a, 2))}$', a1B=f'$a = {dm(round(EX + g, 2))}$', a1C=f'$a = {dm(round(EX, 2))}$', a1D=f'$a = {dm(round((k2 + k3) / 3 - g, 2))}$'))
T.write(V)

# ---------------------------------------------------------------- 24 Farbfehlsichtigkeit
T = Alt(P + '24', 'binomialverteilung-terme-mehr-als-k', 'Farbfehlsichtigkeit', ['typ 1', 'binomialverteilung', 'binomialkoeffizient', 'terme'], grade=11, diff=3)
T.mc2('a1', 'WS 3.2', 'Rund [[o.pp]] % aller [[o.wer]] [[o.merk]]. Es wird die Wahrscheinlichkeit berechnet, dass in einer Zufallsstichprobe von [[o.n]] [[o.wer]] mehr als [[o.k]] [[o.merk2]].\n\n'
      'Kreuzen Sie die beiden richtigen Terme zur Berechnung dieser Wahrscheinlichkeit an.', 'Binomialverteilung: $P(X = i) = \\binom{n}{i} \\cdot p^i \\cdot (1 - p)^{n - i}$.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (pp, wer, merk, merk2), n in grid([(8, 'Männer', 'weisen eine Farbfehlsichtigkeit auf', 'eine Farbfehlsichtigkeit aufweisen'), (5, 'Bauteile', 'sind fehlerhaft', 'fehlerhaft sind'),
                                       (12, 'Personen', 'sind Linkshänder', 'Linkshänder sind'), (3, 'Flüge', 'sind überbucht', 'überbucht sind'), (15, 'Lose', 'sind Gewinnlose', 'Gewinnlose sind')], [5, 6, 7]):
    for k in (n - 3, n - 2):
        p = dm(pp / 100)
        q = dm(1 - pp / 100)
        ex = lambda b, e: f'{b}^{{{e}}}' if e > 1 else (b if e == 1 else '')
        def term(i, coef):
            parts = [coef(i), ex(p, i), ex(q, n - i)]
            return ' \\cdot '.join(x for x in parts if x)
        idx = list(range(k + 1, n + 1))
        t1 = ' + '.join(term(i, lambda i: f'\\binom{{{n}}}{{{i}}}' if i < n else '') for i in idx)
        t2 = ' + '.join(term(i, lambda i: str(math.comb(n, i)) if i < n else '') for i in idx)
        f1 = ' + '.join(term(i, lambda i: '') for i in idx)
        f2 = ' + '.join(term(i, lambda i: f'\\binom{{{i}}}{{{n}}}' if i < n else '') for i in idx)
        f3 = ' + '.join(' \\cdot '.join(x for x in [f'\\binom{{{n}}}{{{i}}}' if i < n else '', ex(q, i), ex(p, n - i)] if x) for i in idx)
        V.append(dict(pp=pp, wer=wer, merk=merk, merk2=merk2, n=n, k=k, a1R1=f'${t1}$', a1R2=f'${t2}$', a1F1=f'${f1}$', a1F2=f'${f2}$', a1F3=f'${f3}$'))
T.write(V)
