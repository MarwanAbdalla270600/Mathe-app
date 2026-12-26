"""Altmatura BHS – Teil B BAfEP 2015–2017: Segeln, Schwangerschaft (2015-PT2), Brieftauben (2016-PT1), Silvesterlauf (2016-PT3),
Straßenbau (2017-PT1), Buntes Spielzeug (2017-PT2, wortgleich auch HUM). Grafikteile werden durch Koordinaten- bzw. Kennzahlangaben ersetzt."""
import math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, linreg, gauss, r0, r1, r2, r3, r4

seed(29129)
_m = lambda v: v if isinstance(v, str) else dm(v)
vec = lambda x, y: f'\\begin{{pmatrix}} {_m(x)} \\\\ {_m(y)} \\end{{pmatrix}}'
sd = math.radians

# ---------------------------------------------------------------- BAfEP 6 Segeln (2015-PT2)
T = Alt('bhs-2015-PT2-B-BAFEP-segeln', 'segeln-cosinussatz-skalarprodukt-vortriebskraft', 'Segeln: Dreiecksberechnung, Skalarprodukt und Vortriebskraft',
        ['teil b', 'cosinussatz', 'sinussatz', 'skalarprodukt', 'formel'], grade=11, diff=3, mins=20)
T.context = 'Entfernungen werden beim Segeln in nautischen Meilen (NM) angegeben; die Geschwindigkeitseinheit nautische Meilen pro Stunde heißt Knoten.'
T.mc('a1', 'B-BAFEP 2.2', 'Ein Segelboot fährt vom Punkt $P$ zur Boje $A$, von dort zur Boje $B$ und zurück zu $P$. Bekannt sind $\\overline{PA} = [[o.pa]]$ NM, $\\overline{AB} = [[o.ab]]$ NM und der Winkel $\\alpha = \\sphericalangle PAB = [[o.al]]°$. Wie lang ist $\\overline{BP}$, und wie lange dauert die Umrundung bei einer mittleren Geschwindigkeit von [[o.v]] Knoten?',
     'Cosinussatz für die Seite gegenüber von $\\alpha$; Dauer = Gesamtstrecke : Geschwindigkeit.', '$\\overline{BP} \\approx [[o.bp]]$ NM; Dauer $\\approx [[o.h]]$ h')
T.mc('a2', 'B-BAFEP 2.2', 'Statt $\\overline{AB}$ sei der Winkel $\\beta = \\sphericalangle ABP$ bekannt. Mit welcher Formel lässt sich $\\overline{BP}$ berechnen?',
     'Sinussatz: Seiten verhalten sich wie die Sinuswerte der gegenüberliegenden Winkel. $\\overline{BP}$ liegt $\\alpha$ gegenüber, $\\overline{PA}$ liegt $\\beta$ gegenüber.', '[[o.a2A]]')
T.mc('b1', 'B-BAFEP 2.1', 'Ein Segelboot fährt von $R$ entlang $\\vec{c} = [[o.c]]$ zur Boje $C$ und von dort entlang $\\vec{d} = [[o.d]]$ (in NM) zur Boje $D$. Wie groß ist das Skalarprodukt $\\vec{c} \\cdot \\vec{d}$, und was bedeutet es geometrisch?',
     '$\\vec{c} \\cdot \\vec{d} = c_x d_x + c_y d_y$; das Vorzeichen zeigt, ob der Winkel zwischen den Vektoren spitz, recht oder stumpf ist.', '$\\vec{c} \\cdot \\vec{d} = [[o.sp]]$; [[o.geo]]')
T.mc('c1', 'A2 2.6', 'Die Vortriebskraft ist näherungsweise $F_V = \\frac{A \\cdot \\rho \\cdot v_W^2}{4}$ ($F_V$ in N, Segelfläche $A$ in m², Windgeschwindigkeit $v_W$ in m/s, $\\rho = 1{,}225$ kg/m³). Wie groß muss die Segelfläche sein, damit bei $v_W = [[o.vw]]$ m/s eine Vortriebskraft von [[o.F]] N erreicht wird, und wie ändert sich $F_V$, wenn sich die Windgeschwindigkeit [[o.chg]]?',
     'Formel nach $A$ umformen; $v_W$ kommt quadratisch vor.', '$A \\approx [[o.A]]$ m²; $F_V$ wird [[o.fac]].')
