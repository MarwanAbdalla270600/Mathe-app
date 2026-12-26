"""Altmatura BHS – Teil A 2022-PT3, Teilaufgaben ohne SRDP-Gegenstück: Kaffeekapseln (c), Testfahrten (c), Feinstaub (b, c2),
Sonnenblumen (a2, b2, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, sci, r0, r1, r2, r3, r4

seed(42730)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kaffeekapseln (c)
T = Alt('bhs-2022-PT3-A-kaffeekapseln', 'kaffeekapseln-aluminium-wuerfel-kantenlaenge', 'Kaffeekapseln: Kantenlänge eines Würfels aus dem jährlich benötigten Aluminium',
        ['teil a', 'wuerfel', 'dichte', 'einheiten', 'wurzel'], grade=10, diff=1)
T.context = 'Ein Betrieb produziert jährlich [[o.N]] Kaffeekapseln. Für eine Kapsel werden [[o.g]] g Aluminium benötigt. Die Dichte von Aluminium beträgt 2,7 g/cm³ ($m = \\varrho \\cdot V$).'
T.mc('c1', ['A1 1.3', 'A2 2.5'], 'Die jährlich benötigte Menge Aluminium wird in einen Würfel gegossen. Wie lang ist eine Kante dieses Würfels?', '$V = \\frac{m}{\\varrho}$ in cm³, dann $a = \\sqrt[3]{V}$.', '[[o.c1A]]')
V = []
for (N, Nt), g in grid([(2e9, '2 Milliarden'), (1.5e9, '1,5 Milliarden'), (3e9, '3 Milliarden'), (2.5e9, '2,5 Milliarden'), (1.2e9, '1,2 Milliarden'), (4e9, '4 Milliarden'), (800e6, '800 Millionen')],
                    [1, 1.2, 0.9, 1.5]):
    Vc = N * g / 2.7
    a = Vc ** (1 / 3)
    o = dict(N=Nt, g=de(g))
    o.update(four('c1', f'rund {et(a, 0)} cm', [f'rund {et((N * g * 2.7) ** (1 / 3), 0)} cm', f'rund {et(math.sqrt(Vc), 0)} cm', f'rund {et(a / 100, 2)} cm',
                                               f'rund {et(a / 10, 1)} cm', f'rund {et((N * g) ** (1 / 3), 0)} cm']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Testfahrten (c)
T = Alt('bhs-2022-PT3-A-testfahrten', 'testfahrten-datenliste-mittel-median-wert-hinzufuegen', 'Testfahrten: Auswirkung eines zusätzlichen Werts auf Mittelwert und Median',
        ['teil a', 'arithmetisches-mittel', 'median', 'spannweite'], grade=9, diff=1)
T.context = 'Auf einer Teststrecke wurden unter anderem folgende Geschwindigkeiten in m/s gemessen: [[o.L]].'
T.match('c1', 'A5 5.1', 'Ordnen Sie den beiden Aussagen jeweils die zutreffende Auswirkung auf diese Datenliste zu.', 'Median einer geraden Anzahl: Mittelwert der beiden mittleren Werte. Was passiert mit Mittel, Median und Spannweite?',
        'Der Median der Liste ist [[o.md]], das arithmetische Mittel [[o.mw]]. Ein Wert über dem Maximum vergrößert das Mittel; ein Wert gleich dem Median lässt den Median unverändert.', nl=2, nr=4)
V = []
for a, b, c, d, hi in grid([18, 16, 15, 20, 17], [22, 21, 24], [24, 25, 27, 26], [30, 33, 35, 31], [2, 4]):
    if not (a < b < c < d) or (b + c) % 2:
        continue
    md = (b + c) // 2
    mw = (a + b + c + d) / 4
    if mw <= md + 0.2:
        continue
    o = dict(L=f'{a}, {b}, {c}, {d}', md=md, mw=de(mw), c1l1=f'Zu dieser Datenliste wird der Wert {d + hi} hinzugefügt.', c1l2=f'Zu dieser Datenliste wird der Wert {md} hinzugefügt.',
             c1r1='Das arithmetische Mittel wird größer.', c1r2='Der Median bleibt unverändert.', c1r3='Der Median wird kleiner.', c1r4='Die Spannweite wird kleiner.')
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Feinstaub (b, c2)
T = Alt('bhs-2022-PT3-A-feinstaub', 'feinstaub-kreisdiagramm-winkel-prozent-groesser', 'Feinstaub: Winkel im Kreisdiagramm und ein um Prozent größerer Messwert',
        ['teil a', 'kreisdiagramm', 'prozent', 'boxplot'], grade=9, diff=1)
T.context = 'Feinstaub in der Atemluft stellt ein Gesundheitsrisiko dar.'
T.mc('b1', 'A5 5.1', 'Die Feinstaubbelastung durch den Straßenverkehr wird auf PKW-Verkehr, LKW-Transitverkehr und sonstigen LKW-Verkehr aufgeteilt. Im Kreisdiagramm hat der Sektor „PKW-Verkehr“ den Winkel [[o.w]]°. Der LKW-Transitverkehr verursacht [[o.ktxt]] so viel wie der sonstige LKW-Verkehr. Welche Winkel haben die beiden anderen Sektoren?',
     'Der Rest auf 360° wird im Verhältnis [[o.k]] : 1 geteilt.', '[[o.b1A]]')
T.mc('c2', 'A1 1.5', 'Der Median der Messwerte mehrerer Messstationen beträgt [[o.M]] µg/m³. Ein nicht berücksichtigter Messwert ist um [[o.p]] % größer als der Median. Wie groß ist dieser Messwert?', 'Um $p$ % größer: mit $1 + \\frac{p}{100}$ multiplizieren.', '[[o.c2A]]')
V = []
for (w, k), (M, p) in grid([(225, 2), (240, 3), (210, 2), (180, 3), (252, 2), (216, 3), (200, 4), (220, 3), (195, 2)], [(42, 134), (38, 120), (45, 150), (36, 175), (40, 115)]):
    rest = 360 - w
    s = rest / (k + 1)
    t = k * s
    ang = lambda x, y: f'LKW-Transitverkehr: {de(round(x, 1))}°, sonstiger LKW-Verkehr: {de(round(y, 1))}°'
    o = dict(w=w, k=k, ktxt={2: 'doppelt', 3: 'dreimal', 4: 'viermal'}[k], M=M, p=p)
    o.update(four('b1', ang(t, s), [ang(s, t), ang(rest / k * (k - 1), rest / k), ang(360 * k / (k + 1), 360 / (k + 1)), ang(rest / 2, rest / 2), ang(k * rest / (k + 2), 2 * rest / (k + 2))]))
    o.update(four('c2', f'rund {de(round(M * (1 + p / 100), 2))} µg/m³', [f'rund {de(round(M * p / 100, 2))} µg/m³', f'rund {de(round(M + p, 2))} µg/m³', f'rund {de(round(M / (1 - p / 200), 2))} µg/m³', f'rund {de(round(M * (1 + p / 1000), 2))} µg/m³']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sonnenblumen (a2, b2, c)
T = Alt('bhs-2022-PT3-A-sonnenblumen', 'sonnenblumen-gleichungssystem-vervierfachung-binomial-zuordnen', 'Sonnenblumen: Gleichungssystem für ein Wachstumsmodell, Vervierfachungszeit und Keimwahrscheinlichkeiten',
        ['teil a', 'gleichungssystem', 'exponentialfunktion', 'logarithmus', 'binomialverteilung'], grade=11, diff=2)
T.context = 'Das Wachstum von Sonnenblumen wird mit verschiedenen Modellen beschrieben ($t$ … Zeit in Tagen, Höhe in cm).'
T.mc('a2', 'A3 3.3', 'Für $0 \\leq t \\leq [[o.t1]]$ gilt $f(t) = [[o.fa]] t^2 + [[o.fb]] t + 5$. Für $[[o.t1]] \\leq t \\leq [[o.t2]]$ gilt $g(t) = a t^2 + b t + c$. Die Graphen gehen in $P = ([[o.t1]] \\mid [[o.y1]])$ mit gleicher Steigung ineinander über; zur Zeit $t = [[o.t2]]$ ist die Sonnenblume [[o.y2p]] cm hoch. Welches Gleichungssystem liefert $a$, $b$ und $c$?',
     'Zwei Punktbedingungen für $g$ und eine Steigungsbedingung $g\'([[o.t1]]) = f\'([[o.t1]])$.', '[[o.a2A]]')
T.mc('b2', 'A3 3.3', 'Eine andere Sonnenblume wächst nach $h(t) = [[o.h0]] \\cdot a^t$. Zur Zeit $t = [[o.tb]]$ ist sie [[o.hb]] cm hoch. In wie vielen Tagen vervierfacht sich ihre Höhe jeweils?', 'Zuerst $a$ berechnen, dann $a^t = 4$ mit dem Logarithmus lösen.', '[[o.b2A]]')
T.match('c1', 'A5 5.4', 'In jede Kiste werden [[o.n]] Sonnenblumenkerne eingesetzt; jeder keimt unabhängig mit der Wahrscheinlichkeit $p$. Ordnen Sie den beiden Wahrscheinlichkeiten jeweils den zutreffenden Ausdruck zu.',
        'Binomialverteilung mit $n = [[o.n]]$: Welche Werte von $k$ gehören zum Ereignis?', 'Zum ersten Ereignis gehört [[o.e1]], zum zweiten [[o.e2]].', nl=2, nr=4)
V = []
for (t1, fa, fb, y2), (h0, tb, hb), (n, j) in grid([(21, (1, 15), 0.2, 72.2), (20, (1, 16), 0.25, 68.4), (24, (1, 18), 0.1, 80.5), (18, (1, 12), 0.3, 61.8), (21, (1, 14), 0.15, 75.6)],
                                             [(6.2, 17, 38.6), (5.5, 15, 33.2), (7, 18, 45.9), (4.8, 16, 30.1), (6, 20, 52.4)], [(10, 0), (12, 1), (8, 0), (15, 1), (10, 1)]):
    t2 = 2 * t1
    f = lambda t: fa[0] / fa[1] * t * t + fb * t + 5
    y1, s1 = f(t1), 2 * fa[0] / fa[1] * t1 + fb
    Y1, S1 = dm(round(y1, 2)), dm(round(s1, 3))
    sy = lambda *e: '; '.join(f'${x}$' for x in e)
    I, II, III = f'{t1 ** 2} a + {t1} b + c = {Y1}', f'{t2 ** 2} a + {t2} b + c = {dm(y2)}', f'{2 * t1} a + b = {S1}'
    o = dict(t1=t1, t2=t2, fa=f'\\frac{{{fa[0]}}}{{{fa[1]}}}', fb=dm(fb), y1=Y1, y2=dm(y2), y2p=de(y2), h0=dm(h0), tb=tb, hb=de(hb), n=n)
    o.update(four('a2', sy(I, II, III), [sy(I, II, f'{t1 ** 2} a + {t1} b = {S1}'), sy(I, II, f'{2 * t1} a + b = 0'), sy(f'{2 * t1} a + {t1} b + c = {Y1}', f'{2 * t2} a + {t2} b + c = {dm(y2)}', III),
                                          sy(I, II, f'{t1} a + b = {S1}')]))
    a = (hb / h0) ** (1 / tb)
    d4 = math.log(4) / math.log(a)
    o.update(four('b2', f'in rund {de(round(d4, 1))} Tagen', [f'in rund {de(round(math.log(2) / math.log(a), 1))} Tagen', f'in rund {de(round(4 / math.log(a), 1))} Tagen',
                                                            f'in rund {de(round(tb * 4 * h0 / hb, 1))} Tagen', f'in rund {de(round(math.log(4) / a, 1))} Tagen']))
    B = lambda k: f'\\binom{{{n}}}{{{k}}} p^{{{k}}} (1-p)^{{{n - k}}}'
    if j == 0:
        l1, r1, e1 = 'höchstens 1 Kern keimt', f'$(1-p)^{{{n}}} + {n} p (1-p)^{{{n - 1}}}$', '$k \\in \\{0;\\ 1\\}$'
        l2, r2, e2 = f'genau {n - 1} Kerne keimen', f'${B(n - 1)}$', f'$k = {n - 1}$'
        r3, r4 = f'$1 - {B(n - 1)}$', f'$1 - (1-p)^{{{n}}} - {n} p (1-p)^{{{n - 1}}}$'
    else:
        l1, r1, e1 = 'mindestens 2 Kerne keimen', f'$1 - (1-p)^{{{n}}} - {n} p (1-p)^{{{n - 1}}}$', f'$k \\in \\{{2;\\ \\dots;\\ {n}\\}}$'
        l2, r2, e2 = 'genau 1 Kern keimt', f'${n} p (1-p)^{{{n - 1}}}$', '$k = 1$'
        r3, r4 = f'$p (1-p)^{{{n - 1}}}$', f'$(1-p)^{{{n}}} + {n} p (1-p)^{{{n - 1}}}$'
    o.update(e1=e1, e2=e2, c1l1=f'Wahrscheinlichkeit, dass in einer zufällig ausgewählten Kiste {l1}', c1l2=f'Wahrscheinlichkeit, dass in einer zufällig ausgewählten Kiste {l2}', c1r1=r1, c1r2=r2, c1r3=r3, c1r4=r4)
    V.append(o)
T.write(V)
