"""Altmatura AHS, Nebentermin 1 2016 (2016-PT2) – Teil 2 (Aufgaben 1–4). Die Grafik der US-Bevölkerung 2003–2013 wird als
Wertetabelle angegeben."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2022)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def fr(q):
    q = Fr(q).limit_denominator(1000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def binom_cdf(n, p, m):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(m + 1))


# ---------------------------------------------------------------- 1 Schilauf-Trainingsstrecke
T = Alt('ahs-2016-PT2-2-01', 'schilauf-trainingsstrecke', 'Schilauf-Trainingsstrecke', ['typ 2', 'weg-zeit-funktion', 'geschwindigkeit', 'wendestelle', 'biquadratische-gleichung', 'bewegung'],
        grade=12, diff=4, mins=25)
T.context = ('Für eine Trainingsfahrt einer Schirennläuferin auf einem $[[o.L]]$ m langen Streckenabschnitt von $A$ nach $B$ gilt $s(t) = -[[o.ci]] t^4 + [[o.b]] t^2$ '
             '($t$ in s ab dem Start in $A$, $s(t)$ zurückgelegter Weg in m).')
T.mc('a1', 'AN 1.3', 'Wie groß ist die mittlere Geschwindigkeit in den ersten [[o.t0]] Sekunden?', 'Differenzenquotient von $s$.', '$\\frac{s([[o.t0]]) - s(0)}{[[o.t0]]} = \\frac{[[o.s0]]}{[[o.t0]]} \\approx [[o.vm]]$ m/s')
T.mc('a2', 'AN 1.3', 'Wie lange dauert die Fahrt von $A$ nach $B$?', '$s(t) = [[o.L]]$ ist eine biquadratische Gleichung; die kleinere positive Lösung ist sinnvoll.',
     '$-[[o.ci]] t^4 + [[o.b]] t^2 = [[o.L]] \\Rightarrow t = [[o.T]]$ s')
T.mc('b1', 'AN 3.3', 'Für welchen Zeitpunkt $t_1$ gilt $s\'\'(t_1) = 0$, und was bedeutet $t_1$?', '$s\'\'(t) = -[[o.c12]] t^2 + [[o.b2]]$.',
     '$t_1 = [[o.t1]]$ s: Zu diesem Zeitpunkt ist die Geschwindigkeit maximal.')
T.mc('c1', 'AN 1.3', 'Wie groß ist die Momentangeschwindigkeit zum Zeitpunkt $t_2 = [[o.t2]]$ s?', '$s\'(t) = -[[o.c4]] t^3 + [[o.b2]] t$.', '$s\'([[o.t2]]) = [[o.v2]]$ m/s')
T.mc('c2', 'AN 1.3', 'Angenommen, die Geschwindigkeit bliebe ab $t_2$ konstant. Nach wie vielen Sekunden ab $t_2$ würde die Läuferin $B$ erreichen?', 'Restweg durch Geschwindigkeit.',
     '$\\frac{[[o.L]] - s([[o.t2]])}{s\'([[o.t2]])} = \\frac{[[o.L]] - [[o.s2]]}{[[o.v2]]} \\approx [[o.dt]]$ s')
T.mc('d1', 'AN 3.3', 'Welche Eigenschaften einer differenzierbaren Zeit-Weg-Funktion $s_1$ garantieren: (1) Geschwindigkeit 0 beim Start, (2) streng monoton zunehmender Weg von $A$ nach $B$?',
     'Geschwindigkeit ist die Ableitung des Weges.', '$s_1\'(0) = 0$ und $s_1\'(t) > 0$ während der Fahrt.')
V = []
for c, b, t0 in grid([144, 96, 192, 216, 120], [Fr(8, 3), Fr(2), Fr(3), Fr(5, 2), Fr(4)], [2, 3, 4]):
    tmax = math.sqrt(float(b) * c / 2)
    Tt = int(tmax * 0.87)
    t1 = math.sqrt(float(b) * c / 6)
    if Tt <= t1 + 1 or t0 >= t1:
        continue
    s = lambda t: -Fr(t) ** 4 / c + b * Fr(t) ** 2
    v = lambda t: -4 * Fr(t) ** 3 / c + 2 * b * Fr(t)
    L = s(Tt)
    t2 = int(t1) - 2 if int(t1) - 2 > t0 else int(t1)
    dtt = (L - s(t2)) / v(t2)
    t1s = fr(Fr(t1).limit_denominator(1)) if abs(t1 - round(t1)) < 1e-9 else dm(round(t1, 2))
    V.append(dict(L=dm(round(float(L), 2)), ci=fr(Fr(1, c)), b=fr(b), b2=fr(2 * b), c12=fr(Fr(12, c)), c4=fr(Fr(4, c)), t0=t0, s0=dm(round(float(s(t0)), 4)), vm=dm(round(float(s(t0)) / t0, 2)),
                  T=Tt, t1=t1s, t2=t2, v2=dm(round(float(v(t2)), 2)), s2=dm(round(float(s(t2)), 2)), dt=dm(round(float(dtt), 2)),
                  a1A=f'$\\approx {dm(round(float(s(t0)) / t0, 2))}$ m/s', a1B=f'$\\approx {dm(round(float(v(t0)), 2))}$ m/s', a1C=f'$\\approx {dm(round(float(s(t0)), 2))}$ m/s',
                  a1D=f'$\\approx {dm(round(float(s(t0)) / t0 / 2, 2))}$ m/s',
                  a2A=f'${Tt}$ s', a2B=f'$\\approx {dm(round(math.sqrt((float(b) * c + math.sqrt((float(b) * c) ** 2 - 4 * c * float(L))) / 2), 2))}$ s',
                  a2C=f'$\\approx {dm(round(float(L) / float(v(Tt / 2)), 2))}$ s' if abs(float(L) / float(v(Tt / 2)) - Tt) > 0.05 else f'${Tt + 2}$ s', a2D=f'${dm(round(t1, 2))}$ s' if abs(t1 - Tt) > 0.05 else f'${Tt - 3}$ s',
                  b1A=f'$t_1 = {t1s}$ s: maximale Geschwindigkeit', b1B=f'$t_1 = {t1s}$ s: maximaler zurückgelegter Weg', b1C=f'$t_1 = {dm(round(tmax, 2))}$ s: maximale Geschwindigkeit',
                  b1D=f'$t_1 = {t1s}$ s: die Läuferin bleibt stehen',
                  c1A=f'${dm(round(float(v(t2)), 2))}$ m/s', c1B=f'${dm(round(float(s(t2)) / t2, 2))}$ m/s', c1C=f'${dm(round(float(-12 * Fr(t2) ** 2 / c + 2 * b), 2))}$ m/s',
                  c1D=f'${dm(round(float(s(t2)), 2))}$ m/s',
                  c2A=f'$\\approx {dm(round(float(dtt), 2))}$ s', c2B=f'$\\approx {dm(round(float(L / v(t2)), 2))}$ s', c2C=f'$\\approx {dm(round(Tt - t2, 2))}$ s' if abs(Tt - t2 - float(dtt)) > 0.05 else f'$\\approx {dm(round(float(dtt) * 2, 2))}$ s',
                  c2D=f'$\\approx {dm(round(float((L - s(t2)) / v(t2)) / 2, 2))}$ s',
                  d1A="$s_1'(0) = 0$ und $s_1'(t) > 0$", d1B="$s_1(0) = 0$ und $s_1''(t) > 0$", d1C="$s_1'(0) = 0$ und $s_1''(t) > 0$", d1D="$s_1(0) = 0$ und $s_1'(t) < 0$"))
T.write(V)

# ---------------------------------------------------------------- 2 Bevölkerungswachstum in den USA
T = Alt('ahs-2016-PT2-2-02', 'bevoelkerungswachstum-usa', 'Bevölkerungswachstum in den USA', ['typ 2', 'exponentialfunktion', 'integral', 'ableitung', 'lineare-funktion', 'modellieren'],
        grade=12, diff=3, mins=20)
T.context = ('Einwohnerzahl der USA in Millionen:\n\n| Jahr | 1790 | 1800 | 1810 | 1820 | 1830 | 1840 | 1850 | 1860 | 1870 | 1880 | 1890 |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n'
             '| Mio. | $3{,}9$ | $5{,}2$ | $7{,}2$ | $9{,}6$ | $12{,}9$ | $17{,}1$ | $23{,}2$ | $31{,}4$ | $38{,}6$ | $49{,}3$ | $62{,}9$ |\n\n'
             '| Jahr | 2003 | 2004 | 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n'
             '| Mio. | $290{,}73$ | $293{,}39$ | $296{,}12$ | $298{,}93$ | $301{,}90$ | $304{,}72$ | $307{,}37$ | $309{,}73$ | $311{,}94$ | $314{,}18$ | $316{,}85$ |\n\n'
             'Für 1790 bis 1890 gilt näherungsweise $B(t) = B_0 \\cdot a^t$ ($t$ … Jahre seit 1790, $B(t)$ in Millionen).')
T.mc('a1', 'FA 5.2', 'Welche Gleichung hat $B$, wenn man die Daten von 1790 und [[o.ye]] verwendet?', '$B_0 = 3{,}9$; $a = \\sqrt[n]{\\frac{B(n)}{B_0}}$.',
     '$[[o.Be]] = 3{,}9 \\cdot a^{[[o.te]]} \\Rightarrow a \\approx [[o.a]]$, also $B(t) = 3{,}9 \\cdot [[o.a]]^t$')
T.mc('a2', 'AN 4.3', 'Was gibt $\\int_0^{[[o.ti]]} B\'(t)\\,\\mathrm{d}t$ an, und welchen Wert hat es laut Tabelle ungefähr?', '$\\int_0^{x} B\'(t)\\,\\mathrm{d}t = B(x) - B(0)$.',
     'Die Zunahme der Einwohnerzahl von 1790 bis [[o.yi]]: rund $[[o.Bi]] - 3{,}9 = [[o.dB]]$ Millionen.')
T.mc('b1', 'AN 1.3', 'Für welches $t^*$ gilt $B\'(t^*) = B_0 \\cdot \\ln(a)$, und was bedeutet dieser Wert?', '$a^{t^*} = 1$.',
     '$t^* = 0$: $B_0 \\ln(a)$ ist die momentane Änderungsrate der Einwohnerzahl im Jahr 1790 (in Millionen pro Jahr).')
T.mc('c1', 'FA 2.2', 'Warum lässt sich die Entwicklung von 2003 bis 2013 näherungsweise durch eine lineare Funktion $N(t) = k \\cdot t + d$ beschreiben, und was bedeutet $k$?',
     'Jährliche Zunahmen vergleichen.', 'Die absolute jährliche Zunahme ist annähernd konstant; $k$ ist die durchschnittliche Zunahme pro Jahr (in Millionen).')
T.mc('c2', 'FA 2.2', 'Wie groß ist $k$ ungefähr, wenn man die Werte von [[o.y1]] und [[o.y2]] verwendet?', 'Differenzenquotient.', '$k = \\frac{[[o.N2]] - [[o.N1]]}{[[o.dy]]} \\approx [[o.k]]$ Millionen pro Jahr')
B19 = {1840: 17.1, 1850: 23.2, 1860: 31.4, 1870: 38.6, 1880: 49.3, 1890: 62.9, 1820: 9.6, 1830: 12.9}
N = dict(zip(range(2003, 2014), [290.73, 293.39, 296.12, 298.93, 301.90, 304.72, 307.37, 309.73, 311.94, 314.18, 316.85]))
V = []
for ye, yi, (y1, y2) in grid([1890, 1870, 1850, 1880, 1860], [1840, 1820, 1830, 1850, 1860, 1880], [(2003, 2013), (2004, 2012), (2005, 2010), (2003, 2008), (2008, 2013), (2006, 2011)]):
    te = ye - 1790
    a = (B19[ye] / 3.9) ** (1 / te)
    k = (N[y2] - N[y1]) / (y2 - y1)
    V.append(dict(ye=ye, te=te, Be=dm(B19[ye]), a=dm(round(a, 4)), ti=yi - 1790, yi=yi, Bi=dm(B19[yi]), dB=dm(round(B19[yi] - 3.9, 1)), y1=y1, y2=y2, N1=dm(N[y1]), N2=dm(N[y2]),
                  dy=y2 - y1, k=dm(round(k, 3)),
                  a1A=f'$B(t) = 3{{,}}9 \\cdot {dm(round(a, 4))}^t$', a1B=f'$B(t) = 3{{,}}9 \\cdot {dm(round(B19[ye] / 3.9 / te + 1, 4))}^t$',
                  a1C=f'$B(t) = 3{{,}}9 \\cdot {dm(round(math.exp(math.log(B19[ye] / 3.9) / te * 10), 4))}^t$', a1D=f'$B(t) = 3{{,}}9 + {dm(round((B19[ye] - 3.9) / te, 4))} \\cdot t$',
                  a2A=f'Zunahme 1790–{yi}: rund ${dm(round(B19[yi] - 3.9, 1))}$ Mio.', a2B=f'Einwohnerzahl {yi}: rund ${dm(B19[yi])}$ Mio.',
                  a2C=f'mittlere jährliche Zunahme 1790–{yi}: rund ${dm(round((B19[yi] - 3.9) / (yi - 1790), 2))}$ Mio.', a2D=f'Summe aller Einwohnerzahlen 1790–{yi}: rund ${dm(round(sum(v for y, v in B19.items() if y <= yi) + 3.9 + 5.2 + 7.2, 1))}$ Mio.',
                  b1A='$t^* = 0$: Änderungsrate im Jahr 1790', b1B='$t^* = 1$: Änderungsrate im Jahr 1791', b1C='$t^* = 0$: Einwohnerzahl im Jahr 1790',
                  b1D='$t^* = 100$: Änderungsrate im Jahr 1890',
                  c1A='absolute jährliche Zunahme annähernd konstant; $k$: mittlere Zunahme pro Jahr', c1B='relative jährliche Zunahme annähernd konstant; $k$: Wachstumsfaktor',
                  c1C='absolute jährliche Zunahme annähernd konstant; $k$: Einwohnerzahl 2003', c1D='Einwohnerzahl annähernd konstant; $k$: mittlere Zunahme pro Jahr',
                  c2A=f'$k \\approx {dm(round(k, 2))}$', c2B=f'$k \\approx {dm(round(N[y2] - N[y1], 2))}$', c2C=f'$k \\approx {dm(round(N[y2] / N[y1], 4))}$', c2D=f'$k \\approx {dm(round(k / 2, 2))}$'))
T.write(V)

# ---------------------------------------------------------------- 3 Pong
T = Alt('ahs-2016-PT2-2-03', 'pong-vektoren-reflexion', 'Pong: Vektoren und Reflexion', ['typ 2', 'vektoren', 'winkel', 'parameterdarstellung', 'konfidenzintervall', 'modellieren'],
        grade=12, diff=4, mins=25)
T.context = ('Beim Videospiel Pong bewegt sich ein Ball (ein Pixel) geradlinig in einem Spielfeld von 800 × 600 Pixeln; der Bildpunkt $(1 \\mid 1)$ liegt links unten, $(800 \\mid 600)$ rechts oben. '
             'An den Rändern wird der Ball nach dem Reflexionsgesetz ($\\alpha = \\beta$) reflektiert. Das Bild wird alle $0{,}02$ s neu aufgebaut; der Geschwindigkeitsvektor '
             '$\\vec v = \\begin{pmatrix} v_x \\\\ v_y \\end{pmatrix}$ gibt die Verschiebung pro Bildaufbau in Pixeln an.')
T.mc('a1', 'AG 3.5', 'Der Ball trifft mit $\\vec v = \\begin{pmatrix} [[o.vx]] \\\\ [[o.vy]] \\end{pmatrix}$ auf den oberen Rand. Unter welchem Winkel $\\alpha$ (zum Rand) trifft er auf?',
     '$\\tan \\alpha = \\frac{v_y}{v_x}$.', '$\\alpha = \\arctan\\left(\\frac{[[o.vy]]}{[[o.vx]]}\\right) \\approx [[o.al]]°$')
T.mc('a2', 'AG 3.5', 'Die Komponenten sind ganzzahlig, und die Summe ihrer Beträge ist höchstens [[o.S]]. Welchen kleinstmöglichen Wert kann der Reflexionswinkel $\\beta$ annehmen?', 'Möglichst flach: $|v_y| = 1$, $|v_x|$ möglichst groß.',
     '$\\vec v = \\begin{pmatrix} \\pm [[o.S1]] \\\\ \\pm 1 \\end{pmatrix}$: $\\beta_{\\min} = \\arctan\\left(\\frac{1}{[[o.S1]]}\\right) \\approx [[o.bm]]°$')
T.mc('b1', 'AG 3.4', 'Der Ball ist im Punkt $([[o.x0]] \\mid [[o.y0]])$ und hat $\\vec v = \\begin{pmatrix} [[o.wx]] \\\\ -[[o.wy]] \\end{pmatrix}$. Nach wie vielen Sekunden wird er am unteren Rand reflektiert?',
     'Nach $n$ Bildaufbauten gilt $y = [[o.y0]] - [[o.wy]] n = 1$.', '$n = [[o.n]]$, also $[[o.n]] \\cdot 0{,}02 = [[o.t]]$ s')
T.mc('b2', 'AG 3.4', 'Welche Parameterdarstellung hat die Gerade, entlang der sich der Ball nach dieser Reflexion bewegt?', 'Auftreffpunkt berechnen; die $y$-Komponente der Richtung wechselt das Vorzeichen.',
     '$X = \\begin{pmatrix} [[o.xr]] \\\\ 1 \\end{pmatrix} + s \\cdot \\begin{pmatrix} [[o.wx]] \\\\ [[o.wy]] \\end{pmatrix}$')
T.mc('c1', 'WS 4.1', 'Von [[o.ng]] Spielen gewinnt Nicola [[o.w]]. Welches symmetrische 95-%-Konfidenzintervall ergibt sich für ihre Gewinnwahrscheinlichkeit?', '$h \\pm 1{,}96\\sqrt{\\frac{h(1-h)}{n}}$.',
     '$h \\approx [[o.h]]$: [[o.c1A]]')
T.mc('c2', 'WS 4.1', 'Warum ist ein 100-%-Konfidenzintervall nicht sinnvoll?', 'Welches Intervall enthält den wahren Wert sicher?', 'Es wäre das ganze Intervall $\\lbrack 0; 1 \\rbrack$ und brächte keine Information.')
V = []
for (vx, vy), S, (x0, wx, wy, n), (ng, w) in grid([(4, 7), (5, 3), (3, 8), (6, 5), (2, 9), (7, 4)], [20, 16, 24, 12],
                                                [(401, 2, 3, 100), (300, 3, 2, 120), (250, 4, 5, 50), (500, -2, 4, 60), (420, 3, 6, 40)], [(45, 31), (50, 32), (60, 37), (40, 26)]):
    y0 = 1 + wy * n
    xr = x0 + wx * n
    if not 1 <= xr <= 800 or y0 > 600:
        continue
    al = math.degrees(math.atan(vy / vx))
    bm = math.degrees(math.atan(1 / (S - 1)))
    h = w / ng
    e = 1.96 * math.sqrt(h * (1 - h) / ng)
    iv = lambda a_, b_: f'$\\lbrack {dm(round(a_, 3))}; {dm(round(b_, 3))} \\rbrack$'
    V.append(dict(vx=vx, vy=vy, al=dm(round(al, 2)), S=S, S1=S - 1, bm=dm(round(bm, 2)), x0=x0, y0=y0, wx=wx, wy=wy, n=n, t=dm(round(n * 0.02, 2)), xr=xr, ng=ng, w=w, h=dm(round(h, 3)),
                  a1A=f'$\\approx {dm(round(al, 1))}°$', a1B=f'$\\approx {dm(round(90 - al, 1))}°$', a1C=f'$\\approx {dm(round(math.degrees(math.atan(vy / (vx + vy))), 1))}°$',
                  a1D=f'$\\approx {dm(round(math.degrees(math.atan2(vy, vx)) * 2, 1))}°$' if round(al * 2, 1) < 180 else f'$\\approx {dm(round(al / 2, 1))}°$',
                  a2A=f'$\\approx {dm(round(bm, 2))}°$', a2B=f'$\\approx {dm(round(math.degrees(math.atan(1 / S)), 2))}°$', a2C=f'$\\approx {dm(round(math.degrees(math.atan(2 / (S - 2))), 2))}°$',
                  a2D=f'$\\approx {dm(round(90 - bm, 2))}°$',
                  b1A=f'${dm(round(n * 0.02, 2))}$ s', b1B=f'${n}$ s', b1C=f'${dm(round(y0 / wy * 0.02, 3))}$ s' if abs(y0 / wy - n) > 0.01 else f'${dm(round((n + 1) * 0.02, 2))}$ s', b1D=f'${dm(round(n * 0.02 / 2, 2))}$ s',
                  b2A=f'$X = \\begin{{pmatrix}} {xr} \\\\ 1 \\end{{pmatrix}} + s \\cdot \\begin{{pmatrix}} {wx} \\\\ {wy} \\end{{pmatrix}}$',
                  b2B=f'$X = \\begin{{pmatrix}} {xr} \\\\ 1 \\end{{pmatrix}} + s \\cdot \\begin{{pmatrix}} {wx} \\\\ {-wy} \\end{{pmatrix}}$',
                  b2C=f'$X = \\begin{{pmatrix}} {x0} \\\\ {y0} \\end{{pmatrix}} + s \\cdot \\begin{{pmatrix}} {wx} \\\\ {wy} \\end{{pmatrix}}$',
                  b2D=f'$X = \\begin{{pmatrix}} {xr} \\\\ 1 \\end{{pmatrix}} + s \\cdot \\begin{{pmatrix}} {-wx} \\\\ {wy} \\end{{pmatrix}}$',
                  c1A=iv(h - e, h + e), c1B=iv(h - e / 1.96, h + e / 1.96), c1C=iv(h - 1.96 * h * (1 - h) / ng ** 0.5, h + 1.96 * h * (1 - h) / ng ** 0.5), c1D=iv(h - e * 2.576 / 1.96, h + e * 2.576 / 1.96),
                  c2A='Es wäre $\\lbrack 0; 1 \\rbrack$ und ohne Informationsgewinn.', c2B='Dafür bräuchte man genau 100 Spiele.', c2C='Es wäre leer, weil kein Wert sicher ist.',
                  c2D='Es wäre identisch mit dem 95-%-Intervall.'))
T.write(V)

# ---------------------------------------------------------------- 4 Roulette
T = Alt('ahs-2016-PT2-2-04', 'roulette-bankvorteil', 'Roulette: Unabhängigkeit und Bankvorteil', ['typ 2', 'binomialverteilung', 'erwartungswert', 'unabhaengigkeit', 'gluecksspiel'],
        grade=12, diff=3, mins=20)
T.context = ('Beim französischen Roulette gibt es 18 rote, 18 schwarze Nummernfächer und das grüne Fach 0; jedes Fach ist gleich wahrscheinlich. Gewinnquoten: Rouge/Noir 1:1, '
             'Dutzend (z. B. 13–24) 2:1, Cheval (zwei Zahlen) 17:1, Plein (eine Zahl) 35:1. Eine Quote 2:1 bedeutet: Im Gewinnfall erhält man den Einsatz und das Doppelte des Einsatzes zurück. '
             'Der Bankvorteil ist der erwartete Verlust bezogen auf den Einsatz.')
T.mc('a1', 'WS 2.2', '„Nach fünfmal Rot hintereinander fällt die Kugel beim 6. Spiel wahrscheinlicher auf Schwarz.“ Stimmt das?', 'Sind die Spiele voneinander abhängig?',
     'Nein: Die Spiele sind unabhängig, es gilt weiterhin $P(\\text{Rouge}) = P(\\text{Noir}) = \\frac{18}{37}$.')
T.mc('a2', 'WS 3.2', 'Wie groß ist die Wahrscheinlichkeit, dass die Kugel bei [[o.n]] Spielen höchstens [[o.m]]-mal in ein rotes Fach fällt?', 'Binomialverteilung mit $p = \\frac{18}{37}$.',
     '$P(X \\le [[o.m]]) \\approx [[o.P]]$')
T.mc('b1', 'WS 3.1', 'Eine Spielerin setzt € [[o.E]] auf [[o.bet]]. Wie groß ist der Bankvorteil?', 'Erwarteten Gewinn berechnen und durch den Einsatz dividieren.',
     '$E = \\frac{[[o.k]]}{37} \\cdot [[o.g]] - \\frac{[[o.kk]]}{37} \\cdot [[o.E]] = -\\frac{[[o.E]]}{37} \\approx -[[o.L]]$, also rund $2{,}7 \\%$ des Einsatzes.')
T.mc('b2', 'WS 3.1', 'Ändert sich der Bankvorteil in Prozent, wenn man bei einem Einsatz von € $a$ auf [[o.bet2]] setzt?', 'Erwarteten Gewinn allgemein mit $a$ berechnen.',
     'Nein: Der erwartete Gewinn ist wieder $-\\frac{a}{37}$, der Bankvorteil bleibt bei rund $2{,}7 \\%$.')
BETS = [('ein Dutzend', 12, 2), ('Rouge', 18, 1), ('Cheval', 2, 17), ('Plein', 1, 35), ('Noir', 18, 1)]
V = []
for (n, m), (bet, k, q), E, bet2 in grid([(100, 40), (50, 20), (80, 35), (60, 25), (120, 50), (40, 15)], BETS, [10, 5, 20, 50], ['Cheval', 'Plein', 'ein Dutzend', 'Rouge']):
    if bet2 == bet:
        continue
    P = binom_cdf(n, 18 / 37, m)
    g = q * E
    L = E / 37
    V.append(dict(n=n, m=m, P=dm(round(P, 4)), E=E, bet=bet, bet2=bet2, k=k, kk=37 - k, g=g, L=dm(round(L, 2)),
                  a1A='Nein, die Spiele sind unabhängig.', a1B='Ja, langfristig gleichen sich die Häufigkeiten aus.', a1C='Ja, Schwarz hat dann die Wahrscheinlichkeit $\\frac{1}{2}$.',
                  a1D='Nein, Rot ist dann wahrscheinlicher, weil es gerade „läuft“.',
                  a2A=f'$\\approx {dm(round(P, 4))}$', a2B=f'$\\approx {dm(round(1 - P, 4))}$', a2C=f'$\\approx {dm(round(binom_cdf(n, 0.5, m), 4))}$',
                  a2D=f'$\\approx {dm(round(math.comb(n, m) * (18 / 37) ** m * (19 / 37) ** (n - m), 4))}$',
                  b1A='rund $2{,}7 \\%$', b1B='rund $5{,}4 \\%$', b1C=f'rund ${dm(round(k / 37 * 100, 1))} \\%$' if round(k / 37 * 100, 1) not in (2.7, 5.4) else 'rund $1{,}4 \\%$', b1D='0 %, das Spiel ist fair',
                  b2A='Nein, er bleibt bei rund $2{,}7 \\%$.', b2B='Ja, er wird größer, weil die Gewinnwahrscheinlichkeit kleiner ist.', b2C='Ja, er wird kleiner, weil die Gewinnquote höher ist.',
                  b2D='Das hängt vom Einsatz $a$ ab.'))
T.write(V)
