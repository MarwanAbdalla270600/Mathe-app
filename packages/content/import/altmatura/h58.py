"""Altmatura BHS – Teil B 2021-PT1, Teile ohne SRDP-Gegenstück: Kinderlieder BAfEP (b, c2, c3), Möbel HAK/HUM (a, b3, c),
Olympische Sommerspiele HTL (b), Schlosspark BAfEP/HTL (a, b2)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, gauss, solve

seed(32558)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kinderlieder (BAfEP)
T = Alt('bhs-2021-PT1-B-BAFEP-kinderlieder', 'kinderlieder-prozentsaetze-kreisdiagramm-mengen', 'Kinderlieder: Prozentsätze, Kreisdiagramm und Mengenoperationen',
        ['teil b', 'prozentrechnung', 'kreisdiagramm', 'mengenlehre', 'venn-diagramm'], grade=10, diff=1, mins=12)
T.context = 'Eine Pädagogin fragt die [[o.N]] Kinder ihrer Gruppe, ob sie die Kinderlieder *[[o.A]]* und *[[o.B]]* kennen. [[o.ab]] Kinder kennen beide Lieder, insgesamt [[o.a]] Kinder kennen *[[o.A]]*, [[o.k]] Kinder kennen keines der beiden Lieder.'
T.mc('b1', ['B-BAFEP 1.1', 'A1 1.4'], 'Wie viel Prozent der Kinder kennen genau eines der beiden Lieder, und wie viel Prozent kennen beide?', 'Genau eines: $N - \\text{beide} - \\text{keines}$', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 1.1', 'A1 1.4'], 'Wie groß ist im Kreisdiagramm der Mittelpunktswinkel des Sektors „kennen genau eines der beiden Lieder“?', 'Anteil mal $360°$', '[[o.b2A]]')
T.mc('c2', ['B-BAFEP 1.1'], '$A$ bzw. $B$ ist die Menge der Kinder, die *[[o.A]]* bzw. *[[o.B]]* kennen. Wie viele Elemente hat die Menge $(A \\cup B) \\setminus (A \\cap B)$?', 'Wer kennt genau ein Lied?', '[[o.c2A]]')
T.mc('c3', ['B-BAFEP 1.1'], 'Mit den Kindern, die beide Lieder kennen, singt die Pädagogin ein neues Lied. $T$ ist die Menge dieser Kinder, $G$ die Menge aller Kinder. Welche Aussage trifft **nicht** zu?', '$T = A \\cap B$', '[[o.c3A]]')
V = []
songs = [('Aramsamsam', 'Backe, backe Kuchen'), ('Alle meine Entchen', 'Hänschen klein'), ('Kuckuck, Kuckuck', 'Summ, summ, summ'), ('Ein Vogel wollte Hochzeit machen', 'Bruder Jakob')]
for (sA, sB), N, ab, a, k in grid(songs, [26, 24, 25, 28, 30], [7, 5, 8, 6], [13, 12, 15, 11], [3, 4, 2, 5]):
    b = N - k - a + ab
    if b <= ab or a <= ab:
        continue
    one = N - ab - k
    o = dict(N=N, A=sA, B=sB, ab=ab, a=a, k=k)
    pc = lambda x: f'{de(round(x / N * 100, 2))} %'
    r = lambda x, y: f'genau eines: {pc(x)}; beide: {pc(y)}'
    o.update(four('b1', r(one, ab), [r(ab, one), r(a + b - ab, ab), r(one - ab, ab), r(N - a, ab)]))
    w = lambda x: f'rund ${dm(round(x / N * 360, 1))}°$'
    o.update(four('b2', w(one), [w(ab), w(k), w(one + ab), w(a), w(b), f'rund ${dm(round(one / N * 100, 1))}°$']))
    o.update(four('c2', f'${one}$', [f'${a + b}$', f'${ab}$', f'${one + k}$', f'${N - ab}$']))
    o.update(four('c3', '$T \\subseteq (G \\setminus B)$', ['$T \\subseteq (A \\cup B)$', '$T \\subseteq (A \\cap B)$', '$T \\not\\subseteq (B \\setminus A)$', '$T \\not\\subseteq (A \\setminus B)$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Möbel (HAK, HUM)
T = Alt('bhs-2021-PT1-B-HAK-möbel', 'moebel-erloesfunktion-grenzkosten-fixkosten-betriebsoptimum-break-even', 'Möbel: Erlösfunktion erkennen, Fixkosten und Grenzkosten, Betriebsoptimum und Preis am Break-even-Point',
        ['teil b', 'kostenfunktion', 'grenzkosten', 'betriebsoptimum', 'break-even-point'], grade=12, diff=2, mins=20, also=['bhs-2021-PT1-B-HUM-möbel'])
T.context = 'Ein Betrieb stellt Möbel her ($x$ … Produktionsmenge in Stück, Kosten und Erlöse in GE).'
T.mc('a1', ['B-HAK 4.1', 'B-HUM 4.1', 'A3 3.4'], 'Welche der folgenden Funktionen kann eine Erlösfunktion sein?', 'Erlös $E(x) = p(x) \\cdot x$ beginnt im Ursprung', '[[o.a1A]]')
T.mc('b3', ['B-HAK 4.4', 'B-HUM 4.4'], 'Die Fixkosten bei der Produktion von Kleiderschränken können um [[o.f]] % reduziert werden. Warum ändert sich die Grenzkostenfunktion dadurch nicht?', 'Ableitung einer Konstanten', '[[o.b3A]]')
T.mc('c1', ['B-HAK 4.1', 'B-HUM 4.1', 'A3 3.3'], 'Für die Kostenfunktion der Kommoden gilt $K_2(x) = 0{,}001 \\cdot x^3 - [[o.q]] \\cdot x^2 + a \\cdot x + [[o.F]]$. Bei [[o.x0]] Stück betragen die Gesamtkosten [[o.K0]] GE. Wie groß ist $a$?', '$K_2([[o.x0]]) = [[o.K0]]$', '[[o.c1A]]')
T.mc('c2', ['B-HAK 4.3', 'B-HUM 4.3'], 'Wo liegt das Betriebsoptimum (mit dem berechneten $a$)?', 'Minimum der Stückkostenfunktion $\\bar{K}(x) = \\frac{K_2(x)}{x}$', '[[o.c2A]]')
T.mc('c3', ['B-HAK 4.2', 'B-HUM 4.2'], 'Der Break-even-Point wird bei einem Verkauf von [[o.xb]] Kommoden erreicht. Wie hoch ist der Preis pro Kommode bei dieser Menge?', 'Erlös = Kosten: $p \\cdot [[o.xb]] = K_2([[o.xb]])$', '[[o.c3A]]')
V = []
for q, F, (x0, K0), xb, f in grid([0.9, 0.6, 0.75, 0.8], [3000, 2500, 4000, 3600], [(100, 35000), (100, 30000), (80, 26000), (120, 40000)], [60, 50, 40, 70], [10, 15, 20]):
    a = (K0 - 0.001 * x0 ** 3 + q * x0 ** 2 - F) / x0
    K = lambda x: 0.001 * x ** 3 - q * x * x + a * x + F
    if a <= 0 or min(K(x + 1) - K(x) for x in range(0, 600)) <= 0:
        continue
    xo = solve(lambda x: 0.002 * x - q - F / x ** 2, 1, 2000)
    o = dict(q=dm(q), F=F, x0=x0, K0=K0, xb=xb, f=f)
    o.update(four('a1', f'$E(x) = -{dm(round(R.choice([0.2, 0.5, 0.8]), 1))} \\cdot x^2 + {R.choice([80, 120, 150])} \\cdot x$',
                  [f'$E(x) = -0{{,}}5 \\cdot x^2 + 100 \\cdot x + 200$', f'$E(x) = 0{{,}}01 \\cdot x^3 - x^2 + 60 \\cdot x + 500$', f'$E(x) = -2 \\cdot x + 300$', f'$E(x) = 0{{,}}5 \\cdot x^2 - 100 \\cdot x$']))
    o.update(four('b3', 'Die Fixkosten sind ein konstanter Summand der Kostenfunktion; beim Ableiten fällt er weg, die Grenzkosten bleiben gleich.',
                  ['Die Grenzkosten hängen nur vom Verkaufspreis ab.', 'Die Fixkosten werden beim Ableiten mit $x$ multipliziert und verschwinden für $x = 0$.', f'Eine Senkung um {f} % ändert alle Kosten um denselben Prozentsatz.', 'Die Grenzkostenfunktion ist immer konstant.']))
    o.update(four('c1', f'$a = {dm(round(a, 2))}$', [f'$a = {dm(round((K0 - F) / x0, 2))}$', f'$a = {dm(round(a + 2 * q * x0, 2))}$', f'$a = {dm(round(K0 / x0, 2))}$', f'$a = {dm(round(a / 2, 2))}$']))
    st = lambda x: f'bei rund ${dm(round(x, 1))}$ Stück'
    o.update(four('c2', st(xo), [st(q / 0.003), st(q / 0.002), st(math.sqrt(F / 0.002)), st(xo * 1.4)]))
    p = K(xb) / xb
    pr = lambda v: f'rund ${dm(round(v, 2))}$ GE pro Stück'
    o.update(four('c3', pr(p), [pr(K(xb)), pr(3 * 0.001 * xb ** 2 - 2 * q * xb + a), pr((K(xb) - F) / xb), pr(K(xb) / (xb + 1) * 0.8)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Olympische Sommerspiele (HTL)
T = Alt('bhs-2021-PT1-B-HTL-olympische sommerspiele 2008 in peking', 'kugelstoss-geschwindigkeitsvektor-abwurfwinkel-flugbahn', 'Kugelstoß: Geschwindigkeitsvektor, Abwurfwinkel und Parabel-Flugbahn',
        ['teil b', 'vektoren', 'trigonometrie', 'quadratische-funktion', 'ableitung'], grade=12, diff=2, mins=12)
T.context = 'Die Flugbahn einer Kugel beim Kugelstoßen wird modellhaft durch $h(x) = a \\cdot x^2 + b \\cdot x + c$ beschrieben ($x$, $h(x)$ in m). An der Stelle $x = 0$ hat die Kugel den Geschwindigkeitsvektor $\\vec{v}_M$, der mit der Waagrechten den Winkel $\\alpha$ einschließt.'
T.mc('b1', ['B-HTL 2.1', 'A2 2.11'], 'Wie lässt sich $\\vec{v}_M$ mithilfe von $\\alpha$ darstellen?', 'Einheitsvektor in Richtung $\\alpha$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.4', 'A4 4.3'], 'Warum gilt $\\tan(\\alpha) = b$?', '$\\vec{v}_M$ liegt auf der Tangente in $x = 0$', '[[o.b2A]]')
T.mc('b3', ['B-HTL 4.4', 'B-HTL 2.1', 'A4 4.3'], 'Für einen Stoß gilt $h(x) = -[[o.a]] \\cdot x^2 + [[o.b]] \\cdot x + [[o.c]]$. Unter welchem Winkel $\\alpha$ wurde die Kugel abgestoßen, und wie weit fliegt sie (bis $h(x) = 0$)?', '$\\alpha = \\arctan(b)$; Nullstelle von $h$', '[[o.b3A]]')
V = []
for a, b, c in grid([0.045, 0.05, 0.04, 0.055, 0.06], [0.75, 0.8, 0.9, 0.7, 0.85], [2, 2.1, 1.9, 2.2]):
    al = math.degrees(math.atan(b))
    w = (b + math.sqrt(b * b + 4 * a * c)) / (2 * a)
    o = dict(a=dm(a), b=dm(b), c=dm(c))
    v = lambda x, y: f'$\\vec{{v}}_M = |\\vec{{v}}_M| \\cdot \\begin{{pmatrix}} {x} \\\\ {y} \\end{{pmatrix}}$'
    o.update(four('b1', v('\\cos(\\alpha)', '\\sin(\\alpha)'), [v('\\sin(\\alpha)', '\\cos(\\alpha)'), v('\\cos(\\alpha)', '\\tan(\\alpha)'), v('\\sin(\\alpha)', '\\tan(\\alpha)'), v('-\\sin(\\alpha)', '\\cos(\\alpha)')]))
    o.update(four('b2', 'Die Steigung der Tangente in $x = 0$ ist $h\'(0) = 2a \\cdot 0 + b = b$, und die Steigung einer Geraden ist $\\tan$ ihres Steigungswinkels.',
                  ['Weil $h(0) = b$ die Abwurfhöhe ist.', 'Weil $\\alpha$ der Winkel im Scheitelpunkt der Parabel ist.', 'Weil $h\'(0) = 2a$ gilt und $a$ und $b$ gleich groß sind.', 'Weil $\\tan(\\alpha) = \\frac{|\\vec{v}_M|}{b}$ gilt.']))
    r = lambda x, y: f'$\\alpha \\approx {dm(round(x, 1))}°$; rund ${dm(round(y, 2))}$ m'
    o.update(four('b3', r(al, w), [r(math.degrees(math.atan(1 / b)), w), r(al, b / a), r(al, b / (2 * a)), r(math.degrees(math.atan(2 * a)), w)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Schlosspark (BAfEP, HTL)
T = Alt('bhs-2021-PT1-B-BAFEP-schlosspark', 'schlosspark-blumenbeet-cosinussatz-kosten-polynom-4-punkte', 'Schlosspark: dreieckiges Blumenbeet (Cosinussatz, Kosten) und Polynom 3. Grades durch 4 Punkte',
        ['teil b', 'cosinussatz', 'flaecheninhalt-dreieck', 'polynomfunktion', 'gleichungssystem'], grade=11, diff=2, mins=15, also=['bhs-2021-PT1-B-HTL-schlosspark'])
T.context = 'In einem Schlosspark werden Blumenbeete angelegt.'
T.mc('a1', ['B-BAFEP 2.2', 'B-HTL 2.1', 'A2 2.11'], 'Ein dreieckiges Blumenbeet ist gleichschenkelig mit den Schenkeln $[[o.L]]$ m und den Basiswinkeln $[[o.w]]°$. Wie lang ist die Basis $s$?', '$s^2 = [[o.L]]^2 + [[o.L]]^2 - 2 \\cdot [[o.L]]^2 \\cdot \\cos(\\gamma)$ mit dem Winkel an der Spitze', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 2.2', 'A2 2.11'], 'Das Abdecken mit Vlies kostet € [[o.pr]] pro m². Wie hoch sind die Kosten für dieses Beet?', '$A = \\frac{1}{2} \\cdot [[o.L]]^2 \\cdot \\sin(\\gamma)$', '[[o.a2A]]')
T.mc('b2', ['B-BAFEP 4.1', 'B-HTL 3.3', 'A3 3.3'], 'Die Grenze zwischen Rosen und Tulpen in einem rechteckigen Beet wird durch $f(x) = a x^3 + b x^2 + c x + d$ beschrieben; die Punkte [[o.pts]] liegen auf dem Graphen. Welche Koeffizienten hat $f$?', 'Lineares Gleichungssystem mit 4 Gleichungen', '[[o.b2A]]')
V = []
for (L, w), pr, ys in grid([(10, 70), (8, 65), (12, 72), (9, 75), (11, 68)], [1.42, 1.25, 1.6, 1.85], [(0.8, 2.7, 3.7, 2.3), (0.6, 2.4, 3.5, 2.6), (1.0, 2.9, 3.6, 2.0), (0.7, 2.2, 3.4, 2.9), (0.9, 2.5, 3.9, 2.4)]):
    g = 180 - 2 * w
    s = math.sqrt(2 * L * L - 2 * L * L * math.cos(math.radians(g)))
    Ar = 0.5 * L * L * math.sin(math.radians(g))
    xs = [3, 5, 7, 9]
    A, B, C, D = gauss([[x ** 3, x * x, x, 1] for x in xs], list(ys))
    o = dict(L=L, w=w, pr=de(pr), pts=', '.join(f'$({x} \\mid {dm(y)})$' for x, y in zip(xs, ys)))
    m = lambda v: f'rund ${dm(round(v, 2))}$ m'
    o.update(four('a1', m(s), [m(math.sqrt(2 * L * L - 2 * L * L * math.cos(math.radians(w)))), m(2 * L * math.cos(math.radians(g))), m(math.sqrt(2) * L), m(L * math.sin(math.radians(g)) * 2)]))
    e = lambda v: f'€ {de(round(v, 2))}'
    o.update(four('a2', e(Ar * pr), [e(L * L * math.sin(math.radians(g)) * pr), e(0.5 * L * L * math.sin(math.radians(w)) * pr), e(0.5 * L * L * pr), e(Ar / pr)]))
    cf = lambda a, b, c, d: f'$a \\approx {dm(round(a, 4))}$, $b \\approx {dm(round(b, 3))}$, $c \\approx {dm(round(c, 3))}$, $d \\approx {dm(round(d, 3))}$'
    o.update(four('b2', cf(A, B, C, D), [cf(-A, -B, -C, -D), cf(A, B, C, ys[0]), cf(D / 100, C / 10, B, A), cf(A * 2, B, C, D - 1)]))
    V.append(o)
T.write(V)
