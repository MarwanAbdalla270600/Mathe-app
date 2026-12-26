"""Mathago Differentialgleichungen (BHS Teil B, Cluster HTL): B_398, B_052, B_262, B_426, B_394, B_077, B_081, B_369, B_372."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Differentialgleichungen', fmt='BHS_TEIL_B', grade=13, seed=12201)
R = G.R
TAGS = ['differentialgleichung']
C_MOD = ['B-HTL 4.6']
C_LOES = ['B-HTL 4.7']
ln = math.log


def ex(k, var='t', d=4):
    """e^{k·t} in LaTeX."""
    return f'e^{{{"-" if k < 0 else ""}{dm(round(abs(k), d))} \\cdot {var}}}'


def u(x, unit, d=2):
    return f'$\\approx {r(x, d)}$ {unit}'


# ---------------------------------------------------------------- B_398 CO2-Gehalt der Luft
V = []
for vol, ppm, fr, q in G.grid([800, 600, 500, 1000, 750], [1100, 1200, 1500, 900], [400, 420, 450], [2.5, 2, 3, 1.5], n=200):
    c = round(q * fr / 1e6, 6)
    kk = q / vol
    lab = lambda a, b: f'$\\frac{{dV}}{{dt}} = {dm(a)} - {dm(round(b, 6))} \\cdot V$'
    addmc(V, [lab(c, kk), lab(round(q * ppm / 1e6, 6), kk), lab(c, q), lab(round(fr / 1e6, 6), 1 / vol)], vol=vol, ppm=ppm, fr=fr, q=dm(q), V0=dm(vol * ppm / 1e6))
G.mc('co2-raumluft-differentialgleichung', 'B_398', 'CO₂-Gehalt der Luft', 2, 3, TAGS + ['mischungsproblem'], V, 3, 'CO₂-Gehalt der Luft', C_MOD,
     '''Die Luft in einem geschlossenen Raum mit einem Luftvolumen von $[[o.vol]]$ m³ hat einen CO₂-Gehalt von $[[o.ppm]]$ ppm, das entspricht einem CO₂-Volumen von $[[o.V0]]$ m³. Eine Lüftungsanlage wird zum Zeitpunkt $t = 0$ eingeschaltet: Es strömt gleichmäßig Frischluft mit einem CO₂-Gehalt von $[[o.fr]]$ ppm mit einer Durchflussrate von $[[o.q]]$ m³/s in den Raum; gleichzeitig wird die durchmischte Luft mit derselben Durchflussrate abgesaugt.

$V(t)$ ist das CO₂-Volumen in m³ zum Zeitpunkt $t$ in s. Kreuzen Sie die Differenzialgleichung an, die $V$ beschreibt.''',
     'Zufluss an CO₂ pro Sekunde: Durchflussrate mal CO₂-Anteil der Frischluft ($1$ ppm $= 10^{-6}$). Abfluss: Durchflussrate mal momentaner Anteil $\\frac{V}{[[o.vol]]}$.',
     'Zufluss $[[o.q]] \\cdot [[o.fr]] \\cdot 10^{-6}$, Abfluss $[[o.q]] \\cdot \\frac{V}{[[o.vol]]}$: [[o.A]]', calc=False)

# ---------------------------------------------------------------- B_052 Luftdruck
V = []
for h1, p1, h2, p2 in G.grid([500, 300, 200, 700], [962, 980, 990, 940], [2167, 1800, 2500, 3000, 1500], [790, 820, 760, 700, 850], n=200):
    if p2 >= p1:
        continue
    k = ln(p1 / p2) / (h2 - h1)
    C = p1 * math.exp(k * h1)
    lab = lambda c, kk: f'$p(h) = {r(c, 1)} \\cdot {ex(-kk, "h", 7)}$'
    k2 = ln(p1 / p2) / h2
    addmc(V, [lab(C, k), lab(p1, k), lab(C, k2), lab(p1 * math.exp(k2 * h1), k2)], h1=h1, p1=p1, h2=num(h2), p2=p2)
G.mc('luftdruck-spezielle-loesung-zwei-messungen', 'B_052', 'Luftdruck', 2, 3, TAGS + ['exponentialfunktion', 'spezielle-loesung'], V, 4, 'Luftdruck', C_LOES,
     '''Die Beziehung zwischen Luftdruck $p$ (in hPa) und Höhe $h$ (in m) wird durch $\\frac{dp}{dh} = -k \\cdot p$ mit $k > 0$ beschrieben; die allgemeine Lösung lautet $p(h) = C \\cdot e^{-k \\cdot h}$.

Am selben Tag wird in $[[o.h1]]$ m Seehöhe ein Druck von $[[o.p1]]$ hPa und in $[[o.h2]]$ m Seehöhe ein Druck von $[[o.p2]]$ hPa gemessen.

Kreuzen Sie die spezielle Lösung an (Werte gerundet).''',
     'Beide Messwerte einsetzen und das Gleichungssystem nach $k$ und $C$ lösen; Division der beiden Gleichungen eliminiert $C$.',
     '$k = \\frac{\\ln([[o.p1]] / [[o.p2]])}{[[o.h2]] - [[o.h1]]}$, $C = [[o.p1]] \\cdot e^{k \\cdot [[o.h1]]}$: [[o.A]]')

# ---------------------------------------------------------------- B_262 Solarzelle (Kondensatorentladung)
V = []
for u0, t1, f in G.grid([10, 12, 9, 15, 8], [20, 15, 25, 30, 10], [0.5, 0.4, 0.6, 0.25], n=100):
    u1 = u0 * f
    lam = ln(u0 / u1) / t1
    g1 = [f'$\\lambda \\approx {r(lam, 4)}$', f'$\\lambda \\approx {r((u0 - u1) / u0 / t1, 4)}$', f'$\\lambda \\approx {r(ln(u0 / u1) * t1, 3)}$']
    g2 = ['$\\frac{du_C}{dt} = -k \\cdot u_C(t)$', '$\\frac{du_C}{dt} = -k$', '$\\frac{du_C}{dt} = -k \\cdot t$']
    addgap(V, g1, g2, u0=u0, t1=t1, u1=dm(u1))
G.gap('kondensator-entladung-parameter-dgl', 'B_262', 'Solarzelle', 1, 3, TAGS + ['exponentialfunktion', 'entladung'], V, 4, 'Solarzelle', C_MOD + C_LOES,
      f'''Die Entladung eines Kondensators wird durch $u_C(t) = u_0 \\cdot e^{{-\\lambda \\cdot t}}$ beschrieben ($t$ in ms, $u_C(t)$ in V, $\\lambda > 0$). Für $t = 0$ ms beträgt die Spannung $[[o.u0]]$ V, für $t = [[o.t1]]$ ms beträgt sie $[[o.u1]]$ V. Der Entladevorgang kann auch durch eine Differenzialgleichung 1. Ordnung beschrieben werden ($k > 0$).

{GAPTXT}

Der Parameter ist **(1)**; die zugehörige Differenzialgleichung lautet **(2)**.''',
      '$[[o.u1]] = [[o.u0]] \\cdot e^{-\\lambda \\cdot [[o.t1]]}$ nach $\\lambda$ lösen. Die Änderungsrate ist proportional zur vorhandenen Spannung.',
      '(1) $\\lambda = \\frac{\\ln([[o.u0]] / [[o.u1]])}{[[o.t1]]}$ [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_426 Differenzialgleichungen in der Technik
V = []
for b, vinf, c in G.grid([2, 3, 1.5, 0.5, 4], [5, 6, 8, 4, 10], [4, 3, 2, 5], n=100):
    if c >= vinf:
        continue
    a = b * vinf
    g1 = [f'$a = {dm(a)}$', f'$a = {dm(vinf)}$', f'$a = {dm(-a)}$']
    g2 = [f'$v(0) = {dm(vinf - c)}$ m/s', f'$v(0) = {dm(vinf)}$ m/s', f'$v(0) = {dm(vinf + c)}$ m/s']
    addgap(V, g1, g2, b=dm(b), vinf=dm(vinf), c=dm(c))
G.gap('technik-dgl-konstante-anfangsbedingung', 'B_426', 'Differenzialgleichungen in der Technik', 2, 3, TAGS + ['inhomogen', 'anfangsbedingung'], V, 8,
      'Differenzialgleichungen in der Technik', C_LOES,
      f'''Die Geschwindigkeit eines Körpers in einer Flüssigkeit wird durch die Differenzialgleichung $\\frac{{dv}}{{dt}} = a - [[o.b]] \\cdot v$ beschrieben ($t$ in s, $v(t)$ in m/s). Für eine bestimmte Anfangsbedingung lautet die Lösung
$$v(t) = [[o.vinf]] - [[o.c]] \\cdot e^{{-[[o.b]] \\cdot t}}$$

{GAPTXT}

Für die Konstante gilt **(1)**; die zugehörige Anfangsbedingung lautet **(2)**.''',
      'Lösung in die Differenzialgleichung einsetzen oder: Für $t \\to \\infty$ ist $\\frac{dv}{dt} = 0$, also $a = [[o.b]] \\cdot v_\\infty$.',
      '(1) $a = [[o.b]] \\cdot [[o.vinf]]$, also [[o.g1a]]; (2) $v(0) = [[o.vinf]] - [[o.c]]$: [[o.g2a]]')

V = []
for c, k in G.grid([8, 6, 10, 12, 9, 15], [2, 3, 4, 1.5, 5], n=30):
    s = c / k
    addmc(V, [f'… asymptotisch der waagrechten Geraden mit Ordinatenabschnitt ${r(s, 2)}$.', f'… asymptotisch der waagrechten Geraden mit Ordinatenabschnitt ${dm(c)}$.',
              '… asymptotisch der $t$-Achse.', f'… asymptotisch der waagrechten Geraden mit Ordinatenabschnitt $-{dm(k)}$.'], c=dm(c), k=dm(k))
G.mc('reaktion-dgl-asymptote-loesung', 'B_426', 'Differenzialgleichungen in der Technik', 1, 2, TAGS + ['inhomogen', 'asymptote'], V, 8,
     'Differenzialgleichungen in der Technik', C_MOD,
     '''Bei einer chemischen Reaktion wird die vorhandene Masse eines Stoffes durch $\\frac{dm}{dt} = [[o.c]] - [[o.k]] \\cdot m$ beschrieben ($t$ in s, $m(t)$ in mg). Eine Lösung wurde unter Verwendung einer Anfangsbedingung ermittelt.

Kreuzen Sie die richtige Ergänzung an. Für $t \\to \\infty$ nähert sich der Graph der Lösung dieser Differenzialgleichung …''',
     'Im Gleichgewicht ist $\\frac{dm}{dt} = 0$.',
     '$[[o.c]] - [[o.k]] \\cdot m = 0$: Der Graph nähert sich [[o.A]]', calc=False)
merge('BHS_TEIL_B', ['technik-dgl-konstante-anfangsbedingung', 'reaktion-dgl-asymptote-loesung'])

# ---------------------------------------------------------------- B_394 Abkühlung (Vorzeichen von k, spezielle Lösung)
V = []
for Tu, T0, k in G.grid([20, 18, 22, 15, 25], [90, 80, 70, 100, 60], [0.05, 0.08, 0.1, 0.12, 0.04], n=100):
    lab = lambda a, b, kk: f'$T(t) = {a} + {b} \\cdot {ex(kk, "t", 3)}$'
    addmc(V, [lab(Tu, T0 - Tu, -k), lab(Tu, T0 - Tu, k), lab(T0, Tu - T0, -k), lab(Tu, T0, -k)], Tu=Tu, T0=T0, k=dm(k))
G.mc('abkuehlung-spezielle-loesung', 'B_394', 'Kalt – warm', 2, 3, TAGS + ['abkuehlung', 'trennen-der-variablen'], V, 9, 'Kalt – warm', C_LOES,
     '''Der Temperaturverlauf eines abkühlenden Körpers wird durch $\\frac{dT}{dt} = k \\cdot (T - T_U)$ mit $T > T_U$ beschrieben ($t$ in min, $T$ in °C). Die Umgebungstemperatur beträgt $T_U = [[o.Tu]]$ °C, zu Beginn hat der Körper $T(0) = [[o.T0]]$ °C, und es gilt $|k| = [[o.k]]$ min⁻¹.

Kreuzen Sie die zutreffende spezielle Lösung an.''',
     'Weil der Körper abkühlt, ist $\\frac{dT}{dt} < 0$ bei $T - T_U > 0$, also $k < 0$. Trennen der Variablen liefert $T(t) = T_U + C \\cdot e^{k t}$.',
     '$k = -[[o.k]]$, $C = T(0) - T_U$: [[o.A]]')

# ---------------------------------------------------------------- B_077 Newton'sches Abkühlungsgesetz b) und d)
V = []
for A, q, c in G.grid([43, 40, 50, 36, 45], [0.4317, 0.5, 0.45, 0.38, 0.55], [0.1163, 0.125, 0.1, 0.15, 0.2], n=150):
    t0 = ln(c) / ln(q)
    g1 = [u(t0, 'min'), u(ln(q) / ln(c), 'min'), u(c / (1 - q), 'min')]
    g2 = [f'$\\approx {r(A * (1 - c), 1)}$ °C', f'${dm(A)}$ °C', f'$\\approx {r(-A * c, 1)}$ °C']
    addgap(V, g1, g2, A=dm(A), q=dm(q), c=dm(c))
G.gap('thermometer-nullgrad-raumtemperatur', 'B_077', 'Newton’sches Abkühlungsgesetz', 2, 3, TAGS + ['abkuehlung', 'exponentialgleichung'], V, 10,
      'Newton’sches Abkühlungsgesetz', C_LOES,
      f'''Für eine spezielle Lösung des Newton'schen Abkühlungsgesetzes $\\frac{{dT}}{{dt}} = k \\cdot (T_U - T)$ gilt
$$T(t) = [[o.A]] \\cdot ([[o.q]]^t - [[o.c]])$$
($t$ in min, $T(t)$ in °C). Das Thermometer wird zur Zeit $t = 0$ aus einem Raum ins Freie gebracht.

{GAPTXT}

Das Thermometer zeigt nach **(1)** genau $0$ °C an; im Raum herrscht eine Temperatur von **(2)**.''',
      '$T(t) = 0 \\Leftrightarrow [[o.q]]^t = [[o.c]]$. Raumtemperatur $= T(0)$.',
      '(1) $t = \\frac{\\ln([[o.c]])}{\\ln([[o.q]])}$ [[o.g1a]]; (2) $T(0) = [[o.A]] \\cdot (1 - [[o.c]])$: [[o.g2a]]')

V = []
for T0, T1, t1 in G.grid([50, 60, 45, 80, 70], [36, 40, 30, 55, 48], [30, 20, 25, 40], n=100):
    if T1 >= T0:
        continue
    k = ln(T0 / T1) / t1
    addmc(V, [f'$k \\approx {r(k, 4)}$ min⁻¹', f'$k \\approx {r((T0 - T1) / T0 / t1, 4)}$ min⁻¹', f'$k \\approx {r(ln(T1 / T0) / t1, 4)}$ min⁻¹', f'$k \\approx {r(ln(T0 / T1) * t1, 2)}$ min⁻¹'],
          T0=T0, T1=T1, t1=t1)
G.mc('wassertopf-proportionalitaetsfaktor', 'B_077', 'Newton’sches Abkühlungsgesetz', 2, 3, TAGS + ['abkuehlung', 'trennen-der-variablen'], V, 10,
     'Newton’sches Abkühlungsgesetz', C_LOES,
     '''Ein Topf mit warmem Wasser wird ins Freie bei einer Temperatur von $0$ °C gestellt. Es gilt $\\frac{dT}{dt} = k \\cdot (T_U - T)$ mit $k > 0$. Zu Beginn hat das Wasser eine Temperatur von $[[o.T0]]$ °C, nach $[[o.t1]]$ Minuten beträgt sie $[[o.T1]]$ °C.

Kreuzen Sie den Proportionalitätsfaktor $k$ an.''',
     'Mit $T_U = 0$ liefert Trennen der Variablen $T(t) = T(0) \\cdot e^{-k t}$.',
     '$[[o.T1]] = [[o.T0]] \\cdot e^{-k \\cdot [[o.t1]]}$ liefert [[o.A]].')
merge('BHS_TEIL_B', ['thermometer-nullgrad-raumtemperatur', 'wassertopf-proportionalitaetsfaktor'])

# ---------------------------------------------------------------- B_081 Magneten
V = []
for Tc, Tu, t1, T1 in G.grid([450, 420, 480, 500], [20, 25, 18, 22], [10, 15, 20, 8], [200, 150, 250, 180], n=200):
    C = Tc - Tu
    k = ln(C / (T1 - Tu)) / t1
    g1 = [f'$C = {C}$', f'$C = {Tc}$', f'$C = {Tc + Tu}$']
    g2 = [f'$k \\approx {r(k, 4)}$ min⁻¹', f'$k \\approx {r(ln(Tc / T1) / t1, 4)}$ min⁻¹', f'$k \\approx {r((Tc - T1) / Tc / t1, 4)}$ min⁻¹']
    addgap(V, g1, g2, Tc=Tc, Tu=Tu, t1=t1, T1=T1)
G.gap('magnet-abkuehlung-konstanten', 'B_081', 'Magneten', 2, 3, TAGS + ['abkuehlung', 'trennen-der-variablen'], V, 11, 'Magneten', C_LOES,
      f'''Ein Magnet aus Ferrit wird auf seinen Curie-Punkt von $[[o.Tc]]$ °C erhitzt und kühlt anschließend nach $\\frac{{dT}}{{dt}} = k \\cdot (T_U - T)$ mit $k > 0$ ab ($t$ in min, $T(t)$ in °C). Die allgemeine Lösung lautet $T(t) = T_U + C \\cdot e^{{-k \\cdot t}}$, die Umgebungstemperatur beträgt $T_U = [[o.Tu]]$ °C. Nach $[[o.t1]]$ Minuten hat der Magnet noch $[[o.T1]]$ °C.

{GAPTXT}

Für die Integrationskonstante gilt **(1)**; der Proportionalitätsfaktor beträgt **(2)**.''',
      '$T(0) = T_U + C$. Danach $T([[o.t1]]) = [[o.T1]]$ nach $k$ lösen.',
      '(1) $C = [[o.Tc]] - [[o.Tu]]$: [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_369 Wirkstoffkonzentration
V = []
for k, S, t in G.grid([0.06, 0.05, 0.08, 0.04, 0.1], [38, 40, 30, 45, 25], [20, 30, 15, 45, 60], n=150):
    y = S * (1 - math.exp(-k * t))
    addmc(V, [u(y, 'mg/L'), u(S * math.exp(-k * t), 'mg/L'), u(S * k * t, 'mg/L'), u(S * (1 - math.exp(-t / k)) if t / k < 50 else S, 'mg/L')], k=dm(k), S=S, t=t)
G.mc('infusion-beschraenktes-wachstum', 'B_369', 'Wirkstoffkonzentration', 2, 3, TAGS + ['beschraenktes-wachstum', 'trennen-der-variablen'], V, 12,
     'Wirkstoffkonzentration', C_LOES + C_MOD,
     '''Über eine Infusion wird einem Patienten laufend ein Wirkstoff verabreicht, gleichzeitig wird ein Teil wieder ausgeschieden. Die Konzentration $y(t)$ in mg/L ($t$ in min) erfüllt
$$\\frac{dy}{dt} = -[[o.k]] \\cdot (y - [[o.S]])$$
Zu Beginn der Infusion befindet sich kein Wirkstoff im Blut.

Kreuzen Sie die Konzentration nach $[[o.t]]$ Minuten an.''',
     'Trennen der Variablen liefert $y(t) = [[o.S]] + C \\cdot e^{-[[o.k]] t}$; mit $y(0) = 0$ folgt $C = -[[o.S]]$.',
     '$y(t) = [[o.S]] \\cdot (1 - e^{-[[o.k]] \\cdot t})$, $y([[o.t]])$ [[o.A]].')

# ---------------------------------------------------------------- B_372 Blut d)
V = []
for k, D in G.grid([0.2, 0.25, 0.4, 0.5, 0.15, 0.3], [3, 4, 5, 6, 2.4], n=30):
    addmc(V, [f'$c(t) = {r(D / k, 2)} - {r(D / k, 2)} \\cdot {ex(-k, "t", 3)}$', f'$c(t) = {dm(D)} - {dm(D)} \\cdot {ex(-k, "t", 3)}$',
              f'$c(t) = {r(D / k, 2)} \\cdot {ex(-k, "t", 3)}$', f'$c(t) = {r(D * k, 2)} - {r(D * k, 2)} \\cdot {ex(-k, "t", 3)}$'], k=dm(k), Dd=dm(D))
G.mc('blut-wirkstoff-dgl-loesung', 'B_372', 'Blut', 2, 3, TAGS + ['inhomogen', 'trennen-der-variablen'], V, 11, 'Blut', C_LOES,
     '''Die Änderung der Wirkstoffkonzentration $c$ im Blut eines Patienten wird durch
$$\\frac{dc}{dt} = -[[o.k]] \\cdot c + [[o.Dd]]$$
beschrieben ($t$ … Zeit ab Beginn der Verabreichung). Zu Beginn ist kein Wirkstoff im Blut: $c(0) = 0$.

Kreuzen Sie die Lösung der Differenzialgleichung an.''',
     'Trennen der Variablen liefert $c(t) = \\frac{D}{k} - C_1 \\cdot e^{-k t}$; $c(0) = 0$ bestimmt $C_1$.',
     '$C_1 = \\frac{[[o.Dd]]}{[[o.k]]}$: [[o.A]]')
