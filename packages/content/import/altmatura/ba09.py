"""Altmatura BHS – Teil A 2015-PT1: Stadtturm (Cluster BAfEP/HAK/HTL), Schadstoffausbreitung, Kransteuerung, Rohrleitungen (Cluster HTL).
Zeichenteile werden weggelassen, Ableseteile durch Zahlenangaben ersetzt."""
import math, statistics, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, zq, r0, r1, r2, r3, r4

seed(40909)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Stadtturm (2015-PT1, BAfEP/HAK/HTL)
T = Alt('bhs-2015-PT1-A-stadtturm', 'stadtturm-doppelter-hoehenwinkel-schatten-glasverkleidung', 'Stadtturm: doppelter Höhenwinkel, Sonnenhöhe und Glasverkleidung',
        ['teil a', 'trigonometrie', 'hoehenwinkel', 'oberflaeche'], grade=10, diff=2, schools=['BAFEP', 'HAK', 'HTL'])
T.context = 'Ein Stadtturm steht senkrecht auf ebenem Gelände.'
T.mc('a1', 'A2 2.12', 'Von einem Punkt $P$ sieht man die Spitze des [[o.H]] m hohen Turms unter dem Höhenwinkel $\\alpha = [[o.al]]°$. Um wie viele Meter muss man sich dem Turm entlang der Strecke zum Fußpunkt nähern, damit man die Spitze unter dem doppelten Höhenwinkel sieht?',
     'Horizontale Entfernungen: $\\frac{H}{\\tan(\\alpha)}$ und $\\frac{H}{\\tan(2 \\alpha)}$; Differenz bilden.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Der Turm mit der Höhe $h$ wirft einen Schatten der Länge $b$. Mit welcher Formel berechnet man den Höhenwinkel $\\varphi$ der Sonne, und wie groß ist er für $h = [[o.H]]$ m und $b = [[o.b]]$ m?',
     'Turm und Schatten bilden die Katheten eines rechtwinkeligen Dreiecks.', '[[o.b1A]]')
T.mc('c1', ['A2 2.5', 'A1 1.3'], 'Der [[o.H]] m hohe Turm ist ein Quader mit quadratischer Grundfläche (Seitenlänge [[o.s]] m). Zwei gegenüberliegende Seitenwände werden mit Glasplatten verkleidet, die [[o.kg]] kg pro m² wiegen. Wie groß ist die Gesamtmasse der Verkleidung?',
     'Fläche einer Seitenwand: Seitenlänge · Höhe; zwei Wände; Masse in Tonnen umrechnen.', '[[o.c1A]]')