GEO = {1: 'der Winkel zwischen den beiden Kursen ist spitz (kleiner als 90°).', 0: 'die beiden Kurse stehen normal aufeinander.', -1: 'der Winkel zwischen den beiden Kursen ist stumpf (größer als 90°).'}
V = []
for (pa, ab, al, v), (c, d), (vw, F, k) in grid([(3.3, 2.7, 63, 6.8), (4.1, 3.2, 58, 7.5), (2.8, 3.5, 71, 6.2), (5.0, 4.4, 49, 8.0), (3.6, 2.9, 82, 5.5), (4.5, 2.6, 66, 7.0)],
                                                 [((2, 1), (-1, -0.5)), ((1.5, 1), (1, -1.5)), ((2, -0.5), (1, 1)), ((1, 1.5), (-2, 0.5)), ((2.5, 0.5), (0.5, 1)), ((1, -1), (2, 2))],
                                                 [(5, 153, 2), (6, 240, 3), (4, 110, 2), (7, 300, 0.5), (8, 420, 3)]):
    bp = math.sqrt(pa ** 2 + ab ** 2 - 2 * pa * ab * math.cos(sd(al)))
    bpw = math.sqrt(pa ** 2 + ab ** 2 + 2 * pa * ab * math.cos(sd(al)))
    h = (pa + ab + bp) / v
    sp = c[0] * d[0] + c[1] * d[1]
    sg = (sp > 1e-9) - (sp < -1e-9)
    A = 4 * F / (1.225 * vw ** 2)
    chg = {2: 'verdoppelt', 3: 'verdreifacht', 0.5: 'halbiert'}[k]
    fac = {2: 'vervierfacht', 3: 'verneunfacht', 0.5: 'geviertelt'}[k]
    wfac = {2: 'verdoppelt', 3: 'verdreifacht', 0.5: 'halbiert'}[k]
    V.append(dict(pa=dm(pa), ab=dm(ab), al=al, v=de(v), bp=r2(bp), h=r2(h), c=vec(*c), d=vec(*d), sp=dm(sp), geo=GEO[sg], vw=vw, F=F, chg=chg, A=r2(A), fac=fac,
                  a1A=f'$\\overline{{BP}} \\approx {r2(bp)}$ NM; Dauer $\\approx {r2(h)}$ h', a1B=f'$\\overline{{BP}} \\approx {r2(bpw)}$ NM; Dauer $\\approx {r2((pa + ab + bpw) / v)}$ h',
                  a1C=f'$\\overline{{BP}} \\approx {r2(bp)}$ NM; Dauer $\\approx {r2(bp / v)}$ h', a1D=f'$\\overline{{BP}} \\approx {r2(bp)}$ NM; Dauer $\\approx {r2((pa + ab + bp) * v)}$ h',
                  a2A='$\\overline{BP} = \\frac{\\overline{PA} \\cdot \\sin(\\alpha)}{\\sin(\\beta)}$', a2B='$\\overline{BP} = \\frac{\\overline{PA} \\cdot \\sin(\\beta)}{\\sin(\\alpha)}$',
                  a2C='$\\overline{BP} = \\overline{PA} \\cdot \\sin(180° - \\alpha - \\beta)$', a2D='$\\overline{BP} = \\frac{\\overline{PA} \\cdot \\cos(\\alpha)}{\\cos(\\beta)}$',
                  b1A=f'$\\vec{{c}} \\cdot \\vec{{d}} = {dm(sp)}$; {GEO[sg]}', b1B=f'$\\vec{{c}} \\cdot \\vec{{d}} = {dm(sp)}$; {GEO[-sg if sg else 1]}',
                  b1C=f'$\\vec{{c}} \\cdot \\vec{{d}} = {dm(c[0] * d[1] + c[1] * d[0])}$; ' + GEO[(c[0] * d[1] + c[1] * d[0] > 0) - (c[0] * d[1] + c[1] * d[0] < 0)] if c[0] * d[1] + c[1] * d[0] != sp else f'$\\vec{{c}} \\cdot \\vec{{d}} = {dm(sp + 1)}$; {GEO[sg]}',
                  b1D=f'$\\vec{{c}} \\cdot \\vec{{d}} = {dm(sp)}$; es gibt die Länge des Weges von $R$ nach $D$ in NM an.',
                  c1A=f'$A \\approx {r2(A)}$ m²; $F_V$ wird {fac}.', c1B=f'$A \\approx {r2(A)}$ m²; $F_V$ wird {wfac}.', c1C=f'$A \\approx {r2(F * 1.225 * vw ** 2 / 4)}$ m²; $F_V$ wird {fac}.',
                  c1D=f'$A \\approx {r2(4 * F / (1.225 * vw))}$ m²; $F_V$ wird {fac}.'))
T.write(V)

# ---------------------------------------------------------------- BAfEP 7 Schwangerschaft (2015-PT2)
T = Alt('bhs-2015-PT2-B-BAFEP-schwangerschaft', 'schwangerschaft-regression-logistisches-wachstum', 'Schwangerschaft: Regressionsgerade und logistisches Massenwachstum',
        ['teil b', 'lineare-regression', 'logistisches-wachstum', 'wendepunkt'], grade=12, diff=3, mins=15)
