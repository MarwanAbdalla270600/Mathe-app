"""Altmatura AHS, 2. Nebentermin 2023 (Jänner 2024) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Koordinaten als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, r0, r1, r2
from t1lib import frac, col, poly

seed(23031)
P = 'ahs-2023-PT3-1-'

# ---------------------------------------------------------------- 01 Lineare Gleichung
T = Alt(P + '01', 'lineare-gleichung-ganzzahlige-loesung-parameter', 'Lineare Gleichung', ['typ 1', 'lineare-gleichung', 'ganze-zahlen', 'parameter'], grade=9, diff=3)
T.mc('a1', 'AG 1.2', 'Gegeben ist die folgende Gleichung in der Variablen $x \\in [[o.D]]$:\n\n$[[o.eq]]$ mit $c \\in \\mathbb{R}$\n\nKreuzen Sie diejenige Menge an, die genau alle reellen Zahlen $c$ enthält, für die diese Gleichung eine Lösung in $[[o.D]]$ hat.',
     'Lösen Sie die Gleichung nach $x$ auf und überlegen Sie, wann $x$ in $[[o.D]]$ liegt.', 'Es gilt $x = [[o.xs]]$; das liegt genau dann in $[[o.D]]$, wenn [[o.a1A]]')
V = []
for k, form, D in grid([2, 3, 4, 5, 6, 7], range(3), ['\\mathbb{Z}', '\\mathbb{N}']):
    sgn = -1 if form == 1 else 1  # form 1: k·x + c = 0 → x = -c/k
    eq = [f'{k} \\cdot x - c = 0', f'{k} \\cdot x + c = 0', f'c = {k} \\cdot x'][form]
    xs = f'-\\frac{{c}}{{{k}}}' if sgn < 0 else f'\\frac{{c}}{{{k}}}'
    S = lambda s, dom: f'$c \\in \\{{{"-" if s < 0 else ""}{k} \\cdot z \\mid z \\in {dom}\\}}$'
    ok = S(sgn, D)
    w = [S(-sgn, D) if D == '\\mathbb{N}' else S(sgn, '\\mathbb{N}'), f'$c \\in \\{{\\frac{{z}}{{{k}}} \\mid z \\in {D}\\}}$', f'$c \\in {D}$']
    V.append(dict(D=D, eq=eq, xs=xs, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Spenden
T = Alt(P + '02', 'spenden-durchschnittlicher-betrag-term', 'Spenden', ['typ 1', 'term', 'arithmetisches-mittel', 'text-in-term'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', '[[o.name]] spendet an $[[o.n1]]$ [[o.org1]] jeweils einen Geldbetrag von $a$ Euro und an $[[o.n2]]$ [[o.org2]] jeweils einen Geldbetrag von $(a + [[o.d]])$ Euro.\n\n'
     'Kreuzen Sie den Term an, der den durchschnittlichen Geldbetrag $G$ (in Euro) pro Spende in Abhängigkeit von $a$ angibt.',
     'Gesamtbetrag aller Spenden durch die Anzahl der Spenden.', '$G = \\frac{[[o.n1]] \\cdot a + [[o.n2]] \\cdot (a + [[o.d]])}{[[o.n]]}$, also [[o.a1A]]')
V = []
for name, (o1, o2), n1, n2, d in grid(['Anton', 'Lea', 'Samir', 'Mira'], [('Forschungseinrichtungen', 'Tierschutzvereine'), ('Hilfsorganisationen', 'Sportvereine'), ('Schulen', 'Bibliotheken')],
                                    [3, 2, 4, 5], [5, 3, 6, 4], [10, 20, 15, 5]):
    if n1 == n2:
        continue
    n = n1 + n2
    c = Fr(n2 * d, n)
    G = lambda cc: f'$G = a + {frac(cc)}$'
    V.append(dict(name=name, org1=o1, org2=o2, n1=n1, n2=n2, d=d, n=n, a1A=G(c), a1B=G(Fr(d, 2)), a1C=G(Fr(d, n)) if Fr(d, n) != c else G(Fr(n1 * d, n)), a1D=f'$G = \\frac{{{n1} \\cdot a + {n2} \\cdot (a + {d})}}{{2}}$'))
T.write(V)

# ---------------------------------------------------------------- 03 im SRDP-Pool
skip(P + '03', 'im-srdp-pool', 'srdp-ag-kraft-und-beschleunigung')

# ---------------------------------------------------------------- 04 Position eines Schiffes
T = Alt(P + '04', 'schiff-position-vektor-zeitintervall', 'Position eines Schiffes', ['typ 1', 'vektor', 'kontext', 'geschwindigkeit'], grade=10, diff=2)
T.mc('a1', 'AG 3.3', 'Ein Schiff fährt an einem bestimmten Tag von [[o.t0]] Uhr bis [[o.t1]] Uhr mit konstanter Geschwindigkeit einen geradlinigen Kurs. In einem kartesischen Koordinatensystem wird die Position des Schiffes um [[o.t0]] Uhr durch den Punkt $A = ([[o.A]])$ festgelegt, um [[o.t1]] Uhr durch den Punkt $B = ([[o.B]])$.\n\n'
     'Der Vektor $\\vec{s}$ beschreibt die Veränderung der Position des Schiffes in einem Zeitintervall von [[o.dt]] min.\n\nKreuzen Sie den Vektor $\\vec{s}$ an.',
     '$\\overrightarrow{AB}$ beschreibt die Positionsänderung in [[o.T]] min; bei konstanter Geschwindigkeit ist die Änderung in [[o.dt]] min der entsprechende Bruchteil davon.', '$\\vec{s} = \\frac{[[o.dt]]}{[[o.T]]} \\cdot [[o.AB]]$, also [[o.a1A]]')
pt = lambda v: ' \\mid '.join(str(x) for x in v)
V = []
for (h0, m0, T_), dt, A, d in grid([(8, 10, 20), (9, 15, 30), (14, 0, 40), (7, 45, 20), (10, 20, 60)], [5, 10, 4], [(2, 3), (-1, 4), (0, -2), (3, 1)], [(8, 2), (12, -6), (4, 8), (-8, 4), (6, 9)]):
    if T_ % dt or T_ == dt:
        continue
    q = Fr(dt, T_)
    s = (d[0] * q, d[1] * q)
    if any(x.denominator not in (1, 2, 4) for x in s):
        continue
    B = (A[0] + d[0], A[1] + d[1])
    t1m = h0 * 60 + m0 + T_
    num = lambda x: int(x) if Fr(x).denominator == 1 else float(x)
    vv = lambda u: f'$\\vec{{s}} = {col(*[num(x) for x in u])}$'
    w1 = (Fr(d[0]), Fr(d[1]))
    w2 = (s[1], s[0])
    w3 = (Fr(B[0]) * q, Fr(B[1]) * q)
    ops = [vv(s), vv(w1), vv(w2), vv(w3)]
    if len(set(ops)) < 4 or any(x.denominator not in (1, 2, 4) for x in w3):
        continue
    V.append(dict(t0=f'{h0}:{m0:02d}', t1=f'{t1m // 60}:{t1m % 60:02d}', A=pt(A), B=pt(B), dt=dt, T=T_, AB=col(*d), a1A=ops[0], a1B=ops[1], a1C=ops[2], a1D=ops[3]))
T.write(V)

# ---------------------------------------------------------------- 05 Paralleler Vektor
T = Alt(P + '05', 'paralleler-vektor-groessere-laenge', 'Paralleler Vektor', ['typ 1', 'vektor', 'parallel', 'betrag'], grade=10, diff=2)
T.mc2('a1', 'AG 3.3', 'Gegeben ist der Vektor $\\vec{a} = [[o.a]]$. Ein Vektor $\\vec{b}$ soll zum Vektor $\\vec{a}$ parallel sein und eine größere Länge als $\\vec{a}$ haben.\n\nKreuzen Sie die beiden Vektoren an, die diese Bedingungen erfüllen.',
      'Parallel heißt $\\vec{b} = k \\cdot \\vec{a}$; die Länge ist dann $|k| \\cdot |\\vec{a}|$, also größer genau dann, wenn $|k| > 1$.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for a in [(2, -1, 3), (1, 2, -2), (-3, 1, 2), (4, 0, -1), (1, -3, 1), (2, 2, -1)]:
    for k1, k2 in [(2, -3), (-2, 3), (3, Fr(3, 2)), (-2, Fr(5, 2)), (Fr(3, 2), -4), (4, -2)]:
        for wk in [(Fr(1, 2), -1, 'np'), (Fr(-1, 2), 1, 'np'), (Fr(1, 2), 'np', 'np2')]:
            vec = lambda k: col(*[int(k * x) if Fr(k * x).denominator == 1 else float(k * x) for x in a])
            fls = []
            for w in wk:
                if w == 'np':
                    fls.append(col(*[2 * a[0], 2 * a[1], -2 * a[2] if a[2] else 3]))
                elif w == 'np2':
                    fls.append(col(*[a[0] + 2, a[1] + 2, a[2] + 2]))
                else:
                    fls.append(vec(w))
            V.append(dict(a=col(*a), a1R1=f'$\\vec{{b}} = {vec(k1)}$', a1R2=f'$\\vec{{b}} = {vec(k2)}$', a1F1=f'$\\vec{{b}} = {fls[0]}$', a1F2=f'$\\vec{{b}} = {fls[1]}$', a1F3=f'$\\vec{{b}} = {fls[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 06 Segelboot
T = Alt(P + '06', 'segel-rechtwinkeliges-dreieck-winkel-formel', 'Segelboot', ['typ 1', 'trigonometrie', 'rechtwinkeliges-dreieck', 'formel'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Das Segel eines Segelboots wird modellhaft als rechtwinkeliges Dreieck betrachtet: Der senkrechte Mast hat die Höhe $[[o.h]]$. Der waagrechte Baum mit der Länge $[[o.b]]$ ist in der Höhe $[[o.d]]$ am Mast befestigt. '
     'Die dritte Seite des Segels verbindet die Mastspitze mit dem freien Ende des Baums. Der Winkel $\\alpha$ liegt [[o.wo]].\n\nKreuzen Sie die zutreffende Formel zur Berechnung von $\\alpha$ an.',
     'Die senkrechte Kathete des Segels hat die Länge $[[o.h]] - [[o.d]]$, die waagrechte Kathete die Länge $[[o.b]]$.', '[[o.a1A]]')
V = []
for (h, d, b), top, fn in grid([('h', 'd', 'b'), ('H', 'a', 'l'), ('m', 'u', 'k'), ('h', 'e', 'w')], [True, False], ['tan', 'sin', 'cos']):
    v = f'({h} - {d})'
    hyp = f'\\sqrt{{{b}^2 + {v}^2}}'
    opp, adj = (b, v) if top else (v, b)
    if fn == 'tan':
        ok, w = f'\\arctan\\left(\\frac{{{opp}}}{{{adj}}}\\right)', [f'\\arctan\\left(\\frac{{{adj}}}{{{opp}}}\\right)', f'\\arctan\\left(\\frac{{{b}}}{{{h}}}\\right)' if top else f'\\arctan\\left(\\frac{{{h}}}{{{b}}}\\right)', f'\\arcsin\\left(\\frac{{{opp}}}{{{adj}}}\\right)']
    elif fn == 'sin':
        ok, w = f'\\arcsin\\left(\\frac{{{opp}}}{{{hyp}}}\\right)', [f'\\arcsin\\left(\\frac{{{adj}}}{{{hyp}}}\\right)', f'\\arcsin\\left(\\frac{{{hyp}}}{{{opp}}}\\right)', f'\\arcsin\\left(\\frac{{{opp}}}{{{adj}}}\\right)']
    else:
        ok, w = f'\\arccos\\left(\\frac{{{adj}}}{{{hyp}}}\\right)', [f'\\arccos\\left(\\frac{{{opp}}}{{{hyp}}}\\right)', f'\\arccos\\left(\\frac{{{adj}}}{{{opp}}}\\right)', f'\\arctan\\left(\\frac{{{adj}}}{{{opp}}}\\right)']
    wo = 'an der Mastspitze zwischen Mast und dritter Seite' if top else 'am freien Ende des Baums zwischen Baum und dritter Seite'
    V.append(dict(h=h, d=d, b=b, wo=wo, a1A=f'$\\alpha = {ok}$', a1B=f'$\\alpha = {w[0]}$', a1C=f'$\\alpha = {w[1]}$', a1D=f'$\\alpha = {w[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 07 Monotonie- und Krümmungsverhalten
T = Alt(P + '07', 'polynom-3-grades-monotonie-wendestelle', 'Monotonie- und Krümmungsverhalten einer Polynomfunktion', ['typ 1', 'polynomfunktion', 'monotonie', 'wendestelle'], grade=11, diff=2)
T.gap('a1', 'AN 3.3', 'Gegeben ist die Polynomfunktion 3. Grades $f$ mit $f(x) = [[o.f]]$.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Die Funktion $f$ ist im Intervall **(1)** streng monoton steigend und ändert ihr Krümmungsverhalten an der Stelle **(2)**.',
      'Bestimmen Sie die Nullstellen von $f\'(x) = [[o.d]]$ und das Vorzeichen von $f\'$ dazwischen; die Wendestelle ist die Nullstelle von $f\'\'$.', '$f\'(x) = [[o.d]]$ hat die Nullstellen $[[o.p]]$ und $[[o.q]]$, also [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for p, w, a, e in grid([-3, -2, -1, 0, 1], [2, 4], [1, -1], [0, 2, -1, 3]):
    q = p + w
    m = (p + q) // 2
    cs = [a, Fr(-3 * a * (p + q), 2), 3 * a * p * q, e]
    if any(Fr(c).denominator != 1 for c in cs):
        continue
    cs = [int(c) for c in cs]
    ds = [3 * a, -6 * a * m, 3 * a * p * q]
    iv = lambda l, r: f'$({l}; {r})$'.replace('inf', '\\infty')
    inc = iv('-inf', p) if a > 0 else iv(p, q)
    o1 = [inc, iv(p, q) if a > 0 else iv('-inf', p), iv(m, 'inf') if a > 0 else iv(q, 'inf')]
    o2 = [f'$x = {m}$', f'$x = {p}$', f'$x = {q}$']
    V.append(dict(f=poly(cs), d=poly(ds), p=p, q=q, a1g1a=o1[0], a1g1b=o1[1], a1g1c=o1[2], a1g2a=o2[0], a1g2b=o2[1], a1g2c=o2[2]))
T.write(V)

# ---------------------------------------------------------------- 08 Swimmingpool
T = Alt(P + '08', 'wasser-ablassen-lineare-funktion-koeffizienten', 'Swimmingpool', ['typ 1', 'lineare-funktion', 'parameter-deuten', 'kontext'], grade=9, diff=1)
T.gap('a1', 'FA 2.3', '[[o.ctx]] Die Funktion $h\\colon [0; [[o.T]]] \\to \\mathbb{R}$ mit $h(t) = [[o.H]] - [[o.r]] \\cdot t$ beschreibt modellhaft die Höhe der Wasseroberfläche in Abhängigkeit von der Zeit $t$ ($t$ in [[o.tu]], $h(t)$ in cm).\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Die Zahl $[[o.H]]$ gibt **(1)** an, die Zahl $-[[o.r]]$ gibt **(2)** an.',
      '$d$ ist der Funktionswert zum Zeitpunkt $t = 0$, $k$ die Änderung des Funktionswerts pro Zeiteinheit.', '[[o.a1g1a]]; [[o.a1g2a]].')
V = []
for (ctx, tu, tw), H, r in grid([('Aus einem Swimmingpool wird Wasser abgelassen.', 'h', 'Stunde'), ('Aus einer Regentonne wird Wasser abgelassen.', 'min', 'Minute'), ('Ein Teich wird für die Reinigung ausgepumpt.', 'h', 'Stunde')],
                                [180, 120, 150, 90, 160], [30, 20, 15, 40, 10]):
    if H % r:
        continue
    T_ = H // r
    V.append(dict(ctx=ctx, tu=tu, T=T_, H=H, r=r, a1g1a=f'die Höhe der Wasseroberfläche zu Beginn ({H} cm)', a1g1b=f'die Dauer bis zur vollständigen Entleerung ({H} {tu})', a1g1c=f'die Höhe der Wasseroberfläche am Ende ({H} cm)',
                  a1g2a=f'die Änderung der Höhe pro {tw} (sie sinkt um {r} cm pro {tw})', a1g2b=f'die Höhe nach einer {tw} ({r} cm)', a1g2c=f'die Dauer bis zur vollständigen Entleerung ({r} {tu})'))
T.write(V)

# ---------------------------------------------------------------- 09 Graph einer quadratischen Funktion
T = Alt(P + '09', 'quadratische-funktion-parameter-bedingungen', 'Graph einer quadratischen Funktion', ['typ 1', 'quadratische-funktion', 'parameter', 'graph'], grade=10, diff=3)
T.mc('a1', 'FA 3.3', 'Gegeben ist die Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ mit $f(x) = [[o.f]]$, also eine Funktion der Form $f(x) = a \\cdot x^2 + b$.\n\n'
     'Für eine Funktion $g\\colon \\mathbb{R} \\to \\mathbb{R}$ der Form $g(x) = c \\cdot x^2 + d$ mit $c, d \\in \\mathbb{R}$ gilt: $c < -a$ und $d > b$\n\nKreuzen Sie diejenige Funktion an, die eine solche Funktion $g$ sein kann.',
     'Lesen Sie $a$ und $b$ ab und prüfen Sie jede Funktion auf beide Bedingungen.', 'Mit $a = [[o.a]]$ und $b = [[o.b]]$ muss $c < [[o.ma]]$ und $d > [[o.b]]$ gelten: [[o.a1A]]')
qf = lambda c, d: ('-' if c < 0 else '') + ('' if abs(c) == 1 else frac(abs(c)) + ' \\cdot ') + 'x^2' + (f' + {d}' if d > 0 else (f' - {-d}' if d < 0 else ''))
V = []
for a, b, sh in grid([Fr(1, 2), 1, 2, -1, Fr(-1, 2), 3, -2], [-2, 1, 3, -1, 0], range(3)):
    ma = -a
    cg = ma - [1, Fr(1, 2), 2][sh]
    dg = b + [2, 1, 3][sh]
    cands = [(cg, dg), (ma + 1, dg), (cg, b - 1), (a, b + 2) if a < ma else (ma + Fr(1, 2), dg)]
    if any(c == 0 for c, _ in cands):
        continue
    ok = [(c < ma and d > b) for c, d in cands]
    if ok != [True, False, False, False]:
        continue
    s = lambda c, d: f'$g(x) = {qf(c, d)}$'
    V.append(dict(f=qf(a, b), a=frac(a), b=b, ma=frac(ma), a1A=s(*cands[0]), a1B=s(*cands[1]), a1C=s(*cands[2]), a1D=s(*cands[3])))
T.write(V)

# ---------------------------------------------------------------- 10–13 im SRDP-Pool
skip(P + '10', 'im-srdp-pool', 'srdp-fa-anzahl-null-extrem-wendestellen-moeglich')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-aufrufe-video-zeitpunkt')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-sinusfunktionen-bedingungen-zuordnen')
skip(P + '13', 'im-srdp-pool', 'srdp-an-staffelmarathon-prozentuelle-aenderung')

# ---------------------------------------------------------------- 14 Graph und Sekante
T = Alt(P + '14', 'grenzwert-differenzenquotient-deuten', 'Graph und Sekante', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'tangente'], grade=11, diff=2)
T.gap('a1', 'AN 1.2', 'Gegeben ist eine differenzierbare Funktion $[[o.f]]$ sowie die Sekante durch die Punkte $([[o.a]] \\mid [[o.f]]([[o.a]]))$ und $([[o.b]] \\mid [[o.f]]([[o.b]]))$ mit $[[o.a]] < [[o.b]]$.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Der Ausdruck $[[o.ex]]$ ist **(1)** und entspricht der **(2)**.',
      'Ohne Grenzwert ist der Ausdruck ein Differenzenquotient (Sekantensteigung). Beim Grenzübergang wandert der bewegliche Punkt zum festen Punkt.', 'Der Ausdruck ist [[o.a1g1a]] und entspricht der [[o.a1g2a]].')
V = []
for f, (a, b), kind in grid(['f', 'g', 'h', 's'], [('a', 'b'), ('p', 'q'), ('x_1', 'x_2'), ('u', 'v'), ('x_0', 'x')], ['ab', 'ba', 'none']):
    dq = f'\\frac{{{f}({b}) - {f}({a})}}{{{b} - {a}}}'
    if kind == 'ab':
        ex, g1, g2 = f'\\lim\\limits_{{{a} \\to {b}}} {dq}', [f'der Differenzialquotient an der Stelle ${b}$', f'der Differenzenquotient im Intervall $\\lbrack {a}; {b} \\rbrack$', f'der Differenzialquotient an der Stelle ${a}$'], \
            [f'Tangentensteigung in $({b} \\mid {f}({b}))$', f'Tangentensteigung in $({a} \\mid {f}({a}))$', f'Sekantensteigung im Intervall $\\lbrack {a}; {b} \\rbrack$']
    elif kind == 'ba':
        ex, g1, g2 = f'\\lim\\limits_{{{b} \\to {a}}} {dq}', [f'der Differenzialquotient an der Stelle ${a}$', f'die mittlere Änderungsrate im Intervall $\\lbrack {a}; {b} \\rbrack$', f'der Differenzialquotient an der Stelle ${b}$'], \
            [f'Tangentensteigung in $({a} \\mid {f}({a}))$', f'Tangentensteigung in $({b} \\mid {f}({b}))$', f'Sekantensteigung im Intervall $\\lbrack {a}; {b} \\rbrack$']
    else:
        ex, g1, g2 = dq, [f'die mittlere Änderungsrate im Intervall $\\lbrack {a}; {b} \\rbrack$', f'der Differenzialquotient an der Stelle ${b}$', f'der Differenzialquotient an der Stelle ${a}$'], \
            [f'Sekantensteigung im Intervall $\\lbrack {a}; {b} \\rbrack$', f'Tangentensteigung in $({a} \\mid {f}({a}))$', f'Tangentensteigung in $({b} \\mid {f}({b}))$']
    V.append(dict(f=f, a=a, b=b, ex=ex, a1g1a=g1[0], a1g1b=g1[1], a1g1c=g1[2], a1g2a=g2[0], a1g2b=g2[1], a1g2c=g2[2]))
T.write(V)

# ---------------------------------------------------------------- 15–17 im SRDP-Pool
skip(P + '15', 'im-srdp-pool', 'srdp-an-luftdruck-differenzenquotient')
skip(P + '16', 'im-srdp-pool', 'srdp-an-graph-einer-ableitungsfunktion-aussagen-ueber-f')
skip(P + '17', 'im-srdp-pool', 'srdp-an-polynomfunktion-dritten-grades-stelle-null')

# ---------------------------------------------------------------- 18 Grenzkosten und Gesamtkosten
T = Alt(P + '18', 'grenzkosten-kostenzuwachs-integral', 'Grenzkosten und Gesamtkosten', ['typ 1', 'integral', 'grenzkosten', 'kostenfunktion'], grade=12, diff=3)
T.mc('a1', 'AN 4.3', 'Die Grenzkosten für die Produktion eines bestimmten Produkts werden durch die Funktion $K\'$ mit $K\'(x) = [[o.Kd]]$ modelliert ($x$ in Stück, $K\'(x)$ in Euro pro Stück). Die Gesamtkosten werden in Euro angegeben.\n\n'
     'Kreuzen Sie denjenigen Betrag an, um den die Gesamtkosten steigen, wenn man von diesem Produkt $[[o.x2]]$ Stück statt $[[o.x1]]$ Stück produziert.',
     'Der Kostenzuwachs ist $K([[o.x2]]) - K([[o.x1]]) = \\int_{[[o.x1]]}^{[[o.x2]]} K\'(x)\\,\\mathrm{d}x$.', '$\\int_{[[o.x1]]}^{[[o.x2]]} K\'(x)\\,\\mathrm{d}x = [[o.res]]$, also [[o.a1A]]')
V = []
for cs, (x1, x2) in grid([(Fr(3, 1000), Fr(-3, 5), 40), (Fr(1, 500), Fr(-2, 5), 30), (Fr(3, 500), Fr(-6, 5), 75), (Fr(1, 1000), Fr(-1, 10), 12), (Fr(9, 1000), Fr(-9, 5), 100)],
                         [(100, 110), (50, 60), (80, 100), (120, 150), (150, 160), (60, 90)]):
    Fn = lambda x: cs[0] * Fr(x) ** 3 / 3 + cs[1] * Fr(x) ** 2 / 2 + cs[2] * x
    Kd = lambda x: cs[0] * x * x + cs[1] * x + cs[2]
    res = Fn(x2) - Fn(x1)
    w1 = Kd(x1) * (x2 - x1)
    w2 = Kd(x2) * (x2 - x1)
    w3 = Fn(x2)
    ops = [res, w1, w2, w3]
    if len({round(float(x), 2) for x in ops}) < 4 or min(ops) <= 0:
        continue
    eur = lambda x: f'€ ${dm(round(float(x), 2))}$'
    V.append(dict(Kd=poly([float(c) if Fr(c).denominator != 1 else int(c) for c in cs]), x1=x1, x2=x2, res=dm(round(float(res), 2)), a1A=eur(res), a1B=eur(w1), a1C=eur(w2), a1D=eur(w3)))
T.write(V)

# ---------------------------------------------------------------- 19, 20 im SRDP-Pool
skip(P + '19', 'im-srdp-pool', 'srdp-ws-staengel-blatt-kennzahlen-zuordnen')
skip(P + '20', 'im-srdp-pool', 'srdp-ws-vorzeichen-statistischer-kennzahlen')

# ---------------------------------------------------------------- 21 Kopf oder Zahl
T = Alt(P + '21', 'muenzwurf-ereignis-als-teilmenge', 'Kopf oder Zahl', ['typ 1', 'grundraum', 'ereignis', 'muenzwurf'], grade=10, diff=2)
T.mc('a1', 'WS 2.1', 'Eine Münze hat eine Kopfseite $K$ und eine Zahlseite $Z$. Diese Münze wird 3-mal geworfen; zum Beispiel ist $ZKK$ ein möglicher Ausgang (1. Buchstabe = Ergebnis des 1. Wurfes usw.).\n\n'
     'Mit $E$ wird das Ereignis bezeichnet, dass [[o.ev]].\n\nKreuzen Sie diejenige Menge an, die das Ereignis $E$ als Teilmenge des Grundraums beschreibt.',
     'Schreiben Sie alle 8 Ausgänge auf und wählen Sie diejenigen aus, die die Bedingung erfüllen.', '[[o.a1A]]')
OM = [''.join(t) for t in itertools.product('KZ', repeat=3)]
EV = [('der 2. Wurf das Ergebnis Z hat', lambda w: w[1] == 'Z'), ('der 2. Wurf das Ergebnis K hat', lambda w: w[1] == 'K'), ('der 1. Wurf das Ergebnis Z hat', lambda w: w[0] == 'Z'),
      ('der 3. Wurf das Ergebnis K hat', lambda w: w[2] == 'K'), ('genau einmal Z geworfen wird', lambda w: w.count('Z') == 1), ('genau zweimal K geworfen wird', lambda w: w.count('K') == 2),
      ('mindestens zweimal Z geworfen wird', lambda w: w.count('Z') >= 2), ('der 1. und der 3. Wurf dasselbe Ergebnis haben', lambda w: w[0] == w[2]),
      ('höchstens einmal K geworfen wird', lambda w: w.count('K') <= 1), ('der 1. und der 2. Wurf verschiedene Ergebnisse haben', lambda w: w[0] != w[1])]
st = lambda S: '$\\{' + ', '.join(f'\\mathit{{{x}}}' for x in S) + '\\}$'
V = []
for i, (ev, fn) in enumerate(EV):
    E = [w for w in OM if fn(w)]
    others = [[w for w in OM if g(w)] for j, (_, g) in enumerate(EV) if j != i]
    others = [o for o in others if set(o) != set(E) and len(o) == len(E)]
    others += [[w for w in OM if not fn(w)]]
    out = [w for w in OM if w not in E]
    others += [sorted(E[:k] + E[k + 1:] + [out[k % len(out)]], key=OM.index) for k in range(len(E))] if out else []
    others = [o for o in {tuple(o): o for o in others}.values()]
    for _ in range(6):
        R.shuffle(others)
        V.append(dict(ev=ev, a1A=st(E), a1B=st(others[0]), a1C=st(others[1]), a1D=st(others[2])))
T.write(V)

# ---------------------------------------------------------------- 22–24 im SRDP-Pool
skip(P + '22', 'im-srdp-pool', 'srdp-ws-kugeln-genau-zwei')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-elfmetertraining-mehr-als-drei-tore')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-therapie-groesser-als-erwartungswert')
