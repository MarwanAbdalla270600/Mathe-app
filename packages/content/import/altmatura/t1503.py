"""Altmatura AHS, 2. Nebentermin 2015 (Jänner 2016) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, poly

seed(15031)
P = 'ahs-2015-PT3-1-'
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


def lin(a, b, c, name='h'):
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    s = '' if a == 0 else ('x' if a == 1 else f'{a} \\cdot x')
    if b:
        bt = 'y' if abs(b) == 1 else f'{abs(b)} \\cdot y'
        s = (s + (' + ' if b > 0 else ' - ') + bt) if s else ('-' if b < 0 else '') + bt
    return f'${name}\\colon {s} = {c}$'


skip(P + '01', 'dublette', 'am-ahs1-zahlenmengen-teilmengen-aussagen')
skip(P + '02', 'dublette', 'am-ahs1-quadratische-gleichung-parameter-c-loesungsanzahl')
skip(P + '03', 'im-srdp-pool', 'srdp-ag-gleichungssystem-unendlich-viele-loesungen-b-und-c')
skip(P + '04', 'dublette', 'am-ahs1-normalvektor-fehlende-koordinate')

# ---------------------------------------------------------------- 05 Gleichung einer Geraden
T = Alt(P + '05', 'normale-gerade-durch-punkt-aus-zwei-geradenpunkten', 'Gleichung einer Geraden', ['typ 1', 'vektoren', 'geradengleichung', 'normal', 'normalvektor'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Die Gerade $g$ verläuft durch die Punkte $P = ([[o.p0]] \\mid [[o.p1]])$ und $Q = ([[o.q0]] \\mid [[o.q1]])$. Gegeben ist außerdem der Punkt $A = ([[o.a0]] \\mid [[o.a1]])$.\n\nKreuzen Sie eine Gleichung der Geraden $h$ an, die durch $A$ verläuft und [[o.rel]] zu $g$ ist.',
     'Der Vektor $\\overrightarrow{PQ}$ ist ein Richtungsvektor von $g$. [[o.hint]]', '$\\overrightarrow{PQ} = [[o.pq]]$, also [[o.a1A]]')
V = []
for Pp, d, A, rel in grid([(0, 2), (1, -1), (-2, 3), (2, 0), (-1, -4)], [(3, 1), (1, 2), (2, -1), (4, 3), (1, -3), (2, 5)], [(1, 5), (3, -2), (-2, 1), (4, 4), (0, -3)], ['normal', 'normal', 'parallel']):
    Q = (Pp[0] + d[0], Pp[1] + d[1])
    if A in (Pp, Q):
        continue
    if rel == 'normal':
        n = d
        hint = 'Da $h$ normal zu $g$ ist, ist $\\overrightarrow{PQ}$ ein Normalvektor von $h$.'
        wr = [lin(d[1], -d[0], d[1] * A[0] - d[0] * A[1]), lin(d[0], d[1], d[0] * Pp[0] + d[1] * Pp[1]), lin(d[0], -d[1], d[0] * A[0] - d[1] * A[1]), lin(d[1], d[0], d[1] * A[0] + d[0] * A[1])]
    else:
        n = (d[1], -d[0])
        hint = 'Da $h$ parallel zu $g$ ist, ist ein Normalvektor von $\\overrightarrow{PQ}$ auch ein Normalvektor von $h$.'
        wr = [lin(d[0], d[1], d[0] * A[0] + d[1] * A[1]), lin(d[1], -d[0], d[1] * Pp[0] - d[0] * Pp[1]), lin(d[1], d[0], d[1] * A[0] + d[0] * A[1]), lin(-d[1], -d[0], -d[1] * A[0] - d[0] * A[1])]
    ok = lin(n[0], n[1], n[0] * A[0] + n[1] * A[1])
    o = four(ok, [w for w in wr])
    if o:
        V.append(dict(p0=Pp[0], p1=Pp[1], q0=Q[0], q1=Q[1], a0=A[0], a1=A[1], rel=rel, hint=hint, pq=f'\\begin{{pmatrix}} {d[0]} \\\\ {d[1]} \\end{{pmatrix}}', **o))
T.write(V)

skip(P + '06', 'dublette', 'am-ahs1-neigung-hoehenunterschied-laenge-winkel-formel')

# ---------------------------------------------------------------- 07 Asymptotisches Verhalten
T = Alt(P + '07', 'funktionen-mit-waagrechter-asymptote-erkennen', 'Asymptotisches Verhalten', ['typ 1', 'funktionen', 'asymptote', 'funktionstypen'], grade=10, diff=2)
T.mc2('a1', 'FA 1.5', 'Gegeben sind fünf Funktionen $f\\colon D \\to \\mathbb{R}$ mit größtmöglicher Definitionsmenge $D \\subseteq \\mathbb{R}$.\n\nKreuzen Sie die beiden Funktionen an, deren Graph eine waagrechte Asymptote besitzt.',
      'Eine waagrechte Asymptote liegt vor, wenn sich die Funktionswerte für $x \\to \\infty$ oder $x \\to -\\infty$ einem festen Wert annähern.', SOL2)
TR = ['$f(x) = \\frac{2}{x}$', '$f(x) = 2^x$', '$f(x) = \\left(\\frac{1}{2}\\right)^x$', '$f(x) = \\frac{1}{x^2}$', '$f(x) = 3 - \\mathrm{e}^{-x}$', '$f(x) = \\mathrm{e}^{x} + 1$', '$f(x) = -\\frac{5}{x} + 2$', '$f(x) = 4 \\cdot 0{,}8^x$']
FA = ['$f(x) = x^2$', '$f(x) = \\sqrt{x}$', '$f(x) = x^3$', '$f(x) = 2 \\cdot x$', '$f(x) = \\sin(x)$', '$f(x) = \\ln(x)$', '$f(x) = x^2 - 4$', '$f(x) = -3 \\cdot x + 1$', '$f(x) = \\cos(x) + 2$', '$f(x) = x^4 + x$']
V = pick(TR, FA, 30)
T.write(V)

skip(P + '08', 'im-srdp-pool', 'srdp-fa-parameter-lineare-funktion')
skip(P + '09', 'dublette', 'am-ahs1-indirekte-proportionalitaet-formel')

# ---------------------------------------------------------------- 10 Eigenschaften von Polynomfunktionen
T = Alt(P + '10', 'polynomfunktionen-grad-3-und-4-existenzaussagen', 'Eigenschaften von Polynomfunktionen 3. Grades', ['typ 1', 'polynomfunktion', 'nullstellen', 'extremstellen', 'wendestellen'], grade=11, diff=2)
T.mc2('a1', 'FA 4.3', 'Eine Polynomfunktion [[o.n]]. Grades hat allgemein die Form $f(x) = [[o.form]]$ mit $[[o.coef]] \\in \\mathbb{R}$ und $a \\neq 0$.\n\nKreuzen Sie die beiden Aussagen an, die für Polynomfunktionen [[o.n]]. Grades zutreffen.',
      'Überlegen Sie mithilfe von Beispielen (z. B. $f(x) = x^[[o.n]]$) und der Grade von $f\'$ und $f\'\'$, welche Anzahlen von Null-, Extrem- und Wendestellen möglich sind.', SOL2)
G3 = ([('Es gibt Polynomfunktionen 3. Grades, die keine lokale Extremstelle haben.', True), ('Es gibt Polynomfunktionen 3. Grades, die genau zwei verschiedene reelle Nullstellen haben.', True),
       ('Jede Polynomfunktion 3. Grades hat mindestens eine Nullstelle.', True), ('Jede Polynomfunktion 3. Grades hat genau eine Wendestelle.', True), ('Es gibt Polynomfunktionen 3. Grades, die zwei lokale Extremstellen haben.', True),
       ('Es gibt Polynomfunktionen 3. Grades, die keine Nullstelle haben.', False), ('Es gibt Polynomfunktionen 3. Grades, die mehr als eine Wendestelle haben.', False), ('Es gibt Polynomfunktionen 3. Grades, die keine Wendestelle haben.', False),
       ('Es gibt Polynomfunktionen 3. Grades, die genau eine lokale Extremstelle haben.', False), ('Jede Polynomfunktion 3. Grades hat zwei lokale Extremstellen.', False), ('Es gibt Polynomfunktionen 3. Grades, die vier Nullstellen haben.', False)])
G4 = ([('Es gibt Polynomfunktionen 4. Grades, die keine Nullstelle haben.', True), ('Es gibt Polynomfunktionen 4. Grades, die genau eine lokale Extremstelle haben.', True), ('Es gibt Polynomfunktionen 4. Grades, die keine Wendestelle haben.', True),
       ('Jede Polynomfunktion 4. Grades hat mindestens eine lokale Extremstelle.', True), ('Es gibt Polynomfunktionen 4. Grades, die drei lokale Extremstellen haben.', True),
       ('Es gibt Polynomfunktionen 4. Grades, die genau zwei lokale Extremstellen haben.', False), ('Es gibt Polynomfunktionen 4. Grades, die genau eine Wendestelle haben.', False), ('Jede Polynomfunktion 4. Grades hat zwei Wendestellen.', False),
       ('Jede Polynomfunktion 4. Grades hat mindestens eine Nullstelle.', False), ('Es gibt Polynomfunktionen 4. Grades, die fünf Nullstellen haben.', False), ('Es gibt Polynomfunktionen 4. Grades, die drei Wendestellen haben.', False)])
V = []
for n, G, form, coef in [(3, G3, 'a \\cdot x^3 + b \\cdot x^2 + c \\cdot x + d', 'a, b, c, d'), (4, G4, 'a \\cdot x^4 + b \\cdot x^3 + c \\cdot x^2 + d \\cdot x + e', 'a, b, c, d, e')]:
    tr = [s for s, t in G if t]; fa = [s for s, t in G if not t]
    V += [dict(n=n, form=form, coef=coef, **x) for x in pick(tr, fa, 15)]
T.write(V)

skip(P + '11', 'im-srdp-pool', 'srdp-fa-eigenschaften-exponentialfunktion')
skip(P + '12', 'im-srdp-pool', 'srdp-fa-parameter-einer-sinusfunktion-vergleich-f-g')
skip(P + '13', 'im-srdp-pool', 'srdp-an-mittlere-geschwindigkeit-graph')

# ---------------------------------------------------------------- 14 Reelle Funktion
T = Alt(P + '14', 'ableitung-einer-polynomfunktion-auswaehlen', 'Reelle Funktion', ['typ 1', 'ableitung', 'polynomfunktion', 'ableitungsregeln'], grade=11, diff=1)
T.mc('a1', 'AN 2.1', 'Eine reelle Funktion $f$ ist durch die Funktionsgleichung $f(x) = [[o.f]]$ gegeben.\n\nKreuzen Sie die Funktionsgleichung der Ableitungsfunktion $f\'$ an.',
     'Leiten Sie gliedweise ab: $(a \\cdot x^n)\' = a \\cdot n \\cdot x^{n - 1}$; additive Konstanten fallen weg.', '[[o.a1A]]')
V = []
for _ in range(60):
    deg = R.choice([3, 3, 4])
    cs = [R.choice([2, 3, 4, 5, -2, -3, 1, -1])] + [R.choice([-6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 7]) for _ in range(deg)]
    if cs[-1] == 0:
        cs[-1] = R.choice([-3, 2, 5])
    n = len(cs) - 1
    d = [c * (n - i) for i, c in enumerate(cs[:-1])]
    w1 = d[:-1] + [d[-1] + cs[-1]]  # Konstante nicht weggelassen
    w1 = [c * (n - i) for i, c in enumerate(cs[:-1])] + [cs[-1]]
    w2 = cs[:-1]  # nur Exponent erniedrigt
    w3 = [c * (n - i - 1) for i, c in enumerate(cs[:-1])]  # mit neuem Exponenten multipliziert
    w4 = [c * (n - i) for i, c in enumerate(cs[:-2])] + [0]
    o = four(f"$f'(x) = {poly(d)}$", [f"$f'(x) = {poly(w)}$" for w in (w1, w2, w3, w4) if any(w) and w != d])
    if o:
        V.append(dict(f=poly(cs), d=poly(d), **o))
    if len(V) >= 30:
        break
T.write(V)

# ---------------------------------------------------------------- 15 Eigenschaften der Ableitungsfunktion
T = Alt(P + '15', 'polynom-dritten-grades-eigenschaften-der-ableitungsfunktion', 'Eigenschaften der Ableitungsfunktion einer Polynomfunktion 3. Grades', ['typ 1', 'ableitung', 'polynomfunktion', 'monotonie', 'extremstellen'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', 'Gegeben ist die Polynomfunktion $f$ dritten Grades mit $f(x) = [[o.f]]$.\n\nKreuzen Sie die beiden Aussagen an, die auf die Ableitungsfunktion $f\'$ zutreffen.',
      'Die Nullstellen von $f\'$ sind die Extremstellen von $f$; $f\'$ ist eine quadratische Funktion, deren Extremstelle die Wendestelle von $f$ ist.', SOL2)
V = []
for (p, q), k, dd in grid([(0, 2), (-1, 1), (1, 3), (-2, 0), (-3, 1), (-1, 3), (2, 4), (-2, 2)], [1, -1], [0, 1, -2], n=48):
    cs = [k, int(-1.5 * (p + q) * k), 3 * p * q * k, dd]
    f1 = lambda x: 3 * k * (x - p) * (x - q)
    w = (p + q) // 2
    st = []
    for _ in range(12):
        a = R.randint(-3, 3)
        b = a + R.choice([1, 2])
        xs = [a + (b - a) * i / 40 for i in range(1, 40)]
        kind = R.randint(0, 4)
        if kind == 0:
            sg = R.choice(['negativ', 'positiv'])
            st.append((f"Die Funktionswerte der Funktion $f'$ sind im Intervall $({a}; {b})$ {sg}.", all((f1(x) < 0) if sg == 'negativ' else (f1(x) > 0) for x in xs)))
        elif kind == 1:
            m = R.choice(['steigend', 'fallend'])
            # f'' = 6k(x - w)
            st.append((f"Die Funktion $f'$ ist im Intervall $({a}; {b})$ streng monoton {m}.", all((k * (x - w) > 0) if m == 'steigend' else (k * (x - w) < 0) for x in xs)))
        elif kind == 2:
            st.append((f"Die Funktion $f'$ hat an der Stelle $x = {R.choice([w, p, q])}$ eine Wendestelle.", False))
        elif kind == 3:
            xm = R.choice([w, w, p, q])
            m = R.choice(['Maximum', 'Minimum'])
            st.append((f"Die Funktion $f'$ hat an der Stelle $x = {xm}$ ein lokales {m}.", xm == w and ((m == 'Maximum') == (k < 0))))
        else:
            xn = R.choice([p, q, w, w + 1 if w + 1 not in (p, q) else w - 3])
            st.append((f"Die Funktion $f'$ hat an der Stelle $x = {xn}$ eine Nullstelle.", xn in (p, q)))
    st = list(dict.fromkeys(st))
    tr = [s for s, t in st if t]; fa = [s for s, t in st if not t]
    if len(tr) >= 2 and len(fa) >= 3:
        V += [dict(f=poly(cs), **x) for x in pick(tr, fa, 1)]
T.write(V)

# ---------------------------------------------------------------- 16 Lokale Extremstellen
T = Alt(P + '16', 'lokale-extremstellen-aus-wertetabelle-mit-ableitungen', 'Lokale Extremstellen', ['typ 1', 'extremstellen', 'ableitung', 'tabelle'], grade=11, diff=2)
T.mc('a1', 'AN 3.3', 'In der nachstehenden Tabelle sind Funktionswerte einer Polynomfunktion $f$ dritten Grades sowie ihrer Ableitungsfunktionen $f\'$ und $f\'\'$ angegeben.\n\n[[o.tab]]\n\nKreuzen Sie an, an welchen Stellen des Intervalls $([[o.lo]]; [[o.hi]])$ die Funktion $f$ jedenfalls lokale Extremstellen besitzt.',
     'An einer lokalen Extremstelle gilt $f\'(x) = 0$; ist zusätzlich $f\'\'(x) \\neq 0$, liegt sicher eine Extremstelle vor.', '[[o.a1A]]')
V = []
for (p, q), k, dd, x0 in grid([(1, 3), (2, 4), (1, 2), (2, 3), (1, 4), (3, 5), (0, 2), (2, 6)], [1, -1, 2], [-2, 0, 3, 1], [0, 1]):
    if (p + q) % 2 and k % 2:
        k *= 2
    xs = list(range(x0, x0 + 5))
    f = lambda x: k * x ** 3 - Fr(3, 2) * (p + q) * k * x ** 2 + 3 * p * q * k * x + dd
    f1 = lambda x: 3 * k * (x - p) * (x - q)
    f2 = lambda x: 6 * k * x - 3 * (p + q) * k
    lo, hi = xs[0], xs[-1]
    ext = [x for x in xs[1:-1] if f1(x) == 0 and f2(x) != 0]
    if not ext:
        continue
    zero2 = [x for x in xs[1:-1] if f2(x) == 0]
    tab = '| $x$ | ' + ' | '.join(f'${x}$' for x in xs) + ' |\n|---|' + '---|' * len(xs) + '\n' + '\n'.join(
        f'| ${nm}$ | ' + ' | '.join(f'${fr(fn(x))}$' for x in xs) + ' |' for nm, fn in (('f(x)', f), ("f'(x)", f1), ("f''(x)", f2)))
    st = lambda S: 'nur an der Stelle $x = ' + str(S[0]) + '$' if len(S) == 1 else 'an den Stellen ' + ' und '.join(f'$x = {s}$' for s in S)
    cands = [zero2, sorted(set(ext + zero2)), [lo, hi], [x for x in xs[1:-1] if f(x) == 0] or [lo], [x for x in xs if f(x) == max(f(y) for y in xs)], [x for x in xs if x not in ext][:2]]
    o = four(st(ext), [st(c) for c in cands if c and sorted(c) != ext])
    if o:
        V.append(dict(tab=tab, lo=lo, hi=hi, **o))
T.write(V)

# ---------------------------------------------------------------- 17 Stammfunktion durch einen Punkt
T = Alt(P + '17', 'stammfunktion-durch-gegebenen-punkt-auswaehlen', 'Stammfunktion', ['typ 1', 'stammfunktion', 'integral', 'exponentialfunktion'], grade=12, diff=2)
T.mc('a1', 'AN 4.2', 'Gegeben ist eine Funktion $f$ mit der Funktionsgleichung $f(x) = [[o.f]]$.\n\nKreuzen Sie diejenige Funktion $F$ an, die eine Stammfunktion von $f$ ist und deren Graph durch den Punkt $P = (0 \\mid [[o.y0]])$ verläuft.',
     'Bestimmen Sie zuerst eine Stammfunktion und passen Sie dann die Integrationskonstante so an, dass $F(0) = [[o.y0]]$ gilt.', '[[o.a1A]]')
V = []
sg = lambda c: '' if c == 0 else (f' + {fr(c)}' if c > 0 else f' - {fr(-c)}')
for kind, y0 in grid(['e2', 'e3', 'em', 'emh', 'sin', 'cos', 'x2', 'e12'], [1, 0, 2, -1, 3]):
    if kind in ('e2', 'e3', 'em', 'emh', 'e12'):
        kk = {'e2': 2, 'e3': 3, 'em': -1, 'emh': -2, 'e12': Fr(1, 2)}[kind]
        ex = lambda c: f'\\mathrm{{e}}^{{{fr(c)} \\cdot x}}' if c not in (1, -1) else ('\\mathrm{e}^{x}' if c == 1 else '\\mathrm{e}^{-x}')
        f = ex(kk)
        c0 = y0 - Fr(1) / kk
        lead = lambda m: ('' if m == 1 else ('-' if m == -1 else f'{fr(m)} \\cdot ')) + ex(kk)
        ok = f'$F(x) = {lead(Fr(1) / kk)}{sg(c0)}$'
        wr = [f'$F(x) = {lead(kk)}{sg(y0 - kk)}$', f'$F(x) = {lead(kk)}$', f'$F(x) = {lead(1)}{sg(y0 - 1)}$', f'$F(x) = {lead(Fr(1) / kk)}$' if c0 != 0 else f'$F(x) = {lead(Fr(1) / kk)} + 1$', f'$F(x) = {lead(-Fr(1) / kk)}{sg(y0 + Fr(1) / kk)}$', f'$F(x) = {lead(Fr(1) / kk)}{sg(y0)}$']
    elif kind == 'sin':
        f = '\\sin(x)'
        ok = f'$F(x) = -\\cos(x){sg(y0 + 1)}$'
        wr = [f'$F(x) = \\cos(x){sg(y0 - 1)}$', f'$F(x) = -\\cos(x){sg(y0)}$', f'$F(x) = \\sin(x){sg(y0)}$', f'$F(x) = -\\cos(x){sg(y0 - 1)}$']
    elif kind == 'cos':
        f = '\\cos(x)'
        ok = f'$F(x) = \\sin(x){sg(y0)}$'
        wr = [f'$F(x) = -\\sin(x){sg(y0)}$', f'$F(x) = \\sin(x){sg(y0 + 1)}$', f'$F(x) = \\cos(x){sg(y0 - 1)}$', f'$F(x) = -\\cos(x){sg(y0 + 1)}$']
    else:
        f = '3 \\cdot x^2'
        ok = f'$F(x) = x^3{sg(y0)}$'
        wr = [f'$F(x) = 6 \\cdot x{sg(y0)}$', f'$F(x) = x^3{sg(y0 + 1)}$', f'$F(x) = 3 \\cdot x^3{sg(y0)}$', f'$F(x) = x^2{sg(y0)}$']
    o = four(ok, wr)
    if o:
        V.append(dict(f=f, y0=y0, **o))
T.write(V)

# ---------------------------------------------------------------- 18 Wasserversorgung
T = Alt(P + '18', 'durchflussgeschwindigkeit-integral-ausdruecke-deuten', 'Wasserversorgung', ['typ 1', 'integral', 'deutung', 'volumen', 'geschwindigkeit'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Wasser fließt durch eine Wasserleitung, wobei $v(t)$ die Geschwindigkeit des Wassers zum Zeitpunkt $t$ ist. Die Geschwindigkeit $v(t)$ wird in m/s, die Zeit $t$ in s gemessen; der Inhalt der Querschnittsfläche der Leitung ist $Q$ (in m²).\n\nKreuzen Sie die Größe an, die durch den Ausdruck $[[o.expr]]$ in diesem Zusammenhang berechnet werden kann.',
     'Das Integral der Geschwindigkeit über die Zeit ergibt eine Länge; multipliziert mit der Querschnittsfläche ergibt sich ein Volumen.', '[[o.a1A]]')
V = []
for (t1, t2), kind in grid([(0, 60), (10, 40), (0, 120), (30, 90), (5, 20), (0, 3600)], ['vol', 'len', 'rate', 'mean']):
    I = f'\\lbrack {t1}\\,\\text{{s}}; {t2}\\,\\text{{s}} \\rbrack'
    texts = {'vol': f'das Wasservolumen (in m³), das im Zeitintervall ${I}$ durch die Querschnittsfläche fließt',
             'len': f'die Strecke (in m), die ein Wasserteilchen im Zeitintervall ${I}$ zurücklegt',
             'rate': f'das Wasservolumen pro Sekunde (in m³/s), das zum Zeitpunkt $t = {t2}$ durch die Querschnittsfläche fließt',
             'mean': f'die mittlere Geschwindigkeit des Wassers (in m/s) im Zeitintervall ${I}$',
             'x1': f'die mittlere Änderung der Geschwindigkeit (in m/s²) im Zeitintervall ${I}$',
             'x2': f'die Zunahme der Geschwindigkeit (in m/s) im Zeitintervall ${I}$'}
    ex = {'vol': f'Q \\cdot \\int_{{{t1}}}^{{{t2}}} v(t)\\,\\mathrm{{d}}t', 'len': f'\\int_{{{t1}}}^{{{t2}}} v(t)\\,\\mathrm{{d}}t', 'rate': f'Q \\cdot v({t2})',
          'mean': f'\\frac{{1}}{{{t2 - t1}}} \\cdot \\int_{{{t1}}}^{{{t2}}} v(t)\\,\\mathrm{{d}}t'}
    V.append(dict(expr=ex[kind], **four(texts[kind], [texts[k] for k in texts if k != kind])))
T.write(V)

skip(P + '19', 'im-srdp-pool', 'srdp-ws-koerpergroesse-boxplot-aussagen')

# ---------------------------------------------------------------- 20 Median und Modus
T = Alt(P + '20', 'median-und-modus-ungeordnete-liste', 'Median und Modus', ['typ 1', 'statistik', 'median', 'modus'], grade=9, diff=1)
T.mc('a1', 'WS 1.3', 'Gegeben ist eine ungeordnete Liste von $[[o.n]]$ natürlichen Zahlen:\n\n$[[o.lst]]$\n\nKreuzen Sie die zutreffenden Werte für den Median und den Modus dieser Liste an.',
     'Ordnen Sie die Liste der Größe nach. Der Median ist bei ungerader Anzahl der mittlere Wert, der Modus der am häufigsten vorkommende Wert.', 'Geordnet: $[[o.srt]]$, also [[o.a1A]]')
V = []
for _ in range(400):
    n = R.choice([19, 17, 15, 21])
    xs = [R.randint(1, 9) for _ in range(n)]
    cnt = {v: xs.count(v) for v in set(xs)}
    top = max(cnt.values())
    modes = [v for v in cnt if cnt[v] == top]
    if len(modes) != 1:
        continue
    mo = modes[0]
    s = sorted(xs)
    me = s[n // 2]
    if me == mo:
        continue
    second = sorted(cnt, key=lambda v: -cnt[v])[1]
    mean = round(sum(xs) / n)
    g = lambda a, b: f'Median: ${a}$, Modus: ${b}$'
    o = four(g(me, mo), [g(mo, me), g(xs[n // 2], mo), g(me, second), g(mean, mo) if mean != me else g(me, top), g(me, top)])
    if o:
        V.append(dict(n=n, lst='; '.join(map(str, xs)), srt='; '.join(map(str, s)), **o))
    if len(V) >= 30:
        break
T.write(V)

# ---------------------------------------------------------------- 21 Augensumme
T = Alt(P + '21', 'augensummen-gleich-wahrscheinlich-beurteilen', 'Augensumme', ['typ 1', 'wahrscheinlichkeit', 'laplace', 'würfel'], grade=10, diff=2)
T.mc('a1', 'WS 2.2', 'Zwei unterscheidbare, faire [[o.die]] mit den Augenzahlen $1$ bis $[[o.m]]$ werden geworfen und die Augensumme wird ermittelt.\n\nJemand behauptet, dass die Ereignisse „Augensumme $[[o.a]]$“ und „Augensumme $[[o.b]]$“ gleich wahrscheinlich sind.\n\nKreuzen Sie die zutreffende Beurteilung samt Begründung an.',
     'Es gibt $[[o.m]] \\cdot [[o.m]] = [[o.N]]$ gleich wahrscheinliche Ausgänge (Paare). Zählen Sie die Paare mit der jeweiligen Augensumme.', '[[o.a1A]]')
V = []
for m, die in [(6, 'Spielwürfel'), (4, 'Tetraederwürfel')]:
    N = m * m
    c = lambda s: sum(1 for i in range(1, m + 1) for j in range(1, m + 1) if i + j == s)
    sums = list(range(2, 2 * m + 1))
    for a in sums:
        for b in sums:
            if a >= b:
                continue
            ca, cb = c(a), c(b)
            pa = ', '.join(f'$({i}, {a - i})$' for i in range(1, m + 1) if 1 <= a - i <= m)
            if ca == cb:
                ok = f'Die Behauptung ist wahr: Für beide Augensummen gibt es jeweils ${ca}$ von ${N}$ gleich wahrscheinlichen Ausgängen.'
                wr = [f'Die Behauptung ist falsch: Da ${b}$ größer als ${a}$ ist, ist „Augensumme ${b}$“ weniger wahrscheinlich.', 'Die Behauptung ist wahr, weil alle möglichen Augensummen gleich wahrscheinlich sind.',
                      f'Die Behauptung ist falsch: Für „Augensumme ${a}$“ gibt es ${ca}$, für „Augensumme ${b}$“ aber ${cb + 1}$ Ausgänge.', f'Die Behauptung ist falsch, weil man „Augensumme ${b}$“ mit mehr verschiedenen Augenzahlen erreichen kann.']
            else:
                ok = f'Die Behauptung ist falsch: Für „Augensumme ${a}$“ gibt es ${ca}$, für „Augensumme ${b}$“ aber ${cb}$ von ${N}$ gleich wahrscheinlichen Ausgängen.'
                wr = [f'Die Behauptung ist wahr: Für beide Augensummen gibt es jeweils ${max(ca, cb)}$ von ${N}$ gleich wahrscheinlichen Ausgängen.', 'Die Behauptung ist wahr, weil alle möglichen Augensummen gleich wahrscheinlich sind.',
                      f'Die Behauptung ist falsch: Für „Augensumme ${a}$“ gibt es ${cb}$, für „Augensumme ${b}$“ aber ${ca}$ von ${N}$ gleich wahrscheinlichen Ausgängen.', f'Die Behauptung ist wahr, weil sowohl ${a}$ als auch ${b}$ zwischen $2$ und ${2 * m}$ liegen.']
            if ca == cb or R.random() < 0.35:
                o = four(ok, wr)
                if o:
                    V.append(dict(die=die, m=m, a=a, b=b, N=N, **o))
T.write(V)

# ---------------------------------------------------------------- 22 Maturaball-Glücksspiele
T = Alt(P + '22', 'zwei-unabhaengige-gewinne-anzahl-gewinnlose', 'Maturaball-Glücksspiele', ['typ 1', 'wahrscheinlichkeit', 'unabhängigkeit', 'multiplikationsregel'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', 'Bei einem Ball werden zwei verschiedene Glücksspiele angeboten: ein Glücksrad und eine Tombola, bei der $[[o.N]]$ Lose verkauft werden. Das Glücksrad ist in $[[o.n]]$ gleich große Sektoren unterteilt, die alle mit der gleichen Wahrscheinlichkeit auftreten können. Man gewinnt, wenn der Zeiger auf [[o.win]] zeigt.\n\nMax hat das Glücksrad einmal gedreht und als Erster ein Los der Tombola gekauft. In beiden Fällen hat er gewonnen. Die Ballzeitung berichtet: „Die Wahrscheinlichkeit für dieses Ereignis beträgt $[[o.p]]\\,\\%$.“\n\nKreuzen Sie die Anzahl der Gewinnlose an.',
     'Die beiden Ereignisse sind unabhängig, die Wahrscheinlichkeiten werden multipliziert: $\\frac{[[o.w]]}{[[o.n]]} \\cdot \\frac{G}{[[o.N]]} = [[o.pd]]$.', '$G = [[o.pd]] \\cdot [[o.N]] \\cdot \\frac{[[o.n]]}{[[o.w]]} = [[o.G]]$, also [[o.a1A]]')
V = []
for N, n, w, G in grid([1000, 500, 2000, 800], [10, 8, 12, 6], [2, 1, 3], [150, 100, 200, 60, 250]):
    p = Fr(w, n) * Fr(G, N)
    if (p * 1000).denominator != 1 or G > N or w >= n:
        continue
    win = 'eines von $' + str(w) + '$ bestimmten Feldern' if w > 1 else 'ein bestimmtes Feld'
    wr = [p * N, p * N * w, G * w // n if G * w % n == 0 else G // 2, p * N * n, G + 50, N * float(p) * 10]
    o = four(f'$G = {G}$', [f'$G = {fr(x)}$' for x in wr if 0 < x <= N and x == int(x)])
    if o:
        V.append(dict(N=N, n=n, w=w, win=win, p=dm(float(p * 100)), pd=dm(float(p)), G=G, **o))
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-wahrscheinlichkeitsverteilung-erwartungswert-aus-graph')
skip(P + '24', 'dublette', 'am-ahs1-konfidenzintervall-breite-stichprobenumfang-vergleichen')
