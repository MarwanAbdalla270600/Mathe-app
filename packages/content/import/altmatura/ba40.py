"""Altmatura BHS – Teil A 2026-PT1, Teilaufgaben ohne SRDP-Gegenstück: Deepfakes (a), Teesalon (a1, b2), Fußball-WM der Frauen (a), Autobus (a2)."""
import math, statistics, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42740)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def binc(n, p, k0):
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(k0, n + 1))


# ---------------------------------------------------------------- Deepfakes (a)
T = Alt('bhs-2026-PT1-A-deepfakes', 'deepfakes-fotos-einstufen-binomial-erwartungswert', 'Deepfakes: Wahrscheinlichkeit für mindestens die Hälfte richtig und Erwartungswert',
        ['teil a', 'binomialverteilung', 'erwartungswert'], grade=11, diff=1)
T.context = 'Eine Testperson stuft vorgelegte Fotos unabhängig voneinander mit der Wahrscheinlichkeit [[o.p]] % richtig als reales Foto bzw. Deepfake ein.'
T.mc('a1', 'A5 5.4', 'Es werden [[o.n]] Fotos vorgelegt. Mit welcher Wahrscheinlichkeit stuft die Testperson mindestens die Hälfte davon richtig ein?', '$P(X \\geq [[o.h]])$ mit $n = [[o.n]]$, $p = [[o.pd]]$.', '[[o.a1A]]')
T.mc('a2', 'A5 5.4', 'Insgesamt werden [[o.N]] Fotos vorgelegt. Wie groß ist der Erwartungswert der Anzahl richtig eingestufter Fotos?', '$E(X) = n \\cdot p$', '[[o.a2A]]')
V = []
for p, n, N in grid([48, 52, 45, 59, 55, 41], [10, 12, 8, 14], [125, 150, 200, 80]):
    P = binc(n, p / 100, n // 2)
    o = dict(p=p, pd=dm(p / 100), n=n, h=n // 2, N=N)
    o.update(four('a1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(binc(n, p / 100, n // 2 + 1))}$', f'$\\approx {r4(math.comb(n, n // 2) * (p / 100) ** (n // 2) * (1 - p / 100) ** (n - n // 2))}$', f'$\\approx {r4(1 - binc(n, p / 100, n // 2 + 1))}$']))
    o.update(four('a2', f'$E(X) = {dm(round(N * p / 100, 2))}$', [f'$E(X) = {dm(round(N * (1 - p / 100), 2))}$', f'$E(X) = {dm(round(N / 2, 1))}$', f'$E(X) = {dm(round(N * p / 100 * (1 - p / 100), 2))}$', f'$E(X) = {dm(round(math.sqrt(N * p / 100 * (1 - p / 100)), 2))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Teesalon (a1, b2)
T = Alt('bhs-2026-PT1-A-teesalon', 'teesalon-logo-flaeche-integral-becher-volumen-prozent', 'Teesalon: Flächenformel für ein Logo und Volumenvergleich zweier Teebecher',
        ['teil a', 'integral', 'flaecheninhalt', 'zylinder', 'prozent'], grade=12, diff=1)
T.context = 'Für einen Teesalon wurde ein Logo entworfen, das auf Schaufenster und Teebecher gedruckt wird.'
T.mc('a1', 'A4 4.8', 'Eine Fläche des Logos liegt im Intervall $[-[[o.w]];\\ [[o.w]]]$ zwischen den Graphen der Polynomfunktionen $f$ (oben) und $g$ (unten). Mit welcher Formel berechnet man ihren Inhalt $A$?', 'Fläche zwischen zwei Graphen: obere minus untere Funktion.', '[[o.a1A]]')
T.mc('b2', 'A1 1.5', 'Ein großer zylinderförmiger Teebecher hat einen um [[o.pr]] % größeren Radius und eine um [[o.ph]] % größere Höhe als ein kleiner. Um wie viel Prozent ist das Volumen des großen Bechers größer?', '$V = r^2 \\pi h$: Der Radius geht quadratisch ein.', '[[o.b2A]]')
V = []
for w, pr, ph in grid(['w', 'b', 'u', 'k'], [20, 10, 25, 15, 30], [10, 20, 5, 15]):
    o = dict(w=w, pr=pr, ph=ph)
    o.update(four('a1', f'$A = \\int_{{-{w}}}^{{{w}}} (f(x) - g(x))\\,\\mathrm{{d}}x$', [f'$A = \\int_{{-{w}}}^{{{w}}} (g(x) - f(x))\\,\\mathrm{{d}}x$', f'$A = \\int_{{0}}^{{{w}}} (f(x) - g(x))\\,\\mathrm{{d}}x$',
                                                                       f'$A = \\int_{{-{w}}}^{{{w}}} f(x)\\,\\mathrm{{d}}x - g({w})$', f'$A = \\int_{{-{w}}}^{{{w}}} f(x) \\cdot g(x)\\,\\mathrm{{d}}x$']))
    f = (1 + pr / 100) ** 2 * (1 + ph / 100)
    o.update(four('b2', f'um {de(round((f - 1) * 100, 2))} %', [f'um {pr + ph} %', f'um {de(round(((1 + pr / 100) * (1 + ph / 100) - 1) * 100, 2))} %', f'um {de(round(f * 100, 2))} %', f'um {2 * pr + 2 * ph} %']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fußball-WM der Frauen (a)
T = Alt('bhs-2026-PT1-A-fußball wm der frauen', 'zuschauerzahlen-standardabweichung-kennzahlen-aussagen', 'Fußball-WM der Frauen: Standardabweichung und Kennzahlen von Zuschauerzahlen',
        ['teil a', 'standardabweichung', 'median', 'spannweite', 'arithmetisches-mittel'], grade=10, diff=1)
T.context = 'Zuschauerzahlen (in Millionen) bei sieben aufeinanderfolgenden Turnieren: [[o.L]].'
T.mc('a1', 'A5 5.2', 'Wie groß ist die Standardabweichung dieser Zuschauerzahlen (als Daten der ganzen Liste)?', 'Mit Technologieeinsatz: $\\sigma = \\sqrt{\\frac{1}{n} \\sum (x_i - \\bar x)^2}$.', '[[o.a1A]]')
T.mc('a2', 'A5 5.1', 'Welche Aussage trifft auf diese Zuschauerzahlen **nicht** zu?', 'Median: mittlerer Wert der geordneten Liste; Spannweite: Maximum minus Minimum.', '[[o.a2A]]')
DATA = [[1.214, 0.680, 1.191, 0.846, 1.354, 1.131, 1.978], [0.95, 1.12, 0.78, 1.43, 1.05, 1.26, 1.87], [1.31, 0.72, 0.98, 1.15, 0.89, 1.52, 1.64],
        [0.84, 1.08, 1.22, 0.66, 1.37, 1.01, 1.79], [1.02, 0.91, 1.48, 0.75, 1.19, 1.33, 2.05]]
V = []
for di, rot, ver in grid(range(5), range(7), [0, 1]):
    x = DATA[di][rot:] + DATA[di][:rot]
    sd = statistics.pstdev(x)
    md = statistics.median(x)
    mw = statistics.mean(x)
    sp = max(x) - min(x)
    o = dict(L='; '.join(de(v) for v in x))
    o.update(four('a1', f'rund {de(round(sd, 3))} Millionen', [f'rund {de(round(statistics.stdev(x), 3))} Millionen', f'rund {de(round(sd * sd, 3))} Millionen', f'rund {de(round(sp / 2, 3))} Millionen', f'rund {de(round(sd / math.sqrt(7), 3))} Millionen']))
    true = [f'Das arithmetische Mittel beträgt {"mehr" if mw > 1 else "weniger"} als 1 Million.', f'Der Median beträgt {de(md)} Millionen.', f'Die Spannweite beträgt rund {de(round(sp, 3))} Millionen.',
            'Wird der größte Wert weggelassen, verkleinert sich die Spannweite.']
    false = [f'Der Median beträgt {de(round(mw, 3))} Millionen.' if abs(mw - md) > 0.005 else f'Der Median beträgt {de(max(x))} Millionen.', 'Wird der größte Wert weggelassen, vergrößert sich die Spannweite.',
             f'Die Spannweite beträgt rund {de(round(sp / 2, 3))} Millionen.']
    nok = false[(di + rot + ver) % 3]
    o.update(four('a2', nok, true))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Autobus (a2)
T = Alt('bhs-2026-PT1-A-autobus', 'autobus-bremsweg-lineare-geschwindigkeit', 'Autobus: Bremsweg bei linear abnehmender Geschwindigkeit',
        ['teil a', 'integral', 'flaeche-unter-kurve', 'geschwindigkeit'], grade=11, diff=1)
T.context = 'Ein Autobus bremst ab. Seine Geschwindigkeit nimmt linear von [[o.v0]] m/s zum Zeitpunkt $t = 0$ bis zum Stillstand nach [[o.t1]] s ab.'
T.mc('a2', 'A4 4.8', 'Wie lang ist der Weg, den der Autobus vom Beginn des Bremsvorgangs bis zum Stillstand zurücklegt?', 'Der Weg ist der Inhalt der Fläche unter dem Geschwindigkeit-Zeit-Graphen (Dreieck).', '[[o.a2A]]')
V = []
for v0, t1 in grid([12, 15, 10, 14, 18, 16], [8, 6, 10, 5, 12]):
    s = v0 * t1 / 2
    o = dict(v0=v0, t1=t1)
    o.update(four('a2', f'{de(s)} m', [f'{de(v0 * t1)} m', f'{de(round(v0 / t1, 2))} m', f'{de(round(v0 * 3.6 * t1 / 2, 1))} m', f'{de(round(v0 * v0 / t1, 1))} m']))
    V.append(o)
T.write(V)
