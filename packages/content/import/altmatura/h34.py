"""Altmatura BHS – Teil B BAfEP 2016-PT1, Teile ohne SRDP-Gegenstück: Größe von Mädchen (b, c), Gummibärchen ziehen (a, b), WhatsApp (a)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, r0, r1, r2, r3, r4

seed(32134)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def corr(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    return sxy / math.sqrt(sxx * syy)


# ---------------------------------------------------------------- Größe von Mädchen (b, c)
T = Alt('bhs-2016-PT1-B-BAFEP-größe von mädchen', 'maedchen-koerpergroesse-zuwachs-korrelation-masse', 'Größe von Mädchen: Größenzuwachs und Korrelation zwischen Körpergröße und Masse',
        ['teil b', 'absolute-aenderung', 'relative-aenderung', 'korrelation', 'regression'], grade=12, diff=2, mins=15)
T.context = 'Durchschnittliche Körpergröße (in cm) und Masse (in kg) von Mädchen im Alter von 1 bis 6 Jahren: [[o.tab]].'
T.mc('b1', 'A3 3.1', 'Wie groß ist der absolute Größenzuwachs im [[o.j]]. Lebensjahr, und was wird mit $\\frac{[[o.g2]] - [[o.g1]]}{[[o.g1]]}$ berechnet?',
     'Das [[o.j]]. Lebensjahr reicht vom Alter [[o.j1]] bis zum Alter [[o.j]].', '[[o.b1A]]')
T.mc('c1', ['B-BAFEP 5.1', 'A5 5.2'], 'Die durchschnittliche Masse soll in Abhängigkeit von der durchschnittlichen Körpergröße durch eine lineare Funktion beschrieben werden. Wie groß ist der Korrelationskoeffizient $r$, und wie ist er zu deuten?',
     'Korrelationskoeffizient mit Technologie; Werte nahe $\\pm 1$ bedeuten einen starken linearen Zusammenhang.', '[[o.c1A]]')
BASE_G = [74.0, 85.4, 95.4, 102.8, 109.5, 115.3]
BASE_M = [9.3, 12.2, 14.5, 16.6, 19.0, 21.0]
V = []
for dg, dm_, j in grid([0, 0.6, -0.4, 1.1, -0.8], [0, 0.3, -0.2, 0.5], [3, 4, 5, 2]):
    G = [round(g + dg * (i % 3 - 1) * 0.5 + dg * 0.3, 1) for i, g in enumerate(BASE_G)]
    M = [round(m + dm_ * ((i + 1) % 3 - 1) * 0.5 + dm_ * 0.2, 1) for i, m in enumerate(BASE_M)]
    r = corr(G, M)
    tab = '; '.join(f'{a} J.: {de(g)} cm, {de(m)} kg' for a, g, m in zip(range(1, 7), G, M))
    g1, g2 = G[j - 2], G[j - 1]
    o = dict(tab=tab, j=j, j1=j - 1, g1=dm(g1), g2=dm(g2))
    tx = lambda z, w: f'Zuwachs {de(round(z, 1))} cm; berechnet wird {w}'
    REL, ABS, MIT = 'die relative Zunahme der Körpergröße in diesem Lebensjahr', 'die absolute Zunahme der Körpergröße', 'die mittlere Zunahme pro Lebensjahr'
    o.update(four('b1', tx(g2 - g1, REL), [tx(g2 - g1, ABS), tx(g2 - G[0], REL), tx(G[j] - g2, REL) if j < 6 else tx(g1 - G[j - 3], REL), tx(g2 - g1, MIT)]))
    ty = lambda rr, w: f'$r \\approx {r4(rr)}$; {w}'
    ST, SW, NE = 'sehr starker positiver linearer Zusammenhang', 'kein linearer Zusammenhang', 'sehr starker negativer linearer Zusammenhang'
    o.update(four('c1', ty(r, ST), [ty(r, SW), ty(-r, NE), ty(r * r, 'die Masse ist proportional zur Körpergröße'), ty(r, 'die Körpergröße ist die Ursache für die Masse, also gilt $m = r \\cdot g$')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Gummibärchen ziehen (a, b)
T = Alt('bhs-2016-PT1-B-BAFEP-gummibärchen ziehen', 'gummibaerchen-baumdiagramm-ohne-zuruecklegen-binomial', 'Gummibärchen ziehen: zweistufiges Ziehen und Voraussetzungen der Binomialverteilung',
        ['teil b', 'baumdiagramm', 'ziehen-ohne-zuruecklegen', 'binomialverteilung'], grade=11, diff=2, mins=10)
T.context = 'Gummibärchen werden in unterschiedlichen Farben hergestellt.'
T.mc('a1', 'A5 5.3', 'Eine Packung enthält [[o.N]] Gummibärchen, davon [[o.k]] [[o.farbe]]. Carina zieht ein Gummibärchen; ist es [[o.farbe1]], wird es gegessen, sonst zurückgelegt. Danach zieht sie ein zweites. Mit welcher Wahrscheinlichkeit zieht sie zweimal ein [[o.farbe2]] Gummibärchen?',
     'Beim zweiten Zug fehlt das gegessene Gummibärchen.', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 5.2', 'A5 5.4'], 'Stefan zieht [[o.n]]-mal ein Gummibärchen: Ein weißes legt er zurück, ein andersfarbiges isst er. $X$ ist die Anzahl der weißen Gummibärchen. Warum ist $X$ nicht binomialverteilt?',
     'Binomialverteilung: unabhängige Wiederholungen mit gleichbleibender Erfolgswahrscheinlichkeit.', '[[o.b1A]]')
V = []
for (N, k), (farbe, f1, f2), n in grid([(132, 27), (120, 25), (150, 32), (100, 18), (140, 30)], [('orangefarbig', 'orangefarbig', 'orangefarbiges'), ('rot', 'rot', 'rotes'), ('grün', 'grün', 'grünes')], [10, 8, 12]):
    p = k / N * (k - 1) / (N - 1)
    o = dict(N=N, k=k, farbe=farbe, farbe1=f1, farbe2=f2, n=n)
    o.update(four('a1', f'$\\frac{{{k}}}{{{N}}} \\cdot \\frac{{{k - 1}}}{{{N - 1}}} \\approx {r4(p)}$', [f'$\\left(\\frac{{{k}}}{{{N}}}\\right)^2 \\approx {r4((k / N) ** 2)}$', f'$\\frac{{{k}}}{{{N}}} \\cdot \\frac{{{k - 1}}}{{{N}}} \\approx {r4(k * (k - 1) / N ** 2)}$',
                                                                                         f'$\\frac{{{k}}}{{{N}}} + \\frac{{{k - 1}}}{{{N - 1}}} \\approx {r4(k / N + (k - 1) / (N - 1))}$', f'$\\frac{{{k}}}{{{N}}} \\cdot \\frac{{{k}}}{{{N - 1}}} \\approx {r4(k * k / (N * (N - 1)))}$']))
    ok = 'Weil andersfarbige Gummibärchen gegessen werden, ändert sich die Zusammensetzung der Packung – die Wahrscheinlichkeit für „weiß“ ist nicht bei jedem Zug gleich.'
    wr = [f'Weil {n} Züge zu wenige für eine Binomialverteilung sind.', 'Weil weiße Gummibärchen zurückgelegt werden und damit mehrfach gezogen werden können.', 'Weil $X$ auch den Wert 0 annehmen kann.',
          'Weil es mehr als zwei Farben gibt und daher mehr als zwei Ausgänge möglich sind.']
    o.update(four('b1', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- WhatsApp (a)
T = Alt('bhs-2016-PT1-B-BAFEP-whatsapp', 'whatsapp-nutzer-exponentialmodell-verdopplungszeit-pruefen', 'WhatsApp: Exponentialmodell aus zwei Werten, Verdopplungszeit und Modellprüfung',
        ['teil b', 'exponentialfunktion', 'verdopplungszeit', 'logarithmus', 'modell-bewerten'], grade=11, diff=2, mins=15)
T.context = 'Zu Beginn der Jahre [[o.y0]], [[o.y1]] und [[o.y2]] hatte ein Nachrichtendienst in einem Land [[o.n0]], [[o.n1]] bzw. [[o.n2]] Millionen Nutzer/innen ($t$ … Zeit in Jahren, $t = 0$ für Beginn [[o.y0]]).'
T.mc('a1', 'A3 3.3', 'Welche Exponentialfunktion $A$ ergibt sich aus den Werten für [[o.y0]] und [[o.y2]], und in welcher Zeitspanne verdoppelt sich die Nutzerzahl jeweils?', '$A(t) = [[o.n0d]] \\cdot a^t$ mit $a^2 = \\frac{[[o.n2d]]}{[[o.n0d]]}$; Verdopplungszeit aus $a^t = 2$.', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 3.3', 'A3 3.3'], 'Werden Abweichungen bis zu 1 Million toleriert: Gibt dieses Modell den Wert für [[o.y1]] gut wieder?', '$A(1)$ berechnen und mit [[o.n1]] Millionen vergleichen.', '[[o.a2A]]')
V = []
for (n0, n1, n2), y0 in grid([(9.3, 20, 32), (8.5, 15.5, 27), (12, 19, 31), (6.4, 13.2, 22.5), (10.5, 17.6, 30.8), (7.2, 12.5, 21)], [2012, 2013, 2014, 2015]):
    a = math.sqrt(n2 / n0)
    td = math.log(2) / math.log(a)
    A1 = n0 * a
    o = dict(y0=y0, y1=y0 + 1, y2=y0 + 2, n0=de(n0), n1=de(n1), n2=de(n2), n0d=dm(n0), n2d=dm(n2))
    tx = lambda aa, tt: f'$A(t) = {dm(n0)} \\cdot {dm(round(aa, 4))}^t$; Verdopplung alle rund {de(round(tt, 2))} Jahre'
    o.update(four('a1', tx(a, td), [tx(n2 / n0, math.log(2) / math.log(n2 / n0)), tx(a, 2 * td), tx(a, math.log(2) / a), tx((n2 - n0) / 2, td)]))
    ok_ = abs(A1 - n1) <= 1
    ty = lambda yes, val: f'{"Ja" if yes else "Nein"}: $A(1) \\approx {dm(round(val, 2))}$ Millionen, die Abweichung beträgt rund {de(round(abs(val - n1), 2))} Millionen.'
    o.update(four('a2', ty(ok_, A1), [ty(not ok_, A1), ty(abs(n0 * a * a - n1) <= 1, n0 * a * a), ty(abs((n0 + n2) / 2 - n1) <= 1, (n0 + n2) / 2), ty(abs(n0 * math.sqrt(a) - n1) <= 1, n0 * math.sqrt(a))]))
    V.append(o)
T.write(V)