T.context = 'Nach der Ausbildung der inneren Organe verwendet man für das ungeborene Kind den Begriff Fötus.'
T.mc('a1', 'B-BAFEP 5.1', 'Durchschnittliche Scheitel-Steiß-Länge (SSL) in cm je Schwangerschaftswoche: [[o.tab]]. Wie lautet die Regressionsgerade (SSL in Abhängigkeit von der Woche), und was bedeutet ihre Steigung?',
     'Lineare Regression mit Technologie; die Steigung ist die mittlere Zunahme pro Woche.', '$L(w) \\approx [[o.k]] \\cdot w - [[o.d]]$; die SSL nimmt pro Woche durchschnittlich um rund [[o.kt]] cm zu.')
T.mc('b1', ['A3 3.9', 'A4 4.4'], 'Die Masse des Fötus wird näherungsweise durch $m(t) = \\frac{[[o.M]]}{1 + [[o.c]] \\cdot e^{-[[o.k2]] \\cdot t}}$ mit $15 \\leq t \\leq 40$ beschrieben ($t$ in Wochen, $m(t)$ in g). Wie groß ist die Masse zum Zeitpunkt $t = [[o.t0]]$, und wann ist die Massezunahme am größten?',
     'Einsetzen; die Zunahme ist an der Wendestelle maximal, dort ist $m(t) = \\frac{M}{2}$, also $[[o.c]] \\cdot e^{-[[o.k2]] t} = 1$.', '$m([[o.t0]]) \\approx [[o.mt]]$ g; größte Zunahme bei $t \\approx [[o.tw]]$ Wochen')
SSL = [4.1, 5.4, 7.4, 8.7, 10.1, 11.9, 13.3, 14.1, 14.8, 16.2]
V = []
for (sh, sc), (M, c, k2), t0 in grid([(0, 1), (0.3, 1), (-0.2, 1.05), (0.5, 0.95), (0.1, 1.1)], [(4900, 681, 0.185), (5000, 700, 0.19), (4600, 560, 0.18), (4800, 900, 0.2), (5200, 620, 0.175)], [25, 30, 20, 28]):
    ws = list(range(11, 21))
    ys = [round(y * sc + sh * (i % 2), 1) for i, y in enumerate(SSL)]
    k, d = linreg(ws, ys)
    mt = M / (1 + c * math.exp(-k2 * t0))
    tw = math.log(c) / k2
    if not 15 <= tw <= 40:
        continue
    k_, d_ = linreg(ys, ws)
    V.append(dict(tab='; '.join(f'Woche {w}: {de(y)}' for w, y in zip(ws, ys)), k=r3(k), kt=de(round(k, 3)), d=r2(-d), M=M, c=c, k2=dm(k2), t0=t0, mt=r0(mt), tw=r1(tw),
                  a1A=f'$L(w) \\approx {r3(k)} \\cdot w - {r2(-d)}$; die SSL nimmt pro Woche durchschnittlich um rund {de(round(k, 3))} cm zu.',
                  a1B=f'$L(w) \\approx {r3(k)} \\cdot w - {r2(-d)}$; die SSL beträgt in der ersten Woche rund {de(round(k, 3))} cm.',
                  a1C=f'$L(w) \\approx {r3(k_)} \\cdot w + {r2(d_)}$; die SSL nimmt pro Woche durchschnittlich um rund {de(round(k_, 3))} cm zu.',
                  a1D=f'$L(w) \\approx {r3(k)} \\cdot w - {r2(-d)}$; die SSL nimmt pro Woche durchschnittlich um rund {de(round(-d, 2))} cm zu.',
                  b1A=f'$m({t0}) \\approx {r0(mt)}$ g; größte Zunahme bei $t \\approx {r1(tw)}$ Wochen', b1B=f'$m({t0}) \\approx {r0(mt)}$ g; größte Zunahme bei $t = 40$ Wochen',
                  b1C=f'$m({t0}) \\approx {r0(M / (1 + c * math.exp(k2 * t0)))}$ g; größte Zunahme bei $t \\approx {r1(tw)}$ Wochen', b1D=f'$m({t0}) \\approx {r0(mt)}$ g; größte Zunahme bei $t \\approx {r1(math.log(c / 2) / k2)}$ Wochen'))
T.write(V)

# ---------------------------------------------------------------- BAfEP 9 Brieftauben (2016-PT1)
T = Alt('bhs-2016-PT1-B-BAFEP-brieftauben', 'brieftauben-vektoren-betrag-einheitsvektor', 'Brieftauben: Vektoren, Betrag und Skalarprodukt',
        ['teil b', 'vektoren', 'betrag', 'einheitsvektor', 'skalarprodukt'], grade=10, diff=2, mins=15)
T.context = 'Brieftauben suchen stets den kürzesten Weg nach Hause. Städte mit Taubenzüchterinnen und -züchtern sind in einem Koordinatensystem dargestellt; eine Längeneinheit entspricht 10 km.'
T.mc('a1', 'B-BAFEP 2.1', 'Lage der Städte: [[o.map]]. Eine Taube fliegt auf direktem Weg von [[o.s1]] nach [[o.s2]]. Welcher Vektor beschreibt die Flugstrecke, und wie lang ist sie?',
     'Vektor = Endpunkt − Anfangspunkt; Länge = Betrag des Vektors mal 10 km.', '[[o.a1A]]')
