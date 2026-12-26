"""Altmatura BHS – Teil B 2025-PT3, Teile ohne SRDP-Gegenstück: Mondrakete Saturn V HTL (a, b), Photovoltaikanlagen HTL (a, b1);
Vergnügungspark, Schafbergbahn und Malbedarf übersprungen (SRDP-Pool bzw. grafikgebunden)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, solve

seed(33490)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- Mondrakete Saturn V (HTL)
T = Alt('bhs-2025-PT3-B-HTL-mondrakete saturn v', 'mondrakete-schubduese-wurzelfunktion-gleichungssystem-volumen-raketenmasse', 'Mondrakete Saturn V: Schubdüse als Rotationskörper und stückweise lineare Raketenmasse',
        ['teil b', 'wurzelfunktion', 'gleichungssystem', 'rotationskoerper', 'volumen', 'lineare funktion'], grade=12, diff=3, mins=14)
T.context = 'Die Form einer Schubdüse entsteht durch Rotation des Graphen von $f(x) = a \\cdot \\sqrt{x + b} + c$ für $0 \\leq x \\leq [[o.L]]$ um die $x$-Achse ($x$, $f(x)$ in m; $a, b, c > 0$). Der Graph verläuft durch $A = (0 \\mid [[o.yA]])$ und $B = ([[o.L]] \\mid [[o.yB]])$.'
T.mc('a2', ['B-HTL 3.3'], 'Der Steigungswinkel von $f$ an der Stelle $x = [[o.L]]$ beträgt $[[o.al]]°$. Welches Gleichungssystem liefert $a$, $b$ und $c$?', '$f\'(x) = \\frac{a}{2} \\cdot (x + b)^{-\\frac{1}{2}}$; Steigung $= \\tan\\alpha$', '[[o.a2A]]')
T.mc('a3', ['B-HTL 4.5'], 'Für die weitere Rechnung gilt $a = [[o.a]]$, $b = [[o.b]]$, $c = [[o.c]]$. Wie groß ist das Volumen des Rotationskörpers?', '$V = \\pi \\int_0^{[[o.L]]} f(x)^2\\,dx$', '[[o.a3A]]')
T.mc('b1', ['B-HTL 3.2'], 'Die Masse der Rakete (in t, $t$ in s) ist $m(t) = [[o.m0]] - [[o.k1]] t$ für $0 \\leq t < [[o.t1]]$ und $m(t) = [[o.m1]] - [[o.k2]] t$ für $[[o.t1]] \\leq t < [[o.t2]]$. Zu welchem Zeitpunkt im zweiten Intervall beträgt die Masse nur mehr [[o.p]] % der Startmasse?', '$[[o.m1]] - [[o.k2]] t = [[o.pp]] \\cdot [[o.m0]]$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 3.2'], 'Unmittelbar nach dem Abstoßen der zweiten Stufe ($t = [[o.t2]]$) beträgt die Masse $[[o.m2]]$ t, danach nimmt sie um $[[o.k3]]$ t pro Sekunde ab. Wie lautet $m(t)$ ab $t = [[o.t2]]$?', 'Gerade durch $([[o.t2]] \\mid [[o.m2]])$ mit Steigung $-[[o.k3]]$', '[[o.b2A]]')
V = []
for (L, yA, yB, al), (m0, k1, t1, m1, k2, t2, m2, k3), p in grid(
        [(3.5, 0.45, 1.78, 13), (3, 0.45, 1.6, 12), (4, 0.5, 1.9, 11), (3.8, 0.48, 1.85, 12)],
        [(2770, 12.89, 165, 790, 1.19, 525, 123.6, 0.216), (2900, 13.2, 160, 820, 1.25, 520, 130.4, 0.22), (2600, 12.1, 170, 750, 1.1, 530, 118.2, 0.2)],
        [20, 25, 22, 18]):
    tz = (m1 - p / 100 * m0) / k2
    if not t1 <= tz < t2:
        continue
    tn = math.tan(math.radians(al))
    b = solve(lambda bb: 2 * tn * math.sqrt(L + bb) * (math.sqrt(L + bb) - math.sqrt(bb)) - (yB - yA), 1e-6, 50)
    a = round(2 * tn * math.sqrt(L + b), 4)
    c = round(yA - a * math.sqrt(b), 4)
    b = round(b, 4)
    if c <= 0:
        continue
    f = lambda x: a * math.sqrt(x + b) + c
    Vol = math.pi * simpson(lambda x: f(x) ** 2, 0, L)
    o = dict(L=dm(L), yA=dm(yA), yB=dm(yB), al=al, a=dm(a), b=dm(b), c=dm(c), m0=m0, k1=dm(k1), t1=t1, m1=m1, k2=dm(k2), t2=t2, p=p, pp=dm(p / 100), m2=dm(m2), k3=dm(k3))
    ta = f'\\tan({al}°)'
    sy = lambda e1, e2, e3: f'${e1}$; ${e2}$; ${e3}$'
    L_ = dm(L)
    ok = sy(f'{dm(yA)} = a \\sqrt{{b}} + c', f'{dm(yB)} = a \\sqrt{{{L_} + b}} + c', f'{ta} = \\frac{{a}}{{2 \\sqrt{{{L_} + b}}}}')
    o.update(four('a2', ok, [sy(f'{dm(yA)} = a \\sqrt{{b}} + c', f'{dm(yB)} = a \\sqrt{{{L_} + b}} + c', f'{al} = \\frac{{a}}{{2 \\sqrt{{{L_} + b}}}}'),
                             sy(f'{dm(yA)} = a \\sqrt{{b}} + c', f'{dm(yB)} = a \\sqrt{{{L_} + b}} + c', f'{ta} = a \\sqrt{{{L_} + b}} + c'),
                             sy(f'{dm(yA)} = a + b + c', f'{dm(yB)} = a \\sqrt{{{L_} + b}} + c', f'{ta} = \\frac{{a}}{{2 \\sqrt{{{L_} + b}}}}'),
                             sy(f'{dm(yA)} = a \\sqrt{{b}} + c', f'{dm(yB)} = a \\sqrt{{{L_}}} + b + c', f'{ta} = \\frac{{a}}{{2}} \\sqrt{{{L_} + b}}')]))
    vv = lambda v: f'rund ${dm(round(v, 2))}$ m³'
    o.update(four('a3', vv(Vol), [vv(Vol / math.pi), vv(math.pi * simpson(f, 0, L)), vv(math.pi * yB ** 2 * L), vv(math.pi * (yA ** 2 + yB ** 2) / 2 * L * 1.3)]))
    ts = lambda v: f'nach rund ${dm(round(v, 1))}$ s'
    o.update(four('b1', ts(tz), [ts((m0 - p / 100 * m0) / k1), ts((m1 - p / 100 * m1) / k2), ts(m1 / k2 * p / 100 + t1), ts(tz - t1)]))
    mm = lambda e: f'$m(t) = {e}$'
    o.update(four('b2', mm(f'{dm(m2)} - {dm(k3)} \\cdot (t - {t2})'), [mm(f'{dm(m2)} - {dm(k3)} \\cdot t'), mm(f'{dm(m2)} + {dm(k3)} \\cdot (t - {t2})'),
                                                                       mm(f'{dm(m2)} - {dm(k3)} \\cdot (t + {t2})'), mm(f'{t2} - {dm(k3)} \\cdot (t - {dm(m2)})')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Photovoltaikanlagen (HTL)
T = Alt('bhs-2025-PT3-B-HTL-photovoltaikanlagen', 'photovoltaik-exponentialmodell-verdopplungszeit-ertragsverhaeltnis', 'Photovoltaikanlagen: Exponentielles Leistungswachstum, Verdopplungszeit und Ertragsvergleich',
        ['teil b', 'exponentialfunktion', 'verdopplungszeit', 'integral', 'interpretation'], grade=11, diff=2, mins=8)
T.context = 'Die Gesamtleistung aller Photovoltaikanlagen wird durch $P(t) = a \\cdot b^t$ beschrieben ($t$ in Jahren ab Beginn des Jahres [[o.y0]], $P(t)$ in GW). Zu Beginn des Jahres [[o.y0]] betrug sie [[o.P0]] GW, zu Beginn des Jahres [[o.y1]] [[o.P1]] GW.'
T.mc('a1', ['B-HTL 2.2'], 'Wie lautet $P(t)$, und wie groß ist die Verdopplungszeit?', '$b = \\left(\\frac{P_1}{P_0}\\right)^{1/\\Delta t}$; $t_2 = \\frac{\\ln 2}{\\ln b}$', '[[o.a1A]]')
T.mc('b1', ['B-HTL 4.5'], 'Für die Leistung $f$ bei Südausrichtung und $g$ bei Ost-West-Ausrichtung an einem Sommertag (Tagesdauer [[o.T]] h) gilt $\\frac{\\int_0^{[[o.T]]} f(t)\\,dt}{\\int_0^{[[o.T]]} g(t)\\,dt} = [[o.r]]$. Was bedeutet das?', 'Integral der Leistung = Ertrag (Energie)', '[[o.b1A]]')
V = []
for (y0, P0, y1, P1), (T_, r) in grid([(2002, 2, 2017, 400), (2005, 5, 2020, 700), (2000, 1.5, 2015, 230), (2008, 15, 2022, 1100), (2004, 3, 2018, 480)], [(18, 0.97), (16, 0.94), (17, 1.05), (18, 1.08), (15, 0.92)]):
    n = y1 - y0
    b = (P1 / P0) ** (1 / n)
    td = math.log(2) / math.log(b)
    o = dict(y0=y0, y1=y1, P0=de(P0), P1=P1, T=T_, r=dm(r))
    ans = lambda bb, t: f'$P(t) = {dm(P0)} \\cdot {dm(round(bb, 4))}^t$; Verdopplungszeit rund ${dm(round(t, 2))}$ Jahre'
    o.update(four('a1', ans(b, td), [ans(P1 / P0 / n, td), ans(b, n / 2), ans(b, math.log(2) * b), ans((P1 - P0) / n, td * 2)]))
    diff = round(abs(1 - r) * 100)
    more = 'kleiner' if r < 1 else 'größer'
    oth = 'größer' if r < 1 else 'kleiner'
    o.update(four('b1', f'Der Tagesertrag bei Südausrichtung ist um {diff} % {more} als bei Ost-West-Ausrichtung.',
                  [f'Der Tagesertrag bei Südausrichtung ist um {diff} % {oth} als bei Ost-West-Ausrichtung.', f'Die maximale Leistung bei Südausrichtung ist um {diff} % {more} als bei Ost-West-Ausrichtung.',
                   f'Bei Südausrichtung wird ${dm(r)}$-mal so lange Strom erzeugt wie bei Ost-West-Ausrichtung.', f'Die mittlere Leistung bei Südausrichtung beträgt ${dm(r)}$ kW.']))
    V.append(o)
T.write(V)

skip('bhs-2025-PT3-B-HTL-im vergnügungspark', 'im-srdp-pool', 'Freifallturm und Lasertag (a, b) im SRDP-Pool')
skip('bhs-2025-PT3-B-BAFEP-schafbergbahn', 'im-srdp-pool', 'Winkel zwischen den Seen im SRDP-Pool; Kraftzerlegung nur grafisch')
skip('bhs-2025-PT3-B-HAK-malbedarf', 'im-srdp-pool', 'Grenzkosten-Graph und Farbstifte im SRDP-Pool; c grafikgebunden')
skip('bhs-2025-PT3-B-HUM-malbedarf', 'im-srdp-pool', 'Grenzkosten-Graph und Farbstifte im SRDP-Pool; c grafikgebunden')
