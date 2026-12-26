"""Altmatura AHS, 2. Nebentermin 2016 (Jänner 2017) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, poly

seed(16031)
P = 'ahs-2016-PT3-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def pct(x, d=1):
    return f'{dm(round(x, d), d)}\\,\\%'


# ---------------------------------------------------------------- 01 Mehrwertsteuer
T = Alt(P + '01', 'mehrwertsteuersatz-aendern-preisformel', 'Mehrwertsteuer für Hörbücher', ['typ 1', 'terme', 'prozentrechnung', 'formel aufstellen'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Für ein bestimmtes Produkt wird der Mehrwertsteuersatz von $[[o.r1]]\\,\\%$ auf $[[o.r2]]\\,\\%$ geändert. Der Nettopreis (Preis ohne Mehrwertsteuer) bleibt dabei gleich.\n\nEin Exemplar kostete bisher inklusive $[[o.r1]]\\,\\%$ Mehrwertsteuer $x$ Euro, nach der Änderung kostet es inklusive $[[o.r2]]\\,\\%$ Mehrwertsteuer $y$ Euro.\n\nKreuzen Sie die Formel an, mit der [[o.what]] berechnet werden kann.',
     'Rechnen Sie zuerst auf den Nettopreis zurück (durch den alten Faktor dividieren) und schlagen Sie dann die neue Mehrwertsteuer auf.', '[[o.a1A]]')
V = []
for (r1, r2), kind in grid([(19, 7), (20, 10), (20, 13), (10, 13), (19, 16), (20, 5), (16, 19), (7, 19), (13, 20), (10, 20), (13, 10)], ['y', 'x', 'd']):
    q1, q2 = dm(1 + r1 / 100), dm(1 + r2 / 100)
    a1, a2 = dm(r1 / 100), dm(r2 / 100)
    if kind == 'y':
        what = '$y$ aus $x$'
        ok = f'$y = \\frac{{x}}{{{q1}}} \\cdot {q2}$'
        wr = [f'$y = \\frac{{x}}{{{q2}}} \\cdot {q1}$', f'$y = x \\cdot (1 - {a1} + {a2})$', f'$y = x \\cdot {dm(1 - r1 / 100)} \\cdot {q2}$', f'$y = x - {dm((r1 - r2) / 100)} \\cdot x$' if r1 > r2 else f'$y = x + {dm((r2 - r1) / 100)} \\cdot x$', f'$y = x \\cdot {q1} \\cdot {q2}$']
    elif kind == 'x':
        what = '$x$ aus $y$'
        ok = f'$x = \\frac{{y}}{{{q2}}} \\cdot {q1}$'
        wr = [f'$x = \\frac{{y}}{{{q1}}} \\cdot {q2}$', f'$x = y \\cdot (1 + {a1} - {a2})$', f'$x = y \\cdot {dm(1 - r2 / 100)} \\cdot {q1}$', f'$x = \\frac{{y}}{{{q1} \\cdot {q2}}}$']
    else:
        what = 'die Preisänderung $x - y$ (in Euro) aus $x$'
        ok = f'$x - y = x \\cdot \\left(1 - \\frac{{{q2}}}{{{q1}}}\\right)$'
        wr = [f'$x - y = x \\cdot \\left(1 - \\frac{{{q1}}}{{{q2}}}\\right)$', f'$x - y = x \\cdot {dm(abs(r1 - r2) / 100)}$', f'$x - y = \\frac{{x}}{{{q1}}} \\cdot {a2}$', f'$x - y = x \\cdot ({q1} - {q2})$']
    o = four(ok, wr)
    if o:
        V.append(dict(r1=r1, r2=r2, what=what, **o))
T.write(V)

# ---------------------------------------------------------------- 02 Quadratische Gleichung
T = Alt(P + '02', 'quadratische-gleichung-parameter-a-genau-eine-loesung', 'Quadratische Gleichung', ['typ 1', 'gleichungen', 'quadratische gleichung', 'diskriminante', 'parameter'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Gegeben ist die Gleichung $a \\cdot x^2 [[o.bx]] [[o.c]] = 0$ mit $a \\in \\mathbb{R}$, $a \\neq 0$.\n\nKreuzen Sie denjenigen Wert von $a$ an, für den die Gleichung genau eine reelle Lösung hat.',
     'Eine quadratische Gleichung hat genau eine reelle Lösung, wenn ihre Diskriminante $b^2 - 4 \\cdot a \\cdot c$ gleich null ist.', 'Aus $[[o.b2]] - 4 \\cdot a \\cdot [[o.cp]] = 0$ folgt [[o.a1A]]')
V = []
for b, c in grid([10, 6, 12, 8, 4, -6, -10, 14, 9, -4, 5, 3], [25, 9, 4, 2, 8, 5, -9, 3, -4, 18, 1]):
    a = Fr(b * b, 4 * c)
    sgn = lambda v: f'+ {v}' if v > 0 else f'- {-v}'
    wr = [Fr(b * b, 2 * c), -a, Fr(4 * c, b * b), Fr(b, 4 * c), Fr(b * b, c), Fr(abs(b), 2), 4 * a]
    o = four(f'$a = {fr(a)}$', [f'$a = {fr(w)}$' for w in wr if w != 0])
    if o:
        V.append(dict(bx=sgn(b) + ' \\cdot x', c=sgn(c), b2=f'({b})^2' if b < 0 else f'{b}^2', cp=f'({c})' if c < 0 else c, **o))
T.write(V)

# ---------------------------------------------------------------- 03 Teilungspunkt
T = Alt(P + '03', 'teilungspunkt-strecke-verhaeltnis-formel', 'Teilungspunkt', ['typ 1', 'vektoren', 'teilungspunkt', 'strecke'], grade=10, diff=2)
T.mc('a1', 'AG 3.3', '[[o.intro]] Der Punkt $T$ teilt die Strecke $AB$ innen im Verhältnis $\\overline{AT} : \\overline{TB} = [[o.m]] : [[o.n]]$.\n\nKreuzen Sie [[o.ask]] an.',
     'Der Punkt $T$ liegt um $\\frac{[[o.m]]}{[[o.m]] + [[o.n]]}$ der Strecke von $A$ entfernt.', '[[o.a1A]]')
V = []
for (m, n), kind in grid([(3, 2), (1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (1, 4), (4, 1), (3, 4), (2, 5), (5, 3), (3, 5)], ['A', 'B', 'num', 'num']):
    k = Fr(m, m + n)
    if kind == 'A':
        ok = f'$T = A + {fr(k)} \\cdot \\overrightarrow{{AB}}$'
        wr = [f'$T = A + {fr(1 - k)} \\cdot \\overrightarrow{{AB}}$', f'$T = A + {fr(Fr(m, n))} \\cdot \\overrightarrow{{AB}}$', f'$T = B + {fr(k)} \\cdot \\overrightarrow{{AB}}$', f'$T = A + {fr(k)} \\cdot \\overrightarrow{{BA}}$', f'$T = {fr(k)} \\cdot (A + B)$']
        V.append(dict(intro='Gegeben ist eine Strecke $AB$.', m=m, n=n, ask='die Formel, mit der der Punkt $T$ berechnet werden kann,', **four(ok, wr)))
    elif kind == 'B':
        ok = f'$T = B + {fr(1 - k)} \\cdot \\overrightarrow{{BA}}$'
        wr = [f'$T = B + {fr(k)} \\cdot \\overrightarrow{{BA}}$', f'$T = B + {fr(1 - k)} \\cdot \\overrightarrow{{AB}}$', f'$T = B + {fr(Fr(n, m))} \\cdot \\overrightarrow{{BA}}$', f'$T = A + {fr(1 - k)} \\cdot \\overrightarrow{{BA}}$']
        V.append(dict(intro='Gegeben ist eine Strecke $AB$.', m=m, n=n, ask='die Formel, mit der der Punkt $T$ ausgehend vom Punkt $B$ berechnet werden kann,', **four(ok, wr)))
    else:
        for _ in range(3):
            A = (R.randint(-6, 6), R.randint(-6, 6))
            d = ((m + n) * R.choice([1, 2, -1, -2, 3]), (m + n) * R.choice([1, -1, 2, -2, 0, 3]))
            B = (A[0] + d[0], A[1] + d[1])
            t = lambda q: f'$T = ({fr(A[0] + q * d[0])} \\mid {fr(A[1] + q * d[1])})$'
            o = four(t(k), [t(1 - k), t(Fr(1, 2)), t(1 + k), t(-k)])
            if o:
                V.append(dict(intro=f'Gegeben sind die Punkte $A = ({A[0]} \\mid {A[1]})$ und $B = ({B[0]} \\mid {B[1]})$.', m=m, n=n, ask='die Koordinaten des Punktes $T$', **o))
                break
T.write(V)

# ---------------------------------------------------------------- 04 Trapez
T = Alt(P + '04', 'trapez-parallele-seiten-fehlende-koordinate', 'Trapez', ['typ 1', 'vektoren', 'parallel', 'trapez'], grade=10, diff=2)
T.mc('a1', 'AG 3.3', 'Von einem Trapez $ABCD$ sind die Koordinaten der Eckpunkte gegeben:\n\n$A = ([[o.A0]] \\mid [[o.A1]])$, $B = ([[o.B0]] \\mid [[o.B1]])$, $C = ([[o.C0]] \\mid [[o.C1]])$, $D = ([[o.D0]] \\mid y)$\n\nDie Seiten $AB$ und $CD$ sind zueinander parallel.\n\nKreuzen Sie den Wert der Koordinate $y$ an.',
     'Der Vektor $\\overrightarrow{CD}$ muss ein Vielfaches von $\\overrightarrow{AB}$ sein. Bestimmen Sie den Faktor aus den $x$-Koordinaten.', '$\\overrightarrow{AB} = [[o.ab]]$, also [[o.a1A]]')
V = []
for (u0, u1), t in grid([(8, 4), (6, 3), (4, -2), (6, 2), (10, 5), (4, 6), (8, -6), (6, -4), (12, 4), (9, 3)], [Fr(-3, 4), Fr(-1, 2), Fr(-2, 3), Fr(-1, 3), Fr(-3, 2), Fr(-1, 4)]):
    if (t * u0).denominator != 1 or (t * u1).denominator != 1:
        continue
    A = (R.randint(-4, 4), R.randint(-7, 2))
    B = (A[0] + u0, A[1] + u1)
    C = (B[0] - R.randint(1, 3), B[1] + R.randint(3, 6))
    D = (C[0] + t * u0, C[1] + t * u1)
    y = D[1]
    wr = [C[1] - t * u1, C[1] + t * u0, A[1] + t * u1, C[1] + Fr(u1, 2), y + u1, C[1] - u1]
    o = four(f'$y = {fr(y)}$', [f'$y = {fr(w)}$' for w in wr])
    if o:
        V.append(dict(A0=A[0], A1=A[1], B0=B[0], B1=B[1], C0=C[0], C1=C[1], D0=fr(D[0]), ab=f'\\begin{{pmatrix}} {u0} \\\\ {u1} \\end{{pmatrix}}', **o))
T.write(V)

# ---------------------------------------------------------------- 05 Parallele Gerade
T = Alt(P + '05', 'parallele-gerade-normalvektorform-durch-punkt', 'Parallele Gerade', ['typ 1', 'vektoren', 'geradengleichung', 'normalvektor', 'parallel'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Gegeben ist die Gerade $g\\colon X = \\begin{pmatrix} [[o.p0]] \\\\ [[o.p1]] \\end{pmatrix} + s \\cdot \\begin{pmatrix} [[o.d0]] \\\\ [[o.d1]] \\end{pmatrix}$ mit $s \\in \\mathbb{R}$.\n\nDie Gerade $h$ verläuft parallel zu $g$ durch [[o.thru]].\n\nKreuzen Sie die Gleichung der Geraden $h$ an.',
     'Ein Normalvektor von $h$ steht normal auf den Richtungsvektor von $g$: Vertauschen Sie die Koordinaten und ändern Sie ein Vorzeichen. Setzen Sie dann den Punkt ein.', '[[o.a1A]]')


def lin(a, b, c):
    s = f'{a} \\cdot x' if a not in (1, -1) else ('x' if a == 1 else '-x')
    s += (f' + {b} \\cdot y' if b > 0 else f' - {-b} \\cdot y') if abs(b) != 1 else (' + y' if b > 0 else ' - y')
    return f'$h\\colon {s} = {c}$'


V = []
for d, p, q in grid([(2, 3), (1, 4), (3, -2), (2, -5), (4, 1), (1, -3), (5, 2), (3, 4)], [(1, -2), (3, 1), (-2, 4), (0, 5)], [(0, 0), (0, 0), (2, 1), (-1, 3), (4, -2)]):
    a, b = d[1], -d[0]
    if a < 0:
        a, b = -a, -b
    c = a * q[0] + b * q[1]
    cg = a * p[0] + b * p[1]
    wr = [lin(d[0], d[1], d[0] * q[0] + d[1] * q[1]), lin(a, -b, a * q[0] - b * q[1]), lin(a, b, cg) if cg != c else lin(a, b, c + 1), lin(d[0], -d[1], d[0] * q[0] - d[1] * q[1]), lin(a, b, -c) if c != 0 else lin(a, b, a + b)]
    o = four(lin(a, b, c), wr)
    if o:
        thru = 'den Koordinatenursprung' if q == (0, 0) else f'den Punkt $Q = ({q[0]} \\mid {q[1]})$'
        V.append(dict(p0=p[0], p1=p[1], d0=d[0], d1=d[1], thru=thru, **o))
T.write(V)

# ---------------------------------------------------------------- 06 Rhombus
T = Alt(P + '06', 'rhombus-diagonale-aus-seite-und-winkel', 'Rhombus (Raute)', ['typ 1', 'trigonometrie', 'rhombus', 'rechtwinkliges dreieck'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'In einem Rhombus $ABCD$ mit der Seitenlänge $a$ halbieren die Diagonalen $e = \\overline{AC}$ und $f = \\overline{BD}$ einander und stehen normal aufeinander. Die Diagonale $e$ halbiert den Winkel $\\alpha = \\sphericalangle DAB$, die Diagonale $f$ halbiert den Winkel $\\beta = \\sphericalangle ABC$.\n\n[[o.ask]]',
     'Betrachten Sie das rechtwinklige Dreieck aus einem Eckpunkt, dem Diagonalenschnittpunkt und einem benachbarten Eckpunkt; die Hypotenuse ist $a$, die Katheten sind $\\frac{e}{2}$ und $\\frac{f}{2}$.', '[[o.a1A]]')
V = []
for tgt, giv in [('f', 'beta'), ('e', 'beta'), ('f', 'alpha'), ('e', 'alpha')]:
    g = '\\beta' if giv == 'beta' else '\\alpha'
    cosf = (tgt == 'f') == (giv == 'beta')
    fn, other = ('\\cos', '\\sin') if cosf else ('\\sin', '\\cos')
    ok = f'${tgt} = 2 \\cdot a \\cdot {fn}\\left(\\frac{{{g}}}{{2}}\\right)$'
    wr = [f'${tgt} = 2 \\cdot a \\cdot {other}\\left(\\frac{{{g}}}{{2}}\\right)$', f'${tgt} = a \\cdot {fn}\\left(\\frac{{{g}}}{{2}}\\right)$', f'${tgt} = 2 \\cdot a \\cdot {fn}({g})$', f'${tgt} = 2 \\cdot a \\cdot \\tan\\left(\\frac{{{g}}}{{2}}\\right)$', f'${tgt} = \\frac{{2 \\cdot a}}{{{fn}\\left(\\frac{{{g}}}{{2}}\\right)}}$']
    for _ in range(3):
        V.append(dict(ask=f'Gegeben sind die Seitenlänge $a$ und der Winkel ${g}$. Kreuzen Sie die Formel an, mit der ${tgt}$ berechnet werden kann.', **four(ok, wr)))
for tgt, giv, a, w in grid(['e', 'f'], ['alpha', 'beta'], [5, 6, 8, 4.5, 7], [50, 64, 70, 110, 120, 130], n=60):
    wb = w if giv == 'beta' else 180 - w
    half = math.radians(wb / 2)
    val = {'f': 2 * a * math.cos(half), 'e': 2 * a * math.sin(half)}
    alt = {'f': 2 * a * math.sin(half), 'e': 2 * a * math.cos(half)}
    g = '\\beta' if giv == 'beta' else '\\alpha'
    cm = lambda v: f'${tgt} \\approx {dm(round(v, 2), 2)}\\,\\text{{cm}}$'
    o = four(cm(val[tgt]), [cm(alt[tgt]), cm(val[tgt] / 2), cm(2 * a * math.cos(math.radians(w))) if math.cos(math.radians(w)) > 0 else cm(2 * a * math.sin(math.radians(w))), cm(2 * a * math.tan(math.radians(w / 2))) if w < 150 else cm(a)])
    if o and abs(val[tgt] - alt[tgt]) > 0.05:
        V.append(dict(ask=f'Für einen bestimmten Rhombus gilt $a = {dm(a)}\\,\\text{{cm}}$ und ${g} = {w}^\\circ$. Kreuzen Sie den gerundeten Wert der Diagonale ${tgt}$ an.', **o))
T.write(V)

skip(P + '07', 'im-srdp-pool', 'srdp-fa-kosten-und-erloes-schnittpunkt-deuten')

# ---------------------------------------------------------------- 08 Steigende Funktion
T = Alt(P + '08', 'funktionstypen-parameterbedingungen-monotonie', 'Steigende Funktion', ['typ 1', 'funktionen', 'monotonie', 'funktionstypen'], grade=10, diff=2)
T.mc2('a1', 'FA 1.5', 'Gegeben sind fünf Funktionen.\n\nKreuzen Sie die beiden Funktionen $f$ an, die in jedem Intervall $\\lbrack x_1; x_2 \\rbrack$ mit $0 < x_1 < x_2$ streng monoton [[o.dir]] sind.',
      'Überlegen Sie für jeden Funktionstyp, wie das Vorzeichen der Parameter den Verlauf für $x > 0$ bestimmt. Periodische Funktionen sind nie auf ganz $\\mathbb{R}^+$ monoton.', SOL2)
FS = [('lineare Funktion mit $f(x) = a \\cdot x + b$ ($a > 0$, $b > 0$)', 'inc'), ('lineare Funktion mit $f(x) = a \\cdot x + b$ ($a > 0$, $b < 0$)', 'inc'),
      ('lineare Funktion mit $f(x) = a \\cdot x + b$ ($a < 0$, $b > 0$)', 'dec'), ('Potenzfunktion mit $f(x) = a \\cdot x^n$ ($a < 0$, $n \\in \\mathbb{N}$, $n > 0$)', 'dec'),
      ('Potenzfunktion mit $f(x) = a \\cdot x^n$ ($a > 0$, $n \\in \\mathbb{N}$, $n > 0$)', 'inc'), ('Sinusfunktion mit $f(x) = a \\cdot \\sin(b \\cdot x)$ ($a > 0$, $b > 0$)', 'none'),
      ('Cosinusfunktion mit $f(x) = a \\cdot \\cos(b \\cdot x)$ ($a > 0$, $b > 0$)', 'none'), ('Exponentialfunktion mit $f(x) = a \\cdot \\mathrm{e}^{k \\cdot x}$ ($a > 0$, $k < 0$)', 'dec'),
      ('Exponentialfunktion mit $f(x) = a \\cdot \\mathrm{e}^{k \\cdot x}$ ($a > 0$, $k > 0$)', 'inc'), ('Exponentialfunktion mit $f(x) = a \\cdot \\mathrm{e}^{k \\cdot x}$ ($a < 0$, $k < 0$)', 'inc'),
      ('Exponentialfunktion mit $f(x) = c \\cdot a^x$ ($a > 1$, $c > 0$)', 'inc'), ('Exponentialfunktion mit $f(x) = c \\cdot a^x$ ($0 < a < 1$, $c > 0$)', 'dec'),
      ('Exponentialfunktion mit $f(x) = c \\cdot a^x$ ($a > 1$, $c < 0$)', 'dec'), ('Funktion mit $f(x) = \\frac{a}{x}$ ($a > 0$)', 'dec'), ('Funktion mit $f(x) = \\frac{a}{x}$ ($a < 0$)', 'inc'),
      ('Funktion mit $f(x) = a \\cdot \\sqrt{x}$ ($a > 0$)', 'inc'), ('Funktion mit $f(x) = a \\cdot x^2 + b$ ($a < 0$, $b > 0$)', 'dec'), ('konstante Funktion mit $f(x) = c$ ($c > 0$)', 'none'),
      ('Funktion mit $f(x) = a \\cdot (x - 3)^2$ ($a > 0$)', 'none'), ('Funktion mit $f(x) = a \\cdot \\sin(x) + b \\cdot x$ ($a > 0$, $b > a$)', 'inc')]
V = []
for d, word in [('inc', 'steigend'), ('dec', 'fallend')]:
    tr = [s for s, m in FS if m == d]
    fa = [s for s, m in FS if m != d]
    V += [dict(dir=word, **x) for x in pick(tr, fa, 14)]
T.write(V)

# ---------------------------------------------------------------- 09 Elektrischer Widerstand
T = Alt(P + '09', 'formel-zusammenhaenge-lineare-funktion-erkennen', 'Elektrischer Widerstand', ['typ 1', 'funktionen', 'lineare funktion', 'formeln'], grade=9, diff=2)
T.mc2('a1', 'FA 2.1', '[[o.intro]]\n\nAus dieser Formel lassen sich verschiedene Zusammenhänge zwischen jeweils zwei Größen herleiten, wobei alle übrigen Größen konstant sind.\n\nKreuzen Sie die beiden Zusammenhänge an, die jeweils eine lineare Funktion beschreiben.',
      'Formen Sie nach der abhängigen Größe um. Eine lineare Funktion liegt vor, wenn die unabhängige Größe dabei genau in erster Potenz und nicht im Nenner vorkommt.', SOL2)
FORM = [('Der elektrische Widerstand $R$ eines zylinderförmigen Leiters mit dem Radius $r$ und der Länge $l$ kann mithilfe der Formel $R = \\frac{\\rho \\cdot l}{r^2 \\cdot \\pi}$ berechnet werden ($\\rho$ … spezifischer Widerstand).', {'R': 1, 'rho': -1, 'l': -1, 'r': 2}, {'R': 'R', 'rho': '\\rho', 'l': 'l', 'r': 'r'}),
        ('Die kinetische Energie $E$ eines Körpers mit der Masse $m$ und der Geschwindigkeit $v$ ist $E = \\frac{m \\cdot v^2}{2}$.', {'E': 1, 'm': -1, 'v': -2}, {'E': 'E', 'm': 'm', 'v': 'v'}),
        ('Das Volumen $V$ eines Drehzylinders mit dem Radius $r$ und der Höhe $h$ ist $V = r^2 \\cdot \\pi \\cdot h$.', {'V': 1, 'r': -2, 'h': -1}, {'V': 'V', 'r': 'r', 'h': 'h'}),
        ('Für die elektrische Leistung $P$ an einem Widerstand $R$ bei der Spannung $U$ gilt $P = \\frac{U^2}{R}$.', {'P': 1, 'U': -2, 'R': 1}, {'P': 'P', 'U': 'U', 'R': 'R'}),
        ('Der Druck $p$, den eine Kraft $F$ auf eine Fläche mit dem Inhalt $A$ ausübt, ist $p = \\frac{F}{A}$.', {'p': 1, 'F': -1, 'A': 1}, {'p': 'p', 'F': 'F', 'A': 'A'}),
        ('Die Gravitationskraft $F$ zwischen zwei Massen $m_1$ und $m_2$ im Abstand $r$ ist $F = G \\cdot \\frac{m_1 \\cdot m_2}{r^2}$ ($G$ … Gravitationskonstante).', {'F': 1, 'm_1': -1, 'm_2': -1, 'r': 2}, {'F': 'F', 'm_1': 'm_1', 'm_2': 'm_2', 'r': 'r'}),
        ('Der Weg $s$, den ein aus dem Stillstand gleichmäßig beschleunigter Körper mit der Beschleunigung $a$ in der Zeit $t$ zurücklegt, ist $s = \\frac{a \\cdot t^2}{2}$.', {'s': 1, 'a': -1, 't': -2}, {'s': 's', 'a': 'a', 't': 't'})]
V = []
for intro, ex, nm in FORM:
    # Formel als  prod var^ex = const ; w in Abhängigkeit von u: Exponent -ex[u]/ex[w]
    tr, fa = [], []
    keys = list(ex)
    for w in keys:
        for u in keys:
            if u == w:
                continue
            e = Fr(-ex[u], ex[w])
            rest = [nm[k] for k in keys if k not in (u, w)]
            rs = ', '.join(f'${r}$' for r in rest)
            st = f'${nm[w]}$ in Abhängigkeit von ${nm[u]}$ ({rs} konstant)'
            (tr if e == 1 else fa).append(st)
    if len(tr) >= 2 and len(fa) >= 3:
        V += [dict(intro=intro, **x) for x in pick(tr, fa, 6)]
T.write(V)

# ---------------------------------------------------------------- 10 Funktion mit Wurzel
T = Alt(P + '10', 'wurzelfunktion-parameter-aus-zwei-punkten', 'Funktion', ['typ 1', 'funktionen', 'potenzfunktion', 'wurzel', 'parameter'], grade=10, diff=2)
T.mc('a1', 'FA 3.1', 'Der Graph einer Funktion $f$ mit $f(x) = a \\cdot x^{\\frac{1}{2}} + b$ ($a, b \\in \\mathbb{R}$, $a \\neq 0$) verläuft durch die Punkte $P = ([[o.x1]] \\mid [[o.y1]])$ und $Q = ([[o.x2]] \\mid [[o.y2]])$.\n\nKreuzen Sie die zutreffenden Werte von $a$ und $b$ an.',
     'Es gilt $x^{\\frac{1}{2}} = \\sqrt{x}$. Setzen Sie beide Punkte ein und lösen Sie das entstehende Gleichungssystem.', '[[o.a1A]]')
V = []
for a, b, (s1, s2) in grid([1, 2, -1, 3, -2, Fr(1, 2)], [2, -1, 0, 3, -3, 1, 4], [(0, 1), (0, 2), (1, 2), (1, 3), (0, 3), (2, 3), (1, 4)]):
    y1, y2 = a * s1 + b, a * s2 + b
    if Fr(y1).denominator != 1 or Fr(y2).denominator != 1:
        continue
    x1, x2 = s1 * s1, s2 * s2
    ab = lambda p, q: f'$a = {fr(p)}$, $b = {fr(q)}$'
    ml = Fr(y2 - y1, x2 - x1)
    o = four(ab(a, b), [ab(b, a), ab(-a, b), ab(ml, y1 - ml * x1), ab(a, y1), ab(a, b + a)])
    if o:
        V.append(dict(x1=x1, y1=fr(y1), x2=x2, y2=fr(y2), **o))
T.write(V)

# ---------------------------------------------------------------- 11 Wachstum einer Population
T = Alt(P + '11', 'exponentialfunktion-basis-e-prozentuelles-wachstum', 'Wachstum einer Population', ['typ 1', 'exponentialfunktion', 'wachstumsrate', 'prozent'], grade=11, diff=2)
T.mc('a1', 'FA 5.3', '[[o.ctx]] mithilfe der Funktion $N$ mit $N(t) = N_0 \\cdot \\mathrm{e}^{[[o.k]] \\cdot t}$ beschrieben, wobei die Zeit $t$ in [[o.unit]] angegeben wird. Dabei bezeichnet $N_0$ den Wert zum Zeitpunkt $t = 0$.\n\nKreuzen Sie denjenigen Prozentsatz an, um den [[o.what]] pro [[o.u1]] [[o.verb]].',
     'Der Wachstumsfaktor pro Zeiteinheit ist $\\mathrm{e}^{k}$. Der Prozentsatz ergibt sich aus $(\\mathrm{e}^{k} - 1) \\cdot 100\\,\\%$.', '$\\mathrm{e}^{[[o.k]]} \\approx [[o.q]]$, also [[o.a1A]]')
V = []
CT = [('Die Größe einer Bakterienpopulation wird in Abhängigkeit von der Zeit', 'Stunden', 'Stunde', 'die Population', 'wächst'),
      ('Die Anzahl der Nutzer/innen einer App wird in Abhängigkeit von der Zeit', 'Wochen', 'Woche', 'die Nutzerzahl', 'wächst'),
      ('Die Masse eines radioaktiven Stoffes wird in Abhängigkeit von der Zeit', 'Jahren', 'Jahr', 'die Masse', 'abnimmt'),
      ('Die Konzentration eines Medikaments im Blut wird in Abhängigkeit von der Zeit', 'Stunden', 'Stunde', 'die Konzentration', 'abnimmt'),
      ('Die Anzahl der Fische in einem Teich wird in Abhängigkeit von der Zeit', 'Monaten', 'Monat', 'der Fischbestand', 'wächst')]
for (ctx, unit, u1, what, verb), kk in grid(CT, [0.1188, 0.0723, 0.2231, 0.0488, 0.1542, 0.0953, 0.0392, 0.1823, 0.0296]):
    k = kk if verb == 'wächst' else -kk
    q = math.exp(k)
    p = abs(q - 1) * 100
    wr = [kk * 100, abs(1 - math.exp(-k)) * 100, q * 100, (math.exp(kk) - 1) * 10, kk * 100 / math.log(10) if verb == 'wächst' else abs(1 - math.exp(-kk)) * 100 + 1]
    o = four(f'${pct(p)}$', [f'${pct(w)}$' for w in wr])
    if o:
        V.append(dict(ctx=ctx, k=dm(k), unit=unit, u1=u1, what=what, verb=verb, q=dm(round(q, 4), 4), **o))
T.write(V)

skip(P + '12', 'im-srdp-pool', 'srdp-fa-winkelfunktionen-verschiebung-b-bestimmen')

# ---------------------------------------------------------------- 13 Fertilität
T = Alt(P + '13', 'prozentuelle-zunahme-bis-zielwert', 'Fertilität', ['typ 1', 'prozentrechnung', 'relative änderung', 'absolute änderung'], grade=9, diff=1)
T.mc('a1', 'AN 1.1', '[[o.ctx]]\n\nKreuzen Sie an, um welchen Prozentsatz [[o.what]] [[o.verb]] müsste, um [[o.goal]] zu erreichen.',
     'Die relative Änderung ist $\\frac{\\text{neuer Wert} - \\text{alter Wert}}{\\text{alter Wert}}$.', '$\\frac{[[o.b]] - [[o.a]]}{[[o.a]]} \\approx [[o.rel]]$, also [[o.a1A]]')
V = []
CT = [('Die Gesamtfertilitätsrate in einem Land lag zuletzt bei $[[a]]$ Kindern je Frau. Das sogenannte „Bestanderhaltungsniveau“ liegt bei etwa $[[b]]$ Kindern je Frau.', 'die Gesamtfertilitätsrate', 'das Bestanderhaltungsniveau', [(1.46, 2), (1.53, 2.1), (1.41, 2.1), (1.38, 2), (1.62, 2.1)]),
      ('Die Recyclingquote einer Gemeinde liegt bei $[[a]]\\,\\%$. Als Ziel wurden $[[b]]\\,\\%$ festgelegt.', 'die Recyclingquote', 'das Ziel', [(48, 65), (52, 70), (41, 55), (58, 75), (36, 50)]),
      ('Ein Sportverein hat derzeit $[[a]]$ Mitglieder. Langfristig sollen es $[[b]]$ Mitglieder werden.', 'die Mitgliederzahl', 'dieses Ziel', [(340, 500), (465, 600), (280, 400), (725, 1000)]),
      ('Der CO$_2$-Ausstoß eines Betriebs liegt derzeit bei $[[a]]$ Tonnen pro Jahr. Bis 2030 soll er auf $[[b]]$ Tonnen pro Jahr sinken.', 'der CO$_2$-Ausstoß', 'dieses Ziel', [(820, 500), (1250, 900), (640, 400), (95, 60), (480, 350)]),
      ('Die durchschnittliche Wartezeit in einer Ambulanz beträgt $[[a]]$ Minuten. Sie soll auf $[[b]]$ Minuten verkürzt werden.', 'die Wartezeit', 'dieses Ziel', [(84, 60), (75, 45), (52, 40), (96, 70)])]
for ctx, what, goal, pairs in CT:
    for a, b in pairs:
        rel = (b - a) / a * 100
        verb = 'steigen' if b > a else 'sinken'
        wr = [abs(b - a) * 100 if abs(b - a) < 1 else abs(b - a), abs(b - a) / b * 100, b / a * 100, a / b * 100]
        o = four(f'${pct(abs(rel), 2)}$', [f'${pct(w, 2)}$' for w in wr])
        if o:
            V.append(dict(ctx=ctx.replace('[[a]]', dm(a)).replace('[[b]]', dm(b)), what=what, verb=verb, goal=goal, a=dm(a), b=dm(b), rel=dm(round((b - a) / a, 4), 4), **o))
T.write(V)

# ---------------------------------------------------------------- 14 Änderungsraten einer Polynomfunktion
T = Alt(P + '14', 'polynomfunktion-differenzen-und-differenzialquotienten-aussagen', 'Änderungsraten einer Polynomfunktion', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'polynomfunktion'], grade=11, diff=2)
T.mc2('a1', 'AN 1.3', 'Gegeben ist die Polynomfunktion $f$ mit $f(x) = [[o.f]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Der Differenzenquotient in $\\lbrack a; b \\rbrack$ ist $\\frac{f(b) - f(a)}{b - a}$, der Differenzialquotient an der Stelle $x$ ist $f\'(x)$.', SOL2)
V = []
for cs in [(1, -6, 9, 1), (-1, 3, 9, -2), (1, 0, -12, 4), (-1, 0, 12, 0), (1, -3, 0, 2), (2, -3, -12, 1), (-1, 6, -9, 3), (1, 3, -9, 0), (-2, 3, 12, -5), (1, 0, -3, 1)]:
    f = lambda x: sum(c * x ** (3 - i) for i, c in enumerate(cs))
    d = lambda x: 3 * cs[0] * x * x + 2 * cs[1] * x + cs[2]
    pts = list(range(-3, 6))
    st = []
    for _ in range(40):
        p, q = sorted(R.sample(pts, 2))
        dq = Fr(f(q) - f(p), q - p)
        kind = R.randint(0, 5)
        if kind == 0:
            st.append((f'Der Differenzialquotient an der Stelle $x = {q}$ ist größer als der Differenzialquotient an der Stelle $x = {p}$.', d(q) > d(p)))
        elif kind == 1 and d(p) != 0:
            w = R.choice(['negativ', 'positiv'])
            st.append((f'Der Differenzialquotient an der Stelle $x = {p}$ ist {w}.', (d(p) < 0) == (w == 'negativ')))
        elif kind == 2:
            v = R.choice([dq, dq, dq + 1, -dq if dq else 2, Fr(f(q) - f(p))])
            st.append((f'Der Differenzenquotient im Intervall $\\lbrack {p}; {q} \\rbrack$ ist ${fr(v)}$.', v == dq))
        elif kind == 3 and dq != 0:
            w = R.choice(['negativ', 'positiv'])
            st.append((f'Der Differenzenquotient im Intervall $\\lbrack {p}; {q} \\rbrack$ ist {w}.', (dq < 0) == (w == 'negativ')))
        elif kind == 4:
            st.append((f'Die mittlere Änderungsrate im Intervall $\\lbrack {p}; {q} \\rbrack$ ist größer als die momentane Änderungsrate an der Stelle $x = {p}$.', dq > d(p)))
        elif kind == 5:
            disc = 4 * cs[1] ** 2 - 12 * cs[0] * cs[2]
            st.append(('Die mittlere Änderungsrate ist in keinem Intervall gleich $0$.', disc <= 0))
    st = list(dict.fromkeys(st))
    tr = list(dict.fromkeys(s for s, t in st if t))
    fa = list(dict.fromkeys(s for s, t in st if not t))
    if len(tr) >= 2 and len(fa) >= 3:
        V += [dict(f=poly(list(cs)), **x) for x in pick(tr, fa, 3)]
T.write(V)

skip(P + '15', 'im-srdp-pool', 'srdp-an-ableitungs-und-stammfunktion-aussagen')

# ---------------------------------------------------------------- 16 Eigenschaften der zweiten Ableitung
T = Alt(P + '16', 'zweite-ableitung-vorzeichen-im-intervall-funktionsterme', 'Eigenschaften der zweiten Ableitung', ['typ 1', 'zweite ableitung', 'krümmung', 'ableitung'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', 'Gegeben sind fünf reelle Funktionen.\n\nKreuzen Sie die beiden Funktionen an, für die $f\'\'(x) [[o.rel]] 0$ für alle $x$ im Intervall $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$ gilt.',
      'Bilden Sie jeweils die zweite Ableitung und prüfen Sie ihr Vorzeichen im ganzen Intervall – auch an den Randstellen.', SOL2)
FN = [('x^2', lambda x: 2), ('-x^2 + 4', lambda x: -2), ('\\mathrm{e}^x', math.exp), ('-\\mathrm{e}^x', lambda x: -math.exp(x)), ('\\mathrm{e}^{-x}', lambda x: math.exp(-x)),
      ('x^4 + 1', lambda x: 12 * x * x), ('-x^4', lambda x: -12 * x * x), ('x^3', lambda x: 6 * x), ('x^3 + 3 \\cdot x^2', lambda x: 6 * x + 6), ('-x^3 + 6 \\cdot x^2', lambda x: -6 * x + 12),
      ('\\cos(x)', lambda x: -math.cos(x)), ('-\\cos(x)', math.cos), ('\\sin(x)', lambda x: -math.sin(x)), ('2^x', lambda x: math.log(2) ** 2 * 2 ** x), ('3 \\cdot x - 1', lambda x: 0),
      ('(x + 3)^3', lambda x: 6 * (x + 3)), ('(x - 3)^3', lambda x: 6 * (x - 3)), ('\\frac{1}{x + 3}', lambda x: 2 / (x + 3) ** 3), ('\\frac{1}{x - 4}', lambda x: 2 / (x - 4) ** 3)]
V = []
for (lo, hi), rel in grid([(-1, 1), (0, 2), (-2, 0), (1, 3), (-2, -1)], ['>', '<']):
    xs = [lo + (hi - lo) * i / 200 for i in range(201)]
    tr, fa = [], []
    for s, d2 in FN:
        ok = all((d2(x) > 1e-12) if rel == '>' else (d2(x) < -1e-12) for x in xs)
        (tr if ok else fa).append(f'$f(x) = {s}$')
    V += [dict(rel=rel, lo=lo, hi=hi, **x) for x in pick(tr, fa, 4)]
T.write(V)

skip(P + '17', 'im-srdp-pool', 'srdp-an-flaeche-ungerade-funktion')

# ---------------------------------------------------------------- 18 Tachograph
T = Alt(P + '18', 'geschwindigkeit-integral-und-terme-deuten', 'Tachograph', ['typ 1', 'integral', 'deutung', 'geschwindigkeit', 'weg'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Mithilfe eines Tachographen wird die Geschwindigkeit eines Fahrzeugs in Abhängigkeit von der Zeit aufgezeichnet. Es sei $v(t)$ die Geschwindigkeit zum Zeitpunkt $t$, wobei $t$ in Stunden (h) und $v(t)$ in Kilometern pro Stunde (km/h) angegeben wird. Das Fahrzeug startet zum Zeitpunkt $t = 0$.\n\nKreuzen Sie die zutreffende Deutung der Gleichung $[[o.eq]]$ an.',
     'Das Integral der Geschwindigkeit über ein Zeitintervall liefert den in diesem Intervall zurückgelegten Weg; durch die Intervalllänge dividiert ergibt sich die mittlere Geschwindigkeit.', '[[o.a1A]]')
V = []
for (a, b), s, kind in grid([(0, 0.5), (0, 1.5), (1, 2), (0.5, 1), (2, 3.5), (1, 1.25), (0, 2), (3, 4)], [40, 25, 60, 90, 15, 120], ['int', 'mean', 'diff', 'val']):
    A, B = dm(a), dm(b)
    I = f'\\lbrack {A}\\,\\text{{h}}; {B}\\,\\text{{h}} \\rbrack'
    texts = {'int': f'Das Fahrzeug legt im Zeitintervall ${I}$ eine Strecke von ${s}\\,\\text{{km}}$ zurück.',
             'mean': f'Die mittlere Geschwindigkeit des Fahrzeugs im Zeitintervall ${I}$ beträgt ${s}\\,\\text{{km/h}}$.',
             'diff': f'Die Geschwindigkeit des Fahrzeugs nimmt im Zeitintervall ${I}$ um ${s}\\,\\text{{km/h}}$ zu.',
             'val': f'Zum Zeitpunkt $t = {B}$ beträgt die Geschwindigkeit des Fahrzeugs ${s}\\,\\text{{km/h}}$.',
             'x1': f'Das Fahrzeug fährt im Zeitintervall ${I}$ mit der konstanten Geschwindigkeit ${s}\\,\\text{{km/h}}$.',
             'x2': f'Das Fahrzeug legt in jeder Stunde des Zeitintervalls ${I}$ eine Strecke von ${s}\\,\\text{{km}}$ zurück.'}
    eqs = {'int': f'\\int_{{{A}}}^{{{B}}} v(t)\\,\\mathrm{{d}}t = {s}', 'mean': f'\\frac{{1}}{{{dm(b - a)}}} \\cdot \\int_{{{A}}}^{{{B}}} v(t)\\,\\mathrm{{d}}t = {s}',
           'diff': f'v({B}) - v({A}) = {s}', 'val': f'v({B}) = {s}'}
    if (kind == 'mean' and b - a == 1) or s / (b - a) > 130:
        continue
    if b - a < 2:
        texts.pop('x2')
    o = four(texts[kind], [texts[k] for k in texts if k != kind and not (kind == 'int' and k in ('mean', 'x2') and b - a == 1)])
    V.append(dict(eq=eqs[kind], **o))
T.write(V)

# ---------------------------------------------------------------- 19 Mittlere Fehlstundenanzahl
T = Alt(P + '19', 'gewichtetes-arithmetisches-mittel-aus-gruppenmitteln', 'Mittlere Fehlstundenanzahl', ['typ 1', 'statistik', 'arithmetisches mittel', 'gewichtetes mittel'], grade=9, diff=2)
T.mc('a1', 'WS 1.3', '[[o.ctx]]\n\n[[o.tab]]\n\nKreuzen Sie den Wert des arithmetischen Mittels [[o.what]] aller [[o.who]] an.',
     'Die Gruppen sind verschieden groß: Multiplizieren Sie jedes Gruppenmittel mit der Gruppengröße, addieren Sie und dividieren Sie durch die Gesamtzahl.', '$\\bar{x}_{\\text{ges}} = \\frac{[[o.num]]}{[[o.N]]} \\approx [[o.res]]$, also [[o.a1A]]')
CT = [('In einer Schule gibt es mehrere Sportklassen. Die nachstehende Tabelle gibt die Anzahl der Schüler/innen pro Klasse und das jeweilige arithmetische Mittel der im ersten Semester versäumten Unterrichtsstunden an.', 'Klasse', 'S', 'Anzahl der Schüler/innen', 'mittlere versäumte Stunden', 'der versäumten Unterrichtsstunden', 'Schüler/innen dieser Klassen', (40, 75), (14, 24)),
      ('Ein Test wurde in mehreren Gruppen geschrieben. Die nachstehende Tabelle gibt die Anzahl der Teilnehmer/innen pro Gruppe und die jeweils mittlere Punktezahl an.', 'Gruppe', 'G', 'Anzahl der Teilnehmer/innen', 'mittlere Punktezahl', 'der Punktezahl', 'Teilnehmer/innen', (30, 48), (8, 30)),
      ('Ein Unternehmen hat mehrere Filialen. Die nachstehende Tabelle gibt die Anzahl der Beschäftigten pro Filiale und die jeweils mittlere Anzahl an Überstunden im Vorjahr an.', 'Filiale', 'F', 'Anzahl der Beschäftigten', 'mittlere Überstunden', 'der Überstunden', 'Beschäftigten', (20, 90), (5, 40))]
V = []
for ctx, lab, pre, hn, hm, what, who, (mlo, mhi), (nlo, nhi) in CT:
    for k in [3, 4, 4, 5, 3, 4, 5, 3, 4, 5, 4]:
        ns = [R.randint(nlo, nhi) for _ in range(k)]
        ms = [round(R.uniform(mlo, mhi), 1) for _ in range(k)]
        if max(ns) - min(ns) < 6:
            ns[0] = nlo; ns[-1] = nhi
        N = sum(ns)
        num = sum(n * m for n, m in zip(ns, ms))
        res = num / N
        un = sum(ms) / k
        if abs(res - un) < 0.3:
            continue
        tab = f'| {lab} | {hn} | {hm} |\n|---|---|---|\n' + '\n'.join(f'| {pre}{i + 1} | ${n}$ | ${dm(m)}$ |' for i, (n, m) in enumerate(zip(ns, ms)))
        r = lambda x: f'$\\bar{{x}}_{{\\text{{ges}}}} \\approx {dm(round(x, 1), 1)}$'
        o = four(r(res), [r(un), r(sum(ms) / N * k), r(num / (N + k)), r(res + (res - un)), r(sorted(ms)[k // 2])])
        if o:
            V.append(dict(ctx=ctx, tab=tab, what=what, who=who, num=dm(round(num, 1)), N=N, res=dm(round(res, 2), 2), **o))
T.write(V)

# ---------------------------------------------------------------- 20 Münzwurf
T = Alt(P + '20', 'grundraum-und-ereignisse-als-mengen-angeben', 'Münzwurf', ['typ 1', 'wahrscheinlichkeit', 'grundraum', 'ereignis'], grade=10, diff=1)
T.mc('a1', 'WS 2.1', '[[o.exp]]\n\nKreuzen Sie die Menge an, die [[o.ask]] angibt.',
     'Notieren Sie systematisch alle möglichen Ausgänge, z. B. mithilfe eines Baumdiagramms. Die Reihenfolge der Ergebnisse spielt eine Rolle.', '[[o.a1A]]')
V = []
EXP = [('Eine Münze, die auf einer Seite eine Zahl ($Z$) und auf der anderen Seite ein Wappen ($W$) zeigt, wird zweimal geworfen. Ein Ausgang wird als Paar notiert, z. B. $(W, Z)$ für „zuerst Wappen, dann Zahl“.', ['W', 'Z']),
       ('Ein Glücksrad mit einem roten ($R$) und einem blauen ($B$) Sektor wird zweimal gedreht. Ein Ausgang wird als Paar notiert, z. B. $(R, B)$ für „zuerst rot, dann blau“.', ['R', 'B']),
       ('Ein Glücksrad mit einem roten ($R$), einem blauen ($B$) und einem grünen ($G$) Sektor wird zweimal gedreht. Ein Ausgang wird als Paar notiert, z. B. $(R, B)$ für „zuerst rot, dann blau“.', ['R', 'B', 'G'])]
st = lambda S: '$\\{' + ', '.join(f'({a}, {b})' for a, b in S) + '\\}$'
for ex, sy in EXP:
    om = [(a, b) for a in sy for b in sy]
    x, y = sy[0], sy[1]
    evs = [('alle möglichen Ausgänge dieses Zufallsversuchs', om),
           (f'das Ereignis „genau einmal ${x}$“', [o for o in om if o.count(x) == 1]),
           (f'das Ereignis „mindestens einmal ${y}$“', [o for o in om if y in o]),
           ('das Ereignis „beide Ergebnisse sind gleich“', [o for o in om if o[0] == o[1]]),
           (f'das Ereignis „das zweite Ergebnis ist ${x}$“', [o for o in om if o[1] == x]),
           (f'das Ereignis „höchstens einmal ${x}$“', [o for o in om if o.count(x) <= 1])]
    for ask, S in evs:
        alts = [om, [o for o in om if o.count(x) == 1], [o for o in om if y in o], [o for o in om if o[0] == o[1]], [o for o in om if o[1] == x], [o for o in om if o.count(x) <= 1],
                sorted(set(tuple(sorted(o)) for o in om)), [o for o in om if o.count(x) == 1][:1], [o for o in om if o[0] != o[1]], [o for o in om if x in o]]
        for _ in range(2):
            o = four(st(S), [st(a) for a in alts if set(a) != set(S)])
            if o:
                V.append(dict(exp=ex, ask=ask, **o))
T.write(V)

# ---------------------------------------------------------------- 21 Online-Glücksspiel
T = Alt(P + '21', 'wahrscheinlichkeit-aus-relativer-haeufigkeit-schaetzen', 'Online-Glücksspiel', ['typ 1', 'wahrscheinlichkeit', 'relative häufigkeit', 'schätzen'], grade=10, diff=1)
T.mc('a1', 'WS 2.2', '[[o.ctx]]\n\nKreuzen Sie den zutreffenden Schätzwert für die Wahrscheinlichkeit an, dass [[o.ask]].',
     'Als Schätzwert für eine Wahrscheinlichkeit dient die relative Häufigkeit: Anzahl der Erfolge durch Anzahl der Versuche.', '$\\frac{[[o.k]]}{[[o.n]]} \\approx [[o.p]]$, also [[o.a1A]]')
V = []
CT = [('Ein Mann spielt regelmäßig dasselbe Online-Glücksspiel mit konstanter Gewinnwahrscheinlichkeit. Von $[[n]]$ Spielen gewinnt er $[[k]]$.', 'er das nächste Spiel gewinnt'),
      ('Eine Basketballspielerin hat in der laufenden Saison von $[[n]]$ Freiwürfen $[[k]]$ getroffen.', 'sie den nächsten Freiwurf trifft'),
      ('Bei einer Qualitätskontrolle wurden von $[[n]]$ geprüften Bauteilen $[[k]]$ als fehlerhaft erkannt.', 'ein zufällig ausgewähltes Bauteil aus derselben Produktion fehlerhaft ist'),
      ('Ein Busunternehmen hat $[[n]]$ Fahrten ausgewertet. Bei $[[k]]$ Fahrten kam der Bus verspätet an.', 'der Bus bei der nächsten Fahrt verspätet ankommt')]
for (ctx, ask), (n, k) in grid(CT, [(768, 162), (450, 37), (1250, 213), (640, 488), (380, 57), (925, 148), (560, 409), (2400, 312)]):
    p = k / n * 100
    wr = [n / k, k / 10, (n - k) / n * 100, k / (n + k) * 100, n / 100, k / 1000]
    o = four(f'${pct(p)}$', [f'${pct(w)}$' for w in wr if w < 100])
    if o:
        V.append(dict(ctx=ctx.replace('[[n]]', str(n)).replace('[[k]]', str(k)), ask=ask, n=n, k=k, p=dm(round(k / n, 3), 3), **o))
T.write(V)

# ---------------------------------------------------------------- 22 Weiche und harte Eier
T = Alt(P + '22', 'wahrscheinlichkeit-nach-unbekannter-entnahme', 'Weiche und harte Eier', ['typ 1', 'wahrscheinlichkeit', 'laplace', 'ziehen ohne zurücklegen'], grade=10, diff=3)
T.mc('a1', 'WS 2.3', 'Beim Frühstücksbuffet eines Hotels befinden sich in einem Körbchen $[[o.N]]$ äußerlich nicht unterscheidbare Eier, davon [[o.hh]] und [[o.ww]].\n\n[[o.first]]\n\nKreuzen Sie die Wahrscheinlichkeit an, dass der nächste Gast bei zufälliger Wahl eines Eies ein hartes Ei entnimmt.',
     '[[o.hint]]', '[[o.a1A]]')
V = []
for N, h, m, kind in grid([10, 12, 8, 15, 20, 9], [1, 2, 3], [1, 2, 3], ['unk', 'unk', 'soft', 'hard']):
    if h >= N - m or (kind == 'hard' and m >= h) or (kind == 'soft' and m > N - h):
        continue
    w = N - h
    hh = 'ein hart gekochtes Ei' if h == 1 else f'${h}$ hart gekochte'
    ww = f'${w}$ weich gekochte'
    gst = 'Eine Dame entnimmt' if m == 1 else f'Vor dem nächsten Gast entnehmen ${m}$ andere Gäste nacheinander'
    if kind == 'unk':
        first = f'{gst} aus dem noch vollen Körbchen je ein zufällig ausgewähltes Ei, ohne dass jemand erfährt, welche Sorte diese Eier waren.' if m > 1 else 'Eine Dame entnimmt aus dem noch vollen Körbchen ein zufällig ausgewähltes Ei, ohne dass jemand erfährt, welche Sorte es war.'
        ok = Fr(h, N)
        hint = 'Da über die bereits entnommenen Eier nichts bekannt ist, hat jedes Ei – auch das nächste entnommene – dieselbe Chance, hart zu sein.'
    elif kind == 'soft':
        first = 'Eine Dame entnimmt aus dem noch vollen Körbchen ein zufällig ausgewähltes Ei, das sich als weich gekocht herausstellt.' if m == 1 else f'Vor dem nächsten Gast entnehmen ${m}$ andere Gäste je ein zufällig ausgewähltes Ei; alle diese Eier stellen sich als weich gekocht heraus.'
        ok = Fr(h, N - m)
        hint = 'Die bereits entnommenen Eier sind bekannt: Zählen Sie, wie viele Eier und wie viele harte Eier noch im Körbchen sind.'
    else:
        first = 'Eine Dame entnimmt aus dem noch vollen Körbchen ein zufällig ausgewähltes Ei, das sich als hart gekocht herausstellt.' if m == 1 else f'Vor dem nächsten Gast entnehmen ${m}$ andere Gäste je ein zufällig ausgewähltes Ei; alle diese Eier stellen sich als hart gekocht heraus.'
        ok = Fr(h - m, N - m)
        hint = 'Die bereits entnommenen Eier sind bekannt: Zählen Sie, wie viele Eier und wie viele harte Eier noch im Körbchen sind.'
    cands = [Fr(h, N), Fr(h, N - m), Fr(h - m, N - m) if h > m else Fr(h, N + m), Fr(h, N) * Fr(w, N - 1), Fr(w, N) * Fr(h, N - 1), Fr(1, N - m), Fr(h + 1, N)]
    o = four(f'${fr(ok)}$', [f'${fr(c)}$' for c in cands if 0 < c < 1])
    if o:
        V.append(dict(N=N, hh=hh, ww=ww, first=first, hint=hint, **o))
T.write(V)

# ---------------------------------------------------------------- 23 Zufallsexperiment
T = Alt(P + '23', 'binomialverteilung-erwartungswert-folgerungen', 'Zufallsexperiment', ['typ 1', 'binomialverteilung', 'erwartungswert', 'aussagen'], grade=12, diff=2)
T.mc2('a1', 'WS 3.3', 'Bei einem Zufallsexperiment, das $[[o.n]]$-mal wiederholt wird, gibt es die Ausgänge „günstig“ und „ungünstig“. Die Zufallsvariable $X$ beschreibt, wie oft dabei das Ergebnis „günstig“ eingetreten ist. $X$ ist binomialverteilt mit dem Erwartungswert $[[o.mu]]$.\n\nKreuzen Sie die beiden Aussagen an, die sich aus diesen Informationen ableiten lassen.',
      'Aus $E(X) = n \\cdot p$ lässt sich $p$ bestimmen. Der Erwartungswert ist ein Mittelwert auf lange Sicht, kein sicheres Ergebnis.', SOL2)
V = []
for n, mu in [(25, 10), (20, 5), (40, 10), (50, 30), (30, 12), (60, 15), (25, 5), (40, 28), (80, 20), (50, 10)]:
    p = Fr(mu, n)
    var = n * p * (1 - p)
    k = R.choice([2, 3])
    tr = [f'Die Wahrscheinlichkeit, dass ein einzelnes Experiment „günstig“ ausgeht, ist ${dm(float(p * 100))}\\,\\%$.',
          f'Wenn man das Zufallsexperiment ${k * n}$-mal durchführt, dann ist der Erwartungswert für die Anzahl der „günstigen“ Ergebnisse ${k * mu}$.',
          f'Die Varianz von $X$ beträgt ${dm(float(var))}$.',
          f'Die Wahrscheinlichkeit, dass ein einzelnes Experiment „ungünstig“ ausgeht, ist ${dm(float((1 - p) * 100))}\\,\\%$.',
          f'$P(X > {mu - 2}) > P(X > {mu})$']
    fa = [f'$P(X = {n}) = {mu}$', f'Wenn man das Zufallsexperiment ${n}$-mal durchführt, werden mit Sicherheit genau ${mu}$ Ergebnisse „günstig“ sein.',
          f'$P(X > {mu}) > P(X > {mu - 2})$', f'Die Wahrscheinlichkeit, dass ein einzelnes Experiment „günstig“ ausgeht, ist ${mu}\\,\\%$.' if mu != float(p * 100) else f'Die Wahrscheinlichkeit, dass ein einzelnes Experiment „günstig“ ausgeht, ist ${dm(float((1 - p) * 100))}\\,\\%$.',
          f'Wenn man das Zufallsexperiment ${k * n}$-mal durchführt, dann ist der Erwartungswert für die Anzahl der „günstigen“ Ergebnisse ${mu}$.',
          f'Die Varianz von $X$ beträgt ${dm(float(n * p))}$.', f'$P(X = {mu}) = {dm(float(p))}$']
    if p == Fr(1, 2):
        continue
    V += [dict(n=n, mu=mu, **x) for x in pick(tr, fa, 3)]
T.write(V)

# ---------------------------------------------------------------- 24 Blutgruppe
T = Alt(P + '24', 'normalapproximation-stichprobenumfang-aus-mu-oder-sigma', 'Blutgruppe', ['typ 1', 'binomialverteilung', 'normalverteilung', 'erwartungswert', 'standardabweichung'], grade=12, diff=2)
T.mc('a1', 'WS 3.4', '[[o.ctx]] Für eine Untersuchung werden $n$ Personen zufällig ausgewählt. Die Zufallsvariable $X$ beschreibt die Anzahl der Personen [[o.wth]]. Die Verteilung von $X$ wird durch eine Normalverteilung approximiert, deren Dichtefunktion [[o.info]].\n\nKreuzen Sie den zutreffenden Stichprobenumfang $n$ an.',
     'Für die approximierende Normalverteilung gilt $\\mu = n \\cdot p$ und $\\sigma = \\sqrt{n \\cdot p \\cdot (1 - p)}$.', '[[o.calc]], also [[o.a1A]]')
V = []
CT = [('In Europa beträgt die Wahrscheinlichkeit, mit Blutgruppe B geboren zu werden, ca. $[[p]]$.', 'mit Blutgruppe B', 0.14),
      ('Der Anteil der Linkshänder/innen in der Bevölkerung beträgt ca. $[[p]]$.', 'mit Linkshändigkeit', 0.1),
      ('Die Wahrscheinlichkeit, dass eine Person eine bestimmte Allergie hat, beträgt ca. $[[p]]$.', 'mit dieser Allergie', 0.2),
      ('Der Anteil der Personen mit Blutgruppe 0 beträgt in einem Land ca. $[[p]]$.', 'mit Blutgruppe 0', 0.36),
      ('Die Wahrscheinlichkeit, dass ein zufällig ausgewählter Mann eine Rot-Grün-Sehschwäche hat, beträgt ca. $[[p]]$.', 'mit Rot-Grün-Sehschwäche', 0.08)]
for (ctx, wth, p), n, kind in grid(CT, [400, 250, 500, 800, 1000, 625, 1200], ['mu', 'mu', 'sig']):
    mu = n * p
    sg = math.sqrt(n * p * (1 - p))
    if kind == 'mu':
        info = f'ihr Maximum an der Stelle $x = {dm(round(mu, 1))}$ annimmt'
        calc = f'$n = \\frac{{\\mu}}{{p}} = \\frac{{{dm(round(mu, 1))}}}{{{dm(p)}}}$'
        wr = [mu * p, mu / (1 - p), mu * 10, mu / p / 2, mu + n * 0.1 if n < 500 else n * 2]
    else:
        info = f'ihr Maximum an der Stelle $x = \\mu$ annimmt und deren Wendestellen von $\\mu$ jeweils den Abstand $\\sigma \\approx {dm(round(sg, 2), 2)}$ haben'
        calc = f'$n = \\frac{{\\sigma^2}}{{p \\cdot (1 - p)}} \\approx \\frac{{{dm(round(sg * sg, 2))}}}{{{dm(round(p * (1 - p), 4))}}}$'
        wr = [sg / p, sg * sg / p, sg / (p * (1 - p)), n * (1 - p) if n * (1 - p) < n - 5 else n / 2, n * 2]
    o = four(f'$n \\approx {round(n)}$', [f'$n \\approx {round(w)}$' for w in wr if round(w) != n])
    if o:
        V.append(dict(ctx=ctx.replace('[[p]]', dm(p)), wth=wth, info=info, calc=calc, **o))
T.write(V)
