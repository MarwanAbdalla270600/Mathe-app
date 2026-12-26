"""Altmatura BHS – Teil A 2021-PT2/PT3, Teilaufgaben ohne SRDP-Gegenstück: Speerwurf (a2), Kartenspiel (b), Leuchtdioden (a), Holzfeuchte (a),
Zirbenholzbetten (a), Trinkwasser (a2, b), Infusion (a, b), Schiffsfähre (a, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42727)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def eu1(x):
    return eu(x, 1)


# ---------------------------------------------------------------- Speerwurf (a2)
T = Alt('bhs-2021-PT2-A-speerwurf', 'speerwurf-wurfsektor-radius-flaeche', 'Speerwurf: Radius und Fläche des kreissektorförmigen Wurfbereichs',
        ['teil a', 'kreissektor', 'bogenmass', 'flaecheninhalt'], grade=10, diff=1)
T.context = 'Der Wurfbereich beim Speerwurf hat die Form eines Kreissektors mit der Bogenlänge $b = [[o.b]]$ m und dem Öffnungswinkel $\\alpha = [[o.al]]°$.'
T.mc('a1', 'A2 2.5', 'Wie groß ist der Radius $r$ des Kreissektors?', '$b = r \\cdot \\alpha$ mit $\\alpha$ im Bogenmaß, bzw. $b = \\frac{r \\pi \\alpha}{180°}$.', '[[o.a1A]]')
T.mc('a2', 'A2 2.5', 'Wie groß ist der Flächeninhalt des Wurfbereichs?', '$A = \\frac{b \\cdot r}{2}$.', '[[o.a2A]]')
V = []
for b, al in grid([48.08, 45, 52.5, 40.2, 55.6, 43.7], [29, 30, 28, 32, 26]):
    r = b / math.radians(al)
    A = b * r / 2
    o = dict(b=dm(b), al=al)
    o.update(four('a1', f'$r \\approx {r2(r)}$ m', [f'$r \\approx {r2(b / al)}$ m', f'$r \\approx {r2(b * math.radians(al))}$ m', f'$r \\approx {r2(b / (2 * math.pi))}$ m', f'$r \\approx {r2(2 * r)}$ m']))
    o.update(four('a2', f'$A \\approx {eu(A, 1)}$ m²', [f'$A \\approx {eu(b * r, 1)}$ m²', f'$A \\approx {eu(r * r * math.pi, 1)}$ m²', f'$A \\approx {eu(r * r * al / 2, 1)}$ m²', f'$A \\approx {eu(A / 2, 1)}$ m²']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kartenspiel (b)
T = Alt('bhs-2021-PT2-A-kartenspiel', 'kartenspiel-strategien-totale-wahrscheinlichkeit', 'Kartenspiel: Gewinnwahrscheinlichkeit bei zwei Strategien',
        ['teil a', 'baumdiagramm', 'totale-wahrscheinlichkeit', 'gleichung'], grade=10, diff=1)
T.context = 'Lukas wählt für [[o.a]] % seiner Spiele eine aggressive Strategie, sonst eine defensive. Mit der aggressiven Strategie gewinnt er mit der Wahrscheinlichkeit $p$, mit der defensiven mit [[o.d]] %.'
T.mc('b1', 'A5 5.4', 'Die Wahrscheinlichkeit, ein zufällig ausgewähltes Spiel zu gewinnen, beträgt [[o.g]] %. Wie groß ist $p$?', '$[[o.ad]] \\cdot p + [[o.rd]] \\cdot [[o.dd]] = [[o.gd]]$.', '[[o.b1A]]')
T.mc('b2', 'A5 5.4', 'Mit welcher Wahrscheinlichkeit wählt Lukas in einem zufällig ausgewählten Spiel die defensive Strategie und verliert?', 'Pfad: defensiv, dann verlieren.', '[[o.b2A]]')
V = []
for a, d, p in grid([40, 30, 50, 60, 25, 35], [54, 48, 60, 45, 52], [52, 65, 40, 70, 58]):
    A, D, P = a / 100, d / 100, p / 100
    g = A * P + (1 - A) * D
    gp = round(g * 100, 1)
    pc = (gp / 100 - (1 - A) * D) / A
    o = dict(a=a, d=d, g=de(gp), ad=dm(A), rd=dm(round(1 - A, 2)), dd=dm(D), gd=dm(round(gp / 100, 3)))
    o.update(four('b1', f'$p \\approx {r3(pc)}$', [f'$p \\approx {r3(gp / 100 - (1 - A) * D)}$', f'$p \\approx {r3((gp / 100 - D) / A)}$' if (gp / 100 - D) / A > 0 else f'$p \\approx {r3(gp / 100 / A)}$', f'$p \\approx {r3((gp / 100 - A * D) / (1 - A))}$', f'$p \\approx {r3(1 - pc)}$']))
    o.update(four('b2', f'$\\approx {r4((1 - A) * (1 - D))}$', [f'$\\approx {r4(1 - D)}$', f'$\\approx {r4((1 - A) * D)}$', f'$\\approx {r4(A * (1 - D))}$', f'$\\approx {r4(1 - g)}$', f'$\\approx {r4(1 - A)}$', f'$\\approx {r4(A * D)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Leuchtdioden (a)
T = Alt('bhs-2021-PT2-A-leuchtdioden', 'leuchtdioden-rundumbeleuchtung-anzahl-vorschrift', 'Leuchtdioden: Anzahl der LEDs für eine Rundum-Beleuchtung nach einer Rechenvorschrift',
        ['teil a', 'trigonometrie', 'termstruktur', 'runden'], grade=10, diff=1)
T.context = 'Die Anzahl gleichartiger LEDs für eine Rundum-Beleuchtung wird so berechnet: Dividiere 1 durch den Sinus von einem Viertel des Öffnungswinkels. Quadriere das Ergebnis. Ist es nicht ganzzahlig, runde auf die nächstgrößere ganze Zahl auf.'
T.mc('a1', 'A2 2.6', 'Welche Formel beschreibt die Vorschrift vor dem Aufrunden ($\\varphi$ … Öffnungswinkel)?', 'Die Rechenschritte der Reihe nach in einen Term übersetzen.', '[[o.a1A]]')
T.mc('a2', 'A2 2.12', 'Wie viele LEDs mit einem Öffnungswinkel von [[o.phi]]° werden benötigt?', 'Taschenrechner im Gradmodus; am Ende aufrunden.', '[[o.a2A]]')
V = []
for phi, form in grid([40, 30, 60, 50, 45, 36, 72, 24], ['a', 'b', 'c']):
    x = (1 / math.sin(math.radians(phi / 4))) ** 2
    n = math.ceil(x - 1e-9)
    o = dict(phi=phi)
    ok = '$\\left(\\frac{1}{\\sin\\left(\\frac{\\varphi}{4}\\right)}\\right)^2$'
    wr = ['$\\frac{1}{\\sin\\left(\\frac{\\varphi^2}{4}\\right)}$', '$\\frac{1}{\\left(\\sin\\left(\\frac{\\varphi}{4}\\right)\\right)}^{\\frac{1}{2}}$', '$\\left(\\frac{4}{\\sin(\\varphi)}\\right)^2$', '$\\frac{1}{4 \\cdot \\sin(\\varphi)^2}$']
    o.update(four('a1', ok, wr))
    o.update(four('a2', f'{n} LEDs', [f'{n - 1} LEDs', f'{math.ceil(1 / math.sin(math.radians(phi / 4)))} LEDs', f'{math.ceil((4 / math.sin(math.radians(phi))) ** 2)} LEDs', f'{n + 1} LEDs']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Holzfeuchte und Holztrocknung (a)
T = Alt('bhs-2021-PT2-A-holzfeuchte und holztrocknung', 'holztrocknung-quader-volumen-prozentuelle-abnahme', 'Holzfeuchte: Volumen eines geschrumpften Holzquaders und prozentuelle Abnahme',
        ['teil a', 'quader', 'prozent', 'formel-aufstellen'], grade=10, diff=1)
T.context = 'Beim Trocknen verkürzen sich die Seitenlängen $a$, $b$, $c$ eines feuchten quaderförmigen Holzstücks: $a$ um [[o.pa]] %, $b$ um [[o.pb]] % und $c$ um [[o.pc]] %.'
T.mc('a1', 'A2 2.6', 'Welche Formel gibt das Volumen $V$ im trockenen Zustand an?', 'Jede Seitenlänge mit ihrem Verkürzungsfaktor multiplizieren.', '[[o.a1A]]')
T.mc('a2', 'A1 1.5', 'Um wie viel Prozent ist das Volumen im trockenen Zustand kleiner als im feuchten?', 'Volumenfaktor = Produkt der drei Faktoren.', '[[o.a2A]]')
V = []
for pa, pb, pc in grid([0.5, 1, 0.3, 2], [10, 8, 6, 12, 5], [5, 4, 3, 6]):
    fa, fb, fc = 1 - pa / 100, 1 - pb / 100, 1 - pc / 100
    f = fa * fb * fc
    o = dict(pa=de(pa), pb=de(pb), pc=de(pc))
    A, B, C = dm(round(fa, 3)), dm(round(fb, 3)), dm(round(fc, 3))
    o.update(four('a1', f'$V = {A} a \\cdot {B} b \\cdot {C} c$', [f'$V = {dm(pa / 100)} a \\cdot {dm(pb / 100)} b \\cdot {dm(pc / 100)} c$',
                                                                  f'$V = a b c - {dm(pa / 100)} a - {dm(pb / 100)} b - {dm(pc / 100)} c$', f'$V = {A} \\cdot {B} \\cdot {C}$', f'$V = (a - {dm(pa)}) \\cdot (b - {dm(pb)}) \\cdot (c - {dm(pc)})$']))
    o.update(four('a2', f'um rund {de(round((1 - f) * 100, 2))} %', [f'um {de(pa + pb + pc)} %', f'um rund {de(round(f * 100, 2))} %', f'um rund {de(round((pa + pb + pc) / 3, 2))} %', f'um rund {de(round((1 - f) * 100 + 1, 2))} %']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Zirbenholzbetten (a)
T = Alt('bhs-2021-PT3-A-zirbenholzbetten', 'zirbenholzbett-kopfteil-flaeche-masse', 'Zirbenholzbetten: Fläche und Masse eines Kopfteils',
        ['teil a', 'integral', 'flaecheninhalt', 'einheiten'], grade=12, diff=2)
T.context = 'Die obere Begrenzungslinie des Kopfteils eines Bettes wird durch $f(x) = [[o.a]] x^4 - [[o.b]] x^2 + [[o.c]]$ mit $-1 \\leq x \\leq 1$ beschrieben; unten wird es von der $x$-Achse begrenzt ($x$, $f(x)$ in m).'
T.mc('a1', 'A4 4.8', 'Wie groß ist die Fläche des Kopfteils?', '$A = \\int_{-1}^{1} f(x)\\,\\mathrm{d}x$ (Symmetrie nutzen).', '[[o.a1A]]')
T.mc('a2', 'A1 1.3', 'Das Kopfteil wird aus einer [[o.d]] mm dicken Platte aus Holz mit der Dichte [[o.rho]] kg/m³ gefertigt. Wie groß ist seine Masse?', '$m = \\varrho \\cdot A \\cdot$ Dicke (in m).', '[[o.a2A]]')
V = []
for (a, b, c), d, rho in grid([(0.24, 0.48, 0.66), (0.2, 0.4, 0.7), (0.3, 0.5, 0.6), (0.25, 0.45, 0.75), (0.18, 0.36, 0.62)], [50, 40, 30, 45], [400, 450, 380]):
    A = 2 * (a / 5 - b / 3 + c)
    m = rho * A * d / 1000
    o = dict(a=dm(a), b=dm(b), c=dm(c), d=d, rho=rho)
    o.update(four('a1', f'rund {de(round(A, 3))} m²', [f'rund {de(round(A / 2, 3))} m²', f'rund {de(round(2 * (a - b + c), 3))} m²', f'rund {de(round(2 * c, 3))} m²', f'rund {de(round(2 * (a / 4 - b / 2 + c), 3))} m²']))
    o.update(four('a2', f'rund {de(round(m, 2))} kg', [f'rund {et(m * 1000, 0)} kg', f'rund {de(round(m / 10, 3))} kg', f'rund {de(round(rho * A, 1))} kg', f'rund {de(round(rho * A / 2 * d / 1000, 2))} kg']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Trinkwasser (a2, b)
T = Alt('bhs-2021-PT3-A-trinkwasser', 'trinkwasser-durchfluss-pro-sekunde-ph-logarithmus', 'Trinkwasser: Durchfluss pro Sekunde und Rechnen mit dem pH-Wert',
        ['teil a', 'einheiten', 'logarithmus', 'potenzen'], grade=11, diff=1)
T.context = 'Trinkwasser wird über eine Wasserleitung in eine Stadt geleitet und regelmäßig überprüft. Der pH-Wert ist definiert durch $\\mathrm{pH} = -\\log_{10}(a)$ ($a$ … Wasserstoffionen-Aktivität, $a > 0$).'
T.mc('a1', 'A1 1.3', 'Durch die Leitung fließen pro Tag durchschnittlich [[o.Q]] m³ Wasser. Wie viele Kubikmeter fließen durchschnittlich pro Sekunde?', '1 Tag = 86 400 s.', '[[o.a1A]]')
T.mc('b1', 'A2 2.10', 'Welche Wasserstoffionen-Aktivität gehört zu einem pH-Wert von [[o.ph]], und wie lässt sich $10^{-[[o.ph]]}$ als Bruch mit Wurzel schreiben?', '$a = 10^{-\\mathrm{pH}}$; $10^{-\\frac{m}{2}} = \\frac{1}{\\sqrt{10^m}}$.', '[[o.b1A]]')
V = []
for Q, ph in grid([210000, 180000, 250000, 150000, 320000], [6.5, 7.5, 5.5, 8.5, 4.5]):
    q = Q / 86400
    m = int(ph * 2)
    o = dict(Q=et(Q, 0), ph=de(ph))
    o.update(four('a1', f'rund {de(round(q, 2))} m³/s', [f'rund {de(round(Q / 3600, 1))} m³/s', f'rund {de(round(Q / 1440, 1))} m³/s', f'rund {de(round(Q / 86400 * 60, 1))} m³/s', f'rund {de(round(Q / 864000, 3))} m³/s']))
    o.update(four('b1', f'$a = 10^{{-{dm(ph)}}} = \\frac{{1}}{{\\sqrt{{10^{{{m}}}}}}}$', [f'$a = 10^{{-{dm(ph)}}} = \\frac{{1}}{{\\sqrt{{10^{{{m // 2}}}}}}}$', f'$a = 10^{{{dm(ph)}}} = \\sqrt{{10^{{{m}}}}}$', f'$a = -10^{{{dm(ph)}}} = -\\sqrt{{10^{{{m}}}}}$',
                                                                                     f'$a = 10^{{-{dm(ph)}}} = -\\sqrt{{10^{{{m}}}}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Infusion (a, b)
T = Alt('bhs-2021-PT3-A-infusion', 'infusion-dosierung-verduennung-schlauchvolumen', 'Infusion: Dosierung nach Körpermasse, Verdünnung und Schlauchvolumen',
        ['teil a', 'proportionalitaet', 'mischungsrechnung', 'zylinder', 'einheiten'], grade=10, diff=1)
T.context = 'Eine Medikamentenlösung wird als Infusion über einen Schlauch in die Vene verabreicht.'
T.mc('a1', 'A1 1.3', 'Es sollen [[o.dose]] mg Wirkstoff pro kg Körpermasse verabreicht werden. Für einen Patienten werden [[o.v]] ml Lösung mit [[o.c]] mg/ml vorbereitet. Wie groß ist seine Körpermasse?', 'Gesamtwirkstoff = Volumen · Konzentration.', '[[o.a1A]]')
T.mc('a2', 'A1 1.5', 'Die [[o.v]] ml Lösung werden mit [[o.w]] ml wirkstofffreier Flüssigkeit verdünnt. Die Konzentration muss danach unter [[o.lim]] mg/ml liegen. Wird das erfüllt?', 'Wirkstoffmenge bleibt gleich, Volumen wird größer.', '[[o.a2A]]')
T.mc('b1', ['A2 2.5', 'A1 1.3'], 'Das Schlauchinnere ist ein Drehzylinder: Länge [[o.L]] cm, Innendurchmesser [[o.dd]] mm. Wie groß ist das Innenvolumen in Millilitern?', '1 ml = 1 cm³.', '[[o.b1A]]')
V = []
for (dose, v, c), (w, lim), (L, dd) in grid([(3, 60, 4), (2, 50, 3), (4, 70, 5), (2.5, 80, 2.5), (3, 45, 6)], [(450, 0.5), (300, 0.6), (500, 0.4), (400, 0.45)], [(200, 3), (150, 2), (180, 4), (250, 2.5), (120, 3)]):
    m = v * c / dose
    cn = v * c / (v + w)
    if abs(cn - lim) < 0.005:
        continue
    Vml = math.pi * (dd / 20) ** 2 * L
    o = dict(dose=de(dose), v=v, c=de(c), w=w, lim=de(lim), L=L, dd=de(dd))
    o.update(four('a1', f'rund {de(round(m, 1))} kg', [f'rund {de(round(v * dose / c, 1))} kg', f'rund {de(round(v / dose, 1))} kg', f'rund {de(round(v * c * dose, 0))} kg', f'rund {de(round(c * dose, 1))} kg']))
    tx = lambda s, x: f'{s}: Die Konzentration beträgt rund {de(round(x, 3))} mg/ml.'
    o.update(four('a2', tx('Ja' if cn < lim else 'Nein', cn), [tx('Nein' if cn < lim else 'Ja', cn), tx('Ja' if v * c / w < lim else 'Nein', v * c / w), tx('Ja' if c * w / (v + w) < lim else 'Nein', c * w / (v + w)), tx('Ja' if c / (v + w) < lim else 'Nein', c / (v + w))]))
    o.update(four('b1', f'rund {de(round(Vml, 2))} ml', [f'rund {de(round(math.pi * (dd / 10) ** 2 * L, 2))} ml', f'rund {de(round(Vml * 10, 1))} ml', f'rund {de(round(Vml / 10, 3))} ml', f'rund {de(round(math.pi * dd / 10 * L, 1))} ml']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Schiffsfähre (a, c)
T = Alt('bhs-2021-PT3-A-schiffsfähre', 'schiffsfaehre-flussbreite-entfernung-tarif-gleichungen', 'Schiffsfähre: Entfernung der Anlegestellen und Gleichungen zu einem Tarif',
        ['teil a', 'trigonometrie', 'pythagoras', 'gleichungssystem'], grade=10, diff=2)
T.context = 'Ein Radfahrer möchte mit einer Schiffsfähre einen Fluss überqueren. Er fährt am geraden Ufer entlang.'
T.mc('a1', 'A2 2.12', 'In [[o.e1]] m Entfernung von der Anlegestelle sieht er die gegenüberliegende Anlegestelle unter einem Winkel von [[o.al]]° zum Ufer, in [[o.e2]] m Entfernung (auf derselben Seite, näher zur Anlegestelle) unter 90°. Wie breit ist der Fluss, und wie weit sind die beiden Anlegestellen voneinander entfernt?',
     'Bei 90° steht er der gegenüberliegenden Anlegestelle direkt gegenüber: $\\tan([[o.al]]°) = \\frac{b}{[[o.e1]] - [[o.e2]]}$, dann Pythagoras.', '[[o.a1A]]')
T.mc('c1', 'A2 2.7', 'Tarife für eine einfache Fahrt: PKW € [[o.tp]], Erwachsener € [[o.te]], Kind € [[o.tk]]. Bei einer Fahrt sind $a$ PKWs, $b$ Erwachsene und $c$ Kinder an Bord; der Erlös beträgt € [[o.E]], und es sind [[o.rtxt]] Erwachsene wie Kinder an Bord. Welche Gleichungen beschreiben das?',
     'Erlös: Summe aus Anzahl mal Tarif; Verhältnis der Personen als zweite Gleichung.', '[[o.c1A]]')
V = []
for (e1, e2, al), (tp, te, tk, E, (f, rtxt)) in grid([(250, 190, 76), (300, 220, 70), (200, 150, 78), (280, 200, 72), (320, 260, 75)],
                                                     [(5, 2, 1.5, 26.5, (2, 'doppelt so viele')), (6, 2.5, 1, 31, (3, 'dreimal so viele')), (4.5, 2.2, 1.2, 22.8, (2, 'doppelt so viele')), (5.5, 3, 1.5, 34, (2, 'doppelt so viele')), (7, 2, 1, 29, (3, 'dreimal so viele'))]):
    b = (e1 - e2) * math.tan(math.radians(al))
    d = math.hypot(e2, b)
    o = dict(e1=e1, e2=e2, al=al, tp=et(tp), te=et(te), tk=et(tk), E=et(E), rtxt=rtxt)
    o.update(four('a1', f'$b \\approx {eu1(b)}$ m; $d \\approx {eu1(d)}$ m', [f'$b \\approx {eu1(e1 * math.tan(math.radians(al)))}$ m; $d \\approx {eu1(math.hypot(e2, e1 * math.tan(math.radians(al))))}$ m', f'$b \\approx {eu1((e1 - e2) / math.tan(math.radians(al)))}$ m; $d \\approx {eu1(math.hypot(e2, (e1 - e2) / math.tan(math.radians(al))))}$ m',
                                                                         f'$b \\approx {eu1(b)}$ m; $d \\approx {eu1(math.hypot(e1, b))}$ m', f'$b \\approx {eu1((e1 - e2) * math.sin(math.radians(al)))}$ m; $d \\approx {eu1(math.hypot(e2, (e1 - e2) * math.sin(math.radians(al))))}$ m']))
    eq = lambda u, v: f'I: ${u}$; II: ${v}$'
    s = f'{dm(tp)} a + {dm(te)} b + {dm(tk)} c = {dm(E)}'
    o.update(four('c1', eq(s, f'b = {f} c'), [eq(s, f'c = {f} b'), eq(f'a + b + c = {dm(E)}', f'b = {f} c'), eq(s, f'b = c + {f}'), eq(f'{dm(tp)} + {dm(te)} + {dm(tk)} = {dm(E)}', f'b = {f} c')]))
    V.append(o)
T.write(V)
