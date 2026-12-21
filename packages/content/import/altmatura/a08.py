"""Altmatura AHS 2022 (Haupttermin, Herbst, Winter) – Teil 2. Nur die nicht durch SRDP-Aufgaben abgedeckten Teilaufgaben."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(2208)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


P = 'im-srdp-pool'
skip('ahs-2022-PT3-2-25', P, 'Sonnenblumen: a2, a3, b als SRDP-Aufgaben; a1 nur mit Abbildung')
skip('ahs-2022-PT3-2-27', P, 'Spezielle Polynomfunktionen vierten Grades: a, b als SRDP-Aufgaben; nur c1 (e = ±2) übrig')
skip('ahs-2022-PT3-2-28', P, 'Bremsvorgänge: a2, b2 in srdp-bhs-a-bremsweg-anhalteweg-aussagen; b1 Zeichnung, nur a1 übrig')

# ---------------------------------------------------------------- PT1 25 Fahrradtour (b)
T = Alt('ahs-2022-PT1-2-25', 'fahrradtour', 'Fahrradtour', ['typ 2', 'exponentialfunktion', 'logarithmus', 'intervall', 'interpretation'], grade=11, diff=3, mins=12)
T.context = ('Der empfohlene Reifendruck eines Fahrradreifens sinkt mit zunehmender Reifenbreite. Für einen empfohlenen Reifendruck von 2 bar bis 9 bar gilt näherungsweise\n\n'
             '$p(x) = [[o.A]] \\cdot e^{-[[o.k]] \\cdot x}$ ($x$ … Breite des Reifens in mm, $p(x)$ … empfohlener Reifendruck in bar).')
T.mc('b1', 'FA 5.2', 'Welches ist das größtmögliche Intervall für die Reifenbreite, für das sich ein empfohlener Reifendruck von 2 bar bis 9 bar ergibt?',
     '$p(x) = 9$ und $p(x) = 2$ nach $x$ lösen; $p$ ist streng monoton fallend.',
     '$x_1 = \\frac{\\ln([[o.A]] / 9)}{[[o.k]]} \\approx [[o.x1]]$, $x_2 = \\frac{\\ln([[o.A]] / 2)}{[[o.k]]} \\approx [[o.x2]]$')
T.mc('b2', 'FA 5.3', 'Es gilt $p([[o.u2]]) - p([[o.u1]]) \\approx [[o.dp]]$. Welche Interpretation ist richtig?', 'Differenz zweier Funktionswerte = absolute Änderung.',
     '[[o.b2A]]')
V = []
for A, k, (u1, u2) in grid([19.1, 18.5, 20.2, 17.8], [0.0376, 0.035, 0.04, 0.042], [(20, 30), (25, 35), (30, 40), (22, 28), (35, 50)]):
    x1, x2 = math.log(A / 9) / k, math.log(A / 2) / k
    pa, pb = A * math.exp(-k * u1), A * math.exp(-k * u2)
    if pb < 2 or pa > 9:
        continue
    d = pb - pa
    iv = lambda a, b: f'$[{dm(round(a, 1))}; {dm(round(b, 1))}]$ (in mm)'
    V.append(dict(A=dm(A), k=dm(k), x1=dm(round(x1, 1)), x2=dm(round(x2, 1)), u1=u1, u2=u2, dp=dm(round(d, 1)),
                  b1A=iv(x1, x2), b1B=iv(A / 9 / k, A / 2 / k), b1C=iv(math.log(2) / k, math.log(9) / k),
                  b1D=iv(math.log(A / 9) / k - 5, math.log(A / 2) / k + 5),
                  b2A=f'Bei einer Verbreiterung des Reifens von {u1} mm auf {u2} mm sinkt der empfohlene Reifendruck um rund {de(round(-d, 1))} bar.',
                  b2B=f'Bei einer Verbreiterung des Reifens von {u1} mm auf {u2} mm sinkt der empfohlene Reifendruck um rund {de(round(-d / pa * 100, 1))} %.',
                  b2C=f'Bei einer Verbreiterung des Reifens um 1 mm sinkt der empfohlene Reifendruck um rund {de(round(-d, 1))} bar.',
                  b2D=f'Ein {u2} mm breiter Reifen hat einen empfohlenen Reifendruck von rund {de(round(-d, 1))} bar.'))
T.write(V)

# ---------------------------------------------------------------- PT1 26 Biathlon
T = Alt('ahs-2022-PT1-2-26', 'biathlon', 'Biathlon', ['typ 2', 'term-aufstellen', 'geschwindigkeit', 'integral', 'extremstelle', 'binomialverteilung'],
        grade=12, diff=3, mins=20)
T.context = ('Bei einem Biathlon-Wettbewerb sind drei Runden zu je [[o.LT]] m zu absolvieren. Nach der ersten und nach der zweiten Runde findet jeweils ein Schießen mit '
             'fünf Schüssen statt. Für jeden Fehlschuss muss eine 150 m lange Strafrunde absolviert werden.')
T.mc('a1', 'AG 2.1', 'Lisa läuft die drei Runden mit den durchschnittlichen Geschwindigkeiten $v_1$, $v_2$, $v_3$ (in m/s). Für jedes Schießen benötigt sie die Zeitdauer $t^*$ (in s). '
     'Beim ersten Schießen trifft sie alles, beim zweiten macht sie genau [[o.f]] Fehler; die Strafrunden läuft sie mit der durchschnittlichen Geschwindigkeit $v_S$. '
     'Mit welcher Formel berechnet man ihre Laufzeit $b$ (in s, inklusive Strafrunden und Schießen)?',
     'Zeit = Weg : Geschwindigkeit, für jede Teilstrecke einzeln; zweimal Schießen.', '[[o.a1A]]')
T.mc('b1', 'AN 4.3', 'Hannas Geschwindigkeit in der ersten Runde wird durch $v\\colon [0; 440] \\to \\mathbb{R}$ beschrieben ($t$ in s, $v(t)$ in m/s). '
     'Was gibt $\\frac{1}{T} \\cdot \\int_0^T v(t)\\,\\mathrm{d}t$ mit $T \\in (0; 440]$ an?', 'Zurückgelegter Weg geteilt durch die benötigte Zeit.',
     'Die mittlere Geschwindigkeit (in m/s) im Zeitintervall $[0; T]$.')
T.gap('b2', 'AN 3.3', 'Für genau zwei Zeitpunkte $t_1 < t_2$ in $(0; 440)$ gilt $v\'(t_i) = 0$ und $v\'\'(t_i) < 0$.\n\n'
      f'{GT} Die Zeitpunkte $t_1$ und $t_2$ sind **(1)** der Funktion $v$, und der Wert von $\\frac{{v(t_2) - v(t_1)}}{{t_2 - t_1}}$ entspricht der **(2)** im Zeitintervall $[t_1; t_2]$.',
      '$v\' = 0$ und $v\'\' < 0$: hinreichende Bedingung wofür? Der Differenzenquotient von $v$ ist eine mittlere Änderungsrate der Geschwindigkeit.',
      'Lokale Maximumstellen; der Differenzenquotient der Geschwindigkeit ist die durchschnittliche Beschleunigung.')
T.mc('c1', 'WS 3.2', 'Die Anzahl $X$ der Treffer von Daria bei 5 Schüssen ist binomialverteilt mit der Trefferwahrscheinlichkeit $p$. Mit welcher Formel berechnet man $[[o.ev]]$?',
     'Alle passenden Werte von $X$ auflisten und die Einzelwahrscheinlichkeiten addieren.', '[[o.c1A]]')


def bt(k, comp=False):
    c = math.comb(5, k)
    cs = '' if c == 1 else f'{c} \\cdot '
    pp = '' if k == 0 else ('p' if k == 1 else f'p^{k}')
    qq = '' if k == 5 else ('(1-p)' if k == 4 else f'(1-p)^{5 - k}')
    s = ' \\cdot '.join(x for x in (pp, qq) if x)
    return cs + s


def bt0(k):
    pp = '' if k == 0 else ('p' if k == 1 else f'p^{k}')
    qq = '' if k == 5 else ('(1-p)' if k == 4 else f'(1-p)^{5 - k}')
    return ' \\cdot '.join(x for x in (pp, qq) if x)


EV = {'≥4': ('P(X \\geq 4)', [4, 5]), '≥3': ('P(X \\geq 3)', [3, 4, 5]), '≤1': ('P(X \\leq 1)', [0, 1]), '≤2': ('P(X \\leq 2)', [0, 1, 2])}
V = []
for L, f, ev in grid([2500, 2000, 3000, 1500], [1, 2, 3, 4], list(EV)):
    lab, ks = EV[ev]
    other = [k for k in range(6) if k not in ks]
    s = 150 * f
    V.append(dict(LT=th(L), f=f, ev=lab,
                  a1A=f'$b = \\frac{{{L}}}{{v_1}} + \\frac{{{L}}}{{v_2}} + \\frac{{{L}}}{{v_3}} + 2 t^* + \\frac{{{s}}}{{v_S}}$',
                  a1B=f'$b = \\frac{{{L}}}{{v_1}} + \\frac{{{L}}}{{v_2}} + \\frac{{{L}}}{{v_3}} + t^* + \\frac{{{s}}}{{v_S}}$',
                  a1C=f'$b = \\frac{{{L}}}{{v_1}} + \\frac{{{L}}}{{v_2}} + \\frac{{{L}}}{{v_3}} + 2 t^* + {s} \\cdot v_S$',
                  a1D=f'$b = \\frac{{{3 * L}}}{{v_1 + v_2 + v_3}} + 2 t^* + \\frac{{{s}}}{{v_S}}$',
                  b1A='die mittlere Geschwindigkeit (in m/s) im Zeitintervall $[0; T]$', b1B='den zurückgelegten Weg (in m) im Zeitintervall $[0; T]$',
                  b1C='die mittlere Beschleunigung (in m/s²) im Zeitintervall $[0; T]$', b1D='die Geschwindigkeit (in m/s) zum Zeitpunkt $T$',
                  b2g1a='lokale Maximumstellen', b2g1b='lokale Minimumstellen', b2g1c='Wendestellen',
                  b2g2a='durchschnittlichen Beschleunigung', b2g2b='durchschnittlichen Geschwindigkeit', b2g2c='Länge der zurückgelegten Strecke',
                  c1A='$' + ' + '.join(bt(k) for k in ks) + '$', c1B='$' + ' + '.join(bt0(k) for k in ks) + '$',
                  c1C='$1 - \\left(' + ' + '.join(bt(k) for k in ks) + '\\right)$', c1D='$' + ' + '.join(bt(k) for k in other) + '$'))
T.write(V)

# ---------------------------------------------------------------- PT1 27 Weltbevölkerung (a, b)
T = Alt('ahs-2022-PT1-2-27', 'weltbevoelkerung', 'Weltbevölkerung', ['typ 2', 'exponentialfunktion', 'prozent', 'lineare-funktion', 'prozentuelle-abweichung'],
        grade=11, diff=3, mins=15)
T.context = ('Schätzung der Weltbevölkerung (in Milliarden, jeweils zur Jahresmitte):\n\n| Jahr | 1850 | 1900 | 1950 | 1960 | 1970 | 1990 | 2000 | 2010 | 2020 |\n'
             '|---|---|---|---|---|---|---|---|---|---|\n| Milliarden | 1,260 | 1,650 | 2,536 | 3,030 | 3,700 | 5,327 | 6,140 | 6,957 | 7,790 |')
T.mc('a1', 'FA 5.3', 'Nehmen Sie an, dass die Weltbevölkerung von [[o.y0]] bis [[o.y1]] jährlich um denselben Prozentsatz gewachsen ist. Wie groß ist dieser Prozentsatz?',
     'Wachstumsfaktor pro Jahr: $\\left(\\frac{N_1}{N_0}\\right)^{1/n}$.', '$\\left(\\frac{[[o.P1]]}{[[o.P0]]}\\right)^{\\frac{1}{[[o.n]]}} \\approx [[o.q]]$, also rund [[o.a1A]] pro Jahr')
T.mc('b1', 'FA 2.2', 'Ab [[o.yb]] wird die Weltbevölkerung durch eine lineare Funktion $f$ beschrieben ($t$ in Jahren ab [[o.yb]], $f(t)$ in Milliarden). '
     'Verwendet werden die Werte für [[o.yb]] und [[o.y2]]. Welche Funktionsgleichung ergibt sich?', 'Steigung = Zunahme : Anzahl der Jahre; $f(0)$ = Wert für [[o.yb]].',
     '$k = \\frac{[[o.Q2]] - [[o.Qb]]}{[[o.m2]]} \\approx [[o.kv]]$, also [[o.b1A]]')
T.mc('b2', 'FA 2.2', 'Um wie viel Prozent weicht der mit $f$ ermittelte Wert für [[o.y3]] vom Tabellenwert ab?', 'Relative Abweichung = (Modellwert − Tabellenwert) : Tabellenwert.',
     '$f([[o.m3]]) \\approx [[o.f3]]$; $\\frac{[[o.f3]] - [[o.Q3]]}{[[o.Q3]]} \\approx [[o.dev]]$')
W = {1850: 1.260, 1900: 1.650, 1950: 2.536, 1960: 3.030, 1970: 3.700, 1990: 5.327, 2000: 6.140, 2010: 6.957, 2020: 7.790}
V = []
for (y0, y1), (yb, y2, y3) in grid([(1850, 1950), (1850, 1900), (1900, 1950), (1900, 1960), (1950, 1970), (1960, 2000), (1950, 2000), (1850, 1960)],
                                   [(1960, 1990, 2010), (1960, 2000, 2020), (1970, 2000, 2020), (1970, 1990, 2010), (1970, 2000, 2010), (1960, 1990, 2020),
                                    (1970, 1990, 2020), (1990, 2010, 2020)]):
    n = y1 - y0
    q = (W[y1] / W[y0]) ** (1 / n)
    m2, m3 = y2 - yb, y3 - yb
    k = (W[y2] - W[yb]) / m2
    f3 = W[yb] + k * m3
    dev = (f3 - W[y3]) / W[y3] * 100
    V.append(dict(y0=y0, y1=y1, P0=dm(W[y0]), P1=dm(W[y1]), n=n, q=dm(round(q, 5)),
                  a1A=f'{de(round((q - 1) * 100, 2))} %', a1B=f'{de(round((W[y1] / W[y0] - 1) / n * 100, 2))} %',
                  a1C=f'{de(round((W[y1] / W[y0] - 1) * 100, 2))} %', a1D=f'{de(round(q * 10, 2))} %',
                  yb=yb, y2=y2, y3=y3, Qb=dm(W[yb]), Q2=dm(W[y2]), Q3=dm(W[y3]), m2=m2, m3=m3, kv=dm(round(k, 4)), f3=dm(round(f3, 3)),
                  dev=dm(round(dev, 2)) + ' \\, \\%',
                  b1A=f'$f(t) = {dm(round(k, 4))} \\cdot t + {dm(W[yb])}$', b1B=f'$f(t) = {dm(round(k, 4))} \\cdot t + {dm(W[y2])}$',
                  b1C=f'$f(t) = {dm(round(W[yb], 3))} \\cdot t + {dm(round(k, 4))}$', b1D=f'$f(t) = {dm(round((W[y2] - W[yb]) / W[yb], 4))} \\cdot t + {dm(W[yb])}$',
                  b2A=f'rund {de(round(dev, 2))} %', b2B=f'rund {de(round(f3 - W[y3], 2))} %', b2C=f'rund {de(round(-dev, 2))} %',
                  b2D=f'rund {de(round((f3 - W[y3]) / f3 * 100 + (0.5 if abs(dev) < 0.5 else 0), 2))} %'))
T.write(V)

# ---------------------------------------------------------------- PT2 25 Firmenlogos
T = Alt('ahs-2022-PT2-2-25', 'firmenlogos', 'Firmenlogos', ['typ 2', 'polynomfunktion', 'wendepunkt', 'trigonometrie', 'vieleck', 'quadratische-funktion'],
        grade=12, diff=3, mins=20)
T.mc('a1', 'AN 3.3', 'Die Begrenzungslinien eines Logos sind Teile der Graphen von $f(x) = \\frac{1}{[[o.q]]} \\cdot x^2 - [[o.r]]$ und $g(x) = a \\cdot (x^3 - [[o.x02]] \\cdot x)$ '
     '($x$, $f(x)$, $g(x)$ in cm). An der Stelle $x = [[o.x0]]$ haben $f$ und $g$ die gleiche Steigung. Welchen Wert hat $a$?',
     '$f\'([[o.x0]]) = g\'([[o.x0]])$ ansetzen.', '$f\'([[o.x0]]) = [[o.fs]]$, $g\'([[o.x0]]) = a \\cdot (3 \\cdot [[o.x02]] - [[o.x02]]) = [[o.c2]] a$ ⇒ $a = [[o.av]]$')
T.mc('a2', 'AN 3.3', 'Der Punkt $(0 \\mid 0)$ ist ein Wendepunkt des Graphen von $g$ (mit $a \\neq 0$). Warum kann der Graph von $g$ keinen weiteren Wendepunkt haben?',
     '$g\'\'$ berechnen und die Anzahl der Nullstellen überlegen.', '$g\'\'(x) = 6 a x$ ist eine lineare Funktion mit genau einer Nullstelle ($x = 0$).')
T.mc('b1', 'AG 4.1', 'Das Logo eines Autoherstellers hat die Form eines regelmäßigen [[o.nname]]. Der Abstand der Ecken vom Mittelpunkt beträgt $r = [[o.r0]]$ cm. '
     'Wie groß ist der Umfang $u$?', 'Das Vieleck in gleichschenkelige Dreiecke mit dem Winkel $\\frac{360°}{[[o.n]]}$ an der Spitze zerlegen.',
     '$s = 2 \\cdot [[o.r0]] \\cdot \\sin([[o.hw]]°) \\approx [[o.sv]]$ cm, $u = [[o.n]] s \\approx [[o.uv]]$ cm')
T.mc('c1', 'FA 1.7', 'Ein Logo ist symmetrisch bezüglich des Graphen der konstanten Funktion $h(x) = b$ ($b > 0$). Eine Begrenzungslinie ist Teil des Graphen von '
     '$f(x) = a \\cdot x^2$ ($a > 0$), die andere ist das Spiegelbild davon an $h$ und Teil des Graphen von $g$. Welche Funktionsgleichung hat $g$?',
     'Spiegeln an $y = b$: Der Abstand zu $b$ bleibt gleich, das Vorzeichen wechselt.', '$g(x) - b = b - f(x) \\Rightarrow g(x) = 2b - a x^2$')
NAMES = {5: 'Fünfecks', 6: 'Sechsecks', 8: 'Achtecks'}
V = []
for x0, q, rr, n, r0 in grid([2, 3, 4, 5], [4, 6, 8, 10], [1, 2, 3], [5, 6, 8], [2, 2.5, 3, 3.5, 4, 5]):
    a = 1 / (q * x0)
    s = 2 * r0 * math.sin(math.pi / n)
    fs = 2 * x0 / q
    V.append(dict(q=q, r=rr, x0=x0, x02=x0 * x0, fs=dm(round(fs, 4)), c2=2 * x0 * x0, av=f'\\frac{{1}}{{{q * x0}}}',
                  a1A=f'$a = \\frac{{1}}{{{q * x0}}}$', a1B=f'$a = \\frac{{1}}{{{q * x0 * x0}}}$', a1C=f'$a = \\frac{{{x0}}}{{{q}}}$', a1D=f'$a = \\frac{{1}}{{{3 * q * x0}}}$',
                  a2A='$g\'\'(x) = 6 a x$ ist linear und hat nur die Nullstelle $x = 0$.', a2B='$g$ ist punktsymmetrisch, daher gibt es nur einen Wendepunkt.',
                  a2C='$g\'(x) = 0$ hat genau zwei Lösungen.', a2D='$g$ hat genau drei Nullstellen.',
                  nname=NAMES[n], n=n, r0=dm(r0), hw=dm(180 / n), sv=dm(round(s, 3)), uv=dm(round(n * s, 2)),
                  b1A=f'rund {de(round(n * s, 2))} cm', b1B=f'rund {de(round(n * r0, 2))} cm', b1C=f'rund {de(round(n * r0 * math.sin(2 * math.pi / n), 2))} cm',
                  b1D=f'rund {de(round(2 * math.pi * r0, 2))} cm',
                  c1A='$g(x) = 2b - a x^2$', c1B='$g(x) = b - a x^2$', c1C='$g(x) = -a x^2 + \\frac{b}{2}$', c1D='$g(x) = a x^2 - 2b$'))
T.write(V)

# ---------------------------------------------------------------- PT2 26 Pelletsheizung (b)
T = Alt('ahs-2022-PT2-2-26', 'pelletsheizung', 'Pelletsheizung', ['typ 2', 'lineare-funktion', 'kostenfunktion', 'gleichung', 'schnittpunkt'], grade=10, diff=2, mins=10)
T.context = ('Familie Buchner heizt mit Heizöl und überlegt, auf eine Pelletsheizung umzusteigen. Annahmen ab 2019: Verbrauch rund [[o.ET]] kWh pro Jahr; Preise bleiben gleich '
             '(Heizöl [[o.poT]] €/kWh, Pellets [[o.ppT]] €/kWh); der Umstieg kostet einmalig [[o.IT]] €. $K_{Öl}(t)$ und $K_{P}(t)$ sind die geschätzten Gesamtkosten '
             '(in €) bis zur Zeit $t$ (in Jahren ab Beginn 2019).')
T.mc('b1', 'FA 2.2', 'Welche Funktionsgleichungen beschreiben $K_{Öl}$ und $K_{P}$?', 'Kosten pro Jahr = Verbrauch · Preis; die Umstiegskosten fallen einmalig an.', '[[o.b1A]]')
T.mc('b2', 'AG 2.3', 'Nach wie vielen Jahren sind die geschätzten Gesamtkosten für beide Heizungsarten gleich groß?', '$K_{Öl}(t) = K_P(t)$ nach $t$ lösen.',
     '$[[o.co]] t = [[o.I]] + [[o.cp]] t \\Rightarrow t_1 = \\frac{[[o.I]]}{[[o.dc]]} \\approx [[o.tv]]$')
V = []
for E, I, (po, pp) in grid([12000, 15000, 18000, 20000, 25000], [8000, 10000, 12000, 15000], [(0.0795, 0.0484), (0.095, 0.055), (0.11, 0.062), (0.085, 0.051)]):
    co, cp = E * po, E * pp
    t1 = I / (co - cp)
    V.append(dict(ET=th(E), poT=de(po), ppT=de(pp), IT=th(I), I=I, co=dm(round(co, 2)), cp=dm(round(cp, 2)), dc=dm(round(co - cp, 2)), tv=dm(round(t1, 2)),
                  b1A=f'$K_{{Öl}}(t) = {dm(round(co, 2))} t$, $K_P(t) = {dm(round(cp, 2))} t + {I}$',
                  b1B=f'$K_{{Öl}}(t) = {dm(round(co, 2))} t + {I}$, $K_P(t) = {dm(round(cp, 2))} t$',
                  b1C=f'$K_{{Öl}}(t) = {dm(po)} t$, $K_P(t) = {dm(pp)} t + {I}$',
                  b1D=f'$K_{{Öl}}(t) = {dm(round(co, 2))} t$, $K_P(t) = {dm(round(cp, 2))} \\cdot (t + {I})$',
                  b2A=f'nach rund {de(round(t1, 2))} Jahren', b2B=f'nach rund {de(round(I / cp, 2))} Jahren', b2C=f'nach rund {de(round(I / co, 2))} Jahren',
                  b2D=f'nach rund {de(round(I / (co + cp), 2))} Jahren'))
T.write(V)

# ---------------------------------------------------------------- PT2 27 Beschleunigungstest (a, c1)
T = Alt('ahs-2022-PT2-2-27', 'beschleunigungstest', 'Beschleunigungstest', ['typ 2', 'proportionalitaet', 'quadratische-funktion', 'gleichungssystem', 'beschleunigung'],
        grade=11, diff=3, mins=12)
T.context = 'Bei einem Beschleunigungstest wird ein Sportwagen aus dem Stillstand beschleunigt; $t$ Sekunden nach dem Start hat er die Geschwindigkeit $v(t)$ in km/h.'
T.mc('a1', 'FA 2.2', 'Im Zeitintervall $[0; [[o.t0]]]$ wird angenommen, dass die Geschwindigkeit $v_1$ direkt proportional zur Zeit ist. Nach [[o.t0]] s beträgt sie [[o.v0]] km/h. '
     'Welche Funktionsgleichung hat $v_1$?', 'Direkt proportional: $v_1(t) = k \\cdot t$.', '$k = \\frac{[[o.v0]]}{[[o.t0]]} = [[o.kv]]$, also [[o.a1A]]')
T.mc('c1', 'AG 2.5', 'Für Geschwindigkeiten $v \\in [80; 160]$ (in km/h) gilt näherungsweise $a(v) = 0{,}0003 \\cdot v^2 + b \\cdot v + c$ ($a(v)$ … Beschleunigung in m/s²). '
     'Es ist $a(80) = [[o.a80]]$ und $a(160) = [[o.a160]]$. Welche Werte haben $b$ und $c$?',
     'Zwei lineare Gleichungen in $b$ und $c$ aufstellen und lösen.', '$1{,}92 + 80 b + c = [[o.a80]]$, $7{,}68 + 160 b + c = [[o.a160]]$ ⇒ [[o.c1A]]')
V = []
for t0, v0, (A1, A2) in grid([2, 3, 4], [40, 45, 50, 55, 60, 72], [(6.7, 1.4), (7.2, 1.6), (6.4, 1.2), (7.5, 1.9), (6.9, 1.1)]):
    k = v0 / t0
    b = (A2 - A1 - 0.0003 * (160 ** 2 - 80 ** 2)) / 80
    c = A1 - 0.0003 * 6400 - b * 80
    b2 = (A2 - A1) / 80
    V.append(dict(t0=t0, v0=v0, kv=dm(round(k, 2)),
                  a1A=f'$v_1(t) = {dm(round(k, 2))} \\cdot t$', a1B=f'$v_1(t) = {dm(round(t0 / v0, 4))} \\cdot t$', a1C=f'$v_1(t) = {dm(round(k, 2))} \\cdot t + {t0}$',
                  a1D=f'$v_1(t) = {v0} \\cdot t$',
                  a80=dm(A1), a160=dm(A2),
                  c1A=f'$b \\approx {dm(round(b, 5))}$, $c \\approx {dm(round(c, 2))}$', c1B=f'$b \\approx {dm(round(b2, 5))}$, $c \\approx {dm(round(A1 - b2 * 80, 2))}$',
                  c1C=f'$b \\approx {dm(round(-b, 5))}$, $c \\approx {dm(round(A1 - 1.92 + b * 80, 2))}$',
                  c1D=f'$b \\approx {dm(round(b, 5))}$, $c \\approx {dm(round(A1 + 1.92 - b * 80, 2))}$'))
T.write(V)
