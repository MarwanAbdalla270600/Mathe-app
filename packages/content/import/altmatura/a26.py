"""Altmatura AHS, Nebentermin 2 2015 (2015-PT3) – Teil 2 (Aufgaben 1–5). Die Grafik (Pisa b) wird durch die Funktionsgleichung
ersetzt; Markennamen (Aufgabe 5) werden neutral umschrieben."""
import itertools, math, random, statistics, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2026)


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


def binom_gt(n, p, k):
    return 1 - sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


# ---------------------------------------------------------------- 1 Quadratische Gleichungen und ihre Lösungen
T = Alt('ahs-2015-PT3-2-01', 'quadratische-gleichungen-loesungen', 'Quadratische Gleichungen und ihre Lösungen',
        ['typ 2', 'quadratische-gleichung', 'diskriminante', 'nullstelle', 'integral', 'parameter'], grade=11, diff=4, mins=20)
T.context = 'Gegeben sind die Gleichung $x^2 + p x + q = 0$ ($p, q \\in \\mathbb{R}$) und die Funktion $f$ mit $f(x) = x^2 + p x + q$.'
T.mc('a1', 'AG 2.3', 'Lässt sich die Gleichung als $(x - z) \\cdot \\left(x - \\frac{1}{z}\\right) = 0$ schreiben, heißt sie reziprok. Welche Werte haben $p$ und $q$ für $z = [[o.z]]$?',
     'Ausmultiplizieren und vergleichen.', '$p = -\\left(z + \\frac{1}{z}\\right) = [[o.p]]$, $q = z \\cdot \\frac{1}{z} = 1$')
T.mc('a2', 'AG 2.3', 'Für welche $z$ hat die reziproke Gleichung genau eine Lösung, und wo liegen dann die Minimumstellen von $f$?', 'Doppelte Lösung: $z = \\frac{1}{z}$.',
     '$z = 1$: Minimumstelle $x = 1$; $z = -1$: Minimumstelle $x = -1$')
T.mc('b1', 'AG 2.3', 'Für $q = -1$: Welche Lösungen hat $x^2 [[o.pb]] x - 1 = 0$?', 'Kleine Lösungsformel.', '$x_{1,2} = [[o.mp2]] \\pm \\sqrt{[[o.p24]] + 1}$: [[o.b1A]]')
T.mc('b2', 'AG 2.3', 'Warum hat $f(x) = x^2 + p x - 1$ für jedes $p$ eine positive und eine negative Nullstelle?', 'Wo schneidet der Graph die senkrechte Achse?',
     'Der Graph ist eine nach oben offene Parabel durch $(0 \\mid -1)$, also unterhalb der $x$-Achse bei $x = 0$: Links und rechts davon liegt je eine Nullstelle.')
T.mc('c1', 'AN 4.3', 'Für $q = p [[o.cS]]$: Für welches $p$ gilt $\\int_{-1}^{1} f(x)\\,\\mathrm{d}x = [[o.T]]$?', 'Ungerade Anteile fallen weg: $\\int_{-1}^1 x\\,\\mathrm{d}x = 0$.',
     '$\\frac{2}{3} + 2 \\left(p [[o.cS]]\\right) = [[o.T]] \\Rightarrow p = [[o.pc]]$')
