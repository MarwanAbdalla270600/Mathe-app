"""Altmatura BHS 2026-PT2 (Nebentermin 1, September 2026) – Teil B: HUM (Sparbücher, Autolacke, Veranstaltungen) und
HTL (Stahl, Bushaltestelle, Dosenspitzer, Induktion, Küchengeräte). Zeichen- und Ableseteile werden umgedeutet."""
import math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, roots, gauss, zq, Phi, linreg, r0, r1, r2, r3, r4

seed(26026)


def vec(*c):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(dm(round(x, 4)) for x in c) + ' \\end{pmatrix}'


def pt(*c):
    return '(' + ' \\mid '.join(dm(round(x, 4)) for x in c) + ')'


def iv(lo, hi, f=r2):
    return f'$\\lbrack {f(lo)}; {f(hi)} \\rbrack$'


def eur(x):
    return '€ ' + et(x)


def poly(R_, q, ex):
    return ' + '.join((f'{R_} \\cdot q^{{{e}}}' if e > 1 else (f'{R_} \\cdot q' if e == 1 else R_)) for e in ex)


# ---------------------------------------------------------------- HUM 7 Sparbücher (2026-PT2)
T = Alt('bhs-2026-PT2-B-HUM-sparbücher', 'sparbuecher-rente-zinssatz-zeitachse', 'Sparbücher: Ratensparen, Äquivalenz und Zinssatz einer Rente',
        ['teil b', 'rentenrechnung', 'endwert', 'barwert', 'zinssatz', 'zeitachse'], grade=12, diff=3, mins=25)
T.context = 'Sparbücher werden vereinfacht ohne Gebühren und Steuern betrachtet.'
T.mc('a1', 'B-HUM 3.2', 'Am Ende jedes Monats werden [[o.Rt]] eingezahlt, der Zinssatz beträgt [[o.it]] % p.m. Mit der wievielten Einzahlung wird erstmals ein Guthaben von [[o.St]] überschritten?',
     '$[[o.S]] = [[o.R]] \\cdot \\frac{q^n - 1}{q - 1}$ mit $q = [[o.q]]$ lösen und aufrunden.', 'Mit der [[o.n]]. Einzahlung')
T.mc('a2', 'B-HUM 3.2', 'Es werden insgesamt [[o.N]]-mal [[o.Rt]] eingezahlt. Wie groß ist das Guthaben $X$ unmittelbar nach der letzten Einzahlung, und welche einmalige Einzahlung zum Zeitpunkt der [[o.M]]. Einzahlung ist dazu gleichwertig?',
     '$X = [[o.R]] \\cdot \\frac{q^{[[o.N]]} - 1}{q - 1}$; abzinsen um $[[o.NM]]$ Monate.', '$X \\approx$ [[o.Xt]]; gleichwertig $\\approx$ [[o.Yt]]')
T.mc('c1', 'B-HUM 3.2', 'Zu Jahresbeginn werden [[o.Bt]] eingelegt; danach wird [[o.ny]]-mal am Ende jedes Jahres [[o.At]] abgehoben, dann ist das Guthaben aufgebraucht. Wie hoch ist der Jahreszinssatz?',
     '$[[o.B]] = [[o.A]] \\cdot \\frac{q^{[[o.ny]]} - 1}{q - 1} \\cdot \\frac{1}{q^{[[o.ny]]}}$ mit Technologie lösen.', '$i \\approx [[o.ic]] \\%$')
T.mc('d1', 'B-HUM 3.1', 'Auf ein Sparbuch wird der Betrag $R$ zu den Zeitpunkten [[o.ts]] (in Jahren) eingezahlt. Welche Formel gibt den Wert $E$ aller Einzahlungen zum Zeitpunkt [[o.te]] an ($q$ … jährlicher Aufzinsungsfaktor)?',
     'Jede Zahlung zum Zeitpunkt $t$ wird $[[o.te]] - t$ Jahre aufgezinst.', '$E = [[o.Ef]]$')
