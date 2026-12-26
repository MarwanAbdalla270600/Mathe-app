"""Altmatura BHS – Teil A (alle Cluster) 2022–2023: Kleingartensiedlung (2022-PT1), Zehnfingersystem (2022-PT2), Pflanzenschutzmittel (2023-PT2).
Ableseteile werden durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, r0, r1, r2, r3, r4

seed(40606)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kleingartensiedlung (2022-PT1)
T = Alt('bhs-2022-PT1-A-kleingartensiedlung', 'kleingartensiedlung-flaechenhalbierung-pultdach', 'Kleingartensiedlung: Flächenhalbierung mit Integral und Pultdach',
        ['teil a', 'integral', 'flaecheninhalt', 'trigonometrie', 'pythagoras'], grade=12, diff=3)
T.context = 'In einer Kleingartensiedlung werden Grundstücke aufgeteilt und Gartenhäuser gebaut.'
T.mc('a1', ['A4 4.8', 'A2 2.11'], 'Ein Grundstück wird von der $x$-Achse, den Geraden $x = 0$ und $x = [[o.L]]$ sowie dem Graphen von $f(x) = [[o.a]] \\cdot x^2 + [[o.b]] \\cdot x + [[o.c]]$ begrenzt ($x$, $f(x)$ in m). Es soll durch eine Grenze an der Stelle $x = a$ (parallel zur $f$-Achse) in zwei gleich große Kleingärten geteilt werden. Wie groß ist $a$?',
     '$\\int_0^a f(x)\\,\\mathrm{d}x = \\frac{1}{2} \\int_0^{[[o.L]]} f(x)\\,\\mathrm{d}x$ mit Technologie lösen.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Ein Gartenhaus mit Pultdach hat eine rechteckige Grundfläche mit den Seiten $a$ und $b$. Die niedrigere Wand hat die Höhe $h$, das Dach steigt über die Tiefe $a$ unter dem Winkel $\\alpha$ an, die höhere Wand hat die Höhe $H$. Welche Formel gilt für $H$, und wie groß ist $H$ für $a = [[o.aa]]$ cm, $h = [[o.h]]$ cm und $\\alpha = [[o.al]]°$?',
     'Höhenunterschied $H - h$ ist die Gegenkathete zu $\\alpha$, $a$ die Ankathete.', '[[o.b1A]]')
T.mc('b2', 'A2 2.5', 'Das rechteckige Dach reicht auf allen 4 Seiten jeweils 30 cm über den Rand des Gartenhauses (Bezeichnungen wie oben). Welcher Ausdruck gibt den Flächeninhalt des Daches an?',
     'Die Dachlänge in Neigungsrichtung ist $\\sqrt{(H - h)^2 + a^2}$; auf beiden Seiten kommen je 30 cm dazu.', '[[o.b2A]]')
V = []
roof = ['$(\\sqrt{(H - h)^2 + a^2} + 60) \\cdot (b + 60)$', '$\\sqrt{(H - h)^2 + a^2} \\cdot b + 60 \\cdot 60$', '$(\\sqrt{(H - h)^2 + a^2} + 30) \\cdot (b + 30)$',
        '$(60 + \\sqrt{H^2 - h^2 + a^2}) \\cdot b$', '$\\sqrt{(H - h)^2 + a^2} \\cdot (b + 60)$', '$((H - h) + a + 60) \\cdot (b + 60)$']
for (a, b, c, L), (aa, h, al) in grid([(0.01, 0.01, 16, 20), (0.02, 0.1, 12, 18), (0.015, 0.05, 20, 24), (-0.01, 0.3, 15, 20), (0.03, -0.2, 18, 16)], [(250, 210, 15), (300, 200, 12), (220, 190, 20), (280, 220, 10), (240, 205, 18)]):
    F = lambda x: a * x ** 3 / 3 + b * x * x / 2 + c * x
    half = F(L) / 2
    av = solve(lambda x: F(x) - half, 0, L)
    H = h + aa * math.tan(math.radians(al))
    o = dict(L=L, a=dm(a), b=dm(b), c=c, aa=aa, h=h, al=al)
    o.update(four('a1', f'$a \\approx {r2(av)}$ m', [f'$a = {dm(L / 2)}$ m', f'$a \\approx {r2(solve(lambda x: a * x * x + b * x + c - (a * L * L + b * L + c + c) / 2, 0, L))}$ m' if (a * L * L + b * L) * a > 0 else f'$a \\approx {r2(av * 0.9)}$ m',
                                     f'$a \\approx {r2(L - av)}$ m' if abs(L - 2 * av) > 0.02 else f'$a \\approx {r2(av + 1)}$ m', f'$a \\approx {r2(half / (a * L * L + b * L + c))}$ m']))
    o.update(four('b1', f'$H = h + a \\cdot \\tan(\\alpha)$; $H \\approx {r1(H)}$ cm', [f'$H = h + a \\cdot \\sin(\\alpha)$; $H \\approx {r1(h + aa * math.sin(math.radians(al)))}$ cm', f'$H = h + \\frac{{a}}{{\\tan(\\alpha)}}$; $H \\approx {r1(h + aa / math.tan(math.radians(al)))}$ cm',
                                                                                        f'$H = a \\cdot \\tan(\\alpha)$; $H \\approx {r1(aa * math.tan(math.radians(al)))}$ cm', f'$H = h + a \\cdot \\cos(\\alpha)$; $H \\approx {r1(h + aa * math.cos(math.radians(al)))}$ cm']))
    o.update(four('b2', roof[0], roof[1:]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Zehnfingersystem (2022-PT2)
T = Alt('bhs-2022-PT2-A-zehnfingersystem', 'zehnfingersystem-lineare-funktion-prozent-integral', 'Zehnfingersystem: lineare Arbeitszeit, Prozentvergleich und Integral der Tippgeschwindigkeit',
        ['teil a', 'lineare-funktion', 'prozent', 'integral', 'interpretation'], grade=12, diff=2)
T.context = 'Das Zehnfingersystem ermöglicht schnelles Tippen auf Tastaturen.'
T.mc('a1', 'A3 3.2', 'Die Arbeitszeit für das Tippen mit zwei Fingern wächst linear mit der Textmenge: Für 0 ME benötigt man 0 h, für [[o.x1]] ME [[o.y1]] h. Mit zehn Fingern kann man in der gleichen Arbeitszeit die [[o.ftxt]] Textmenge tippen. Welche Gleichungen haben $f$ (zwei Finger) und $g$ (zehn Finger)?',
     '[[o.ftxt]] Textmenge in gleicher Zeit heißt: gleiche Textmenge in einem Bruchteil der Zeit.', '[[o.a1A]]')
T.mc('b1', 'A1 1.5', 'Bei einem Tippwettbewerb erreichte die erstplatzierte Person [[o.v1]] Anschläge pro Minute, die letztplatzierte [[o.v2]]. Um wie viel Prozent ist die Tippgeschwindigkeit der erstplatzierten Person höher?',
     'Prozentuelle Differenz bezogen auf den Vergleichswert (die letztplatzierte Person).', '[[o.b1A]]')
T.mc('c1', ['A4 4.5', 'A4 4.8'], 'Die momentane Tippgeschwindigkeit während einer [[o.T]]-Minuten-Abschrift wird durch $v$ beschrieben ($t$ in min, $v(t)$ in Anschlägen pro Minute). Was gibt $\\int_{[[o.t1]]}^{[[o.t2]]} v(t)\\,\\mathrm{d}t$ an?',
     'Integral einer Rate über die Zeit = Gesamtmenge im Zeitintervall.', '[[o.c1A]]')
V = []
for (x1, y1), (ftxt, f), (v1, v2), (T_, t1, t2) in grid([(4, 28), (3, 18), (5, 25), (2, 15), (4, 22)], [('doppelte', 2), ('dreifache', 3), ('2,5-fache', 2.5)], [(248, 208), (235, 172), (260, 195), (221, 160), (243, 181)], [(10, 2, 6), (15, 5, 10), (10, 0, 4), (12, 3, 9)]):
    k = y1 / x1
    o = dict(x1=x1, y1=y1, ftxt=ftxt, v1=v1, v2=v2, T=T_, t1=t1, t2=t2)
    o.update(four('a1', f'$f(x) = {r3(k)} \\cdot x$, $g(x) = {r3(k / f)} \\cdot x$', [f'$f(x) = {r3(k)} \\cdot x$, $g(x) = {r3(k * f)} \\cdot x$', f'$f(x) = {r3(1 / k)} \\cdot x$, $g(x) = {r3(1 / k / f)} \\cdot x$',
                                                                                     f'$f(x) = {r3(k)} \\cdot x$, $g(x) = {r3(k)} \\cdot x - {r3(k / f)}$', f'$f(x) = {r3(k)} \\cdot x$, $g(x) = {r3(k - f)} \\cdot x$' if k - f > 0 else f'$f(x) = {r3(k)} \\cdot x$, $g(x) = {r3(k / f)} \\cdot x + {r3(k)}$']))
    o.update(four('b1', f'um rund {de(round((v1 - v2) / v2 * 100, 1))} %', [f'um rund {de(round((v1 - v2) / v1 * 100, 1))} %', f'um {v1 - v2} %', f'um rund {de(round(v1 / v2 * 100, 1))} %', f'um rund {de(round(v2 / v1 * 100, 1))} %']))
    o.update(four('c1', f'die Anzahl der Anschläge im Zeitintervall von {t1} bis {t2} Minuten', [f'die mittlere Tippgeschwindigkeit im Zeitintervall von {t1} bis {t2} Minuten', f'die Änderung der Tippgeschwindigkeit im Zeitintervall von {t1} bis {t2} Minuten',
                                                                                             f'die Tippgeschwindigkeit nach {t2} Minuten', f'die Anzahl der Anschläge in den ersten {t2} Minuten' if t1 else f'die Anzahl der Anschläge in den letzten {T_ - t2} Minuten']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pflanzenschutzmittel (2023-PT2)
T = Alt('bhs-2023-PT2-A-pflanzenschutzmittel', 'pflanzenschutzmittel-haeufigkeitstabelle-mittelwert-integral-rate', 'Pflanzenschutzmittel: Mittelwert aus einer Häufigkeitstabelle und Integral einer Änderungsrate',
        ['teil a', 'mittelwert', 'haeufigkeiten', 'integral', 'interpretation'], grade=12, diff=2)
T.context = 'Zum Schutz von Nutzpflanzen werden Pflanzenschutzmittel angewendet.'
T.mc('b1', 'A5 5.2', '[[o.N]] Proben von [[o.obst]] wurden auf Rückstände von Pflanzenschutzmitteln untersucht. Anzahl der festgestellten Mittel pro Probe und Anzahl der Proben: [[o.tab]]. Wie groß ist das arithmetische Mittel der Anzahl der festgestellten Mittel pro Probe?',
     'Gewichtetes Mittel: $\\frac{\\sum x_i \\cdot h_i}{\\sum h_i}$.', '[[o.b1A]]')
T.mc('c1', ['A4 4.5', 'A4 4.8'], '$C(t)$ ist die Konzentration eines Pflanzenschutzmittels im Boden ($t$ in Tagen nach dem Anwenden, $C(t)$ in mg/L), $C\'(t)$ die momentane Änderungsrate. Es gilt $\\int_{[[o.t1]]}^{[[o.t2]]} C\'(t)\\,\\mathrm{d}t = [[o.I]]$ mg/L. Was bedeutet das?',
     'Integral der Änderungsrate = Änderung des Bestands: $\\int_a^b C\'(t)\\,\\mathrm{d}t = C(b) - C(a)$.', '[[o.c1A]]')
V = []
for (obst, hs), (t1, t2, I) in grid([('Marillen', [4, 10, 3, 2, 2, 3]), ('Erdbeeren', [6, 8, 5, 3, 1, 1]), ('Trauben', [2, 7, 6, 4, 3, 2]), ('Äpfeln', [9, 6, 4, 2, 1, 0]), ('Pfirsichen', [3, 5, 8, 4, 2, 2]), ('Kirschen', [5, 9, 2, 3, 2, 1])],
                                    [(0, 2, -0.5), (0, 5, -1.2), (2, 6, -0.8), (1, 4, -0.3), (3, 10, -0.9)]):
    xs = list(range(1, 7))
    N = sum(hs)
    mu = sum(x * h for x, h in zip(xs, hs)) / N
    o = dict(N=N, obst=obst, tab='; '.join(f'{x} Mittel: {h}' for x, h in zip(xs, hs) if h), t1=t1, t2=t2, I=dm(I))
    o.update(four('b1', f'$\\bar{{x}} \\approx {r2(mu)}$', [f'$\\bar{{x}} = 3{{,}}5$', f'$\\bar{{x}} \\approx {r2(N / 6)}$', f'$\\bar{{x}} \\approx {r2(sum(x * h for x, h in zip(xs, hs)) / 21)}$', f'$\\bar{{x}} \\approx {r2(sum(x * h for x, h in zip(xs, hs)) / (N - 1))}$']))
    o.update(four('c1', f'Die Konzentration ist vom {t1}. bis zum {t2}. Tag um {de(-I)} mg/L gesunken.' if t1 else f'Die Konzentration ist in den ersten {t2} Tagen um {de(-I)} mg/L gesunken.', [
        f'Die Konzentration beträgt am {t2}. Tag {de(-I)} mg/L.', f'Die Konzentration sinkt vom {t1}. bis zum {t2}. Tag im Mittel um {de(-I)} mg/L pro Tag.' if t1 else f'Die Konzentration sinkt in den ersten {t2} Tagen im Mittel um {de(-I)} mg/L pro Tag.',
        f'Die Konzentration ist vom {t1}. bis zum {t2}. Tag um {de(-I)} mg/L gestiegen.' if t1 else f'Die Konzentration ist in den ersten {t2} Tagen um {de(-I)} mg/L gestiegen.', f'Die Konzentration ist am {t2}. Tag um {de(-I)} % niedriger als am {t1}. Tag.' if t1 else f'Die Konzentration ist am {t2}. Tag um {de(-I)} % niedriger als zu Beginn.']))
    V.append(o)
T.write(V)
