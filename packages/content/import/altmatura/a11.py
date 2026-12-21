"""Altmatura AHS, Nebentermine 2020 (Herbst, Winter) – Teil 2. Nur nicht durch SRDP-Aufgaben abgedeckte bzw. nicht grafikgebundene Teile."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2011)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


def solve(fn, target, lo, hi):
    up = fn(hi) > fn(lo)
    for _ in range(100):
        mid = (lo + hi) / 2
        if (fn(mid) < target) == up:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- PT2 25 Solarthermie-Anlagen
T = Alt('ahs-2020-PT2-2-25', 'solarthermie-anlagen', 'Solarthermie-Anlagen', ['typ 2', 'trigonometrie', 'polynomfunktion', 'nullstelle', 'integral'], grade=12, diff=4, mins=20)
T.mc('a1', 'AG 4.1', 'Ein Solarmodul der Länge $l$ schließt mit dem waagrechten Boden den Winkel $\\varphi$ ein; eine senkrechte Stütze der Länge $s$ an seinem oberen Ende wird so '
     'verstellt, dass das Modul normal zu den Sonnenstrahlen steht. Die Sonnenstrahlen treffen unter dem Winkel $\\varepsilon$ auf den Boden. Welche Formel gilt für $s$?',
     'Modul ⟂ Sonnenstrahlen ⇒ $\\varphi = 90° - \\varepsilon$; im rechtwinkeligen Dreieck ist $l$ die Hypotenuse.', '$s = l \\cdot \\sin(\\varphi) = l \\cdot \\cos(\\varepsilon)$')
T.mc('a2', 'AG 4.1', 'Das Modul ist [[o.lT]] mm lang; $\\varepsilon$ nimmt im Laufe eines Tages Werte von [[o.e1]]° bis [[o.e2]]° an. Wie groß ist der maximale Wert von $s$?',
     '$\\cos$ ist auf $[0°; 90°]$ fallend – das Maximum liegt beim kleinsten Winkel.', '$s_{max} = [[o.l]] \\cdot \\cos([[o.e1]]°) \\approx [[o.sv]]$ mm')
T.mc('b1', 'AN 3.3', 'Die Leistung einer Anlage an einem wolkenfreien Tag ist $P(t) = 0{,}0136 a^3 t^4 - 0{,}272 a^2 t^3 + 1{,}36 a t^2 = 1{,}36 a t^2 \\cdot (0{,}1 a t - 1)^2$ '
     '($t$ in h seit Sonnenaufgang, $P(t)$ in kW). Bei Sonnenauf- und -untergang ist $P = 0$, dazwischen positiv. Die Sonne geht um [[o.auf]] Uhr auf und um [[o.unt]] Uhr unter. '
     'Welchen Wert hat $a$?', 'Die zweite Nullstelle von $P$ ist $t = \\frac{10}{a}$ – sie muss die Tageslänge sein.', 'Tageslänge [[o.DT]] h ⇒ $a = \\frac{10}{[[o.D]]} \\approx [[o.av]]$')
T.mc('b2', 'AN 4.3', 'Wie viel Arbeit (in kWh) verrichtet die Anlage an diesem Tag?', '$\\int_0^{[[o.D]]} P(t)\\,\\mathrm{d}t$ mit Technologie berechnen.',
     '$\\int_0^{[[o.D]]} P(t)\\,\\mathrm{d}t \\approx [[o.Wv]]$ kWh')
V = []
for l, (e1, e2), (h1, m1, h2, m2) in grid([1666, 1500, 1800, 2000, 1250], [(14, 65), (20, 60), (10, 55), (18, 70)],
                                          [(7, 8, 18, 38), (6, 30, 19, 0), (7, 45, 16, 45), (5, 15, 20, 51), (8, 0, 16, 0), (6, 54, 17, 24)]):
    D = (h2 * 60 + m2 - h1 * 60 - m1) / 60
    a = 10 / D
    W = 13.6 * D * D / 30
    s = l * math.cos(math.radians(e1))
    V.append(dict(l=l, lT=th(l), e1=e1, e2=e2, sv=dm(round(s, 1)), auf=f'{h1}:{m1:02d}', unt=f'{h2}:{m2:02d}', D=dm(round(D, 4)), DT=de(round(D, 4)), av=dm(round(a, 4)), Wv=dm(round(W, 2)),
                  a1A='$s = l \\cdot \\cos(\\varepsilon)$', a1B='$s = l \\cdot \\sin(\\varepsilon)$', a1C='$s = l \\cdot \\tan(\\varepsilon)$', a1D='$s = \\frac{l}{\\cos(\\varepsilon)}$',
                  a2A=f'rund {de(round(s, 1))} mm', a2B=f'rund {de(round(l * math.cos(math.radians(e2)), 1))} mm', a2C=f'rund {de(round(l * math.sin(math.radians(e2)), 1))} mm',
                  a2D=f'rund {de(round(l * math.sin(math.radians(e1)), 1))} mm',
                  b1A=f'$a \\approx {dm(round(a, 4))}$', b1B=f'$a \\approx {dm(round(D / 10, 4))}$', b1C=f'$a \\approx {dm(round(1 / D, 4))}$', b1D=f'$a \\approx {dm(round(5 / D, 4))}$',
                  b2A=f'rund {de(round(W, 2))} kWh', b2B=f'rund {de(round(13.6 * D * D / 30 / D, 2))} kWh', b2C=f'rund {de(round(13.6 * D * D / 16, 2))} kWh',
                  b2D=f'rund {de(round(W * 2, 2))} kWh'))
T.write(V)

# ---------------------------------------------------------------- PT2 26 Benzinverbrauch
T = Alt('ahs-2020-PT2-2-26', 'benzinverbrauch', 'Benzinverbrauch', ['typ 2', 'funktion', 'prozent', 'lineare-funktion', 'extremstelle', 'gleichung'], grade=12, diff=4, mins=25)
T.context = ('Der Benzinverbrauch eines Kleinwagens wird beschrieben durch\n\n$B(v) = 0{,}000483 \\cdot v^2 - 0{,}0326 \\cdot v + 2{,}1714 + \\frac{66}{v}$ mit $20 < v < 150$\n\n'
             '($v$ … Geschwindigkeit in km/h, $B(v)$ … Benzinverbrauch in L/100 km).')
T.mc('a1', 'FA 1.4', 'Um wie viel Prozent ist der Verbrauch bei [[o.vb]] km/h höher als bei [[o.va]] km/h?', '$\\frac{B([[o.vb]])}{B([[o.va]])} - 1$.',
     '$B([[o.vb]]) \\approx [[o.Bb]]$, $B([[o.va]]) \\approx [[o.Ba]]$ ⇒ [[o.a1A]] höher')
T.mc('a2', 'FA 1.5', 'Der Verbrauch bei 40 km/h ist um [[o.r]] % geringer als bei einer Geschwindigkeit $v_1$ mit $20 < v_1 < 40$. Wie groß ist $v_1$?',
     '$B(40) = [[o.f]] \\cdot B(v_1)$ mit Technologie lösen.', '$B(v_1) = \\frac{B(40)}{[[o.f]]} \\approx [[o.Bt]]$ ⇒ $v_1 \\approx [[o.v1]]$ km/h')
T.mc('b1', 'FA 2.2', 'Für hohe Geschwindigkeiten wird $B$ durch eine lineare Funktion $f$ mit $f([[o.p1]]) = B([[o.p1]])$ und $f([[o.p2]]) = B([[o.p2]])$ angenähert. Welche Gleichung hat $f$?',
     'Steigung aus den beiden Punkten, dann $d$ bestimmen.', '$k = \\frac{B([[o.p2]]) - B([[o.p1]])}{[[o.dp]]} \\approx [[o.k]]$ ⇒ [[o.b1A]]')
T.mc('c1', 'AN 3.3', 'Bei welcher Geschwindigkeit $v_{min}$ ist der Verbrauch am geringsten, und wie groß ist er?', '$B\'(v) = 0$ mit Technologie lösen.',
     '$v_{min} \\approx [[o.vm]]$ km/h, $B_{min} \\approx [[o.Bm]]$ L/100 km')
T.mc('c2', 'AN 3.3', 'Bei zu niedrigem Reifendruck gilt $g(v) = [[o.gf]] \\cdot B(v)$. Bei welchen beiden Geschwindigkeiten ist dann der Verbrauch um [[o.dT]] L/100 km höher als $B_{min}$?',
     '$g(v) = B_{min} + [[o.d]]$ mit Technologie lösen.', '$g(v) = [[o.tgt]]$ ⇒ $v \\approx [[o.u1]]$ km/h und $v \\approx [[o.u2]]$ km/h')
B = lambda v: 0.000483 * v * v - 0.0326 * v + 2.1714 + 66 / v
vs = [20.01 + i * 0.01 for i in range(int((149.99 - 20.01) / 0.01))]
vm = min(vs, key=B)
Bm = B(vm)
V = []
for (va, vb), r, (p1, p2), (gf, d) in grid([(70, 90), (60, 80), (80, 100), (50, 70), (90, 120)], [20, 25, 30], [(100, 130), (110, 140), (100, 140), (120, 145)],
                                           [(1.02, 2), (1.03, 1.5), (1.02, 2.5), (1.05, 2)]):
    pct = (B(vb) / B(va) - 1) * 100
    f = 1 - r / 100
    Bt = B(40) / f
    v1 = solve(B, Bt, 20.001, vm)
    k = (B(p2) - B(p1)) / (p2 - p1)
    dd = B(p1) - k * p1
    tgt = Bm + d
    g = lambda v: gf * B(v)
    u1 = solve(g, tgt, 20.001, vm)
    u2 = solve(g, tgt, vm, 149.99)
    V.append(dict(va=va, vb=vb, Ba=dm(round(B(va), 3)), Bb=dm(round(B(vb), 3)), r=r, f=dm(f), Bt=dm(round(Bt, 3)), v1=dm(round(v1, 2)),
                  p1=p1, p2=p2, dp=p2 - p1, k=dm(round(k, 5)), vm=dm(round(vm, 1)), Bm=dm(round(Bm, 3)), gf=dm(gf), d=dm(d), dT=de(d), tgt=dm(round(tgt, 3)),
                  u1=dm(round(u1, 1)), u2=dm(round(u2, 1)),
                  a1A=f'rund {de(round(pct, 2))} %', a1B=f'rund {de(round(B(vb) - B(va), 2))} %', a1C=f'rund {de(round((1 - B(va) / B(vb)) * 100, 2))} %',
                  a1D=f'rund {de(round((vb / va - 1) * 100, 2))} %',
                  a2A=f'rund {de(round(v1, 2))} km/h', a2B=f'rund {de(round(40 * f, 2))} km/h', a2C=f'rund {de(round(solve(B, B(40) * (1 + r / 100), 20.001, vm), 2))} km/h',
                  a2D=f'rund {de(round(solve(B, B(40) / f, vm, 149.99), 2))} km/h',
                  b1A=f'$f(v) = {dm(round(k, 5))} \\cdot v {"+" if dd >= 0 else "-"} {dm(round(abs(dd), 3))}$',
                  b1B=f'$f(v) = {dm(round(k, 5))} \\cdot v + {dm(round(B(p1), 3))}$',
                  b1C=f'$f(v) = {dm(round(B(p2) / p2, 5))} \\cdot v$',
                  b1D=f'$f(v) = {dm(round(k * 10, 5))} \\cdot v {"+" if dd >= 0 else "-"} {dm(round(abs(dd), 3))}$',
                  c1A=f'$v_{{min}} \\approx {dm(round(vm, 1))}$ km/h, $B_{{min}} \\approx {dm(round(Bm, 3))}$ L/100 km',
                  c1B=f'$v_{{min}} \\approx {dm(round(vm + 20, 1))}$ km/h, $B_{{min}} \\approx {dm(round(B(vm + 20), 3))}$ L/100 km',
                  c1C=f'$v_{{min}} = 20$ km/h, $B_{{min}} \\approx {dm(round(B(20.01), 3))}$ L/100 km',
                  c1D=f'$v_{{min}} \\approx {dm(round(vm, 1))}$ km/h, $B_{{min}} \\approx {dm(round(Bm * gf, 3))}$ L/100 km',
                  c2A=f'rund {de(round(u1, 1))} km/h und {de(round(u2, 1))} km/h',
                  c2B=f'rund {de(round(solve(B, tgt, 20.001, vm), 1))} km/h und {de(round(solve(B, tgt, vm, 149.99), 1))} km/h',
                  c2C=f'rund {de(round(solve(g, Bm * gf + d, 20.001, vm), 1))} km/h und {de(round(solve(g, Bm * gf + d, vm, 149.99), 1))} km/h',
                  c2D=f'rund {de(round(u1, 1))} km/h und {de(round(vm, 1))} km/h'))
T.write(V)

# ---------------------------------------------------------------- PT2 27 Bevölkerungswachstum in Afrika (d)
T = Alt('ahs-2020-PT2-2-27', 'bevoelkerungswachstum-afrika', 'Bevölkerungswachstum in Afrika', ['typ 2', 'mittlere-aenderungsrate', 'lineares-modell', 'prognose'],
        grade=10, diff=2, mins=10)
T.context = ('Durchschnittliche Lebenserwartung der afrikanischen Bevölkerung (in Jahren):\n\n| Jahr | 1953 | 1963 | 1973 | 1983 | 1993 | 2003 | 2008 | 2013 | 2018 |\n'
             '|---|---|---|---|---|---|---|---|---|---|\n| Lebenserwartung | 37,5 | 42,3 | 46,6 | 50,5 | 51,7 | 53,7 | 57,0 | 60,2 | 62,4 |')
T.mc('d1', 'AN 1.1', 'Wie groß ist die mittlere jährliche Zunahme $k$ der Lebenserwartung im Zeitraum von [[o.y0]] bis [[o.y1]]?', 'Differenzenquotient: Zunahme : Anzahl der Jahre.',
     '$k = \\frac{[[o.L1]] - [[o.L0]]}{[[o.n]]} \\approx [[o.kv]]$ Jahre pro Jahr')
T.mc('d2', 'FA 2.2', 'Ab [[o.y1]] nimmt die Lebenserwartung jährlich konstant um $k$ zu. In welchem Jahr erreicht bzw. überschreitet sie erstmals den Wert [[o.ET]] Jahre?',
     '$[[o.L1]] + k \\cdot n \\geq [[o.E]]$ nach $n$ lösen und aufrunden.', '$n \\geq \\frac{[[o.E]] - [[o.L1]]}{[[o.kv]]} \\approx [[o.nx]]$ ⇒ Jahr [[o.yy]]')
L = {1953: 37.5, 1963: 42.3, 1973: 46.6, 1983: 50.5, 1993: 51.7, 2003: 53.7, 2008: 57.0, 2013: 60.2, 2018: 62.4}
V = []
for y0, y1, E in grid([1953, 1963, 1973, 1983], [2008, 2013, 2018], [78.5, 76.0, 80.0, 72.5]):
    n = y1 - y0
    k = (L[y1] - L[y0]) / n
    nx = (E - L[y1]) / k
    yy = y1 + math.ceil(nx)
    V.append(dict(y0=y0, y1=y1, L0=dm(L[y0]), L1=dm(L[y1]), n=n, kv=dm(round(k, 4)), E=dm(E), ET=de(E), nx=dm(round(nx, 2)), yy=yy,
                  d1A=f'rund {de(round(k, 4))} Jahre pro Jahr', d1B=f'rund {de(round(L[y1] / L[y0], 4))} Jahre pro Jahr', d1C=f'rund {de(round(L[y1] - L[y0], 4))} Jahre pro Jahr',
                  d1D=f'rund {de(round((L[y1] - L[y0]) / L[y0], 4))} Jahre pro Jahr',
                  d2A=str(yy), d2B=str(yy - 1), d2C=str(round(y1 + (E - L[y1]) / (k * 2))), d2D=str(y0 + math.ceil((E - L[y0]) / k)) if y0 + math.ceil((E - L[y0]) / k) not in (yy, yy - 1) else str(yy + 7)))
T.write(V)

# ---------------------------------------------------------------- PT3 25 Tee (b, c)
T = Alt('ahs-2020-PT3-2-25', 'tee', 'Tee', ['typ 2', 'lineare-funktion', 'abweichung', 'exponentialfunktion', 'abkuehlung'], grade=12, diff=3, mins=18)
T.mc('b1', 'FA 2.2', 'Menge des in China produzierten Tees (in Mio. t):\n\n| Jahr | 2011 | 2013 | 2015 | 2017 |\n|---|---|---|---|---|\n| Menge | [[o.m0T]] | [[o.m2T]] | [[o.m4T]] | [[o.m6T]] |\n\n'
     'Die Menge wird durch eine lineare Funktion $g$ beschrieben ($t$ in Jahren ab 2011). Welche Gleichung ergibt sich aus den Werten für 2011 und 2017?',
     'Steigung aus den beiden Jahren (6 Jahre Abstand).', '$k = \\frac{[[o.m6]] - [[o.m0]]}{6} \\approx [[o.k]]$ ⇒ [[o.b1A]]')
T.mc('b2', 'FA 2.2', 'In welchem der Jahre 2013 und 2015 ist der Betrag der Abweichung zwischen $g$ und dem Tabellenwert größer, und wie groß ist er?',
     '$|g(2) - [[o.m2]]|$ und $|g(4) - [[o.m4]]|$ vergleichen.', '$|g(2) - [[o.m2]]| \\approx [[o.e2]]$, $|g(4) - [[o.m4]]| \\approx [[o.e4]]$ ⇒ [[o.b2A]]')
T.mc('c1', 'FA 5.2', 'Für die Temperatur eines Tees gilt $T(t) = (T_0 - T_U) \\cdot e^{-k t} + T_U$ ($t$ in min, Temperaturen in °C). Ein Tee mit $T_0 = [[o.T0]]$ °C kühlt bei '
     '$T_U = [[o.TU]]$ °C in [[o.t]] Minuten auf [[o.Tt]] °C ab. Wie groß ist $k$?', '$T([[o.t]]) = [[o.Tt]]$ nach $k$ lösen.',
     '$e^{-[[o.t]] k} = \\frac{[[o.Tt]] - [[o.TU]]}{[[o.T0]] - [[o.TU]]} \\Rightarrow k \\approx [[o.kv]]$')
T.mc('c2', 'FA 5.2', 'Mit demselben $k$ kühlen ein Tee mit [[o.T0]] °C und ein Tee mit [[o.T1]] °C ab. Bei welcher Umgebungstemperatur $T_U$ erreichen beide in der gleichen Zeit die Hälfte '
     'ihrer Anfangstemperatur (in °C)?', 'Für beide Tees muss $\\frac{T_0/2 - T_U}{T_0 - T_U}$ gleich sein.',
     '$\\frac{[[o.h0]] - T_U}{[[o.T0]] - T_U} = \\frac{[[o.h1]] - T_U}{[[o.T1]] - T_U}$ führt auf $T_U = 0$ °C (dann ist der Quotient immer $\\frac{1}{2}$).')
DATA = [(1.55, 1.85, 2.23, 2.55), (1.40, 1.71, 2.02, 2.38), (1.62, 1.90, 2.31, 2.66), (1.48, 1.83, 2.11, 2.46)]
V = []
for (m0, m2, m4, m6), (T0, TU, t, Tt), T1 in grid(DATA, [(90, 20, 10, 65), (85, 22, 8, 64), (95, 18, 12, 60), (80, 21, 5, 66), (90, 25, 15, 55)], [70, 60, 75, 65]):
    k = (m6 - m0) / 6
    e2, e4 = abs(m0 + 2 * k - m2), abs(m0 + 4 * k - m4)
    if abs(e2 - e4) < 0.005:
        continue
    yb, eb = (2013, e2) if e2 > e4 else (2015, e4)
    ys, es = (2015, e4) if e2 > e4 else (2013, e2)
    kv = -math.log((Tt - TU) / (T0 - TU)) / t
    V.append(dict(m0=dm(m0), m2=dm(m2), m4=dm(m4), m6=dm(m6), m0T=de(m0), m2T=de(m2), m4T=de(m4), m6T=de(m6), k=dm(round(k, 4)), e2=dm(round(e2, 4)), e4=dm(round(e4, 4)),
                  b1A=f'$g(t) = {dm(round(k, 4))} \\cdot t + {dm(m0)}$', b1B=f'$g(t) = {dm(round(m6 - m0, 4))} \\cdot t + {dm(m0)}$',
                  b1C=f'$g(t) = {dm(round(k, 4))} \\cdot t + {dm(m6)}$', b1D=f'$g(t) = {dm(m0)} \\cdot t + {dm(round(k, 4))}$',
                  b2A=f'{yb}, rund {de(round(eb, 3))} Mio. t', b2B=f'{ys}, rund {de(round(es, 3))} Mio. t', b2C=f'{yb}, rund {de(round(eb + es, 3))} Mio. t',
                  b2D=f'{ys}, rund {de(round(eb, 3))} Mio. t',
                  T0=T0, TU=TU, t=t, Tt=Tt, kv=dm(round(kv, 5)), T1=T1, h0=dm(T0 / 2), h1=dm(T1 / 2),
                  c1A=f'$k \\approx {dm(round(kv, 5))}$', c1B=f'$k \\approx {dm(round(-math.log(Tt / T0) / t, 5))}$', c1C=f'$k \\approx {dm(round((T0 - Tt) / (T0 - TU) / t, 5))}$',
                  c1D=f'$k \\approx {dm(round(math.log((T0 - TU) / (Tt - TU)) * t / 100, 5))}$',
                  c2A='$T_U = 0$ °C', c2B=f'$T_U = {TU}$ °C', c2C=f'$T_U = {dm((T0 + T1) / 4)}$ °C', c2D=f'$T_U = {dm((T0 - T1) / 2)}$ °C'))
T.write(V)

# ---------------------------------------------------------------- PT3 26 Erderwärmung (a)
T = Alt('ahs-2020-PT3-2-26', 'erderwaermung', 'Erderwärmung', ['typ 2', 'exponentialfunktion', 'extremstelle', 'kruemmung', 'zweite-ableitung'], grade=12, diff=3, mins=12)
T.context = ('Die globale Mitteltemperatur wird modellhaft beschrieben durch $T(t) = [[o.a]] \\cdot e^{[[o.r]] \\cdot t} - [[o.c]] \\cdot t + 11{,}1$ '
             '($t$ in Jahren ab 1900, $T(t)$ in °C).')
T.mc('a1', 'AN 3.3', 'Die Funktion $T$ hat an der Stelle $t_0$ eine lokale Extremstelle. Wie groß ist $t_0$?', '$T\'(t) = 0$ nach $t$ lösen (Logarithmus).',
     '$T\'(t) = [[o.ar]] \\cdot e^{[[o.r]] t} - [[o.c]] = 0 \\Rightarrow t_0 = \\frac{\\ln([[o.c]] / [[o.ar]])}{[[o.r]]} \\approx [[o.t0]]$')
T.mc('a2', 'AN 3.3', 'Warum steigt gemäß diesem Modell die globale Mitteltemperatur ab der Stelle $t_0$ immer schneller an?',
     'Was sagt das Vorzeichen von $T\'\'$ über $T\'$ aus?', '$T\'\'(t) = [[o.ar2]] \\cdot e^{[[o.r]] t} > 0$ für alle $t$, also ist $T\'$ streng monoton steigend; ab $t_0$ ist $T\' > 0$ und wird immer größer.')
V = []
for a, c, r in grid([2.0, 2.2, 2.5, 2.7, 3.0, 2.4], [0.025, 0.03, 0.035, 0.04], [0.007, 0.008, 0.006]):
    if c <= a * r:
        continue
    t0 = math.log(c / (a * r)) / r
    V.append(dict(a=dm(a), c=dm(c), r=dm(r), ar=dm(round(a * r, 5)), ar2=dm(round(a * r * r, 7)), t0=dm(round(t0, 2)),
                  a1A=f'$t_0 \\approx {dm(round(t0, 2))}$', a1B=f'$t_0 \\approx {dm(round(math.log(c / a) / r, 2))}$' if c / a < 1 else f'$t_0 \\approx {dm(round(t0 * 2, 2))}$',
                  a1C=f'$t_0 \\approx {dm(round(c / (a * r) / r, 2))}$', a1D=f'$t_0 \\approx {dm(round(math.log(a * r / c) / r * -1 + 15, 2))}$',
                  a2A='$T\'\'(t) > 0$ für alle $t$: $T\'$ ist streng monoton steigend und ab $t_0$ positiv.',
                  a2B='$T\'(t) > 0$ für alle $t$: $T$ ist überall streng monoton steigend.',
                  a2C='$T(t_0)$ ist ein lokales Maximum, danach wächst $T$ exponentiell.',
                  a2D='$T\'\'(t_0) = 0$: An der Stelle $t_0$ liegt eine Wendestelle.'))
T.write(V)

# ---------------------------------------------------------------- PT3 27 Elektromobilität
T = Alt('ahs-2020-PT3-2-27', 'elektromobilitaet', 'Elektromobilität', ['typ 2', 'differenzengleichung', 'gleichungssystem', 'indirekte-proportionalitaet', 'lineare-funktion'],
        grade=11, diff=3, mins=25)
T.mc('a1', 'FA 5.4', 'Bestand an Elektroautos: Ende 2015 [[o.B0T]], Ende 2016 [[o.B1T]], Ende 2017 [[o.B2T]]. Die Differenzengleichung $B_{n+1} = B_n \\cdot a + b$ beschreibt diese Entwicklung '
     '($B_0$ … Bestand Ende 2015). Welche Werte haben $a$ und $b$?', 'Zwei Gleichungen: $B_1 = a B_0 + b$ und $B_2 = a B_1 + b$.',
     '$a = \\frac{B_2 - B_1}{B_1 - B_0} \\approx [[o.av]]$, $b = B_1 - a B_0 \\approx [[o.bv]]$')
T.mc('a2', 'FA 5.4', 'Ende August 2018 betrug der Bestand [[o.B3T]]. Um wie viele Autos hätte er im Rest des Jahres 2018 noch steigen müssen, damit die Differenzengleichung auch für Ende 2018 stimmt?',
     '$B_3 = a \\cdot B_2 + b$ berechnen und den Augustwert abziehen.', '$B_3 \\approx [[o.B3m]]$, Differenz [[o.a2A]]')
T.mc('b1', 'FA 1.7', 'Batteriekapazität (kWh) = Ladeleistung (kW) · Ladezeit (h). $f(P)$ ist die Ladezeit einer Batterie mit [[o.E]] kWh bei der Ladeleistung $P$. Welche Gleichung hat $f$?',
     'Formel nach der Ladezeit umformen.', '$f(P) = \\frac{[[o.E]]}{P}$')
T.mc('b2', 'FA 1.7', 'Private Ladestationen haben eine Ladeleistung im Intervall $\\lbrack [[o.P1]]; [[o.P2]] \\rbrack$ (in kW). Welches Intervall der Ladezeit entspricht dem?',
     '$f$ ist fallend – die kleinste Leistung liefert die längste Ladezeit.', '$f([[o.P2]]) \\approx [[o.z1]]$ h, $f([[o.P1]]) \\approx [[o.z2]]$ h')
T.mc('c1', 'FA 2.2', 'Der Energiebedarf $E(v)$ (in kWh) für eine Teststrecke hängt linear von der konstanten Geschwindigkeit $v$ (in km/h) ab: bei [[o.v1]] km/h [[o.E1T]] kWh, bei [[o.v2]] km/h '
     '[[o.E2T]] kWh. Welche Gleichung hat $E$?', 'Steigung aus den beiden Wertepaaren.', '$k = \\frac{[[o.E2]] - [[o.E1]]}{[[o.dv]]} = [[o.k]]$ ⇒ [[o.c1A]]')
T.mc('c2', 'FA 2.2', 'Die voll geladene Batterie (41 kWh) enthält nach der Teststrecke noch [[o.restT]] kWh. Mit welcher konstanten Geschwindigkeit wurde gefahren?',
     'Verbrauchte Energie bestimmen, dann $E(v) = \\ldots$ nach $v$ lösen.', '$E(v) = 41 - [[o.rest]] = [[o.used]] \\Rightarrow v \\approx [[o.vv]]$ km/h')
BS = [(5032, 9073, 14618, 18459), (4800, 8600, 13900, 17500), (5500, 9900, 15800, 20100), (3900, 7200, 11800, 15200)]
V = []
for (B0, B1, B2, B3), (E, P1, P2), (v1, E1, v2, E2), used in grid(BS, [(22, 2.3, 3.7), (40, 3.7, 11), (64, 7.4, 22), (50, 2.3, 7.4), (30, 3.7, 7.4)],
                                                                 [(70, 12.9, 110, 20.9), (60, 10.5, 100, 18.5), (80, 14.2, 120, 23.0), (50, 9.0, 130, 25.0)], [10.78, 12.5, 15.2, 18.6]):
    a = (B2 - B1) / (B1 - B0)
    b = B1 - a * B0
    B3m = a * B2 + b
    k = (E2 - E1) / (v2 - v1)
    d = E1 - k * v1
    vv = (used - d) / k
    if not 50 <= vv <= 130:
        continue
    rest = round(41 - used, 2)
    V.append(dict(B0T=th(B0), B1T=th(B1), B2T=th(B2), B3T=th(B3), av=dm(round(a, 4)), bv=dm(round(b, 1)), B3m=dm(round(B3m)),
                  a1A=f'$a \\approx {dm(round(a, 4))}$, $b \\approx {dm(round(b, 1))}$', a1B=f'$a \\approx {dm(round(B1 / B0, 4))}$, $b = 0$',
                  a1C=f'$a = 1$, $b = {B1 - B0}$', a1D=f'$a \\approx {dm(round(B2 / B1, 4))}$, $b \\approx {dm(round(B1 - B2 / B1 * B0, 1))}$',
                  a2A=f'rund {th(round(B3m - B3))} Autos', a2B=f'rund {th(round(B3m))} Autos', a2C=f'rund {th(round(B3 - B2))} Autos', a2D=f'rund {th(round(a * B3 + b - B3))} Autos',
                  E=E, P1=dm(P1), P2=dm(P2), z1=dm(round(E / P2, 2)), z2=dm(round(E / P1, 2)),
                  b1A=f'$f(P) = \\frac{{{E}}}{{P}}$', b1B=f'$f(P) = {E} \\cdot P$', b1C=f'$f(P) = \\frac{{P}}{{{E}}}$', b1D=f'$f(P) = {E} - P$',
                  b2A=f'$[{dm(round(E / P2, 2))}; {dm(round(E / P1, 2))}]$ (in h)', b2B=f'$[{dm(round(E * P1, 2))}; {dm(round(E * P2, 2))}]$ (in h)',
                  b2C=f'$[{dm(round(P1 / E, 3))}; {dm(round(P2 / E, 3))}]$ (in h)', b2D=f'$[{dm(round(E / P2 / 2, 2))}; {dm(round(E / P1 / 2, 2))}]$ (in h)',
                  v1=v1, v2=v2, dv=v2 - v1, E1=dm(E1), E2=dm(E2), E1T=de(E1), E2T=de(E2), k=dm(round(k, 4)),
                  c1A=f'$E(v) = {dm(round(k, 4))} \\cdot v {"+" if d >= 0 else "-"} {dm(round(abs(d), 3))}$',
                  c1B=f'$E(v) = {dm(round(k, 4))} \\cdot v + {dm(E1)}$', c1C=f'$E(v) = {dm(round(E1 / v1, 4))} \\cdot v$',
                  c1D=f'$E(v) = {dm(round(1 / k, 4))} \\cdot v {"+" if d >= 0 else "-"} {dm(round(abs(d), 3))}$',
                  rest=dm(rest), restT=de(rest), used=dm(used), vv=dm(round(vv, 1)),
                  c2A=f'rund {de(round(vv, 1))} km/h', c2B=f'rund {de(round((rest - d) / k, 1))} km/h', c2C=f'rund {de(round(used / k, 1))} km/h',
                  c2D=f'rund {de(round(used / E1 * v1, 1))} km/h'))
T.write(V)

# ---------------------------------------------------------------- PT3 28 Müsliriegel (b, c)
T = Alt('ahs-2020-PT3-2-28', 'muesliriegel', 'Müsliriegel', ['typ 2', 'erwartungswert', 'gegenereignis', 'binomialverteilung', 'standardabweichung'], grade=11, diff=3, mins=18)
T.context = ('Ein Hersteller produziert [[o.NT]] Müsliriegel. Auf den Verpackungen werden Sofortgewinne angekündigt: [[o.n1T]] zu je € [[o.w1]], [[o.n2T]] zu je € [[o.w2]] '
             'und [[o.n3T]] zu je € [[o.w3]]. Die Riegel werden zufällig an Geschäfte verteilt.')
T.mc('b1', 'WS 3.1', '$X$ ist die Höhe des Sofortgewinns pro gekauftem Riegel. Wie groß ist $E(X)$?', 'Summe aller Gewinne : Anzahl der Riegel.',
     '$E(X) = \\frac{[[o.n1]] \\cdot [[o.w1]] + [[o.n2]] \\cdot [[o.w2]] + [[o.n3]] \\cdot [[o.w3]]}{[[o.N]]} = [[o.EX]]$')
T.mc('b2', 'WS 2.3', 'Ein Kunde kauft [[o.k]] Müsliriegel. Wie groß ist (näherungsweise) die Wahrscheinlichkeit, mindestens einen Sofortgewinn zu erzielen?',
     'Gegenereignis: kein Gewinn bei allen [[o.k]] Riegeln.', 'Anteil ohne Gewinn: $[[o.q]]$; $1 - [[o.q]]^{[[o.k]]} \\approx [[o.Pv]]$')
T.mc('c1', 'WS 3.2', 'Erfahrungsgemäß haben [[o.pp]] % der Riegel die Mindestmasse. $Y$ ist die Anzahl der Riegel mit Mindestmasse in einer Stichprobe von [[o.nT]] Riegeln (binomialverteilt). '
     'Wie groß ist $\\sigma(Y)$?', '$\\sigma = \\sqrt{n \\cdot p \\cdot (1-p)}$.', '$\\sigma(Y) = \\sqrt{[[o.n]] \\cdot [[o.p]] \\cdot [[o.qq]]} \\approx [[o.sv]]$')
T.mc('c2', 'WS 3.2', 'Es gilt $P(Y \\geq [[o.y]]) \\approx [[o.Py]]$. Was bedeutet das?', 'Ereignis und Wahrscheinlichkeit in Worten beschreiben.', '[[o.c2A]]')
V = []
for (N, n1, w1, n2, w2, n3, w3), k, (n, pp) in grid([(100000, 9000, 2, 900, 5, 100, 65), (50000, 4000, 1, 500, 10, 50, 50), (200000, 15000, 2, 2000, 5, 200, 100),
                                                     (80000, 6000, 3, 800, 10, 80, 40)], [3, 4, 5, 6], [(1000, 95), (500, 90), (800, 96), (1200, 92)]):
    EX = (n1 * w1 + n2 * w2 + n3 * w3) / N
    q = 1 - (n1 + n2 + n3) / N
    Pv = 1 - q ** k
    p = pp / 100
    s = math.sqrt(n * p * (1 - p))
    mu = n * p
    # Schranke y mit P(Y >= y) ≈ 0,99
    cdf, y = 0.0, 0
    probs = [math.comb(n, i) * p ** i * (1 - p) ** (n - i) if i > n * p - 8 * s else 0.0 for i in range(n + 1)]
    tail = 0.0
    for i in range(n, -1, -1):
        tail += probs[i]
        if tail >= 0.99:
            y = i
            break
    V.append(dict(N=N, NT=th(N), n1=n1, n1T=th(n1), w1=w1, n2=n2, n2T=th(n2), w2=w2, n3=n3, n3T=th(n3), w3=w3, EX=dm(round(EX, 4)), k=k, q=dm(round(q, 4)), Pv=dm(round(Pv, 4)),
                  b1A=f'€ {de(round(EX, 4))}', b1B=f'€ {de(round((w1 + w2 + w3) / 3, 2))}', b1C=f'€ {de(round((n1 * w1 + n2 * w2 + n3 * w3) / (n1 + n2 + n3), 4))}',
                  b1D=f'€ {de(round(EX * 10, 4))}',
                  b2A=f'rund {de(round(Pv * 100, 2))} %', b2B=f'rund {de(round((1 - q) * k * 100, 2))} %', b2C=f'rund {de(round((1 - q) ** k * 100, 4))} %',
                  b2D=f'rund {de(round(q ** k * 100, 2))} %',
                  pp=pp, nT=th(n), n=n, p=dm(p), qq=dm(round(1 - p, 2)), sv=dm(round(s, 3)),
                  c1A=f'rund {de(round(s, 3))}', c1B=f'rund {de(round(s * s, 3))}', c1C=f'rund {de(round(math.sqrt(n * p), 3))}', c1D=f'rund {de(round(math.sqrt(p * (1 - p)), 3))}',
                  y=y, Py='0{,}99',
                  c2A=f'Mit einer Wahrscheinlichkeit von rund 99 % haben mindestens {y} der {n} Riegel der Stichprobe die Mindestmasse.',
                  c2B=f'Mit einer Wahrscheinlichkeit von rund 99 % haben höchstens {y} der {n} Riegel der Stichprobe die Mindestmasse.',
                  c2C=f'Rund 99 % der Riegel wiegen mindestens {y} g.',
                  c2D=f'Mit einer Wahrscheinlichkeit von rund 99 % haben mindestens {y} der {n} Riegel die Mindestmasse nicht.'))
T.write(V)
