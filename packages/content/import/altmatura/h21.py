"""Altmatura BHS 2025 (2025-PT1, 2025-PT2, 2025-PT3) – Teil B HTL: Bürohilfsmittel, Regelung der Temperatur, Fotografie,
Reha-Zentrum, Standseilbahn Schwyz–Stoos. Zeichen- und Ableseteile werden als Rechen- bzw. Auswahlaufgaben umgedeutet."""
import math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, eu, et, solve, roots, gauss, zq, Phi, r0, r1, r2, r3, r4

seed(25025)
T995 = {7: 3.499, 9: 3.250, 11: 3.106, 14: 2.977}


def vec(*c):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(dm(round(x, 4)) for x in c) + ' \\end{pmatrix}'


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def ci(m, s, q, n):
    hw = q * s / math.sqrt(n)
    return m - hw, m + hw


def iv(lo, hi, f=r2):
    return f'$\\lbrack {f(lo)}; {f(hi)} \\rbrack$'


# ---------------------------------------------------------------- HTL 7 Bürohilfsmittel (2025-PT1)
T = Alt('bhs-2025-PT1-B-HTL-bürohilfsmittel', 'buerohilfsmittel-wurzelfunktion-parabel-konfidenz', 'Bürohilfsmittel: Ableitung, Parabel durch drei Punkte und Konfidenzintervall',
        ['teil b', 'wurzelfunktion', 'ableitung', 'bogenlaenge', 'gleichungssystem', 'konfidenzintervall'], grade=12, diff=3, mins=25)
T.context = 'Die obere Begrenzungslinie eines Heftgeräts wird durch $f(x) = (k \\cdot x)^{\\frac{1}{[[o.rn]]}}$ ($0 < x < [[o.xs]]$) und eine Parabel $g(x) = a x^2 + b x + c$ ($[[o.xs]] \\le x \\le [[o.xb]]$) modelliert ($x$, $y$ in cm).'
T.mc('a1', 'B-HTL 4.2', 'Welcher Term gibt $f\'(x)$ richtig an?', 'Kettenregel bzw. Potenzregel: $(k x)^{\\frac{1}{n}} = k^{\\frac{1}{n}} x^{\\frac{1}{n}}$.', '$f\'(x) = [[o.fd]]$')
T.mc('a2', 'B-HTL 1.1', 'Die Länge der Linie von $S = ([[o.xs]] \\mid y_S)$ bis $B = ([[o.xb]] \\mid [[o.yb]])$ wird durch die Länge der Strecke $SB$ angenähert. Welche Formel gibt den absoluten Fehler $\\Delta \\ell$ an?',
     'Bogenlänge minus Streckenlänge.', '$\\Delta \\ell = \\int_{[[o.xs]]}^{[[o.xb]]} \\sqrt{1 + g\'(x)^2} \\, dx - \\sqrt{([[o.yb]] - y_S)^2 + [[o.dx]]^2}$')
T.mc('a3', 'B-HTL 2.5', '$g$ verläuft durch $S = ([[o.xs]] \\mid [[o.ys]])$, $A = ([[o.xa]] \\mid [[o.ya]])$ und $B = ([[o.xb]] \\mid [[o.yb]])$. Wie lauten die Koeffizienten?', 'Drei Gleichungen $g(x_i) = y_i$, lineares Gleichungssystem lösen.',
     '$a \\approx [[o.a]]$, $b \\approx [[o.b]]$, $c \\approx [[o.c]]$')
T.mc('b1', 'B-HTL 5.3', 'Auf Büroklammer-Packungen ist die Masse mit [[o.nom]] g angegeben. Eine Stichprobe von 8 Packungen ergab (in g): [[o.data]]. Liegt die Angabe im zweiseitigen 99-%-Konfidenzintervall ($t_{7;0{,}995} = 3{,}499$)?',
     '$\\bar{x} \\pm t_{7;0{,}995} \\cdot \\frac{s_{n-1}}{\\sqrt{8}}$.', '$\\bar{x} = [[o.xq]]$, $s_{n-1} \\approx [[o.sd]]$; $[[o.CI]]$ – [[o.verd]]')
