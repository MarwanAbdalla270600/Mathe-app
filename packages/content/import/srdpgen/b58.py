"""SRDP Integralrechnung, S. 38–45."""
import sys, math, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import blcommon as bc
from blcommon import r, grid, addgap, addmc, GAPTXT

S = 'Analysis/Integralrechnung'
G = Gen(S, fmt='BHS_TEIL_A', grade=12, seed=5858)
bc.init(G)
C3 = ['A4 1.3']
TAGS = ['integralrechnung']
EX, LN = math.exp, math.log


def e(x, d=6):
    return f'{round(x, d):g}'


def integ(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def INT(a, b, body='f(x)', v='x'):
    return f'\\int_{{{a}}}^{{{b}}} {body} \\,\\mathrm{{d}}{v}'


# ---------------------------------------------------------------- Hausdach a) (2 aus 5)
V = []
for t1, fm, V0, T in grid([1.4, 1.2, 1.5, 1.6, 1, 1.8], [370, 300, 350, 400, 320], [400, 300, 250, 500], [6, 5, 8], n=400):
    t2 = 2 * t1
    V.append({'R1': '$F$ ist streng monoton steigend.', 'R2': f'Der Graph von $F$ ändert bei $t_1 = {dm(t1)}$ das Krümmungsverhalten.',
              'R3': f'$F$ ist im Intervall $[0;\\ {dm(t1)}]$ positiv gekrümmt.',
              'R4': f'${V0} + \\int_0^{{{T}}} f(t) \\,\\mathrm{{d}}t$ ist die Wassermenge in der Tonne nach ${T}$ h in L.',
              'F1': f'$F$ hat bei $t_1 = {dm(t1)}$ den Funktionswert ${fm}$.', 'F2': f'Der Graph von $F$ hat bei $t_1 = {dm(t1)}$ eine horizontale Tangente.',
              'F3': f'$F$ hat bei $t_2 = {dm(t2)}$ eine lokale Maximumstelle.', 'F4': f'$F$ ist im Intervall $[0;\\ {dm(t1)}]$ negativ gekrümmt.',
              'F5': f'${V0} + \\int_0^{{{T}}} f(t) \\,\\mathrm{{d}}t$ ist die in den ersten ${T}$ h zugeflossene Wassermenge in L.',
              'F6': f'$F$ hat bei $t_2 = {dm(t2)}$ eine Wendestelle.',
              't1': dm(t1), 't2': dm(t2), 'fm': fm, 'V0': V0, 'T': T, 'fx': f'{e(fm * math.e / t1)}xe^{{-\\frac{{x}}{{{e(t1)}}}}}', 'ym': fm + 80})
G.mc2('hausdach-regentonne-stammfunktion', 'ms_hausdach-a', 'Hausdach', 2, 4, TAGS + ['stammfunktion', 'interpretation'], V, 38, 'Hausdach', C3,
      '''Eine Regenwassertonne fängt das von einem Hausdach herabfließende Regenwasser auf. Die momentane Änderungsrate der Wassermenge in der Tonne wird durch die Funktion $f$ beschrieben ($t$ seit Beginn des Regens in h, $f(t)$ in L/h, $f(t) > 0$). Zu Beginn des Regens sind bereits $[[o.V0]]$ L Wasser in der Tonne.

Die Funktion $f$ hat bei $t_1 = [[o.t1]]$ eine lokale Maximumstelle mit $f(t_1) = [[o.fm]]$ und bei $t_2 = [[o.t2]]$ eine Wendestelle (siehe Abbildung). $F$ mit $F(0) = [[o.V0]]$ ist eine Stammfunktion von $f$ ($F(t)$ in L).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$F\' = f$ und $F\'\' = f\'$: Wo $f$ positiv ist, steigt $F$; wo $f$ ein Maximum hat, hat $F$ eine Wendestelle.',
      'Da $f > 0$, ist $F$ streng monoton steigend. Bei $t_1$ wechselt $f\' = F\'\'$ das Vorzeichen von $+$ nach $-$: $F$ hat dort eine Wendestelle und ist davor positiv gekrümmt. $[[o.V0]] + \\int_0^{T} f(t) \\,\\mathrm{d}t$ ist der Wasserstand (in L) nach $T$ Stunden.', nR=4, nF=6,
      figs=funcfig('Graph der Zuflussrate f: steigt vom Ursprung bis zum Maximum bei t_1 und fällt danach flacher werdend ab.', [('fx', 'f')], ('0', 'o.T'), ('0', 'o.ym')),
      mist=[('F2', 'Hochpunkt von $f$ mit Extremstelle von $F$ verwechselt.', 'Eine horizontale Tangente von $F$ hätte $f(t_1) = 0$ zur Folge.')])

# ---------------------------------------------------------------- Sauerstoffverbrauch von Säugetieren c) (Lückentext)
V = []
for d, u1, t1 in grid([0.4, 0.3, 0.5, 0.6, 0.25], [0.9, 1.2, 1, 1.5, 0.8], [10, 12, 15, 8, 20], n=400):
    if u1 <= d + 0.2:
        continue
    addgap(V, [f'${r((d + u1) * t1 / 2, 2)}$', f'${r((u1 - d) * t1 / 2, 2)}$', f'${r(u1 * t1, 2)}$'],
           ['der gesamte Sauerstoffverbrauch (in L) in diesem Zeitraum', 'die mittlere Änderungsrate des Sauerstoffverbrauchs (in L/min)', 'der Sauerstoffverbrauch pro Minute (in L/min) am Ende des Zeitraums'],
           d=dm(d), u1=dm(u1), t1=t1)
G.gap('sauerstoffverbrauch-lineare-rate-integral', 'ms_sauerstoff-saeugetiere-c', 'Sauerstoffverbrauch von Säugetieren', 2, 3, TAGS + ['trapez', 'interpretation'], V, 39,
      'Sauersto', C3,
      f'''Für ein Säugetier, das sich bewegt, wird die momentane Änderungsrate des Sauerstoffverbrauchs durch eine lineare Funktion $u$ beschrieben ($t$ in min, $u(t)$ in L/min). Es gilt $u(0) = [[o.d]]$ und $u([[o.t1]]) = [[o.u1]]$.

{GAPTXT}

Es gilt $\\int_0^{{[[o.t1]]}} u(t) \\,\\mathrm{{d}}t =$ **(1)**; dieser Wert ist **(2)**.''',
      'Die Fläche unter einer Geraden ist ein Trapez: $\\frac{u(0) + u(t_1)}{2} \\cdot t_1$.',
      'Trapezfläche $\\frac{[[o.d]] + [[o.u1]]}{2} \\cdot [[o.t1]]$. Das Integral einer Verbrauchsrate (L/min) über die Zeit (min) liefert den Gesamtverbrauch in L.')

# ---------------------------------------------------------------- Wachstum von Tierpopulationen b) (Lückentext)
V = []
for c0, tm, T in grid([15, 12, 20, 10, 18, 25], [7, 5, 6, 8, 10], [35, 30, 28, 40, 25], n=400):
    if T <= 2 * tm + 4:
        continue
    a = -c0 / (T * (T - 2 * tm))
    b = -2 * a * tm
    a2 = -c0 / (tm * (tm - 2 * T))
    b2 = -2 * a2 * T
    addgap(V, [f'$f(t) = -{r(-a, 4)} \\cdot t^2 + {r(b, 4)} \\cdot t + {c0}$', f'$f(t) = {r(-a, 4)} \\cdot t^2 - {r(b, 4)} \\cdot t + {c0}$',
               f'$f(t) = -{r(-a2, 4)} \\cdot t^2 + {r(b2, 4)} \\cdot t + {c0}$'],
           ['$\\frac{\\int_{t_1}^{t_2} f(t) \\,\\mathrm{d}t}{t_2 - t_1}$', '$\\frac{f(t_2) - f(t_1)}{t_2 - t_1}$', '$f(t_2) - f(t_1)$'],
           c0=c0, tm=tm, T=T)
G.gap('tierpopulation-wachstumsrate-quadratisch', 'ms_tierpopulationen-b', 'Wachstum von Tierpopulationen', 2, 5, TAGS + ['quadratische-funktion', 'mittlere-aenderungsrate'], V, 40,
      'Wachstum von Tierpopulationen', C3,
      f'''Die Wachstumsgeschwindigkeit einer Tierpopulation wird durch die quadratische Funktion $f$ mit $f(t) = a \\cdot t^2 + b \\cdot t + c$ modelliert ($t$ in Wochen, $f(t)$ in Individuen pro Woche). Sie beträgt zum Zeitpunkt $t = 0$ genau $[[o.c0]]$ Individuen pro Woche, erreicht nach $[[o.tm]]$ Wochen ihr Maximum und beträgt nach $[[o.T]]$ Wochen $0$ Individuen pro Woche.

{GAPTXT}

Es gilt **(1)**, und die mittlere Änderungsrate der **Größe der Population** im Zeitintervall $[t_1;\\ t_2]$ ist **(2)**.''',
      'Bedingungen: $f(0) = [[o.c0]]$, $f\'([[o.tm]]) = 0$, $f([[o.T]]) = 0$. $f$ selbst ist schon eine Änderungsrate – die Populationsgröße erhält man durch Integrieren.',
      '(1) $c = [[o.c0]]$, $2a \\cdot [[o.tm]] + b = 0$ und $a \\cdot [[o.T]]^2 + b \\cdot [[o.T]] + [[o.c0]] = 0$ lösen. (2) Die Zunahme der Population in $[t_1;\\ t_2]$ ist $\\int_{t_1}^{t_2} f(t) \\,\\mathrm{d}t$; geteilt durch $t_2 - t_1$ ergibt das die mittlere Änderungsrate.', calc=True)

# ---------------------------------------------------------------- Heizen mit Erdgas b) (Lückentext)
MON = {1: 'Jänner', 2: 'Februar', 3: 'März', 4: 'April', 5: 'Mai', 9: 'September', 10: 'Oktober', 11: 'November'}
V = []
for M, Am, t0, k, sd in grid([1250, 1200, 1300, 1100], [1050, 1000, 900, 950], [0.3, 0.5, 0, 0.6], [5, 4, 3, 9, 10, 2], range(6), n=500):
    R = G.R
    rr = lambda t: M + Am * math.cos(2 * math.pi * (t - t0) / 12)
    Im = lambda a, b: integ(rr, a, b, 100)
    Ik = Im(k - 1, k)
    c1 = []
    for j in range(1, 13):
        if j == k:
            continue
        Ij = Im(j - 1, j)
        if abs(Ij - Ik) / Ik < 0.04:
            continue
        rel = R.choice(['<', '>'])
        c1.append((f'$\\int_{{{k - 1}}}^{{{k}}} r(t) \\,\\mathrm{{d}}t {rel} \\int_{{{j - 1}}}^{{{j}}} r(t) \\,\\mathrm{{d}}t$', (Ik < Ij) == (rel == '<')))
    c2 = []
    for a, b in [(0, 12), (0, 6), (6, 12), (k - 1, k + 2), (k - 2, k + 1), (0, 3), (3, 9)]:
        if a < 0 or b > 12:
            continue
        Mv = Im(a, b) / (b - a)
        if abs(Mv - Ik) / Ik < 0.04:
            continue
        rel = R.choice(['<', '>'])
        c2.append((f'$\\int_{{{k - 1}}}^{{{k}}} r(t) \\,\\mathrm{{d}}t {rel} \\frac{{\\int_{{{a}}}^{{{b}}} r(t) \\,\\mathrm{{d}}t}}{{{b - a}}}$', (Ik < Mv) == (rel == '<')))
    R.shuffle(c1)
    R.shuffle(c2)
    T1 = [s for s, t in c1 if t]
    F1 = [s for s, t in c1 if not t]
    T2 = [s for s, t in c2 if t]
    F2 = [s for s, t in c2 if not t]
    if not (T1 and len(F1) >= 2 and T2 and len(F2) >= 2):
        continue
    addgap(V, [T1[0], F1[0], F1[1]], [T2[0], F2[0], F2[1]], M=M, Am=Am, t0=dm(t0), k=k, km=k - 1, mon=MON[k],
           rx=f'{M}+{Am}\\cos({e(math.pi / 6)}(x-{e(t0)}))', ym=M + Am + 300)
G.gap('heizen-erdgas-monatsverbrauch-vergleichen', 'ms_heizen-erdgas-b', 'Heizen mit Erdgas', 3, 5, TAGS + ['integral-vergleichen', 'mittelwert'], V, 41, 'Heizen mit Erdgas', C3,
      f'''Die Funktion $r\\colon [0;\\ 12] \\to \\mathbb{{R}}_0^+$ beschreibt modellhaft die Energieverbrauchsrate des Heizbedarfs eines Haushalts für ein Kalenderjahr (siehe Abbildung):

$r(t) = [[o.M]] + [[o.Am]] \\cdot \\cos\\left(\\frac{{\\pi}}{{6}} \\cdot (t - [[o.t0]])\\right)$ ($t$ … Zeit ab Jahresbeginn in Monaten, $r(t)$ in kWh/Monat)

Die im Monat [[o.mon]] benötigte Energie kann durch $\\int_{{[[o.km]]}}^{{[[o.k]]}} r(t) \\,\\mathrm{{d}}t$ berechnet werden.

{GAPTXT}

Für die benötigte Energie gilt **(1)** und **(2)**.''',
      'Ein Integral über einen Monat entspricht der Fläche unter dem Graphen in diesem Monat. Ein Bruch $\\frac{1}{b - a}\\int_a^b r(t) \\,\\mathrm{d}t$ ist der mittlere Monatsverbrauch im Intervall $[a;\\ b]$.',
      'Vergleichen Sie die Flächen unter dem Graphen bzw. die Höhe des Graphen im betreffenden Monat mit dem Mittelwert über das angegebene Intervall (Technologie oder Ablesen).',
      figs=funcfig('Kosinusförmiger Verlauf: hoher Verbrauch im Winter, Minimum im Sommer, Anstieg zum Jahresende.', [('rx', 'r')], ('0', '12'), ('0', 'o.ym')), calc=True)

# ---------------------------------------------------------------- W-LAN d) (Lückentext)
V = []
for A, B, k, T in grid([15, 12, 20, 16, 25], [12, 10, 8, 14], [0.3, 0.25, 0.4, 0.2, 0.5], [8, 10, 6, 5], n=400):
    if B >= A:
        continue
    f = lambda t: A - B * EX(-k * t)
    I = A * T - B / k * (1 - EX(-k * T))
    addgap(V, [f'$f\'(t) = {r(B * k, 3)} \\cdot e^{{-{dm(k)} \\cdot t}} > 0$', f'$f\'(t) = -{r(B * k, 3)} \\cdot e^{{-{dm(k)} \\cdot t}} < 0$', f'$f\'(t) = {B} \\cdot e^{{-{dm(k)} \\cdot t}} > 0$'],
           [f'rund ${r(I, 1)}$ Mbit', f'rund ${r(f(T) * T, 1)}$ Mbit', f'rund ${r(A * T, 1)}$ Mbit'], A=A, B=B, k=dm(k), T=T)
G.gap('wlan-datenrate-monotonie-datenmenge', 'ms_wlan-d', 'W-LAN', 2, 4, TAGS + ['exponentialfunktion', 'gesamtaenderung'], V, 42, 'W-LAN', C3,
      f'''Die Datenübertragungsrate bei einem Downloadvorgang wird durch

$f(t) = [[o.A]] - [[o.B]] \\cdot e^{{-[[o.k]] \\cdot t}}$ mit $t \\ge 0$

beschrieben ($t$ … Zeit in s, $f(t)$ … Datenübertragungsrate in Mbit/s).

{GAPTXT}

$f$ ist monoton steigend, weil **(1)** gilt, und im Zeitintervall $[0;\\ [[o.T]]]$ werden **(2)** heruntergeladen.''',
      'Kettenregel: $(e^{-kt})\' = -k \\cdot e^{-kt}$. Die Datenmenge ist das Integral der Übertragungsrate.',
      '(1) $f\'(t) = [[o.B]] \\cdot [[o.k]] \\cdot e^{-[[o.k]] \\cdot t}$ ist für alle $t$ positiv. (2) $\\int_0^{[[o.T]]} f(t) \\,\\mathrm{d}t$ mit Technologie oder Stammfunktion $F(t) = [[o.A]] t + \\frac{[[o.B]]}{[[o.k]]} \\cdot e^{-[[o.k]] \\cdot t}$.', calc=True)

# ---------------------------------------------------------------- Tischplatte c) (1 aus 4)
V = []
for amp, L, h in grid([3.5, 3, 4, 4.5, 2.5], [7, 6, 8, 9, 10], [2, 1.5, 2.5, 1, 3], n=400):
    if h > amp - 0.5:
        continue
    q = lambda x: amp * math.sin(math.pi / L * x)
    x1 = L / math.pi * math.asin(h / amp)
    x2 = L - x1
    I = integ(lambda x: q(x) - h, x1, x2, 400)
    addmc(V, [f'$A \\approx {r(I, 2)}$ dm²', f'$A \\approx {r(integ(q, x1, x2, 400), 2)}$ dm²', f'$A \\approx {r(integ(q, 0, L, 400) - h * L, 2)}$ dm²', f'$A \\approx {r((x2 - x1) * (amp - h) / 2, 2)}$ dm²'],
          amp=dm(amp), L=L, h=dm(h), qx=f'{e(amp)}\\sin({e(math.pi / L)}x)', hx=f'{e(h)}', ym=math.ceil(amp) + 1)
G.mc('tischplatte-sinusbogen-segment', 'ms_tischplatte-c', 'Tischplatte', 2, 4, TAGS + ['flaeche-zwischen-graphen', 'winkelfunktion'], V, 42, 'Tischplatte', C3,
     '''Eine Tischplatte wird durch die Fläche zwischen dem Graphen der Funktion $q$ und der $x$-Achse modelliert:

$q(x) = [[o.amp]] \\cdot \\sin\\left(\\frac{\\pi}{[[o.L]]} \\cdot x\\right)$ mit $0 \\le x \\le [[o.L]]$ ($x$, $q(x)$ in dm)

Ein Teil der Platte – zwischen dem Graphen von $q$ und der waagrechten Geraden $y = [[o.h]]$ – wird farbig gestaltet (siehe Abbildung). Kreuzen Sie den Inhalt $A$ dieses Teils an.''',
     'Schnittstellen aus $q(x) = [[o.h]]$; dann $\\int (q(x) - [[o.h]]) \\,\\mathrm{d}x$ zwischen den Schnittstellen.',
     '$q(x) = [[o.h]]$ liefert zwei Schnittstellen $x_1$, $x_2$ (symmetrisch zu $\\frac{[[o.L]]}{2}$). $A = \\int_{x_1}^{x_2} (q(x) - [[o.h]]) \\,\\mathrm{d}x$: [[o.A]].',
     figs=funcfig('Sinusbogen q über dem Intervall von 0 bis L, darunter die waagrechte Gerade y = h; die Fläche dazwischen ist farbig.', [('qx', 'q'), ('hx', 'y = h', True)], ('0', 'o.L'), ('0', 'o.ym')), calc=True,
     mist=[('B', 'Fläche bis zur $x$-Achse statt bis zur Geraden berechnet.', 'Die farbige Fläche liegt nur oberhalb von $y = [[o.h]]$.')])

# ---------------------------------------------------------------- Tischplatte b) (Lückentext)
V = []
for c, k in grid([80, 100, 120, 90, 110, 60], [0.01, 0.008, 0.012, 0.015, 0.006], n=400):
    addgap(V, ['der Fläche zwischen dem Graphen von $p$, der waagrechten Geraden $y = p\\left(\\frac{c}{2}\\right)$ und der senkrechten Achse',
               'der Fläche zwischen dem Graphen von $p$ und der $x$-Achse im Intervall $\\left[0;\\ \\frac{c}{2}\\right]$',
               'der Fläche des Rechtecks mit den Seitenlängen $\\frac{c}{2}$ und $p\\left(\\frac{c}{2}\\right)$'],
           [f'rund ${r(k * c ** 3 / 24, 0)}$ cm²', f'rund ${r(k * c ** 3 / 12, 0)}$ cm²', f'rund ${r(k * c ** 3 / 8, 0)}$ cm²'], c=c, k=dm(k))
G.gap('tischplatte-parabel-ausdruck-deuten', 'ms_tischplatte-b', 'Tischplatte', 2, 4, TAGS + ['flaeche', 'quadratische-funktion'], V, 43, 'Tischplatte', C3,
      f'''Die Begrenzungslinie einer Tischplatte wird durch eine Strecke der Länge $c = [[o.c]]$ cm auf der $x$-Achse und den Graphen der quadratischen Funktion $p$ mit

$p(x) = [[o.k]] \\cdot x \\cdot ([[o.c]] - x)$ ($x$, $p(x)$ in cm)

modelliert. Betrachtet wird der Ausdruck $\\frac{{c}}{{2}} \\cdot p\\left(\\frac{{c}}{{2}}\\right) - \\int_0^{{\\frac{{c}}{{2}}}} p(x) \\,\\mathrm{{d}}x$.

{GAPTXT}

Der Ausdruck beschreibt den Inhalt **(1)** im Bereich $0 \\le x \\le \\frac{{c}}{{2}}$; sein Wert beträgt **(2)**.''',
      '$\\frac{c}{2} \\cdot p\\left(\\frac{c}{2}\\right)$ ist ein Rechteck bis zum Scheitel, das Integral die Fläche unter der Parabel. Was bleibt übrig?',
      'Rechteck bis zur Scheitelhöhe minus Fläche unter $p$: übrig bleibt die Fläche **über** dem Graphen bis zur Scheitelhöhe. Rechnerisch: $\\frac{k c^3}{8} - \\frac{k c^3}{12} = \\frac{k c^3}{24}$.', calc=True)

# ---------------------------------------------------------------- Nussbaum und Nüsse a) (1 aus 4)
V = []
for t0, tau, vm, T in grid([4, 3, 5], [3, 2.5, 3.5, 2], [2, 1.8, 2.2, 2.5], [10, 12, 8, 15, 20], n=400):
    if T <= t0 + 2:
        continue
    c = round(vm * math.e ** 2 / (4 * tau * tau), 4)
    v = lambda t: c * (t - t0) ** 2 * EX(-(t - t0) / tau) if t > t0 else 0
    H = integ(v, t0, T, 600)
    addmc(V, [f'$H \\approx {r(H, 1)}$ m', f'$H \\approx {r(v(T) * T, 1)}$ m', f'$H \\approx {r(v(T), 1)}$ m', f'$H \\approx {r(v(T) * (T - t0) / 2, 1)}$ m'],
          t0=t0, tau=dm(tau), c=dm(c), T=T, tm=dm(t0 + 2 * tau), vm=dm(vm), vx=f'{e(c)}(x-{t0})^2e^{{-\\frac{{x-{t0}}}{{{e(tau)}}}}}', ym=math.ceil(vm) + 1)
G.mc('nussbaum-hoehe-aus-wachstumsrate', 'ms_nussbaum-a-ir', 'Nussbaum und Nüsse', 2, 4, TAGS + ['gesamtaenderung', 'exponentialfunktion'], V, 43, 'Nussbaum und Nüsse', C3,
     '''Die Wachstumsgeschwindigkeit eines Nussbaums wird modellhaft durch die Funktion $v$ beschrieben (siehe Abbildung). Zum Zeitpunkt $t = 0$ beträgt die Höhe des Baums $0$ m. Bis $t = [[o.t0]]$ ist $v(t) = 0$, danach gilt

$v(t) = [[o.c]] \\cdot (t - [[o.t0]])^2 \\cdot e^{-\\frac{t - [[o.t0]]}{[[o.tau]]}}$ ($t$ in Jahren, $v(t)$ in Metern pro Jahr).

Die größte Wachstumsgeschwindigkeit von rund $[[o.vm]]$ m pro Jahr wird zur Zeit $t = [[o.tm]]$ erreicht. Kreuzen Sie die Höhe $H$ des Baums zur Zeit $t = [[o.T]]$ Jahre an.''',
     'Die Höhe ist die Gesamtänderung: Fläche unter dem Graphen der Wachstumsgeschwindigkeit.',
     '$H = \\int_{[[o.t0]]}^{[[o.T]]} v(t) \\,\\mathrm{d}t$ (Technologie): [[o.A]].',
     figs=funcfig('Graph der Wachstumsgeschwindigkeit: null bis t_0, dann steiler Anstieg zu einem Maximum und langsames Abklingen.', [('vx', 'v')], ('o.t0', 'o.t0 + 40'), ('0', 'o.ym')), calc=True,
     mist=[('B', 'Wachstumsgeschwindigkeit mal Zeit gerechnet.', 'Die Geschwindigkeit ist nicht konstant – die Höhe ergibt sich aus dem Integral.')])

# ---------------------------------------------------------------- Spargel a) (1 aus 4)
V = []
pairs = [(p, q) for p in range(1, 8) for q in range(p + 1, 10) if math.gcd(p, q) == 1]
for (p, q), which in grid(pairs, ['links', 'rechts'], n=200):
    s = p + q
    if which == 'links':
        opts_ = [f'$\\frac{{{p}}}{{{s}}}$', f'$\\frac{{{p}}}{{{q}}}$', f'$\\frac{{{q}}}{{{s}}}$', f'$\\frac{{{s}}}{{{p}}}$']
        lhs = INT(0, 'a')
    else:
        opts_ = [f'$\\frac{{{q}}}{{{s}}}$', f'$\\frac{{{q}}}{{{p}}}$', f'$\\frac{{{p}}}{{{s}}}$', f'$\\frac{{{s}}}{{{q}}}$']
        lhs = INT('a', 'b')
    addmc(V, opts_, p=p, q=q, lhs=lhs)
G.mc('spargel-feld-flaechenverhaeltnis', 'ms_spargel-a', 'Spargel', 2, 3, TAGS + ['flaeche', 'verhaeltnis'], V, 44, 'Spargel', C3,
     '''Ein Spargelfeld wird durch den Graphen einer positiven Funktion $f$, die $x$-Achse und die senkrechten Strecken bei $x = 0$ und $x = b$ begrenzt. Es soll durch die Gerade $x = a$ (mit $0 < a < b$) in die Teilflächen $A_1$ (links) und $A_2$ (rechts) geteilt werden, sodass $A_1 : A_2 = [[o.p]] : [[o.q]]$ gilt.

Kreuzen Sie die Zahl an, die in der Gleichung $[[o.lhs]] = \\square \\cdot \\int_0^b f(x) \\,\\mathrm{d}x$ im Kästchen stehen muss.''',
     'Bei einem Verhältnis $[[o.p]] : [[o.q]]$ besteht die Gesamtfläche aus $[[o.p]] + [[o.q]]$ gleich großen Teilen.',
     'Die Gesamtfläche $\\int_0^b f(x) \\,\\mathrm{d}x$ hat $[[o.p]] + [[o.q]]$ Teile; die gesuchte Teilfläche entspricht dem Anteil [[o.A]].',
     mist=[('B', 'Das Verhältnis der Teilflächen statt des Anteils an der Gesamtfläche eingesetzt.', 'Rechts steht die **Gesamt**fläche $A_1 + A_2$.')])

# ---------------------------------------------------------------- Skulptur a) (1 aus 4)
V = []
for xa, xb, H in grid([1.5, 2, 2.5, 1], [3.5, 4, 4.5, 5], [5, 6, 4.5], n=300):
    if xb < xa + 1.5:
        continue
    top = f'{INT(0, dm(xa), "f(x)")} + {INT(dm(xa), dm(xb), "h(x)")}'
    addmc(V, [f'$A = 2 \\cdot \\left({top} - {INT(0, dm(xb), "g(x)")}\\right)$', f'$A = 2 \\cdot \\left({top} + {INT(0, dm(xb), "g(x)")}\\right)$',
              f'$A = 2 \\cdot \\left({top}\\right) - {INT(0, dm(xb), "g(x)")}$', f'$A = {top} - {INT(0, dm(xb), "g(x)")}$'], xa=dm(xa), xb=dm(xb), H=dm(H))
G.mc('skulptur-deckflaeche-symmetrisch-formel', 'ms_skulptur-a', 'Skulptur', 2, 4, TAGS + ['flaeche-zwischen-graphen', 'symmetrie'], V, 44, 'Skulptur', C3,
     '''Die waagrechte Deckfläche einer Skulptur ist (von oben betrachtet) symmetrisch zur $y$-Achse ($x$, $y$ in cm). Im Bereich $x \\ge 0$ wird sie begrenzt:

- oben im Intervall $[0;\\ [[o.xa]]]$ durch den Graphen von $f$ und im Intervall $[[[o.xa]];\\ [[o.xb]]]$ durch den Graphen der linearen Funktion $h$ (mit $h([[o.xa]]) = [[o.H]]$),
- unten im Intervall $[0;\\ [[o.xb]]]$ durch den Graphen von $g$ mit $g(0) = 0$,
- bei $x = [[o.xb]]$ treffen die Graphen von $h$ und $g$ zusammen.

Alle Graphen verlaufen oberhalb der $x$-Achse. Kreuzen Sie die Formel für den Flächeninhalt $A$ der gesamten Deckfläche an.'''.replace('$[[[o.xa]];', '$\\left[ [[o.xa]];').replace('[[o.xb]]]$ durch den Graphen der linearen', '[[o.xb]] \\right]$ durch den Graphen der linearen'),
     'Berechnen Sie die rechte Hälfte (obere Begrenzung minus untere) und verdoppeln Sie das Ergebnis.',
     'Rechte Hälfte: Fläche unter $f$ und $h$ minus Fläche unter $g$. Wegen der Symmetrie wird die ganze Differenz verdoppelt: [[o.A]].',
     mist=[('C', 'Nur die obere Begrenzung verdoppelt.', 'Auch die Fläche unter $g$ kommt auf beiden Seiten vor – die Klammer muss die ganze Differenz umfassen.'),
           ('D', 'Faktor $2$ vergessen.', 'Die Formel beschreibt sonst nur die rechte Hälfte der Deckfläche.')])

# ---------------------------------------------------------------- Bahnsteige (2) a) (1 aus 4)
V = []
for x0, x1, y0 in grid([-4, -4.5, -3.5, -5], [-2.5, -2, -3, -1.5], [3, 2.5, 3.5], n=300):
    if x1 < x0 + 0.8:
        continue
    addmc(V, [f'$A = {INT(dm(x0), dm(x1), "(f(x) - " + dm(y0) + ")")}$', f'$A = {INT(dm(x0), dm(x1), "f(x)")}$', f'$A = {INT(dm(x0), 0, "(f(x) - " + dm(y0) + ")")}$',
              f'$A = {INT(dm(x0), dm(x1), "(" + dm(y0) + " - f(x))")}$'], x0=dm(x0), x1=dm(x1), y0=dm(y0))
G.mc('bahnsteig-dachflaeche-formel', 'ms_bahnsteige2-a', 'Bahnsteige (2)', 1, 3, TAGS + ['flaeche-zwischen-graphen', 'formel'], V, 45, 'Bahnsteige (2)', C3,
     '''Eine Betonkonstruktion zur Überdachung eines Bahnsteigs wird vereinfacht in einem Koordinatensystem dargestellt ($x$, $f(x)$ in m). Das Bahnsteigdach wird durch den Graphen der Funktion $f$ beschrieben, der für $x \\ge [[o.x0]]$ oberhalb der waagrechten Geraden $y = [[o.y0]]$ verläuft und bei $x = [[o.x0]]$ auf ihr beginnt. Eine Säule steht bei $x = [[o.x1]]$.

Eine Fläche wird begrenzt durch den Graphen von $f$, die Gerade $y = [[o.y0]]$ und die Säule bei $x = [[o.x1]]$. Kreuzen Sie die Formel für ihren Inhalt $A$ an.''',
     'Fläche zwischen zwei „Graphen“: oben $f$, unten die Gerade $y = [[o.y0]]$, von $x = [[o.x0]]$ bis zur Säule.',
     'Oben minus unten, integriert von $[[o.x0]]$ bis $[[o.x1]]$: [[o.A]].',
     mist=[('B', 'Fläche bis zur $x$-Achse berechnet.', 'Die untere Begrenzung ist die Gerade $y = [[o.y0]]$, nicht die $x$-Achse.')])