T.mc('b1', 'B-BAFEP 2.1', 'Eine Brieftaube fliegt von [[o.s3]] entlang $\\vec{v} = [[o.v]]$ in ihre Heimatstadt. Welche Stadt ist das, und wie groß ist $|\\vec{v}|$?',
     'Addieren Sie $\\vec{v}$ zu den Koordinaten des Startpunkts; $|\\vec{v}| = \\sqrt{v_x^2 + v_y^2}$.', '[[o.b1A]]')
T.mc('c1', 'B-BAFEP 2.1', 'Eine Taube startet in [[o.s4]] und fliegt [[o.L]] km weit in Richtung des Vektors [[o.r]]. Welcher Vektor (in Längeneinheiten des Koordinatensystems) beschreibt ihren Flug?',
     'Richtungsvektor durch seinen Betrag dividieren (Einheitsvektor) und mit der Länge in Längeneinheiten (km : 10) multiplizieren.', '[[o.c1A]]')
T.mc('d1', 'B-BAFEP 2.1', 'Für zwei Vektoren gilt $[[o.u]] \\cdot \\begin{pmatrix} [[o.p]] \\\\ a \\end{pmatrix} = [[o.s]]$. Wie groß ist $a$?',
     'Skalarprodukt ausrechnen und die lineare Gleichung nach $a$ lösen.', '$a = [[o.a]]$')
MAPS = [{'Braunau': (-8, 1), 'Ried': (-4, 0), 'Schärding': (-3, 5), 'Freistadt': (6, 5), 'Linz': (4, 1), 'Steyr': (5, -3)},
        {'Braunau': (-7, 2), 'Ried': (-3, 1), 'Schärding': (-2, 6), 'Freistadt': (7, 6), 'Linz': (5, 2), 'Steyr': (6, -2)},
        {'Braunau': (-9, 0), 'Ried': (-5, -1), 'Schärding': (-4, 4), 'Freistadt': (5, 4), 'Linz': (3, 0), 'Steyr': (4, -4)}]
V = []
for mp, (s1, s2), (s3, s5), (L, r), (u, p, s) in grid(MAPS, [('Freistadt', 'Steyr'), ('Schärding', 'Linz'), ('Braunau', 'Freistadt'), ('Steyr', 'Ried')], [('Ried', 'Linz'), ('Braunau', 'Ried'), ('Linz', 'Schärding'), ('Steyr', 'Freistadt')],
                                                    [(67.08, (-1, -2)), (50, (3, 4)), (44.72, (2, -1)), (130, (-12, 5))], [((3, -1), 2, 0), ((2, 5), 4, 3), ((-1, 3), 5, 7), ((4, 2), -1, 6)]):
    (x1, y1), (x2, y2) = mp[s1], mp[s2]
    w = (x2 - x1, y2 - y1)
    lw = 10 * math.hypot(*w)
    v = (mp[s5][0] - mp[s3][0], mp[s5][1] - mp[s3][1])
    others = [c for c in mp if c not in (s3, s5)]
    wrongcity = R.choice(others)
    nv = math.hypot(*v)
    nr = math.hypot(*r)
    f = L / 10 / nr
    cv = (r[0] * f, r[1] * f)
    a = (s - u[0] * p) / u[1]
    mapt = ', '.join(f'{k} $({v_[0]} \\mid {v_[1]})$' for k, v_ in mp.items())
    V.append(dict(map=mapt, s1=s1, s2=s2, s3=s3, v=vec(*v), s4='Linz', L=de(L), r=f'${vec(*r)}$', u=vec(*u), p=p, s=s, a=r2(a),
                  a1A=f'$\\vec{{w}} = {vec(*w)}$; Flugstrecke $\\approx {r1(lw)}$ km', a1B=f'$\\vec{{w}} = {vec(-w[0], -w[1])}$; Flugstrecke $\\approx {r1(lw)}$ km',
                  a1C=f'$\\vec{{w}} = {vec(*w)}$; Flugstrecke $\\approx {r1(lw / 10)}$ km', a1D=f'$\\vec{{w}} = {vec(x1 + x2, y1 + y2)}$; Flugstrecke $\\approx {r1(10 * math.hypot(x1 + x2, y1 + y2))}$ km',
                  b1A=f'{s5}; $|\\vec{{v}}| \\approx {r2(nv)}$ LE (also rund {r0(10 * nv)} km)', b1B=f'{wrongcity}; $|\\vec{{v}}| \\approx {r2(nv)}$ LE (also rund {r0(10 * nv)} km)',
                  b1C=f'{s5}; $|\\vec{{v}}| = {abs(v[0]) + abs(v[1])}$ LE (also rund {10 * (abs(v[0]) + abs(v[1]))} km)', b1D=f'{s5}; $|\\vec{{v}}| \\approx {r2(nv ** 2)}$ LE (also rund {r0(10 * nv ** 2)} km)',
                  c1A=f'${vec(r2(cv[0]), r2(cv[1]))}$'.replace('{,}', '{,}'), c1B=f'${vec(r2(r[0] * L / 10), r2(r[1] * L / 10))}$', c1C=f'${vec(r2(r[0] * L / nr), r2(r[1] * L / nr))}$', c1D=f'${vec(r2(r[0] / nr), r2(r[1] / nr))}$',
                  d1A=f'$a = {r2(a)}$', d1B=f'$a = {r2(-a)}$' if a else '$a = 1$', d1C=f'$a = {r2((s + u[0] * p) / u[1])}$' if (s + u[0] * p) / u[1] != a else f'$a = {r2(a + 2)}$', d1D=f'$a = {r2(s - u[0] * p)}$' if s - u[0] * p not in (a, -a) else f'$a = {r2(a + 1)}$'))
