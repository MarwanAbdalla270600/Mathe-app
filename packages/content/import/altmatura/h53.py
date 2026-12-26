"""Altmatura BHS – Teil B 2019-PT3/2020-PT1, Teile ohne SRDP-Gegenstück: Kunstvolle Becher HTL (a4, b, c), Weihnachtsmarkt BAfEP (b2, c, d)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid

seed(32153)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kunstvolle Becher (HTL)
T = Alt('bhs-2019-PT3-B-HTL-kunstvolle becher', 'kunstvolle-becher-verschiebung-kegelstumpf-rotationsvolumen-einheiten', 'Kunstvolle Becher: Verschiebung, Kegelstumpf als Rotationskörper und Einheiten',
        ['teil b', 'quadratische-funktion', 'verschiebung', 'rotationskoerper', 'einheiten', 'zehnerpotenzen'], grade=12, diff=2, mins=15)
T.context = 'Eine Künstlerin entwirft eine becherförmige Skulptur; ihre Begrenzungslinie wird abschnittsweise durch quadratische Funktionen wie $f(x) = [[o.fa]] x^2 - [[o.fb]] x + [[o.fc]]$ modelliert ($x$, $f(x)$ in dm).'
T.mc('a4', ['B-HTL 3.3', 'A3 3.4'], 'Für einen alternativen Entwurf werden die Graphen entlang der vertikalen Achse verschoben. Wie wirkt sich das auf die Koeffizienten von $f$ aus?', 'Vertikale Verschiebung: $f(x) + k$', '[[o.a4A]]')
T.mc('b', ['B-HTL 4.5', 'A4 4.8'], 'Der Sockel ist ein Kegelstumpf mit der Höhe [[o.h]] dm und den Durchmessern [[o.d1]] dm und [[o.d2]] dm. Er entsteht durch Rotation des Graphen von $g(x) = [[o.m]] \\cdot x + [[o.n]]$ um die $x$-Achse. Mit welcher Formel berechnet man sein Volumen?',
     'Integrationsgrenzen: dort, wo $g(x)$ die beiden Radien annimmt', '[[o.bA]]')
T.mc('c1', 'A1 1.2', 'Die Dichte von [[o.met]] beträgt [[o.rho]] g/cm³. Wie groß ist sie in kg/m³?', '1 g/cm³ = 1000 kg/m³', '[[o.c1A]]')
T.mc('c2', 'A1 1.2', 'Ein Magnesium-Atom hat den Radius $[[o.rm]] \\cdot 10^{-10}$ m, ein Silizium-Atom einen um [[o.dr]] nm kleineren Radius. Wie groß ist der Radius des Silizium-Atoms?', '1 nm $= 10^{-9}$ m', '[[o.c2A]]')
V = []
for (fa, fb, fc), (h, d1, d2, m), (rho, rm, dr) in grid([(0.117, 1.18, 5), (0.12, 1.2, 6), (0.1, 1.5, 7), (0.09, 1.1, 4)], [(6, 10, 16, 0.5), (4, 8, 12, 0.5), (5, 6, 16, 1), (8, 10, 18, 0.5), (3, 6, 9, 0.5)],
                                              [(2.70, 1.5, 0.04), (2.70, 1.6, 0.05), (7.87, 1.4, 0.03), (8.96, 1.45, 0.02), (2.33, 1.7, 0.06)]):
    r1, r2 = d1 / 2, d2 / 2
    if abs((r2 - r1) / h - m) > 1e-9:
        continue
    n = r2  # g(0) = r2, Integration von -h bis 0
    o = dict(fa=dm(fa), fb=dm(fb), fc=dm(fc), h=h, d1=d1, d2=d2, m=dm(m), n=dm(n), rho=de(rho), met={2.70: 'Aluminium', 7.87: 'Eisen', 8.96: 'Kupfer', 2.33: 'Silizium'}[rho], rm=dm(rm), dr=de(dr))
    o.update(four('a4', 'Nur der Koeffizient $c$ (das konstante Glied) ändert sich; die Koeffizienten von $x^2$ und $x$ bleiben gleich.',
                  ['Alle drei Koeffizienten ändern sich um denselben Wert.', 'Nur der Koeffizient von $x$ ändert sich.', 'Nur der Koeffizient von $x^2$ ändert sich.',
                   'Die Koeffizienten von $x^2$ und $x$ ändern sich, das konstante Glied bleibt gleich.']))
    vf = lambda lo, hi, sq=True: f'$V = \\pi \\cdot \\int_{{{dm(lo)}}}^{{{dm(hi)}}} ' + ('(g(x))^2' if sq else 'g(x)') + '\\,dx$'
    o.update(four('b', vf(-h, 0), [vf(0, h), vf(-h, 0, False), vf(r1, r2), vf(d1, d2), vf(-r2, r2)]))
    kg = lambda x: f'${dm(round(x, 4))}$ kg/m³'
    o.update(four('c1', kg(rho * 1000), [kg(rho / 1000), kg(rho * 100), kg(rho * 1e6), kg(rho * 10)]))
    rs = rm * 0.1 - dr
    nm = lambda x: f'${dm(round(x, 4))}$ nm'
    o.update(four('c2', nm(rs), [nm(rm - dr), nm(rm * 0.01 - dr), nm(rm * 0.1 + dr), nm(rs * 10)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Weihnachtsmarkt (BAfEP)
T = Alt('bhs-2020-PT1-B-BAFEP-weihnachtsmarkt', 'weihnachtsmarkt-sternflaeche-lebkuchenherzen-erwartungswert', 'Weihnachtsmarkt: Fläche eines Sterns, Formel für Lebkuchenherzen und Erwartungswert',
        ['teil b', 'trigonometrie', 'flaeche', 'formel', 'erwartungswert'], grade=11, diff=2, mins=15)
T.context = 'Auf einem Weihnachtsmarkt werden Lebkuchen, Marmelade und Socken verkauft.'
T.mc('b2', ['B-BAFEP 2.2', 'A2 2.12'], 'Eine Ausstechform ist ein regelmäßiger 5-zackiger Stern. Er lässt sich vom Mittelpunkt aus in 10 kongruente Dreiecke zerlegen; jedes hat die Seiten $a = [[o.a]]$ cm und $b = [[o.b]]$ cm, die den Winkel $\\frac{\\alpha}{2} = 36°$ einschließen. Wie groß ist der Flächeninhalt des Sterns?',
     'Dreiecksfläche $\\frac{1}{2} \\cdot a \\cdot b \\cdot \\sin(\\gamma)$', '[[o.b2A]]')
T.mc('c', ['A2 2.1'], 'Ein Lebkuchenherz hat den Flächeninhalt $A$ (in cm²) und die Dicke $d$ (in cm). $N$ Lebkuchenherzen haben insgesamt das Volumen $V$ (in cm³). Welche Formel gilt für $N$?', 'Volumen eines Herzens: $A \\cdot d$', '[[o.cA]]')
T.mc('d', ['B-BAFEP 5.2', 'A5 5.2'], 'Wahrscheinlichkeiten für den Kauf von $n$ Marmeladegläsern pro Person: [[o.tab]]; 4 Gläser: unbekannt; mindestens 5 Gläser: 0. Wie groß ist die fehlende Wahrscheinlichkeit, und wie groß ist der Erwartungswert?',
     'Summe aller Wahrscheinlichkeiten = 1; $E = \\sum n \\cdot P(n)$', '[[o.dA]]')
V = []
for (a, b), ps in grid([(2, 5), (1.5, 4), (2.5, 6), (3, 7), (2, 4.5)], [(0.24, 0.38, 0.16, 0.12), (0.2, 0.35, 0.25, 0.1), (0.3, 0.3, 0.2, 0.15), (0.15, 0.4, 0.2, 0.1), (0.25, 0.32, 0.18, 0.13)]):
    p4 = round(1 - sum(ps), 2)
    if p4 <= 0:
        continue
    o = dict(a=dm(a), b=dm(b), tab='; '.join(f'{n} Gl' + ('as' if n == 1 else 'äser') + f': ${dm(p)}$' for n, p in enumerate(ps)))
    A = 10 * a * b / 2 * math.sin(math.radians(36))
    q = lambda x: f'rund ${dm(round(x, 2))}$ cm²'
    o.update(four('b2', q(A), [q(5 * a * b / 2 * math.sin(math.radians(36))), q(10 * a * b / 2 * math.sin(math.radians(72))), q(10 * a * b / 2 * math.cos(math.radians(36))), q(10 * a * b * math.sin(math.radians(36)))]))
    f = lambda s: f'$N = {s}$'
    o.update(four('c', f('\\frac{V}{A \\cdot d}'), [f('\\frac{A \\cdot d}{V}'), f('V \\cdot A \\cdot d'), f('\\frac{V \\cdot d}{A}'), f('\\frac{V}{A} + d')]))
    E = sum(n * p for n, p in enumerate(ps)) + 4 * p4
    ee = lambda pp, e: f'$P(4) = {dm(pp)}$; $E = {dm(round(e, 2))}$'
    o.update(four('d', ee(p4, E), [ee(p4, E - 4 * p4), ee(p4, sum(ps) / 4 + p4), ee(round(sum(ps), 2), E), ee(p4, (0 + 1 + 2 + 3 + 4) / 5)]))
    V.append(o)
T.write(V)
