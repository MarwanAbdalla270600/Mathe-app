"""Mathago Integral / Lineare Funktionen / Potenzfunktionen (AHS Teil 1): 1_676, 1_629, 1_775, 1_462, 1_390, 1_574, 1_461."""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

# ---------------------------------------------------------------- 1_676 Funktion und Stammfunktionen (2 aus 5)
G = Gen('Integral', fmt='AHS_TYP_1', area='an', grade=12, seed=9301)
R = G.R
V = []
for (g, h), (a, b) in G.grid([('g', 'h'), ('F', 'G'), ('F_1', 'F_2'), ('u', 'v')], [(0, 2), (1, 3), (-1, 2), (0, 4), (2, 5)], n=40):
    true = [f"${g}'(x) = {h}'(x)$", f"${g}(x) - {h}(x) = c$ mit $c \\in \\mathbb{{R}} \\setminus \\{{0\\}}$",
            f"$\\int_{{{a}}}^{{{b}}} f(x) \\,\\mathrm{{d}}x = {h}({b}) - {h}({a})$", f"$\\int_{{{a}}}^{{{b}}} f(x) \\,\\mathrm{{d}}x = {g}({b}) - {g}({a})$",
            f"${g}({b}) - {g}({a}) = {h}({b}) - {h}({a})$", f"${g}''(x) = f'(x)$"]
    false = [f"${g}(x) + {h}(x) = c$ mit $c \\in \\mathbb{{R}} \\setminus \\{{0\\}}$", f"$\\int_{{{a}}}^{{{b}}} {g}(x) \\,\\mathrm{{d}}x = f({b}) - f({a})$",
             f"${g}(x) = c \\cdot {h}(x)$ mit $c \\in \\mathbb{{R}} \\setminus \\{{1\\}}$", f"${g}'(x) = {h}(x)$", f"${g}({a}) = {h}({a})$",
             f"$f'(x) = {g}(x)$", f"$\\int_{{{a}}}^{{{b}}} f(x) \\,\\mathrm{{d}}x = {g}({b}) - {h}({a})$$"]
    for _ in range(4):
        add2(V, R, true, false, g=g, h=h)
