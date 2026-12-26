"""Altmatura BHS – Teil A 2018-PT1, Teilaufgaben ohne SRDP-Gegenstück: Fallschirmsprung (c), Altenpflege (b, d), Die Genussformel (a, c1),
Pizzalieferdienst (a), Flussläufe und Pegelstände (a)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, r0, r1, r2, r3, r4

seed(42121)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Fallschirmsprung (c)
T = Alt('bhs-2018-PT1-A-fallschirmsprung', 'fallschirmsprung-sinkflug-lineare-hoehe-sprungdauer', 'Fallschirmsprung: lineare Höhenabnahme am Schirm und Gesamtdauer des Sprungs',
        ['teil a', 'lineare-funktion', 'modellieren', 'gleichung'], grade=10, diff=1)
T.context = 'Der Höhenmesser eines Fallschirmspringers zeigt [[o.t0]] s nach dem Absprung eine Meereshöhe von [[o.H]] m an. Ab dann sinkt er gleichmäßig jeweils [[o.dh]] m in [[o.dt]] s.'
T.mc('c1', 'A3 3.2', 'Wie lautet die Meereshöhe $h(t)$ (in m), wenn $t = 0$ der Zeitpunkt [[o.t0]] s nach dem Absprung ist ($t$ in s)?', 'Sinkgeschwindigkeit = $\\frac{[[o.dh]]}{[[o.dt]]}$ m/s.', '[[o.c1A]]')
T.mc('c2', 'A3 3.2', 'Der Springer landet auf einem Feld in [[o.L]] m Meereshöhe. Wie lange dauert der gesamte Sprung vom Absprung bis zur Landung?', '$h(t) = [[o.L]]$ lösen und die [[o.t0]] s davor addieren.', '[[o.c2A]]')
V = []
for t0, H, (dh, dt), L in grid([60, 55, 50, 65], [1300, 1500, 1200, 1400], [(100, 14), (100, 12), (50, 8), (100, 16), (80, 10)], [350, 420, 280, 500]):
    k = dh / dt
    tl = (H - L) / k
    o = dict(t0=t0, H=et(H, 0), dh=dh, dt=dt, L=L)
    kd = dm(round(k, 3))
    o.update(four('c1', f'$h(t) = {eu(H, 0)} - {kd} \\cdot t$', [f'$h(t) = {eu(H, 0)} - {dm(round(dt / dh, 3))} \\cdot t$', f'$h(t) = {eu(H, 0)} + {kd} \\cdot t$', f'$h(t) = {eu(H, 0)} - {dh} \\cdot t$', f'$h(t) = {kd} \\cdot t - {eu(H, 0)}$']))
    o.update(four('c2', f'rund {et(tl + t0, 0)} s', [f'rund {et(tl, 0)} s', f'rund {et(H / k + t0, 0)} s', f'rund {et((H - L) * k + t0, 0)} s', f'rund {et(tl - t0, 0)} s']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Altenpflege (b, d)
T = Alt('bhs-2018-PT1-A-altenpflege', 'altenpflege-bett-drehen-aufzug-rampenlaenge', 'Altenpflege: Bett im Aufzug drehen und Länge einer Rampe über Stufen',
        ['teil a', 'pythagoras', 'trigonometrie', 'formel-aufstellen'], grade=10, diff=1)
T.context = 'In einem Pflegeheim werden Aufzug und Rampen für Pflegebetten und Rollstühle geplant.'
T.mc('b1', 'A2 2.5', 'Der Aufzug hat eine rechteckige Grundfläche von [[o.l]] m × [[o.w]] m. Ein Pflegebett hat die Außenmaße [[o.a]] m × [[o.b]] m. Kann das Bett im Aufzug um 180° gedreht werden?',
     'Beim Drehen um den Mittelpunkt braucht das Bett einen Kreis mit der Bettdiagonale als Durchmesser.', '[[o.b1A]]')
T.mc('d1', 'A2 2.12', 'Eine geradlinige Rampe der Länge $x$ überwindet 3 Stufen der Höhe $h$ und Breite $b$. Ihre horizontale Projektion ist $[[o.proj]]$ lang (Rampenfuß im Abstand $y$ vor der ersten Stufe); der Neigungswinkel ist $\\alpha$. Welche Formel ist richtig?',
     'Rechtwinkeliges Dreieck: Ankathete = horizontale Projektion, Gegenkathete = Höhe $3h$, Hypotenuse = $x$.', '[[o.d1A]]')
V = []
for (l, w), (a, b), (proj, n) in grid([(4, 2.8), (3.6, 2.5), (4.2, 2.7), (3.8, 2.6), (4, 2.4)], [(2.4, 1.1), (2.2, 1.0), (2.5, 1.2), (2.3, 0.95), (2.1, 1.05)], [('2b + y', 2), ('3b + y', 3)]):
    d = math.hypot(a, b)
    if abs(d - w) < 0.02:
        continue
    ok = d < w
    tx = lambda s, v: f'{s}: Die Bettdiagonale ist rund {de(round(v, 2))} m lang, der Aufzug ist {de(w)} m breit.'
    o = dict(l=de(l), w=de(w), a=de(a), b=de(b), proj=proj)
    o.update(four('b1', tx('Ja' if ok else 'Nein', d), [tx('Nein' if ok else 'Ja', d), tx('Ja' if a + b < w else 'Nein', a + b), tx('Ja' if math.hypot(a, b / 2) < w else 'Nein', math.hypot(a, b / 2)), tx('Ja' if math.sqrt(a * b) < w else 'Nein', math.sqrt(a * b))]))
    nb = f'{n} \\cdot b'
    o.update(four('d1', f'$x = \\frac{{{nb} + y}}{{\\cos(\\alpha)}}$', [f'$x = ({nb} + y) \\cdot \\cos(\\alpha)$', f'$x = 3 \\cdot h \\cdot \\sin(\\alpha)$', f'$x = ({nb} + y) \\cdot \\tan(\\alpha)$', f'$x = \\frac{{{nb} + y}}{{\\sin(\\alpha)}}$', f'$x = \\frac{{3 \\cdot h}}{{\\cos(\\alpha)}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Die Genussformel (a, c1)
T = Alt('bhs-2018-PT1-A-die genussformel', 'genussformel-maximum-ei-kochzeit', 'Die Genussformel: maximaler Genuss und Kochzeit eines Eis',
        ['teil a', 'exponentialfunktion', 'extremwert', 'exponentialgleichung'], grade=11, diff=2)
T.context = 'In einem populärwissenschaftlichen Buch werden Zusammenhänge beim Kochen mathematisch beschrieben.'
T.mc('a1', 'A4 4.4', 'Der Genuss in Abhängigkeit von der Anzahl $n$ der Geschmacksrichtungen auf einem Teller wird durch $G(n) = e^{-[[o.c]](n - [[o.m]])^2}$ beschrieben (Werte von 0 bis 1). Bei welcher Anzahl ist der Genuss maximal, und wie groß ist $G([[o.n1]])$?',
     'Der Exponent ist höchstens 0; er ist 0 genau bei $n = [[o.m]]$.', '[[o.a1A]]')
T.mc('c1', 'A2 2.10', 'Die Innentemperatur eines gekochten Eis wird durch $T(t) = 100 - [[o.A]] \\cdot e^{-\\frac{[[o.p]] t}{[[o.q]]}}$ mit $t \\geq 3$ modelliert ($t$ … Kochzeit in min, $T(t)$ in °C). Nach welcher Kochzeit wird eine Innentemperatur von [[o.T]] °C erreicht?',
     'Gleichung nach $t$ umformen: $e^{-\\frac{[[o.p]] t}{[[o.q]]}} = \\frac{100 - [[o.T]]}{[[o.A]]}$, dann logarithmieren.', '[[o.c1A]]')
V = []
for (c, m, n1), (A, p, q), Tt in grid([('', 3, 5), ('0{,}5 \\cdot ', 3, 4), ('', 4, 2), ('0{,}5 \\cdot ', 4, 6), ('', 2, 4)], [(192, 25, 81), (180, 20, 75), (200, 30, 90), (170, 24, 80)], [84, 80, 75, 70]):
    cv = 0.5 if c else 1
    G = math.exp(-cv * (n1 - m) ** 2)
    t = -q / p * math.log((100 - Tt) / A)
    if t < 3:
        continue
    o = dict(c=c, m=m, n1=n1, A=A, p=p, q=q, T=Tt)
    o.update(four('a1', f'bei {m} Geschmacksrichtungen; $G({n1}) \\approx {r3(G)}$', [f'bei {m} Geschmacksrichtungen; $G({n1}) \\approx {r3(math.exp(-cv * abs(n1 - m)))}$' if abs(n1 - m) != 1 else f'bei {m} Geschmacksrichtungen; $G({n1}) \\approx {r3(1 - G)}$',
                                                                                    f'bei {m + 1} Geschmacksrichtungen; $G({n1}) \\approx {r3(G)}$', f'bei 0 Geschmacksrichtungen; $G({n1}) \\approx {r3(G)}$', f'bei {m} Geschmacksrichtungen; $G({n1}) \\approx {r3(math.exp(cv * (n1 - m) ** 2) / 100)}$']))
    o.update(four('c1', f'nach rund {de(round(t, 2))} min', [f'nach rund {de(round(-p / q * math.log((100 - Tt) / A), 2))} min', f'nach rund {de(round(-q / p * math.log(Tt / A), 2))} min', f'nach rund {de(round(q / p * math.log((100 - Tt) / A) + 2 * t, 2))} min',
                                                         f'nach rund {de(round(-q / p * math.log10((100 - Tt) / A), 2))} min']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pizzalieferdienst (a)
T = Alt('bhs-2018-PT1-A-pizzalieferdienst', 'pizzalieferdienst-klassen-median-standardabweichung-term', 'Pizzalieferdienst: Medianklasse und Term für die Standardabweichung klassierter Daten',
        ['teil a', 'median', 'standardabweichung', 'klassen', 'haeufigkeiten'], grade=10, diff=1)
T.context = 'Für 100 Pizzen wurden die Zustellzeiten erhoben und in 6 Klassen eingeteilt (Klasse: Zeitintervall in min, Klassenmitte, absolute Häufigkeit): [[o.tab]].'
T.mc('a1', 'A5 5.2', 'In welcher Klasse liegt der Median der Zustellzeiten?', 'Der Median ist der Wert in der Mitte der geordneten Liste (50. und 51. Wert).', '[[o.a1A]]')
T.mc('a2', 'A5 5.2', 'Mit den Klassenmitten erhält man $\\bar{x} = [[o.m]]$ min. Mit welchem Ausdruck kann die Standardabweichung $s$ näherungsweise berechnet werden?', 'Abweichungen der Klassenmitten quadrieren, mit den Häufigkeiten gewichten, durch 100 dividieren, Wurzel ziehen.', '[[o.a2A]]')
V = []
for hs in [(4, 48, 27, 11, 5, 5), (6, 30, 35, 15, 8, 6), (10, 25, 30, 20, 10, 5), (3, 20, 40, 22, 10, 5), (8, 42, 25, 15, 6, 4), (5, 35, 30, 18, 7, 5), (12, 38, 28, 12, 6, 4),
           (2, 18, 33, 27, 12, 8), (7, 40, 20, 18, 10, 5), (4, 27, 36, 20, 8, 5), (9, 31, 30, 16, 9, 5), (5, 22, 28, 25, 12, 8), (6, 45, 22, 14, 8, 5), (3, 25, 30, 25, 10, 7)]:
    for shift in (0, 10):
        mids = [5 + 10 * i + shift for i in range(6)]
        m = round(sum(x * h for x, h in zip(mids, hs)) / 100)
        cum, mc = 0, None
        for i, h in enumerate(hs):
            cum += h
            if cum >= 50 and mc is None:
                mc = i + 1
        tab = '; '.join(f'{i + 1}: $[{mids[i] - 5}; {mids[i] + 5}[$, {mids[i]}, {h}' for i, h in enumerate(hs))
        S = lambda terms, den: f'$s \\approx \\sqrt{{\\frac{{{terms}}}{{{den}}}}}$'
        ok = S(' + '.join(f'({x} - {m})^2 \\cdot {h}' for x, h in zip(mids, hs)), 100)
        wr = [S(' + '.join(f'({x} - {m})^2 \\cdot {h}' for x, h in zip(mids, hs)), 6), S(' + '.join(f'({x} - {m})^2' for x in mids), 6), S(' + '.join(f'({h} - {m})^2 \\cdot {x}' for x, h in zip(mids, hs)), 100),
              S(' + '.join(f'({x} - {m}) \\cdot {h}' for x, h in zip(mids, hs)), 100)]
        o = dict(tab=tab, m=m)
        o.update(four('a1', f'in Klasse {mc}', [f'in Klasse {i}' for i in range(1, 7)]))
        o.update(four('a2', ok, wr))
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- Flussläufe und Pegelstände (a)
T = Alt('bhs-2018-PT1-A-flussläufe und pegelstände', 'pegelstand-hochwasser-maximum-wendestelle-deuten', 'Flussläufe und Pegelstände: höchster Pegelstand und Bedeutung der Wendestelle',
        ['teil a', 'polynomfunktion', 'extremwert', 'wendepunkt', 'interpretation'], grade=12, diff=2)
T.context = 'Während eines Hochwassers wird der Pegelstand eines Flusses über eine Woche durch $p(t) = -[[o.a]] \\cdot 10^{-6} \\cdot t^3 + [[o.b]] \\cdot 10^{-4} \\cdot t^2 - [[o.c]] \\cdot t + [[o.d]]$ mit $0 \\leq t \\leq 168$ beschrieben ($t$ in h, $p(t)$ in m).'
T.mc('a1', 'A4 4.4', 'Um wie viel Meter liegt der höchste Pegelstand während des Hochwassers über dem üblichen Pegelstand von [[o.u]] m?', 'Maximum über $p\'(t) = 0$ (und Randwerte prüfen).', '[[o.a1A]]')
T.mc('a2', 'A4 4.4', 'Zur Zeit $t_1$ gilt $p\'\'(t_1) = 0$. Was bedeutet $t_1$ im Sachzusammenhang, und wie groß ist $t_1$?', 'An einer Wendestelle ist die Änderungsrate extremal.', '[[o.a2A]]')
V = []
for (a, b, c, d), u in grid([(3.5, 6.3, 0.011, 7.661), (3, 5.8, 0.012, 7.2), (4, 7, 0.015, 7.9), (3.2, 6, 0.01, 7.5), (2.8, 5.4, 0.009, 6.8), (3.8, 6.6, 0.013, 8.1)], [2.5, 3, 2, 3.5]):
    A, B = a * 1e-6, b * 1e-4
    p = lambda t: -A * t ** 3 + B * t ** 2 - c * t + d
    disc = (2 * B) ** 2 - 12 * A * c
    tm = (2 * B + math.sqrt(disc)) / (6 * A)
    pm = max(p(tm), p(0), p(168)) if 0 <= tm <= 168 else max(p(0), p(168))
    tw = B / (3 * A)
    o = dict(a=dm(a), b=dm(b), c=dm(c), d=dm(d), u=de(u))
    o.update(four('a1', f'um rund {de(round(pm - u, 2))} m', [f'um rund {de(round(pm, 2))} m', f'um rund {de(round(p(tw) - u, 2))} m', f'um rund {de(round(d - u, 2))} m', f'um rund {de(round(p(168) - u, 2))} m' if abs(p(168) - pm) > 0.01 else f'um rund {de(round(pm - u + 1, 2))} m']))
    o.update(four('a2', f'Bei $t_1 \\approx {r1(tw)}$ h steigt der Pegel am stärksten.', [f'Bei $t_1 \\approx {r1(tw)}$ h ist der Pegelstand am höchsten.', f'Bei $t_1 \\approx {r1(tm)}$ h steigt der Pegel am stärksten.',
                                                                                     f'Bei $t_1 \\approx {r1(tw)}$ h sinkt der Pegel am stärksten.', f'Bei $t_1 \\approx {r1(tw)}$ h ist der Pegelstand wieder auf dem üblichen Niveau.']))
    V.append(o)
T.write(V)
