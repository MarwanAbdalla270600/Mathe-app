"""Altmatura BHS – Teil B 2024-PT2, Teile ohne SRDP-Gegenstück: Schulklassen HTL (b), Keilriemen HTL (a),
Fotoausarbeitung BAfEP (b2, b4), Schilf HAK/HUM (b), Im Holzlabor HTL (a, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, zq

seed(33482)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


vec = lambda a, b: f'\\begin{{pmatrix}} {dm(a)} \\\\ {dm(b)} \\end{{pmatrix}}'

# ---------------------------------------------------------------- Schulklassen (HTL)
T = Alt('bhs-2024-PT2-B-HTL-schulklassen', 'schulklassen-koerpergroesse-konfidenzintervall-stichprobenumfang', 'Schulklassen: Konfidenzintervall für die Körpergröße und Einfluss des Stichprobenumfangs',
        ['teil b', 'konfidenzintervall', 'normalverteilung', 'stichprobe'], grade=12, diff=2, mins=8)
T.context = 'Die Körpergröße von Maturantinnen und Maturanten ist annähernd normalverteilt mit der Standardabweichung $\\sigma = [[o.s]]$ cm. Eine Stichprobe vom Umfang $n = [[o.n]]$ ergab folgende Messwerte (in cm): [[o.data]].'
T.mc('b1', ['B-HTL 5.3'], 'Wie lautet das zweiseitige [[o.g]]-%-Konfidenzintervall für den Erwartungswert $\\mu$?', '$\\bar{x} \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$ mit bekanntem $\\sigma$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 5.3'], 'Würde man die Körpergrößen von [[o.f]] so vielen Personen erheben, wie breit wäre dann das zugehörige Konfidenzintervall (gleiches Niveau)?', 'Breite ist proportional zu $\\frac{1}{\\sqrt{n}}$', '[[o.b2A]]')
facs = {4: ('4-mal', 'halb'), 9: ('9-mal', 'ein Drittel'), 16: ('16-mal', 'ein Viertel'), 25: ('25-mal', 'ein Fünftel')}
V = []
for s, n, g, f in grid([10, 8, 9, 7], [7, 8, 6, 9], [95, 99, 90], [4, 9, 16, 25]):
    data = [R.randint(160, 192) for _ in range(n)]
    xb = sum(data) / n
    z = zq(0.5 + g / 200)
    h = z * s / math.sqrt(n)
    o = dict(s=s, n=n, g=g, data=', '.join(map(str, data)), f=facs[f][0])
    ki = lambda c, hh: f'$[{dm(round(c - hh, 1))};\\ {dm(round(c + hh, 1))}]$'
    o.update(four('b1', ki(xb, h), [ki(xb, z * s / math.sqrt(n - 1)), ki(xb, z * s), ki(xb, h / 2), ki(xb, zq(g / 100) * s / math.sqrt(n)), ki(xb, z * s / n)]))
    others = [v[1] for k, v in facs.items() if k != f]
    o.update(four('b2', f'{facs[f][1]} so breit', [f'{x} so breit' for x in others] + ['gleich breit', 'doppelt so breit', f'{f}-mal so breit']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Keilriemen (HTL)
T = Alt('bhs-2024-PT2-B-HTL-keilriemen eines motors', 'keilriemen-normalgerade-schnittpunkt-winkel-einheitsvektor', 'Keilriemen eines Motors: Normalgerade, Schnittpunkt, Winkel und Einheitsvektor',
        ['teil b', 'vektoren', 'geraden', 'parameterform', 'schnittpunkt', 'winkel'], grade=11, diff=2, mins=12)
T.context = 'Ein Keilriemen läuft über mehrere Rollen (Koordinaten in mm). Ein Teil des Riemens liegt auf der Geraden $b$, die durch den Punkt $P = ([[o.P]])$ verläuft und normal auf die Strecke $AP$ mit $A = ([[o.A]])$ steht. Ein anderer Teil liegt auf der Geraden $a\\colon X = [[o.R]] + t \\cdot [[o.d]]$.'
T.mc('a1', ['B-HTL 2.3'], 'Welche Gleichung beschreibt die Gerade $b$?', 'Richtungsvektor normal auf $\\overrightarrow{AP}$: Koordinaten tauschen, ein Vorzeichen ändern', '[[o.a1A]]')
T.mc('a2', ['B-HTL 2.3'], 'Welche Koordinaten hat der Schnittpunkt $S$ der Geraden $a$ und $b$?', 'Gleichungssystem in $s$ und $t$ lösen', '[[o.a2A]]')
T.mc('a3', ['B-HTL 2.3'], 'Wie groß ist der spitze Winkel $\\alpha$ zwischen $a$ und $b$?', '$\\cos\\alpha = \\frac{|\\vec d_a \\cdot \\vec d_b|}{|\\vec d_a| \\cdot |\\vec d_b|}$', '[[o.a3A]]')
T.mc('a4', ['B-HTL 2.3'], 'Der Vektor $\\vec v = [[o.v]]$ zeigt entlang eines Riemenstücks. Wie lautet der zugehörige Einheitsvektor $\\vec v_0$?', '$\\vec v_0 = \\frac{\\vec v}{|\\vec v|}$', '[[o.a4A]]')
V = []
for (A, P), (Rp, d), v in grid([((427, 273), (472.2, 279.4)), ((410, 260), (450, 270)), ((380, 300), (420, 315)), ((440, 250), (476, 262)), ((400, 280), (444, 286))],
                                [((295, 520), (40, -45)), ((250, 480), (50, -30)), ((300, 560), (35, -60)), ((270, 500), (60, -40)), ((320, 540), (25, -50))],
                                [(-3, 4), (5, 12), (-8, -6), (7, -24), (2, 5)]):
    ux, uy = P[0] - A[0], P[1] - A[1]
    nb = (-uy, ux)
    # P + s nb = R + t d  ->  s nb - t d = R - P
    det = nb[0] * (-d[1]) - (-d[0]) * nb[1]
    if abs(det) < 1e-9:
        continue
    rx, ry = Rp[0] - P[0], Rp[1] - P[1]
    s_ = (rx * (-d[1]) - (-d[0]) * ry) / det
    S = (P[0] + s_ * nb[0], P[1] + s_ * nb[1])
    if not (0 < S[0] < 1000 and 0 < S[1] < 1000):
        continue
    cosv = abs(nb[0] * d[0] + nb[1] * d[1]) / (math.hypot(*nb) * math.hypot(*d))
    al = math.degrees(math.acos(cosv))
    o = dict(P=f'{dm(P[0])} \\mid {dm(P[1])}', A=f'{A[0]} \\mid {A[1]}', R=vec(*Rp), d=vec(*d), v=vec(*v))
    gb = lambda q, w: f'$b\\colon X = {vec(*q)} + s \\cdot {vec(*w)}$'
    nr = lambda x: round(x, 1)
    o.update(four('a1', gb(P, nb), [gb(P, (ux, uy)), gb(A, nb), gb(P, (uy, ux)), gb(A, (ux, uy))]))
    pt = lambda q: f'$S \\approx ({dm(nr(q[0]))} \\mid {dm(nr(q[1]))})$'
    s2 = (rx * (-d[1]) - (-d[0]) * ry) / (ux * (-d[1]) - (-d[0]) * uy) if abs(ux * (-d[1]) - (-d[0]) * uy) > 1e-9 else 2
    o.update(four('a2', pt(S), [pt((P[0] + s2 * ux, P[1] + s2 * uy)), pt((S[1], S[0])), pt((Rp[0] + s_ * d[0], Rp[1] + s_ * d[1])), pt((S[0] + d[0], S[1] + d[1]))]))
    ang = lambda x: f'$\\alpha \\approx {dm(round(x, 1))}°$'
    o.update(four('a3', ang(al), [ang(180 - al), ang(90 - al), ang(math.degrees(math.atan2(d[1], d[0])) % 180), ang(al / 2)]))
    L = math.hypot(*v)
    u0 = lambda a, b: f'$\\vec v_0 = {vec(round(a, 3), round(b, 3))}$'
    o.update(four('a4', u0(v[0] / L, v[1] / L), [u0(v[0] / (abs(v[0]) + abs(v[1])), v[1] / (abs(v[0]) + abs(v[1]))), u0(v[1] / L, v[0] / L), u0(v[0] / L**2, v[1] / L**2), u0(-v[0] / L, -v[1] / L)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Fotoausarbeitung (BAfEP)
T = Alt('bhs-2024-PT2-B-BAFEP-fotoausarbeitung', 'fotoausarbeitung-wandbilder-explizites-bildungsgesetz-flaecheninhalt', 'Fotoausarbeitung: Explizites Bildungsgesetz der Breiten und Flächeninhalte der Wandbilder',
        ['teil b', 'folgen', 'arithmetische folge', 'bildungsgesetz'], grade=10, diff=1, mins=6)
T.context = 'Wandbilder werden in 5 Größen angeboten. Die Breiten $b_n$ (in cm) bilden eine arithmetische Folge mit $b_{[[o.i]]} = [[o.bi]]$ und $b_{[[o.j]]} = [[o.bj]]$. Für die Längen gilt $\\ell_n = [[o.k]] \\cdot b_n$.'
T.mc('b2', ['B-BAFEP 3.2'], 'Welches explizite Bildungsgesetz hat die Folge $(b_n)$?', 'Differenz $d$ aus zwei Gliedern, dann $b_1$', '[[o.b2A]]')
T.mc('b4', ['B-BAFEP 3.2'], 'Die Flächeninhalte der Wandbilder bilden die Folge $(A_n)$. Welche Formel trifft zu?', '$A_n = b_n \\cdot \\ell_n$', '[[o.b4A]]')
V = []
for (i, j), (b1, dd), (k, kt) in grid([(2, 5), (1, 4), (2, 4), (3, 5), (1, 5)], [(42, 8), (30, 10), (40, 5), (20, 6), (24, 12), (36, 9)], [(1.5, '\\frac{3}{2}'), (1.25, '\\frac{5}{4}'), (2, '2')]):
    bi, bj = b1 + (i - 1) * dd, b1 + (j - 1) * dd
    o = dict(i=i, j=j, bi=bi, bj=bj, k=kt)
    ex = lambda a, c: f'$b_n = {a} + {c} \\cdot (n - 1)$'
    o.update(four('b2', ex(b1, dd), [ex(bi, dd), f'$b_n = {b1} + {dd} \\cdot n$', ex(b1 - dd, dd), f'$b_n = {b1} \\cdot {dd}^{{n-1}}$']))
    inv = {'\\frac{3}{2}': '\\frac{2}{3}', '\\frac{5}{4}': '\\frac{4}{5}', '2': '\\frac{1}{2}'}[kt]
    o.update(four('b4', f'$A_n = {kt} \\cdot b_n^2$', [f'$A_n = {inv} \\cdot b_n^2$', f'$A_n = {kt} \\cdot b_n$', f'$A_n = {kt} \\cdot b_n \\cdot \\ell_n$', f'$A_n = {kt} \\cdot \\ell_n^2$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Schilf (HAK, HUM)
T = Alt('bhs-2024-PT2-B-HAK-schilf', 'schilf-halmdurchmesser-quartil-symmetrie-standardabweichung', 'Schilf: Halmdurchmesser – Symmetrie der Normalverteilung und Standardabweichung aus einem Quartil',
        ['teil b', 'normalverteilung', 'standardabweichung', 'quantil'], grade=12, diff=2, mins=7, also=['bhs-2024-PT2-B-HUM-schilf'])
T.context = 'An einem Standort ist der Durchmesser der Schilfhalme annähernd normalverteilt mit dem Erwartungswert $\\mu = [[o.mu]]$ mm. [[o.frac]] dieser Halme hat einen Durchmesser von mehr als [[o.a]] mm.'
T.mc('b1', ['B-HAK 5.1', 'B-HUM 5.1'], 'Welche Aussage über Halme mit einem Durchmesser von weniger als [[o.lo]] mm trifft zu?', 'Die Glockenkurve ist symmetrisch zu $\\mu$', '[[o.b1A]]')
T.mc('b2', ['B-HAK 5.1', 'B-HUM 5.1'], 'Wie groß ist die zugehörige Standardabweichung $\\sigma$?', '$P(X > a) = p \\Rightarrow \\frac{a - \\mu}{\\sigma} = z_{1-p}$', '[[o.b2A]]')
fr = {0.25: ('Ein Viertel', 'ein Viertel'), 0.1: ('Ein Zehntel', 'ein Zehntel'), 0.2: ('Ein Fünftel', 'ein Fünftel'), 0.05: ('Ein Zwanzigstel', 'ein Zwanzigstel')}
V = []
for mu, dlt, p in grid([4.3, 5.0, 3.8, 6.2, 4.8], [0.7, 0.5, 0.9, 1.1, 0.6], [0.25, 0.1, 0.2, 0.05]):
    a = mu + dlt
    lo = mu - dlt
    A_, L_ = dm(round(a, 1)), dm(round(lo, 1))
    o = dict(mu=dm(mu), a=f'${A_}$', lo=f'${L_}$', frac=fr[p][0])
    other = [v[1] for k, v in fr.items() if k != p]
    o.update(four('b1', f'Auch {fr[p][1]} der Halme ist dünner als ${L_}$ mm, weil ${L_}$ und ${A_}$ symmetrisch um $\\mu$ liegen.',
                  [f'Es sind {other[0]} der Halme, weil die Verteilung schief ist.', f'Es ist die Hälfte der Halme, weil ${L_}$ unter $\\mu$ liegt.',
                   f'Es sind $1 - {dm(p)}$ der Halme, weil das die Gegenwahrscheinlichkeit ist.', 'Ohne Kenntnis von $\\sigma$ kann man darüber nichts aussagen.']))
    z = zq(1 - p)
    sg = lambda x: f'$\\sigma \\approx {dm(round(x, 2))}$ mm'
    o.update(four('b2', sg(dlt / z), [sg(dlt * z), sg(dlt / zq(1 - p / 2)), sg(a / z), sg(dlt / (1 - p))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Im Holzlabor (HTL)
T = Alt('bhs-2024-PT2-B-HTL-im holzlabor', 'holzlabor-heizwert-lineare-funktion-bruchkraft-skalierung', 'Im Holzlabor: Heizwert als lineare Funktion und Bruchkraft bei skalierten Holzproben',
        ['teil b', 'lineare funktion', 'potenzfunktion', 'proportionalitaet'], grade=10, diff=1, mins=8)
T.context = 'Holz mit dem relativen Wassergehalt [[o.w1]] hat einen Heizwert von [[o.H1]] kWh/kg, Holz mit dem relativen Wassergehalt [[o.w2]] einen Heizwert von [[o.H2]] kWh/kg. Der Heizwert in Abhängigkeit vom Wassergehalt $x$ wird durch eine lineare Funktion $H$ beschrieben.'
T.mc('a1', ['B-HTL 3.2'], 'Bei der Lagerung sinkt der Wassergehalt eines Holzes von [[o.w3]] auf [[o.w4]]. Wie lautet $H$, und um wie viel steigt der Heizwert?', 'Steigung $k = \\frac{\\Delta H}{\\Delta x}$; Anstieg $= |k| \\cdot \\Delta x$', '[[o.a1A]]')
T.mc('c1', ['B-HTL 3.2'], 'Für die Bruchkraft einer quaderförmigen Holzprobe gilt $F = C \\cdot \\frac{b \\cdot h^2}{\\ell}$. Eine 2. Probe hat [[o.desc]]. Welches Verhältnis $F_2 : F_1$ trifft zu?', 'Faktoren einsetzen: $\\frac{f_b \\cdot f_h^2}{f_\\ell}$', '[[o.c1A]]')
words = {1: 'gleiche', 2: 'doppelte', 3: 'dreifache', 0.5: 'halbe'}
V = []
for (w1, H1, w2, H2), (w3, w4), (fl, fb, fh) in grid([(0.2, 4, 0.5, 2), (0.1, 4.6, 0.4, 3.1), (0.15, 4.4, 0.45, 2.6), (0.2, 4.2, 0.6, 1.8)], [(0.4, 0.3), (0.35, 0.15), (0.5, 0.2), (0.3, 0.25)],
                                                     [(2, 2, 2), (1, 2, 1), (2, 1, 2), (1, 1, 2), (3, 3, 3), (2, 2, 1), (0.5, 1, 1)]):
    k = (H2 - H1) / (w2 - w1)
    d = H1 - k * w1
    inc = -k * (w3 - w4)
    o = dict(w1=de(w1), H1=de(H1), w2=de(w2), H2=de(H2), w3=de(w3), w4=de(w4),
             desc=f'{words[fl]} Länge, {words[fb]} Breite und {words[fh]} Höhe')
    ans = lambda kk, dd, ii: f'$H(x) = {dm(round(kk, 3))} \\cdot x + {dm(round(dd, 3))}$; Anstieg um ${dm(round(ii, 3))}$ kWh/kg'
    o.update(four('a1', ans(k, d, inc), [ans(k, d, d + k * w4), ans(-1 / k, H1 + w1 / k, (w3 - w4) / -k), ans(k, d, inc * 10), ans(k, H1, inc)]))
    r = fb * fh ** 2 / fl
    rr = lambda x: f'$F_2 : F_1 = {dm(x)} : 1$' if x >= 1 else f'$F_2 : F_1 = 1 : {dm(1 / x)}$'
    o.update(four('c1', rr(r), [rr(x) for x in (fb * fh / fl, fb * fh ** 2 * fl, fb * fh ** 3 / fl, fl * fb * fh, 1 if r != 1 else 2, r * 2, r * 4, r / 2)]))
    V.append(o)
T.write(V)
