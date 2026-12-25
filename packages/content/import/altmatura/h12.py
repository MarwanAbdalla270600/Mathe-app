"""Altmatura BHS, Nebentermine 2019 (2019-PT2, 2019-PT3) – Teil B: HUM (Zeitschriften, Käseproduktion, Kredit und Sparbuch)
und HTL (Brücken zwischen Gebäuden). Ablesen aus Grafiken wird durch Angaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, roots, gauss, r0, r1, r2, r3, r4

seed(19023)

# ---------------------------------------------------------------- HTL 8 Brücken zwischen Gebäuden (2019-PT2)
T = Alt('bhs-2019-PT2-B-HTL-brücken zwischen gebäuden', 'bruecken-stuetzen-parabelbogen', 'Brücken zwischen Gebäuden: Stützen, Parabelbogen und Einheitsvektor', ['teil b', 'cosinussatz', 'quadratische-funktion', 'tangente', 'vektoren'],
        grade=11, diff=3, mins=25)
T.context = 'Brücken verbinden Gebäude ($x$, $y$ in m).'
T.mc('a1', 'B-HTL 2.1', 'Eine Stütze reicht vom Fußpunkt $M = (0 \\mid 0)$ zum Punkt $A = (-[[o.h]] \\mid [[o.H]])$, eine neue Stütze von $M$ zu $D = ([[o.dx]] \\mid [[o.dy]])$. Wie lang ist $s = \\overline{MA}$, und welchen Winkel $\\alpha$ schließen die Stützen ein?',
     'Längen mit Pythagoras, dann Cosinussatz im Dreieck $AMD$.', '$s \\approx [[o.s]]$ m, $\\overline{MD} \\approx [[o.md]]$ m, $\\overline{AD} \\approx [[o.ad]]$ m $\\Rightarrow \\alpha \\approx [[o.al]]°$')
T.mc('b1', 'B-HTL 3.2', 'Ein parabelförmiger Bogen $p(x) = a x^2 + b x + c$ beginnt in $A = (0 \\mid [[o.y0]])$ und hat den Scheitel $S = ([[o.xs]] \\mid [[o.ys]])$. Wie lauten die Koeffizienten?', 'Symmetrie: auch $p([[o.L]]) = [[o.y0]]$.',
     '$a = [[o.a]]$, $b = [[o.b]]$, $c = [[o.y0]]$')
T.mc('b2', 'B-HTL 4.3', 'Die Tangente in $A$ schließt mit der senkrechten Achse den spitzen Winkel $\\beta$ ein. Wie groß ist $\\beta$?', '$\\beta = 90° - \\arctan(p\'(0))$.', '$p\'(0) = [[o.b]]$, $\\beta \\approx [[o.be]]°$')
T.mc('c1', 'B-HTL 2.2', 'Eine Lampe hängt in $L = ([[o.Lx]] \\mid [[o.Ly]])$ an einem Seil zum Punkt $B = ([[o.Bx]] \\mid [[o.By]])$. Wie lautet der Einheitsvektor von $\\overrightarrow{LB}$?', '$\\frac{\\overrightarrow{LB}}{|\\overrightarrow{LB}|}$.',
     '$\\overrightarrow{LB} = \\begin{pmatrix} [[o.vx]] \\\\ [[o.vy]] \\end{pmatrix}$, Einheitsvektor $\\approx \\begin{pmatrix} [[o.ex]] \\\\ [[o.ey]] \\end{pmatrix}$')
V = []
for (h, H, dx, dy), (y0, xs, ys), (L, B) in grid([(15, 35, 20, 15), (12, 30, 18, 10), (10, 28, 22, 12), (16, 32, 15, 20), (14, 36, 24, 14)], [(-1, 5, 2.5), (-0.5, 4, 2), (-1.5, 6, 3), (0, 5, 3.5), (-1, 3, 1.5)],
                                                [((3, 2), (9, 5)), ((4, 1), (10, 4)), ((5, 2), (11, 6)), ((2, 1), (8, 3)), ((6, 3), (10, 6))]):
    s, md = math.hypot(h, H), math.hypot(dx, dy)
    ad = math.hypot(dx + h, H - dy)
    al = math.degrees(math.acos((s * s + md * md - ad * ad) / (2 * s * md)))
    a = (y0 - ys) / xs ** 2
    b = -2 * a * xs
    be = 90 - math.degrees(math.atan(b))
    vx, vy = B[0] - L[0], B[1] - L[1]
    n = math.hypot(vx, vy)
    V.append(dict(h=h, H=H, dx=dx, dy=dy, s=r2(s), md=r2(md), ad=r2(ad), al=r2(al), y0=dm(y0), xs=xs, ys=dm(ys), L=2 * xs, a=r4(a), b=r4(b), be=r2(be), Lx=L[0], Ly=L[1], Bx=B[0], By=B[1], vx=vx, vy=vy,
                  ex=r3(vx / n), ey=r3(vy / n),
                  a1A=f'$s \\approx {r2(s)}$ m; $\\alpha \\approx {r2(al)}°$', a1B=f'$s \\approx {r2(s)}$ m; $\\alpha \\approx {r2(180 - al)}°$', a1C=f'$s \\approx {h + H}$ m; $\\alpha \\approx {r2(al)}°$',
                  a1D=f'$s \\approx {r2(s)}$ m; $\\alpha \\approx {r2(math.degrees(math.atan(H / h)))}°$',
                  b1A=f'$a = {r4(a)}$, $b = {r4(b)}$', b1B=f'$a = {r4(-a)}$, $b = {r4(-b)}$', b1C=f'$a = {r4(a)}$, $b = {r4(-b)}$', b1D=f'$a = {r4((y0 - ys) / (2 * xs) ** 2)}$, $b = {r4(-2 * (y0 - ys) / (2 * xs) ** 2 * xs)}$',
                  b2A=f'$\\approx {r2(be)}°$', b2B=f'$\\approx {r2(90 - be)}°$', b2C=f'$\\approx {r2(math.degrees(math.atan(xs / (ys - y0))) + 5)}°$', b2D=f'$\\approx {r2(math.degrees(math.atan(1 / b)) * 2)}°$',
                  c1A=f'$\\begin{{pmatrix}} {r3(vx / n)} \\\\ {r3(vy / n)} \\end{{pmatrix}}$', c1B=f'$\\begin{{pmatrix}} {r3(vy / n)} \\\\ {r3(vx / n)} \\end{{pmatrix}}$',
                  c1C=f'$\\begin{{pmatrix}} {r3(vx / (vx + vy))} \\\\ {r3(vy / (vx + vy))} \\end{{pmatrix}}$', c1D=f'$\\begin{{pmatrix}} {r3(-vx / n)} \\\\ {r3(-vy / n)} \\end{{pmatrix}}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Zeitschriften (2019-PT2)
T = Alt('bhs-2019-PT2-B-HUM-zeitschriften', 'zeitschriften-kostenfunktion-kruemmung', 'Zeitschriften: Kostenfunktion, Krümmung und Preisfunktion', ['teil b', 'kostenfunktion', 'gleichungssystem', 'kruemmung', 'preisfunktion'],
        grade=12, diff=3, mins=20)
T.context = 'Für eine Zeitschrift gilt $K(x) = a x^3 + b x^2 + c x + [[o.d]]$ ($x$ in ME, $K$ in GE).'
T.mc('a1', 'B-HUM 4.1', 'Bei [[o.x0]] ME betragen die Kosten [[o.K0]] GE und die Grenzkosten $[[o.G0]]$ GE/ME; außerdem ist $K\'\'([[o.x0]]) = [[o.W0]]$. Welche Koeffizienten ergeben sich?',
     '$K([[o.x0]]) = [[o.K0]]$, $K\'([[o.x0]]) = [[o.G0]]$, $K\'\'([[o.x0]]) = [[o.W0]]$.', '$a = [[o.a]]$, $b = [[o.b]]$, $c = [[o.c]]$')
T.mc('a2', 'B-HUM 4.3', 'Was bedeutet das Vorzeichen von $K\'\'([[o.x0]]) = [[o.W0]]$ für den Graphen von $K$?', 'Krümmung.', 'Der Graph ist bei [[o.x0]] ME [[o.kr]] – der Kostenverlauf ist dort [[o.dp]].')
T.mc('c1', 'B-HUM 4.2', 'Eine lineare Preisfunktion der Nachfrage hat den Höchstpreis $p_h$ und die Sättigungsmenge $x_s$. Wie groß ist ihre Steigung?', 'Gerade durch $(0 \\mid p_h)$ und $(x_s \\mid 0)$.', '$-\\frac{p_h}{x_s}$')
V = []
for d, (x0, K0, G0, W0) in grid([79, 60, 90, 100, 50], [(10, 100, 1.5, -0.1), (10, 120, 2, -0.12), (8, 110, 2.5, 0.1), (12, 140, 1.8, -0.06), (15, 160, 3, 0.15), (10, 95, 1.2, 0.05)]):
    a, b, c = gauss([[x0 ** 3, x0 ** 2, x0], [3 * x0 ** 2, 2 * x0, 1], [6 * x0, 2, 0]], [K0 - d, G0, W0])
    V.append(dict(d=d, x0=x0, K0=K0, G0=dm(G0), W0=dm(W0), a=r4(a), b=r4(b), c=r4(c), kr='negativ gekrümmt (rechtsgekrümmt)' if W0 < 0 else 'positiv gekrümmt (linksgekrümmt)', dp='degressiv' if W0 < 0 else 'progressiv',
                  a1A=f'$a = {r4(a)}$, $b = {r4(b)}$, $c = {r4(c)}$', a1B=f'$a = {r4(-a)}$, $b = {r4(-b)}$, $c = {r4(c)}$', a1C=f'$a = {r4(a)}$, $b = {r4(b)}$, $c = {dm(G0)}$',
                  a1D=f'$a = {r4(a * 3)}$, $b = {r4(b)}$, $c = {r4(c - 1)}$',
                  a2A='rechtsgekrümmt, degressiv' if W0 < 0 else 'linksgekrümmt, progressiv', a2B='linksgekrümmt, progressiv' if W0 < 0 else 'rechtsgekrümmt, degressiv',
                  a2C='fallend' if W0 < 0 else 'steigend, degressiv', a2D='Wendepunkt bei ' + str(x0) + ' ME',
                  c1A='$-\\frac{p_h}{x_s}$', c1B='$\\frac{p_h}{x_s}$', c1C='$-\\frac{x_s}{p_h}$', c1D='$\\frac{p_h - x_s}{x_s}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 7 Käseproduktion (2019-PT3)
T = Alt('bhs-2019-PT3-B-HUM-käseproduktion', 'kaeseproduktion-grenzkosten-gewinn', 'Käseproduktion: Kostenfunktion, Kostenkehre und Gewinnpolynom', ['teil b', 'stammfunktion', 'kostenkehre', 'differenzenquotient', 'gleichungssystem'],
        grade=12, diff=3, mins=25)
T.context = 'Für eine Käsesorte gilt $K\'(x) = [[o.k2]] x^2 - [[o.k1]] x + [[o.k0]]$ ($x$ in kg, $K\'$ in €/kg).'
T.mc('a1', 'B-HUM 4.1', 'Bei [[o.x5]] kg betragen die Gesamtkosten € [[o.K5]]. Wie lautet $K$, und wo liegt die Kostenkehre?', 'Stammfunktion, $C$ bestimmen; $K\'\'(x) = 0$.',
     '$K(x) = [[o.c3]] x^3 - [[o.c2]] x^2 + [[o.k0]] x + [[o.C]]$; Kostenkehre bei $\\approx [[o.xk]]$ kg')
T.mc('a2', 'B-HUM 4.1', 'Was bedeutet $\\frac{K([[o.xb]]) - K([[o.x5]])}{[[o.xb]] - [[o.x5]]} = [[o.dq]]$?', 'Mittlere Änderungsrate.',
     'Bei einer Erhöhung der Produktion von [[o.x5]] kg auf [[o.xb]] kg steigen die Kosten im Mittel um € $[[o.dq]]$ pro kg.')
T.mc('c1', 'B-HUM 4.2', 'Für $G(x) = a x^3 + b x^2 + c x + d$ gilt: $G([[o.g1]]) = [[o.G1]]$, $G([[o.g2]]) = [[o.G2]]$, und das Maximum liegt bei $([[o.g3]] \\mid [[o.G3]])$. Welche Koeffizienten ergeben sich?',
     'Vier Gleichungen, die vierte: $G\'([[o.g3]]) = 0$.', '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c \\approx [[o.c]]$, $d \\approx [[o.dd]]$')
V = []
for (k2, k1, k0, x5, K5, xb), (g1, G1, g2, G2, g3, G3) in grid([(0.03, 0.5, 5, 5, 120, 10), (0.06, 0.9, 6, 4, 90, 8), (0.03, 0.6, 7, 6, 150, 12), (0.09, 1.2, 8, 5, 100, 10), (0.06, 0.6, 4, 5, 80, 9)],
                                                              [(5, -35, 25, 200, 30, 215), (4, -40, 20, 180, 28, 210), (6, -20, 24, 160, 30, 190), (5, -50, 22, 150, 26, 170), (3, -30, 18, 140, 25, 175)]):
    c3, c2 = k2 / 3, k1 / 2
    C = K5 - (c3 * x5 ** 3 - c2 * x5 ** 2 + k0 * x5)
    K = lambda x: c3 * x ** 3 - c2 * x ** 2 + k0 * x + C
    xk = c2 / (3 * c3)
    dq = (K(xb) - K(x5)) / (xb - x5)
    co = gauss([[g1 ** 3, g1 ** 2, g1, 1], [g2 ** 3, g2 ** 2, g2, 1], [g3 ** 3, g3 ** 2, g3, 1], [3 * g3 ** 2, 2 * g3, 1, 0]], [G1, G2, G3, 0])
    V.append(dict(k2=dm(k2), k1=dm(k1), k0=k0, x5=x5, K5=K5, c3=r4(c3), c2=r4(c2), C=r2(C), xk=r2(xk), xb=xb, dq=r2(dq), g1=g1, G1=G1, g2=g2, G2=G2, g3=g3, G3=G3, a=r4(co[0]), b=r4(co[1]), c=r4(co[2]), dd=r2(co[3]),
                  a1A=f'$C = {r2(C)}$; $\\approx {r2(xk)}$ kg', a1B=f'$C = {K5}$; $\\approx {r2(xk)}$ kg', a1C=f'$C = {r2(C)}$; $\\approx {r2(k1 / k2)}$ kg', a1D=f'$C = {r2(C - k0)}$; $\\approx {r2(xk * 2)}$ kg',
                  a2A='mittlere Kostenzunahme pro kg', a2B='Grenzkosten bei ' + str(xb) + ' kg', a2C='Stückkosten bei ' + str(xb) + ' kg', a2D='Gesamtkosten der Mehrproduktion',
                  c1A=f'$a \\approx {r4(co[0])}$, $b \\approx {r4(co[1])}$, $c \\approx {r4(co[2])}$, $d \\approx {r2(co[3])}$', c1B=f'$a \\approx {r4(-co[0])}$, $b \\approx {r4(-co[1])}$, $c \\approx {r4(co[2])}$, $d \\approx {r2(co[3])}$',
                  c1C=f'$a \\approx {r4(co[0])}$, $b \\approx {r4(co[1])}$, $c \\approx {r4(co[2])}$, $d \\approx {r2(-co[3])}$', c1D=f'$a \\approx {r4(co[1])}$, $b \\approx {r4(co[0])}$, $c \\approx {r4(co[2])}$, $d \\approx {r2(co[3])}$'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Kredit und Sparbuch (2019-PT3)
T = Alt('bhs-2019-PT3-B-HUM-kredit und sparbuch', 'kredit-sparbuch-raten-abhebungen', 'Kredit und Sparbuch: Raten, Restschuld und Abhebungen', ['teil b', 'finanzmathematik', 'kredit', 'restschuld', 'rentenrechnung'],
        grade=12, diff=3, mins=25)
T.context = 'Gebühren und Steuern bleiben unberücksichtigt.'
T.mc('a1', 'B-HUM 3.4', 'Ein Kredit über € [[o.Bt]] wird bei $[[o.i]] \\%$ p. a. mit [[o.n]] nachschüssigen Jahresraten $R$ getilgt. Wie groß ist $R$, und wie hoch ist die Restschuld nach 4 Jahren, wenn nur die ersten 3 Raten bezahlt wurden?',
     'Barwert der Rente; Restschuld: aufzinsen minus Endwert der Raten.', '$R \\approx [[o.R]]$ €; Restschuld bei $t = 4$: $\\approx [[o.RS]]$ €')
T.mc('b1', 'B-HUM 3.4', 'Ein Kredit $B$ wird mit dem Jahreszinssatz $i$ verzinst, die Jahresrate ist $R$. Wie hoch ist die Restschuld $B_1$ nach der ersten Rate?', 'Ein Jahr verzinsen, dann Rate abziehen.', '$B_1 = B \\cdot (1 + i) - R$')
T.mc('c1', 'B-HUM 3.3', 'Jemand zahlt [[o.m]] Jahre jeweils zu Jahresbeginn € [[o.E]] ein ($[[o.ic]] \\%$ p. a.). Ab [[o.w]] Jahre nach der letzten Einzahlung werden jährlich € [[o.A]] abgehoben. Wie viele Abhebungen gibt es (die letzte mit Restbetrag)?',
     'Guthaben zum Zeitpunkt der ersten Abhebung $K$ berechnen, dann vorschüssige Rente.', '$K \\approx [[o.K]]$ €; $n \\approx [[o.nn]]$, also [[o.nv]] Abhebungen')
V = []
for (B, i, n), (m, E, ic, w, A) in grid([(10000, 3, 7), (12000, 2.5, 8), (8000, 4, 6), (15000, 3.5, 10), (9000, 2, 5)], [(4, 300, 1.5, 3, 150), (5, 400, 2, 2, 250), (3, 500, 1, 4, 200), (6, 200, 2.5, 3, 180), (4, 600, 1.8, 2, 300)]):
    q = 1 + i / 100
    R_ = B * (i / 100) / (1 - q ** -n)
    RS = B * q ** 4 - R_ * (q ** 3 - 1) / (q - 1) * q
    qc = 1 + ic / 100
    K = sum(E * qc ** (m - 1 + w - k) for k in range(m))
    nn = -math.log(1 - K * (qc - 1) / (A * qc)) / math.log(qc)
    V.append(dict(Bt=et(B, 0), i=dm(i), n=n, R=eu(R_), RS=eu(RS), m=m, E=E, ic=dm(ic), w=w, A=A, K=eu(K), nn=r2(nn), nv=math.ceil(nn),
                  a1A=f'$\\approx {eu(R_)}$ €; $\\approx {eu(RS)}$ €', a1B=f'$\\approx {eu(B / n)}$ €; $\\approx {eu(B - 3 * B / n)}$ €', a1C=f'$\\approx {eu(R_)}$ €; $\\approx {eu(RS / q)}$ €',
                  a1D=f'$\\approx {eu(R_)}$ €; $\\approx {eu(B * q ** 4 - 3 * R_)}$ €',
                  b1A='$B_1 = B (1 + i) - R$', b1B='$B_1 = (B - R)(1 + i)$', b1C='$B_1 = B - R$', b1D='$B_1 = B (1 + i) - R (1 + i)$',
                  c1A=f'${math.ceil(nn)}$', c1B=f'${math.floor(nn)}$', c1C=f'${math.ceil(K / A)}$' if math.ceil(K / A) not in (math.ceil(nn), math.floor(nn)) else f'${math.ceil(nn) + 2}$',
                  c1D=f'${math.ceil(m * E / A)}$' if math.ceil(m * E / A) not in (math.ceil(nn), math.floor(nn), math.ceil(K / A)) else f'${math.ceil(nn) + 3}$'))
T.write(V)