FD = {2: ('\\frac{1}{2} \\cdot \\sqrt{\\frac{k}{x}}', '\\frac{1}{2} \\cdot \\sqrt{k x}', '\\frac{1}{2} \\cdot \\frac{1}{\\sqrt{k} \\cdot \\sqrt{x}}', '2 \\cdot \\sqrt{\\frac{k}{x}}'),
      3: ('\\frac{1}{3} \\cdot \\sqrt[3]{\\frac{k}{x^2}}', '\\frac{1}{3} \\cdot \\sqrt[3]{k x^2}', '\\frac{1}{3} \\cdot \\frac{1}{\\sqrt[3]{k^2 x^2}}', '\\frac{4}{3} \\cdot \\sqrt[3]{k x^4}'),
      4: ('\\frac{1}{4} \\cdot \\sqrt[4]{\\frac{k}{x^3}}', '\\frac{1}{4} \\cdot \\sqrt[4]{k x^3}', '\\frac{1}{4} \\cdot \\frac{1}{\\sqrt[4]{k^3 x^3}}', '\\frac{5}{4} \\cdot \\sqrt[4]{k x^5}')}
V = []
for rn, (xs, ys, xa, ya, xb, yb), (nom, shift) in grid([2, 3, 4], [(8, 7.66, 14, 11, 22, 14.5), (6, 6.5, 12, 9.8, 20, 12.4), (7, 7, 13, 10.5, 21, 13.2), (8, 8, 15, 11.5, 24, 14), (5, 6, 11, 9.2, 18, 11.5)],
                                           [(60, 0.015), (60, 0.25), (50, 0.02), (50, -0.22), (100, 0.01), (100, 0.3)]):
    a, b, c = gauss([[xs * xs, xs, 1], [xa * xa, xa, 1], [xb * xb, xb, 1]], [ys, ya, yb])
    data = [round(nom + shift + R.gauss(0, 0.09), 2) for _ in range(8)]
    xq, sd = statistics.mean(data), statistics.stdev(data)
    lo, hi = ci(xq, sd, 3.499, 8)
    inside = lo <= nom <= hi
    verd = 'die Angabe liegt im Intervall' if inside else 'die Angabe liegt nicht im Intervall'
    lo95, hi95 = ci(xq, sd, 2.365, 8)
    fd = FD[rn]
    V.append(dict(rn=rn, xs=xs, xb=xb, yb=dm(yb), dx=xb - xs, ys=dm(ys), xa=xa, ya=dm(ya), a=r4(a), b=r4(b), c=r4(c), nom=nom, data='; '.join(de(x) for x in data), xq=r3(xq), sd=r3(sd), CI=iv(lo, hi, r3)[1:-1], verd=verd, fd=fd[0],
                  a1A=f'${fd[0]}$', a1B=f'${fd[1]}$', a1C=f'${fd[2]}$', a1D=f'${fd[3]}$',
                  a2A=f'$\\int_{{{xs}}}^{{{xb}}} \\sqrt{{1 + g\'(x)^2}} \\, dx - \\sqrt{{({dm(yb)} - y_S)^2 + {xb - xs}^2}}$', a2B=f'$\\int_{{{xs}}}^{{{xb}}} g(x) \\, dx - \\sqrt{{({dm(yb)} - y_S)^2 + {xb - xs}^2}}$',
                  a2C=f'$\\int_{{{xs}}}^{{{xb}}} \\sqrt{{1 + g(x)^2}} \\, dx - \\sqrt{{({dm(yb)} - y_S)^2 + {xb - xs}^2}}$', a2D=f'$\\int_{{{xs}}}^{{{xb}}} \\sqrt{{1 + g\'(x)^2}} \\, dx - ({dm(yb)} - y_S + {xb - xs})$',
                  a3A=f'$a \\approx {r4(a)}$, $b \\approx {r4(b)}$, $c \\approx {r4(c)}$', a3B=f'$a \\approx {r4(-a)}$, $b \\approx {r4(b)}$, $c \\approx {r4(c)}$',
                  a3C=f'$a \\approx {r4(a)}$, $b \\approx {r4(c)}$, $c \\approx {r4(b)}$', a3D=f'$a \\approx {r4(b)}$, $b \\approx {r4(a)}$, $c \\approx {r4(c)}$',
                  b1A=f'{iv(lo, hi, r3)} – {verd}', b1B=f'{iv(lo, hi, r3)} – ' + ('die Angabe liegt nicht im Intervall' if inside else 'die Angabe liegt im Intervall'),
                  b1C=f'{iv(lo95, hi95, r3)} – ' + ('die Angabe liegt im Intervall' if lo95 <= nom <= hi95 else 'die Angabe liegt nicht im Intervall'),
                  b1D=f'{iv(xq - 3.499 * sd, xq + 3.499 * sd, r3)} – die Angabe liegt im Intervall'))
