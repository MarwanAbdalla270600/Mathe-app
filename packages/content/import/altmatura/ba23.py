"""Altmatura BHS – Teil A 2019-PT1, Teilaufgaben ohne SRDP-Gegenstück: Vitamin C (a, c), Glücksspiel (a1, b, c), Bahnverkehr in Österreich (a, b)."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, r0, r1, r2, r3, r4

seed(42323)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def fr(q):
    q = Fr(q)
    return str(q.numerator) if q.denominator == 1 else f'\\frac{{{q.numerator}}}{{{q.denominator}}}'


# ---------------------------------------------------------------- Vitamin C (a, c)
T = Alt('bhs-2019-PT1-A-vitamin c', 'vitamin-c-apfel-exponentielle-abnahme-maximale-konzentration', 'Vitamin C: exponentielle Abnahme im Apfel und maximale Konzentration im Blut',
        ['teil a', 'exponentialfunktion', 'prozent', 'extremwert', 'einheiten'], grade=11, diff=2)
T.context = 'Der Vitamin-C-Gehalt von Lebensmitteln und im Blut wird mit Exponentialfunktionen beschrieben.'
T.mc('a1', 'A3 3.5', 'Der Vitamin-C-Gehalt eines Apfels nimmt alle [[o.w]] Wochen um [[o.p]] % ab (bezogen auf den Wert zu Beginn dieser [[o.w]] Wochen). Bei der Ernte enthält der Apfel [[o.c0]] mg. Wie lautet die Funktion ($t$ in Wochen ab der Ernte), und wie viel Vitamin C enthält der Apfel nach [[o.t]] Wochen?',
     '$f(t) = c_0 \\cdot q^{\\frac{t}{[[o.w]]}}$ mit $q = 1 - [[o.pd]]$.', '[[o.a1A]]')
T.mc('c1', ['A4 4.4', 'A1 1.3'], 'Die Vitamin-C-Konzentration im Blut wird durch $c(t) = [[o.A]] \\cdot (e^{-[[o.k1]] t} - e^{-[[o.k2]] t}) + [[o.d]]$ beschrieben ($t$ in h, $c(t)$ in µg/ml). Wie groß ist die maximale Konzentration, und wie viel ist das in mg/L?',
     '$c\'(t) = 0$ lösen; 1 µg/ml = 1 mg/L.', '[[o.c1A]]')
V = []
for (w, p, c0, t), (A, k1, k2, d) in grid([(4, 20, 18, 36), (3, 15, 20, 24), (5, 25, 16, 30), (4, 10, 22, 40), (2, 8, 15, 20)], [(24, 0.0195, 1.3, 3), (20, 0.025, 1.1, 2), (30, 0.015, 1.5, 4), (18, 0.03, 0.9, 2.5), (26, 0.02, 1.2, 3.5)]):
    q = 1 - p / 100
    ct = c0 * q ** (t / w)
    tm = math.log(k2 / k1) / (k2 - k1)
    cm = A * (math.exp(-k1 * tm) - math.exp(-k2 * tm)) + d
    o = dict(w=w, p=p, pd=dm(p / 100), c0=c0, t=t, A=A, k1=dm(k1), k2=dm(k2), d=dm(d))
    fx = lambda base, ex: f'$f(t) = {c0} \\cdot {base}^{{{ex}}}$'
    cands = [(fx(dm(q), 't'), c0 * q ** t), (fx(dm(1 + p / 100), f't / {w}'), c0 * (1 + p / 100) ** (t / w)), (fx(dm(q), f'{w} / t'), c0 * q ** (w / t)),
             (f'$f(t) = {c0} - {dm(round(c0 * p / 100 / w, 3))} t$', c0 - c0 * p / 100 / w * t), (fx(dm(round(q ** w, 4)), 't'), c0 * q ** (w * t)), (f'$f(t) = {c0} \\cdot e^{{-{dm(p / 100)} t / {w}}}$', c0 * math.exp(-p / 100 * t / w)), (f'$f(t) = {c0} \\cdot e^{{-{dm(p / 100)} t}}$', c0 * math.exp(-p / 100 * t))]
    o.update(four('a1', f'{fx(dm(q), f"t / {w}")}; rund {de(round(ct, 2))} mg', [f'{e}; rund {de(round(v, 2))} mg' for e, v in cands if v >= 0.05]))
    o.update(four('c1', f'rund {de(round(cm, 2))} µg/ml $=$ {de(round(cm, 2))} mg/L', [f'rund {de(round(cm, 2))} µg/ml $=$ {de(round(cm / 1000, 5))} mg/L', f'rund {de(round(cm, 2))} µg/ml $=$ {et(cm * 1000, 0)} mg/L',
                                                                                  f'rund {de(round(A + d, 2))} µg/ml $=$ {de(round(A + d, 2))} mg/L', f'rund {de(round(cm - d, 2))} µg/ml $=$ {de(round(cm - d, 2))} mg/L']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Glücksspiel (a1, b, c)
T = Alt('bhs-2019-PT1-A-glücksspiel', 'gluecksspiel-gefaesse-ausdruck-binomial-gegenereignis', 'Glücksspiel: Wahrscheinlichkeitsausdruck, Binomialverteilung und Gegenereignis beim Ziehen mit Zurücklegen',
        ['teil a', 'wahrscheinlichkeit', 'binomialverteilung', 'gegenwahrscheinlichkeit'], grade=10, diff=1)
T.context = 'Bei einem Glücksspiel werden aus verschiedenen Gefäßen Kugeln zufällig gezogen, jeweils mit Zurücklegen.'
T.mc('a1', 'A5 5.4', 'Im ersten Gefäß befinden sich insgesamt $a$ Kugeln, [[o.r]] davon sind rot, die anderen weiß. Welcher Ausdruck gibt $P(\\text{„die gezogene Kugel ist weiß“})$ an?', 'Günstige durch mögliche Fälle.', '[[o.a1A]]')
T.mc('b1', 'A5 5.5', 'Im zweiten Gefäß befinden sich [[o.s]] schwarze und [[o.bl]] blaue Kugeln. Susi zieht [[o.n]]-mal mit Zurücklegen. Mit welcher Wahrscheinlichkeit zieht sie genau [[o.k]]-mal eine schwarze Kugel?', 'Binomialverteilung mit $p = \\frac{[[o.s]]}{[[o.s]] + [[o.bl]]}$.', '[[o.b1A]]')
T.mc('c1', 'A5 5.4', 'Im dritten Gefäß befinden sich [[o.N]] Kugeln, [[o.g]] davon grün, die anderen gelb. Moritz zieht [[o.m]]-mal mit Zurücklegen. Welche Wahrscheinlichkeit wird durch $1 - \\left([[o.q]]\\right)^{[[o.m]]}$ angegeben?',
     '$\\left([[o.q]]\\right)^{[[o.m]]}$ ist die Wahrscheinlichkeit, dass keine grüne Kugel gezogen wird.', '[[o.c1A]]')
V = []
for r, (s, bl, n, k), (N, g, m) in grid([7, 5, 3, 9, 4], [(6, 2, 5, 3), (4, 4, 6, 2), (5, 3, 4, 3), (3, 5, 5, 2), (7, 1, 6, 5)], [(12, 7, 3), (10, 3, 4), (15, 6, 3), (8, 5, 2), (20, 9, 5)]):
    p = s / (s + bl)
    pb = math.comb(n, k) * p ** k * (1 - p) ** (n - k)
    o = dict(r=r, s=s, bl=bl, n=n, k=k, N=N, g=g, m=m, q=fr(Fr(N - g, N)))
    o.update(four('a1', f'$\\frac{{a - {r}}}{{a}}$', [f'$\\frac{{{r}}}{{a}}$', f'$\\frac{{a}}{{a - {r}}}$', f'$\\frac{{a - {r}}}{{{r}}}$', f'$1 - \\frac{{a}}{{{r}}}$']))
    o.update(four('b1', f'$\\approx {r4(pb)}$', [f'$\\approx {r4(p ** k)}$', f'$\\approx {r4(p ** k * (1 - p) ** (n - k))}$', f'$\\approx {r4(math.comb(n, k) * (1 - p) ** k * p ** (n - k))}$', f'$\\approx {r4(1 - pb)}$']))
    o.update(four('c1', f'Mindestens 1 der {m} Kugeln ist grün.', [f'Alle {m} Kugeln sind grün.', f'Höchstens 1 der {m} Kugeln ist grün.', f'Keine der {m} Kugeln ist grün.', f'Genau 1 der {m} Kugeln ist grün.', f'Mindestens 1 der {m} Kugeln ist gelb.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bahnverkehr in Österreich (a, b)
T = Alt('bhs-2019-PT1-A-bahnverkehr in österreich', 'bahnverkehr-reisegeschwindigkeit-tunnel-hoehenunterschied', 'Bahnverkehr: Reisegeschwindigkeit nach Fahrzeitverkürzung und Höhenunterschied im Tunnel',
        ['teil a', 'geschwindigkeit', 'einheiten', 'steigung-prozent', 'trigonometrie'], grade=10, diff=1)
T.context = 'Durch neue Tunnel werden Bahnfahrten kürzer.'
T.mc('a1', 'A1 1.3', 'Eine Bahnfahrt dauert [[o.h]] h [[o.mi]] min bei einer mittleren Reisegeschwindigkeit von rund [[o.v]] km/h. Ein neuer Tunnel soll die Fahrtdauer um [[o.dm]] min verkürzen (Streckenlänge gleich). Wie groß ist dann die mittlere Reisegeschwindigkeit?',
     'Strecke = Geschwindigkeit · Zeit (in h); dann durch die neue Zeit dividieren.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Die Strecke im Tunnel ist [[o.L]] km lang und hat eine konstante Steigung von [[o.s]] %. Jemand rechnet: $\\alpha = \\arctan([[o.sd]])$, $\\Delta h = \\frac{[[o.Lm]]\\text{ m}}{\\sin(\\alpha)}$. Wie lautet die richtige Rechnung?',
     'Die Fahrtstrecke ist die Hypotenuse, $\\Delta h$ die Gegenkathete.', '[[o.b1A]]')
V = []
for (h, mi, v, dmi), (L, s) in grid([(2, 35, 81.83, 50), (3, 10, 76.5, 45), (1, 50, 88.2, 30), (2, 20, 92.4, 40), (4, 5, 71.3, 60)], [(27.3, 0.84), (32.9, 1.2), (15.4, 2.1), (22.0, 0.9), (57.0, 0.65)]):
    T0 = h + mi / 60
    d = v * T0
    T1 = T0 - dmi / 60
    v1 = d / T1
    al = math.atan(s / 100)
    dh = L * 1000 * math.sin(al)
    o = dict(h=h, mi=mi, v=de(v), dm=dmi, L=de(L), s=de(s), sd=dm(s / 100), Lm=eu(L * 1000, 0))
    o.update(four('a1', f'rund {de(round(v1, 2))} km/h', [f'rund {de(round(d / (h + mi / 100 - dmi / 60), 2))} km/h', f'rund {de(round(v * T0 / (T0 - dmi / 100), 2))} km/h', f'rund {de(round(v + dmi, 2))} km/h', f'rund {de(round(v * T0 / T1 * T0 / T1, 2))} km/h']))
    o.update(four('b1', f'$\\Delta h = {eu(L * 1000, 0)} \\cdot \\sin(\\alpha) \\approx {r1(dh)}$ m', [f'$\\Delta h = {eu(L * 1000, 0)} \\cdot \\cos(\\alpha) \\approx {eu(L * 1000 * math.cos(al), 1)}$ m', f'$\\Delta h = \\frac{{{eu(L * 1000, 0)}}}{{\\tan(\\alpha)}} \\approx {eu(L * 1000 / math.tan(al), 0)}$ m',
                                                                                         f'$\\Delta h = {eu(L * 1000, 0)} \\cdot {dm(s)} \\approx {eu(L * 1000 * s, 0)}$ m', f'$\\Delta h = \\frac{{{eu(L * 1000, 0)}}}{{\\cos(\\alpha)}} \\approx {eu(L * 1000 / math.cos(al), 1)}$ m']))
    V.append(o)
T.write(V)
