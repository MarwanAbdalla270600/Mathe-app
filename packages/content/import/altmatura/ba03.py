"""Altmatura BHS – Teil A (alle Cluster) 2018: Wahlmöglichkeiten beim Fliegen (PT1), Pauschalreisen, Impfen und Auffrischen (PT2),
Treppenlift, Kurvenfahrt, Medikamentenabbau (PT3). Zeichen- und Ableseteile werden durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(40303)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bincdf(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


# ---------------------------------------------------------------- Wahlmöglichkeiten beim Fliegen (2018-PT1)
T = Alt('bhs-2018-PT1-A-wahlmöglichkeiten beim fliegen', 'fliegen-baumdiagramm-fensterplatz-mindestens-einer', 'Wahlmöglichkeiten beim Fliegen: Baumdiagramm und „mindestens einer“',
        ['teil a', 'baumdiagramm', 'totale-wahrscheinlichkeit', 'gegenwahrscheinlichkeit'], grade=11, diff=2)
T.context = 'Beim Buchen eines Fluges kann man zwischen Economy Class und Business Class sowie zwischen Fensterplatz, Gangplatz und Mittelplatz wählen.'
T.mc('a1', 'A5 5.4', 'Erfahrungsgemäß wählen [[o.pE]] % der Fluggäste die Economy Class, die übrigen die Business Class. In der Business Class wünschen sich [[o.fB]] % einen Fensterplatz, in der Economy Class [[o.fE]] %. Mit welcher Wahrscheinlichkeit wünscht sich ein zufällig ausgewählter Fluggast einen Fensterplatz?',
     'Baumdiagramm: Produkte entlang der Pfade bilden und die Pfade mit „Fensterplatz“ addieren.', '[[o.a1A]]')
T.mc('b1', 'A5 5.4', 'Ein Fluggast wählt unabhängig von den anderen mit der Wahrscheinlichkeit $p$ das vegetarische Gericht. Die Wahrscheinlichkeit, dass [[o.ev]] der insgesamt $n$ Fluggäste das vegetarische Gericht [[o.verb]], beträgt [[o.P]] %. Welche Gleichung beschreibt diesen Zusammenhang?',
     '„Keiner“: $(1 - p)^n$; „alle“: $p^n$; „mindestens einer“ ist das Gegenereignis von „keiner“.', '[[o.b1A]]')
V = []
for (pE, fB, fE), (ev, verb, kind), P in grid([(90, 80, 75), (85, 70, 60), (80, 75, 55), (92, 65, 70), (88, 90, 50)],
                                            [('mindestens einer', 'wählt', 'min'), ('keiner', 'wählt', 'none'), ('alle', 'wählen', 'all'), ('nicht alle', 'wählen', 'notall')], [99, 95, 90, 2, 5]):
    pB = 100 - pE
    pf = (pE * fE + pB * fB) / 1e4
    Pd = dm(P / 100)
    Qd = dm(1 - P / 100)
    forms = {'min': f'$1 - (1 - p)^n = {Pd}$', 'none': f'$(1 - p)^n = {Pd}$', 'all': f'$p^n = {Pd}$', 'notall': f'$1 - p^n = {Pd}$'}
    wrong = [v for k, v in forms.items() if k != kind] + [f'$1 - (1 - p)^n = {Qd}$', f'$1 - p \\cdot n = {Pd}$']
    o = dict(pE=pE, fB=fB, fE=fE, ev=ev, verb=verb, P=P)
    o.update(four('a1', f'${r4(pf)}$', [f'${r4((fB + fE) / 200)}$', f'${r4(pE * fE / 1e4)}$', f'${r4(fB * fE / 1e4)}$', f'${r4((pE * fB + pB * fE) / 1e4)}$']))
    o.update(four('b1', forms[kind], wrong))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pauschalreisen (2018-PT2)
T = Alt('bhs-2018-PT2-A-pauschalreisen', 'pauschalreisen-binomial-ueberbuchung-gewinnformel', 'Pauschalreisen: Binomialverteilung, Überbuchung und Gewinnformel',
        ['teil a', 'binomialverteilung', 'ueberbuchung', 'formel'], grade=12, diff=2)
T.context = 'Ein Reisebüro vermittelt Plätze für Pauschalreisen. Vermittelte Plätze werden unabhängig voneinander mit einer bestimmten Wahrscheinlichkeit nicht in Anspruch genommen.'
T.mc('a1', 'A5 5.5', 'Alle [[o.N]] verfügbaren Plätze werden vermittelt; jeder wird mit [[o.q]] % Wahrscheinlichkeit nicht in Anspruch genommen. Wie groß ist die Wahrscheinlichkeit, dass höchstens [[o.k]] Plätze nicht in Anspruch genommen werden?',
     'Binomialverteilung mit $n = [[o.N]]$, $p = [[o.qd]]$: $P(X \\leq [[o.k]])$.', '[[o.a1A]]')
T.mc('a2', 'A5 5.5', 'Welches Ereignis hat die Wahrscheinlichkeit $\\binom{[[o.N]]}{[[o.j]]} \\cdot [[o.qd]]^{[[o.j]]} \\cdot [[o.pd]]^{[[o.Nj]]}$ (Situation wie oben)?',
     '$\\binom{n}{k} p^k (1 - p)^{n - k}$: genau $k$ „Erfolge“; hier ist der „Erfolg“ ein nicht in Anspruch genommener Platz.', '[[o.a2A]]')
T.mc('b1', 'A5 5.5', 'Es werden [[o.M]] Plätze vermittelt, obwohl nur [[o.N]] zur Verfügung stehen (Wahrscheinlichkeit für Nichtinanspruchnahme jeweils [[o.q]] %). Mit welcher Wahrscheinlichkeit reichen die Plätze nicht aus?',
     'Die Plätze reichen nicht, wenn weniger als [[o.ex]] vermittelte Plätze nicht in Anspruch genommen werden.', '[[o.b1A]]')
T.mc('c1', 'A2 2.6', 'Für jeden gebuchten Platz erzielt das Reisebüro einen Gewinn von $a$ Euro, für jeden der [[o.N]] Plätze, der nicht gebucht wird, einen Verlust von [[o.L]] Euro. Bei einem Termin werden nur $x$ Plätze gebucht, der Gesamtgewinn beträgt $G$ Euro. Wie berechnet man $x$ aus $a$ und $G$?',
     'Ansatz: $G = a \\cdot x - [[o.L]] \\cdot ([[o.N]] - x)$, dann nach $x$ umformen.', '[[o.c1A]]')
V = []
for (N, q, k), (ex, j), L in grid([(100, 5, 4), (80, 4, 2), (120, 6, 5), (150, 3, 3), (90, 8, 6)], [(2, 5), (3, 3), (4, 4), (5, 6)], [120, 80, 150, 95]):
    p = q / 100
    M = N + ex
    o = dict(N=N, q=q, k=k, qd=dm(p), pd=dm(1 - p), j=j, Nj=N - j, M=M, ex=ex, L=L)
    o.update(four('a1', f'$\\approx {r4(bincdf(N, p, k))}$', [f'$\\approx {r4(bincdf(N, p, k - 1))}$', f'$\\approx {r4(1 - bincdf(N, p, k))}$', f'$\\approx {r4(math.comb(N, k) * p ** k * (1 - p) ** (N - k))}$', f'$\\approx {r4(bincdf(N, 1 - p, k))}$' if bincdf(N, 1 - p, k) > 5e-5 else f'$\\approx {r4(bincdf(N, p, k + 1))}$']))
    o.update(four('a2', f'Genau {j} der {N} vermittelten Plätze werden nicht in Anspruch genommen.', [f'Höchstens {j} der {N} vermittelten Plätze werden nicht in Anspruch genommen.', f'Genau {j} der {N} vermittelten Plätze werden in Anspruch genommen.',
                                                                                                 f'Mindestens {j} der {N} vermittelten Plätze werden nicht in Anspruch genommen.', f'Der {j}. vermittelte Platz ist der erste, der nicht in Anspruch genommen wird.']))
    o.update(four('b1', f'$\\approx {r4(bincdf(M, p, ex - 1))}$', [f'$\\approx {r4(bincdf(M, p, ex))}$', f'$\\approx {r4(1 - bincdf(M, p, ex - 1))}$', f'$\\approx {r4(bincdf(N, p, ex - 1))}$', f'$\\approx {r4(math.comb(M, ex) * p ** ex * (1 - p) ** (M - ex))}$']))
    o.update(four('c1', f'$x = \\frac{{G + {L * N}}}{{a + {L}}}$', [f'$x = \\frac{{G - {L * N}}}{{a - {L}}}$', f'$x = \\frac{{G + {L * N}}}{{a - {L}}}$', f'$x = \\frac{{G}}{{a}} + {L}$', f'$x = \\frac{{G + {L}}}{{a + {L}}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Impfen und Auffrischen (2018-PT2)
T = Alt('bhs-2018-PT2-A-impfen und auffrischen', 'impfen-antikoerper-exponentielle-abnahme-halbwertszeit', 'Impfen und Auffrischen: exponentielle Abnahme des Antikörperwerts',
        ['teil a', 'exponentialfunktion', 'prozentuelle-abnahme', 'halbwertszeit'], grade=10, diff=2)
T.context = 'Mithilfe des Antikörperwerts (in IE/L) wird bestimmt, ob nach einer Impfung ausreichender Impfschutz besteht ($t$ in Jahren).'
T.mc('a1', ['A3 3.5', 'A2 2.10'], 'Bei [[o.who]] wurde unmittelbar nach einer Impfung ein Antikörperwert von [[o.A0]] IE/L gemessen. Er nimmt pro Jahr um [[o.r]] % in Bezug auf das Vorjahr ab. Unter [[o.L]] IE/L besteht kein Impfschutz mehr. Welche Funktion beschreibt den Antikörperwert, und nach welcher Zeit endet der Impfschutz?',
     'Abnahme um $r$ %: Faktor $1 - \\frac{r}{100}$ pro Jahr. Gleichung $A(t) = [[o.L]]$ mit Logarithmus lösen.', '[[o.a1A]]')
T.mc('b1', 'A3 3.5', 'Bei [[o.who2]] sinkt der Antikörperwert exponentiell von [[o.B0]] IE/L auf [[o.B1]] IE/L in [[o.tb]] Jahren. [[o.who3]] hat unmittelbar nach der Impfung [[o.C0]] IE/L, der Wert sinkt mit derselben Halbwertszeit. Wie groß ist die Halbwertszeit, und welchen Wert hat [[o.who3]] nach [[o.tc]] Jahren?',
     'Halbwertszeit aus $\\frac{B_1}{B_0} = (\\frac{1}{2})^{t / T_{1/2}}$; dann $C(t) = C_0 \\cdot (\\frac{1}{2})^{t / T_{1/2}}$.', '[[o.b1A]]')
V = []
for (who, A0, r, L), (who2, B0, B1, tb, who3, C0, tc) in grid([('Anna', 110, 20, 10), ('Ben', 150, 15, 12), ('Clara', 90, 25, 8), ('David', 200, 10, 20), ('Ella', 130, 18, 15)],
                                                              [('Bernhard', 100, 25, 4, 'Sandra', 80, 3), ('Felix', 120, 30, 6, 'Gina', 60, 2), ('Hanna', 90, 45, 2, 'Ivo', 70, 5), ('Jonas', 160, 20, 9, 'Kim', 100, 4), ('Lena', 80, 10, 6, 'Mo', 120, 3)]):
    a = 1 - r / 100
    t = math.log(L / A0) / math.log(a)
    th = tb * math.log(0.5) / math.log(B1 / B0)
    cv = C0 * 0.5 ** (tc / th)
    o = dict(who=who, A0=A0, r=r, L=L, who2=who2, B0=B0, B1=B1, tb=tb, who3=who3, C0=C0, tc=tc)
    o.update(four('a1', f'$A(t) = {A0} \\cdot {dm(a)}^t$; nach rund {de(round(t, 1))} Jahren', [f'$A(t) = {A0} \\cdot {dm(r / 100)}^t$; nach rund {de(round(math.log(L / A0) / math.log(r / 100), 1))} Jahren',
                                                                                                f'$A(t) = {A0} - {dm(A0 * r / 100)} \\cdot t$; nach rund {de(round((A0 - L) / (A0 * r / 100), 1))} Jahren', f'$A(t) = {A0} \\cdot {dm(a)}^t$; nach rund {de(round(math.log(A0 / L) / math.log(1 + r / 100), 1))} Jahren',
                                                                                                f'$A(t) = {A0} \\cdot {dm(1 + r / 100)}^t$; nach rund {de(round(t / 2, 1))} Jahren']))
    o.update(four('b1', f'$T_{{1/2}} \\approx {r2(th)}$ Jahre; rund {de(round(cv, 1))} IE/L', [f'$T_{{1/2}} \\approx {r2(th)}$ Jahre; rund {de(round(C0 * 0.5 ** (tc * th), 1))} IE/L' if th != 1 else f'$T_{{1/2}} \\approx {r2(th)}$ Jahre; rund {de(round(C0 / 2, 1))} IE/L',
                                                                                         f'$T_{{1/2}} \\approx {r2(tb * B1 / B0 * 2)}$ Jahre; rund {de(round(C0 * 0.5 ** (tc / (tb * B1 / B0 * 2)), 1))} IE/L' if abs(tb * B1 / B0 * 2 - th) > 0.05 else f'$T_{{1/2}} \\approx {r2(th / 2)}$ Jahre; rund {de(round(C0 * 0.25 ** (tc / th), 1))} IE/L',
                                                                                         f'$T_{{1/2}} \\approx {r2(th)}$ Jahre; rund {de(round(max(C0 - (B0 - B1) / tb * tc, C0 * 0.5 ** (tc / th) * 1.5), 1))} IE/L', f'$T_{{1/2}} \\approx {r2(tb / 2)}$ Jahre; rund {de(round(C0 * 0.5 ** (tc / (tb / 2)), 1))} IE/L']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Treppenlift (2018-PT3)
T = Alt('bhs-2018-PT3-A-treppenlift', 'treppenlift-schienenlaenge-steigung-kostenvergleich', 'Treppenlift: Schienenlänge, Steigung in Prozent und Kostenvergleich',
        ['teil a', 'pythagoras', 'steigung-prozent', 'lineare-funktion', 'kostenvergleich'], grade=10, diff=2)
T.context = 'Ein Treppenlift erleichtert das Überwinden einer Treppe.'
T.mc('a1', ['A2 2.5', 'A3 3.2'], 'Eine geradlinige Treppe hat [[o.n]] Stufen. Stufenhöhe $h$ und Stufentiefe $t$ stehen im Verhältnis $h : t = [[o.rh]] : [[o.rt]]$. Die Führungsschiene liegt direkt auf den Stufenkanten auf. Welche Funktion beschreibt die Länge $l$ der Schiene in Abhängigkeit von der Stufentiefe $t$?',
     'Pro Stufe ist die Schiene die Hypotenuse eines rechtwinkeligen Dreiecks mit den Katheten $h = \\frac{[[o.rh]]}{[[o.rt]]} t$ und $t$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.12', 'Ein Treppenlift kann eine Steigung von [[o.p]] % überwinden. Was bedeutet das, und welchem Steigungswinkel entspricht das?',
     'Steigung in Prozent = Höhenunterschied : horizontale Entfernung · 100 %; Winkel $= \\arctan(\\frac{p}{100})$.', '[[o.b1A]]')
T.mc('c1', 'A3 3.8', 'Angebot 1: Kauf um € [[o.P]]. Angebot 2: Einmalzahlung € [[o.E]] und monatliche Miete € [[o.m]] (Zinsen bleiben unberücksichtigt). Der Lift wird [[o.Y]] Jahre benötigt. Welches Angebot ist günstiger?',
     'Kosten nach $x$ Monaten: $K_1(x) = [[o.P]]$, $K_2(x) = [[o.E]] + [[o.m]] \\cdot x$; für $x = 12 \\cdot [[o.Y]]$ vergleichen.', '[[o.c1A]]')
V = []
for (n, rh, rt), p, (P, E, m, Y) in grid([(11, 3, 4), (13, 5, 12), (14, 7, 24), (12, 3, 4), (15, 5, 12), (10, 8, 15)], [200, 150, 120, 80, 250],
                                       [(9480, 300, 60, 10), (8400, 500, 70, 8), (7200, 400, 50, 12), (10500, 250, 85, 10), (6900, 600, 45, 11)]):
    hyp = math.hypot(rh, rt)
    f = hyp / rt
    ang = math.degrees(math.atan(p / 100))
    K2 = E + m * 12 * Y
    o = dict(n=n, rh=rh, rt=rt, p=p, P=et(P, 0), E=E, m=m, Y=Y)
    fs = r4(f)
    o.update(four('a1', f'$l(t) = {n} \\cdot \\frac{{{int(hyp) if hyp == int(hyp) else r3(hyp)}}}{{{rt}}} \\cdot t \\approx {r3(n * f)} \\cdot t$', [
        f'$l(t) = {n} \\cdot t$', f'$l(t) = {n} \\cdot \\frac{{{rh + rt}}}{{{rt}}} \\cdot t \\approx {r3(n * (rh + rt) / rt)} \\cdot t$',
        f'$l(t) = {n - 1} \\cdot \\frac{{{int(hyp) if hyp == int(hyp) else r3(hyp)}}}{{{rt}}} \\cdot t \\approx {r3((n - 1) * f)} \\cdot t$', f'$l(t) = {n} \\cdot \\frac{{{int(hyp) if hyp == int(hyp) else r3(hyp)}}}{{{rh}}} \\cdot t \\approx {r3(n * hyp / rh)} \\cdot t$']))
    o.update(four('b1', f'Auf 1 m horizontale Entfernung steigt der Lift um {de(p / 100)} m; Steigungswinkel rund ${r1(ang)}°$.', [
        f'Auf 1 m horizontale Entfernung steigt der Lift um {de(p / 100)} m; Steigungswinkel rund ${r1(p * 0.9)}°$.' if p * 0.9 < 90 else f'Auf 1 m horizontale Entfernung steigt der Lift um {de(p / 100)} m; Steigungswinkel rund ${r1(p / 100 * 45)}°$.',
        f'Auf 1 m Fahrstrecke steigt der Lift um {de(p / 100)} m; Steigungswinkel rund ${r1(math.degrees(math.asin(min(p / 100, 1))))}°$.' if p < 100 else f'Auf {de(p / 100)} m horizontale Entfernung steigt der Lift um 1 m; Steigungswinkel rund ${r1(90 - ang)}°$.',
        f'Auf 1 m horizontale Entfernung steigt der Lift um {de(p / 100)} m; Steigungswinkel rund ${r1(90 - ang)}°$.', f'Der Steigungswinkel beträgt ${dm(p)}°$ bzw. ${r1(p - 180)}°$.' if p > 180 else f'Der Steigungswinkel beträgt rund ${r1(p * 0.45)}°$, da 100 % einem Winkel von 45° entspricht und linear umgerechnet wird.']))
    if K2 == P:
        continue
    better = 2 if K2 < P else 1
    o.update(four('c1', f'Angebot {better}: Angebot 2 kostet in {Y} Jahren € {et(K2, 0)}, Angebot 1 € {et(P, 0)}.', [
        f'Angebot {3 - better}: Angebot 2 kostet in {Y} Jahren € {et(K2, 0)}, Angebot 1 € {et(P, 0)}.', f'Angebot {1 if E + m * Y < P else 2}: Angebot 2 kostet in {Y} Jahren € {et(E + m * Y, 0)}, Angebot 1 € {et(P, 0)}.',
        f'Angebot {1 if m * 12 * Y < P else 2}: Angebot 2 kostet in {Y} Jahren € {et(m * 12 * Y, 0)}, Angebot 1 € {et(P, 0)}.' if (1 if m * 12 * Y < P else 2) != better else f'Angebot {3 - better}: Angebot 2 kostet in {Y} Jahren € {et(m * 12 * Y, 0)}, Angebot 1 € {et(P, 0)}.',
        f'Angebot {better}: Angebot 2 kostet in {Y} Jahren € {et(K2 - E * 2 + 1000, 0)}, Angebot 1 € {et(P, 0)}.' if False else f'Beide Angebote kosten in {Y} Jahren gleich viel.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kurvenfahrt (2018-PT3)
T = Alt('bhs-2018-PT3-A-kurvenfahrt', 'kurvenfahrt-fliehkraft-formel-abhaengigkeit-prozent', 'Kurvenfahrt: Abhängigkeiten in der Fliehkraftformel',
        ['teil a', 'formel', 'indirekte-proportionalitaet', 'prozent'], grade=10, diff=1)
T.context = 'Ein Motorradfahrer durchfährt eine kreisförmige Kurve. Für den Betrag der Fliehkraft gilt $F = \\frac{m \\cdot v^2}{r}$ ($F$ in N, $m$ in kg, $v$ in m/s, $r$ in m).'
T.mc('a1', 'A2 2.6', 'Wie ändert sich $F$, wenn der Fahrer die Kurve mit [[o.vtxt]] Geschwindigkeit durchfährt (alles andere bleibt gleich)?',
     '$F$ ist proportional zu $v^2$: Faktor $k$ bei $v$ bewirkt Faktor $k^2$ bei $F$.', '[[o.a1A]]')
T.mc('b1', 'A2 2.6', 'Für $v = [[o.v]]$ m/s und $m = [[o.m]]$ kg wird der Radius von [[o.r1]] m auf [[o.r2]] m verringert. Wie ändert sich $F$?',
     '$F$ ist indirekt proportional zu $r$; berechnen Sie $F$ für beide Radien.', '[[o.b1A]]')
T.mc('c1', 'A1 1.5', 'Die Masse mit vollem Tank beträgt [[o.M1]] kg, mit fast leerem Tank [[o.M2]] kg ($r$ und $v$ gleich). Um wie viel Prozent ist $F$ bei fast leerem Tank kleiner?',
     '$F$ ist proportional zu $m$: prozentuelle Änderung von $m$ bezogen auf den vollen Tank.', '[[o.c1A]]')
V = []
for (vtxt, k), (v, m, r1_, r2_), (M1, M2) in grid([('doppelter', 2), ('dreifacher', 3), ('halber', 0.5), ('1,5-facher', 1.5), ('vierfacher', 4)],
                                                  [(20, 380, 80, 40), (15, 300, 60, 20), (25, 420, 100, 50), (18, 350, 90, 30), (22, 400, 120, 40)], [(380, 362), (300, 285), (420, 398), (350, 336), (410, 389)]):
    F1, F2 = m * v * v / r1_, m * v * v / r2_
    kk = k * k
    def fac(x):
        return de(x) if x >= 1 else ('ein Viertel' if x == 0.25 else de(x))
    ch = (f'$F$ wird {fac(kk)}-mal so groß.' if kk > 1 else f'$F$ sinkt auf ein Viertel.')
    o = dict(vtxt=vtxt, v=v, m=m, r1=r1_, r2=r2_, M1=M1, M2=M2)
    wr = [f'$F$ wird {de(k)}-mal so groß.' if k > 1 else '$F$ sinkt auf die Hälfte.', f'$F$ wird {de(2 * k)}-mal so groß.' if k > 1 else '$F$ verdoppelt sich.',
          f'$F$ wird {de(kk * kk)}-mal so groß.' if k > 1 else '$F$ sinkt auf ein Sechzehntel.', '$F$ bleibt gleich, da sich $r$ nicht ändert.']
    o.update(four('a1', ch, wr))
    o.update(four('b1', f'$F$ steigt von rund {et(round(F1), 0)} N auf rund {et(round(F2), 0)} N, also auf das {de(round(r1_ / r2_, 2))}-Fache.', [
        f'$F$ sinkt von rund {et(round(F1), 0)} N auf rund {et(round(m * v * v / r1_ * r2_ / r1_), 0)} N, also auf das {de(round(r2_ / r1_, 2))}-Fache.',
        f'$F$ steigt von rund {et(round(F1), 0)} N auf rund {et(round(F1 * (r1_ / r2_) ** 2), 0)} N, also auf das {de(round((r1_ / r2_) ** 2, 2))}-Fache.',
        f'$F$ steigt von rund {et(round(m * v / r1_), 0)} N auf rund {et(round(m * v / r2_), 0)} N, also auf das {de(round(r1_ / r2_, 2))}-Fache.',
        f'$F$ steigt von rund {et(round(F1), 0)} N auf rund {et(round(F1 + (r1_ - r2_) * m / 10), 0)} N.']))
    o.update(four('c1', f'um rund {de(round((M1 - M2) / M1 * 100, 2))} %', [f'um rund {de(round((M1 - M2) / M2 * 100, 2))} %', f'um rund {de(round(M2 / M1 * 100, 2))} %', f'um rund {de(round(((M1 / M2) ** 2 - 1) * 100, 2))} %', f'um rund {de(round((1 - (M2 / M1) ** 2) * 100, 2))} %']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Medikamentenabbau (2018-PT3)
T = Alt('bhs-2018-PT3-A-medikamentenabbau', 'medikamentenabbau-zwei-einnahmen-wirkdauer', 'Medikamentenabbau: wiederholte Einnahme und Wirkdauer',
        ['teil a', 'exponentialfunktion', 'halbwertszeit', 'exponentialgleichung'], grade=10, diff=2)
T.context = 'Ein Medikament gegen Bluthochdruck wird im Körper exponentiell abgebaut. Der Wirkstoff geht nach der Einnahme einer Tablette sofort ins Blut über.'
T.mc('a1', 'A3 3.5', 'Eine Tablette enthält [[o.D]] mg Wirkstoff, die Halbwertszeit beträgt [[o.T]] h. Ein Patient nimmt um 7 Uhr und um [[o.t2]] Uhr jeweils eine Tablette. Wie viel Wirkstoff ist unmittelbar nach der zweiten Einnahme und 24 Stunden nach der ersten Einnahme im Körper?',
     'Bis zur zweiten Einnahme vergehen [[o.dt]] h = [[o.nh]] Halbwertszeiten; danach kommen [[o.D]] mg dazu und die Summe wird weiter abgebaut.', '[[o.a1A]]')
T.mc('b1', 'A3 3.5', 'Warum kann der Wirkstoff bei einmaliger Einnahme nach diesem Modell nach 24 Stunden nicht vollständig aus dem Körper verschwunden sein?',
     'Was passiert mit $N_0 \\cdot (\\frac{1}{2})^{t/T}$ für wachsendes $t$?', '[[o.b1A]]')
T.mc('c1', ['A3 3.5', 'A2 2.10'], 'Ein anderer Patient nimmt einmalig [[o.z]] Tabletten zu je [[o.D]] mg ein (Halbwertszeit [[o.T]] h). Das Medikament wirkt bei einer Mindestmenge von [[o.M]] mg. Wie lange wirkt es?',
     '$[[o.z]] \\cdot [[o.D]] \\cdot (\\frac{1}{2})^{t / [[o.T]]} = [[o.M]]$ nach $t$ auflösen.', '[[o.c1A]]')
V = []
for (D, T_), (t2,), (z, M) in grid([(240, 3), (200, 4), (160, 2), (300, 6), (120, 3)], [(19,), (15,), (13,), (17,)], [(2, 50), (1, 30), (3, 40), (2, 25), (1, 15)]):
    dt = t2 - 7
    nh = dt / T_
    a2 = D * 0.5 ** nh + D
    a24 = a2 * 0.5 ** ((24 - dt) / T_)
    tc = T_ * math.log2(z * D / M)
    o = dict(D=D, T=T_, t2=t2, dt=dt, nh=de(round(nh, 2)), z=z, M=M)
    o.update(four('a1', f'rund {de(round(a2, 1))} mg bzw. rund {de(round(a24, 1))} mg', [f'rund {de(round(2 * D, 1))} mg bzw. rund {de(round(2 * D * 0.5 ** ((24 - dt) / T_), 1))} mg', f'rund {de(round(a2, 1))} mg bzw. rund {de(round(a2 * 0.5 ** (24 / T_), 1))} mg',
                                                                                      f'rund {de(round(D * 0.5 ** nh, 1))} mg bzw. rund {de(round(D * 0.5 ** (24 / T_), 1))} mg', f'rund {de(round(D - D / 2 * nh / 2 + D, 1))} mg bzw. rund {de(round(a2 / 2, 1))} mg']))
    o.update(four('b1', 'Bei exponentieller Abnahme wird die Menge in jeder Halbwertszeit nur halbiert; sie nähert sich 0, erreicht 0 aber nie.', [
        f'Nach 24 Stunden sind erst {de(round(24 / T_, 2))} Halbwertszeiten vergangen; vollständig abgebaut ist der Wirkstoff erst nach {2 * round(24 / T_)} Halbwertszeiten.',
        'Bei exponentieller Abnahme wird pro Stunde immer dieselbe Menge abgebaut, daher bleibt ein Rest.', f'Der Wirkstoff ist nach 24 Stunden vollständig abgebaut, da $24 > {T_}$.', 'Der Körper baut den Wirkstoff erst ab, wenn die Mindestmenge unterschritten ist.']))
    o.update(four('c1', f'rund {de(round(tc, 2))} h', [f'rund {de(round(T_ * math.log2(D / M), 2))} h' if D != M else 'rund 0 h', f'rund {de(round(T_ * z * D / M / 2, 2))} h', f'rund {de(round(math.log(z * D / M) * T_ / 2, 2))} h', f'rund {de(round(T_ * math.log10(z * D / M), 2))} h', f'rund {de(round(T_ * math.log2(z * D / M) / 2, 2))} h']))
    V.append(o)
T.write(V)