T.write(V)

# ---------------------------------------------------------------- HTL 8 Regelung der Temperatur (2025-PT1)
T = Alt('bhs-2025-PT1-B-HTL-regelung der temperatur', 'temperaturregelung-dgl-gedaempfte-schwingung', 'Regelung der Temperatur: Differenzialgleichung und gedämpfte Schwingung',
        ['teil b', 'differenzialgleichung', 'trennung-der-variablen', 'extremwert', 'mittelwert-integral'], grade=12, diff=3, mins=25)
T.context = 'Mit einer Klimaanlage wird die Raumtemperatur gesenkt: $\\frac{dT}{dt} = \\lambda \\cdot (K - T)$ ($t$ in min, $T$ in °C, $\\lambda, K > 0$).'
T.mc('a1', 'B-HTL 4.7', 'Welche allgemeine Lösung liefert Trennen der Variablen?', '$\\int \\frac{dT}{K - T} = \\int \\lambda \\, dt$.', '$T(t) = K + C \\cdot e^{-\\lambda t}$')
T.mc('a2', 'B-HTL 4.7', 'Zu Beginn hat der Raum [[o.T0]] °C, langfristig stellt sich [[o.K]] °C ein; nach [[o.t1]] min sind es [[o.T1]] °C. Wie groß sind $C$ und $\\lambda$?', '$K$ = Grenzwert, $C = T(0) - K$; dann $T([[o.t1]]) = [[o.T1]]$ lösen.',
     '$C = [[o.C]]$; $\\lambda \\approx [[o.lam]]$ min⁻¹')
T.mc('b1', 'B-HTL 4.4', 'In einem Warmwasserspeicher gilt $T(t) = a - [[o.A]] \\cdot e^{-[[o.d]] t} \\cdot \\cos([[o.w]] t)$. Zu welchem Zeitpunkt $t_m$ (erstes Maximum) tritt die höchste Temperatur auf?',
     '$T\'(t) = [[o.A]] e^{-[[o.d]] t} \\left([[o.d]] \\cos([[o.w]] t) + [[o.w]] \\sin([[o.w]] t)\\right) = 0$.', '$t_m \\approx [[o.tm]]$ min')
