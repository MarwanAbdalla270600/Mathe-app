"""Altmatura BHS – Teil B 2023-PT2, Teile ohne SRDP-Gegenstück: Tischlerei HAK/HUM (b, c), Bremsvorgänge HTL (b),
Flugzeuge BAfEP (a, b1, b2, c, d); Smoothies BAfEP im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, gauss, linreg

seed(33474)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'
qp = lambda e: '' if e == 0 else ('q' if e == 1 else f'q^{{{e}}}')


def term(B, e):
    if e == 0:
        return B
    return f'{B} \\cdot {qp(e)}'


# ---------------------------------------------------------------- Tischlerei (HAK, HUM)
T = Alt('bhs-2023-PT2-B-HAK-tischlerei', 'tischlerei-aequivalente-gleichungen-tilgungsplan-restzahlung-monatszins', 'Tischlerei: Zahlungsvergleich, äquivalente Gleichungen, Tilgungsplan mit Restzahlung und äquivalenter Monatszinssatz',
        ['teil b', 'aequivalenzprinzip', 'tilgungsplan', 'restzahlung', 'aequivalenter-zinssatz'], grade=12, diff=2, mins=16, also=['bhs-2023-PT2-B-HUM-tischlerei'])
T.context = 'Eine Tischlerei kauft Maschinen und finanziert sie auf verschiedene Arten.'
T.mc('b1', ['B-HAK 3.2', 'B-HUM 3.1'], 'Eine Schleifmaschine kostet $S$. Es gilt $S = B_1 \\cdot q^{-[[o.m1]]} + B_2 \\cdot q^{-[[o.m2]]}$, alternativ $S = B_1 \\cdot q^{-[[o.m1]]} + B_3 \\cdot q^{-[[o.m3]]}$ ($q > 1$ … monatlicher Aufzinsungsfaktor). Was gilt für $B_3$ im Vergleich zu $B_2$?', 'Wann wird $B_3$ gezahlt, wann $B_2$?', '[[o.b1A]]')
T.mc('b2', ['B-HAK 3.2', 'B-HUM 3.1'], 'Welche Gleichung ist zu $S = B_1 \\cdot q^{-[[o.m1]]} + B_2 \\cdot q^{-[[o.m2]]}$ **nicht** äquivalent?', 'Beide Seiten mit derselben Potenz von $q$ multiplizieren', '[[o.b2A]]')
T.mc('c1', ['B-HAK 3.4', 'B-HUM 3.3'], 'Ein Kredit von € [[o.K]] wird mit nachschüssigen Semesterraten von je € [[o.A]] und einer Restzahlung getilgt; der Semesterzinssatz beträgt [[o.i]] %. Es werden [[o.n]] Semesterraten gezahlt, ein Semester danach folgt die Restzahlung. Wie lautet die Zeile für das Semester 1, und wie hoch ist die Restzahlung?', 'Restzahlung = Restschuld nach Semester [[o.n]] mal $(1 + i)$', '[[o.c1A]]')
T.mc('c3', ['B-HAK 3.1', 'B-HUM 3.1'], 'Für eine alternative Rückzahlung wird $\\sqrt[6]{[[o.q]]} - 1 \\approx [[o.r]]$ berechnet. Was bedeutet das Ergebnis?', 'Ein Semester hat 6 Monate.', '[[o.c3A]]')
V = []
for (m1, m2, m3), (K, i, A) in grid([(5, 7, 3), (4, 9, 2), (6, 10, 4), (3, 8, 5), (2, 6, 1)], [(45000, 0.8, 3500), (40000, 1, 3200), (50000, 0.9, 4000), (36000, 1.2, 3000), (30000, 0.75, 2500)]):
    o = dict(m1=m1, m2=m2, m3=m3, K=et(K, 0), A=et(A, 0), i=de(i))
    o.update(four('b1', f'$B_3 < B_2$, weil $B_3$ früher gezahlt wird und daher weniger abgezinst werden muss ($B_3 = B_2 \\cdot q^{{-{m2 - m3}}}$).',
                  [f'$B_3 > B_2$, weil $B_3$ früher gezahlt wird ($B_3 = B_2 \\cdot q^{{{m2 - m3}}}$).', '$B_3 = B_2$, weil beide Gleichungen denselben Betrag $S$ ergeben.', f'$B_3 < B_2$, weil $B_3$ später gezahlt wird ($B_3 = B_2 \\cdot q^{{-{m2 - m3}}}$).', 'Das hängt vom Betrag $B_1$ ab.']))
    ok_ = []
    for e in (m2, m1, m2 + 1, m1 + 2):
        ok_.append(f'$S \\cdot {qp(e)} = {term("B_1", e - m1)} + {term("B_2", e - m2)}$')
    # Formulierung „nicht äquivalent“: richtige Antwort ist die falsche Umformung
    bad2 = f'$S \\cdot q^{{{m2}}} = B_1 \\cdot q^{{{m2 + m1}}} + B_2$'
    o.update(four('b2', bad2, ok_))
    q = 1 + i / 100
    Z1 = K * i / 100
    T1 = A - Z1
    K1 = K - T1
    n = 0
    k = K
    while k * q - A > A * 0.6:
        k = k * q - A
        n += 1
    rest = k * q
    row = lambda z, t, kk, rr: f'Zinsanteil {eur(z)}, Tilgungsanteil {eur(t)}, Restschuld {eur(kk)}; Restzahlung {eur(rr)}'
    o['n'] = n
    o.update(four('c1', row(Z1, T1, K1, rest), [row(Z1, T1, K1, k), row(Z1, T1, K - A, rest), row(T1, Z1, K - Z1, rest), row(Z1, T1, K1, rest - A)]))
    r = q ** (1 / 6) - 1
    o.update(dict(q=dm(q), r=dm(round(r, 5))))
    o.update(four('c3', f'Der zum Semesterzinssatz von {de(i)} % äquivalente Monatszinssatz beträgt rund {de(round(r * 100, 3))} %.',
                  [f'Der zum Semesterzinssatz äquivalente Jahreszinssatz beträgt rund {de(round(r * 100, 3))} %.', f'Pro Monat sinkt die Restschuld um rund {de(round(r * 100, 3))} %.', f'Der Semesterzinssatz beträgt rund {de(round(r * 100, 3))} %.', f'Der zum Monatszinssatz äquivalente Semesterzinssatz beträgt rund {de(round(r * 100, 3))} %.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Bremsvorgänge (HTL)
T = Alt('bhs-2023-PT2-B-HTL-bremsvorgänge', 'bremsweg-formel-veraenderung-geschwindigkeit-verzoegerung', 'Bremsweg: Wirkung einer Änderung von Anfangsgeschwindigkeit und Bremsverzögerung',
        ['teil b', 'formeln-interpretieren', 'proportionalitaet', 'bremsweg'], grade=10, diff=1, mins=4)
T.context = 'Für den Bremsweg gilt modellhaft $s_B = \\frac{v_0^2}{2 \\cdot a}$ ($s_B$ … Bremsweg in m, $v_0$ … Anfangsgeschwindigkeit in m/s, $a$ … Bremsverzögerung in m/s²).'
T.mc('b1', ['B-HTL 3.2', 'A3 3.1'], 'Welche Auswirkung hat [[o.ch]] (alle anderen Größen bleiben gleich)?', '$s_B$ ist proportional zu $v_0^2$ und indirekt proportional zu $a$.', '[[o.b1A]]')
changes = [('v', 2, 'eine Verdoppelung von $v_0$'), ('v', 3, 'eine Verdreifachung von $v_0$'), ('v', 0.5, 'eine Halbierung von $v_0$'), ('a', 0.5, 'eine Halbierung von $a$'), ('a', 2, 'eine Verdoppelung von $a$'),
           ('a', 3, 'eine Verdreifachung von $a$'), ('v', 1.1, 'eine Erhöhung von $v_0$ um 10 %'), ('a', 1.25, 'eine Erhöhung von $a$ um 25 %'), ('v', 0.8, 'eine Verringerung von $v_0$ um 20 %'), ('v', 1.5, 'eine Erhöhung von $v_0$ um 50 %'), ('a', 0.8, 'eine Verringerung von $a$ um 20 %'),
           ('v', 4, 'eine Vervierfachung von $v_0$'), ('a', 4, 'eine Vervierfachung von $a$'), ('v', 1.2, 'eine Erhöhung von $v_0$ um 20 %'), ('a', 1.5, 'eine Erhöhung von $a$ um 50 %'),
           ('v', 0.9, 'eine Verringerung von $v_0$ um 10 %'), ('a', 0.6, 'eine Verringerung von $a$ um 40 %'), ('v', 2.5, 'eine Erhöhung von $v_0$ auf das 2,5-Fache'), ('a', 0.25, 'eine Verringerung von $a$ auf ein Viertel')]
V = []
for (var, f, txt), rep in grid(changes, [0, 1, 2]):
    fac = f * f if var == 'v' else 1 / f
    desc = lambda x: f'$s_B$ wird mit dem Faktor ${dm(round(x, 4))}$ multipliziert.'
    o = dict(ch=txt)
    o.update(four('b1', desc(fac), [desc(f), desc(1 / fac), desc(f * f if var == 'a' else 1 / f), desc(2 * f if f != 2 else 3)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Flugzeuge (BAfEP)
T = Alt('bhs-2023-PT2-B-BAFEP-flugzeuge', 'flugzeuge-steigflug-formeln-kurs-vektoren-landeanflug-polynom-temperatur', 'Flugzeuge: Formeln im Steigflug, Kurse als Vektoren, Landeanflug als Polynom 3. Grades und Temperaturregression',
        ['teil b', 'trigonometrie', 'vektoren', 'polynomfunktion', 'umkehraufgabe', 'regression'], grade=11, diff=2, mins=18)
T.context = 'Es werden verschiedene Flugsituationen modelliert.'
T.mc('a1', ['B-BAFEP 2.2'], 'Barbara steht im Punkt $B$ und sieht ein Flugzeug im Steigflug im Punkt $F_1$. Im rechtwinkeligen Dreieck aus $B$, $F_1$ und dem Fußpunkt von $F_1$ ist $h_1$ die Flughöhe, $a$ der waagrechte Abstand, $b$ die Sichtlinie und $\\alpha$ der Höhenwinkel bei $B$. Welche Beziehung gilt **nicht**?', 'Gegenkathete, Ankathete und Hypotenuse zum Winkel $\\alpha$ zuordnen', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 2.1'], 'Ein Flugzeug fliegt in [[o.t]] min von $A$ nach $B$; $\\overrightarrow{AB} = [[o.AB]]$ (in km). Ein zweites fliegt von $A$ nach $C$ mit $\\overrightarrow{AC} = [[o.AC]]$. Wie groß ist die Geschwindigkeit des ersten Flugzeugs, und welchen Winkel schließen $\\overrightarrow{AB}$ und $\\overrightarrow{AC}$ ein?', '$v = \\frac{|\\overrightarrow{AB}|}{t}$; Winkel mit dem Skalarprodukt', '[[o.b1A]]')
T.mc('c2', ['B-BAFEP 4.1'], 'Die Höhe eines Flugzeugs im Landeanflug ist $h(x) = a x^3 + b x^2 + c x + d$ ($x$ in km, $h(x)$ in m). Der Graph hat den Wendepunkt $W = ([[o.xw]] \\mid [[o.hw]])$ und den Tiefpunkt $T = ([[o.xt]] \\mid 0)$. Welche Koeffizienten hat $h$?', '$h([[o.xw]]) = [[o.hw]]$, $h\'\'([[o.xw]]) = 0$, $h([[o.xt]]) = 0$, $h\'([[o.xt]]) = 0$', '[[o.c2A]]')
T.mc('d1', ['B-BAFEP 5.1'], 'Außentemperatur in verschiedenen Höhen (Höhe in m | Temperatur in °C): [[o.tab]]. Welche lineare Regressionsfunktion $T(h)$ ergibt sich?', 'Lineare Regression mit Technologie', '[[o.d1A]]')
a1ok = '$a = \\frac{h_1}{\\cos(\\alpha)}$'
a1w = ['$b = \\frac{h_1}{\\sin(\\alpha)}$', '$a = \\frac{h_1}{\\tan(\\alpha)}$', '$h_1 = b \\cdot \\sin(\\alpha)$', '$a = b \\cdot \\cos(\\alpha)$', '$b^2 = a^2 + h_1^2$']
hs = [2925, 2301, 2000, 1665, 1370, 1108, 700, 200]
ts = [-5, -4, -2, 1, 3, 5, 8, 8]
V = []
for (ab, ac, t), (xw, hw) in grid([((90, 70), (70, 40), 12), ((80, 60), (90, 30), 10), ((60, 80), (30, 90), 9), ((100, 50), (80, 70), 15), ((70, 70), (90, 40), 12)], [(12, 1000), (10, 900), (15, 1200), (8, 600), (14, 1100)]):
    xt = 2 * xw
    a_, b_, c_, d_ = gauss([[xw ** 3, xw ** 2, xw, 1], [6 * xw, 2, 0, 0], [xt ** 3, xt ** 2, xt, 1], [3 * xt ** 2, 2 * xt, 1, 0]], [hw, 0, 0, 0])
    L = math.hypot(*ab)
    v = L / (t / 60)
    ang = math.degrees(math.acos((ab[0] * ac[0] + ab[1] * ac[1]) / (L * math.hypot(*ac))))
    dT = R.choice([0, 1, -1])
    tt = [x + (dT if i % 3 == 0 else 0) for i, x in enumerate(ts)]
    k, d = linreg(hs, tt)
    o = dict(t=t, AB=f'\\begin{{pmatrix}} {ab[0]} \\\\ {ab[1]} \\end{{pmatrix}}', AC=f'\\begin{{pmatrix}} {ac[0]} \\\\ {ac[1]} \\end{{pmatrix}}', xw=xw, hw=et(hw, 0), xt=xt,
             tab='; '.join(f'$({h} \\mid {x})$' for h, x in zip(hs, tt)))
    o.update(four('a1', a1ok, a1w))
    r = lambda vv, aa: f'rund ${dm(round(vv))}$ km/h; Winkel rund ${dm(round(aa, 1))}°$'
    o.update(four('b1', r(v, ang), [r(L / (t / 100), ang), r(L * t / 60 * 10, ang), r(v, 90 - ang), r(v, math.degrees(math.atan2(ab[1], ab[0])) + math.degrees(math.atan2(ac[1], ac[0])))]))
    cf = lambda A_, B_, C_, D_: f'$a \\approx {dm(round(A_, 4))}$, $b \\approx {dm(round(B_, 3))}$, $c = {dm(round(C_, 2)) if abs(C_) > 1e-9 else "0"}$, $d = {dm(round(D_, 1))}$'
    o.update(four('c2', cf(a_, b_, c_, d_), [cf(-a_, -b_, c_, d_), cf(a_, b_, c_, hw), cf(a_ * 2, b_, 0, d_), cf(a_, -b_ / 2, c_, d_ / 2)]))
    lf = lambda kk, dd: f'$T(h) \\approx {dm(round(kk, 4))} \\cdot h + {dm(round(dd, 2))}$'
    o.update(four('d1', lf(k, d), [lf(-k, d), lf(k * 10, d), lf(k, d - 3), lf(1 / k / 1000, d)]))
    V.append(o)
T.write(V)
skip('bhs-2023-PT2-B-BAFEP-smoothies', 'im-srdp-pool', 'a und b im SRDP-Pool; c nur Interpretation und Zeichnung')
