"""Grafikgebundene Altmatura-Aufgaben (AHS Teil 1), Teil 2: Ablesen aus gerenderten Graphen, Säulen-,
Kastenschaubild und Punktwolke, Intervall markieren (Räuber-Beute)."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import dm, yq  # noqa: E402
from grafik import GAlt, L, ffig, fn, val, yrange  # noqa: E402

R = random.Random(8081)


def grid(*lists, n=4000):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def pick_statements(pool, nR=2, nF=3):
    """pool: Liste (Text, wahr?) → R1..RnR, F1..FnF oder None."""
    t = [s for s, ok in pool if ok]
    f = [s for s, ok in pool if not ok]
    if len(t) < nR or len(f) < nF:
        return None
    R.shuffle(t)
    R.shuffle(f)
    d = {f'R{i + 1}': t[i] for i in range(nR)}
    d.update({f'F{i + 1}': f[i] for i in range(nF)})
    return d


def pc(x):
    """Zahl für Klartext (Beschreibungen): Dezimalkomma ohne LaTeX."""
    x = round(float(x), 4)
    return (str(int(x)) if x.is_integer() else str(x)).replace('.', ',')


def pref(d, sid):
    return {f'{sid}{k}': v for k, v in d.items()}


# ---------------------------------------------------------------- Sinusfunktion (Parameteränderung ablesen)
T = GAlt('ahs-2014-PT1-1-12', 'sinusfunktion-parameteraenderung-aus-graphen', 'Sinusfunktion',
         ['sinusfunktion', 'parameter', 'amplitude', 'periode', 'grafik'], grade=10, diff=2, mins=3, calc=False)
T.gap('a1', 'FA 6.3', 'In der Abbildung sind die Graphen zweier Funktionen $f$ und $g$ dargestellt. '
      'Die Funktion $f$ hat die Funktionsgleichung $f(x) = a \\cdot \\sin(b \\cdot x)$ mit reellen Parametern $a$ und $b$. '
      'Wenn diese Parameter in entsprechender Weise verändert werden, erhält man die Funktion $g$.\n\n'
      'Ergänzen Sie die Textlücken im folgenden Satz durch Ankreuzen der jeweils richtigen Satzteile so, dass eine mathematisch korrekte Aussage entsteht.\n\n'
      'Um den Graphen von $g$ zu erhalten, muss $a$ __(1)__ und $b$ __(2)__.',
      '$a$ bestimmt die Amplitude (größter Funktionswert), $b$ die Periode: doppeltes $b$ bedeutet halbe Periodenlänge.',
      'Amplitude von $f$: $[[o.af]]$, von $g$: $[[o.ag]]$. Periodenlänge von $f$: $[[o.pf]]$, von $g$: $[[o.pg]]$. Also muss $a$ [[o.a1g1a]] und $b$ [[o.a1g2a]].',
      figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f'), fn('[[o.gx]]', 'g', dashed=True)], (0, 'o.xmax'), ('o.ym', 'o.yM'),
                             'Graphen von f (Amplitude [[o.daf]], Periodenlänge [[o.dpf]]) und g (gestrichelt, Amplitude [[o.dag]], Periodenlänge [[o.dpg]]).'))
CH = {2: 'verdoppelt werden', 0.5: 'halbiert werden', 1: 'gleich bleiben'}
V = []
for a, b, ka, kb in grid([1, 1.5, 2, 2.5, 3], [0.5, 1, 1.5, 2], [2, 0.5, 1], [2, 0.5, 1]):
    if ka == 1 and kb == 1:
        continue
    ag, bg = a * ka, b * kb
    if ag > 5:
        continue
    pf, pg = 2 * math.pi / b, 2 * math.pi / bg
    xmax = round(max(pf, pg) * 1.5 + 0.5)
    if xmax > 20:
        continue
    o1 = [CH[ka]] + [v for k, v in CH.items() if k != ka]
    o2 = [CH[kb]] + [v for k, v in CH.items() if k != kb]
    yM = math.ceil(max(a, ag)) + 1
    V.append(dict(fx=f'{L(a)} \\cdot \\sin({L(b)} \\cdot x)', gx=f'{L(ag)} \\cdot \\sin({L(bg)} \\cdot x)', xmax=xmax, ym=-yM, yM=yM,
                  af=dm(a), ag=dm(ag), pf=dm(round(pf, 2)), pg=dm(round(pg, 2)),
                  daf=pc(a), dag=pc(ag), dpf=pc(round(pf, 2)), dpg=pc(round(pg, 2)),
                  a1g1a=o1[0], a1g1b=o1[1], a1g1c=o1[2], a1g2a=o2[0], a1g2b=o2[1], a1g2c=o2[2]))
T.write(V)

# ---------------------------------------------------------------- Ableitungswerte ordnen
T = GAlt('ahs-2014-PT1-1-14', 'ableitungswerte-aus-graph-ordnen', 'Ableitungswerte ordnen',
         ['ableitung', 'tangentensteigung', 'graph', 'grafik'], grade=11, diff=3, mins=3, calc=False)
T.mc('a1', 'AN 3.3', 'Gegeben ist der Graph einer Polynomfunktion $f$.\n\n'
     'Welche Reihenfolge der Werte $f\'([[o.p1]])$, $f\'([[o.p2]])$, $f\'([[o.p3]])$ und $f\'([[o.p4]])$ ist richtig (beginnend mit dem kleinsten Wert)? Kreuzen Sie die zutreffende Reihenfolge an.',
     '$f\'(x)$ ist die Steigung der Tangente: negativ, wo $f$ fällt, positiv, wo $f$ steigt – und betragsmäßig groß, wo der Graph steil ist.',
     'Die Tangentensteigungen an den vier Stellen sind etwa [[o.vals]]. Daher gilt [[o.a1A]].',
     figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f')], ('o.x0', 'o.x1'), ('o.y0', 'o.y1'), 'Graph der Polynomfunktion f.',
                             points=[('o.p1', 'o.q1', ''), ('o.p2', 'o.q2', ''), ('o.p3', 'o.q3', ''), ('o.p4', 'o.q4', '')]))
V = []
for p, w, a, c, s in grid(range(-2, 3), [2, 3, 4], [0.3, 0.5, -0.3, -0.5], range(-2, 3), [0, 1]):
    q = p + w
    f = lambda x: a * (x ** 3 / 3 - (p + q) * x ** 2 / 2 + p * q * x) + c  # noqa: E731
    d = lambda x: a * (x - p) * (x - q)  # noqa: E731
    xs = sorted(R.sample(range(p - 2, q + 3), 4))
    vals = [d(x) for x in xs]
    if min(abs(u - v) for u, v in itertools.combinations(vals, 2)) < 0.6:
        continue
    order = sorted(range(4), key=lambda i: vals[i])
    fmt = lambda o: ' < '.join(f"$f'({xs[i]})$" for i in o)  # noqa: E731
    perms = [list(o) for o in itertools.permutations(range(4)) if list(o) != order]
    R.shuffle(perms)
    # plausible Fehler: umgekehrt, nach Funktionswert geordnet, zwei Werte vertauscht
    byf = sorted(range(4), key=lambda i: f(xs[i]))
    wrong = [order[::-1], byf] + [order[:1] + order[2:3] + order[1:2] + order[3:]] + perms
    wl = []
    for o in wrong:
        if o != order and fmt(o) not in [fmt(x) for x in wl]:
            wl.append(o)
    x0, x1 = min(xs[0], 0) - 1, max(xs[-1], 0) + 1
    y0, y1 = yrange(lambda x: max(min(f(x), 9), -9), x0, x1, lo=0)
    V.append(dict(fx=f'{L(a / 3)} \\cdot x^3 + {L(-a * (p + q) / 2)} \\cdot x^2 + {L(a * p * q)} \\cdot x + {L(c)}',
                  x0=x0, x1=x1, y0=y0, y1=y1, **{f'p{i + 1}': xs[i] for i in range(4)}, **{f'q{i + 1}': round(f(xs[i]), 4) for i in range(4)},
                  vals=', '.join(f"$f'({xs[i]}) \\approx {dm(round(vals[i], 1))}$" for i in range(4)),
                  a1A=fmt(order), a1B=fmt(wl[0]), a1C=fmt(wl[1]), a1D=fmt(wl[2])))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Graph einer quadratischen Funktion (a, b ablesen)
T = GAlt('ahs-2014-PT2-1-12', 'quadratische-funktion-parameter-aus-graph', 'Graph einer quadratischen Funktion',
         ['quadratische funktion', 'parameter', 'graph', 'grafik'], grade=9, diff=2, mins=2, calc=False)
T.mc('a1', 'FA 1.7', 'Gegeben ist der Graph einer Funktion $g$ mit $g(x) = a \\cdot x^2 + b$ mit $a, b \\in \\mathbb{Z}$ und $a \\neq 0$.\n\n'
     'Kreuzen Sie die Parameter $a$ und $b$ an, die zum abgebildeten Graphen passen.',
     '$b = g(0)$ ist der Schnittpunkt mit der $y$-Achse. $a$ erhält man z. B. aus $g(1) = a + b$.',
     '$g(0) = [[o.b]]$, also $b = [[o.b]]$; $g(1) = [[o.g1]] = a + [[o.bp]]$, also $a = [[o.a]]$.',
     figs='    figures:\n' + ffig([fn('[[o.fx]]', 'g')], (-4, 4), ('o.y0', 'o.y1'), 'Parabel mit Scheitel (0|[[o.b]]), die durch (1|[[o.g1]]) verläuft.',
                             points=[(0, 'o.b', ''), (1, 'o.g1', ''), (-1, 'o.g1', '')]))
V = []
for a, b in itertools.product([-3, -2, -1, 1, 2, 3], range(-4, 5)):
    if b == 0 or abs(a) == abs(b):
        continue
    y0, y1 = yrange(lambda x: a * x * x + b, -3, 3, lo=0)
    y0, y1 = max(y0, -12), min(y1, 12)
    opts = [f'$a = {a}$, $b = {b}$', f'$a = {-a}$, $b = {b}$', f'$a = {a}$, $b = {-b}$', f'$a = {b}$, $b = {a}$']
    V.append(dict(fx=f'{L(a)} \\cdot x^2 + {L(b)}', a=a, b=b, bp=L(b), g1=a + b, y0=y0, y1=y1,
                  a1A=opts[0], a1B=opts[1], a1C=opts[2], a1D=opts[3]))
T.write(V)

# ---------------------------------------------------------------- Differenzenquotient – Differenzialquotient (2 aus 5)
T = GAlt('ahs-2014-PT2-1-13', 'differenzen-differenzialquotient-aus-graph', 'Differenzenquotient – Differenzialquotient',
         ['differenzenquotient', 'differenzialquotient', 'graph', 'grafik'], grade=11, diff=3, mins=3, calc=False)
T.mc2('a1', 'AN 1.3', 'Gegeben ist der Graph einer Polynomfunktion $f$ (die markierten Punkte haben ganzzahlige Koordinaten).\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Differenzenquotient = Steigung der Sekante, Differenzialquotient $f\'(x)$ = Steigung der Tangente.',
      'Zutreffend sind: [[o.a1R1]] und [[o.a1R2]].',
      figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f')], (-4, 4), ('o.y0', 'o.y1'), 'Graph der Polynomfunktion f mit den markierten Punkten [[o.pts]].',
                              points=[(x, f'o.v{i}', '') for i, x in enumerate(range(-3, 4))]))
V = []
for kind, a, c, _rep in grid(['even', 'odd', 'shift'], [1, -1], range(-2, 3), range(4)):
    a = a / 3 if kind == 'even' else a * 0.75
    if kind == 'even':
        f = lambda x: a * (x ** 4 - 10 * x ** 2) / 1 + c  # noqa: E731
        d = lambda x: a * (4 * x ** 3 - 20 * x)  # noqa: E731
        tex = f'{L(a)} \\cdot (x^4 - 10 \\cdot x^2) + {L(c)}'
    elif kind == 'odd':
        f = lambda x: a * (x ** 3 - 9 * x) * 2 / 3 + c  # noqa: E731
        d = lambda x: a * (3 * x ** 2 - 9) * 2 / 3  # noqa: E731
        tex = f'{L(a * 2 / 3)} \\cdot (x^3 - 9 \\cdot x) + {L(c)}'
    else:
        f = lambda x: a * ((x - 1) ** 3 - 9 * (x - 1)) * 2 / 3 + c  # noqa: E731
        d = lambda x: a * (3 * (x - 1) ** 2 - 9) * 2 / 3  # noqa: E731
        tex = f'{L(a * 2 / 3)} \\cdot ((x - 1)^3 - 9 \\cdot (x - 1)) + {L(c)}'
    vals = {x: f(x) for x in range(-3, 4)}
    if any(abs(v - round(v)) > 1e-6 for v in vals.values()):
        continue
    eps = 1e-9

    def dq(u, v):
        return (f(v) - f(u)) / (v - u)
    pool = []
    for u, v in [(-3, 3), (-2, 2), (0, 3), (-3, 0), (0, 2), (-1, 1)]:
        q = dq(u, v)
        den = v - u
        num = f'f({v}) - f({u})'.replace('- -', '+ ')
        pool.append((f'$\\frac{{{num}}}{{{den}}} = 0$', abs(q) < eps))
        pool.append((f'$\\frac{{{num}}}{{{den}}} < 0$', q < -eps))
        pool.append((f'$\\frac{{{num}}}{{{den}}} > 0$', q > eps))
    for x in [-2, -1, 0, 1, 2]:
        g = d(x)
        if abs(g) < eps:
            pool.append((f"$f'({x}) = 0$", True))
        elif abs(g) > 0.3:
            pool.append((f"$f'({x}) > 0$", g > 0))
            pool.append((f"$f'({x}) < 0$", g < 0))
    for x in [1, 2]:
        pool.append((f"$f'({-x}) = f'({x})$", abs(d(-x) - d(x)) < eps))
    st = pick_statements(pool)
    if not st:
        continue
    y0, y1 = yrange(lambda x: max(min(f(x), 10), -10), -4, 4, lo=0)
    V.append(dict(fx=tex, y0=y0, y1=y1, pts=', '.join(f'({x}|{round(v)})' for x, v in vals.items()),
                  **{f'v{i}': round(vals[x]) for i, x in enumerate(range(-3, 4))}, **pref(st, 'a1')))
T.write(V)

# ---------------------------------------------------------------- Ableitung: Extremstellen aus dem Graphen von f′
T = GAlt('ahs-2014-PT2-1-16', 'extremstellen-aus-graph-der-ableitung', 'Ableitung',
         ['ableitung', 'extremstellen', 'vorzeichenwechsel', 'graph', 'grafik'], grade=11, diff=3, mins=3, calc=False)
T.mc('a1', 'AN 3.3', 'In der Abbildung ist der Graph der 1. Ableitungsfunktion $f\'$ einer Polynomfunktion $f$ dargestellt. '
     'Die für die Bestimmung relevanten Punkte haben ganzzahlige Koordinaten.\n\n'
     'An welchen Stellen hat $f$ im Intervall $(-5; 5)$ jedenfalls lokale Extrema? Kreuzen Sie die zutreffende Antwort an.',
     'Lokale Extremstellen von $f$: Nullstellen von $f\'$ **mit Vorzeichenwechsel**. Eine Nullstelle, an der $f\'$ die $x$-Achse nur berührt, ist keine Extremstelle.',
     '$f\'$ wechselt bei [[o.sol]] das Vorzeichen; bei $x = [[o.r2]]$ berührt $f\'$ die $x$-Achse nur (kein Vorzeichenwechsel). Daher: [[o.a1A]].',
     figs='    figures:\n' + ffig([fn('[[o.fx]]', "f'")], (-5, 5), ('o.y0', 'o.y1'), "Graph von f' mit Nullstellen bei x = [[o.r1]], x = [[o.r2]] (Berührstelle) und x = [[o.r3]].",
                             ylabel="f'(x)"))
V = []
for r1, r2, r3, k in grid(range(-4, 0), range(-3, 4), range(1, 5), [0.05, 0.08, -0.05, -0.08, 0.1, -0.1]):
    if not (r1 < r2 < r3) or r2 - r1 < 2 or r3 - r2 < 2:
        continue
    g = lambda x: k * (x - r1) * (x - r2) ** 2 * (x - r3)  # noqa: E731
    y0, y1 = yrange(lambda x: max(min(g(x), 6), -6), -5, 5, lo=0)
    xs = lambda *r: ' und '.join(f'$x = {v}$' for v in r)  # noqa: E731
    V.append(dict(fx=f'{L(k)} \\cdot (x - {L(r1)}) \\cdot (x - {L(r2)})^2 \\cdot (x - {L(r3)})', r1=r1, r2=r2, r3=r3, y0=y0, y1=y1,
                  sol=xs(r1, r3), a1A=xs(r1, r3), a1B=xs(r1, r2, r3).replace(' und $x', ', $x', 1), a1C=f'nur $x = {r2}$', a1D=xs(r1, r2)))
T.write(V)

# ---------------------------------------------------------------- Lorenz-Kurve (2 aus 5)
T = GAlt('ahs-2015-PT1-1-08', 'lorenz-kurve-aussagen-ablesen', 'Lorenz-Kurve',
         ['funktionsgraph', 'ablesen', 'prozent', 'grafik'], grade=10, diff=2, mins=3, calc=False)
T.mc2('a1', 'FA 1.4', 'Die abgebildete Lorenz-Kurve kann als Graph einer Funktion $f$ verstanden werden, die gewissen Bevölkerungsanteilen (in %) '
      'deren jeweiligen Anteil am Gesamteinkommen (in %) zuordnet. Der Kurve kann man z. B. entnehmen, dass die einkommensschwächsten $[[o.ex]]\\,\\%$ '
      'der Bevölkerung über ca. $[[o.ey]]\\,\\%$ des Gesamteinkommens verfügen.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Die einkommensschwächsten $p\\,\\%$ verfügen über $f(p)\\,\\%$; die einkommensstärksten $p\\,\\%$ über $100 - f(100 - p)$ Prozent.',
      'Zutreffend sind: [[o.a1R1]] und [[o.a1R2]].',
      figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f', domain=(0, 100))], (0, 100), (0, 100), 'Lorenz-Kurve f von (0|0) bis (100|100), unterhalb der Diagonale.',
                              ylabel='Einkommen in %', caption='x: Bevölkerungsanteil in %'))
V = []
for k in [1.6, 1.8, 2, 2.2, 2.5, 2.8, 3]:
    f = lambda x: 100 * (x / 100) ** k  # noqa: E731
    r5 = lambda v: int(5 * round(v / 5))  # noqa: E731
    for _ in range(12):
        pool = []
        for p in R.sample([10, 20, 30, 40, 50, 60, 70, 80, 90], 5):
            true_low = r5(f(p))
            true_high = r5(100 - f(100 - p))
            wrong = R.choice([d for d in (-25, -20, -15, 15, 20, 25) if 0 < true_low + d < 100]) + true_low
            pool.append((f'Die einkommensschwächsten ${p}\\,\\%$ der Bevölkerung verfügen über ca. ${true_low}\\,\\%$ des Gesamteinkommens.', True))
            pool.append((f'Die einkommensstärksten ${p}\\,\\%$ der Bevölkerung verfügen über ca. ${true_high}\\,\\%$ des Gesamteinkommens.', True))
            pool.append((f'Die einkommensschwächsten ${p}\\,\\%$ der Bevölkerung verfügen über ca. ${wrong}\\,\\%$ des Gesamteinkommens.', False))
            pool.append((f'Die einkommensstärksten ${p}\\,\\%$ der Bevölkerung verfügen über ca. ${r5(f(p))}\\,\\%$ des Gesamteinkommens.', abs(r5(f(p)) - true_high) < 1))
        st = pick_statements(pool)
        ex = R.choice([50, 70, 80])
        V.append(dict(fx=f'100 \\cdot (x/100)^{{{L(k)}}}', ex=ex, ey=r5(f(ex)), **pref(st, 'a1')))
T.write(V)

# ---------------------------------------------------------------- Zusammenhang zwischen Funktion und Ableitungsfunktion (Lückentext)
T = GAlt('ahs-2015-PT1-1-16', 'vorzeichen-ableitung-aus-graph', 'Zusammenhang zwischen Funktion und Ableitungsfunktion',
         ['ableitung', 'monotonie', 'graph', 'grafik'], grade=11, diff=2, mins=3, calc=False)
T.gap('a1', 'AN 3.3', 'In der Abbildung ist der Graph einer Polynomfunktion $f$ dargestellt.\n\n'
      'Ergänzen Sie die Textlücken im folgenden Satz durch Ankreuzen der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\n'
      'Die erste Ableitung der Funktion $f$ ist __(1)__, und daraus folgt: __(2)__.',
      'Wo der Graph steigt, ist $f\' > 0$; wo er fällt, ist $f\' < 0$.',
      'Im Intervall $[ [[o.u]]; [[o.v]] ]$ [[o.dir]] der Graph, daher ist $f\'$ dort [[o.sgn]] und $f$ [[o.mon]].',
      figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f')], (-5, 5), ('o.y0', 'o.y1'), 'Graph von f; von x = [[o.u]] bis x = [[o.v]] ist der Graph [[o.dir2]].'))
V = []
for p, w, a, c, side in grid(range(-4, 2), [3, 4, 5], [0.15, 0.25, -0.15, -0.25], range(-3, 4), ['mid', 'left', 'right']):
    q = p + w
    f = lambda x: a * (x ** 3 / 3 - (p + q) * x ** 2 / 2 + p * q * x) + c  # noqa: E731
    wst = (p + q) / 2
    if side == 'mid':
        cands = [(u, u + 2) for u in range(p, q - 1) if not (u < wst < u + 2) and u + 2 <= q]
        neg = a > 0
    elif side == 'left':
        cands = [(u, u + 2) for u in range(-5, p - 1)]
        neg = a < 0
    else:
        cands = [(u, u + 2) for u in range(q + 1, 4)]
        neg = a < 0
    cands = [(u, v) for u, v in cands if -5 <= u and v <= 5 and not (u < wst < v)]
    if not cands:
        continue
    u, v = R.choice(cands)
    xs = [u + (v - u) * i / 40 for i in range(41)]
    if min(f(x) for x in xs) <= 0.2 <= max(f(x) for x in xs) or min(f(x) for x in xs) <= -0.2 <= max(f(x) for x in xs):
        continue  # keine Nullstelle im Intervall
    y0, y1 = yrange(lambda x: max(min(f(x), 9), -9), -5, 5, lo=0)
    iv = f'im Intervall $[ {u}; {v} ]$'
    s = ['negativ', 'gleich null', 'positiv']
    srt = [s[0]] + s[1:] if neg else [s[2], s[0], s[1]]
    c2 = [f'$f$ ist {iv} streng monoton {"fallend" if neg else "steigend"}', f'$f$ hat {iv} eine Nullstelle', f'$f$ hat {iv} eine Wendestelle']
    V.append(dict(fx=f'{L(a / 3)} \\cdot x^3 + {L(-a * (p + q) / 2)} \\cdot x^2 + {L(a * p * q)} \\cdot x + {L(c)}', u=u, v=v, y0=y0, y1=y1,
                  dir='fällt' if neg else 'steigt', dir2='fallend' if neg else 'steigend', sgn=srt[0], mon='streng monoton fallend' if neg else 'streng monoton steigend',
                  a1g1a=f'{iv} {srt[0]}', a1g1b=f'{iv} {srt[1]}', a1g1c=f'{iv} {srt[2]}', a1g2a=c2[0], a1g2b=c2[1], a1g2c=c2[2]))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Räuber-Beute-Modell (Intervall markieren)
T = GAlt('ahs-2017-PT1-1-09', 'raeuber-beute-modell-intervall-markieren', 'Räuber-Beute-Modell',
         ['sinusfunktion', 'monotonie', 'modellierung', 'zeichnen', 'grafik'], grade=11, diff=3, mins=4, calc=False)
T.construct('a1', 'FA 1.5', 'Das Räuber-Beute-Modell zeigt vereinfacht Populationsschwankungen einer Räuberpopulation (z. B. Luchse) und einer Beutepopulation '
            '(z. B. Schneeschuhhasen). Die abgebildeten Funktionen $R$ und $B$ beschreiben modellhaft die Anzahl der Räuber $R(t)$ bzw. der Beutetiere $B(t)$ '
            '($B(t)$, $R(t)$ in 10 000 Individuen, $t$ in Jahren).\n\n'
            'Markieren Sie auf der Zeitachse das Zeitintervall innerhalb der ersten $[[o.T]]$ Jahre, in dem sowohl die Räuberpopulation als auch die Beutepopulation abnimmt.',
            'Bestimmen Sie für jede Kurve, von wo bis wo sie fällt (vom Hochpunkt zum nächsten Tiefpunkt), und suchen Sie die Überschneidung.',
            '$B$ fällt von $t = [[o.b1]]$ bis $t = [[o.b2]]$, $R$ von $t = [[o.r1]]$ bis $t = [[o.r2]]$. Beide nehmen also im Intervall $[ [[o.a1x1]]; [[o.a1x2]] ]$ ab.',
            '    figures:\n' + ffig([fn('[[o.bx]]', 'B'), fn('[[o.rx]]', 'R', dashed=True)], (0, 'o.xmax'), (0, 'o.ymax'),
                                    'B hat Hochpunkte bei t = [[o.db1]] und Tiefpunkte bei t = [[o.db2]]; R (gestrichelt) hat Hochpunkte bei t = [[o.dr1]] und Tiefpunkte bei t = [[o.dr2]] (Periode [[o.T]] Jahre).',
                                    ylabel='B(t), R(t)'),
            mode='interval', tol=0.5, snap=0.5)
V = []
for Tp, d, b0, b1, r0, r1 in grid([8, 10, 12], [1, 1.5, 2, 2.5, 3], [4, 5, 6], [2, 3], [2, 2.5, 3], [1, 1.5]):
    if d >= Tp / 2 - 0.5:
        continue
    # B(t) = b0 + b1·sin(2π(t − Tp/4)/Tp + π/2) → Maximum bei t = 0? Wähle B mit Maximum bei t = m
    m = R.choice([1, 1.5, 2])
    B = f'{L(b0)} + {L(b1)} \\cdot \\cos({L(2 * math.pi / Tp)} \\cdot (x - {L(m)}))'
    Rr = f'{L(r0)} + {L(r1)} \\cdot \\cos({L(2 * math.pi / Tp)} \\cdot (x - {L(m + d)}))'
    bb1, bb2, rr1, rr2 = m, m + Tp / 2, m + d, m + d + Tp / 2
    lo, hi = rr1, bb2
    if hi - lo < 2 or hi > Tp:
        continue
    V.append(dict(bx=B, rx=Rr, T=Tp, xmax=2 * Tp, ymax=math.ceil(b0 + b1) + 1, b1=dm(bb1), b2=dm(bb2), r1=dm(rr1), r2=dm(rr2), db1=pc(bb1), db2=pc(bb2), dr1=pc(rr1), dr2=pc(rr2),
                  a1x1=lo, a1y1=0, a1x2=hi, a1y2=0))
T.write(V)

# ---------------------------------------------------------------- Grafische Deutung (Fläche unter der Dichtefunktion)
T = GAlt('ahs-2017-PT1-1-23', 'grafische-deutung-flaeche-normalapproximation', 'Grafische Deutung',
         ['normalverteilung', 'binomialverteilung', 'approximation', 'dichtefunktion', 'grafik'], grade=12, diff=3, mins=3, calc=False)
T.mc('a1', 'WS 3.4', 'In der Abbildung ist die Dichtefunktion $f$ der approximierenden Normalverteilung einer binomialverteilten Zufallsvariablen $X$ '
     'mit $n = [[o.n]]$ und $p = [[o.p]]$ dargestellt. Die markierte Fläche reicht von $[[o.lo]]$ bis $[[o.hi]]$.\n\n'
     'Welche Wahrscheinlichkeit wird durch den Inhalt der markierten Fläche näherungsweise berechnet? Kreuzen Sie die zutreffende Antwort an.',
     'Bei der Approximation wird jedes $k$ durch das Intervall $[k - 0{,}5; k + 0{,}5]$ dargestellt (Stetigkeitskorrektur).',
     'Die Fläche von $[[o.lo]]$ bis $[[o.hi]]$ umfasst genau die Werte $k = [[o.k]], \\dots, [[o.m]]$; also [[o.a1A]].',
     figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f', fill=('o.lof', 'o.hif'))], ('o.x0', 'o.x1'), (0, 'o.ymax'),
                             'Glockenkurve mit Maximum bei x = [[o.dmu]]; markiert ist die Fläche von [[o.dlo]] bis [[o.dhi]].'))
V = []
for n, p in itertools.product([40, 50, 60, 80, 100, 120], [0.2, 0.3, 0.4, 0.5, 0.25]):
    mu, sg = n * p, math.sqrt(n * p * (1 - p))
    if sg < 2.5:
        continue
    for _ in range(3):
        k = round(mu - R.uniform(0.3, 1.5) * sg)
        m = round(mu + R.uniform(0.2, 1.3) * sg)
        if m - k < 3:
            continue
        P = lambda s: f'$P({s})$'  # noqa: E731
        V.append(dict(n=n, p=dm(p), lo=dm(k - 0.5), hi=dm(m + 0.5), lof=k - 0.5, hif=m + 0.5, k=k, m=m, mu=dm(round(mu, 1)), dmu=pc(round(mu, 1)), dlo=pc(k - 0.5), dhi=pc(m + 0.5),
                      fx=f'\\frac{{1}}{{{L(sg)} \\cdot \\sqrt{{2\\pi}}}} \\cdot e^{{-\\frac{{(x - {L(mu)})^2}}{{{L(2 * sg * sg)}}}}}',
                      x0=math.floor(mu - 3.5 * sg), x1=math.ceil(mu + 3.5 * sg), ymax=round(1.25 / (sg * math.sqrt(2 * math.pi)), 3),
                      a1A=P(f'{k} \\leq X \\leq {m}'), a1B=P(f'{k} < X < {m}'), a1C=P(f'{k - 1} \\leq X \\leq {m + 1}'), a1D=P(f'X \\leq {m}') + ' $-$ ' + P(f'X \\leq {k}')))
T.write(V)

# ---------------------------------------------------------------- Parameter reeller Funktionen (2 aus 5)
T = GAlt('ahs-2017-PT2-1-09', 'parameter-kubischer-funktionen-aus-graphen', 'Parameter reeller Funktionen',
         ['potenzfunktion', 'parameter', 'graph', 'grafik'], grade=10, diff=3, mins=3, calc=False)
T.mc2('a1', 'FA 3.2', 'Die Abbildung zeigt die Graphen zweier reeller Funktionen $f$ und $g$ mit $f(x) = a \\cdot x^3 + b$ und $g(x) = c \\cdot x^3 + d$ '
      'mit $a, b, c, d \\in \\mathbb{R}$.\n\nWelche der folgenden Aussagen treffen für die Parameter zu? Kreuzen Sie die beiden zutreffenden Aussagen an.',
      '$b = f(0)$ und $d = g(0)$; das Vorzeichen von $a$ bzw. $c$ erkennt man am Verlauf (steigend oder fallend), den Betrag an der Steilheit.',
      'Zutreffend sind: [[o.a1R1]] und [[o.a1R2]].',
      figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f'), fn('[[o.gx]]', 'g', dashed=True)], (-3, 3), (-8, 8), 'Graphen von f und g (gestrichelt): f schneidet die y-Achse bei [[o.b]], g bei [[o.d]].'))
V = []
for a, c, b, d in grid([0.25, 0.5, 1, -0.25, -0.5, -1, 2, -2], [0.25, 0.5, 1, -0.25, -0.5, -1, 2, -2], range(-4, 5), range(-4, 5)):
    if b == d or abs(abs(a) - abs(c)) < 0.2 or max(abs(a), abs(c)) / min(abs(a), abs(c)) < 2:
        continue
    pool = [('$a > c$', a > c), ('$a < c$', a < c), ('$b > d$', b > d), ('$b < d$', b < d), ('$a > 0$', a > 0), ('$c > 0$', c > 0),
            ('$b > 0$', b > 0), ('$d > 0$', d > 0), ('$|a| > |c|$', abs(a) > abs(c)), ('$a \\cdot c > 0$', a * c > 0)]
    pool = [x for x in pool if not (x[0] in ('$b > 0$',) and b == 0) and not (x[0] == '$d > 0$' and d == 0)]
    st = pick_statements(pool)
    if not st:
        continue
    V.append(dict(fx=f'{L(a)} \\cdot x^3 + {L(b)}', gx=f'{L(c)} \\cdot x^3 + {L(d)}', b=b, d=d, **pref(st, 'a1')))
    if len(V) >= 60:
        break
T.write(V)

# ---------------------------------------------------------------- Differenzieren einer Exponentialfunktion (λ ablesen)
T = GAlt('ahs-2017-PT2-1-16', 'exponentialfunktion-lambda-aus-graphen', 'Differenzieren einer Exponentialfunktion',
         ['exponentialfunktion', 'ableitung', 'parameter', 'graph', 'grafik'], grade=11, diff=3, mins=3, calc=False)
T.mc('a1', 'AN 2.1', 'Gegeben ist eine Funktion $f$ mit $f(x) = e^{\\lambda \\cdot x}$ mit $\\lambda \\in \\mathbb{R}$. '
     'Die Abbildung zeigt die Graphen der Funktion $f$ und ihrer Ableitungsfunktion $f\'$.\n\nKreuzen Sie den Wert des Parameters $\\lambda$ an.',
     '$f\'(x) = \\lambda \\cdot e^{\\lambda x}$, also $f\'(0) = \\lambda \\cdot f(0) = \\lambda$.',
     '$f(0) = 1$ und $f\'(0) = [[o.l]]$; wegen $f\'(0) = \\lambda$ ist $\\lambda = [[o.l]]$.',
     figs='    figures:\n' + ffig([fn('[[o.fx]]', 'f'), fn('[[o.dx]]', "f'", dashed=True)], ('o.x0', 'o.x1'), ('o.y0', 'o.y1'),
                             "Graphen von f (durch (0|1)) und f' (gestrichelt, durch (0|[[o.dl]]))."))
V = []
for lam in [-3, -2.5, -2, -1.5, -0.5, 0.5, 1.5, 2, 2.5, 3]:
    for opts in itertools.combinations([-lam, 1 / lam, lam / 2, 2 * lam, lam + 1], 3):
        opts = [round(o, 3) for o in opts]
        if lam in opts or len(set(opts)) < 3:
            continue
        xr = 1.5 / abs(lam) if abs(lam) >= 1 else 3
        ys = [math.exp(lam * x) for x in (-xr, xr)] + [lam * math.exp(lam * x) for x in (-xr, xr)]
        y0, y1 = math.floor(max(min(ys + [0]), -8)) - 1, math.ceil(min(max(ys + [1]), 8)) + 1
        V.append(dict(fx=f'e^{{{L(lam)} \\cdot x}}', dx=f'{L(lam)} \\cdot e^{{{L(lam)} \\cdot x}}', l=dm(lam), dl=pc(lam), x0=-round(xr, 2), x1=round(xr, 2),
                      y0=y0, y1=y1, a1A=f'$\\lambda = {dm(lam)}$', a1B=f'$\\lambda = {dm(opts[0])}$', a1C=f'$\\lambda = {dm(opts[1])}$', a1D=f'$\\lambda = {dm(opts[2])}$'))
T.write(V)

# ---------------------------------------------------------------- Wahrscheinlichkeit bestimmen (Säulendiagramm)
T = GAlt('ahs-2017-PT2-1-22', 'wahrscheinlichkeit-aus-saeulendiagramm', 'Wahrscheinlichkeit bestimmen',
         ['wahrscheinlichkeitsverteilung', 'saeulendiagramm', 'ablesen', 'grafik'], grade=12, diff=2, mins=3, calc=False)
bars = ''.join(f"          - {{ label: '{k}', value: {val(f'o.w{k}')} }}\n" for k in range(11))
T.mc('a1', 'WS 3.1', 'Die Abbildung zeigt die Wahrscheinlichkeitsverteilung einer Zufallsvariablen $X$ (Werte $P(X = k)$).\n\n'
     'Kreuzen Sie den Näherungswert für $P([[o.lo]] \\leq X < [[o.hi]])$ an.',
     '$X < [[o.hi]]$ bedeutet $X \\leq [[o.him]]$. Addieren Sie die Säulenhöhen für $k = [[o.lo]]$ bis $k = [[o.him]]$.',
     '$P([[o.lo]] \\leq X < [[o.hi]]) = [[o.sum]]$, also etwa [[o.a1A]].',
     figs='    figures:\n      - kind: bars\n        data:\n' + bars + "        description: 'Säulendiagramm der Wahrscheinlichkeiten P(X = k) für k = 0 bis 10: [[o.desc]]'\n")
V = []
for n, p in itertools.product([10], [0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7]):
    w = [round(math.comb(n, k) * p ** k * (1 - p) ** (n - k), 2) for k in range(11)]
    for lo, hi in [(2, 5), (3, 6), (4, 7), (5, 8), (3, 7), (4, 8), (2, 6), (6, 9)]:
        s = sum(w[lo:hi])
        cands = [sum(w[lo:hi + 1]), sum(w[lo + 1:hi]), sum(w[lo + 1:hi + 1]), sum(w[lo - 1:hi])]
        cands = [c for c in cands if abs(c - s) >= 0.05]
        if len(cands) < 3 or len({round(c, 2) for c in cands[:3]}) < 3:
            continue
        V.append(dict(**{f'w{k}': w[k] for k in range(11)}, lo=lo, hi=hi, him=hi - 1, sum=' + '.join(dm(w[k]) for k in range(lo, hi)),
                      desc=', '.join(f'P(X={k}) = {w[k]}'.replace('.', ',') for k in range(11)),
                      a1A=f'${dm(round(s, 2))}$', a1B=f'${dm(round(cands[0], 2))}$', a1C=f'${dm(round(cands[1], 2))}$', a1D=f'${dm(round(cands[2], 2))}$'))
T.write(V)

# ---------------------------------------------------------------- Hausübungen und Schularbeit (Punktwolke, 2 aus 5)
T = GAlt('ahs-2018-PT1-1-19', 'punktwolke-hausuebungen-schularbeit', 'Hausübungen und Schularbeit',
         ['punktwolke', 'statistik', 'zusammenhang', 'grafik'], grade=10, diff=3, mins=4, calc=False)
pts = [(f'o.x{i}', f'o.y{i}', '') for i in range(20)]
T.mc2('a1', 'WS 1.1', 'In einer Klasse waren bis zu einer Schularbeit $15$ Hausübungen abzugeben; bei der Schularbeit waren maximal $48$ Punkte zu erreichen. '
      'Im Punktwolkendiagramm sind für jede der $20$ Schülerinnen die Anzahl der abgegebenen Hausübungen ($x$) und die erreichten Punkte ($y$) dargestellt.\n\n'
      'Kreuzen Sie die beiden Aussagen an, die das Diagramm korrekt interpretieren.',
      'Prüfen Sie jede Aussage an den einzelnen Punkten: Wer hat die meisten bzw. wenigsten Punkte, wie viele Hausübungen hat diese Schülerin abgegeben?',
      'Zutreffend sind: [[o.a1R1]] und [[o.a1R2]].',
      figs='    figures:\n' + ffig([], (0, 16), (0, 50), 'Punktwolke mit 20 Punkten (Hausübungen | Punkte): [[o.desc]]', points=pts, ylabel='Punkte'))
V = []
for _ in range(3000):
    P = set()
    while len(P) < 20:
        x = R.randint(2, 15)
        y = max(4, min(48, round(2.4 * x + R.gauss(8, 7))))
        P.add((x, y))
    P = sorted(P)
    ys = [y for _, y in P]
    if ys.count(max(ys)) > 1 or ys.count(min(ys)) > 1:
        continue
    top = max(P, key=lambda t: t[1])
    low = min(P, key=lambda t: t[1])
    xs = [x for x, _ in P]
    hi_grp = [y for x, y in P if x >= 10]
    lo_grp = [y for x, y in P if x < 10]
    if not hi_grp or not lo_grp:
        continue
    X, Y = R.choice([9, 10, 11]), R.choice([30, 35, 40])
    pool = [
        (f'Nur Schülerinnen, die mehr als ${X}$ Hausübungen abgegeben haben, erreichten mehr als ${Y}$ Punkte.', all(x > X for x, y in P if y > Y) and any(y > Y for _, y in P)),
        ('Die Schülerin mit der geringsten Punkteanzahl hat die wenigsten Hausübungen abgegeben.', low[0] == min(xs) and xs.count(min(xs)) == 1),
        ('Die Schülerin mit den meisten Punkten hat alle Hausübungen abgegeben.', top[0] == 15),
        ('Schülerinnen mit mindestens $10$ abgegebenen Hausübungen erreichten im Durchschnitt mehr Punkte als jene mit weniger als $10$.', sum(hi_grp) / len(hi_grp) > sum(lo_grp) / len(lo_grp)),
        ('Aus den erreichten Punkten kann man eindeutig auf die Anzahl der abgegebenen Hausübungen schließen.', len(set(ys)) == len(ys) and False),
        (f'Mindestens eine Schülerin hat weniger als ${min(xs) + 1}$ Hausübungen abgegeben.', True),
        (f'Jede Schülerin hat mindestens ${min(xs) + 1}$ Hausübungen abgegeben.', False),
        (f'Keine Schülerin erreichte weniger als ${min(ys) + 3}$ Punkte.', False),
    ]
    st = pick_statements(pool)
    if not st:
        continue
    d = dict(desc='; '.join(f'({x}|{y})' for x, y in P), **{f'x{i}': P[i][0] for i in range(20)}, **{f'y{i}': P[i][1] for i in range(20)}, **pref(st, 'a1'))
    V.append(d)
    if len(V) >= 50:
        break
T.write(V)

# ---------------------------------------------------------------- Boxplot-Analyse (2 aus 5)
T = GAlt('ahs-2014-PT1-1-20', 'boxplot-analyse-schulweg', 'Boxplot-Analyse',
         ['boxplot', 'quartile', 'median', 'grafik'], grade=10, diff=2, mins=3, calc=False)
box = lambda lab, p: (f"          - {{ label: '{lab}', min: {val(f'o.{p}0')}, q1: {val(f'o.{p}1')}, median: {val(f'o.{p}2')}, "  # noqa: E731
                      f"q3: {val(f'o.{p}3')}, max: {val(f'o.{p}4')} }}\n")
T.mc2('a1', 'WS 1.3', 'Alle Mädchen und Burschen einer Schulklasse wurden über die Länge ihres Schulweges (in km) befragt. '
      'Die beiden Kastenschaubilder (Boxplots) geben Auskunft über ihre Antworten.\n\nKreuzen Sie die beiden zutreffenden Aussagen an.',
      'Zwischen zwei benachbarten Kennzahlen (Minimum, Quartile, Median, Maximum) liegen jeweils etwa 25 % der Daten.',
      'Zutreffend sind: [[o.a1R1]] und [[o.a1R2]].',
      figs="    figures:\n      - kind: boxplot\n        boxes:\n" + box('Mädchen', 'm') + box('Burschen', 'b')
      + "        range: [0, 16]\n        step: 1\n        unit: km\n        description: 'Mädchen: Minimum [[o.m0]], Q1 [[o.m1]], Median [[o.m2]], Q3 [[o.m3]], Maximum [[o.m4]]; Burschen: Minimum [[o.b0]], Q1 [[o.b1]], Median [[o.b2]], Q3 [[o.b3]], Maximum [[o.b4]] (km).'\n")
V = []
for _ in range(5000):
    m = sorted(R.sample(range(1, 16), 5))
    b = sorted(R.sample(range(1, 16), 5))
    if m == b:
        continue
    q = lambda arr, i: arr[i]  # noqa: E731
    pool = []
    for who, a in (('Mädchen', m), ('Burschen', b)):
        pool.append((f'Mindestens $75\\,\\%$ der {who} haben einen Schulweg von mindestens ${a[1]}$ km.', True))
        pool.append((f'Höchstens $50\\,\\%$ der {who} haben einen Schulweg von mehr als ${a[2]}$ km.', True))
        k = R.choice([v for v in range(1, 16) if v not in a])
        pool.append((f'Mindestens $50\\,\\%$ der {who} haben einen Schulweg von höchstens ${a[1]}$ km.', False))
        pool.append((f'Mehr als $75\\,\\%$ der {who} haben einen Schulweg von mindestens ${a[2]}$ km.', False))
    pool.append(('Der Median ist bei Burschen und Mädchen gleich.', m[2] == b[2]))
    pool.append(('Die Spannweite ist bei den Burschen genauso groß wie bei den Mädchen.', m[4] - m[0] == b[4] - b[0]))
    pool.append(('Der Interquartilsabstand ist bei den Mädchen größer als bei den Burschen.', m[3] - m[1] > b[3] - b[1]))
    pool.append(('Die Spannweite ist bei den Mädchen größer als bei den Burschen.', m[4] - m[0] > b[4] - b[0]))
    st = pick_statements(pool)
    if not st:
        continue
    V.append(dict(**{f'm{i}': m[i] for i in range(5)}, **{f'b{i}': b[i] for i in range(5)}, **pref(st, 'a1')))
    if len(V) >= 60:
        break
T.write(V)