T.mc('b2', 'B-HTL 4.4', '[[o.t2]] min nach Beginn beträgt die Temperatur [[o.Tv]] °C. Wie groß ist $a$?', '$T([[o.t2]]) = [[o.Tv]]$ nach $a$ auflösen (Bogenmaß!).', '$a \\approx [[o.a]]$ °C')
T.mc('b3', 'B-HTL 4.5', 'Wie ist $\\frac{1}{t_1} \\int_0^{t_1} T(t) \\, dt \\approx [[o.mvm]]$ zu interpretieren?', 'Integralmittelwert.', 'Die mittlere Temperatur im Zeitintervall $[0; t_1]$ beträgt rund [[o.mv]] °C.')
V = []
for (T0, K, t1, T1), (A, d, w), (t2, Tv) in grid([(28, 22, 20, 24), (30, 20, 15, 25), (26, 18, 10, 23), (32, 21, 30, 23), (29, 19, 25, 22)], [(15, 0.05, 0.1), (12, 0.04, 0.08), (20, 0.06, 0.12), (10, 0.05, 0.15), (18, 0.03, 0.1)],
                                              [(20, 62.3), (15, 55.4), (30, 58), (25, 63.5)]):
    C = T0 - K
    lam = -math.log((T1 - K) / C) / t1
    tm = (math.pi - math.atan(d / w)) / w
    a = Tv + A * math.exp(-d * t2) * math.cos(w * t2)
    mv = round(a - 2.6, 1)
    V.append(dict(T0=T0, K=K, t1=t1, T1=T1, C=C, lam=r4(lam), A=A, d=dm(d), w=dm(w), tm=r2(tm), t2=t2, Tv=de(Tv), a=r2(a), mv=de(mv), mvm=dm(mv),
                  a1A='$T(t) = K + C \\cdot e^{-\\lambda t}$', a1B='$T(t) = K + C \\cdot e^{\\lambda t}$', a1C='$T(t) = C \\cdot e^{-\\lambda t}$', a1D='$T(t) = K - \\lambda \\cdot t + C$',
                  a2A=f'$C = {C}$; $\\lambda \\approx {r4(lam)}$', a2B=f'$C = {T0}$; $\\lambda \\approx {r4(-math.log(T1 / T0) / t1)}$', a2C=f'$C = {-C}$; $\\lambda \\approx {r4(lam)}$', a2D=f'$C = {C}$; $\\lambda \\approx {r4((T0 - T1) / (C * t1))}$',
                  b1A=f'$\\approx {r2(tm)}$ min', b1B=f'$\\approx {r2(math.pi / w)}$ min', b1C=f'$\\approx {r2(math.atan(d / w) / w)}$ min', b1D=f'$\\approx {r2((math.pi / 2 + math.atan(d / w)) / w)}$ min',
                  b2A=f'$\\approx {r2(a)}$ °C', b2B=f'$\\approx {r2(Tv - A * math.exp(-d * t2) * math.cos(w * t2))}$ °C', b2C=f'$\\approx {r2(Tv + A * math.exp(-d * t2) * math.cos(math.radians(w * t2)))}$ °C',
                  b2D=f'$\\approx {r2(Tv + A * math.exp(-d * t2))}$ °C',
                  b3A=f'Die mittlere Temperatur im Zeitintervall $[0; t_1]$ beträgt rund {de(mv)} °C.', b3B=f'Die Temperatur steigt im Zeitintervall $[0; t_1]$ im Mittel um {de(mv)} °C pro Minute.',
                  b3C=f'Zum Zeitpunkt $t_1$ beträgt die Temperatur rund {de(mv)} °C.', b3D=f'Die Temperatur ändert sich im Zeitintervall $[0; t_1]$ insgesamt um {de(mv)} °C.'))
T.write(V)

# ---------------------------------------------------------------- HTL 9 Fotografie (2025-PT1)
T = Alt('bhs-2025-PT1-B-HTL-fotografi e', 'fotografie-dreieck-stativ-logskala', 'Fotografie: Dreieck, Stativ im Raum und logarithmische Skalen',
        ['teil b', 'sinussatz', 'cosinussatz', 'vektoren', 'gerade-im-raum', 'logarithmische-skala'], grade=12, diff=3, mins=25)
T.context = 'Beim Fotografieren werden Dreibeinstative eingesetzt.'
T.mc('a1', 'B-HTL 2.1', 'Ein Dreieck hat die Seiten $u$, $v$, $w$; der Winkel $\\delta$ liegt $v$ gegenüber, $\\varepsilon$ liegt $w$ gegenüber. Es gilt $v = [[o.v]]$ cm, $w = [[o.w]]$ cm, $\\varepsilon = [[o.e]]°$. Wie groß ist der stumpfe Winkel $\\delta$?',
     'Sinussatz: $\\sin \\delta = \\frac{v \\cdot \\sin \\varepsilon}{w}$; stumpfe Lösung $180° - \\delta_1$.', '$\\delta_1 \\approx [[o.d1]]°$, $\\delta \\approx [[o.d]]°$')
T.mc('a2', 'B-HTL 2.1', 'Welche Formel berechnet $\\delta$ aus $u$, $v$ und $w$?', 'Cosinussatz; $\\delta$ liegt $v$ gegenüber.', '$\\delta = \\arccos\\left(\\frac{u^2 + w^2 - v^2}{2 u w}\\right)$')
T.mc('b1', 'B-HTL 2.3', 'Die Gerade $g$ durch $A = [[o.A]]$ und $B = [[o.B]]$ hat die Darstellung $X = A + \\lambda \\cdot \\begin{pmatrix} 1 \\\\ r_y \\\\ r_z \\end{pmatrix}$. Wie groß sind $r_y$ und $r_z$?',
     '$\\overrightarrow{AB}$ durch seine $x$-Koordinate dividieren.', '$\\overrightarrow{AB} = [[o.AB]]$; $r_y = [[o.ry]]$, $r_z = [[o.rz]]$')
