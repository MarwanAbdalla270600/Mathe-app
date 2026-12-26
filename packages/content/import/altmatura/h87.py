"""Altmatura BHS – Teil B 2025-PT2, Teile ohne SRDP-Gegenstück: Spiele BAfEP (a, b), Socken HAK/HUM (a), Freier Fall HTL (a1, b1),
Wölfe BAfEP (c), Eigenheim HAK/HUM (b1 als Barwertgleichung, b4)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et

seed(33487)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Spiele (BAfEP)
T = Alt('bhs-2025-PT2-B-BAFEP-spiele', 'spiele-spielfiguren-stapel-arithmetisch-geometrisch-verlorene-teile-erwartungswert', 'Spiele: Stapelhöhe als arithmetische Folge, Vergleich mit geometrischer Folge und Erwartungswert',
        ['teil b', 'arithmetische folge', 'geometrische folge', 'erwartungswert', 'zufallsvariable'], grade=10, diff=2, mins=10)
T.context = 'Kegelförmige Spielfiguren werden aufeinandergestapelt. Ein Stapel aus 1 Figur ist [[o.h1]] cm hoch, einer aus 2 Figuren [[o.h2]] cm, einer aus 3 Figuren [[o.h3]] cm.'
T.mc('a1', ['B-BAFEP 3.2'], 'Die Stapelhöhen bilden eine arithmetische Folge $(a_n)$. Welches explizite Bildungsgesetz trifft zu, und wie hoch ist ein Stapel aus [[o.n]] Figuren?', '$a_n = a_1 + (n - 1) \\cdot d$', '[[o.a1A]]')
T.mc('a3', ['B-BAFEP 3.2'], 'Franzi bildet aus $a_1$ und $a_2$ eine geometrische Folge $(b_n)$ mit $b_1 = a_1$, $b_2 = a_2$. Welche Aussage über die Höhe für [[o.n]] Figuren trifft zu?', '$q = \\frac{a_2}{a_1}$, $b_n = a_1 \\cdot q^{n-1}$', '[[o.a3A]]')
T.mc('b2', ['B-BAFEP 5.2'], 'Für die Anzahl $X$ der pro Ausleihe eines Spiels verlorenen Teile gilt: [[o.tab]]. Wie groß ist die fehlende Wahrscheinlichkeit $P(X = [[o.miss]])$, und wie groß ist $E(X)$ (ohne die Werte über 3)?', 'Summe aller Wahrscheinlichkeiten ist 1; $E(X) = \\sum k \\cdot P(X = k)$', '[[o.b2A]]')
V = []
for (h1, d), n, ps in grid([(2.6, 1.2), (3, 1.5), (2.4, 0.9), (3.2, 1.1), (2.8, 1.4)], [17, 12, 15, 20], [[0.55, 0.25, 0.12, 0.08], [0.6, 0.2, 0.15, 0.05], [0.5, 0.3, 0.1, 0.1], [0.45, 0.3, 0.15, 0.1]]):
    an = h1 + (n - 1) * d
    q = (h1 + d) / h1
    bn = h1 * q ** (n - 1)
    miss = R.choice([1, 2])
    o = dict(h1=de(h1), h2=de(round(h1 + d, 2)), h3=de(round(h1 + 2 * d, 2)), n=n, miss=miss)
    o['tab'] = ', '.join(f'$P(X = {k}) = {"?" if k == miss else dm(p)}$' for k, p in enumerate(ps))
    ans = lambda a, dd, h: f'$a_n = {dm(a)} + {dm(dd)} \\cdot (n - 1)$; Höhe ${dm(round(h, 2))}$ cm'
    o.update(four('a1', ans(h1, d, an), [ans(h1, d, h1 + n * d), ans(d, h1, d + (n - 1) * h1), ans(h1 - d, d, h1 + (n - 2) * d), ans(h1, d, n * h1)]))
    cmp = lambda x, y, rel: f'Mit $(b_n)$: ${dm(round(x, 2))}$ cm, mit $(a_n)$: ${dm(round(y, 2))}$ cm – die geometrische Berechnung liefert {rel} Wert.'
    o.update(four('a3', cmp(bn, an, 'den größeren'), [cmp(bn, an, 'den kleineren'), cmp(h1 * q ** n, an, 'den größeren'), cmp(an, an, 'denselben'), cmp(h1 * q * (n - 1), an, 'den kleineren')]))
    e = sum(k * p for k, p in enumerate(ps))
    bb = lambda pm, ee: f'$P(X = {miss}) = {dm(round(pm, 2))}$; $E(X) = {dm(round(ee, 2))}$'
    o.update(four('b2', bb(ps[miss], e), [bb(1 - ps[miss], e), bb(ps[miss], sum(range(4)) / 4), bb(ps[miss], e + ps[0]), bb(0.25, e)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Socken (HAK, HUM)
T = Alt('bhs-2025-PT2-B-HAK-socken', 'socken-grenzkosten-variable-stueckkosten-kostenkehre-kruemmung', 'Socken: Variable Durchschnittskosten aus den Grenzkosten und Krümmung der Kostenfunktion',
        ['teil b', 'grenzkosten', 'stammfunktion', 'variable stueckkosten', 'kostenkehre', 'kruemmung'], grade=12, diff=2, mins=8, also=['bhs-2025-PT2-B-HUM-socken'])
T.context = 'Für die Grenzkosten bei der Produktion von Wandersocken gilt $K\'(x) = [[o.a]] x^2 - [[o.b]] x + [[o.c]]$ ($x$ in ME, $K\'(x)$ in GE/ME).'
T.mc('a1', ['B-HAK 4.4', 'B-HUM 4.4'], 'Welche Gleichung hat die variable Durchschnittskostenfunktion $\\bar K_v$?', '$K_v(x) = \\int K\'(x)\\,dx$ ohne Fixkosten, dann durch $x$ dividieren', '[[o.a1A]]')
T.mc('a2', ['B-HAK 4.2', 'B-HUM 4.2'], 'Die Kostenkehre liegt bei rund $[[o.kk]]$ ME. Welche Aussage über $K$ bei einer Produktionsmenge von $[[o.x]]$ ME trifft zu?', 'Vorzeichen von $K\'\'$ vor bzw. nach der Kostenkehre; $K\' > 0$', '[[o.a2A]]')
V = []
for (a, b, c), off in grid([(0.09, 0.8, 3), (0.06, 0.9, 5), (0.12, 1.2, 4), (0.03, 0.6, 4), (0.15, 1.5, 4.5)], [-1, 1, 0.5, -0.5, 2]):
    kk = b / (3 * a)
    x = round(kk + off, 1)
    if x <= 0:
        continue
    o = dict(a=dm(a), b=dm(b), c=dm(c), kk=dm(round(kk, 1)), x=dm(x))
    kv = lambda p, q, r: f'$\\bar K_v(x) = {dm(round(p, 4))} x^2 - {dm(round(q, 4))} x + {dm(r)}$'
    o.update(four('a1', kv(a / 3, b / 2, c), [kv(a, b, c), f'$\\bar K_v(x) = {dm(round(2 * a, 4))} x - {dm(b)}$', kv(a / 2, b, c), f'$\\bar K_v(x) = {dm(round(a / 3, 4))} x^3 - {dm(round(b / 2, 4))} x^2 + {dm(c)} x$']))
    st = 'eine positive Krümmung (konvex, progressiv)' if x > kk else 'eine negative Krümmung (konkav, degressiv)'
    wr = 'eine negative Krümmung (konkav, degressiv)' if x > kk else 'eine positive Krümmung (konvex, progressiv)'
    o.update(four('a2', f'$K$ hat dort {st}.', [f'$K$ hat dort {wr}.', '$K$ hat dort eine negative Steigung.', '$K$ hat dort eine Wendestelle.', '$K$ hat dort ein lokales Minimum.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Freier Fall (HTL)
T = Alt('bhs-2025-PT2-B-HTL-freier fall', 'freier-fall-wurzelmodell-konstante-grenzwert-luftwiderstand', 'Freier Fall: Konstante im Wurzelmodell und Grenzgeschwindigkeit mit Luftwiderstand',
        ['teil b', 'wurzelfunktion', 'asymptote', 'grenzwert', 'exponentialfunktion'], grade=11, diff=2, mins=6)
T.context = 'Ohne Luftwiderstand gilt für die Geschwindigkeit eines Steines nach dem Weg $s$ (in m) $u(s) = c \\cdot \\sqrt{s}$ (in m/s).'
T.mc('a1', ['B-HTL 3.2'], 'Nach den ersten [[o.s]] m hat der Stein eine Geschwindigkeit von [[o.u]] m/s. Wie groß ist $c$?', '$c = \\frac{u}{\\sqrt{s}}$', '[[o.a1A]]')
T.mc('b1', ['B-HTL 4.1'], 'Mit Luftwiderstand gilt $v(t) = [[o.k]] \\cdot \\frac{1 - [[o.a]]^t}{1 + [[o.a]]^t}$. Warum geht $v(t)$ für $t \\to \\infty$ gegen [[o.kv]]?', 'Verhalten von $a^t$ für $0 < a < 1$', '[[o.b1A]]')
V = []
for (s, u), (k, a) in grid([(5, 10), (10, 14), (20, 20), (3, 7.7), (8, 12.5)], [(55, 0.7), (60, 0.8), (50, 0.75), (45, 0.6), (65, 0.85)]):
    cc = u / math.sqrt(s)
    o = dict(s=s, u=de(u), k=k, a=dm(a), kv=f'${k}$')
    cv = lambda v: f'$c \\approx {dm(round(v, 3))}$'
    o.update(four('a1', cv(cc), [cv(u / s), cv(u * math.sqrt(s)), cv(u ** 2 / s), cv(math.sqrt(u / s))]))
    o.update(four('b1', f'Für $0 < {dm(a)} < 1$ gilt ${dm(a)}^t \\to 0$, also geht der Bruch gegen $\\frac{{1}}{{1}} = 1$ und $v(t) \\to {k}$.',
                  [f'Es gilt ${dm(a)}^t \\to \\infty$, also geht der Bruch gegen $1$.', f'Es gilt ${dm(a)}^t \\to 1$, also geht der Bruch gegen $0$ und $v(t) \\to {k}$.',
                   f'Für $t = 0$ gilt $v(0) = {k}$, und $v$ ist konstant.', f'Der Bruch geht gegen $-1$, daher gilt $|v(t)| \\to {k}$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wölfe (BAfEP)
T = Alt('bhs-2025-PT2-B-BAFEP-wölfe', 'woelfe-kreisdiagramm-winkel-promille-schafe', 'Wölfe: Winkel im Kreisdiagramm und Anteil gerissener Schafe in Promille',
        ['teil b', 'prozent', 'promille', 'kreisdiagramm'], grade=9, diff=1, mins=5)
T.context = 'Einer Umfrage zufolge stehen [[o.pos]] % der Befragten der Rückkehr des Wolfes positiv gegenüber, [[o.neu]] % haben keine Meinung, alle anderen lehnen sie ab.'
T.mc('c1', ['B-BAFEP 2.2'], 'Wie groß ist im Kreisdiagramm der Winkel $\\alpha$ des Sektors „Ablehnung“?', 'Anteil mal $360°$', '[[o.c1A]]')
T.mc('c2', ['B-BAFEP 2.2'], 'In einem Jahr wurden [[o.r]] der rund [[o.N]] gehaltenen Schafe von Wölfen gerissen. Wie viel Promille sind das?', '$\\frac{\\text{Teil}}{\\text{Ganzes}} \\cdot 1000$', '[[o.c2A]]')
V = []
for (pos, neu), (r, N) in grid([(69, 9), (62, 11), (58, 14), (71, 6), (65, 12)], [(262, 400000), (310, 380000), (185, 420000), (240, 350000), (420, 500000)]):
    ab = 100 - pos - neu
    o = dict(pos=pos, neu=neu, r=r, N=et(N, 0))
    ang = lambda v: f'$\\alpha = {dm(round(v, 1))}°$'
    o.update(four('c1', ang(ab * 3.6), [ang(ab), ang((100 - pos) * 3.6), ang(ab * 1.8), ang(neu * 3.6)]))
    pm = lambda v: f'rund ${dm(round(v, 3))}$ ‰'
    o.update(four('c2', pm(r / N * 1000), [pm(r / N * 100), pm(r / N * 10000), pm(N / r / 1000), pm(r / N)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Eigenheim (HAK, HUM)
T = Alt('bhs-2025-PT2-B-HAK-eigenheim', 'eigenheim-teilzahlungen-barwertgleichung-restschuld-monatsraten', 'Eigenheim: Barwertgleichung für Teilzahlungen und Restschuld eines Wohnkredits',
        ['teil b', 'barwert', 'zeitachse', 'restschuld', 'rentenrechnung', 'kredit'], grade=12, diff=2, mins=10, also=['bhs-2025-PT2-B-HUM-eigenheim'])
T.context = 'Erika kauft ein Haus mit einem Kaufpreis von € [[o.P]].'
T.mc('b1', ['B-HAK 3.1', 'B-HUM 3.1'], 'Sie zahlt € [[o.Z0]] bei Vertragsabschluss, € [[o.Z1]] nach 1 Jahr und den Rest $X$ nach [[o.t3]] Jahren (Jahreszinssatz [[o.i]] %). Welche Gleichung beschreibt diesen Sachverhalt?', 'Alle Zahlungen auf $t = 0$ abzinsen', '[[o.b1A]]')
T.mc('b4', ['B-HAK 3.4', 'B-HUM 3.4'], 'Sie nimmt stattdessen einen Kredit über € [[o.P]] auf und tilgt ihn in [[o.n]] Jahren durch nachschüssige Monatsraten (Jahreszinssatz [[o.i]] %, äquivalenter Monatszinssatz). Wie hoch ist die Restschuld am Ende des [[o.m]]. Jahres?', 'Monatsrate $R$ aus dem Barwert; Restschuld = Barwert der restlichen Raten', '[[o.b4A]]')
V = []
for (P, Z0, Z1), t3, i, (n, m) in grid([(340000, 180000, 100000), (420000, 200000, 150000), (290000, 150000, 80000), (380000, 160000, 120000)], [3, 2, 4], [3, 2.5, 3.5], [(20, 10), (25, 15), (30, 10)]):
    q = 1 + i / 100
    o = dict(P=et(P, 0), Z0=et(Z0, 0), Z1=et(Z1, 0), t3=t3, i=de(i), n=n, m=m)
    qs = dm(q)
    eq = lambda e1, e3: f'${P} = {Z0} + \\frac{{{Z1}}}{{{qs}{e1}}} + \\frac{{X}}{{{qs}^{{{e3}}}}}$'
    o.update(four('b1', eq('', t3), [eq('', t3 - 1), f'${P} = {Z0} + {Z1} + X$', f'${P} \\cdot {qs}^{{{t3}}} = {Z0} + {Z1} \\cdot {qs} + X$', eq('^{2}', t3)]))
    qm = q ** (1 / 12)
    N = 12 * n
    Rm = P * (qm - 1) / (1 - qm ** -N)
    rest = Rm * (1 - qm ** -(N - 12 * m)) / (qm - 1)
    o.update(four('b4', eur(rest), [eur(P * (1 - m / n)), eur(Rm * 12 * (n - m)), eur(P * q ** m - Rm * 12 * m), eur(rest * q)]))
    V.append(o)
T.write(V)
