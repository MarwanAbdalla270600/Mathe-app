"""Altmatura BHS, Haupttermin 2019 (2019-PT1) – Teil B: HUM (Betonrohre, Küchenkauf) und HTL (Gastwirtschaft, Boule,
Hängematten). Ablesen aus Grafiken wird durch Angaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, roots, gauss, zq, Phi, r0, r1, r2, r3, r4

seed(19011)


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


# ---------------------------------------------------------------- HUM 6 Betonrohre
T = Alt('bhs-2019-PT1-B-HUM-betonrohre', 'betonrohre-preisfunktion-kostenfunktion', 'Betonrohre: Preisfunktion, Gewinn und Kostenfunktion', ['teil b', 'preisfunktion', 'gewinnfunktion', 'gleichungssystem', 'normalverteilung'],
        grade=12, diff=3, mins=30)
T.context = 'Ein Unternehmen stellt verschiedene Modelle von Betonrohren her.'
T.mc('a1', 'B-HUM 4.2', 'Die lineare Preisfunktion der Nachfrage für Modell A hat den Höchstpreis € [[o.hp]] und die Sättigungsmenge [[o.smt]] Stück. Wie viele Rohre werden bei einem Preis von € [[o.p]] nachgefragt?',
     '$p(x) = [[o.hp]] - [[o.k]] x$.', '$p(x) = [[o.hp]] - [[o.k]] x$; pro zusätzlichem Stück sinkt der Preis um € [[o.kt]]; bei € [[o.p]] werden [[o.xp]] Stück nachgefragt.')
T.mc('b1', 'B-HUM 4.2', 'Für die kubische Gewinnfunktion $G$ von Modell B: Welche Gleichungen beschreiben „Break-even-Point bei [[o.b]] ME“ und „Gewinnmaximum bei [[o.b]] ME“?', 'Break-even: Gewinn null; Maximum: Ableitung null.',
     'Break-even: $G([[o.b]]) = 0$; Maximum: $G\'([[o.b]]) = 0$')
T.mc('c1', 'B-HUM 4.1', 'Für $K(x) = a x^3 + b x^2 + c x + d$ (Modell C) gilt: Fixkosten [[o.F]] GE, $K([[o.x1]]) = [[o.K1]]$ GE, $K\'([[o.x2]]) = [[o.G2]]$ GE/ME, Stückkosten bei [[o.x3]] ME: [[o.S3]] GE/ME. Welche Koeffizienten ergeben sich?',
     'Vier Gleichungen; Stückkosten: $K([[o.x3]]) = [[o.S3]] \\cdot [[o.x3]]$.', '$a \\approx [[o.a]]$, $b \\approx [[o.bb]]$, $c \\approx [[o.c]]$, $d = [[o.F]]$')
T.mc('d1', 'B-HUM 5.2', 'Der Durchmesser (Modell D) ist normalverteilt mit $\\mu = [[o.mu]]$ mm; bei $[[o.pp]] \\%$ der Rohre ist er kleiner als $[[o.xd]]$ mm. Wie groß ist $\\sigma$?', '$\\sigma = \\frac{x - \\mu}{z}$.', '$\\sigma \\approx [[o.sg]]$ mm')
V = []
for (hp, sm, p), b, (F, x1, K1, x2, G2, x3, S3), (mu, pp, xd) in grid([(60, 3000, 32), (50, 2500, 30), (80, 4000, 44), (40, 2000, 25)], [200, 150, 120, 250],
                                                                    [(150, 20, 530, 10, 17, 30, 22), (100, 10, 300, 5, 18, 20, 16), (200, 15, 500, 10, 14, 25, 20), (120, 20, 480, 8, 15, 30, 19)],
                                                                    [(100, 3, 98), (80, 2, 79), (120, 5, 118), (60, 1, 59.5)]):
    k = hp / sm
    xp = (hp - p) / k
    a, bb, c = gauss([[x1 ** 3, x1 ** 2, x1], [3 * x2 ** 2, 2 * x2, 1], [x3 ** 3, x3 ** 2, x3]], [K1 - F, G2, S3 * x3 - F])
    sg = (xd - mu) / zq(pp / 100)
    w = gauss([[x1 ** 3, x1 ** 2, x1], [3 * x2 ** 2, 2 * x2, 1], [x3 ** 3, x3 ** 2, x3]], [K1 - F, G2, S3 - F])
    V.append(dict(hp=hp, smt=et(sm, 0), p=p, k=dm(k), kt=de(k), xp=round(xp), b=b, F=F, x1=x1, K1=K1, x2=x2, G2=G2, x3=x3, S3=S3, a=r4(a), bb=r4(bb), c=r4(c), mu=mu, pp=pp, xd=dm(xd), sg=r3(sg),
                  a1A=f'${round(xp)}$ Stück', a1B=f'${round(p / k)}$ Stück', a1C=f'${round(xp / 2)}$ Stück', a1D=f'${round(sm - p)}$ Stück',
                  b1A=f'$G({b}) = 0$ bzw. $G\'({b}) = 0$', b1B=f'$G\'({b}) = 0$ bzw. $G({b}) = 0$', b1C=f'$G(0) = {b}$ bzw. $G\'({b}) = 0$', b1D=f'$G({b}) = 0$ bzw. $G\'\'({b}) = 0$',
                  c1A=f'$a \\approx {r4(a)}$, $b \\approx {r4(bb)}$, $c \\approx {r4(c)}$', c1B=f'$a \\approx {r4(-a)}$, $b \\approx {r4(-bb)}$, $c \\approx {r4(c)}$',
                  c1C=f'$a \\approx {r4(w[0])}$, $b \\approx {r4(w[1])}$, $c \\approx {r4(w[2])}$',
                  c1D=f'$a \\approx {r4(a)}$, $b \\approx {r4(bb)}$, $c = {G2}$',
                  d1A=f'$\\approx {r3(sg)}$ mm', d1B=f'$\\approx {r3(-sg)}$ mm' if sg < 0 else f'$\\approx {r3(sg * 2)}$ mm', d1C=f'$\\approx {r3((mu - xd) / zq(1 - pp / 200))}$ mm', d1D=f'$\\approx {r3((mu - xd) / 2)}$ mm'))
T.write(V)

# ---------------------------------------------------------------- HUM 7 Küchenkauf
T = Alt('bhs-2019-PT1-B-HUM-küchenkauf', 'kuechenkauf-sparbuch-semesterraten', 'Küchenkauf: Sparbuch, KESt und Tilgungsplan', ['teil b', 'finanzmathematik', 'kest', 'tilgungsplan', 'aequivalente-zinssaetze'],
        grade=12, diff=3, mins=25)
T.context = 'Frau Tomić will eine neue Küche kaufen.'
T.mc('a1', 'B-HUM 3.1', 'Sie hat vor [[o.t1]], vor [[o.t2]] und vor 1 Jahr jeweils € [[o.Et]] auf ein Sparbuch eingezahlt; jetzt sind dort € [[o.Kt]]. Wie hoch ist der Zinssatz nach KESt, und wie hoch vor Abzug von $25 \\%$ KESt?',
     '$[[o.E]] \\cdot ((1 + i)^{[[o.t1]]} + (1 + i)^{[[o.t2]]} + (1 + i)) = [[o.K]]$; vor KESt: $\\frac{i}{0{,}75}$.', 'nach KESt $\\approx [[o.i]] \\%$, vor KESt $\\approx [[o.iv]] \\%$')
T.mc('b1', 'B-HUM 3.4', 'Ein Kredit über € [[o.St]] zu $[[o.ib]] \\%$ p. a.: Am Ende des 1. Semesters werden nur die Zinsen bezahlt, danach Semesterraten von € [[o.Rt]]. Wie lautet die Zeile für Semester 2 im Tilgungsplan?',
     '$i_2 = \\sqrt{1 + i} - 1$; Zinsanteil = Restschuld · $i_2$.', '$i_2 \\approx [[o.i2]] \\%$; Zinsen $[[o.Z]]$ €, Tilgung $[[o.Tg]]$ €, Restschuld $[[o.RS]]$ €')
T.mc('b2', 'B-HUM 3.4', 'Warum führt eine Verdoppelung der Semesterrate nicht zu einer Verdoppelung des Tilgungsanteils?', 'Tilgung = Rate − Zinsen.', 'Der Zinsanteil bleibt gleich; die Tilgung wächst daher um mehr als das Doppelte.')
T.mc('c1', 'B-HUM 3.4', 'Ein Kredit über € [[o.St]] wird mit nachschüssigen Jahresraten von € [[o.Ct]] bei Jahreszinssatz $i$ zurückgezahlt. Welche Formel gibt die Restschuld nach $t$ Jahren an?',
     'Kredit aufzinsen minus Endwert der Raten.', '$S = [[o.S]] (1 + i)^t - [[o.C]] \\cdot \\frac{(1 + i)^t - 1}{i}$')
V = []
for (t1, t2, E, K), (S, ib, Rr), C in grid([(7, 4, 3000, 10000), (6, 3, 2000, 6500), (8, 5, 4000, 13000), (5, 3, 5000, 15600), (9, 4, 2500, 8200)],
                                           [(20000, 4, 2000), (15000, 3, 1500), (25000, 5, 2500), (18000, 3.5, 2000)], [3000, 2500, 2000, 4000]):
    i = solve(lambda i: E * ((1 + i) ** t1 + (1 + i) ** t2 + (1 + i)) - K, 0.00001, 0.3) * 100
    i2 = math.sqrt(1 + ib / 100) - 1
    Z = S * i2
    Tg = Rr - Z
    V.append(dict(t1=t1, t2=t2, Et=et(E, 0), Kt=et(K, 0), E=eu(E, 0), K=eu(K, 0), i=r3(i), iv=r3(i / 0.75), St=et(S, 0), ib=dm(ib), Rt=et(Rr, 0), i2=r4(i2 * 100), Z=eu(Z), Tg=eu(Tg), RS=eu(S - Tg),
                  Ct=et(C, 0), S=eu(S, 0), C=eu(C, 0),
                  a1A=f'$\\approx {r3(i)} \\%$ bzw. $\\approx {r3(i / 0.75)} \\%$', a1B=f'$\\approx {r3(i)} \\%$ bzw. $\\approx {r3(i * 1.25)} \\%$', a1C=f'$\\approx {r3(i)} \\%$ bzw. $\\approx {r3(i * 0.75)} \\%$',
                  a1D=f'$\\approx {r3((K / (3 * E) - 1) * 100 / t1)} \\%$ bzw. $\\approx {r3((K / (3 * E) - 1) * 100 / t1 / 0.75)} \\%$',
                  b1A=f'${eu(Z)}$; ${eu(Tg)}$; ${eu(S - Tg)}$', b1B=f'${eu(S * ib / 200)}$; ${eu(Rr - S * ib / 200)}$; ${eu(S - Rr + S * ib / 200)}$', b1C=f'${eu(Z)}$; ${eu(Rr)}$; ${eu(S - Rr)}$',
                  b1D=f'$0$; ${eu(Rr)}$; ${eu(S - Rr)}$',
                  b2A='Zinsanteil bleibt gleich', b2B='Zinsanteil verdoppelt sich auch', b2C='Zinssatz sinkt', b2D='Restschuld bleibt gleich',
                  c1A=f'$S = {eu(S, 0)} (1 + i)^t - {eu(C, 0)} \\cdot \\frac{{(1 + i)^t - 1}}{{i}}$', c1B=f'$S = {eu(S, 0)} (1 + i)^t - {eu(C, 0)} \\cdot t$',
                  c1C=f'$S = {eu(S, 0)} - {eu(C, 0)} \\cdot \\frac{{(1 + i)^t - 1}}{{i}}$', c1D=f'$S = {eu(S, 0)} (1 + i)^t - {eu(C, 0)} \\cdot \\frac{{1 - (1 + i)^{{-t}}}}{{i}}$'))
T.write(V)

# ---------------------------------------------------------------- HTL 6 Gastwirtschaft
T = Alt('bhs-2019-PT1-B-HTL-gastwirtschaft', 'gastwirtschaft-abfuellung-bierglas', 'Gastwirtschaft: Abfüllmengen und Weizenbierglas', ['teil b', 'normalverteilung', 'streubereich', 'rotationskoerper', 'extremstelle'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Weizenbierglas entsteht durch Rotation von $g(x) = -0{,}00108 x^3 + 0{,}046 x^2 - 0{,}4367 x + 3$ ($2 \\le x \\le 25$, Angaben in cm) um die $x$-Achse.'
T.mc('a1', 'B-HTL 5.3', 'Die Füllmenge einer Abfüllanlage ist normalverteilt mit $\\mu = [[o.mu]]$ ml und $\\sigma = [[o.sg]]$ ml. In welchem symmetrischen Bereich liegen [[o.pp]] % der Mittelwerte von Stichproben mit $n = [[o.n]]$?',
     '$\\mu \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$.', '$\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$ ml')
T.mc('a2', 'B-HTL 5.3', 'Warum ist das Maximum der Dichtefunktion der Stichprobenmittelwerte für $n = [[o.n2]]$ kleiner als für $n = [[o.n]]$?', 'Standardabweichung $\\frac{\\sigma}{\\sqrt{n}}$.',
     'Für kleineres $n$ ist die Standardabweichung größer; die Fläche bleibt 1, also ist die Kurve breiter und niedriger.')
T.mc('b1', 'B-HTL 4.7', 'Wie groß sind der kleinste Innendurchmesser und das Füllvolumen des Glases?', 'Lokales Minimum von $g$ über $g\'(x) = 0$; $V = \\pi \\int_2^{25} g(x)^2 \\, dx$.',
     'Minimum bei $x \\approx [[o.xm]]$: Durchmesser $\\approx [[o.dm]]$ cm; $V \\approx [[o.VL]]$ L')
g = lambda x: -0.00108 * x ** 3 + 0.046 * x ** 2 - 0.4367 * x + 3
xm = solve(lambda x: -0.00324 * x * x + 0.092 * x - 0.4367, 2, 14)
Vol = math.pi * simpson(lambda x: g(x) ** 2, 2, 25) / 1000
V = []
for (mu, sg), n, pp, n2 in grid([(500, 4.5), (330, 3), (1000, 6), (250, 2.5), (750, 5)], [10, 12, 16, 20], [99, 95, 90], [4, 5]):
    z = zq(0.5 + pp / 200)
    se = sg / math.sqrt(n)
    V.append(dict(mu=mu, sg=dm(sg), n=n, pp=pp, n2=n2, lo=r2(mu - z * se), hi=r2(mu + z * se), xm=r2(xm), dm=r3(2 * g(xm)), VL=r3(Vol),
                  a1A=f'$[{r2(mu - z * se)}; {r2(mu + z * se)}]$', a1B=f'$[{r2(mu - z * sg)}; {r2(mu + z * sg)}]$', a1C=f'$[{r2(mu - zq(pp / 100) * se)}; {r2(mu + zq(pp / 100) * se)}]$',
                  a1D=f'$[{r2(mu - z * sg / n)}; {r2(mu + z * sg / n)}]$',
                  a2A='größere Standardabweichung, breiter und flacher', a2B='kleinere Standardabweichung, schmaler', a2C='anderer Erwartungswert', a2D='kleinere Fläche unter der Kurve',
                  b1A=f'$\\approx {r3(2 * g(xm))}$ cm; $\\approx {r3(Vol)}$ L', b1B=f'$\\approx {r3(g(xm))}$ cm; $\\approx {r3(Vol)}$ L', b1C=f'$\\approx {r3(2 * g(xm))}$ cm; $\\approx {r3(Vol * 1000 / math.pi / 1000)}$ L',
                  b1D=f'$\\approx {r3(2 * g(2))}$ cm; $\\approx {r3(Vol)}$ L'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Boule
T = Alt('bhs-2019-PT1-B-HTL-boule', 'boule-wurfparabel-vektoren', 'Boule: Wurfparabel, Aufprallwinkel und Vektoren', ['teil b', 'quadratische-funktion', 'ableitung', 'vektoren', 'boxplot'],
        grade=11, diff=3, mins=25)
T.context = 'Die Flugbahn einer Boule-Kugel ist $f(x) = -[[o.a]] x^2 + [[o.b]] x + [[o.c]]$ ($x$, $f(x)$ in m).'
T.mc('a1', 'B-HTL 3.3', 'Was bedeutet $[[o.c]]$, wie groß ist die Wurfweite $w$, und unter welchem Winkel $\\alpha$ trifft die Kugel auf?', '$f(w) = 0$; $\\tan \\alpha = |f\'(w)|$.',
     'Abwurfhöhe $[[o.c]]$ m; $w \\approx [[o.w]]$ m; $\\alpha \\approx [[o.al]]°$')
T.mc('b1', 'B-HTL 2.2', 'Auf einem Luftbild liegen $A = ([[o.Ax]] \\mid [[o.Ay]])$, $B = ([[o.Bx]] \\mid [[o.By]])$ und $Z = ([[o.Zx]] \\mid [[o.Zy]])$ (in cm). Die Kugel in $A$ rollt [[o.d]] cm in Richtung $B$. Wo liegt sie dann, und wie lang ist $\\overline{BZ}$?',
     '$A + [[o.d]] \\cdot \\vec{e}_{AB}$.', 'neue Position $\\approx ([[o.Px]] \\mid [[o.Py]])$; $\\overline{BZ} \\approx [[o.BZ]]$ cm')
T.mc('c1', 'A5 5.5', 'Ein Boxplot der Konzentrationszeiten hat Minimum [[o.mn]] s, unteres Quartil [[o.q1]] s, Median [[o.md]] s, oberes Quartil [[o.q3]] s und Maximum [[o.mx]] s. Wie groß ist der Interquartilsabstand?',
     '$q_3 - q_1$.', '[[o.iq]] s')
V = []
for (a, b, c), (A, B, Z, d), (mn, q1, md, q3, mx) in grid([(0.0959, 0.767, 1.1), (0.1, 0.8, 1), (0.12, 0.9, 0.9), (0.08, 0.6, 1.2), (0.11, 0.7, 1.05)],
                                                         [((2, 10), (17, 6), (4, 1), 3), ((1, 3), (13, 8), (6, 12), 4), ((5, 2), (20, 10), (8, 9), 5), ((3, 12), (15, 3), (10, 11), 2)],
                                                         [(8, 10, 12, 15, 20), (7, 9, 11, 13, 21), (9, 11, 14, 17, 19), (8, 12, 13, 16, 18)]):
    w = (b + math.sqrt(b * b + 4 * a * c)) / (2 * a)
    al = math.degrees(math.atan(abs(-2 * a * w + b)))
    L = math.dist(A, B)
    P = (A[0] + d * (B[0] - A[0]) / L, A[1] + d * (B[1] - A[1]) / L)
    BZ = math.dist(B, Z)
    V.append(dict(a=dm(a), b=dm(b), c=dm(c), w=r2(w), al=r2(al), Ax=A[0], Ay=A[1], Bx=B[0], By=B[1], Zx=Z[0], Zy=Z[1], d=d, Px=r2(P[0]), Py=r2(P[1]), BZ=r2(BZ), mn=mn, q1=q1, md=md, q3=q3, mx=mx, iq=q3 - q1,
                  a1A=f'$w \\approx {r2(w)}$ m; $\\alpha \\approx {r2(al)}°$', a1B=f'$w \\approx {r2(b / (2 * a))}$ m; $\\alpha \\approx {r2(al)}°$', a1C=f'$w \\approx {r2(w)}$ m; $\\alpha \\approx {r2(90 - al)}°$',
                  a1D=f'$w \\approx {r2(w)}$ m; $\\alpha \\approx {r2(math.degrees(math.atan(b)))}°$',
                  b1A=f'$({r2(P[0])} \\mid {r2(P[1])})$; ${r2(BZ)}$', b1B=f'$({A[0] + d} \\mid {A[1] + d})$; ${r2(BZ)}$', b1C=f'$({r2(B[0] - d * (B[0] - A[0]) / L)} \\mid {r2(B[1] - d * (B[1] - A[1]) / L)})$; ${r2(BZ)}$',
                  b1D=f'$({r2(P[0])} \\mid {r2(P[1])})$; ${r2(abs(B[0] - Z[0]) + abs(B[1] - Z[1]))}$',
                  c1A=f'${q3 - q1}$ s', c1B=f'${mx - mn}$ s', c1C=f'${q3 - md}$ s' if q3 - md != q3 - q1 else f'${md - mn}$ s', c1D=f'${md}$ s'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Hängematten
T = Alt('bhs-2019-PT1-B-HTL-hängematten', 'haengematten-parabel-kraefte', 'Hängematten: Durchhang, Kräftezerlegung und Seilbelastbarkeit', ['teil b', 'quadratische-funktion', 'sinussatz', 'kraefte', 'normalverteilung'],
        grade=11, diff=3, mins=20)
T.context = 'Eine Hängematte hängt zwischen zwei gleich hohen Befestigungspunkten.'
T.mc('a1', 'B-HTL 3.2', 'Die Befestigungspunkte liegen $[[o.hA]]$ m über dem Boden und $[[o.sp]]$ m voneinander entfernt, der tiefste Punkt liegt $[[o.hB]]$ m über dem Boden. Für $h(x) = a x^2 + c$ (Scheitel auf der $y$-Achse): Wie groß ist $a$?',
     '$h(\\frac{[[o.sp]]}{2}) = [[o.hA]]$.', '$a \\approx [[o.a]]$')
T.mc('b1', 'B-HTL 2.1', 'Eine Kraft von $[[o.F]]$ N wird in $F_1$ und $F_2$ zerlegt; im Kräftedreieck liegt $\\alpha_2 = [[o.a2]]°$ gegenüber $F_1$ und $180° - \\alpha_1 - \\alpha_2$ ($\\alpha_1 = [[o.a1]]°$) gegenüber $F$. Wie groß ist $|F_1|$?',
     'Sinussatz.', '$|F_1| = \\frac{[[o.F]] \\sin([[o.a2]]°)}{\\sin([[o.g]]°)} \\approx [[o.F1]]$ N')
T.mc('c1', 'B-HTL 5.2', 'Die Belastbarkeit von Seilen ist normalverteilt mit $\\sigma = [[o.sg]]$ N. Auf welchen Erwartungswert muss die Maschine eingestellt werden, damit nur $[[o.pm]]$ ‰ der Seile weniger als [[o.xg]] N aushalten?',
     '$\\mu = x - z \\cdot \\sigma$ mit $z = [[o.z]]$.', '$\\mu \\approx [[o.mu]]$ N')
V = []
for (hA, sp, hB), (F, a1, a2), (sg, pm, xg) in grid([(1.3, 4.2, 0.28), (1.4, 4, 0.4), (1.2, 3.6, 0.35), (1.5, 4.4, 0.5), (1.35, 3.8, 0.3)], [(800, 50, 75), (700, 55, 70), (900, 45, 80), (600, 60, 65)],
                                                 [(50, 1, 1000), (40, 2, 900), (60, 5, 1100), (30, 1, 800)]):
    a = (hA - hB) / (sp / 2) ** 2
    gg = 180 - a1 - a2
    F1 = F * math.sin(math.radians(a2)) / math.sin(math.radians(gg))
    z = zq(pm / 1000)
    mu = xg - z * sg
    V.append(dict(hA=dm(hA), sp=dm(sp), hB=dm(hB), a=r4(a), F=F, a1=a1, a2=a2, g=gg, F1=r0(F1), sg=sg, pm=pm, xg=xg, z=r3(z), mu=r1(mu),
                  a1A=f'$a \\approx {r4(a)}$', a1B=f'$a \\approx {r4((hA - hB) / sp ** 2)}$', a1C=f'$a \\approx {r4(hA / (sp / 2) ** 2)}$', a1D=f'$a \\approx {r4((hA - hB) / (sp / 2))}$',
                  b1A=f'$\\approx {r0(F1)}$ N', b1B=f'$\\approx {r0(F * math.sin(math.radians(a1)) / math.sin(math.radians(gg)))}$ N', b1C=f'$\\approx {r0(F * math.sin(math.radians(a2)))}$ N',
                  b1D=f'$\\approx {r0(F / math.sin(math.radians(gg)))}$ N',
                  c1A=f'$\\approx {r1(mu)}$ N', c1B=f'$\\approx {r1(xg + z * sg)}$ N', c1C=f'$\\approx {r1(xg - zq(pm / 100) * sg)}$ N', c1D=f'$\\approx {r1(xg + 3 * sg)}$ N' if abs(3 + z) > 0.05 else f'$\\approx {r1(xg + 2 * sg)}$ N'))
T.write(V)