T.mc('b2', 'B-HTL 2.3', 'Das Stativ (Standpunkte $A$, $B$, $C$) steht auf einer schiefen Ebene; $F$ liegt in der Ebene, $\\overrightarrow{FD}$ steht normal auf die Ebene, und $K$ liegt 2 cm von $D$ entfernt in Richtung $\\overrightarrow{FD}$. Welche Aussage trifft nicht zu?',
     'Die Ebene ist geneigt, daher ist $\\overrightarrow{FD}$ nicht senkrecht nach oben gerichtet.', '$\\overrightarrow{DK} = \\begin{pmatrix} 0 \\\\ 0 \\\\ 2 \\end{pmatrix}$ trifft nicht zu.')
T.mc('c1', 'B-HTL 3.4', 'Für Belichtungszeit $t$, Blendenzahl $k$ und Lichtwert $L$ gilt $t = \\frac{k^2}{2^L}$. In welchem Koordinatensystem ist der Graph von $t(k)$ ($L$ konstant) bzw. $t(L)$ ($k$ konstant) eine Gerade?',
     'Potenzfunktion: doppeltlogarithmisch; Exponentialfunktion: nur Ordinatenachse logarithmisch.', '$t(k)$: beide Achsen logarithmisch; $t(L)$: nur die Ordinatenachse logarithmisch')
V = []
for (v, w, e), (A, B) in grid([(15, 3, 5), (12, 4, 8), (20, 5, 6), (10, 3, 10), (18, 6, 9), (16, 4, 7)],
                              [((8, 9, 2), (12, 21, 4)), ((2, 5, 1), (5, 11, 4)), ((3, 4, 0), (7, 12, 6)), ((10, 2, 3), (12, 9, 4)), ((1, 1, 1), (6, 11, 3)), ((4, 0, 2), (6, 10, 5))]):
    sd1 = v * math.sin(math.radians(e)) / w
    if sd1 >= 1:
        continue
    d1 = math.degrees(math.asin(sd1))
    AB = [B[i] - A[i] for i in range(3)]
    ry, rz = AB[1] / AB[0], AB[2] / AB[0]
    V.append(dict(v=v, w=w, e=e, d1=r2(d1), d=r2(180 - d1), A='(' + ' \\mid '.join(map(str, A)) + ')', B='(' + ' \\mid '.join(map(str, B)) + ')', AB=vec(*AB), ry=dm(round(ry, 4)), rz=dm(round(rz, 4)),
                  a1A=f'$\\approx {r2(180 - d1)}°$', a1B=f'$\\approx {r2(d1)}°$', a1C=f'$\\approx {r2(180 - math.degrees(math.asin(w * math.sin(math.radians(e)) / v)))}°$', a1D=f'$\\approx {r2(180 - d1 - e)}°$',
                  a2A='$\\delta = \\arccos\\left(\\frac{u^2 + w^2 - v^2}{2 u w}\\right)$', a2B='$\\delta = \\arccos\\left(\\frac{u^2 + v^2 - w^2}{2 u v}\\right)$',
                  a2C='$\\delta = \\arccos\\left(\\frac{v^2 - u^2 - w^2}{2 u w}\\right)$', a2D='$\\delta = \\arcsin\\left(\\frac{v}{u + w}\\right)$',
                  b1A=f'$r_y = {dm(round(ry, 4))}$, $r_z = {dm(round(rz, 4))}$', b1B=f'$r_y = {AB[1]}$, $r_z = {AB[2]}$', b1C=f'$r_y = {dm(round(rz, 4))}$, $r_z = {dm(round(ry, 4))}$',
                  b1D=f'$r_y = {dm(round(B[1] / B[0], 4))}$, $r_z = {dm(round(B[2] / B[0], 4))}$',
                  b2A='$\\overrightarrow{DK} = \\begin{pmatrix} 0 \\\\ 0 \\\\ 2 \\end{pmatrix}$', b2B='$\\overrightarrow{AB} \\times \\overrightarrow{AC}$ ist parallel zu $\\overrightarrow{FD}$.',
                  b2C='$\\overrightarrow{FD} \\cdot \\overrightarrow{FA} = 0$', b2D='$K = D + 2 \\cdot \\frac{\\overrightarrow{FD}}{|\\overrightarrow{FD}|}$',
                  c1A='$t(k)$: beide Achsen logarithmisch; $t(L)$: nur die Ordinatenachse logarithmisch', c1B='$t(k)$: nur die Ordinatenachse logarithmisch; $t(L)$: beide Achsen logarithmisch',
                  c1C='$t(k)$: beide Achsen logarithmisch; $t(L)$: nur die Abszissenachse logarithmisch', c1D='$t(k)$: keine Achse logarithmisch; $t(L)$: nur die Ordinatenachse logarithmisch'))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Reha-Zentrum (2025-PT2)