PAYS = [((1, 3, 4), 5), ((0, 2, 3), 5), ((1, 2, 4), 6), ((0, 1, 3), 4), ((2, 3, 5), 6), ((0, 3, 4), 6)]
V = []
for (Rm, im, S), (N, M), (B, A, ny), (ts, te) in grid([(100, 0.1, 5000), (150, 0.2, 6000), (200, 0.15, 10000), (80, 0.25, 3000), (120, 0.1, 4000)], [(100, 50), (80, 40), (120, 60), (60, 30)],
                                                      [(50000, 6000, 10), (30000, 4000, 9), (80000, 9000, 12), (20000, 2500, 10)], PAYS):
    q = 1 + im / 100
    n = math.ceil(math.log(1 + S * (q - 1) / Rm) / math.log(q))
    X = Rm * (q ** N - 1) / (q - 1)
    Y = X / q ** (N - M)
    qc = solve(lambda x: A * (x ** ny - 1) / (x - 1) / x ** ny - B, 1.000001, 1.5)
    ex = [te - t for t in ts]
    exB = [te - t + 1 for t in ts]
    exC = [te - t - 1 for t in ts]
    alt_ts = tuple(sorted({te - 1 - t for t in ts} - {te}))
    V.append(dict(R=Rm, Rt=eur(Rm), it=de(im), q=dm(q), S=S, St=eur(S), n=n, N=N, M=M, NM=N - M, Xt=eur(X), Yt=eur(Y), B=B, A=A, Bt=eur(B), At=eur(A), ny=ny, ic=r2((qc - 1) * 100),
                  ts=', '.join(map(str, ts)), te=te, Ef=poly('R', 'q', ex),
                  a1A=f'Mit der {n}. Einzahlung', a1B=f'Mit der {n - 1}. Einzahlung', a1C=f'Mit der {math.ceil(S / Rm)}. Einzahlung' if math.ceil(S / Rm) not in (n, n - 1, n + 2) else f'Mit der {n + 5}. Einzahlung', a1D=f'Mit der {n + 2}. Einzahlung',
                  a2A=f'$X \\approx$ {eur(X)}; {eur(Y)}', a2B=f'$X \\approx$ {eur(X)}; {eur(X / q ** N)}', a2C=f'$X \\approx$ {eur(Rm * N)}; {eur(Rm * N / q ** (N - M))}', a2D=f'$X \\approx$ {eur(X * q)}; {eur(X * q / q ** (N - M))}',
                  c1A=f'$\\approx {r2((qc - 1) * 100)} \\%$', c1B=f'$\\approx {r2((A * ny / B - 1) * 100)} \\%$', c1C=f'$\\approx {r2((A * ny - B) / B / ny * 100 * 2)} \\%$' if abs((A * ny - B) / B / ny * 200 - (qc - 1) * 100) > 0.05 else '$\\approx 1 \\%$',
                  c1D=f'$\\approx {r2(A / B * 100)} \\%$',
                  d1A=f'$E = {poly("R", "q", ex)}$', d1B=f'$E = {poly("R", "q", exB)}$', d1C=f'$E = {poly("R", "q", exC)}$', d1D=f'$E = {poly("R", "q", sorted(ts, reverse=True))}$' if sorted(ts, reverse=True) != ex else f'$E = {poly("R", "q", [e + 2 for e in ex])}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Autolacke (2026-PT2)
T = Alt('bhs-2026-PT2-B-HUM-autolacke', 'autolacke-preisfunktion-gewinnfunktion', 'Autolacke: Preisfunktion, Erlösmaximum und kubische Gewinnfunktion',
        ['teil b', 'preisfunktion', 'erloesfunktion', 'gewinnfunktion', 'gleichungssystem', 'preisuntergrenze'], grade=12, diff=3, mins=25)
T.context = 'Ein Betrieb stellt Autolacke her ($x$ … Menge in L, Beträge in €).'
T.mc('a1', ['B-HUM 4.1', 'B-HAK 4.1'], 'Es gilt $E(x) = -[[o.e2]] x^2 + [[o.e1]] x$. Wie lautet die Preisfunktion der Nachfrage, und bei welchem Preis ist der Erlös maximal?', '$p(x) = \\frac{E(x)}{x}$; $E\'(x) = 0$.',
     '$p(x) = -[[o.e2]] x + [[o.e1]]$; Preis [[o.pm]] €/L')
T.mc('b1', ['B-HUM 4.1', 'B-HAK 4.1'], 'Eine lineare Preisfunktion der Nachfrage hat den Höchstpreis $p_H$ und die Sättigungsmenge $x_S$. Welche Gleichung trifft auf jeden Fall zu?', 'Gerade durch $(0 \\mid p_H)$ und $(x_S \\mid 0)$.',
     '$p(x) = -\\frac{p_H}{x_S} \\cdot x + p_H$')
T.mc('c1', ['B-HUM 4.3', 'B-HAK 4.3'], 'Die Graphen von $K\'$ und $\\overline{K}$ sind gegeben. Wo liest man die langfristige Preisuntergrenze bzw. die Kostenkehre ab?', 'Betriebsoptimum: Minimum von $\\overline{K}$ (dort schneidet $K\'$); Kostenkehre: Minimum von $K\'$.',
     'Langfristige Preisuntergrenze: Funktionswert im Minimum von $\\overline{K}$; Kostenkehre: Stelle des Minimums von $K\'$')
T.mc('d1', ['B-HUM 4.1', 'B-HAK 4.1'], 'Für $G(x) = a x^3 + b x^2 + c x - [[o.F]]$ gilt: Break-even-Point bei [[o.xb]] L; der maximale Gewinn [[o.Gmt]] wird bei [[o.xm]] L erzielt. Wie lauten $a$, $b$ und $c$?',
     '$G([[o.xb]]) = 0$, $G([[o.xm]]) = [[o.Gm]]$, $G\'([[o.xm]]) = 0$.', '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c \\approx [[o.c]]$')
V = []
for (e2, e1), (F, xb, xm, Gm) in grid([(0.2, 120), (0.25, 100), (0.1, 80), (0.4, 160), (0.5, 90), (0.15, 75)], [(3000, 50, 100, 2500), (2000, 40, 90, 1800), (4000, 60, 120, 3000), (2500, 30, 80, 2200), (5000, 70, 140, 4000)]):
    a, b, c = gauss([[xb ** 3, xb ** 2, xb], [xm ** 3, xm ** 2, xm], [3 * xm ** 2, 2 * xm, 1]], [F, Gm + F, 0])
    a2_, b2_, c2_ = gauss([[xb ** 3, xb ** 2, xb], [xm ** 3, xm ** 2, xm], [3 * xm ** 2, 2 * xm, 1]], [0, Gm, 0])
    V.append(dict(e2=dm(e2), e1=e1, pm=de(e1 / 2), F=F, xb=xb, xm=xm, Gm=Gm, Gmt=eur(Gm), a=r4(a) if abs(a) > 0.001 else dm(round(a, 6)), b=r4(b), c=r4(c),
                  a1A=f'$p(x) = -{dm(e2)} x + {e1}$; {de(e1 / 2)} €/L', a1B=f'$p(x) = -{dm(e2)} x + {e1}$; {de(e1 / (2 * e2))} €/L',
                  a1C=f'$p(x) = -{dm(2 * e2)} x + {e1}$; {de(e1 / 2)} €/L', a1D=f'$p(x) = -{dm(e2)} x + {e1}$; {de(e1 / 4)} €/L',
                  b1A='$p(x) = -\\frac{p_H}{x_S} \\cdot x + p_H$', b1B='$p(x) = \\frac{p_H}{x_S} \\cdot x + p_H$', b1C='$p(x) = -\\frac{x_S}{p_H} \\cdot x + p_H$', b1D='$p(x) = -\\frac{p_H}{x_S} \\cdot x + x_S$',
                  c1A='Langfristige Preisuntergrenze: Funktionswert im Minimum von $\\overline{K}$; Kostenkehre: Stelle des Minimums von $K\'$',
                  c1B='Langfristige Preisuntergrenze: Funktionswert im Minimum von $K\'$; Kostenkehre: Stelle des Minimums von $\\overline{K}$',
                  c1C='Langfristige Preisuntergrenze: Stelle des Minimums von $\\overline{K}$; Kostenkehre: Funktionswert im Minimum von $K\'$',
                  c1D='Langfristige Preisuntergrenze: Funktionswert im Minimum von $\\overline{K}$; Kostenkehre: Stelle des Minimums von $\\overline{K}$',
                  d1A=f'$a \\approx {r4(a) if abs(a) > 0.001 else dm(round(a, 6))}$, $b \\approx {r4(b)}$, $c \\approx {r4(c)}$', d1B=f'$a \\approx {r4(a2_) if abs(a2_) > 0.001 else dm(round(a2_, 6))}$, $b \\approx {r4(b2_)}$, $c \\approx {r4(c2_)}$',
                  d1C=f'$a \\approx {r4(-a) if abs(a) > 0.001 else dm(round(-a, 6))}$, $b \\approx {r4(-b)}$, $c \\approx {r4(-c)}$', d1D=f'$a \\approx {r4(a) if abs(a) > 0.001 else dm(round(a, 6))}$, $b \\approx {r4(c)}$, $c \\approx {r4(b)}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 9 Veranstaltungen (2026-PT2)
T = Alt('bhs-2026-PT2-B-HUM-veranstaltungen', 'veranstaltungen-lineare-optimierung', 'Veranstaltungen: Ungleichungen und lineare Optimierung beim Kartenverkauf',
        ['teil b', 'ungleichungen', 'lineare-optimierung', 'zielfunktion', 'loesungsbereich'], grade=11, diff=2, mins=20)
T.context = '$x$ … Anzahl der verkauften Sitzplatzkarten, $y$ … Anzahl der verkauften Stehplatzkarten.'
T.mc('a1', 'B-HUM 2.1', 'Eine Sitzplatzkarte kostet $a$ Euro, eine Stehplatzkarte [[o.d]] Euro weniger. Der Verein will mindestens [[o.Mt]] Euro einnehmen. Welche Ungleichung beschreibt das?', 'Einnahmen = Preis · Anzahl, summiert.',
     '$a \\cdot x + (a - [[o.d]]) \\cdot y \\ge [[o.M]]$')
T.mc('b1', 'B-HUM 2.2', 'Der Lösungsbereich hat die Eckpunkte [[o.P1]], [[o.P2]], [[o.P3]] und [[o.P4]]. Eine Sitzplatzkarte kostet [[o.ps]] Euro, eine Stehplatzkarte [[o.pt]] Euro. In welchem Eckpunkt ist der Erlös maximal?',
     '$Z(x, y) = [[o.ps]] x + [[o.pt]] y$ in allen Eckpunkten auswerten.', '[[o.best]] mit $Z = [[o.Zb]]$ Euro')
T.mc('b2', 'B-HUM 2.2', 'Der Preis einer Stehplatzkarte bleibt [[o.pt]] Euro. Welcher Sitzplatzpreis ist mindestens notwendig, damit der maximale Erlös im Eckpunkt [[o.P3]] erzielt wird?', 'Die Zielfunktion muss in [[o.P3]] mindestens so groß sein wie in [[o.P2]].',
     'mindestens [[o.pmin]] Euro')
T.mc('c1', 'B-HUM 2.1', 'Für ein Jazzkonzert gilt I: $x + y \\le [[o.c]]$, II: $y \\ge [[o.ym]]$ und III: Es werden mindestens [[o.kt]] so viele Stehplatz- wie Sitzplatzkarten verkauft. Welche Eckpunkte hat der Lösungsbereich (mit $x \\ge 0$)?',
     'III: $y \\ge [[o.k]] x$; Schnittpunkte der Begrenzungsgeraden.', '[[o.ecks]]')
POLY = [((20, 60), (50, 50), (60, 30), (20, 30)), ((10, 50), (40, 45), (55, 20), (10, 20)), ((15, 70), (45, 60), (60, 40), (15, 40)), ((30, 80), (70, 60), (80, 35), (30, 35))]
KT = [('doppelt', 2), ('dreimal', 3), ('viermal', 4)]
V = []
for (d, M), poly_, (ps, pt_), (c, ym), (kt, k) in grid([(10, 2000), (5, 1500), (8, 3000), (12, 2500)], POLY, [(12, 10), (15, 10), (11, 9), (14, 12)], [(72, 20), (90, 15), (60, 12), (84, 18)], KT):
    P1, P2, P3, P4 = poly_
    Z = lambda P: ps * P[0] + pt_ * P[1]
    best = max(poly_, key=Z)
    if sorted(Z(P) for P in poly_)[-1] == sorted(Z(P) for P in poly_)[-2]:
        continue
    pmin = pt_ * (P2[1] - P3[1]) / (P3[0] - P2[0])
    x2 = ym / k
    x3 = c / (k + 1)
    if x2 >= x3:
        continue
    ecks = f'$(0 \\mid {ym})$, ${pt(x2, ym)}$, ${pt(x3, k * x3)}$, $(0 \\mid {c})$'
    P = lambda Q: f'$({Q[0]} \\mid {Q[1]})$'
    others = [Q for Q in poly_ if Q != best]
    V.append(dict(d=d, M=M, Mt=et(M, 0), P1=P(P1), P2=P(P2), P3=P(P3), P4=P(P4), ps=ps, pt=pt_, best=P(best), Zb=Z(best), pmin=de(round(pmin, 2)),
                  c=c, ym=ym, kt=kt, k=k, ecks=ecks,
                  a1A=f'$a \\cdot x + (a - {d}) \\cdot y \\ge {M}$', a1B=f'$a \\cdot x + (a + {d}) \\cdot y \\ge {M}$', a1C=f'$a \\cdot x + (a - {d}) \\cdot y \\le {M}$', a1D=f'$(a - {d}) \\cdot x + a \\cdot y \\ge {M}$',
                  b1A=f'{P(best)} mit $Z = {Z(best)}$ Euro', b1B=f'{P(others[0])} mit $Z = {Z(others[0])}$ Euro', b1C=f'{P(others[1])} mit $Z = {Z(others[1])}$ Euro', b1D=f'{P(others[2])} mit $Z = {Z(others[2])}$ Euro',
                  b2A=f'mindestens {de(round(pmin, 2))} Euro', b2B=f'mindestens {de(round(pt_ * (P3[0] - P2[0]) / (P2[1] - P3[1]), 2))} Euro', b2C=f'mindestens {de(round(pmin / 2, 2))} Euro', b2D=f'mindestens {de(round(pmin + pt_, 2))} Euro',
                  c1A=ecks, c1B=f'$(0 \\mid {ym})$, ${pt(ym * k, ym)}$, ${pt(c * k / (k + 1), c / (k + 1))}$, $(0 \\mid {c})$', c1C=f'$(0 \\mid {ym})$, ${pt(c - ym, ym)}$, $(0 \\mid {c})$',
                  c1D=f'$(0 \\mid 0)$, ${pt(x3, k * x3)}$, $(0 \\mid {c})$'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Stahl (2026-PT2)
T = Alt('bhs-2026-PT2-B-HTL-stahl', 'stahl-regression-vektoren-streubereich', 'Stahl: Preisindex mit Regression, Vektoren am Kran und Zufallsstreubereich',
        ['teil b', 'lineare-regression', 'vektoren', 'normalverteilung', 'zufallsstreubereich'], grade=12, diff=3, mins=25)
T.context = 'Stahl wird in vielen Bereichen verarbeitet.'
T.mc('a1', 'B-HTL 5.4', 'Der Preisindex einer Stahlsorte: [[o.tab]] ($t$ in Jahren ab Beginn [[o.y0]]). Welche Regressionsgerade ergibt sich, und wann erreicht der Index gemäß diesem Modell den Wert [[o.ziel]]?',
     'Lineare Regression mit Technologie; dann $f(t) = [[o.ziel]]$ lösen.', '$f(t) \\approx [[o.k]] t + [[o.d]]$; nach $\\approx [[o.tz]]$ Jahren')
T.mc('b1', 'B-HTL 4.5', 'Eine Stahlrolle ist ein Zylinder (Radius $R$, Breite $b$) mit zylinderförmigem Hohlraum (Radius $r$). Mit welchem Ausdruck kann das Volumen nicht berechnet werden?', '$V = (R^2 - r^2) \\pi b$.', '$(R - r)^2 \\cdot \\pi \\cdot b$')
T.mc('c1', 'B-HTL 2.3', 'An einem Kran gilt $A = [[o.A]]$, $B = [[o.B]]$, $D = [[o.D]]$. Wie lautet $E = D - \\overrightarrow{AD} + 2 \\cdot \\overrightarrow{AB}$?', '$\\overrightarrow{AD} = D - A$.', '$E = [[o.E]]$')
T.mc('d1', 'B-HTL 5.2', 'Die Zugfestigkeit ist normalverteilt mit $\\mu = [[o.mu]]$ N/mm² und $\\sigma = [[o.sg]]$ N/mm². Wie lautet der um $\\mu$ symmetrische 95-%-Zufallsstreubereich der Mittelwerte von Stichproben mit $n = [[o.n]]$, und liegt der Mittelwert [[o.xq]] N/mm² darin?',
     '$\\mu \\pm 1{,}96 \\cdot \\frac{\\sigma}{\\sqrt{n}}$.', '$[[o.SB]]$ – [[o.verd]]')
STA = [((2015, (0, 2, 3, 6), (100, 116.08, 130.15, 171.95)), 260), ((2016, (0, 1, 4, 6), (100, 104.5, 121.3, 133.8)), 180), ((2018, (0, 2, 3, 5), (100, 109.2, 118.4, 131.0)), 160),
       ((2014, (0, 3, 4, 7), (100, 112.6, 119.9, 141.5)), 200)]
V = []
for ((y0, ts, ys), ziel), (A, B, D), (mu, sg, n, xq) in grid(STA, [((0, 0), (4, 0), (0, 6)), ((1, 2), (5, 2), (1, 7)), ((0, 1), (6, 1), (2, 5)), ((2, 0), (5, 0), (2, 4)), ((1, 1), (4, 1), (3, 6))],
                                                             [(530, 15, 8, 541), (530, 15, 8, 536), (480, 12, 9, 486), (600, 20, 10, 590), (450, 10, 6, 455), (520, 18, 12, 528)]):
    k, d = linreg(ts, ys)
    tz = (ziel - d) / k
    E = tuple(D[i] - (D[i] - A[i]) + 2 * (B[i] - A[i]) for i in range(2))
    hw = 1.959964 * sg / math.sqrt(n)
    inside = mu - hw <= xq <= mu + hw
    verd = 'der Mittelwert liegt im Zufallsstreubereich' if inside else 'der Mittelwert liegt nicht im Zufallsstreubereich'
    tab = '; '.join(f'{y0 + t}: {de(y)}' for t, y in zip(ts, ys))
    k2, d2 = (ys[-1] - ys[0]) / (ts[-1] - ts[0]), ys[0]
    V.append(dict(tab=tab, y0=y0, ziel=ziel, k=r2(k), d=r2(d), tz=r1(tz), A=pt(*A), B=pt(*B), D=pt(*D), E=pt(*E), mu=mu, sg=sg, n=n, xq=xq, SB=iv(mu - hw, mu + hw)[1:-1], verd=verd,
                  a1A=f'$f(t) \\approx {r2(k)} t + {r2(d)}$; $\\approx {r1(tz)}$ Jahre', a1B=f'$f(t) \\approx {r2(k2)} t + {r2(d2)}$; $\\approx {r1((ziel - d2) / k2)}$ Jahre',
                  a1C=f'$f(t) \\approx {r2(k)} t + {r2(d)}$; $\\approx {r1(ziel / k)}$ Jahre', a1D=f'$f(t) \\approx {r2(d)} t + {r2(k)}$; $\\approx {r1((ziel - k) / d)}$ Jahre',
                  b1A='$(R - r)^2 \\cdot \\pi \\cdot b$', b1B='$(R^2 - r^2) \\cdot \\pi \\cdot b$', b1C='$R^2 \\cdot \\pi \\cdot b - r^2 \\cdot \\pi \\cdot b$', b1D='$(R - r) \\cdot (R + r) \\cdot \\pi \\cdot b$',
                  c1A=f'$E = {pt(*E)}$', c1B=f'$E = {pt(*[D[i] + (D[i] - A[i]) + 2 * (B[i] - A[i]) for i in range(2)])}$', c1C=f'$E = {pt(*[A[i] + 2 * (B[i] - A[i]) - D[i] for i in range(2)])}$',
                  c1D=f'$E = {pt(*[D[i] - (D[i] - A[i]) + (B[i] - A[i]) for i in range(2)])}$',
                  d1A=f'{iv(mu - hw, mu + hw)} – {verd}', d1B=f'{iv(mu - hw, mu + hw)} – ' + ('der Mittelwert liegt nicht im Zufallsstreubereich' if inside else 'der Mittelwert liegt im Zufallsstreubereich'),
                  d1C=f'{iv(mu - 1.959964 * sg, mu + 1.959964 * sg)} – der Mittelwert liegt im Zufallsstreubereich', d1D=f'{iv(mu - 1.959964 * sg / n, mu + 1.959964 * sg / n)} – der Mittelwert liegt nicht im Zufallsstreubereich'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Bushaltestelle (2026-PT2)
T = Alt('bhs-2026-PT2-B-HTL-bushaltestelle', 'bushaltestelle-kreissektor-bremsvorgang', 'Bushaltestelle: Bogenlänge, Kreissektor und Bremsvorgang',
        ['teil b', 'bogenlaenge', 'kreissektor', 'trigonometrie', 'beschleunigung', 'integral'], grade=12, diff=3, mins=20)
T.context = 'Die Rückwand einer Bushaltestelle wird in der Ansicht von vorne modelliert: zwischen $P$ und $Q$ ein Kreisbogen (Radius $r$, Mittelpunktswinkel $\\alpha$), zwischen $Q$ und $R$ der Graph von $f$ ($x_1 \\le x \\le x_2$).'
T.mc('a1', 'B-HTL 4.5', 'Mit welcher Formel berechnet man die Länge $L$ der äußeren Begrenzungslinie?', 'Kreisbogen $r \\pi \\frac{\\alpha}{180°}$ plus Bogenlänge des Graphen.', '$L = r \\cdot \\pi \\cdot \\frac{\\alpha}{180°} + \\int_{x_1}^{x_2} \\sqrt{1 + f\'(x)^2} \\, dx$')
T.mc('a2', 'B-HTL 2.1', 'Die Holzfläche besteht aus einem Kreissektor mit $r = [[o.r]]$ m und $\\alpha = [[o.al]]°$ sowie einem rechtwinkeligen Dreieck mit Hypotenuse $r$ und dem Winkel $[[o.be]]°$ ($= 180° - \\alpha$). Wie groß ist der Flächeninhalt?',
     'Dreieck: $\\frac{r \\sin \\beta \\cdot r \\cos \\beta}{2}$; Sektor: $r^2 \\pi \\frac{\\alpha}{360°}$.', '$\\approx [[o.Ar]]$ m²')
T.mc('b1', 'B-HTL 4.4', 'Ein Bus bremst von [[o.v0]] m/s bis zum Stillstand: von 0 s bis [[o.t1]] s mit $a_1 = [[o.a1]]$ m/s², danach bis [[o.t2]] s mit konstanter Beschleunigung $a_2$. Wie groß ist $a_2$?',
     '$v(t_2) - v(0) = \\int a(t) \\, dt = [[o.a1]] \\cdot [[o.t1]] + a_2 \\cdot [[o.dt]]$.', '$a_2 = [[o.a2]]$ m/s²')
T.mc('b2', 'B-HTL 4.4', 'Woraus bestehen das zugehörige Geschwindigkeit-Zeit- bzw. Weg-Zeit-Diagramm?', '$a < 0$ konstant: $v$ linear fallend, $s$ quadratisch mit negativer Krümmung.',
     '$v$-$t$: zwei Geradenabschnitte mit negativer Steigung; $s$-$t$: zwei Parabelabschnitte mit negativer Krümmung')
V = []
for (r, al), (v0, t1, a1, t2) in grid([(2.3, 127), (2, 120), (2.5, 130), (1.8, 135), (2.2, 110), (2.6, 125), (2.4, 115), (1.9, 140)], [(20, 4, -1.5, 8), (15, 3, -2, 6), (18, 5, -1, 9), (25, 4, -2.5, 10), (12, 2, -1.5, 5), (22, 3, -2, 7), (16, 4, -1, 8)]):
    be = 180 - al
    Ar = r * r * math.sin(math.radians(be)) * math.cos(math.radians(be)) / 2 + r * r * math.pi * al / 360
    a2 = (-v0 - a1 * t1) / (t2 - t1)
    V.append(dict(r=dm(r), al=al, be=be, Ar=r2(Ar), v0=v0, t1=t1, a1=dm(a1), t2=t2, dt=t2 - t1, a2=r2(a2),
                  a1A='$L = r \\cdot \\pi \\cdot \\frac{\\alpha}{180°} + \\int_{x_1}^{x_2} \\sqrt{1 + f\'(x)^2} \\, dx$', a1B='$L = r \\cdot \\pi \\cdot \\frac{\\alpha}{360°} + \\int_{x_1}^{x_2} \\sqrt{1 + f\'(x)^2} \\, dx$',
                  a1C='$L = r \\cdot \\pi \\cdot \\frac{\\alpha}{180°} + \\int_{x_1}^{x_2} f(x) \\, dx$', a1D='$L = r^2 \\cdot \\pi \\cdot \\frac{\\alpha}{360°} + \\int_{x_1}^{x_2} \\sqrt{1 + f(x)^2} \\, dx$',
                  a2A=f'$\\approx {r2(Ar)}$ m²', a2B=f'$\\approx {r2(r * r * math.pi * al / 360)}$ m²', a2C=f'$\\approx {r2(r * r * math.sin(math.radians(be)) * math.cos(math.radians(be)) + r * r * math.pi * al / 360)}$ m²',
                  a2D=f'$\\approx {r2(r * r * math.sin(math.radians(be)) * math.cos(math.radians(be)) / 2 + r * math.pi * al / 180)}$ m²',
                  b1A=f'$a_2 = {r2(a2)}$ m/s²', b1B=f'$a_2 = {r2((v0 - a1 * t1) / (t2 - t1))}$ m/s²' if abs((v0 - a1 * t1) / (t2 - t1) - a2) > 0.01 else '$a_2 = 0$ m/s²', b1C=f'$a_2 = {r2(-v0 / t2)}$ m/s²', b1D=f'$a_2 = {r2((-v0 - a1 * t1) / t2)}$ m/s²',
                  b2A='$v$-$t$: zwei Geradenabschnitte mit negativer Steigung; $s$-$t$: zwei Parabelabschnitte mit negativer Krümmung',
                  b2B='$v$-$t$: zwei Geradenabschnitte mit positiver Steigung; $s$-$t$: zwei Parabelabschnitte mit positiver Krümmung',
                  b2C='$v$-$t$: zwei Parabelabschnitte mit negativer Krümmung; $s$-$t$: zwei Geradenabschnitte mit negativer Steigung',
                  b2D='$v$-$t$: zwei Geradenabschnitte mit negativer Steigung; $s$-$t$: zwei Parabelabschnitte mit positiver Krümmung'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Dosenspitzer (2026-PT2)
T = Alt('bhs-2026-PT2-B-HTL-dosenspitzer', 'dosenspitzer-hyperbel-verschiebung-gewinn', 'Dosenspitzer: verschobene Hyperbel und Koeffizienten von Erlös- und Gewinnfunktion',
        ['teil b', 'gebrochen-rationale-funktion', 'verschiebung', 'erloesfunktion', 'gewinnfunktion'], grade=11, diff=2, mins=15)
T.context = 'Die Begrenzungslinie eines Dosenspitzers wird durch $f(x) = \\frac{a}{x - [[o.c]]} - [[o.d]]$ modelliert ($x$, $y$ in cm).'
T.mc('a1', 'B-HTL 3.2', 'Der Graph von $f$ schneidet die $x$-Achse bei $x = [[o.x0]]$. Wie groß ist $a$, und wie lautet $h$, dessen Graph durch Verschiebung um [[o.sx]] cm nach links und [[o.sy]] cm nach oben entsteht?',
     '$f([[o.x0]]) = 0$; links: $x + [[o.sx]]$, oben: $+ [[o.sy]]$.', '$a = [[o.a]]$; $h(x) = [[o.hf]]$')
T.mc('b1', 'B-HTL 3.2', 'Für Dosenspitzer gilt $E(x) = u x^2 + v x$ und $G(x) = r x^2 + s x + t$ (beide quadratisch), die Kostenfunktion $K$ ist linear mit positiven Fixkosten und positiven variablen Stückkosten. Welche Aussage trifft nicht zu?',
     '$G = E - K$ mit $K(x) = k x + F$.', '[[o.wrong]]')
WRONG = ['$s = v$', '$s > v$']
TRUEB = ['$u = r$', '$u < 0$', '$t < 0$', '$r < 0$', '$s < v$']
V = []
for (c, d, x0), (sx, sy), wr in grid([(2, 5, 4), (1, 4, 3), (3, 2, 5), (2, 3, 6), (1, 6, 2), (4, 5, 6)], [(1, 2), (2, 1), (1, 3), (3, 2)], WRONG):
    a = d * (x0 - c)
    hc, hd = c - sx, d - sy
    tr = R.sample([t for t in TRUEB if not (wr == '$s > v$' and t == '$s < v$')], 3)
    hcs = (f'x - {hc}' if hc > 0 else (f'x + {-hc}' if hc < 0 else 'x'))
    hds = (f' - {hd}' if hd > 0 else (f' + {-hd}' if hd < 0 else ''))
    V.append(dict(c=c, d=d, x0=x0, sx=sx, sy=sy, a=a, hc=hc, hd=hd, wrong=wr, hf=f'\\frac{{{a}}}{{{hcs}}}{hds}',
                  a1A=f'$a = {a}$; $h(x) = \\frac{{{a}}}{{{hcs}}}{hds}$', a1B=f'$a = {a}$; $h(x) = \\frac{{{a}}}{{x - {c + sx}}} - {d + sy}$',
                  a1C=f'$a = {-a}$; $h(x) = \\frac{{{-a}}}{{{hcs}}}{hds}$', a1D=f'$a = {d * (x0 + c)}$; $h(x) = \\frac{{{d * (x0 + c)}}}{{{hcs}}}{hds}$',
                  b1A=wr, b1B=tr[0], b1C=tr[1], b1D=tr[2]))
T.write(V, minv=22)

# ---------------------------------------------------------------- HTL 8 Induktion (2026-PT2)
T = Alt('bhs-2026-PT2-B-HTL-induktion', 'induktion-leiterschleife-sinus-kreuzprodukt', 'Induktion: Leiterschleife, Kreisfrequenz, induzierte Spannung und Lorentzkraft',
        ['teil b', 'winkelfunktionen', 'periodendauer', 'ableitung', 'kreuzprodukt', 'phasenverschiebung'], grade=12, diff=3, mins=20)
T.context = 'Beim Drehen einer rechteckigen Leiterschleife ($a \\times b$) in einem Magnetfeld wird Spannung induziert. Für die wirksame Fläche gilt $A_g(t) = A \\cdot \\cos(\\omega t)$.'
T.mc('a1', 'B-HTL 3.2', 'Die Leiterschleife ist um den Winkel $\\alpha$ gedreht. Wie groß ist die grau markierte (projizierte) Rechtecksfläche $F$, und was passiert mit $A_g$, wenn man $\\omega$ [[o.ft]]?',
     'Projektion: $b \\cos \\alpha$; Periodendauer $T = \\frac{2\\pi}{\\omega}$.', '$F = a \\cdot b \\cdot \\cos(\\alpha)$; [[o.per]]')
T.mc('a2', 'B-HTL 4.2', 'Es gilt $U_{ind}(t) = -k \\cdot A_g\'(t)$. Wie lautet $U_{ind}$ für $A = [[o.A]]$ und $\\omega = [[o.w]]$?', 'Kettenregel: $(\\cos(\\omega t))\' = -\\omega \\sin(\\omega t)$.', '$U_{ind}(t) = [[o.U]] \\cdot k \\cdot \\sin([[o.w]] t)$')
T.gap('b1', 'B-HTL 2.3', 'Für die Lorentzkraft gilt $\\vec{F} = q \\cdot (\\vec{v} \\times \\vec{B})$. Ergänzen Sie: $\\vec{F}$ schließt mit $\\vec{v}$ einen Winkel von (1) und mit $\\vec{B}$ einen Winkel von (2) ein.',
      'Das Kreuzprodukt steht normal auf beide Vektoren.', '(1) 90°, (2) 90°')
T.mc('c1', 'B-HTL 3.2', 'Für $U_1(t) = U \\sin(\\omega t)$ und $U_2(t) = U \\sin(\\omega t + \\varphi)$ ist der Graph von $U_2$ um $\\frac{T}{[[o.m]]}$ nach links verschoben ($T$ … Periodendauer). Wie groß ist $\\varphi$ (mit $0 < \\varphi < 2\\pi$)?',
     '$\\varphi = 2\\pi \\cdot \\frac{1}{[[o.m]]}$.', '$\\varphi = [[o.ph]]$')
FT = [('verdoppelt', 'die halbe Periodendauer'), ('halbiert', 'die doppelte Periodendauer'), ('verdreifacht', 'ein Drittel der Periodendauer')]
PER = ['die halbe Periodendauer', 'die doppelte Periodendauer', 'ein Drittel der Periodendauer', 'die doppelte Amplitude', 'die gleiche Periodendauer']
PH = {3: '\\frac{2\\pi}{3}', 4: '\\frac{\\pi}{2}', 6: '\\frac{\\pi}{3}', 8: '\\frac{\\pi}{4}', 12: '\\frac{\\pi}{6}'}
PHW = {3: '\\frac{\\pi}{3}', 4: '\\frac{\\pi}{4}', 6: '\\frac{\\pi}{6}', 8: '\\frac{\\pi}{8}', 12: '\\frac{\\pi}{12}'}
V = []
for (ft, per), (A, w), m in grid(FT, [(0.02, 60), (0.05, 100), (0.03, 314), (0.04, 120), (0.01, 200)], [3, 4, 6, 8, 12]):
    others = [p for p in PER if p != per]
    U = A * w
    V.append(dict(ft=ft, per=per, A=dm(A), w=w, U=dm(round(U, 4)), m=m, ph=PH[m],
                  a1A=f'$F = a \\cdot b \\cdot \\cos(\\alpha)$; {per}', a1B=f'$F = a \\cdot b \\cdot \\sin(\\alpha)$; {per}', a1C=f'$F = a \\cdot b \\cdot \\cos(\\alpha)$; {others[0]}', a1D=f'$F = a \\cdot b \\cdot \\cos(\\alpha)$; {others[3]}',
                  a2A=f'$U_{{ind}}(t) = {dm(round(U, 4))} \\cdot k \\cdot \\sin({w} t)$', a2B=f'$U_{{ind}}(t) = -{dm(round(U, 4))} \\cdot k \\cdot \\sin({w} t)$', a2C=f'$U_{{ind}}(t) = {dm(A)} \\cdot k \\cdot \\sin({w} t)$',
                  a2D=f'$U_{{ind}}(t) = {dm(round(A / w, 6))} \\cdot k \\cdot \\sin({w} t)$',
                  b1g1a='90°', b1g1b='0°', b1g1c='180°', b1g2a='90°', b1g2b='0°', b1g2c='180°',
                  c1A=f'${PH[m]}$', c1B=f'${PHW[m]}$', c1C=f'$-{PH[m]}$'.replace('$-', '$2\\pi - ') if True else '', c1D=f'$\\frac{{{m}}}{{2\\pi}}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Küchengeräte (2026-PT2)
T = Alt('bhs-2026-PT2-B-HTL-küchengeräte', 'kuechengeraete-wurzelfunktion-rotation-dgl', 'Küchengeräte: Wurzelfunktion, Rotationsvolumen und Sous-vide-Garen',
        ['teil b', 'wurzelfunktion', 'rotationskoerper', 'verschiebung', 'differenzialgleichung'], grade=12, diff=3, mins=25)
T.context = 'Eine Getreidemühle wird in der Ansicht von der Seite modelliert ($x$, $y$ in cm); ein Teil entsteht durch Rotation des Graphen von $f(x) = [[o.y0]] + a \\sqrt{x - [[o.x0]]}$ um die $y$-Achse.'
T.mc('a1', 'B-HTL 4.5', 'Der Graph von $f$ verläuft durch $A = ([[o.x0]] \\mid [[o.y0]])$ und $B = ([[o.xb]] \\mid [[o.yb]])$. Wie groß sind $a$ und das Volumen des Rotationskörpers zwischen $A$ und $B$?',
     '$x = \\frac{(y - [[o.y0]])^2}{a^2} + [[o.x0]]$; $V = \\pi \\int_{[[o.y0]]}^{[[o.yb]]} x^2 \\, dy$.', '$a = [[o.a]]$; $V \\approx [[o.Vr]]$ cm³')
T.mc('a2', 'B-HTL 3.2', 'Der Graph von $g$ entsteht aus $g_1(x) = b \\sqrt{x}$ durch Verschiebung um [[o.gx]] cm nach links und [[o.gy]] cm nach oben. Wie lautet $g$?', 'Links: $x + [[o.gx]]$.', '$g(x) = b \\sqrt{x + [[o.gx]]} + [[o.gy]]$')
T.mc('b1', 'B-HTL 4.7', 'Ein Steak wird im Sous-vide-Garer bei [[o.TG]] °C erwärmt; $T$ ändert sich proportional zur Differenz zu [[o.TG]] °C. Zu Beginn hat es [[o.T0]] °C, nach [[o.t1]] min [[o.T1]] °C. Wie lauten die Differenzialgleichung und $k$?',
     '$T(t) = [[o.TG]] - C e^{-k t}$; $C$ aus $T(0)$, $k$ aus $T([[o.t1]])$.', '$\\frac{dT}{dt} = k \\cdot ([[o.TG]] - T)$; $k \\approx [[o.k]]$ min⁻¹')
V = []
for (x0, y0, xb, yb), (gx, gy), (TG, T0, t1, T1) in grid([(9, 22, 10, 27), (8, 20, 10, 26), (6, 15, 7, 19), (10, 25, 12, 31), (5, 18, 6, 21)], [(9, 18), (8, 16), (6, 12), (10, 20)],
                                                         [(60, 15, 25, 55), (56, 10, 30, 52), (65, 18, 20, 58), (54, 12, 40, 52)]):
    a = (yb - y0) / math.sqrt(xb - x0)
    Vr = math.pi * ((yb - y0) ** 5 / (5 * a ** 4) + 2 * x0 * (yb - y0) ** 3 / (3 * a * a) + x0 * x0 * (yb - y0))
    Vw = math.pi * ((yb - y0) ** 3 / (3 * a * a) + x0 * (yb - y0))
    C = TG - T0
    k = -math.log((TG - T1) / C) / t1
    V.append(dict(x0=x0, y0=y0, xb=xb, yb=yb, a=r3(a), Vr=r1(Vr), gx=gx, gy=gy, TG=TG, T0=T0, t1=t1, T1=T1, k=r4(k),
                  a1A=f'$a = {r3(a)}$; $V \\approx {r1(Vr)}$ cm³', a1B=f'$a = {r3(a)}$; $V \\approx {r1(Vw)}$ cm³', a1C=f'$a = {r3(a * a)}$; $V \\approx {r1(Vr)}$ cm³',
                  a1D=f'$a = {r3(a)}$; $V \\approx {r1(math.pi * (xb * xb - x0 * x0) * (yb - y0))}$ cm³',
                  a2A=f'$g(x) = b \\sqrt{{x + {gx}}} + {gy}$', a2B=f'$g(x) = b \\sqrt{{x - {gx}}} + {gy}$', a2C=f'$g(x) = {gy} + b \\sqrt{{x - {gx}}}$' if False else f'$g(x) = b \\sqrt{{x + {gx}}} - {gy}$',
                  a2D=f'$g(x) = b \\sqrt{{x}} + {gx + gy}$',
                  b1A=f'$\\frac{{dT}}{{dt}} = k \\cdot ({TG} - T)$; $k \\approx {r4(k)}$', b1B=f'$\\frac{{dT}}{{dt}} = k \\cdot T$; $k \\approx {r4(math.log(T1 / T0) / t1)}$',
                  b1C=f'$\\frac{{dT}}{{dt}} = k \\cdot ({TG} - T)$; $k \\approx {r4((T1 - T0) / (C * t1))}$', b1D=f'$\\frac{{dT}}{{dt}} = -k \\cdot ({TG} - T)$; $k \\approx {r4(k)}$'))
T.write(V)
