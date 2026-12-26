"""Altmatura BHS – Teil B 2021-PT3, Teile ohne SRDP-Gegenstück: Thermometer HAK/HUM (a), Gesundheitsberichte BAfEP (a),
Grundstücke und Gebäude HTL (c Windmühle); Zebraschnecken BAfEP/HTL bis auf Grafikteile im SRDP-Pool."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et

seed(33063)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Thermometer (HAK, HUM)
T = Alt('bhs-2021-PT3-B-HAK-thermometer', 'thermometer-beschraenktes-modell-deuten-piepton-aenderungsrate', 'Thermometer: Grenzwert deuten und Zeitpunkt aus der Änderungsrate bestimmen',
        ['teil b', 'beschraenktes-wachstum', 'exponentialfunktion', 'ableitung', 'logarithmus'], grade=12, diff=2, mins=10, also=['bhs-2021-PT3-B-HUM-thermometer'])
T.context = 'Die von einem digitalen Thermometer angezeigte Temperatur nähert sich der tatsächlichen Wassertemperatur an: $f(t) = [[o.c]] - [[o.d]] \\cdot [[o.q]]^t$ ($t$ … Zeit nach Beginn der Messung in s, $f(t)$ in °C).'
T.mc('a1', ['B-HAK 3.5', 'B-HUM 3.5', 'A3 3.3'], 'Wie lässt sich die Zahl $[[o.c]]$ im Sachzusammenhang deuten?', '$[[o.q]]^t \\to 0$ für $t \\to \\infty$', '[[o.a1A]]')
T.mc('a2', ['B-HAK 3.5', 'B-HUM 3.5', 'A4 4.3'], 'Sobald die momentane Änderungsrate der angezeigten Temperatur unter $[[o.g]]$ °C/s sinkt, ertönt ein Piepton. Nach wie vielen Sekunden ertönt er?', '$f\'(t) = -[[o.d]] \\cdot \\ln([[o.q]]) \\cdot [[o.q]]^t$', '[[o.a2A]]')
V = []
for c, d, q, g in grid([38, 37, 36.5, 39], [6, 5, 8, 4.5], [0.758, 0.8, 0.7, 0.82, 0.75], [0.01, 0.02, 0.05]):
    k = -d * math.log(q)
    t = math.log(g / k) / math.log(q)
    if t <= 1:
        continue
    o = dict(c=dm(c), d=dm(d), q=dm(q), g=dm(g))
    o.update(four('a1', f'Die tatsächliche Wassertemperatur beträgt {de(c)} °C (Grenzwert der Anzeige).',
                  [f'Das Thermometer zeigt zu Beginn {de(c)} °C an.', f'Die angezeigte Temperatur steigt pro Sekunde um {de(c)} °C.', f'Die Anfangstemperatur des Thermometers liegt {de(c)} °C unter der Wassertemperatur.', f'Nach {de(c)} s zeigt das Thermometer die Wassertemperatur an.']))
    s = lambda v: f'nach rund ${dm(round(v, 1))}$ s'
    o.update(four('a2', s(t), [s(math.log(g / d) / math.log(q)), s(math.log(g) / math.log(q)), s(t + 1 / -math.log(q)), s(math.log(g / (c - d)) / math.log(q))]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Gesundheitsberichte (BAfEP)
T = Alt('bhs-2021-PT3-B-BAFEP-gesundheitsberichte', 'gesundheitsberichte-kreisdiagramm-anteile-anzahl', 'Gesundheitsberichte: Anteile im Kreisdiagramm und Anzahlen',
        ['teil b', 'prozentrechnung', 'kreisdiagramm'], grade=10, diff=1, mins=6)
T.context = 'Eine Studie untersuchte [[o.N]] Berichte zu Gesundheitsthemen: [[o.ps]] % enthielten stark verzerrte Inhalte, bei rund [[o.pa]] % waren sie angemessen, der Rest enthielt leicht verzerrte Inhalte.'
T.mc('a1', ['B-BAFEP 1.1', 'A1 1.4'], 'Wie groß ist im Kreisdiagramm der Mittelpunktswinkel des Sektors „leicht verzerrt“?', 'Restanteil mal $360°$', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 1.1', 'A1 1.4'], 'Wie viele der untersuchten Berichte enthielten stark verzerrte Inhalte?', 'Prozentsatz vom Grundwert', '[[o.a2A]]')
V = []
for ps, pa, N in grid([60, 55, 65, 52, 58], [11, 14, 9, 12, 15], [990, 800, 1200, 750, 640]):
    pl = 100 - ps - pa
    if N * ps % 100:
        continue
    o = dict(N=N, ps=ps, pa=pa)
    w = lambda v: f'${dm(round(v * 3.6, 1))}°$'
    o.update(four('a1', w(pl), [w(ps), w(pa), f'${dm(pl)}°$', w(ps + pa)]))
    n = lambda v: f'${round(v)}$ Berichte'
    o.update(four('a2', n(N * ps / 100), [n(N * pl / 100), n(N * (100 - ps) / 100), n(N * (ps + pa) / 100), n(N * pa / 100)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Grundstücke und Gebäude (HTL) – Windmühle
T = Alt('bhs-2021-PT3-B-HTL-grundstücke und gebäude', 'windmuehle-hoehe-fluegelspitze-sinusfunktion-parameter', 'Windmühle: Höhe einer Flügelspitze und Sinusfunktion für die Drehung',
        ['teil b', 'trigonometrie', 'sinusfunktion', 'periode', 'phasenverschiebung'], grade=11, diff=2, mins=12)
T.context = 'Der Drehpunkt $M$ der Flügel einer Windmühle befindet sich [[o.H]] m über dem Boden, ein Flügel ist $\\overline{MP} = [[o.L]]$ m lang. Zum Zeitpunkt $t = 0$ liegt die Flügelspitze $P$ rechts oberhalb von $M$, die Strecke $MP$ schließt mit der Waagrechten den Winkel $[[o.w]]°$ ein. Die Flügel drehen sich gleichmäßig gegen den Uhrzeigersinn und benötigen für eine Umdrehung [[o.T]] s. Für die Höhe von $P$ über dem Boden gilt $h(t) = a \\cdot \\sin(\\omega \\cdot t + \\varphi) + c$.'
T.mc('c1', ['B-HTL 2.1', 'A2 2.11'], 'Wie hoch liegt $P$ zum Zeitpunkt $t = 0$ über dem Boden?', '$[[o.H]] + [[o.L]] \\cdot \\sin([[o.w]]°)$', '[[o.c1A]]')
T.mc('c2', ['B-HTL 2.1', 'A3 3.4'], 'Welche Werte haben die Parameter $a$, $c$, $\\omega$ und $\\varphi$?', '$\\omega = \\frac{2\\pi}{T}$; $\\varphi$ = Winkel zum Zeitpunkt 0 im Bogenmaß', '[[o.c2A]]')
V = []
for H, L, (w, ph), Tp in grid([13, 12, 15, 11], [10.62, 9.5, 11.2, 8.8], [(45, '\\frac{\\pi}{4}'), (30, '\\frac{\\pi}{6}'), (60, '\\frac{\\pi}{3}')], [10, 8, 12, 6]):
    h0 = H + L * math.sin(math.radians(w))
    o = dict(H=H, L=dm(L), w=w, T=Tp)
    m = lambda v: f'rund ${dm(round(v, 2))}$ m'
    o.update(four('c1', m(h0), [m(L * math.sin(math.radians(w))), m(H + L * math.cos(math.radians(w))), m(H + L), m(H - L * math.sin(math.radians(w)))]))
    om = f'\\frac{{2\\pi}}{{{Tp}}}' if Tp % 2 else f'\\frac{{\\pi}}{{{Tp // 2}}}'
    p = lambda a, c, o_, f: f'$a = {a}$, $c = {c}$, $\\omega = {o_}$, $\\varphi = {f}$'
    o.update(four('c2', p(dm(L), H, om, ph), [p(H, dm(L), om, ph), p(dm(L), H, Tp, ph), p(dm(L), H, om, w), p(dm(L), H, f'\\frac{{{Tp}}}{{2\\pi}}', ph)]))
    V.append(o)
T.write(V)
skip('bhs-2021-PT3-B-BAFEP-zebraschnecken', 'im-srdp-pool', 'a im SRDP-Pool; b nur mit Skizze (Zuordnung der Seitenlängen) lösbar')
skip('bhs-2021-PT3-B-HTL-zebraschnecken', 'im-srdp-pool', 'a im SRDP-Pool; b nur mit Skizze (Zuordnung der Seitenlängen) lösbar')