T.mc('c2', 'AN 4.3', 'Gilt für dieses $p$, dass $\\int_{-1}^{0} f(x)\\,\\mathrm{d}x = \\int_{0}^{1} f(x)\\,\\mathrm{d}x$?', 'Wann ist der Graph achsensymmetrisch?', '[[o.c2A]]')
V = []
for z, pb, (c, T_) in grid([2, 3, -2, Fr(1, 2), 4, -3, 5, Fr(-1, 2)], [3, -2, 4, 1, -6, 5], [(Fr(-1, 3), -6), (0, 4), (1, -2), (-1, 6), (Fr(-1, 3), 2), (Fr(2, 3), -4)]):
    z = Fr(z)
    p = -(z + 1 / z)
    d = pb * pb / 4 + 1
    x1, x2 = -pb / 2 + math.sqrt(d), -pb / 2 - math.sqrt(d)
    pc = (Fr(T_) - Fr(2, 3) - 2 * Fr(c)) / 2
    cS = f'+ {fr(c)}' if c > 0 else (f'- {fr(-c)}' if c < 0 else '+ 0')
    V.append(dict(z=fr(z), p=fr(p), pb=(f'+ {pb}' if pb > 0 else f'- {-pb}') if abs(pb) != 1 else ('+' if pb > 0 else '-'), mp2=fr(Fr(-pb, 2)), p24=fr(Fr(pb * pb, 4)),
                  cS=cS, T=T_, pc=fr(pc),
                  a1A=f'$p = {fr(p)}$, $q = 1$', a1B=f'$p = {fr(-p)}$, $q = 1$', a1C=f'$p = {fr(p)}$, $q = {fr(z)}$' if z != 1 else '$p = -2$, $q = 2$', a1D=f'$p = {fr(-(z - 1 / z))}$, $q = 1$' if -(z - 1 / z) != p else f'$p = {fr(p - 1)}$, $q = 1$',
                  a2A='$z = \\pm 1$; Minimumstellen $x = 1$ bzw. $x = -1$', a2B='$z = \\pm 1$; Minimumstelle jeweils $x = 0$', a2C='$z = 0$; Minimumstelle $x = 0$', a2D='$z = \\pm 2$; Minimumstellen $x = \\pm \\frac{1}{2}$',
                  b1A=f'$x_1 \\approx {dm(round(x1, 3))}$, $x_2 \\approx {dm(round(x2, 3))}$', b1B=f'$x_1 \\approx {dm(round(-x2, 3))}$, $x_2 \\approx {dm(round(-x1, 3))}$',
                  b1C=f'$x_1 \\approx {dm(round(-pb / 2 + math.sqrt(abs(pb * pb / 4 - 1)), 3))}$, $x_2 \\approx {dm(round(-pb / 2 - math.sqrt(abs(pb * pb / 4 - 1)), 3))}$',
                  b1D=f'$x_1 \\approx {dm(round(-pb + math.sqrt(pb * pb + 1), 3))}$, $x_2 \\approx {dm(round(-pb - math.sqrt(pb * pb + 1), 3))}$',
                  b2A='Parabel nach oben offen, $f(0) = -1 < 0$', b2B='Die Diskriminante ist negativ.', b2C='Der Scheitel liegt immer auf der senkrechten Achse.', b2D='Für $p > 0$ sind beide Nullstellen negativ.',
                  c1A=f'$p = {fr(pc)}$', c1B=f'$p = {fr(Fr(T_) / 2)}$' if Fr(T_) / 2 != pc else f'$p = {fr(pc + 1)}$', c1C=f'$p = {fr(Fr(T_) - Fr(2, 3) - 2 * Fr(c))}$', c1D=f'$p = {fr(-pc)}$' if pc != 0 else '$p = 1$',
                  c2A=('Ja: Für $p = 0$ ist der Graph achsensymmetrisch.' if pc == 0 else f'Nein: Für $p = {fr(pc)} \\neq 0$ ist der Graph nicht achsensymmetrisch zur senkrechten Achse.'),
                  c2B=('Nein: Der Graph ist nie achsensymmetrisch.' if pc == 0 else f'Ja: Für $p = {fr(pc)}$ ist der Graph achsensymmetrisch.'),
                  c2C='Ja, für jedes $p$, weil die Intervalle gleich lang sind.', c2D='Das lässt sich ohne $q$ nicht entscheiden.'))
T.write(V)

# ---------------------------------------------------------------- 2 Design-Center Linz
T = Alt('ahs-2015-PT3-2-02', 'design-center-linz-parabelbogen', 'Design-Center Linz: Parabelbögen und Baukosten',
        ['typ 2', 'quadratische-funktion', 'integral', 'volumen', 'exponentielles-wachstum', 'geometrisches-mittel'], grade=12, diff=3, mins=20)
