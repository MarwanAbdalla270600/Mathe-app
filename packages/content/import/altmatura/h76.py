"""Altmatura BHS – Teil B 2023-PT3, Teile ohne SRDP-Gegenstück: Avengers BAfEP (a3, c2, c3), Bauteile HAK/HUM (a1, b, d),
Walnüsse HTL (a1, a2, b3), Puzzles BAfEP (a1, a2, b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et

seed(33476)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def sgn(v, d=3):
    return f'{"+" if v >= 0 else "-"} {dm(abs(round(v, d)))}'


# ---------------------------------------------------------------- Avengers (BAfEP)
T = Alt('bhs-2023-PT3-B-BAFEP-avengers', 'superhelden-filme-mengen-nicht-leer-erwartungswert-zwei-filme', 'Superheldenfilme: nicht leere Menge, Erwartungswert der Bewertung und Ziehen ohne Zurücklegen',
        ['teil b', 'mengen', 'venn-diagramm', 'erwartungswert', 'ziehen-ohne-zuruecklegen'], grade=11, diff=2, mins=10)
T.context = 'Es werden Filme mit Superheldinnen und Superhelden betrachtet.'
T.mc('a3', ['B-BAFEP 1.1'], 'In drei Filmen wirken mit – $C$: [[o.Cm]]; $R$: [[o.Rm]]; $A$: [[o.Am]]. ($C$, $R$, $A$ … Menge der in diesem Film mitwirkenden Figuren; betrachtet werden nur diese [[o.N]] Figuren.) Welche Menge ist **nicht** leer?', 'Für jede Figur bestimmen, in welchen Mengen sie liegt', '[[o.a3A]]')
T.mc('c2', ['B-BAFEP 5.2'], 'Bewertungen von [[o.n]] Filmen auf einer Plattform: [[o.tab]]. $X$ gibt die Sternezahl eines zufällig ausgewählten dieser Filme an. Wie groß ist $E(X)$?', '$E(X) = \\sum x_i \\cdot P(X = x_i)$', '[[o.c2A]]')
T.mc('c3', ['B-BAFEP 5.2'], 'Es werden 2 verschiedene dieser [[o.n]] Filme zufällig ausgewählt. Wie groß ist die Wahrscheinlichkeit, dass beide mindestens [[o.s]] Sterne haben?', 'Ziehen ohne Zurücklegen', '[[o.c3A]]')
heroes = ['Captain America', 'Hulk', 'Iron Man', 'Thor']
cases = [
    ({'Captain America', 'Iron Man'}, {'Hulk', 'Thor'}, {'Captain America', 'Hulk', 'Iron Man', 'Thor'}, '(R \\cap A) \\setminus C', ['R \\setminus (C \\cup A)', '(C \\cap R) \\setminus A', 'A \\setminus (C \\cup R)', 'A \\cap R \\cap C']),
    ({'Captain America', 'Thor'}, {'Hulk', 'Thor'}, {'Iron Man', 'Hulk'}, 'C \\cap R', ['A \\cap R \\cap C', 'C \\cap A', 'R \\setminus (C \\cup A)', 'A \\setminus (R \\cup \\lbrace \\text{Iron Man} \\rbrace)']),
    ({'Iron Man'}, {'Hulk', 'Thor', 'Iron Man'}, {'Captain America', 'Thor'}, 'R \\setminus (C \\cup A)', ['C \\setminus R', 'A \\cap C', '(A \\cap R) \\setminus \\lbrace \\text{Thor} \\rbrace', 'A \\cap R \\cap C']),
    ({'Captain America', 'Hulk'}, {'Thor'}, {'Captain America', 'Hulk', 'Iron Man'}, 'A \\setminus (C \\cup R)', ['(C \\cap R) \\setminus A', 'R \\cap A', 'C \\setminus A', 'A \\cap R \\cap C']),
]
ratings = [([1, 6, 15, 1], [3, 3.5, 4, 4.5], 4), ([2, 5, 12, 4], [3, 3.5, 4, 4.5], 4), ([3, 8, 10, 2], [2.5, 3, 3.5, 4], 3.5), ([1, 4, 9, 6], [3, 3.5, 4, 4.5], 4), ([4, 7, 8, 3], [2, 3, 4, 5], 4), ([2, 9, 11, 3], [3, 3.5, 4, 4.5], 3.5)]
V = []
for (Cm, Rm, Am, ok, wr), (cnt, st, s) in grid(cases, ratings):
    n = sum(cnt)
    E = sum(c * x for c, x in zip(cnt, st)) / n
    good = sum(c for c, x in zip(cnt, st) if x >= s)
    P = good / n * (good - 1) / (n - 1)
    lst = lambda S: ', '.join(h for h in heroes if h in S)
    o = dict(Cm=lst(Cm), Rm=lst(Rm), Am=lst(Am), N=4, n=n, s=de(s), tab='; '.join(f'{c}-mal {de(x)} Sterne' for c, x in zip(cnt, st)))
    o.update(four('a3', f'${ok}$', [f'${w}$' for w in wr]))
    e = lambda v: f'$E(X) \\approx {dm(round(v, 3))}$'
    o.update(four('c2', e(E), [e(sum(st) / 4), e(sum(c * x for c, x in zip(cnt, st)) / 4 / 10), e(sorted(st)[2]), e(E + 0.25)]))
    pc = lambda v: f'rund ${dm(round(v * 100, 1))}\\,\\%$'
    o.update(four('c3', pc(P), [pc((good / n) ** 2), pc(good / n), pc(good / n * (good - 1) / n), pc(1 - P)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bauteile (HAK, HUM)
T = Alt('bhs-2023-PT3-B-HAK-bauteile', 'bauteile-grenzkosten-betriebsminimum-gewinn-pro-stueck-erloesfunktion', 'Bauteile: Bedingungen an Kostenfunktionen, Grenzkostenbereich, Betriebsminimum, Stückgewinn und Erlösfunktion',
        ['teil b', 'kostenfunktion', 'grenzkosten', 'betriebsminimum', 'gewinnfunktion', 'preis-absatz-funktion'], grade=12, diff=2, mins=18, also=['bhs-2023-PT3-B-HUM-bauteile'])
T.context = 'Ein Betrieb stellt verschiedene Bauteile her ($x$ in ME, Kosten, Erlös und Gewinn in GE).'
T.mc('a1', ['B-HAK 4.4', 'B-HUM 4.4'], 'Welche Gleichung beschreibt die Aussage: „[[o.stmt]]“?', '$\\bar{K}(x) = \\frac{K(x)}{x}$', '[[o.a1A]]')
T.mc('b1', ['B-HAK 4.4', 'B-HUM 4.4', 'A4 4.4'], 'Für Bauteil B gilt $K(x) = [[o.K]]$ und $G(x) = [[o.G]]$ im Intervall $[0;\\ [[o.xm]]]$. In welchem größtmöglichen Intervall betragen die Grenzkosten höchstens [[o.c]] GE/ME, und wo liegt das Betriebsminimum?', '$K\'(x) \\leq [[o.c]]$; Betriebsminimum: Minimum der variablen Stückkosten', '[[o.b1A]]')
T.mc('b3', ['B-HAK 4.3', 'B-HUM 4.3'], 'Es gilt 1 ME = [[o.st]] Stück und 1 GE = [[o.eu]] Euro. Produziert wird die gewinnmaximale Menge. Wie hoch ist der Gewinn pro Stück, und wie lautet die Erlösfunktion?', '$E(x) = G(x) + K(x)$', '[[o.b3A]]')
T.mc('d1', ['B-HAK 4.1', 'B-HUM 4.1'], 'Für Bauteil D gilt $p(x) = p_H - [[o.m]] \\cdot x$. Bei [[o.x0]] ME beträgt der Preis [[o.p0]] GE/ME. Wie hoch ist der Höchstpreis, und was bedeutet die Steigung?', 'Einsetzen; Steigung = Preisänderung pro ME', '[[o.d1A]]')
stmts = [('Der Graph der Grenzkostenfunktion und der Graph der Stückkostenfunktion schneiden einander bei {x} ME.', '$\\frac{{K({x})}}{{{x}}} = K\'({x})$'),
         ('Die Stückkosten bei einer Produktion von {x} ME betragen {y} GE/ME.', '$K({x}) = {xy}$'),
         ('Bei {x} ME liegt die Kostenkehre.', "$K''({x}) = 0$"),
         ('Die Grenzkosten bei {x} ME betragen {y} GE/ME.', "$K'({x}) = {y}$")]
V = []
for si, (a, b, c, F), (g, h), (st, eu), (m, x0, p0) in grid(range(4), [(2, 60, 700, 6000), (1, 36, 500, 4000), (3, 72, 800, 5000)], [(40, 1200), (30, 1050), (50, 1300)], [(10000, 100), (1000, 10)], [(20, 5, 300), (15, 8, 250)]):
    xm = 2 * b / (3 * a)
    xb = b / (2 * a)
    xg = h / (2 * g)
    if xg > 25:
        continue
    G = lambda x: -g * x * x + h * x - F
    Gm = G(xg)
    if Gm <= 0:
        continue
    per = Gm * eu / (xg * st)
    X, Y = 10, 10 + si * 5
    stmt, eq = stmts[si]
    o = dict(stmt=stmt.format(x=X, y=Y), K=f'{dm(a)} x^3 - {b} x^2 + {c} x + {F}', G=f'-{g} x^2 + {h} x - {F}', xm=25, c=c, st=et(st, 0), eu=eu, m=m, x0=x0, p0=p0)
    alleq = [s_[1].format(x=X, y=Y, xy=X * Y) for s_ in stmts] + [f'$\\frac{{K\'({X})}}{{{X}}} = {Y}$', f'$K({X}) = {Y}$']
    ok = eq.format(x=X, y=Y, xy=X * Y)
    o.update(four('a1', ok, alleq))
    iv = lambda u, v: f'$\\lbrack 0;\\ {dm(round(u, 2))} \\rbrack$; Betriebsminimum bei ${dm(round(v, 2))}$ ME'
    o.update(four('b1', iv(xm, xb), [iv(xm, b / (3 * a)), iv(xb, xm), iv(2 * xm, xb), iv(b / (3 * a), xb)]))
    Ef = f'E(x) = {dm(a)} x^3 - {b + g} x^2 + {c + h} x'
    rr = lambda v, e: f'rund € ${dm(round(v, 2))}$ pro Stück; ${e}$'
    o.update(four('b3', rr(per, Ef), [rr(Gm / (xg * st), Ef), rr(per, f'E(x) = {dm(a)} x^3 - {b + g} x^2 + {h} x'), rr(Gm * eu / st, Ef), rr(per * 10, Ef)]))
    pH = p0 + m * x0
    d = lambda v, t: f'$p_H = {v}$ GE/ME; {t}'
    t_ok = f'Pro zusätzlich abgesetzter ME sinkt der Preis um {m} GE/ME.'
    o.update(four('d1', d(pH, t_ok), [d(p0 - m * x0, t_ok), d(pH, f'Pro zusätzlich abgesetzter ME steigt der Preis um {m} GE/ME.'), d(pH, f'Der Preis sinkt um {m} %, wenn eine ME mehr abgesetzt wird.'), d(p0 * x0, t_ok)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Walnüsse (HTL)
T = Alt('bhs-2023-PT3-B-HTL-walnüsse', 'walnuss-nussknacker-einheitsvektor-schalenvolumen-formeln', 'Walnüsse: Kräfte am Nussknacker (Winkel, Einheitsvektor) und Volumenformeln der Schale',
        ['teil b', 'vektoren', 'einheitsvektor', 'winkel-zwischen-vektoren', 'rotationskoerper', 'volumen'], grade=12, diff=2, mins=10)
T.context = 'Walnüsse werden mit einem Nussknacker geöffnet; die Schale ist ein Drehkörper.'
T.mc('a1', ['B-HTL 2.3'], 'Am Nussknacker wirken die Kräfte $\\vec{F}_A$ und $\\vec{F}_B$, die den Winkel $\\alpha$ einschließen. Für $\\vec{F}_A = [[o.FA]]$ (in N): Welche Formel gilt für $\\alpha$, und wie lautet der Einheitsvektor $\\vec{e}_A$?', '$\\cos(\\alpha) = \\frac{\\vec{F}_A \\cdot \\vec{F}_B}{|\\vec{F}_A| \\cdot |\\vec{F}_B|}$; $\\vec{e}_A = \\frac{\\vec{F}_A}{|\\vec{F}_A|}$', '[[o.a1A]]')
T.mc('b3', ['B-HTL 4.5'], 'Die Außenkontur der Walnuss ist der Graph von $g$ auf $[-c;\\ c]$, die Innenkontur der Graph von $h$ auf $[-b;\\ b]$ ($h$ ist gerade); die Schale entsteht durch Rotation der Fläche dazwischen um die $x$-Achse. Welche Formel beschreibt [[o.what]]?', 'Volumen eines Drehkörpers: $\\pi \\int f(x)^2\\,dx$', '[[o.b3A]]')
pyth = [(5, -12, 13), (10, -24, 26), (8, -15, 17), (-6, 8, 10), (12, -5, 13), (-9, 12, 15), (7, -24, 25), (20, -21, 29), (-15, 8, 17), (24, -7, 25), (-12, -16, 20)]
forms = {'inner': '2 \\pi \\cdot \\int_0^b h(x)^2 \\,dx', 'shell': '\\pi \\cdot \\int_{-c}^c g(x)^2 \\,dx - \\pi \\cdot \\int_{-b}^b h(x)^2 \\,dx'}
wrongf = ['\\pi \\cdot \\int_{-c}^c (g(x) - h(x))^2 \\,dx', '\\pi \\cdot \\int_{-b}^b (g(x)^2 - h(x)^2) \\,dx', '2 \\pi \\cdot \\int_0^b h(x) \\,dx', '\\pi \\cdot \\int_{-c}^c g(x) \\,dx - \\pi \\cdot \\int_{-b}^b h(x) \\,dx']
V = []
for (x, y, r), what in grid(pyth, ['inner', 'shell']):
    from fractions import Fraction as Fr
    fx, fy = Fr(x, r), Fr(y, r)
    fr = lambda q: (('-' if q < 0 else '') + (f'\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}' if q.denominator != 1 else str(abs(q.numerator))))
    ev = lambda a_, b_: f'\\begin{{pmatrix}} {fr(a_)} \\\\ {fr(b_)} \\end{{pmatrix}}'
    o = dict(FA=f'\\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}', what='das Innenvolumen der Walnuss (ohne Schale)' if what == 'inner' else 'das Volumen der Walnussschale')
    al = '$\\alpha = \\arccos\\left(\\frac{\\vec{F}_A \\cdot \\vec{F}_B}{|\\vec{F}_A| \\cdot |\\vec{F}_B|}\\right)$'
    alw = '$\\alpha = \\arccos\\left(\\vec{F}_A \\cdot \\vec{F}_B\\right)$'
    o.update(four('a1', f'{al}; $\\vec{{e}}_A = {ev(fx, fy)}$', [f'{al}; $\\vec{{e}}_A = {ev(fy, fx)}$', f'{alw}; $\\vec{{e}}_A = {ev(fx, fy)}$', f'{al}; $\\vec{{e}}_A = {ev(Fr(x, abs(x) + abs(y)), Fr(y, abs(x) + abs(y)))}$', f'{al}; $\\vec{{e}}_A = {ev(-fy, fx)}$']))
    other = forms['shell' if what == 'inner' else 'inner']
    o.update(four('b3', f'$V = {forms[what]}$', [f'$V = {other}$'] + [f'$V = {w}$' for w in wrongf]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Puzzles (BAfEP)
T = Alt('bhs-2023-PT3-B-BAFEP-puzzles', 'puzzles-arithmetisch-pruefen-geometrische-teilezahlen-quotient', 'Puzzles: arithmetische Folge prüfen und geometrische Teilezahlen',
        ['teil b', 'arithmetische-folge', 'geometrische-folge', 'bildungsgesetz'], grade=11, diff=2, mins=10)
T.context = 'Es werden Puzzles mit verschiedenen Teilezahlen betrachtet.'
T.mc('a1', ['B-BAFEP 3.2'], 'Bei einem Rundpuzzle hat der $n$-te Ring $r_n$ Teile: [[o.tab]]. Bis zu welchem Ring lässt sich $(r_n)$ durch eine arithmetische Folge beschreiben, und warum?', 'Differenzen aufeinanderfolgender Glieder bilden', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 3.2'], 'Die Teilezahlen der Puzzles eines Herstellers sind $b_n = [[o.b1]] \\cdot q^{n-1}$ ($n \\leq 6$, $b_1$ … größtes Puzzle). Das [[o.k]]. Puzzle hat [[o.bk]] Teile. Wie groß ist $q$?', '$q^{[[o.k1]]} = \\frac{[[o.bk]]}{[[o.b1]]}$', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.2'], 'Ein anderer Hersteller hat für jede Puzzlegröße [[o.f]] so viele Teile. Welches Bildungsgesetz gilt für seine Teilezahlen $c_n$?', 'Jedes Glied wird mit demselben Faktor multipliziert.', '[[o.b2A]]')
V = []
for (r1, d, br), (B1, q, k), (f, fn) in grid([(4, 6, 5), (6, 8, 4), (5, 7, 6), (8, 10, 5)], [(4000, 0.5, 5), (3000, 0.5, 4), (5000, 0.4, 3), (8000, 0.5, 5), (2700, 1 / 3, 4)], [(2, 'doppelt'), (3, 'dreimal')]):
    rs = [r1 + d * i for i in range(br)] + [r1 + d * (br - 1) + d + 3, r1 + d * (br - 1) + 2 * d + 1, r1 + d * (br - 1) + 2 * d + 6]
    bk = round(B1 * q ** (k - 1))
    o = dict(tab='; '.join(f'$r_{i + 1} = {v}$' for i, v in enumerate(rs)), b1=B1, k=k, k1=k - 1, bk=bk, f=fn)
    diffs = [rs[i + 1] - rs[i] for i in range(len(rs) - 1)]
    o.update(four('a1', f'bis $n = {br}$, weil bis dorthin die Differenz aufeinanderfolgender Glieder konstant ${d}$ ist; danach ist die Differenz ${diffs[br - 1]}$',
                  [f'bis $n = {br}$, weil bis dorthin der Quotient aufeinanderfolgender Glieder konstant ist', f'bis $n = {br + 1}$, weil bis dorthin die Differenz aufeinanderfolgender Glieder konstant ${d}$ ist',
                   f'bis $n = {len(rs)}$, weil die Teilezahlen immer zunehmen', f'bis $n = {br - 1}$, weil ab dort die Differenz ${d}$ beträgt']))
    qq = lambda v: f'$q = {dm(round(v, 4))}$'
    o.update(four('b1', qq(q), [qq((bk / B1) ** (1 / k)), qq(bk / B1), qq(1 - q if abs(1 - q - q) > 1e-6 else q / 2), qq((B1 / bk) ** (1 / (k - 1)))]))
    cq = dm(round(q, 4))
    c = lambda s: f'$c_n = {s}$'
    o.update(four('b2', c(f'{B1 * f} \\cdot {cq}^{{n-1}}'), [c(f'{B1} \\cdot ({f} \\cdot {cq})^{{n-1}}'), c(f'{B1} \\cdot {cq}^{{{f}(n-1)}}'), c(f'{B1} \\cdot {cq}^{{{f}n-1}}'), c(f'{B1} \\cdot {cq}^{{(n-1)^{f}}}')]))
    V.append(o)
T.write(V)
