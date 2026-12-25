"""Altmatura AHS, Wintertermin 2014 (2014-PT3) – Teil 2 (Aufgaben 1–4). Abbildungen (CO2-Kurve, Sauerstoffgehalt,
Seilbahn-Skizze) werden durch abgelesene Werte bzw. Koordinaten ersetzt; die Unfallstatistik bleibt original."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(20143)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def tm(n):
    return f'{n:,}'.replace(',', '\\,')


def tt(n):
    return f'{n:,}'.replace(',', '.')


# ---------------------------------------------------------------- 1 Seilbahn (Krippenstein)
T = Alt('ahs-2014-PT3-2-01', 'seilbahn-steigung-luftdruck', 'Seilbahn: Steigungswinkel und Luftdruck', ['typ 2', 'steigungswinkel', 'trigonometrie', 'exponentialfunktion', 'prozent'],
        grade=11, diff=2, mins=15)
T.context = ('Das Tragseil einer Seilbahn wird geradlinig modelliert: Bergstation $K = (0 \\mid [[o.h1]])$, Talstation $S = ([[o.dx]] \\mid [[o.h2]])$ (Angaben in m). '
             'Für den Luftdruck (in mbar) in der Seehöhe $h$ (in m) gilt näherungsweise $p(h) = 1013{,}25 \\cdot e^{-0{,}000118 h}$.')
T.mc('a1', 'AG 4.1', 'Wie groß ist der Steigungswinkel des Tragseils?', '$\\tan \\alpha = \\frac{\\text{Höhenunterschied}}{\\text{Horizontalabstand}}$.',
     '$\\tan \\alpha = \\frac{[[o.dh]]}{[[o.dx]]} \\Rightarrow \\alpha \\approx [[o.al]]°$')
T.mc('a2', 'AG 4.1', 'Wo müsste eine Talstation $S\'$ auf gleicher Seehöhe wie $S$ stehen, damit das Seil $100 \\%$ Steigung hat?', '$100 \\%$ Steigung: Höhenunterschied = Horizontalabstand.',
     '$S\' = ([[o.dh]] \\mid [[o.h2]])$')
T.mc('b1', 'FA 5.3', 'Um wie viel Prozent nimmt der Luftdruck auf der Fahrt von $S$ nach $K$ ab?', '$\\frac{p([[o.h2]]) - p([[o.h1]])}{p([[o.h2]])}$.',
     '$1 - e^{-0{,}000118 \\cdot [[o.dh]]} \\approx [[o.pc]] \\%$')
T.mc('b2', 'FA 5.3', 'Welche Aussage über $p$ ist zutreffend?', 'Exponentielle Abnahme.', '[[o.b2A]]')
B2 = ['Die prozentuelle Druckabnahme pro Höhenmeter ist konstant.', 'Der Graph von $p$ ist streng monoton fallend.', 'Der Graph von $p$ nähert sich asymptotisch der waagrechten Achse.']
B2F = ['Bei Verdopplung der Höhe halbiert sich der Luftdruck.', 'Die absolute Druckabnahme pro Höhenmeter ist konstant.', 'Der Graph von $p$ schneidet die waagrechte Achse.',
       'Der Luftdruck nimmt pro 1000 m um einen festen Betrag ab.']
V = []
for dx, dh, h2, bi in grid([1800, 2160, 2500, 3000], [600, 750, 900, 1100], [800, 1350], range(3)):
    h1 = h2 + dh
    al = math.degrees(math.atan(dh / dx))
    pc = (1 - math.exp(-0.000118 * dh)) * 100
    fs = R.sample(B2F, 3)
    V.append(dict(h1=tm(h1), h2=tm(h2), dx=tm(dx), dh=tm(dh), al=dm(round(al, 2)), pc=dm(round(pc, 2)),
                  a1A=f'$\\approx {dm(round(al, 2))}°$', a1B=f'$\\approx {dm(round(90 - al, 2))}°$', a1C=f'$\\approx {dm(round(math.degrees(math.asin(dh / dx)), 2))}°$',
                  a1D=f'$\\approx {dm(round(dh / dx * 100, 2))}°$',
                  a2A=f'$S\' = ({tm(dh)} \\mid {tm(h2)})$', a2B=f'$S\' = ({tm(dx)} \\mid {tm(h2 - dx + dh)})$' if dx != dh else '$S\' = (0 \\mid 0)$', a2C=f'$S\' = ({tm(h2)} \\mid {tm(h2)})$',
                  a2D=f'$S\' = ({tm(2 * dh)} \\mid {tm(h2)})$',
                  b1A=f'$\\approx {dm(round(pc, 2))} \\%$', b1B=f'$\\approx {dm(round(0.0118 * dh, 2))} \\%$' if abs(0.0118 * dh - pc) > 0.05 else f'$\\approx {dm(round(pc * 1.5, 2))} \\%$',
                  b1C=f'$\\approx {dm(round(1013.25 * (math.exp(-0.000118 * h2) - math.exp(-0.000118 * h1)), 2))} \\%$', b1D=f'$\\approx {dm(round(100 - pc, 2))} \\%$',
                  b2A=B2[bi], b2B=fs[0], b2C=fs[1], b2D=fs[2]))
T.write(V)

# ---------------------------------------------------------------- 2 CO2-Gehalt der Atmosphäre
T = Alt('ahs-2014-PT3-2-02', 'co2-gehalt-atmosphaere', 'CO2-Gehalt der Atmosphäre', ['typ 2', 'exponentielles-wachstum', 'lineares-wachstum', 'differenzenquotient', 'extremstelle'],
        grade=12, diff=4, mins=25)
T.context = ('Abgelesene mittlere CO$_2$-Konzentrationen (gerundet): [[o.ya]]: [[o.Ka]] ppm, [[o.yb]]: [[o.Kb]] ppm; 1800: [[o.L0]] ppm, 1900: [[o.L1]] ppm. '
             'Der Sauerstoffgehalt der Atmosphäre sank vor [[o.o1]] bis [[o.o2]] Mio. Jahren annähernd linear von [[o.s1]] auf [[o.s2]] Volumsprozent.')
T.mc('a1', 'FA 5.2', 'Welches Wachstumsgesetz $K(t) = K_0 \\cdot a^t$ ($t$ in Jahren ab [[o.ya]]) ergibt sich aus den Werten [[o.ya]] und [[o.yb]], und welchen Wert prognostiziert es für [[o.yp]]?',
     '$a^{[[o.n]]} = \\frac{[[o.Kb]]}{[[o.Ka]]}$.', '$K(t) = [[o.Ka]] \\cdot [[o.a]]^t$, $K([[o.tp]]) \\approx [[o.Kp]]$ ppm')
T.mc('b1', 'FA 2.2', 'Von 1800 bis 1900 wuchs der CO$_2$-Gehalt annähernd linear. Welcher Wert ergäbe sich bei unverändert linearem Trend für 2010 ($t$ in Jahren ab 1800)?',
     '$K(t) = k t + d$ mit $K(0) = [[o.L0]]$.', '$K(t) = [[o.k]] t + [[o.L0]]$, $K(210) = [[o.K210]]$ ppm – weit unter den gemessenen 390 ppm.')
T.mc('c1', 'AN 1.3', 'Welchen Wert hat $\\frac{[[o.s1]] - [[o.s2]]}{[[o.o1]] - [[o.o2]]}$, und was bedeutet er?', 'Änderung pro Million Jahre.',
     '$[[o.r]]$: Der Sauerstoffgehalt nahm in diesem Zeitraum um $[[o.r]]$ Prozentpunkte pro Million Jahre ab.')
T.mc('d1', 'AN 3.3', 'Für die letzten 100 Mio. Jahre gilt $y(t) = [[o.y3]] t^3 + [[o.y2]] t^2 + [[o.y1]] t$ ($t$ in Mio. Jahren, $t \\le 0$; $y$ = Abweichung vom heutigen Wert in Volumsprozent). Wann trat ein lokales Maximum auf?',
     '$y\'(t) = 0$ und $y\'\'$ prüfen.', '$y\'(t) = 0 \\Rightarrow t_1 = [[o.r1]]$, $t_2 = [[o.r2]]$; $y\'\'([[o.r1]]) < 0$: Maximum vor $[[o.mr1]]$ Mio. Jahren.')
V = []
for (ya, Ka, Kb, yp), (L0, L1), (o1, o2, s1, s2), (r1, r2) in grid([(1950, 310, 350, 2010), (1950, 310, 340, 2000), (1960, 320, 340, 2010), (1950, 300, 340, 2020)],
                                                              [(280, 300), (280, 290), (270, 290)], [(300, 250, 35, 15), (280, 240, 30, 16), (320, 260, 34, 19)],
                                                              [(-60, -10), (-70, -10), (-50, -10), (-80, -20), (-60, -20), (-90, -30)]):
    yb = 1980
    n = yb - ya
    a = (Kb / Ka) ** (1 / n)
    tp = yp - ya
    Kp = Ka * a ** tp
    k = (L1 - L0) / 100
    K210 = L0 + 210 * k
    r = (s1 - s2) / (o1 - o2)
    c = 0.000384
    y3, y2, y1 = c / 3, -c * (r1 + r2) / 2, c * r1 * r2
    V.append(dict(ya=ya, yb=yb, Ka=Ka, Kb=Kb, yp=yp, tp=tp, n=n, a=dm(round(a, 5)), Kp=dm(round(Kp, 1)), L0=L0, L1=L1, k=dm(k), K210=dm(round(K210, 1)),
                  o1=o1, o2=o2, s1=s1, s2=s2, r=dm(round(r, 2)), y3=dm(round(y3, 6)), y2=dm(round(y2, 6)), y1=dm(round(y1, 6)), r1=r1, r2=r2, mr1=-r1,
                  a1A=f'$K(t) = {Ka} \\cdot {dm(round(a, 5))}^t$; $\\approx {dm(round(Kp, 1))}$ ppm', a1B=f'$K(t) = {Ka} \\cdot {dm(round(Kb / Ka, 5))}^t$; $\\approx {dm(round(Ka * (Kb / Ka) ** tp, 1))}$ ppm',
                  a1C=f'$K(t) = {Ka} + {dm(round((Kb - Ka) / n, 3))} t$; $\\approx {dm(round(Ka + (Kb - Ka) / n * tp, 1))}$ ppm',
                  a1D=f'$K(t) = {Kb} \\cdot {dm(round(a, 5))}^t$; $\\approx {dm(round(Kb * a ** tp, 1))}$ ppm',
                  b1A=f'$\\approx {dm(round(K210, 1))}$ ppm', b1B=f'$\\approx {dm(round(L0 * (L1 / L0) ** 2.1, 1))}$ ppm', b1C=f'$\\approx {dm(round(L1 + 210 * k, 1))}$ ppm',
                  b1D=f'$\\approx {dm(round(L0 + 2.1 * k, 1))}$ ppm',
                  c1A=f'${dm(round(r, 2))}$: Abnahme um ${dm(round(r, 2))}$ Prozentpunkte pro Mio. Jahre', c1B=f'${dm(round(r, 2))}$: Abnahme um ${dm(round(r, 2))} \\%$ des Sauerstoffs insgesamt',
                  c1C=f'${dm(round(-r, 2))}$: Zunahme um ${dm(round(r, 2))}$ Prozentpunkte pro Mio. Jahre', c1D=f'${dm(round(1 / r, 2))}$: Mio. Jahre pro Prozentpunkt Zunahme',
                  d1A=f'vor ${-r1}$ Mio. Jahren', d1B=f'vor ${-r2}$ Mio. Jahren', d1C=f'vor ${-(r1 + r2) // 2}$ Mio. Jahren', d1D='heute ($t = 0$)'))
T.write(V)

# ---------------------------------------------------------------- 3 Verkehrsunfälle
T = Alt('ahs-2014-PT3-2-03', 'verkehrsunfaelle-statistik', 'Verkehrsunfälle in Österreich (1961–2011)', ['typ 2', 'absolute-aenderung', 'relative-aenderung', 'lineare-funktion', 'relative-haeufigkeit'],
        grade=10, diff=3, mins=25)
T.context = ('Daten der Statistik Austria:\n\n| Jahr | 1961 | 1971 | 1981 | 1991 | 2001 | 2011 |\n|---|---|---|---|---|---|---|\n'
             '| Unfälle mit Personenschaden | 42.653 | 52.763 | 46.690 | 46.013 | 43.073 | 35.129 |\n| Kfz-Bestand (Jahresende) | 1.426.043 | 2.336.520 | 3.494.065 | 4.341.042 | 5.684.244 | 6.195.207 |\n'
             '| Getötete | 1.640 | 2.782 | 1.898 | 1.551 | 958 | 523 |\n| Anteil Getötete an Verunglückten (%) | 2,8 | 3,7 | 3,0 | 2,5 | 1,7 | 1,1 |\n\n'
             'Verunglückte 2011: einspuriges Kfz 8.605 Verletzte/85 Getötete; Pkw 24.853/290; sonstige 11.567/148.')
T.mc('a1', 'FA 1.4', 'Wie groß war die relative Änderung der Anzahl der Getöteten von [[o.y1]] bis [[o.y2]]?', '$\\frac{G_{[[o.y2]]} - G_{[[o.y1]]}}{G_{[[o.y1]]}}$.',
     '$\\frac{[[o.g2]] - [[o.g1]]}{[[o.g1]]} \\approx [[o.rel]] \\%$ (absolut: $[[o.ab]]$)')
T.mc('a2', 'FA 1.4', 'Warum müssen die größte absolute und die größte relative Abnahme nicht im selben Zeitintervall liegen?', 'Worauf bezieht sich die relative Abnahme?',
     'Die relative Abnahme hängt vom Bezugswert ab: Eine kleinere absolute Abnahme kann bei kleinem Ausgangswert relativ größer sein.')
T.mc('b1', 'FA 2.2', 'Der Anteil der Getöteten wird ab Ende 1970 linear modelliert: $f(t) = -0{,}065 t + 3{,}7$. Bis wann ist dieses Modell höchstens sinnvoll?',
     'Ein Anteil kann nicht negativ werden.', '$f(t) = 0 \\Rightarrow t \\approx 57$: höchstens bis Anfang 2028.')
T.mc('c1', 'AN 1.3', 'Um wie viele Unfälle mit Personenschaden nahm die Anzahl von [[o.c1]] bis [[o.c2]] durchschnittlich pro Jahr ab?', 'Differenz durch Anzahl der Jahre.',
     '$\\frac{[[o.u1]] - [[o.u2]]}{[[o.cd]]} \\approx [[o.ud]]$ pro Jahr')
T.mc('c2', 'FA 1.4', 'Wie viele Unfälle mit Personenschaden gab es [[o.cy]] pro 1.000 Kfz?', 'Unfälle durch Kfz-Bestand mal 1000.', '$\\frac{[[o.uy]]}{[[o.ky]]} \\cdot 1000 \\approx [[o.pk]]$')
T.mc('d1', 'WS 2.2', 'Jemand ist 2011 verunglückt. Mit welcher Wahrscheinlichkeit (relative Häufigkeit) war die Person [[o.grp]] unterwegs und hat den Unfall nicht überlebt?',
     'Getötete der Gruppe durch alle 45.548 Verunglückten.', '$\\frac{[[o.gd]]}{45\\,548} \\approx [[o.pd]]$')
G = {1961: 1640, 1971: 2782, 1981: 1898, 1991: 1551, 2001: 958, 2011: 523}
U = {1961: 42653, 1971: 52763, 1981: 46690, 1991: 46013, 2001: 43073, 2011: 35129}
KF = {1961: 1426043, 1971: 2336520, 1981: 3494065, 1991: 4341042, 2001: 5684244, 2011: 6195207}
GR = {'mit einem einspurigen Kfz oder einem Pkw': 85 + 290, 'mit einem Pkw': 290, 'mit einem einspurigen Kfz': 85, 'nicht mit einem Pkw': 85 + 148}
V = []
yrs = sorted(G)
for (y1, y2), (c1, c2), cy, grp in grid([(a, b) for a, b in zip(yrs, yrs[1:]) if G[b] < G[a]] + [(1971, 1991), (1991, 2011)], [(1971, 1981), (1981, 2001), (1971, 2011), (2001, 2011)],
                                        yrs, list(GR)):
    rel = (G[y2] - G[y1]) / G[y1] * 100
    ud = (U[c1] - U[c2]) / (c2 - c1)
    pk = U[cy] / KF[cy] * 1000
    gd = GR[grp]
    V.append(dict(y1=y1, y2=y2, g1=tm(G[y1]), g2=tm(G[y2]), rel=dm(round(rel, 1)), ab=tm(G[y2] - G[y1]) if G[y2] > G[y1] else '-' + tm(G[y1] - G[y2]),
                  c1=c1, c2=c2, cd=c2 - c1, u1=tm(U[c1]), u2=tm(U[c2]), ud=dm(round(ud, 1)), cy=cy, uy=tm(U[cy]), ky=tm(KF[cy]), pk=dm(round(pk, 1)), grp=grp, gd=gd, pd=dm(round(gd / 45548, 4)),
                  a1A=f'$\\approx {dm(round(rel, 1))} \\%$', a1B=f'$\\approx {dm(round((G[y2] - G[y1]) / G[y2] * 100, 1))} \\%$', a1C=f'$\\approx {dm(round(G[y2] / G[y1] * 100, 1))} \\%$',
                  a1D=f'$\\approx {dm(round(rel / 10, 2))} \\%$',
                  a2A='Die relative Abnahme hängt vom Bezugswert ab.', a2B='Absolute und relative Abnahme sind immer proportional.',
                  a2C='Relative Abnahmen sind immer größer als absolute.', a2D='Die Intervalle sind unterschiedlich lang.',
                  b1A='bis Anfang 2028', b1B='bis Anfang 2011', b1C='unbegrenzt', b1D='bis Anfang 2041',
                  c1A=f'$\\approx {dm(round(ud, 1))}$', c1B=f'$\\approx {dm(round(U[c1] - U[c2], 1))}$', c1C=f'$\\approx {dm(round(ud / 10, 2))}$', c1D=f'$\\approx {dm(round((U[c1] - U[c2]) / U[c1] * 100, 1))}$',
                  c2A=f'$\\approx {dm(round(pk, 1))}$', c2B=f'$\\approx {dm(round(pk / 10, 2))}$', c2C=f'$\\approx {dm(round(KF[cy] / U[cy], 1))}$', c2D=f'$\\approx {dm(round(G[cy] / KF[cy] * 1000, 2))}$',
                  d1A=f'$\\approx {dm(round(gd / 45548, 4))}$', d1B=f'$\\approx {dm(round(gd / 523, 4))}$', d1C=f'$\\approx {dm(round(gd / 45025, 5))}$' if abs(gd / 45025 - gd / 45548) > 0.00005 else '$\\approx 0{,}5$',
                  d1D=f'$\\approx {dm(round(1 - gd / 45548, 4))}$'))
T.write(V)

# ---------------------------------------------------------------- 4 Atmung
T = Alt('ahs-2014-PT3-2-04', 'atmung-sinusfunktion-luftstrom', 'Atmung: Luftstrom als Sinusfunktion', ['typ 2', 'sinusfunktion', 'periode', 'integral'], grade=12, diff=2, mins=15)
T.context = 'Der Luftstrom (in L/s) beim Atmen wird durch $L(t) = [[o.A]] \\cdot \\sin\\left([[o.w]] t\\right)$ beschrieben ($t$ in s). Ein Atemzyklus beginnt bei $t = 0$ mit dem Einatmen.'
T.mc('a1', 'FA 6.3', 'Wie lang ist die Periode von $L$, und was bedeutet sie?', '$P = \\frac{2\\pi}{\\omega}$.', '$P = [[o.P]]$ s: die Dauer eines Atemzyklus (einmal Ein- und Ausatmen).')
T.mc('b1', 'AN 4.3', 'Welchen Wert hat $\\int_0^{[[o.P2]]} L(t)\\,\\mathrm{d}t$, und was beschreibt er?', 'Stammfunktion $-\\frac{[[o.A]]}{\\omega} \\cos(\\omega t)$.',
     '$\\frac{2 \\cdot [[o.A]]}{\\omega} \\approx [[o.V]]$ L: das beim Einatmen insgesamt eingeatmete Luftvolumen.')
V = []
for A, P in grid([0.4, 0.5, 0.6, 0.7, 0.8, 0.9], [3, 4, 5, 6]):
    w = 2 * math.pi / P
    Vv = 2 * A / w
    from fractions import Fraction as Fr
    f = Fr(2, P)
    wtex = f'\\frac{{\\pi}}{{{f.denominator}}}' if f.numerator == 1 else f'\\frac{{{f.numerator}\\pi}}{{{f.denominator}}}'
    V.append(dict(A=dm(A), w=wtex, P=P, P2=dm(P / 2), V=dm(round(Vv, 2)),
                  a1A=f'${P}$ s: Dauer eines Atemzyklus', a1B=f'${dm(P / 2)}$ s: Dauer eines Atemzyklus', a1C=f'${P}$ s: Dauer des Einatmens', a1D=f'${dm(A)}$ s: maximaler Luftstrom',
                  b1A=f'$\\approx {dm(round(Vv, 2))}$ L eingeatmetes Volumen', b1B=f'$\\approx {dm(round(Vv, 2))}$ L pro Sekunde maximaler Luftstrom',
                  b1C=f'$\\approx {dm(round(A / w, 2))}$ L eingeatmetes Volumen', b1D='$0$ L, weil sich Ein- und Ausatmen aufheben'))
T.write(V)
