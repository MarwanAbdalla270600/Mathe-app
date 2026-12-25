"""Altmatura AHS, 2. Nebentermin 2025 – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Koordinaten als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, roots, solve, r0, r1, r2, r3, r4

seed(25031)
P = 'ahs-2025-PT3-1-'


def frac(q):
    q = Fr(q).limit_denominator(100000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def col(*xs):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(dm(x) for x in xs) + ' \\end{pmatrix}'


def poly(cs, var='x'):
    """cs: Koeffizienten von hoher zu niedriger Potenz."""
    n = len(cs) - 1
    out = ''
    for i, c in enumerate(cs):
        e = n - i
        if c == 0:
            continue
        sgn = '-' if c < 0 else '+'
        a = abs(c)
        cstr = '' if (a == 1 and e > 0) else dm(a)
        term = cstr + (f' \\cdot {var}' if cstr and e > 0 else (var if e > 0 else '')) + (f'^{e}' if e > 1 else '')
        out += (f' {sgn} ' if out else ('-' if c < 0 else '')) + term
    return out


# ---------------------------------------------------------------- 01 Zahlenmengen
T = Alt(P + '01', 'zahlenmengen-zahlen-zuordnen', 'Zahlenmengen', ['typ 1', 'zahlenmengen', 'komplexe-zahlen', 'wurzel'], grade=9, diff=2)
T.match('a1', 'AG 1.1', 'Ordnen Sie den vier Zahlenmengen jeweils diejenige Zahl aus A bis F zu, die in dieser Zahlenmenge enthalten ist.',
        'Vereinfachen Sie die Zahlen zuerst (Wurzeln ziehen, Brüche kürzen).', '[[o.sol]]')
SETS = {'N': ('$\\mathbb{N}$', ['$\\frac{20}{5}$', '$\\sqrt{49}$', '$\\frac{18}{3}$', '$\\sqrt{144}$']),
        'Z': ('$\\mathbb{Z} \\setminus \\mathbb{N}$', ['$-\\sqrt{169}$', '$-\\frac{12}{4}$', '$-\\sqrt{36}$', '$\\frac{-21}{7}$']),
        'Q': ('$\\mathbb{Q} \\setminus \\mathbb{Z}$', ['$1{,}\\dot{4}$', '$\\frac{7}{4}$', '$-0{,}25$', '$2{,}\\dot{3}$']),
        'R': ('$\\mathbb{R} \\setminus \\mathbb{Q}$', ['$\\frac{\\pi}{4}$', '$\\sqrt{7}$', '$\\sqrt{2} + 1$', '$\\sqrt{12}$']),
        'C': ('$\\mathbb{C} \\setminus \\mathbb{R}$', ['$2 \\cdot i$', '$\\sqrt{-4}$', '$1 + i$', '$-3i$'])}
V = []
for pick, j, sh in grid(list(itertools.combinations('NZQRC', 4)), range(4), [1, 2, 3], n=200):
    rest = [k for k in 'NZQRC' if k not in pick][0]
    v = {}
    for i, k in enumerate(pick):
        v[f'a1l{i + 1}'], v[f'a1r{i + 1}'] = SETS[k][0], SETS[k][1][(j + i) % 4]
    v['a1r5'] = SETS[rest][1][j]
    v['a1r6'] = SETS[rest][1][(j + sh) % 4]
    v['sol'] = '; '.join(f'{SETS[k][0]}: {v[f"a1r{i + 1}"]}' for i, k in enumerate(pick))
    V.append(v)
T.write(V)

# ---------------------------------------------------------------- 02 Küchenaktion
T = Alt(P + '02', 'kuechenaktion-nettopreis-formel', 'Küchenaktion', ['typ 1', 'prozentrechnung', 'formel', 'umformen'], grade=9, diff=2)
T.mc('a1', 'AG 2.1', 'Ein Möbelhaus verringert den Nettopreis $N$ einer Einbauküche um [[o.r]] %. Der Verkaufspreis $P$ setzt sich aus dem verringerten Nettopreis und [[o.m]] % Mehrwertsteuer auf diesen verringerten Nettopreis zusammen.\n\n'
     'Kreuzen Sie die zutreffende Formel zur Berechnung von $N$ aus $P$ an.', 'Stellen Sie zuerst $P$ durch $N$ dar und formen Sie dann um.', '$P = N \\cdot [[o.f1]] \\cdot [[o.f2]]$, also [[o.a1A]]')
V = []
for r, m in grid([25, 20, 30, 15, 10, 40, 35], [20, 10, 13, 19]):
    f1, f2 = dm(1 - r / 100), dm(1 + m / 100)
    V.append(dict(r=r, m=m, f1=f1, f2=f2, a1A=f'$N = \\frac{{P}}{{{f1} \\cdot {f2}}}$', a1B=f'$N = P \\cdot {f1} \\cdot {f2}$',
                  a1C=f'$N = \\frac{{P}}{{{dm(1 - r / 100 + m / 100)}}}$', a1D=f'$N = P \\cdot {dm(1 + r / 100)} \\cdot {dm(1 - m / 100)}$'))
T.write(V)

skip(P + '03', 'im-srdp-pool', 'srdp-ag-gleichungssystem-unendlich-viele-loesungen')

# ---------------------------------------------------------------- 04 Vektoren in der Ebene
T = Alt(P + '04', 'vektoren-ebene-linearkombination', 'Vektoren in der Ebene', ['typ 1', 'vektoren', 'linearkombination', 'pfeil'], grade=9, diff=1)
T.mc('a1', 'AG 3.3', 'Gegeben sind die Vektoren $\\vec{u} = [[o.u]]$, $\\vec{v} = [[o.v]]$ und der Punkt $A = ([[o.ax]] \\mid [[o.ay]])$. Es gilt $\\vec{w} = [[o.a]] \\cdot \\vec{u} - [[o.b]] \\cdot \\vec{v}$.\n\n'
     'Der Vektor $\\vec{w}$ wird ausgehend vom Punkt $A$ eingezeichnet. Kreuzen Sie den Endpunkt dieses Pfeils an.', 'Zuerst $\\vec{w}$ komponentenweise berechnen, dann zu $A$ addieren.', '$\\vec{w} = [[o.w]]$, Endpunkt $([[o.ex]] \\mid [[o.ey]])$')
V = []
for (u1, u2), (v1, v2), (a, b), (ax, ay) in grid([(2, 1), (1, 2), (3, -1), (1, 1), (2, -1)], [(1, 3), (-1, 2), (2, 2), (1, -2)], [(3, 2), (2, 1), (2, 3)], [(1, 2), (4, 3), (2, 5)], n=300):
    w = (a * u1 - b * v1, a * u2 - b * v2)
    e = (ax + w[0], ay + w[1])
    pt = lambda p: f'$({p[0]} \\mid {p[1]})$'
    V.append(dict(u=col(u1, u2), v=col(v1, v2), a=a, b=b, ax=ax, ay=ay, w=col(*w), ex=e[0], ey=e[1],
                  a1A=pt(e), a1B=pt((ax + a * u1 + b * v1, ay + a * u2 + b * v2)), a1C=pt(w), a1D=pt((ax - w[0], ay - w[1]))))
T.write(V)

# ---------------------------------------------------------------- 05 Lagebeziehung von Geraden
T = Alt(P + '05', 'lagebeziehung-geraden-begruendung', 'Lagebeziehung von Geraden', ['typ 1', 'gerade', 'parameterdarstellung', 'lagebeziehung'], grade=10, diff=2)
T.mc('a1', 'AG 3.4', 'Gegeben sind die Geraden $g\\colon X = [[o.P]] + r \\cdot [[o.d1]]$ und $h\\colon X = [[o.Q]] + s \\cdot [[o.d2]]$ mit $r, s \\in \\mathbb{R}$.\n\nKreuzen Sie die zutreffende Aussage an.',
     'Prüfen Sie, ob die Richtungsvektoren Vielfache voneinander sind, und ob ein Punkt von $g$ auf $h$ liegt.', '[[o.a1A]]')
V = []
for (p1, p2), (d1, d2), k, kind in grid([(0, 2), (1, -1), (3, 0), (-2, 4)], [(1, -3), (2, 1), (1, 4), (3, -2)], [-2, 2, 3, -1], ['par', 'id', 'cut'], n=300):
    D2 = (k * d1, k * d2) if kind != 'cut' else (d2, -d1 + k)
    if kind == 'par':
        Q = (p1, p2 + 4)
    elif kind == 'id':
        Q = (p1 + 2 * d1, p2 + 2 * d2)
    else:
        Q = (p1 + 1, p2 - 1)
    if kind == 'cut' and D2[0] * d2 - D2[1] * d1 == 0:
        continue
    S = {'par': f'$g$ und $h$ sind parallel, aber nicht identisch: Die Richtungsvektoren sind Vielfache voneinander, und der Punkt $({p1} \\mid {p2})$ liegt nicht auf $h$.',
         'id': f'$g$ und $h$ sind identisch: Die Richtungsvektoren sind Vielfache voneinander, und der Punkt $({p1} \\mid {p2})$ liegt auf $h$.',
         'cut': '$g$ und $h$ schneiden einander: Die Richtungsvektoren sind keine Vielfachen voneinander.'}
    W = {'par': '$g$ und $h$ sind identisch, weil die Richtungsvektoren Vielfache voneinander sind.',
         'id': '$g$ und $h$ sind parallel, aber nicht identisch, weil die Startpunkte verschieden sind.',
         'cut': '$g$ und $h$ sind parallel, weil beide Geraden durch den Ursprung verlaufen.' if False else '$g$ und $h$ sind parallel, weil die Startpunkte verschieden sind.'}
    opts = [S[kind]] + [S[x] for x in S if x != kind] + [W[kind]]
    V.append(dict(P=col(p1, p2), d1=col(d1, d2), Q=col(*Q), d2=col(*D2), a1A=opts[0], a1B=opts[1], a1C=opts[2], a1D=opts[3]))
T.write(V)

skip(P + '06', 'im-srdp-pool', 'srdp-ag-sendemast-strecke-aus-formel')

# ---------------------------------------------------------------- 07 Längenausdehnung
T = Alt(P + '07', 'laengenausdehnung-lineare-modelle-aussagen', 'Längenausdehnung', ['typ 1', 'lineare-funktion', 'direkte-proportionalitaet', 'modell'], grade=9, diff=2)
T.mc2('a1', 'FA 2.2', 'Stäbe aus verschiedenen Materialien sind bei 0 °C jeweils 1 m lang und werden auf 100 °C erwärmt. Die Längenausdehnung $\\Delta l$ ist modellhaft direkt proportional zur Temperaturerhöhung; '
      'bei einer Erwärmung um 100 °C beträgt sie bei [[o.m1]] [[o.l1]] mm, bei [[o.m2]] [[o.l2]] mm und bei [[o.m3]] [[o.l3]] mm.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Pro 1 °C dehnt sich der Stab um ein Hundertstel des angegebenen Wertes aus. Achtung: 1 mm = 0,001 m.', '[[o.a1R1]] [[o.a1R2]]')
V = []
for (m1, l1), (m2, l2), (m3, l3) in [((a, x), (b, y), (c, z)) for (a, x), (b, y), (c, z) in itertools.permutations([('Aluminium', 2.4), ('Kupfer', 1.7), ('Eisen', 1.2), ('Messing', 1.8), ('Zink', 3.0)], 3)]:
    if len(V) > 120:
        break
    d1, d2 = R.choice([(20, 100), (0, 40), (30, 80), (10, 60)]), R.choice([10, 20, 25, 50])
    cand = [(f'Der Stab aus {m1} dehnt sich bei einer Erwärmung von {d1[0]} °C auf {d1[1]} °C um rund {de(round(l1 * (d1[1] - d1[0]) / 100, 2))} mm aus.', True),
            (f'Der Stab aus {m2} dehnt sich bei einer Erwärmung um {d2} °C um rund {de(round(l2 * d2 / 100, 2))} mm aus.', True),
            (f'Der Stab aus {m3} ist nach einer Erwärmung von 0 °C auf 100 °C rund {de(round(1 + l3 / 10, 2))} m lang.', False),
            (f'Der Stab aus {m1} ist nach einer Erwärmung von 0 °C auf 100 °C {"doppelt" if abs(l1 / l3 - 2) < 0.01 else de(round(l1 / l3, 1)) + "-mal"} so lang wie der Stab aus {m3}.', False),
            (f'Der Stab aus {m2} dehnt sich bei einer Erwärmung von 0 °C auf 50 °C um rund {de(round(l2, 2))} mm aus.', False),
            (f'Werden die Stäbe aus {m1} und {m2} von 0 °C auf 40 °C erwärmt, so ist die Längenausdehnung bei {m1} um {de(round((l1 - l2), 2))} mm größer als bei {m2}.', l1 > l2 and False)]
    tr = [s for s, ok in cand if ok]
    fa = [s for s, ok in cand if not ok]
    R.shuffle(fa)
    V.append(dict(m1=m1, m2=m2, m3=m3, l1=de(l1), l2=de(l2), l3=de(l3), a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

# ---------------------------------------------------------------- 08 Kostenfunktion
T = Alt(P + '08', 'kostenfunktion-variable-kosten-fixkosten', 'Kostenfunktion', ['typ 1', 'kostenfunktion', 'fixkosten', 'verschiebung'], grade=11, diff=1)
T.mc('a1', 'FA 1.7', 'Gegeben ist die Kostenfunktion $K$ mit $K(x) = K_v(x) + F$ ($x$ … produzierte Menge in ME, $K_v(x)$ … variable Kosten in GE, $F$ … Fixkosten in GE). '
     'Es gilt $K_v(x) = [[o.kv]]$ und $F = [[o.F]]$.\n\nKreuzen Sie die zutreffende Aussage über den Graphen von $K$ an.', 'Fixkosten fallen auch bei der Produktionsmenge 0 an.', '[[o.a1A]]')
V = []
for (a, b, c), F in grid([(0.01, -0.3, 5), (0.02, -0.6, 8), (0.005, -0.2, 4), (0.1, -1.2, 6), (0.04, -0.8, 10), (0.002, -0.1, 3)], [100, 50, 200, 80, 150]):
    kv = poly([a, b, c, 0])
    x0 = R.choice([10, 20, 5])
    K0 = a * x0 ** 3 + b * x0 ** 2 + c * x0 + F
    V.append(dict(kv=kv, F=F,
                  a1A=f'Der Graph von $K$ entsteht durch Verschiebung des Graphen von $K_v$ um {F} GE nach oben; z. B. ist $K({x0}) = {dm(round(K0, 2))}$.',
                  a1B=f'Der Graph von $K$ entsteht durch Verschiebung des Graphen von $K_v$ um {F} ME nach links; z. B. ist $K({x0}) = {dm(round(a * (x0 + F) ** 3 + b * (x0 + F) ** 2 + c * (x0 + F), 2))}$.',
                  a1C=f'Der Graph von $K$ entsteht durch Streckung des Graphen von $K_v$ mit dem Faktor {F}; z. B. ist $K({x0}) = {dm(round(F * (K0 - F), 2))}$.',
                  a1D=f'Der Graph von $K$ entsteht durch Verschiebung des Graphen von $K_v$ um {F} GE nach unten; z. B. ist $K({x0}) = {dm(round(K0 - 2 * F, 2))}$.'))
T.write(V)

# ---------------------------------------------------------------- 09 Erdgas
T = Alt(P + '09', 'erdgas-grundgebuehr-arbeitspreis', 'Erdgas', ['typ 1', 'lineare-funktion', 'steigung', 'achsenabschnitt'], grade=9, diff=2)
T.mc('a1', 'FA 2.2', 'Die jährlichen Kosten eines Haushalts für Erdgas setzen sich aus einer Grundgebühr und einem festen Betrag pro verbrauchter kWh zusammen. '
     'Bei [[o.x1]] kWh betragen die Kosten [[o.y1]] Euro, bei [[o.x2]] kWh [[o.y2]] Euro.\n\nKreuzen Sie die zutreffende Grundgebühr und den Betrag pro kWh an.',
     'Betrag pro kWh = Kostendifferenz : Verbrauchsdifferenz.', 'Pro kWh $\\frac{[[o.dy]]}{[[o.dx]]} = [[o.k]]$ Euro, also [[o.kc]] Cent; Grundgebühr [[o.d]] Euro.')
V = []
for (x1, x2), k, d in grid([(12500, 15000), (8000, 10000), (10000, 14000), (6000, 9000), (15000, 20000)], [0.044, 0.05, 0.062, 0.08, 0.071], [48, 60, 120, 90, 75]):
    y1, y2 = round(d + k * x1, 2), round(d + k * x2, 2)
    t = lambda D, K: f'Grundgebühr {de(D)} Euro, {de(round(K, 2))} Cent pro kWh'
    V.append(dict(x1=f'{x1:,}'.replace(',', '.'), x2=f'{x2:,}'.replace(',', '.'), y1=de(y1), y2=de(y2), dy=dm(round(y2 - y1, 2)), dx=x2 - x1, k=dm(k), kc=de(round(k * 100, 2)), d=de(d),
                  a1A=t(d, k * 100), a1B=t(d, k), a1C=t(round(y1 - k * 100 * x1 / 1000, 2), k * 100), a1D=t(round(d + k * 1000, 2), k * 100)))
T.write(V)

# ---------------------------------------------------------------- 10 Weintank
T = Alt(P + '10', 'proportionalitaet-erkennen-funktionsgleichung', 'Weintank', ['typ 1', 'indirekte-proportionalitaet', 'direkte-proportionalitaet', 'modell'], grade=9, diff=2)
T.gap('a1', 'FA 3.4', '[[o.txt]]\n\nErgänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Die Funktion $[[o.f]]$ beschreibt **(1)** Proportionalität und es gilt: **(2)**.',
      'Direkt: Quotient konstant. Indirekt: Produkt konstant.', '[[o.why]] Also **[[o.a1g1a]]** und [[o.a1g2a]].')
V = []
for kind, (x0, y0) in grid(['ind', 'dir', 'kein'], [(200, 10), (150, 8), (250, 6), (300, 5), (120, 15), (400, 3), (80, 12), (500, 4)]):
    if kind == 'ind':
        f, txt = 'D', f'Ein Weintank wird mit konstanter Rate $v$ (in L/h) ausgepumpt; $D(v)$ ist die Dauer bis zur vollständigen Entleerung (in h). Bei $v = {x0}$ dauert es {y0} h.'
        c = x0 * y0
        ok, w1, w2 = f'D(v) = \\frac{{{c}}}{{v}}', f'D(v) = {c} \\cdot v', f'D(v) = \\frac{{1}}{{{c}}} + v'
        why = f'Das Produkt $v \\cdot D(v) = {c}$ ist konstant.'
        g = ['eine indirekte', 'eine direkte', 'keine']
    elif kind == 'dir':
        f, txt = 'M', f'Ein Becken wird mit konstanter Rate gefüllt; $M(t)$ ist die nach $t$ Minuten eingefüllte Wassermenge (in L). Nach {y0} min sind {x0} L eingefüllt.'
        c = Fr(x0, y0)
        ok, w1, w2 = f'M(t) = {frac(c)} \\cdot t', f'M(t) = \\frac{{{x0 * y0}}}{{t}}', f'M(t) = {frac(c)} + t'
        why = f'Der Quotient $\\frac{{M(t)}}{{t}} = {frac(c)}$ ist konstant.'
        g = ['eine direkte', 'eine indirekte', 'keine']
    else:
        f, txt = 'K', f'Ein Handytarif kostet {y0} Euro Grundgebühr pro Monat plus {x0} Cent pro Gigabyte; $K(x)$ sind die monatlichen Kosten in Cent für $x$ Gigabyte.'
        ok, w1, w2 = f'K(x) = {y0 * 100} + {x0} \\cdot x', f'K(x) = {x0} \\cdot x', f'K(x) = \\frac{{{x0 * y0}}}{{x}}'
        why = f'Wegen der Grundgebühr ist $K(0) = {y0 * 100} \\neq 0$.'
        g = ['keine', 'eine direkte', 'eine indirekte']
    V.append(dict(txt=txt, f=f, why=why, a1g1a=g[0], a1g1b=g[1], a1g1c=g[2], a1g2a=f'${ok}$', a1g2b=f'${w1}$', a1g2c=f'${w2}$'))
T.write(V)

# ---------------------------------------------------------------- 11 Wirkstoff
T = Alt(P + '11', 'exponentialfunktion-parameter-vorzeichen', 'Wirkstoff', ['typ 1', 'exponentialfunktion', 'parameter', 'abnahme'], grade=10, diff=2)
T.gap('a1', 'FA 5.3', 'Die Funktion $d$ mit $d(t) = a \\cdot e^{\\lambda \\cdot t}$ mit $a \\in \\mathbb{R}$ und $\\lambda \\in \\mathbb{R} \\setminus \\{0\\}$ beschreibt [[o.ctx]]. Es gilt $d(0) = [[o.d0]]$ und $d(1) = [[o.d1]]$.\n\n'
      'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht. Es gilt **(1)** und **(2)**.',
      '$a = d(0)$ und $e^{\\lambda} = \\frac{d(1)}{d(0)}$.', '$a = [[o.d0]]$, $e^{\\lambda} = [[o.q]]$, also $\\lambda = \\ln([[o.q]]) \\approx [[o.lam]]$: [[o.a1g1a]] und [[o.a1g2a]].')
V = []
for (ctx, sgn), q in grid([('modellhaft die Wirkstoffmenge im Körper (in µg)', 1), ('modellhaft eine Bakterienanzahl', 1), ('modellhaft einen Kontostand (in Euro, negativ bei Schulden)', -1),
                           ('modellhaft eine Temperaturdifferenz (in °C)', 1), ('modellhaft den Gewinn eines Unternehmens (in Mio. Euro, negativ bei Verlust)', -1)],
                          [0.5, 0.8, 0.3, 1.5, 2, 4, 3, 1.2, 0.9, 5]):
    a = sgn * R.choice([20, 50, 80, 100, 200])
    lam = math.log(q)
    g1 = 'a > 0' if a > 0 else 'a < 0'
    g2 = '\\lambda < 0' if lam < 0 else ('\\lambda \\in (0; 1)' if lam < 1 else '\\lambda > 1')
    o1 = [x for x in ['a < 0', 'a = 0', 'a > 0'] if x != g1]
    o2 = [x for x in ['\\lambda < 0', '\\lambda \\in (0; 1)', '\\lambda > 1'] if x != g2]
    V.append(dict(ctx=ctx, d0=a, d1=dm(round(a * q, 2)), q=dm(q), lam=dm(round(lam, 3)), a1g1a=f'${g1}$', a1g1b=f'${o1[0]}$', a1g1c=f'${o1[1]}$', a1g2a=f'${g2}$', a1g2b=f'${o2[0]}$', a1g2c=f'${o2[1]}$'))
T.write(V)

# ---------------------------------------------------------------- 12 Sinusfunktion
T = Alt(P + '12', 'sinusfunktion-wert-bei-bruchteil-der-periode', 'Sinusfunktion', ['typ 1', 'sinusfunktion', 'periode', 'funktionswert'], grade=11, diff=2)
T.mc('a1', 'FA 6.2', 'Gegeben ist eine Sinusfunktion $f$ mit $f(x) = [[o.A]] \\cdot \\sin(b \\cdot x)$ mit $b \\in \\mathbb{R}^+$. Die (kleinste) Periodenlänge von $f$ wird mit $T$ bezeichnet.\n\n'
     'Kreuzen Sie den Funktionswert $f\\left([[o.fr]]\\right)$ an.', 'Es ist $b \\cdot T = 2\\pi$. Setzen Sie ein: $f\\left([[o.fr]]\\right) = [[o.A]] \\cdot \\sin\\left([[o.arg]]\\right)$.', '$f\\left([[o.fr]]\\right) = [[o.val]]$')
VALS = {Fr(1, 4): ('1', 1), Fr(1, 2): ('0', 0), Fr(3, 4): ('-1', -1), Fr(1, 12): ('\\frac{1}{2}', 0.5), Fr(5, 12): ('\\frac{1}{2}', 0.5), Fr(7, 12): ('-\\frac{1}{2}', -0.5),
        Fr(1, 8): ('\\frac{\\sqrt{2}}{2}', 0.7071), Fr(5, 8): ('-\\frac{\\sqrt{2}}{2}', -0.7071), Fr(1, 6): ('\\frac{\\sqrt{3}}{2}', 0.866), Fr(2, 3): ('-\\frac{\\sqrt{3}}{2}', -0.866)}
V = []
for A, fr in grid([5, 3, 2, 4, 6], list(VALS)):
    s, x = VALS[fr]
    def vt(sv):
        if sv in ('0',):
            return '0'
        if sv == '1':
            return str(A)
        if sv == '-1':
            return str(-A)
        neg = sv.startswith('-')
        core = sv.lstrip('-')
        return ('-' if neg else '') + f'{A} \\cdot {core}'
    val = vt(s)
    wrong_pool = [vt(w) for w in ['1', '-1', '0', '\\frac{1}{2}', '-\\frac{1}{2}', '\\frac{\\sqrt{3}}{2}'] if vt(w) != val]
    R.shuffle(wrong_pool)
    frt = f'{fr.numerator} \\cdot T' if fr.numerator != 1 else 'T'
    frs = f'\\frac{{{frt}}}{{{fr.denominator}}}'
    V.append(dict(A=A, fr=frs, arg=f'{frac(2 * fr)} \\pi'.replace('1 \\pi', '\\pi') if 2 * fr != 1 else '\\pi', val=val, a1A=f'${val}$', a1B=f'${wrong_pool[0]}$', a1C=f'${wrong_pool[1]}$', a1D=f'${wrong_pool[2]}$'))
T.write(V)

# ---------------------------------------------------------------- 13 Differenzen- und Differenzialquotient
T = Alt(P + '13', 'mittelwertsatz-stelle-tangente-parallel-sekante', 'Differenzen- und Differenzialquotient', ['typ 1', 'differenzenquotient', 'differenzialquotient', 'sekante', 'tangente'], grade=11, diff=3)
T.mc('a1', 'AN 1.2', 'Gegeben ist die Polynomfunktion $f$ mit $f(x) = [[o.f]]$ sowie die Punkte $A = ([[o.xa]] \\mid f([[o.xa]]))$ und $B = ([[o.xb]] \\mid f([[o.xb]]))$. '
     'Für den Punkt $P = (x_P \\mid f(x_P))$ mit $[[o.xa]] < x_P < [[o.xb]]$ gilt: $f\'(x_P) = \\frac{f(x_B) - f(x_A)}{x_B - x_A}$.\n\nKreuzen Sie den zutreffenden Wert von $x_P$ an.',
     'Im Punkt $P$ ist die Tangente parallel zur Sekante durch $A$ und $B$.', 'Sekantensteigung $[[o.k]]$; $f\'(x_P) = [[o.k]]$ liefert $x_P \\approx [[o.xp]]$.')
V = []
for cs, (xa, xb) in grid([(1, 0, -3, 1), (-1, 3, 0, 2), (0.5, -1, 0, 0), (1, -6, 9, 0), (-0.5, 0, 4, 1), (0, 1, -2, 3), (0, -2, 8, 0), (0.25, 0, -2, 1), (-1, 0, 6, 0)], [(0, 3), (-1, 2), (1, 4), (-2, 1), (0, 2), (-3, 0), (1, 3), (2, 5)]):
    f = lambda x: cs[0] * x ** 3 + cs[1] * x ** 2 + cs[2] * x + cs[3]
    df = lambda x: 3 * cs[0] * x ** 2 + 2 * cs[1] * x + cs[2]
    k = (f(xb) - f(xa)) / (xb - xa)
    rr = [x for x in roots(lambda x: df(x) - k, xa + 1e-6, xb - 1e-6)]
    if len(rr) != 1:
        continue
    xp = rr[0]
    wrong = [(xa + xb) / 2 if abs((xa + xb) / 2 - xp) > 0.05 else xa + 0.25 * (xb - xa), k, xp + 0.5]
    V.append(dict(f=poly(list(cs)), xa=xa, xb=xb, k=dm(round(k, 3)), xp=dm(round(xp, 2)), a1A=f'$x_P \\approx {dm(round(xp, 2))}$',
                  a1B=f'$x_P \\approx {dm(round(wrong[0], 2))}$', a1C=f'$x_P \\approx {dm(round(wrong[1], 2))}$', a1D=f'$x_P \\approx {dm(round(wrong[2], 2))}$'))
T.write(V)

skip(P + '14', 'im-srdp-pool', 'srdp-an-temperaturverlauf-differenzenquotient')

# ---------------------------------------------------------------- 15 Stammfunktion
T = Alt(P + '15', 'stammfunktion-maximum-wendestelle-aus-f', 'Stammfunktion', ['typ 1', 'stammfunktion', 'extremstelle', 'wendestelle'], grade=12, diff=3)
T.mc('a1', 'AN 3.2', 'Gegeben ist die quadratische Funktion $f$ mit $f(x) = [[o.f]]$. Die Funktion $F$ ist eine Stammfunktion von $f$.\n\nKreuzen Sie die zutreffenden Angaben für die Maximumstelle $x_{max}$ und die Wendestelle $x_W$ von $F$ an.',
     '$F\' = f$: Extremstellen von $F$ sind Nullstellen von $f$ (Maximum: Vorzeichenwechsel von + nach −); Wendestellen von $F$ sind Extremstellen von $f$.', '[[o.a1A]]')
V = []
for p, q, k in grid([-3, -2, -1, 0, 1], [1, 2, 3, 4, 5], [1, -1, 2, -2, Fr(1, 2), -Fr(1, 2)]):
    if p >= q:
        continue
    # f(x) = k (x - p)(x - q)
    xm = q if k < 0 else p  # Vorzeichenwechsel + -> -
    xw = Fr(p + q, 2)
    b, c = -k * (p + q), k * p * q
    fs = poly([float(k) if Fr(k).denominator != 1 else int(k), float(b) if Fr(b).denominator != 1 else int(b), float(c) if Fr(c).denominator != 1 else int(c)])
    t = lambda m, w: f'$x_{{max}} = {frac(m)}$, $x_W = {frac(w)}$'
    other = p if xm == q else q
    V.append(dict(f=fs, a1A=t(xm, xw), a1B=t(other, xw), a1C=t(xw, xm), a1D=t(xm, 0 if xw != 0 else xm + 1)))
T.write(V)

# ---------------------------------------------------------------- 16 Ableitungen
T = Alt(P + '16', 'ableitungen-aussagen-intervalle', 'Ableitungen', ['typ 1', 'ableitung', 'monotonie', 'kruemmung'], grade=11, diff=3)
T.mc2('a1', 'AN 3.3', 'Gegeben ist die Polynomfunktion $f$ mit $f(x) = [[o.f]]$.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Berechnen Sie $f\'$ und $f\'\'$ und untersuchen Sie deren Vorzeichen bzw. Nullstellen in den Intervallen.', '[[o.a1R1]] [[o.a1R2]]')
V = []
for cs, (I1, I2) in grid([(0.1, 0.3, -0.9, -1), (-0.2, -0.6, 1.2, 0), (0.25, 0, -3, 0), (-0.1, 0.6, 0, -2), (0.2, -0.6, -1.8, 1), (0.05, 0.3, 0, 0)], [((-5, -3), (-1, 1)), ((2, 4), (-1, 1)), ((-4, -2), (0, 2))]):
    f1 = lambda x: 3 * cs[0] * x ** 2 + 2 * cs[1] * x + cs[2]
    f2 = lambda x: 6 * cs[0] * x + 2 * cs[1]
    xs = lambda I: [I[0] + (I[1] - I[0]) * i / 200 for i in range(201)]
    allneg = lambda g, I: all(g(x) < 0 for x in xs(I))
    allpos = lambda g, I: all(g(x) > 0 for x in xs(I))
    has0 = lambda g, I: min(g(x) for x in xs(I)) <= 0 <= max(g(x) for x in xs(I))
    iv = lambda I: f'\\lbrack {I[0]}; {I[1]} \\rbrack'
    cand = [(f'Für alle $x$ aus dem Intervall ${iv(I1)}$ ist $f\'(x)$ negativ.', allneg(f1, I1), allpos(f1, I1) or has0(f1, I1)),
            (f'Für alle $x$ aus dem Intervall ${iv(I1)}$ ist $f\'\'(x)$ negativ.', allneg(f2, I1), allpos(f2, I1) or has0(f2, I1)),
            (f'Für alle $x$ aus dem Intervall ${iv(I1)}$ ist $f\'(x)$ positiv.', allpos(f1, I1), allneg(f1, I1) or has0(f1, I1)),
            (f'Es gibt ein $x$ aus dem Intervall ${iv(I2)}$, für das $f\'(x) = 0$ gilt.', has0(f1, I2), not has0(f1, I2)),
            (f'Es gibt ein $x$ aus dem Intervall ${iv(I2)}$, für das $f\'\'(x) = 0$ gilt.', has0(f2, I2), not has0(f2, I2)),
            (f'$f\'({I2[1]})$ ist negativ.', f1(I2[1]) < 0, f1(I2[1]) > 0), (f'$f\'\'({I2[1]})$ ist positiv.', f2(I2[1]) > 0, f2(I2[1]) < 0)]
    tr = [s for s, t_, f_ in cand if t_]
    fa = [s for s, t_, f_ in cand if f_ and not t_]
    if len(tr) < 2 or len(fa) < 3:
        continue
    for _ in range(3):
        R.shuffle(tr); R.shuffle(fa)
        V.append(dict(f=poly(list(cs)), a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
T.write(V)

# ---------------------------------------------------------------- 17 Abschätzung eines bestimmten Integrals
T = Alt(P + '17', 'integral-abschaetzen-wertetabelle', 'Abschätzung eines bestimmten Integrals', ['typ 1', 'bestimmtes-integral', 'untersumme', 'obersumme', 'wertetabelle'], grade=12, diff=3)
T.mc2('a1', 'AN 4.1', 'Von der Polynomfunktion $f$ ist die Wertetabelle [[o.tab]] bekannt. Im Intervall $\\lbrack 0; [[o.n]] \\rbrack$ ist $f$ streng monoton steigend.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Für eine steigende Funktion ist die Rechteckssumme mit linken Randwerten eine Untersumme, die mit rechten Randwerten eine Obersumme.', 'Untersumme $[[o.L]]$, Obersumme $[[o.U]]$: [[o.a1R1]] [[o.a1R2]]')
V = []
for _ in range(400):
    n = R.choice([4, 5])
    ys = sorted(R.sample(range(1, 16), n + 1))
    L, U = sum(ys[:-1]), sum(ys[1:])
    I = '\\int_0^{' + str(n) + '} f(x) \\, \\mathrm{d}x'
    cand = []
    for expr, val in [(f'{n} \\cdot f({n})', n * ys[-1]), (f'{n} \\cdot f(0)', n * ys[0]), ('1 \\cdot (' + ' + '.join(f'f({i})' for i in range(n)) + ')', L),
                      ('1 \\cdot (' + ' + '.join(f'f({i})' for i in range(1, n + 1)) + ')', U), (f'{n - 2} \\cdot f({n - 2}) + 2 \\cdot f({n})', (n - 2) * ys[n - 2] + 2 * ys[-1]),
                      (str(n), n), (f'f({n})', ys[-1]), (f'{n} \\cdot f(1)', n * ys[1])]:
        if val >= U:
            cand.append((f'${I} < {expr}$', True)); cand.append((f'${expr} < {I}$', False))
        elif val <= L:
            cand.append((f'${expr} < {I}$', True)); cand.append((f'${I} < {expr}$', False))
    tr = list({s for s, ok in cand if ok})
    fa = list({s for s, ok in cand if not ok})
    if len(tr) < 2 or len(fa) < 3:
        continue
    R.shuffle(tr); R.shuffle(fa)
    V.append(dict(tab=', '.join(f'$f({i}) = {y}$' for i, y in enumerate(ys)), n=n, L=L, U=U, a1R1=tr[0], a1R2=tr[1], a1F1=fa[0], a1F2=fa[1], a1F3=fa[2]))
    if len(V) > 80:
        break
T.write(V)

for nr, src in [('18', 'srdp-bhs-a-zurueckgelegter-weg-bis-hoechstgeschwindigkeit'), ('19', 'srdp-ws-koerpergroesse-boxplot-aussagen'), ('20', 'srdp-ws-kennzahlen-datenliste-mit-parameter'),
                ('21', 'srdp-ws-vogelzaehlung')]:
    skip(P + nr, 'im-srdp-pool', src)

# ---------------------------------------------------------------- 22 Brettspiel
T = Alt(P + '22', 'brettspiel-terme-ereignisse-zuordnen', 'Brettspiel', ['typ 1', 'binomialverteilung', 'gegenereignis', 'ereignisse'], grade=11, diff=3)
T.match('a1', 'WS 3.2', '[[o.a]] spielt gegen [[o.b]] ein Spiel, bei dem man entweder gewinnt oder verliert. [[o.a]] gewinnt jede Partie unabhängig von den anderen mit der Wahrscheinlichkeit [[o.pp]] %. '
        'An einem Tag werden $n$ Partien gespielt ($n > 2$).\n\nOrdnen Sie den vier Wahrscheinlichkeiten jeweils das mit dieser Wahrscheinlichkeit eintretende Ereignis aus A bis F zu.',
        'Überlegen Sie jeweils, was das Gegenereignis ist.', '[[o.sol]]')
V = []
for pp, (a, b), pick in grid([60, 70, 80, 55, 65, 75], [('Lisa', 'Peter'), ('Ben', 'Ida'), ('Nora', 'Emil')], list(itertools.combinations(range(6), 4)), n=200):
    p, q = dm(pp / 100), dm(1 - pp / 100)
    TERMS = [(f'$1 - {p}^n$', f'{a} verliert mindestens 1 Partie.'), (f'$1 - {q}^n$', f'{a} gewinnt mindestens 1 Partie.'),
             (f'$n \\cdot {p}^{{n - 1}} \\cdot {q} + {p}^n$', f'{a} verliert höchstens 1 Partie.'), (f'${q}^n$', f'{a} verliert alle Partien.'),
             (f'${p}^n$', f'{a} gewinnt alle Partien.'), (f'$n \\cdot {q}^{{n - 1}} \\cdot {p} + {q}^n$', f'{a} gewinnt höchstens 1 Partie.')]
    rest = [i for i in range(6) if i not in pick]
    v = dict(a=a, b=b, pp=pp, sol='; '.join(f'{TERMS[i][0]}: {TERMS[i][1]}' for i in pick))
    for j, i in enumerate(pick):
        v[f'a1l{j + 1}'], v[f'a1r{j + 1}'] = TERMS[i]
    v['a1r5'], v['a1r6'] = TERMS[rest[0]][1], TERMS[rest[1]][1]
    V.append(v)
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-gluecksrad-zweimal-wertemenge-erwartungswert')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-gespiegelte-binomialverteilungen')
