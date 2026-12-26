"""Altmatura BHS – Teil B HAK: Marketing (2014-PT1), Zahnpasta (2014-PT1), Lieferwagen (2014-PT1),
Zweistufige Produktionsprozesse (2019-PT2). Dazu Dubletten-Verknüpfungen fast wortgleicher Cluster-Varianten."""
import json, math, sys, pathlib, statistics
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip, INV
from hlib import R, seed, grid, eu, et, solve, linreg, r0, r1, r2, r3, r4

seed(28128)


def eur(x, d=2):
    return '€ ' + et(x, d)


def link(ref, sid, notiz):
    """Fast wortgleiche Cluster-Variante: als Dublette markieren und mit der vorhandenen Aufgabe verknüpfen."""
    data = json.load(open(INV))
    for x in data:
        if x['id'] == ref:
            x['status'], x['aufgabe'], x['notiz'] = 'dublette', sid, notiz
    INV.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')


link('bhs-2019-PT2-B-HAK-zeitschriften', 'am-bhs-b-zeitschriften-kostenfunktion-kruemmung', 'HAK-Fassung der HUM-Aufgabe Zeitschriften (gleiche Teilaufgaben a und b)')
for ref, sid in [('bhs-2016-PT2-B-BAFEP-statuen und skulpturen', 'am-bhs-b-statuen-hoehenwinkel-rotationskoerper'),
                 ('bhs-2016-PT3-B-BAFEP-snowboard', 'am-bhs-b-snowboard-polynom-gewinn'),
                 ('bhs-2018-PT1-B-BAFEP-abrissbirnen', 'am-bhs-b-abrissbirnen-kugel-rotationsvolumen'),
                 ('bhs-2018-PT2-B-BAFEP-qualitätstest bei objektiven', 'am-bhs-b-objektive-cosinussatz-normalverteilung')]:
    skip(ref, 'dublette', f'gekürzte BAfEP-Fassung von {sid} (HTL-Fassung enthält zusätzliche Teilaufgaben, daher keine Schultyp-Erweiterung)')