V = []
for (H, al), (b,), (s, kg) in grid([(51, 38.2), (45, 30), (60, 35), (38, 25), (72, 40)], [(30,), (45,), (64,), (25,)], [(4, 30), (5, 25), (6, 28), (4.5, 32), (3.5, 35)]):
    d = H / math.tan(math.radians(al)) - H / math.tan(math.radians(2 * al))
    ph = math.degrees(math.atan(H / b))
    m = 2 * s * H * kg / 1000
    o = dict(H=H, al=dm(al), b=b, s=de(s), kg=kg)
    o.update(four('a1', f'rund {de(round(d, 2))} m', [f'rund {de(round(H / math.tan(math.radians(al)) / 2, 2))} m', f'rund {de(round(H / math.tan(math.radians(2 * al)), 2))} m', f'rund {de(round(H / math.tan(math.radians(al)), 2))} m',
                                                     f'rund {de(round(H * math.tan(math.radians(2 * al)) - H * math.tan(math.radians(al)), 2))} m']))
    o.update(four('b1', f'$\\varphi = \\arctan(\\frac{{h}}{{b}})$; $\\varphi \\approx {r2(ph)}°$', [f'$\\varphi = \\arctan(\\frac{{b}}{{h}})$; $\\varphi \\approx {r2(90 - ph)}°$', f'$\\varphi = \\arcsin(\\frac{{h}}{{b}})$; $\\varphi \\approx {r2(math.degrees(math.asin(b / H)) if b < H else 90 - ph / 2)}°$',
                                                                                             f'$\\varphi = \\arccos(\\frac{{h}}{{b}})$; $\\varphi \\approx {r2(math.degrees(math.acos(b / H)) if b < H else ph / 2)}°$', f'$\\varphi = \\arctan(\\frac{{h}}{{2 b}})$; $\\varphi \\approx {r2(math.degrees(math.atan(H / 2 / b)))}°$']))
    o.update(four('c1', f'rund {de(round(m, 2))} t', [f'rund {de(round(m / 2, 2))} t', f'rund {de(round(2 * m, 2))} t', f'rund {de(round(m * 1000, 2))} t', f'rund {de(round(2 * s * s * kg / 1000, 2))} t']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Schadstoffausbreitung (2015-PT1, HTL)
T = Alt('bhs-2015-PT1-A-schadstoffausbreitung', 'schadstoffausbreitung-mittelwert-median-streubereich', 'Schadstoffausbreitung: Mittelwert und Median, Zufallsstreubereich der Normalverteilung',
        ['teil a', 'mittelwert', 'median', 'normalverteilung', 'streubereich'], grade=12, diff=2, schools=['HTL'])
T.context = 'Eine Messstation registriert täglich die Konzentration der von einer Fabrik emittierten Schadstoffe (in mg/m³). Die Konzentrationen werden als annähernd normalverteilt angenommen.'
T.mc('a1', 'A5 5.2', 'Messwerte an [[o.n]] Tagen (in mg/m³): [[o.data]]. Wie groß sind arithmetisches Mittel und Median, und welcher der beiden Werte reagiert stärker auf Ausreißer?',
     'Median: mittlerer Wert der geordneten Liste (bei gerader Anzahl Mittel der beiden mittleren Werte).', '[[o.a1A]]')
T.mc('c1', 'A5 5.6', 'Es gilt $\\mu = [[o.mu]]$ mg/m³ und $\\sigma = [[o.sg]]$ mg/m³. Wie lautet der symmetrisch um $\\mu$ gelegene Bereich, in den erwartungsgemäß [[o.P1]] % aller Messwerte fallen, und wie ändert sich seine Breite für [[o.P2]] %?',
     '$\\mu \\pm z \\cdot \\sigma$ mit $\\Phi(z) = \\frac{1 + P}{2}$; kleinere Wahrscheinlichkeit, kleineres $z$.', '[[o.c1A]]')
V = []
base = [152, 166, 149, 153, 172, 147, 157, 164, 157, 168]
for sh, (mu, sg), (P1, P2) in grid([0, 8, -12, 21, -5, 14], [(160, 10), (150, 8), (175, 12), (140, 6), (165, 9)], [(99, 95), (95, 90), (99, 90), (90, 80)]):
    data = [x + sh + (3 if i == 4 and sh else 0) for i, x in enumerate(base)]
    mean = statistics.mean(data)
    med = statistics.median(data)
    z1, z2 = zq((1 + P1 / 100) / 2), zq((1 + P2 / 100) / 2)
    o = dict(n=len(data), data='; '.join(map(str, data)), mu=mu, sg=sg, P1=P1, P2=P2)
    o.update(four('a1', f'$\\bar{{x}} = {dm(round(mean, 2))}$, Median $= {dm(med)}$; das arithmetische Mittel reagiert stärker auf Ausreißer.', [
        f'$\\bar{{x}} = {dm(round(mean, 2))}$, Median $= {dm(med)}$; der Median reagiert stärker auf Ausreißer.', f'$\\bar{{x}} = {dm(med)}$, Median $= {dm(round(mean, 2))}$; das arithmetische Mittel reagiert stärker auf Ausreißer.' if med != round(mean, 2) else f'$\\bar{{x}} = {dm(round(mean + 1, 2))}$, Median $= {dm(med)}$; das arithmetische Mittel reagiert stärker auf Ausreißer.',
        f'$\\bar{{x}} = {dm(round(mean, 2))}$, Median $= {dm(data[4])}$; das arithmetische Mittel reagiert stärker auf Ausreißer.' if data[4] != med else f'$\\bar{{x}} = {dm(round(mean, 2))}$, Median $= {dm(data[5])}$; das arithmetische Mittel reagiert stärker auf Ausreißer.',
        f'$\\bar{{x}} = {dm(round(mean, 2))}$, Median $= {dm(med)}$; beide reagieren gleich stark auf Ausreißer.']))
    o.update(four('c1', f'$[{r1(mu - z1 * sg)}; {r1(mu + z1 * sg)}]$; für {P2} % wird der Bereich schmäler.', [f'$[{r1(mu - z1 * sg)}; {r1(mu + z1 * sg)}]$; für {P2} % wird der Bereich breiter.', f'$[{r1(mu - z2 * sg)}; {r1(mu + z2 * sg)}]$; für {P2} % wird der Bereich schmäler.',
                                                                                                  f'$[{r1(mu - P1 / 100 * sg)}; {r1(mu + P1 / 100 * sg)}]$; für {P2} % wird der Bereich schmäler.', f'$[{r1(mu - z1 * sg)}; {r1(mu + z1 * sg)}]$; die Breite bleibt gleich, nur die Lage ändert sich.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kransteuerung (2015-PT1, HTL)
T = Alt('bhs-2015-PT1-A-kransteuerung', 'kransteuerung-polynom-bedingungen-bremsweg-bremsverzoegerung', 'Kransteuerung: Polynom aus Bedingungen, Bremsweg und maximale Bremsverzögerung',
        ['teil a', 'polynomfunktion', 'gleichungssystem', 'integral', 'ableitung'], grade=12, diff=3, schools=['HTL'])
T.context = 'Beim Transport von Lasten mit Kränen ist die richtige Steuerung des Abbremsvorgangs wichtig ($t$ in s, $v(t)$ in m/s).'
T.mc('a1', ['A2 2.8', 'A4 4.4'], 'Eine Last bewegt sich zunächst mit [[o.v0p]] m/s. Ab $t = [[o.t0]]$ wird gebremst; zu diesem Zeitpunkt ist die Beschleunigung noch 0 m/s². Bei $t = [[o.t1]]$ sind Geschwindigkeit und Beschleunigung 0. Der Verlauf in $[\\, [[o.t0]]; [[o.t1]] \\,]$ wird durch $v(t) = a t^3 + b t^2 + c t + d$ beschrieben. Welche Bedingungen bestimmen die Koeffizienten?',
     'Die Beschleunigung ist $v\'(t)$; je zwei Bedingungen am Anfang und am Ende des Bremsvorgangs.', '[[o.a1A]]')
T.mc('b1', ['A4 4.5', 'A4 4.4'], 'Während eines Bremsvorgangs gilt $v(t) = [[o.A]] \\cdot t^3 - [[o.B]] \\cdot t^2 + [[o.C]]$ mit $0 \\leq t \\leq [[o.T]]$. Wie groß sind der Bremsweg und die maximale Bremsverzögerung (Betrag der negativen Beschleunigung)?',
     'Bremsweg: $\\int_0^{[[o.T]]} v(t)\\,\\mathrm{d}t$. Bremsverzögerung maximal, wo $v\'\'(t) = 0$.', '[[o.b1A]]')
V = []
for (v0, t0, t1), (A, T_) in grid([(1.5, 2, 6), (2, 1, 5), (1.2, 3, 8), (2.5, 2, 7), (1.8, 1, 4)], [(0.08, 5), (0.05, 6), (0.1, 4), (0.02, 8), (0.16, 3)]):
    B = 1.5 * A * T_
    C = 0.5 * A * T_ ** 3
    sw = 0.25 * A * T_ ** 4
    bv = 0.75 * A * T_ * T_
    ok = f"$v({t0}) = {dm(v0)}$, $v'({t0}) = 0$, $v({t1}) = 0$, $v'({t1}) = 0$"
    wr = [f"$v({t0}) = {dm(v0)}$, $v''({t0}) = 0$, $v({t1}) = 0$, $v''({t1}) = 0$", f"$v(0) = {dm(v0)}$, $v'(0) = 0$, $v({t1}) = 0$, $v'({t1}) = 0$", f"$v({t0}) = {dm(v0)}$, $v'({t0}) = 0$, $v({t1}) = 0$, $v({t1} - {t0}) = 0$",
          f"$v({t0}) = 0$, $v'({t0}) = {dm(v0)}$, $v({t1}) = 0$, $v'({t1}) = 0$"]
    o = dict(v0=dm(v0), v0p=de(v0), t0=t0, t1=t1, A=dm(A), B=dm(round(B, 4)), C=dm(round(C, 4)), T=T_)
    o.update(four('a1', ok, wr))
    o.update(four('b1', f'Bremsweg rund {de(round(sw, 2))} m; maximale Bremsverzögerung {de(round(bv, 3))} m/s²', [f'Bremsweg rund {de(round(C * T_ / 2, 2))} m; maximale Bremsverzögerung {de(round(bv, 3))} m/s²',
                                                                                                         f'Bremsweg rund {de(round(sw, 2))} m; maximale Bremsverzögerung {de(round(6 * A * T_ / 2 - 2 * B if 6 * A * T_ / 2 - 2 * B else 2 * B, 3))} m/s²' if False else f'Bremsweg rund {de(round(sw, 2))} m; maximale Bremsverzögerung {de(round(2 * B, 3))} m/s²',
                                                                                                         f'Bremsweg rund {de(round(C, 2))} m; maximale Bremsverzögerung {de(round(C / T_, 3))} m/s²', f'Bremsweg rund {de(round(sw, 2))} m; maximale Bremsverzögerung {de(round(C / T_, 3))} m/s²', f'Bremsweg rund {de(round(2 * sw, 2))} m; maximale Bremsverzögerung {de(round(bv, 3))} m/s²']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Rohrleitungen (2015-PT1, HTL)
T = Alt('bhs-2015-PT1-A-rohrleitungen', 'rohrleitungen-sinussatz-stumpfer-winkel-lineare-interpolation', 'Rohrleitungen: Sinussatz mit stumpfem Winkel und lineare Interpolation des Drucks',
        ['teil a', 'sinussatz', 'trigonometrie', 'lineare-funktion', 'interpolation'], grade=11, diff=3, schools=['HTL'])
T.context = 'Rohrleitungen werden geradlinig zwischen Punkten verlegt; der Druck nimmt in einem Rohr durch Reibung ab.'
T.mc('a1', 'A2 2.12', 'Im Dreieck $ABC$ gilt $\\overline{AB} = [[o.c]]$ m, $\\overline{AC} = [[o.b]]$ m und $\\gamma = [[o.g]]°$ (Winkel bei $C$). Der Winkel $\\beta$ bei $B$ ist stumpf. Wie groß sind $\\beta$, $\\alpha$ und die Seite $\\overline{BC}$?',
     'Sinussatz: $\\frac{\\sin(\\beta)}{b} = \\frac{\\sin(\\gamma)}{c}$; stumpfer Winkel: $\\beta = 180° - \\arcsin(\\dots)$.', '[[o.a1A]]')
T.mc('c1', 'A3 3.2', 'Der Druck in einem Rohr nimmt linear mit der Rohrlänge $x$ ab. Gemessen wurden [[o.p1]] bar bei [[o.x1]] m und [[o.p2]] bar bei [[o.x2]] m. Welcher Druck ergibt sich durch lineare Interpolation bei [[o.x]] m, und was bedeutet die Steigung?',
     'Steigung $k = \\frac{p_2 - p_1}{x_2 - x_1}$; $p(x) = p_1 + k \\cdot (x - x_1)$.', '[[o.c1A]]')
V = []
for (c, b, g), (x1, p1, x2, p2, x) in grid([(50, 80, 20), (60, 90, 25), (45, 70, 30), (70, 100, 35), (40, 75, 22)], [(10, 4.8, 20, 4.2, 14), (5, 6, 25, 4.4, 12), (8, 3.9, 30, 3.0, 17), (12, 5.5, 32, 4.7, 20), (6, 7.2, 18, 6.6, 9)]):
    sb = b * math.sin(math.radians(g)) / c
    if sb >= 1:
        continue
    be = 180 - math.degrees(math.asin(sb))
    al = 180 - be - g
    a = c * math.sin(math.radians(al)) / math.sin(math.radians(g))
    be2 = math.degrees(math.asin(sb))
    al2 = 180 - be2 - g
    a2 = c * math.sin(math.radians(al2)) / math.sin(math.radians(g))
    k = (p2 - p1) / (x2 - x1)
    px = p1 + k * (x - x1)
    o = dict(c=c, b=b, g=g, x1=x1, p1=de(p1), x2=x2, p2=de(p2), x=x)
    o.update(four('a1', f'$\\beta \\approx {r2(be)}°$, $\\alpha \\approx {r2(al)}°$, $\\overline{{BC}} \\approx {r2(a)}$ m', [f'$\\beta \\approx {r2(be2)}°$, $\\alpha \\approx {r2(al2)}°$, $\\overline{{BC}} \\approx {r2(a2)}$ m',
                                                                                                                       f'$\\beta \\approx {r2(be)}°$, $\\alpha \\approx {r2(al)}°$, $\\overline{{BC}} \\approx {r2(b * math.sin(math.radians(al)) / math.sin(math.radians(be)) * 1.0 + 0.5)}$ m',
                                                                                                                       f'$\\beta \\approx {r2(180 - math.degrees(math.asin(c * math.sin(math.radians(g)) / b)))}°$, $\\alpha \\approx {r2(math.degrees(math.asin(c * math.sin(math.radians(g)) / b)) - g + (180 - 2 * g if math.degrees(math.asin(c * math.sin(math.radians(g)) / b)) < g else 0))}°$, $\\overline{{BC}} \\approx {r2(a)}$ m',
                                                                                                                       f'$\\beta \\approx {r2(be)}°$, $\\alpha \\approx {r2(al)}°$, $\\overline{{BC}} \\approx {r2(math.sqrt(b * b + c * c))}$ m']))
    o.update(four('c1', f'rund {de(round(px, 3))} bar; die Steigung ist die Druckänderung pro Meter Rohrlänge ({de(round(k, 3))} bar/m).', [
        f'rund {de(round(px, 3))} bar; die Steigung ist der Druck am Rohranfang.', f'rund {de(round(p1 + k * x, 3))} bar; die Steigung ist die Druckänderung pro Meter Rohrlänge ({de(round(k, 3))} bar/m).',
        f'rund {de(round((p1 + p2) / 2, 3))} bar; die Steigung ist die Druckänderung pro Meter Rohrlänge ({de(round(k, 3))} bar/m).', f'rund {de(round(px, 3))} bar; die Steigung ist die Rohrlänge, nach der der Druck um 1 bar gesunken ist.']))
    V.append(o)
T.write(V)
