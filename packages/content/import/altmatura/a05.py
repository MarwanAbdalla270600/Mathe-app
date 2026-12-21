"""Altmatura AHS, Nebentermin Winter 2025 (Jänner 2026) – Teil 2 (Aufgaben 25–28). Zeichen-/Grafikteile weggelassen;
Hallenbad b2) ist als srdp-bhs-a-hallenbad-wasserstand-relative-absolute-aenderung vorhanden."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2503)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


# ---------------------------------------------------------------- 25 Hallenbad (a, c)
T = Alt('ahs-2025-PT3-2-25', 'hallenbad', 'Hallenbad', ['typ 2', 'term-aufstellen', 'prozent', 'integral', 'flaeche'], grade=12, diff=3, mins=15)
T.mc('a1', 'AG 2.1',
     'In einem Hallenbad kostet die Tageskarte für Erwachsene $p$ Euro, die Abendkarte für Erwachsene um [[o.r]] % weniger. Kinderkarten kosten jeweils nur [[o.s]] % '
     'der entsprechenden Erwachsenenkarte. An einem Tag werden $e_1$ Tageskarten und $e_2$ Abendkarten für Erwachsene sowie $k_1$ Tageskarten und $k_2$ Abendkarten '
     'für Kinder verkauft. Mit welcher Formel berechnet man die Einnahmen $E$?',
     'Abendkarte: $p \\cdot (1 - r)$; Kinderkarte: Faktor $s$.', '[[o.a1A]]')
T.mc('c1', 'AN 4.3',
     'Die Grundfläche eines Whirlpools ist die Fläche zwischen dem Graphen von $f(x) = -[[o.k]] \\cdot (x - 1) \\cdot e^{-x}$ und der $x$-Achse im Intervall $[0; [[o.u]]]$ '
     '($x$, $f(x)$ in m). Wie groß ist ihr Flächeninhalt? (Hinweis: $F(x) = [[o.k]] \\cdot x \\cdot e^{-x}$ ist eine Stammfunktion von $f$.)',
     'Bei $x = 1$ wechselt $f$ das Vorzeichen – getrennt integrieren.',
     '$\\int_0^1 f\\,\\mathrm{d}x - \\int_1^{[[o.u]]} f\\,\\mathrm{d}x = 2 F(1) - F(0) - F([[o.u]]) \\approx [[o.Av]]$ m²',
     mist=[('B', 'Über das ganze Intervall integriert, ohne den Vorzeichenwechsel zu beachten.', 'Flächen unter der $x$-Achse zählen positiv.')])
V = []
for r, s, k, u in grid([20, 25, 30, 35, 40], [50, 60, 70], [3, 4, 5], [4, 5, 6, 7]):
    a, b = dm(1 - r / 100), dm(s / 100)
    F = lambda x: k * x * math.exp(-x)
    A = 2 * F(1) - F(0) - F(u)
    V.append(dict(r=r, s=s, k=k, u=u, Av=dm(round(A, 3)),
                  a1A=f'$E = p \\cdot (e_1 + {a} e_2 + {b} k_1 + {b} \\cdot {a} k_2)$',
                  a1B=f'$E = p \\cdot (e_1 + {a} e_2 + {b} k_1 + {b} k_2)$',
                  a1C=f'$E = p \\cdot (e_1 + {dm(r / 100)} e_2 + {b} k_1 + {b} \\cdot {dm(r / 100)} k_2)$',
                  a1D=f'$E = p \\cdot (e_1 + e_2) \\cdot {a} + p \\cdot {b} \\cdot (k_1 + k_2)$',
                  c1A=f'{de(round(A, 3))} m²', c1B=f'{de(round(abs(F(u) - F(0)), 3))} m²', c1C=f'{de(round(F(1), 3))} m²',
                  c1D=f'{de(round(F(1) - F(u), 3))} m²'))
T.write(V)

# ---------------------------------------------------------------- 26 Polynomfunktionen dritten Grades
T = Alt('ahs-2025-PT3-2-26', 'polynomfunktionen-dritten-grades', 'Polynomfunktionen dritten Grades',
        ['typ 2', 'polynomfunktion', 'wendepunkt', 'tangente', 'steigungswinkel', 'vektoren'], grade=12, diff=3, mins=20)
T.context = ('Gegeben ist eine Polynomfunktion 3. Grades $f$ mit $f(x) = a x^3 + b x^2 + c x + d$ ($a \\ne 0$). Die Tangente im Wendepunkt $W$ ist '
             '$t_W\\colon [[o.m]] x + y = [[o.q]]$.')
T.mc('a1', 'AG 4.1', 'Die Tangente $t_W$ schließt mit der $x$-Achse den Winkel $\\alpha$ mit $0° < \\alpha < 90°$ ein. Wie groß ist $\\alpha$?',
     'Steigung von $t_W$ bestimmen; $\\tan(\\alpha) = |k|$.', '$y = -[[o.m]] x + [[o.q]]$, $\\tan(\\alpha) = [[o.m]] \\Rightarrow \\alpha \\approx [[o.a1A]]$')
T.mc('a2', 'AG 3.3', 'Die Tangente $t_P$ in einem Punkt $P$ steht normal auf $t_W$ (Skalarprodukt der Richtungsvektoren ist 0). Welcher Vektor ist ein Richtungsvektor von $t_P$?',
     'Ein Richtungsvektor von $t_W$ ist $\\begin{pmatrix}1\\\\ -[[o.m]]\\end{pmatrix}$.',
     '$\\begin{pmatrix}1\\\\ -[[o.m]]\\end{pmatrix} \\cdot \\begin{pmatrix}[[o.m]]\\\\ 1\\end{pmatrix} = [[o.m]] - [[o.m]] = 0$')
T.mc('b1', 'AN 3.3', 'Es gilt $f\'\'(x) = [[o.p]] x - [[o.pq]]$. Welche Koordinaten hat der Wendepunkt $W$?',
     '$f\'\'(x) = 0$ liefert die Wendestelle; die $y$-Koordinate liefert die Tangente $t_W$ (sie geht durch $W$).',
     '$x_W = [[o.xw]]$, $y_W = [[o.q]] - [[o.m]] \\cdot [[o.xw]] = [[o.yw]]$')
T.gap('c1', 'AN 3.3', f'Gegeben ist $g(x) = a_1 x^3 + b_1 x^2 + c_1 x + d_1$ mit $a_1 \\ne 0$.\n\n{GT} Die Polynomfunktion $g$ hat **(1)**; das Krümmungsverhalten des Graphen von $g$ ist unabhängig von der Wahl der Parameter **(2)**.',
      '$g\'$ ist quadratisch, $g\'\'(x) = 6 a_1 x + 2 b_1$.', '$g\'(x) = 0$ hat keine, eine (doppelte, ohne Vorzeichenwechsel) oder zwei Lösungen; '
      'Extremstellen gibt es also keine oder genau zwei. $g\'\'$ hängt nur von $a_1$ und $b_1$ ab.')
V = []
for m, q, (p, xw) in grid([2, 3, 4, 5, 6, 7, 8, 9], [-4, -2, 1, 2, 3, 5], [(p, xw) for p in (6, 12, 18, 24) for xw in (-2, -1, 1, 2, 3)]):
    al = math.degrees(math.atan(m))
    yw = q - m * xw
    V.append(dict(m=m, q=q, p=p, pq=p * xw if p * xw >= 0 else None, xw=xw, yw=yw,
                  a1A=f'{de(round(al, 2))}°', a1B=f'{de(round(90 - al, 2))}°', a1C=f'{de(round(math.degrees(math.atan(1 / m)) + 45, 2))}°',
                  a1D=f'{de(round(math.degrees(math.atan(q)) if q > 0 else 180 - al, 2))}°',
                  a2A=f'$\\begin{{pmatrix}}{m}\\\\ 1\\end{{pmatrix}}$', a2B=f'$\\begin{{pmatrix}}1\\\\ {m}\\end{{pmatrix}}$',
                  a2C=f'$\\begin{{pmatrix}}-{m}\\\\ 1\\end{{pmatrix}}$', a2D=f'$\\begin{{pmatrix}}1\\\\ -{m}\\end{{pmatrix}}$',
                  b1A=f'$W = ({xw} \\mid {yw})$', b1B=f'$W = ({xw} \\mid {q})$', b1C=f'$W = ({-xw} \\mid {q + m * xw})$', b1D=f'$W = ({xw} \\mid {q + m * xw})$',
                  c1g1a='entweder keine oder genau zwei Extremstellen', c1g1b='entweder keine oder genau eine Extremstelle', c1g1c='in jedem Fall genau zwei Extremstellen',
                  c1g2a='$c_1$ und $d_1$', c1g2b='$a_1$ und $c_1$', c1g2c='$b_1$ und $c_1$'))
V = [v for v in V if v['pq'] is not None and v['b1A'] != v['b1D']]
T.write(V)

# ---------------------------------------------------------------- 27 Siebenkampf der Frauen (a, b)
T = Alt('ahs-2025-PT3-2-27', 'siebenkampf-der-frauen', 'Siebenkampf der Frauen', ['typ 2', 'boxplot', 'potenzfunktion', 'parameter', 'vektoren', 'winkel'],
        grade=11, diff=3, mins=20)
T.mc2('a1', 'WS 1.3',
      'Die Gesamtpunktzahlen im Finale eines Siebenkampfs sind in einem Boxplot dargestellt: Minimum [[o.mn]], 1. Quartil [[o.q1]], Median [[o.md]], 3. Quartil [[o.q3]], '
      'Maximum [[o.mx]]. Kreuzen Sie die beiden zutreffenden Aussagen an.',
      'Zwischen benachbarten Kennzahlen liegt jeweils etwa ein Viertel der Daten; Minimum und Maximum werden tatsächlich erreicht.',
      'Das Maximum wird von mindestens einer Sportlerin erreicht; mindestens 75 % liegen bei oder über dem 1. Quartil. Die Spannweite ist [[o.sp]].', nR=3, nF=4)
T.mc('b1', 'FA 3.2',
     'Beim Speerwurf erhält man $S(x) = 15{,}9803 \\cdot (x - 3{,}8)^b$ Punkte, auf ganze Zahlen abgerundet ($x$ … Wurfweite in m, $b > 0$). '
     'Für $x = 58{,}29$ gilt $S(58{,}29) = 1021{,}77$. Wie viele Punkte erhält man für eine Wurfweite von [[o.xT]] m?',
     'Zuerst $b$ aus der gegebenen Angabe berechnen (Logarithmus), dann einsetzen und abrunden.',
     '$b = \\frac{\\ln(1021{,}77 / 15{,}9803)}{\\ln(54{,}49)} \\approx 1{,}04$, $S([[o.x]]) \\approx [[o.Sv]]$ → [[o.b1A]]')
T.mc('b2', 'AG 3.4', 'Die Abwurfgeschwindigkeit wird durch $\\vec v = \\begin{pmatrix}v_x\\\\ v_y\\end{pmatrix}$ mit $v_x, v_y > 0$ beschrieben. Mit welcher Formel berechnet man '
     'den Abwurfwinkel $\\alpha$ gegenüber der Waagrechten?', 'Rechtwinkeliges Dreieck mit den Katheten $v_x$ (waagrecht) und $v_y$ (senkrecht).',
     '$\\tan(\\alpha) = \\frac{v_y}{v_x}$')
b = math.log(1021.77 / 15.9803) / math.log(54.49)
V = []
for (mn, q1, md, q3, mx), x in grid([(5959, 6143.5, 6452, 6713.5, 6947), (5810, 6020, 6301, 6589, 6893), (6005, 6210.5, 6398, 6640, 7012),
                                         (5702, 5988, 6255.5, 6560, 6798), (5880, 6100, 6365, 6702.5, 7045)], [35.5, 40.2, 43.8, 46.1, 50.6, 52.3, 55.0, 61.4]):
    S = 15.9803 * (x - 3.8) ** b
    sp = round(mx - mn, 1)
    pct = (mx - mn) / mx * 100
    V.append(dict(mn=th(mn), q1=de(q1) if q1 % 1 else th(int(q1)), md=de(md) if md % 1 else th(int(md)), q3=de(q3) if q3 % 1 else th(int(q3)), mx=th(mx),
                  sp=de(sp) if sp % 1 else th(int(sp)),
                  a1R1=f'Es gibt zumindest eine Sportlerin, die eine Gesamtpunktzahl von {th(mx)} erreicht hat.',
                  a1R2=f'Mindestens 75 % der Sportlerinnen haben eine Gesamtpunktzahl von mindestens {de(q1) if q1 % 1 else th(int(q1))} erreicht.',
                  a1R3=f'Die Spannweite der Gesamtpunktzahlen beträgt {de(sp) if sp % 1 else th(int(sp))}.',
                  a1F1=f'Mehr als 50 % der Sportlerinnen haben mehr als {de(q3) if q3 % 1 else th(int(q3))} Punkte erreicht.',
                  a1F2='Die Spannweite der Gesamtpunktzahlen beträgt mehr als 1.500.',
                  a1F3=f'Die Gesamtpunktzahl der schwächsten Sportlerin ist um {round(pct) + 10} % niedriger als jene der besten.',
                  a1F4=f'Genau die Hälfte der Sportlerinnen hat zwischen {th(mn)} und {de(q1) if q1 % 1 else th(int(q1))} Punkte erreicht.',
                  x=dm(x), xT=de(x), Sv=dm(round(S, 2)),
                  b1A=f'{math.floor(S)} Punkte', b1B=f'{math.floor(S) + 1} Punkte', b1C=f'{math.floor(1021.77 * x / 58.29)} Punkte',
                  b1D=f'{math.floor(15.9803 * (x - 3.8))} Punkte',
                  b2A='$\\alpha = \\arctan\\left(\\frac{v_y}{v_x}\\right)$', b2B='$\\alpha = \\arctan\\left(\\frac{v_x}{v_y}\\right)$',
                  b2C='$\\alpha = \\arcsin\\left(\\frac{v_y}{v_x}\\right)$', b2D='$\\alpha = \\arccos\\left(\\frac{v_y}{v_x}\\right)$'))
T.write(V)

# ---------------------------------------------------------------- 28 Bevölkerungsentwicklung der USA
T = Alt('ahs-2025-PT3-2-28', 'bevoelkerungsentwicklung-usa', 'Bevölkerungsentwicklung der USA',
        ['typ 2', 'exponentialfunktion', 'prozentuelle-abweichung', 'logistisches-wachstum', 'wendestelle', 'aenderungsrate'], grade=12, diff=4, mins=25)
T.context = ('Einwohnerzahl der USA (in Mio.):\n\n| Jahr | 1900 | 1920 | 1940 | 1960 | 1980 | 2000 |\n|---|---|---|---|---|---|---|\n'
             '| Einwohner | 76 | 106 | 132 | 179 | 227 | 281 |')
T.mc('a1', 'FA 5.1', 'Die Entwicklung soll durch $f(t) = a \\cdot b^t$ modelliert werden ($t$ in Jahren ab 1900, $f(t)$ in Mio.). Verwendet werden die Werte für 1900 und [[o.y2]]. '
     'Welche Funktionsgleichung ergibt sich?', '$a = f(0)$, $b$ aus $a \\cdot b^{[[o.d2]]} = [[o.v2]]$.',
     '$a = 76$, $b = \\left(\\frac{[[o.v2]]}{76}\\right)^{\\frac{1}{[[o.d2]]}} \\approx [[o.bv]]$')
T.mc('a2', 'FA 5.3', 'Um wie viel Prozent weicht der Modellwert für [[o.y3]] vom Tabellenwert ab?', 'Relative Abweichung: (Modellwert − Tabellenwert) : Tabellenwert.',
     '$f([[o.d3]]) \\approx [[o.f3]]$, $\\frac{[[o.f3]] - [[o.v3]]}{[[o.v3]]} \\approx [[o.dev]]$')
T.mc('b1', 'AN 3.3',
     'Nach Verhulst gilt $B(t) = \\frac{3{,}9}{0{,}01977 + 0{,}98023 \\cdot e^{-0{,}03134 t}}$ ($t$ in Jahren ab 1790, $B(t)$ in Mio.). '
     'Wie viele Jahre nach 1790 war die momentane Änderungsrate am größten?', 'Die größte Änderungsrate liegt an der Wendestelle ($B\'\'(t) = 0$).',
     '$B\'\'(t) = 0$ bzw. $0{,}98023 \\cdot e^{-0{,}03134 t} = 0{,}01977 \\Rightarrow t \\approx 124{,}6$ Jahre')
T.mc('b2', 'AN 1.3', 'Wie viele Jahre nach 1790 war die momentane Änderungsrate erstmals halb so groß wie im Jahr [[o.yc]]?',
     '$B\'([[o.tc]])$ berechnen und $B\'(t) = \\frac{1}{2} B\'([[o.tc]])$ mit Technologie lösen (kleinste Lösung).',
     '$B\'([[o.tc]]) \\approx [[o.bc]]$ Mio./Jahr, erste Lösung von $B\'(t) = [[o.bh]]$: $t \\approx [[o.th]]$ Jahre')


def Bv(t):
    return 3.9 / (0.01977 + 0.98023 * math.exp(-0.03134 * t))


def dB(t, h=1e-4):
    return (Bv(t + h) - Bv(t - h)) / (2 * h)


tw = math.log(0.98023 / 0.01977) / 0.03134
data = {1900: 76, 1920: 106, 1940: 132, 1960: 179, 1980: 227, 2000: 281}
V = []
for y2, y3, yc in grid([1920, 1940, 1960, 1980], [1960, 1980, 2000], [1850, 1870, 1890, 1910, 1930, 1950]):
    if y3 <= y2:
        continue
    d2, d3 = y2 - 1900, y3 - 1900
    bb = (data[y2] / 76) ** (1 / d2)
    f3 = 76 * bb ** d3
    dev = (f3 - data[y3]) / data[y3] * 100
    tc = yc - 1790
    half = dB(tc) / 2
    th_ = next(t / 10 for t in range(0, 4000) if dB(t / 10) >= half)
    V.append(dict(y2=y2, d2=d2, v2=data[y2], bv=dm(round(bb, 5)), y3=y3, d3=d3, v3=data[y3], f3=dm(round(f3, 1)),
                  dev=dm(round(dev, 1)) + ' \\, \\%',
                  a1A=f'$f(t) = 76 \\cdot {dm(round(bb, 5))}^t$', a1B=f'$f(t) = 76 \\cdot {dm(round((data[y2] - 76) / d2, 3))}^t$',
                  a1C=f'$f(t) = {data[y2]} \\cdot {dm(round(bb, 5))}^t$', a1D=f'$f(t) = 76 \\cdot {dm(round(data[y2] / 76, 4))}^t$',
                  a2A=f'{de(round(dev, 1))} %', a2B=f'{de(round(f3 - data[y3], 1))} %', a2C=f'{de(round((f3 - data[y3]) / f3 * 100, 1))} %' if abs(dev) > 1.5 else f'{de(round(dev * 2 + 3, 1))} %',
                  a2D=f'{de(round(-dev, 1))} %',
                  b1A='rund 124,6 Jahre', b1B='rund 31,9 Jahre', b1C='rund 62,3 Jahre', b1D='rund 249,2 Jahre',
                  yc=yc, tc=tc, bc=dm(round(dB(tc), 4)), bh=dm(round(half, 4)), th=dm(th_),
                  b2A=f'rund {de(th_)} Jahre', b2B=f'rund {de(round(tc / 2, 1))} Jahre', b2C=f'rund {de(round(2 * tw - th_, 1))} Jahre',
                  b2D=f'rund {de(round(th_ + 25.3, 1))} Jahre'))
T.write(V)
