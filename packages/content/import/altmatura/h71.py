"""Altmatura BHS – Teil B 2023-PT1, Teile ohne SRDP-Gegenstück: Trinkflaschen HAK/HUM (b3), Sitzgelegenheiten HTL (a2, a3),
Ferienwohnungen BAfEP (a1, a2, b1, b2), Umbaufinanzierung HAK/HUM (a2, c, d2)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et

seed(33471)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def sgn(v, d=3):
    return f'{"+" if v >= 0 else "-"} {dm(abs(round(v, d)))}'


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Trinkflaschen (HAK, HUM)
T = Alt('bhs-2023-PT1-B-HAK-trinkflaschen', 'trinkflaschen-edelstahl-kostenkehre-grenzkostenminimum', 'Trinkflaschen aus Edelstahl: Kostenkehre und minimale Grenzkosten',
        ['teil b', 'kostenfunktion', 'kostenkehre', 'grenzkosten', 'wendepunkt'], grade=12, diff=1, mins=5, also=['bhs-2023-PT1-B-HUM-trinkflaschen'])
T.context = 'Für Trinkflaschen aus Edelstahl gilt die Kostenfunktion $K(x) = [[o.K]]$ ($x$ … Produktionsmenge in ME, $K(x)$ … Kosten in GE).'
T.mc('b3', ['B-HAK 4.3', 'B-HUM 4.3', 'A4 4.4'], 'Bei welcher Produktionsmenge liegt die Kostenkehre, und wie hoch sind dort die Grenzkosten?', 'Kostenkehre: $K\'\'(x) = 0$', '[[o.b3A]]')
V = []
for a, b, c, F in grid([0.035, 0.03, 0.04, 0.025, 0.05], [0.32, 0.3, 0.36, 0.4, 0.27], [1.2, 1.5, 2], [4, 6]):
    xk = b / (3 * a)
    gk = 3 * a * xk ** 2 - 2 * b * xk + c
    if gk <= 0:
        continue
    o = dict(K=f'{dm(a)} \\cdot x^3 - {dm(b)} \\cdot x^2 + {dm(c)} \\cdot x + {F}')
    r = lambda x, g: f'bei rund ${dm(round(x, 2))}$ ME; Grenzkosten rund ${dm(round(g, 3))}$ GE/ME'
    K = lambda x: a * x ** 3 - b * x ** 2 + c * x + F
    x2 = 2 * b / (3 * a)
    o.update(four('b3', r(xk, gk), [r(x2, 3 * a * x2 ** 2 - 2 * b * x2 + c), r(xk, K(xk)), r(b / a, 3 * a * (b / a) ** 2 - 2 * b * (b / a) + c), r(xk, K(xk) / xk)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sitzgelegenheiten (HTL)
T = Alt('bhs-2023-PT1-B-HTL-sitzgelegenheiten', 'sessel-randlinie-koeffizienten-tangente', 'Sessel: Koeffizienten einer Randlinie aus glattem Übergang und Tangente',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'tangente', 'glatter-uebergang'], grade=12, diff=3, mins=12)
T.context = 'Ein Teil eines Sessels wird durch die Graphen von $p(x) = -0{,}44 x^3 + 1{,}9 x^2 - 3{,}6 x + [[o.d]]$ ($0 \\leq x \\leq [[o.xA]]$) und $f(x) = a x^4 + b x^3 - 148 x^2 + 275 x - [[o.e]]$ ($[[o.xA]] \\leq x \\leq [[o.xB]]$) beschrieben ($x$, $y$ in dm). Im Punkt $A$ bei $x = [[o.xA]]$ haben $p$ und $f$ den gleichen Funktionswert und die gleiche Steigung.'
T.mc('a2', ['B-HTL 4.1', 'A4 4.3'], 'Wie groß sind die Koeffizienten $a$ und $b$?', '$f([[o.xA]]) = p([[o.xA]])$ und $f\'([[o.xA]]) = p\'([[o.xA]])$', '[[o.a2A]]')
T.mc('a3', ['B-HTL 4.1', 'A4 4.3'], 'Die Gerade $g$ ist Tangente an $f$ im Punkt $B$ bei $x = [[o.xB]]$. Welche Gleichung hat $g$?', '$g(x) = f\'(x_B) \\cdot (x - x_B) + f(x_B)$', '[[o.a3A]]')
V = []
for d, xA, xB, e in grid([7.9, 7.6, 8.2, 8], [2.4, 2.3, 2.5], [3.1, 3.0, 2.9], [183, 182, 184]):
    p = lambda x: -0.44 * x ** 3 + 1.9 * x ** 2 - 3.6 * x + d
    dp = lambda x: -1.32 * x ** 2 + 3.8 * x - 3.6
    a11, a12, a21, a22 = xA ** 4, xA ** 3, 4 * xA ** 3, 3 * xA ** 2
    r1 = p(xA) - (-148 * xA ** 2 + 275 * xA - e)
    r2 = dp(xA) - (-296 * xA + 275)
    D = a11 * a22 - a12 * a21
    a, b = (r1 * a22 - a12 * r2) / D, (a11 * r2 - a21 * r1) / D
    f = lambda x: a * x ** 4 + b * x ** 3 - 148 * x ** 2 + 275 * x - e
    df = lambda x: 4 * a * x ** 3 + 3 * b * x ** 2 - 296 * x + 275
    if min(f(xA + t * (xB - xA) / 10) for t in range(11)) <= 0.5:
        continue
    k, c0 = df(xB), f(xB) - df(xB) * xB
    o = dict(d=dm(d), xA=dm(xA), xB=dm(xB), e=e)
    r = lambda u, v: f'$a \\approx {dm(round(u, 4))}$, $b \\approx {dm(round(v, 4))}$'
    a_w, b_w = (r1 * a22 + a12 * r2) / D, (a11 * r2 + a21 * r1) / D
    o.update(four('a2', r(a, b), [r(b, a), r(-a, b), r(a_w, b_w), r(a * 1.05, b * 0.98)]))
    t = lambda kk, cc: f'$g(x) \\approx {dm(round(kk, 4))} \\cdot x {sgn(cc)}$'
    o.update(four('a3', t(k, c0), [t(k, f(xB)), t(-k, f(xB) + k * xB), t(dp(xB), f(xB) - dp(xB) * xB), t(k, c0 + 0.5)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Ferienwohnungen (BAfEP)
T = Alt('bhs-2023-PT1-B-BAFEP-ferienwohnungen', 'ferienwohnungen-folgenart-bildungsgesetze-rekursionen-zuordnen', 'Ferienwohnungen: Folgenart begründen, explizite Bildungsgesetze und Rekursionen zuordnen',
        ['teil b', 'geometrische-folge', 'arithmetische-folge', 'bildungsgesetz', 'rekursion'], grade=11, diff=2, mins=10)
T.context = 'Familie Hadek vergleicht Angebote für Ferienwohnungen. Die Kosten der $n$-ten Woche werden jeweils durch eine Folge beschrieben.'
T.mc('a1', ['B-BAFEP 3.2'], 'Im *Rosenhof* kostet die 1. Woche € [[o.r1]], jede weitere Woche kostet um [[o.pr]] % weniger als die vorangegangene. Um welche Folge handelt es sich, und wie lautet ihr explizites Bildungsgesetz?', 'Konstanter Quotient oder konstante Differenz?', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 3.2'], 'Im *Bergschlössl* kostet die 1. Woche € [[o.g1]], jede weitere Woche ist um € [[o.d1]] billiger als die vorangegangene. Im *Seeblick* kostet die 1. Woche € [[o.s1]], jede weitere ist um € [[o.d2]] billiger. Welche Zuordnung ist richtig?', 'Differenz über mehrere Schritte = Anzahl der Schritte mal Differenz pro Woche', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.2'], 'Welches explizite Bildungsgesetz beschreibt die Kosten der $n$-ten Woche im *Bergschlössl*?', '$a_n = a_1 + (n - 1) \\cdot d$', '[[o.b2A]]')
V = []
for (r1, pr), (g1, d1), (s1, d2), form in grid([(1200, 10), (1000, 8), (1500, 12), (900, 5)], [(1750, 100), (1600, 80), (1800, 120)], [(1450, 50), (1300, 40), (1400, 60)], [0, 1]):
    q = 1 - pr / 100
    o = dict(r1=et(r1, 0), pr=pr, g1=et(g1, 0), d1=d1, s1=et(s1, 0), d2=d2)
    ge = lambda name, why, f: f'{name} Folge ({why}); $a_n = {f}$'
    o.update(four('a1', ge('geometrische', f'der Quotient aufeinanderfolgender Glieder ist konstant ${dm(q)}$', f'{r1} \\cdot {dm(q)}^{{n - 1}}'),
                  [ge('arithmetische', f'die Kosten sinken jede Woche um {pr} %', f'{r1} - {pr} \\cdot (n - 1)'), ge('geometrische', f'der Quotient aufeinanderfolgender Glieder ist konstant ${dm(q)}$', f'{r1} \\cdot {dm(q)}^{{n}}'),
                   ge('arithmetische', f'die Differenz aufeinanderfolgender Glieder ist konstant', f'{r1} - {dm(r1 * pr / 100)} \\cdot (n - 1)'), ge('geometrische', f'der Quotient aufeinanderfolgender Glieder ist konstant ${dm(1 + pr / 100)}$', f'{r1} \\cdot {dm(1 + pr / 100)}^{{n - 1}}')]))
    # Rekursionen: Bergschlössl über 2 Schritte, Seeblick über 4 Schritte (bzw. umgekehrt)
    if form == 0:
        berg = f'$d_{{n-1}} = d_{{n+1}} + {2 * d1}$'
        see = f'$b_{{n+1}} = b_{{n-3}} - {4 * d2}$'
    else:
        berg = f'$d_{{n+2}} = d_{{n-1}} - {3 * d1}$'
        see = f'$b_{{n}} = b_{{n+2}} + {2 * d2}$'
    wr1 = f'$a_n = a_{{n+1}} - {d1}$'
    wr2 = f'$c_{{n+2}} = c_{{n+1}} + {d2}$'
    z = lambda bb, ss: f'Bergschlössl: {bb}; Seeblick: {ss}'
    o.update(four('b1', z(berg, see), [z(see, berg), z(wr1, see), z(berg, wr2), z(wr1, wr2)]))
    bg = lambda s: f'$a_n = {s}$'
    o.update(four('b2', bg(f'{g1} - {d1} \\cdot (n - 1)'), [bg(f'{g1} - {d1} \\cdot n'), bg(f'{g1} \\cdot {dm(round(1 - d1 / g1, 4))}^{{n - 1}}'), bg(f'{g1} + {d1} \\cdot (n - 1)'), bg(f'{g1 - d1} - {d1} \\cdot (n - 1)')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Umbaufinanzierung (HAK, HUM)
T = Alt('bhs-2023-PT1-B-HAK-umbaufinanzierung', 'umbaufinanzierung-aequivalenzgleichung-tilgungsplan-monat-zinsenrate', 'Umbaufinanzierung: Äquivalenzgleichung, Tilgungsplanzeilen und Rate in Höhe der Zinsen',
        ['teil b', 'kredit', 'aequivalenzprinzip', 'tilgungsplan', 'zinssatz'], grade=12, diff=2, mins=14, also=['bhs-2023-PT1-B-HUM-umbaufinanzierung'])
T.context = 'Für einen Umbau wird ein Kredit in Höhe von € [[o.K]] benötigt.'
T.mc('a2', ['B-HAK 3.2', 'B-HUM 3.1'], 'Rückzahlung: einmalig € [[o.B]] nach [[o.t1]] Jahren sowie 3 Jahresraten zu je € [[o.R]], die erste [[o.gap]] Jahre nach der einmaligen Rückzahlung. Mit welcher Gleichung kann der Jahreszinssatz $i$ ($q = 1 + i$) berechnet werden?', 'Alle Zahlungen auf den Zeitpunkt 0 abzinsen', '[[o.a2A]]')
T.mc('c1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Ausschnitt aus dem Tilgungsplan mit monatlicher Annuität: Monat [[o.m]]: Zinsanteil € [[o.Z]], Tilgungsanteil € [[o.Tt]], Annuität € [[o.A]], Restschuld € [[o.Kr]]. Wie hoch ist der Monatszinssatz im Monat [[o.m]]?', 'Restschuld des Vormonats = Restschuld + Tilgungsanteil', '[[o.c1A]]')
T.mc('c2', ['B-HAK 3.4', 'B-HUM 3.3'], 'Im Monat [[o.m1]] beträgt der Monatszinssatz [[o.i2]] % (Annuität weiterhin € [[o.A]]). Wie lautet die Zeile für den Monat [[o.m1]]?', 'Zinsanteil = Restschuld des Vormonats mal Zinssatz', '[[o.c2A]]')
T.mc('d2', ['B-HAK 3.4', 'B-HUM 3.3'], 'Bei einem Monatszinssatz von [[o.i3]] % soll am Ende jedes Monats genau so viel zurückgezahlt werden, dass die Restschuld stets € [[o.K]] bleibt. Wie hoch muss die monatliche Rückzahlung sein?', 'Es werden genau die Zinsen bezahlt.', '[[o.d2A]]')
V = []
for (K, B, t1, R_, gap), (Kp, i1, A), (i2, i3) in grid([(25000, 8000, 2, 6500, 3), (30000, 10000, 1, 7500, 2), (20000, 5000, 2, 6000, 2), (40000, 12000, 3, 11000, 2)],
                                                     [(10422.03, 0.25, 450), (12500, 0.3, 520), (8800, 0.22, 400)], [(0.2, 0.375), (0.18, 0.4), (0.15, 0.35)]):
    t2 = t1 + gap
    o = dict(K=et(K, 0), B=et(B, 0), t1=t1, R=et(R_, 0), gap=gap, m=37, m1=38, A=et(A, 2), i2=de(i2), i3=de(i3))
    eq = lambda e1, es: f'${K} = \\frac{{{B}}}{{q^{{{e1}}}}} + ' + ' + '.join(f'\\frac{{{R_}}}{{q^{{{e}}}}}' for e in es) + '$'
    o.update(four('a2', eq(t1, [t2, t2 + 1, t2 + 2]), [eq(t1, [gap, gap + 1, gap + 2]), eq(t1, [t2 - 1, t2, t2 + 1]), f'${K} \\cdot q^{{{t2 + 2}}} = {B} \\cdot q^{{{t1}}} + {R_} \\cdot q^2 + {R_} \\cdot q + {R_}$', eq(t2, [t1, t1 + 1, t1 + 2])]))
    Z = round(Kp * i1 / 100, 2)
    Tt = round(A - Z, 2)
    Kr = round(Kp - Tt, 2)
    o.update(dict(Z=et(Z, 2), Tt=et(Tt, 2), Kr=et(Kr, 2)))
    pc = lambda v: f'rund ${dm(round(v, 3))}\\,\\%$'
    o.update(four('c1', pc(Z / (Kr + Tt) * 100), [pc(Z / Kr * 100), pc(Z / A * 100), pc(Z / (Kr + Tt) * 1200), pc(Tt / (Kr + Tt) * 100)]))
    Z2 = round(Kr * i2 / 100, 2)
    T2 = round(A - Z2, 2)
    K2 = round(Kr - T2, 2)
    row = lambda z, t, k: f'Zinsanteil {eur(z)}, Tilgungsanteil {eur(t)}, Restschuld {eur(k)}'
    o.update(four('c2', row(Z2, T2, K2), [row(Z2, A + Z2, Kr - A - Z2), row(Kp * i2 / 100, A - Kp * i2 / 100, Kr - A + Kp * i2 / 100), row(Z, Tt, Kr - Tt), row(T2, Z2, Kr - Z2)]))
    d = K * i3 / 100
    o.update(four('d2', eur(d), [eur(K * i3 / 100 * 12), eur(K * ((1 + i3 / 100) ** 12 - 1) / 12), eur(d + K / 120), eur(K * i3 / 1000)]))
    V.append(o)
T.write(V)