T.context = ('Die Träger einer Halle lassen sich durch Parabelbögen mit der Spannweite [[o.S]] m und der maximalen Höhe [[o.H]] m beschreiben; die Grundfläche ist ein Rechteck mit [[o.L]] m Länge '
             'und [[o.S]] m Breite. Der Scheitel liegt auf der senkrechten Achse, die Bogenenden auf der $x$-Achse.')
T.mc('a1', 'FA 1.5', 'Welche Gleichung hat die Parabel $f$?', '$f(x) = a x^2 + [[o.H]]$ mit $f([[o.S2]]) = 0$.', '$f(x) = -\\frac{[[o.H]]}{[[o.S22]]} x^2 + [[o.H]]$')
T.mc('a2', 'AN 4.3', 'Was berechnet $[[o.L]] \\cdot 2 \\cdot \\int_0^{[[o.S2]]} f(x)\\,\\mathrm{d}x$, und welchen Wert hat es?', 'Querschnittsfläche mal Länge.',
     'Das umbaute Volumen der Halle: $[[o.L]] \\cdot \\frac{2}{3} \\cdot [[o.S]] \\cdot [[o.H]] = [[o.Vol]]$ m³')
T.mc('b1', 'FA 5.2', 'Die Baukosten betrugen € [[o.K]] Mio. Wie hoch wären sie [[o.n]] Jahre später gewesen, wenn der Baukostenindex [[o.ip]] % pro Jahr beträgt?', 'Exponentielles Wachstum.',
     '$[[o.K]] \\cdot [[o.f]]^{[[o.n]]} \\approx [[o.Kn]]$ Mio. €')
T.mc('b2', 'FA 5.2', 'Der Baukostenindex stieg in fünf Jahren um $3{,}2 \\%$, $2{,}3 \\%$, $2{,}1 \\%$, $1{,}9 \\%$ und $1{,}1 \\%$. Wie berechnet man den durchschnittlichen jährlichen Anstieg korrekt?',
     'Prozentuelle Änderungen werden multipliziert.', '$\\sqrt[5]{1{,}032 \\cdot 1{,}023 \\cdot 1{,}021 \\cdot 1{,}019 \\cdot 1{,}011} \\approx 1{,}02118$, also rund $2{,}12 \\%$ (geometrisches Mittel).')
V = []
for (S, H), L, (K, ip, n) in grid([(72, 13), (60, 12), (80, 15), (90, 10), (64, 16), (50, 10)], [200, 150, 180],
                                  [(66, 3.5, 10), (50, 2.5, 8), (80, 3, 15), (66, 2, 10), (40, 4, 12)]):
    S2 = S // 2
    a = Fr(H, S2 * S2)
    Vol = Fr(L * 2 * S * H, 3)
    Kn = K * (1 + ip / 100) ** n
    V.append(dict(S=S, H=H, L=L, S2=S2, S22=S2 * S2, Vol=dm(round(float(Vol), 1)), K=K, ip=de(ip), n=n, f=dm(round(1 + ip / 100, 3)), Kn=dm(round(Kn, 1)),
                  a1A=f'$f(x) = -{fr(a)} x^2 + {H}$', a1B=f'$f(x) = -{fr(Fr(H, S * S))} x^2 + {H}$', a1C=f'$f(x) = {fr(a)} x^2 - {H}$', a1D=f'$f(x) = -{fr(Fr(H, S2))} x^2 + {H}$',
                  a2A=f'umbautes Volumen: $\\approx {dm(round(float(Vol)))}$ m³', a2B=f'Grundfläche: ${L * S}$ m²', a2C=f'umbautes Volumen: $\\approx {dm(round(float(L * S * H)))}$ m³',
                  a2D=f'Fläche der Frontansicht: $\\approx {dm(round(float(Fr(2 * S * H, 3))))}$ m²',
                  b1A=f'$\\approx {dm(round(Kn, 1))}$ Mio. €', b1B=f'$\\approx {dm(round(K * (1 + ip / 100 * n), 1))}$ Mio. €', b1C=f'$\\approx {dm(round(K * (ip / 100) ** 1 * n + K * 2, 1))}$ Mio. €',
                  b1D=f'$\\approx {dm(round(K * (1 + ip / 100) ** (n - 1), 1))}$ Mio. €',
                  b2A='geometrisches Mittel der Wachstumsfaktoren', b2B='arithmetisches Mittel der Prozentsätze', b2C='Median der Prozentsätze', b2D='Summe der Prozentsätze'))
