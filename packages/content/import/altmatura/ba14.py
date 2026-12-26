"""Altmatura BHS – Teil A ohne SRDP-Gegenstück: Kernkraftwerk (HAK 2014-PT1), Kredit für einen Wohnungskauf (HAK 2015-PT1),
Flächeninhalt eines Parallelogramms (BAfEP 2015-PT1). Skizzen werden durch Zahlenangaben ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, solve, r0, r1, r2, r3, r4

seed(41414)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kernkraftwerk (HAK 2014-PT1)
T = Alt('bhs-2014-PT1-A-bei einem zwischenfall in einem kernkraftwerk wurden in der näheren umgebung messungen', 'kernkraftwerk-dosisleistung-gleichungssystem-gesamtdosis',
        'Kernkraftwerk: Dosisleistung, Gleichungssystem und Gesamtdosis als Integral', ['teil a', 'gleichungssystem', 'quadratische-funktion', 'integral', 'einheiten'], grade=12, diff=2, schools=['HAK'])
T.context = 'Bei einem Zwischenfall in einem Kernkraftwerk wurden in der näheren Umgebung Messungen der Dosisleistung (in Millisievert pro Stunde, mSv/h) durchgeführt.'
T.mc('a1', 'A2 2.7', 'Messwerte: um 0 h [[o.y0]] mSv/h, um [[o.t1]] h [[o.y1]] mSv/h, um [[o.t2]] h [[o.y2]] mSv/h. Der Verlauf wird durch $f(t) = a \\cdot t^2 + b \\cdot t + c$ beschrieben. Mit welchem Gleichungssystem lassen sich $a$, $b$ und $c$ berechnen?',
     'Jeden Messpunkt $(t \\mid f(t))$ in die Funktionsgleichung einsetzen.', '[[o.a1A]]')
T.mc('b1', 'A4 4.5', 'An einer anderen Messstelle gilt $g(t) = [[o.ga]] \\cdot t^2 + [[o.gb]] \\cdot t + [[o.gc]]$ ($t$ in h, $g(t)$ in mSv/h). Die Gesamtdosis ist das Integral der Dosisleistung. Wie groß ist die Gesamtdosis in den ersten [[o.T]] Stunden?',
     '$\\int_0^{[[o.T]]} g(t)\\,\\mathrm{d}t$ berechnen; 1 Sv = 1000 mSv.', '[[o.b1A]]')
T.mc('c1', 'A1 1.3', 'In einer Zeitungsmeldung heißt es: „Nach dem Unfall war die Dosisleistung dort [[o.claim]]-mal höher als in Österreich.“ Vergleichsdaten: Österreich [[o.at]] Nanosievert pro Stunde, nach dem Unfall [[o.jp]] Millisievert pro Stunde. Stimmt die Meldung?',
     '1 mSv = $10^6$ nSv; beide Werte in dieselbe Einheit umrechnen.', '[[o.c1A]]')
V = []
for (y0, t1, y1, t2, y2), (ga, gb, gc, Tt), (at, jp, claim) in grid([('0,0092', 12, 350, 24, 1050), ('0,0085', 10, 280, 20, 900), ('0,012', 8, 190, 16, 620), ('0,0075', 6, 120, 12, 410), ('0,0098', 12, 420, 24, 1180)],
                                                                  [(1.36, 20.7, 0.003, 24), (1.2, 18.5, 0.004, 24), (0.95, 22.4, 0.002, 12), (1.5, 15.2, 0.005, 18), (1.1, 25.3, 0.003, 10)],
                                                                  [(150, 1500, '10.000'), (100, 1000, '10.000'), (120, 600, '1.000.000'), (200, 2000, '100.000'), (80, 800, '1.000.000')]):
    sy = lambda a, b, c: f'I: ${a}$; II: ${b}$; III: ${c}$'
    Y0, Y1, Y2 = dm(float(y0.replace(',', '.'))), y1, y2
    ok = sy(f'c = {Y0}', f'{t1 ** 2} a + {t1} b + c = {Y1}', f'{t2 ** 2} a + {t2} b + c = {Y2}')
    wr = [sy(f'c = {Y0}', f'{t1} a + {t1 ** 2} b + c = {Y1}', f'{t2} a + {t2 ** 2} b + c = {Y2}'), sy(f'c = {Y0}', f'{2 * t1} a + b = {Y1}', f'{2 * t2} a + b = {Y2}'),
          sy(f'a + b + c = {Y0}', f'{t1 ** 2} a + {t1} b + c = {Y1}', f'{t2 ** 2} a + {t2} b + c = {Y2}'), sy(f'c = 0', f'{t1 ** 2} a + {t1} b = {Y1}', f'{t2 ** 2} a + {t2} b = {Y2}')]
    D = ga / 3 * Tt ** 3 + gb / 2 * Tt ** 2 + gc * Tt
    ratio = jp * 1e6 / at
    cl = int(claim.replace('.', ''))
    rt = et(ratio, 0)
    o = dict(y0=y0, t1=t1, y1=y1, t2=t2, y2=y2, ga=dm(ga), gb=dm(gb), gc=dm(gc), T=Tt, at=at, jp=et(jp, 0), claim=claim)
    o.update(four('a1', ok, wr))
    o.update(four('b1', f'rund {et(round(D), 0)} mSv, also rund {de(round(D / 1000, 1))} Sv',
                  [f'rund {et(round(D), 0)} mSv, also rund {et(round(D * 1000), 0)} Sv', f'rund {et(round(2 * ga * Tt + gb), 0)} mSv, also rund {de(round((2 * ga * Tt + gb) / 1000, 2))} Sv',
                   f'rund {et(round(ga * Tt ** 2 + gb * Tt + gc), 0)} mSv, also rund {de(round((ga * Tt ** 2 + gb * Tt + gc) / 1000, 1))} Sv', f'rund {et(round(D * 3), 0)} mSv, also rund {de(round(D * 3 / 1000, 1))} Sv']))
    yes = abs(ratio - cl) < 0.5
    o.update(four('c1', f'{"Ja" if yes else "Nein"}: Die Dosisleistung war {rt}-mal so hoch.', [f'{"Nein" if yes else "Ja"}: Die Dosisleistung war {et(ratio / 1000, 0)}-mal so hoch.' if ratio / 1000 != cl else f'Nein: Die Dosisleistung war {et(ratio * 10, 0)}-mal so hoch.',
                                                                                             f'{"Ja" if ratio / 1e3 == cl else "Nein"}: Die Dosisleistung war {et(ratio / 1e3, 0)}-mal so hoch.', f'{"Ja" if ratio * 1e3 == cl else "Nein"}: Die Dosisleistung war {et(ratio * 1e3, 0)}-mal so hoch.',
                                                                                             f'{"Ja" if jp / at == cl else "Nein"}: Die Dosisleistung war {et(jp / at, 0)}-mal so hoch.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kredit für einen Wohnungskauf (HAK 2015-PT1)
T = Alt('bhs-2015-PT1-A-kredit für einen wohnungskauf', 'wohnungskredit-monatszins-effektivzins-laufzeit', 'Kredit für einen Wohnungskauf: Monatsrate, Effektivverzinsung und Laufzeit',
        ['teil a', 'finanzmathematik', 'aequivalenter-zinssatz', 'annuitaet', 'effektivzins'], grade=12, diff=2, schools=['HAK'])
T.context = 'Für einen Wohnungskauf holt eine Kundin bei Banken Kreditangebote ein. Spesen und Gebühren werden, wenn nicht anders angegeben, nicht berücksichtigt.'
T.mc('a1', 'A1 1.5', 'Bank A: € [[o.K]], [[o.i]] % p. a., nachschüssige Monatsraten, Laufzeit [[o.n]] Jahre. Wie groß sind der äquivalente Monatszinssatz und die Monatsrate?',
     '$i_{12} = \\sqrt[12]{1 + i} - 1$; Barwert der Raten = Kreditsumme.', '[[o.a1A]]')
T.mc('b1', ['A1 1.5', 'A2 2.10'], 'Bank B: € [[o.K]] Kredit, [[o.nb]] Jahre lang nachschüssige Quartalsraten von je € [[o.Rb]]. Bei Auszahlung werden [[o.g]] % Bearbeitungsgebühr abgezogen. Wie hoch ist die jährliche Effektivverzinsung?',
     'Ausgezahlter Betrag = Barwert der Quartalsraten; Quartalszinssatz numerisch lösen, dann $i = (1 + i_4)^4 - 1$.', '[[o.b1A]]')
T.mc('c1', ['A1 1.5', 'A2 2.10'], 'Bank C: Tilgungsplan über € [[o.K]], nachschüssige Quartalsraten. Quartal 1: Zinsanteil € [[o.Z]], Tilgungsanteil € [[o.Tg]], Annuität € [[o.A]]. Wie groß ist der Quartalszinssatz, und wie viele Quartale dauert die Rückzahlung (gerundet)?',
     'Zinssatz = Zinsanteil : Restschuld; Laufzeit aus $K = A \\cdot \\frac{1 - q^{-n}}{i}$.', '[[o.c1A]]')
T.mc('d1', 'A1 1.5', 'In der Annuitätenformel $A = K_0 \\cdot \\frac{i \\cdot q^n}{q^n - 1}$ ($K_0$ … Kreditsumme, $i$ … Jahreszinssatz, $n$ … Laufzeit in Jahren): Was bedeutet $q$, und wie lautet eine gleichwertige Formel?',
     'Zähler und Nenner durch $q^n$ dividieren.', '[[o.d1A]]')
V = []
for (K, i, n), (nb, Rb, g), (iq, Aq) in grid([(120000, 3, 20), (150000, 2.5, 25), (90000, 3.5, 15), (200000, 2, 30), (180000, 4, 20)], [(15, 2650, 2), (20, 2300, 1.5), (10, 3600, 2.5), (15, 3200, 1)],
                                              [(1, 2186.26), (0.75, 2500), (1.25, 3000), (0.5, 1800), (1, 2600)]):
    i12 = (1 + i / 100) ** (1 / 12) - 1
    nm = 12 * n
    Rm = K * i12 / (1 - (1 + i12) ** -nm)
    i12w = i / 1200
    Rmw = K * i12w / (1 - (1 + i12w) ** -nm)
    Kb = K * (1 - g / 100)
    m = 4 * nb
    if Rb * m <= Kb:
        continue
    q4 = solve(lambda x: Rb * (1 - (1 + x) ** -m) / x - Kb, 1e-6, 0.2)
    ieff = (1 + q4) ** 4 - 1
    q4n = solve(lambda x: Rb * (1 - (1 + x) ** -m) / x - K, 1e-6, 0.2)
    ieffn = (1 + q4n) ** 4 - 1
    Kc = K
    Z = Kc * iq / 100
    if Aq <= Z:
        continue
    Tg = Aq - Z
    nq = -math.log(1 - Kc * iq / 100 / Aq) / math.log(1 + iq / 100)
    o = dict(K=et(K, 0), i=de(i), n=n, nb=nb, Rb=et(Rb, 0), g=de(g), Z=et(Z), Tg=et(Tg), A=et(Aq))
    o.update(four('a1', f'$i_{{12}} \\approx {dm(round(i12 * 100, 4))}\\,\\%$; Rate € {et(Rm)}', [f'$i_{{12}} = {dm(round(i12w * 100, 4))}\\,\\%$; Rate € {et(Rmw)}', f'$i_{{12}} \\approx {dm(round(i12 * 100, 4))}\\,\\%$; Rate € {et(K / nm * (1 + i12))}',
                                                                                           f'$i_{{12}} \\approx {dm(round(i12 * 100, 4))}\\,\\%$; Rate € {et(K * (1 + i / 100) ** n / nm)}', f'$i_{{12}} \\approx {dm(round(i12 * 100, 4))}\\,\\%$; Rate € {et(Rm * 12)}']))
    o.update(four('b1', f'rund {de(round(ieff * 100, 2))} % p. a.', [f'rund {de(round(ieffn * 100, 2))} % p. a.', f'rund {de(round(q4 * 400, 2))} % p. a.', f'rund {de(round(q4 * 100, 2))} % p. a.', f'rund {de(round(ieff * 100 + g, 2))} % p. a.']))
    o.update(four('c1', f'{de(iq)} % p. q.; rund {math.ceil(nq)} Quartale', [f'{de(iq * 4)} % p. q.; rund {math.ceil(nq)} Quartale', f'{de(iq)} % p. q.; rund {math.ceil(Kc / Aq)} Quartale' if math.ceil(Kc / Aq) != math.ceil(nq) else f'{de(iq)} % p. q.; rund {math.ceil(nq) + 9} Quartale',
                                                                       f'{de(round(Tg / Kc * 100, 2))} % p. q.; rund {math.ceil(nq)} Quartale', f'{de(iq)} % p. q.; rund {math.ceil(Kc / Tg)} Quartale']))
    o.update(four('d1', '$q = 1 + i$ ist der Aufzinsungsfaktor; $A = K_0 \\cdot \\frac{i}{1 - q^{-n}}$', ['$q = 1 + i$ ist der Aufzinsungsfaktor; $A = K_0 \\cdot \\frac{i}{q^{-n} - 1}$', '$q = i$ ist der Zinssatz in Dezimalform; $A = K_0 \\cdot \\frac{i}{1 - q^{-n}}$',
                                                                                                    '$q = 1 - i$ ist der Abzinsungsfaktor; $A = K_0 \\cdot \\frac{i}{1 - q^{n}}$', '$q = 1 + i$ ist der Aufzinsungsfaktor; $A = K_0 \\cdot i \\cdot (q^n - 1)$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Flächeninhalt eines Parallelogramms (BAfEP 2015-PT1)
T = Alt('bhs-2015-PT1-A-flächeninhalt eines parallelogramms', 'parallelogramm-flaecheninhalt-sinus-diagonale-cosinussatz', 'Flächeninhalt eines Parallelogramms: Seitenlänge, Diagonale und Flächenänderung',
        ['teil a', 'trigonometrie', 'cosinussatz', 'flaecheninhalt', 'prozent'], grade=10, diff=2, schools=['BAFEP'])
T.context = 'Ein Grundstück hat die Gestalt eines Parallelogramms $ABCD$ mit den Seiten $a = \\overline{AB}$, $b = \\overline{AD}$, dem Winkel $\\alpha$ bei $A$ und der Höhe $h_a$ auf $a$. Für den Flächeninhalt gelten (1) $A = a \\cdot h_a$ und (2) $A = a \\cdot b \\cdot \\sin(\\alpha)$.'
T.mc('a1', 'A2 2.12', 'Warum sind die Formeln (1) und (2) gleichwertig?', 'Rechtwinkeliges Dreieck aus $b$, $h_a$ und dem Winkel $\\alpha$ betrachten.', '[[o.a1A]]')
T.mc('b1', ['A2 2.12', 'A2 2.5'], 'Für das Grundstück gilt $b = [[o.b]]$ m, $\\alpha = [[o.al]]°$ und $A = [[o.A]]$ m². Wie lang sind die Seite $a$ und die Diagonale $\\overline{BD}$?',
     '$a = \\frac{A}{b \\cdot \\sin(\\alpha)}$; $\\overline{BD}^2 = a^2 + b^2 - 2ab\\cos(\\alpha)$.', '[[o.b1A]]')
T.mc('c1', 'A1 1.5', 'Die Seite $a$ wird [[o.ftxt]], die zugehörige Höhe $h_a$ [[o.htxt]]. Wie ändert sich der Flächeninhalt?', 'Neuer Flächeninhalt $= k \\cdot m \\cdot A$.', '[[o.c1A]]')
V = []
for (b, al, A), (f, ftxt), (h, htxt) in grid([(52.7, 53, 4133), (48.5, 60, 3800), (35.2, 48, 2100), (61.4, 65, 5200), (40.8, 55, 2950), (44.6, 70, 3600)],
                                             [(3, 'verdreifacht'), (2, 'verdoppelt'), (1.5, 'um 50 % verlängert'), (4, 'vervierfacht')], [(0.5, 'halbiert'), (0.25, 'geviertelt'), (0.8, 'um 20 % verkürzt'), (1 / 3, 'gedrittelt')]):
    ra = math.radians(al)
    a = A / (b * math.sin(ra))
    bd = math.sqrt(a * a + b * b - 2 * a * b * math.cos(ra))
    ac = math.sqrt(a * a + b * b + 2 * a * b * math.cos(ra))
    ch = (f * h - 1) * 100
    if abs(ch) < 0.01:
        continue
    o = dict(b=dm(b), al=al, A=eu(A, 0), ftxt=ftxt, htxt=htxt)
    o.update(four('a1', 'Es gilt $h_a = b \\cdot \\sin(\\alpha)$; eingesetzt in (1) ergibt sich (2).', ['Es gilt $h_a = b \\cdot \\cos(\\alpha)$; eingesetzt in (1) ergibt sich (2).', 'Es gilt $h_a = \\frac{b}{\\sin(\\alpha)}$; eingesetzt in (1) ergibt sich (2).',
                                                                                                      'Es gilt $a = b \\cdot \\sin(\\alpha)$; eingesetzt in (1) ergibt sich (2).', 'Weil im Parallelogramm $h_a = b$ gilt und $\\sin(\\alpha) = 1$ ist.']))
    o.update(four('b1', f'$a \\approx {r1(a)}$ m; $\\overline{{BD}} \\approx {r1(bd)}$ m', [f'$a \\approx {r1(a)}$ m; $\\overline{{BD}} \\approx {r1(ac)}$ m', f'$a \\approx {r1(A / b)}$ m; $\\overline{{BD}} \\approx {r1(math.sqrt((A / b) ** 2 + b * b - 2 * A * math.cos(ra)))}$ m',
                                                                                           f'$a \\approx {r1(A / (b * math.cos(ra)))}$ m; $\\overline{{BD}} \\approx {r1(bd)}$ m', f'$a \\approx {r1(a)}$ m; $\\overline{{BD}} \\approx {r1(math.sqrt(a * a + b * b))}$ m']))
    tx = lambda c: f'Er {"nimmt um " + de(round(abs(c), 1)) + " % zu" if c > 0 else "nimmt um " + de(round(abs(c), 1)) + " % ab"}.'
    o.update(four('c1', tx(ch), [tx(-ch), tx((f + h - 1) * 100) if abs((f + h - 1) * 100 - ch) > 0.05 and abs(f + h - 1) > 1e-3 else tx(ch * 2), tx(f * h * 100), tx((f - h) * 100) if abs((f - h) * 100 - ch) > 0.05 else tx(ch + 50)]))
    V.append(o)
T.write(V)
