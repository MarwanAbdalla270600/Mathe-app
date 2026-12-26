"""Altmatura BHS – Teil B 2021-PT1/PT2, Teile ohne SRDP-Gegenstück: Öffentlicher Verkehr in Wien HUM (a, b), Meerwasser HTL (a, b),
Attersee HTL (a4, b2); Waldführungen HUM bis auf a1 im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, eu, solve, roots

seed(32760)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Öffentlicher Verkehr in Wien (HUM)
T = Alt('bhs-2021-PT1-B-HUM-öffentlicher verkehr in wien', 'jahreskarte-effektivzinssatz-beschraenktes-wachstum', 'Jahreskarte: effektiver Jahreszinssatz bei Monatsraten und beschränktes Wachstum der Verkaufszahlen',
        ['teil b', 'rentenrechnung', 'effektivzinssatz', 'beschraenktes-wachstum', 'exponentialfunktion'], grade=12, diff=2, mins=15)
T.context = 'Eine Jahreskarte für öffentliche Verkehrsmittel kostet bei einmaliger Zahlung € [[o.B]]; alternativ kann sie in 12 monatlichen Raten zu je € [[o.r]] bezahlt werden.'
T.mc('a1', ['B-HUM 3.2', 'A3 3.3'], 'Bei welchem effektiven Jahreszinssatz entsprechen 12 vorschüssige Monatsraten zu € [[o.r]] einem Barwert von € [[o.B]]?', '$[[o.B]] = [[o.r]] \\cdot \\frac{q_{12}^{12} - 1}{q_{12} - 1} \\cdot \\frac{1}{q_{12}^{11}}$, dann $i = q_{12}^{12} - 1$', '[[o.a1A]]')
T.mc('b1', ['B-HUM 3.5', 'A3 3.3'], 'Die Anzahl der pro Jahr verkauften Jahreskarten wird durch $N(t) = [[o.Sm]] - [[o.Dm]] \\cdot a^t$ mit $0 < a < 1$ beschrieben ($t = 0$ für [[o.j0]]). Warum hängt der Achsenabschnitt auf der vertikalen Achse nicht von $a$ ab?', '$a^0 = 1$', '[[o.b1A]]')
T.mc('b2', ['B-HUM 3.5', 'A3 3.3'], 'Im Jahr [[o.j1]] wurden [[o.N1]] Jahreskarten verkauft. Wie groß ist $a$, und wie lässt sich die Zahl [[o.S]] deuten?', '$N([[o.t1]]) = [[o.N1]]$ nach $a$ lösen', '[[o.b2A]]')
V = []
for (B, r), (S, D, j0), (t1, N1) in grid([(365, 33), (365, 32), (420, 38), (299, 27), (480, 43)], [(815000, 450000, 2011), (900000, 500000, 2012), (760000, 380000, 2010)], [(4, 700000), (3, 650000), (5, 720000), (4, 620000)]):
    bw = lambda q: r * (q ** 12 - 1) / (q - 1) / q ** 11 - B
    try:
        q12 = solve(bw, 1.000001, 1.2)
    except Exception:
        continue
    ie = q12 ** 12 - 1
    if not 0.005 < ie < 0.6 or N1 >= S or N1 <= S - D:
        continue
    a = ((S - N1) / D) ** (1 / t1)
    o = dict(B=B, r=r, S=et(S, 0), Sm=eu(S, 0), Dm=eu(D, 0), j0=j0, j1=j0 + t1, t1=t1, N1=et(N1, 0))
    pc = lambda v: f'rund ${dm(round(v * 100, 2))}\\,\\%$'
    qn = solve(lambda q: r * (q ** 12 - 1) / (q - 1) / q ** 12 - B, 1.000001, 1.3) if r * 12 > B * 1.0001 else None
    o.update(four('a1', pc(ie), [pc((q12 - 1) * 12), pc(q12 - 1), pc((12 * r - B) / B), pc(qn ** 12 - 1) if qn else pc(ie * 1.5)]))
    o.update(four('b1', f'Für $t = 0$ ist $a^0 = 1$ für jedes $a$, also $N(0) = {eu(S, 0)} - {eu(D, 0)}$ unabhängig von $a$.',
                  ['Weil $a$ zwischen 0 und 1 liegt und daher vernachlässigbar ist.', 'Weil $a$ nur die Sättigungsgrenze beeinflusst.', 'Weil $N$ eine lineare Funktion ist.', 'Weil der Achsenabschnitt immer gleich der Sättigungsgrenze ist.']))
    ans = lambda x, s: f'$a \\approx {dm(round(x, 4))}$; {s}'
    ok = f'{et(S, 0)} ist die langfristige Obergrenze für die Anzahl der pro Jahr verkauften Jahreskarten.'
    o.update(four('b2', ans(a, ok), [ans(a, f'{et(S, 0)} Jahreskarten wurden im Jahr {j0} verkauft.'), ans((N1 / S) ** (1 / t1), ok), ans(1 - a, ok), ans(a, f'Die Verkaufszahlen nehmen jährlich um {et(S, 0)} zu.')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Meerwasser und mehr Wasser (HTL)
T = Alt('bhs-2021-PT1-B-HTL-meerwasser und mehr wasser', 'seevolumen-dgl-zunahme-spezielle-loesung-regenrate', 'Wasservolumen eines Sees: Differenzialgleichung deuten und lösen, Änderungsrate des Wasserstands',
        ['teil b', 'differenzialgleichung', 'trennen-der-variablen', 'exponentialfunktion', 'gleichung-loesen'], grade=13, diff=2, mins=15)
T.context = 'Das Wasservolumen $V$ eines Sees (in m³, $t$ in Tagen) erfüllt die Differenzialgleichung $\\frac{dV}{dt} = [[o.k]] \\cdot ([[o.M]] - V)$ mit $V > 0$.'
T.mc('a1', ['B-HTL 4.6', 'A4 4.3'], 'Für welche Werte von $V$ nimmt das Wasservolumen gemäß diesem Modell zu?', '$\\frac{dV}{dt} > 0$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 4.6'], 'Zur Zeit $t = 0$ beträgt das Volumen $[[o.V0]]$ m³. Wie lautet die spezielle Lösung der Differenzialgleichung?', 'Allgemeine Lösung $V(t) = [[o.M]] - C \\cdot e^{-[[o.k]] t}$', '[[o.a2A]]')
T.mc('b1', ['B-HTL 4.4', 'A4 4.3'], 'Bei einem Regenschauer gilt für die Änderungsrate des Wasserstands in einem Gefäß $h\'(t) = [[o.c]] \\cdot t \\cdot e^{-[[o.l]] t}$ ($0 \\leq t \\leq 15$, $t$ in min, $h\'(t)$ in mm/min). In welchem Zeitintervall beträgt sie mindestens $[[o.g]]$ mm/min?', 'Gleichung $h\'(t) = [[o.g]]$ mit Technologie lösen', '[[o.b1A]]')
V = []
for (k, M), V0, (c, l, g) in grid([(0.001, 350), (0.002, 500), (0.0015, 420), (0.004, 280)], [150, 100, 200, 80], [(1.5, 0.3, 1), (2, 0.4, 1.2), (1.2, 0.25, 1), (1.8, 0.35, 1.5)]):
    if V0 >= M:
        continue
    o = dict(k=dm(k), M=M, V0=V0, c=dm(c), l=dm(l), g=dm(g))
    o.update(four('a1', f'für $0 < V < {M}$', [f'für $V > {M}$', f'für alle $V > 0$', f'für $V < {dm(k * M)}$', f'nur für $V = {M}$']))
    s = lambda C, kk: f'$V(t) = {M} - {C} \\cdot e^{{-{kk} t}}$'
    o.update(four('a2', s(M - V0, dm(k)), [s(V0, dm(k)), s(M + V0, dm(k)), f'$V(t) = {V0} \\cdot e^{{{dm(k)} t}}$', s(M - V0, dm(k * M))]))
    rts = roots(lambda t: c * t * math.exp(-l * t) - g, 0, 15)
    if len(rts) != 2:
        continue
    iv = lambda a, b: f'$\\lbrack {dm(round(a, 2))};\\ {dm(round(b, 2))} \\rbrack$ min'
    o.update(four('b1', iv(*rts), [iv(0, rts[1]), iv(rts[0], 15), iv(rts[0], 1 / l), iv(0, 1 / l)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Attersee (HTL)
T = Alt('bhs-2021-PT2-B-HTL-attersee', 'attersee-quadratsumme-ph-wert-prozentuelle-abweichung', 'Attersee: Summe der Fehlerquadrate und pH-Wert mit prozentueller Abweichung der Konzentration',
        ['teil b', 'methode-der-kleinsten-quadrate', 'logarithmus', 'prozentrechnung'], grade=12, diff=2, mins=10)
T.context = 'Am Attersee werden Wassertemperatur und Wasserqualität untersucht.'
T.mc('a4', ['B-HTL 5.5', 'A5 5.4'], 'Zur Überprüfung der Modellfunktion $f$ für die Temperatur werden [[o.n]] Messpunkte $(t_i \\mid y_i)$ erhoben. Die Differenzen von Messwert und Funktionswert werden quadriert und aufsummiert. Welche Formel beschreibt diese Summe $s$?', 'Abweichung je Messpunkt: $y_i - f(t_i)$', '[[o.a4A]]')
T.mc('b2', ['B-HTL 4.1', 'A3 3.3'], 'Für den pH-Wert gilt $\\text{pH} = -\\lg(c)$ ($c$ … Konzentration der Wasserstoffionen in mol/L). Ein Messgerät zeigt $\\text{pH} = [[o.p]]$; wegen der Messungenauigkeit liegt der tatsächliche Wert zwischen $[[o.lo]]$ und $[[o.hi]]$. Um wie viel Prozent liegt die Konzentration höchstens unter bzw. über $c_2 = 10^{-[[o.p]]}$?',
     '$\\frac{10^{-[[o.hi]]}}{10^{-[[o.p]]}}$ und $\\frac{10^{-[[o.lo]]}}{10^{-[[o.p]]}}$', '[[o.b2A]]')
V = []
for n, p, d in grid([1000, 500, 200, 365, 120, 800], [8.0, 7.5, 7.8, 8.2], [0.1, 0.2, 0.05, 0.15]):
    lo, hi = round(p - d, 2), round(p + d, 2)
    o = dict(n=n, p=dm(p), lo=dm(lo), hi=dm(hi))
    sm = lambda body: f'$s = \\sum_{{i=1}}^{{{n}}} {body}$'
    o.update(four('a4', sm('(y_i - f(t_i))^2'), [sm('(y_i - f(t_i))'), sm('y_i^2 - f(t_i)^2'), sm('|y_i - f(t_i)|'), f'$s = \\left(\\sum_{{i=1}}^{{{n}}} (y_i - f(t_i))\\right)^2$']))
    under, over = (1 - 10 ** -d) * 100, (10 ** d - 1) * 100
    r = lambda u, v: f'höchstens rund {de(round(u, 1))} % darunter bzw. {de(round(v, 1))} % darüber'
    o.update(four('b2', r(under, over), [r(over, under), r(d * 100 / p, d * 100 / p), r(under, under), r(d * 100, d * 100)]))
    V.append(o)
T.write(V)
skip('bhs-2021-PT2-B-HUM-waldführungen', 'im-srdp-pool', 'b und c im SRDP-Pool; a1 nur ein kurzes Ungleichungssystem')