T.write(V)

# ---------------------------------------------------------------- 3 Schiefer Turm von Pisa
T = Alt('ahs-2015-PT3-2-03', 'freier-fall-pisa', 'Freier Fall (Schiefer Turm von Pisa)', ['typ 2', 'weg-zeit-funktion', 'geschwindigkeit', 'sekante', 'tangente', 'mittelwertsatz'],
        grade=11, diff=2, mins=15)
T.context = 'Die Höhe eines im Vakuum fallenden Körpers wird durch $h(t) = [[o.h0]] - 5t^2$ beschrieben ($h(t)$ in m, $t$ in s).'
T.mc('a1', 'AN 1.3', 'Mit welcher Geschwindigkeit prallt der Körper auf?', '$h(t_1) = 0$, dann $|h\'(t_1)|$.', '$t_1 = [[o.t1]]$ s; $h\'(t) = -10t$, $|h\'([[o.t1]])| = [[o.v]]$ m/s')
T.mc('a2', 'AN 3.3', 'Warum nimmt der Betrag der Geschwindigkeit in $\\lbrack 0; t_1 \\rbrack$ monoton zu?', '$h\'(t) = -10t$.', '$|h\'(t)| = 10t$ wächst mit $t$: gleichmäßig beschleunigte Bewegung.')
T.mc('b1', 'AN 1.3', 'Welche Steigung hat die Sekante durch $(0 \\mid h(0))$ und $([[o.tb]] \\mid h([[o.tb]]))$, und was bedeutet sie?', 'Differenzenquotient.',
     '$\\frac{h([[o.tb]]) - h(0)}{[[o.tb]]} = [[o.k]]$: Die mittlere Geschwindigkeit in $\\lbrack 0; [[o.tb]] \\rbrack$ beträgt $[[o.vm]]$ m/s (nach unten).')
T.mc('b2', 'AN 1.3', 'Die Tangente in $P = (t_P \\mid h(t_P))$ ist parallel zu dieser Sekante. Was gilt für $t_P$?', 'Gleiche Steigung: $h\'(t_P) = [[o.k]]$.',
     '$-10 t_P = [[o.k]] \\Rightarrow t_P = [[o.tp]]$ s: Dort ist die Momentangeschwindigkeit gleich der mittleren Geschwindigkeit in $\\lbrack 0; [[o.tb]] \\rbrack$.')
V = []
for h0, tb in [(h, t) for h in [45, 80, 125, 180, 245, 320, 405, 500] for t in range(2, int(math.sqrt(h / 5)) + 1)]:
    t1 = int(math.sqrt(h0 / 5))
    k = -5 * tb
    tp = tb / 2
    V.append(dict(h0=h0, t1=t1, v=10 * t1, tb=tb, k=k, vm=5 * tb, tp=dm(tp),
                  a1A=f'${10 * t1}$ m/s', a1B=f'${5 * t1}$ m/s', a1C=f'${20 * t1}$ m/s', a1D=f'${2 * h0}$ m/s',
                  a2A='$|h\'(t)| = 10t$ wächst', a2B='$h(t)$ nimmt ab', a2C='$|h\'(t)|$ ist konstant', a2D='$h\'\'(t) = 0$',
                  b1A=f'${k}$: mittlere Geschwindigkeit ${5 * tb}$ m/s', b1B=f'${k}$: Momentangeschwindigkeit bei $t = {tb}$ s',
                  b1C=f'${-10 * tb}$: mittlere Geschwindigkeit ${10 * tb}$ m/s', b1D=f'${-5 * tb * tb}$: zurückgelegter Weg in m',
                  b2A=f'$t_P = {dm(tp)}$ s, Momentan- gleich Durchschnittsgeschwindigkeit', b2B=f'$t_P = {tb}$ s, Körper am Intervallende',
                  b2C=f'$t_P = {dm(tb / 4)}$ s, Viertel des Intervalls', b2D=f'$t_P = {dm(tb * math.sqrt(2) / 2)}$ s, halbe Fallhöhe des Intervalls'))