G.mc2('funktion-und-stammfunktionen-aussagen', '1_676', 'Zusammenhang zwischen Funktion und Stammfunktionen', 2, 2, ['stammfunktion', 'integral'], V, 6, 'Zusammenhang', 'AN 3.1',
      '''Die Funktionen $[[o.g]]$ und $[[o.h]]$ sind unterschiedliche Stammfunktionen einer Polynomfunktion $f$ vom Grad $n \\geq 1$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Zwei Stammfunktionen derselben Funktion unterscheiden sich nur um eine additive Konstante; ihre Ableitung ist jeweils $f$.',
      'Aus $[[o.g]](x) = [[o.h]](x) + c$ folgt: gleiche Ableitung $f$, gleiche Differenzen von Funktionswerten, konstante Differenz. Richtig: [[o.R1]] [[o.R2]]', nR=2, nF=3)

# ---------------------------------------------------------------- 1_629 Funktion, Ableitungs- und Stammfunktion (Lückentext)
CH = ['F', 'f', "f'", "f''"]
SENT = [('Die erste Ableitungsfunktion der Funktion', 1), ('Die zweite Ableitungsfunktion der Funktion', 2),
        ('Eine Stammfunktion der Funktion', -1), ('Die Ableitungsfunktion der Ableitungsfunktion der Funktion', 2)]
V = []
for (s, k), deg, (lf, uf) in itertools.product(SENT, [2, 3, 4, 5], [('f', 'F'), ('g', 'G'), ('p', 'P'), ('h', 'H')]):
    for o1 in itertools.combinations(CH, 3):
        for o2 in itertools.combinations(CH, 3):
            ok = [(x, y) for x in o1 for y in o2 if 0 <= CH.index(x) + k < 4 and CH[CH.index(x) + k] == y]
            if len(ok) != 1 or {'F', 'f'} <= set(o1) or {'F', 'f'} <= set(o2):
                continue  # F und f sähen als Antworttext gleich aus (Groß-/Kleinschreibung zählt nicht)
            x, y = ok[0]
            g1 = [x] + [z for z in o1 if z != x]
            g2 = [y] + [z for z in o2 if z != y]
            sub = lambda z: z.replace('F', uf).replace('f', lf)
            g1, g2 = [sub(z) for z in g1], [sub(z) for z in g2]
            V.append({'lf': lf, 'uf': uf, 's': s, 'deg': ['zweiten', 'dritten', 'vierten', 'fünften'][deg - 2],
                      'g1a': f'${g1[0]}$', 'g1b': f'${g1[1]}$', 'g1c': f'${g1[2]}$', 'g2a': f'${g2[0]}$', 'g2b': f'${g2[1]}$', 'g2c': f'${g2[2]}$'})
G.gap('funktion-ableitung-stammfunktion-lueckentext', '1_629', 'Beziehungen zwischen Funktion, Ableitungs- und Stammfunktion', 1, 2, ['stammfunktion', 'ableitung'], V, 6, 'Beziehungen', 'AN 3.1',
      f'''Es sei $[[o.lf]]$ eine Polynomfunktion [[o.deg]] Grades, $[[o.lf]]'$ ihre Ableitungsfunktion, $[[o.lf]]''$ die Ableitungsfunktion von $[[o.lf]]'$ und $[[o.uf]]$ eine der Stammfunktionen von $[[o.lf]]$.

{GAPTXT}

[[o.s]] **(1)** ist die Funktion **(2)**.''',
      "Kette: $F \\to f \\to f' \\to f''$; jeder Schritt nach rechts ist einmal Ableiten, nach links eine Stammfunktion bilden.",
      "In der Kette $F \\to f \\to f' \\to f''$ führt nur die Kombination (1) [[o.g1a]], (2) [[o.g2a]] zu einer wahren Aussage.")

# ---------------------------------------------------------------- 1_775 Vergleich bestimmter Integrale (2 aus 5, umgedeutet)
V = []


def integ(p, a, b):
    P = lambda x: sum(c * x ** (len(p) - i) / (len(p) - i) for i, c in enumerate(p))
    return P(b) - P(a)


for z, s in G.grid([(-5, -1, 1), (-5, -2, 1), (-4, -1, 2), (-6, -2, 1), (-5, -3, 0), (-3, 0, 2), (-4, -2, 1)], [1, -1, 0.5, -0.5, 0.3, -0.3], n=60):
    a, b, c = z
    p = [s, -s * (a + b + c), s * (a * b + a * c + b * c), -s * a * b * c]
    f = lambda x: sum(cc * x ** (3 - i) for i, cc in enumerate(p))
    pts = sorted(set([a - 1, a, b, c, c + 1, (a + b) // 2, (b + c) // 2]))
    true, false = [], []
    for lo in pts:
        for m1, m2 in itertools.combinations([q for q in pts if q > lo], 2):
            d = integ(p, m1, m2)
            if abs(d) < 0.3:
                continue
            gt = f'$\\int_{{{lo}}}^{{{m2}}} f(x) \\,\\mathrm{{d}}x > \\int_{{{lo}}}^{{{m1}}} f(x) \\,\\mathrm{{d}}x$'
            lt = f'$\\int_{{{lo}}}^{{{m2}}} f(x) \\,\\mathrm{{d}}x < \\int_{{{lo}}}^{{{m1}}} f(x) \\,\\mathrm{{d}}x$'
            (true if d > 0 else false).append(gt)
            (false if d > 0 else true).append(lt)
    ys = [f(a - 1 + j * (c - a + 2) / 60) for j in range(61)]
    if max(ys) > 12 or min(ys) < -12:
        continue
    for _ in range(4):
        add2(V, R, true, false, fe=pex([round(q, 6) for q in p]), xa=a - 1.5, xb=c + 1.5, ya=round(min(ys) - 1), yb=round(max(ys) + 1), z1=a, z2=b, z3=c)
G.mc2('vergleich-bestimmter-integrale-graph', '1_775', 'Vergleich bestimmter Integrale', 2, 3, ['integral', 'flaeche', 'graph-ablesen'], V, 12, 'Vergleich bestimmter Integrale', 'AN 4.3',
      '''Die nachstehende Abbildung zeigt den Graphen einer Polynomfunktion dritten Grades $f$ mit den Nullstellen $[[o.z1]]$, $[[o.z2]]$ und $[[o.z3]]$.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Es gilt $\\int_a^c f(x) \\,\\mathrm{d}x = \\int_a^b f(x) \\,\\mathrm{d}x + \\int_b^c f(x) \\,\\mathrm{d}x$. Entscheidend ist also, ob $f$ zwischen den beiden oberen Grenzen überwiegend über oder unter der $x$-Achse verläuft.',
      'Der Unterschied der beiden Integrale ist das Integral zwischen den oberen Grenzen; liegt der Graph dort (überwiegend) oberhalb der $x$-Achse, ist das Integral mit der größeren oberen Grenze größer. Richtig: [[o.R1]] [[o.R2]]',
      nR=2, nF=3, figs=funcfig('Graph einer Polynomfunktion dritten Grades f mit drei Nullstellen.', [('fe', 'f')], ('o.xa', 'o.xb'), ('o.ya', 'o.yb')))

