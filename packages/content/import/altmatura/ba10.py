"""Altmatura BHS – Teil A 2015-PT1, clusterspezifisch: Thermistor (HTL), E-Reader, Papierproduzent (HAK), Füllstandmessung (BAfEP).
Tabellen-, Zeichen- und Ableseteile werden weggelassen oder durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(41010)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Thermistor (HTL)
T = Alt('bhs-2015-PT1-A-thermistor', 'thermistor-monotonie-tangente-relativer-fehler', 'Thermistor: Monotonie, Linearisierung und relativer Fehler',
        ['teil a', 'exponentialfunktion', 'ableitung', 'tangente', 'relativer-fehler'], grade=12, diff=3, schools=['HTL'])
T.context = 'Ein Thermistor (Heißleiter) ist ein Halbleiter, dessen Widerstand mit zunehmender Temperatur abnimmt: $R(T) = a \\cdot e^{\\frac{b}{T}}$ ($T$ in K, $R$ in Ω, $a > 0$, $b > 0$).'
T.mc('a1', 'A4 4.4', 'Warum ist $R$ für $T > 0$ streng monoton fallend?',
     'Ableitung mit der Kettenregel bilden und das Vorzeichen untersuchen.', '[[o.a1A]]')
T.mc('b1', ['A4 4.3', 'A4 4.4'], 'Es gilt $a = [[o.a]]$ Ω und $b = [[o.b]]$ K. Die Funktion wird an der Stelle $T_0 = [[o.T0]]$ K linearisiert (Tangente). Wie groß ist der Betrag des relativen Fehlers, wenn man den Widerstand bei $T = [[o.T]]$ K mit der Tangente statt mit $R$ berechnet?',
     'Tangente $t(T) = R(T_0) + R\'(T_0) \\cdot (T - T_0)$ mit $R\'(T) = -\\frac{a b}{T^2} e^{\\frac{b}{T}}$; relativer Fehler $= \\frac{|t(T) - R(T)|}{R(T)}$.', '[[o.b1A]]')
T.mc('c1', 'A4 4.4', 'Eine Polynomfunktion $P$ 3. Grades dient als Ausgleichsfunktion für Messwerte; ihr Graph ist im ganzen Messbereich [[o.mono]]. Warum hat $P\'$ keine reellen Nullstellen?',
     'Nullstellen von $P\'$ wären Stellen mit waagrechter Tangente.', '[[o.c1A]]')
V = []
for (a, b), (T0, Tm), mono in grid([(0.1, 2500), (0.05, 3000), (0.2, 2200), (0.08, 2800), (0.15, 2400)], [(373.15, 390), (350, 365), (400, 420), (320, 335), (380, 400)], ['streng monoton fallend und hat keinen Sattelpunkt', 'streng monoton steigend und hat keinen Sattelpunkt']):
    Rf = lambda x: a * math.exp(b / x)
    d = -a * b / T0 ** 2 * math.exp(b / T0)
    t = Rf(T0) + d * (Tm - T0)
    rel = abs(t - Rf(Tm)) / Rf(Tm) * 100
    o = dict(a=dm(a), b=b, T0=dm(T0), T=Tm, mono=mono)
    o.update(four('a1', '$R\'(T) = -\\frac{a \\cdot b}{T^2} \\cdot e^{\\frac{b}{T}} < 0$, da $a$, $b$, $T^2$ und $e^{\\frac{b}{T}}$ positiv sind.', [
        '$R\'(T) = a \\cdot e^{\\frac{b}{T}} > 0$, daher fällt $R$.', '$R\'(T) = \\frac{a \\cdot b}{T} \\cdot e^{\\frac{b}{T}} < 0$, da $T > 0$.', 'Weil $e^{\\frac{b}{T}}$ für alle $T$ kleiner als 1 ist.',
        '$R\'\'(T) < 0$ für alle $T > 0$, daher ist $R$ fallend.']))
    o.update(four('b1', f'rund {de(round(rel, 2))} %', [f'rund {de(round(abs(t - Rf(Tm)) / t * 100 + 0.01, 2))} %', f'rund {de(round(abs(t - Rf(Tm)), 3))} %', f'rund {de(round(rel * 2, 2))} %', f'rund {de(round(abs(Rf(T0) - Rf(Tm)) / Rf(Tm) * 100, 2))} %']))
    o.update(four('c1', 'Der Graph hat keine Stellen mit waagrechter Tangente (keine Extrem- und keine Sattelstellen), also wird $P\'$ nirgends 0.', [
        'Eine Polynomfunktion 3. Grades hat nie Extremstellen.', 'Der Graph hat keine Nullstelle, daher hat auch $P\'$ keine.', '$P\'$ ist eine lineare Funktion, die immer genau eine Nullstelle hat.', 'Der Graph hat keinen Wendepunkt, daher hat $P\'$ keine Nullstelle.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- E-Reader (HAK)
T = Alt('bhs-2015-PT1-A-e reader', 'e-reader-exponentielle-darstellungen-verdopplung-logistisch', 'E-Reader: gleichwertige Exponentialdarstellungen, Verdopplungszeit und logistisches Modell',
        ['teil a', 'exponentialfunktion', 'verdopplungszeit', 'logistisches-wachstum'], grade=12, diff=2, schools=['HAK'])
T.context = 'Ein Unternehmen bringt einen neuen E-Reader auf den Markt; beschrieben wird die Anzahl der insgesamt verkauften Geräte ($t$ in Wochen).'
T.mc('b1', ['A3 3.5', 'A2 2.10'], 'Am Anfang wird das Wachstum durch $V_1(t) = [[o.c]] \\cdot [[o.q]]^t$ oder durch $V_2(t) = [[o.c]] \\cdot e^{[[o.k]] \\cdot t}$ beschrieben. Warum beschreiben beide annähernd denselben Verlauf, und wie groß ist die Verdopplungszeit?',
     '$e^{k} = q$, also $k = \\ln(q)$. Verdopplungszeit $\\frac{\\ln(2)}{k}$.', '[[o.b1A]]')
T.mc('c1', 'A3 3.5', 'Über einen längeren Zeitraum gilt $V(t) = \\frac{[[o.G]]}{1 + [[o.A]] \\cdot e^{-[[o.r]] \\cdot t}}$. Warum nähern sich die Funktionswerte dem Wert [[o.Gt]], und wie groß ist $V([[o.t]])$?',
     'Für $t \\to \\infty$ geht $e^{-r t}$ gegen 0.', '[[o.c1A]]')
V = []
for (c, q), (G, A, r_), t in grid([(93.7, 1.94), (120, 1.75), (80, 2.1), (150, 1.6), (65, 2.3)], [(2608, 20.28, 0.6151), (3500, 25, 0.55), (1800, 15, 0.7), (4200, 30, 0.5)], [8, 6, 10, 5, 7]):
    k = math.log(q)
    td = math.log(2) / k
    Vt = G / (1 + A * math.exp(-r_ * t))
    o = dict(c=dm(c), q=dm(q), k=dm(round(k, 6)), G=eu(G, 0), Gt=et(G, 0), A=dm(A), r=dm(r_), t=t)
    o.update(four('b1', f'Weil $e^{{{dm(round(k, 6))}}} \\approx {dm(q)}$; Verdopplungszeit rund {de(round(td, 3))} Wochen.', [f'Weil $e^{{{dm(round(k, 6))}}} \\approx {dm(q)}$; Verdopplungszeit rund {de(round(math.log(2) / q, 3))} Wochen.',
                                                                                                        f'Weil ${dm(round(k, 6))} \\approx {dm(q)}$ gilt; Verdopplungszeit rund {de(round(td, 3))} Wochen.', f'Weil $e^{{{dm(round(k, 6))}}} \\approx {dm(q)}$; Verdopplungszeit rund {de(round(2 / q, 3))} Wochen.',
                                                                                                        f'Weil $\\ln({dm(round(k, 6))}) \\approx {dm(q)}$; Verdopplungszeit rund {de(round(td, 3))} Wochen.']))
    o.update(four('c1', f'Für $t \\to \\infty$ geht $e^{{-{dm(r_)} t}}$ gegen 0, der Nenner gegen 1; $V({t}) \\approx {eu(round(Vt), 0)}$', [
        f'Für $t \\to \\infty$ geht $e^{{-{dm(r_)} t}}$ gegen 1, der Nenner gegen ${dm(round(1 + A, 2))}$; $V({t}) \\approx {eu(round(Vt), 0)}$', f'Für $t \\to \\infty$ geht $e^{{-{dm(r_)} t}}$ gegen 0, der Nenner gegen 1; $V({t}) \\approx {eu(round(G / (1 + A * math.exp(r_ * t)) + 1), 0)}$',
        f'Für $t \\to \\infty$ geht $e^{{-{dm(r_)} t}}$ gegen 0, der Nenner gegen 1; $V({t}) \\approx {eu(round(G / (1 + A) * math.exp(r_ * t * 0.5)), 0)}$' if G / (1 + A) * math.exp(r_ * t * 0.5) < G else f'Für $t \\to \\infty$ geht $e^{{-{dm(r_)} t}}$ gegen 0, der Nenner gegen 1; $V({t}) \\approx {eu(round(G / (1 + A)), 0)}$',
        f'Für $t \\to \\infty$ wird der Nenner unendlich groß; $V({t}) \\approx {eu(round(Vt), 0)}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Papierproduzent (HAK)
T = Alt('bhs-2015-PT1-A-papierproduzent', 'papierproduzent-bogenelastizitaet-punktelastizitaet-gewinnmaximum', 'Papierproduzent: Bogenelastizität, Punktelastizität und Gewinnmaximum',
        ['teil a', 'elastizitaet', 'preisfunktion', 'gewinnmaximum'], grade=12, diff=2, schools=['HAK'])
T.context = 'Ein Papierproduzent stellt als Monopolist hochwertiges Urkundenpapier her ($x$ in ME, Preise in GE/ME).'
T.mc('b1', 'A1 1.5', 'Die Preisfunktion der Nachfrage lautet $p_N(x) = -[[o.s]] \\cdot x + [[o.p0]]$. Der Preis wird von [[o.pa]] GE/ME auf [[o.pb]] GE/ME gesenkt. Wie groß ist die Bogenelastizität der Nachfrage (bezogen auf die Ausgangswerte)?',
     'Nachfragemengen zu beiden Preisen berechnen; Bogenelastizität $= \\frac{\\Delta x / x_1}{\\Delta p / p_1}$.', '[[o.b1A]]')
T.mc('b2', 'A3 3.9', 'Welche Funktion beschreibt die Punktelastizität der Nachfrage in Abhängigkeit vom Preis $p$ (Nachfrage wie oben)?',
     'Nachfragefunktion $x(p)$ aufstellen; $\\varepsilon(p) = x\'(p) \\cdot \\frac{p}{x(p)}$.', '[[o.b2A]]')
T.mc('d1', 'A4 4.4', 'Warum gilt an der Stelle des Gewinnmaximums „Grenzkosten = Grenzerlös“?',
     'Gewinn $G = E - K$; notwendige Bedingung für ein Maximum.', '[[o.d1A]]')
V = []
for (s, p0), (pa, pb) in grid([(0.1, 6), (0.2, 8), (0.05, 5), (0.25, 10), (0.4, 12)], [(0.8, 0.6), (0.7, 0.5), (0.6, 0.45), (0.5, 0.4), (0.75, 0.55)]):
    pa_, pb_ = round(pa * p0, 2), round(pb * p0, 2)
    xa, xb = (p0 - pa_) / s, (p0 - pb_) / s
    e = ((xb - xa) / xa) / ((pb_ - pa_) / pa_)
    em = ((xb - xa) / ((xa + xb) / 2)) / ((pb_ - pa_) / ((pa_ + pb_) / 2))
    o = dict(s=dm(s), p0=p0, pa=de(pa_), pb=de(pb_))
    o.update(four('b1', f'$\\varepsilon \\approx {r2(e)}$', [f'$\\varepsilon \\approx {r2(1 / e)}$', f'$\\varepsilon \\approx {r2(-e)}$', f'$\\varepsilon \\approx {r2(em)}$' if abs(em - e) > 0.01 else f'$\\varepsilon \\approx {r2(e / 2)}$', f'$\\varepsilon \\approx {r2((xb - xa) / (pb_ - pa_))}$']))
    o.update(four('b2', f'$\\varepsilon(p) = \\frac{{p}}{{p - {p0}}}$', [f'$\\varepsilon(p) = \\frac{{p - {p0}}}{{p}}$', f'$\\varepsilon(p) = \\frac{{p}}{{{p0} - p}}$', f'$\\varepsilon(p) = -{dm(round(1 / s, 2))} \\cdot p$', f'$\\varepsilon(p) = \\frac{{{p0}}}{{p - {p0}}}$']))
    o.update(four('d1', 'Im Gewinnmaximum gilt $G\'(x) = E\'(x) - K\'(x) = 0$, also $E\'(x) = K\'(x)$.', ['Im Gewinnmaximum gilt $G(x) = 0$, also $E(x) = K(x)$.', 'Im Gewinnmaximum gilt $G\'\'(x) = 0$, also $E\'\'(x) = K\'\'(x)$.',
                                                                                                     'Im Gewinnmaximum ist der Erlös maximal, also $E\'(x) = 0$.', 'Im Gewinnmaximum sind die Stückkosten minimal.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Füllstandmessung (BAfEP)
T = Alt('bhs-2015-PT1-A-füllstandmessung', 'fuellstandmessung-zylinder-radius-fuellgraph', 'Füllstandmessung: Füllgraph zweier Zylinder und Radius aus Füllzeit',
        ['teil a', 'zylinder', 'volumen', 'einheiten', 'lineare-funktion'], grade=10, diff=2, schools=['BAFEP'])
T.context = 'Ein Wasserauffanggefäß besteht aus zwei übereinandergestellten, gleich hohen Zylindern mit verschiedenen Radien. Es wird mit konstantem Zufluss von 1 Liter pro Sekunde befüllt.'
T.mc('a1', 'A3 3.2', 'Der untere Zylinder ist [[o.lower]] als der obere. Wie verläuft der Graph der Füllhöhe $h$ in Abhängigkeit von der Zeit?',
     'Bei konstantem Zufluss steigt die Füllhöhe in einem schmäleren Zylinder schneller.', '[[o.a1A]]')
T.mc('c1', ['A2 2.5', 'A1 1.3'], 'Der untere Zylinder wird innerhalb von [[o.t]] Sekunden bis zur Höhe [[o.h]] dm befüllt (Zufluss 1 L/s). Wie groß ist sein Radius?',
     '1 L = 1 dm³; $V = r^2 \\pi \\cdot h$ nach $r$ auflösen.', '[[o.c1A]]')
V = []
for lower, (t, h) in grid(['schmäler', 'breiter'], [(8, 4), (12, 3), (20, 5), (6, 2.5), (15, 6), (10, 2), (18, 4.5), (9, 3.5), (25, 5), (14, 3.5), (30, 6)]):
    r = math.sqrt(t / (math.pi * h))
    ok = ('Zwei Geradenstücke: zuerst steiler, ab halber Höhe flacher.' if lower == 'schmäler' else 'Zwei Geradenstücke: zuerst flacher, ab halber Höhe steiler.')
    wr = ['Zwei Geradenstücke: zuerst flacher, ab halber Höhe steiler.' if lower == 'schmäler' else 'Zwei Geradenstücke: zuerst steiler, ab halber Höhe flacher.', 'Eine Gerade mit konstanter Steigung.', 'Eine nach unten gekrümmte Kurve ohne Knick.', 'Eine nach oben gekrümmte Kurve ohne Knick.']
    o = dict(lower=lower, t=t, h=de(h))
    o.update(four('a1', ok, wr))
    o.update(four('c1', f'rund {de(round(r, 3))} dm', [f'rund {de(round(t / (math.pi * h), 3))} dm', f'rund {de(round(math.sqrt(t / h), 3))} dm', f'rund {de(round(math.sqrt(t / (2 * math.pi * h)), 3))} dm', f'rund {de(round(math.sqrt(t / (math.pi * h)) * 10, 3))} dm']))
    V.append(o)
T.write(V)