T.write(V)

# ---------------------------------------------------------------- BAfEP 8 Silvesterlauf (2016-PT3)
T = Alt('bhs-2016-PT3-B-BAFEP-silvesterlauf', 'silvesterlauf-vektoren-normal-boxplot', 'Silvesterlauf: Streckenvektoren und Boxplot der Laufzeiten',
        ['teil b', 'vektoren', 'skalarprodukt', 'boxplot', 'quartile'], grade=10, diff=2, mins=15)
T.context = 'Die ebene Laufstrecke eines Silvesterlaufs startet bei $A$ und führt in geradlinigen Abschnitten über die Kontrollpunkte $B$, $C$ und $D$ zum Ziel $E$ (Koordinaten in km).'
T.mc('a1', 'B-BAFEP 2.1', 'Es gilt $A = [[o.A]]$, $B = [[o.B]]$, $C = [[o.C]]$, $D = [[o.D]]$ und $E = [[o.E]]$. Warum gilt $\\overrightarrow{CD} \\cdot \\overrightarrow{DE} = 0$, und wie lauten $\\overrightarrow{BC}$ und die Streckenlänge $\\overline{BC}$?',
     'Ein Skalarprodukt ist null, wenn die Vektoren normal aufeinander stehen; $\\overrightarrow{BC} = C - B$.', '[[o.a1A]]')
T.mc('b1', 'A5 5.2', 'Die Laufzeiten aller [[o.n]] Läufer/innen (in Minuten) sind durch einen Boxplot zusammengefasst: Minimum [[o.mi]], unteres Quartil [[o.q1]], Median [[o.me]], oberes Quartil [[o.q3]], Maximum [[o.ma]]. [[o.who]] erreichte den [[o.pl]]. Platz. In welchem kleinsten Intervall liegt [[o.pron]] Laufzeit mit Sicherheit?',
     'Das untere Quartil trennt das schnellste Viertel ab, der Median die schnellere Hälfte. Bestimmen Sie, wie viele Personen in jedem Abschnitt liegen.', '[[o.b1A]]')
P = lambda p: f'({dm(p[0])} \\mid {dm(p[1])})'
V = []
for pts in [((-1, 1), (1, 3), (2, -2), (1, -2), (1, 1)), ((0, 0), (2, 3), (4, -1), (1, -1), (1, 2)), ((-2, 1), (0, 4), (3, 0), (3, -2), (0, -2)), ((1, 2), (3, 4), (4, 0), (2, 0), (2, 3)), ((-1, -1), (1, 2), (3, 1), (3, -2), (-1, -2))]:
    A, B, C, D, E = pts
    cd = (D[0] - C[0], D[1] - C[1]); de_ = (E[0] - D[0], E[1] - D[1])
    if cd[0] * de_[0] + cd[1] * de_[1] != 0:
        continue
    bc = (C[0] - B[0], C[1] - B[1])
    lbc = math.hypot(*bc)
    for (n, mi, q1, me, q3, ma), (who, pron), pl in grid([(130, 40, 58, 66, 80, 128), (120, 35, 50, 61, 74, 115), (200, 42, 55, 68, 83, 131), (160, 38, 52, 64, 79, 122)], [('Elisabeth', 'ihre'), ('Jonas', 'seine'), ('Mira', 'ihre')], [20, 50, 90, 10, 70]):
        if pl <= n / 4:
            ok, wr = (mi, q1), [(q1, me), (mi, me), (q3, ma)]
        elif pl <= n / 2:
            ok, wr = (q1, me), [(mi, q1), (me, q3), (mi, me)]
        elif pl <= 3 * n / 4:
            ok, wr = (me, q3), [(q1, me), (q3, ma), (me, ma)]
        else:
            continue
        iv = lambda t: f'$\\lbrack {t[0]}; {t[1]} \\rbrack$ Minuten'
        V.append(dict(A=P(A), B=P(B), C=P(C), D=P(D), E=P(E), n=n, mi=mi, q1=q1, me=me, q3=q3, ma=ma, who=who, pron=pron, pl=pl,
                      a1A=f'Weil $\\overrightarrow{{CD}}$ und $\\overrightarrow{{DE}}$ normal aufeinander stehen; $\\overrightarrow{{BC}} = {vec(*bc)}$, $\\overline{{BC}} \\approx {r2(lbc)}$ km',
                      a1B=f'Weil $\\overrightarrow{{CD}}$ und $\\overrightarrow{{DE}}$ parallel sind; $\\overrightarrow{{BC}} = {vec(*bc)}$, $\\overline{{BC}} \\approx {r2(lbc)}$ km',
                      a1C=f'Weil $\\overrightarrow{{CD}}$ und $\\overrightarrow{{DE}}$ normal aufeinander stehen; $\\overrightarrow{{BC}} = {vec(-bc[0], -bc[1])}$, $\\overline{{BC}} \\approx {r2(lbc)}$ km',
                      a1D=f'Weil $\\overrightarrow{{CD}}$ und $\\overrightarrow{{DE}}$ normal aufeinander stehen; $\\overrightarrow{{BC}} = {vec(*bc)}$, $\\overline{{BC}} = {abs(bc[0]) + abs(bc[1])}$ km',
                      b1A=iv(ok), b1B=iv(wr[0]), b1C=iv(wr[1]), b1D=iv(wr[2])))