def corr(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


# ---------------------------------------------------------------- HAK 6 Marketing (2014-PT1)
T = Alt('bhs-2014-PT1-B-HAK-die marketingabteilung einer handelskette möchte wissen ob ihre werbemaßnahmen', 'marketingausgaben-umsatz-korrelation-regression',
        'Marketingausgaben und Umsatz: Korrelation und Regression', ['teil b', 'korrelation', 'lineare-regression', 'interpretation'], grade=12, diff=2, mins=15)
T.context = 'Die Marketingabteilung einer Handelskette möchte wissen, ob ihre Werbemaßnahmen wirken. Die Buchhaltung liefert die monatlichen Umsätze und die entsprechenden Marketingausgaben von 10 aufeinanderfolgenden Monaten (Beträge in 1.000 Euro).'
T.mc('a1', 'B-HAK 5.3', 'Marketingausgaben: [[o.xs]]; Umsatz: [[o.ys]]. Wie groß ist der Korrelationskoeffizient zwischen Marketingausgaben und Umsatz, und wie ist er zu interpretieren?',
     'Korrelationskoeffizient nach Pearson mit Technologie; das Vorzeichen gibt die Richtung, der Betrag die Stärke des linearen Zusammenhangs an.', '$r \\approx [[o.r]]$; [[o.int]]')
T.mc('b1', 'B-HAK 5.2', 'Wie lautet die Regressionsgerade, die den Umsatz $y$ in Abhängigkeit von den Marketingausgaben $x$ beschreibt, und was bedeutet ihre Steigung?',
     'Lineare Regression $y = k \\cdot x + d$ mit Technologie; die Steigung gibt die Änderung von $y$ pro Einheit von $x$ an.', '$y \\approx [[o.k]] \\cdot x + [[o.d]]$; [[o.kint]]')
T.mc('c1', 'B-HAK 5.2', 'Welchen Umsatz kann die Handelskette laut Regressionsgerade bei Marketingausgaben von [[o.xp]] erwarten?',
     'Setzen Sie die Marketingausgaben (in 1.000 Euro) in die Gleichung der Regressionsgeraden ein.', '[[o.yp]]')
BX = [24, 16, 20, 26, 14, 16, 20, 12, 18, 22]
BY = [200, 184, 220, 230, 180, 164, 185, 150, 182, 210]
V = []
for sx, sy, shift in grid([1, 1.5, 0.5, 2, 1.25], [1, 1.2, 0.8, 1.5, 2.5], [0, 7, -5, 13]):
    xs = [round(x * sx, 1) for x in BX]
    ys = [round(y * sy + shift * (i % 3 - 1)) for i, y in enumerate(BY)]
    r = corr(xs, ys)
    k, d = linreg(xs, ys)
    k2, d2 = linreg(ys, xs)
    xp = round(min(xs) * 0.8)
    if xp <= 0 or r < 0.5:
        continue
    st = 'starker' if r >= 0.8 else 'mittelstarker'
    yp = k * xp + d
    V.append(dict(xs=', '.join(de(x) for x in xs), ys=', '.join(de(y) for y in ys), r=r2(r), int=f'es besteht ein {st} positiver linearer Zusammenhang: Höhere Marketingausgaben gehen tendenziell mit höheren Umsätzen einher.',
                  k=r3(k), d=r2(d), kint=f'steigen die Marketingausgaben um € 1.000, so steigt der Umsatz laut Modell um rund {eur(k * 1000, 0)}.', xp=eur(xp * 1000, 0), yp=f'rund {eur(yp * 1000, 0)}',
                  a1A=f'$r \\approx {r2(r)}$; es besteht ein {st} positiver linearer Zusammenhang: Höhere Marketingausgaben gehen tendenziell mit höheren Umsätzen einher.',
                  a1B=f'$r \\approx {r2(r * r)}$; es besteht ein schwacher positiver linearer Zusammenhang zwischen Marketingausgaben und Umsatz.',
                  a1C=f'$r \\approx {r2(-r)}$; es besteht ein {st} negativer linearer Zusammenhang: Höhere Marketingausgaben gehen mit niedrigeren Umsätzen einher.',
                  a1D=f'$r \\approx {r2(r)}$; der Umsatz steigt mit {de(round(r * 100))} %iger Sicherheit, wenn die Marketingausgaben erhöht werden.',
                  b1A=f'$y \\approx {r3(k)} \\cdot x + {r2(d)}$; steigen die Marketingausgaben um € 1.000, so steigt der Umsatz laut Modell um rund {eur(k * 1000, 0)}.',
                  b1B=f'$y \\approx {r3(k)} \\cdot x + {r2(d)}$; steigt der Umsatz um € 1.000, so steigen die Marketingausgaben laut Modell um rund {eur(k * 1000, 0)}.',
                  b1C=f'$y \\approx {r3(k2)} \\cdot x {"+" if d2 >= 0 else "-"} {r2(abs(d2))}$; steigen die Marketingausgaben um € 1.000, so steigt der Umsatz laut Modell um rund {eur(k2 * 1000, 0)}.',
                  b1D=f'$y \\approx {r2(d)} \\cdot x + {r3(k)}$; steigen die Marketingausgaben um € 1.000, so steigt der Umsatz laut Modell um rund {eur(d * 1000, 0)}.',
                  c1A=f'rund {eur(yp * 1000, 0)}', c1B=f'rund {eur(d * 1000, 0)}', c1C=f'rund {eur(k * xp * 1000, 0)}', c1D=f'rund {eur((k * xp + d) * 100, 0)}'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Zahnpasta (2014-PT1)
T = Alt('bhs-2014-PT1-B-HAK-a in der marketingabteilung eines zahnpastaproduzenten stellt man fest dass sich bei einem', 'zahnpasta-bogenelastizitaet-quadratische-preisfunktion',
        'Zahnpasta: Bogenelastizität, quadratische Preisfunktion und Fixkosten', ['teil b', 'elastizitaet', 'preisfunktion', 'saettigungsmenge', 'gewinnmaximum'], grade=12, diff=3, mins=20)
T.context = 'Die Marketingabteilung eines Zahnpastaproduzenten untersucht den Zusammenhang zwischen dem Preis pro Tube und der täglich abgesetzten Menge.'
T.mc('a1', 'B-HAK 4.5', 'Bei einem Preis von [[o.p1]] pro Tube lassen sich täglich [[o.x1]] Stück absetzen, nach einer Preissenkung auf [[o.p2]] täglich [[o.x2]] Stück. Wie ändert sich der Erlös, und wie groß ist die Bogenelastizität (bezogen auf die Ausgangswerte)?',
     'Erlös = Preis · Menge; Bogenelastizität = relative Mengenänderung : relative Preisänderung.', 'Der Erlös [[o.chg]] von [[o.E1]] auf [[o.E2]]; $\\varepsilon = [[o.el]]$')
T.mc('b1', 'B-HAK 4.5', 'Zusätzlich ist bekannt: Der Höchstpreis liegt bei [[o.ph]]. Der Zusammenhang zwischen Preis $p$ (in €) und nachgefragter Menge $x$ (in Stück) soll durch $p(x) = a \\cdot x^2 + b \\cdot x + c$ beschrieben werden. Wie lautet die Preisfunktion, und wie groß ist die Sättigungsmenge?',
     'Drei Bedingungen: $p(0)$ = Höchstpreis und die beiden Preis-Mengen-Paare. Sättigungsmenge: kleinste positive Nullstelle von $p$.', '$p(x) = [[o.a]] \\cdot x^2 [[o.b]] \\cdot x + [[o.c]]$; Sättigungsmenge [[o.xs]] Stück')
T.mc('c1', 'B-HAK 4.4', 'Aufgrund einer Lohnerhöhung steigen die Fixkosten. Welche Begründung zeigt richtig, wie sich das auf die gewinnmaximale Menge auswirkt?',
     'Die gewinnmaximale Menge ist die Nullstelle des Grenzgewinns $G\'(x) = E\'(x) - K\'(x)$.', '[[o.c1A]]')
V = []
for (p1, x1, p2, x2), ph in grid([(2.0, 500, 1.8, 600), (2.5, 400, 2.2, 480), (3.0, 300, 2.7, 330), (1.5, 800, 1.2, 1000), (4.0, 200, 3.6, 260), (2.4, 600, 2.0, 700), (3.5, 250, 3.2, 290), (1.8, 900, 1.6, 1000), (5.0, 120, 4.5, 150)], [1.575, 1.35, 1.2, 1.5, 1.4, 1.65, 1.3]):
    c = round(p1 * ph, 2)
    # a*x1^2 + b*x1 = p1 - c ; a*x2^2 + b*x2 = p2 - c
    det = x1 ** 2 * x2 - x2 ** 2 * x1
    a = ((p1 - c) * x2 - (p2 - c) * x1) / det
    b = (x1 ** 2 * (p2 - c) - x2 ** 2 * (p1 - c)) / det
    disc = b * b - 4 * a * c
    if disc < 0 or a == 0:
        continue
    rts = sorted(x for x in [(-b - math.sqrt(disc)) / (2 * a), (-b + math.sqrt(disc)) / (2 * a)] if x > 0)
    if not rts or rts[0] <= x2:
        continue
    xs = rts[0]
    E1, E2 = p1 * x1, p2 * x2
    el = ((x2 - x1) / x1) / ((p2 - p1) / p1)
    el2 = ((p2 - p1) / p1) / ((x2 - x1) / x1)
    chg = 'steigt' if E2 > E1 else 'sinkt'
    nchg = 'sinkt' if E2 > E1 else 'steigt'
    fa = lambda v: (f'{round(v, -int(math.floor(math.log10(abs(v)))) + 2):.12f}'.rstrip('0').rstrip('.')).replace('.', '{,}')
    bs = (' + ' if b > 0 else ' - ') + fa(abs(b))
    P_ = lambda A, B, C, X: f'$p(x) = {fa(A)} \\cdot x^2{(" + " if B > 0 else " - ") + fa(abs(B))} \\cdot x + {dm(C)}$; Sättigungsmenge {r0(X)} Stück'
    V.append(dict(p1=eur(p1), x1=x1, p2=eur(p2), x2=x2, ph=eur(c), chg=chg, E1=eur(E1), E2=eur(E2), el=r2(el), a=fa(a), b=bs, c=dm(c), xs=r0(xs),
                  a1A=f'Der Erlös {chg} von {eur(E1)} auf {eur(E2)}; $\\varepsilon = {r2(el)}$', a1B=f'Der Erlös {nchg} von {eur(E1)} auf {eur(E2)}; $\\varepsilon = {r2(el)}$'.replace(f'von {eur(E1)} auf {eur(E2)}', f'um {eur(abs(E2 - E1))}'),
                  a1C=f'Der Erlös {chg} von {eur(E1)} auf {eur(E2)}; $\\varepsilon = {r2(el2)}$', a1D=f'Der Erlös {chg} von {eur(E1)} auf {eur(E2)}; $\\varepsilon = {r2(-el)}$',
                  b1A=P_(a, b, c, xs), b1B=P_(a, b, c, rts[-1]) if len(rts) > 1 and abs(rts[-1] - xs) > 1 else P_(a, b, c, x2 + (xs - x2) / 2),
                  b1C=P_(-a, b, c, xs * 1.1), b1D=P_(a, -b, c, xs) if True else '',
                  c1A='Sie bleibt gleich, weil die Fixkosten in $G(x) = E(x) - K_v(x) - F$ ein konstanter Summand sind, der beim Ableiten wegfällt; die Nullstelle von $G\'$ ändert sich nicht.',
                  c1B='Sie wird kleiner, weil bei höheren Fixkosten weniger produziert werden muss, um den Gewinn zu maximieren.',
                  c1C='Sie wird größer, weil die höheren Fixkosten auf mehr Stück verteilt werden müssen.',
                  c1D='Sie bleibt gleich, weil sich durch die Fixkosten auch der maximale Gewinn nicht ändert.'))
T.write(V)

# ---------------------------------------------------------------- HAK 8 Lieferwagen (2014-PT1)
T = Alt('bhs-2014-PT1-B-HAK-ein unternehmen will einen lieferwagen anschaffen', 'lieferwagen-zahlungsstroeme-kapitalwert-mirr',
        'Lieferwagen: Zahlungsströme, Kapitalwert und modifizierter interner Zinssatz', ['teil b', 'investitionsrechnung', 'kapitalwert', 'modifizierter-interner-zinssatz'], grade=12, diff=3, mins=20)
T.context = 'Ein Unternehmen will einen Lieferwagen anschaffen und vergleicht verschiedene Modelle.'
T.mc('a1', 'B-HAK 3.1', 'Modell A: Anschaffungskosten [[o.IA]], Nutzungsdauer 4 Jahre. Einnahmen [[o.e1]] im ersten Jahr, dann jährlich [[o.de]] mehr. Liquidationserlös [[o.lq]] % der Anschaffungskosten. Ausgaben: [[o.tk]] Treibstoffkosten pro km bei [[o.km]] km pro Jahr sowie [[o.fx]] jährliche Fixkosten. Welche Einnahmen und Ausgaben sind für das Jahr 4 in die Tabelle einzutragen?',
     'Im letzten Jahr kommt zu den Einnahmen der Liquidationserlös dazu; die Ausgaben sind Treibstoffkosten plus Fixkosten.', 'Jahr 4: Einnahmen [[o.E4]], Ausgaben [[o.A4]]')
T.mc('b1', 'B-HAK 3.6', 'Modell B: Anschaffungspreis [[o.IB]], Rückflüsse [[o.rB]]. Wie groß ist der Kapitalwert bei [[o.i]] % p. a., und ist die Investition vorteilhaft?',
     'Alle Rückflüsse auf den Zeitpunkt 0 abzinsen und den Anschaffungspreis abziehen; vorteilhaft, wenn $C_0 > 0$.', '[[o.b1A]]')
T.mc('c1', 'B-HAK 3.6', 'In einer Wirtschaftszeitschrift steht: „Niedrige Zinssätze führen zu hohen Kapitalwerten.“ Welche Erklärung ist richtig?',
     'Überlegen Sie, wie der Zinssatz im Abzinsungsfaktor $\\frac{1}{(1 + i)^t}$ wirkt.', '[[o.c1A]]')
T.mc('d1', 'B-HAK 3.6', 'Modell C: Anschaffungspreis [[o.IC]], Rückflüsse [[o.rC]]; diese können zu [[o.iw]] % p. a. wiederveranlagt werden. Wie groß sind der Endwert der wiederveranlagten Rückflüsse und der modifizierte interne Zinssatz?',
     'Endwert: jeden Rückfluss bis zum Ende von Jahr 4 aufzinsen. MIRR: $\\sqrt[4]{\\frac{\\text{Endwert}}{\\text{Anschaffungspreis}}} - 1$.', 'Endwert [[o.EW]]; MIRR $\\approx [[o.mirr]] \\%$')
V = []
for (IA, e1, de_, lq, tk, km, fx), (IB, rB, i), (IC, rC, iw) in grid(
        [(34000, 12000, 2000, 20, 0.10, 40000, 2000), (30000, 10000, 1500, 15, 0.12, 35000, 2500), (40000, 14000, 2500, 25, 0.09, 45000, 1800), (28000, 9000, 1000, 10, 0.11, 30000, 2200), (36000, 13000, 1800, 20, 0.08, 50000, 3000)],
        [(42000, (8000, 10000, 12000, 22000), 6), (38000, (9000, 9500, 11000, 15000), 5), (45000, (10000, 12000, 13000, 18000), 4.5), (50000, (12000, 14000, 15000, 17000), 3.5), (40000, (7000, 9000, 14000, 20000), 4)],
        [(45000, (9000, 11000, 13000, 15000), 4.5), (40000, (8000, 10000, 12000, 16000), 4), (50000, (12000, 13000, 14000, 15000), 3.5), (35000, (6000, 9000, 11000, 14000), 5)]):
    E4 = e1 + 3 * de_ + IA * lq / 100
    A4 = tk * km + fx
    C0 = -IB + sum(c / (1 + i / 100) ** (t + 1) for t, c in enumerate(rB))
    C0w = -IB + sum(c / (1 + i / 100) ** t for t, c in enumerate(rB))
    good = 'vorteilhaft, da $C_0 > 0$' if C0 > 0 else 'nicht vorteilhaft, da $C_0 < 0$'
    bad = 'nicht vorteilhaft, da $C_0 > 0$' if C0 > 0 else 'vorteilhaft, da $C_0 < 0$'
    EW = sum(c * (1 + iw / 100) ** (3 - t) for t, c in enumerate(rC))
    mirr = (EW / IC) ** 0.25 - 1
    EW2 = sum(c * (1 + iw / 100) ** (4 - t) for t, c in enumerate(rC))
    V.append(dict(IA=eur(IA, 0), e1=eur(e1, 0), de=eur(de_, 0), lq=lq, tk=eur(tk), km=et(km, 0), fx=eur(fx, 0), E4=eur(E4, 0), A4=eur(A4, 0),
                  IB=eur(IB, 0), rB=', '.join(f'Jahr {t + 1}: {eur(c, 0)}' for t, c in enumerate(rB)), i=de(i),
                  IC=eur(IC, 0), rC=', '.join(f'Jahr {t + 1}: {eur(c, 0)}' for t, c in enumerate(rC)), iw=de(iw), EW=eur(EW), mirr=r2(mirr * 100),
                  a1A=f'Jahr 4: Einnahmen {eur(E4, 0)}, Ausgaben {eur(A4, 0)}', a1B=f'Jahr 4: Einnahmen {eur(e1 + 3 * de_, 0)}, Ausgaben {eur(A4, 0)}',
                  a1C=f'Jahr 4: Einnahmen {eur(e1 + 4 * de_ + IA * lq / 100, 0)}, Ausgaben {eur(A4, 0)}', a1D=f'Jahr 4: Einnahmen {eur(E4, 0)}, Ausgaben {eur(tk * km, 0)}',
                  b1A=f'$C_0 \\approx$ {eur(C0)}; {good}', b1B=f'$C_0 \\approx$ {eur(C0)}; {bad}', b1C=f'$C_0 \\approx$ {eur(C0w)}; ' + ('vorteilhaft, da $C_0 > 0$' if C0w > 0 else 'nicht vorteilhaft, da $C_0 < 0$'),
                  b1D=f'$C_0 \\approx$ {eur(-IB + sum(rB))}; ' + ('vorteilhaft, da $C_0 > 0$' if sum(rB) > IB else 'nicht vorteilhaft, da $C_0 < 0$'),
                  c1A='Je niedriger der Zinssatz, desto weniger werden die künftigen Rückflüsse abgezinst; ihre Barwerte und damit der Kapitalwert werden größer.',
                  c1B='Je niedriger der Zinssatz, desto kleiner ist der Anschaffungspreis, der vom Kapitalwert abgezogen wird.',
                  c1C='Je niedriger der Zinssatz, desto stärker werden die künftigen Rückflüsse abgezinst; dadurch steigt der Kapitalwert.',
                  c1D='Je niedriger der Zinssatz, desto höher sind die Rückflüsse selbst, weil weniger Zinsen bezahlt werden müssen.',
                  d1A=f'Endwert {eur(EW)}; MIRR $\\approx {r2(mirr * 100)} \\%$', d1B=f'Endwert {eur(EW2)}; MIRR $\\approx {r2(((EW2 / IC) ** 0.25 - 1) * 100)} \\%$',
                  d1C=f'Endwert {eur(sum(rC))}; MIRR $\\approx {r2(((sum(rC) / IC) ** 0.25 - 1) * 100)} \\%$', d1D=f'Endwert {eur(EW)}; MIRR $\\approx {r2((EW / IC - 1) / 4 * 100)} \\%$'))
T.write(V)

# ---------------------------------------------------------------- HAK 7 Zweistufige Produktionsprozesse (2019-PT2)
T = Alt('bhs-2019-PT2-B-HAK-zweistufi ge produktionsprozesse', 'zweistufige-produktion-matrizen-gesamtbedarf',
        'Zweistufige Produktionsprozesse: Bedarfsmatrizen und Gesamtkosten', ['teil b', 'matrizen', 'gozinto', 'produktionsprozess', 'gleichungssystem'], grade=11, diff=3, mins=20)
T.context = 'Ein Produktionsbetrieb stellt aus den 3 Rohstoffen $R_1$, $R_2$ und $R_3$ zunächst die 2 Zwischenprodukte $Z_1$ und $Z_2$ und aus diesen die 2 Endprodukte $E_1$ und $E_2$ her.'
mat = lambda M: '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(str(v) for v in row) for row in M) + ' \\end{pmatrix}'
mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
T.mc('a1', 'B-HAK 2.3', 'Für je 1 ME benötigt man: $Z_1$: [[o.z1]]; $Z_2$: [[o.z2]]. Der Bedarf an Zwischenprodukten für je 1 ME der Endprodukte ist durch $B = [[o.B]]$ gegeben (Zeilen $Z_1, Z_2$; Spalten $E_1, E_2$). Wie lautet die Matrix $A$ (Zeilen $R_1, R_2, R_3$; Spalten $Z_1, Z_2$), und was wird mit $A \\cdot B$ berechnet?',
     'In $A$ steht in Zeile $i$ und Spalte $j$ die Menge von $R_i$ für 1 ME von $Z_j$. Das Produkt verknüpft beide Stufen.', '$A = [[o.A]]$; $A \\cdot B$ gibt den Rohstoffbedarf für je 1 ME der Endprodukte an.')
T.mc('b1', 'B-HAK 2.3', 'Der Rohstoffbedarf für je 1 ME der Endprodukte ist $M = [[o.M]]$. Es sollen [[o.e1]] ME von $E_1$ und $x$ ME von $E_2$ hergestellt werden, und es gilt $M \\cdot \\begin{pmatrix} [[o.e1]] \\\\ x \\end{pmatrix} = [[o.rv]]$. Was bedeutet die Zahl [[o.r3]], und wie groß ist $x$?',
     'Die $i$-te Zeile des Ergebnisvektors ist der Gesamtbedarf an $R_i$. Lösen Sie eine der Zeilen nach $x$.', '[[o.r3]] ME von $R_3$ werden insgesamt benötigt; $x = [[o.x]]$')
T.mc('c1', ['B-HAK 2.3', 'B-HAK 2.2'], 'Bei einer anderen Verflechtung beschreibt $C = [[o.C]]$ den Rohstoffbedarf für die Zwischenprodukte und $D = [[o.D]]$ den Zwischenproduktbedarf für die Endprodukte. Es werden $e_1$ ME von $E_1$ und $e_2$ ME von $E_2$ hergestellt; die Rohstoffpreise sind $p_1, p_2, p_3$ (in GE/ME). Wie lassen sich die Gesamtkosten $K$ berechnen, und welche Mengen an Zwischenprodukten werden für [[o.f1]] ME von $E_1$ und [[o.f2]] ME von $E_2$ benötigt?',
     'Kosten = Preisvektor (als Zeile) · Rohstoffbedarf; der Zwischenproduktbedarf ergibt sich aus $D$ mal dem Produktionsvektor.', '[[o.c1A]]')
V = []
for (A, B), (Mx, e1, x), (C, D), (f1, f2) in grid(
        [([[2, 1], [3, 4], [2, 2]], [[2, 1], [4, 3]]), ([[1, 2], [3, 1], [4, 2]], [[3, 1], [1, 2]]), ([[2, 3], [1, 1], [5, 2]], [[1, 2], [2, 3]]), ([[4, 1], [2, 3], [1, 2]], [[2, 2], [1, 3]]), ([[3, 2], [1, 4], [2, 1]], [[1, 3], [2, 1]])],
        [([[10, 7], [11, 10], [14, 18]], 10, 5), ([[6, 5], [8, 3], [9, 12]], 8, 4), ([[5, 9], [7, 4], [12, 6]], 6, 10), ([[4, 6], [10, 8], [3, 11]], 12, 7)],
        [([[1, 3], [1, 2], [4, 2]], [[2, 3], [3, 1]]), ([[2, 1], [3, 2], [1, 4]], [[1, 2], [2, 2]]), ([[3, 1], [2, 2], [1, 5]], [[2, 1], [1, 3]])],
        [(5, 8), (4, 6), (10, 3), (7, 2)]):
    AB = mul(A, B)
    AT = [list(r) for r in zip(*A)]
    rv = [Mx[i][0] * e1 + Mx[i][1] * x for i in range(3)]
    zb = [D[0][0] * f1 + D[0][1] * f2, D[1][0] * f1 + D[1][1] * f2]
    zbT = [D[0][0] * f1 + D[1][0] * f2, D[0][1] * f1 + D[1][1] * f2]
    desc = lambda j: ', '.join(f'{A[i][j]} ME $R_{i + 1}$' for i in range(3))
    Kok = '$K = (p_1, p_2, p_3) \\cdot C \\cdot D \\cdot \\begin{pmatrix} e_1 \\\\ e_2 \\end{pmatrix}$'
    Kw1 = '$K = (p_1, p_2, p_3) \\cdot D \\cdot C \\cdot \\begin{pmatrix} e_1 \\\\ e_2 \\end{pmatrix}$'
    Kw2 = '$K = (p_1, p_2, p_3) \\cdot (C + D) \\cdot \\begin{pmatrix} e_1 \\\\ e_2 \\end{pmatrix}$'
    V.append(dict(z1=desc(0), z2=desc(1), B=mat(B), A=mat(A), M=mat(Mx), e1=e1, rv=mat([[v] for v in rv]), r3=rv[2], x=x, C=mat(C), D=mat(D), f1=f1, f2=f2,
                  a1A=f'$A = {mat(A)}$; $A \\cdot B$ gibt den Rohstoffbedarf für je 1 ME der Endprodukte an.',
                  a1B=f'$A = {mat(A)}$; $A \\cdot B$ gibt den Bedarf an Zwischenprodukten für je 1 ME der Endprodukte an.',
                  a1C=f'$A = {mat(AT)}$; $A \\cdot B$ gibt den Rohstoffbedarf für je 1 ME der Endprodukte an.',
                  a1D=f'$A = {mat(A)}$; $A \\cdot B$ gibt die Gesamtkosten der Rohstoffe für die Endprodukte an.',
                  b1A=f'{rv[2]} ME von $R_3$ werden insgesamt benötigt; $x = {x}$', b1B=f'{rv[2]} ME von $E_2$ werden insgesamt hergestellt; $x = {x}$',
                  b1C=f'{rv[2]} ME von $R_3$ werden für 1 ME von $E_2$ benötigt; $x = {x}$', b1D=f'{rv[2]} ME von $R_3$ werden insgesamt benötigt; $x = {x + 2}$',
                  c1A=f'{Kok}; benötigt werden {zb[0]} ME $Z_1$ und {zb[1]} ME $Z_2$', c1B=f'{Kw1}; benötigt werden {zb[0]} ME $Z_1$ und {zb[1]} ME $Z_2$',
                  c1C=f'{Kok}; benötigt werden {zbT[0]} ME $Z_1$ und {zbT[1]} ME $Z_2$' if zbT != zb else f'{Kok}; benötigt werden {zb[0] + f1} ME $Z_1$ und {zb[1]} ME $Z_2$',
                  c1D=f'{Kw2}; benötigt werden {zb[0]} ME $Z_1$ und {zb[1]} ME $Z_2$'))
T.write(V)