R.shuffle(V)
V = V[:30]
T.write(V)

# ---------------------------------------------------------------- 4 Reaktionstest
T = Alt('ahs-2015-PT3-2-04', 'reaktionstest-statistik', 'Reaktionstest: Kennzahlen und Binomialverteilung', ['typ 2', 'mittelwert', 'standardabweichung', 'median', 'boxplot', 'binomialverteilung'],
        grade=11, diff=3, mins=20)
T.context = ('Bei einem Reaktionstest werden 20 Muster gezeigt; protokolliert werden die Gesamtzeit $t$ (in s) und die Anzahl $f$ der Fehler. Zehn Durchgänge einer Person:\n\n'
             '| Nr. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n|---|---|---|---|---|---|---|---|---|---|---|\n| $t$ | [[o.ts]] |\n| $f$ | 3 | 2 | 3 | 1 | 5 | 4 | 3 | 2 | 3 | 1 |')
T.mc('a1', 'WS 1.3', 'Wie groß sind das arithmetische Mittel $\\bar t$ und die Standardabweichung $s_t$ der zehn Zeiten?', 'Standardabweichung: Wurzel aus der mittleren quadratischen Abweichung.',
     '$\\bar t = [[o.m]]$ s, $s_t \\approx [[o.s]]$ s')
T.mc('a2', 'WS 1.3', 'Zwei weitere Zeiten $t_{11} \\neq t_{12}$ sollen das Mittel nicht ändern und die Standardabweichung verkleinern. Welche Wahl erfüllt das?', 'Symmetrisch um $\\bar t$, näher als $s_t$.', '[[o.a2A]]')
T.mc('b1', 'WS 1.3', 'Warum beschreibt das arithmetische Mittel diese Daten nicht optimal, und welches Zentralmaß ist besser?', 'Gibt es Ausreißer?', 'Die Ausreißer [[o.out]] verzerren das Mittel nach oben; der Median ist robuster.')
T.mc('b2', 'WS 1.3', 'Für 500 Reaktionszeiten ist das 1. Quartil $22{,}4$ s. Ist „Höchstens 125 Zeiten betragen höchstens $22{,}4$ s“ jedenfalls korrekt?', 'Was ist, wenn mehrere Werte genau $22{,}4$ s betragen?',
     'Nein: Es können mehr als 125 Werte genau $22{,}4$ s betragen; das Quartil schließt das nicht aus.')
T.mc('c1', 'WS 3.2', 'Unter welchen Voraussetzungen ist die Anzahl $H$ der Fehler in einem Durchgang binomialverteilt?', 'Bernoulli-Kette.',
     'Jede der 20 Reaktionen ist richtig oder falsch, die Fehlerwahrscheinlichkeit ist bei jedem Muster gleich, und die Reaktionen sind unabhängig.')
T.mc('c2', 'WS 3.2', 'Wie groß ist $P(H > [[o.k]])$ bei einer Fehlerwahrscheinlichkeit $p = [[o.p]]$?', '$1 - P(H \\le [[o.k]])$ mit $n = 20$.', '$P(H > [[o.k]]) \\approx [[o.P]]$')
DATA = [[22.3, 24.6, 21.8, 23.5, 32.8, 21.7, 22.6, 22.8, 35.4, 22.5], [20.1, 21.4, 30.2, 20.8, 21.9, 20.5, 33.6, 21.2, 20.9, 21.4],
        [25.2, 24.8, 26.1, 37.5, 25.0, 24.6, 25.5, 36.2, 25.3, 24.8]]
