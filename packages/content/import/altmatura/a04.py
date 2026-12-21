"""Altmatura AHS, Nebentermin Herbst 2025 – Teil 2 (Aufgaben 25–28). Zeichen-/Grafikteile weggelassen,
Spielwürfel a) ist als srdp-bhs-a-pasch-wuerfe-in-folge vorhanden."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2502)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def eur(x, d=0):
    s = f'{x:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return f'€ {s}'


# ---------------------------------------------------------------- 25 Autokauf
T = Alt('ahs-2025-PT2-2-25', 'autokauf', 'Autokauf', ['typ 2', 'lineare-funktion', 'schnittpunkt', 'extremstelle', 'kosten'],
        grade=11, diff=2, mins=20)
T.context = ('Frau Klinger vergleicht die Gesamtkosten eines Elektroautos ($e$) mit jenen eines Autos mit Verbrennungsmotor ($m$). Beide werden durch lineare '
             'Funktionen beschrieben ($t$ in Monaten ab dem Kauf, $0 \\le t \\le 60$, Kosten in €).\n\n'
             'Elektroauto: Kaufpreis [[o.E0T]], Ausgaben pro Monat [[o.keT]].\n\n'
             'Verbrennungsmotor: Die Gesamtkosten betragen nach 10 Monaten [[o.m10T]] und nach 50 Monaten [[o.m50T]].')
T.gap('a2', 'FA 2.2', f'{GT} Beim Auto mit Verbrennungsmotor betragen die Ausgaben pro Monat **(1)**; der Kaufpreis beträgt **(2)**.',
      'Steigung aus den beiden Angaben, dann auf $t = 0$ zurückrechnen.',
      '$k = \\frac{[[o.m50]] - [[o.m10]]}{40} = [[o.km]]$ €/Monat, $m(0) = [[o.m10]] - 10 \\cdot [[o.km]] = [[o.M0]]$ €')
T.mc('a1', 'FA 2.5', 'Nach wie vielen Monaten sind die Gesamtkosten beider Autos gleich hoch?', 'Gleichung $e(t) = m(t)$ lösen.',
     '$[[o.E0]] + [[o.ke]] t = [[o.M0]] + [[o.km]] t \\Rightarrow t \\approx [[o.ts]]$ Monate')
T.mc('a3', 'AG 2.1', 'Frau Klinger kauft das Elektroauto und fährt pro Monat [[o.kmT]] km. Wie hoch sind die Kosten pro gefahrenem Kilometer nach 60 Monaten (inklusive Kaufpreis)?',
     'Gesamtkosten nach 60 Monaten durch die gefahrenen Kilometer dividieren.',
     '$\\frac{[[o.E0]] + 60 \\cdot [[o.ke]]}{60 \\cdot [[o.km1]]} \\approx [[o.pk]]$ €/km')
T.mc('b1', 'AN 3.3', 'Der Energieverbrauch eines Elektroautos ist $f(v) = 0{,}01 \\cdot v^2 + \\frac{[[o.c]]}{v} + 56$ ($v$ in km/h, $8 \\le v \\le 130$, $f(v)$ in Wh/km). '
     'Bei welcher Geschwindigkeit ist der Verbrauch minimal?', 'Nullstelle von $f\'(v) = 0{,}02 v - \\frac{[[o.c]]}{v^2}$.',
     '$0{,}02 v^3 = [[o.c]] \\Rightarrow v = \\sqrt[3]{\\frac{[[o.c]]}{0{,}02}} \\approx [[o.vm]]$ km/h',
     mist=[('B', 'Mit $\\sqrt{\\;}$ statt mit der dritten Wurzel gerechnet.', 'Aus $0{,}02 v^3 = c$ folgt $v = \\sqrt[3]{c / 0{,}02}$.')])
V = []
for M0, km, E0, ke, kmm, c in grid([15000, 15500, 16000, 16500], [220, 240, 260, 280], [17500, 18000, 18500, 19000], [140, 160, 180], [1200, 1500, 1600, 2000], [480, 545, 600, 650, 700]):
    ts = (E0 - M0) / (km - ke)
    if not 5 < ts < 58:
        continue
    pk = (E0 + 60 * ke) / (60 * kmm)
    vm = (c / 0.02) ** (1 / 3)
    V.append(dict(E0=E0, ke=ke, E0T=eur(E0), keT=eur(ke), M0=M0, km=km, m10=M0 + 10 * km, m50=M0 + 50 * km,
                  m10T=eur(M0 + 10 * km), m50T=eur(M0 + 50 * km),
                  a2g1a=eur(km), a2g1b=eur(2 * km), a2g1c=eur(km // 2), a2g2a=eur(M0), a2g2b=eur(M0 + 10 * km), a2g2c=eur(M0 - 10 * km),
                  ts=dm(round(ts, 1)), a1A=f'{de(round(ts, 1))} Monaten', a1B=f'{de(round((E0 - M0) / (km + ke), 1))} Monaten',
                  a1C=f'{de(round(E0 / km, 1))} Monaten', a1D=f'{de(round((E0 + M0) / (km - ke) / 2 / 10, 1))} Monaten',
                  kmT=f'{kmm:,}'.replace(',', '.'), km1=kmm, pk=dm(round(pk, 3)),
                  a3A=f'{de(round(pk, 3))} €/km', a3B=f'{de(round(ke / kmm, 3))} €/km', a3C=f'{de(round(E0 / (60 * kmm), 3))} €/km',
                  a3D=f'{de(round((E0 + 60 * ke) / kmm, 2))} €/km',
                  c=c, vm=dm(round(vm, 1)), b1A=f'{de(round(vm, 1))} km/h', b1B=f'{de(round(math.sqrt(c / 0.02), 1))} km/h',
                  b1C=f'{de(round((c / 0.01) ** (1 / 3), 1))} km/h', b1D='130 km/h'))
T.write(V)

# ---------------------------------------------------------------- 26 Wasserflöhe
T = Alt('ahs-2025-PT2-2-26', 'wasserfloehe', 'Wasserflöhe', ['typ 2', 'exponentialfunktion', 'verdopplungszeit', 'integral', 'aenderungsrate', 'mittelwert'],
        grade=12, diff=3, mins=20)
T.mc('a1', 'FA 5.1', 'Wasserflöhe vermehren sich in einem Aquarium exponentiell. [[o.T]] Tage nach Beginn der Zucht hat sich ihre Anzahl verdoppelt, es sind nun [[o.N]] Wasserflöhe. '
     'Welche Funktionsgleichung beschreibt die Anzahl $A(t)$ ($t$ in Tagen ab Beginn)?', 'Startwert = Hälfte von [[o.N]]; Verdopplung alle [[o.T]] Tage.',
     '$A(0) = [[o.N0]]$, $A(t) = [[o.N0]] \\cdot 2^{\\frac{t}{[[o.T]]}}$')
T.mc('a2', 'FA 5.3', 'Nach wie vielen Tagen sind gemäß diesem Modell [[o.K]] Wasserflöhe im Aquarium?', '$[[o.N0]] \\cdot 2^{t / [[o.T]]} = [[o.K]]$ nach $t$ auflösen.',
     '$2^{t / [[o.T]]} = [[o.fac]] \\Rightarrow t = [[o.T]] \\cdot \\log_2([[o.fac]]) \\approx [[o.ta]]$')
T.mc('b1', 'AN 4.3', 'In einem Teich beschreibt $v(t)$ die momentane Änderungsrate der Anzahl der Wasserflöhe ($t$ in Tagen, $v(t)$ in Wasserflöhen pro Tag). '
     'Was gibt $\\frac{1}{t_2 - t_1} \\cdot \\int_{t_1}^{t_2} v(t)\\,\\mathrm{d}t = [[o.mw]]$ an?',
     '$\\int v\\,\\mathrm{d}t$ ist die Gesamtänderung; geteilt durch die Zeitspanne ergibt das einen Mittelwert.',
     'Im Zeitraum $[t_1; t_2]$ nimmt die Anzahl der Wasserflöhe durchschnittlich um [[o.mw]] Wasserflöhe pro Tag zu.')
T.mc('b2', 'AN 4.3', 'Es gilt $v(t) = -1{,}12 t^3 + 45 t^2 - 490 t + 1450$ für $0 \\le t \\le 30$. Zu Beginn sind [[o.S]] Wasserflöhe im Teich. Wie groß ist die maximale Anzahl?',
     'Die Anzahl ist $[[o.S]] + \\int_0^t v(s)\\,\\mathrm{d}s$; Maximum dort, wo $v$ von positiv auf negativ wechselt (Randwerte prüfen).',
     'Maximum bei $t \\approx [[o.tm]]$: $[[o.S]] + \\int_0^{[[o.tm]]} v(t)\\,\\mathrm{d}t \\approx [[o.nm]]$ Wasserflöhe')


def vf(t):
    return -1.12 * t ** 3 + 45 * t * t - 490 * t + 1450


def Vf(t):
    return -0.28 * t ** 4 + 15 * t ** 3 - 245 * t * t + 1450 * t


cands = [0, 30]
for i in range(3000):
    a, b = i / 100, (i + 1) / 100
    if vf(a) > 0 >= vf(b):
        cands.append(b)
tm = max(cands, key=Vf)
tlo = min(c for c in cands if c not in (0, 30))
V = []
for T_, N, K, mw, S in grid([2, 3, 4, 5], [60, 80, 100, 120], [400, 640, 800, 1000, 1500], [150, 200, 270, 320], [1500, 2000, 2500, 3000]):
    N0 = N / 2
    fac = K / N0
    ta = T_ * math.log2(fac)
    if ta > 20:
        continue
    nm = S + Vf(tm)
    V.append(dict(T=T_, N=N, N0=dm(N0), K=K, fac=dm(round(fac, 3)), ta=dm(round(ta, 2)),
                  a1A=f'$A(t) = {dm(N0)} \\cdot 2^{{\\frac{{t}}{{{T_}}}}}$', a1B=f'$A(t) = {N} \\cdot 2^{{\\frac{{t}}{{{T_}}}}}$',
                  a1C=f'$A(t) = {dm(N0)} \\cdot 2^{{{T_} t}}$', a1D=f'$A(t) = {dm(N0)} \\cdot {T_}^{{\\frac{{t}}{{2}}}}$',
                  a2A=f'{de(round(ta, 2))} Tagen', a2B=f'{de(round(T_ * math.log2(K / N), 2))} Tagen', a2C=f'{de(round(K / N0 * T_ / 2, 2))} Tagen',
                  a2D=f'{de(round(math.log(fac) / T_, 2))} Tagen',
                  mw=mw, b1A=f'Im Zeitraum $[t_1; t_2]$ nimmt die Anzahl um durchschnittlich {mw} Wasserflöhe pro Tag zu.',
                  b1B=f'Im Zeitraum $[t_1; t_2]$ nimmt die Anzahl insgesamt um {mw} Wasserflöhe zu.',
                  b1C=f'Zum Zeitpunkt $t_2$ sind {mw} Wasserflöhe im Teich.',
                  b1D=f'Die momentane Änderungsrate beträgt zum Zeitpunkt $t_2$ genau {mw} Wasserflöhe pro Tag.',
                  S=S, tm=dm(round(tm, 2)), nm=dm(round(nm)),
                  b2A=f'{round(nm)} Wasserflöhe', b2B=f'{round(Vf(tm))} Wasserflöhe', b2C=f'{round(S + Vf(tlo))} Wasserflöhe' if abs(Vf(tlo) - Vf(tm)) > 50 else f'{round(S + Vf(30))} Wasserflöhe',
                  b2D=f'{round(S + vf(0))} Wasserflöhe'))
T.write(V)

# ---------------------------------------------------------------- 27 Seegrundstück
T = Alt('ahs-2025-PT2-2-27', 'seegrundstueck', 'Seegrundstück', ['typ 2', 'polynomfunktion', 'integral', 'flaeche', 'gleichung-aufstellen'],
        grade=12, diff=3, mins=20)
T.context = ('Ein Grundstück liegt zwischen einer geraden Zufahrtsstraße ($x$-Achse) und einem See. Die Uferlinie wird durch '
             '$f(x) = -0{,}0002 x^3 + 0{,}013 x^2 + c x + d$ mit $0 \\le x \\le 50$ beschrieben ($x$, $f(x)$ in m, $c, d > 0$). '
             'Seitlich wird das Grundstück durch die Geraden $x = 0$ und $x = 50$ begrenzt. Es gilt $f(0) = [[o.d]]$ und $f(50) = [[o.f50]]$.')
T.mc('a1', 'AG 2.5', 'Wie groß ist $c$?', '$d = f(0)$; dann $f(50)$ einsetzen.',
     '$f(50) = -25 + 32{,}5 + 50 c + [[o.d]] = [[o.f50]] \\Rightarrow c = [[o.cv]]$')
T.mc('a2', 'AN 4.3', 'Das Grundstück wird durch eine Linie parallel zur senkrechten Achse an der Stelle $x_0$ in zwei gleich große Teile geteilt. Wie groß ist $x_0$?',
     'Gesamtfläche $\\int_0^{50} f\\,\\mathrm{d}x$ berechnen und $\\int_0^{x_0} f\\,\\mathrm{d}x$ gleich der Hälfte setzen.',
     '$\\int_0^{50} f(x)\\,\\mathrm{d}x \\approx [[o.Ag]]$ m², $\\int_0^{x_0} f(x)\\,\\mathrm{d}x = [[o.Ah]] \\Rightarrow x_0 \\approx [[o.x0]]$ m')
T.mc('b1', 'AG 2.1', 'An einer Grundstücksgrenze wird ein [[o.L]] m langer Zaun aus $n$ Brettern errichtet. Die Bretter sind $b$ cm breit und haben jeweils $a$ cm Abstand. '
     'Der Zaun beginnt und endet mit einem Brett. Welche Gleichung beschreibt den Zusammenhang?',
     'Bei $n$ Brettern gibt es $n - 1$ Zwischenräume; Längen in cm.', '$n \\cdot b + (n - 1) \\cdot a = [[o.Lc]]$')
V = []
for d, f50, L in grid([8, 10, 12, 15, 18, 20], [20, 22, 25, 28, 30, 32], [28, 30, 34, 36, 40]):
    c = (f50 - d - 7.5) / 50
    if c <= 0.02:
        continue
    F = lambda x: -0.00005 * x ** 4 + 0.013 / 3 * x ** 3 + c / 2 * x * x + d * x
    Ag = F(50)
    lo, hi = 0, 50
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if F(m) < Ag / 2 else (lo, m)
    x0 = lo
    Lc = L * 100
    V.append(dict(d=d, f50=f50, cv=dm(round(c, 3)), Ag=dm(round(Ag, 1)), Ah=dm(round(Ag / 2, 1)), x0=dm(round(x0, 2)),
                  a1A=f'$c = {dm(round(c, 3))}$', a1B=f'$c = {dm(round((f50 - d) / 50, 3))}$', a1C=f'$c = {dm(round((f50 - d + 7.5) / 50, 3))}$',
                  a1D=f'$c = {dm(round((f50 + d) / 50, 3))}$',
                  a2A=f'{de(round(x0, 2))} m', a2B='25 m', a2C=f'{de(round(Ag / 2 / f50, 2))} m', a2D=f'{de(round(50 - x0 + 3.1, 2))} m',
                  L=L, Lc=Lc, b1A=f'$n \\cdot b + (n - 1) \\cdot a = {Lc}$', b1B=f'$n \\cdot (a + b) = {Lc}$',
                  b1C=f'$n \\cdot b + (n + 1) \\cdot a = {Lc}$', b1D=f'$n \\cdot b + (n - 1) \\cdot a = {L}$'))
T.write(V)

# ---------------------------------------------------------------- 28 Spielwürfel (b, c)
T = Alt('ahs-2025-PT2-2-28', 'spielwuerfel', 'Spielwürfel', ['typ 2', 'zufallsvariable', 'erwartungswert', 'baumdiagramm', 'laplace'],
        grade=11, diff=3, mins=15)
T.context = ('Patrick darf mit einem fairen Würfel mit den Augenzahlen 1 bis [[o.s]] bis zu zweimal würfeln. Ist die Augenzahl beim ersten Wurf mindestens [[o.k]], '
             'so ist sie sein Ergebnis. Sonst würfelt er genau ein weiteres Mal, und die zweite Augenzahl ist sein Ergebnis. $X$ ist Patricks Würfelergebnis.')
T.mc('b1', 'WS 2.3', 'Wie groß ist $P(X \\ge [[o.k]])$?', 'Zwei Pfade: gleich beim ersten Wurf oder erst beim zweiten Wurf.',
     '$P(X \\ge [[o.k]]) = [[o.p1]] + [[o.q1]] \\cdot [[o.p1]] = [[o.pv]]$')
T.mc('b2', 'WS 3.1', 'Wie groß ist der Erwartungswert $E(X)$?', 'Für jede Augenzahl $x$ die Wahrscheinlichkeit $P(X = x)$ bestimmen.',
     '$E(X) = [[o.ev]]$')
T.gap('c1', 'WS 2.2',
      'Beim Werfen von 5 verschiedenfärbigen Würfeln gibt es $6^5 = 7776$ mögliche Ausgänge. „Kniffel“ (5 gleiche Augenzahlen) hat 6 günstige Ausgänge, '
      '„Full House“ (3 gleiche und 2 gleiche andere Augenzahlen) tritt mit der Wahrscheinlichkeit 3,8580 % auf.\n\n'
      f'{GT} Die Wahrscheinlichkeit für Kniffel beträgt rund **(1)**, Full House hat **(2)** günstige Ausgänge.',
      'Laplace: günstige durch mögliche Ausgänge.', '$\\frac{6}{7776} \\approx 0{,}0772\\,\\%$; $0{,}03858 \\cdot 7776 = 300$')
from fractions import Fraction as Fr
V = []
for sd, k in [(sd, k) for sd in (6, 8, 10, 12, 20) for k in range(3, sd)]:
    p = Fr(sd - k + 1, sd)
    q = 1 - p
    P = p + q * p
    E = sum(Fr(x, sd) for x in range(k, sd + 1)) + q * Fr(sd + 1, 2)
    f = lambda r: f'$\\frac{{{r.numerator}}}{{{r.denominator}}}$' if r.denominator != 1 else f'${r.numerator}$'
    V.append(dict(s=sd, k=k, p1=f'\\frac{{{p.numerator}}}{{{p.denominator}}}', q1=f'\\frac{{{q.numerator}}}{{{q.denominator}}}',
                  pv=f'\\frac{{{P.numerator}}}{{{P.denominator}}} \\approx {dm(round(float(P), 4))}', ev=f'\\frac{{{E.numerator}}}{{{E.denominator}}} \\approx {dm(round(float(E), 4))}',
                  b1A=f(P), b1B=f(p), b1C=f(p * p) if p * p != P else f(q), b1D=f(q * p),
                  b2A=f'{de(round(float(E), 4))}', b2B=de(float(Fr(sd + 1, 2))), b2C=f'{de(round(float(sum(Fr(x, sd) for x in range(k, sd + 1)) + q * Fr(k - 1, 2)), 4))}',
                  b2D=f'{de(round(float(Fr(k + sd, 2)), 4))}',
                  c1g1a='0,0772 %', c1g1b='0,7716 %', c1g1c='0,0129 %', c1g2a='300', c1g2b='30', c1g2c='3000'))
T.write(V)