# ---------------------------------------------------------------- 1_462 Gleichung einer Funktion (1 aus 4)
G = Gen('Lineare_Funktionen', fmt='AHS_TYP_1', area='fa', grade=9, seed=9302)
R = G.R
V = []


def lin(k, d):
    ks = '' if k == 1 else ('-' if k == -1 else dm(k))
    if k == 0:
        return dm(d)
    t = f'{ks} x' if ks not in ('', '-') else f'{ks}x'
    return t + ('' if d == 0 else (f' + {dm(d)}' if d > 0 else f' - {dm(-d)}'))


for x1, y1, k, dx in G.grid([-2, -1, 1, 2, 3], [8, 5, -2, 3, -4, 1], [-2, 2, -0.5, 0.5, 3, -3, 1.5, -1, 1], [2, 3, 4], n=150):
    x2, y2 = x1 + dx, y1 + k * dx
    if y2 != int(y2):
        continue
    y2 = int(y2)
    if x1 == x2:
        continue
    k = (y2 - y1) / (x2 - x1)
    if k == 0 or abs(k * 2 - round(k * 2)) > 1e-9:
        continue
    d = y1 - k * x1
    k2 = (x2 - x1) / (y2 - y1)
    opts = [lin(k, d), lin(-k, y1 + k * x1), lin(k, y1), lin(round(k2, 2), y1 - k2 * x1) if abs(k2 * 4 - round(k2 * 4)) < 1e-9 else lin(k, -d), lin(k, d + k)]
    opts = [f'$f(x) = {o}$' for o in opts]
    if len(set(opts)) < 5:
        continue
    addmc(V, [opts[0]] + R.sample(opts[1:], 3), P=f'({x1} \\mid {y1})', Q=f'({x2} \\mid {y2})', k=dm(k), d=dm(d))
G.mc('gerade-durch-zwei-punkte-gleichung', '1_462', 'Gleichung einer Funktion', 1, 2, ['lineare-funktion', 'steigung', 'funktionsgleichung'], V, 4, 'Gleichung einer Funktion', 'FA 2.1',
     '''Der Graph der Funktion $f$ ist eine Gerade, die durch die Punkte $P = [[o.P]]$ und $Q = [[o.Q]]$ verläuft.

Kreuzen Sie die Funktionsgleichung der Funktion $f$ an.''',
     'Steigung $k = \\frac{y_Q - y_P}{x_Q - x_P}$, danach $d$ aus $y_P = k \\cdot x_P + d$.',
     '$k = [[o.k]]$, $d = [[o.d]]$, also [[o.A]].')