T = Alt('bhs-2025-PT2-B-HTL-reha zentrum', 'reha-infusion-dgl-stichprobe', 'Reha-Zentrum: Infusion als Differenzialgleichung und Füllmengen von Massageöl',
        ['teil b', 'differenzialgleichung', 'trennung-der-variablen', 'stichprobenmittelwert', 'konfidenzintervall'], grade=12, diff=3, mins=25)
T.context = 'Bei einer Infusion gilt für die Wirkstoffmenge $m$ im Körper $\\frac{dm}{dt} = a - k \\cdot m$ ($t$ in min, $m$ in mg, $a, k > 0$).'
T.mc('a1', 'B-HTL 4.7', 'Welche Lösung erfüllt die Anfangsbedingung $m(0) = 0$?', 'Trennen der Variablen: $m(t) = \\frac{a}{k} - C \\cdot e^{-k t}$, dann $C$ aus $m(0) = 0$.', '$m(t) = \\frac{a}{k} \\cdot \\left(1 - e^{-k t}\\right)$')
T.mc('a2', 'B-HTL 4.7', 'Es gilt $a = [[o.a]]$ mg/min und $k = [[o.k]]$ min⁻¹. Welche Wirkstoffmenge ist nach [[o.t1]] min im Körper, und welcher Wert wird langfristig erreicht?', '$m(t) = \\frac{a}{k}(1 - e^{-k t})$; $t \\to \\infty$.',
     '$m([[o.t1]]) \\approx [[o.m1]]$ mg; langfristig $\\frac{a}{k} = [[o.ak]]$ mg')
T.mc('a3', 'B-HTL 4.5', 'Wie ist $\\frac{1}{t_2 - t_1} \\int_{t_1}^{t_2} m(t) \\, dt = [[o.mv]]$ zu interpretieren?', 'Integralmittelwert.', 'Im Zeitintervall $[t_1; t_2]$ beträgt die durchschnittliche Wirkstoffmenge im Körper [[o.mv]] mg.')
T.mc('b1', 'B-HTL 5.2', 'Die Füllmenge von Massageöl ist normalverteilt mit $\\mu = [[o.mu]]$ ml und $\\sigma = [[o.sg]]$ ml. Die Dichte der Stichprobenmittelwerte hat Wendepunkte bei [[o.wl]] ml und [[o.wr]] ml. Wie groß sind $n$ und $1 - P([[o.lo]] \\le \\bar{X} \\le [[o.hi]])$?',
     'Wendepunkte bei $\\mu \\pm \\frac{\\sigma}{\\sqrt{n}}$.', '$n = [[o.n]]$; $\\approx [[o.P]]$')
T.mc('b2', 'B-HTL 5.3', 'Für ein anderes Öl ergab eine Stichprobe vom Umfang $[[o.m]]$: $\\bar{x} = [[o.xq]]$ ml, $s_{n-1} = [[o.s]]$ ml. Wie lautet der zweiseitige 99-%-Vertrauensbereich für $\\mu$?',
     '$t_{[[o.df]];0{,}995} = [[o.tq]]$.', '$\\lbrack [[o.clo]]; [[o.chi]] \\rbrack$ ml')
