"""Altmatura BHS – Teil B HAK 2015-PT2: Leihwagen, Kosten, Produktionserweiterung.
Vierfeldertafel und Zeichenteile werden als Auswahlaufgaben umgesetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, zq, r0, r1, r2, r3, r4

seed(26126)

# ---------------------------------------------------------------- HAK 6 Leihwagen
T = Alt('bhs-2015-PT2-B-HAK-leihwagen', 'leihwagen-vierfeldertafel-normalverteilung', 'Leihwagen: Vierfeldertafel, Unabhängigkeit und Normalverteilung',
        ['teil b', 'vierfeldertafel', 'unabhaengigkeit', 'bedingte-wahrscheinlichkeit', 'normalverteilung'], grade=12, diff=2, mins=20)
T.context = ('Ein Leihwagen-Unternehmen hat 2 Modelle. Modell 1 ist mit der Wahrscheinlichkeit $[[o.pA]]$ verliehen (Ereignis $A$), Modell 2 mit $[[o.pB]]$ (Ereignis $B$); '
             'beide gleichzeitig sind mit der Wahrscheinlichkeit $[[o.pAB]]$ verliehen.')
T.mc('a1', 'B-HAK 5.4', 'Wie groß ist die Wahrscheinlichkeit, dass mindestens 1 Modell nicht verliehen ist, und wie groß ist die Wahrscheinlichkeit, dass genau 1 Modell verliehen ist?',
     'Gegenereignis von $A \\cap B$; Vierfeldertafel: $P(A \\cap \\overline{B}) + P(\\overline{A} \\cap B)$.', 'mindestens 1 nicht verliehen: $[[o.q1]]$; genau 1 verliehen: $[[o.q2]]$')
T.mc('b1', 'B-HAK 5.4', 'Welche Aussage über die Ereignisse $A$ und $B$ und über $\\frac{P(A \\cap B)}{P(B)} = [[o.cond]]$ trifft zu?',
     'Unabhängigkeit prüfen: $P(A) \\cdot P(B)$ mit $P(A \\cap B)$ vergleichen.', '[[o.b1s]]')
T.mc('c1', 'A5 5.6', 'Der Treibstoffverbrauch von Modell 1 ist normalverteilt mit $\\mu = [[o.mu]]$ L/100 km; mit [[o.g]] % Wahrscheinlichkeit liegt er im Intervall $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$. Wie groß ist $\\sigma$, und wie verändert eine kleinere Standardabweichung die Dichtefunktion?',
     '$P(X \\le [[o.hi]]) = [[o.up]]$, $\\sigma = \\frac{[[o.hi]] - \\mu}{z}$.', '$\\sigma \\approx [[o.s]]$; die Glockenkurve wird schmäler und höher.')
V = []
for (pA, pB, pAB), (mu, d, g) in grid([(0.62, 0.4, 0.35), (0.7, 0.5, 0.4), (0.55, 0.45, 0.3), (0.8, 0.35, 0.3), (0.6, 0.3, 0.12), (0.75, 0.6, 0.5), (0.5, 0.4, 0.15), (0.65, 0.55, 0.45)],
                                    [(6.9, 1.3, 90), (5.8, 1.0, 95), (7.4, 1.5, 90), (6.2, 0.9, 80), (8.1, 1.6, 95), (4.9, 0.8, 90)]):
    q1, q2 = 1 - pAB, pA + pB - 2 * pAB
    prod = pA * pB
    dep = abs(prod - pAB) > 1e-9
    cond = pAB / pB
    b1s = (f'$A$ und $B$ sind abhängig, da $P(A) \\cdot P(B) = {dm(round(prod, 4))} \\ne P(A \\cap B)$; der Quotient ist die Wahrscheinlichkeit, dass Modell 1 verliehen ist, wenn Modell 2 verliehen ist.' if dep else
           f'$A$ und $B$ sind unabhängig, da $P(A) \\cdot P(B) = P(A \\cap B)$; der Quotient ist die Wahrscheinlichkeit, dass Modell 1 verliehen ist, wenn Modell 2 verliehen ist.')
    z = zq(0.5 + g / 200)
    s = d / z
    V.append(dict(pA=dm(pA), pB=dm(pB), pAB=dm(pAB), q1=dm(round(q1, 4)), q2=dm(round(q2, 4)), cond=r3(cond), b1s=b1s, mu=dm(mu), g=g, lo=dm(round(mu - d, 2)), hi=dm(round(mu + d, 2)), up=dm(0.5 + g / 200), s=r2(s),
                  a1A=f'mindestens 1 nicht verliehen: ${dm(round(q1, 4))}$; genau 1 verliehen: ${dm(round(q2, 4))}$',
                  a1B=f'mindestens 1 nicht verliehen: ${dm(round(1 - pA * pB, 4))}$; genau 1 verliehen: ${dm(round(q2, 4))}$' if dep else f'mindestens 1 nicht verliehen: ${dm(round(q1 - 0.05, 4))}$; genau 1 verliehen: ${dm(round(q2, 4))}$',
                  a1C=f'mindestens 1 nicht verliehen: ${dm(round((1 - pA) * (1 - pB), 4))}$; genau 1 verliehen: ${dm(round(q2, 4))}$',
                  a1D=f'mindestens 1 nicht verliehen: ${dm(round(q1, 4))}$; genau 1 verliehen: ${dm(round(pA + pB - pAB, 4))}$',
                  b1A=b1s,
                  b1B=f'$A$ und $B$ sind abhängig, da $P(A \\cap B) \\ne 0$; der Quotient ist die Wahrscheinlichkeit, dass Modell 1 verliehen ist, wenn Modell 2 verliehen ist.',
                  b1C=b1s.replace('dass Modell 1 verliehen ist, wenn Modell 2 verliehen ist', 'dass Modell 2 verliehen ist, wenn Modell 1 verliehen ist'),
                  b1D=b1s.replace('wenn Modell 2 verliehen ist', 'und Modell 2 nicht verliehen ist'),
                  c1A=f'$\\sigma \\approx {r2(s)}$; die Glockenkurve wird schmäler und höher.', c1B=f'$\\sigma \\approx {r2(d / zq(g / 100))}$; die Glockenkurve wird schmäler und höher.',
                  c1C=f'$\\sigma \\approx {r2(s)}$; die Glockenkurve wird breiter und flacher.', c1D=f'$\\sigma \\approx {r2(2 * d / z)}$; die Glockenkurve wird schmäler und höher.'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Kosten
T = Alt('bhs-2015-PT2-B-HAK-kosten', 'kosten-kubisch-betriebsoptimum-kostenkehre', 'Kosten: kubische Kostenfunktion, Betriebsoptimum und Kostenkehre',
        ['teil b', 'kostenfunktion', 'betriebsoptimum', 'kostenkehre', 'gleichungssystem'], grade=12, diff=3, mins=20)
T.context = 'Kostenfunktionen geben den Zusammenhang zwischen produzierter Menge und Gesamtkosten an.'
T.mc('a1', ['B-HAK 4.1', 'B-HAK 4.3'], 'Von $K(x) = ax^3 + bx^2 + cx + d$ weiß man: Fixkosten [[o.F]] GE, $K([[o.x1]]) = [[o.K1]]$ GE, Betriebsoptimum bei [[o.xo]] ME, langfristige Preisuntergrenze [[o.lpu]] GE/ME. Welche beiden Gleichungen beschreiben die letzten zwei Bedingungen?',
     'Stückkosten $\\bar{K}(x) = ax^2 + bx + c + \\frac{d}{x}$: Betriebsoptimum $\\bar{K}\'(x) = 0$, LPU $= \\bar{K}(x_{opt})$.', '[[o.eq]]')
T.mc('b1', 'B-HAK 4.3', 'Die Tangente an den Graphen von $K$ durch den Ursprung berührt den Graphen im Punkt $T$. Was geben die $x$-Koordinate von $T$ und die Steigung der Tangente an?',
     'Die Steigung einer Ursprungsgeraden zum Punkt $(x \\mid K(x))$ sind die Stückkosten.', 'Betriebsoptimum und langfristige Preisuntergrenze')
T.mc('c1', 'B-HAK 4.2', 'Gegeben ist $K(x) = [[o.p]] x^3 - [[o.q]] x^2 + [[o.r]] x + [[o.s]]$. Wo liegt die Kostenkehre, und wo ist der Kostenverlauf degressiv?',
     '$K\'\'(x) = 0$; degressiv, solange $K\'\'(x) < 0$.', 'Kostenkehre bei [[o.kk]] ME; degressiv für $x < [[o.kk]]$')
V = []
for (a, d, xo, lpu, x1), (p, q, r, s) in grid([(1, 4, 2, 14, 10), (2, 16, 2, 30, 8), (1, 54, 3, 40, 10), (0.5, 32, 4, 25, 12), (1, 16, 2, 20, 6), (2, 54, 3, 50, 9)],
                                            [(0.1, 0.6, 5, 10), (0.2, 1.8, 8, 20), (0.05, 0.6, 4, 15), (0.1, 1.2, 6, 25), (0.3, 1.8, 9, 12), (0.02, 0.36, 3, 30)]):
    b = d / xo ** 2 - 2 * a * xo
    c = lpu - a * xo ** 2 - b * xo - d / xo
    K1 = a * x1 ** 3 + b * x1 ** 2 + c * x1 + d
    eq = lambda u, v: f'${u}$ und ${v}$'
    e3 = f'0 = {dm(2 * xo)}a + b - \\frac{{d}}{{{dm(xo ** 2)}}}'
    e4 = f'{dm(lpu)} = {dm(xo ** 2)}a + {dm(xo)}b + c + \\frac{{d}}{{{dm(xo)}}}'
    kk = q / (3 * p)
    V.append(dict(F=dm(d), x1=x1, K1=dm(round(K1, 2)), xo=xo, lpu=lpu, eq=eq(e3, e4), p=dm(p), q=dm(q), r=dm(r), s=dm(s), kk=r2(kk),
                  a1A=eq(e3, e4),
                  a1B=eq(f'0 = {dm(3 * xo ** 2)}a + {dm(2 * xo)}b + c', e4),
                  a1C=eq(e3, f'{dm(lpu)} = {dm(xo ** 3)}a + {dm(xo ** 2)}b + {dm(xo)}c + d'),
                  a1D=eq(f'0 = {dm(2 * xo)}a + b + \\frac{{d}}{{{dm(xo ** 2)}}}', e4),
                  b1A='Betriebsoptimum und langfristige Preisuntergrenze', b1B='Betriebsminimum und kurzfristige Preisuntergrenze',
                  b1C='Kostenkehre und minimale Grenzkosten', b1D='Gewinnmaximum und Höchstpreis',
                  c1A=f'Kostenkehre bei ${r2(kk)}$ ME; degressiv für $x < {r2(kk)}$', c1B=f'Kostenkehre bei ${r2(kk)}$ ME; degressiv für $x > {r2(kk)}$',
                  c1C=f'Kostenkehre bei ${r2(2 * q / (3 * p))}$ ME; degressiv für $x < {r2(2 * q / (3 * p))}$', c1D=f'Kostenkehre bei ${r2(q / p)}$ ME; degressiv für $x < {r2(q / p)}$'))
T.write(V)

# ---------------------------------------------------------------- HAK 8 Produktionserweiterung
T = Alt('bhs-2015-PT2-B-HAK-produktionserweiterung', 'produktionserweiterung-tilgungsplan-nachfrage', 'Produktionserweiterung: Dreiecksfläche, Tilgungsplan und Nachfragefunktion',
        ['teil b', 'trigonometrie', 'tilgungsplan', 'annuitaet', 'nachfragefunktion', 'elastizitaet'], grade=12, diff=3, mins=25)
T.context = 'Ein Industriebetrieb erwägt die Erweiterung seiner Produktpalette.'
T.mc('a1', 'A2 2.12', 'Von einem rechteckigen Grundstück wird ein rechtwinkeliges Dreieck abgetrennt: die Kathete $b - a$ = [[o.ba]] m liegt dem Winkel $\\alpha$ = [[o.al]]° gegenüber, die andere Kathete $x$ liegt an $\\alpha$ an. Wie groß ist die Dreiecksfläche?',
     '$x = \\frac{b - a}{\\tan(\\alpha)}$, $A = \\frac{(b - a) \\cdot x}{2}$.', '$A = \\frac{(b - a)^2}{2 \\tan(\\alpha)} \\approx [[o.A]]$ m²')
T.mc('b1', 'B-HAK 3.4', 'Auszug aus einem Tilgungsplan (Annuität [[o.Ann]]): im Jahr [[o.n]] Zinsanteil [[o.Z]], Tilgungsanteil [[o.Tg]], Restschuld [[o.Rn]]. Die Schuld wird im Jahr [[o.n1]] vollständig getilgt. Wie groß sind der Zinssatz $i\'$ und die letzte Annuität?',
     'Restschuld Vorjahr = Restschuld + Tilgungsanteil; $i\' = \\frac{\\text{Zinsanteil}}{\\text{Restschuld Vorjahr}}$; letzte Annuität $= R \\cdot (1 + i\')$.', '$i\' \\approx [[o.ip]] \\%$; letzte Annuität [[o.La]]')
T.mc('c1', 'B-HAK 4.5', 'Marktgleichgewicht bei [[o.xe]] ME und [[o.pe]] GE/ME; die lineare Nachfragefunktion $p_N$ erreicht bei [[o.xm]] ME den Preis 0. Wie lautet $p_N$, und wie groß ist die Punktelastizität der Nachfrage im Gleichgewicht?',
     'Gerade durch $([[o.xe]] \\mid [[o.pe]])$ und $([[o.xm]] \\mid 0)$; $\\varepsilon = \\frac{dx}{dp} \\cdot \\frac{p}{x}$.', '$p_N(x) = -[[o.k]] x + [[o.d]]$; $\\varepsilon \\approx [[o.el]]$: steigt der Preis um 1 %, sinkt die Nachfrage um rund [[o.elp]] %.')
V = []
for (ba, al), (A_, ip, Rn, n), (xe, pe, xm) in grid([(12, 35), (15, 40), (8, 25), (20, 50), (10, 30)],
                                                    [(10000, 4, 3705.01, 12), (8000, 3.5, 2900, 10), (12000, 4.5, 5100.5, 15), (6000, 5, 1800, 8), (15000, 3, 6200, 14)],
                                                    [(3, 30, 5), (4, 36, 6), (2, 40, 5), (5, 20, 8), (3, 45, 4)]):
    area = ba ** 2 / (2 * math.tan(math.radians(al)))
    i = ip / 100
    R11 = (Rn + A_) / (1 + i)
    Z = R11 * i
    Tg = A_ - Z
    La = Rn * (1 + i)
    k = pe / (xm - xe)
    d = k * xm
    el = -(xm - xe) / xe
    V.append(dict(ba=ba, al=al, A=r1(area), Ann='€ ' + et(A_), n=n, n1=n + 1, Z='€ ' + et(Z), Tg='€ ' + et(Tg), Rn='€ ' + et(Rn), ip=dm(ip), La='€ ' + et(La), xe=xe, pe=pe, xm=xm, k=r2(k), d=r2(d), el=r2(el), elp=de(round(-el, 2)),
                  a1A=f'$A = \\frac{{(b - a)^2}}{{2 \\tan(\\alpha)}} \\approx {r1(area)}$ m²', a1B=f'$A = \\frac{{(b - a)^2 \\cdot \\tan(\\alpha)}}{{2}} \\approx {r1(ba ** 2 * math.tan(math.radians(al)) / 2)}$ m²',
                  a1C=f'$A = \\frac{{(b - a)^2}}{{\\tan(\\alpha)}} \\approx {r1(2 * area)}$ m²', a1D=f'$A = \\frac{{(b - a)^2 \\cdot \\sin(\\alpha)}}{{2}} \\approx {r1(ba ** 2 * math.sin(math.radians(al)) / 2)}$ m²',
                  b1A=f'$i\' \\approx {dm(ip)} \\%$; letzte Annuität € {et(La)}', b1B=f'$i\' \\approx {dm(ip)} \\%$; letzte Annuität € {et(Rn)}',
                  b1C=f'$i\' \\approx {r2(Z / Rn * 100)} \\%$; letzte Annuität € {et(Rn * (1 + Z / Rn))}', b1D=f'$i\' \\approx {dm(ip)} \\%$; letzte Annuität € {et(A_)}',
                  c1A=f'$p_N(x) = -{r2(k)} x + {r2(d)}$; $\\varepsilon \\approx {r2(el)}$', c1B=f'$p_N(x) = -{r2(k)} x + {r2(d)}$; $\\varepsilon \\approx {r2(1 / el)}$',
                  c1C=f'$p_N(x) = -{r2(pe / xe)} x + {r2(2 * pe)}$; $\\varepsilon \\approx -1$', c1D=f'$p_N(x) = -{r2(d / xe)} x + {r2(d)}$; $\\varepsilon \\approx {r2(el)}$'))
T.write(V)
