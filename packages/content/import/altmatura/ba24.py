"""Altmatura BHS – Teil A 2019-PT2/PT3, Teilaufgaben ohne SRDP-Gegenstück: Der Pauliberg (a), Pelletsheizung (a), Gewitter (a, b),
Flüssigkeitsbehälter (a, b), Baumhaus (a), Kontrolle der Geschwindigkeit (a)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42424)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Der Pauliberg (a)
T = Alt('bhs-2019-PT2-A-der pauliberg', 'pauliberg-gesteinsbrocken-kugel-durchmesser-massenverhaeltnis', 'Der Pauliberg: Durchmesser eines kugelförmigen Gesteinsbrockens und Massenverhältnis',
        ['teil a', 'kugel', 'einheiten', 'proportionalitaet'], grade=10, diff=1)
T.context = 'Bei einem erloschenen Vulkan liegen große, vereinfacht kugelförmige Brocken aus vulkanischem Gestein. Die Masse ist das Produkt aus Volumen und Dichte.'
T.mc('a1', ['A2 2.5', 'A1 1.3'], 'Ein Brocken hat eine Masse von [[o.m]] t; die Dichte des Gesteins beträgt [[o.rho]] kg/m³. Wie groß ist der Durchmesser des Brockens?', '$V = \\frac{m}{\\varrho}$ (in kg und m³), $V = \\frac{4}{3} r^3 \\pi$.', '[[o.a1A]]')
T.mc('a2', 'A1 1.3', 'Zwei solche Brocken aus gleichem Gestein haben die Durchmesser [[o.d1]] und [[o.d2]]. In welchem Verhältnis stehen ihre Massen $m_1 : m_2$?', 'Die Masse ist proportional zur dritten Potenz des Durchmessers; Einheiten angleichen.', '[[o.a2A]]')
V = []
for (m, rho), (d1, d2, f) in grid([(4.5, 3000), (6, 2800), (3.2, 2900), (8, 3100), (5, 2700), (2.4, 3000)], [('1 m', '1 dm', 10), ('2 m', '1 m', 2), ('1 m', '50 cm', 2), ('3 dm', '1 dm', 3), ('1 m', '20 cm', 5)]):
    V3 = m * 1000 / rho
    d = 2 * (3 * V3 / (4 * math.pi)) ** (1 / 3)
    o = dict(m=de(m), rho=et(rho, 0), d1=d1, d2=d2)
    o.update(four('a1', f'rund {de(round(d, 2))} m', [f'rund {de(round(d / 2, 2))} m', f'rund {de(round(V3 ** (1 / 3), 2))} m', f'rund {de(round(2 * (3 * m / rho / (4 * math.pi)) ** (1 / 3), 3))} m', f'rund {de(round(2 * math.sqrt(V3 / math.pi), 2))} m']))
    o.update(four('a2', f'{et(f ** 3, 0)} : 1', [f'{et(f, 0)} : 1', f'{et(f ** 2, 0)} : 1', f'{et(f ** 4, 0)} : 1', f'1 : {et(f ** 3, 0)}']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pelletsheizung (a)
T = Alt('bhs-2019-PT2-A-pelletsheizung', 'pelletsheizung-online-rechner-linearitaet-pruefen', 'Pelletsheizung: Prüfen, ob ein Online-Rechner linear rechnet',
        ['teil a', 'lineare-funktion', 'kostenfunktion', 'steigung'], grade=9, diff=1)
T.context = 'Die Gesamtkosten einer Pelletslieferung bestehen aus einer fixen Grundgebühr und einem gleichen Preis pro Tonne. Eine Kundin notiert mit einem Online-Rechner: [[o.tab]].'
T.mc('a1', 'A3 3.2', 'Berechnet der Online-Rechner die Gesamtkosten wie beschrieben (linear)?', 'Prüfen, ob die Differenzenquotienten zwischen den Wertepaaren gleich sind.', '[[o.a1A]]')
T.mc('a2', 'A3 3.2', 'Welcher Preis pro Tonne und welche Grundgebühr ergeben sich aus den ersten beiden Wertepaaren?', 'Steigung = Preis pro Tonne; Grundgebühr = Achsenabschnitt.', '[[o.a2A]]')
V = []
for (x1, x2, x3), (k, d), lin in grid([(2, 4, 5.5), (3, 5, 8), (1.5, 4, 6), (2, 6, 7.5), (2.5, 4.5, 6.5)], [(230, 40), (250, 60), (240, 35), (220, 75), (260, 50)], [True, False]):
    y1, y2 = k * x1 + d, k * x2 + d
    y3 = k * x3 + d if lin else k * x3 + d - R.choice([30, 40, 50, 60])
    k2 = (y3 - y2) / (x3 - x2)
    tab = '; '.join(f'{de(x)} t: € {et(y, 0)}' for x, y in [(x1, y1), (x2, y2), (x3, y3)])
    tx = lambda s, a, b: f'{s}: Die Steigungen betragen {de(round(a, 2))} €/t und {de(round(b, 2))} €/t.'
    o = dict(tab=tab)
    o.update(four('a1', tx('Ja' if lin else 'Nein', k, k2), [tx('Nein' if lin else 'Ja', k, k2), tx('Ja', y1 / x1, y2 / x2), tx('Nein', y1 / x1, y2 / x2), tx('Ja' if lin else 'Nein', y2 / x2, y3 / x3)]))
    o.update(four('a2', f'€ {k} pro Tonne; Grundgebühr € {d}', [f'€ {de(round(y1 / x1, 2))} pro Tonne; keine Grundgebühr', f'€ {k} pro Tonne; Grundgebühr € {round(y1 - d)}', f'€ {d} pro Tonne; Grundgebühr € {k}', f'€ {de(round(y2 / x2, 2))} pro Tonne; Grundgebühr € {d}']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Gewitter (a, b)
T = Alt('bhs-2019-PT2-A-gewitter', 'gewitter-unabhaengige-ereignisse-blitzschutz-kegel', 'Gewitter: unabhängige Ereignisse und kegelförmiger Blitzschutzbereich',
        ['teil a', 'unabhaengigkeit', 'gegenwahrscheinlichkeit', 'trigonometrie', 'kegel'], grade=10, diff=2)
T.context = 'Gewitter bringen Wetterprognosen und Blitzschutz ins Spiel.'
T.mc('a1', 'A5 5.4', 'In drei Städten A, B und C tritt laut Prognose unabhängig voneinander mit den Wahrscheinlichkeiten [[o.pa]] %, [[o.pb]] % und [[o.pc]] % ein Gewitter auf. Mit welcher Wahrscheinlichkeit tritt in [[o.evtxt]] kein Gewitter auf?',
     'Gegenereignis bzw. Produkt der Einzelwahrscheinlichkeiten (Unabhängigkeit).', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Die Spitze einer senkrechten Fangstange der Höhe $h$ ist die Spitze eines drehkegelförmigen Schutzbereichs mit dem Schutzwinkel $\\alpha$ (Winkel zwischen Fangstange und Mantellinie). Eine [[o.h]] m hohe Fangstange hat den Schutzwinkel [[o.al]]°. Wie groß ist $r$, und liegt eine [[o.ha]] m hohe senkrechte Antenne im Abstand [[o.e]] m vom Fußpunkt vollständig im Schutzbereich?',
     '$r = h \\cdot \\tan(\\alpha)$; Höhe des Kegelmantels im Abstand $e$: $h - \\frac{e}{\\tan(\\alpha)}$.', '[[o.b1A]]')
V = []
for (pa, pb, pc), ev, (h, al, ha, e) in grid([(50, 80, 80), (60, 70, 90), (40, 75, 85), (30, 90, 60), (70, 65, 80)], ['min1', 'alle'], [(2, 77, 1.2, 3), (3, 70, 1.5, 4), (2.5, 75, 1.4, 4), (1.5, 80, 0.8, 3), (2, 72, 1, 2.5), (4, 65, 1.6, 5)]):
    A, B, C = pa / 100, pb / 100, pc / 100
    if ev == 'min1':
        evtxt, val = 'mindestens einer der drei Städte', 1 - A * B * C
        wr = [A * B * C, (1 - A) * (1 - B) * (1 - C), 1 - (1 - A) * (1 - B) * (1 - C), (3 - A - B - C) / 3]
    else:
        evtxt, val = 'allen drei Städten', (1 - A) * (1 - B) * (1 - C)
        wr = [1 - A * B * C, A * B * C, 1 - (1 - A) * (1 - B) * (1 - C), (3 - A - B - C) / 3]
    r = h * math.tan(math.radians(al))
    hc = h - e / math.tan(math.radians(al))
    ok = hc >= ha
    o = dict(pa=pa, pb=pb, pc=pc, evtxt=evtxt, h=de(h), al=al, ha=de(ha), e=de(e))
    o.update(four('a1', f'$\\approx {r4(val)}$', [f'$\\approx {r4(x)}$' for x in wr]))
    tx = lambda rr, s, hh: f'$r \\approx {r2(rr)}$ m; {s}, die Kegelhöhe beträgt dort rund {de(round(hh, 2))} m.'
    o.update(four('b1', tx(r, 'ja' if ok else 'nein', hc), [tx(r, 'nein' if ok else 'ja', hc), tx(h / math.tan(math.radians(al)), 'ja' if ok else 'nein', hc), tx(r, 'ja' if h - e * math.tan(math.radians(al)) >= ha else 'nein', max(0.0, h - e * math.tan(math.radians(al)))),
                                                         tx(h * math.sin(math.radians(al)), 'ja' if ok else 'nein', hc)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Flüssigkeitsbehälter (a, b)
T = Alt('bhs-2019-PT3-A-flüssigkeitsbehälter', 'fluessigkeitsbehaelter-zylinder-durchmesser-restflaeche', 'Flüssigkeitsbehälter: Durchmesser eines Zylinders und Restfläche zwischen vier Kreisen',
        ['teil a', 'zylinder', 'einheiten', 'kreis', 'formel-aufstellen'], grade=10, diff=1)
T.context = 'Flüssigkeiten werden in zylindrischen Gefäßen gelagert.'
T.mc('a1', ['A2 2.5', 'A1 1.3'], 'Ein zylindrisches Gefäß mit der Höhe [[o.h]] dm fasst bei Befüllung bis [[o.c]] cm unter den oberen Rand [[o.V]] L. Wie groß ist der Durchmesser $d$?', '1 L = 1 dm³; Füllhöhe in dm umrechnen.', '[[o.a1A]]')
T.mc('b1', 'A2 2.6', 'Ein Raum hat eine quadratische Grundfläche mit der Seitenlänge $a$. Darin stehen [[o.n]] × [[o.n]] zylindrische Gefäße mit gleichem Durchmesser, die einander und die Wände lückenlos berühren. Welche Formel gibt den Inhalt $A$ der freien Bodenfläche an?',
     'Durchmesser eines Gefäßes $= \\frac{a}{[[o.n]]}$.', '[[o.b1A]]')
V = []
for (h, c, Vl), n in grid([(16, 10, 1200), (12, 20, 800), (20, 10, 1500), (14, 15, 950), (18, 25, 1400), (10, 5, 500)], [2, 3, 4, 5]):
    hf = h - c / 10
    d = math.sqrt(4 * Vl / (math.pi * hf))
    o = dict(h=h, c=c, V=et(Vl, 0), n=n)
    o.update(four('a1', f'rund {de(round(d, 2))} dm', [f'rund {de(round(math.sqrt(4 * Vl / (math.pi * h)), 2))} dm', f'rund {de(round(math.sqrt(Vl / (math.pi * hf)), 2))} dm', f'rund {de(round(math.sqrt(4 * Vl / (math.pi * (h - c))), 2))} dm' if h - c > 0 else f'rund {de(round(d * 10, 1))} dm',
                                                     f'rund {de(round(4 * Vl / (math.pi * hf), 2))} dm']))
    nn = n * n
    k = 4 * nn
    ok = f'$A = a^2 - {nn} \\cdot \\left(\\frac{{a}}{{{2 * n}}}\\right)^2 \\cdot \\pi = a^2 \\cdot \\left(1 - \\frac{{\\pi}}{{4}}\\right)$'
    o.update(four('b1', ok, [f'$A = a^2 - {nn} \\cdot \\left(\\frac{{a}}{{{n}}}\\right)^2 \\cdot \\pi$', f'$A = a^2 - {nn} \\cdot \\frac{{a}}{{{2 * n}}} \\cdot \\pi$', f'$A = a^2 - \\left(\\frac{{a}}{{{2 * n}}}\\right)^2 \\cdot \\pi$',
                             f'$A = a^2 - {nn} \\cdot \\left(\\frac{{a}}{{{2 * n}}}\\right)^2 \\cdot 2\\pi$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Baumhaus (a)
T = Alt('bhs-2019-PT3-A-baumhaus', 'baumhaus-leiter-neigungswinkel', 'Baumhaus: Neigungswinkel einer angelehnten Leiter',
        ['teil a', 'trigonometrie', 'rechtwinkeliges-dreieck'], grade=9, diff=1)
T.context = 'Eine Familie plant ein Baumhaus; der Baum steht auf horizontalem Boden.'
T.mc('a1', 'A2 2.12', 'Eine [[o.L]] m lange Leiter reicht vom Boden genau bis zum Einstieg in [[o.H]] m Höhe. Unter welchem Winkel ist die Leiter gegenüber dem Boden geneigt, und wie weit steht ihr Fuß vom Baum entfernt?',
     '$\\sin(\\alpha) = \\frac{\\text{Höhe}}{\\text{Leiterlänge}}$; Abstand mit Pythagoras.', '[[o.a1A]]')
V = []
for L, H in grid([3.2, 3.5, 4, 2.8, 3.6, 4.2], [2.8, 2.5, 3, 2.4, 3.2, 2.2]):
    if H >= L - 0.1:
        continue
    al = math.degrees(math.asin(H / L))
    e = math.sqrt(L * L - H * H)
    o = dict(L=de(L), H=de(H))
    o.update(four('a1', f'$\\alpha \\approx {r1(al)}°$; rund {de(round(e, 2))} m', [f'$\\alpha \\approx {r1(90 - al)}°$; rund {de(round(e, 2))} m', f'$\\alpha \\approx {r1(math.degrees(math.atan(H / L)))}°$; rund {de(round(e, 2))} m',
                                                                                 f'$\\alpha \\approx {r1(al)}°$; rund {de(round(L - H, 2))} m', f'$\\alpha \\approx {r1(math.degrees(math.acos(H / L)))}°$; rund {de(round(math.sqrt(L * L + H * H), 2))} m']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kontrolle der Geschwindigkeit (a)
T = Alt('bhs-2019-PT3-A-kontrolle der geschwindigkeit', 'geschwindigkeitskontrolle-binomial-formel-erwartungswert', 'Kontrolle der Geschwindigkeit: Binomialformel und Erwartungswert in einer Stichprobe',
        ['teil a', 'binomialverteilung', 'erwartungswert', 'formel-aufstellen'], grade=11, diff=1)
T.context = 'Auf einem Autobahnabschnitt ist ein Fahrzeug mit Wahrscheinlichkeit [[o.p]] % zu schnell unterwegs. Eine Zufallsstichprobe von [[o.n]] Fahrzeugen wird überprüft; $X$ ist die Anzahl der zu schnellen Fahrzeuge.'
T.mc('a1', 'A5 5.5', 'Welche Formel gibt $P(X = a)$ an?', 'Binomialverteilung mit $n = [[o.n]]$ und $p = [[o.pd]]$.', '[[o.a1A]]')
T.mc('a2', 'A5 5.5', 'Wie viele zu schnelle Fahrzeuge sind in der Stichprobe zu erwarten, und wie groß ist die Standardabweichung?', '$E(X) = n p$, $\\sigma = \\sqrt{n p (1 - p)}$.', '[[o.a2A]]')
V = []
for p, n in grid([4, 3, 5, 2, 6, 2.5], [1500, 1200, 800, 2000, 1000]):
    pd = p / 100
    P = dm(pd)
    Q = dm(round(1 - pd, 3))
    o = dict(p=de(p), n=et(n, 0), pd=P)
    N = eu(n, 0)
    o.update(four('a1', f'$P(X = a) = \\binom{{{N}}}{{a}} \\cdot {P}^a \\cdot {Q}^{{{N} - a}}$', [f'$P(X = a) = \\binom{{{N}}}{{a}} \\cdot {Q}^a \\cdot {P}^{{{N} - a}}$', f'$P(X = a) = {P}^a \\cdot {Q}^{{{N} - a}}$',
                                                                                                f'$P(X = a) = \\binom{{a}}{{{N}}} \\cdot {P}^a \\cdot {Q}^{{{N} - a}}$', f'$P(X = a) = \\binom{{{N}}}{{a}} \\cdot {P}^{{{N}}} \\cdot {Q}^{{a}}$']))
    E = n * pd
    s = math.sqrt(n * pd * (1 - pd))
    o.update(four('a2', f'$E(X) = {r1(E)}$; $\\sigma \\approx {r2(s)}$', [f'$E(X) = {r1(E)}$; $\\sigma \\approx {r2(s * s)}$', f'$E(X) = {r1(n * (1 - pd))}$; $\\sigma \\approx {r2(s)}$', f'$E(X) = {r1(E)}$; $\\sigma \\approx {r2(math.sqrt(E))}$', f'$E(X) = {r1(E / 2)}$; $\\sigma \\approx {r2(s)}$']))
    V.append(o)
T.write(V)
