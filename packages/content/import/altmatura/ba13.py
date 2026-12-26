"""Altmatura BHS – Teil A ohne SRDP-Gegenstück: Psi-Tests (2020-PT1), Marmelade, Wasser (2024-PT3), Bremsen, Spielfiguren (2026-PT2).
Diagramm- und Zeichenteile werden durch Zahlenangaben ersetzt oder weggelassen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, zq, Phi, r0, r1, r2, r3, r4

seed(41313)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bcdf(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


# ---------------------------------------------------------------- Psi-Tests (2020-PT1)
T = Alt('bhs-2020-PT1-A-psi tests', 'psi-tests-binomial-erwartungswert-summenterme', 'Psi-Tests: Erwartungswert, Wahrscheinlichkeiten und Summenterme der Binomialverteilung',
        ['teil a', 'binomialverteilung', 'erwartungswert', 'summenzeichen'], grade=11, diff=2)
T.context = 'Eine Organisation prüft behauptete paranormale Fähigkeiten mit Tests. Es wird angenommen, dass die Versuchspersonen keine solchen Fähigkeiten haben und nur raten.'
T.mc('a1', 'A5 5.5', 'Eine Person soll angeben, unter welcher von [[o.b]] Schachteln ein Glas Wasser versteckt ist. Der Versuch wird [[o.n]]-mal durchgeführt (Trefferwahrscheinlichkeit jeweils $\\frac{1}{[[o.b]]}$). Die Testphase ist bestanden bei mindestens [[o.k]] Treffern. Wie groß sind der Erwartungswert der Trefferanzahl und die Wahrscheinlichkeit, die Testphase zu bestehen?',
     '$E(X) = n \\cdot p$; $P(X \\geq [[o.k]]) = 1 - P(X \\leq [[o.km]])$.', '[[o.a1A]]')
T.mc('a2', 'A5 5.5', 'Ist es (Situation wie oben) wahrscheinlicher, mindestens 1 Treffer zu erzielen als gar keinen?',
     '$P(X = 0) = (1 - p)^n$ und $P(X \\geq 1) = 1 - P(X = 0)$ vergleichen.', '[[o.a2A]]')
T.mc('b1', 'A5 5.5', 'Bei einem anderen Test (Strom im Kabel ja/nein) wird [[o.N]]-mal geraten, Trefferwahrscheinlichkeit 0,5. Welcher Term gibt die Wahrscheinlichkeit des Ereignisses „[[o.ev]]“ an?',
     'Summengrenzen aus „mindestens“ bzw. „höchstens“ ablesen.', '[[o.b1A]]')
V = []
for (b, n, k), (N, M, ev) in grid([(10, 13, 7), (8, 12, 6), (6, 10, 5), (5, 15, 8), (12, 14, 6)], [(50, 40, 'min'), (50, 20, 'max'), (40, 30, 'min'), (40, 15, 'max'), (60, 45, 'min'), (60, 25, 'max')]):
    p = 1 / b
    E = n * p
    Pk = 1 - bcdf(n, p, k - 1)
    p0 = (1 - p) ** n
    S = lambda lo, hi: f'$\\sum_{{k = {lo}}}^{{{hi}}} \\binom{{{N}}}{{k}} \\cdot 0{{,}}5^k \\cdot 0{{,}}5^{{{N} - k}}$'
    txt = f'Die Person erzielt mindestens {M} Treffer.' if ev == 'min' else f'Die Person erzielt höchstens {M} Treffer.'
    ok = S(M, N) if ev == 'min' else S(0, M)
    wr = [S(0, M), S(M, N), S(M + 1, N), S(0, M - 1), f'$1 - {S(0, M)[1:]}']
    o = dict(b=b, n=n, k=k, km=k - 1, N=N, ev=txt)
    o.update(four('a1', f'$E(X) \\approx {r2(E)}$; $P \\approx {r4(Pk)}$', [f'$E(X) \\approx {r2(E)}$; $P \\approx {r4(1 - bcdf(n, p, k))}$', f'$E(X) \\approx {r2(n / 2)}$; $P \\approx {r4(Pk)}$', f'$E(X) \\approx {r2(E)}$; $P \\approx {r4(bcdf(n, p, k - 1))}$', f'$E(X) \\approx {r2(b * n / 100)}$; $P \\approx {r4(Pk)}$' if abs(b * n / 100 - E) > 0.005 else f'$E(X) \\approx {r2(E + 1)}$; $P \\approx {r4(Pk)}$']))
    yes = p0 < 0.5
    ja, nein = ('Ja', 'Nein') if yes else ('Nein', 'Ja')
    o.update(four('a2', f'{ja}: $P(X = 0) \\approx {r4(p0)}$ und $P(X \\geq 1) \\approx {r4(1 - p0)}$.',
                  [f'{nein}: $P(X = 0) \\approx {r4(p0)}$ und $P(X \\geq 1) \\approx {r4(1 - p0)}$.', f'Nein: $P(X = 0) \\approx {r4(1 - p)}$ und $P(X \\geq 1) \\approx {r4(p)}$.',
                   'Nein: Beide Ereignisse sind gleich wahrscheinlich.', 'Das lässt sich ohne Kenntnis der Fähigkeiten nicht entscheiden.']))
    o.update(four('b1', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Marmelade (2024-PT3)
T = Alt('bhs-2024-PT3-A-marmelade', 'marmelade-median-fehlende-haeufigkeit-normalverteilung', 'Marmelade: fehlende Häufigkeit aus dem Median und Normalverteilung der Füllmenge',
        ['teil a', 'median', 'haeufigkeiten', 'normalverteilung', 'intervall'], grade=12, diff=2)
T.context = 'Bei der Abfüllung von Marmelade in Gläser werden Qualitätsprüfungen durchgeführt.'
T.mc('a1', 'A5 5.2', 'Füllmengen von Gläsern: [[o.tab]]. Die Anzahl der Gläser mit [[o.xm]] g wurde nicht eingetragen. Wie viele Gläser mit [[o.xm]] g muss es geben, damit der Median [[o.med]] g beträgt?',
     'Bei gerader Gesamtanzahl ist der Median das Mittel der beiden mittleren Werte.', '[[o.a1A]]')
T.mc('c1', 'A5 5.6', 'Die Füllmenge von Gläsern mit [[o.sorte]] ist normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.sg]]$ g; die Nennfüllmenge beträgt [[o.nf]] g. Mit welcher Wahrscheinlichkeit enthält ein Glas höchstens die Nennfüllmenge, und in welchem um $\\mu$ symmetrischen Intervall liegt die Füllmenge mit [[o.P]] % Wahrscheinlichkeit?',
     '$P(X \\leq [[o.nf]]) = \\Phi(\\frac{[[o.nf]] - \\mu}{\\sigma})$; Intervall $\\mu \\pm z \\sigma$ mit $\\Phi(z) = \\frac{1 + P}{2}$.', '[[o.c1A]]')
V = []
cases = []
for xs in [(248, 249, 250, 251, 252), (198, 199, 200, 201, 202), (498, 499, 500, 501, 502), (348, 349, 350, 351, 352)]:
    for hs in [(2, 1, 3, 4), (1, 2, 3, 3), (3, 1, 2, 5), (2, 2, 1, 4), (1, 3, 2, 4), (2, 3, 2, 2)]:
        # gesucht: Anzahl h5 der Gläser mit xs[4], sodass der Median = xs[2] + 0.5 (Mittel aus xs[2] und xs[3])
        for h5 in range(0, 15):
            vals = [x for x, h in zip(xs, list(hs) + [h5]) for _ in range(h)]
            n = len(vals)
            if n % 2 == 0 and (vals[n // 2 - 1] + vals[n // 2]) / 2 == xs[2] + 0.5:
                cases.append((xs, hs, h5))
                break
for (xs, hs, h5), (sorte, mu, sg, nf, P) in grid(cases, [('Marillenmarmelade', 251, 0.6, 250, 90), ('Erdbeermarmelade', 252, 0.8, 250, 95), ('Kirschmarmelade', 201, 0.5, 200, 80), ('Himbeermarmelade', 451, 1.2, 450, 90)]):
    z = zq((1 + P / 100) / 2)
    pz = Phi((nf - mu) / sg)
    tab = '; '.join(f'{x} g: {h} Gläser' if h != 1 else f'{x} g: 1 Glas' for x, h in zip(xs[:4], hs)) + f'; {xs[4]} g: ?'
    o = dict(tab=tab, xm=xs[4], med=de(xs[2] + 0.5), sorte=sorte, mu=mu, sg=dm(sg), nf=nf, P=P)
    o.update(four('a1', f'{h5} Gläser' if h5 != 1 else '1 Glas', [f'{h5 + 1} Gläser', f'{h5 - 1} Gläser' if h5 > 2 else f'{h5 + 3} Gläser', f'{h5 + 2} Gläser', f'{sum(hs)} Gläser' if sum(hs) not in (h5, h5 + 1, h5 + 2) else f'{h5 + 4} Gläser']))
    o.update(four('c1', f'$P \\approx {r4(pz)}$; $[{r2(mu - z * sg)}; {r2(mu + z * sg)}]$', [f'$P \\approx {r4(1 - pz)}$; $[{r2(mu - z * sg)}; {r2(mu + z * sg)}]$', f'$P \\approx {r4(pz)}$; $[{r2(mu - zq(P / 100) * sg)}; {r2(mu + zq(P / 100) * sg)}]$',
                                                                                      f'$P \\approx {r4(pz)}$; $[{r2(nf - z * sg)}; {r2(nf + z * sg)}]$', f'$P \\approx {r4(Phi((nf - mu) / sg / 2))}$; $[{r2(mu - z * sg)}; {r2(mu + z * sg)}]$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wasser (2024-PT3)
T = Alt('bhs-2024-PT3-A-wasser', 'wasser-verbrauch-einheiten-siedetemperatur-integral', 'Wasser: Verbrauch in m³, Siedetemperatur und Wassermenge als Integral',
        ['teil a', 'einheiten', 'lineare-funktion', 'interpretation', 'integral'], grade=11, diff=1)
T.context = 'Wasser im Alltag und in der Technik.'
T.mc('a1', 'A1 1.3', 'Jede Person verbraucht durchschnittlich [[o.L]] L Wasser pro Tag. Wie groß ist der Wasserverbrauch von [[o.p]] Personen in einem Jahr (365 Tage) in m³?',
     '1 m³ = 1000 L.', '[[o.a1A]]')
T.mc('b1', ['A3 3.2', 'A2 2.4'], 'Die Siedetemperatur von Wasser in der Höhe $h$ (in m) wird durch $s(h) = 100 - [[o.k]] \\cdot h$ beschrieben ($s$ in °C). Was bedeutet die Zahl $-[[o.k]]$, und in welcher Höhe beträgt die Siedetemperatur [[o.T]] °C?',
     'Steigung = Änderung von $s$ pro Meter Höhe; Gleichung $s(h) = [[o.T]]$ lösen.', '[[o.b1A]]')
T.mc('c1', 'A4 4.5', 'Die Durchflussrate in einem Kraftwerksrohr wird durch $f(t)$ beschrieben ($t$ in s, $f(t)$ in m³/s). Welche Formel gibt die gesamte Wassermenge $V$ in m³ an, die im Zeitintervall $[0; [[o.t]]]$ durch das Rohr fließt?',
     'Integral der Rate über die Zeit = Gesamtmenge.', '[[o.c1A]]')
V = []
for (L, p), (k, T_), t in grid([(130, 4), (125, 3), (140, 2), (135, 5), (120, 6)], [(0.003354, 90), (0.0033, 92), (0.0034, 95), (0.00335, 88), (0.00336, 93)], [60, 30, 120, 90]):
    m3 = L * p * 365 / 1000
    h = (100 - T_) / k
    o = dict(L=L, p=p, k=dm(k), T=T_, t=t)
    o.update(four('a1', f'rund {de(round(m3, 1))} m³', [f'rund {et(round(m3 * 1000), 0)} m³', f'rund {de(round(m3 / 365, 2))} m³', f'rund {de(round(L * 365 / 1000, 1))} m³', f'rund {de(round(m3 / 1000, 3))} m³']))
    o.update(four('b1', f'Pro Meter Höhe sinkt die Siedetemperatur um {de(k)} °C; in rund {et(round(h), 0)} m Höhe.', [f'Pro Meter Höhe sinkt die Siedetemperatur um {de(k)} °C; in rund {et(round((100 + T_) / k), 0)} m Höhe.',
                                                                                                        f'Pro °C sinkt die Höhe um {de(k)} m; in rund {et(round(h), 0)} m Höhe.', f'Pro Meter Höhe sinkt die Siedetemperatur um {de(k)} %; in rund {et(round(h), 0)} m Höhe.',
                                                                                                        f'Pro Meter Höhe sinkt die Siedetemperatur um {de(k)} °C; in rund {et(round(T_ / k), 0)} m Höhe.']))
    o.update(four('c1', f'$V = \\int_0^{{{t}}} f(t)\\,\\mathrm{{d}}t$', [f'$V = f({t}) - f(0)$', f'$V = f({t}) \\cdot {t}$', f'$V = \\int_0^{{{t}}} f\'(t)\\,\\mathrm{{d}}t$', f'$V = \\frac{{1}}{{{t}}} \\int_0^{{{t}}} f(t)\\,\\mathrm{{d}}t$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bremsen (2026-PT2)
T = Alt('bhs-2026-PT2-A-bremsen', 'bremsen-konstante-verzoegerung-normalverteilung-quantile', 'Bremsen: Bremsvorgang mit konstanter Verzögerung und Lebensdauer von Bremsbelägen',
        ['teil a', 'bewegung', 'lineare-funktion', 'normalverteilung', 'quantile'], grade=12, diff=2)
T.context = 'Bremsvorgänge von Autos und die Lebensdauer von Bremsbelägen werden mathematisch modelliert.'
T.mc('a1', ['A3 3.2', 'A4 4.5'], 'Ein Auto fährt zum Zeitpunkt $t = [[o.t0]]$ s mit [[o.v0]] m/s und bremst dann mit der konstanten Beschleunigung $-[[o.a]]$ m/s² bis zum Stillstand. Wann steht es still, und wie lang ist der Bremsweg?',
     '$v(t) = v_0 - a \\cdot (t - t_0)$; Bremsweg = Fläche unter dem Geschwindigkeit-Zeit-Graphen (Dreieck).', '[[o.a1A]]')
T.mc('b1', 'A5 5.6', 'Die Lebensdauer von Bremsbelägen ist normalverteilt. [[o.q]] % haben eine Lebensdauer von weniger als [[o.lo]] km, [[o.q]] % eine von mehr als [[o.hi]] km. Wie groß sind $\\mu$ und $\\sigma$?',
     'Symmetrie liefert $\\mu$; $\\sigma$ aus $\\mu + z \\cdot \\sigma = [[o.hi]]$ mit $\\Phi(z) = 1 - \\frac{[[o.q]]}{100}$.', '[[o.b1A]]')
T.mc('b2', 'A5 5.6', 'Die Lebensdauer von Bremsbelägen eines anderen Typs ist normalverteilt mit $\\mu = [[o.mu]]$ km und $\\sigma = [[o.sg]]$ km. Wie groß ist die Wahrscheinlichkeit, dass ein Bremsbelag höchstens [[o.g]] km hält?',
     '$P(Y \\leq g) = \\Phi(\\frac{g - \\mu}{\\sigma})$.', '[[o.b2A]]')
V = []
for (t0, v0, a), (q, lo, hi), (mu, sg, g) in grid([(30, 25, 5), (20, 20, 4), (15, 30, 6), (40, 18, 3), (25, 24, 8)], [(10, 35000, 47000), (5, 30000, 50000), (15, 40000, 52000), (20, 38000, 46000), (10, 28000, 44000)],
                                                  [(50000, 4000, 43000), (45000, 3000, 40000), (60000, 5000, 52000), (55000, 6000, 48000), (42000, 3500, 37000)]):
    ts = t0 + v0 / a
    sw = v0 * v0 / (2 * a)
    m_ = (lo + hi) / 2
    z = zq(1 - q / 100)
    s_ = (hi - m_) / z
    pg = Phi((g - mu) / sg)
    o = dict(t0=t0, v0=v0, a=a, q=q, lo=et(lo, 0), hi=et(hi, 0), mu=eu(mu, 0), sg=eu(sg, 0), g=et(g, 0))
    o.update(four('a1', f'bei $t = {dm(round(ts, 2))}$ s; Bremsweg {de(round(sw, 1))} m', [f'bei $t = {dm(round(ts, 2))}$ s; Bremsweg {de(round(v0 * v0 / a, 1))} m', f'bei $t = {dm(round(v0 / a, 2))}$ s; Bremsweg {de(round(sw, 1))} m',
                                                                                          f'bei $t = {dm(round(t0 + a, 2))}$ s; Bremsweg {de(round(v0 * a / 2, 1))} m' if abs(t0 + a - ts) > 0.01 else f'bei $t = {dm(round(ts + 1, 2))}$ s; Bremsweg {de(round(v0 * a / 2, 1))} m', f'bei $t = {dm(round(ts, 2))}$ s; Bremsweg {de(round(v0 * ts, 1))} m']))
    o.update(four('b1', f'$\\mu = {eu(m_, 0)}$ km, $\\sigma \\approx {eu(round(s_), 0)}$ km', [f'$\\mu = {eu(m_, 0)}$ km, $\\sigma \\approx {eu(round((hi - m_) / zq(1 - q / 200)), 0)}$ km', f'$\\mu = {eu(m_, 0)}$ km, $\\sigma = {eu((hi - lo) / 2, 0)}$ km',
                                                                                         f'$\\mu = {eu(m_, 0)}$ km, $\\sigma \\approx {eu(round((hi - m_) * z), 0)}$ km', f'$\\mu = {eu(hi - lo, 0)}$ km, $\\sigma \\approx {eu(round(s_), 0)}$ km']))
    o.update(four('b2', f'$\\approx {r4(pg)}$', [f'$\\approx {r4(1 - pg)}$', f'$\\approx {r4(Phi((g - mu) / sg / 2))}$', f'$\\approx {r4(Phi((mu - g) / sg) - 0.5)}$', f'$\\approx {r4((g - mu) / sg + 1)}$' if 0 < (g - mu) / sg + 1 < 1 else f'$\\approx {r4(pg / 2)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Spielfiguren (2026-PT2)
T = Alt('bhs-2026-PT2-A-spielfiguren', 'spielfiguren-gleichungssystem-aufstellen-loesen', 'Spielfiguren: Gleichungssystem aus einem Spielstand',
        ['teil a', 'gleichungssystem', 'modellieren'], grade=9, diff=1)
T.context = 'Spielfiguren eines Quizspiels können mit bis zu 6 färbigen Steinen befüllt werden.'
T.mc('b1', 'A2 2.8', 'Spielstand: [[o.n2]] hat [[o.rel1]] wie [[o.n1]]. [[o.n3]] hat [[o.rel2]] als [[o.n1]]. Zusammen haben sie [[o.S]] Steine ($[[o.v1]]$, $[[o.v2]]$, $[[o.v3]]$ … Anzahl der Steine). Welches Gleichungssystem beschreibt den Spielstand?',
     'Jede Aussage in eine Gleichung übersetzen; „doppelt so viele wie“ bedeutet Multiplikation mit 2.', '[[o.b1A]]')
T.mc('b2', 'A2 2.8', 'Wie viele Steine hat [[o.n1]] (Spielstand wie oben)?',
     'Die beiden ersten Gleichungen in die dritte einsetzen.', '[[o.b2A]]')
V = []
for (n1, n2, n3), (f, ftxt), (d, dtxt, sgn), A in grid([('Anna', 'Paula', 'Lilli'), ('Ben', 'Lukas', 'Tom'), ('Eva', 'Mia', 'Sara'), ('Jan', 'Noah', 'Emil')], [(2, 'doppelt so viele Steine'), (3, 'dreimal so viele Steine')],
                                                   [(1, 'um 1 Stein mehr', 1), (2, 'um 2 Steine mehr', 1), (1, 'um 1 Stein weniger', -1)], [1, 2]):
    v1, v2, v3 = n1[0], n2[0], n3[0]
    if len({v1, v2, v3}) < 3:
        continue
    P_ = f * A
    L_ = A + sgn * d
    if P_ > 6 or L_ < 0 or L_ > 6:
        continue
    S = A + P_ + L_
    eq = lambda a, b, c: f'I: ${a}$; II: ${b}$; III: ${c}$'
    ok = eq(f'{v2} = {f} \\cdot {v1}', f'{v3} = {v1} {"+" if sgn > 0 else "-"} {d}', f'{v1} + {v2} + {v3} = {S}')
    wr = [eq(f'{v1} = {f} \\cdot {v2}', f'{v3} = {v1} {"+" if sgn > 0 else "-"} {d}', f'{v1} + {v2} + {v3} = {S}'), eq(f'{v2} = {f} \\cdot {v1}', f'{v1} = {v3} {"+" if sgn > 0 else "-"} {d}', f'{v1} + {v2} + {v3} = {S}'),
          eq(f'{v2} = {v1} + {f}', f'{v3} = {v1} {"+" if sgn > 0 else "-"} {d}', f'{v1} + {v2} + {v3} = {S}'), eq(f'{v2} = {f} \\cdot {v1}', f'{v3} = {v1} {"+" if sgn > 0 else "-"} {d}', f'{v1} \\cdot {v2} \\cdot {v3} = {S}')]
    o = dict(n1=n1, n2=n2, n3=n3, rel1=ftxt, rel2=dtxt, S=S, v1=v1, v2=v2, v3=v3)
    o.update(four('b1', ok, wr))
    o.update(four('b2', f'{A} Stein' + ('' if A == 1 else 'e'), [f'{P_} Steine' if P_ != A else f'{A + 1} Steine', f'{L_} Steine' if L_ not in (A, P_) else f'{A + 2} Steine', f'{S} Steine', f'{A + 3} Steine']))
    V.append(o)
T.write(V)
