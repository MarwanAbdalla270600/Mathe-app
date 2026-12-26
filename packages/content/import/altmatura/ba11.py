"""Altmatura BHS – Teil A: HAK 2014-PT1 (Studentenfutter, Rollstuhlrampe, Body-Mass-Index, Thermometergrille) und 2015-PT2 Luftdruck – Höhenformel (BAfEP/HAK/HTL).
Diagramm- und Skizzenteile werden weggelassen oder durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, Phi, r0, r1, r2, r3, r4

seed(41111)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bcdf(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


# ---------------------------------------------------------------- Studentenfutter (2014-PT1, HAK)
T = Alt('bhs-2014-PT1-A-die übungsfirma einer tourismusschule möchte selbstgemischtes studentenfutter an', 'studentenfutter-mischungsrechnung-mittelwert-normalverteilung', 'Studentenfutter: Mischungsrechnung, gewichtetes Mittel und Normalverteilung',
        ['teil a', 'gleichungssystem', 'mischungsrechnung', 'mittelwert', 'normalverteilung'], grade=11, diff=2, schools=['HAK'])
T.context = 'Die Übungsfirma einer Tourismusschule möchte selbstgemischtes Studentenfutter an Schülerinnen und Schüler verkaufen.'
T.mc('a1', 'A2 2.7', 'Es werden [[o.M]] kg einer Mischung aus Rosinen (€ [[o.pr]]/kg), Mandeln (€ [[o.pm]]/kg) und Walnüssen (€ [[o.pw]]/kg) hergestellt; Rosinen und Mandeln haben den gleichen Massenanteil. 1 kg der Mischung soll in der Herstellung € [[o.pz]] kosten. Wie viele Kilogramm jeder Sorte werden benötigt?',
     'Ansatz: $r + m + w = [[o.M]]$, $r = m$, $[[o.pr]] r + [[o.pm]] m + [[o.pw]] w = [[o.pz]] \\cdot [[o.M]]$.', '[[o.a1A]]')
T.mc('b1', 'A5 5.2', 'In einer Umfrage gaben [[o.n1]] Personen an, € [[o.q1]] pro Packung zu bezahlen, [[o.n2]] Personen € [[o.q2]] und [[o.n3]] Personen € [[o.q3]]. Wie berechnet man das arithmetische Mittel der Preise, und wie groß ist es?',
     'Gewichtetes Mittel: jeden Preis mit seiner Häufigkeit multiplizieren, addieren und durch die Gesamtanzahl dividieren.', '[[o.b1A]]')
T.mc('c1', 'A5 5.6', 'Die Füllmenge der Packungen ist normalverteilt mit $\\mu = [[o.mu]]$ g und $\\sigma = [[o.sg]]$ g. Wie groß ist die Wahrscheinlichkeit, dass eine Packung weniger als [[o.g]] g enthält?',
     '$P(X < g) = \\Phi(\\frac{g - \\mu}{\\sigma})$.', '[[o.c1A]]')
V = []
for (M, pr, pm, pw, pz), (n1, q1, n2, q2, n3, q3), (mu, sg, g) in grid([(80, 6, 12, 14, 10), (60, 5, 11, 13, 9), (100, 7, 13, 15, 11), (90, 4, 10, 16, 10), (50, 6, 14, 12, 11)],
                                                                    [(356, 1.2, 123, 1.5, 41, 2), (210, 1, 150, 1.4, 60, 1.8), (180, 1.5, 95, 2, 30, 2.5), (260, 0.9, 140, 1.2, 75, 1.6), (120, 1.3, 110, 1.7, 45, 2.2)], [(100, 5, 96), (150, 6, 141), (200, 8, 190), (125, 4, 120), (80, 3, 77)]):
    # r = m, 2r + w = M, (pr+pm) r + pw w = pz M
    r = (pw * M - pz * M) / (2 * pw - pr - pm)
    w = M - 2 * r
    if r <= 0 or w <= 0:
        continue
    mean = (n1 * q1 + n2 * q2 + n3 * q3) / (n1 + n2 + n3)
    pc = Phi((g - mu) / sg)
    o = dict(M=M, pr=pr, pm=pm, pw=pw, pz=pz, n1=n1, q1=f'{q1:.2f}'.replace('.', ','), n2=n2, q2=f'{q2:.2f}'.replace('.', ','), n3=n3, q3=f'{q3:.2f}'.replace('.', ','), mu=mu, sg=sg, g=g)
    o.update(four('a1', f'je {de(round(r, 2))} kg Rosinen und Mandeln, {de(round(w, 2))} kg Walnüsse', [f'je {de(round(M / 3, 2))} kg Rosinen, Mandeln und Walnüsse', f'je {de(round(w / 2, 2))} kg Rosinen und Mandeln, {de(round(M - w, 2))} kg Walnüsse',
                                                                                                    f'je {de(round(w, 2))} kg Rosinen und Mandeln, {de(round(M - 2 * w, 2))} kg Walnüsse' if M - 2 * w > 0 else f'je {de(round(r + 5, 2))} kg Rosinen und Mandeln, {de(round(w - 10, 2))} kg Walnüsse',
                                                                                                    f'je {de(round((pw - pz) * M / (pw - pr), 2))} kg Rosinen und Mandeln, {de(round(M - 2 * (pw - pz) * M / (pw - pr), 2))} kg Walnüsse' if M - 2 * (pw - pz) * M / (pw - pr) > 0 else f'je {de(round(r - 5, 2))} kg Rosinen und Mandeln, {de(round(w + 10, 2))} kg Walnüsse']))
    o.update(four('b1', f'Summe der Produkte „Preis · Anzahl“ durch die Gesamtanzahl {n1 + n2 + n3}; rund € {de(round(mean, 2))}', [f'Summe der drei Preise durch 3; rund € {de(round((q1 + q2 + q3) / 3, 2))}',
                                                                                                                         f'Summe der Produkte „Preis · Anzahl“ durch 3; rund € {de(round((n1 * q1 + n2 * q2 + n3 * q3) / 3, 2))}', f'Der Preis mit der größten Anzahl; € {(q1 if n1 >= max(n2, n3) else q2):.2f}'.replace('.', ','),
                                                                                                                         f'Summe der Anzahlen durch die Summe der Preise; rund € {de(round((n1 + n2 + n3) / (q1 + q2 + q3), 2))}']))
    o.update(four('c1', f'$\\approx {r4(pc)}$', [f'$\\approx {r4(1 - pc)}$', f'$\\approx {r4(Phi((g - mu) / sg / 2))}$', f'$\\approx {r4(Phi((mu - g) / sg) - 0.5)}$', f'$\\approx {r4(Phi((g - mu) / sg ** 2))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Rollstuhlrampe (2014-PT1, HAK)
T = Alt('bhs-2014-PT1-A-ein hotel muss zusätzlich zur normalen treppe eine rampe für rollstühle einbauen', 'rollstuhlrampe-steigung-prozent-winkel-binomial', 'Rollstuhlrampe: Steigung in Prozent, Rampenlänge und Binomialverteilung',
        ['teil a', 'steigung-prozent', 'trigonometrie', 'binomialverteilung'], grade=11, diff=2, schools=['HAK'])
T.context = 'Ein Hotel muss zusätzlich zur normalen Treppe eine Rampe für Rollstühle einbauen.'
T.mc('a1', 'A2 2.12', 'Die Rampe darf nicht steiler als [[o.p]] % sein. Wie groß ist der maximal erlaubte Steigungswinkel, und welche Strecke legt man mit dem Rollstuhl mindestens zurück, um [[o.h]] cm Höhenunterschied zu überwinden?',
     'Steigung = $\\tan(\\alpha)$; zurückgelegt wird die schräge Strecke: $s = \\frac{h}{\\sin(\\alpha)}$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Warum ändert sich der Steigungswinkel einer Rampe nicht, wenn horizontaler und vertikaler Abstand beide [[o.ftxt]] werden?',
     'Der Steigungswinkel hängt nur vom Verhältnis der beiden Abstände ab.', '[[o.b1A]]')
T.mc('c1', 'A5 5.5', '[[o.q]] % aller Gäste sind mit einem Rollstuhl unterwegs. Wie groß ist die Wahrscheinlichkeit, dass unter [[o.n]] Gästen mehr als [[o.k]] Rollstuhlfahrer/innen sind?',
     '$P(X > [[o.k]]) = 1 - P(X \\leq [[o.k]])$.', '[[o.c1A]]')
V = []
for (p, h), ftxt, (q, n, k) in grid([(6.5, 45), (6, 50), (5, 36), (8, 60), (7, 42)], ['verdoppelt', 'verdreifacht', 'halbiert', 'verzehnfacht'], [(2, 50, 2), (3, 40, 1), (1.5, 80, 2), (4, 30, 3), (2.5, 60, 3)]):
    al = math.degrees(math.atan(p / 100))
    s = h / 100 / math.sin(math.radians(al))
    o = dict(p=de(p), h=h, ftxt=ftxt, q=de(q), n=n, k=k)
    o.update(four('a1', f'$\\alpha \\approx {r2(al)}°$; mindestens rund {de(round(s, 2))} m', [f'$\\alpha \\approx {r2(p * 0.9)}°$; mindestens rund {de(round(h / 100 / math.sin(math.radians(p * 0.9)), 2))} m', f'$\\alpha \\approx {r2(al)}°$; mindestens rund {de(round(h / 100 / math.tan(math.radians(al)), 2))} m' if abs(h / 100 / math.tan(math.radians(al)) - s) > 0.005 else f'$\\alpha \\approx {r2(al)}°$; mindestens rund {de(round(s * 0.9, 2))} m',
                                                                                         f'$\\alpha \\approx {r2(math.degrees(math.asin(p / 100)))}°$; mindestens rund {de(round(h / 100 / (p / 100), 2))} m', f'$\\alpha \\approx {r2(al)}°$; mindestens rund {de(round(h / 100 * math.sin(math.radians(al)), 4))} m']))
    o.update(four('b1', 'Der Tangens des Steigungswinkels ist der Quotient aus vertikalem und horizontalem Abstand; dieser Quotient bleibt gleich.', [
        'Der Steigungswinkel hängt nur vom vertikalen Abstand ab.', 'Der Steigungswinkel hängt nur von der Länge der Rampe ab.', 'Der Steigungswinkel ändert sich doch, er wird ebenfalls ' + ftxt + '.', 'Weil Winkel nie von Längen abhängen.']))
    P = 1 - bcdf(n, q / 100, k)
    o.update(four('c1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - bcdf(n, q / 100, k - 1))}$', f'$\\approx {r4(bcdf(n, q / 100, k))}$', f'$\\approx {r4(math.comb(n, k + 1) * (q / 100) ** (k + 1) * (1 - q / 100) ** (n - k - 1))}$', f'$\\approx {r4(1 - bcdf(n, q / 100, k + 1))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Body-Mass-Index (2014-PT1, HAK)
T = Alt('bhs-2014-PT1-A-der body mass index ist eine maßzahl für die bewertung der masse eines menschen in', 'body-mass-index-formel-prozent-indirekte-proportionalitaet', 'Body-Mass-Index: Formel, prozentuelle Änderung und Graph',
        ['teil a', 'formel', 'prozent', 'potenzfunktion'], grade=10, diff=2, schools=['HAK'])
T.context = 'Der Body-Mass-Index ist $\\mathrm{BMI} = \\frac{m}{l^2}$ ($m$ … Masse in kg, $l$ … Körpergröße in m).'
T.mc('a1', 'A2 2.6', 'Ein Kind ist [[o.age]] Jahre alt, [[o.m]] kg schwer und [[o.l]] cm groß. Für seine Altersgruppe liegt das obere Quartil des BMI bei [[o.p75]] kg/m². Liegt sein BMI im oberen Viertel?',
     'Größe in m umrechnen, BMI berechnen und mit dem oberen Quartil vergleichen.', '[[o.a1A]]')
T.mc('b1', ['A2 2.6', 'A1 1.5'], '[[o.g]] ist um [[o.p]] % größer als [[o.f]], beide sind gleich schwer ($m$ … Masse, $l$ … Größe von [[o.f]]). Welche Formel gilt für den BMI von [[o.g]], und um wie viel Prozent ist er kleiner als der von [[o.f]]?',
     'Größe von [[o.g]]: $[[o.fac]] \\cdot l$; quadrieren!', '[[o.b1A]]')
T.mc('c1', 'A3 3.3', 'Bei fester Masse $m$ beschreibt $g(l) = \\frac{m}{l^2}$ die Abhängigkeit des BMI von der Körpergröße ($l > 0$). Welche Aussage über den Graphen von $g$ ist richtig?',
     '$g$ ist eine Potenzfunktion mit negativem Exponenten.', '[[o.c1A]]')
V = []
for (age, m, l, p75), (g, f, p), cs in grid([(3, 16, 97, 16.8), (5, 19, 110, 16.2), (8, 30, 128, 17.9), (10, 38, 140, 19.4), (4, 18, 104, 16.4)], [('Georg', 'Fritz', 10), ('Lena', 'Mia', 5), ('Tom', 'Jan', 8), ('Eva', 'Ida', 12), ('Ali', 'Ben', 15)],
                                                  ['fall', 'asym', 'nozero']):
    bmi = m / (l / 100) ** 2
    fac = 1 + p / 100
    dec = (1 - 1 / fac ** 2) * 100
    o = dict(age=age, m=m, l=l, p75=de(p75), g=g, f=f, p=p, fac=dm(fac))
    ans = 'Ja' if bmi > p75 else 'Nein'
    o.update(four('a1', f'{ans}, der BMI beträgt rund {de(round(bmi, 1))} kg/m².', [f'{"Nein" if ans == "Ja" else "Ja"}, der BMI beträgt rund {de(round(bmi, 1))} kg/m².', f'{"Ja" if m / (l / 100) > p75 else "Nein"}, der BMI beträgt rund {de(round(m / (l / 100), 1))} kg/m².',
                                                                                    f'{"Ja" if m / l ** 2 > p75 else "Nein"}, der BMI beträgt rund {de(round(m / l ** 2, 4))} kg/m².', f'{"Ja" if (l / 100) ** 2 / m * 1000 > p75 else "Nein"}, der BMI beträgt rund {de(round((l / 100) ** 2 / m * 1000, 1))} kg/m².']))
    o.update(four('b1', f'$\\mathrm{{BMI}}_{{{g[0]}}} = \\frac{{m}}{{({dm(fac)} \\cdot l)^2}}$; um rund {de(round(dec, 2))} %', [f'$\\mathrm{{BMI}}_{{{g[0]}}} = \\frac{{m}}{{{dm(fac)} \\cdot l^2}}$; um rund {de(round((1 - 1 / fac) * 100, 2))} %',
                                                                                                                f'$\\mathrm{{BMI}}_{{{g[0]}}} = \\frac{{m}}{{({dm(fac)} \\cdot l)^2}}$; um {p} %', f'$\\mathrm{{BMI}}_{{{g[0]}}} = \\frac{{m}}{{({dm(fac)} \\cdot l)^2}}$; um rund {de(round((fac ** 2 - 1) * 100, 2))} %',
                                                                                                                f'$\\mathrm{{BMI}}_{{{g[0]}}} = \\frac{{{dm(fac)} \\cdot m}}{{l^2}}$; um rund {de(round(dec, 2))} %']))
    tr = {'fall': 'Der Graph ist für $l > 0$ streng monoton fallend.', 'asym': 'Für $l \\to \\infty$ nähert sich der Graph der $l$-Achse.', 'nozero': 'Der Graph hat keine Nullstelle.'}[cs]
    fl = ['Der Graph ist eine fallende Gerade.', 'Der Graph ist für $l > 0$ streng monoton steigend.', 'Der Graph schneidet die $g$-Achse im Punkt $(0 \\mid m)$.', 'Verdoppelt sich $l$, so halbiert sich $g(l)$.', 'Der Graph hat bei $l = 1$ eine Nullstelle.']
    o.update(four('c1', tr, fl))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Thermometergrille (2014-PT1, HAK)
T = Alt('bhs-2014-PT1-A-in den usa gibt es eine grillenart die ihre zirp rate abhängig von der temperatur verändert', 'thermometergrille-lineares-modell-steigung-umkehrung', 'Thermometergrille: lineares Modell zwischen Zirprate und Temperatur',
        ['teil a', 'lineare-funktion', 'steigung', 'interpretation'], grade=9, diff=1, schools=['HAK'])
T.context = 'Eine Grillenart zirpt umso öfter, je wärmer es ist (Thermometergrille). Temperaturen werden in °F angegeben.'
T.mc('a1', 'A3 3.2', 'Bei [[o.T1]] °F zirpt eine Grille [[o.N1]]-mal pro Minute, bei [[o.T2]] °F [[o.N2]]-mal pro Minute. Welche lineare Funktion beschreibt die Temperatur $T$ in Abhängigkeit von der Anzahl $N$ der Zirpgeräusche pro Minute, und was bedeutet ihre Steigung?',
     'Steigung $k = \\frac{T_1 - T_2}{N_1 - N_2}$; dann $d$ durch Einsetzen.', '[[o.a1A]]')
T.mc('b1', 'A3 3.2', 'Wie oft zirpt die Grille nach diesem Modell durchschnittlich in 15 Sekunden bei [[o.Tq]] °F?',
     '$T(N) = [[o.Tq]]$ nach $N$ (pro Minute) auflösen und durch 4 dividieren.', '[[o.b1A]]')
V = []
for (T1, N1, T2, N2), dTq in grid([(75, 140, 65, 100), (80, 160, 60, 80), (70, 120, 55, 60), (85, 172, 65, 92), (78, 150, 58, 70)], [-3, 2, 5, -6, 1]):
    k = (T1 - T2) / (N1 - N2)
    d = T1 - k * N1
    Tq = T2 + 5 + dTq
    Nq = (Tq - d) / k
    o = dict(T1=T1, N1=N1, T2=T2, N2=N2, Tq=Tq)
    o.update(four('a1', f'$T(N) = {r3(k)} \\cdot N + {r2(d)}$; pro zusätzlichem Zirpen pro Minute steigt die Temperatur um {de(round(k, 3))} °F.', [
        f'$T(N) = {r3(1 / k)} \\cdot N + {r2(T1 - N1 / k)}$; pro zusätzlichem Zirpen pro Minute steigt die Temperatur um {de(round(1 / k, 3))} °F.', f'$T(N) = {r3(k)} \\cdot N + {r2(d)}$; pro °F zirpt die Grille {de(round(k, 3))}-mal öfter pro Minute.',
        f'$T(N) = {r3(k)} \\cdot N + {r2(d + 10)}$; pro zusätzlichem Zirpen pro Minute steigt die Temperatur um {de(round(k, 3))} °F.', f'$T(N) = {r3(k)} \\cdot N$; pro zusätzlichem Zirpen pro Minute steigt die Temperatur um {de(round(k, 3))} °F.']))
    o.update(four('b1', f'rund {de(round(Nq / 4, 1))}-mal', [f'rund {de(round(Nq, 1))}-mal', f'rund {de(round(Nq / 15, 1))}-mal', f'rund {de(round((k * Tq + d) / 4, 1))}-mal', f'rund {de(round(Nq / 2, 1))}-mal']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Luftdruck – Höhenformel (2015-PT2, BAfEP/HAK/HTL)
T = Alt('bhs-2015-PT2-A-luftdruck höhenformel', 'luftdruck-hoehenformel-halbwertshoehe-lineare-modelle', 'Luftdruck – Höhenformel: exponentielles und lineare Modelle',
        ['teil a', 'exponentialfunktion', 'halbwertszeit', 'lineare-funktion', 'interpolation'], grade=10, diff=2, schools=['BAFEP', 'HAK', 'HTL'])
T.context = 'Der Luftdruck nimmt mit zunehmender Seehöhe $h$ (in m) ab ($p$ in hPa).'
T.mc('a1', ['A3 3.5', 'A2 2.10'], 'Nach der barometrischen Höhenformel gilt $p(h) = p_0 \\cdot e^{-\\frac{h}{[[o.H]]}}$. Was ist $p_0$, und in welcher Seehöhe beträgt der Luftdruck genau die Hälfte von $p_0$?',
     '$p(0)$ berechnen; $e^{-h/[[o.H]]} = \\frac{1}{2}$ nach $h$ auflösen.', '[[o.a1A]]')
T.mc('b1', 'A3 3.2', 'Ein vereinfachtes Modell nimmt eine konstante Abnahme um [[o.dp]] hPa pro 100 Höhenmeter an; auf Meeresniveau beträgt der Luftdruck [[o.p0]] hPa. Welche Gleichung hat $f$?',
     'Abnahme pro Meter: [[o.dp]] : 100.', '[[o.b1A]]')
T.mc('c1', 'A3 3.2', 'Gemessen wurden [[o.p1]] hPa in [[o.h1]] m und [[o.p2]] hPa in [[o.h2]] m Seehöhe. Welcher Luftdruck ergibt sich mit einem linearen Modell in [[o.h]] m Seehöhe?',
     'Steigung aus den beiden Messpunkten; vom Punkt in [[o.h1]] m aus weiterrechnen.', '[[o.c1A]]')
V = []
for H, (dp, p0), (h1, p1, h2, p2, h) in grid([7991, 8000, 8400, 7700, 8200], [(10, 1013), (12, 1013), (11, 1015), (9, 1010), (10, 1020)], [(990, 1040, 1980, 930, 1300), (500, 955, 1500, 845, 1100), (800, 925, 2000, 790, 1450), (1200, 880, 2400, 760, 1700), (300, 980, 1600, 840, 900)]):
    hh = H * math.log(2)
    k = (p2 - p1) / (h2 - h1)
    ph = p1 + k * (h - h1)
    o = dict(H=H, dp=dp, p0=p0, h1=h1, p1=p1, h2=h2, p2=p2, h=h)
    o.update(four('a1', f'$p_0 = p(0)$ ist der Luftdruck auf Meeresniveau; in rund {et(round(hh), 0)} m Seehöhe.', [f'$p_0 = p(0)$ ist der Luftdruck auf Meeresniveau; in rund {et(round(H / 2), 0)} m Seehöhe.',
                                                                                                      f'$p_0$ ist der Luftdruck in {et(H, 0)} m Seehöhe; in rund {et(round(hh), 0)} m Seehöhe.', f'$p_0 = p(0)$ ist der Luftdruck auf Meeresniveau; in rund {et(round(H * math.log10(2)), 0)} m Seehöhe.',
                                                                                                      f'$p_0 = p(0)$ ist der Luftdruck auf Meeresniveau; in rund {et(round(H * 2), 0)} m Seehöhe.']))
    o.update(four('b1', f'$f(h) = {p0} - {dm(dp / 100)} \\cdot h$', [f'$f(h) = {p0} - {dp} \\cdot h$', f'$f(h) = {p0} \\cdot {dm(1 - dp / 100)}^h$', f'$f(h) = {p0} + {dm(dp / 100)} \\cdot h$', f'$f(h) = {dm(dp / 100)} \\cdot h - {p0}$']))
    o.update(four('c1', f'rund {de(round(ph, 1))} hPa', [f'rund {de(round(p1 + k * h, 1))} hPa', f'rund {de(round((p1 + p2) / 2, 1))} hPa', f'rund {de(round(p1 - k * (h - h1), 1))} hPa', f'rund {de(round(p0 - dp / 100 * h, 1))} hPa' if abs(p0 - dp / 100 * h - ph) > 0.1 else f'rund {de(round(ph + 10, 1))} hPa']))
    V.append(o)
T.write(V)
