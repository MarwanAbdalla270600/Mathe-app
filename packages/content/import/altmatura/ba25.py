"""Altmatura BHS – Teil A 2020-PT1/PT2, Teilaufgaben ohne SRDP-Gegenstück: Kochzeit von Eiern (a2, b), Standseilbahnen (a2, c), Fahrscheine (a2),
Rund um die Heizung (a2), Kühe auf der Weide (a2), Pflanzenwachstum (b, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, gauss, r0, r1, r2, r3, r4

seed(42525)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kochzeit von Eiern (a2, b)
T = Alt('bhs-2020-PT1-A-kochzeit von eiern', 'kochzeit-eier-durchmesser-prozent-lagertemperatur', 'Kochzeit von Eiern: prozentuelle Änderung bei quadratischem Zusammenhang und Einfluss der Lagertemperatur',
        ['teil a', 'quadratische-funktion', 'prozent', 'funktionswerte'], grade=10, diff=1)
T.context = 'Die Kochzeit von Eiern hängt unter anderem vom Durchmesser des Eies und von der Lagertemperatur vor dem Kochen ab.'
T.mc('a1', ['A3 3.1', 'A1 1.5'], 'Die Kochzeit eines weichen Eies ist $W(d) = a \\cdot d^2$ ($d$ … Durchmesser). Der Durchmesser von Ei B ist um [[o.p]] % größer als der von Ei A. Um wie viel Prozent ist die Kochzeit von Ei B länger?',
     '$W(1{,}[[o.pp]] \\cdot d) = [[o.fq]] \\cdot a \\cdot d^2$.', '[[o.a1A]]')
T.mc('b1', 'A3 3.1', 'Die Kochzeit (in s) in Abhängigkeit von der Lagertemperatur $x$ (in °C) ist $Z(x) = -[[o.a]] x^2 - [[o.b]] x + [[o.c]]$. Um wie viele Sekunden ist die Kochzeit kürzer, wenn das Ei bei [[o.x2]] °C statt bei [[o.x1]] °C gelagert wird?',
     '$Z([[o.x1]]) - Z([[o.x2]])$ berechnen.', '[[o.b1A]]')
V = []
for p, (a, b, c), (x1, x2) in grid([10, 20, 5, 15, 25, 30], [(0.024, 2.16, 252), (0.02, 2.0, 245), (0.03, 2.4, 260), (0.025, 1.8, 240)], [(4, 20), (6, 22), (5, 18), (4, 25)]):
    f = (1 + p / 100) ** 2
    Z = lambda x: -a * x * x - b * x + c
    o = dict(p=p, pp=f'{p:02d}' if p >= 10 else f'0{p}', fq=dm(round(f, 4)), a=dm(a), b=dm(b), c=c, x1=x1, x2=x2)
    o.update(four('a1', f'um {de(round((f - 1) * 100, 2))} %', [f'um {p} %', f'um {2 * p} %', f'um {de(round(f * 100, 2))} %', f'um {de(round(p * p / 100, 2))} %']))
    o.update(four('b1', f'um rund {de(round(Z(x1) - Z(x2), 1))} s', [f'um rund {de(round(Z(x2), 1))} s', f'um rund {de(round(b * (x2 - x1), 1))} s', f'um rund {de(round(Z(x1) - Z(x2) + 2 * a * x1 * x2, 1))} s', f'um rund {de(round((Z(x1) - Z(x2)) / (x2 - x1), 2))} s']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Standseilbahnen (a2, c)
T = Alt('bhs-2020-PT1-A-standseilbahnen', 'standseilbahn-steigung-hoehenunterschied-umsatz-vorjahr', 'Standseilbahnen: Höhenunterschied bei konstanter Steigung und Umsatz des Vorjahres',
        ['teil a', 'steigung-prozent', 'trigonometrie', 'prozent'], grade=10, diff=1)
T.context = 'Standseilbahnen fahren auf Schienen und bewältigen große Steigungen.'
T.mc('a1', 'A2 2.12', 'Eine Standseilbahn hat eine konstante Steigung von [[o.s]] %. Welchen Höhenunterschied überwindet ein Wagen auf einer Fahrstrecke von [[o.L]] m?', 'Steigungswinkel $\\alpha = \\arctan([[o.sd]])$; Fahrstrecke = Hypotenuse.', '[[o.a1A]]')
T.mc('c1', 'A1 1.5', 'Der Umsatz eines Seilbahnbauers betrug in einem Geschäftsjahr rund [[o.U]] Millionen Euro und lag damit um [[o.p]] % über dem Umsatz des Vorjahres. Wie hoch war der Umsatz im Vorjahr?', 'Vorjahr $\\cdot (1 + [[o.pd]])$ = aktueller Umsatz.', '[[o.c1A]]')
V = []
for (s, L), (U, p) in grid([(40, 180), (30, 250), (50, 160), (25, 300), (45, 200), (35, 220)], [(834, 5.04), (912, 4.2), (760, 6.5), (1050, 3.8), (688, 7.1)]):
    al = math.atan(s / 100)
    dh = L * math.sin(al)
    o = dict(s=s, L=L, sd=dm(s / 100), U=U, p=de(p), pd=dm(p / 100))
    o.update(four('a1', f'rund {de(round(dh, 1))} m', [f'rund {de(round(L * s / 100, 1))} m', f'rund {de(round(L * math.cos(al), 1))} m', f'rund {de(round(L * math.tan(math.radians(s)), 1))} m', f'rund {de(round(L * math.sin(math.radians(s)), 1))} m']))
    o.update(four('c1', f'rund {de(round(U / (1 + p / 100), 1))} Mio. €', [f'rund {de(round(U * (1 - p / 100), 1))} Mio. €', f'rund {de(round(U - p, 1))} Mio. €', f'rund {de(round(U * (1 + p / 100), 1))} Mio. €', f'rund {de(round(U * p / 100, 1))} Mio. €']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fahrscheine (a2)
T = Alt('bhs-2020-PT2-A-fahrscheine', 'fahrscheine-kontrolle-schwarzfahren-pfadwahrscheinlichkeit', 'Fahrscheine: Wahrscheinlichkeit, kontrolliert zu werden und keinen gültigen Fahrschein zu haben',
        ['teil a', 'baumdiagramm', 'wahrscheinlichkeit', 'prozent'], grade=10, diff=1)
T.context = 'Ein Verkehrsbetrieb transportierte in einem Jahr [[o.N]] Millionen Fahrgäste. Bei [[o.K]] Millionen Fahrgästen wurden die Fahrscheine kontrolliert; [[o.p]] % davon hatten keinen gültigen Fahrschein.'
T.mc('a1', 'A5 5.4', 'Mit welcher Wahrscheinlichkeit wird ein zufällig ausgewählter Fahrgast kontrolliert und hat keinen gültigen Fahrschein?', 'Pfad im Baumdiagramm: $P(\\text{kontrolliert}) \\cdot P(\\text{ungültig} \\mid \\text{kontrolliert})$.', '[[o.a1A]]')
T.mc('a2', 'A5 5.4', 'Mit welcher Wahrscheinlichkeit wird ein zufällig ausgewählter Fahrgast nicht kontrolliert?', 'Gegenereignis zu „kontrolliert“.', '[[o.a2A]]')
V = []
for N, K, p in grid([954.2, 880.5, 1012.3, 765.8, 930.0], [6.6, 5.2, 8.1, 4.4, 7.3], [1.7, 2.1, 1.4, 2.5, 1.9]):
    pk = K / N
    v = pk * p / 100
    sci = lambda x: (lambda e: f'$\\approx {dm(round(x / 10 ** e, 3))} \\cdot 10^{{{e}}}$')(math.floor(math.log10(x)))
    o = dict(N=de(N), K=de(K), p=de(p))
    o.update(four('a1', sci(v), [sci(pk), sci(p / 100), sci(pk + p / 100), sci(K * p / 100 / 100)]))
    o.update(four('a2', f'$\\approx {r4(1 - pk)}$', [f'$\\approx {r4(pk)}$', f'$\\approx {r4(1 - p / 100)}$', f'$\\approx {r4(1 - v)}$', f'$\\approx {r4(1 - pk - p / 100)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Rund um die Heizung (a2)
T = Alt('bhs-2020-PT2-A-rund um die heizung', 'heizung-oeltank-radius-volumen-prozent', 'Rund um die Heizung: Volumenänderung eines Öltanks bei vergrößertem Radius',
        ['teil a', 'zylinder', 'prozent', 'potenzen'], grade=10, diff=1)
T.context = 'Für das Volumen eines waagrecht gelagerten, zylinderförmigen Öltanks der Länge [[o.Lp]] m gilt $V = r^2 \\cdot \\pi \\cdot [[o.L]]$ ($r$ in m).'
T.mc('a1', ['A1 1.5', 'A2 2.6'], 'Um wie viel Prozent wäre das Volumen größer, wenn der Radius um [[o.p]] % größer wäre?', 'Der Radius geht quadratisch in das Volumen ein.', '[[o.a1A]]')
T.mc('a2', 'A2 2.6', 'Wie viele Liter fasst der Tank bei einem Radius von [[o.r]] m?', '1 m³ = 1000 L.', '[[o.a2A]]')
V = []
for L, p, r in grid([2, 2.5, 3, 1.5], [20, 10, 30, 25, 15, 5], [0.6, 0.75, 0.8, 0.5]):
    f = (1 + p / 100) ** 2
    Vl = r * r * math.pi * L * 1000
    o = dict(L=dm(L), Lp=de(L), p=p, r=de(r))
    o.update(four('a1', f'um {de(round((f - 1) * 100, 2))} %', [f'um {p} %', f'um {2 * p} %', f'um {de(round(((1 + p / 100) ** 3 - 1) * 100, 2))} %', f'um {de(round(f * 100, 2))} %']))
    o.update(four('a2', f'rund {et(Vl, 0)} L', [f'rund {et(Vl / 1000, 2)} L', f'rund {et(2 * r * math.pi * L * 1000, 0)} L', f'rund {et(r * r * math.pi * 1000, 0)} L', f'rund {et(Vl * 10, 0)} L']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kühe auf der Weide (a2)
T = Alt('bhs-2020-PT2-A-kühe auf der weide', 'kuehe-weide-begrenzung-gleichungssystem', 'Kühe auf der Weide: Gleichungssystem für eine parabelförmige Begrenzungslinie',
        ['teil a', 'quadratische-funktion', 'gleichungssystem'], grade=10, diff=1)
T.context = 'Die obere Begrenzungslinie einer Weide wird durch $f(x) = a \\cdot x^2 + b \\cdot x + [[o.c]]$ beschrieben ($x$, $f(x)$ in m). Sie verläuft durch die Punkte $P = ([[o.x1]] \\mid [[o.y1]])$ und $Q = ([[o.x2]] \\mid [[o.y2]])$.'
T.mc('a1', 'A2 2.7', 'Mit welchem Gleichungssystem lassen sich $a$ und $b$ berechnen?', 'Die Koordinaten von $P$ und $Q$ einsetzen.', '[[o.a1A]]')
T.mc('a2', 'A2 2.7', 'Welche Werte ergeben sich für $a$ und $b$?', 'Gleichungssystem mit Technologieeinsatz lösen.', '[[o.a2A]]')
V = []
for c, (x1, y1), (x2, y2) in grid([52, 40, 60, 45], [(20, 60), (30, 55), (10, 58), (40, 70), (25, 50)], [(320, 100), (280, 90), (300, 110), (350, 95), (260, 85)]):
    a, b = gauss([[x1 * x1, x1], [x2 * x2, x2]], [y1 - c, y2 - c])
    eq = lambda u, v: f'I: ${u}$; II: ${v}$'
    o = dict(c=c, x1=x1, y1=y1, x2=x2, y2=y2)
    X1, X2 = eu(x1 * x1, 0), eu(x2 * x2, 0)
    o.update(four('a1', eq(f'{X1} a + {x1} b + {c} = {y1}', f'{X2} a + {x2} b + {c} = {y2}'), [eq(f'{X1} a + {x1} b = {y1}', f'{X2} a + {x2} b = {y2}'), eq(f'{x1} a + {X1} b + {c} = {y1}', f'{x2} a + {X2} b + {c} = {y2}'),
                                                                                         eq(f'{eu(y1 * y1, 0)} a + {y1} b + {c} = {x1}', f'{eu(y2 * y2, 0)} a + {y2} b + {c} = {x2}'), eq(f'{2 * x1} a + b = {y1}', f'{2 * x2} a + b = {y2}')]))
    fa = lambda v: dm(float(f'{v:.3g}'))
    a2, b2 = gauss([[x1 * x1, x1], [x2 * x2, x2]], [y1, y2])
    o.update(four('a2', f'$a \\approx {fa(a)}$; $b \\approx {fa(b)}$', [f'$a \\approx {fa(a2)}$; $b \\approx {fa(b2)}$', f'$a \\approx {fa(-a)}$; $b \\approx {fa(b)}$', f'$a \\approx {fa(a)}$; $b \\approx {fa(-b)}$', f'$a \\approx {fa(b)}$; $b \\approx {fa(a)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pflanzenwachstum (b, c)
T = Alt('bhs-2020-PT2-A-pfl anzenwachstum', 'pflanzenwachstum-boxplot-kennzahlen-exponentielles-wachstum', 'Pflanzenwachstum: Boxplot-Kennzahlen ergänzen und tägliches prozentuelles Wachstum',
        ['teil a', 'boxplot', 'quartile', 'exponentialfunktion', 'prozent'], grade=10, diff=1)
T.context = 'Das Wachstum von Pflanzen wird beobachtet.'
T.mc('b1', 'A5 5.2', 'Für die Höhen gedüngter Pflanzen gilt: Minimum [[o.mn]] cm, 1. Quartil [[o.q1]] cm, Median [[o.md]] cm, Interquartilsabstand [[o.iqr]] cm, Spannweite [[o.sp]] cm. Wie groß sind das 3. Quartil und das Maximum?',
     '$q_3 = q_1 + $ IQR; Maximum = Minimum + Spannweite.', '[[o.b1A]]')
T.mc('c1', 'A3 3.5', 'Eine Pflanze hat zu Beobachtungsbeginn die Höhe $H_0$ und wächst um [[o.p]] % pro Tag (bezogen auf den Vortag). Welche Formel gibt die Höhe $H$ nach [[o.n]] Tagen an, und auf wie viel Prozent von $H_0$ ist sie dann gewachsen?',
     'Wachstumsfaktor pro Tag: $1 + [[o.pd]]$.', '[[o.c1A]]')
V = []
for (mn, q1, md, iqr, sp), (p, n) in grid([(19, 21, 25, 6, 16), (15, 18, 22, 7, 18), (12, 16, 19, 5, 14), (20, 23, 26, 6, 15), (17, 20, 24, 8, 17)], [(0.5, 10), (1.2, 14), (0.8, 20), (2, 7), (1.5, 30)]):
    q3, mx = q1 + iqr, mn + sp
    if not md < q3 < mx:
        continue
    pd = p / 100
    o = dict(mn=mn, q1=q1, md=md, iqr=iqr, sp=sp, p=de(p), n=n, pd=dm(pd))
    o.update(four('b1', f'$q_3 = {q3}$ cm; Maximum {mx} cm', [f'$q_3 = {md + iqr}$ cm; Maximum {mx} cm', f'$q_3 = {q3}$ cm; Maximum {sp} cm', f'$q_3 = {iqr}$ cm; Maximum {mx} cm', f'$q_3 = {q3}$ cm; Maximum {q1 + sp} cm']))
    g = (1 + pd) ** n
    o.update(four('c1', f'$H = H_0 \\cdot {dm(1 + pd)}^{{{n}}}$; rund {de(round(g * 100, 2))} %', [f'$H = H_0 \\cdot (1 + {dm(pd * n)})$; rund {de(round((1 + pd * n) * 100, 2))} %', f'$H = H_0 \\cdot {dm(1 + pd)}^{{{n - 1}}}$; rund {de(round((1 + pd) ** (n - 1) * 100, 2))} %',
                                                                                                f'$H = H_0 \\cdot {dm(1 + pd)} \\cdot {n}$; rund {de(round((1 + pd) * n * 100, 2))} %', f'$H = H_0 + {dm(1 + pd)}^{{{n}}}$; rund {de(round(g * 100, 2))} %']))
    V.append(o)
T.write(V)