T.write(V)

# ---------------------------------------------------------------- BAfEP 7 Straßenbau (2017-PT1)
T = Alt('bhs-2017-PT1-B-BAFEP-straßenbau', 'strassenbau-polynom-3-grades-vektor-dreieck', 'Straßenbau: Übergangskurve, Vektor und Dreiecksfläche',
        ['teil b', 'polynomfunktion', 'gleichungssystem', 'vektoren', 'trigonometrie'], grade=12, diff=3, mins=20)
T.context = 'Für den Bau neuer Straßen wird ein Bauplan in einem Koordinatensystem (Draufsicht, Angaben in m) erstellt.'
T.mc('a1', 'B-BAFEP 4.1', 'Eine Straße führt entlang der Geraden $f$ mit Steigung [[o.kf]] zum Punkt $A = [[o.A]]$, eine andere entlang $g$ mit Steigung [[o.kg]] zum Punkt $B = [[o.B]]$. Die Verbindung soll durch $h(x) = a x^3 + b x^2 + c x + d$ beschrieben werden, die in $A$ dieselbe Steigung wie $f$ und in $B$ dieselbe Steigung wie $g$ hat. Wie lauten die Koeffizienten?',
     'Vier Bedingungen: $h(x_A) = y_A$, $h(x_B) = y_B$, $h\'(x_A) = k_f$, $h\'(x_B) = k_g$; Gleichungssystem mit Technologie lösen.', '[[o.a1A]]')
T.mc('b1', 'B-BAFEP 2.1', 'Zwischen $C = [[o.C]]$ und $D = [[o.D]]$ soll eine geradlinige Straße errichtet werden. Wie lauten $\\overrightarrow{CD}$ und dessen Betrag?',
     '$\\overrightarrow{CD} = D - C$; Betrag mit dem Satz des Pythagoras.', '[[o.b1A]]')
T.mc('c1', 'B-BAFEP 2.2', 'Im Querschnitt einer Trasse am Berghang ist ein Dreieck mit $b = [[o.b]]$ m, $c = [[o.c]]$ m und dem eingeschlossenen Winkel $\\alpha = [[o.al]]°$ gegeben. Wie groß sind der Flächeninhalt des Dreiecks und die Länge der Seite $a$?',
     'Fläche $= \\frac{1}{2} \\cdot b \\cdot c \\cdot \\sin(\\alpha)$; Seite $a$ mit dem Cosinussatz.', '[[o.c1A]]')
