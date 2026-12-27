"""Altmatura-Aufgaben, die im Original Graphen zeigen („Funktionsgraphen“, „Sinusfunktion“, „Graphen von
Ableitungsfunktionen“, „Verlauf von Graphen“), bisher aber mit ausgeschriebenen Funktionstermen umgesetzt
waren. Jetzt werden – wie im Original – die Graphen gezeichnet; abgelesen wird am Kurvenverlauf.
Markiert mit `# grafik:`, damit die alten Generatoren sie nicht zurückbauen."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import dm  # noqa: E402
from grafik import GAlt, L, ffig, fn  # noqa: E402

R = random.Random(2712)
LOCK = 'altmatura/g07.py'


def task(ref, slug, title, tags, grade, diff):
    T = GAlt(ref, slug, title, tags + ['grafik'], grade=grade, diff=diff, calc=False)
    T.lock = LOCK
    T.version = 2
    T.edit = 'gerenderte Graphen und wechselnde Zahlen'
    return T


def figs(items):
    return '    figures:\n' + ''.join(items)


# ---------------------------------------------------------------- 2022-PT2-08 Funktionsgraphen
T = task('ahs-2022-PT2-1-08', 'funktionstypen-gleichungen-zuordnen', 'Funktionsgraphen',
         ['typ 1', 'funktionstypen', 'funktionsgraph', 'zuordnen'], 10, 1)
T.match('a1', 'FA 1.2', 'Unten stehend sind charakteristische Ausschnitte der Graphen von vier Funktionen abgebildet sowie sechs Funktionstypen angegeben.\n\n'
        'Ordnen Sie den vier Funktionsgraphen jeweils den zugehörigen Funktionstyp aus A bis F zu.',
        'Gerade → lineare Funktion; Parabel → Polynomfunktion vom Grad 2; periodische Wellenform → Sinusfunktion; '
        'immer positiv und streng monoton mit waagrechter Asymptote → Exponentialfunktion.', '[[o.sol]]',
        figs=figs(ffig([fn(f'[[o.a1e{i}]]', 'f')], (-4, 4), (-5, 5), f'Ausschnitt eines Funktionsgraphen (Graph {i})',
                       caption=f'Graph {i}', ylabel='f(x)') for i in range(1, 5)))
TYPEN = {
    'Exponentialfunktion': lambda: f'{L(R.choice([0.5, 1, 1.5]))} \\cdot {L(R.choice([1.6, 2, 0.5, 0.6]))}^x',
    'lineare Funktion': lambda: f'{L(R.choice([-1.5, -1, -0.5, 0.5, 1, 1.5]))} \\cdot x + {L(R.choice([-2, -1, 1, 2]))}',
    'Polynomfunktion vom Grad 2': lambda: (lambda a: f'{L(a)} \\cdot (x - {L(R.choice([-1, 0, 1]))})^2 + {L(R.choice([1, 2, 3]) * (1 if a < 0 else -1))}')(R.choice([-1, -0.5, 0.5, 1])),
    'Sinusfunktion': lambda: f'{L(R.choice([1.5, 2, 3]))} \\cdot \\sin({L(R.choice([1, 1.5, 2]))} \\cdot x)',
    'Polynomfunktion vom Grad 3': lambda: f'{L(R.choice([0.2, 0.25, -0.2, -0.25]))} \\cdot (x^3 - {R.choice([4, 6, 9])} \\cdot x)',
    'indirekte Proportionalität': lambda: f'\\frac{{{L(R.choice([1, 2, -2, 3]))}}}{{x}}',
}
V = []
for _ in range(120):
    names = R.sample(list(TYPEN), 6)
    d = {}
    for i, t in enumerate(names[:4], 1):
        d[f'a1l{i}'], d[f'a1r{i}'], d[f'a1e{i}'] = f'Graph {i}', t, TYPEN[t]()
    d['a1r5'], d['a1r6'] = names[4], names[5]
    d['sol'] = '; '.join(f'Graph {i}: {t}' for i, t in enumerate(names[:4], 1))
    V.append(d)
T.write(V)

# ---------------------------------------------------------------- 2015-PT2-12 Sinusfunktion
T = task('ahs-2015-PT2-1-12', 'sinusfunktionen-amplitude-periode-zuordnen', 'Sinusfunktion',
         ['typ 1', 'sinusfunktion', 'amplitude', 'periode', 'zuordnen'], 11, 2)
PI = math.pi
T.match('a1', 'FA 6.3', 'Gegeben sind die Graphen von vier Funktionen $f_1$ bis $f_4$ der Form $f(x) = a \\cdot \\sin(b \\cdot x)$ mit $a, b \\in \\mathbb{R}^+$. '
        'Auf der $x$-Achse sind die Stellen $\\pi$ und $2\\pi$ markiert.\n\nOrdnen Sie jedem Graphen den dazugehörigen Funktionsterm (aus A bis F) zu.',
        'Bei $f(x) = a \\cdot \\sin(b \\cdot x)$ ist $a$ der größte Funktionswert und $\\frac{2\\pi}{b}$ die kleinste Periode; '
        'im Intervall $\\lbrack 0; 2\\pi \\rbrack$ durchläuft der Graph also $b$ volle Schwingungen.',
        '1 – [[o.a1r1]], 2 – [[o.a1r2]], 3 – [[o.a1r3]], 4 – [[o.a1r4]]',
        figs=figs(ffig([fn(f'[[o.a1e{i}]]', f'f{"₁₂₃₄"[i - 1]}')], (-2, 7), (-3.5, 3.5), f'Graph der Funktion f{i} (Sinusfunktion)',
                       points=[(round(PI, 4), 0, 'π'), (round(2 * PI, 4), 0, '2π')], caption=f'Graph von f{"₁₂₃₄"[i - 1]}',
                       ylabel=f'f{"₁₂₃₄"[i - 1]}(x)') for i in range(1, 5)))
FS = [(Fr(1), Fr(1)), (Fr(3, 2), Fr(1)), (Fr(1), Fr(1, 2)), (Fr(3, 2), Fr(2)), (Fr(2), Fr(1, 2)), (Fr(2), Fr(3)), (Fr(1), Fr(2)),
      (Fr(1, 2), Fr(1)), (Fr(2), Fr(1)), (Fr(3), Fr(1, 2)), (Fr(1, 2), Fr(3)), (Fr(3), Fr(1))]


def sterm(a, b):
    A = '' if a == 1 else f'{dm(float(a))} \\cdot '
    B = 'x' if b == 1 else f'{dm(float(b))} \\cdot x'
    return f'${A}\\sin({B})$'


V = []
for _ in range(120):
    s = R.sample(FS, 6)
    d = {}
    for i, (a, b) in enumerate(s[:4], 1):
        d[f'a1l{i}'] = f'Graph von $f_{i}$'
        d[f'a1r{i}'] = sterm(a, b)
        d[f'a1e{i}'] = f'{L(float(a))} \\cdot \\sin({L(float(b))} \\cdot x)'
    d['a1r5'], d['a1r6'] = sterm(*s[4]), sterm(*s[5])
    V.append(d)
T.write(V)

# ---------------------------------------------------------------- 2016-PT2-15 Graphen von Ableitungsfunktionen
T = task('ahs-2016-PT2-1-15', 'funktion-erste-und-zweite-ableitung-erkennen', 'Graphen von Ableitungsfunktionen',
         ['typ 1', 'ableitung', 'zweite ableitung', 'funktionsgraph'], 11, 2)
T.mc('a1', 'AN 3.1', 'In den unten stehenden Abbildungen sind jeweils die Graphen der Funktionen $f$, $g$ und $h$ dargestellt.\n\n'
     'In einer der vier Abbildungen ist $g$ die erste Ableitung von $f$ und $h$ die zweite Ableitung von $f$. Kreuzen Sie diese Abbildung an.',
     'Wo $f$ eine waagrechte Tangente hat, muss $g$ eine Nullstelle haben; wo $g$ eine waagrechte Tangente hat, muss $h$ eine Nullstelle haben. '
     'Wo $f$ steigt, ist $g$ positiv.',
     'In [[o.a1A]] passen die Nullstellen von $g$ zu den Extremstellen von $f$ und die Nullstellen von $h$ zu den Extremstellen von $g$; '
     'die Vorzeichen von $g$ und $h$ passen zu Monotonie und Krümmung von $f$.',
     figs=figs(ffig([fn(f'[[o.a1f{i}]]', 'f'), fn(f'[[o.a1g{i}]]', 'g'), fn(f'[[o.a1h{i}]]', 'h')], (-4, 4), (-6, 6),
                    f'Graphen von f, g und h (Abbildung {i})', caption=f'Abbildung {i}', ylabel='f(x), g(x), h(x)') for i in range(1, 5)))


def poly(cs):
    """Polynom aus Koeffizienten [c0, c1, c2, c3] als LaTeX."""
    parts = [f'{L(c)} \\cdot x^{k}' if k > 1 else (f'{L(c)} \\cdot x' if k == 1 else L(c)) for k, c in enumerate(cs) if c != 0]
    return ' + '.join(parts[::-1]) or '0'


def deriv(cs):
    return [k * c for k, c in enumerate(cs)][1:] + [0]


def neg(cs):
    return [-c for c in cs]


V = []
for a, b, c, d0 in itertools.product([0.25, -0.25, 0.2, -0.2], [0, 0.3, -0.3], [1, 1.5], [0, 1, -1]):
    c = -c if a > 0 else c  # f hat zwei Extremstellen im Bild
    f = [d0, c, b, a]
    g = deriv(f)
    h = deriv(g)
    k = R.choice([1.5, -1.5, 2, -2])
    rows = [(f, g, h), (f, h, g), (f, neg(g), neg(h)), (f, [g[0] + k] + g[1:], h), (f, g, neg(h))]
    correct, wrong = rows[0], R.sample(rows[1:], 3)
    order = list(range(4))
    R.shuffle(order)
    v = {}
    for slot, kk in enumerate(order, 1):
        ff, gg, hh = ([correct] + wrong)[kk]
        v[f'a1f{slot}'], v[f'a1g{slot}'], v[f'a1h{slot}'] = poly(ff), poly(gg), poly(hh)
        v[f'a1{"ABCD"[kk]}'] = f'Abbildung {slot}'
    V.append(v)
for a in [1, 1.5, 2, 2.5, 3]:  # trigonometrische Familie
    for w in [0.5, 1.5]:  # ω = 1 ließe Kurven mit f zusammenfallen
        sf, cf = f'\\sin({L(w)} \\cdot x)', f'\\cos({L(w)} \\cdot x)'
        f, g, h = f'{L(a)} \\cdot {sf}', f'{L(a * w)} \\cdot {cf}', f'{L(-a * w * w)} \\cdot {sf}'
        rows = [(f, g, h), (f, h, g), (f, f'{L(-a * w)} \\cdot {cf}', f'{L(a * w * w)} \\cdot {sf}'), (f, g, f'{L(a * w * w)} \\cdot {sf}'),
                (f, f'{L(a * w)} \\cdot {sf}', f'{L(a * w * w)} \\cdot {cf}')]
        for _ in range(2):
            correct, wrong = rows[0], R.sample(rows[1:], 3)
            order = list(range(4))
            R.shuffle(order)
            v = {}
            for slot, kk in enumerate(order, 1):
                v[f'a1f{slot}'], v[f'a1g{slot}'], v[f'a1h{slot}'] = ([correct] + wrong)[kk]
                v[f'a1{"ABCD"[kk]}'] = f'Abbildung {slot}'
            V.append(v)
R.shuffle(V)
T.write(V)

# ---------------------------------------------------------------- 2026-PT2-17 Verlauf von Graphen
T = task('ahs-2026-PT2-1-17', 'positiv-gekruemmte-funktionen-erkennen', 'Verlauf von Graphen',
         ['typ 1', 'kruemmung', 'zweite-ableitung', 'funktionsgraph'], 11, 2)
SUBS = '₁₂₃₄₅'
T.mc2('a1', 'AN 3.3', 'In den unten stehenden Abbildungen sind die Graphen der reellen Funktionen $f_1, f_2, \\dots, f_5$ dargestellt.\n\n'
      'Kreuzen Sie die beiden Graphen an, die im gesamten dargestellten Bereich positiv gekrümmt sind.',
      'Positiv gekrümmt (linksgekrümmt) heißt: Der Graph ist nach oben offen, die Steigung nimmt von links nach rechts zu.',
      '[[o.a1R1]] und [[o.a1R2]] sind im ganzen dargestellten Bereich nach oben offen (positiv gekrümmt).',
      figs=figs(ffig([fn(f'[[o.a1e{i}]]', f'f{SUBS[i - 1]}')], (-4, 5), (-2, 14), f'Graph der Funktion f{i}',
                     caption=f'Graph von f{SUBS[i - 1]}', ylabel=f'f{SUBS[i - 1]}(x)') for i in range(1, 6)))
CONV = ['0.5 \\cdot x^2 + 1', 'e^{0.5 \\cdot x}', '2^x', '0.4 \\cdot (x - 1)^2 + 2', 'e^{-0.6 \\cdot x} + 1',
        '0.03 \\cdot x^4 + 2', '0.3 \\cdot x^2 - x + 3', '0.6 \\cdot (x + 1)^2']
NONC = ['0.1 \\cdot x^3 + 5', '12 - 0.5 \\cdot x^2', '3 \\cdot \\sin(x) + 6', '0.1 \\cdot (x^3 - 12 \\cdot x) + 6',
        '12 - e^{0.5 \\cdot x}', 'x + 6', '10 - 0.4 \\cdot (x - 1)^2', '4 \\cdot \\ln(x + 5)', '6 + 4 \\cdot \\sin(0.5 \\cdot x)']
V = []
for (c1, c2), n3 in itertools.product(itertools.combinations(CONV, 2), itertools.combinations(NONC, 3)):
    exprs = [c1, c2, *n3]
    order = list(range(5))
    R.shuffle(order)
    v = {}
    for slot, k in enumerate(order, 1):
        v[f'a1e{slot}'] = exprs[k]
        v[f'a1{["R1", "R2", "F1", "F2", "F3"][k]}'] = f'$f_{slot}$'
    V.append(v)
R.shuffle(V)
T.write(V[:300])
