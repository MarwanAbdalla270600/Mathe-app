"""Altmatura BHS – Teil A (alle Cluster) 2025-PT3 und 2026-PT2: Hitzeindex, Kleingarten, Island (2025-PT3), Gartenzäune, ChatGPT, Bologna (2026-PT2).
Grafik- und Skizzenteile werden durch Koordinaten bzw. Zahlenangaben ersetzt oder weggelassen."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, r0, r1, r2, r3, r4

seed(40808)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Hitzeindex (2025-PT3)
T = Alt('bhs-2025-PT3-A-hitzeindex', 'hitzeindex-lineare-parameter-quadratische-gleichung-median', 'Hitzeindex: lineare Parameter, quadratisches Modell und Median',
        ['teil a', 'lineare-funktion', 'quadratische-funktion', 'ableitung', 'median'], grade=11, diff=2)
T.context = 'Der Hitzeindex gibt die gefühlte Temperatur an. Er hängt von der gemessenen Temperatur und der Luftfeuchtigkeit $x$ (in %) ab.'
T.mc('a1', 'A3 3.2', 'Für eine bestimmte Temperatur gilt $H_1(x) = k \\cdot x + d$. Bei [[o.x1]] % Luftfeuchtigkeit beträgt der Hitzeindex [[o.h1]] °C, bei [[o.x2]] % [[o.h2]] °C. Wie groß sind $k$ und $d$?',
     '$k = \\frac{H_2 - H_1}{x_2 - x_1}$; $d$ durch Einsetzen eines Punktes.', '[[o.a1A]]')
T.mc('b1', ['A2 2.9', 'A4 4.4'], 'Für eine andere Temperatur gilt $H_2(x) = [[o.a]] \\cdot x^2 - [[o.b]] \\cdot x + [[o.c]]$ mit $40 \\leq x \\leq 100$. Bei welcher Luftfeuchtigkeit beträgt der Hitzeindex [[o.H]] °C, und welche Vorzeichen haben $H_2\'$ und $H_2\'\'$ im ganzen Intervall?',
     'Quadratische Gleichung lösen und die Lösung im Definitionsbereich wählen; $H_2\'(x) = 2 a x - b$, $H_2\'\'(x) = 2 a$.', '[[o.b1A]]')
T.mc('c1', 'A5 5.2', 'In einer Sommerwoche wurde täglich um 12 Uhr der Hitzeindex ermittelt (in °C): [[o.vals]]. Dabei ist $a$ der kleinste und $b$ der größte Wert der Woche. Wie groß ist der Median der 7 Werte?',
     'Werte ordnen: $a$ steht ganz vorne, $b$ ganz hinten; der Median ist der 4. Wert.', '[[o.c1A]]')
V = []
for (x1, h1, x2, h2), (a, b, c, H), vals in grid([(55, 29, 77, 32), (40, 27, 80, 33), (50, 30, 70, 34), (45, 28, 85, 36), (60, 31, 90, 35)], [(0.0021, 0.054, 28.5, 35), (0.0025, 0.08, 30, 38), (0.0018, 0.03, 27, 33), (0.003, 0.1, 31, 40), (0.002, 0.05, 29, 36)],
                                                 [[34, 37, 'a', 31, 40, 'b', 39], [30, 'b', 33, 35, 'a', 29, 36], ['a', 32, 38, 36, 'b', 33, 35], [28, 31, 'b', 'a', 30, 34, 33], [36, 'a', 41, 'b', 38, 35, 40]]):
    k = (h2 - h1) / (x2 - x1)
    d = h1 - k * x1
    xs = solve(lambda x: a * x * x - b * x + c - H, 40, 100)
    nums = sorted(v for v in vals if v != 'a' and v != 'b')
    med = nums[2]
    o = dict(x1=x1, h1=h1, x2=x2, h2=h2, a=dm(a), b=dm(b), c=dm(c), H=H, vals=', '.join(str(v) if isinstance(v, int) else f'${v}$' for v in vals))
    o.update(four('a1', f'$k \\approx {r4(k)}$ °C pro %, $d \\approx {r2(d)}$ °C', [f'$k \\approx {r4((x2 - x1) / (h2 - h1))}$ °C pro %, $d \\approx {r2(h1 - (x2 - x1) / (h2 - h1) * x1)}$ °C', f'$k \\approx {r4(k)}$ °C pro %, $d \\approx {r2(h1 + k * x1)}$ °C',
                                                                                     f'$k \\approx {r4(h2 / x2 - h1 / x1)}$ °C pro %, $d \\approx {r2(h1 - (h2 / x2 - h1 / x1) * x1)}$ °C', f'$k \\approx {r4(k)}$ °C pro %, $d = {h1}$ °C']))
    o.update(four('b1', f'bei rund {de(round(xs, 1))} %; $H_2\'(x) > 0$ und $H_2\'\'(x) > 0$', [f'bei rund {de(round(xs, 1))} %; $H_2\'(x) < 0$ und $H_2\'\'(x) > 0$', f'bei rund {de(round(xs, 1))} %; $H_2\'(x) > 0$ und $H_2\'\'(x) < 0$',
                                                                                         f'bei rund {de(round(solve(lambda x: a * x * x - b * x + c - H, -200, 0), 1))} %; $H_2\'(x) > 0$ und $H_2\'\'(x) > 0$', f'bei rund {de(round(xs, 1))} %; $H_2\'(x) > 0$ und $H_2\'\'(x) = 0$']))
    o.update(four('c1', f'{med} °C', [f'{nums[1]} °C', f'{nums[3]} °C', f'{de(round(sum(nums) / 5, 1))} °C', f'{vals[3]} °C' if isinstance(vals[3], int) else f'{nums[0]} °C']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kleingarten (2025-PT3)
T = Alt('bhs-2025-PT3-A-kleingarten', 'kleingarten-flaeche-trapez-minus-integral', 'Kleingarten: Grundstücksfläche als Trapez minus Integral',
        ['teil a', 'integral', 'flaecheninhalt', 'trapez'], grade=12, diff=2)
T.context = 'Ein Kleingartengrundstück wird in einem Koordinatensystem dargestellt ($x$, $y$ in m).'
T.mc('a1', ['A4 4.8', 'A2 2.5'], 'Das Grundstück hat die Eckpunkte $P = ([[o.x0]] \\mid [[o.yP]])$, $Q = ([[o.x1]] \\mid [[o.yQ]])$, $R = ([[o.x1]] \\mid [[o.yR]])$ und $S = ([[o.x0]] \\mid [[o.yS]])$. Die Seiten $QR$, $RS$ und $SP$ sind gerade Strecken, die Seite von $P$ nach $Q$ ist der Graph einer Funktion $f$. Mit welchem Ausdruck berechnet man den Flächeninhalt?',
     'Fläche unter der Strecke $SR$ (Trapez) minus Fläche unter dem Graphen von $f$.', '[[o.a1A]]')
V = []
for x0, (w, yP, yQ, yS, yR) in grid([2, 0, 3, 1, 5], [(24, 2, 9, 17, 19), (20, 3, 7, 15, 21), (30, 1, 6, 18, 22), (18, 2, 5, 14, 16), (25, 4, 8, 20, 18), (22, 1, 10, 16, 20)]):
    x1 = x0 + w
    I = f'\\int_{{{x0}}}^{{{x1}}} f(x)\\,\\mathrm{{d}}x'
    mid = (yS + yR) / 2
    o = dict(x0=x0, x1=x1, yP=yP, yQ=yQ, yR=yR, yS=yS)
    o.update(four('a1', f'${dm(mid)} \\cdot {w} - {I}$', [f'${I} + {dm(mid)} \\cdot {w}$', f'${min(yS, yR)} \\cdot {w} - {I}$', f'${max(yS, yR)} \\cdot {w} - {I}$', f'${dm(mid)} \\cdot {w} - {I} - {dm((yP + yQ) / 2)} \\cdot {w}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Island (2025-PT3)
T = Alt('bhs-2025-PT3-A-island', 'island-kraftsteine-arbeit-kugelradius-lineares-wachstum', 'Island: Arbeit beim Heben, Kugelradius aus Masse und lineares Baumwachstum',
        ['teil a', 'formel', 'kugel', 'prozent', 'lineare-funktion'], grade=10, diff=2)
T.context = 'Am Strand von Dritvík findet man Kraftsteine, die früher zum Kräftemessen verwendet wurden; Islands höchster Baum wurde 1949 gepflanzt.'
T.mc('a1', 'A2 2.6', 'Ein Kraftstein der Masse [[o.m]] kg wird um [[o.h]] cm angehoben. Die Arbeit ist $W = m \\cdot g \\cdot h$ mit $g = 9{,}81$ m/s² ($W$ in J, $h$ in m). Wie groß ist die verrichtete Arbeit?',
     'Höhe in Meter umrechnen.', '[[o.a1A]]')
T.mc('a2', ['A2 2.6', 'A2 2.5'], 'Kugelförmige Kraftsteine haben alle die gleiche Dichte $\\varrho$ ($m = \\varrho \\cdot V$). Mit welcher Formel berechnet man den Radius $r$, und um wie viel Prozent ist der Radius eines Steins mit [[o.m2]] kg größer als der eines Steins mit [[o.m1]] kg?',
     '$V = \\frac{4}{3} r^3 \\pi$; Radien verhalten sich wie die dritten Wurzeln der Massen.', '[[o.a2A]]')
T.mc('b1', 'A3 3.2', 'Die Höhe eines Baumes wird durch $f(t) = [[o.k]] \\cdot t + [[o.d]]$ beschrieben ($t$ in Jahren ab Beginn [[o.y0]], $f(t)$ in m). Was bedeutet die Zahl [[o.dp]], und um wie viel Prozent weicht der Modellwert zu Beginn von [[o.Y]] von der gemessenen Höhe [[o.hm]] m ab?',
     '$f(0)$ ist der Wert zum Zeitpunkt der Pflanzung; Abweichung bezogen auf den gemessenen Wert.', '[[o.b1A]]')
V = []
for (m, h), (m1, m2), (k, d, y0, Y, hm) in grid([(54, 80), (100, 60), (154, 40), (70, 75), (120, 50)], [(100, 154), (54, 100), (54, 154), (80, 120), (60, 90)], [(0.4, 0.5, 1949, 2019, 28.7), (0.35, 0.8, 1950, 2020, 25.1), (0.3, 0.6, 1955, 2015, 18.9), (0.45, 0.4, 1960, 2020, 27.6), (0.38, 1, 1952, 2022, 27.2)]):
    W = m * 9.81 * h / 100
    pr = ((m2 / m1) ** (1 / 3) - 1) * 100
    fm = k * (Y - y0) + d
    dev = abs(fm - hm) / hm * 100
    o = dict(m=m, h=h, m1=m1, m2=m2, k=dm(k), d=dm(d), dp=de(d), y0=y0, Y=Y, hm=de(hm))
    o.update(four('a1', f'rund {et(round(W, 1), 1)} J', [f'rund {et(round(W * 100, 1), 1)} J', f'rund {et(round(m * h / 100, 1), 1)} J', f'rund {et(round(W / 9.81 / 9.81, 1), 1)} J', f'rund {et(round(m * 9.81 / (h / 100), 1), 1)} J']))
    o.update(four('a2', f'$r = \\sqrt[3]{{\\frac{{3 m}}{{4 \\pi \\varrho}}}}$; um rund {de(round(pr, 1))} %', [f'$r = \\sqrt[3]{{\\frac{{3 m}}{{4 \\pi \\varrho}}}}$; um rund {de(round((m2 / m1 - 1) * 100, 1))} %',
                                                                                                         f'$r = \\sqrt[3]{{\\frac{{4 m}}{{3 \\pi \\varrho}}}}$; um rund {de(round(pr, 1))} %', f'$r = \\sqrt{{\\frac{{3 m}}{{4 \\pi \\varrho}}}}$; um rund {de(round(((m2 / m1) ** 0.5 - 1) * 100, 1))} %',
                                                                                                         f'$r = \\sqrt[3]{{\\frac{{3 m \\varrho}}{{4 \\pi}}}}$; um rund {de(round(pr, 1))} %']))
    o.update(four('b1', f'Der Baum war bei der Pflanzung {de(d)} m hoch; Abweichung rund {de(round(dev, 2))} %.', [f'Der Baum wächst pro Jahr um {de(d)} m; Abweichung rund {de(round(dev, 2))} %.', f'Der Baum war bei der Pflanzung {de(d)} m hoch; Abweichung rund {de(round(abs(fm - hm) / fm * 100 + 0.01, 2))} %.' if abs(fm - hm) / fm * 100 != dev else f'Der Baum war bei der Pflanzung {de(d)} m hoch; Abweichung rund {de(round(dev * 10, 2))} %.',
                                                                                                         f'Der Baum war bei der Pflanzung {de(d)} m hoch; Abweichung rund {de(round(abs(fm - hm), 2))} %.', f'Der Baum ist nach {de(d)} Jahren {de(k)} m hoch; Abweichung rund {de(round(dev, 2))} %.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Gartenzäune (2026-PT2)
T = Alt('bhs-2026-PT2-A-gartenzäune', 'gartenzaeune-scheitelpunkt-gleichungssystem-flaechenformel', 'Gartenzäune: Gleichungssystem aus Scheitelpunkt und Fläche zwischen Graphen',
        ['teil a', 'quadratische-funktion', 'gleichungssystem', 'integral'], grade=12, diff=2)
T.context = 'Gartenzäune werden mithilfe von Funktionsgraphen modelliert ($x$, $f(x)$ in m).'
T.mc('a1', ['A2 2.7', 'A4 4.4'], 'Die Spitzen der Zaunlatten liegen auf dem Graphen von $f(x) = a \\cdot x^2 + b \\cdot x + c$. Der Graph hat den Scheitelpunkt $S = ([[o.sx]] \\mid [[o.sy]])$ und verläuft durch $P = ([[o.px]] \\mid [[o.py]])$. Welches Gleichungssystem liefert $a$, $b$ und $c$?',
     'Scheitelpunkt: $f(x_S) = y_S$ und $f\'(x_S) = 0$; dazu $f(x_P) = y_P$.', '[[o.a1A]]')
T.mc('b1', 'A4 4.8', 'Die Begrenzungslinien eines Zauns sind die Graphen von $g$ und $h$ mit $g(x) = h(x) + [[o.c]]$. Die Fläche zwischen den Graphen im Intervall $[0; [[o.L]]]$ hat den Inhalt $A$. Welche Formel ist NICHT zutreffend?',
     'Wegen $g(x) - h(x) = [[o.c]]$ ist die Fläche ein „verschobener“ Streifen der Höhe [[o.cp]].', '[[o.b1A]]')
V = []
for (sx, sy, px, py), (c, L) in grid([(1, 1.2, 1.9, 1.04), (1.5, 1.4, 2.6, 1.1), (0.8, 1.1, 1.6, 0.95), (1.2, 1.5, 0.4, 1.3), (2, 1.3, 3.1, 1.12)], [(0.6, 2), (0.8, 2.4), (1.1, 3), (0.5, 1.8), (0.9, 2.5)]):
    S_, P_ = (dm(sx), dm(sy)), (dm(px), dm(py))
    sys_ok = f'I: ${S_[1]} = a \\cdot {S_[0]}^2 + b \\cdot {S_[0]} + c$; II: $0 = 2 a \\cdot {S_[0]} + b$; III: ${P_[1]} = a \\cdot {P_[0]}^2 + b \\cdot {P_[0]} + c$'
    w1 = f'I: ${S_[1]} = a \\cdot {S_[0]}^2 + b \\cdot {S_[0]} + c$; II: $0 = a \\cdot {S_[0]}^2 + b \\cdot {S_[0]} + c$; III: ${P_[1]} = a \\cdot {P_[0]}^2 + b \\cdot {P_[0]} + c$'
    w2 = f'I: ${S_[1]} = a \\cdot {S_[0]}^2 + b \\cdot {S_[0]} + c$; II: $0 = 2 a \\cdot {S_[0]} + b$; III: ${P_[0]} = a \\cdot {P_[1]}^2 + b \\cdot {P_[1]} + c$'
    w3 = f'I: ${S_[1]} = a \\cdot {S_[0]}^2 + b \\cdot {S_[0]} + c$; II: $0 = 2 a + b$; III: ${P_[1]} = a \\cdot {P_[0]}^2 + b \\cdot {P_[0]} + c$'
    w4 = f'I: ${S_[0]} = a \\cdot {S_[1]}^2 + b \\cdot {S_[1]} + c$; II: $0 = 2 a \\cdot {S_[0]} + b$; III: ${P_[1]} = a \\cdot {P_[0]}^2 + b \\cdot {P_[0]} + c$'
    o = dict(sx=dm(sx), sy=dm(sy), px=dm(px), py=dm(py), c=dm(c), cp=de(c), L=dm(L))
    o.update(four('a1', sys_ok, [w1, w2, w3, w4]))
    cc, LL = dm(c), dm(L)
    o.update(four('b1', f'$A = \\int_0^{{{LL}}} (g(x) - h(x) + {cc})\\,\\mathrm{{d}}x$', [f'$A = \\int_0^{{{LL}}} (g(x) - h(x))\\,\\mathrm{{d}}x$', f'$A = \\int_0^{{{LL}}} g(x)\\,\\mathrm{{d}}x - \\int_0^{{{LL}}} h(x)\\,\\mathrm{{d}}x$',
                                                                                     f'$A = \\int_0^{{{LL}}} {cc}\\,\\mathrm{{d}}x$', f'$A = \\int_0^{{{LL}}} ((h(x) + {cc}) - h(x))\\,\\mathrm{{d}}x$', f'$A = {cc} \\cdot {LL}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- ChatGPT (2026-PT2)
T = Alt('bhs-2026-PT2-A-chatgpt', 'chatgpt-gleitkomma-prozent-exponentialfunktion-eigenschaften', 'ChatGPT: Gleitkommadarstellung, prozentuelle Zunahme und Eigenschaften von Exponentialfunktionen',
        ['teil a', 'zehnerpotenzen', 'prozent', 'exponentialfunktion', 'kruemmung'], grade=11, diff=2)
T.context = 'Die erste öffentliche Version von ChatGPT wurde im November 2022 vorgestellt.'
T.mc('a1', ['A1 1.2', 'A1 1.5'], 'In einem Monat gab es [[o.n1]] [[o.u1]] Aufrufe, im nächsten [[o.n2]] Millionen und im übernächsten [[o.n3]] Millionen. Wie lautet die erste Zahl in Gleitkommadarstellung, und um wie viel Prozent war die Anzahl im dritten Monat größer als im zweiten?',
     '1 Tausend $= 10^3$, 1 Million $= 10^6$; prozentuelle Zunahme bezogen auf den zweiten Monat.', '[[o.a1A]]')
T.mc('b1', ['A3 3.5', 'A4 4.4'], 'Die Anzahl der User eines Dienstes wird durch $C(t) = C_0 \\cdot a^t$ mit $C_0 > 0$ und $a > 1$ beschrieben ($t$ in Tagen). Welche Aussage trifft zu?',
     '$C\'(t) = C_0 \\cdot \\ln(a) \\cdot a^t$ und $C\'\'(t) = C_0 \\cdot \\ln(a)^2 \\cdot a^t$; beide sind positiv.', '[[o.b1A]]')
V = []
props_true = ['$C$ ist positiv gekrümmt.', '$C$ ist streng monoton steigend.', '$C(0) = C_0$', '$C\'(0) > 0$', '$C\'\'(0) > 0$']
props_false = ['$C(0) = 0$', '$C\'(0) = 0$', '$C\'\'(0) = 0$', '$C$ hat eine Polstelle.', '$C$ ist negativ gekrümmt.', '$C$ hat eine Nullstelle.', '$C$ ist streng monoton fallend.']
for (n1, u1, e1), (n2, n3), pt in grid([('152,7', 'Tausend', 3), ('84,3', 'Tausend', 3), ('2,46', 'Millionen', 6), ('613', 'Tausend', 3), ('37,9', 'Millionen', 6)], [(266, 616), (310, 590), (180, 450), (420, 735), (95, 260)], props_true):
    v = float(n1.replace(',', '.'))
    E = math.floor(math.log10(v)) + e1
    man = v / 10 ** math.floor(math.log10(v))
    pc = (n3 - n2) / n2 * 100
    o = dict(n1=n1, u1=u1, n2=n2, n3=n3)
    sc = lambda ee: f'${dm(round(man, 4))} \\cdot 10^{{{ee}}}$'
    o.update(four('a1', f'{sc(E)}; um rund {de(round(pc, 1))} %', [f'{sc(E - 1)}; um rund {de(round(pc, 1))} %', f'{sc(E)}; um rund {de(round((n3 - n2) / n3 * 100, 1))} %', f'{sc(E + 1)}; um rund {de(round(n3 / n2 * 100, 1))} %', f'{sc(E)}; um rund {de(round(n3 / n2 * 100, 1))} %']))
    o.update(four('b1', pt, props_false))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bologna (2026-PT2)
T = Alt('bhs-2026-PT2-A-bologna', 'bologna-tuerme-summenzeichen-mittelwert-spannweite', 'Bologna: Mittelwert mit Summenzeichen und Spannweite der Turmhöhen',
        ['teil a', 'mittelwert', 'summenzeichen', 'spannweite', 'boxplot'], grade=10, diff=1)
T.context = 'Bologna ist eine italienische Stadt, die für ihre vielen mittelalterlichen Türme bekannt ist.'
T.mc('b1', 'A5 5.2', 'Die Höhen der [[o.n]] heute noch stehenden Türme werden mit $h_1, h_2, \\dots, h_{[[o.n]]}$ bezeichnet, ihr arithmetisches Mittel mit $\\bar{h}$. Was gibt der Ausdruck $[[o.expr]]$ an?',
     '$\\bar{h} = \\frac{1}{n} \\sum h_i$, also $n \\cdot \\bar{h} = \\sum h_i$.', '[[o.b1A]]')
T.mc('b2', 'A5 5.2', 'Der höchste der [[o.n]] Türme ist [[o.hmax]] m hoch, die Spannweite der Höhen beträgt [[o.sp]] m. Welcher Wert steht im Boxplot ganz links (Minimum)?',
     'Spannweite = Maximum − Minimum.', '[[o.b2A]]')
V = []
descs = {'sum': 'die Summe der Höhen aller Türme', 'mean': 'das arithmetische Mittel der Höhen aller Türme', 'iqr': 'den Interquartilsabstand der Höhen aller Türme', 'med': 'den Median der Höhen aller Türme', 'n': 'die Anzahl der Türme'}
for n, (hmax, sp), kind in grid([24, 20, 18, 22, 15], [(97.2, 81.2), (97.2, 75.4), (90.5, 70.3), (84, 62.5), (102.3, 88.1)], ['sumA', 'sumB', 'meanA', 'meanB']):
    expr = {'sumA': f'{n} \\cdot \\bar{{h}}', 'sumB': f'\\sum_{{i = 1}}^{{{n}}} h_i', 'meanA': f'\\frac{{1}}{{{n}}} \\cdot \\sum_{{i = 1}}^{{{n}}} h_i', 'meanB': f'\\frac{{h_1 + h_2 + \\dots + h_{{{n}}}}}{{{n}}}'}[kind]
    ok = descs['sum'] if kind.startswith('sum') else descs['mean']
    o = dict(n=n, expr=expr, hmax=de(hmax), sp=de(sp))
    o.update(four('b1', ok, [v for v in descs.values() if v != ok]))
    o.update(four('b2', f'{de(round(hmax - sp, 1))} m', [f'{de(round(hmax + sp, 1))} m', f'{de(sp)} m', f'{de(round(hmax / 2, 2))} m', f'{de(round(sp / 2, 2))} m']))
    V.append(o)
T.write(V)
