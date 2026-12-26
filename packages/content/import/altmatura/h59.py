"""Altmatura BHS – Teil B 2021-PT1, Teile ohne SRDP-Gegenstück: Reisebus HAK (a3, c), Flughafen HTL (b), Ressourcen BAfEP (a1, a4, c),
Handyproduktion HAK (a, b, c); Porzellan HUM bis auf Grafikteile im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, zq

seed(32659)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Reisebus (HAK)
T = Alt('bhs-2021-PT1-B-HAK-reisebus', 'reisebus-kapitalwert-annuitaet-restbetrag', 'Reisebus: Kapitalwert einer Investition, Annuität aus dem Tilgungsplan und Restbetrag',
        ['teil b', 'kapitalwert', 'investitionsrechnung', 'tilgungsplan', 'annuitaet'], grade=12, diff=2, mins=18)
T.context = 'Ein Reiseunternehmen plant, einen neuen Reisebus anzuschaffen.'
T.mc('a3', ['B-HAK 3.6', 'A3 3.3'], 'Anschaffungskosten € [[o.A0]], Nutzungsdauer [[o.n]] Jahre, Restwert € [[o.RW]]; jährliche Ausgaben € [[o.Aus]] (Versicherung, Treibstoff, Reparatur), jährliche Einnahmen € [[o.Ein]] (jeweils am Jahresende). Wie groß ist der Kapitalwert bei einem kalkulatorischen Zinssatz von [[o.i]] % p.a.?',
     'Alle Rückflüsse auf den Zeitpunkt 0 abzinsen', '[[o.a3A]]')
T.mc('c1', ['B-HAK 3.4'], 'Ein Kredit zu [[o.ik]] % p.a. wird mit gleichbleibenden jährlichen Annuitäten getilgt. Nach dem 2. Jahr beträgt die Restschuld € [[o.R2]]; im 3. Jahr beträgt der Zinsanteil € [[o.Z3]] und der Tilgungsanteil € [[o.T3]]. Wie hoch ist die Annuität?', 'Annuität = Zinsanteil + Tilgungsanteil', '[[o.c1A]]')
T.mc('c2', ['B-HAK 3.4'], 'Nach der letzten Vollrate verbleibt ein Restbetrag, der ein Jahr später bezahlt wird. Wie hoch ist dieser Restbetrag?', 'Tilgungsplan fortsetzen, bis die Restschuld kleiner als die Annuität ist', '[[o.c2A]]')
V = []
for (A0, n, RW), (ins, fuel, rep), Ein, i, (ik, R2, Ann) in grid([(180000, 6, 40000), (210000, 7, 35000), (160000, 5, 50000), (240000, 8, 30000)], [(3300, 8500, 8200), (3600, 9200, 7400), (2900, 7800, 9100)], [50000, 55000, 48000, 60000], [4, 3, 5, 3.5],
                                                         [(3, 35331, 3500), (2.5, 28400, 4200), (4, 41250, 5000), (3.5, 30880, 3800)]):
    Aus = ins + fuel + rep
    q = 1 + i / 100
    C0 = -A0 + sum((Ein - Aus) / q ** t for t in range(1, n + 1)) + RW / q ** n
    o = dict(A0=et(A0, 0), n=n, RW=et(RW, 0), Aus=et(Aus, 0), Ein=et(Ein, 0), i=de(i), ik=de(ik), R2=et(R2, 2))
    o.update(four('a3', eur(C0), [eur(C0 - RW / q ** n), eur(-A0 + n * (Ein - Aus) + RW), eur(-A0 + sum(Ein / q ** t for t in range(1, n + 1)) + RW / q ** n), eur(C0 + A0 / q ** n - A0 + RW * (1 - 1 / q ** n))]))
    z3 = round(R2 * ik / 100, 2)
    t3 = round(Ann - z3, 2)
    o.update(Z3=et(z3, 2), T3=et(t3, 2))
    rs = R2
    while True:
        z = round(rs * ik / 100, 2)
        if rs + z <= Ann:
            break
        rs = round(rs - (Ann - z), 2)
    last = round(rs * (1 + ik / 100), 2)
    o.update(four('c1', eur(Ann), [eur(z3), eur(t3), eur(t3 - z3), eur(R2 / 10)]))
    o.update(four('c2', eur(last), [eur(rs), eur(Ann - last), eur(last + Ann), eur(rs * (1 + ik / 100) ** 2)]))
    V.append(o)
T.write(V)
skip('bhs-2021-PT1-B-HUM-porzellan', 'im-srdp-pool', 'a im SRDP-Pool; b nur mit Grafik des Lösungsbereichs lösbar')

# ---------------------------------------------------------------- Flughafen (HTL)
T = Alt('bhs-2021-PT1-B-HTL-flughafen', 'kerosinverbrauch-symmetrisches-intervall-konfidenzintervall', 'Kerosinverbrauch: symmetrisches Streuintervall und Konfidenzintervall für den Erwartungswert',
        ['teil b', 'normalverteilung', 'streuintervall', 'konfidenzintervall'], grade=13, diff=2, mins=12)
T.context = 'Der Kerosinverbrauch eines Flugzeugs auf einer bestimmten Strecke ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ L/100 km und $\\sigma = [[o.sg]]$ L/100 km.'
T.mc('b1', ['B-HTL 5.1', 'A5 5.5'], 'In welchem um $\\mu$ symmetrischen Intervall liegt der Kerosinverbrauch mit einer Wahrscheinlichkeit von [[o.p]] %?', '$\\mu \\pm z \\cdot \\sigma$ mit $\\Phi(z) = \\frac{1 + p}{2}$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 5.3', 'A5 5.6'], 'Nach Reparaturarbeiten (gleiches $\\sigma$) wurde der Verbrauch bei 10 zufällig ausgewählten Flügen gemessen: [[o.smp]]. Welches ist das zweiseitige [[o.g]]-%-Konfidenzintervall für den Erwartungswert?', '$\\bar{x} \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$', '[[o.b2A]]')
V = []
for (mu, sg), p, g in grid([(845, 25), (820, 20), (870, 30), (800, 22), (860, 18)], [90, 95, 80, 99], [99, 95, 90]):
    z = zq((1 + p / 100) / 2)
    smp = [round(R.gauss(mu - 15, sg)) for _ in range(10)]
    xb = sum(smp) / 10
    zg = zq((1 + g / 100) / 2)
    o = dict(mu=mu, sg=sg, p=p, g=g, smp=', '.join(map(str, smp)))
    iv = lambda a, b: f'$\\lbrack {dm(round(a, 1))};\\ {dm(round(b, 1))} \\rbrack$'
    o.update(four('b1', iv(mu - z * sg, mu + z * sg), [iv(mu - zq(p / 100) * sg, mu + zq(p / 100) * sg), iv(mu - z * sg / math.sqrt(10), mu + z * sg / math.sqrt(10)), iv(mu - sg, mu + sg), iv(mu - 2 * z * sg, mu + 2 * z * sg)]))
    h = zg * sg / math.sqrt(10)
    o.update(four('b2', iv(xb - h, xb + h), [iv(xb - zg * sg, xb + zg * sg), iv(mu - h, mu + h), iv(xb - zq(g / 100) * sg / math.sqrt(10), xb + zq(g / 100) * sg / math.sqrt(10)), iv(xb - zg * sg / 10, xb + zg * sg / 10)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Ressourcen (BAfEP)
T = Alt('bhs-2021-PT1-B-BAFEP-ressourcen', 'rohstoffverbrauch-pro-kopf-zehnerpotenz-kruemmung', 'Ressourcen: Rohstoffverbrauch pro Person, Zehnerpotenzen und Krümmungsverhalten',
        ['teil b', 'zehnerpotenzen', 'einheiten', 'kruemmung', 'ableitung'], grade=11, diff=1, mins=10)
T.context = 'Im Zeitraum von 1970 bis 2010 hat der jährliche globale Rohstoffverbrauch von [[o.r0]] Milliarden Tonnen auf [[o.r1]] Milliarden Tonnen zugenommen. Im selben Zeitraum hat sich die Weltbevölkerung auf [[o.b1]] Milliarden verdoppelt.'
T.mc('a1', ['B-BAFEP 3.2', 'A1 1.4'], 'Wie groß war der durchschnittliche jährliche Rohstoffverbrauch pro Person im Jahr 1970?', 'Bevölkerung 1970 = halbe Bevölkerung 2010', '[[o.a1A]]')
T.mc('a4', ['A1 1.2'], 'Für das Jahr 2050 wird ein jährlicher Bedarf von [[o.r2]] Milliarden Tonnen angenommen. Wie viel Kilogramm sind das?', '1 Milliarde $= 10^9$, 1 t $= 10^3$ kg', '[[o.a4A]]')
T.mc('c1', ['B-BAFEP 4.1', 'A4 4.4'], 'Der Rohstoffverbrauch wird durch eine Polynomfunktion $f$ modelliert. Was bedeutet $f\'\'(t) > 0$ für alle $t$ mit $2010 < t < 2050$?', 'Zweite Ableitung = Änderung der Steigung', '[[o.c1A]]')
V = []
for (r0, r1, b1), r2, mode in grid([(22, 70, 7), (20, 64, 7.2), (24, 72, 6.8), (19, 60, 7.4)], [180, 150, 210, 165, 120, 240], [0, 1]):
    o = dict(r0=r0, r1=r1, b1=de(b1), r2=r2)
    pp = lambda v: f'rund {de(round(v, 2))} Tonnen pro Person'
    o.update(four('a1', pp(r0 / (b1 / 2)), [pp(r0 / b1), pp(r1 / b1), pp(r1 / (b1 / 2)), pp((r1 - r0) / b1)]))
    m, e = f'{r2 / 100:.2f}'.rstrip('0').rstrip('.'), 2 + 9 + 3
    kg = lambda ex: f'${dm(float(m))} \\cdot 10^{{{ex}}}$ kg'
    o.update(four('a4', kg(e), [kg(e - 3), kg(e + 3), kg(e - 1), kg(11)]))
    ok = 'Die Funktion ist in diesem Zeitraum linksgekrümmt: Der jährliche Rohstoffverbrauch nimmt immer stärker zu (bzw. immer schwächer ab).'
    o.update(four('c1', ok, ['Der jährliche Rohstoffverbrauch nimmt in diesem Zeitraum zu.', 'Der jährliche Rohstoffverbrauch ist in diesem Zeitraum positiv.',
                             'Die Funktion ist in diesem Zeitraum rechtsgekrümmt: Der Verbrauch wächst immer langsamer.', 'Die Funktion hat in diesem Zeitraum ein Maximum.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Handyproduktion (HAK)
T = Alt('bhs-2021-PT1-B-HAK-handyproduktion', 'handyproduktion-matrizen-bedarf-gozinto-gesamtbedarf', 'Handyproduktion: Rohstoffbedarf mit Matrizen, Matrixdimensionen und Gozinto-Verflechtung',
        ['teil b', 'matrizen', 'matrizenmultiplikation', 'gozinto-graph', 'bedarfsrechnung'], grade=12, diff=2, mins=18)
T.context = 'Ein Unternehmen produziert die Handymodelle $H_1$, $H_2$ und benötigt dafür die Mikrochips $M_1$, $M_2$, die aus den Rohstoffen $R_1$, $R_2$ hergestellt werden. $R = [[o.R]]$ (Zeilen $R_1$, $R_2$; Spalten $M_1$, $M_2$) gibt den Rohstoffbedarf in ME je Mikrochip an, $S = [[o.S]]$ (Zeilen $M_1$, $M_2$; Spalten $H_1$, $H_2$) den Mikrochipbedarf je Handy.'
T.mc('a1', ['B-HAK 2.1', 'B-HAK 2.3'], 'Welche Matrix $A$ gibt den Rohstoffbedarf je Handy an?', '$A = R \\cdot S$', '[[o.a1A]]')
T.mc('a2', ['B-HAK 2.1'], 'Die erste Spalte von $S$ wird durch $\\begin{pmatrix} [[o.s11]] \\\\ x \\end{pmatrix}$ ersetzt; dadurch ist der Bedarf an $R_1$ für ein Handy $H_1$ gleich $[[o.t]]$ ME. Wie groß ist $x$?', 'Erste Zeile von $R$ mal neue Spalte', '[[o.a2A]]')
T.mc('b', ['B-HAK 2.1'], '$\\vec{x}$ enthält die täglich produzierten Stückzahlen von $H_1$, $H_2$, $\\vec{p}$ die Preise pro ME für $R_1$, $R_2$. Was wird mit $S \\cdot \\vec{x}$ berechnet, und welches Format hat $\\vec{p}^{\\,T} \\cdot R \\cdot S \\cdot \\vec{x}$?', 'Formate verketten: $(1 \\times 2)(2 \\times 2)(2 \\times 2)(2 \\times 1)$', '[[o.bA]]')
T.mc('c', ['B-HAK 2.3'], 'Der Prozess wird geändert: Zusätzlich zu den Mikrochips wird für jedes Handy $H_1$ direkt $[[o.d]]$ ME von $R_1$ benötigt. Wie viele ME von $R_1$ werden insgesamt für ein Handy $H_1$ benötigt?', 'Direkter Bedarf plus Bedarf über die Mikrochips', '[[o.cA]]')
V = []
mx = lambda M: '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(str(v) for v in r) for r in M) + ' \\end{pmatrix}'
for Rm, Sm, d in grid([[[5, 7], [1, 2]], [[4, 6], [2, 1]], [[3, 8], [1, 3]], [[6, 5], [2, 2]], [[2, 9], [3, 1]]], [[[5, 1], [0, 4]], [[3, 2], [1, 4]], [[4, 0], [2, 3]], [[2, 3], [1, 1]]], [6, 4, 8, 3]):
    A = [[sum(Rm[i][k] * Sm[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    xx = R.choice([2, 3, 5])
    t = Rm[0][0] * Sm[0][0] + Rm[0][1] * xx
    o = dict(R=mx(Rm), S=mx(Sm), s11=Sm[0][0], t=t, d=d)
    SR = [[sum(Sm[i][k] * Rm[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    At = [list(r) for r in zip(*A)]
    o.update(four('a1', f'$A = {mx(A)}$', [f'$A = {mx(SR)}$', f'$A = {mx(At)}$' if At != A else f'$A = {mx([[A[0][0] + 1, A[0][1]], A[1]])}$', f'$A = {mx([[Rm[i][j] * Sm[i][j] for j in range(2)] for i in range(2)])}$', f'$A = {mx([[Rm[i][j] + Sm[i][j] for j in range(2)] for i in range(2)])}$']))
    o.update(four('a2', f'$x = {xx}$', [f'$x = {dm(round((t - Rm[0][0] * Sm[0][0]) / Rm[0][0], 2))}$', f'$x = {xx + 1}$', f'$x = {dm(round(t / Rm[0][1], 2))}$', f'$x = {t - Rm[0][0] * Sm[0][0]}$']))
    o.update(four('b', 'die Anzahl der täglich benötigten Mikrochips $M_1$ und $M_2$; Format $1 \\times 1$ (die täglichen Rohstoffkosten)',
                  ['die Anzahl der täglich benötigten Mikrochips $M_1$ und $M_2$; Format $2 \\times 1$', 'die täglich benötigten Rohstoffmengen; Format $1 \\times 1$',
                   'die täglichen Rohstoffkosten; Format $2 \\times 2$', 'die Anzahl der täglich produzierten Handys; Format $1 \\times 2$']))
    tot = d + A[0][0]
    o.update(four('c', f'${tot}$ ME', [f'${A[0][0]}$ ME', f'${d + Rm[0][0]}$ ME', f'${d * A[0][0]}$ ME', f'${tot + A[1][0]}$ ME']))
    V.append(o)
T.write(V)
