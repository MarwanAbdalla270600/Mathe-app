"""Altmatura BHS – Teil B HTL: Kalt – warm (2016-PT3), Dreieckspannung (2017-PT1), Wasseräquivalent einer Schneedecke (2019-PT3).
Graphen werden durch Formeln bzw. Beschreibungen ersetzt."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, solve, r0, r1, r2, r3, r4

seed(32132)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- HTL 8 Kalt – warm (2016-PT3)
T = Alt('bhs-2016-PT3-B-HTL-kalt warm', 'kalt-warm-saettigung-tangente-differentialgleichung', 'Kalt – warm: Erwärmung, Abkühlung und Differentialgleichung',
        ['teil b', 'saettigungsfunktion', 'mittelwert-integral', 'tangente', 'differentialgleichung'], grade=13, diff=3, mins=25)
T.context = 'Erwärmungs- und Abkühlungsvorgänge werden mit Exponentialfunktionen und Differentialgleichungen beschrieben ($t$ in min, Temperaturen in °C).'
T.mc('a1', ['B-HTL 4.1', 'B-HTL 4.5'], 'Ein Erwärmungsvorgang wird durch $T(t) = a \\cdot (1 - e^{-\\frac{t}{[[o.tau]]}}) + [[o.T0]]$ mit $t \\geq 0$ beschrieben. Langfristig nähert sich die Temperatur dem Wert [[o.Tm]] °C. Wie groß ist $a$, und was bedeutet $\\frac{1}{b} \\cdot \\int_0^b T(t)\\,\\mathrm{d}t = [[o.mw]]$ °C?',
     'Für $t \\to \\infty$ gilt $T(t) \\to a + T_0$. Das Integral geteilt durch die Intervalllänge ist ein Mittelwert.', '[[o.a1A]]')
T.mc('b1', 'B-HTL 4.4', 'Abkühlendes Wasser: $T(t) = [[o.TU]] + [[o.A]] \\cdot e^{-\\frac{t}{[[o.ta2]]}}$. Wie lautet die Tangente an den Graphen von $T$ bei $t = 0$, und in welchem Zeitintervall weicht sie um höchstens 2 °C von $T$ ab?',
     'Tangente: $y = T\'(0) \\cdot t + T(0)$. Die Abweichung $T(t) - y(t)$ wächst mit $t$; lösen Sie $T(t) - y(t) = 2$ mit Technologie.', '[[o.b1A]]')
T.mc('c1', 'B-HTL 4.7', 'Ein abkühlender Körper erfüllt $\\frac{\\mathrm{d}T}{\\mathrm{d}t} = k \\cdot (T - T_U)$ mit $T > T_U$ ($T_U$ … konstante Umgebungstemperatur); die Temperatur nähert sich $T_U$. Welches Vorzeichen hat $k$, und wie lautet die Lösung mit $T(0) = T_0$?',
     'Beim Abkühlen nimmt $T$ ab, also $\\frac{\\mathrm{d}T}{\\mathrm{d}t} < 0$, während $T - T_U > 0$ ist. Trennen der Variablen: $\\int \\frac{\\mathrm{d}T}{T - T_U} = \\int k\\,\\mathrm{d}t$.', '[[o.c1A]]')
V = []
for (tau, T0, Tm, b), (TU, A, ta2), form in grid([(8, 20, 100, 30), (10, 18, 90, 40), (6, 15, 80, 20), (12, 22, 95, 50), (5, 20, 70, 25)], [(8, 42, 84), (20, 60, 50), (18, 70, 40), (10, 50, 60), (5, 55, 72)], [0, 1, 2]):
    a = Tm - T0
    mw = round(a + T0 - a * tau / b * (1 - math.exp(-b / tau)), 1)
    m = -A / ta2
    dev = lambda t: TU + A * math.exp(-t / ta2) - (TU + A + m * t)
    t2 = solve(lambda t: dev(t) - 2, 0.001, 5 * ta2)
    tan = f'$y = {dm(round(TU + A, 2))} - {dm(round(-m, 4))} \\cdot t$'
    o = dict(tau=tau, T0=T0, Tm=Tm, mw=dm(mw), TU=TU, A=A, ta2=ta2)
    o.update(four('a1', f'$a = {a}$; die mittlere Temperatur in den ersten $b$ Minuten beträgt {de(mw)} °C.', [f'$a = {Tm}$; die mittlere Temperatur in den ersten $b$ Minuten beträgt {de(mw)} °C.',
                                                                                                         f'$a = {a}$; nach $b$ Minuten beträgt die Temperatur {de(mw)} °C.', f'$a = {a}$; die Temperatur steigt in den ersten $b$ Minuten durchschnittlich um {de(mw)} °C pro Minute.',
                                                                                                         f'$a = {T0}$; die mittlere Temperatur in den ersten $b$ Minuten beträgt {de(mw)} °C.']))
    o.update(four('b1', f'{tan}; für $0 \\leq t \\leq {r1(t2)}$ min', [f'{tan}; für $0 \\leq t \\leq {r1(t2 * 2)}$ min', f'$y = {dm(round(TU + A, 2))} - {dm(round(A / ta2 ** 2, 4))} \\cdot t$; für $0 \\leq t \\leq {r1(t2)}$ min',
                                                                    f'$y = {TU} - {dm(round(-m, 4))} \\cdot t$; für $0 \\leq t \\leq {r1(t2)}$ min', f'{tan}; für $0 \\leq t \\leq {r1(ta2)}$ min']))
    sol = ['$k < 0$; $T(t) = T_U + (T_0 - T_U) \\cdot e^{k \\cdot t}$', '$k > 0$; $T(t) = T_U + (T_0 - T_U) \\cdot e^{k \\cdot t}$', '$k < 0$; $T(t) = T_0 + (T_U - T_0) \\cdot e^{k \\cdot t}$',
           '$k < 0$; $T(t) = T_U \\cdot e^{k \\cdot t} + T_0$', '$k < 0$; $T(t) = (T_0 - T_U) \\cdot e^{k \\cdot t}$']
    o.update(four('c1', sol[0], sol[1:]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- HTL 7 Dreieckspannung (2017-PT1)
T = Alt('bhs-2017-PT1-B-HTL-dreieckspannung', 'dreieckspannung-effektivwert-fourier-gleichanteil', 'Dreieckspannung: abschnittsweise Funktion, Effektivwert und Fourier-Koeffizienten',
        ['teil b', 'abschnittsweise-funktion', 'effektivwert', 'fourier-reihe', 'gleichanteil'], grade=13, diff=4, mins=25)
T.context = 'Periodische Spannungsverläufe ($t$ in s, $u(t)$ in V) werden abschnittsweise beschrieben und mit Fourier-Reihen analysiert.'
T.mc('a1', 'B-HTL 3.3', 'Eine dreieckförmige Spannung mit Periode $2\\pi$ hat bei $t = 0$ den Wert [[o.U1]] V, steigt linear bis $t = \\pi$ auf [[o.U2]] V und fällt dann linear bis $t = 2\\pi$ wieder auf [[o.U1]] V. Wie lautet $u(t)$ auf den Teilintervallen von $0 \\leq t \\leq 2\\pi$?',
     'Geraden durch je zwei bekannte Punkte; die Steigung ist $\\pm\\frac{U_2 - U_1}{\\pi}$.', '[[o.a1A]]')
T.mc('a2', 'B-HTL 4.5', 'Wie groß ist der Effektivwert $U_{\\text{eff}} = \\sqrt{\\frac{1}{2\\pi} \\int_0^{2\\pi} u(t)^2\\,\\mathrm{d}t}$ dieser Spannung?',
     'Wegen der Symmetrie genügt das Intervall $\\lbrack 0; \\pi \\rbrack$; integrieren Sie $u(t)^2$ mit Technologie.', '$U_{\\text{eff}} \\approx [[o.ue]]$ V')
T.mc('b1', 'B-HTL 3.3', 'Die Spannung wird durch eine Fourier-Reihe beschrieben. Warum sind alle Koeffizienten der Sinusschwingungen null, und wie groß ist der Gleichanteil?',
     'Sinusfunktionen sind ungerade; der Gleichanteil ist der Mittelwert über eine Periode.', '[[o.b1A]]')
T.mc('c1', 'B-HTL 4.5', 'Eine rechteckförmige Spannung mit Periode $2\\pi$ hat im Intervall $\\lbrack 0; [[o.L]] \\rbrack$ den Wert $\\hat{u}$ und sonst den Wert 0. Ihr Gleichanteil beträgt [[o.G]] V. Wie groß ist $\\hat{u}$?',
     'Gleichanteil = $\\frac{1}{2\\pi} \\int_0^{2\\pi} u(t)\\,\\mathrm{d}t$ = Fläche eines Rechtecks : Periodenlänge.', '$\\hat{u} = [[o.uh]]$ V')
LS = {'\\pi': math.pi, '\\frac{\\pi}{2}': math.pi / 2, '\\frac{3\\pi}{2}': 3 * math.pi / 2, '\\frac{2\\pi}{3}': 2 * math.pi / 3}
V = []
for (U1, U2), (Ls, G) in grid([(0, 4), (1, 5), (-1, 5), (2, 6), (0, 6), (-2, 4), (1, 4)], [(k, g) for k in LS for g in (3, 2, 1.5)]):
    d = U2 - U1
    sl = lambda s: f'\\frac{{{s}}}{{\\pi}}' if s != 1 else '\\frac{1}{\\pi}'
    up = f'{dm(U1)} + {sl(d)} \\cdot t' if U1 else f'{sl(d)} \\cdot t'
    dn = f'{dm(2 * U2 - U1)} - {sl(d)} \\cdot t'
    ok = f'$u(t) = {up}$ für $0 \\leq t \\leq \\pi$; $u(t) = {dn}$ für $\\pi < t \\leq 2\\pi$'
    w1 = f'$u(t) = {up}$ für $0 \\leq t \\leq \\pi$; $u(t) = {dm(U2)} - {sl(d)} \\cdot t$ für $\\pi < t \\leq 2\\pi$'
    w2 = f'$u(t) = {dm(U1)} + {sl(2 * d)} \\cdot t$ für $0 \\leq t \\leq \\pi$; $u(t) = {dm(3 * U2 - 2 * U1) if False else dm(U1 + 4 * d)} - {sl(2 * d)} \\cdot t$ für $\\pi < t \\leq 2\\pi$'.replace(f'{dm(0)} + ', '')
    w3 = f'$u(t) = {dm(U1)} + {d} \\cdot t$ für $0 \\leq t \\leq \\pi$; $u(t) = {dm(U1 + 2 * d)} - {d} \\cdot t$ für $\\pi < t \\leq 2\\pi$'.replace(f'{dm(0)} + ', '')
    ue = math.sqrt((U1 * U1 + U1 * U2 + U2 * U2) / 3)
    dc = (U1 + U2) / 2
    L = LS[Ls]
    uh = G * 2 * math.pi / L
    o = dict(U1=dm(U1), U2=dm(U2), ue=r2(ue), L=Ls, G=de(G), uh=r2(uh))
    o.update(four('a1', ok, [w1, w2, w3]))
    o.update(four('a2', f'$U_{{\\text{{eff}}}} \\approx {r2(ue)}$ V', [f'$U_{{\\text{{eff}}}} \\approx {r2(dc)}$ V' if abs(dc - ue) > 0.005 else f'$U_{{\\text{{eff}}}} \\approx {r2(ue + 0.5)}$ V', f'$U_{{\\text{{eff}}}} \\approx {r2(max(abs(U1), abs(U2)) / math.sqrt(2))}$ V',
                                                                f'$U_{{\\text{{eff}}}} \\approx {r2((U1 * U1 + U1 * U2 + U2 * U2) / 3)}$ V', f'$U_{{\\text{{eff}}}} \\approx {r2(math.sqrt((U1 * U1 + U2 * U2) / 2))}$ V']))
    o.update(four('b1', f'Der Graph ist symmetrisch zur senkrechten Achse (gerade Funktion), Sinusanteile sind ungerade; Gleichanteil {de(dc)} V.',
                  [f'Der Graph ist punktsymmetrisch zum Ursprung, Sinusanteile sind gerade; Gleichanteil {de(dc)} V.', f'Der Graph ist symmetrisch zur senkrechten Achse (gerade Funktion), Sinusanteile sind ungerade; Gleichanteil {de(U2)} V.',
                   f'Die Spannung ist stetig, daher verschwinden alle Sinusanteile; Gleichanteil {de(dc)} V.', f'Der Graph ist symmetrisch zur senkrechten Achse (gerade Funktion), Sinusanteile sind ungerade; Gleichanteil {de(d)} V.']))
    o.update(four('c1', f'$\\hat{{u}} = {r2(uh)}$ V', [f'$\\hat{{u}} = {r2(G * L / (2 * math.pi))}$ V', f'$\\hat{{u}} = {r2(2 * G)}$ V' if abs(2 * G - uh) > 0.01 else f'$\\hat{{u}} = {r2(G)}$ V', f'$\\hat{{u}} = {r2(G * math.pi / L)}$ V', f'$\\hat{{u}} = {r2(G * 2 * math.pi)}$ V']))
    if all(o.get(k) for k in ('a1A', 'a2A', 'b1A', 'c1A')):
        V.append(o)
T.write(V)

# ---------------------------------------------------------------- HTL 10 Wasseräquivalent einer Schneedecke (2019-PT3)
T = Alt('bhs-2019-PT3-B-HTL-wasseräquivalent einer schneedecke', 'wasseraequivalent-einheiten-differentialgleichung-absorption', 'Wasseräquivalent einer Schneedecke: Einheiten und Absorption',
        ['teil b', 'einheiten', 'differentialgleichung', 'exponentielle-abnahme'], grade=13, diff=3, mins=15)
T.context = 'Das Wasseräquivalent $W$ einer Schneedecke gibt an, wie hoch das Wasser steht, wenn die Schneedecke schmilzt (ohne Abfluss, gleich große Flächen).'
T.mc('a1', 'A2 2.6', 'Es gilt $W = \\frac{m}{\\varrho_{\\text{Wasser}} \\cdot A}$ ($m$ in kg, $\\varrho_{\\text{Wasser}}$ in kg/m³, $A$ in m²). Welche Einheitenrechnung zeigt, dass $W$ in Metern angegeben wird, und wie groß ist $W$ für $m = [[o.m]]$ kg Schnee auf $A = [[o.A]]$ m² ($\\varrho_{\\text{Wasser}} = 1000$ kg/m³)?',
     'Dividieren durch einen Bruch heißt mit dem Kehrwert multiplizieren; kg kürzt sich.', '[[o.a1A]]')
T.mc('b1', ['B-HTL 4.6', 'B-HTL 4.7'], 'Die Intensität $E$ der von der Erde abgestrahlten Gammastrahlung wird durch eine Schneedecke abgeschwächt. Die Ableitung $\\frac{\\mathrm{d}E}{\\mathrm{d}W}$ ist direkt proportional zu $-E$ (Absorptionskoeffizient $k > 0$). Wie lauten die Differentialgleichung und ihre allgemeine Lösung?',
     'Direkt proportional: $\\frac{\\mathrm{d}E}{\\mathrm{d}W} = k \\cdot (-E)$; Trennen der Variablen.', '[[o.b1A]]')
T.mc('b2', 'B-HTL 4.6', 'Messungen zeigen, dass sich die Intensität bei einem Wasseräquivalent von [[o.h]] cm halbiert. Wie groß ist $k$ (in cm⁻¹), und auf wie viel Prozent sinkt die Intensität bei $W = [[o.W2]]$ cm?',
     '$\\frac{1}{2} = e^{-k \\cdot h}$, also $k = \\frac{\\ln(2)}{h}$; dann $e^{-k \\cdot W}$ berechnen.', '[[o.b2A]]')
V = []
for (m, A), (h, W2), form in grid([(450, 1.5), (300, 2), (1200, 4), (90, 0.5), (600, 2.5), (250, 1)], [(10, 25), (12, 30), (8, 20), (15, 40), (20, 35)], [0, 1]):
    W = m / (1000 * A)
    k = math.log(2) / h
    pc = 100 * math.exp(-k * W2)
    o = dict(m=m, A=dm(A), h=h, W2=W2)
    unit = '$\\frac{\\text{kg}}{\\frac{\\text{kg}}{\\text{m}^3} \\cdot \\text{m}^2} = \\text{kg} \\cdot \\frac{\\text{m}^3}{\\text{kg} \\cdot \\text{m}^2} = \\text{m}$'
    o.update(four('a1', f'{unit}; $W = {dm(round(W, 4))}$ m', [f'{unit}; $W = {dm(round(m * 1000 / A, 1))}$ m', '$\\frac{\\text{kg}}{\\frac{\\text{kg}}{\\text{m}^3} \\cdot \\text{m}^2} = \\frac{\\text{kg}^2}{\\text{m}^5}$' + f'; $W = {dm(round(W, 4))}$ m',
                                                                 f'{unit}; $W = {dm(round(m / 1000 * A, 4))}$ m', f'{unit}; $W = {dm(round(W * 100, 3))}$ m']))
    o.update(four('b1', '$\\frac{\\mathrm{d}E}{\\mathrm{d}W} = -k \\cdot E$; $E(W) = C \\cdot e^{-k \\cdot W}$', ['$\\frac{\\mathrm{d}E}{\\mathrm{d}W} = -k \\cdot E$; $E(W) = C \\cdot e^{k \\cdot W}$',
                                                                                                         '$\\frac{\\mathrm{d}E}{\\mathrm{d}W} = -k \\cdot W$; $E(W) = C - \\frac{k}{2} \\cdot W^2$', '$\\frac{\\mathrm{d}E}{\\mathrm{d}W} = -k \\cdot E$; $E(W) = C - k \\cdot W$',
                                                                                                         '$\\frac{\\mathrm{d}E}{\\mathrm{d}W} = k - E$; $E(W) = k + C \\cdot e^{-W}$']))
    o.update(four('b2', f'$k \\approx {r4(k)}$; auf rund {de(round(pc, 1))} %', [f'$k \\approx {r4(h / math.log(2))}$; auf rund {de(round(100 * math.exp(-W2 * math.log(2) / h ** 2), 1))} %', f'$k \\approx {r4(0.5 / h)}$; auf rund {de(round(100 * math.exp(-0.5 / h * W2), 1))} %',
                                                                               f'$k \\approx {r4(k)}$; auf rund {de(round(100 - pc, 1))} %' if abs(100 - 2 * pc) > 0.2 else f'$k \\approx {r4(k)}$; auf rund {de(round(pc / 2, 1))} %', f'$k \\approx {r4(k)}$; auf rund {de(round(100 * (1 - k * W2) if k * W2 < 1 else 100 * k, 1))} %']))
    V.append(o)
T.write(V)
