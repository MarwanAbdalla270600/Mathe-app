"""Altmatura BHS – Teil B 2021-PT2, Teile ohne SRDP-Gegenstück: Grundstücke BAfEP (a, b), Kino BAfEP (a1, c), Kartenhaus BAfEP (a3, b),
Zinsentwicklung HAK/HUM (b), Förderband HTL (c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, gauss

seed(32861)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


eur = lambda v: f'€ {et(round(v, 2), 2)}'


def eu2(v):
    return dm(round(v, 2)) if v % 1 else f'{int(v):,}'.replace(',', '\\,')

# ---------------------------------------------------------------- Grundstücke (BAfEP)
T = Alt('bhs-2021-PT2-B-BAFEP-grundstücke', 'grundstuecke-groesster-winkel-cosinussatz-flaeche-polynomgrenze', 'Grundstücke: größter Winkel, Cosinussatz, Fläche und neue Grenze als Polynom 3. Grades',
        ['teil b', 'cosinussatz', 'pythagoras', 'flaecheninhalt-dreieck', 'polynomfunktion', 'integral'], grade=11, diff=2, mins=20)
T.context = 'Ein dreieckiges Grundstück hat die Seitenlängen [[o.a]] m, [[o.b]] m und [[o.c]] m. $\\alpha$ ist der Winkel, der der Seite mit [[o.c]] m gegenüberliegt.'
T.mc('a1', ['B-BAFEP 2.2', 'A2 2.11'], 'Warum ist $\\alpha$ der größte Winkel, und warum ist er kein rechter Winkel?', 'Größter Winkel liegt der längsten Seite gegenüber; Pythagoras prüfen', '[[o.a1A]]')
T.mc('a3', ['B-BAFEP 2.2', 'A2 2.11'], 'Wie groß ist $\\alpha$, und wie groß ist der Flächeninhalt des Grundstücks?', '$c^2 = a^2 + b^2 - 2ab\\cos(\\alpha)$; $A = \\frac{1}{2} a b \\sin(\\alpha)$', '[[o.a3A]]')
T.mc('b2', ['B-BAFEP 4.1', 'A3 3.3'], 'Bei einem anderen Grundstück verläuft die alte Grenze geradlinig vom Ursprung zu $C = ([[o.xC]] \\mid [[o.yC]])$. Die neue Grenze verläuft über $P_1 = ([[o.x1]] \\mid [[o.y1]])$ und $P_2 = ([[o.x2]] \\mid [[o.y2]])$ und wird durch $f(x) = a x^3 + b x^2 + c x + d$ beschrieben. Welche Koeffizienten hat $f$?', '4 Bedingungen: $f(0) = 0$, $f([[o.x1]]) = [[o.y1]]$, …', '[[o.b2A]]')
T.mc('b3', ['B-BAFEP 4.1', 'A4 4.6'], 'Die Fläche zwischen alter und neuer Grenze kommt zum Grundstück dazu. Um wie viele m² nimmt der Flächeninhalt zu?', '$\\int_0^{[[o.xC]]} (g(x) - f(x))\\,dx$ mit der alten Grenze $g$', '[[o.b3A]]')
V = []
for (a, b, c), (x1, y1, x2, y2, xC, yC) in grid([(18.44, 16.49, 25.06), (15.2, 13.8, 21.1), (20.5, 17.3, 27.4), (12.6, 14.9, 20.3), (22.1, 19.4, 30.2), (16.0, 11.5, 22.8), (19.7, 21.3, 31.0)],
                                              [(12, 2, 18, 6, 22, 12), (10, 2, 16, 5, 20, 11), (14, 3, 20, 7, 25, 14), (8, 1, 14, 4, 18, 10), (9, 2, 15, 6, 20, 13)]):
    al = math.degrees(math.acos((a * a + b * b - c * c) / (2 * a * b)))
    if abs(al - 90) < 0.8:
        continue
    A = 0.5 * a * b * math.sin(math.radians(al))
    o = dict(a=de(a), b=de(b), c=de(c), x1=x1, y1=y1, x2=x2, y2=y2, xC=xC, yC=yC)
    pyth = f'${dm(a)}^2 + {dm(b)}^2 \\approx {dm(round(a * a + b * b, 2))} \\neq {dm(round(c * c, 2))} \\approx {dm(c)}^2$'
    o.update(four('a1', f'$\\alpha$ liegt der längsten Seite gegenüber; {pyth}, daher kein rechter Winkel.',
                  [f'$\\alpha$ liegt der kürzesten Seite gegenüber; {pyth}, daher kein rechter Winkel.', f'$\\alpha$ liegt der längsten Seite gegenüber; ${dm(a)} + {dm(b)} \\neq {dm(c)}$, daher kein rechter Winkel.',
                   '$\\alpha$ ist der größte Winkel, weil das Dreieck stumpfwinkelig ist; ein rechter Winkel ist daher ausgeschlossen.', f'$\\alpha$ liegt der längsten Seite gegenüber; weil ${dm(c)} < {dm(round(a + b, 2))}$ gilt, ist $\\alpha$ kein rechter Winkel.']))
    r = lambda x, y: f'$\\alpha \\approx {dm(round(x, 2))}°$; rund ${dm(round(y, 2))}$ m²'
    o.update(four('a3', r(al, A), [r(al, a * b * math.sin(math.radians(al))), r(180 - al, A), r(al, 0.5 * a * b), r(math.degrees(math.acos((a * a + c * c - b * b) / (2 * a * c))), A)]))
    co = gauss([[x ** 3, x * x, x, 1] for x in (0, x1, x2, xC)], [0, y1, y2, yC])
    f = lambda x: co[0] * x ** 3 + co[1] * x * x + co[2] * x + co[3]
    if min(f(x / 10) for x in range(1, xC * 10)) < -0.01:
        continue
    cf = lambda p, q, s: f'$a \\approx {dm(round(p, 5))}$, $b \\approx {dm(round(q, 4))}$, $c \\approx {dm(round(s, 4))}$, $d = 0$'
    o.update(four('b2', cf(*co[:3]), [cf(-co[0], -co[1], -co[2]), cf(co[0], co[1], yC / xC), cf(co[2], co[1], co[0]), cf(co[0] * 2, co[1], co[2])]))
    inc = simpson(lambda x: yC / xC * x - f(x), 0, xC)
    m = lambda v: f'um rund ${dm(round(v, 2))}$ m²'
    o.update(four('b3', m(inc), [m(simpson(f, 0, xC)), m(xC * yC / 2), m(inc * 2), m(xC * yC / 2 + inc)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kino (BAfEP)
T = Alt('bhs-2021-PT2-B-BAFEP-kino', 'kino-mengen-beschreiben-ticket-gleichungssystem', 'Kino: Mengen beschreiben und Ticketanzahlen mit einem Gleichungssystem bestimmen',
        ['teil b', 'mengenlehre', 'gleichungssystem', 'prozentrechnung'], grade=10, diff=1, mins=12)
T.context = 'Ein Kino zeigt einen Film gleichzeitig in 3 Sälen.'
T.mc('a1', ['B-BAFEP 1.1', 'A1 1.1'], '$K$, $P$, $V$ sind die Mengen der Personen, die für das Kinoticket, das Parkticket bzw. die Verpflegung Geld ausgeben. Was beschreibt die Menge $[[o.set]]$?', 'Mengenoperationen übersetzen', '[[o.a1A]]')
T.mc('c1', ['B-BAFEP 4.1', 'A2 2.6'], 'Im Saal X (Standard) kostet ein Ticket € [[o.pX]], im Saal Y (3D) € [[o.pY]], im Saal Z (Director’s Cut) € [[o.pZ]]. Insgesamt wurden [[o.N]] Tickets verkauft und € [[o.E]] eingenommen; für Saal Z wurden [[o.pc]] % mehr Tickets als für Saal X verkauft. Welches Gleichungssystem beschreibt die Ticketanzahlen $x$, $y$, $z$?', 'Anzahl, Einnahmen und Verhältnis Z zu X', '[[o.c1A]]')
T.mc('c2', ['B-BAFEP 4.1', 'A2 2.6'], 'Wie viele Tickets wurden für die Säle X, Y und Z verkauft?', 'Gleichungssystem lösen', '[[o.c2A]]')
V = []
sets = [('K \\setminus (P \\cup V)', 'die Personen, die nur für das Kinoticket Geld ausgeben'), ('K \\cap P', 'die Personen, die sowohl für das Kinoticket als auch für das Parkticket Geld ausgeben'),
        ('K \\cup P', 'die Personen, die für das Kinoticket oder für das Parkticket (oder für beides) Geld ausgeben'), ('(K \\cap V) \\setminus P', 'die Personen, die für Kinoticket und Verpflegung, aber nicht für das Parkticket Geld ausgeben')]
for si, (pX, pY, pZ), (x, pc), y in grid([0, 1, 2, 3], [(14.8, 17, 19.3), (12.5, 15, 16.9), (13.9, 16.5, 18.2)], [(32, 25), (40, 25), (20, 50), (30, 20), (25, 40)], [48, 36, 55, 42]):
    z = x * (1 + pc / 100)
    if z % 1:
        continue
    z = int(z)
    N = x + y + z
    E = round(pX * x + pY * y + pZ * z, 2)
    s, ok = sets[si]
    o = dict(set=s, pX=et(pX, 2), pY=et(pY, 2), pZ=et(pZ, 2), N=N, E=et(E, 2), pc=pc)
    o.update(four('a1', ok, [d for _, d in sets if d != ok] + ['die Personen, die für alle drei Bereiche Geld ausgeben']))
    k = dm(1 + pc / 100)
    gs = lambda r: '; '.join(f'${e}$' for e in r)
    o.update(four('c1', gs([f'x + y + z = {N}', f'{dm(pX)} x + {dm(pY)} y + {dm(pZ)} z = {eu2(E)}', f'z = {k} \\cdot x']),
                  [gs([f'x + y + z = {N}', f'{dm(pX)} x + {dm(pY)} y + {dm(pZ)} z = {eu2(E)}', f'x = {k} \\cdot z']), gs([f'x + y + z = {N}', f'{dm(pX)} x + {dm(pY)} y + {dm(pZ)} z = {eu2(E)}', f'z = x + {dm(pc / 100)}']),
                   gs([f'x + y + z = {eu2(E)}', f'{dm(pX)} x + {dm(pY)} y + {dm(pZ)} z = {N}', f'z = {k} \\cdot x']), gs([f'x + y + z = {N}', f'{dm(pX)} x + {dm(pY)} y + {dm(pZ)} z = {eu2(E)}', f'z = {dm(pc / 100)} \\cdot x'])]))
    t = lambda a, b, c: f'X: {a}, Y: {b}, Z: {c}'
    o.update(four('c2', t(x, y, z), [t(z, y, x), t(y, x, z), t(x, z, y), t(x + 4, y - 9, z + 5)]))
    V.append(o)

T.write(V)

# ---------------------------------------------------------------- Kartenhaus (BAfEP)
T = Alt('bhs-2021-PT2-B-BAFEP-kartenhaus', 'kartenhaus-zusatzkarten-gesamtanzahl-hoechstes-stockwerk', 'Kartenhaus: zusätzliche Karten, Gesamtanzahl und größtmögliche Stockwerksanzahl',
        ['teil b', 'folgen', 'arithmetische-folge', 'quadratische-gleichung'], grade=11, diff=2, mins=12)
T.context = 'Für ein $n$-stöckiges Kartenhaus benötigt man insgesamt $s_n = \\frac{3 \\cdot n \\cdot (n + 1)}{2} - n$ Karten; im untersten Stockwerk stehen $n$ Dreiecke aus je 2 schrägen Karten, dazwischen liegen $n - 1$ waagrechte Karten.'
T.mc('a3', ['B-BAFEP 3.2', 'A3 3.2'], 'Ein [[o.n1]]-stöckiges Kartenhaus soll zu einem [[o.n2]]-stöckigen erweitert werden. Wie viele zusätzliche Karten werden benötigt?', '$s_{[[o.n2]]} - s_{[[o.n1]]}$', '[[o.a3A]]')
T.mc('b1', ['B-BAFEP 3.2', 'A3 3.2'], 'Wie viele Karten benötigt man für ein [[o.m]]-stöckiges Kartenhaus?', 'In die Formel einsetzen', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.2', 'A2 2.6'], 'Jemand hat [[o.k]] vollständige Kartensets zu je [[o.c]] Karten. Wie viele Stockwerke kann das Kartenhaus höchstens haben?', '$s_n \\leq [[o.K]]$ lösen, abrunden', '[[o.b2A]]')
V = []
s = lambda n: 3 * n * (n + 1) // 2 - n
for n1, m, (k, c) in grid([24, 15, 19, 30, 12, 27], [50, 40, 60, 35, 45], [(3, 32), (4, 52), (2, 52), (5, 32), (6, 52)]):
    n2 = n1 + 1
    K = k * c
    nmax = max(n for n in range(1, 200) if s(n) <= K)
    o = dict(n1=n1, n2=n2, m=m, k=k, c=c, K=K)
    kk = lambda v: f'${v}$ Karten'
    o.update(four('a3', kk(s(n2) - s(n1)), [kk(3 * n2), kk(2 * n2), kk(3 * n2 - 2), kk(s(n2))]))
    o.update(four('b1', kk(s(m)), [kk(3 * m * (m + 1) // 2), kk(3 * m * m - m), kk(s(m) + m), kk(s(m - 1))]))
    st = lambda v: f'${v}$ Stockwerke'
    o.update(four('b2', st(nmax), [st(nmax + 1), st(nmax - 1), st(int(math.sqrt(K))), st(K // 3)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Zinsentwicklung (HAK, HUM)
T = Alt('bhs-2021-PT2-B-HAK-zinsentwicklung', 'tilgungsplan-zinssatzaenderung-pruefen-zeile-ergaenzen', 'Tilgungsplan: Zinssatzänderung nachweisen und fehlende Werte ergänzen',
        ['teil b', 'tilgungsplan', 'zinssatz', 'annuitaet'], grade=12, diff=2, mins=10, also=['bhs-2021-PT2-B-HUM-zinsentwicklung'])
T.context = 'Ausschnitt aus einem Tilgungsplan (Annuität jeweils € [[o.A]]): Restschuld zu Beginn € [[o.K]]; Jahr 1: Zinsanteil € [[o.z1]], Restschuld € [[o.r1]]; Jahr 2: Zinsanteil € [[o.z2]], Restschuld € [[o.r2]]; Jahr 3: Zinsanteil € [[o.z3]].'
T.mc('b1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Hat sich der Zinssatz innerhalb der 3 Jahre verändert?', 'Zinsanteil durch Restschuld des Vorjahres', '[[o.b1A]]')
T.mc('b2', ['B-HAK 3.4', 'B-HUM 3.3'], 'Welche Werte fehlen in Jahr 3 (Tilgungsanteil, Restschuld)?', 'Tilgung = Annuität − Zinsen', '[[o.b2A]]')
V = []
pc = lambda v: f'{de(round(v * 100, 2))} %'
for K, A, (i1, i3) in grid([50000, 40000, 60000, 45000, 36000], [7000, 6000, 8000, 5500], [(0.042, 0.035), (0.03, 0.04), (0.05, 0.045), (0.036, 0.028), (0.025, 0.025), (0.04, 0.04)]):
    z1 = round(K * i1, 2); r1 = round(K - (A - z1), 2)
    z2 = round(r1 * i1, 2); r2 = round(r1 - (A - z2), 2)
    z3 = round(r2 * i3, 2); t3 = round(A - z3, 2); r3 = round(r2 - t3, 2)
    if z1 >= A:
        continue
    o = dict(A=et(A, 2), K=et(K, 2), z1=et(z1, 2), r1=et(r1, 2), z2=et(z2, 2), r2=et(r2, 2), z3=et(z3, 2))
    if i1 == i3:
        ok = f'Nein: $\\frac{{{eu2(z1)}}}{{{eu2(K)}}} = \\frac{{{eu2(z2)}}}{{{eu2(r1)}}} = \\frac{{{eu2(z3)}}}{{{eu2(r2)}}} \\approx {dm(i1)}$, der Zinssatz beträgt immer {pc(i1)}.'
        wr = [f'Ja: im 3. Jahr beträgt der Zinssatz {pc(z3 / r1)}.', f'Ja: der Zinsanteil sinkt jedes Jahr, also sinkt auch der Zinssatz.', f'Nein: die Annuität bleibt gleich, daher bleibt auch der Zinssatz gleich.', f'Ja: im 2. Jahr beträgt der Zinssatz {pc(z2 / K)}.']
    else:
        ok = f'Ja: in den Jahren 1 und 2 beträgt der Zinssatz {pc(i1)}, im 3. Jahr $\\frac{{{eu2(z3)}}}{{{eu2(r2)}}} \\approx {dm(i3)}$, also {pc(i3)}.'
        wr = [f'Nein: der Zinssatz beträgt immer {pc(i1)}.', f'Nein: die Annuität bleibt gleich, daher bleibt auch der Zinssatz gleich.', f'Ja: im 3. Jahr beträgt der Zinssatz {pc(z3 / r1)}.', f'Ja: der Zinssatz steigt jedes Jahr um {pc(abs(i3 - i1))}.']
    o.update(four('b1', ok, wr))
    r = lambda a, b: f'Tilgungsanteil {eur(a)}, Restschuld {eur(b)}'
    o.update(four('b2', r(t3, r3), [r(z3, r2 - z3), r(t3, r2 + t3), r(A - z2, r2 - (A - z2)), r(t3, r3 - z3)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Förderband (HTL)
T = Alt('bhs-2021-PT2-B-HTL-förderband', 'foerderband-verschiebung-gesamtlaenge-bogenlaenge', 'Förderband: verschobener Graph und Gesamtlänge mit Bogenlänge',
        ['teil b', 'verschiebung', 'bogenlaenge', 'polynomfunktion', 'integral'], grade=12, diff=2, mins=12)
T.context = 'Ein Förderband verläuft bis $P = (0 \\mid [[o.y0]])$ waagrecht, steigt dann entlang $h(x) = [[o.y0]] + [[o.H]] \\cdot \\left(3 \\cdot \\left(\\frac{x}{[[o.L]]}\\right)^2 - 2 \\cdot \\left(\\frac{x}{[[o.L]]}\\right)^3\\right)$ bis $Q = ([[o.L]] \\mid [[o.y1]])$, verläuft dann [[o.w]] m waagrecht bis $R$ und steigt danach entlang $h_1$ bis $S$ ($x$, $h(x)$ in m). Der Graph von $h_1$ entsteht durch Verschiebung des Graphen von $h$.'
T.mc('c1', ['B-HTL 3.3', 'A3 3.4'], 'Welche Gleichung hat $h_1$?', '$h_1$ beginnt in $R = ([[o.xR]] \\mid [[o.y1]])$', '[[o.c1A]]')
T.mc('c2', ['B-HTL 4.5', 'A4 4.6'], 'Wie lang ist das Förderband von $P$ bis $S$?', '$L = 2 \\cdot \\int_0^{[[o.L]]} \\sqrt{1 + (h\'(x))^2}\\,dx + [[o.w]]$', '[[o.c2A]]')
V = []
for y0, H, L, w in grid([1, 0.5, 1.5, 2], [1, 1.5, 0.8, 2, 1.2], [8, 10, 6, 12], [4, 3, 5]):
    y1 = y0 + H
    xR = L + w
    hp = lambda x: H * (6 * x / L ** 2 - 6 * x * x / L ** 3)
    bl = simpson(lambda x: math.sqrt(1 + hp(x) ** 2), 0, L)
    o = dict(y0=dm(y0), H=dm(H), L=L, y1=dm(y1), w=w, xR=xR)
    hh = lambda a, b: f'$h_1(x) = h(x {a}) {b}$'
    o.update(four('c1', hh(f'- {xR}', f'+ {dm(H)}'), [hh(f'- {xR}', f'- {dm(H)}'), hh(f'- {w}', f'- {dm(H)}'), hh(f'+ {w}', f'+ {dm(H)}'), hh(f'+ {xR}', f'+ {dm(H)}')]))
    m = lambda v: f'rund ${dm(round(v, 2))}$ m'
    o.update(four('c2', m(2 * bl + w), [m(2 * L + w), m(bl + w), m(2 * bl), m(2 * math.hypot(L, H) + w + 0.3)]))
    V.append(o)
T.write(V)
