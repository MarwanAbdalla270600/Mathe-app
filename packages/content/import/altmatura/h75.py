"""Altmatura BHS – Teil B 2023-PT2, Teile ohne SRDP-Gegenstück: Schreibtischlampen HTL (b2, b3), Spirometrie HTL (b, c),
Online-Shopping HAK (c), Reiseverhalten HTL (a3, c), Nähmaschine HTL (a, b2); Gewinnspiele und Keramik im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et

seed(33475)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def corr(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


vec = lambda v: '\\begin{pmatrix} ' + ' \\\\ '.join(dm(x) for x in v) + ' \\end{pmatrix}'

# ---------------------------------------------------------------- Schreibtischlampen (HTL)
T = Alt('bhs-2023-PT2-B-HTL-schreibtischlampen', 'schreibtischlampe-gelenkarme-abstand-hoehe-trigonometrie', 'Schreibtischlampe mit Gelenkarmen: Abstand und Höhe des Lampenkopfs',
        ['teil b', 'cosinussatz', 'trigonometrie', 'hoehe'], grade=11, diff=2, mins=10)
T.context = 'Eine Schreibtischlampe besteht aus zwei geraden Armen. Arm $a$ beginnt im Fußpunkt $A$ auf der Tischplatte und schließt mit ihr den stumpfen Winkel $\\alpha$ ein. Arm $b$ schließt im Gelenk mit Arm $a$ den Winkel $\\beta$ ein und knickt zurück, sodass sein Ende $L$ (Lampenkopf) höher liegt als das Gelenk. Es gilt $a = [[o.a]]$ cm, $b = [[o.b]]$ cm, $\\alpha = [[o.al]]°$ und $\\beta = [[o.be]]°$.'
T.mc('b2', ['B-HTL 2.1', 'A2 2.11'], 'Wie lang ist die Strecke $\\overline{AL}$?', 'Cosinussatz im Dreieck $A$, Gelenk, $L$', '[[o.b2A]]')
T.mc('b3', ['B-HTL 2.1', 'A2 2.11'], 'In welcher Höhe $h$ über der Tischplatte befindet sich $L$?', 'Arm $b$ ist um $\\alpha + \\beta - 180°$ gegen die Waagrechte geneigt.', '[[o.b3A]]')
V = []
for a, b, al, be in grid([36, 32, 40, 30], [30, 28, 34, 25], [110, 105, 115, 120], [100, 95, 105, 90]):
    if not 0 < al + be - 180 < 90:
        continue
    AL = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(be)))
    h = a * math.sin(math.radians(al)) + b * math.sin(math.radians(al + be - 180))
    o = dict(a=a, b=b, al=al, be=be)
    m = lambda v: f'rund ${dm(round(v, 2))}$ cm'
    o.update(four('b2', m(AL), [m(math.sqrt(a * a + b * b + 2 * a * b * math.cos(math.radians(be)))), m(math.sqrt(a * a + b * b - a * b)), m(a + b), m(math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(al))))]))
    o.update(four('b3', m(h), [m(a * math.sin(math.radians(al)) + b * math.cos(math.radians(al + be - 180))), m(a * math.cos(math.radians(al - 90)) + b), m(a * math.sin(math.radians(al))), m(h + b * 0.3)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Spirometrie (HTL)
T = Alt('bhs-2023-PT2-B-HTL-spirometrie', 'spirometrie-ausatmen-parabel-verschieben-einheit-druckabfall', 'Spirometrie: Ausatem-Parabel durch Verschieben und Spiegeln, Einheit einer Konstanten und Druckabfall',
        ['teil b', 'quadratische-funktion', 'verschiebung', 'spiegelung', 'einheiten', 'potenzfunktion'], grade=11, diff=2, mins=12)
T.context = 'Bei der Spirometrie wird die Durchflussrate $Q$ (in L/s) beim Ein- und Ausatmen gemessen.'
T.mc('b1', ['B-HTL 3.2'], 'Beim Einatmen gilt $Q_{\\text{ein}}(t) = -[[o.k]] \\cdot \\left(t - [[o.m]]\\right)^2 + [[o.H]]$ für $0 \\leq t \\leq [[o.T]]$ ($t$ in s). Der Graph von $Q_{\\text{aus}}$ entsteht durch Verschiebung nach rechts und Spiegelung an der horizontalen Achse, wobei $Q_{\\text{ein}}([[o.T]]) = Q_{\\text{aus}}([[o.T]])$ gilt. Wie lautet $Q_{\\text{aus}}$?', 'Nullstelle bei $t = [[o.T]]$ bleibt gemeinsam; Scheitel rückt um $[[o.T]]$ nach rechts.', '[[o.b1A]]')
T.mc('c1', ['A1 1.4'], 'Für die Durchflussrate gilt $Q = \\frac{r^4}{k \\cdot \\ell} \\cdot \\Delta p$ ($Q$ in L/s, $r$ und $\\ell$ in dm, $\\Delta p$ in Pa). Welche Einheit hat $k$?', '$1$ L $= 1$ dm³; nach $k$ umformen', '[[o.c1A]]')
T.mc('c2', ['B-HTL 3.2', 'A1 1.4'], 'Der Radius des Rohres wird um [[o.p]] % kleiner, die Durchflussrate und alle anderen Größen bleiben gleich. Um wie viel Prozent ändert sich der Druckabfall $\\Delta p$?', '$\\Delta p$ ist indirekt proportional zu $r^4$.', '[[o.c2A]]')
fr = {1.5: '\\frac{3}{2}', 2: '2', 2.5: '\\frac{5}{2}', 1.25: '\\frac{5}{4}'}
V = []
for m, H, p in grid([1.5, 2, 2.5, 1.25], [1, 1.2, 0.8, 1.5], [12, 10, 15, 8, 20]):
    Tt = 2 * m
    k = H / m ** 2
    kk = {(1.5, 1): '\\frac{4}{9}'}.get((m, H), dm(round(k, 4)))
    o = dict(k=kk, m=fr[m], H=dm(H), T=dm(Tt), p=p)
    Qa = lambda s, c, v: f'$Q_{{\\text{{aus}}}}(t) = {s}{kk} \\cdot \\left(t - {c}\\right)^2 {v}$'
    m3 = dm(m + Tt)
    o.update(four('b1', Qa('', m3, f'- {dm(H)}'), [Qa('-', m3, f'+ {dm(H)}'), Qa('', dm(m + m), f'- {dm(H)}'), Qa('', m3, f'+ {dm(H)}'), Qa('', dm(m), f'- {dm(H)}')]))
    o.update(four('c1', 'Pascalsekunden ($\\mathrm{Pa} \\cdot \\mathrm{s}$)', ['$\\mathrm{Pa} / \\mathrm{s}$', '$\\mathrm{s} / \\mathrm{Pa}$', '$\\mathrm{dm} \\cdot \\mathrm{Pa}$', '$\\mathrm{Pa} \\cdot \\mathrm{s} / \\mathrm{dm}$']))
    f = 1 / (1 - p / 100) ** 4
    pc = lambda v: f'um rund ${dm(round(v, 1))}\\,\\%$ größer'
    o.update(four('c2', pc((f - 1) * 100), [pc(4 * p), pc((1 / (1 - p / 100) - 1) * 100), pc((1 - (1 - p / 100) ** 4) * 100), pc((1 / (1 - p / 100) ** 2 - 1) * 100)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Online-Shopping (HAK)
T = Alt('bhs-2023-PT2-B-HAK-online shopping', 'online-shopping-vierfeldertafel-bedingte-wahrscheinlichkeit', 'Online-Shopping: Vierfeldertafel und bedingte Wahrscheinlichkeit',
        ['teil b', 'vierfeldertafel', 'bedingte-wahrscheinlichkeit'], grade=11, diff=1, mins=6)
T.context = 'In einer Altersgruppe sind [[o.o]] % Online-Shopper, [[o.m]] % sind männlich und [[o.mo]] % sind männlich und Online-Shopper.'
T.mc('c1', ['B-HAK 5.1', 'A5 5.3'], 'Wie groß ist der Anteil der weiblichen Personen, die keine Online-Shopper sind?', 'Vierfeldertafel: Summen ergänzen', '[[o.c1A]]')
T.mc('c2', ['B-HAK 5.1', 'A5 5.3'], 'Eine zufällig ausgewählte Person dieser Altersgruppe ist männlich. Wie groß ist die Wahrscheinlichkeit, dass sie Online-Shopper ist?', '$P(O \\mid M) = \\frac{P(O \\cap M)}{P(M)}$', '[[o.c2A]]')
V = []
for o_, m, mo in grid([81, 75, 68, 88, 72], [51, 49, 53, 48], [39, 41, 36, 44, 34]):
    if not (mo < m and mo < o_ and o_ - mo < 100 - m and 100 - m - (o_ - mo) > 0):
        continue
    fn = 100 - m - (o_ - mo)
    o = dict(o=o_, m=m, mo=mo)
    pc = lambda v: f'${dm(round(v, 2))}\\,\\%$'
    o.update(four('c1', pc(fn), [pc(m - mo), pc(o_ - mo), pc(100 - o_), pc(100 - m), pc(fn + 10)]))
    o.update(four('c2', pc(mo / m * 100), [pc(mo), pc(mo / o_ * 100), pc(o_ * m / 100), pc((o_ - mo) / (100 - m) * 100), pc(m / o_ * 100)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Reiseverhalten (HTL)
T = Alt('bhs-2023-PT2-B-HTL-reiseverhalten', 'reisedauer-korrelationskoeffizient-vertrauensbereich-sigma-n', 'Reiseverhalten: Korrelationskoeffizient deuten und Vertrauensbereich rückwärts auswerten',
        ['teil b', 'korrelation', 'regression', 'konfidenzintervall'], grade=13, diff=2, mins=8)
T.context = 'Im Rahmen verschiedener Studien wurde das Reiseverhalten untersucht.'
T.mc('a3', ['B-HTL 5.4'], 'Die durchschnittliche Reisedauer (Jahr | Tage): [[o.tab]] wird durch eine lineare Funktion $g$ modelliert. Wie lautet der Korrelationskoeffizient, und was folgt daraus?', 'Je näher $|r|$ bei 1 liegt, desto besser passt ein linearer Zusammenhang.', '[[o.a3A]]')
T.mc('c1', ['B-HTL 5.3'], 'Die Anzahl der Busreisenden ist normalverteilt mit der Standardabweichung $\\sigma$. Aus einer Stichprobe vom Umfang $n$ ergab sich der Vertrauensbereich $\\bar{x} \\pm [[o.z]] \\cdot \\frac{\\sigma}{\\sqrt{n}} = \\lbrack [[o.lo]];\\ [[o.hi]] \\rbrack$. Welche Kombination aus $\\sigma$ und $n$ ist möglich?', 'Halbe Breite $= [[o.z]] \\cdot \\frac{\\sigma}{\\sqrt{n}}$', '[[o.c1A]]')
base = [16.1, 14.4, 13.3, 13, 12.1]
years = [1999, 2003, 2007, 2011, 2015]
V = []
for dy, (z, s, n, c) in grid([0, 0.2, -0.3, 0.4, -0.2], [(2.5, 6, 9, 45), (2, 8, 16, 60), (3, 5, 25, 30), (2.5, 4, 16, 50), (2, 9, 9, 70)]):
    ys = [round(v + (dy if i in (1, 3) else 0), 1) for i, v in enumerate(base)]
    r = corr([y - 1999 for y in years], ys)
    w = z * s / math.sqrt(n)
    o = dict(tab='; '.join(f'$({y} \\mid {dm(v)})$' for y, v in zip(years, ys)), z=dm(z), lo=dm(round(c - w, 2)), hi=dm(round(c + w, 2)))
    rr = lambda v, t: f'$r \\approx {dm(round(v, 3))}$; {t}'
    good = 'starker negativer linearer Zusammenhang, $g$ ist ein geeignetes Modell'
    o.update(four('a3', rr(r, good), [rr(-r, 'starker positiver linearer Zusammenhang, $g$ ist ein geeignetes Modell'), rr(r, 'da $r < 0$ ist, ist $g$ ungeeignet'), rr(r * r, good), rr(r, 'kein linearer Zusammenhang')]))
    sn = lambda a, b: f'$\\sigma = {a}$, $n = {b}$'
    o.update(four('c1', sn(s, n), [sn(n, s), sn(s, n * 2), sn(s * 2, n), sn(s, round(math.sqrt(n)))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Nähmaschine (HTL)
T = Alt('bhs-2023-PT2-B-HTL-nähmaschine', 'naehmaschine-faden-gerade-orthogonal-laenge-dgl', 'Nähmaschine: Fadenverlauf im Raum (Gerade, Orthogonalität, Länge) und Differenzialgleichung der Nadeltemperatur',
        ['teil b', 'vektoren', 'geraden-im-raum', 'skalarprodukt', 'differenzialgleichung'], grade=12, diff=2, mins=14)
T.context = 'Der Faden einer Nähmaschine läuft von der Spule $A$ über mehrere Punkte zur Nadel (Koordinaten in cm).'
T.mc('a1', ['B-HTL 2.3'], 'Der Faden läuft von $A = [[o.A]]$ entlang der Geraden $g\\colon X = [[o.A]] + \\lambda \\cdot [[o.u]]$ zum Punkt $B$ mit der $z$-Koordinate [[o.zB]]. Welche Koordinaten hat $B$?', '$z$-Koordinate gleichsetzen, $\\lambda$ bestimmen', '[[o.a1A]]')
T.mc('a2', ['B-HTL 2.3'], 'Was bedeutet $\\overrightarrow{BC} \\cdot \\overrightarrow{CD} = 0$ geometrisch?', 'Skalarprodukt null', '[[o.a2A]]')
T.mc('a3', ['B-HTL 2.3'], 'Der Faden läuft geradlinig von $D = [[o.D]]$ nach $E = [[o.E]]$ und weiter nach $F = [[o.F]]$. Wie lang ist dieser Teil des Fadens?', '$|\\overrightarrow{DE}| + |\\overrightarrow{EF}|$', '[[o.a3A]]')
T.mc('b2', ['B-HTL 4.6'], 'Die Temperatur der Nadel ist $T(t) = [[o.a]] - [[o.b]] \\cdot e^{-k t}$ ($t$ in min, $T$ in °C, $k > 0$). Welche Differenzialgleichung hat $T$ als Lösung?', '$T\'(t) = k \\cdot [[o.b]] \\cdot e^{-k t}$ durch $T$ ausdrücken', '[[o.b2A]]')
V = []
for (A, u, lam), (D, E, F), (a, b) in grid([((-4, 35, 25), (3, -6, -5), 1), ((-2, 30, 28), (2, -5, -4), 2), ((0, 32, 30), (4, -8, -5), 1), ((-6, 28, 26), (2, -4, -3), 2)],
                                          [((1, 3, 10), (2, 1, 18), (1, 0, 8)), ((2, 4, 12), (3, 1, 19), (2, 0, 7)), ((0, 2, 9), (1, 1, 16), (0, 0, 6))], [(100, 80), (90, 70), (110, 85)]):
    B = [A[i] + lam * u[i] for i in range(3)]
    L = math.dist(D, E) + math.dist(E, F)
    o = dict(A=vec(A), u=vec(u), zB=dm(B[2]), D=f'({D[0]} \\mid {D[1]} \\mid {D[2]})', E=f'({E[0]} \\mid {E[1]} \\mid {E[2]})', F=f'({F[0]} \\mid {F[1]} \\mid {F[2]})', a=a, b=b)
    pt = lambda v: f'$B = ({dm(v[0])} \\mid {dm(v[1])} \\mid {dm(v[2])})$'
    o.update(four('a1', pt(B), [pt([A[i] + (lam + 1) * u[i] for i in range(3)]), pt([A[i] - lam * u[i] for i in range(2)] + [B[2]]), pt([u[i] * lam for i in range(2)] + [B[2]]), pt([A[0] + lam * u[1], A[1] + lam * u[0], B[2]])]))
    o.update(four('a2', 'Die Fadenstücke von $B$ nach $C$ und von $C$ nach $D$ stehen im Punkt $C$ normal aufeinander.',
                  ['Die Fadenstücke $\\overline{BC}$ und $\\overline{CD}$ sind gleich lang.', 'Die Punkte $B$, $C$ und $D$ liegen auf einer Geraden.', 'Der Punkt $C$ liegt im Koordinatenursprung.', 'Die Fadenstücke $\\overline{BC}$ und $\\overline{CD}$ sind parallel.']))
    m = lambda v: f'rund ${dm(round(v, 2))}$ cm'
    o.update(four('a3', m(L), [m(math.dist(D, F)), m(math.dist(D, E)), m(sum(abs(E[i] - D[i]) + abs(F[i] - E[i]) for i in range(3))), m(L * 0.9 if L * 0.9 != math.dist(D, F) else L + 2)]))
    dg = lambda s: f'$\\frac{{dT}}{{dt}} = {s}$'
    o.update(four('b2', dg(f'k \\cdot ({a} - T)'), [dg('k \\cdot T'), dg(f'k \\cdot T - {a}'), dg(f'k \\cdot {a}'), dg(f'k \\cdot ({b} - T)')]))
    V.append(o)
T.write(V)
skip('bhs-2023-PT2-B-BAFEP-gewinnspiele', 'im-srdp-pool', 'a2, a3, b2 im SRDP-Pool; a1/b1 Abzählen, b3 Säulendiagramm')
skip('bhs-2023-PT2-B-HUM-keramik', 'im-srdp-pool', 'a und b1 im SRDP-Pool; b2 und c grafikgebunden')
