"""Altmatura BHS – Teil A 2021-PT1, Teilaufgaben ohne SRDP-Gegenstück: Zirkus (b, c), Bäume (b), Sonnenlicht und Vitamin D (b1),
Steig- bzw. Sinkflug von Flugzeugen (a)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, Phi, r0, r1, r2, r3, r4

seed(42626)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Zirkus (b, c)
T = Alt('bhs-2021-PT1-A-zirkus', 'zirkus-ermaessigung-term-dauer-normalverteilung', 'Zirkus: Term für den Eintritt mit Ermäßigung und Normalverteilung der Vorstellungsdauer',
        ['teil a', 'termstruktur', 'prozent', 'normalverteilung', 'verteilungsfunktion'], grade=11, diff=2)
T.context = 'Rund um Zirkusvorstellungen werden Preise und Zeiten betrachtet.'
T.mc('b1', 'A2 2.6', 'Eine Gruppe von $n$ Personen bestellt Karten zu $p$ Euro pro Person. Bis zur Vorstellung erhöht sich die Gruppe um $k$ Personen; der Veranstalter gewährt allen [[o.e]] % Ermäßigung. Welcher Ausdruck gibt den insgesamt bezahlten Eintritt an?',
     'Personenanzahl mal ermäßigter Preis.', '[[o.b1A]]')
T.mc('c1', 'A5 5.6', 'Die Dauer der Vorstellungen ist normalverteilt mit $\\mu = [[o.mu]]$ min und $\\sigma = [[o.sg]]$ min. Mit welcher Wahrscheinlichkeit dauert eine Vorstellung mindestens [[o.a]] min?', '$P(X \\geq a) = 1 - \\Phi(\\frac{a - \\mu}{\\sigma})$.', '[[o.c1A]]')
T.mc('c2', 'A5 5.6', 'Welche Darstellung entspricht NICHT der Wahrscheinlichkeit, dass eine Vorstellung höchstens [[o.b]] min dauert ($f$ … Dichtefunktion, $F$ … Verteilungsfunktion)?', '$P(X \\leq b) = F(b) = \\int_{-\\infty}^{b} f(x)\\,\\mathrm{d}x$.', '[[o.c2A]]')
V = []
for e, (mu, sg, a, b) in grid([5, 10, 15, 8, 12, 20], [(120, 5, 118, 125), (110, 6, 105, 116), (95, 4, 100, 99), (130, 8, 125, 138), (105, 3, 103, 108)]):
    q = dm(round(1 - e / 100, 2))
    o = dict(e=e, mu=mu, sg=sg, a=a, b=b)
    o.update(four('b1', f'$(n + k) \\cdot p \\cdot {q}$', [f'$(n + k) \\cdot p$', f'${q} \\cdot (n + k \\cdot p)$', f'${dm(e / 100)} \\cdot (n + k) \\cdot p$', f'$(n \\cdot k + p) \\cdot {q}$', f'$n \\cdot p \\cdot {q} + k \\cdot p$']))
    pa = 1 - Phi((a - mu) / sg)
    o.update(four('c1', f'$\\approx {r4(pa)}$', [f'$\\approx {r4(1 - pa)}$', f'$\\approx {r4(1 - Phi((a - mu) / sg ** 2))}$', f'$\\approx {r4(Phi((a - mu) / sg) - 0.5)}$' if a > mu else f'$\\approx {r4(0.5 - Phi((a - mu) / sg))}$', f'$\\approx {r4(pa / 2)}$']))
    ok = f'$1 - F({b})$'
    o.update(four('c2', ok, [f'$F({b})$', f'$\\int_{{-\\infty}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$', f'$1 - \\int_{{{b}}}^{{\\infty}} f(x)\\,\\mathrm{{d}}x$', f'$0{{,}}5 + \\int_{{{mu}}}^{{{b}}} f(x)\\,\\mathrm{{d}}x$' if b > mu else f'$0{{,}}5 - \\int_{{{b}}}^{{{mu}}} f(x)\\,\\mathrm{{d}}x$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bäume (b)
T = Alt('bhs-2021-PT1-A-bäume', 'baeume-sauerstoffproduktion-anzahl-baeume-formel', 'Bäume: Sauerstoffproduktion eines Laubbaums und Anzahl benötigter Bäume',
        ['teil a', 'einheiten', 'formel-aufstellen', 'proportionalitaet'], grade=9, diff=1)
T.context = 'Modellannahmen: An einem Sommertag scheint die Sonne [[o.h]] Stunden lang. Ein Blatt produziert bei Sonnenschein pro Stunde [[o.mg]] mg Sauerstoff. Ein Laubbaum hat [[o.B]] Blätter.'
T.mc('b1', 'A1 1.3', 'Wie viel Sauerstoff (in kg) produziert ein solcher Laubbaum an diesem Tag?', '1 kg = $10^6$ mg.', '[[o.b1A]]')
T.mc('b2', 'A2 2.6', 'Eine Person benötigt [[o.bed]] kg Sauerstoff pro Tag. Welche Formel gibt die Anzahl $n$ der Bäume an, die den Tagesbedarf von $x$ Personen decken?', 'Gesamtbedarf durch die Produktion eines Baums dividieren.', '[[o.b2A]]')
V = []
for h, mg, B, bed in grid([14.5, 12, 15, 13.5, 11], [2.14, 1.8, 2.5, 2.0], [30000, 25000, 40000, 20000], [0.816, 0.75, 0.9]):
    kg = h * mg * B / 1e6
    kgs = dm(round(kg, 4))
    o = dict(h=de(h), mg=de(mg), B=et(B, 0), bed=de(bed))
    o.update(four('b1', f'rund {de(round(kg, 3))} kg', [f'rund {de(round(kg * 1000, 1))} kg', f'rund {de(round(kg / 1000, 6))} kg', f'rund {de(round(mg * B / 1e6, 4))} kg', f'rund {de(round(kg * 24 / h, 3))} kg']))
    o.update(four('b2', f'$n = \\frac{{{dm(bed)} \\cdot x}}{{{kgs}}}$', [f'$n = \\frac{{{kgs} \\cdot x}}{{{dm(bed)}}}$', f'$n = \\frac{{{dm(bed)}}}{{{kgs} \\cdot x}}$', f'$n = {dm(bed)} \\cdot {kgs} \\cdot x$', f'$n = \\frac{{x}}{{{dm(bed)} \\cdot {kgs}}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sonnenlicht und Vitamin D (b1)
T = Alt('bhs-2021-PT1-A-sonnenlicht und vitamin d', 'vitamin-d-mindestkonzentration-herbstbeginn', 'Sonnenlicht und Vitamin D: notwendige Anfangskonzentration bei exponentiellem Abbau',
        ['teil a', 'exponentialfunktion', 'exponentialgleichung', 'halbwertszeit'], grade=11, diff=1)
T.context = 'Die Vitamin-D-Konzentration im Blut sinkt ab Herbstbeginn gemäß $N(t) = N_0 \\cdot e^{-[[o.k]] \\cdot t}$ ($t$ in Tagen, $N(t)$ in ng/ml). Ausreichend versorgt ist man bei mindestens [[o.g]] ng/ml.'
T.mc('b1', 'A3 3.5', 'Wie hoch muss die Konzentration zu Herbstbeginn mindestens sein, damit man nach [[o.t]] Tagen noch ausreichend versorgt ist?', '$N_0 \\cdot e^{-[[o.k]] \\cdot [[o.t]]} = [[o.g]]$ nach $N_0$ lösen.', '[[o.b1A]]')
T.mc('b2', 'A3 3.5', 'Wie groß ist die Halbwertszeit des Abbaus in diesem Modell?', '$e^{-[[o.k]] \\cdot \\tau} = 0{,}5$.', '[[o.b2A]]')
V = []
for k, g, t in grid([0.0173, 0.015, 0.02, 0.0125, 0.0231, 0.0099], [30, 25, 20, 35], [60, 45, 90, 30]):
    N0 = g / math.exp(-k * t)
    tau = math.log(2) / k
    o = dict(k=dm(k), g=g, t=t)
    o.update(four('b1', f'mindestens rund {de(round(N0, 1))} ng/ml', [f'mindestens rund {de(round(g * math.exp(-k * t), 1))} ng/ml', f'mindestens rund {de(round(g * (1 + k * t), 1))} ng/ml', f'mindestens rund {de(round(g + k * t, 2))} ng/ml', f'mindestens rund {de(round(g * math.exp(k * t) * 2, 1))} ng/ml']))
    o.update(four('b2', f'rund {de(round(tau, 1))} Tage', [f'rund {de(round(1 / k, 1))} Tage', f'rund {de(round(0.5 / k, 1))} Tage', f'rund {de(round(math.log(2) * k * 1000, 1))} Tage', f'rund {de(round(2 * tau, 1))} Tage']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Steig- bzw. Sinkflug von Flugzeugen (a)
T = Alt('bhs-2021-PT1-A-steig bzw sinkflug von flugzeugen', 'sinkflug-lineare-flughoehe-vergleich', 'Steig- bzw. Sinkflug: lineare Flughöhe im Sinkflug und Vergleich zweier Flugzeuge',
        ['teil a', 'lineare-funktion', 'steigung', 'modellieren'], grade=9, diff=1)
T.context = 'Ein Flugzeug beginnt zur Zeit $t = 0$ in [[o.H]] m Höhe mit dem Sinkflug; die Flughöhe nimmt um [[o.v]] m/min ab ($t$ in min).'
T.mc('a1', 'A3 3.2', 'Wie lautet die Flughöhe $h_1(t)$ in m?', 'Startwert und konstante Abnahme pro Minute.', '[[o.a1A]]')
T.mc('a2', 'A3 3.2', 'Ein zweites Flugzeug sinkt linear von [[o.H2]] m zur Zeit $t = 0$ auf [[o.H3]] m zur Zeit $t = [[o.T]]$ min. Sinkt es schneller als das erste?', 'Sinkgeschwindigkeit = Höhenänderung : Zeit.', '[[o.a2A]]')
V = []
for (H, v), (H2, H3, Tt) in grid([(12000, 90), (11000, 80), (10500, 120), (9800, 75), (12500, 100)], [(10000, 7000, 30), (9000, 6600, 25), (11000, 8800, 20), (8500, 5500, 40), (10500, 8100, 24)]):
    v2 = (H2 - H3) / Tt
    if abs(v2 - v) < 0.5:
        continue
    Hm = eu(H, 0)
    o = dict(H=et(H, 0), v=v, H2=et(H2, 0), H3=et(H3, 0), T=Tt)
    o.update(four('a1', f'$h_1(t) = {Hm} - {v} \\cdot t$', [f'$h_1(t) = {Hm} + {v} \\cdot t$', f'$h_1(t) = {v} - {Hm} \\cdot t$', f'$h_1(t) = {Hm} \\cdot {dm(round(1 - v / H, 5))}^t$', f'$h_1(t) = {Hm} - {dm(round(v / 60, 2))} \\cdot t$']))
    tx = lambda s, a: f'{s}: Es sinkt mit rund {de(round(a, 1))} m/min.'
    o.update(four('a2', tx('Ja' if v2 > v else 'Nein', v2), [tx('Nein' if v2 > v else 'Ja', v2), tx('Ja' if H3 / Tt > v else 'Nein', H3 / Tt), tx('Ja' if H2 / Tt > v else 'Nein', H2 / Tt), tx('Ja' if (H2 - H3) / Tt / 60 > v else 'Nein', (H2 - H3) / Tt / 60)]))
    V.append(o)
T.write(V)
