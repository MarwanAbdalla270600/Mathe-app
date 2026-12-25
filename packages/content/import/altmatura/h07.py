"""Altmatura BHS, Nebentermin 2 2017 (2017-PT3) – Teil B: HUM (Lackproduktion, Liftgesellschaft, Verzinsung) und HTL
(Widerstandstemperatursensoren, Ausbreitung von Licht). Grafisches Ablesen und die Spiegelskizze entfallen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import seed, grid, eu, et, solve, gauss, linreg, zq, sci, r1, r2, r3, r4

seed(17063)

# ---------------------------------------------------------------- HUM 6 Lackproduktion
T = Alt('bhs-2017-PT3-B-HUM-lackproduktion', 'lackproduktion-kostenkehre-regression', 'Lackproduktion: Kostenkehre, Preisfunktion und Gewinn', ['teil b', 'kostenfunktion', 'gleichungssystem', 'regression', 'erloesfunktion'],
        grade=12, diff=3, mins=25)
T.context = 'Ein Unternehmen stellt verschiedene Lacke her ($x$ in ME pro Monat, Beträge in GE).'
T.mc('a1', 'B-HUM 4.3', 'Für $K(x) = a x^3 + b x^2 + c x + d$ gilt: Fixkosten [[o.F]] GE, Kostenkehre bei [[o.xk]] ME, dort Gesamtkosten [[o.Kk]] GE und Grenzkosten [[o.Gk]] GE/ME. Welche Koeffizienten ergeben sich?',
     '$K(0) = [[o.F]]$, $K\'\'([[o.xk]]) = 0$, $K([[o.xk]]) = [[o.Kk]]$, $K\'([[o.xk]]) = [[o.Gk]]$.', '$a = [[o.a]]$, $b = [[o.b]]$, $c = [[o.c]]$, $d = [[o.F]]$')
T.mc('c1', 'B-HUM 2.3', 'Für eine Grundierung wurden folgende Wertepaare (Absatzmenge in ME; Preis in GE/ME) erhoben: [[o.tab]]. Wie lautet die lineare Preisfunktion der Nachfrage, und wie groß ist der maximale Erlös?',
     'Lineare Regression mit Technologie; $E(x) = x \\cdot p_N(x)$, Scheitelpunkt.', '$p_N(x) \\approx [[o.k]] x + [[o.d]]$; $E_{max} \\approx [[o.Em]]$ GE')
T.mc('d1', 'B-HUM 4.2', 'Für einen anderen Lack gilt $G(x) = -[[o.g3]] x^3 - [[o.g2]] x^2 + [[o.g1]] x - [[o.g0]]$. Wie hoch sind die Fixkosten, und wie ändert sich der Graph von $G$, wenn sie steigen?',
     '$G(0) = -$Fixkosten.', 'Fixkosten [[o.g0]] GE; der Graph wird nach unten verschoben.')
V = []
for (F, xk, Kk, Gk), data, (g3, g2, g1, g0) in grid([(450, 8, 522, 5), (300, 10, 420, 6), (500, 6, 560, 4), (400, 12, 520, 3), (350, 5, 400, 5)],
                                                  [((10, 16), (12, 13), (15, 12), (17, 9), (19, 8)), ((8, 20), (10, 18), (13, 15), (15, 12), (18, 10)), ((5, 30), (8, 26), (10, 22), (14, 18), (16, 15)),
                                                   ((20, 14), (22, 12), (25, 11), (28, 8), (30, 7))],
                                                  [(0.025, 0.1, 12, 65), (0.02, 0.2, 10, 80), (0.03, 0.15, 14, 90), (0.01, 0.3, 9, 55)]):
    a, b, c = gauss([[6 * xk, 2, 0], [xk ** 3, xk ** 2, xk], [3 * xk ** 2, 2 * xk, 1]], [0, Kk - F, Gk])
    if a <= 0 or c <= 0:
        continue
    k, d = linreg([p[0] for p in data], [p[1] for p in data])
    Em = -d * d / (4 * k)
    tab = '; '.join(f'$({x} \\mid {y})$' for x, y in data)
    V.append(dict(F=F, xk=xk, Kk=Kk, Gk=Gk, a=r4(a), b=r4(b), c=r4(c), tab=tab, k=r3(k), d=r2(d), Em=r2(Em), g3=dm(g3), g2=dm(g2), g1=g1, g0=g0,
                  a1A=f'$a = {r4(a)}$, $b = {r4(b)}$, $c = {r4(c)}$', a1B=f'$a = {r4(-a)}$, $b = {r4(-b)}$, $c = {r4(c)}$', a1C=f'$a = {r4(a)}$, $b = {r4(b)}$, $c = {Gk}$',
                  a1D=f'$a = {r4(a * 2)}$, $b = {r4(b)}$, $c = {r4(c / 2)}$',
                  c1A=f'$p_N(x) \\approx {r3(k)} x + {r2(d)}$; $E_{{max}} \\approx {r2(Em)}$', c1B=f'$p_N(x) \\approx {r3(k)} x + {r2(d)}$; $E_{{max}} \\approx {r2(d * d / (-2 * k))}$',
                  c1C=f'$p_N(x) \\approx {r3(1 / k)} x + {r2(-d / k)}$; $E_{{max}} \\approx {r2(Em)}$', c1D=f'$p_N(x) \\approx {r3(k)} x + {r2(d)}$; $E_{{max}} \\approx {r2(d / 2)}$',
                  d1A=f'{g0} GE; nach unten verschoben', d1B=f'{g0} GE; nach oben verschoben', d1C=f'{g1} GE; nach unten verschoben', d1D=f'{g0} GE; steiler, aber nicht verschoben'))
T.write(V)

# ---------------------------------------------------------------- HUM 8 Liftgesellschaft
T = Alt('bhs-2017-PT3-B-HUM-liftgesellschaft', 'liftgesellschaft-kredit-ruecklage', 'Liftgesellschaft: Kredit, Restschuld und Rücklage', ['teil b', 'finanzmathematik', 'kredit', 'restschuld', 'zinseszins'],
        grade=12, diff=3, mins=25)
T.context = 'Eine Liftgesellschaft finanziert einen Sessellift (Spesen und Gebühren bleiben unberücksichtigt).'
T.mc('a1', 'B-HUM 3.4', 'Ein Kredit über € [[o.St]] wird mit nachschüssigen Jahresraten von € [[o.Rt]] bei $[[o.i]] \\%$ p. a. zurückgezahlt. Wie viele volle Raten sind zu zahlen?', 'Barwert der nachschüssigen Rente = Kreditsumme.',
     '$n \\approx [[o.n]]$: [[o.nv]] volle Raten')
T.mc('a2', 'B-HUM 3.4', 'Nach [[o.k]] Raten werden die Zahlungen ausgesetzt. Wie hoch ist die Restschuld am Ende des Jahres [[o.k1]]?', 'Kredit aufzinsen minus Endwert der bezahlten Raten, dann ein weiteres Jahr aufzinsen.',
     '$([[o.S]] \\cdot q^{[[o.k]]} - [[o.R]] \\cdot \\frac{q^{[[o.k]]} - 1}{q - 1}) \\cdot q \\approx [[o.RS]]$ €')
T.mc('b1', 'B-HUM 3.2', 'Der Wert einer Rücklage nach 6 Jahren wird mit $([[o.B1]] \\cdot [[o.q1]]^{[[o.m]]} + [[o.B2]]) \\cdot [[o.q2]]^{[[o.m2]]} + [[o.B3]] \\cdot [[o.q2]]$ berechnet. Wie wird der Betrag € [[o.B1t]] verzinst?',
     'Exponenten als Laufzeiten lesen.', '[[o.m]] Jahre mit $[[o.p1]] \\%$, danach [[o.m2]] Jahre mit $[[o.p2]] \\%$; Gesamtwert $\\approx [[o.W]]$ €')
V = []
for (S, Rr, i), k, (B1, B2, B3, p1, p2, m) in grid([(1400000, 90000, 4), (1200000, 80000, 3.5), (900000, 70000, 4.5), (1600000, 110000, 3), (1000000, 75000, 5)], [4, 5, 6],
                                                   [(50000, 30000, 80000, 3, 3.5, 2), (40000, 20000, 60000, 2.5, 3, 3), (60000, 25000, 50000, 2, 2.75, 1), (30000, 40000, 70000, 3.25, 4, 2)]):
    q = 1 + i / 100
    if Rr <= S * i / 100:
        continue
    n = -math.log(1 - S * i / 100 / Rr) / math.log(q)
    RS = (S * q ** k - Rr * (q ** k - 1) / (q - 1)) * q
    q1, q2 = 1 + p1 / 100, 1 + p2 / 100
    m2 = 6 - m
    W = (B1 * q1 ** m + B2) * q2 ** m2 + B3 * q2
    V.append(dict(St=et(S, 0), Rt=et(Rr, 0), i=dm(i), n=r2(n), nv=math.floor(n), k=k, k1=k + 1, S=eu(S, 0), R=eu(Rr, 0), RS=eu(RS), B1=eu(B1, 0), B2=eu(B2, 0), B3=eu(B3, 0), B1t=et(B1, 0), q1=dm(q1), q2=dm(q2),
                  m=m, m2=m2, p1=dm(p1), p2=dm(p2), W=eu(W),
                  a1A=f'${math.floor(n)}$', a1B=f'${math.floor(n) + 1}$', a1C=f'${math.floor(S / Rr)}$' if math.floor(S / Rr) not in (math.floor(n), math.floor(n) + 1) else f'${math.floor(n) - 3}$', a1D=f'${math.floor(n) + 4}$',
                  a2A=f'$\\approx {eu(RS)}$ €', a2B=f'$\\approx {eu(RS / q)}$ €', a2C=f'$\\approx {eu(S - k * Rr)}$ €', a2D=f'$\\approx {eu(S * q ** (k + 1) - k * Rr)}$ €',
                  b1A=f'{m} J. mit ${dm(p1)} \\%$, dann {m2} J. mit ${dm(p2)} \\%$', b1B=f'{m} J. mit ${dm(p2)} \\%$, dann {m2} J. mit ${dm(p1)} \\%$',
                  b1C=f'{m2} J. mit ${dm(p1)} \\%$, dann {m} J. mit ${dm(p2)} \\%$', b1D=f'6 J. mit ${dm(p1)} \\%$'))
T.write(V)

# ---------------------------------------------------------------- HUM 9 Verzinsung
T = Alt('bhs-2017-PT3-B-HUM-verzinsung', 'verzinsung-effektivzins-verdopplung', 'Verzinsung: Durchschnittszinssatz und Verdopplungszeit', ['teil b', 'zinseszins', 'logarithmus', 'verdopplungszeit', 'naeherung'],
        grade=11, diff=2, mins=20)
T.context = 'Es gilt $K_n = K_0 \\cdot (1 + i)^n$.'
T.mc('a1', 'B-HUM 3.1', '€ [[o.K0t]] werden [[o.n1]] Jahre mit $[[o.p1]] \\%$ und danach [[o.n2]] Jahre mit $[[o.p2]] \\%$ p. a. verzinst. Wie hoch ist der Endstand, und welcher konstante Jahreszinssatz liefert denselben Wert?',
     '$K_{[[o.N]]} = K_0 \\cdot q_1^{[[o.n1]]} \\cdot q_2^{[[o.n2]]}$; $i = (K_{[[o.N]]} / K_0)^{1/[[o.N]]} - 1$.', '$K_{[[o.N]]} \\approx [[o.KN]]$ €; $i \\approx [[o.ie]] \\%$')
T.mc('b1', 'A2 2.3', 'Nach $n_2$ Jahren hat sich das Kapital verdoppelt. Welche Formel gilt für $n_2$?', '$2 = (1 + i)^{n_2}$ logarithmieren.', '$n_2 = \\frac{\\ln 2}{\\ln(1 + i)}$')
T.mc('b2', 'B-HUM 3.1', 'Näherungsweise gilt $n_2 \\approx \\frac{0{,}69}{i} + 0{,}35$. Wie gut ist diese Näherung für $i = [[o.iv]]$?', 'Beide Werte berechnen.', 'exakt $n_2 \\approx [[o.ex]]$, Näherung $\\approx [[o.ap]]$: gute Näherung')
V = []
for (K0, n1, p1, n2, p2), iv in grid([(3000, 3, 5, 2, 1), (5000, 4, 3, 3, 1.5), (2000, 2, 4, 4, 2), (8000, 5, 2.5, 2, 0.5), (4000, 3, 3.5, 3, 1), (6000, 2, 6, 3, 2)],
                                     [0.04, 0.03, 0.05, 0.06, 0.02, 0.08]):
    N = n1 + n2
    KN = K0 * (1 + p1 / 100) ** n1 * (1 + p2 / 100) ** n2
    ie = ((KN / K0) ** (1 / N) - 1) * 100
    ex = math.log(2) / math.log(1 + iv)
    ap = 0.69 / iv + 0.35
    V.append(dict(K0t=et(K0, 0), n1=n1, n2=n2, p1=dm(p1), p2=dm(p2), N=N, KN=eu(KN), ie=r3(ie), iv=dm(iv), ex=r2(ex), ap=r2(ap),
                  a1A=f'$\\approx {eu(KN)}$ €; $\\approx {r3(ie)} \\%$', a1B=f'$\\approx {eu(KN)}$ €; ${r3((n1 * p1 + n2 * p2) / N)} \\%$',
                  a1C=f'$\\approx {eu(K0 * (1 + (n1 * p1 + n2 * p2) / 100))}$ €; ${r3((n1 * p1 + n2 * p2) / N)} \\%$', a1D=f'$\\approx {eu(KN)}$ €; ${r3((p1 + p2) / 2)} \\%$',
                  b1A='$n_2 = \\frac{\\ln 2}{\\ln(1 + i)}$', b1B='$n_2 = \\frac{2}{1 + i}$', b1C='$n_2 = \\ln\\left(\\frac{2}{1 + i}\\right)$', b1D='$n_2 = \\frac{\\ln(1 + i)}{\\ln 2}$',
                  b2A=f'${r2(ex)}$ vs. ${r2(ap)}$: gute Näherung', b2B=f'${r2(ex)}$ vs. ${r2(0.69 / iv)}$: gute Näherung', b2C=f'${r2(2 / iv)}$ vs. ${r2(ap)}$: schlechte Näherung',
                  b2D=f'${r2(ex)}$ vs. ${r2(ap + 3)}$: schlechte Näherung'))
T.write(V)

# ---------------------------------------------------------------- HTL 6 Widerstandstemperatursensoren
T = Alt('bhs-2017-PT3-B-HTL-widerstandstemperatursensoren', 'widerstandssensoren-fehler-streubereich', 'Widerstandstemperatursensoren: relativer Fehler und Stichprobenmittel', ['teil b', 'relativer-fehler', 'normalverteilung', 'stichprobenmittelwert', 'streubereich'],
        grade=12, diff=3, mins=20)
T.context = 'Für einen Sensor gilt $R(T) = [[o.R0]] \\cdot (1 + 0{,}003850 \\cdot T - 5{,}775 \\cdot 10^{-7} \\cdot T^2)$ ($T \\ge 0$ in °C, $R$ in $\\Omega$).'
T.mc('a1', 'A1 1.2', 'Bei $T = [[o.T]]$ °C beträgt der tatsächliche Widerstand $[[o.Rt]] \\, \\Omega$. Wie groß ist der Betrag des relativen Fehlers von $R$?', '$\\frac{|R(T) - R_{tats}|}{R_{tats}}$.',
     '$R([[o.T]]) \\approx [[o.RT]]$; relativer Fehler $\\approx [[o.f]] \\%$')
T.mc('b1', 'B-HTL 5.3', 'Der Widerstand bei 0 °C ist normalverteilt mit $\\mu = [[o.mu]] \\, \\Omega$ und $\\sigma = [[o.sg]] \\, \\Omega$. Für Stichproben vom Umfang $n = [[o.n]]$: In welchem zu $\\mu$ symmetrischen Bereich liegen [[o.pp]] % der Stichprobenmittelwerte?',
     '$\\sigma_{\\bar{x}} = \\frac{\\sigma}{\\sqrt{n}}$, $z = [[o.z]]$.', '$\\sigma_{\\bar{x}} \\approx [[o.se]]$; $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack \\, \\Omega$')
T.mc('b2', 'B-HTL 5.3', 'Wie ändert sich der Graph der Dichtefunktion der Stichprobenmittelwerte, wenn $n$ größer als [[o.n]] gewählt wird?', '$\\sigma_{\\bar{x}}$ wird kleiner.',
     'Er wird schmaler und höher, das Maximum bleibt bei $\\mu$.')
V = []
for (R0, T_, Rt), (mu, sg), n, pp in grid([(100, 450, 260), (100, 300, 210), (1000, 200, 1780), (100, 500, 282), (1000, 400, 2480)], [(100, 0.8), (1000, 2), (100, 0.5), (500, 1.2)], [10, 12, 16, 20],
                                         [98, 95, 99, 90]):
    RT = R0 * (1 + 0.003850 * T_ - 5.775e-7 * T_ ** 2)
    f = abs(RT - Rt) / Rt * 100
    se = sg / math.sqrt(n)
    z = zq(0.5 + pp / 200)
    V.append(dict(R0=R0, T=T_, Rt=Rt, RT=r2(RT), f=r2(f), mu=mu, sg=dm(sg), n=n, pp=pp, z=r3(z), se=r4(se), lo=r2(mu - z * se), hi=r2(mu + z * se),
                  a1A=f'$\\approx {r2(f)} \\%$', a1B=f'$\\approx {r2(abs(RT - Rt) / RT * 100)} \\%$', a1C=f'$\\approx {r2(abs(RT - Rt))} \\%$', a1D=f'$\\approx {r2(f * 10)} \\%$',
                  b1A=f'$[{r2(mu - z * se)}; {r2(mu + z * se)}]$', b1B=f'$[{r2(mu - z * sg)}; {r2(mu + z * sg)}]$', b1C=f'$[{r2(mu - z * sg / n)}; {r2(mu + z * sg / n)}]$',
                  b1D=f'$[{r2(mu - zq(pp / 100) * se)}; {r2(mu + zq(pp / 100) * se)}]$',
                  b2A='schmaler und höher, Maximum bei $\\mu$', b2B='breiter und flacher, Maximum bei $\\mu$', b2C='gleich breit, nach rechts verschoben', b2D='schmaler und höher, nach links verschoben'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Ausbreitung von Licht
T = Alt('bhs-2017-PT3-B-HTL-ausbreitung von licht', 'licht-spalt-paraboloid-brennpunkt', 'Ausbreitung von Licht: Beugung am Spalt und Paraboloid', ['teil b', 'winkelfunktionen', 'ungleichungen', 'quadratische-funktion', 'brennpunkt'],
        grade=11, diff=3, mins=20)
T.context = 'Am Spalt gilt $\\sin \\alpha = \\frac{(n + 0{,}5) \\cdot \\lambda}{d}$ mit $0° \\le \\alpha \\le 90°$, $n \\in \\mathbb{N}$ ($\\lambda$ Wellenlänge, $d$ Spaltbreite).'
T.mc('a1', 'A2 2.6', 'Welche Bedingung muss gelten, damit die Gleichung für $n = 0$ eine Lösung hat?', '$\\sin \\alpha \\le 1$.', '$d \\ge 0{,}5 \\lambda$')
T.mc('a2', 'A3 3.8', 'Für $d = [[o.d]]$ mm und $\\lambda = [[o.l]]$ nm: Für welche $n$ hat die Gleichung eine Lösung?', '$(n + 0{,}5) \\cdot \\lambda \\le d$.', '$n \\le [[o.nm]]$: $n \\in \\{0, 1, \\dots, [[o.nmax]]\\}$')
T.mc('c1', 'B-HTL 3.3', 'Ein Scheinwerfer entsteht durch Rotation von $y = a x^2$ um die $y$-Achse; der Brennpunkt ist $F = (0 \\mid \\frac{1}{4a})$. Radius $r = [[o.r]]$ cm, Tiefe $t = [[o.t]]$ cm. Wo liegt $F$?',
     'Punkt $(r \\mid t)$ einsetzen: $a = \\frac{t}{r^2}$.', '$a = [[o.a]]$, $F = (0 \\mid [[o.yF]])$')
T.mc('c2', 'B-HTL 3.3', 'Bei gleicher Tiefe wird der Radius [[o.kw]]. Wie ändert sich die $y$-Koordinate des Brennpunkts?', '$y_F = \\frac{r^2}{4t}$.', 'Sie wird [[o.k2w]].')
V = []
for (d, l), (r, t), (kw, k2w, w2) in grid([(0.01, 632), (0.005, 589), (0.02, 650), (0.008, 532), (0.012, 405), (0.004, 700)], [(12, 15), (10, 8), (15, 12), (9, 6), (20, 25)],
                                          [('verdoppelt', 'vervierfacht', 'verdoppelt'), ('verdreifacht', 'verneunfacht', 'verdreifacht'), ('halbiert', 'geviertelt', 'halbiert')]):
    nm = d * 1e-3 / (l * 1e-9) - 0.5
    a = t / r ** 2
    V.append(dict(d=dm(d), l=l, nm=r2(nm), nmax=math.floor(nm), r=r, t=t, a=r4(a), yF=r3(r * r / (4 * t)), kw=kw, k2w=k2w,
                  a1A='$d \\ge 0{,}5 \\lambda$', a1B='$d \\le 0{,}5 \\lambda$', a1C='$d \\ge 2 \\lambda$', a1D='$d = \\lambda$',
                  a2A=f'$0 \\le n \\le {math.floor(nm)}$', a2B=f'$0 \\le n \\le {math.floor(nm) + 1}$', a2C=f'$1 \\le n \\le {math.floor(nm)}$', a2D=f'$0 \\le n \\le {math.floor(nm / 2)}$',
                  c1A=f'$(0 \\mid {r3(r * r / (4 * t))})$', c1B=f'$(0 \\mid {r3(t / (4 * r * r))})$', c1C=f'$(0 \\mid {r3(r / (4 * t))})$', c1D=f'$(0 \\mid {r3(t * t / (4 * r))})$',
                  c2A=k2w, c2B=w2, c2C='bleibt gleich', c2D='verachtfacht' if kw != 'halbiert' else 'geachtelt'))
T.write(V)
