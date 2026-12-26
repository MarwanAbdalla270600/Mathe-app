"""Altmatura BHS – Teil B 2024-PT2, Teile ohne SRDP-Gegenstück: Strickpullover BAfEP (b2), Almhütte HAK/HUM (b2, c1, d1),
Thermosflasche HTL (a, b), Lenkdrachen BAfEP (b2, c1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, solve

seed(33481)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Strickpullover (BAfEP)
T = Alt('bhs-2024-PT2-B-BAFEP-strickpullover und westen', 'strickwesten-wunschwesten-mengensymbolik', 'Strickwesten: Wünsche in Mengensymbolik ausdrücken',
        ['teil b', 'mengen', 'venn-diagramm', 'mengensymbolik'], grade=9, diff=1, mins=4)
T.context = 'Westen werden nach drei Eigenschaften eingeteilt: $F$ … farbiges Muster, $Z$ … Zopfmuster, $K$ … Kapuze.'
T.mc('b2', ['B-BAFEP 1.1'], '[[o.who]] wünscht sich eine Weste [[o.desc]]. Welche Menge beschreibt diesen Wunsch?', 'Gewünschte Eigenschaften schneiden, unerwünschte abziehen', '[[o.b2A]]')
names = {'F': 'farbigem Muster', 'Z': 'Zopfmuster', 'K': 'Kapuze'}
wishes = []
for has in (['F', 'K'], ['K'], ['Z'], ['F', 'Z'], ['Z', 'K'], ['F'], ['F', 'Z', 'K']):
    not_ = [x for x in 'FZK' if x not in has]
    d = 'mit ' + ' und mit '.join(names[h] for h in has)
    if not_:
        d += ', aber ohne ' + ' und ohne '.join(names[n] for n in not_)
    inter = ' \\cap '.join(has)
    inter = f'({inter})' if len(has) > 1 and not_ else inter
    un = ' \\cup '.join(not_)
    un = f'({un})' if len(not_) > 1 else un
    expr = f'{inter} \\setminus {un}' if not_ else inter
    wishes.append((d, expr, has, not_))
V = []
for who in ['Monika', 'Leon', 'Aylin', 'Tobias']:
    for d, expr, has, not_ in wishes:
        o = dict(who=who, desc=d)
        wrong = [e for _, e, _, _ in wishes if e != expr]
        if not_:
            wrong.append(f'({" \\cup ".join(has)}) \\setminus {not_[0]}' if len(has) > 1 else f'{has[0]} \\cap {not_[0]}')
        o.update(four('b2', f'${expr}$', [f'${w}$' for w in wrong]))
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- Almhütte (HAK, HUM)
T = Alt('bhs-2024-PT2-B-HAK-almhütte', 'almhuette-tilgungsplanzeile-restschuld-formel-vorschuessig-nachschuessig', 'Almhütte: Tilgungsplanzeile, Restschuld-Formel und vor- bzw. nachschüssige Quartalsraten',
        ['teil b', 'tilgungsplan', 'kredit', 'vorschuessig', 'nachschuessig', 'rentenrechnung'], grade=12, diff=2, mins=12, also=['bhs-2024-PT2-B-HUM-almhütte'])
T.context = 'Ein Hüttenwirt benötigt einen Kredit in Höhe von € [[o.K]].'
T.mc('b2', ['B-HAK 3.4', 'B-HUM 3.3'], 'Bei einem Monatszinssatz von [[o.i]] % zahlt er monatlich nachschüssig € [[o.A]] zurück. Wie lautet die Zeile für den Monat 1?', 'Zinsanteil = Restschuld mal Zinssatz', '[[o.b2A]]')
T.mc('c1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Im Tilgungsplan einer anderen Bank beträgt der Zinsanteil im Quartal 1 € [[o.Z]], die vierteljährliche Annuität ist $A$. Wie berechnet man die Restschuld $K_1$?', 'Tilgungsanteil = Annuität − Zinsanteil', '[[o.c1A]]')
T.mc('d1', ['B-HAK 3.3', 'B-HUM 3.2'], 'Der Kredit wird mit [[o.n]] [[o.art]] Quartalsraten $R$ bei einem Quartalszinssatz von [[o.iq]] % getilgt (erste Rate [[o.when]]). Welche Gleichung trifft zu?', 'Barwert einer Rente; vorschüssig: zusätzlich mal $q$', '[[o.d1A]]')
V = []
for (K, i, A), Z, (n, iq), vor in grid([(45000, 0.74, 800), (40000, 0.6, 700), (50000, 0.8, 900), (36000, 0.5, 650)], [900, 750, 1000], [(16, 2), (12, 1.5), (20, 2.5)], [True, False]):
    q = 1 + iq / 100
    z = K * i / 100
    t = A - z
    o = dict(K=et(K, 0), i=de(i), A=et(A, 0), Z=et(Z, 0), n=n, iq=de(iq), art='vorschüssigen' if vor else 'nachschüssigen', when='sofort bei Kreditaufnahme' if vor else 'ein Quartal nach Kreditaufnahme')
    row = lambda zz, tt: f'Zinsanteil {eur(zz)}, Tilgungsanteil {eur(tt)}, Restschuld {eur(K - tt)}'
    o.update(four('b2', row(z, t), [row(t, z), row(z * 12, A - z * 12) if A - z * 12 > 0 else row(z / 12, A - z / 12), row(z, A + z), row(K * i / 1000, A - K * i / 1000)]))
    o.update(four('c1', f'$K_1 = {K} - (A - {Z})$', [f'$K_1 = {K} - A$', f'$K_1 = {K} - (A + {Z})$', f'$K_1 = {K} + {Z} - A \\cdot {dm(q)}$', f'$K_1 = ({K} - A) \\cdot {dm(q)}$']))
    qs = dm(q)
    eq = lambda e: f'${K} = R \\cdot \\frac{{{qs}^{{{n}}} - 1}}{{{qs} - 1}} \\cdot \\frac{{1}}{{{qs}^{{{e}}}}}$'
    ok = eq(n - 1) if vor else eq(n)
    o.update(four('d1', ok, [eq(n) if vor else eq(n - 1), eq(n + 1), f'${K} = R \\cdot \\frac{{{qs}^{{{n}}} - 1}}{{{qs} - 1}}$', f'${K} \\cdot {qs}^{{{n}}} = R \\cdot {n}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Thermosflasche (HTL)
T = Alt('bhs-2024-PT2-B-HTL-thermosflasche', 'thermosflasche-fuellvolumen-fuellhoehe-teetemperatur-lambda', 'Thermosflasche: Füllvolumen, Füllhöhe im gekrümmten Teil und Abkühlung des Tees',
        ['teil b', 'rotationskoerper', 'volumen', 'integral', 'exponentialfunktion', 'asymptote'], grade=12, diff=3, mins=14)
T.context = 'Die Innenwand einer liegenden Thermosflasche entsteht durch Rotation von $f(x) = [[o.r]]$ für $0 \\leq x \\leq [[o.L]]$ und $g(x) = -[[o.k]] \\cdot (x - [[o.L]])^2 + [[o.r]]$ für $[[o.L]] \\leq x \\leq [[o.L2]]$ um die $x$-Achse ($x$, $f(x)$, $g(x)$ in cm).'
T.mc('a1', ['B-HTL 4.5', 'A4 4.6'], 'Die Flasche wird bis $x = [[o.L]]$ befüllt (Volumen $V_1$) und dann weiter bis zu einem Volumen von [[o.V]] cm³. Wie groß sind $V_1$ und die Füllhöhe $z$?', '$V_1 = \\pi r^2 \\cdot [[o.L]]$; $[[o.V]] = V_1 + \\pi \\int_{[[o.L]]}^z g(x)^2\\,dx$', '[[o.a1A]]')
T.mc('b1', ['B-HTL 2.2', 'A3 3.3'], 'Die Temperatur von Tee in der Flasche ist $T(t) = [[o.Tu]] + [[o.d]] \\cdot e^{-\\lambda t}$ ($t$ in h, $T$ in °C). Nach [[o.t1]] h beträgt sie [[o.T1]] °C. Welcher Temperatur nähert sich der Tee langfristig, und wie groß ist $\\lambda$?', '$e^{-\\lambda t} \\to 0$; Gleichung nach $\\lambda$ lösen', '[[o.b1A]]')
V = []
for (r, L, k, L2), Vz, (Tu, d, t1, T1) in grid([(3.5, 18, 3 / 128, 26), (3, 20, 0.03, 26), (4, 16, 0.035, 24), (3.2, 22, 0.025, 30)], [900, 800, 1000, 850, 950, 1100], [(20, 70, 20, 25), (22, 68, 12, 30), (18, 75, 24, 24), (20, 65, 10, 35)]):
    V1 = math.pi * r * r * L
    g = lambda x: -k * (x - L) ** 2 + r
    Vmax = V1 + math.pi * simpson(lambda x: g(x) ** 2, L, L2)
    if not V1 < Vz < Vmax or g(L2) <= 0:
        continue
    z = solve(lambda s: V1 + math.pi * simpson(lambda x: g(x) ** 2, L, s, 200) - Vz, L + 1e-6, L2)
    lam = math.log(d / (T1 - Tu)) / t1
    kk = '\\frac{3}{128}' if abs(k - 3 / 128) < 1e-12 else dm(k)
    o = dict(r=dm(r), L=L, k=kk, L2=L2, V=Vz, Tu=Tu, d=d, t1=t1, T1=T1)
    rr = lambda v1, zz: f'$V_1 \\approx {dm(round(v1, 1))}$ cm³, $z \\approx {dm(round(zz, 2))}$ cm'
    zw = solve(lambda s: V1 + simpson(lambda x: g(x) ** 2, L, s, 200) - Vz, L + 1e-6, L2) if V1 + simpson(lambda x: g(x) ** 2, L, L2) > Vz else z + 1.5
    o.update(four('a1', rr(V1, z), [rr(V1, zw), rr(2 * math.pi * r * L, z), rr(V1, L + (Vz - V1) / (math.pi * r * r)), rr(math.pi * r * L, z)]))
    b = lambda te, l: f'$T_{{\\text{{Ende}}}} = {te}$ °C; $\\lambda \\approx {dm(round(l, 4))}$'
    o.update(four('b1', b(Tu, lam), [b(Tu + d, lam), b(Tu, math.log(T1 / (Tu + d)) / -t1), b(0, lam), b(Tu, lam * t1 / 10)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Lenkdrachen (BAfEP)
T = Alt('bhs-2024-PT2-B-BAFEP-lenkdrachen', 'lenkdrachen-entfernungsdifferenz-vektoren-flugfigur-keine-funktion', 'Lenkdrachen: Entfernungen mit Vektoren und Flugfigur als Funktionsgraph?',
        ['teil b', 'vektoren', 'betrag', 'funktionsbegriff'], grade=10, diff=1, mins=8)
T.context = 'Lisa lässt einen Lenkdrachen steigen und beobachtet ihn vom Punkt $L$ aus (Maße in m).'
T.mc('b2', ['B-BAFEP 2.1'], 'Es gilt $\\overrightarrow{LD_1} = [[o.u]]$ und $\\overrightarrow{LD_2} = [[o.v]]$. Um wie viel ist die Entfernung von $L$ zu $D_2$ größer als die Entfernung von $L$ zu $D_1$?', '$|\\overrightarrow{LD_2}| - |\\overrightarrow{LD_1}|$', '[[o.b2A]]')
T.mc('c1', ['B-BAFEP 3.1'], 'Eine Flugfigur hat die Form eines liegenden Achters (∞). Warum kann sie nicht durch den Graphen einer einzigen Funktion $y = f(x)$ beschrieben werden?', 'Eindeutigkeit: jedem $x$ höchstens ein $y$', '[[o.c1A]]')
V = []
for u, v in grid([(2, 2.5), (3, 4), (1.5, 2), (4, 3), (2.5, 6)], [(12, 26.5), (10, 24), (15, 20), (8, 30), (20, 21)]):
    d = math.hypot(*v) - math.hypot(*u)
    vec = lambda w: f'\\begin{{pmatrix}} {dm(w[0])} \\\\ {dm(w[1])} \\end{{pmatrix}}'
    o = dict(u=vec(u), v=vec(v))
    m = lambda x: f'um rund ${dm(round(x, 2))}$ m'
    o.update(four('b2', m(d), [m(math.hypot(v[0] - u[0], v[1] - u[1])), m(sum(v) - sum(u)), m(math.hypot(*v) + math.hypot(*u)), m(d * 1.1 + 1)]))
    o.update(four('c1', 'Zu manchen $x$-Werten gehören mehrere $y$-Werte; die Zuordnung ist nicht eindeutig.',
                  ['Die Figur ist nicht symmetrisch.', 'Die Figur hat keine Nullstellen.', 'Die Figur schneidet sich selbst; deshalb ist sie nicht stetig.', 'Zu manchen $y$-Werten gehören mehrere $x$-Werte.']))
    V.append(o)
T.write(V)