V = []
for data, (p, k) in grid(DATA, [(0.15, 2), (0.1, 1), (0.2, 3), (0.05, 1), (0.15, 3), (0.1, 2), (0.25, 4), (0.2, 2)]):
    m = statistics.fmean(data)
    s = statistics.pstdev(data)
    x = round(s / 3, 1)
    out = ', '.join(f'${dm(v)}$' for v in sorted(data) if v > m + 0.8 * s)
    P = binom_gt(20, p, k)
    V.append(dict(ts=' | '.join(f'${dm(v)}$' for v in data), m=dm(round(m, 2)), s=dm(round(s, 2)), out=out, p=dm(p), k=k, P=dm(round(P, 4)),
                  a1A=f'$\\bar t = {dm(round(m, 2))}$ s, $s_t \\approx {dm(round(s, 2))}$ s', a1B=f'$\\bar t = {dm(round(statistics.median(data), 2))}$ s, $s_t \\approx {dm(round(s, 2))}$ s',
                  a1C=f'$\\bar t = {dm(round(m, 2))}$ s, $s_t \\approx {dm(round(s * s, 2))}$ s', a1D=f'$\\bar t = {dm(round(m, 2))}$ s, $s_t \\approx {dm(round(max(data) - min(data), 2))}$ s',
                  a2A=f'$t_{{11}} = {dm(round(m - x, 2))}$, $t_{{12}} = {dm(round(m + x, 2))}$', a2B=f'$t_{{11}} = {dm(round(m - 2 * s, 2))}$, $t_{{12}} = {dm(round(m + 2 * s, 2))}$',
                  a2C=f'$t_{{11}} = {dm(round(m, 2))}$, $t_{{12}} = {dm(round(m + x, 2))}$', a2D=f'$t_{{11}} = {dm(round(m + x, 2))}$, $t_{{12}} = {dm(round(m + 2 * x, 2))}$',
                  b1A='Ausreißer verzerren das Mittel; besser der Median', b1B='Das Mittel ist immer zu klein; besser das Maximum', b1C='Die Daten sind symmetrisch; besser der Modus',
                  b1D='Es gibt zu wenige Daten; besser die Spannweite',
                  b2A='Nein, es können mehr Werte genau $22{,}4$ s betragen.', b2B='Ja, ein Viertel von 500 ist 125.', b2C='Ja, das 1. Quartil teilt die Daten immer genau im Verhältnis $1 : 3$.',
                  b2D='Nein, es sind höchstens 100 Werte.',
                  c1A='nur richtig/falsch, gleiche Fehlerwahrscheinlichkeit, Unabhängigkeit', c1B='gleiche Reaktionszeit bei allen Mustern', c1C='genau ein Fehler pro Durchgang',
                  c1D='normalverteilte Reaktionszeiten',
                  c2A=f'$\\approx {dm(round(P, 4))}$', c2B=f'$\\approx {dm(round(1 - P, 4))}$', c2C=f'$\\approx {dm(round(binom_gt(20, p, k - 1), 4))}$', c2D=f'$\\approx {dm(round(math.comb(20, k + 1) * p ** (k + 1) * (1 - p) ** (19 - k), 4))}$'))
T.write(V)

# ---------------------------------------------------------------- 5 Überraschungseier
T = Alt('ahs-2015-PT3-2-05', 'schokoladeneier-kapsel-oberflaeche', 'Schokoladeneier: Ausschuss und Kapsel-Oberfläche',
        ['typ 2', 'konfidenzintervall', 'extremwertaufgabe', 'zylinder', 'ableitung'], grade=12, diff=4, mins=20)