V = []
for (a, k, t1), mv, (mu, sg, d, kk), (m, xq, s) in grid([(2, 0.05, 20), (3, 0.1, 15), (1.5, 0.04, 30), (4, 0.08, 10), (2.5, 0.05, 25)], [20, 15, 30],
                                                       [(100, 3, 1, 2), (250, 4, 1, 1.5), (50, 2, 0.5, 2), (500, 6, 2, 1), (75, 3, 0.75, 2.5)], [(10, 147, 3.5), (8, 98, 2.4), (12, 205, 4.2), (15, 49, 1.8)]):
    m1 = a / k * (1 - math.exp(-k * t1))
    n = round((sg / d) ** 2)
    P = 2 * (1 - Phi(kk))
    tq = T995[m - 1]
    lo, hi = ci(xq, s, tq, m)
    V.append(dict(a=dm(a), k=dm(k), t1=t1, m1=r2(m1), ak=dm(round(a / k, 4)), mv=mv, mu=mu, sg=sg, wl=de(mu - d), wr=de(mu + d), lo=dm(mu - kk * d), hi=dm(mu + kk * d), n=n, P=r4(P), m=m, xq=xq, s=dm(s), df=m - 1, tq=dm(tq),
                  clo=r2(lo), chi=r2(hi),
                  a1A='$m(t) = \\frac{a}{k} \\cdot \\left(1 - e^{-k t}\\right)$', a1B='$m(t) = \\frac{a}{k} \\cdot e^{-k t}$', a1C='$m(t) = a \\cdot \\left(1 - e^{-k t}\\right)$', a1D='$m(t) = \\frac{k}{a} \\cdot \\left(1 - e^{-k t}\\right)$',
                  a2A=f'$\\approx {r2(m1)}$ mg; ${dm(round(a / k, 4))}$ mg', a2B=f'$\\approx {r2(a / k * math.exp(-k * t1))}$ mg; ${dm(round(a / k, 4))}$ mg', a2C=f'$\\approx {r2(a * (1 - math.exp(-k * t1)))}$ mg; ${dm(a)}$ mg',
                  a2D=f'$\\approx {r2(m1)}$ mg; ${dm(round(a * k, 4))}$ mg',
                  a3A=f'Im Zeitintervall $[t_1; t_2]$ beträgt die durchschnittliche Wirkstoffmenge im Körper {mv} mg.', a3B=f'Im Zeitintervall $[t_1; t_2]$ nimmt die Wirkstoffmenge um {mv} mg zu.',
                  a3C=f'Im Zeitintervall $[t_1; t_2]$ nimmt die Wirkstoffmenge im Mittel um {mv} mg pro Minute zu.', a3D=f'Zum Zeitpunkt $t_2$ beträgt die Wirkstoffmenge {mv} mg.',
                  b1A=f'$n = {n}$; $\\approx {r4(P)}$', b1B=f'$n = {round(sg / d)}$; $\\approx {r4(P)}$' if round(sg / d) != n else f'$n = {n + 1}$; $\\approx {r4(P)}$', b1C=f'$n = {n}$; $\\approx {r4(1 - P)}$', b1D=f'$n = {n}$; $\\approx {r4(2 * (1 - Phi(kk / math.sqrt(n))))}$',
                  b2A=iv(lo, hi), b2B=iv(*ci(xq, s, 2.5758, m)), b2C=iv(xq - tq * s, xq + tq * s), b2D=iv(*ci(xq, s, tq, m * m))))
T.write(V)

# ---------------------------------------------------------------- HTL 7 Standseilbahn Schwyz–Stoos (2025-PT3)
T = Alt('bhs-2025-PT3-B-HTL-standseilbahn schwyz stoos', 'standseilbahn-steigung-kraefte-konfidenz', 'Standseilbahn: Steigungswinkel, Kräfte und Konfidenzintervall',
        ['teil b', 'steigungswinkel', 'vektoren', 'winkel', 'konfidenzintervall'], grade=11, diff=2, mins=20)
T.context = 'Die Standseilbahn Schwyz–Stoos ist die steilste Standseilbahn der Welt.'
T.mc('a1', 'B-HTL 2.1', 'An einer Stelle haben die Schienen eine Steigung von [[o.p]] %. Wie groß ist der Steigungswinkel?', '$\\tan \\alpha = \\frac{[[o.p]]}{100}$.', '$\\alpha \\approx [[o.al]]°$')
T.mc('a2', 'B-HTL 2.3', 'Beim Einheben eines Wagens wirken entlang zweier Seile die Kräfte $\\vec{F}_1 = [[o.F1]]$ und $\\vec{F}_2 = [[o.F2]]$ (in kN). Welchen Winkel $\\alpha$ schließen die Seile ein?',
     '$\\alpha = \\arccos\\left(\\frac{\\vec{F}_1 \\cdot \\vec{F}_2}{|\\vec{F}_1| \\cdot |\\vec{F}_2|}\\right)$.', '$\\alpha \\approx [[o.ga]]°$')