# ---------------------------------------------------------------- 1_390 Wasserkosten (Lückentext)
CTX = [('Die monatlichen Wasserkosten eines Haushalts bei einem Verbrauch von $x$ m³ Wasser', 'K', 'den monatlichen Fixbetrag (Grundgebühr) in Euro', 'die Kosten pro m³ Wasser in Euro', 'die Kosten in Euro für $x$ m³ Wasser', 'den Wasserverbrauch in m³'),
       ('Die Kosten einer Taxifahrt bei einer Fahrtstrecke von $x$ km', 'T', 'die Grundgebühr pro Fahrt in Euro', 'den Preis pro gefahrenem Kilometer in Euro', 'die Kosten in Euro für eine Fahrt von $x$ km', 'die Fahrtstrecke in km'),
       ('Die monatlichen Stromkosten eines Haushalts bei einem Verbrauch von $x$ kWh', 'S', 'die monatliche Grundgebühr in Euro', 'den Preis pro kWh in Euro', 'die Stromkosten in Euro bei $x$ kWh', 'den Stromverbrauch in kWh'),
       ('Die Kosten für das Ausleihen eines E-Scooters bei einer Fahrtdauer von $x$ Minuten', 'E', 'die Entsperrgebühr in Euro', 'den Preis pro Fahrminute in Euro', 'die Kosten in Euro für $x$ Minuten', 'die Fahrtdauer in Minuten'),
       ('Die monatlichen Handykosten bei $x$ Gigabyte Datenverbrauch', 'H', 'die monatliche Grundgebühr in Euro', 'den Preis pro Gigabyte in Euro', 'die Kosten in Euro für $x$ Gigabyte', 'den Datenverbrauch in Gigabyte'),
       ('Die Kosten für einen Mietwagen bei einer Fahrtstrecke von $x$ km', 'M', 'die fixe Mietgebühr in Euro', 'die Kosten pro gefahrenem Kilometer in Euro', 'die Gesamtkosten in Euro für $x$ km', 'die Fahrtstrecke in km')]
V = []
for (intro, f, A, B, C, D), order, extra in G.grid(CTX, [0, 1], range(3), n=60):
    other = ['die durchschnittlichen Kosten pro Einheit in Euro', 'die Kosten in Euro bei einem Verbrauch von $1$ Einheit', 'die maximalen Kosten in Euro'][extra]
    eq = f'{f}(x) = a + b \\cdot x' if order == 0 else f'{f}(x) = b \\cdot x + a'
    addgap(V, [A, B, C], [B, A, [D, other][extra % 2]], intro=intro, f=f, eq=eq)
G.gap('lineare-kostenfunktion-parameter-deuten', '1_390', 'Wasserkosten', 1, 2, ['lineare-funktion', 'parameter-deuten', 'kosten'], V, 8, 'Wasserkosten', 'FA 2.3',
      f'''[[o.intro]] können durch eine Funktion $[[o.f]]$ mit der Gleichung $[[o.eq]]$ mit $a, b \\in \\mathbb{{R}}^+$ beschrieben werden.

{GAPTXT}

Der Parameter $a$ gibt **(1)** an, der Parameter $b$ gibt **(2)** an.''',
      'Der konstante Summand ist der Funktionswert bei $x = 0$ (fixer Anteil); die Steigung ist der Zuwachs pro Einheit von $x$.',
      '$a = [[o.f]](0)$ ist der fixe Anteil: [[o.g1a]]; $b$ ist die Steigung, also der Zuwachs pro Einheit: [[o.g2a]].')

# ---------------------------------------------------------------- 1_574 Parameter reeller Funktionen (2 aus 5)
G = Gen('Potenzfunktionen', fmt='AHS_TYP_1', area='fa', grade=10, seed=9303)
R = G.R
V = []
for a, b, c, d in G.grid([1, 2, 0.5, -1, -0.5, 3], [-1, 1, -0.5, 0.5, 1.5], [4, 2, 0.5, -2, 1.5, -1], [-2, 1, 2, -1.5, -0.5], n=600):
    if a == c or b == d:
        continue
    true, false = [], []
    for s, ok in [('a > c', a > c), ('b > d', b > d), ('a > 0', a > 0), ('b > 0', b > 0), ('c < 1', c < 1), ('c > 0', c > 0), ('d < 0', d < 0),
                  ('a < c', a < c), ('d > b', d > b), ('a \\cdot c > 0', a * c > 0), ('b + d > 0', b + d > 0)]:
        (true if ok else false).append(f'${s}$')
    for _ in range(2):
        add2(V, R, true, false, fe=pex([a, 0, 0, b]), ge=pex([c, 0, 0, d]))
