"""Altmatura BHS – Teil A (alle Cluster) 2016: Teilchenbeschleuniger, Marathon (2016-PT2), Vernetzte Welt, Hausbau (2016-PT3).
Grafikteile werden durch Formeln bzw. Angaben im Text ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, r0, r1, r2, r3, r4

seed(40101)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def ms(minutes):
    s = round(minutes * 60)
    return f'{s // 60}:{s % 60:02d}'


# ---------------------------------------------------------------- A4 Teilchenbeschleuniger (2016-PT2)
T = Alt('bhs-2016-PT2-A-teilchenbeschleuniger', 'teilchenbeschleuniger-formel-binomial-massstab', 'Teilchenbeschleuniger: Umlauflänge, Binomialverteilung und Größenverhältnisse',
        ['teil a', 'formel', 'binomialverteilung', 'zehnerpotenzen', 'volumen'], grade=11, diff=2)
T.context = 'In einem Teilchenbeschleuniger werden elektrisch geladene Teilchen auf hohe Geschwindigkeiten beschleunigt.'
T.mc('a1', 'A2 2.6', 'Die Teilchen machen in einer Sekunde $a$ Umläufe im ringförmigen Tunnel und legen in dieser Zeit rund $[[o.s]]$ m zurück. Mit welcher Formel berechnet man die Länge $u$ eines Umlaufs in Kilometern?',
     'Gesamtstrecke durch die Anzahl der Umläufe dividieren und von m in km umrechnen (1 km = 1000 m).', '[[o.a1A]]')
T.mc('b1', 'A5 5.5', 'Bei einer Kollision entsteht mit [[o.p]] % Wahrscheinlichkeit ein Teilchen eines bestimmten Typs. Welches Ereignis $E$ hat die Wahrscheinlichkeit $P(E) = \\binom{[[o.n]]}{[[o.k]]} \\cdot [[o.pd]]^{[[o.k]]} \\cdot (1 - [[o.pd]])^{[[o.nk]]}$, und wie viele solche Teilchen entstehen im Mittel bei [[o.N]] Kollisionen?',
     'Binomialverteilung: $\\binom{n}{k} p^k (1 - p)^{n - k}$ ist die Wahrscheinlichkeit für genau $k$ Erfolge bei $n$ Versuchen; Erwartungswert $n \\cdot p$.', '[[o.b1A]]')
T.mc('c1', ['A1 1.2', 'A2 2.5'], 'In einer Broschüre steht: „Hätte ein Atomkern [[o.dk]] Durchmesser, so wäre der Durchmesser des gesamten Atoms [[o.da]].“ (Kern und Atom werden als Kugeln angenommen.) Wie groß ist der Durchmesser eines Atoms, wenn der Kern $10^{[[o.e]]}$ m Durchmesser hat, und welchen Anteil am Atomvolumen hat der Kern?',
     'Das Verhältnis der Durchmesser bleibt gleich. Volumina verhalten sich wie die dritten Potenzen der Durchmesser.', '[[o.c1A]]')
V = []
for (s_txt, s), (p, n, k, N), (dk, da, ratio_e), e in grid([('3 \\cdot 10^8', 3e8), ('2{,}9 \\cdot 10^8', 2.9e8), ('2{,}99 \\cdot 10^8', 2.99e8)],
                                                          [(3.4, 500, 2, 1000), (2.5, 400, 3, 2000), (4.2, 300, 5, 1500), (1.8, 600, 4, 5000), (5.5, 200, 1, 800)],
                                                          [('1 cm', '100 m', 4), ('1 mm', '10 m', 4), ('1 cm', '1 km', 5), ('2 mm', '20 m', 4)], [-14, -15, -13]):
    sk = s_txt.replace('10^8', '10^5')
    pd = dm(p / 100)
    o = dict(s=s_txt, p=de(p), n=n, k=k, pd=pd, nk=n - k, N=et(N, 0), dk=dk, da=da, e=e)
    o.update(four('a1', f'$u = \\frac{{{sk}}}{{a}}$', [f'$u = \\frac{{{s_txt}}}{{a}}$', f'$u = {sk} \\cdot a$', f'$u = \\frac{{a}}{{{sk}}}$', f'$u = \\frac{{{s_txt.replace("10^8", "10^{11}")}}}{{a}}$']))
    o.update(four('b1', f'Bei {n} Kollisionen entstehen genau {k} solche Teilchen; im Mittel {de(round(N * p / 100, 2))} Teilchen.',
                  [f'Bei {n} Kollisionen entstehen mindestens {k} solche Teilchen; im Mittel {de(round(N * p / 100, 2))} Teilchen.', f'Bei {n} Kollisionen entstehen genau {k} solche Teilchen; im Mittel {de(round(n * p / 100, 2))} Teilchen.' if n != N else f'Bei {n} Kollisionen entstehen genau {k} solche Teilchen; im Mittel {de(round(N * p / 1000, 2))} Teilchen.',
                   f'Bei {n} Kollisionen entstehen höchstens {k} solche Teilchen; im Mittel {de(round(N * p / 100, 2))} Teilchen.', f'Bei {n} Kollisionen entstehen genau {n - k} solche Teilchen; im Mittel {de(round(N * (1 - p / 100), 2))} Teilchen.']))
    ea = e + ratio_e
    vol = 3 * ratio_e
    o.update(four('c1', f'$10^{{{ea}}}$ m; der Kern hat $10^{{{-vol}}}$ des Atomvolumens, das sind $10^{{{2 - vol}}}\\,\\%$.',
                  [f'$10^{{{ea}}}$ m; der Kern hat $10^{{{-ratio_e}}}$ des Atomvolumens, das sind $10^{{{2 - ratio_e}}}\\,\\%$.', f'$10^{{{e - ratio_e}}}$ m; der Kern hat $10^{{{-vol}}}$ des Atomvolumens, das sind $10^{{{2 - vol}}}\\,\\%$.',
                   f'$10^{{{ea}}}$ m; der Kern hat $10^{{{-2 * ratio_e}}}$ des Atomvolumens, das sind $10^{{{2 - 2 * ratio_e}}}\\,\\%$.', f'$10^{{{e * ratio_e}}}$ m; der Kern hat $10^{{{-vol}}}$ des Atomvolumens, das sind $10^{{{2 - vol}}}\\,\\%$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- A5 Marathon (2016-PT2)
T = Alt('bhs-2016-PT2-A-marathon', 'marathon-pace-wartezeit-geschwindigkeit-integral', 'Marathon: Pace, Wartezeit und Geschwindigkeitsfunktion',
        ['teil a', 'einheiten', 'geschwindigkeit', 'lineare-funktion', 'integral'], grade=11, diff=2)
T.context = 'Die Streckenlänge eines Marathons beträgt 42,195 km.'
T.mc('a1', 'A1 1.3', 'Die Pace ist die für einen Kilometer benötigte Zeit in der Schreibweise „Minuten:Sekunden“. [[o.who]] lief einen Marathon in [[o.h]] Stunden, [[o.m]] Minuten und [[o.s]] Sekunden. Wie groß war die mittlere Pace?',
     'Gesamtzeit in Minuten umrechnen, durch 42,195 dividieren und den Nachkommaanteil in Sekunden umrechnen.', '[[o.a1A]]')
T.mc('b1', 'A2 2.6', '[[o.p1]] und [[o.p2]] starten gleichzeitig. [[o.p1]] läuft die Marathonstrecke mit einer mittleren Geschwindigkeit von [[o.v1]] km/h, [[o.p2]] mit [[o.v2]] km/h. Wie lange muss [[o.p1]] im Ziel auf [[o.p2]] warten?',
     'Laufzeit = Strecke : Geschwindigkeit; Differenz der beiden Laufzeiten bilden und in Minuten umrechnen.', '[[o.b1A]]')
T.mc('c1', ['A3 3.2', 'A4 4.5'], 'Die Geschwindigkeit einer Läuferin wird durch die lineare Funktion $v$ beschrieben ($t$ in h, $v(t)$ in km/h) mit $v(0) = [[o.va]]$ und $v([[o.t1]]) = [[o.vb]]$. Wie groß ist die Steigung von $v$, und was bedeutet $b$ in $\\int_0^b v(t)\\,\\mathrm{d}t = 42{,}195$?',
     'Steigung = Änderung von $v$ : Änderung von $t$. Das Integral der Geschwindigkeit ist der zurückgelegte Weg.', '[[o.c1A]]')
V = []
for (who, h, m, s), (p1, p2, v1, v2), (va, t1, vb) in grid([('Paula Radcliffe', 2, 15, 25), ('Eliud Kipchoge', 2, 1, 9), ('Eine Hobbyläuferin', 3, 48, 10), ('Ein Hobbyläufer', 4, 5, 30), ('Eine Vereinsläuferin', 3, 12, 40)],
                                                           [('Max', 'Franz', 14, 12), ('Lea', 'Ida', 13, 11), ('Tom', 'Ben', 15, 12), ('Eva', 'Mia', 12, 10), ('Ali', 'Sam', 16, 13)],
                                                           [(15, 3, 12), (14, 3, 11), (16, 4, 12), (13, 2, 12), (12, 4, 10)]):
    tot = h * 60 + m + s / 60
    pace = tot / 42.195
    wait = (42.195 / v2 - 42.195 / v1) * 60
    k = (vb - va) / t1
    o = dict(who=who, h=h, m=m, s=s, p1=p1, p2=p2, v1=v1, v2=v2, va=va, t1=t1, vb=vb)
    o.update(four('a1', f'Pace {ms(pace)}', [f'Pace {ms(pace * 1.6)}' if False else f'Pace {int(pace)}:{round((pace % 1) * 100):02d}', f'Pace {ms(42.195 / tot * 60)}', f'Pace {ms(pace + 1)}', f'Pace {ms(tot / 42)}' if ms(tot / 42) != ms(pace) else f'Pace {ms(pace - 0.5)}']))
    o.update(four('b1', f'rund {de(round(wait, 1))} Minuten', [f'rund {de(round(wait / 60, 2))} Minuten', f'rund {de(round(42.195 / (v1 - v2) * 60, 1))} Minuten', f'rund {de(round((v1 - v2) * 60 / 42.195, 1))} Minuten', f'rund {de(round(wait * 2, 1))} Minuten']))
    o.update(four('c1', f'Steigung ${r2(k)}$ km/h²; $b$ ist die Zeit in Stunden, die die Läuferin für den Marathon benötigt.',
                  [f'Steigung ${r2(k)}$ km/h²; $b$ ist die Geschwindigkeit in km/h, mit der die Läuferin ins Ziel kommt.', f'Steigung ${r2(-1 / k if k else 1)}$ km/h²; $b$ ist die Zeit in Stunden, die die Läuferin für den Marathon benötigt.',
                   f'Steigung ${r2(k)}$ km/h²; $b$ ist die mittlere Geschwindigkeit in km/h während des Marathons.', f'Steigung ${r2(vb - va)}$ km/h²; $b$ ist die Zeit in Stunden, die die Läuferin für den Marathon benötigt.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- A2 Vernetzte Welt (2016-PT3)
T = Alt('bhs-2016-PT3-A-vernetzte welt', 'vernetzte-welt-exponentialfunktion-verdopplung-ausfall', 'Vernetzte Welt: exponentielles Wachstum, Verdopplung und Ausfallwahrscheinlichkeit',
        ['teil a', 'exponentialfunktion', 'verdopplungszeit', 'gegenwahrscheinlichkeit'], grade=10, diff=2)
T.context = 'Digitale Netzwerke und Technologien entwickeln sich rasant.'
T.mc('a1', 'A3 3.5', 'Zu Beginn des Jahres [[o.y0]] verwendeten [[o.N0]] Millionen Personen ein soziales Netzwerk, zu Beginn des Jahres [[o.y1]] bereits [[o.N1]] Millionen. Die Anzahl nahm exponentiell zu. Welche Gleichung beschreibt $F(t)$ (in Millionen, $t$ in Jahren, $t = 0$ für [[o.y0]])?',
     '$F(t) = F(0) \\cdot a^t$; $a$ aus $F(t_1) = F(0) \\cdot a^{t_1}$ berechnen.', '[[o.a1A]]')
T.mc('b1', 'A3 3.5', 'Nach einer Faustregel verdoppelt sich die Geschwindigkeit von Computerprozessoren alle [[o.dm]] Monate. Jemand behauptet, die Prozessoren seien im Jahr [[o.y3]] etwa [[o.cl]]-mal so schnell wie im Jahr [[o.y2]]. Ist die Behauptung richtig?',
     'Anzahl der Verdopplungen = Zeitspanne : Verdopplungszeit; Faktor $= 2^{\\text{Anzahl}}$.', '[[o.b1A]]')
T.mc('c1', 'A5 5.4', 'Die Bauteile eines elektronischen Systems fallen innerhalb eines Jahres unabhängig voneinander mit [[o.q]] % Wahrscheinlichkeit aus. Das System fällt aus, wenn mindestens 1 Bauteil ausfällt. Mit welcher Wahrscheinlichkeit fällt ein System aus [[o.n]] Bauteilen innerhalb eines Jahres aus?',
     'Gegenereignis: Kein Bauteil fällt aus, Wahrscheinlichkeit $(1 - q)^n$.', '[[o.c1A]]')
V = []
for (y0, N0, y1, N1), (dmn, y2, y3, cl), (q, n) in grid([(2005, 5.5, 2011, 820), (2006, 12, 2012, 900), (2004, 2, 2010, 600), (2008, 100, 2014, 1350), (2007, 50, 2013, 1100)],
                                                        [(18, 2013, 2025, 64), (24, 2010, 2022, 64), (18, 2012, 2021, 32), (18, 2016, 2028, 256), (24, 2008, 2024, 64)], [(2, 10), (1, 25), (3, 8), (0.5, 50), (5, 6)]):
    t1 = y1 - y0
    a = (N1 / N0) ** (1 / t1)
    nd = (y3 - y2) * 12 / dmn
    fac = 2 ** nd
    ok_b = 'Ja, denn ' if abs(fac - cl) < 0.5 else 'Nein, denn '
    pf = 1 - (1 - q / 100) ** n
    o = dict(y0=y0, N0=de(N0), y1=y1, N1=et(N1, 0), dm=dmn, y2=y2, y3=y3, cl=cl, q=de(q), n=n)
    o.update(four('a1', f'$F(t) = {dm(N0)} \\cdot {r4(a)}^t$', [f'$F(t) = {dm(N0)} \\cdot {r4((N1 / N0) ** (1 / (t1 + 1)))}^t$', f'$F(t) = {dm(N0)} + {r2((N1 - N0) / t1)} \\cdot t$', f'$F(t) = {dm(N0)} \\cdot {r4(N1 / N0 / t1)}^t$', f'$F(t) = {et(N1, 0)} \\cdot {r4(1 / a)}^t$']))
    o.update(four('b1', f'{ok_b}in {y3 - y2} Jahren erfolgen {de(round(nd, 2))} Verdopplungen, der Faktor ist $2^{{{dm(round(nd, 2))}}} \\approx {r1(fac)}$.',
                  [('Nein, denn ' if ok_b.startswith('Ja') else 'Ja, denn ') + f'in {y3 - y2} Jahren erfolgen {de(round(nd, 2))} Verdopplungen, der Faktor ist $2^{{{dm(round(nd, 2))}}} \\approx {r1(fac)}$.',
                   f'{"Ja" if 2 * nd == cl else "Nein"}, denn in {y3 - y2} Jahren erfolgen {de(round(nd, 2))} Verdopplungen, der Faktor ist $2 \\cdot {dm(round(nd, 2))} = {r1(2 * nd)}$.',
                   f'{"Ja" if abs(2 ** (y3 - y2) - cl) < 0.5 else "Nein"}, denn in {y3 - y2} Jahren erfolgen {y3 - y2} Verdopplungen, der Faktor ist $2^{{{y3 - y2}}} = {et(2 ** (y3 - y2), 0)}$.']))
    o.update(four('c1', f'$\\approx {r4(pf)}$', [f'$\\approx {r4(n * q / 100)}$', f'$\\approx {r4((q / 100) ** n)}$' if (q / 100) ** n > 1e-4 else f'$\\approx {r4(q / 100)}$', f'$\\approx {r4((1 - q / 100) ** n)}$', f'$\\approx {r4(1 - (q / 100) ** n)}$' if 1 - (q / 100) ** n < 0.99995 else f'$\\approx {r4(1 - (1 - q / 100) ** (n - 1))}$']))
    if all(o.get(k) for k in ('a1A', 'b1A', 'c1A')):
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- A5 Hausbau (2016-PT3)
T = Alt('bhs-2016-PT3-A-hausbau', 'hausbau-dachneigung-kostenvergleich', 'Hausbau: Dachneigung und Kostenvergleich zweier Angebote',
        ['teil a', 'trigonometrie', 'lineare-funktion', 'kostenvergleich'], grade=10, diff=2)
T.context = 'Beim Bau eines Einfamilienhauses werden Dachstuhl und Dacheindeckung geplant.'
T.mc('a1', 'A2 2.12', 'Der Querschnitt eines Dachstuhls ist ein gleichschenkeliges Dreieck mit der Basis $a$ und der Höhe $h$; $\\alpha$ ist der Winkel zwischen Basis und Dachfläche. Mit welcher Formel berechnet man $\\alpha$, und wie groß ist $\\alpha$ für $a = [[o.a]]$ m und $h = [[o.h]]$ cm?',
     'Die Höhe teilt das Dreieck in zwei rechtwinkelige Dreiecke mit den Katheten $\\frac{a}{2}$ und $h$. Einheiten angleichen!', '[[o.a1A]]')
T.mc('b1', ['A3 3.2', 'A3 3.8'], 'Angebot 1 für das Eindecken kostet $K_1(x) = [[o.k1]] \\cdot x + [[o.f1]]$, Angebot 2 kostet € [[o.k2]] je m² Dachfläche plus mengenunabhängige Lieferkosten von € [[o.f2]] ($x$ … Dachfläche in m², Kosten in €). Welches Angebot ist bei [[o.x]] m² günstiger, und ab welcher Dachfläche ist Angebot 2 günstiger?',
     'Stellen Sie $K_2(x)$ auf, setzen Sie $x$ ein und lösen Sie $K_1(x) = K_2(x)$.', '[[o.b1A]]')
V = []
for (a, h), (k1, f1, k2, f2), x in grid([(7, 220), (8, 250), (10, 300), (9, 180), (6, 210), (12, 350)], [(25, 100, 20, 500), (30, 0, 22, 600), (28, 150, 20, 700), (24, 200, 18, 650)], [120, 60, 150, 90]):
    al = math.degrees(math.atan(2 * h / 100 / a))
    xs = (f2 - f1) / (k1 - k2)
    K1, K2 = k1 * x + f1, k2 * x + f2
    better = 'Angebot 1' if K1 < K2 else ('Angebot 2' if K2 < K1 else 'beide gleich')
    if better == 'beide gleich':
        continue
    worse = 'Angebot 2' if better == 'Angebot 1' else 'Angebot 1'
    o = dict(a=a, h=h, k1=k1, f1=f1, k2=k2, f2=f2, x=x)
    o.update(four('a1', f'$\\alpha = \\arctan(\\frac{{2 h}}{{a}})$; $\\alpha \\approx {r2(al)}°$', [f'$\\alpha = \\arctan(\\frac{{h}}{{a}})$; $\\alpha \\approx {r2(math.degrees(math.atan(h / 100 / a)))}°$',
                                                                                              f'$\\alpha = \\arctan(\\frac{{2 h}}{{a}})$; $\\alpha \\approx {r2(math.degrees(math.atan(2 * h / a)))}°$', f'$\\alpha = \\arcsin(\\frac{{2 h}}{{a}})$; $\\alpha \\approx {r2(math.degrees(math.asin(min(1, 2 * h / 100 / a))))}°$',
                                                                                              f'$\\alpha = \\arctan(\\frac{{a}}{{2 h}})$; $\\alpha \\approx {r2(90 - al)}°$']))
    o.update(four('b1', f'{better}; Angebot 2 ist ab rund {de(round(xs, 1))} m² günstiger.', [f'{worse}; Angebot 2 ist ab rund {de(round(xs, 1))} m² günstiger.', f'{better}; Angebot 2 ist ab rund {de(round((f2 + f1) / (k1 - k2), 1))} m² günstiger.',
                                                                                            f'{better}; Angebot 2 ist ab rund {de(round((f2 - f1) / (k1 + k2), 1))} m² günstiger.', f'{better}; Angebot 2 ist bis rund {de(round(xs, 1))} m² günstiger.']))
    V.append(o)
T.write(V)
