import sys, math, itertools
sys.path.insert(0, '/private/tmp/claude-501/s/534972888724/scratchpad/gen')
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Funktionen/Exponentialfunktion'
G = Gen(S, fmt='BHS_TEIL_A', grade=10, seed=5151)
bc.init(G)
C = ['A3 1.3']
TAGS = ['exponentialfunktion']
LN = math.log


def e(x, d=5):
    return f'{round(x, d):g}'


def pc(p):  # Prozent als Faktor 1,0p
    return dm(round(1 + p / 100, 5))


# ---------------------------------------------------------------- Unter Wasser b) (Graph + 1 aus 4)
V = []
for E0, h, q in grid([50000, 40000, 60000, 30000, 80000], [6, 5, 8, 4, 10], [10, 20, 5, 25], n=300):
    b = 0.5 ** (1 / h)
    t = h * LN(100 / q) / LN(2)
    addmc(V, [f'$\\approx {r(t, 1)}$ m', f'$\\approx {r(h * q / 50, 1)}$ m', f'$\\approx {r(t / 2, 1)}$ m', f'$\\approx {r(h * (100 / q) / 2, 1)}$ m'],
          E0=E0, h=h, q=q, fx=f'{E0}\\cdot{e(b)}^x', xm=round(3.2 * h, 3), ym=round(E0 * 1.1, 3))
