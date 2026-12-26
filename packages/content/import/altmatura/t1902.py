"""Altmatura AHS, 1. Nebentermin 2019 (September 2019) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt.
Aufgaben, die im SRDP-Pool nur als BHS-Teil-A-Aufgabe vorliegen, werden für AHS übernommen."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(19021)
P = 'ahs-2019-PT2-1-'
num = lambda x: dm(int(x) if Fr(x).denominator == 1 else round(float(x), 4))
fr = lambda q: frac(Fr(q).limit_denominator(1000))
cv = lambda v: f'\\begin{{pmatrix}} {v[0]} \\\\ {v[1]} \\end{{pmatrix}}'
pt = lambda p: f'({p[0]} \\mid {p[1]})'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


skip(P + '01', 'dublette', 'am-ahs1-zahlenmengen-teilmengen-aussagen')
skip(P + '02', 'im-srdp-pool', 'srdp-ag-lineares-gleichungssystem-parameter-aus-loesung')

# ---------------------------------------------------------------- 03 Darstellung im Koordinatensystem
T = Alt(P + '03', 'punkt-plus-vielfaches-vektor-parameter-bestimmen', 'Darstellung im Koordinatensystem', ['typ 1', 'vektoren', 'parameter', 'punkte'], grade=10, diff=1)
T.mc('a1', 'AG 3.3', 'Gegeben sind die Punkte $A = [[o.A]]$ und $B = [[o.B]]$ sowie der Vektor $\\vec{v} = [[o.v]]$.\n\nKreuzen Sie den Wert des Parameters $t$ an, für den die Gleichung $B = A + t \\cdot \\vec{v}$ erfüllt ist.',
     'Berechnen Sie $\\overrightarrow{AB} = B - A$ und vergleichen Sie mit $\\vec{v}$.', '$B - A = [[o.AB]] = [[o.tv]] \\cdot \\vec{v}$, also [[o.a1A]]')
V = []
for A, v, t in grid([(1, 2), (-2, 1), (3, -1), (0, 4), (-1, -3)], [(2, 1), (-1, 3), (4, -2), (2, 2), (-3, -1), (1, -2)], [Fr(2), Fr(-1), Fr(1, 2), Fr(3), Fr(-2), Fr(3, 2)]):
    ab = (t * v[0], t * v[1])
    if any(Fr(x).denominator != 1 for x in ab):
        continue
    B = (A[0] + int(ab[0]), A[1] + int(ab[1]))
    pool = [x for x in [1 / t, -t, t + 1, 2 * t, -1 / t, t - 1] if x != t]
    w = R.sample(list(dict.fromkeys(pool)), 3)
    V.append(dict(A=pt(A), B=pt(B), v=cv(v), AB=cv((int(ab[0]), int(ab[1]))), tv=fr(t), a1A=f'$t = {fr(t)}$', a1B=f'$t = {fr(w[0])}$', a1C=f'$t = {fr(w[1])}$', a1D=f'$t = {fr(w[2])}$'))
T.write(V)

# ---------------------------------------------------------------- 04 Gleichung einer Geraden aufstellen
T = Alt(P + '04', 'gerade-normal-auf-verbindungsgerade-gleichung', 'Gleichung einer Geraden aufstellen', ['typ 1', 'vektoren', 'normalvektorform', 'gerade'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Die Punkte $A = [[o.A]]$, $M = [[o.M]]$ und $N = [[o.N]]$ sind gegeben. Eine Gerade $g$ verläuft durch den Punkt $A$ und steht normal auf die Verbindungsgerade durch die Punkte $M$ und $N$.\n\nKreuzen Sie eine Gleichung der Geraden $g$ an.',
     'Der Vektor $\\overrightarrow{MN}$ ist ein Normalvektor von $g$. Setzen Sie $A$ in $n_1 \\cdot x + n_2 \\cdot y = c$ ein.', '$\\overrightarrow{MN} = [[o.n]]$, also [[o.a1A]]')
V = []
def lin(a, b, c):
    g = math.gcd(math.gcd(abs(a), abs(b)), abs(c)) or 1
    a, b, c = a // g, b // g, c // g
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    ta = 'x' if a == 1 else f'{a} \\cdot x'
    tb = ('+ ' if b > 0 else '- ') + ('y' if abs(b) == 1 else f'{abs(b)} \\cdot y')
    return f'$g\\colon {ta} {tb} = {c}$'
for A, M, N in grid([(7, 6), (2, -1), (-3, 4), (5, 0), (1, 3)], [(-1, 7), (0, 2), (3, -2), (-2, -1)], [(8, 1), (4, 5), (6, 4), (1, -4), (2, 6)]):
    n = (N[0] - M[0], N[1] - M[1])
    if 0 in n:
        continue
    c = n[0] * A[0] + n[1] * A[1]
    o = [lin(n[0], n[1], c), lin(-n[1], n[0], -n[1] * A[0] + n[0] * A[1]), lin(n[0], n[1], n[0] * M[0] + n[1] * M[1]), lin(n[1], n[0], n[1] * A[0] + n[0] * A[1])]
    if len(set(o)) < 4:
        continue
    V.append(dict(A=pt(A), M=pt(M), N=pt(N), n=cv(n), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

# ---------------------------------------------------------------- 05 Drehkegel
T = Alt(P + '05', 'drehkegel-radius-hoehe-winkel-berechnen', 'Drehkegel', ['typ 1', 'trigonometrie', 'kegel', 'rechtwinkeliges-dreieck'], grade=10, diff=2)
T.mc('a1', 'AG 4.1', 'Gegeben ist ein Drehkegel mit [[o.giv]]. Der Winkel zwischen der Kegelachse und der Erzeugenden (Mantellinie) beträgt $[[o.w]]^\\circ$.\n\nKreuzen Sie [[o.ask]] an (auf zwei Dezimalstellen gerundet).',
     'Höhe, Radius und Mantellinie bilden ein rechtwinkeliges Dreieck; der Winkel $[[o.w]]^\\circ$ liegt an der Spitze, die Höhe ist seine Ankathete.', '[[o.calc]], also [[o.a1A]]')
V = []
for x, w, kind in grid([6, 8, 5, 4.5, 10, 7], [32, 25, 40, 20, 35, 28], range(3)):
    r = math.radians(w)
    if kind == 0:
        giv, ask, val, calc = f'einer Höhe von ${dm(x)}$ cm', 'den Radius $r$ der Grundfläche', x * math.tan(r), f'$r = {dm(x)} \\cdot \\tan({w}^\\circ)$'
        wr = [x * math.sin(r), x / math.tan(r), x * math.cos(r)]
    elif kind == 1:
        giv, ask, val, calc = f'einer Höhe von ${dm(x)}$ cm', 'die Länge $s$ der Mantellinie', x / math.cos(r), f'$s = \\frac{{{dm(x)}}}{{\\cos({w}^\\circ)}}$'
        wr = [x / math.sin(r), x * math.cos(r), x * math.tan(r)]
    else:
        giv, ask, val, calc = f'einem Grundkreisradius von ${dm(x)}$ cm', 'die Höhe $h$', x / math.tan(r), f'$h = \\frac{{{dm(x)}}}{{\\tan({w}^\\circ)}}$'
        wr = [x * math.tan(r), x / math.sin(r), x * math.cos(r)]
    vals = [round(v, 2) for v in [val] + wr]
    if len(set(vals)) < 4:
        continue
    V.append(dict(giv=giv, w=w, ask=ask, calc=calc, **{f'a1{L}': f'${dm(vals[i], 2)}$ cm' for i, L in enumerate('ABCD')}))
T.write(V)

skip(P + '06', 'dublette', 'am-ahs1-sinus-cosinus-einheitskreis-winkel')
skip(P + '07', 'im-srdp-pool', 'srdp-fa-bedingung-folgerung-luecken')

# ---------------------------------------------------------------- 08 Schwingung einer Saite
T = Alt(P + '08', 'formel-mehrere-variablen-aenderungsfaktor-saite', 'Schwingung einer Saite', ['typ 1', 'formel', 'proportionalität', 'veränderung'], grade=10, diff=3)
T.mc('a1', 'FA 1.8', 'Die Frequenz $f$ der Grundschwingung einer Saite kann mithilfe der Formel\n\n$f = \\frac{1}{2 \\cdot l} \\cdot \\sqrt{\\frac{F}{\\varrho \\cdot A}}$\n\nberechnet werden ($l$ … Länge der Saite, $A$ … Querschnittsfläche, $\\varrho$ … Dichte des Materials, $F$ … Spannkraft).\n\n[[o.q]]',
     'Lesen Sie ab, mit welcher Hochzahl die Größe in der Formel vorkommt: $f \\sim l^{-1}$, $f \\sim \\sqrt{F}$, $f \\sim \\frac{1}{\\sqrt{A}}$, $f \\sim \\frac{1}{\\sqrt{\\varrho}}$.', '[[o.a1A]]')
EX = {'l': (Fr(-1), 'die Länge $l$'), 'F': (Fr(1, 2), 'die Spannkraft $F$'), 'A': (Fr(-1, 2), 'die Querschnittsfläche $A$'), '\\varrho': (Fr(-1, 2), 'die Dichte $\\varrho$')}
WORD = {Fr(2): 'verdoppelt', Fr(1, 2): 'halbiert', Fr(4): 'vervierfacht', Fr(1, 4): 'auf ein Viertel verkleinert', Fr(3): 'verdreifacht', Fr(1, 3): 'auf ein Drittel verkleinert', Fr(9): 'verneunfacht', Fr(1, 9): 'auf ein Neuntel verkleinert', Fr(16): 'versechzehnfacht', Fr(1, 16): 'auf ein Sechzehntel verkleinert'}
FWORD = {Fr(2): 'doppelt so hohen', Fr(1, 2): 'halb so hohen', Fr(3): 'dreimal so hohen', Fr(4): 'viermal so hohen'}
V = []
for x, (e, nm) in EX.items():
    for k in [Fr(2), Fr(1, 2), Fr(3), Fr(4)]:
        fac = k ** int(1 / e) if (1 / e).denominator == 1 else None
        if fac is None or fac not in WORD:
            continue
        q = f'Kreuzen Sie an, wie {nm} zu ändern ist, damit die Saite mit einer {FWORD[k]} Frequenz schwingt, wenn die anderen Größen konstant bleiben.'
        cand = [fac, 1 / fac, fac ** 2 if fac ** 2 in WORD else 1 / fac ** 2, k if k != fac and k != 1 / fac else (fac ** 2 if fac ** 2 in WORD else 1 / (fac * fac))]
        cand = list(dict.fromkeys(c for c in cand if c in WORD))
        rest = [c for c in WORD if c not in cand]
        while len(cand) < 4:
            cand.append(rest.pop(R.randrange(len(rest))))
        o = [f'{nm[0].upper() + nm[1:]} muss {WORD[c]} werden.' for c in cand]
        for perm in itertools.permutations(o[1:], 3):
            V.append(dict(q=q, a1A=o[0], a1B=perm[0], a1C=perm[1], a1D=perm[2]))
            break
    for m in [Fr(4), Fr(9), Fr(1, 4), Fr(16)]:
        res = m ** e.numerator
        if e.denominator == 2:
            rt = Fr(int(math.isqrt(res.numerator)), int(math.isqrt(res.denominator)))
            if rt * rt != res:
                continue
            res = rt
        if res not in WORD:
            continue
        q = f'Kreuzen Sie an, wie sich die Frequenz $f$ ändert, wenn {nm} {WORD[m]} wird und die anderen Größen konstant bleiben.'
        cand = list(dict.fromkeys(c for c in [res, 1 / res, m, 1 / m, res * res, 1 / (res * res)] if c in WORD))[:4]
        rest = [c for c in WORD if c not in cand]
        while len(cand) < 4:
            cand.append(rest.pop(R.randrange(len(rest))))
        o = [f'Die Frequenz wird {WORD[c]}.' for c in cand]
        V.append(dict(q=q, a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)

skip(P + '09', 'im-srdp-pool', 'srdp-fa-kerzenhoehe-vorzeichen')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-parabeln-normalparabel-zuordnen')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-besondere-eigenschaft-faktor')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-periodenlaenge-parameter-c-bestimmen')
skip(P + '13', 'im-srdp-pool', 'srdp-an-differenzenquotient-punkt-q')
skip(P + '14', 'im-srdp-pool', 'srdp-an-aussagen-polynomfunktion-stammfunktion')

# ---------------------------------------------------------------- 15 Geschwindigkeit und Beschleunigung (SRDP nur BHS-A)
T = Alt(P + '15', 'beschleunigung-geschwindigkeit-funktionen-zuordnen', 'Geschwindigkeit und Beschleunigung', ['typ 1', 'stammfunktion', 'beschleunigung', 'geschwindigkeit'], grade=12, diff=2)
T.match('a1', 'AN 3.1', 'Gegeben sind vier Beschleunigungsfunktionen und sechs Geschwindigkeitsfunktionen in Abhängigkeit von der Zeit $t$. Es gilt jeweils $v\' = a$.\n\nOrdnen Sie den vier Beschleunigungsfunktionen jeweils die zugehörige Geschwindigkeitsfunktion (aus A bis F) zu.',
        'Die Geschwindigkeitsfunktion ist eine Stammfunktion der Beschleunigungsfunktion: Leiten Sie die Geschwindigkeitsfunktionen ab.', '[[o.sol]]')
V = []
for c1, c2, c3 in grid([1, 3, 5, 2], [4, 2, 6, 1], [3, 0, 2, 5]):
    PR = [('a(t) = 0', f'v(t) = {c1}'), ('a(t) = 2', f'v(t) = {poly([2, c2], "t")}'), ('a(t) = -1', f'v(t) = {poly([-1, c3 + 4], "t")}'), ('a(t) = t', f'v(t) = {poly([0.5, 0, c1], "t")}'),
          ('a(t) = -2 \\cdot t', f'v(t) = {poly([-1, 0, c2 + 3], "t")}'), ('a(t) = 3 \\cdot t^2', f'v(t) = {poly([1, 0, 0, c3], "t")}'), ('a(t) = 4', f'v(t) = {poly([4, c1], "t")}')]
    for combo in R.sample(list(itertools.permutations(range(7), 6)), 2):
        d = dict(sol='; '.join(f'${PR[i][0]}$ → ${PR[i][1]}$' for i in combo[:4]))
        for n_, i in enumerate(combo[:4], 1):
            d[f'a1l{n_}'], d[f'a1r{n_}'] = f'${PR[i][0]}$', f'${PR[i][1]}$'
        d['a1r5'], d['a1r6'] = f'${PR[combo[4]][1]}$', f'${PR[combo[5]][1]}$'
        V.append(d)
T.write(V)

# ---------------------------------------------------------------- 16 Eigenschaften einer Polynomfunktion dritten Grades
T = Alt(P + '16', 'polynom-dritten-grades-hoch-tiefpunkt-folgerungen', 'Eigenschaften einer Polynomfunktion dritten Grades', ['typ 1', 'polynomfunktion', 'extremstellen', 'wendestelle'], grade=11, diff=3)
T.mc2('a1', 'AN 3.3', 'Gegeben ist eine Polynomfunktion $f$ dritten Grades. An den beiden Stellen $[[o.a]]$ und $[[o.b]]$ mit $[[o.a]] < [[o.b]]$ gelten folgende Bedingungen:\n\n- $f\'([[o.a]]) = 0$ und $f\'\'([[o.a]]) [[o.s1]] 0$\n- $f\'([[o.b]]) = 0$ und $f\'\'([[o.b]]) [[o.s2]] 0$\n\nKreuzen Sie die beiden Aussagen an, die für die Funktion $f$ auf jeden Fall zutreffen.',
      'Bestimmen Sie die Art der Extremstellen. Eine Polynomfunktion dritten Grades hat höchstens zwei Extremstellen und genau eine Wendestelle, die zwischen ihnen liegt.', '[[o.a1R1]] und [[o.a1R2]]')
V = []
for (a, b), hm in grid([('x_1', 'x_2'), ('p', 'q'), ('u', 'v'), ('a', 'b')], [True, False]):
    if hm:  # Hochpunkt bei a, Tiefpunkt bei b
        tr = [f'$f({a}) > f({b})$', f'Im Intervall $\\lbrack {a}; {b} \\rbrack$ gibt es eine Stelle $x_3$ mit $f\'\'(x_3) = 0$.', f'Für alle $x \\in ({a}; {b})$ gilt: $f\'(x) < 0$.', 'Der Koeffizient von $x^3$ ist positiv.', f'Für $x > {b}$ ist $f$ streng monoton steigend.']
        fa = [f'Es gibt eine weitere Stelle $x_3$ mit $f\'(x_3) = 0$.', f'Im Intervall $\\lbrack {a}; {b} \\rbrack$ gibt es eine Stelle $x_3$ mit $f(x_3) > f({a})$.', f'Im Intervall $\\lbrack {a}; {b} \\rbrack$ gibt es eine Stelle $x_3$ mit $f\'(x_3) > 0$.',
              f'$f({a}) < f({b})$', f'Für $x < {a}$ ist $f$ streng monoton fallend.', 'Der Koeffizient von $x^3$ ist negativ.']
        s1, s2 = '<', '>'
    else:
        tr = [f'$f({a}) < f({b})$', f'Im Intervall $\\lbrack {a}; {b} \\rbrack$ gibt es eine Stelle $x_3$ mit $f\'\'(x_3) = 0$.', f'Für alle $x \\in ({a}; {b})$ gilt: $f\'(x) > 0$.', 'Der Koeffizient von $x^3$ ist negativ.', f'Für $x > {b}$ ist $f$ streng monoton fallend.']
        fa = [f'Es gibt eine weitere Stelle $x_3$ mit $f\'(x_3) = 0$.', f'Im Intervall $\\lbrack {a}; {b} \\rbrack$ gibt es eine Stelle $x_3$ mit $f(x_3) < f({a})$.', f'Im Intervall $\\lbrack {a}; {b} \\rbrack$ gibt es eine Stelle $x_3$ mit $f\'(x_3) < 0$.',
              f'$f({a}) > f({b})$', f'Für $x < {a}$ ist $f$ streng monoton steigend.', 'Der Koeffizient von $x^3$ ist positiv.']
        s1, s2 = '>', '<'
    for d in pick(tr, fa, 4):
        V.append(dict(a=a, b=b, s1=s1, s2=s2, **d))
T.write(V)

# ---------------------------------------------------------------- 17 Bestimmen eines Koeffizienten
T = Alt(P + '17', 'integral-wert-koeffizient-bestimmen', 'Bestimmen eines Koeffizienten', ['typ 1', 'integral', 'parameter', 'stammfunktion'], grade=12, diff=2)
T.mc('a1', 'AN 4.2', 'Gegeben ist die Funktion $f\\colon \\mathbb{R} \\to \\mathbb{R}$ mit $f(x) = a \\cdot [[o.xn]] [[o.cs]]$ mit $a \\in \\mathbb{R}$.\n\nKreuzen Sie den Wert von $a$ an, für den $\\int_0^{[[o.b]]} f(x) \\,\\mathrm{d}x = [[o.I]]$ gilt.',
     'Eine Stammfunktion ist $F(x) = \\frac{a}{[[o.n1]]} \\cdot x^{[[o.n1]]} + ([[o.c]]) \\cdot x$.', '$\\frac{a}{[[o.n1]]} \\cdot [[o.b]]^{[[o.n1]]} + ([[o.c]]) \\cdot [[o.b]] = [[o.I]]$, also [[o.a1A]]')
V = []
for n, c, b, I in grid([2, 1, 3], [2, 1, 3, -1], [1, 2, 3], [1, 4, 0, 6, -2]):
    a = Fr(I - c * b) * (n + 1) / Fr(b) ** (n + 1)
    w = [Fr(I - c * b) / Fr(b) ** (n + 1), Fr(I - c) * (n + 1) / Fr(b) ** (n + 1), Fr(I - c * b) * (n + 1) / Fr(b) ** n]
    vals = [a] + w
    if len(set(vals)) < 4 or a == 0 or a.denominator > 9:
        continue
    V.append(dict(n=n, n1=n + 1, c=c, b=b, I=I, xn='x' if n == 1 else f'x^{n}', cs=f'+ {c}' if c > 0 else f'- {-c}', **{f'a1{L}': f'$a = {fr(vals[i])}$' for i, L in enumerate('ABCD')}))
T.write(V)

# ---------------------------------------------------------------- 18 Wurfhöhe eines Körpers
T = Alt(P + '18', 'senkrechter-wurf-hoehe-aus-geschwindigkeit-integral', 'Wurfhöhe eines Körpers', ['typ 1', 'integral', 'geschwindigkeit', 'weg'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Ein Körper wird aus einer Höhe von $[[o.h0]]$ m über dem Erdboden senkrecht nach oben geworfen. Seine Geschwindigkeit nach $t$ Sekunden wird modellhaft durch $v(t) = [[o.v0]] - 10 \\cdot t$ beschrieben ($v(t)$ in m/s, $t$ in s).\n\n'
     'Kreuzen Sie die Höhe über dem Erdboden an, in der sich der Körper nach $[[o.t]]$ s befindet.', 'Die Höhenänderung ist $\\int_0^{[[o.t]]} v(t) \\,\\mathrm{d}t$; dazu kommt die Abwurfhöhe.', '$[[o.h0]] + [[o.v0]] \\cdot [[o.t]] - 5 \\cdot [[o.t]]^2 = [[o.H]]$, also [[o.a1A]]')
V = []
for h0, v0, t in grid([1, 2, 1.5, 0.5, 3], [15, 20, 12, 18, 25], [2, 1, 3, 1.5]):
    H = h0 + v0 * t - 5 * t * t
    if H <= 0:
        continue
    vals = [H, H - h0, h0 + v0 * t, h0 + v0 * t - 10 * t * t]
    vals = [round(v, 3) for v in vals]
    if len(set(vals)) < 4 or vals[3] == vals[0]:
        continue
    V.append(dict(h0=dm(h0), v0=v0, t=dm(t), H=num(round(H, 3)), **{f'a1{L}': f'${num(vals[i])}$ m' for i, L in enumerate('ABCD')}))
T.write(V)

# ---------------------------------------------------------------- 19 PKW-Dichte
T = Alt(P + '19', 'histogramm-flaechen-absolute-haeufigkeit-ablesen', 'PKW-Dichte', ['typ 1', 'histogramm', 'häufigkeit', 'klassen'], grade=10, diff=2)
T.mc('a1', 'WS 1.1', 'In $[[o.N]]$ Ländern wurde [[o.what]] erhoben. Daraus wurde ein Histogramm erstellt, bei dem die absoluten Häufigkeiten der Länder als Flächeninhalte von Rechtecken dargestellt sind. Die Rechtecke haben folgende Breiten und Höhen:\n\n[[o.tab]]\n\n'
     'Kreuzen Sie an, in wie vielen Ländern der Wert zwischen $[[o.lo]]$ und $[[o.hi]]$ liegt.', 'Anzahl der Länder in einer Klasse = Breite · Höhe des Rechtecks.', '[[o.calc]], also [[o.a1A]]')
V = []
for what, _ in grid(['die Anzahl der PKWs pro 1 000 Einwohner/innen', 'die Anzahl der Ärztinnen und Ärzte pro 100 000 Einwohner/innen', 'die Anzahl der Fahrräder pro 1 000 Einwohner/innen'], range(30)):
    bounds = [200, 300, 400, 500, 700, 800] if R.random() < 0.5 else [100, 300, 400, 500, 600, 900]
    k = len(bounds) - 1
    cnts = []
    hts = []
    for j in range(k):
        wdt = (bounds[j + 1] - bounds[j]) // 100
        h = R.choice([1, 2, 3, 4, 5]) if wdt == 1 else R.choice([1, 2, 3])
        hts.append(h); cnts.append(h * wdt)
    i, j = sorted(R.sample(range(k), 2))
    if j - i > 1:
        j = i + 1
    lo, hi = bounds[i], bounds[j + 1]
    val = sum(cnts[i:j + 1])
    w = [sum(hts[i:j + 1]), cnts[i], sum(cnts) - val]
    vals = [val] + w
    if len(set(vals)) < 4:
        continue
    tab = '| Klasse | ' + ' | '.join(f'${bounds[m]}$ bis ${bounds[m + 1]}$' for m in range(k)) + ' |\n|' + '---|' * (k + 1) + '\n| Breite (in 100) | ' + ' | '.join(f'${(bounds[m + 1] - bounds[m]) // 100}$' for m in range(k)) + ' |\n| Höhe (Länder pro 100) | ' + ' | '.join(f'${h}$' for h in hts) + ' |'
    calc = ' + '.join(f'{(bounds[m + 1] - bounds[m]) // 100} \\cdot {hts[m]}' for m in range(i, j + 1))
    V.append(dict(N=sum(cnts), what=what, tab=tab, lo=lo, hi=hi, calc=f'${calc} = {val}$', **{f'a1{L}': f'${vals[m]}$' for m, L in enumerate('ABCD')}))
T.write(V)

skip(P + '20', 'im-srdp-pool', 'srdp-ws-datenliste-verschiebung-kennzahlen')
skip(P + '21', 'im-srdp-pool', 'srdp-ws-ziehen-von-kugeln')

# ---------------------------------------------------------------- 22 Spielkarten
T = Alt(P + '22', 'aufdecken-bis-erste-dame-erwartungswert', 'Spielkarten', ['typ 1', 'erwartungswert', 'zufallsvariable', 'ohne-zurücklegen'], grade=11, diff=3)
T.mc('a1', 'WS 3.1', '[[o.n]] Spielkarten ([[o.K]] Könige und [[o.D]]) werden gemischt und verdeckt auf einen Tisch gelegt. [[o.who]] dreht die Karten nacheinander einzeln um, bis die erste Dame aufgedeckt ist.\n\n'
     'Die Zufallsvariable $X$ gibt die Anzahl der aufgedeckten Spielkarten an. Kreuzen Sie den Erwartungswert von $X$ an.', 'Bestimmen Sie die Wahrscheinlichkeiten $P(X = k)$ mit einem Baumdiagramm (ohne Zurücklegen) und berechnen Sie $E(X) = \\sum k \\cdot P(X = k)$.', '[[o.dist]], also [[o.a1A]]')
V = []
for (K, D), who in grid([(3, 2), (2, 2), (4, 2), (3, 1), (4, 1), (2, 3), (5, 2), (3, 3), (4, 3), (2, 1), (5, 3)], ['Laura', 'Timo', 'Aylin']):
    ps = []
    for k in range(1, K + 2):
        p = Fr(1)
        for m in range(k - 1):
            p *= Fr(K - m, K + D - m)
        p *= Fr(D, K + D - (k - 1))
        ps.append(p)
    E = sum((k + 1) * p for k, p in enumerate(ps))
    vals = [E, Fr(K + D, D), Fr(K + 1, 2), Fr(K, D + 1)]
    if len(set(vals)) < 4:
        continue
    dist = '; '.join(f'$P(X = {k + 1}) = {fr(p)}$' for k, p in enumerate(ps))
    V.append(dict(n={3: 'Drei', 4: 'Vier', 5: 'Fünf', 6: 'Sechs', 7: 'Sieben', 8: 'Acht'}[K + D], K={2: 'zwei', 3: 'drei', 4: 'vier', 5: 'fünf'}[K], D={1: 'eine Dame', 2: 'zwei Damen', 3: 'drei Damen'}[D], who=who, dist=dist,
                  **{f'a1{L}': f'$E(X) = {fr(vals[i])}$' for i, L in enumerate('ABCD')}))
T.write(V, minv=20)

# ---------------------------------------------------------------- 23 im SRDP-Pool
skip(P + '23', 'im-srdp-pool', 'srdp-ws-pasch-unter-erwartungswert')

# ---------------------------------------------------------------- 24 Sonntagsfrage
T = Alt(P + '24', 'konfidenzintervall-tatsaechlicher-anteil-enthalten', 'Sonntagsfrage', ['typ 1', 'konfidenzintervall', 'wahlumfrage'], grade=12, diff=3)
T.mc('a1', 'WS 4.1', 'Bei einer Umfrage gaben $[[o.k]]$ von $[[o.n]]$ befragten Personen an, Partei [[o.par]] zu wählen. Bei der darauffolgenden Wahl lag der tatsächliche Stimmenanteil von Partei [[o.par]] bei $[[o.pt]]$ %.\n\n'
     'Kreuzen Sie das um den Stichprobenanteil symmetrische 95-%-Konfidenzintervall (Grenzen auf drei Dezimalstellen gerundet) und die zutreffende Schlussfolgerung an.', '$h \\pm 1{,}96 \\cdot \\sqrt{\\frac{h \\cdot (1 - h)}{n}}$; vergleichen Sie danach mit dem tatsächlichen Anteil.', '$h = [[o.h]]$, also [[o.a1A]]')
V = []
for n, hp, d, par in grid([1000, 800, 500, 1200, 600], [23.4, 31, 18.5, 42, 27.2], [6.1, -3.5, 1.2, 2.0, -0.8, 4.4], ['A', 'B']):
    k = round(n * hp / 100); h = k / n
    se = math.sqrt(h * (1 - h) / n)
    lo, hi = h - 1.96 * se, h + 1.96 * se
    lo9, hi9 = h - 1.645 * se, h + 1.645 * se
    pt_ = round(hp + d, 1) / 100
    inside = lo <= pt_ <= hi
    if abs(pt_ - lo) < 0.002 or abs(pt_ - hi) < 0.002 or (lo9 <= pt_ <= hi9) != inside and R.random() < 0.0:
        continue
    iv = lambda a, b: f'$\\lbrack {dm(round(a, 3), 3)}; {dm(round(b, 3), 3)} \\rbrack$'
    yes = lambda b: 'der tatsächliche Anteil liegt in diesem Intervall.' if b else 'der tatsächliche Anteil liegt nicht in diesem Intervall.'
    o = [f'{iv(lo, hi)}; {yes(inside)}', f'{iv(lo, hi)}; {yes(not inside)}', f'{iv(lo9, hi9)}; {yes(lo9 <= pt_ <= hi9)}' if (lo9 <= pt_ <= hi9) != inside or True else '', f'{iv(h - 1.96 * se / 2, h + 1.96 * se / 2)}; {yes(not inside)}']
    if len(set(o)) < 4:
        continue
    V.append(dict(n=eu(n, 0), k=k, par=par, pt=dm(round(hp + d, 1)), h=dm(round(h, 4)), a1A=o[0], a1B=o[1], a1C=o[2], a1D=o[3]))
T.write(V)
