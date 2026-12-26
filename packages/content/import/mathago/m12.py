"""Mathago Grundlagen (BHS Teil A): A_035, A_173, A_130, A_020, A_027, A_072, A_118, A_187, A_183."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Grundlagen', fmt='BHS_TEIL_A', grade=9, seed=11201)
R = G.R
PI = math.pi

# ---------------------------------------------------------------- Hochbeet (Quadervolumen in Litern)
V = []
for a, b, c, h1, h2 in G.grid([2, 1.5, 2.5, 3, 1.8], [0.6, 0.8, 1, 0.7], [0.8, 0.9, 1, 1.1], [30, 40, 50], [15, 20, 25], n=500):
    rest = c - (h1 + h2) / 100
    if rest < 0.15:
        continue
    L = lambda m3: f'${num(round(m3 * 1000))}$ L'
    addmc(V, [L(a * b * rest), L(a * b * c), L(a * b * (c - h1 / 100)), f'${num(round(a * b * rest * 100))}$ L'],
          a=dm(a), b=dm(b), c=dm(c), h1=h1, h2=h2)
G.mc('hochbeet-gartenerde-liter', 'A_035', 'Hochbeet', 1, 3, ['volumen', 'quader', 'einheiten'], V, 5, 'Hochbeet', ['A2 2.5'],
     '''Ein Gärtner baut ein quaderförmiges Hochbeet mit der Länge $a = [[o.a]]$ m, der Breite $b = [[o.b]]$ m und der Höhe $c = [[o.c]]$ m. Es wird bis zu einer Höhe von $[[o.h1]]$ cm mit Zweigen und Laub gefüllt. Darauf kommt eine $[[o.h2]]$ cm hohe Schicht aus Gras und Kompost. Der Rest wird mit Gartenerde aufgefüllt.

Kreuzen Sie die Menge an Gartenerde an, die benötigt wird, um das Beet bis zum Rand aufzufüllen.''',
     'Höhe der Erdschicht: $c$ minus beide unteren Schichten. $1\\text{ m}^3 = 1\\,000$ L.',
     '$V = [[o.a]] \\cdot [[o.b]] \\cdot \\left([[o.c]] - \\frac{[[o.h1]] + [[o.h2]]}{100}\\right)$ m³, also [[o.A]].')

# ---------------------------------------------------------------- Werbedruck (Nanoliter, Prozent gespart)
V = []
for x, y in G.grid([8, 4, 5, 6, 7, 9, 3], [12, 10, 14, 15, 16, 18, 11], n=49):
    ya = '0{,}' + '0' * 7 + str(y)
    g1 = [f'$A$: ${x}$ nL, $B$: ${y}$ nL', f'$A$: ${dm(x / 10)}$ nL, $B$: ${dm(y / 10)}$ nL', f'$A$: ${x * 10}$ nL, $B$: ${y * 10}$ nL']
    g2 = [f'$\\approx {r(100 * (y - x) / y, 1)}\\,\\%$', f'$\\approx {r(100 * (y - x) / x, 1)}\\,\\%$', f'$\\approx {r(100 * x / y, 1)}\\,\\%$']
    addgap(V, g1, g2, x=x, ya=ya)
G.gap('werbedruck-nanoliter-ersparnis', 'A_173', 'Werbedruck', 2, 3, ['einheiten', 'prozent', 'gleitkommadarstellung'], V, 5, 'Werbedruck', ['A1 1.3', 'A1 1.5'],
      f'''Eine Druckerei bietet zwei Drucktechniken $A$ und $B$ an. Der Verbrauch an Druckfarbe pro Farbpunkt wird wie folgt angegeben:

Drucktechnik $A$: $[[o.x]] \\cdot 10^{{-9}}$ Liter
Drucktechnik $B$: $[[o.ya]]$ Liter

{GAPTXT}

In Nanolitern angegeben beträgt der Verbrauch **(1)**; durch die sparsamere Drucktechnik kann man **(2)** Druckfarbe sparen.''',
      '$1$ nL $= 10^{-9}$ L. Die Ersparnis bezieht sich auf den Verbrauch der weniger sparsamen Technik.',
      '(1) [[o.g1a]]; (2) $\\frac{B - A}{B}$ [[o.g2a]].')

# ---------------------------------------------------------------- Netzwerkadministration (Mbit/s → MByte/s, Dauer)
V = []
for gb, mb in G.grid([72, 48, 64, 96, 32, 120], [64, 32, 80, 100, 128, 40], n=36):
    t = gb * 1000 / (mb / 8) / 60
    m = lambda v: f'$\\approx {r(v, 1)}$ min'
    addmc(V, [m(t), m(t / 8), m(t * 8), m(t * 60)], gb=gb, mb=mb, rate=r(mb / 8, 2))
G.mc('netzwerk-image-uebertragungsdauer', 'A_130', 'Netzwerkadministration', 2, 3, ['einheiten', 'datenuebertragung'], V, 9, 'Netzwerkadministration', ['A1 1.3'],
     '''Ein Image (Abbild eines Datenträgers) mit $[[o.gb]]$ Gigabyte (GByte) wird installiert. Die Übertragungsrate beträgt $[[o.mb]]$ Megabit pro Sekunde (Mbit/s).
($1$ Byte $= 8$ Bit, $1$ GByte $= 1\\,000$ MByte)

Kreuzen Sie die Zeit an, die benötigt wird, um das Image zu installieren.''',
     'Zuerst die Übertragungsrate in MByte/s umrechnen (durch $8$ dividieren), dann die Datenmenge in MByte durch die Rate dividieren.',
     'Übertragungsrate: $[[o.mb]] : 8 = [[o.rate]]$ MByte/s. Dauer: $\\frac{[[o.gb]] \\cdot 1\\,000}{[[o.rate]]}$ s, das sind [[o.A]].')

# ---------------------------------------------------------------- Windkraftanlage (Energie pro Jahr)
V = []
for P, cf in G.grid([1.5, 2, 2.5, 3, 3.6, 4.2], [28, 22, 25, 31, 35], n=30):
    e = lambda v: f'$\\approx {num(round(v))}$ MWh'
    addmc(V, [e(P * cf / 100 * 8760), e(P * 8760), e(P * cf / 100 * 365), e(P * (1 - cf / 100) * 8760)], P=dm(P), cf=cf)
G.mc('windkraftanlage-jahresenergie', 'A_020', 'Windkraftanlage', 1, 2, ['einheiten', 'prozent', 'energie'], V, 11, 'Windkraftanlage', ['A1 1.3', 'A1 1.5'],
     '''Eine Windkraftanlage mit einer Nennleistung von $[[o.P]]$ MW erreicht an einem bestimmten Standort im Jahresschnitt $[[o.cf]]\\,\\%$ der Nennleistung.

Kreuzen Sie an, wie viel Energie in Megawattstunden (MWh) diese Anlage durchschnittlich pro Jahr ($365$ Tage) liefert. (Energie ist Leistung mal Zeit.)''',
     'Ein Jahr hat $365 \\cdot 24 = 8\\,760$ Stunden.',
     '$E = [[o.P]] \\cdot \\frac{[[o.cf]]}{100} \\cdot 8\\,760$ MWh [[o.A]]')

# ---------------------------------------------------------------- Erdbeben (Potenzregeln)
V = []
for c0, k, d in G.grid([63, 50, 80, 25], [1.5, 1.2, 1.8, 2, 1], [2, 1, 3, 4], n=80):
    f = lambda ex: f'$10^{{{dm(ex)}}}$'
    addmc(V, [f(k * d), f(k + d), f(d), f(k * d + 1)], c0=c0, k=dm(k), d=d, kd=dm(k * d))
G.mc('erdbeben-energie-faktor-potenzregel', 'A_027', 'Erdbeben', 2, 2, ['potenzregeln', 'exponentialfunktion'], V, 11, 'Erdbeben', ['A2 2.2'],
     '''Für die bei einem Beben freigesetzte Energie $E$ in Kilojoule gilt die Funktion
$$E(M) = [[o.c0]] \\cdot 10^{[[o.k]] \\cdot M}$$
$M$ … Magnitude (Maß für die Stärke des Bebens), $E(M)$ … Energie bei Magnitude $M$ in Kilojoule

Kreuzen Sie den Faktor an, um den sich die freigesetzte Energie erhöht, wenn die Magnitude $M$ um $[[o.d]]$ größer wird.''',
     'Setzen Sie $M + [[o.d]]$ ein und verwenden Sie $10^{x + y} = 10^x \\cdot 10^y$.',
     '$E(M + [[o.d]]) = [[o.c0]] \\cdot 10^{[[o.k]] M + [[o.kd]]} = E(M) \\cdot 10^{[[o.kd]]}$. Der Faktor ist [[o.A]].', calc=False)

# ---------------------------------------------------------------- Patchwork (Formel mit Rabatt und MwSt)
V = []
OBJ = ['Nähmaschinen', 'Bügeleisen', 'Laptops', 'Drucker', 'Overlock-Maschinen']
for vat, obj, s in G.grid([20, 10, 13], OBJ, ['r', 's'], n=30):
    f = 1 + vat / 100
    fs = dm(f)
    addmc(V, [f'$K = n \\cdot p \\cdot \\left(1 - \\frac{{{s}}}{{100}}\\right) \\cdot {fs}$', f'$K = n \\cdot p \\cdot (1 - {s}) \\cdot {fs}$',
              f'$K = n \\cdot p \\cdot \\left(1 + \\frac{{{s}}}{{100}}\\right) \\cdot {fs}$', f'$K = n \\cdot p \\cdot \\left(1 - \\frac{{{s}}}{{100}}\\right) \\cdot {dm(vat / 100)}$'],
          vat=vat, obj=obj, s=s)
G.mc('patchwork-formel-rabatt-mehrwertsteuer', 'A_072', 'Patchwork', 1, 2, ['formel', 'prozent', 'mehrwertsteuer'], V, 16, 'Patchwork', ['A2 2.6', 'A1 1.5'],
     '''Für einen neuen Kursraum werden $n$ Stück [[o.obj]] benötigt. Der Preis eines Geräts beträgt exklusive $[[o.vat]]\\,\\%$ Mehrwertsteuer $p$ Euro. Es wird ein Mengenrabatt von $[[o.s]]\\,\\%$ gewährt.

Kreuzen Sie die Formel zur Berechnung der Anschaffungskosten $K$ inklusive Mehrwertsteuer (in Euro) an.''',
     'Ein Rabatt von $[[o.s]]\\,\\%$ bedeutet Multiplikation mit $1 - \\frac{[[o.s]]}{100}$, $[[o.vat]]\\,\\%$ Aufschlag Multiplikation mit $1 + \\frac{[[o.vat]]}{100}$.',
     '[[o.A]]', calc=False)

# ---------------------------------------------------------------- Lichtverhältnisse (E = I / r²)
V = []
for kk, inc, sym in G.grid([(2, '2'), (3, '3'), (4, '4'), (0.5, '\\frac{1}{2}'), (1 / 3, '\\frac{1}{3}'), (5, '5')], [1, 0], ['a', 'q'], n=24):
    k, kt = kk
    fr = lambda v: f'$\\frac{{1}}{{{dm(round(1 / v))}}}$' if v < 1 else f'${dm(round(v))}$'
    g1 = [fr(1 / k ** 2), fr(1 / k), fr(k ** 2)]
    sg = '+' if inc else '-'
    g2 = [f'$E_{{\\text{{neu}}}} = \\frac{{I}}{{\\left(r \\cdot \\left(1 {sg} \\frac{{{sym}}}{{100}}\\right)\\right)^2}}$',
          f'$E_{{\\text{{neu}}}} = \\frac{{I}}{{r^2 \\cdot \\left(1 {sg} \\frac{{{sym}}}{{100}}\\right)}}$',
          f'$E_{{\\text{{neu}}}} = \\frac{{I}}{{\\left(r {sg} \\frac{{{sym}}}{{100}}\\right)^2}}$']
    addgap(V, g1, g2, kt=kt, sym=sym, dir='vergrößert' if inc else 'verkleinert')
G.gap('lichtverhaeltnisse-beleuchtungsstaerke-formel', 'A_118', 'Lichtverhältnisse', 2, 3, ['formel', 'indirekte-proportionalitaet'], V, 16, 'Lichtverhältnisse', ['A2 2.6'],
      f'''Die Beleuchtungsstärke an einem bestimmten Ort kann durch die Formel $E = \\frac{{I}}{{r^2}}$ berechnet werden.
$E$ … Beleuchtungsstärke in Lux, $I$ … Lichtstärke der Lichtquelle in Candela, $r$ … Entfernung zur Lichtquelle in m

Ein Buch befindet sich in $r$ Metern Entfernung von der Lichtquelle.

{GAPTXT}

Wird die Entfernung mit dem Faktor $[[o.kt]]$ multipliziert, so ändert sich die Beleuchtungsstärke um den Faktor **(1)**; wird die Entfernung bei gleicher Lichtstärke um $[[o.sym]]\\,\\%$ von $r$ [[o.dir]], so gilt **(2)**.''',
      '$E$ ist indirekt proportional zum Quadrat der Entfernung. Die neue Entfernung ist $r \\cdot \\left(1 \\pm \\frac{[[o.sym]]}{100}\\right)$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]', calc=False)

# ---------------------------------------------------------------- Glaubensrichtungen und -symbole (Davidstern)
V = []
for a in [x / 2 for x in range(8, 40)]:
    s = math.sqrt(3) / 4 * (a / 3) ** 2
    q = lambda n: f'$\\approx {r(n * s, 2)}$ cm²'
    addmc(V, [q(12), q(18), q(15), q(6)], a=dm(a))
G.mc('davidstern-flaecheninhalt', 'A_187', 'Glaubensrichtungen und -symbole', 2, 3, ['flaeche', 'dreieck', 'sechseck'], V, 26, 'Glaubensrichtungen und -symbole', ['A2 2.5'],
     '''Ein bekanntes religiöses Symbol ist der Davidstern. Er besteht aus $2$ gleichseitigen Dreiecken mit der Seitenlänge $a$, die einander überlappen. In der Mitte entsteht ein regelmäßiges Sechseck. An dieses grenzen $6$ kleinere gleichseitige Dreiecke mit der Seitenlänge $\\frac{a}{3}$.

Kreuzen Sie den Flächeninhalt eines Davidsterns mit $a = [[o.a]]$ cm an.''',
     'Das Sechseck besteht aus $6$ kleinen gleichseitigen Dreiecken mit Seitenlänge $\\frac{a}{3}$. Flächeninhalt eines gleichseitigen Dreiecks: $\\frac{\\sqrt{3}}{4} \\cdot s^2$.',
     'Der Stern besteht aus $12$ kleinen Dreiecken: $A = 12 \\cdot \\frac{\\sqrt{3}}{4} \\cdot \\left(\\frac{a}{3}\\right)^2 = \\frac{\\sqrt{3}}{3} a^2$, also [[o.A]].')

# ---------------------------------------------------------------- Fußballtor (Hohlzylinder, Masse)
V = []
for d, w, a, rho in G.grid([60, 50, 70, 80], [1.5, 2, 2.5, 3], [2.62, 2.5, 2.4], [2.7], n=48):
    dd, ww, aa = d / 100, w / 100, a * 10  # dm
    m = lambda v: f'$\\approx {r(v * rho, 2)}$ kg'
    ring = PI / 4 * (dd ** 2 - (dd - 2 * ww) ** 2) * aa
    addmc(V, [m(ring), m(PI / 4 * (dd ** 2 - (dd - ww) ** 2) * aa), m(PI / 4 * dd ** 2 * aa), m(PI * (dd ** 2 - (dd - 2 * ww) ** 2) * aa)],
          d=d, w=dm(w), a=dm(a), rho=dm(rho))
G.mc('fussballtor-stuetzstange-masse', 'A_183', 'Fußballtor', 2, 4, ['volumen', 'zylinder', 'dichte'], V, 27, 'Fußballtor', ['A2 2.5'],
     '''Die zylindrischen Stützstangen eines Fußballtors mit der Länge $a$ sind innen hohl. Sie haben einen Außendurchmesser $d$ und eine Wandstärke $w$. Die Stangen werden aus Aluminium mit einer Dichte von $\\rho = [[o.rho]]$ kg/dm³ gefertigt.

Kreuzen Sie die Masse einer Stützstange mit $a = [[o.a]]$ m, $d = [[o.d]]$ mm und $w = [[o.w]]$ mm an.''',
     'Der Innendurchmesser ist $d - 2w$. Volumen des Hohlzylinders: $V = \\frac{\\pi}{4} \\cdot \\left(d^2 - (d - 2w)^2\\right) \\cdot a$. Rechnen Sie alle Längen in dm um.',
     '$V = \\frac{\\pi}{4} \\cdot \\left(d^2 - (d - 2w)^2\\right) \\cdot a$, $m = \\rho \\cdot V$ [[o.A]]')