V = []
for (A, B, kf, kg), (C, D), (b, c, al) in grid([((0, 0), (100, 60), 0.5, 0), ((-40, 20), (120, 100), 1, 0.25), ((0, 20), (80, 100), 0, 1.5), ((-20, 0), (140, 80), 0.75, -0.5), ((20, 10), (120, 70), 0.2, 1)],
                                                [((-40, 120), (100, 20)), ((-20, 0), (140, 120)), ((0, 140), (160, 40)), ((20, -20), (120, 100))],
                                                [(15, 11.8, 116.6), (12, 9.5, 104.2), (18, 13, 121), (14, 10.4, 98.5)]):
    xa, ya = A; xb, yb = B
    M = [[xa ** 3, xa ** 2, xa, 1], [xb ** 3, xb ** 2, xb, 1], [3 * xa ** 2, 2 * xa, 1, 0], [3 * xb ** 2, 2 * xb, 1, 0]]
    co = gauss(M, [ya, yb, kf, kg])
    co2 = gauss(M, [ya, yb, kg, kf])
    def fmt(v):
        if abs(v) < 1e-9:
            return '0'
        if abs(v) >= 1e-3:
            return dm(float(f'{v:.4g}'))
        m, e = f'{v:.3e}'.split('e')
        return dm(float(m)) + ' \\cdot 10^{' + str(int(e)) + '}'
    co_s = lambda cs: f'$a \\approx {fmt(cs[0])}$, $b \\approx {fmt(cs[1])}$, $c \\approx {fmt(cs[2])}$, $d \\approx {fmt(cs[3])}$'
    cd = (D[0] - C[0], D[1] - C[1])
    F = 0.5 * b * c * math.sin(sd(al))
    a = math.sqrt(b * b + c * c - 2 * b * c * math.cos(sd(al)))
    V.append(dict(A=P(A), B=P(B), kf=de(kf), kg=de(kg), C=P(C), D=P(D), b=dm(b), c=dm(c), al=dm(al),
                  a1A=co_s(co), a1B=co_s(co2), a1C=co_s([co[0], co[1], co[2], co[3] + 10]), a1D=co_s([-co[0], co[1], co[2], co[3]]),
                  b1A=f'$\\overrightarrow{{CD}} = {vec(*cd)}$; $|\\overrightarrow{{CD}}| \\approx {r2(math.hypot(*cd))}$ m', b1B=f'$\\overrightarrow{{CD}} = {vec(-cd[0], -cd[1])}$; $|\\overrightarrow{{CD}}| \\approx {r2(math.hypot(*cd))}$ m',
                  b1C=f'$\\overrightarrow{{CD}} = {vec(*cd)}$; $|\\overrightarrow{{CD}}| = {abs(cd[0]) + abs(cd[1])}$ m', b1D=f'$\\overrightarrow{{CD}} = {vec(C[0] + D[0], C[1] + D[1])}$; $|\\overrightarrow{{CD}}| \\approx {r2(math.hypot(C[0] + D[0], C[1] + D[1]))}$ m',
                  c1A=f'Fläche $\\approx {r2(F)}$ m²; $a \\approx {r2(a)}$ m', c1B=f'Fläche $\\approx {r2(2 * F)}$ m²; $a \\approx {r2(a)}$ m',
                  c1C=f'Fläche $\\approx {r2(F)}$ m²; $a \\approx {r2(math.sqrt(b * b + c * c))}$ m', c1D=f'Fläche $\\approx {r2(0.5 * b * c * abs(math.cos(sd(al))))}$ m²; $a \\approx {r2(math.sqrt(b * b + c * c + 2 * b * c * math.cos(sd(al))))}$ m'))
T.write(V)

# ---------------------------------------------------------------- BAfEP/HUM 9 Buntes Spielzeug (2017-PT2)
T = Alt('bhs-2017-PT2-B-BAFEP-buntes spielzeug', 'buntes-spielzeug-unabhaengige-ereignisse-median-mittelwert', 'Buntes Spielzeug: unabhängige Ereignisse, Median und Mittelwert',
        ['teil b', 'wahrscheinlichkeit', 'unabhaengigkeit', 'median', 'arithmetisches-mittel'], grade=10, diff=2, mins=15, also=['bhs-2017-PT2-B-HUM-buntes spielzeug'])
T.context = 'Spielzeugteile werden von einer Maschine in den Farben Rot, Gelb und Blau eingefärbt.'
T.mc('a1', ['A5 5.4', 'B-BAFEP 5.2'], 'Die 3 Farbdüsen arbeiten unabhängig voneinander. Rot wird mit [[o.pr]] %, Gelb mit [[o.py]] % und Blau mit [[o.pb]] % Wahrscheinlichkeit so aufgetragen, dass die Teile die Qualitätskontrolle bestehen. Wie groß ist die Wahrscheinlichkeit, dass ein Teil in den Farben [[o.f1]] und [[o.f2]] die Kontrolle besteht, und welches Ereignis $E$ wird durch $P(E) = 1 - ([[o.q1]] \\cdot [[o.q2]])$ beschrieben?',
     'Unabhängige Ereignisse: Wahrscheinlichkeiten multiplizieren. $1 - P$ ist die Gegenwahrscheinlichkeit.', '[[o.a1A]]')
T.mc('b1', ['A5 5.2', 'B-BAFEP 5.2'], 'Gemessene Längen einfärbiger Spielzeugteile. Rot: [[o.rot]]. Gelb: [[o.gelb]]. Blau: [[o.blau]]. Wie groß ist der Median der Längen der gelben Teile, und wie verhalten sich die arithmetischen Mittel der roten und der blauen Teile?',
     'Median: mittlerer Wert der geordneten Liste (bei gerader Anzahl Mittelwert der beiden mittleren). Gewichtetes Mittel: $\\frac{\\sum \\text{Länge} \\cdot \\text{Anzahl}}{\\sum \\text{Anzahl}}$.', '[[o.b1A]]')
