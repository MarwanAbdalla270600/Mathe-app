"""Altmatura AHS, 1. Nebentermin 2014 (September 2014) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, skip
from hlib import R, seed, grid
from t1lib import frac, poly, col

seed(14021)
P = 'ahs-2014-PT2-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'
MSOL = '1 – [[o.a1r1]], 2 – [[o.a1r2]], 3 – [[o.a1r3]], 4 – [[o.a1r4]]'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


skip(P + '01', 'dublette', 'am-ahs1-zahlenmengen-allgemeine-aussagen-z-q-r-c')

# ---------------------------------------------------------------- 02 Definitionsmengen
T = Alt(P + '02', 'groesstmoegliche-definitionsmengen-ln-wurzel-bruch', 'Definitionsmengen', ['typ 1', 'definitionsmenge', 'logarithmus', 'wurzel', 'bruchterm'], grade=10, diff=2)
T.match('a1', 'AG 2.1', 'Gegeben sind vier Terme und sechs Mengen (aus A bis F).\n\nOrdnen Sie den vier Termen jeweils die entsprechende größtmögliche Definitionsmenge in der Menge der reellen Zahlen zu.',
        'Ein Logarithmus braucht ein positives Argument, eine Quadratwurzel ein nicht negatives Argument, ein Nenner darf nicht null sein. Nenner, die nie null werden, schränken nichts ein.', MSOL)
V = []
iv = lambda lo, hi, lc='(', rc=')': f'${lc}{lo}; {hi}{rc}$'.replace('(', '(').replace('[', '\\lbrack ').replace(']', ' \\rbrack')
RS = lambda *xs: '$\\mathbb{R} \\setminus \\{' + '; '.join(str(x) for x in xs) + '\\}$'
for a in [1, 2, 3, 4, 5]:
    pool = [(f'$\\ln(x + {a})$', iv(-a, '\\infty')),
            (f'$\\ln({a} - x)$', iv('-\\infty', a)),
            (f'$\\sqrt{{{a} - x}}$', iv('-\\infty', a, '(', ']')),
            (f'$\\sqrt{{x + {a}}}$', iv(-a, '\\infty', '[', ')')),
            (f'$\\frac{{1}}{{\\sqrt{{x - {a}}}}}$', iv(a, '\\infty')),
            (f'$\\frac{{2x}}{{x \\cdot (x + {a})^2}}$', RS(-a, 0)),
            (f'$\\frac{{2x}}{{x^2 + {a * a}}}$', '$\\mathbb{R}$'),
            (f'$\\frac{{1}}{{x^2 - {a * a}}}$', RS(-a, a))]
    extra = [iv(a, '\\infty'), iv('-\\infty', -a), iv(a, '\\infty', '[', ')'), RS(a), RS(0, a), iv(-a, '\\infty', '[', ')'), iv('-\\infty', a, '(', ']'), iv(-a, '\\infty'), iv('-\\infty', a), RS(-a, 0)]
    for _ in range(8):
        ch = R.sample(pool, 4)
        used = {s for _, s in ch}
        if len(used) < 4:
            continue
        rest = list(dict.fromkeys(s for s in [s for _, s in pool] + extra if s not in used))
        d = R.sample(rest, 2)
        o = {f'a1l{i + 1}': t for i, (t, _) in enumerate(ch)}
        o.update({f'a1r{i + 1}': s for i, (_, s) in enumerate(ch)})
        o.update(a1r5=d[0], a1r6=d[1])
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- 03 Quadratische Gleichung
T = Alt(P + '03', 'quadratische-gleichung-scheitelform-parameter-loesungsanzahl', 'Quadratische Gleichung', ['typ 1', 'quadratische gleichung', 'parameter', 'lösungsanzahl'], grade=9, diff=2)
T.mc('a1', 'AG 2.3', 'Gegeben ist die quadratische Gleichung $[[o.eq]]$ mit der Variablen $x \\in \\mathbb{R}$ und dem Parameter $c \\in \\mathbb{R}$.\n\nKreuzen Sie diejenige Bedingung für $c$ an, für die diese Gleichung in $\\mathbb{R}$ [[o.ask]] hat.',
     'Ein Quadrat ist nie negativ. Die Gleichung $(x - p)^2 = r$ hat für $r > 0$ zwei, für $r = 0$ genau eine und für $r < 0$ keine reelle Lösung.', '[[o.a1A]]')
V = []
for p, q in grid([7, -7, 3, -2, 5, -4, 6, 1], [3, 5, -2, 8, -6, 4, 10]):
    xs = f'(x - {p})^2' if p > 0 else f'(x + {-p})^2'
    eq = f'{xs} = {q} + c' if q > 0 else f'{xs} = c - {-q}'
    for ask, rel in [('genau eine Lösung', '='), ('keine Lösung', '<'), ('zwei verschiedene Lösungen', '>')]:
        cands = {r: f'$c {r} {-q}$'.replace('<', '<').replace('>', '>') for r in '=<>'}
        T_ok = f'$c {rel} {-q}$'
        wr = [f'$c {r} {-q}$' for r in '=<>' if r != rel] + [f'$c {rel} {q}$', f'$c {rel} {p}$', f'$c {rel} {-p}$', f'$c {rel} 0$']
        wr = [w for w in wr if w != T_ok and not (rel == '=' and w in (f'$c = {-q}$',))]
        o = four(T_ok, wr)
        if o:
            V.append(dict(eq=eq, ask=ask, **o))
T.write(V)

skip(P + '04', 'grafikgebunden', 'Vektoren a und b nur als Pfeile im Koordinatensystem gegeben; Pfeil zeichnen (vgl. srdp-ag-grafische-darstellung-vektoraddition)')

# ---------------------------------------------------------------- 05 Parameterdarstellung von Geraden
T = Alt(P + '05', 'parallele-geraden-in-parameterdarstellung-erkennen', 'Parameterdarstellung von Geraden', ['typ 1', 'vektoren', 'gerade', 'parameterdarstellung', 'parallel'], grade=10, diff=1)
T.mc2('a1', 'AG 3.4', 'Gegeben ist die Gerade $g\\colon X = [[o.P]] + s \\cdot [[o.v]]$ mit $s \\in \\mathbb{R}$.\n\nKreuzen Sie die beiden Geraden an, die parallel zu $g$ sind (der Parameter $t$ ist jeweils eine reelle Zahl).',
      'Zwei Geraden sind parallel, wenn ihre Richtungsvektoren Vielfache voneinander sind. Der Punkt in der Parameterdarstellung spielt dafür keine Rolle.', SOL2)
V = []
for (a, b), (px, py) in grid([(2, 1), (4, -1), (3, 2), (1, -3), (2, -5), (5, 2), (1, 4), (3, -4)], [(4, 1), (-2, 3), (0, 5), (1, -1)]):
    h = lambda q, r: f'$h\\colon X = {col(*q)} + t \\cdot {col(*r)}$'
    pts = [(R.randint(-6, 8), R.randint(-6, 8)) for _ in range(8)]
    tr = [h(pts[0], (k * a, k * b)) for k in R.sample([2, -1, -2, 3, 4, -3], 2)]
    fa = [h(pts[2], (b, a)), h(pts[3], (-b, a)), h(pts[4], (a, -b)), h(pts[5], (a + 1, b + 1)), h(pts[6], (2 * a, b)), h((px, py), (b, -a))]
    tr[1] = tr[1].replace(col(*pts[0]), col(*pts[1]))
    fa = [x for x in fa if x not in tr]
    V += [dict(P=col(px, py), v=col(a, b), **x) for x in pick(tr, fa, 1)]
T.write(V)

skip(P + '06', 'dublette', 'am-ahs1-steigung-promille-prozent-steigungswinkel')
skip(P + '07', 'im-srdp-pool', 'srdp-fa-aussagen-ax2-plus-b')

# ---------------------------------------------------------------- 08 Eigenschaften von Funktionen zuordnen
T = Alt(P + '08', 'funktionstypen-exklusive-eigenschaften-zuordnen', 'Eigenschaften von Funktionen zuordnen', ['typ 1', 'funktionstypen', 'eigenschaften', 'zuordnen'], grade=10, diff=2)
T.match('a1', 'FA 1.9', 'Gegeben sind vier Funktionstypen. Für alle angeführten Funktionen gilt: $a, b \\in \\mathbb{R}$, $a \\neq 0$ und $b \\neq 0$.\n\nOrdnen Sie den vier Funktionstypen jeweils die passende Eigenschaft (aus A bis F) zu.',
        'Überlegen Sie für jeden Typ, wie sein Graph aussieht: Gerade, Exponentialkurve, halbe liegende Parabel, Sinuskurve, Parabel oder Hyperbel.', MSOL)
TYP = {'L': ('lineare Funktion $f$ mit $f(x) = a \\cdot x + b$', ['Die Funktion $f$ besitzt in jedem Punkt die gleiche Steigung.', 'Der Graph der Funktion $f$ ist eine Gerade.', 'Für alle $x \\in \\mathbb{R}$ gilt: $f(x + 1) - f(x) = a$.']),
       'E': ('Exponentialfunktion $f$ mit $f(x) = a \\cdot b^x$ ($b > 0$, $b \\neq 1$)', ['Die Funktion $f$ ist für $a > 0$ und $0 < b < 1$ streng monoton fallend.', 'Für alle $x \\in \\mathbb{R}$ gilt: $f(x + 1) = b \\cdot f(x)$.']),
       'W': ('Wurzelfunktion $f$ mit $f(x) = a \\cdot \\sqrt{x} + b$', ['Die Funktion $f$ ist nur für $x \\geq 0$ definiert.', 'Die Funktion $f$ ist an der Stelle $0$, aber für keine negative Zahl definiert.']),
       'S': ('Sinusfunktion $f$ mit $f(x) = a \\cdot \\sin(b \\cdot x)$', ['Der Graph der Funktion $f$ besitzt einen Wendepunkt im Ursprung.', 'Die Funktion $f$ ist periodisch.']),
       'Q': ('quadratische Funktion $f$ mit $f(x) = a \\cdot x^2 + b$', ['Der Graph der Funktion $f$ ist symmetrisch bezüglich der senkrechten Achse.', 'Die Funktion $f$ besitzt genau eine lokale Extremstelle, nämlich $x = 0$.']),
       'H': ('Funktion $f$ mit $f(x) = \\frac{a}{x} + b$', ['Die Funktion $f$ ist an der Stelle $0$ nicht definiert.', 'Der Graph der Funktion $f$ besitzt eine senkrechte Asymptote.'])}
FALSE = ['Die Funktion $f$ besitzt genau drei Nullstellen.', 'Die Funktion $f$ ist für $b = 2$ konstant.', 'Der Graph der Funktion $f$ ist eine Parabel mit dem Scheitel im Ursprung.']
V = []
for _ in range(60):
    ks = R.sample(list(TYP), 4)
    if 'E' in ks and 'H' in ks:
        ks = [k for k in ks if k != 'H'] + [R.choice([k for k in TYP if k not in ks])]
    if len(set(ks)) < 4:
        continue
    o = {}
    for i, k in enumerate(ks):
        o[f'a1l{i + 1}'] = TYP[k][0]
        o[f'a1r{i + 1}'] = R.choice(TYP[k][1])
    others = FALSE + [p for k in TYP if k not in ks for p in TYP[k][1] if not (k == 'H' and 'E' in ks)]
    others = [p for p in others if not ('H' in ks and 'streng monoton fallend' in p)]
    d = R.sample(others, 2)
    o.update(a1r5=d[0], a1r6=d[1])
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- 09 Steigung
T = Alt(P + '09', 'steigung-aus-allgemeiner-geradengleichung', 'Steigung des Graphen einer linearen Funktion', ['typ 1', 'lineare funktion', 'steigung', 'geradengleichung'], grade=9, diff=1)
T.mc('a1', 'FA 2.3', 'Gegeben ist eine Gleichung einer Geraden $g$ in der Ebene: $[[o.eq]]$.\n\nKreuzen Sie die Steigung des Graphen der dieser Gleichung zugeordneten linearen Funktion an.',
     'Formen Sie die Gleichung nach $y$ um. Der Koeffizient von $x$ ist die Steigung $k$.', '[[o.a1A]]')
V = []
term = lambda c, v, first=False: (('' if c > 0 else '-') if first else (' + ' if c > 0 else ' - ')) + ('' if abs(c) == 1 else f'{abs(c)} \\cdot ') + v
for a, b, c in grid([3, 2, -4, 5, 1, -3, 6], [5, 4, -2, 3, 7, -6], [15, 12, 6, 20, -8, 0]):
    if abs(a) == abs(b) or c == 0 and R.random() < 0.6:
        continue
    eq = term(a, 'x', True) + term(b, 'y') + f' = {c}'
    k = Fr(-a, b)
    q = lambda z: f'${fr(z)}$'
    wr = [Fr(a, b), Fr(-b, a), Fr(b, a)] + ([Fr(c, b)] if c else []) + [Fr(-a, 1), Fr(c, a) if c else Fr(a, 1)]
    o = four(q(k), [q(w) for w in wr if w != k])
    if o:
        V.append(dict(eq=eq, **o))
T.write(V)

skip(P + '10', 'im-srdp-pool', 'srdp-fa-vergleich-dreier-geraden-parameter')
skip(P + '11', 'im-srdp-pool', 'srdp-fa-eigenschaften-einer-linearen-funktion-aussagen')
skip(P + '12', 'grafikgebunden', 'Parameter a und b aus einem nur grafisch gegebenen Parabelgraphen ablesen')
skip(P + '13', 'grafikgebunden', 'Differenzen- und Differenzialquotienten aus einem nur grafisch gegebenen Polynomgraphen')

# ---------------------------------------------------------------- 14 Beschleunigungsfunktion
T = Alt(P + '14', 'beschleunigung-aus-weg-zeit-polynom', 'Beschleunigungsfunktion bestimmen', ['typ 1', 'ableitung', 'beschleunigung', 'weg-zeit'], grade=11, diff=1)
T.mc('a1', 'AN 1.4', 'Der Weg $s(t)$, den ein Körper in der Zeit $t$ zurücklegt, wird in einem bestimmten Zeitintervall durch $s(t) = [[o.s]]$ beschrieben ($s(t)$ in Metern, $t$ in Sekunden).\n\nKreuzen Sie diejenige Funktion an, die [[o.ask]] dieses Körpers in Abhängigkeit von der Zeit $t$ beschreibt.',
     'Die Geschwindigkeit ist die erste, die Beschleunigung die zweite Ableitung der Weg-Zeit-Funktion.', '[[o.a1A]]')
V = []
lin = lambda m, c: (('t' if m == 1 else f'{fr(m)} \\cdot t') + (f' + {fr(c)}' if c > 0 else (f' - {fr(-c)}' if c < 0 else '')))
for p, q, r in grid([6, 3, 2, 12, 1], [5, 2, 3, 4, 1, Fr(1, 2)], [5, 3, 8, 1, 2]):
    s = (f'\\frac{{t^3}}{{{p}}}' if p != 1 else 't^3') + (f' + {fr(q)} \\cdot t^2' if q != 1 else ' + t^2') + f' + {r} \\cdot t'
    A = lambda m, c: f'$a(t) = {lin(m, c)}$'
    Vf = lambda m2, m, c: f'$v(t) = {fr(m2)} \\cdot t^2 + {lin(m, c)}$'
    for ask in ['die Beschleunigung', 'die Geschwindigkeit']:
        if ask == 'die Beschleunigung':
            ok = A(Fr(6, p), 2 * q)
            wr = [A(Fr(3, p), 2 * q), A(Fr(6, p), q), A(Fr(1, p), 2 * q), A(Fr(6, p), 2 * q + r), A(Fr(3, p), 2 * q + r)]
        else:
            ok = Vf(Fr(3, p), 2 * q, r)
            wr = [Vf(Fr(1, p), 2 * q, r), Vf(Fr(3, p), q, r), Vf(Fr(3, p), 2 * q, 0) if True else '', Vf(Fr(6, p), 2 * q, r)]
        ok_t = ok.replace('a(t)', 'f(t)').replace('v(t)', 'f(t)')
        o = four(ok_t, [w.replace('a(t)', 'f(t)').replace('v(t)', 'f(t)') for w in wr])
        if o:
            V.append(dict(s=s, ask=ask, **o))
T.write(V)

# ---------------------------------------------------------------- 15 Ableitung einer Polynomfunktion
T = Alt(P + '15', 'polynom-und-ableitung-lueckentext', 'Ableitung einer Polynomfunktion', ['typ 1', 'ableitung', 'polynomfunktion', 'ableitungsregeln'], grade=11, diff=1)
T.gap('a1', 'AN 2.1', 'Gegeben sind eine reelle Polynomfunktion $f$ und deren Ableitungsfunktion $f\'$.\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\nFür die 1. Ableitung der Funktion $f$ mit $f(x) =$ **(1)** gilt: $f\'(x) =$ **(2)**.',
      'Leiten Sie jede Auswahl aus (1) mit der Potenzregel ab: $(x^n)\' = n \\cdot x^{n-1}$, konstante Summanden fallen weg.', 'Es gilt $f(x) =$ [[o.a1g1a]] und $f\'(x) =$ [[o.a1g2a]].')
V = []
for a, b, c, d in grid([1, 2, -1, 3], [-2, 3, -1, 4, 2], [7, -5, 4, 1], [-3, 2, 5, 0]):
    f = [a, b, c, d]
    d1 = [3 * a, 2 * b, c]
    g1 = [3 * a, 2 * b, c, d]
    g2 = d1
    h1 = [3 * a, 2 * b, c + d] if d else [3 * a, 2 * b, c + 1]
    h2 = [3 * a, b, c]
    derivs = {tuple([9 * a, 4 * b, c]), tuple([6 * a, 2 * b])}
    if tuple(h1) in derivs or tuple(h2) in derivs or b == 0:
        continue
    P_ = lambda cs: f'${poly(cs)}$'
    V.append(dict(a1g1a=P_(f), a1g1b=P_(g1), a1g1c=P_(g2), a1g2a=P_(d1), a1g2b=P_(h1), a1g2c=P_(h2)))
T.write(V)

skip(P + '16', 'grafikgebunden', 'Extremstellen aus einem nur grafisch gegebenen Graphen von f′ bestimmen')

# ---------------------------------------------------------------- 17 Extremstelle
T = Alt(P + '17', 'lokale-extremstellen-stets-zutreffende-aussagen', 'Extremstelle', ['typ 1', 'extremstelle', 'ableitung', 'monotonie', 'krümmung'], grade=11, diff=2)
T.mc2('a1', 'AN 3.3', 'Die Ermittlung lokaler Extremstellen einer Polynomfunktion $f$ erfolgt häufig mithilfe der Differenzialrechnung.\n\nKreuzen Sie die beiden Aussagen an, die stets zutreffend sind.',
      'Prüfen Sie jede Aussage an Gegenbeispielen wie $f(x) = x^3$, $f(x) = x^4$ oder $f(x) = -x^4$.', SOL2)
TR = ['Wenn $x_0$ eine lokale Extremstelle von $f$ ist, dann ist $f\'(x_0) = 0$.',
      'Wenn die Funktion $f$ bei $x_0$ das Monotonieverhalten ändert, dann liegt bei $x_0$ eine lokale Extremstelle von $f$.',
      'Wenn $f\'(x_0) = 0$ und $f\'\'(x_0) \\neq 0$ gilt, dann ist $x_0$ eine lokale Extremstelle von $f$.',
      'Wenn $f\'(x_0) = 0$ und $f\'\'(x_0) < 0$ gilt, dann ist $x_0$ eine lokale Maximumstelle von $f$.',
      'Wenn $f\'$ an der Stelle $x_0$ das Vorzeichen von $+$ nach $-$ wechselt, dann ist $x_0$ eine lokale Maximumstelle von $f$.',
      'Wenn $f\'(x_0) \\neq 0$ gilt, dann ist $x_0$ keine lokale Extremstelle von $f$.']
FA = ['Wenn $x_0$ eine lokale Extremstelle von $f$ ist, dann wechselt die Funktion an der Stelle $x_0$ das Krümmungsverhalten.',
      'Wenn $x_0$ eine lokale Extremstelle von $f$ ist, dann ist $f\'\'(x_0) = 0$.',
      'Wenn $x_0$ eine lokale Extremstelle von $f$ ist, dann ist $f\'(x)$ für $x < x_0$ immer negativ und für $x > x_0$ immer positiv.',
      'Wenn $f\'(x_0) = 0$ gilt, dann ist $x_0$ eine lokale Extremstelle von $f$.',
      'Wenn $f\'\'(x_0) = 0$ gilt, dann ist $x_0$ keine lokale Extremstelle von $f$.',
      'Wenn $f\'(x_0) = 0$ und $f\'\'(x_0) > 0$ gilt, dann ist $x_0$ eine lokale Maximumstelle von $f$.',
      'Wenn $x_0$ eine lokale Maximumstelle von $f$ ist, dann ist $f\'\'(x_0) < 0$.',
      'Jede Polynomfunktion besitzt mindestens eine lokale Extremstelle.']
T.write(pick(TR, FA, 40))

# ---------------------------------------------------------------- 18 Geschwindigkeitsfunktion
T = Alt(P + '18', 'vergleich-zweier-integrale-einer-aenderungsrate-deuten', 'Geschwindigkeitsfunktion', ['typ 1', 'integral', 'kontext', 'geschwindigkeit', 'deuten'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', '[[o.ctx]]\n\nKreuzen Sie diejenige Aussage an, die die Ungleichung $[[o.ineq]]$ im vorliegenden Kontext korrekt beschreibt.',
     'Das bestimmte Integral einer Änderungsrate über ein Zeitintervall gibt die gesamte Änderung (z. B. den zurückgelegten Weg) in diesem Zeitintervall an, nicht den Wert der Rate selbst.', '[[o.a1A]]')
V = []
CT = [('Die Funktion $v$ beschreibt die Geschwindigkeit $v(t)$ eines Radfahrers in Abhängigkeit von der Zeit $t$ ($t$ in Sekunden, $v(t)$ in Metern pro Sekunde).', 'v', 'Sekunden', 'der vom Radfahrer zurückgelegte Weg', 'die Geschwindigkeit des Radfahrers', 'die Beschleunigung des Radfahrers'),
      ('Die Funktion $v$ beschreibt die Geschwindigkeit $v(t)$ eines Autos in Abhängigkeit von der Zeit $t$ ($t$ in Sekunden, $v(t)$ in Metern pro Sekunde).', 'v', 'Sekunden', 'der vom Auto zurückgelegte Weg', 'die Geschwindigkeit des Autos', 'die Beschleunigung des Autos'),
      ('Die Funktion $r$ beschreibt die Zuflussrate $r(t)$ von Wasser in ein Becken in Abhängigkeit von der Zeit $t$ ($t$ in Minuten, $r(t)$ in Litern pro Minute).', 'r', 'Minuten', 'die zugeflossene Wassermenge', 'die Zuflussrate', 'die Änderung der Zuflussrate'),
      ('Die Funktion $p$ beschreibt die momentane Leistung $p(t)$ einer Photovoltaikanlage in Abhängigkeit von der Zeit $t$ ($t$ in Stunden, $p(t)$ in Kilowatt).', 'p', 'Stunden', 'die erzeugte elektrische Energie', 'die Leistung der Anlage', 'die Änderung der Leistung')]
for ctx, fn, unit, total, rate, acc in CT:
    for (a, b, c, d), rel in grid([(0, 4, 4, 10), (0, 5, 5, 8), (2, 6, 6, 10), (0, 3, 6, 9), (1, 4, 4, 12), (0, 2, 5, 7)], ['>', '<']):
        I = lambda lo, hi: f'\\int_{{{lo}}}^{{{hi}}} {fn}(t)\\,\\mathrm{{d}}t'
        ineq = f'{I(a, b)} {rel} {I(c, d)}'
        word = 'größer' if rel == '>' else 'kleiner'
        J1, J2 = f'$\\lbrack {a}; {b} \\rbrack$', f'$\\lbrack {c}; {d} \\rbrack$'
        Tot = total[0].upper() + total[1:]
        ok = f'{Tot} im Zeitintervall {J1} ist {word} als im Zeitintervall {J2}.'
        wr = [f'{rate[0].upper() + rate[1:]} ist im gesamten Zeitintervall {J1} {word} als im gesamten Zeitintervall {J2}.',
              f'{rate[0].upper() + rate[1:]} zum Zeitpunkt $t = {b}$ ist {word} als zum Zeitpunkt $t = {d}$.',
              f'{acc[0].upper() + acc[1:]} im Zeitintervall {J1} ist {word} als im Zeitintervall {J2}.',
              f'{rate[0].upper() + rate[1:]} nimmt im Zeitintervall $\\lbrack {a}; {d} \\rbrack$ {"ab" if rel == ">" else "zu"}.']
        if b - a != d - c:
            wr.append(f'Der Mittelwert von ${fn}$ im Zeitintervall {J1} ist {word} als im Zeitintervall {J2}.')
        V.append(dict(ctx=ctx, ineq=ineq, **four(ok, wr)))
T.write(V)

skip(P + '19', 'grafikgebunden', 'Aussagen über ein reales Balkendiagramm zur Alterseinstufung von Computerspielen')

# ---------------------------------------------------------------- 20 Statistische Kennzahlen
T = Alt(P + '20', 'streuungsmasse-und-lagemasse-erkennen', 'Statistische Kennzahlen', ['typ 1', 'statistik', 'kennzahlen', 'streuung', 'lagemaß'], grade=10, diff=1)
T.mc2('a1', 'WS 1.3', 'Um Aussagen über die Daten einer statistischen Erhebung treffen zu können, gibt es bestimmte statistische Kennzahlen.\n\nWelche der folgenden statistischen Kennzahlen geben Auskunft darüber, [[o.ask]]? Kreuzen Sie die beiden zutreffenden Kennzahlen an.',
      'Streuungsmaße (z. B. Spannweite, Varianz, Standardabweichung, Quartilsabstand) messen, wie weit die Daten auseinanderliegen; Lagemaße (z. B. Mittelwert, Median, Modus, Quartile) beschreiben, wo die Daten liegen.', SOL2)
SP = ['Spannweite', 'empirische Varianz', 'empirische Standardabweichung', 'Quartilsabstand']
LA = ['Median', 'Modus', 'arithmetisches Mittel', 'oberes Quartil']
V = []
for _ in range(25):
    V += [dict(ask='wie stark die erhobenen Daten streuen', **x) for x in pick(SP, LA, 1)]
    V += [dict(ask='wo die erhobenen Daten liegen, also über ihre Lage (Zentrum bzw. Position)', **x) for x in pick(LA, SP, 1)]
T.write(V)

# ---------------------------------------------------------------- 21 Adventkalender
T = Alt(P + '21', 'erstes-leeres-fenster-ohne-zuruecklegen', 'Adventkalender', ['typ 1', 'wahrscheinlichkeit', 'ohne zurücklegen', 'baumdiagramm'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', '[[o.ctx]]\n\nKreuzen Sie die Wahrscheinlichkeit an, dass [[o.ask]].',
     'Die vorangehenden Ziehungen müssen alle „voll“ sein, erst die letzte „leer“. Multiplizieren Sie die Wahrscheinlichkeiten entlang des Pfads; dabei wird die Gesamtanzahl jeweils um 1 kleiner.', '[[o.a1A]]')
V = []
CT = [('In einem Adventkalender wurden versehentlich $[[k]]$ der $[[n]]$ vorhandenen Fenster nicht befüllt. Die Fenster werden in zufälliger Reihenfolge geöffnet.', 'man beim Öffnen des [[j]] Fensters das erste leere Fenster vorfindet'),
      ('In einer Packung mit $[[n]]$ Überraschungseiern enthalten $[[k]]$ Eier keine Sammelfigur. Die Eier werden zufällig nacheinander geöffnet.', 'erst das [[j]] geöffnete Ei als erstes keine Sammelfigur enthält'),
      ('Von $[[n]]$ Glückskeksen in einer Schachtel enthalten $[[k]]$ versehentlich keinen Spruch. Jemand nimmt nacheinander zufällig Kekse aus der Schachtel und bricht sie auf.', 'der [[j2]] Keks der erste ohne Spruch ist')]
ORD = {2: ('zweiten', 'zweite'), 3: ('dritten', 'dritte'), 4: ('vierten', 'vierte')}
pct = lambda x: f'$\\approx {dm(round(100 * x, 2))}\\,\\%$'
for ctx, ask in CT:
    for n, k, j in grid([24, 20, 30, 12, 15], [4, 3, 5, 2, 6], [2, 3, 4]):
        if k >= n // 2:
            continue
        p = Fr(1)
        for i in range(j - 1):
            p *= Fr(n - k - i, n - i)
        p *= Fr(k, n - j + 1)
        alt = [Fr(n - k, n) ** (j - 1) * Fr(k, n), Fr(k, n), Fr(k, n - j + 1), 1 - Fr(n - k, n) * Fr(n - k - 1, n - 1) * (Fr(n - k - 2, n - 2) if j == 4 else 1) if j >= 3 else 1 - Fr(n - k, n), Fr(k, n) * Fr(k - 1, n - 1)]
        okp = pct(float(p))
        o = four(okp, [pct(float(x)) for x in alt if pct(float(x)) != okp])
        if o:
            V.append(dict(ctx=ctx.replace('[[n]]', str(n)).replace('[[k]]', str(k)), ask=ask.replace('[[j]]', ORD[j][0] if 'Fensters' in ask else ORD[j][1]).replace('[[j2]]', ORD[j][1]), **o))
T.write(V)

skip(P + '22', 'im-srdp-pool', 'srdp-ws-binomialkoeffizient-anzahlen')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-saeulendiagramm-groesser-als-mu')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-urne-binomialverteilt-erkennen')
