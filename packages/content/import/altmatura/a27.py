"""Altmatura AHS, Haupttermin 2014 (2014-PT1) – Teil 2 (Aufgaben 1–5). Die Parteidiagramme (Hallenbad a/b) und der
Konzentrationsgraph (Reaktionsgeschwindigkeit) werden durch Tabelle bzw. Funktionsgleichung ersetzt."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2014)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def tt(n):
    """Tausenderpunkt für Fließtext"""
    return f'{n:,}'.replace(',', '.')


def tm(n):
    """Tausendertrennung im Mathemodus"""
    return f'{n:,}'.replace(',', '\\,')


# ---------------------------------------------------------------- 1 Hallenbad
T = Alt('ahs-2014-PT1-2-01', 'hallenbad-besucherstatistik', 'Hallenbad: Besucherstatistik und Diagramm-Manipulation',
        ['typ 2', 'statistik', 'diagramm', 'relative-aenderung', 'quotient'], grade=9, diff=2, mins=15)
T.context = ('Ein Hallenbad veröffentlicht die jährlichen Besucherzahlen und die Anzahl der offenen Tage:\n\n| Jahr | [[o.yrs]] |\n|---|---|---|---|---|---|---|\n'
             '| Besucherzahl | [[o.vis]] |\n| offene Tage | [[o.days]] |\n\nDas Bad muss renoviert werden; im Gemeinderat wird über Renovierung oder Schließung entschieden.')
T.mc('a1', 'FA 1.4', 'Um wie viel Prozent hat sich die jährliche Besucherzahl von [[o.y0]] bis [[o.y1]] verändert?', 'Relative Änderung: $\\frac{B_{[[o.y1]]} - B_{[[o.y0]]}}{B_{[[o.y0]]}}$.',
     '$\\frac{[[o.v1]] - [[o.v0]]}{[[o.v0]]} \\approx [[o.rel]] \\%$')
T.mc('b1', 'WS 1.1', 'Eine Partei stellt die Besucherzahlen ab [[o.y2]] in einem Säulendiagramm dar, dessen senkrechte Achse erst bei [[o.cut]] beginnt. Welche Wirkung hat das?',
     'Wie wirken kleine Unterschiede, wenn die Achse abgeschnitten ist?', 'Kleine Unterschiede zwischen den Jahren werden optisch stark übertrieben; geringe Schwankungen wirken wie dramatische Veränderungen.')
T.mc('c1', 'WS 1.3', 'Wie viele Besucher/innen kamen im Jahr [[o.yq]] durchschnittlich pro Öffnungstag?', 'Besucherzahl durch offene Tage.', '$\\frac{[[o.vq]]}{[[o.dq]]} \\approx [[o.q]]$')
T.mc('c2', 'WS 1.3', 'Welche Aussage passt zur Entwicklung der Besucher/innen pro Öffnungstag ([[o.qs]])?', 'Betrachten Sie die Quotienten Jahr für Jahr.',
     'Die Besucherzahl pro Öffnungstag steigt jedes Jahr: Das Angebot wird an den offenen Tagen immer besser genutzt – ein Argument für die Renovierung.')
V = []
for y0, seed in grid([2000, 2004, 2008, 2012], range(12)):
    r = random.Random(seed * 31 + y0)
    yrs = list(range(y0, y0 + 6))
    days, rates = [], []
    d, q = r.randint(195, 205), r.uniform(160, 175)
    for i in range(6):
        days.append(d)
        rates.append(q)
        d -= r.randint(2, 6)
        q += r.uniform(1.2, 3.5)
    vis = [round(q_ * d_ / 100) * 100 for q_, d_ in zip(rates, days)]
    qs = [v / d_ for v, d_ in zip(vis, days)]
    if any(b <= a for a, b in zip(qs, qs[1:])):
        continue
    k = r.randint(0, 5)
    rel = (vis[-1] - vis[0]) / vis[0] * 100
    cut = (min(vis[2:]) // 500) * 500 - 500
    V.append(dict(yrs=' | '.join(map(str, yrs)), vis=' | '.join(tt(v) for v in vis), days=' | '.join(map(str, days)), y0=yrs[0], y1=yrs[-1], y2=yrs[2],
                  v0=tm(vis[0]), v1=tm(vis[-1]), rel=dm(round(rel, 1)), cut=tt(cut), yq=yrs[k], vq=tm(vis[k]), dq=days[k], q=dm(round(qs[k], 1)),
                  qs=', '.join(f'${dm(round(x, 1))}$' for x in qs),
                  a1A=f'$\\approx {dm(round(rel, 1))} \\%$', a1B=f'$\\approx {dm(round(rel * 10, 1))} \\%$', a1C='',
                  a1D=f'$\\approx {dm(round((days[-1] - days[0]) / days[0] * 100, 1))} \\%$',
                  b1A='Kleine Unterschiede wirken wie große Veränderungen.', b1B='Die Besucherzahlen werden kleiner dargestellt, als sie sind, ohne die Entwicklung zu verzerren.',
                  b1C='Die Darstellung ist neutral, weil alle Werte korrekt sind.', b1D='Die Zahlen wirken konstant, obwohl sie stark sinken.',
                  c1A=f'$\\approx {dm(round(qs[k], 1))}$', c1B=f'$\\approx {dm(round(days[k] / vis[k] * 1000, 1))}$', c1C=f'$\\approx {dm(round(vis[k] / 365, 1))}$', c1D=f'$\\approx {dm(round(vis[k] / days[0], 1)) if days[0] != days[k] else dm(round(vis[k] / (days[k] + 5), 1))}$',
                  c2A='Pro Öffnungstag kommen jedes Jahr mehr Besucher/innen: Renovierung lohnt sich.', c2B='Pro Öffnungstag kommen immer weniger Besucher/innen: Schließung ist sinnvoll.',
                  c2C='Die Besucherzahl pro Tag ist konstant, der Rückgang liegt nur an der Witterung.', c2D='Pro Öffnungstag schwanken die Zahlen stark ohne erkennbaren Trend.'))
for v in V:
    rel = float(v['rel'].replace('{,}', '.'))
    v['a1C'] = f'$\\approx {dm(round(rel - 5 if rel > -2 else rel + 5, 1))} \\%$'
T.write(V)

# ---------------------------------------------------------------- 2 Zustandsgleichung idealer Gase
T = Alt('ahs-2014-PT1-2-02', 'zustandsgleichung-ideales-gas', 'Zustandsgleichung idealer Gase', ['typ 2', 'formel', 'indirekte-proportionalitaet', 'differenzenquotient', 'ableitung'],
        grade=11, diff=3, mins=20)
T.context = ('Die Gleichung $p \\cdot V = n \\cdot R \\cdot T$ beschreibt Druck $p$, Volumen $V$, Stoffmenge $n$ und absolute Temperatur $T$ eines idealen Gases ($R$ konstant). '
             'Die Stoffmenge bleibt konstant. Bei gleichbleibender Temperatur gilt im betrachteten Versuch $p(V) = \\frac{[[o.c]]}{V}$ ($p$ in kPa, $V$ in L).')
T.mc('a1', 'AG 2.1', 'Wie lässt sich der Druck auf das [[o.kw]] bringen, wenn jeweils nur eine Zustandsgröße verändert wird?', '$p = \\frac{nRT}{V}$.', '$V$ auf [[o.inv]] verkleinern oder $T$ auf das [[o.kw]] erhöhen.')
T.mc('a2', 'FA 1.7', 'Welche Aussage über die Graphen (jeweils alle übrigen Größen konstant) ist korrekt?', 'Welche Größen sind direkt, welche indirekt proportional?', '[[o.a2A]]')
T.mc('b1', 'AN 1.3', 'Welchen Wert hat die mittlere Änderung $\\frac{p(V_2) - p(V_1)}{V_2 - V_1}$ im Intervall $\\lbrack [[o.V1]]; [[o.V2]] \\rbrack$, und warum ist sie negativ?',
     'Der Druck nimmt mit wachsendem Volumen ab.', '$\\frac{[[o.p2]] - [[o.p1]]}{[[o.V2]] - [[o.V1]]} = [[o.dq]]$ kPa/L; $p$ ist streng monoton fallend.')
T.mc('b2', 'AN 1.3', 'Wie lautet $p\'(V)$, und welchen Wert hat es bei $V = [[o.V0]]$ L?', '$p(V) = [[o.c]] \\cdot V^{-1}$.', '$p\'(V) = -\\frac{[[o.c]]}{V^2}$, $p\'([[o.V0]]) = [[o.pd]]$ kPa/L')
KW = {2: ('Doppelte', 'die Hälfte'), 3: ('Dreifache', 'ein Drittel'), 4: ('Vierfache', 'ein Viertel'), 5: ('Fünffache', 'ein Fünftel')}
A2 = [('$p(V)$ ist eine Hyperbel, $V(T)$ ist eine Gerade durch den Ursprung.', '$p(V)$ ist eine fallende Gerade, $V(T)$ ist eine Hyperbel.',
       '$p(T)$ ist eine Hyperbel, $V(p)$ ist eine steigende Gerade.', '$V(T)$ ist eine Exponentialkurve, $p(V)$ ist eine Parabel.'),
      ('$p(T)$ ist eine Gerade durch den Ursprung, $V(p)$ ist eine Hyperbel.', '$p(T)$ ist eine fallende Gerade, $V(p)$ ist eine Gerade durch den Ursprung.',
       '$p(V)$ ist eine steigende Gerade, $V(T)$ ist eine Hyperbel.', '$p(T)$ ist eine Hyperbel, $V(T)$ ist eine fallende Gerade.')]
V = []
for c, (V1, V2), k, a2 in grid([240, 300, 360, 480, 600, 120], [(2, 4), (3, 6), (2, 5), (4, 6), (1, 3), (3, 5)], [2, 3, 4, 5], A2):
    dq = -c / (V1 * V2)
    V0 = V2
    pd = -c / V0 ** 2
    V.append(dict(c=c, V1=V1, V2=V2, p1=dm(round(c / V1, 2)), p2=dm(round(c / V2, 2)), dq=dm(round(dq, 2)), V0=V0, pd=dm(round(pd, 2)), kw=KW[k][0], inv=KW[k][1],
                  a1A=f'$V$ auf {KW[k][1]} oder $T$ auf das {KW[k][0]}', a1B=f'$V$ auf das {KW[k][0]} oder $T$ auf {KW[k][1]}', a1C=f'nur $T$ auf das {KW[k][0]}',
                  a1D=f'$V$ und $T$ jeweils auf das {KW[k][0]}',
                  a2A=a2[0], a2B=a2[1], a2C=a2[2], a2D=a2[3],
                  b1A=f'${dm(round(dq, 2))}$; $p$ ist streng monoton fallend', b1B=f'${dm(round(-dq, 2))}$; $p$ ist streng monoton steigend',
                  b1C=f'${dm(round((c / V2 - c / V1), 2))}$; $p$ ist streng monoton fallend', b1D=f'${dm(round(-c / V2 ** 2, 2)) if V1 * V2 != V2 ** 2 else "-1"}$; $p\'$ ist konstant',
                  b2A=f'$p\'(V) = -\\frac{{{c}}}{{V^2}}$, $p\'({V0}) = {dm(round(pd, 2))}$', b2B=f'$p\'(V) = \\frac{{{c}}}{{V^2}}$, $p\'({V0}) = {dm(round(-pd, 2))}$',
                  b2C=f'$p\'(V) = -\\frac{{{c}}}{{2V}}$, $p\'({V0}) = {dm(round(-c / (2 * V0), 2))}$', b2D=f'$p\'(V) = {c} \\ln V$, $p\'({V0}) = {dm(round(c * math.log(V0), 2))}$'))
T.write(V)

# ---------------------------------------------------------------- 3 Chemische Reaktionsgeschwindigkeit
T = Alt('ahs-2014-PT1-2-03', 'chemische-reaktionsgeschwindigkeit', 'Chemische Reaktionsgeschwindigkeit', ['typ 2', 'exponentialfunktion', 'differenzenquotient', 'halbwertszeit', 'ableitung'],
        grade=12, diff=3, mins=20)
T.context = ('Bei der Reaktion $A \\to B + D$ entsteht aus einem Molekül $A$ je ein Molekül $B$ und $D$. Die Konzentration (in mol/L) von $A$ ist $c_A(t) = [[o.c0]] \\cdot e^{[[o.k]] t}$, '
             'die von $B$ ist $c_B(t) = [[o.c0]] - c_A(t)$ ($t$ in Minuten). Die Reaktionsgeschwindigkeit ist die Konzentrationsänderung pro Zeiteinheit.')
T.mc('a1', 'AN 1.3', 'Wie groß ist die durchschnittliche Reaktionsgeschwindigkeit des Stoffes $B$ im Zeitintervall $\\lbrack [[o.t1]]; [[o.t2]] \\rbrack$?', 'Differenzenquotient von $c_B$.',
     '$\\frac{c_B([[o.t2]]) - c_B([[o.t1]])}{[[o.dt]]} \\approx [[o.r]]$ mol/(L·min)')
T.mc('a2', 'AN 1.3', 'Wie ist die Gleichung $c_A\'(t) = -c_B\'(t)$ zu deuten?', 'Momentane Änderungsraten vergleichen.', 'Die Konzentration von $A$ nimmt zu jedem Zeitpunkt genauso stark ab, wie die von $B$ zunimmt.')
T.mc('b1', 'FA 5.3', 'Welche Bedeutung hat $c_0 = [[o.c0]]$, und welches Vorzeichen muss $k$ haben?', '$c_A(0)$; Verlauf von $c_A$.', '$c_0$ ist die Anfangskonzentration von $A$; $k < 0$, weil $c_A$ streng monoton fällt.')
T.mc('b2', 'FA 5.5', 'Nach welcher Zeit $\\tau$ hat sich die Konzentration von $A$ halbiert?', '$\\frac{c_0}{2} = c_0 \\cdot e^{k \\tau}$.', '$\\tau = \\frac{\\ln(0{,}5)}{k} = \\frac{\\ln 2}{[[o.ka]]} \\approx [[o.tau]]$ min')
V = []
for c0, k, (t1, t2) in grid([2, 2.5, 3, 4, 1.5, 5], [-0.3, -0.4, -0.5, -0.6, -0.8, -0.25], [(1, 3), (0, 2), (2, 4), (1, 4)]):
    cA = lambda t: c0 * math.exp(k * t)
    r = (cA(t1) - cA(t2)) / (t2 - t1)
    tau = math.log(2) / -k
    V.append(dict(c0=dm(c0), k=dm(k), t1=t1, t2=t2, dt=t2 - t1, r=dm(round(r, 3)), ka=dm(-k), tau=dm(round(tau, 2)),
                  a1A=f'$\\approx {dm(round(r, 3))}$', a1B=f'$\\approx {dm(round(-r, 3))}$', a1C=f'$\\approx {dm(round(c0 - cA(t2), 3))}$', a1D=f'$\\approx {dm(round(-k * c0 * math.exp(k * (t1 + t2) / 2) * 1.3, 3))}$',
                  a2A='$A$ nimmt zu jedem Zeitpunkt so stark ab, wie $B$ zunimmt.', a2B='Die Konzentrationen von $A$ und $B$ sind stets gleich groß.',
                  a2C='$B$ entsteht doppelt so schnell, wie $A$ zerfällt.', a2D='Die Reaktionsgeschwindigkeit ist konstant.',
                  b1A='$c_0$: Anfangskonzentration von $A$; $k < 0$', b1B='$c_0$: Endkonzentration von $B$; $k > 0$', b1C='$c_0$: Anfangskonzentration von $A$; $k > 0$',
                  b1D='$c_0$: Konzentration von $A$ nach einer Minute; $k < 0$',
                  b2A=f'$\\approx {dm(round(tau, 2))}$ min', b2B=f'$\\approx {dm(round(0.5 / -k, 2))}$ min', b2C=f'$\\approx {dm(round(math.log(c0 / 2) / -k, 2)) if abs(math.log(c0 / 2) / -k - tau) > 0.05 else dm(round(tau * 2, 2))}$ min',
                  b2D=f'$\\approx {dm(round(-k * math.log(2), 2))}$ min'))
T.write(V)

# ---------------------------------------------------------------- 4 Grenzkosten
T = Alt('ahs-2014-PT1-2-04', 'grenzkosten-stueckkosten', 'Grenzkosten und Stückkosten', ['typ 2', 'kostenfunktion', 'stueckkosten', 'grenzkosten', 'differenzenquotient'],
        grade=12, diff=3, mins=15)
T.context = 'Die Gesamtkosten eines Produkts sind $K(x) = [[o.a]] x^3 - [[o.b]] x^2 + [[o.c]] x + [[o.d]]$ ($x$ … produzierte Stückzahl, $K(x)$ in €).'
T.mc('a1', 'AN 1.1', 'Welche Gleichung hat die Stückkostenfunktion $\\overline{K}$?', '$\\overline{K}(x) = \\frac{K(x)}{x}$.', '$\\overline{K}(x) = [[o.a]] x^2 - [[o.b]] x + [[o.c]] + \\frac{[[o.d]]}{x}$')
T.mc('a2', 'AN 1.1', 'Wie hoch sind die Stückkosten bei einer Produktion von [[o.x0]] Stück?', 'In $\\overline{K}$ einsetzen.', '$\\overline{K}([[o.x0]]) \\approx [[o.kb]]$ €')
T.mc('b1', 'AN 1.3', '$K\'(x)$ wird oft als Kostenzuwachs bei Steigerung der Produktion um ein Stück gedeutet. Welches Änderungsmaß beschreibt diesen Zuwachs bei $x = [[o.x0]]$ exakt, und welchen Wert hat es?',
     'Änderung im Intervall $\\lbrack x; x + 1 \\rbrack$.', '$K([[o.x1]]) - K([[o.x0]]) \\approx [[o.dk]]$ € (dagegen $K\'([[o.x0]]) = [[o.kp]]$)')
T.mc('b2', 'AN 1.3', 'Für welchen Typ von Kostenfunktion ist diese Deutung von $K\'$ mathematisch exakt?', 'Wann stimmen Sekanten- und Tangentensteigung überein?', 'für lineare Kostenfunktionen')
V = []
for (a, b, c, d), x0 in grid([(0.001, 0.09, 2.8, 5), (0.002, 0.12, 3, 10), (0.001, 0.06, 2, 8), (0.0005, 0.06, 3.5, 20), (0.002, 0.15, 4, 12), (0.001, 0.12, 5, 30)], [40, 60, 80, 100, 120, 50]):
    K = lambda x: a * x ** 3 - b * x ** 2 + c * x + d
    kb = K(x0) / x0
    dk = K(x0 + 1) - K(x0)
    kp = 3 * a * x0 ** 2 - 2 * b * x0 + c
    if abs(dk - kp) < 0.005:
        continue
    V.append(dict(a=dm(a), b=dm(b), c=dm(c), d=d, x0=x0, x1=x0 + 1, kb=dm(round(kb, 2)), dk=dm(round(dk, 3)), kp=dm(round(kp, 3)),
                  a1A=f'$\\overline{{K}}(x) = {dm(a)} x^2 - {dm(b)} x + {dm(c)} + \\frac{{{d}}}{{x}}$', a1B=f'$\\overline{{K}}(x) = {dm(a)} x^2 - {dm(b)} x + {dm(c)} + {d}$',
                  a1C=f'$\\overline{{K}}(x) = {dm(round(3 * a, 4))} x^2 - {dm(round(2 * b, 4))} x + {dm(c)}$', a1D=f'$\\overline{{K}}(x) = {dm(a)} x^4 - {dm(b)} x^3 + {dm(c)} x^2 + {d} x$',
                  a2A=f'$\\approx {dm(round(kb, 2))}$ €', a2B=f'$\\approx {dm(round(K(x0), 2))}$ €', a2C=f'$\\approx {dm(round(kp, 2))}$ €' if abs(kp - kb) > 0.01 else f'$\\approx {dm(round(kb + 1, 2))}$ €',
                  a2D=f'$\\approx {dm(round(kb - d / x0, 2))}$ €',
                  b1A=f'$K({x0 + 1}) - K({x0}) \\approx {dm(round(dk, 3))}$', b1B=f'$K\'({x0}) = {dm(round(kp, 3))}$', b1C=f'$\\frac{{K({x0})}}{{{x0}}} \\approx {dm(round(kb, 3))}$',
                  b1D=f'$K\'\'({x0}) = {dm(round(6 * a * x0 - 2 * b, 3))}$',
                  b2A='lineare Kostenfunktionen', b2B='quadratische Kostenfunktionen', b2C='ertragsgesetzliche (kubische) Kostenfunktionen', b2D='exponentielle Kostenfunktionen'))
T.write(V)

# ---------------------------------------------------------------- 5 Sportwagen
T = Alt('ahs-2014-PT1-2-05', 'sportwagen-beschleunigung-weg', 'Sportwagen: Beschleunigung und Weg', ['typ 2', 'ableitung', 'integral', 'geschwindigkeit', 'lineare-funktion'],
        grade=12, diff=2, mins=15)
T.context = 'Ein Sportwagen beschleunigt in [[o.T]] s von 0 m/s auf [[o.vT]] m/s. Seine Geschwindigkeit ist $v(t) = -[[o.a]] t^3 + [[o.b]] t^2$ ($t$ in s, $v(t)$ in m/s).'
T.mc('a1', 'AN 1.3', 'Wie lautet die Beschleunigungsfunktion $a(t)$, und welchen Wert hat sie bei $t = [[o.t0]]$?', '$a(t) = v\'(t)$.', '$a(t) = -[[o.a3]] t^2 + [[o.b2]] t$, $a([[o.t0]]) = [[o.at]]$ m/s²')
T.mc('b1', 'AN 4.3', 'Welchen Weg legt der Wagen in den ersten [[o.T]] Sekunden zurück?', '$s([[o.T]]) = \\int_0^{[[o.T]]} v(t)\\,\\mathrm{d}t$.', '$s([[o.T]]) = \\left[-[[o.a4]] t^4 + [[o.b3]] t^3\\right]_0^{[[o.T]]} = [[o.s]]$ m')
T.mc('c1', 'FA 2.2', 'Angenommen, der Wagen beschleunigt gleichmäßig in [[o.T]] s von 0 auf [[o.vT]] m/s. Welche Gleichung hat $v_1$?', 'Lineare Funktion durch den Ursprung.',
     '$v_1(t) = [[o.k1]] \\cdot t$ (linearer Zusammenhang)')
T.mc('c2', 'AN 4.3', 'Welchen Weg legt der gleichmäßig beschleunigte Wagen in [[o.T]] s zurück?', 'Fläche unter $v_1$: Dreieck.', '$\\frac{[[o.T]] \\cdot [[o.vTm]]}{2} = [[o.s1]]$ m')
V = []
for (a, b, T_), t0 in grid([(0.5, 3.75, 4), (0.4, 3, 5), (0.25, 2.25, 6), (0.5, 3, 4), (0.3, 2.7, 6), (0.6, 4.2, 4), (0.75, 4.5, 4), (0.2, 2, 5)], [1, 2, 3]):
    vT = -a * T_ ** 3 + b * T_ ** 2
    at = -3 * a * t0 ** 2 + 2 * b * t0
    s = -a * T_ ** 4 / 4 + b * T_ ** 3 / 3
    k1 = vT / T_
    V.append(dict(a=dm(a), b=dm(b), T=T_, vT=de(round(vT, 2)), vTm=dm(round(vT, 2)), t0=t0, a3=dm(round(3 * a, 3)), b2=dm(round(2 * b, 3)), at=dm(round(at, 2)), a4=f'\\frac{{{dm(a)}}}{{4}}',
                  b3=f'\\frac{{{dm(b)}}}{{3}}', s=dm(round(s, 2)), k1=dm(round(k1, 3)), s1=dm(round(vT * T_ / 2, 2)),
                  a1A=f'$a({t0}) = {dm(round(at, 2))}$ m/s²', a1B=f'$a({t0}) = {dm(round(-a * t0 ** 3 + b * t0 ** 2, 2))}$ m/s²',
                  a1C=f'$a({t0}) = {dm(round(-6 * a * t0 + 2 * b, 2))}$ m/s²', a1D=f'$a({t0}) = {dm(round(vT / T_, 2)) if abs(vT / T_ - at) > 0.01 else dm(round(at + 2, 2))}$ m/s²',
                  b1A=f'${dm(round(s, 2))}$ m', b1B=f'${dm(round(vT * T_, 2))}$ m', b1C=f'${dm(round(vT * T_ / 3, 2))}$ m', b1D=f'${dm(round(-a * T_ ** 4 / 3 + b * T_ ** 3 / 2, 2))}$ m',
                  c1A=f'$v_1(t) = {dm(round(k1, 3))} t$', c1B=f'$v_1(t) = {dm(round(vT, 2))} t$', c1C=f'$v_1(t) = {dm(round(T_ / vT, 3))} t$', c1D=f'$v_1(t) = {dm(round(k1, 3))} t^2$',
                  c2A=f'${dm(round(vT * T_ / 2, 2))}$ m', c2B=f'${dm(round(vT * T_, 2))}$ m', c2C=f'${dm(round(k1, 2))}$ m', c2D=f'${dm(round(vT * T_ / 2 + T_ * 2, 2))}$ m'))
T.write(V)