FARB = {'Rot': 'r', 'Gelb': 'y', 'Blau': 'b'}
V = []
for (pr, py, pb), (f1, f2, g1, g2), (gelb, rot, blau) in grid(
        [(96.8, 98.3, 97.2), (95.5, 97.9, 98.6), (97.4, 96.1, 99.0), (98.2, 95.7, 96.6)],
        [('Rot', 'Blau', 'Rot', 'Gelb'), ('Gelb', 'Blau', 'Rot', 'Blau'), ('Rot', 'Gelb', 'Gelb', 'Blau')],
        [([(5.5, 25), (10.0, 7), (14.5, 13)], [(4.5, 20), (5.6, 10), (6.0, 20), (6.5, 15), (25.3, 5)], [(7.0, 70)]),
         ([(4.0, 12), (6.5, 9), (9.0, 6)], [(3.0, 10), (5.0, 10), (7.0, 10), (9.0, 10)], [(6.0, 40)]),
         ([(8.0, 15), (9.5, 10), (12.0, 20)], [(2.0, 5), (4.0, 15), (6.0, 15), (8.0, 5)], [(4.5, 10), (5.5, 30)]),
         ([(3.5, 8), (4.5, 12), (6.0, 21)], [(10.0, 6), (12.0, 8), (14.0, 6)], [(11.0, 10), (13.0, 10)])]):
    pv = {'Rot': pr, 'Gelb': py, 'Blau': pb}
    p = pv[f1] * pv[f2] / 10000
    q1, q2 = dm(pv[g1] / 100), dm(pv[g2] / 100)
    Etxt = f'Ein Teil in den Farben {g1} und {g2} besteht die Qualitätskontrolle nicht (mindestens eine der beiden Farben ist fehlerhaft).'
    Ew1 = f'Bei einem Teil in den Farben {g1} und {g2} sind beide Farben fehlerhaft aufgetragen.'
    Ew2 = f'Bei einem Teil in den Farben {g1} und {g2} ist genau eine der beiden Farben fehlerhaft aufgetragen.'
    lst = sorted(x for l, n in gelb for x in [l] * n)
    N = len(lst)
    med = lst[N // 2] if N % 2 else (lst[N // 2 - 1] + lst[N // 2]) / 2
    mean = lambda t: sum(l * n for l, n in t) / sum(n for _, n in t)
    mr, mb = mean(rot), mean(blau)
    rel = 'gleich groß' if abs(mr - mb) < 1e-9 else ('beim Rot größer' if mr > mb else 'beim Blau größer')
    unw = statistics.mean(l for l, _ in gelb)
    mittel = f'die arithmetischen Mittel der roten ({de(round(mr, 2))} cm) und der blauen Teile ({de(round(mb, 2))} cm) sind ' + ('gleich groß' if abs(mr - mb) < 1e-9 else 'verschieden')
    wmittel = f'die arithmetischen Mittel der roten ({de(round(statistics.mean(l for l, _ in rot), 2))} cm) und der blauen Teile ({de(round(statistics.mean(l for l, _ in blau), 2))} cm) sind ' + ('gleich groß' if abs(statistics.mean(l for l, _ in rot) - statistics.mean(l for l, _ in blau)) < 1e-9 else 'verschieden')
    if wmittel == mittel:
        wmittel = mittel.replace('sind', 'unterscheiden sich um 1 cm und sind')
    fl = lambda t: ', '.join(f'{de(l)} cm ({n} Stück)' for l, n in t)
    med_w = statistics.median(l for l, _ in gelb)
    if abs(med_w - med) < 1e-9:
        med_w = unw if abs(unw - med) > 1e-9 else med + 1
    V.append(dict(pr=de(pr), py=de(py), pb=de(pb), f1=f1, f2=f2, q1=q1, q2=q2, rot=fl(rot), gelb=fl(gelb), blau=fl(blau),
                  a1A=f'$P \\approx {r4(p)}$; $E$: {Etxt}', a1B=f'$P \\approx {r4(p)}$; $E$: {Ew1}', a1C=f'$P \\approx {r4((pv[f1] + pv[f2]) / 200)}$; $E$: {Etxt}', a1D=f'$P \\approx {r4(1 - p)}$; $E$: {Ew2}',
                  b1A=f'Median {de(med)} cm; {mittel}', b1B=f'Median {de(round(med_w, 2))} cm; {mittel}', b1C=f'Median {de(med)} cm; {wmittel}', b1D=f'Median {de(round(mean(gelb), 2))} cm; {mittel}' if abs(mean(gelb) - med) > 1e-9 else f'Median {de(med + 0.5)} cm; {mittel}'))
T.write(V)
