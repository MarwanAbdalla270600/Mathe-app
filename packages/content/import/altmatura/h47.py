"""Altmatura BHS – Teil B 2019-PT1, Teile ohne SRDP-Gegenstück: Bahnsteige BAfEP/HTL (b), Wein HTL (a1, b1, c). Blutdruck HTL: im SRDP-Pool bzw. grafikgebunden."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid

seed(32147)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Bahnsteige (BAfEP, HTL)
T = Alt('bhs-2019-PT1-B-BAFEP-bahnsteige', 'bahnsteige-holzkonstruktion-formel-sinussatz', 'Bahnsteige: Holzkonstruktion – Formel für eine Höhe und Sinussatz',
        ['teil b', 'trigonometrie', 'sinussatz', 'formel'], grade=11, diff=2, mins=15, also=['bhs-2019-PT1-B-HTL-bahnsteige'])
T.context = ('Eine Holzkonstruktion überdacht einen Bahnsteig. Die senkrechte Stütze steht auf der $x$-Achse (Bahnsteig) und reicht bis $A$; $B$ liegt auf der Stütze unterhalb von $A$. '
             'Vom Punkt $A$ verläuft der Dachbalken $AD$ schräg nach oben; er schließt mit der Stütze (Richtung nach unten) den Winkel $\\alpha > 90°$ ein. Von $B$ führt eine Strebe zum Punkt $C$ auf dem Dachbalken; sie schließt mit der Stütze (Richtung nach unten) den Winkel $\\beta$ ein. $E$ ist der Fußpunkt der Stütze, $F$ der Fußpunkt des Lotes von $D$ auf den Bahnsteig.')
T.mc('b1', ['B-BAFEP 2.2', 'A2 2.12'], 'Mit welcher Formel berechnet man $\\overline{DF}$ aus $\\overline{AE}$, $\\overline{AD}$ und $\\alpha$?', 'Der Dachbalken steigt gegenüber der Waagrechten um $\\alpha - 90°$ an.', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 2.2', 'B-HTL 2.1', 'A2 2.12'], 'Es gilt $A = (0 \\mid [[o.ya]])$, $B = (0 \\mid [[o.yb]])$, $\\alpha = [[o.al]]°$ und $\\beta = [[o.be]]°$. Wie lang ist die Strebe $\\overline{BC}$?',
     'Im Dreieck $ABC$: Winkel bei $A$ ist $\\alpha$, Winkel bei $B$ ist $180° - \\beta$; Sinussatz.', '[[o.b2A]]')
V = []
for (ya, yb), al, be in grid([(4, 2.8), (4.5, 3), (5, 3.6), (3.8, 2.6), (4.2, 3.2)], [100, 104, 108, 112], [120, 123, 127, 130, 135]):
    g = be - al
    if g < 10:
        continue
    ab = ya - yb
    bc = ab * math.sin(math.radians(al)) / math.sin(math.radians(g))
    o = dict(ya=dm(ya), yb=dm(yb), al=al, be=be)
    fm = lambda s: f'$\\overline{{DF}} = {s}$'
    o.update(four('b1', fm('\\overline{AE} + \\overline{AD} \\cdot \\sin(\\alpha - 90°)'), [fm('\\overline{AE} + \\overline{AD} \\cdot \\cos(\\alpha - 90°)'), fm('\\overline{AE} + \\overline{AD} \\cdot \\sin(\\alpha)'),
                                                                                         fm('\\overline{AE} - \\overline{AD} \\cdot \\sin(\\alpha - 90°)'), fm('\\overline{AD} \\cdot \\sin(\\alpha - 90°)')]))
    m = lambda x: f'rund {de(round(x, 2))} m'
    o.update(four('b2', m(bc), [m(ab * math.cos(math.radians(al)) ** 2 / math.sin(math.radians(g)) + ab), m(ab * math.sin(math.radians(180 - be)) / math.sin(math.radians(g))), m(ab / math.sin(math.radians(g))), m(ab * math.sin(math.radians(al)) / math.sin(math.radians(be)))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wein (HTL)
T = Alt('bhs-2019-PT1-B-HTL-wein', 'wein-gaerung-differenzenquotient-oechsle-erwaermung-dgl', 'Wein: Differenzenquotient beim Gären, Oechsle-Funktion und Erwärmung als Differenzialgleichung',
        ['teil b', 'differenzenquotient', 'quadratische-funktion', 'differenzialgleichung', 'exponentialfunktion'], grade=13, diff=3, mins=25)
T.context = 'Ein Winzer beobachtet Gärung, Zuckergehalt und Lagertemperatur seines Weins.'
T.mc('a1', ['B-HTL 4.4', 'A4 4.1'], 'Der Alkoholgehalt liegt am Tag [[o.d1]] bei [[o.p1]] % und am Tag [[o.d2]] bei [[o.p2]] %. Was bedeutet der Ausdruck $\\frac{[[o.p2m]] - [[o.p1m]]}{[[o.d2]] - [[o.d1]]}$?', 'Differenzenquotient', '[[o.a1A]]')
T.mc('b1', ['B-HTL 3.3', 'A3 3.4'], 'Der Zusammenhang zweier Messskalen für den Zuckergehalt ist $O(K) = K \\cdot (a K + b)$ mit $a, b > 0$. Welche Beschreibung passt zum Graphen von $O$?', 'Nullstellen von $K \\cdot (aK + b)$; Vorzeichen von $a$', '[[o.b1A]]')
T.mc('c1', ['B-HTL 4.6', 'A4 4.4'], 'Ein Wein mit [[o.T0]] °C wird in einen Raum mit [[o.TU]] °C gebracht. Die momentane Änderungsrate seiner Temperatur ist direkt proportional zur Differenz zwischen Umgebungs- und Weintemperatur (Faktor $k$). Welche Differenzialgleichung beschreibt die Erwärmung?',
     'Änderungsrate $\\frac{dT}{dt}$ proportional zu $T_U - T$', '[[o.c1A]]')
T.mc('c2', ['B-HTL 4.6', 'A4 4.4'], 'Nach [[o.t1]] min hat der Wein [[o.T1]] °C. Welche Lösung der Differenzialgleichung beschreibt den Erwärmungsprozess ($t$ in min)?', 'Allgemeine Lösung $T(t) = T_U - C \\cdot e^{-k t}$; $C$ aus $T(0)$, $k$ aus $T([[o.t1]])$', '[[o.c2A]]')
T.mc('c3', ['B-HTL 4.6', 'A3 3.2'], 'Wie lange dauert es, bis der Wein ausgehend von [[o.T0]] °C eine Temperatur von [[o.T2]] °C erreicht?', '$T(t) = [[o.T2]]$ nach $t$ lösen', '[[o.c3A]]')
V = []
for (d1, p1, d2, p2), (T0, TU, t1, T1, T2) in grid([(2, 1.4, 4, 3.6), (1, 0.8, 3, 2.9), (3, 2.5, 6, 6.1), (2, 1.9, 5, 5.2), (4, 3.6, 7, 7.8)],
                                                  [(10, 20, 20, 12, 15), (8, 22, 15, 10, 16), (12, 24, 30, 15, 20), (6, 18, 25, 8, 12), (10, 25, 10, 12, 18)]):
    o = dict(d1=d1, d2=d2, p1=de(p1), p2=de(p2), p1m=dm(p1), p2m=dm(p2), T0=T0, TU=TU, t1=t1, T1=T1, T2=T2)
    r = (p2 - p1) / (d2 - d1)
    o.update(four('a1', f'die mittlere Zunahme des Alkoholgehalts pro Tag zwischen Tag {d1} und Tag {d2} (rund {de(round(r, 2))} Prozentpunkte pro Tag)',
                  [f'die Zunahme des Alkoholgehalts zwischen Tag {d1} und Tag {d2} (rund {de(round(p2 - p1, 2))} Prozentpunkte)', f'den mittleren Alkoholgehalt zwischen Tag {d1} und Tag {d2}',
                   f'die momentane Zunahme des Alkoholgehalts am Tag {d2}', f'die prozentuelle Zunahme des Alkoholgehalts zwischen Tag {d1} und Tag {d2}']))
    o.update(four('b1', 'eine nach oben offene Parabel mit den Nullstellen $K = 0$ und $K = -\\frac{b}{a}$',
                  ['eine nach unten offene Parabel mit den Nullstellen $K = 0$ und $K = -\\frac{b}{a}$', 'eine nach oben offene Parabel mit den Nullstellen $K = 0$ und $K = \\frac{b}{a}$',
                   'eine nach oben offene Parabel mit den Nullstellen $K = 0$ und $K = -\\frac{a}{b}$', 'eine Gerade durch den Ursprung mit der Steigung $\\frac{b}{a}$']))
    dg = lambda s: f'$\\frac{{dT}}{{dt}} = {s}$'
    o.update(four('c1', dg(f'k \\cdot ({TU} - T)'), [dg(f'k \\cdot T'), dg(f'k \\cdot ({TU} - {T0})'), dg(f'-k \\cdot ({TU} - T) \\cdot T'), dg(f'k \\cdot (T - {T0})')]))
    C = TU - T0
    k = -math.log((TU - T1) / C) / t1
    sl = lambda c, kk: f'$T(t) = {TU} - {c} \\cdot e^{{-{dm(round(kk, 5))} t}}$'
    o.update(four('c2', sl(C, k), [sl(TU, k), sl(C, k * t1), sl(C, k / 2), sl(T0, k)]))
    t2 = -math.log((TU - T2) / C) / k
    mm = lambda x: f'rund {de(round(x, 1))} min'
    o.update(four('c3', mm(t2), [mm(t1 * (T2 - T0) / (T1 - T0)), mm(t2 / 2), mm(math.log(2) / k * 2), mm(-math.log((T2 - T0) / C) / k)]))
    V.append(o)
T.write(V)

skip('bhs-2019-PT1-B-HTL-blutdruck', 'im-srdp-pool', 'a und b2/b3 im SRDP-Pool (srdp-bhs-a-blutdruck-wirkstoff-stammfunktion-abbau, srdp-bhs-a-blutdruck-sinus-parameter); b1 nur in der Abbildung')
