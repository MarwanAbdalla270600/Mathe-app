"""Altmatura BHS – Teil A 2023-PT2, Teilaufgaben ohne SRDP-Gegenstück: Lern-App (a, b1), Raucherentwöhnung (a), Burgernomics (a, b3)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, Phi, r0, r1, r2, r3, r4

seed(42732)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Lern-App (a, b1)
T = Alt('bhs-2023-PT2-A-lern app', 'lern-app-multiple-choice-erwartungswert-lernzeit', 'Lern-App: Erwartungswert, Wahrscheinlichkeiten zuordnen und normalverteilte Lernzeit',
        ['teil a', 'binomialverteilung', 'erwartungswert', 'normalverteilung', 'gegenereignis'], grade=11, diff=1)
T.context = 'In einer Lern-App enthält eine zufällig ausgewählte Übung mit der Wahrscheinlichkeit [[o.p]] % Multiple-Choice-Aufgaben.'
T.mc('a1', 'A5 5.4', 'Für ein Arbeitspaket werden [[o.n]] Übungen zufällig ausgewählt. Wie groß ist der Erwartungswert für die Anzahl der Übungen **ohne** Multiple-Choice-Aufgaben?', '$E(X) = n \\cdot p$ – mit der Wahrscheinlichkeit für „ohne“.', '[[o.a1A]]')
T.match('a2', 'A5 5.4', 'Für ein anderes Arbeitspaket werden [[o.m]] Übungen zufällig ausgewählt. Ordnen Sie den beiden Ereignissen jeweils die zugehörige Wahrscheinlichkeit zu.',
        '„Mindestens 1“ ist das Gegenereignis von „keine“.', 'Keine Übung mit Multiple-Choice-Aufgaben: $[[o.qd]]^{[[o.m]]}$; mindestens eine: $1 - [[o.qd]]^{[[o.m]]}$.', nl=2, nr=4)
T.mc('b1', 'A5 5.6', 'Die tägliche Lernzeit von Daniela ist normalverteilt mit $\\mu = [[o.mu]]$ min und $\\sigma = [[o.sg]]$ min. Mit welcher Wahrscheinlichkeit beträgt sie mindestens [[o.x]] min?', '$P(X \\geq [[o.x]]) = 1 - P(X < [[o.x]])$.', '[[o.b1A]]')
V = []
for p, (n, m), (mu, sg, x) in grid([78, 72, 85, 65, 80, 70], [(25, 5), (30, 4), (20, 6), (40, 5)], [(35, 10, 30), (40, 12, 30), (30, 8, 25), (45, 15, 50), (35, 10, 42)]):
    P, q = p / 100, round(1 - p / 100, 2)
    o = dict(p=p, n=n, m=m, qd=dm(q), mu=mu, sg=sg, x=x)
    o.update(four('a1', f'$E(X) = {dm(round(n * q, 2))}$', [f'$E(X) = {dm(round(n * P, 2))}$', f'$E(X) = {dm(round(n * P * q, 3))}$', f'$E(X) = {dm(round(math.sqrt(n * P * q), 3))}$', f'$E(X) = {dm(q)}$']))
    o.update(a2l1=f'Mindestens 1 der {m} Übungen enthält Multiple-Choice-Aufgaben.', a2l2=f'Keine der {m} Übungen enthält Multiple-Choice-Aufgaben.', a2r1=f'$1 - {dm(q)}^{{{m}}}$', a2r2=f'$(1 - {dm(P)})^{{{m}}}$' if (n + mu) % 2 else f'${dm(q)}^{{{m}}}$',
             a2r3=f'$1 - {dm(P)}^{{{m}}}$', a2r4=f'$(1 - {dm(q)})^{{{m}}}$')
    pr = 1 - Phi((x - mu) / sg)
    o.update(four('b1', f'$\\approx {r4(pr)}$', [f'$\\approx {r4(1 - pr)}$', f'$\\approx {r4(1 - Phi((x - mu) / sg ** 2))}$', f'$\\approx {r4(Phi((mu - x) / sg) - Phi((x - mu) / sg))}$' if x < mu else f'$\\approx {r4(Phi((x - mu) / sg) - 0.5)}$',
                                                 f'$\\approx {r4(1 - Phi((x - mu) / (2 * sg)))}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Raucherentwöhnung (a)
T = Alt('bhs-2023-PT2-A-raucherentwöhnung', 'raucherentwoehnung-binomial-ausdruck-genau-k', 'Raucherentwöhnung: Binomialausdruck für „genau k erfolgreich“',
        ['teil a', 'binomialverteilung', 'binomialkoeffizient'], grade=11, diff=1)
T.context = '[[o.n]] Raucher führen unabhängig voneinander eine Entwöhnungskur durch. Die Wahrscheinlichkeit, dass die Kur erfolgreich ist, beträgt jeweils [[o.p]] %.'
T.mc('a1', 'A5 5.4', 'Mit welchem Ausdruck berechnet man die Wahrscheinlichkeit, dass die Kur bei genau [[o.k]] Rauchern erfolgreich ist?', '$\\binom{n}{k} p^k (1-p)^{n-k}$ mit $p$ = Erfolgswahrscheinlichkeit.', '[[o.a1A]]')
V = []
for n, p, k in grid([10, 12, 8, 15, 9], [60, 70, 55, 75, 65], [8, 7, 6, 5]):
    if k >= n - 1:
        continue
    P, Q = dm(p / 100), dm(round(1 - p / 100, 2))
    B = lambda kk, a, b, e1, e2: f'$\\binom{{{n}}}{{{kk}}} \\cdot {a}^{{{e1}}} \\cdot {b}^{{{e2}}}$'
    o = dict(n=n, p=p, k=k)
    o.update(four('a1', B(k, P, Q, k, n - k), [B(k, P, Q, n - k, k), B(n - k, P, Q, n - k, k), '$1 - ' + B(k, P, Q, k, n - k)[1:], B(k, Q, P, k, n - k), '$1 - ' + B(k, Q, P, k, n - k)[1:], f'${P}^{{{k}}} \\cdot {Q}^{{{n - k}}}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Burgernomics (a, b3)
T = Alt('bhs-2023-PT2-A-burgernomics', 'burgernomics-big-mac-index-wechselkurs-aenderungsrate', 'Burgernomics: Big-Mac-Index mit Wechselkursen und mittlere Änderungsrate',
        ['teil a', 'prozent', 'wechselkurs', 'mittlere-aenderungsrate'], grade=10, diff=1)
T.context = 'Beim Big-Mac-Index wird der Preis eines Big Mac in der Landeswährung mit dem Wechselkurs in US-Dollar umgerechnet und mit dem Preis in den USA verglichen. In den USA kostete ein Big Mac [[o.us]] US-Dollar.'
T.mc('a1', 'A1 1.5', 'In [[o.land]] kostete ein Big Mac [[o.lp]] [[o.cur]]; es galt 1 US-Dollar = [[o.wk]] [[o.cur]]. Um wie viel Prozent war der Big Mac dort billiger als in den USA?', 'Zuerst in US-Dollar umrechnen, dann relative Abweichung vom US-Preis.', '[[o.a1A]]')
T.mc('a2', 'A1 1.5', 'In der Schweiz war der Big Mac um [[o.ch]] % teurer als in den USA; es galt 1 US-Dollar = [[o.chf]] Schweizer Franken. Wie viel kostete der Big Mac in der Schweiz in Franken?', 'US-Preis um [[o.ch]] % erhöhen, dann in Franken umrechnen.', '[[o.a2A]]')
T.mc('b3', 'A3 3.1', 'Die Funktion $p$ beschreibt den Preis eines Big Mac in den USA ($t$ … Zeit in Jahren ab [[o.j0]]). Mit welchem Ausdruck berechnet man die mittlere Änderungsrate des Preises für jedes Zeitintervall $[0;\\ n]$?', 'Differenzenquotient.', '[[o.b3A]]')
V = []
for us, (land, cur, lp, wk), (ch, chf), j0 in grid([5.51, 5.3, 5.58, 5.71], [('Chile', 'Pesos', '2.640', 652), ('Mexiko', 'Pesos', '50', 18.9), ('Ungarn', 'Forint', '900', 280), ('Polen', 'Złoty', '10,1', 3.7), ('Japan', 'Yen', '390', 111)],
                                              [(18.8, 0.99224), (22.5, 0.97), (15.4, 1.01), (25.1, 0.94)], [1990, 2000]):
    pu = float(lp.replace('.', '').replace(',', '.')) / wk
    d = (us - pu) / us * 100
    pc = us * (1 + ch / 100) * chf
    o = dict(us=de(us), land=land, cur=cur, lp=lp, wk=de(wk), ch=de(ch), chf=de(chf), j0=j0)
    if d <= 3:
        continue
    o.update(four('a1', f'um rund {de(round(d, 1))} %', [f'um rund {de(round(pu / us * 100, 1))} %', f'um rund {de(round((us - pu) / pu * 100, 1))} %', f'um rund {de(round(us - pu, 2))} %', f'um rund {de(round(d / 2, 1))} %']))
    o.update(four('a2', f'rund {de(round(pc, 2))} Franken', [f'rund {de(round(us * (1 + ch / 100) / chf, 2))} Franken', f'rund {de(round(us * ch / 100 * chf, 2))} Franken',
                                                             f'rund {de(round((us + ch) * chf, 2))} Franken', f'rund {de(round(us * chf, 2))} Franken']))
    o.update(four('b3', '$\\frac{p(n) - p(0)}{n}$', ['$\\frac{p(n)}{n}$', '$\\frac{p(n) - p(0)}{p(0)}$', '$\\frac{p(n) - p(0)}{p(n)}$', '$\\frac{p(n)}{p(0)}$']))
    V.append(o)
T.write(V)
