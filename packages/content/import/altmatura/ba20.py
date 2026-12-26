"""Altmatura BHS – Teil A 2017-PT2/PT3, Teilaufgaben ohne SRDP-Gegenstück: Unter Wasser (a, c, d), Internet (b, c), Fußball (2017-PT3, a–c), Der Genfer See (a)."""
import math, statistics, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42020)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Unter Wasser (2017-PT2)
T = Alt('bhs-2017-PT2-A-unter wasser', 'unter-wasser-druck-schallgeschwindigkeit-prozent-verkleinerung', 'Unter Wasser: Druck in der Tiefe, Schallgeschwindigkeit und vergrößerte Wahrnehmung',
        ['teil a', 'lineare-funktion', 'einheiten', 'prozent'], grade=10, diff=1)
T.context = 'Beim Tauchen spielen Druck, Schall und optische Täuschungen eine Rolle.'
T.mc('a1', 'A3 3.2', 'Direkt unter der Wasseroberfläche beträgt der Druck 1 bar; er nimmt gleichmäßig um 1 bar je 10 m Wassertiefe zu. In welcher Tiefe herrscht ein Druck von [[o.p]] bar?', '$p(x) = 1 + 0{,}1 \\cdot x$ ($x$ in m).', '[[o.a1A]]')
T.mc('c1', 'A1 1.3', 'Der Schall benötigt unter Wasser [[o.t]] Millisekunden für eine Strecke von [[o.s]] m. Wie groß ist die Schallgeschwindigkeit?', '1 ms = $10^{-3}$ s.', '[[o.c1A]]')
T.mc('d1', 'A1 1.5', 'Eine Tauchermaske lässt Gegenstände um [[o.ftxt]] größer erscheinen, als sie sind. Um wie viel Prozent ist die tatsächliche Größe kleiner als die wahrgenommene?', 'Wahrgenommen $= (1 + q) \\cdot$ tatsächlich; Bezugsgröße ist die wahrgenommene Größe.', '[[o.d1A]]')
V = []
for p, (t, s), (q, ftxt) in grid([3.9, 2.5, 4.6, 3.2, 5.8, 2.8], [(0.4, 0.57), (0.5, 0.74), (0.3, 0.44), (0.6, 0.9), (0.25, 0.37)], [(1 / 3, 'ein Drittel'), (1 / 4, 'ein Viertel'), (1 / 2, 'die Hälfte'), (1 / 5, 'ein Fünftel')]):
    x = (p - 1) * 10
    v = s / (t / 1000)
    dp = q / (1 + q) * 100
    o = dict(p=de(p), t=de(t), s=de(s), ftxt=ftxt)
    o.update(four('a1', f'in {de(round(x, 1))} m Tiefe', [f'in {de(round(p * 10, 1))} m Tiefe', f'in {de(round(x / 10, 2))} m Tiefe', f'in {de(round((p + 1) * 10, 1))} m Tiefe', f'in {de(round(x * 2, 1))} m Tiefe']))
    o.update(four('c1', f'rund {et(v, 0)} m/s', [f'rund {de(round(v / 1000, 3))} m/s', f'rund {et(v * 3.6, 0)} m/s', f'rund {de(round(t / s, 3))} m/s', f'rund {et(v / 3.6, 0)} m/s']))
    o.update(four('d1', f'um rund {de(round(dp, 1))} %', [f'um rund {de(round(q * 100, 1))} %', f'um rund {de(round(100 - q * 100, 1))} %', f'um rund {de(round(dp / 2, 1))} %', f'um rund {de(round((1 + q) * 100, 1))} %']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Internet (2017-PT3, b, c)
T = Alt('bhs-2017-PT3-A-internet', 'internet-anteil-vom-anteil-mittelwert-standardabweichung', 'Internet: Anteil eines Anteils sowie Mittelwert und Standardabweichung aus einer Häufigkeitstabelle',
        ['teil a', 'prozent', 'mittelwert', 'standardabweichung', 'haeufigkeiten'], grade=10, diff=1)
T.context = 'Es wird untersucht, wie viel Zeit Jugendliche im Internet verbringen.'
T.mc('b1', 'A1 1.5', 'Selina verbringt [[o.p]] % ihrer Internet-Nutzungsdauer mit Spielen; [[o.ftxt]] dieser Spielzeit entfällt auf ein bestimmtes Spiel. Wie viel Prozent ihrer Internet-Nutzungsdauer wendet sie für dieses Spiel auf?',
     'Anteil vom Anteil: Prozentsatz mal Bruch.', '[[o.b1A]]')
T.mc('c1', 'A5 5.2', 'Umfrage in einer Klasse (durchschnittliche tägliche Nutzungsdauer in Stunden: Anzahl der Personen): [[o.tab]]. Wie groß sind arithmetisches Mittel und Standardabweichung (Nenner $n$)?',
     'Gewichtetes Mittel; Standardabweichung mit Technologieeinsatz.', '[[o.c1A]]')
V = []
for (p, (fz, fn, ftxt)), (xs, hs) in grid([(25, (1, 8, 'ein Achtel')), (20, (1, 4, 'ein Viertel')), (40, (1, 5, 'ein Fünftel')), (30, (1, 3, 'ein Drittel')), (35, (2, 5, 'zwei Fünftel'))],
                                          [((2.5, 3, 3.5, 4, 4.5, 6, 10), (3, 4, 5, 2, 4, 1, 1)), ((2, 2.5, 3, 3.5, 4, 5, 8), (2, 5, 4, 3, 2, 2, 1)), ((1.5, 2, 3, 3.5, 4, 5.5, 9), (1, 4, 6, 3, 3, 2, 1)),
                                           ((2, 3, 3.5, 4, 4.5, 5, 7.5), (4, 3, 4, 3, 2, 2, 1)), ((1, 2, 2.5, 3, 4, 6, 9.5), (2, 3, 5, 4, 3, 2, 1))]):
    pr = p * fz / fn
    data = [x for x, h in zip(xs, hs) for _ in range(h)]
    m, s = statistics.mean(data), statistics.pstdev(data)
    tab = '; '.join(f'{de(x)}: {h}' for x, h in zip(xs, hs))
    o = dict(p=p, ftxt=ftxt, tab=tab)
    o.update(four('b1', f'rund {de(round(pr, 3))} %', [f'rund {de(round(p - pr, 2))} %', f'rund {de(round(100 * fz / fn, 2))} %', f'rund {de(round(p + 100 * fz / fn, 2))} %', f'rund {de(round(p / fn, 3))} %' if fz > 1 else f'rund {de(round(pr / 10, 3))} %']))
    o.update(four('c1', f'$\\bar{{x}} \\approx {r2(m)}$ h; $s \\approx {r2(s)}$ h', [f'$\\bar{{x}} \\approx {r2(statistics.mean(xs))}$ h; $s \\approx {r2(statistics.pstdev(xs))}$ h', f'$\\bar{{x}} \\approx {r2(m)}$ h; $s \\approx {r2(s * s)}$ h',
                                                                                  f'$\\bar{{x}} \\approx {r2(statistics.median(data))}$ h; $s \\approx {r2(s)}$ h', f'$\\bar{{x}} \\approx {r2(m)}$ h; $s \\approx {r2(statistics.pstdev(xs))}$ h']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fußball (2017-PT3)
T = Alt('bhs-2017-PT3-A-fußball', 'fussball-punkteprognose-potenzen-elfmeter-schussweite', 'Fußball: Punkteprognose mit Potenzen, Elfmeter-Binomialverteilung und Schussweg',
        ['teil a', 'potenzen', 'termstruktur', 'binomialverteilung', 'trigonometrie', 'einheiten'], grade=11, diff=2)
T.context = 'Zur Prognose der Punktezahl einer Mannschaft am Saisonende wird nach der ersten Saisonhälfte die Formel $P = \\frac{T^{1{,}32}}{T^{1{,}32} + G^{1{,}32}} \\cdot 36 \\cdot 2{,}753$ verwendet ($T$ … geschossene Tore, $G$ … Gegentore in der ersten Saisonhälfte).'
T.mc('a1', 'A2 2.6', 'Eine Mannschaft hat in der ersten Saisonhälfte [[o.T]] Tore geschossen, [[o.G]] erhalten und [[o.h]] Punkte erreicht; am Saisonende hatte sie [[o.E]] Punkte. Nähert die Formel den Endstand besser an als eine Verdopplung der Punkte der ersten Hälfte?',
     'Beide Prognosen berechnen und den Abstand zum tatsächlichen Wert vergleichen.', '[[o.a1A]]')
T.mc('a2', 'A1 1.4', 'Ein Fan tippt $[[o.T]]^{1{,}32} \\div [[o.T]]^{1{,}32} + [[o.G]]^{1{,}32} \\cdot 36 \\cdot 2{,}753$ in den Taschenrechner. Welcher Fehler wurde gemacht?', 'Struktur des Bruchs beachten.', '[[o.a2A]]')
T.mc('a3', 'A1 1.4', 'Welcher Ausdruck ist äquivalent zu $T^{1{,}32}$?', '$1{,}32 = \\frac{132}{100}$ und $x^{\\frac{m}{n}} = \\sqrt[n]{x^m}$.', '[[o.a3A]]')
T.mc('b1', 'A5 5.5', 'Eine Mannschaft verwandelt [[o.pe]] % der Elfmeter. Mit welcher Wahrscheinlichkeit verwandelt sie genau [[o.k]] von [[o.n]] Elfmetern (Binomialverteilung)?', '$P(X = k) = \\binom{n}{k} p^k (1 - p)^{n - k}$.', '[[o.b1A]]')
T.mc('c1', ['A2 2.12', 'A1 1.3'], 'Ein Spieler schießt vom Elfmeterpunkt $E$ unter einem Höhenwinkel von [[o.al]]° geradlinig Richtung Tor. Der Fußpunkt $B$ des Lots von $E$ auf die Torlinie ist [[o.BE]] m entfernt; der Ball überfliegt die Torlinie über dem Punkt $A$ mit $\\overline{AB} = [[o.AB]]$ m. Der Ball erreicht den Punkt $P$ über $A$ nach [[o.t]] s. Wie lang ist $\\overline{EP}$, und wie groß ist die mittlere Geschwindigkeit?',
     'Horizontal: $\\overline{EA} = \\sqrt{\\overline{AB}^2 + \\overline{BE}^2}$; dann $\\overline{EP} = \\frac{\\overline{EA}}{\\cos(\\alpha)}$; 1 m/s = 3,6 km/h.', '[[o.c1A]]')
V = []
for (Tg, G, h, E), (pe, n, k), (al, BE, AB, t) in grid([(25, 30, 19, 48), (32, 20, 30, 62), (28, 28, 24, 45), (20, 35, 14, 33), (40, 22, 35, 71), (22, 26, 20, 39)], [(80, 5, 4), (75, 6, 5), (85, 4, 3), (70, 5, 3), (90, 6, 5)],
                                        [(5, 11, 3, 0.4), (8, 11, 2, 0.45), (6, 11, 3.5, 0.5), (4, 11, 2.5, 0.38)]):
    P = Tg ** 1.32 / (Tg ** 1.32 + G ** 1.32) * 36 * 2.753
    better = abs(P - E) < abs(2 * h - E)
    p = pe / 100
    pb = math.comb(n, k) * p ** k * (1 - p) ** (n - k)
    EA = math.hypot(AB, BE)
    EP = EA / math.cos(math.radians(al))
    v = EP / t * 3.6
    o = dict(T=Tg, G=G, h=h, E=E, pe=pe, n=n, k=k, al=al, BE=BE, AB=dm(AB), t=de(t))
    tx = lambda s: f'{s}: Formel ergibt rund {de(round(P, 1))} Punkte, Verdopplung {2 * h} Punkte.'
    o.update(four('a1', tx('Ja' if better else 'Nein'), [tx('Nein' if better else 'Ja'), f'{"Ja" if abs(P / 2 - E) < abs(2 * h - E) else "Nein"}: Formel ergibt rund {de(round(P / 2, 1))} Punkte, Verdopplung {2 * h} Punkte.',
                                                     f'{"Ja" if abs(Tg / (Tg + G) * 36 * 2.753 - E) < abs(2 * h - E) else "Nein"}: Formel ergibt rund {de(round(Tg / (Tg + G) * 36 * 2.753, 1))} Punkte, Verdopplung {2 * h} Punkte.',
                                                     f'{"Ja" if abs(P / 2.753 - E) < abs(2 * h - E) else "Nein"}: Formel ergibt rund {de(round(P / 2.753, 1))} Punkte, Verdopplung {2 * h} Punkte.']))
    o.update(four('a2', 'Der Nenner wurde nicht in Klammern gesetzt; so wird nur durch $T^{1{,}32}$ dividiert.', ['Die Potenzen hätten vor dem Dividieren ausgerechnet werden müssen.', 'Die Multiplikation mit $36 \\cdot 2{,}753$ hätte zuerst ausgeführt werden müssen.',
                                                                                                         '$T$ und $G$ wurden vertauscht.', 'Der Exponent $1{,}32$ hätte in Klammern gesetzt werden müssen.']))
    o.update(four('a3', '$\\sqrt[100]{T^{132}}$', ['$T^{\\frac{1}{32}}$', '$\\sqrt[132]{T^{100}}$', '$\\frac{1}{T^{32}}$', '$1{,}32 \\cdot T$', '$\\frac{T^{132}}{100}$']))
    o.update(four('b1', f'$\\approx {r4(pb)}$', [f'$\\approx {r4(p ** k)}$', f'$\\approx {r4(1 - pb)}$', f'$\\approx {r4(p ** k * (1 - p) ** (n - k))}$', f'$\\approx {r4(math.comb(n, k) * p ** (n - k) * (1 - p) ** k)}$']))
    o.update(four('c1', f'$\\overline{{EP}} \\approx {r2(EP)}$ m; rund {et(v, 0)} km/h', [f'$\\overline{{EP}} \\approx {r2(EA)}$ m; rund {et(EA / t * 3.6, 0)} km/h', f'$\\overline{{EP}} \\approx {r2(EP)}$ m; rund {et(EP / t, 0)} km/h',
                                                                                       f'$\\overline{{EP}} \\approx {r2(BE / math.cos(math.radians(al)))}$ m; rund {et(BE / math.cos(math.radians(al)) / t * 3.6, 0)} km/h', f'$\\overline{{EP}} \\approx {r2(EA * math.cos(math.radians(al)))}$ m; rund {et(EA * math.cos(math.radians(al)) / t * 3.6, 0)} km/h']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Der Genfer See (2017-PT3, a)
T = Alt('bhs-2017-PT3-A-der genfer see', 'genfer-see-fontaene-maximale-hoehe-prozentabweichung', 'Der Genfer See: maximale Höhe einer Fontäne im Modell und prozentuelle Abweichung',
        ['teil a', 'quadratische-funktion', 'extremwert', 'prozent'], grade=11, diff=1)
T.context = 'Die Fontäne eines Springbrunnens erreicht eine tatsächliche maximale Höhe von [[o.H]] m. Ohne Luftwiderstand wird die Höhe eines Wasserteilchens durch $h(t) = -4{,}9 t^2 + [[o.v]] t$ modelliert ($t$ in s, $h(t)$ in m).'
T.mc('a1', ['A4 4.4', 'A1 1.5'], 'Welche maximale Höhe ergibt das Modell, und um wie viel Prozent liegt sie über der tatsächlichen maximalen Höhe?', 'Scheitel bei $h\'(t) = 0$; Abweichung bezogen auf [[o.H]] m.', '[[o.a1A]]')
T.mc('a2', 'A3 3.1', 'Nach welcher Zeit trifft ein Wasserteilchen laut Modell wieder auf die Wasseroberfläche?', 'Nullstelle $t > 0$.', '[[o.a2A]]')
V = []
for H, v in grid([140, 120, 100, 130, 90, 110], [55.6, 52, 48, 50.5, 45, 58]):
    tm = v / 9.8
    hm = v * v / 19.6
    if hm <= H:
        continue
    pc = (hm - H) / H * 100
    o = dict(H=H, v=dm(v))
    o.update(four('a1', f'rund {de(round(hm, 1))} m; um rund {de(round(pc, 1))} %', [f'rund {de(round(hm, 1))} m; um rund {de(round((hm - H) / hm * 100, 1))} %', f'rund {de(round(v * v / 9.8, 1))} m; um rund {de(round((v * v / 9.8 - H) / H * 100, 1))} %',
                                                                                f'rund {de(round(hm, 1))} m; um rund {de(round(hm - H, 1))} %', f'rund {de(round(hm, 1))} m; um rund {de(round(hm / H * 100, 1))} %', f'rund {de(round(hm, 1))} m; um rund {de(round(pc / 10, 2))} %']))
    o.update(four('a2', f'nach rund {de(round(2 * tm, 2))} s', [f'nach rund {de(round(tm, 2))} s', f'nach rund {de(round(v / 4.9 * 2, 2))} s', f'nach rund {de(round(math.sqrt(v / 4.9), 2))} s', f'nach rund {de(round(v / 19.6, 2))} s']))
    V.append(o)
T.write(V)