T.context = ('Ein Hersteller produziert Schokoladeneier (Sollmasse 20 g) mit einer Spielzeugkapsel im Inneren. Eier, deren Masse um mehr als $0{,}5$ g abweicht, sind Ausschuss. '
             'Die Kapsel (Volumen $V = [[o.V]]$ cm³) soll künftig ein Drehzylinder mit Radius $r$ sein; ihre Oberfläche ist $O(r) = 2 r^2 \\pi + \\frac{2V}{r}$ für $r \\in (0; [[o.rm]]]$ (in cm).')
T.mc('a1', 'WS 4.1', 'Von [[o.n]] geprüften Eiern waren [[o.x]] Ausschuss. Welches symmetrische 90-%-Konfidenzintervall ergibt sich für den Ausschussanteil?', '$h \\pm 1{,}645 \\sqrt{\\frac{h(1-h)}{n}}$.',
     '$h = [[o.h]]$: [[o.a1A]]')
T.mc('a2', 'WS 4.1', 'Wie kann man das Intervall bei gleichem Konfidenzniveau schmäler machen?', 'Wovon hängt die Breite ab?', 'Mehr Eier prüfen (größere Stichprobe).')
T.mc('b1', 'AN 3.3', 'Wie groß ist die minimale Oberfläche der zylindrischen Kapsel?', '$O\'(r) = 4 r \\pi - \\frac{2V}{r^2} = 0$.', '$r = \\sqrt[3]{\\frac{V}{2\\pi}} \\approx [[o.r]]$ cm, $O \\approx [[o.O]]$ cm²')
T.mc('b2', 'AN 3.3', 'Warum liegt an dieser Stelle tatsächlich ein Minimum vor?', '$O\'\'(r)$ untersuchen.', '$O\'\'(r) = 4\\pi + \\frac{4V}{r^3} > 0$ für alle $r > 0$.')
V = []
for Vv, (n, x) in grid([36, 30, 40, 25, 33, 28], [(500, 15), (400, 20), (600, 12), (800, 40), (300, 9)]):
    r = (Vv / (2 * math.pi)) ** (1 / 3)
    O = 2 * math.pi * r * r + 2 * Vv / r
    h = x / n
    e = 1.645 * math.sqrt(h * (1 - h) / n)
    iv = lambda a_, b_: f'$\\lbrack {dm(round(a_, 3))}; {dm(round(b_, 3))} \\rbrack$'
    V.append(dict(V=Vv, rm=dm(1.9), n=n, x=x, h=dm(round(h, 3)), r=dm(round(r, 3)), O=dm(round(O, 1)),
                  a1A=iv(h - e, h + e), a1B=iv(h - e * 1.96 / 1.645, h + e * 1.96 / 1.645), a1C=iv(h - e / 1.645, h + e / 1.645), a1D=iv(h - 1.645 * h * (1 - h) / math.sqrt(n), h + 1.645 * h * (1 - h) / math.sqrt(n)),
                  a2A='mehr Eier prüfen', a2B='weniger Eier prüfen', a2C='den Sollwert erhöhen', a2D='die Toleranz von $0{,}5$ g verkleinern',
                  b1A=f'$\\approx {dm(round(O, 1))}$ cm²', b1B=f'$\\approx {dm(round(2 * math.pi * 1.9 ** 2 + 2 * Vv / 1.9, 1))}$ cm²' if abs(2 * math.pi * 1.9 ** 2 + 2 * Vv / 1.9 - O) > 0.1 else f'$\\approx {dm(round(O + 3, 1))}$ cm²',
                  b1C=f'$\\approx {dm(round(2 * math.pi * r * r, 1))}$ cm²', b1D=f'$\\approx {dm(round(2 * Vv / r, 1))}$ cm²',
                  b2A='$O\'\'(r) > 0$ für alle $r > 0$', b2B='$O\'(r) > 0$ für alle $r > 0$', b2C='$O(r) > 0$ für alle $r > 0$', b2D='$O\'\'(r) < 0$ für alle $r > 0$'))
T.write(V)