G.mc('unter-wasser-beleuchtung-halbierung', 'ms_unter-wasser-b', 'Unter Wasser', 2, 3, TAGS + ['halbwertszeit', 'graph'], V, 14, 'Unter Wasser', C,
     '''Die Beleuchtungsstärke unter Wasser nimmt mit zunehmender Tiefe exponentiell ab. Direkt unter der Wasseroberfläche beträgt sie $[[o.E0]]$ Lux; alle $[[o.h]]$ m halbiert sie sich (siehe Graph, $x$ … Tiefe in m, $f(x)$ … Beleuchtungsstärke in Lux).

Kreuzen Sie an, in welcher Tiefe die Beleuchtungsstärke nur mehr $[[o.q]]\\,\\%$ des Werts an der Oberfläche beträgt.''',
     'Ansatz: $f(x) = [[o.E0]] \\cdot 0{,}5^{\\frac{x}{[[o.h]]}}$. Gleichung $0{,}5^{\\frac{x}{[[o.h]]}} = \\frac{[[o.q]]}{100}$ logarithmieren.',
     '$x = [[o.h]] \\cdot \\frac{\\ln([[o.q]]/100)}{\\ln(0{,}5)}$: [[o.A]].',
     figs=funcfig('Fallender Exponentialgraph der Beleuchtungsstärke in Abhängigkeit von der Tiefe.', [('fx', 'f')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Holzbestände a) (Lückentext)
V = []
for N0, p, n in grid([36000, 30000, 42000, 25000, 48000], [2.7, 2.5, 3.2, 1.8, 2.2], [10, 15, 20], n=300):
    f = 1 + p / 100
    addgap(V, [f'$f(t) = {num(N0)} \\cdot {pc(p)}^t$', f'$f(t) = {num(N0)} \\cdot {dm(p)}^t$', f'$f(t) = {num(N0)} + {r(N0 * p / 100, 0)} \\cdot t$'],
           [f'$\\approx {num(round(N0 * f ** n))}$ m³', f'$\\approx {num(round(N0 * (1 + n * p / 100)))}$ m³', f'$\\approx {num(round(N0 * f ** (n - 1)))}$ m³'],
           N0=num(N0), p=dm(p), n=n)
G.gap('holzbestand-prozentuelles-wachstum', 'ms_holzbestaende-a', 'Wachstum von Holzbeständen', 1, 2, TAGS + ['wachstum', 'prozent'], V, 14, 'Wachstum von Holzbeständen', C,
      f'''Der Holzbestand eines Waldes wächst jährlich um $[[o.p]]\\,\\%$ bezogen auf den Bestand des jeweiligen Vorjahres. Zu Beobachtungsbeginn ($t = 0$) beträgt er $[[o.N0]]$ m³.

$t$ … Zeit in Jahren, $f(t)$ … Holzbestand in m³

{GAPTXT}

Der Holzbestand wird durch **(1)** beschrieben; nach $[[o.n]]$ Jahren beträgt er **(2)**.''',
      'Wachstum um $p\\,\\%$ bedeutet Multiplikation mit $1 + \\frac{p}{100}$ pro Jahr.',
      '(1) [[o.g1a]]; (2) $f([[o.n]])$ [[o.g2a]].')

# ---------------------------------------------------------------- Halbwertszeit des Wissens a) (Zeichnen → 2 aus 5 Punkte)
V = []
for T, W0 in grid([5, 4, 6, 8, 3, 10], [100, 200, 80, 120], n=300):
    pts = [(T, W0 / 2), (2 * T, W0 / 4), (3 * T, W0 / 8), (T / 2, W0 / math.sqrt(2)), (4 * T, W0 / 16)]
    wr = [(T, W0 * 0.75), (2 * T, 0), (2 * T, W0 / 2 - W0 / 4 + W0 / 8 + 1), (3 * T, W0 / 6), (T / 2, W0 * 0.75), (4 * T, W0 / 4)]
    v = {'T': T, 'W0': W0}
    for i, (x, y) in enumerate(pts):
        v[f'R{i + 1}'] = f'$P = ({r(x, 1)} \\mid {r(y, 2)})$'
    for i, (x, y) in enumerate(wr):
        v[f'F{i + 1}'] = f'$P = ({r(x, 1)} \\mid {r(y, 2)})$'
    V.append(v)
G.mc2('halbwertszeit-wissen-graphpunkte', 'ms_halbwertszeit-wissen-a', 'Halbwertszeit des Wissens', 2, 3, TAGS + ['halbwertszeit', 'graph'], V, 15, 'Halbwertszeit des Wissens', C,
      '''Unter der „Halbwertszeit des Wissens“ versteht man die Zeitspanne, nach der die Hälfte des Wissens eines Fachgebiets veraltet ist. In einem Fachgebiet beträgt sie $[[o.T]]$ Jahre. Zu Beginn ($t = 0$) ist das gesamte Wissen von $[[o.W0]]$ Einheiten aktuell.

Der Graph der Funktion $N$ ($t$ … Zeit in Jahren, $N(t)$ … aktuelles Wissen in Einheiten) soll gezeichnet werden. Kreuzen Sie die beiden Punkte an, die auf diesem Graphen liegen.''',
      'Nach jeder Halbwertszeit halbiert sich der Wert. Nach einer halben Halbwertszeit ist der Faktor $0{,}5^{0{,}5} = \\frac{1}{\\sqrt{2}}$.',
      '$N(t) = [[o.W0]] \\cdot 0{,}5^{\\frac{t}{[[o.T]]}}$. Auf dem Graphen liegen die Punkte, deren Koordinaten diese Gleichung erfüllen.', nR=5, nF=6)

# ---------------------------------------------------------------- Halbwertszeit des Wissens b) (1 aus 5 Gleichung)
V = []
for T, W0 in grid([3, 2, 4, 5, 6, 7, 8], [100, 50, 200, 80], n=300):
    opts = [f'$N(t) = {W0} \\cdot 0{{,}}5^{{\\frac{{t}}{{{T}}}}}$', f'$N(t) = {W0} \\cdot 0{{,}}5^{{{T} \\cdot t}}$',
            f'$N(t) = {W0} \\cdot 2^{{\\frac{{t}}{{{T}}}}}$', f'$N(t) = {W0} - \\frac{{{W0}}}{{{2 * T}}} \\cdot t$',
            f'$N(t) = \\frac{{{W0}}}{{2}} \\cdot 0{{,}}5^{{t}}$']
    V.append({'A': opts[0], 'B': opts[1], 'C': opts[2], 'D': opts[3], 'E': opts[4], 'T': T, 'W0': W0})
G.mc('halbwertszeit-wissen-gleichung', 'ms_halbwertszeit-wissen-b', 'Halbwertszeit des Wissens', 1, 2, TAGS + ['halbwertszeit', 'funktionsgleichung'], V, 16, 'Halbwertszeit des Wissens', C,
     '''In einem anderen Fachgebiet beträgt die Halbwertszeit des Wissens $[[o.T]]$ Jahre. Zu Beginn sind $[[o.W0]]$ Einheiten des Wissens aktuell.

$t$ … Zeit in Jahren, $N(t)$ … aktuelles Wissen in Einheiten

Kreuzen Sie die zutreffende Funktionsgleichung an.''',
     'Nach $t = [[o.T]]$ Jahren muss $N(t) = \\frac{[[o.W0]]}{2}$ gelten.',
     'Richtig ist [[o.A]], denn für $t = [[o.T]]$ ist der Exponent $1$.', keys='ABCDE')

# ---------------------------------------------------------------- Halbwertszeit des Wissens c) (Zuordnung)
V = []
for k, n1, n2 in grid([0.0693, 0.1386, 0.0462, 0.0347, 0.1155, 0.0866], [7, 5, 3, 10], [2, 4, 6, 12], n=300):
    if n1 == n2:
        continue
    T = LN(2) / k
    V.append({'k': dm(k), 'n1': n1, 'n2': n2,
              'l1': f'Abnahme in Prozent nach {n1} Jahren', 'l2': 'Halbwertszeit in Jahren', 'l3': 'jährliche Abnahme in Prozent',
              'l4': f'aktuelles Wissen nach {n2} Jahren in Einheiten',
              'r1': f'$\\approx {r(100 * (1 - math.exp(-k * n1)), 1)}$', 'r2': f'$\\approx {r(T, 1)}$', 'r3': f'$\\approx {r(100 * (1 - math.exp(-k)), 2)}$',
              'r4': f'$\\approx {r(100 * math.exp(-k * n2), 1)}$', 'r5': f'$\\approx {r(100 * k * n1, 1)}$', 'r6': f'$\\approx {r(100 * math.exp(-k * n1), 1)}$'})
G.match('halbwertszeit-wissen-e-funktion', 'ms_halbwertszeit-wissen-c', 'Halbwertszeit des Wissens', 2, 4, TAGS + ['halbwertszeit', 'e-funktion', 'prozent'], V, 16, 'Halbwertszeit des Wissens', C,
        '''Das aktuelle Wissen eines Fachgebiets wird beschrieben durch

$N(t) = 100 \\cdot e^{-[[o.k]] \\cdot t}$

$t$ … Zeit in Jahren, $N(t)$ … aktuelles Wissen in Einheiten

Ordnen Sie den vier Größen jeweils den zutreffenden (gerundeten) Wert zu.''',
        'Abnahme in Prozent $= 100 - N(t)$, weil $N(0) = 100$ ist. Halbwertszeit: $e^{-[[o.k]] \\cdot T} = 0{,}5$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].', calc=True)

# ---------------------------------------------------------------- Medikament a) (Lückentext)
V = []
for M0, p, M1 in grid([700, 600, 800, 500, 900], [8, 10, 6, 12, 15], [100, 150, 200], n=300):
    q = 1 - p / 100
    t = LN(M1 / M0) / LN(q)
    addgap(V, [f'$M(t) = {M0} \\cdot {dm(round(q, 2))}^t$', f'$M(t) = {M0} \\cdot {dm(round(1 + p / 100, 2))}^t$', f'$M(t) = {M0} - {p} \\cdot t$'],
           [f'$\\approx {r(t, 1)}$ h', f'$\\approx {r((M0 - M1) / (M0 * p / 100), 1)}$ h', f'$\\approx {r(t / 2, 1)}$ h'],
           M0=M0, p=p, M1=M1)
G.gap('medikament-abbau-prozent-zeit', 'ms_medikament-a', 'Medikament', 2, 3, TAGS + ['abnahme', 'prozent', 'logarithmus'], V, 16, 'Medikament', C,
      f'''Einem Patienten wird ein Medikament verabreicht. Unmittelbar danach befinden sich $[[o.M0]]$ µg des Wirkstoffs im Blut. Die Wirkstoffmenge nimmt pro Stunde um $[[o.p]]\\,\\%$ bezogen auf den Wert der Vorstunde ab.

$t$ … Zeit in h, $M(t)$ … Wirkstoffmenge in µg

{GAPTXT}

Die Wirkstoffmenge wird durch **(1)** beschrieben; auf $[[o.M1]]$ µg ist sie nach **(2)** gesunken.''',
      'Abnahme um $p\\,\\%$: Faktor $1 - \\frac{p}{100}$. Zur Berechnung der Zeit die Gleichung logarithmieren.',
      '(1) [[o.g1a]]; (2) $[[o.M0]] \\cdot (1 - [[o.p]]/100)^t = [[o.M1]]$ liefert [[o.g2a]].')

# ---------------------------------------------------------------- Weltbevölkerung a) S. 17 (1 aus 4)
V = []
for y0, y1, P0, P1 in grid([1850, 1800, 1900], [1950, 1930, 1970, 2000], [1.26, 1.0, 1.65, 0.98], [2.536, 2.07, 3.0, 2.4], n=300):
    if y1 <= y0 or P1 <= P0:
        continue
    n = y1 - y0
    p = 100 * ((P1 / P0) ** (1 / n) - 1)
    addmc(V, [f'$\\approx {r(p, 2)}\\,\\%$', f'$\\approx {r(100 * (P1 - P0) / P0 / n, 2)}\\,\\%$', f'$\\approx {r(p * 10, 2)}\\,\\%$', f'$\\approx {r(100 * (P1 / P0) ** (1 / n), 2)}\\,\\%$'],
          y0=y0, y1=y1, P0=dm(P0), P1=dm(P1))
G.mc('weltbevoelkerung-jaehrliche-zunahme', 'ms_weltbevoelkerung-a-17', 'Weltbevölkerung', 2, 2, TAGS + ['wachstum', 'prozent'], V, 17, 'Weltbevölkerung', C,
     '''Im Jahr $[[o.y0]]$ betrug die Weltbevölkerung $[[o.P0]]$ Milliarden Menschen, im Jahr $[[o.y1]]$ waren es $[[o.P1]]$ Milliarden.

Die Weltbevölkerung soll in diesem Zeitraum durch eine Exponentialfunktion modelliert werden. Kreuzen Sie die zugehörige jährliche prozentuelle Zunahme an.''',
     'Ansatz $[[o.P0]] \\cdot a^n = [[o.P1]]$ mit $n = [[o.y1]] - [[o.y0]]$. Die Zunahme ist $(a - 1) \\cdot 100\\,\\%$.',
     '$a = \\left(\\frac{[[o.P1]]}{[[o.P0]]}\\right)^{\\frac{1}{[[o.y1]] - [[o.y0]]}}$, also [[o.A]].', calc=True)

# ---------------------------------------------------------------- Grippeerkrankungen a) (Lückentext)
V = []
for N0, N1, d0, d1 in grid([2000, 1500, 3000, 1200], [4000, 5000, 6000, 3600], [10, 5, 3, 8], [21, 18, 15, 25], n=400):
    if N1 <= N0 or d1 <= d0:
        continue
    n = d1 - d0
    a = (N1 / N0) ** (1 / n)
    addgap(V, [f'${r(a, 4)}$', f'${r(N1 / N0, 4)}$', f'${r(1 + (N1 - N0) / N0 / n, 4)}$'],
           [f'$\\approx {r(100 * (a - 1), 2)}\\,\\%$', f'$\\approx {r(100 * a, 2)}\\,\\%$', f'$\\approx {r(100 * (N1 - N0) / N0 / n, 2)}\\,\\%$'],
           N0=num(N0), N1=num(N1), d0=d0, d1=d1)
G.gap('grippe-taegliche-zunahme', 'ms_grippe-a', 'Grippeerkrankungen', 2, 3, TAGS + ['wachstum', 'prozent'], V, 17, 'Grippeerkrankungen', C,
      f'''Am $[[o.d0]]$. Februar waren in einer Stadt $[[o.N0]]$ Personen an Grippe erkrankt, am $[[o.d1]]$. Februar $[[o.N1]]$ Personen. Die Anzahl der Erkrankten nimmt in diesem Zeitraum näherungsweise exponentiell zu.

{GAPTXT}

Der tägliche Wachstumsfaktor beträgt **(1)**; das entspricht einer täglichen Zunahme um **(2)**.''',
      'Zwischen den beiden Tagen liegen $[[o.d1]] - [[o.d0]]$ Tage. Wachstumsfaktor $a$ aus $[[o.N0]] \\cdot a^n = [[o.N1]]$.',
      '(1) $a = \\left(\\frac{[[o.N1]]}{[[o.N0]]}\\right)^{1/([[o.d1]] - [[o.d0]])}$ = [[o.g1a]]; (2) [[o.g2a]].', calc=True)

# ---------------------------------------------------------------- Sonnenblumen b) (1 aus 4)
V = []
for h0, t, h1 in grid([6.2, 5.5, 7, 4.8, 8.1], [17, 12, 20, 15, 10], [38.6, 30.2, 45.5, 52], n=300):
    a = (h1 / h0) ** (1 / t)
    addmc(V, [f'$a \\approx {r(a, 4)}$', f'$a \\approx {r(h1 / h0 / t, 4)}$', f'$a \\approx {r((h1 - h0) / t, 4)}$', f'$a \\approx {r((h1 / h0) ** (1 / (t + 1)), 4)}$'],
          h0=dm(h0), t=t, h1=dm(h1))
G.mc('sonnenblume-basis-berechnen', 'ms_sonnenblumen-b', 'Sonnenblumen', 1, 2, TAGS + ['parameter'], V, 18, 'Sonnenblumen', C,
     '''Die Höhe einer Sonnenblume lässt sich in einem bestimmten Zeitintervall näherungsweise durch die Funktion $h$ beschreiben:

$h(t) = [[o.h0]] \\cdot a^t$

$t$ … Zeit ab Beobachtungsbeginn in Tagen, $h(t)$ … Höhe in cm

Zum Zeitpunkt $t = [[o.t]]$ beträgt die Höhe $[[o.h1]]$ cm. Kreuzen Sie den zutreffenden Wert von $a$ an.''',
     'Gleichung $[[o.h0]] \\cdot a^{[[o.t]]} = [[o.h1]]$ nach $a$ umformen: dividieren, dann die $[[o.t]]$-te Wurzel ziehen.',
     '$a = \\sqrt[[[o.t]]]{\\frac{[[o.h1]]}{[[o.h0]]}}$: [[o.A]].', calc=True)

# ---------------------------------------------------------------- Kunststoffmüll a) (2 aus 5)
V = []
for M0, p, k in grid([2, 1.5, 3, 2.5], [8.5, 7, 9, 6.5, 10], [4, 3, 5], n=300):
    q = 1 + p / 100
    tk = LN(k) / LN(q)
    t2 = LN(2) / LN(q)
    V.append({'M0': dm(M0), 'p': dm(p), 'k': k, 'kw': {3: 'verdreifacht', 4: 'vervierfacht', 5: 'verfünffacht'}[k],
              'R1': f'$f(t) = {dm(M0)} \\cdot {pc(p)}^t$', 'R2': f'Die Masse {{3: "verdreifacht", 4: "vervierfacht", 5: "verfünffacht"}}[k] sich jeweils in rund ${r(tk, 1)}$ Jahren.',
              'R3': f'Die Masse verdoppelt sich jeweils in rund ${r(t2, 1)}$ Jahren.',
              'F1': f'$f(t) = {dm(M0)} \\cdot {dm(p)}^t$', 'F2': f'$f(t) = {dm(M0)} + {r(M0 * p / 100, 3)} \\cdot t$',
              'F3': f'Die Masse verdoppelt sich jeweils in rund ${r(100 / p, 1)}$ Jahren.' if abs(100 / p - t2) > 0.15 else f'Die Masse verdoppelt sich jeweils in rund ${r(2 * t2, 1)}$ Jahren.',
              'F4': f'Im Jahr 1960 betrug die Masse rund ${r(M0 * (1 + 10 * p / 100), 2)}$ Millionen Tonnen.'})
for v in V:
    v['R2'] = v['R2'].replace('{3: "verdreifacht", 4: "vervierfacht", 5: "verfünffacht"}[k]', v['kw'])
G.mc2('kunststoffmuell-gleichung-vervielfachung', 'ms_kunststoffmuell-a', 'Kunststoffmüll', 2, 3, TAGS + ['wachstum', 'verdopplungszeit'], V, 18, 'Kunst', C,
      '''Die jährlich weltweit produzierte Masse an Kunststoff wird näherungsweise durch die Exponentialfunktion $f$ beschrieben ($t$ … Zeit in Jahren mit $t = 0$ für 1950, $f(t)$ … Masse in Millionen Tonnen).

Im Jahr 1950 betrug die Masse $[[o.M0]]$ Millionen Tonnen; seitdem stieg sie jährlich um $[[o.p]]\\,\\%$ im Vergleich zum Vorjahr.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Wachstumsfaktor $1 + \\frac{[[o.p]]}{100}$. Die Zeit für eine Vervielfachung um den Faktor $k$ ist $\\frac{\\ln(k)}{\\ln(1 + [[o.p]]/100)}$ und hängt nicht vom Startwert ab.',
      'Zutreffend sind die Gleichung mit dem Faktor $1 + \\frac{[[o.p]]}{100}$ und die mit Logarithmen berechneten Vervielfachungszeiten.', nR=3, nF=4)

# ---------------------------------------------------------------- Sozialausgaben (1) b) (Zuordnung: Modell → Gleichung)
V = []
for S0, p in grid([102.5, 95.3, 110.2, 88.4, 120.6], [2.5, 3, 1.8, 2.2, 3.5], n=300):
    V.append({'S0': dm(S0), 'p': dm(p), 'd': r(S0 * p / 100, 2),
              'l1': f'jährliche Zunahme um ${dm(p)}\\,\\%$ bezogen auf das Vorjahr', 'l2': f'jährliche Zunahme um ${r(S0 * p / 100, 2)}$ Milliarden Euro',
              'l3': f'jährliche Abnahme um ${dm(p)}\\,\\%$ bezogen auf das Vorjahr',
              'r1': f'$S(t) = {dm(S0)} \\cdot {pc(p)}^t$', 'r2': f'$S(t) = {dm(S0)} + {r(S0 * p / 100, 2)} \\cdot t$',
              'r3': f'$S(t) = {dm(S0)} \\cdot {dm(round(1 - p / 100, 5))}^t$', 'r4': f'$S(t) = {dm(S0)} \\cdot {dm(p)}^t$',
              'r5': f'$S(t) = {dm(S0)} - {r(S0 * p / 100, 2)} \\cdot t$'})
G.match('sozialausgaben-modelle-zuordnen', 'ms_sozialausgaben-1-b', 'Sozialausgaben (1)', 1, 2, TAGS + ['lineare-funktion', 'modell'], V, 18, 'Sozialausgaben (1)', C,
        '''Im Jahr 2015 betrugen die Sozialausgaben in Österreich $[[o.S0]]$ Milliarden Euro. Für die Zeit ab 2015 werden verschiedene Modelle betrachtet.

$t$ … Zeit ab 2015 in Jahren, $S(t)$ … Sozialausgaben zur Zeit $t$ in Milliarden Euro

Ordnen Sie den drei Modellannahmen jeweils die zutreffende Funktionsgleichung zu.''',
        'Prozentuelle Änderung → Exponentialfunktion mit Faktor $1 \\pm \\frac{p}{100}$; gleichbleibende absolute Änderung → lineare Funktion.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]].', nl=3, nr=5)

# ---------------------------------------------------------------- Pflanzenwachstum c) (1 aus 5 Formel)
V = []
for p, n in grid([0.5, 0.8, 1.2, 0.4, 1.5, 2], [10, 7, 14, 20, 30], n=300):
    f = pc(p)
    opts = [f'$H = H_0 \\cdot {f}^{{{n}}}$', f'$H = H_0 \\cdot {dm(p)}^{{{n}}}$', f'$H = H_0 + {n} \\cdot {dm(round(p / 100, 4))}$',
            f'$H = H_0 \\cdot (1 + {n} \\cdot {dm(p)})$', f'$H = H_0 \\cdot {f} \\cdot {n}$']
    V.append({'A': opts[0], 'B': opts[1], 'C': opts[2], 'D': opts[3], 'E': opts[4], 'p': dm(p), 'n': n})
G.mc('pflanzenwachstum-formel-hoehe', 'ms_pflanzenwachstum-c', 'Pflanzenwachstum', 1, 1, TAGS + ['wachstum', 'formel'], V, 19, 'Pflanzenwachstum', C,
     '''Die Höhe einer Pflanze wird täglich zu Mittag gemessen. Zu Beobachtungsbeginn hat sie die Höhe $H_0$. Sie wächst um $[[o.p]]\\,\\%$ pro Tag bezogen auf die Höhe des jeweils vorangegangenen Tages.

Kreuzen Sie die zutreffende Formel zur Berechnung der Höhe $H$ dieser Pflanze $[[o.n]]$ Tage nach Beobachtungsbeginn an.''',
     'Jeden Tag wird mit demselben Faktor $1 + \\frac{[[o.p]]}{100}$ multipliziert.',
     'Nach $[[o.n]]$ Tagen: [[o.A]].', keys='ABCDE')

# ---------------------------------------------------------------- Streaming a) (Zuordnung Fragen → Antworten)
V = []
for K0, p, m, K1 in grid([1000, 500, 2000, 800, 1200], [20, 15, 25, 10, 12], [7, 5, 6, 9], [8000, 5000, 10000], n=400):
    q = 1 + p / 100
    tK = LN(K1 / K0) / LN(q)
    if tK > 12 or tK < 1 or K1 <= K0:
        continue
    V.append({'K0': num(K0), 'p': p, 'm': m, 'K1': num(K1),
              'l1': 'Gleichung der Funktion', 'l2': f'Anzahl der Kunden für $t = {m}$', 'l3': f'Zeit, bis die Anzahl erstmals ${num(K1)}$ übersteigt',
              'l4': 'Verdopplungszeit',
              'r1': f'$K(t) = {num(K0)} \\cdot {pc(p)}^t$', 'r2': f'$\\approx {num(round(K0 * q ** m))}$', 'r3': f'$\\approx {r(tK, 1)}$ Monate',
              'r4': f'$\\approx {r(LN(2) / LN(q), 1)}$ Monate', 'r5': f'$K(t) = {num(K0)} + {num(round(K0 * p / 100))} \\cdot t$',
              'r6': f'$\\approx {num(round(K0 * (1 + m * p / 100)))}$'})
G.match('streaming-kundenzahl-monatlich', 'ms_streaming-a', 'Streaming', 2, 4, TAGS + ['wachstum', 'logarithmus'], V, 19, 'Streaming', C,
        '''Bei der Markteinführung eines Streaming-Angebots ($t = 0$) nutzen $[[o.K0]]$ Kunden dieses Angebot. Die Anzahl der Kunden steigt im 1. Jahr pro Monat jeweils um etwa $[[o.p]]\\,\\%$ bezogen auf die Anzahl des jeweiligen Vormonats.

$t$ … Zeit in Monaten, $K(t)$ … Anzahl der Kunden

Ordnen Sie den vier Fragestellungen jeweils die zutreffende Antwort zu.''',
        'Faktor $1 + \\frac{[[o.p]]}{100}$ pro Monat; Zeitpunkte über Logarithmieren berechnen.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]]; [[o.l4]] → [[o.r4]].')

# ---------------------------------------------------------------- Sonnenlicht und Vitamin D b) (1 aus 5, Halbwertszeit)
V = []
fr = {1: 'die Hälfte', 2: 'ein Viertel', 3: 'ein Achtel', 4: 'ein Sechzehntel'}
for T in [40, 30, 35, 45, 50, 25, 20, 60]:
    for n in [2, 3, 4]:
        for perm in itertools.permutations([1, 2, 3, 4], 2):
            wrong = []
            # falsche Kombinationen Tage ↔ Anteil
            for k in [1, 2, 3, 4]:
                if k != n:
                    wrong.append(f'Nach ${(k + 1) * T}$ Tagen ist noch {fr[k]} von $N_0$ vorhanden.')
            wrong.append(f'Nach ${int(2.5 * T)}$ Tagen ist noch ein Drittel von $N_0$ vorhanden.')
            if perm[0] == perm[1]:
                continue
            V.append({'T': T, 'A': f'Nach ${n * T}$ Tagen ist noch {fr[n]} von $N_0$ vorhanden.',
                      'B': wrong[0], 'C': wrong[1], 'D': wrong[2], 'E': wrong[3]})
            break
G.R.shuffle(V)
V2 = []
for v in V:
    W = [v['B'], v['C'], v['D'], v['E']]
    for p in itertools.permutations(W):
        V2.append({**v, 'B': p[0], 'C': p[1], 'D': p[2], 'E': p[3]})
        if len([x for x in V2 if x['A'] == v['A'] and x['T'] == v['T']]) >= 2:
            break
G.mc('vitamin-d-halbwertszeit-aussage', 'ms_vitamin-d-b', 'Sonnenlicht und Vitamin D', 2, 2, TAGS + ['halbwertszeit'], V2, 20, 'Sonnenlicht', C,
     '''Die Vitamin-D-Konzentration im Blut sinkt ab Herbstbeginn exponentiell. Im Modell beträgt die Halbwertszeit beim Abbau von Vitamin D $[[o.T]]$ Tage; $N_0$ ist die Konzentration zu Herbstbeginn.

Kreuzen Sie die zutreffende Aussage an.''',
     'Nach $n$ Halbwertszeiten ist noch der Anteil $\\left(\\frac{1}{2}\\right)^n$ vorhanden.',
     'Zutreffend: [[o.A]]', keys='ABCDE')

# ---------------------------------------------------------------- Raucherentwöhnung b) (Lückentext)
V = []
for N0, t1, N1 in grid([20, 15, 25, 18, 12], [2, 3, 1.5, 4], [9.5, 7, 11, 8.2, 6], n=300):
    if N1 >= N0 * 0.8 or N1 <= N0 * 0.15:
        continue
    a = (N1 / N0) ** (1 / t1)
    T = LN(0.5) / LN(a)
    addgap(V, [f'$a \\approx {r(a, 4)}$', f'$a \\approx {r(N1 / N0, 4)}$', f'$a \\approx {r(1 - (N0 - N1) / N0 / t1 + 0.013, 4)}$'],
           [f'$\\approx {r(T, 2)}$ h', f'$\\approx {r(T * 2, 2)}$ h', f'$\\approx {r(0.5 / (1 - a), 2)}$ h'],
           N0=dm(N0), t1=dm(t1), N1=dm(N1))
G.gap('nikotin-abbau-halbwertszeit', 'ms_raucherentwoehnung-b', 'Raucherentwöhnung', 2, 3, TAGS + ['halbwertszeit', 'parameter'], V, 21, 'Raucherentwöhnung', C,
      f'''Die Nikotinmenge im Körper wird durch $N(t) = N_0 \\cdot a^t$ beschrieben ($t$ … Zeit seit der letzten Zigarette in h, $N(t)$ … Nikotinmenge in mg).

Unmittelbar nach der letzten Zigarette befinden sich $[[o.N0]]$ mg Nikotin im Körper, $[[o.t1]]$ h später noch $[[o.N1]]$ mg.

{GAPTXT}

Für den Parameter gilt **(1)**; die Halbwertszeit für den Abbau von Nikotin beträgt **(2)**.''',
      '$a$ aus $[[o.N0]] \\cdot a^{[[o.t1]]} = [[o.N1]]$; Halbwertszeit aus $a^T = 0{,}5$.',
      '(1) [[o.g1a]]; (2) $T = \\frac{\\ln(0{,}5)}{\\ln(a)}$ [[o.g2a]].', calc=True)

# ---------------------------------------------------------------- Käse a) (Zeichnen → Graph + 2 aus 5)
V = []
for m0, n, m1 in grid([0.19, 0.2, 0.18, 0.16, 0.22], [15, 12, 10, 14], [0.06, 0.05, 0.08, 0.07], n=300):
    a = (m1 / m0) ** (1 / n)
    h = n // 2 + 1
    v = {'m0': dm(m0), 'n': n, 'm1': dm(m1), 'fx': f'{e(m0)}\\cdot{e(a)}^x', 'xm': n, 'ym': 0.25,
         'R1': f'$f(t) \\approx {dm(m0)} \\cdot {r(a, 4)}^t$', 'R2': f'Der Graph verläuft durch den Punkt $({h} \\mid {r(m0 * a ** h, 3)})$.',
         'R3': f'Die Masse nimmt pro Woche um rund ${r(100 * (1 - a), 1)}\\,\\%$ ab.',
         'F1': f'$f(t) \\approx {dm(m0)} \\cdot {r(m1 / m0, 4)}^t$', 'F2': f'Der Graph verläuft durch den Punkt $({h} \\mid {r((m0 + m1) / 2 - 0.01, 3)})$.',
         'F3': f'Die Masse nimmt pro Woche um rund ${r(100 * (m0 - m1) / m0 / n * 1.6, 1)}\\,\\%$ ab.',
         'F4': 'Der Graph ist in $[0; ' + str(n) + ']$ linksgekrümmt und steigend.'}
    V.append(v)
G.mc2('kaese-enzym-exponentielle-abnahme', 'ms_kaese-a', 'Käse', 2, 3, TAGS + ['abnahme', 'graph'], V, 22, 'Käse', C,
      '''Bei der Herstellung von Käse nimmt die Masse eines bestimmten Enzyms mit der Zeit exponentiell ab. Zu Beginn ($t = 0$) betrug die Masse $[[o.m0]]$ µg, nach $[[o.n]]$ Wochen $[[o.m1]]$ µg. Die Masse in µg in Abhängigkeit von der Zeit $t$ in Wochen wird durch die Exponentialfunktion $f$ beschrieben (siehe Graph).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Ansatz $f(t) = [[o.m0]] \\cdot a^t$ mit $f([[o.n]]) = [[o.m1]]$. Eine fallende Exponentialfunktion ist linksgekrümmt, aber nicht steigend.',
      '$a = \\left(\\frac{[[o.m1]]}{[[o.m0]]}\\right)^{1/[[o.n]]}$; damit lassen sich Funktionswerte und die wöchentliche Abnahme überprüfen.', nR=3, nF=4,
      figs=funcfig('Fallender Exponentialgraph der Enzymmasse im Intervall von 0 bis zur letzten Messung.', [('fx', 'f')], ('0', 'o.xm'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- Weltbevölkerung a) S. 22 (Lückentext)
V = []
for P0, p in grid([2.536, 2.4, 3.0, 2.8, 3.7], [1.9, 2.1, 1.7, 1.5, 2.3, 1.2], n=300):
    q = 1 + p / 100
    addgap(V, [f'$N_1(t) = {dm(P0)} \\cdot {pc(p)}^t$', f'$N_1(t) = {dm(P0)} \\cdot {dm(p)}^t$', f'$N_1(t) = {dm(P0)} \\cdot (1 + {dm(p)} \\cdot t)$'],
           [f'$\\approx {r(LN(2) / LN(q), 1)}$ Jahren', f'$\\approx {r(100 / p, 1)}$ Jahren' if abs(100 / p - LN(2) / LN(q)) > 0.15 else f'$\\approx {r(200 / p, 1)}$ Jahren', f'$\\approx {r(LN(2 * P0) / LN(q), 1)}$ Jahren'],
           P0=dm(P0), p=dm(p))
G.gap('weltbevoelkerung-verdopplungszeit', 'ms_weltbevoelkerung-a-22', 'Weltbevölkerung', 1, 2, TAGS + ['verdopplungszeit'], V, 22, 'Weltbevölkerung', C,
      f'''Im Jahr 1950 betrug die Weltbevölkerung $[[o.P0]]$ Milliarden Menschen. In einem Modell wächst sie ab 1950 um jeweils $[[o.p]]\\,\\%$ pro Jahr im Vergleich zum Vorjahr.

$t$ … Zeit in Jahren mit $t = 0$ für 1950, $N_1(t)$ … Weltbevölkerung in Milliarden Menschen

{GAPTXT}

Das Modell lautet **(1)**; die Weltbevölkerung verdoppelt sich darin jeweils in **(2)**.''',
      'Die Verdopplungszeit erfüllt $\\left(1 + \\frac{p}{100}\\right)^T = 2$ und hängt nicht vom Startwert ab.',
      '(1) [[o.g1a]]; (2) $T = \\frac{\\ln 2}{\\ln(1 + [[o.p]]/100)}$ [[o.g2a]].')

# ---------------------------------------------------------------- Bevölkerungswachstum in Afrika c) (2 aus 5, Tabelle)
V = []
base = [73.5, 95.3, 122.4, 158.6]
for s, Z in grid([1.0, 1.1, 0.9, 1.2, 0.8, 1.05, 0.95], [360, 300, 400, 450], n=300):
    vals = [round(b * s, 1) for b in base]
    q = vals[3] / vals[2]
    k = math.ceil(10 * LN(Z / vals[3]) / LN(q))
    yr = 2010 + k
    tab = '| Kalenderjahr | 1980 | 1990 | 2000 | 2010 |\n|---|---|---|---|---|\n| Bevölkerung in Millionen | ' + ' | '.join(dm(v) for v in vals) + ' |'
    rs = [vals[i + 1] / vals[i] for i in range(3)]
    V.append({'tab': tab, 'Z': Z,
              'R1': f'Die Quotienten aufeinanderfolgender Werte sind annähernd gleich (${r(rs[0], 2)}$; ${r(rs[1], 2)}$; ${r(rs[2], 2)}$).',
              'R2': f'Die Bevölkerungszahl übersteigt im Jahr ${yr}$ erstmals ${Z}$ Millionen.',
              'R3': f'Der jährliche Wachstumsfaktor beträgt rund ${r(q ** 0.1, 4)}$.',
              'F1': f'Die Differenzen aufeinanderfolgender Werte sind annähernd gleich (${r(vals[1] - vals[0], 1)}$; ${r(vals[2] - vals[1], 1)}$; ${r(vals[3] - vals[2], 1)}$).',
              'F2': f'Die Bevölkerungszahl übersteigt im Jahr ${yr + 6}$ erstmals ${Z}$ Millionen.',
              'F3': f'Der jährliche Wachstumsfaktor beträgt rund ${r(q, 4)}$.',
              'F4': f'Die Bevölkerungszahl übersteigt im Jahr ${yr - 7}$ erstmals ${Z}$ Millionen.'})
G.mc2('nigeria-exponentiell-nachweisen', 'ms_afrika-c', 'Bevölkerungswachstum in Afrika', 2, 4, TAGS + ['tabelle', 'quotienten'], V, 23, 'Bevölkerungswachstum in Afrika', C,
      '''Die nachstehende Tabelle zeigt die Bevölkerungsentwicklung eines afrikanischen Staates von 1980 bis 2010.

[[o.tab]]

Die Bevölkerungszahl soll weiterhin exponentiell wachsen; das Modell wird aus den Daten der Jahre 2000 und 2010 erstellt. Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Exponentielles Wachstum erkennt man an (annähernd) gleichen Quotienten bei gleichen Zeitabständen. Der Faktor für 10 Jahre ist $\\frac{N(2010)}{N(2000)}$.',
      'Zutreffend: annähernd konstante Quotienten bzw. der jährliche Faktor $\\left(\\frac{N(2010)}{N(2000)}\\right)^{0{,}1}$ und das damit berechnete Jahr.', nR=3, nF=4)

# ---------------------------------------------------------------- Sonnenaufgang a) (Zuordnung)
V = []
for E0, T, m in grid([80, 60, 100, 50, 120], [5, 4, 6, 8, 10], [10, 15, 20, 30], n=300):
    a = 2 ** (1 / T)
    V.append({'E0': E0, 'T': T, 'm': m,
              'l1': f'die Zahl ${E0}$', 'l2': f'der Parameter $a \\approx {r(a, 4)}$', 'l3': f'der Wert $E(-{m}) \\approx {r(E0 * a ** -m, 2)}$',
              'r1': 'Beleuchtungsstärke zum Zeitpunkt des Sonnenaufgangs in Lux', 'r2': 'Faktor, mit dem sich die Beleuchtungsstärke pro Minute vervielfacht',
              'r3': f'Beleuchtungsstärke {m} min vor Sonnenaufgang in Lux', 'r4': 'Zeitdauer in Minuten, in der sich die Beleuchtungsstärke verdoppelt',
              'r5': f'Zunahme der Beleuchtungsstärke in den ersten {m} min nach Sonnenaufgang in Lux'})
G.match('sonnenaufgang-parameter-deuten', 'ms_sonnenaufgang-a', 'Sonnenaufgang', 2, 2, TAGS + ['interpretation', 'verdopplungszeit'], V, 23, 'Sonnenaufgang', C,
        '''Während der Morgendämmerung wird es kontinuierlich heller. Die Beleuchtungsstärke bei klarem Himmel wird durch

$E(t) = [[o.E0]] \\cdot a^t$ mit $-60 \\leq t \\leq 30$

beschrieben ($t$ … Zeit in min, $t = 0$ ist der Zeitpunkt des Sonnenaufgangs; $E(t)$ … Beleuchtungsstärke in Lux). Die Beleuchtungsstärke verdoppelt sich alle $[[o.T]]$ min.

Ordnen Sie den drei Zahlen bzw. Werten jeweils ihre Bedeutung im Sachzusammenhang zu.''',
        '$E(0) = [[o.E0]]$. Aus $a^{[[o.T]]} = 2$ folgt $a = 2^{\\frac{1}{[[o.T]]}}$.',
        'Richtig: [[o.l1]] → [[o.r1]]; [[o.l2]] → [[o.r2]]; [[o.l3]] → [[o.r3]].', nl=3, nr=5)

# ---------------------------------------------------------------- Holzbestände b) (Lückentext)
V = []
for g0, p, G1, E in grid([31800, 30000, 28500, 33500], [2.5, 2, 3, 1.5], [33000, 32000, 35000, 36000], [96000, 75000, 120000, 108000], n=400):
    if G1 <= g0 * 1.01:
        continue
    q = 1 + p / 100
    dV = G1 - g0
    t = LN(G1 / g0) / LN(q)
    addgap(V, [f'$\\approx {r(E / dV, 2)}$ €', f'$\\approx {r(E / G1, 2)}$ €', f'$\\approx {r(E / g0, 2)}$ €'],
           [f'$\\approx {r(t, 2)}$ Jahren', f'$\\approx {r(dV / (g0 * p / 100), 2) if abs(dV / (g0 * p / 100) - t) > 0.05 else r(t * 1.5, 2)}$ Jahren', f'$\\approx {r(LN(dV) / LN(q), 2)}$ Jahren'],
           g0=num(g0), p=dm(p), G1=num(G1), E=num(E), q=pc(p))
G.gap('holzbestand-schlaegerung-preis-zeit', 'ms_holzbestaende-b', 'Wachstum von Holzbeständen', 2, 3, TAGS + ['logarithmus', 'kontext'], V, 24, 'Wachstum von Holzbeständen', C,
      f'''Der Holzbestand eines Waldes wird beschrieben durch

$g(t) = [[o.g0]] \\cdot [[o.q]]^t$

$t$ … Zeit in Jahren, $g(t)$ … Holzbestand in m³

Wenn der Holzbestand auf $[[o.G1]]$ m³ angewachsen ist, wird so viel geschlägert, dass wieder der Holzbestand zum Zeitpunkt $t = 0$ vorliegt. Für den Verkauf dieses Holzes betragen die Einnahmen € $[[o.E]]$.

{GAPTXT}

Der durchschnittliche Verkaufspreis für 1 m³ Holz beträgt **(1)**; auf $[[o.G1]]$ m³ ist der Bestand nach **(2)** angewachsen.''',
      'Geschlägert wird die Differenz $[[o.G1]] - [[o.g0]]$ m³. Die Zeit erhält man durch Logarithmieren von $g(t) = [[o.G1]]$.',
      '(1) $\\frac{[[o.E]]}{[[o.G1]] - [[o.g0]]}$ [[o.g1a]]; (2) [[o.g2a]].')

# ---------------------------------------------------------------- Tee a) (1 aus 4)
V = []
for L0, p, s, n in grid([33, 30, 35, 28, 40], [2, 1.5, 2.5, 3], [95, 90, 85, 80], [10, 8, 12, 5], n=400):
    q = 1 + p / 100
    addmc(V, [f'$\\approx {r(L0 * q ** n * s / 100, 2)}$ L', f'$\\approx {r(L0 * q ** n, 2)}$ L', f'$\\approx {r(L0 * (1 + n * p / 100) * s / 100, 2)}$ L',
              f'$\\approx {r(L0 * q ** n * (s / 100) ** n, 2)}$ L'],
          L0=L0, p=dm(p), s=s, n=n, y=2016 + n)
G.mc('tee-teebeutel-prognose', 'ms_tee-a', 'Tee', 2, 3, TAGS + ['prozent', 'prognose'], V, 24, 'Tee', C,
     '''Der jährliche Pro-Kopf-Verbrauch von Tee in Österreich lag im Jahr 2016 bei $[[o.L0]]$ L. Der Anteil des Tees, der mittels Teebeuteln zubereitet wurde, betrug $[[o.s]]\\,\\%$.

Annahmen: Der Pro-Kopf-Verbrauch steigt seit 2016 jedes Jahr im Vergleich zum Vorjahr um $[[o.p]]\\,\\%$ (exponentielles Wachstum). Der Anteil des Tees aus Teebeuteln bleibt gleich.

Kreuzen Sie an, wie viele Liter Tee im Jahr $[[o.y]]$ pro Kopf mittels Teebeuteln zubereitet werden.''',
     'Zuerst den Verbrauch im Jahr $[[o.y]]$ berechnen, dann davon $[[o.s]]\\,\\%$ nehmen; der Anteil wird nur einmal angewendet.',
     '$[[o.L0]] \\cdot (1 + [[o.p]]/100)^{[[o.n]]} \\cdot \\frac{[[o.s]]}{100}$: [[o.A]].', calc=True)

# ---------------------------------------------------------------- Baumwachstum a) (2 aus 5)
V = []
for u25, u50, u75 in grid([0.462, 0.42, 0.5, 0.38, 0.55], [1.256, 1.1, 1.35, 1.0, 1.4], [2.465, 2.2, 2.6, 2.05], n=300):
    b = (u50 / u25) ** (1 / 25)
    a = u25 / b ** 25
    f75 = a * b ** 75
    if f75 < u75 * 1.1:
        continue
    V.append({'u25': dm(u25), 'u50': dm(u50), 'u75': dm(u75),
              'R1': f'$b \\approx {r(b, 4)}$', 'R2': f'$a \\approx {r(a, 4)}$',
              'R3': f'Das Modell liefert für $t = 75$ rund ${r(f75, 2)}$ m statt ${dm(u75)}$ m und ist daher dort nicht angemessen.',
              'F1': f'$b \\approx {r(u50 / u25, 4)}$', 'F2': f'$a \\approx {r(u25, 4)}$' if abs(a - u25) > 0.01 else f'$a \\approx {r(2 * a, 4)}$',
              'F3': f'Das Modell liefert für $t = 75$ rund ${r(u75, 2)}$ m und ist daher auch dort angemessen.',
              'F4': f'$b \\approx {r((u50 - u25) / 25, 4)}$'})
G.mc2('baumumfang-exponentialmodell', 'ms_baumwachstum-a', 'Baumwachstum', 3, 4, TAGS + ['parameter', 'modellkritik'], V, 25, 'Baumwachstum', C,
      '''Die Tabelle enthält Messwerte des Umfangs eines Baumstamms in Abhängigkeit von seinem Alter.

| Alter $t$ in Jahren | 25 | 50 | 75 |
|---|---|---|---|
| Umfang $u$ in m | $[[o.u25]]$ | $[[o.u50]]$ | $[[o.u75]]$ |

Für die ersten 50 Jahre wird der Umfang durch $f(t) = a \\cdot b^t$ modelliert, wobei $f$ mit den Werten für 25 und 50 Jahre übereinstimmt.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$\\frac{f(50)}{f(25)} = b^{25}$. Danach $a$ aus $f(25) = [[o.u25]]$ berechnen und $f(75)$ mit der Tabelle vergleichen.',
      '$b = \\left(\\frac{[[o.u50]]}{[[o.u25]]}\\right)^{1/25}$, $a = \\frac{[[o.u25]]}{b^{25}}$.', nR=3, nF=4, calc=True)

# ---------------------------------------------------------------- Koffein b) (1 aus 4, Interpretation + Faktor)
V = []
for c0, k, dT in grid([6.42, 5.8, 7.1, 6.0], [0.05, 0.04, 0.06, 0.045, 0.055], [10, 15, 20], n=300):
    fac = math.exp(k * dT)
    T2 = LN(2) / k
    addmc(V, [f'Bei einem Anstieg um ${dT}$ °C nimmt die Löslichkeit auf das ${r(fac, 2)}$-Fache zu; bei rund ${r(T2, 1)}$ °C ist sie doppelt so hoch wie bei $0$ °C.',
              f'Bei einem Anstieg um ${dT}$ °C nimmt die Löslichkeit auf das ${r(1 + k * dT, 2)}$-Fache zu; bei rund ${r(T2, 1)}$ °C ist sie doppelt so hoch wie bei $0$ °C.',
              f'Bei einem Anstieg um ${dT}$ °C nimmt die Löslichkeit auf das ${r(fac, 2)}$-Fache zu; bei rund ${r(T2, 1)}$ °C beträgt die Löslichkeit $2$ g/L.',
              f'Bei einem Anstieg um ${dT}$ °C nimmt die Löslichkeit auf das ${r(fac, 2)}$-Fache zu; die Löslichkeit verdoppelt sich alle ${r(2 * T2, 1)}$ °C.'],
          c0=dm(c0), k=dm(k), dT=dT)
G.mc('koffein-loeslichkeit-faktor-deuten', 'ms_koffein-b', 'Koffein', 2, 3, TAGS + ['e-funktion', 'interpretation'], V, 25, 'Ko', C,
     '''Die Löslichkeit von Koffein in Wasser ist temperaturabhängig und wird näherungsweise beschrieben durch

$f(T) = [[o.c0]] \\cdot e^{[[o.k]] \\cdot T}$ mit $0 \\leq T \\leq 90$

$T$ … Temperatur in °C, $f(T)$ … Löslichkeit in g/L

Zusätzlich wird die Gleichung $2 \\cdot [[o.c0]] = [[o.c0]] \\cdot e^{[[o.k]] \\cdot T}$ gelöst. Kreuzen Sie die zutreffende Aussage an.''',
     'Der Faktor bei einem Anstieg um $\\Delta T$ ist $e^{[[o.k]] \\cdot \\Delta T}$ und unabhängig von der Ausgangstemperatur.',
     'Faktor $e^{[[o.k]] \\cdot [[o.dT]]}$; die Lösung $T = \\frac{\\ln 2}{[[o.k]]}$ ist die Temperatur mit doppelter Löslichkeit gegenüber $0$ °C: [[o.A]].', calc=True)

print('fertig')