G.mc2('kubische-funktionen-parameter-vergleichen', '1_574', 'Parameter reeller Funktionen', 2, 3, ['potenzfunktion', 'parameter-deuten', 'graph-ablesen'], V, 9, 'Parameter reeller Funktionen', 'FA 3.3',
      '''Die nachstehende Abbildung zeigt die Graphen zweier reeller Funktionen $f$ und $g$ mit den Funktionsgleichungen $f(x) = a \\cdot x^3 + b$ und $g(x) = c \\cdot x^3 + d$ mit $a, b, c, d \\in \\mathbb{R}$.

Kreuzen Sie die beiden zutreffenden Aussagen über die Parameter $a$, $b$, $c$ und $d$ an.''',
      '$b = f(0)$ und $d = g(0)$ liest man auf der senkrechten Achse ab. Das Vorzeichen von $a$ bzw. $c$ entscheidet, ob der Graph steigt oder fällt; je größer der Betrag, desto steiler.',
      'Schnittpunkte mit der senkrechten Achse: $b = f(0)$, $d = g(0)$. Steigender Graph: Faktor positiv; der steilere Graph hat den betragsmäßig größeren Faktor. Richtig: [[o.R1]] [[o.R2]]',
      nR=2, nF=3, figs=funcfig('Graphen der Funktionen f und g (Potenzfunktionen dritten Grades, verschoben) mit Gitterlinien im Abstand 0,5.', [('fe', 'f'), ('ge', 'g', True)], ('-2', '2'), ('-4', '4')))

# ---------------------------------------------------------------- 1_461 Heizungstage (1 aus 4)
CTX = [('Die Anzahl der Heizungstage, für die ein Vorrat an Heizöl in einem Tank reicht,', 'durchschnittlichen Tagesverbrauch $x$ (in Litern)', 'In einem Tank befinden sich', 'Liter Heizöl', 'd', 'der Heizungstage', [1500, 2000, 1200, 3000, 2500]),
       ('Die Anzahl der Tage, für die ein Futtervorrat auf einem Bauernhof reicht,', 'täglichen Futterverbrauch $x$ (in kg)', 'Im Lager befinden sich', 'kg Futter', 't', 'der Tage', [800, 1200, 600, 900, 1500]),
       ('Die Anzahl der Wochen, für die ein Vorrat an Holzpellets reicht,', 'durchschnittlichen Wochenverbrauch $x$ (in kg)', 'Im Lager befinden sich', 'kg Pellets', 'w', 'der Wochen', [3000, 2400, 4000, 1800, 5000]),
       ('Die Anzahl der Fahrten, für die eine Tankfüllung eines Lieferwagens reicht,', 'Treibstoffverbrauch $x$ pro Fahrt (in Litern)', 'Im Tank befinden sich', 'Liter Diesel', 'n', 'der Fahrten', [80, 60, 75, 90, 70])]
V = []
for (what, per, have, unit, f, nm, amts), k in G.grid(CTX, range(5), n=40):
    A = amts[k]
    for j in range(2):
        w = [f'${f}(x) = {A} \\cdot x$', f'${f}(x) = \\frac{{x}}{{{A}}}$', f'${f}(x) = {A} - x$', f'${f}(x) = \\frac{{{A}}}{{x^2}}$', f'${f}(x) = {A}^{{-x}}$']
        addmc(V, [f'${f}(x) = \\frac{{{A}}}{{x}}$'] + R.sample(w, 3), what=what, per=per, have=have, unit=unit, f=f, nm=nm, amt=A)
G.mc('heizungstage-indirekte-proportionalitaet', '1_461', 'Heizungstage', 1, 2, ['indirekte-proportionalitaet', 'potenzfunktion'], V, 11, 'Heizungstage', 'FA 3.4',
     '''[[o.what]] ist indirekt proportional zum [[o.per]].

[[o.have]] $[[o.amt]]$ [[o.unit]].

Kreuzen Sie den Term an, der die Anzahl $[[o.f]](x)$ [[o.nm]] in Abhängigkeit von $x$ beschreibt.''',
     'Indirekte Proportionalität: $y = \\frac{c}{x}$, das Produkt $x \\cdot y$ ist konstant (hier der Vorrat).',
     'Vorrat $=$ Verbrauch mal Anzahl: $x \\cdot [[o.f]](x) = [[o.amt]]$, also $[[o.f]](x) = \\frac{[[o.amt]]}{x}$.')