T.mc('b1', 'B-HTL 2.1', 'Zwei Brückenstützen der Längen $a$ und $b$ sind unter den Winkeln $\\alpha$ bzw. $\\beta$ gegen die Waagrechte geneigt und reichen von der Bodenlinie zu den Punkten $A$ bzw. $B$. Was berechnet $b \\cdot \\sin(\\beta) - a \\cdot \\sin(\\alpha)$?',
     '$a \\sin \\alpha$ ist die Höhe von $A$.', 'den Höhenunterschied zwischen den Punkten $A$ und $B$')
T.mc('c1', 'B-HTL 5.3', 'Die Aufenthaltsdauer (in min) ist normalverteilt mit $\\sigma = [[o.sg]]$ min. Stichprobe: [[o.data]]. Wie lautet das zweiseitige [[o.lv]]-%-Konfidenzintervall für $\\mu$?',
     '$\\bar{x} \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$ mit $z \\approx [[o.z]]$.', '$\\bar{x} = [[o.xq]]$; $[[o.CI]]$')
T.mc('c2', 'B-HTL 5.3', 'Welche Aussage über die Länge eines Konfidenzintervalls (für $\\mu$, bei bekanntem $\\sigma$) trifft zu?', 'Länge $= 2 z \\frac{\\sigma}{\\sqrt{n}}$.', '[[o.tr]]')
TRUE = ['Ein viermal so großer Stichprobenumfang halbiert die Länge des Konfidenzintervalls.', 'Ein neunmal so großer Stichprobenumfang drittelt die Länge des Konfidenzintervalls.',
        'Eine Verdoppelung der Standardabweichung verdoppelt die Länge des Konfidenzintervalls.', 'Eine Vergrößerung des Konfidenzniveaus vergrößert die Länge des Konfidenzintervalls.']
FALSE = ['Ein doppelt so großer Stichprobenumfang halbiert die Länge des Konfidenzintervalls.', 'Eine Vergrößerung der Irrtumswahrscheinlichkeit vergrößert die Länge des Konfidenzintervalls.',
         'Der Mittelwert der Stichprobe beeinflusst die Länge des Konfidenzintervalls.', 'Eine Verdoppelung der Standardabweichung halbiert die Länge des Konfidenzintervalls.']
LV = [(90, 1.6449), (95, 1.96), (99, 2.5758)]
V = []
for p, (F1, F2), (sg, base), (lv, z), tr in grid([110, 80, 60, 95, 120, 45], [((-3, 8), (4, 9)), ((-5, 12), (6, 10)), ((-2, 7), (3, 7)), ((-6, 9), (5, 11))], [(75, 270), (60, 200), (45, 150), (90, 300)], LV, TRUE):
    al = math.degrees(math.atan(p / 100))
    ga = math.degrees(math.acos((F1[0] * F2[0] + F1[1] * F2[1]) / (math.hypot(*F1) * math.hypot(*F2))))
    data = [round(base + R.gauss(0, sg)) for _ in range(9)]
    xq = statistics.mean(data)
    lo, hi = ci(xq, sg, z, 9)
    fs = R.sample(FALSE, 3)
    V.append(dict(p=p, al=r2(al), F1=vec(*F1), F2=vec(*F2), ga=r2(ga), sg=sg, data='; '.join(map(str, data)), lv=lv, z=dm(z), xq=r2(xq), CI=iv(lo, hi)[1:-1], tr=tr,
                  a1A=f'$\\approx {r2(al)}°$', a1B=f'$\\approx {r2(p * 0.9)}°$', a1C=f'$\\approx {r2(math.degrees(math.asin(min(p, 99) / 100)))}°$', a1D=f'$\\approx {r2(90 - al)}°$',
                  a2A=f'$\\approx {r2(ga)}°$', a2B=f'$\\approx {r2(180 - ga)}°$', a2C=f'$\\approx {r2(90 - ga / 2)}°$', a2D=f'$\\approx {r2(ga / 2)}°$',
                  b1A='den Höhenunterschied zwischen den Punkten $A$ und $B$', b1B='den waagrechten Abstand der Punkte $A$ und $B$', b1C='die Länge der Strecke $AB$', b1D='den Unterschied der Stützenlängen',
                  c1A=iv(lo, hi), c1B=iv(*ci(xq, sg, z, 1)), c1C=iv(*ci(xq, sg, z, 81)), c1D=iv(*ci(xq, sg, 1.96 if lv != 95 else 1.6449, 9)),
                  c2A=tr, c2B=fs[0], c2C=fs[1], c2D=fs[2]))
T.write(V)
