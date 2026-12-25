"""Altmatura AHS, Haupttermin 2025 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Koordinaten als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, roots, r0, r1, r2, r3, r4
from t1lib import frac, col, poly

seed(25011)
P = 'ahs-2025-PT1-1-'

# ---------------------------------------------------------------- 01 Terme
T = Alt(P + '01', 'terme-natuerliche-zahl-erkennen', 'Terme', ['typ 1', 'zahlenmengen', 'terme', 'ganze-zahlen'], grade=9, diff=3)
T.mc2('a1', 'AG 1.1', 'Für die von null verschiedenen ganzen Zahlen $a$ und $b$ gilt: $a = -[[o.k]] \\cdot b$\n\nKreuzen Sie die beiden Terme an, die in jedem Fall eine natürliche Zahl ergeben.',
      'Setzen Sie $a = -[[o.k]] \\cdot b$ ein und überlegen Sie, ob das Ergebnis für positive und negative $b$ natürlich ist.', '[[o.a1R1]] und [[o.a1R2]]')
TR = ['$-\\frac{a}{b}$', '$(-a - b)^2$', '$\\frac{a^2}{b^2}$', '$-a \\cdot b$', '$|a| + |b|$']
FA = ['$a - b$', '$a + b$', '$a \\cdot b$', '$\\frac{a}{b}$', '$b - a$', '$\\frac{b}{a}$']
V = []
for k, t2, f3 in grid([2, 3, 4, 5, 6], list(itertools.combinations(TR, 2)), list(itertools.combinations(FA, 3)), n=300):
    V.append(dict(k=k, a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
T.write(V)

# ---------------------------------------------------------------- 02 Definitionsmenge
T = Alt(P + '02', 'definitionsmenge-term-auswaehlen', 'Definitionsmenge', ['typ 1', 'definitionsmenge', 'bruchterm', 'wurzel'], grade=9, diff=2)
T.mc('a1', 'AG 1.2', 'Gegeben sind sechs Terme über der Grundmenge $\\mathbb{R}$. Für einen dieser Terme ist die Menge $D = [[o.D]]$ die größtmögliche Definitionsmenge.\n\nKreuzen Sie den zutreffenden Term an.',
     'Nenner dürfen nicht 0 sein, unter Quadratwurzeln darf nichts Negatives stehen.', '[[o.a1A]]', keys='ABCDEF')
V = []
for c, kind, perm in grid([1, 2, 3, 4, 5], ['pt', 'halb', 'offen'], range(3)):
    pool = {'pt': (f'\\mathbb{{R}} \\setminus \\{{{c}\\}}', f'$\\frac{{1}}{{x - {c}}}$'), 'halb': (f'\\lbrack {c}; \\infty)', f'$\\sqrt{{x - {c}}}$'),
            'offen': (f'({c}; \\infty)', f'$\\frac{{1}}{{\\sqrt{{x - {c}}}}}$')}
    D, ok = pool[kind]
    wrong = [pool[x][1] for x in pool if x != kind] + [f'$\\frac{{1}}{{x + {c}}}$', f'$\\frac{{x - {c}}}{{1}}$', f'$\\sqrt{{x}} - {c}$', f'$\\frac{{1}}{{x}} - {c}$', f'$\\frac{{1}}{{\\sqrt{{x}} - {c}}}$']
    w = wrong[:2] + [wrong[2 + (perm + i) % 5] for i in range(3)]
    V.append(dict(D=D, a1A=ok, a1B=w[0], a1C=w[1], a1D=w[2], a1E=w[3], a1F=w[4]))
T.write(V)

# ---------------------------------------------------------------- 03 Gleichung mit Parameter
T = Alt(P + '03', 'lineare-gleichung-parameter-loesungsfaelle', 'Gleichung mit Parameter', ['typ 1', 'lineare-gleichung', 'parameter', 'loesungsfaelle'], grade=9, diff=2)
T.gap('a1', 'AG 2.2', 'Gegeben ist die Gleichung $[[o.eq]]$ in $x \\in \\mathbb{R}$ mit dem Parameter $a \\in \\mathbb{R}$.\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Wenn **(1)** ist, dann hat die Gleichung **(2)**.',
      'Für $a \\neq 0$ kann man durch $a$ dividieren. Was bleibt für $a = 0$ übrig?', 'Für $a = 0$ lautet die Gleichung $[[o.eq0]]$; sie hat daher [[o.a1g2a]].')
V = []
for d, e, form in grid([5, -3, 2, 7, -4, 0], [10, 4, -2, 6, 5, -3, 7], range(3)):
    eq = [f'a \\cdot x {"-" if d > 0 else "+"} {abs(d)} = {e}', f'{e} = a \\cdot x {"-" if d > 0 else "+"} {abs(d)}', f'a \\cdot x + {e} = {e + d}'][form]
    if d == 0:
        eq = [f'a \\cdot x = {e}', f'{e} = a \\cdot x', f'a \\cdot x + {e} = {e}'][form]
    # Für a = 0: linke Seite -d bzw. Form 2: e = e + d
    lhs0, rhs0 = (-d, e) if form < 2 else (e, e + d)
    if form == 1:
        lhs0, rhs0 = e, -d
    sol = 'unendlich viele Lösungen' if lhs0 == rhs0 else 'keine reelle Lösung'
    other = 'keine reelle Lösung' if sol != 'keine reelle Lösung' else 'unendlich viele Lösungen'
    V.append(dict(eq=eq, eq0=f'{lhs0} = {rhs0}', a1g1a='$a = 0$', a1g1b='$a > 0$', a1g1c='$a < 0$', a1g2a=sol, a1g2b='zwei reelle Lösungen', a1g2c=other))
T.write(V)

# ---------------------------------------------------------------- 04 Punkte auf einer Geraden
T = Alt(P + '04', 'punkt-auf-gerade-im-raum', 'Punkte auf einer Geraden', ['typ 1', 'gerade', 'parameterdarstellung', 'raum'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Die Gerade $g$ in $\\mathbb{R}^3$ verläuft durch die Punkte $P = ([[o.p]])$ und $Q = ([[o.q]])$. Der Punkt $A$ ist ein von $P$ und $Q$ verschiedener Punkt auf $g$.\n\nKreuzen Sie mögliche Koordinaten von $A$ an.',
     '$A = P + t \\cdot \\overrightarrow{PQ}$ mit $t \\neq 0$ und $t \\neq 1$.', '$A = P + [[o.t]] \\cdot \\overrightarrow{PQ} = ([[o.A]])$')
V = []
pt = lambda v: ' \\mid '.join(str(x) for x in v)
for Pp, Qq, t in grid([(-1, 0, 3), (2, 1, -1), (0, 2, 2), (1, -3, 0), (3, 3, 1)], [(3, -1, 2), (1, 4, 0), (-2, 1, 5), (4, 0, -2)], [2, -1, 3, -2]):
    d = tuple(q - p for p, q in zip(Pp, Qq))
    A = tuple(p + t * x for p, x in zip(Pp, d))
    W1 = tuple(p + x for p, x in zip(Qq, (1, 0, 0)))
    W2 = tuple(p + t * x for p, x in zip(Pp, (d[0], d[1], -d[2] if d[2] else 1)))
    W3 = tuple(p + q for p, q in zip(Pp, Qq))
    V.append(dict(p=pt(Pp), q=pt(Qq), t=t, A=pt(A), a1A=f'$A = ({pt(A)})$', a1B=f'$A = ({pt(W1)})$', a1C=f'$A = ({pt(W2)})$', a1D=f'$A = ({pt(W3)})$'))
T.write(V)

# ---------------------------------------------------------------- 05 Normalvektor einer Geraden
T = Alt(P + '05', 'normalvektor-gerade-durch-zwei-punkte', 'Normalvektor einer Geraden', ['typ 1', 'normalvektor', 'gerade', 'richtungsvektor'], grade=10, diff=1)
T.mc('a1', 'AG 3.5', 'Die Gerade $g$ verläuft durch die Punkte $([[o.x1]] \\mid [[o.y1]])$ und $([[o.x2]] \\mid [[o.y2]])$.\n\nKreuzen Sie einen Normalvektor $\\vec{n}$ der Geraden $g$ an.',
     'Bestimmen Sie zuerst einen Richtungsvektor; ein Normalvektor hat damit das Skalarprodukt 0.', 'Richtungsvektor $[[o.d]]$, Normalvektor z. B. [[o.a1A]]')
V = []
for (x1, y1), (dx, dy), k in grid([(-3, 2), (0, -1), (1, 1), (-2, -3), (2, 0)], [(2, 1), (3, -1), (1, 3), (4, 2), (1, -2), (3, 2)], [1, -1, 2]):
    n = (-dy * k, dx * k)
    V.append(dict(x1=x1, y1=y1, x2=x1 + dx, y2=y1 + dy, d=col(dx, dy), a1A=f'$\\vec{{n}} = {col(*n)}$', a1B=f'$\\vec{{n}} = {col(dx * k, dy * k)}$',
                  a1C=f'$\\vec{{n}} = {col(dy * k, dx * k)}$' if dy != dx and (dy, dx) != (-dy, dx) else f'$\\vec{{n}} = {col(dx + 1, dy)}$', a1D=f'$\\vec{{n}} = {col(x1 + dx, y1 + dy)}$'))
T.write(V)

# ---------------------------------------------------------------- 06 Gang
T = Alt(P + '06', 'gang-ecke-streckenlaenge-formel', 'Gang', ['typ 1', 'trigonometrie', 'rechtwinkeliges-dreieck', 'formel'], grade=10, diff=3)
T.mc('a1', 'AG 4.1', 'Ein Gang in einem Gebäude knickt rechtwinkelig ab: Der erste Teil ist [[o.w1]] m breit, der zweite [[o.w2]] m. Eine gerade Strecke $AB$ verläuft von der Außenwand des ersten Teils zur Außenwand des zweiten Teils durch den inneren Eckpunkt $E$. '
     'Der Winkel $\\alpha$ liegt bei $A$ zwischen $AB$ und der Außenwand des [[o.wand]] Teils.\n\nKreuzen Sie die zutreffende Formel für die Länge der Strecke $AB$ an.',
     'Zerlegen Sie $AB$ in die Teilstrecken $AE$ und $EB$; jede ist Hypotenuse eines rechtwinkeligen Dreiecks mit einer Gangbreite als Kathete.', '[[o.a1A]]')
V = []
for w1, w2, which in grid([3, 2, 4, 2.5, 1.5, 5], [2, 3, 1.5, 2.5, 4], [0, 1]):
    if w1 == w2:
        continue
    W1, W2 = dm(w1), dm(w2)
    if which == 0:  # alpha an der Wand des ersten Teils
        ok, b, c, d = (f'\\frac{{{W1}}}{{\\sin(\\alpha)}} + \\frac{{{W2}}}{{\\cos(\\alpha)}}', f'\\frac{{{W1}}}{{\\cos(\\alpha)}} + \\frac{{{W2}}}{{\\sin(\\alpha)}}',
                       f'{W1} \\cdot \\sin(\\alpha) + {W2} \\cdot \\cos(\\alpha)', f'\\frac{{{W1} + {W2}}}{{\\tan(\\alpha)}}')
    else:
        ok, b, c, d = (f'\\frac{{{W1}}}{{\\cos(\\alpha)}} + \\frac{{{W2}}}{{\\sin(\\alpha)}}', f'\\frac{{{W1}}}{{\\sin(\\alpha)}} + \\frac{{{W2}}}{{\\cos(\\alpha)}}',
                       f'{W1} \\cdot \\cos(\\alpha) + {W2} \\cdot \\sin(\\alpha)', f'({W1} + {W2}) \\cdot \\tan(\\alpha)')
    V.append(dict(w1=W1.replace('{,}', ','), w2=W2.replace('{,}', ','), wand='ersten' if which == 0 else 'zweiten', a1A=f'$\\overline{{AB}} = {ok}$', a1B=f'$\\overline{{AB}} = {b}$', a1C=f'$\\overline{{AB}} = {c}$', a1D=f'$\\overline{{AB}} = {d}$'))
T.write(V)

# ---------------------------------------------------------------- 07 Lohnsteuer
T = Alt(P + '07', 'lohnsteuer-abschnittsweise-funktion', 'Lohnsteuer', ['typ 1', 'abschnittsweise-funktion', 'lineare-funktion', 'prozent'], grade=10, diff=2)
T.mc('a1', 'FA 1.4', 'Die Lohnsteuer $L$ (in €) hängt vom Jahreseinkommen $E$ (in €) ab:\n\n- $E \\leq [[o.g1t]]$: $L = 0$\n- $[[o.g1t]] < E \\leq [[o.g2t]]$: $L$ = [[o.p1]] % von $(E - [[o.g1t]])$\n'
     '- $[[o.g2t]] < E \\leq [[o.g3t]]$: $L = [[o.L2t]]$ + [[o.p2]] % von $(E - [[o.g2t]])$\n\nKreuzen Sie die zutreffende Beschreibung des Graphen dieser Funktion an.',
     'Berechnen Sie $L$ an den Knickstellen; zwischen ihnen verläuft der Graph geradlinig.', '[[o.a1A]]')
V = []
th = lambda x: f'{x:,}'.replace(',', '\\,')
for (g1, g2, g3), (p1, p2) in grid([(11000, 18000, 31000), (12000, 20000, 35000), (10000, 16000, 30000), (13000, 21000, 33000), (9000, 15000, 28000)], [(20, 30), (25, 35), (20, 40), (15, 30), (10, 25)]):
    L2 = (g2 - g1) * p1 // 100
    L3 = L2 + (g3 - g2) * p2 // 100
    pts = lambda a, b, c: f'Der Graph ist ein Streckenzug durch $(0 \\mid 0)$, $({th(g1)} \\mid {th(a)})$, $({th(g2)} \\mid {th(b)})$ und $({th(g3)} \\mid {th(c)})$.'
    V.append(dict(g1t=th(g1), g2t=th(g2), g3t=th(g3), p1=p1, p2=p2, L2t=th(L2), a1A=pts(0, L2, L3), a1B=pts(0, L2, (g3 - g2) * p2 // 100), a1C=pts(0, L2, L2 + (g3 - g1) * p2 // 100), a1D=pts(L2, L2, L3)))
T.write(V)

# ---------------------------------------------------------------- 08 Lineare Funktion
T = Alt(P + '08', 'lineare-funktion-nullstelle-aenderung', 'Lineare Funktion', ['typ 1', 'lineare-funktion', 'nullstelle', 'steigung'], grade=9, diff=2)
T.mc('a1', 'FA 2.2', 'Von der linearen Funktion $f$ ist bekannt:\n\n- $f$ hat an der Stelle $[[o.x0]]$ eine Nullstelle.\n- Für alle $x \\in \\mathbb{R}$ gilt: $f(x + [[o.h]]) = f(x) [[o.ds]]$\n\nKreuzen Sie die zutreffende Funktionsgleichung an.',
     'Erhöht man $x$ um [[o.h]], ändert sich $f(x)$ um $[[o.d]]$; daraus folgt die Steigung $k$.', '$k = \\frac{[[o.d]]}{[[o.h]]} = [[o.k]]$, $f(x) = [[o.f]]$')
V = []
for x0, h, d in grid([-4, 3, -2, 5, 1, -6], [2, 3, 4], [-6, 6, 9, -3, 8, -12]):
    k = Fr(d, h)
    lin = lambda k, dd: (f'{frac(k)} \\cdot x' if k not in (1, -1) else ('x' if k == 1 else '-x')) + (f' + {frac(dd)}' if dd > 0 else (f' - {frac(-dd)}' if dd < 0 else ''))
    f = lin(k, -k * x0)
    V.append(dict(x0=x0, h=h, d=d, ds=f'+ {d}' if d > 0 else f'- {-d}', k=frac(k), f=f, a1A=f'$f(x) = {f}$', a1B=f'$f(x) = {lin(k, k * x0)}$', a1C=f'$f(x) = {lin(Fr(d), -d * x0)}$' if h != 1 else '', a1D=f'$f(x) = {lin(1 / k, -x0 / k)}$'))
T.write(V)

# ---------------------------------------------------------------- 09 Zuordnungen
T = Alt(P + '09', 'indirekte-proportionalitaet-tabellen', 'Zuordnungen', ['typ 1', 'indirekte-proportionalitaet', 'tabelle', 'funktion'], grade=9, diff=2)
T.mc2('a1', 'FA 3.4', 'Durch die folgenden Tabellen werden Zuordnungen beschrieben. Zwei davon lassen sich durch eine Funktion der Form $f(x) = \\frac{a}{x}$ mit $a, x \\in \\mathbb{R} \\setminus \\{0\\}$ darstellen.\n\nKreuzen Sie die beiden zutreffenden Tabellen an.',
      'Für $f(x) = \\frac{a}{x}$ ist das Produkt $x \\cdot f(x)$ konstant.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (x1, x2), aa, wr in grid([(-2, -4), (2, 6), (-3, -6), (1, 4), (3, 5), (-1, -5)], [(60, -36), (-40, 24), (120, -48), (-60, 90)], range(5)):
    tab = lambda y1, y2: f'$x = {x1}$: $f(x) = {frac(y1)}$; $x = {x2}$: $f(x) = {frac(y2)}$'
    tr = [tab(Fr(a, x1), Fr(a, x2)) for a in aa]
    a0 = aa[0]
    fals = [tab(Fr(a0, x1), Fr(a0, x1) * Fr(x2, x1)), tab(Fr(a0, x1), Fr(a0, x1) + (x2 - x1)), tab(Fr(a0, x1), -Fr(a0, x2)), tab(Fr(-a0, x1), Fr(a0, x2) * 2), tab(Fr(a0, x1), Fr(a0, x2) + 1)]
    fals = [f for f in fals if f not in tr]
    fals = fals[wr % len(fals):] + fals[:wr % len(fals)]
    if len(set(fals[:3])) < 3:
        continue
    V.append(dict(a1R1=tr[0], a1R2=tr[1], a1F1=fals[0], a1F2=fals[1], a1F3=fals[2]))
T.write(V)

# ---------------------------------------------------------------- 10 Argument einer quadratischen Funktion
T = Alt(P + '10', 'quadratische-funktion-gleicher-funktionswert', 'Argument einer quadratischen Funktion', ['typ 1', 'quadratische-funktion', 'gleichungssystem', 'symmetrie'], grade=10, diff=3)
T.mc('a1', 'FA 4.3', 'Gegeben ist die quadratische Funktion $f$ mit $f(x) = [[o.p]] \\cdot x^2 + b \\cdot x + c$ mit $b, c \\in \\mathbb{R}$. Es gilt $f([[o.xa]]) = [[o.ya]]$, $f(0) = [[o.c]]$ und $f(r) = [[o.c]]$ mit $r \\neq 0$.\n\n'
     'Kreuzen Sie den zutreffenden Wert von $r$ an.', 'Aus $f(0)$ folgt $c$, aus dem zweiten Wertepaar $b$. Dann $f(r) = c$ lösen.', '$c = [[o.c]]$, $b = [[o.b]]$, $r = -\\frac{b}{[[o.p]]} = [[o.r]]$')
V = []
for p, b, c, xa in grid([Fr(2, 3), 1, Fr(1, 2), 2, -1, Fr(3, 4)], [Fr(-10, 3), -4, 3, -2, 6, Fr(5, 2)], [1, -2, 4], [-1, 1, 2]):
    r = -b / p
    if r == 0:
        continue
    ya = p * xa * xa + b * xa + c
    V.append(dict(p=frac(p), xa=xa, ya=frac(ya), c=c, b=frac(b), r=frac(r), a1A=f'$r = {frac(r)}$', a1B=f'$r = {frac(r / 2)}$', a1C=f'$r = {frac(-r)}$', a1D=f'$r = {frac(b / p)}$' if b / p != -r else f'$r = {frac(r + 1)}$'))
T.write(V)

# ---------------------------------------------------------------- 11 Exponentialfunktion
T = Alt(P + '11', 'exponentialfunktion-basis-aus-punkt', 'Exponentialfunktion', ['typ 1', 'exponentialfunktion', 'basis', 'wurzel'], grade=10, diff=3)
T.mc('a1', 'FA 5.2', 'Der Graph der Exponentialfunktion $f$ mit $f(x) = a \\cdot b^x$ ($a, b \\in \\mathbb{R}^+$) verläuft durch die Punkte $(0 \\mid a)$ und $P = ([[o.n]] \\mid c)$ mit $c \\in \\mathbb{R}^+$.\n\n'
     'Kreuzen Sie die zutreffende Darstellung von $f(x)$ an.', 'Setzen Sie $P$ ein: $a \\cdot b^{[[o.n]]} = c$.', '$b = [[o.b]]$, also [[o.a1A]]')
V = []
for n, form in grid([2, 3, 4, 5, 6, 7], range(4)):
    root = lambda e: f'\\sqrt{{{e}}}' if n == 2 else f'\\sqrt[{n}]{{{e}}}'
    b = root('\\frac{c}{a}') if form % 2 == 0 else f'\\left(\\frac{{c}}{{a}}\\right)^{{\\frac{{1}}{{{n}}}}}'
    ok = f'f(x) = a \\cdot \\left({b}\\right)^x'
    w1 = f'f(x) = a \\cdot \\left(\\frac{{c}}{{{n} \\cdot a}}\\right)^x'
    w2 = f'f(x) = a \\cdot \\left({root(chr(92) + "frac{a}{c}")}\\right)^x'
    w3 = f'f(x) = a \\cdot \\left({root("c")}\\right)^x' if form < 2 else f'f(x) = a \\cdot \\left(\\frac{{c}}{{a}}\\right)^{{{n} x}}'
    V.append(dict(n=n, b=b, a1A=f'${ok}$', a1B=f'${w1}$', a1C=f'${w2}$', a1D=f'${w3}$'))
T.write(V)

skip(P + '12', 'im-srdp-pool', 'srdp-fa-allgemeine-sinusfunktionen-parametervergleich')

# ---------------------------------------------------------------- 13 Regeln des Differenzierens
T = Alt(P + '13', 'potenzregel-koeffizienten-beziehung', 'Regeln des Differenzierens', ['typ 1', 'ableitung', 'potenzregel', 'parameter'], grade=11, diff=2)
T.mc('a1', 'AN 2.1', 'Gegeben ist die Potenzfunktion $f$ mit $f(x) = [[o.a]] \\cdot x^{[[o.b]]}$ mit $[[o.a]], [[o.b]] \\in \\mathbb{N}$, $[[o.a]] > 1$ und $[[o.b]] > 1$. Für $f\'$ gilt $f\'(x) = [[o.c]] \\cdot x^{[[o.d]]}$ mit $[[o.c]], [[o.d]] \\in \\mathbb{N}$.\n\n'
     'Kreuzen Sie die auf jeden Fall zutreffende Gleichung an.', 'Potenzregel: $(a \\cdot x^b)\' = a \\cdot b \\cdot x^{b - 1}$.', 'Es ist $[[o.c]] = [[o.a]] \\cdot [[o.b]]$ und $[[o.d]] = [[o.b]] - 1$; daher [[o.a1A]].')
V = []
for (A, B, C, D), sh in grid([('a', 'b', 'c', 'd'), ('p', 'q', 'r', 's'), ('k', 'n', 'm', 'j'), ('u', 'v', 'w', 'z')], range(8)):
    tr = [f'${A} \\cdot {B} = {C}$', f'${D} + 1 = {B}$', f'${C} = {A} \\cdot ({D} + 1)$', f'${B} - {D} = 1$']
    fa = [f'${B} = {C}$', f'${A} \\cdot ({B} - 1) = {C}$', f'${C} - 1 = {D}$', f'${D} - 1 = {B}$', f'${D} - 1 = {C}$', f'${A} = {C} \\cdot {B}$', f'${D} = {B} + 1$']
    fa = fa[sh % 7:] + fa[:sh % 7]
    V.append(dict(a=A, b=B, c=C, d=D, a1A=tr[sh % 4], a1B=fa[0], a1C=fa[1], a1D=fa[2], a1E=fa[3], a1F=fa[4]))
T.write(V)

skip(P + '14', 'im-srdp-pool', 'srdp-bhs-a-geschwindigkeit-und-beschleunigung-zuordnen')

# ---------------------------------------------------------------- 15 Polynomfunktion dritten Grades
T = Alt(P + '15', 'polynom-dritten-grades-sattelpunkt', 'Polynomfunktion dritten Grades', ['typ 1', 'polynomfunktion', 'sattelpunkt', 'ableitung'], grade=11, diff=3)
T.mc('a1', 'AN 3.3', 'Gegeben ist eine Polynomfunktion 3. Grades $f$ mit $f([[o.p]]) = [[o.q]]$, $f\'([[o.p]]) = 0$ und $f\'\'([[o.p]]) = 0$.\n\nKreuzen Sie die Funktion an, die alle drei Bedingungen erfüllt.',
     'Der Punkt ist ein Sattelpunkt (waagrechte Wendetangente). Prüfen Sie die Bedingungen durch Einsetzen.', '[[o.a1A]] erfüllt alle Bedingungen.')
V = []
for p, q, k in grid([1, -1, 2, 0, -2, 3], [2, -1, 3, 0, 4], [1, -1, Fr(1, 2), 2, -Fr(1, 3)]):
    sh = lambda p: 'x' if p == 0 else (f'(x - {p})' if p > 0 else f'(x + {-p})')
    K = '' if k == 1 else ('-' if k == -1 else frac(k) + ' \\cdot ')
    tail = (f' + {q}' if q > 0 else (f' - {-q}' if q < 0 else ''))
    ok = f'f(x) = {K}{sh(p)}^3{tail}'
    w1 = f'f(x) = {K}{sh(p)}^2{tail}'
    w2 = f'f(x) = {K}{sh(-p) if p != 0 else sh(1)}^3{tail}'
    w3 = f'f(x) = {K}{sh(p)}^3 + {sh(p)}{tail}'
    V.append(dict(p=p, q=q, a1A=f'${ok}$', a1B=f'${w1}$', a1C=f'${w2}$', a1D=f'${w3}$'))
T.write(V)

# ---------------------------------------------------------------- 16 Abschätzung eines bestimmten Integrals
T = Alt(P + '16', 'integral-abschaetzen-monotonieabschnitte', 'Abschätzung eines bestimmten Integrals', ['typ 1', 'bestimmtes-integral', 'monotonie', 'abschaetzung'], grade=12, diff=3)
T.gap('a1', 'AN 4.1', 'Gegeben ist die stetige Funktion $f\\colon \\lbrack [[o.A0]]; [[o.L]] \\rbrack \\to \\mathbb{R}^+$. Sie ist im Intervall $\\lbrack [[o.A0]]; [[o.m]] \\rbrack$ streng monoton [[o.m1]] und im Intervall $\\lbrack [[o.m]]; [[o.L]] \\rbrack$ streng monoton [[o.m2]].\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt in jedem Fall **(1)** und **(2)**.',
      'Schätzen Sie jeden Teilbereich durch ein Rechteck mit dem kleinsten bzw. größten Funktionswert ab.', '[[o.a1g1a]] und [[o.a1g2a]]')
V = []
for m, inc, s0 in grid([1, 2, 3, 4, Fr(1, 2), 5], [True, False], [0, 1, 2]):
    A0, MID, END = frac(s0), frac(s0 + m), frac(s0 + 2 * m)
    I = f'\\int_{{{A0}}}^{{{END}}} f(x) \\, \\mathrm{{d}}x'
    M = frac(m)
    pair = lambda u, v: f'{M} \\cdot f({u}) + {M} \\cdot f({v})' if m != 1 else f'f({u}) + f({v})'
    two = lambda u: f'{frac(2 * m)} \\cdot f({u})'
    if inc:  # steigt dann fällt: Maximum in der Mitte
        lo, lo_w = pair(A0, END), [pair(A0, MID), pair(MID, END)]
        hi, hi_w = two(MID), [two(A0), two(END)]
    else:  # fällt dann steigt: Minimum in der Mitte
        lo, lo_w = two(MID), [two(A0), two(END)]
        hi, hi_w = pair(A0, END), [pair(A0, MID), pair(MID, END)]
    V.append(dict(A0=A0, L=END, m=MID, m1='steigend' if inc else 'fallend', m2='fallend' if inc else 'steigend',
                  a1g1a=f'${I} \\geq {lo}$', a1g1b=f'${I} \\geq {lo_w[0]}$', a1g1c=f'${I} \\geq {lo_w[1]}$', a1g2a=f'${I} \\leq {hi}$', a1g2b=f'${I} \\leq {hi_w[0]}$', a1g2c=f'${I} \\leq {hi_w[1]}$'))
T.write(V)

# ---------------------------------------------------------------- 17 Bestimmtes Integral
T = Alt(P + '17', 'integrationsregeln-gleichung-erkennen', 'Bestimmtes Integral', ['typ 1', 'bestimmtes-integral', 'stammfunktion', 'integrationsregeln'], grade=12, diff=3)
T.mc('a1', 'AN 4.2', 'Gegeben sind eine Polynomfunktion $f$ und eine Stammfunktion $F$ von $f$.\n\nKreuzen Sie die auf jeden Fall zutreffende Gleichung an.',
     'Konstante Faktoren dürfen vor das Integral; eine Stammfunktion von $x$ ist $\\frac{x^2}{2}$, von einer Konstanten $k$ ist $k \\cdot x$.', '[[o.a1A]]', keys='ABCDEF')
V = []
for k, sh in grid([2, 3, 'b', 'k', 5], range(6)):
    K = str(k)
    TRU = [f'$\\int_a^b {K} \\cdot f(x) \\, \\mathrm{{d}}x = {K} \\cdot F(b) - {K} \\cdot F(a)$', f'$\\int_a^b (f(x) + x) \\, \\mathrm{{d}}x = F(b) + \\frac{{b^2}}{{2}} - F(a) - \\frac{{a^2}}{{2}}$',
           f'$\\int_a^b (f(x) + {K}) \\, \\mathrm{{d}}x = F(b) - F(a) + {K} \\cdot (b - a)$', '$\\int_b^a f(x) \\, \\mathrm{d}x = F(a) - F(b)$']
    FAL = [f'$\\int_a^b (f(x) + x) \\, \\mathrm{{d}}x = F(b) + b - (F(a) + a)$', '$\\int_a^b f(b \\cdot x) \\, \\mathrm{d}x = F(b \\cdot b) - F(b \\cdot a)$',
           '$\\int_a^b x \\cdot f(x) \\, \\mathrm{d}x = b \\cdot F(b) - a \\cdot F(a)$', '$\\int_a^b f(x) \\, \\mathrm{d}x = \\frac{1}{F(b)} - \\frac{1}{F(a)}$',
           f'$\\int_a^b (f(x) + {K}) \\, \\mathrm{{d}}x = F(b) - F(a) + {K}$', f'$\\int_a^b {K} \\cdot f(x) \\, \\mathrm{{d}}x = F({K} \\cdot b) - F({K} \\cdot a)$', '$\\int_b^a f(x) \\, \\mathrm{d}x = F(b) - F(a)$']
    FAL = FAL[sh:] + FAL[:sh]
    V.append(dict(a1A=TRU[sh % 4], a1B=FAL[0], a1C=FAL[1], a1D=FAL[2], a1E=FAL[3], a1F=FAL[4]))
T.write(V)

for nr, src in [('18', 'srdp-bhs-a-beschleunigungsphase-geschwindigkeit-integral'), ('19', 'srdp-ws-geschwister-modus-mittel-vergleich')]:
    skip(P + nr, 'im-srdp-pool', src)

# ---------------------------------------------------------------- 20 Tageshöchsttemperaturen
T = Alt(P + '20', 'histogramm-relative-haeufigkeit-rechteckshoehen', 'Tageshöchsttemperaturen', ['typ 1', 'histogramm', 'relative-haeufigkeit', 'klassenbreite'], grade=9, diff=3)
T.mc('a1', 'WS 1.2', 'An [[o.N]] Tagen wurde die Tageshöchsttemperatur $T$ gemessen: [[o.tab]]. In einem Histogramm entspricht der Flächeninhalt jedes Rechtecks der relativen Häufigkeit der jeweiligen Klasse.\n\n'
     'Kreuzen Sie die zutreffenden Rechteckshöhen an.', 'Höhe = relative Häufigkeit : Klassenbreite.', '[[o.a1A]]')
V = []
for (b0, b1, b2, b3), (n1, n2, n3) in grid([(15, 25, 30, 35), (10, 20, 25, 30), (0, 10, 15, 25), (5, 15, 20, 30), (20, 26, 30, 36)], [(9, 12, 9), (6, 15, 9), (12, 12, 6), (8, 16, 6), (10, 5, 15)]):
    N = n1 + n2 + n3
    ws = (b1 - b0, b2 - b1, b3 - b2)
    hs = [n / N / w for n, w in zip((n1, n2, n3), ws)]
    t = lambda xs: '; '.join(f'$\\lbrack {lo}; {hi})$: ${dm(round(x, 3))}$' for (lo, hi), x in zip([(b0, b1), (b1, b2), (b2, b3)], xs))
    V.append(dict(N=N, tab=', '.join(f'${lo} \\leq T < {hi}$: {n} Tage' for (lo, hi), n in zip([(b0, b1), (b1, b2), (b2, b3)], (n1, n2, n3))),
                  a1A=t(hs), a1B=t([n / N for n in (n1, n2, n3)]), a1C=t([n / w for n, w in zip((n1, n2, n3), ws)]), a1D=t([n / N * w / 10 for n, w in zip((n1, n2, n3), ws)])))
T.write(V)

for nr, src in [('21', 'srdp-ws-arithmetisches-mittel-erweiterte-liste'), ('22', 'srdp-ws-wuerfel-schaetzwert'), ('23', 'srdp-ws-wahrscheinlichkeitsverteilung-fehlender-wert'),
                ('24', 'srdp-ws-versuchsreihe-genau-k-erfolge-term')]:
    skip(P + nr, 'im-srdp-pool', src)
