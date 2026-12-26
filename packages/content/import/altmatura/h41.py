"""Altmatura BHS – Teil B 2017-PT3/2018-PT1, Teile ohne SRDP-Gegenstück: Elektrische Bauteile HTL (a, c2, c3), Wings for Life World Run HTL (b, c),
Smartphones HAK (b1, c; HUM- und HTL-Fassung sind Teilmengen)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid

seed(32141)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Elektrische Bauteile (HTL)
T = Alt('bhs-2017-PT3-B-HTL-elektrische bauteile', 'elektrische-bauteile-kondensator-tangente-mittelwert-kettenregel', 'Elektrische Bauteile: Tangente beim Entladen, linearer Mittelwert beim Laden, Kettenregel',
        ['teil b', 'exponentialfunktion', 'tangente', 'mittelwert', 'integral', 'kettenregel'], grade=12, diff=3, mins=20)
T.context = 'Spannungsverläufe an Kondensatoren werden durch Exponentialfunktionen beschrieben ($t$ in s, Spannung in V).'
T.mc('a', ['B-HTL 4.1', 'A4 4.4'], 'Beim Entladen gilt $u(t) = [[o.U0]] \\cdot e^{-t/[[o.tau]]}$. Wie lautet die Gleichung der Tangente an den Graphen von $u$ an der Stelle $t = 0$?', '$u\'(t) = -\\frac{U_0}{\\tau} \\cdot e^{-t/\\tau}$', '[[o.aA]]')
T.mc('c2', ['B-HTL 4.5', 'A4 4.8'], 'Beim Laden gilt $u(t) = [[o.U]] \\cdot \\left(1 - e^{-t/[[o.ta]]}\\right)$. Im Zeitintervall $\\lbrack t_1;\\ t_2 \\rbrack$ steigt die Spannung von $u(t_1) = [[o.u1]]$ V auf $u(t_2) = [[o.u2]]$ V. Wie groß ist der lineare Mittelwert der Spannung in diesem Intervall?',
     '$t_1$, $t_2$ berechnen, dann $\\bar{u} = \\frac{1}{t_2 - t_1} \\int_{t_1}^{t_2} u(t)\\,dt$.', '[[o.c2A]]')
T.mc('c3', ['B-HTL 4.4', 'A4 4.4'], 'Jemand berechnet für dieses $u$ die Ableitung als $\\frac{du}{dt} = -[[o.U]] \\cdot e^{-t/[[o.ta]]}$. Welche Ableitungsregel wurde missachtet?', 'Der Exponent ist eine Funktion von $t$.', '[[o.c3A]]')
V = []
for (U0, tau), (U, ta), (u1f, u2f) in grid([(12, 0.5), (24, 2), (9, 0.3), (40, 0.8), (230, 5), (15, 1.5)], [(40, 0.24), (12, 0.5), (24, 1.2), (30, 0.4), (60, 2)], [(1 / 8, 3 / 4), (1 / 4, 5 / 6), (1 / 10, 1 / 2), (1 / 5, 9 / 10)]):
    o = dict(U0=U0, tau=dm(tau), U=U, ta=dm(ta))
    k = U0 / tau
    tg = lambda c, m: f'$y = {dm(round(c, 2))} - {dm(round(m, 2))} \\cdot t$'
    o.update(four('a', tg(U0, k), [tg(U0, U0 * tau), tg(U0, U0), tg(U0, k / 2), tg(k, U0)]))
    u1, u2 = round(U * u1f, 1), round(U * u2f, 1)
    o.update(u1=de(u1), u2=de(u2))
    u = lambda t: U * (1 - math.exp(-t / ta))
    t1, t2 = -ta * math.log(1 - u1 / U), -ta * math.log(1 - u2 / U)
    mean = U - U * ta * (math.exp(-t1 / ta) - math.exp(-t2 / ta)) / (t2 - t1)
    vv = lambda x: f'rund {de(round(x, 2))} V'
    o.update(four('c2', vv(mean), [vv((u1 + u2) / 2), vv(U * ta * (math.exp(-t1 / ta) - math.exp(-t2 / ta))), vv(U / 2), vv(u((t1 + t2) / 2) * 1.08)]))
    o.update(four('c3', 'die Kettenregel (die innere Ableitung $-\\frac{1}{' + dm(ta) + '}$ fehlt)',
                  ['die Produktregel', 'die Quotientenregel', 'die Summenregel (die Konstante wurde nicht abgeleitet)', 'die Potenzregel']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wings for Life World Run (HTL)
T = Alt('bhs-2018-PT1-B-HTL-wings for life world run', 'wings-for-life-herzfrequenz-mittelwert-schwerpunkt-sinus', 'Wings for Life World Run: mittlere Herzfrequenz und Schwerpunktbewegung als Sinusfunktion',
        ['teil b', 'integral', 'mittelwert', 'winkelfunktion', 'periode', 'amplitude'], grade=12, diff=2, mins=15)
T.context = 'Beim Laufen werden Herzfrequenz und Körperbewegung von Läuferinnen und Läufern untersucht.'
T.mc('b1', ['B-HTL 4.5', 'A4 4.8'], 'Der zeitliche Verlauf der Herzfrequenz einer Läuferin wird durch $p$ beschrieben (Herzfrequenz in Schlägen pro Minute, Zeit in Minuten). Ein Rechteck der Breite $t_1 = [[o.t1]]$ und der Höhe $h$ hat denselben Flächeninhalt wie die Fläche unter dem Graphen von $p$ im Intervall $\\lbrack 0;\\ t_1 \\rbrack$. Was bedeutet $h$, und wie berechnet man es?',
     'Fläche des Rechtecks: $t_1 \\cdot h$', '[[o.b1A]]')
T.mc('c', ['B-HTL 3.3', 'A3 3.4'], 'Die Höhe des Körperschwerpunkts beim Laufen ist $h(t) = [[o.A]] \\cdot \\sin([[o.k]] \\cdot \\pi \\cdot t) + [[o.m]]$ ($t$ in s, $h(t)$ in cm). Welche Werte haben die Periodendauer, die größte und die kleinste Höhe?',
     'Periode $= \\frac{2\\pi}{\\omega}$; Extremwerte $= m \\pm A$', '[[o.cA]]')
V = []
for t1, (A, k, m) in grid([20, 30, 45, 60, 90], [(5, 6, 110), (4, 5, 105), (6, 4, 115), (3, 6, 100), (5, 3, 108), (4, 8, 112), (7, 5, 120)]):
    o = dict(t1=t1, A=A, k=k, m=m)
    ok = f'$h$ ist die mittlere Herzfrequenz in den ersten {t1} Minuten; $h = \\frac{{1}}{{{t1}}} \\cdot \\int_0^{{{t1}}} p(t)\\,dt$'
    wr = [f'$h$ ist die maximale Herzfrequenz in den ersten {t1} Minuten; $h = \\max p(t)$',
          f'$h$ ist die Gesamtzahl der Herzschläge in den ersten {t1} Minuten; $h = \\int_0^{{{t1}}} p(t)\\,dt$',
          f'$h$ ist die mittlere Herzfrequenz in den ersten {t1} Minuten; $h = {t1} \\cdot \\int_0^{{{t1}}} p(t)\\,dt$',
          f'$h$ ist die mittlere Änderung der Herzfrequenz; $h = \\frac{{p({t1}) - p(0)}}{{{t1}}}$']
    o.update(four('b1', ok, wr))
    P = 2 / k
    pr = lambda per, hi, lo: f'Periode ${dm(round(per, 3))}$ s; größte Höhe ${dm(hi)}$ cm; kleinste Höhe ${dm(lo)}$ cm'
    o.update(four('c', pr(P, m + A, m - A), [pr(1 / k, m + A, m - A), pr(2 * math.pi / k, m + A, m - A), pr(P, m + 2 * A, m - 2 * A), pr(P, m + A, m), pr(k / 2, m + A, m - A)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Smartphones (HAK, HUM, HTL)
T = Alt('bhs-2018-PT1-B-HAK-smartphones', 'smartphones-ladestand-grenzwert-verkaufszahlen-logistisch-wendestelle', 'Smartphones: Grenzwert beim Aufladen und logistisches Modell der Verkaufszahlen',
        ['teil b', 'exponentialfunktion', 'grenzwert', 'logistisches-wachstum', 'wendestelle'], grade=12, diff=2, mins=15,
        also=['bhs-2018-PT1-B-HUM-smartphones', 'bhs-2018-PT1-B-HTL-smartphones'])
T.context = 'Der Akku-Ladestand eines Smartphones beim Aufladen und die weltweiten Verkaufszahlen von Smartphones werden modelliert.'
T.mc('b1', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1'], 'Beim Aufladen gilt $A(t) = 100 - [[o.c0]] \\cdot e^{-\\lambda \\cdot t}$ mit $\\lambda > 0$ ($t$ in h, $A(t)$ in %). Warum nähern sich die Funktionswerte mit wachsendem $t$ dem Wert 100?',
     'Verhalten von $e^{-\\lambda t}$ für $t \\to \\infty$', '[[o.b1A]]')
T.mc('c1', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1'], 'Die Anzahl der bis zur Zeit $t$ insgesamt verkauften Smartphones (in Millionen Stück) ist $S(t) = \\frac{[[o.K]]}{1 + [[o.c]] \\cdot e^{-[[o.r]] \\cdot t}}$ ($t$ in Jahren, $t = 0$ entspricht dem Beginn des Jahres 2010). Wie viele Smartphones wurden demnach bis zum Beginn des Jahres [[o.Y]] insgesamt verkauft?',
     '$t = [[o.ty]]$ einsetzen.', '[[o.c1A]]')
T.mc('c2', ['B-HAK 3.5', 'B-HUM 3.5', 'B-HTL 4.1'], 'Der Graph von $S\'$ hat an der Stelle $t \\approx [[o.tw]]$ einen Hochpunkt. Welche mathematische Bedeutung hat diese Stelle für die Funktion $S$?',
     'Extremstelle von $S\'$ ↔ Wendestelle von $S$', '[[o.c2A]]')
V = []
for c0, (K, c, r), Y in grid([85, 80, 70, 90], [(1918, 4.84, 0.54), (2200, 5.5, 0.5), (1600, 4.2, 0.6), (2500, 6, 0.45), (1800, 3.9, 0.55)], [2016, 2018, 2020, 2022]):
    ty = Y - 2010
    o = dict(c0=c0, K=K, c=dm(c), r=dm(r), Y=Y, ty=ty)
    o.update(four('b1', f'Für $t \\to \\infty$ geht $e^{{-\\lambda t}}$ gegen 0, also geht ${c0} \\cdot e^{{-\\lambda t}}$ gegen 0 und $A(t)$ gegen 100.',
                  [f'Für $t \\to \\infty$ geht $e^{{-\\lambda t}}$ gegen 1, also geht $A(t)$ gegen 100.', f'$A(0) = 100$, und $A$ ist streng monoton fallend.',
                   f'Für $t \\to \\infty$ geht $e^{{-\\lambda t}}$ gegen $\\infty$, also wird ${c0} \\cdot e^{{-\\lambda t}}$ von 100 abgezogen.', 'Weil $\\lambda$ positiv ist, ist $A(t)$ immer größer als 100.']))
    S = K / (1 + c * math.exp(-r * ty))
    mm = lambda x: f'rund {de(round(x))} Millionen Stück'
    o.update(four('c1', mm(S), [mm(K / (1 + c * math.exp(-r * (ty + 1)))), mm(K / (1 + c * math.exp(-r * (ty - 1)))), mm(K), mm(K / (1 + c))]))
    o['tw'] = de(round(math.log(c) / r, 1))
    o.update(four('c2', 'Wendestelle von $S$: Dort ist die Zunahme der Verkaufszahlen am größten.',
                  ['Hochpunkt von $S$: Dort wurden insgesamt am meisten Smartphones verkauft.', 'Nullstelle von $S$: Ab dort werden keine Smartphones mehr verkauft.',
                   'Tiefpunkt von $S$: Dort ist die Zunahme der Verkaufszahlen am kleinsten.', 'Sattelpunkt von $S$: Dort wächst $S$ nicht.']))
    V.append(o)
T.write(V)
