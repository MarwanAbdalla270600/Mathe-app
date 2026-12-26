"""Mathago Trigonometrie (BHS Teil B, Cluster HTL): B_102, B_065, B_241, B_247, B_186, B_357, B_358, B_230, B_030, B_250,
B_286, B_361, B_178 (Rohre b)."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Trigonometrie_Allgemeines_Dreieck', fmt='BHS_TEIL_B', grade=11, seed=12101)
R = G.R
TAGS = ['trigonometrie']
C_TRIG = ['B-HTL 2.1']
rad, deg = math.radians, math.degrees
sin = lambda a: math.sin(rad(a))
cos = lambda a: math.cos(rad(a))
tan = lambda a: math.tan(rad(a))


def kos(a, b, g):
    return math.sqrt(a * a + b * b - 2 * a * b * cos(g))


def u(x, unit, d=2):
    return f'$\\approx {r(x, d)}$ {unit}'


def w(x, d=1):
    return f'$\\approx {r(x, d)}^\\circ$'


# ---------------------------------------------------------------- B_102 Abstand halten
V = []
for v, a, b, al in G.grid([108, 90, 126, 100, 72, 130], [14, 12, 16, 10], [55, 50, 60, 70, 45], [11, 9, 13, 10, 12], n=200):
    d = kos(a, b, al)
    ok = d >= v / 2
    g1 = [u(d, 'm', 1), u(math.sqrt(a * a + b * b + 2 * a * b * cos(al)), 'm', 1), u(math.sqrt(a * a + b * b), 'm', 1)]
    g2 = ['eingehalten' if ok else 'nicht eingehalten', 'nicht eingehalten' if ok else 'eingehalten', 'genau auf den Meter eingehalten']
    addgap(V, g1, g2, v=v, a=a, b=b, al=al)
G.gap('radar-abstand-kosinussatz', 'B_102', 'Abstand halten', 1, 3, TAGS + ['kosinussatz', 'sicherheitsabstand'], V, 4, 'Abstand halten', C_TRIG,
      f'''Nach der „Halbe-Tacho-Regel“ sollte der Sicherheitsabstand in m mindestens die Hälfte der gefahrenen Geschwindigkeit in km/h betragen.

Auf dem Foto einer Radarüberwachung fährt Auto $A$ mit $[[o.v]]$ km/h hinter Auto $B$. Der Abstand vom Radargerät $R$ zu Auto $A$ beträgt $a = [[o.a]]$ m, jener zu Auto $B$ beträgt $b = [[o.b]]$ m. Die beiden Sichtlinien $RA$ und $RB$ schließen den Winkel $\\alpha = [[o.al]]^\\circ$ ein. $d$ ist der Abstand der beiden Autos.

{GAPTXT}

Der Abstand beträgt $d$ **(1)**; damit wurde der Sicherheitsabstand **(2)**.''',
      'Kosinussatz im Dreieck $RAB$: $d^2 = a^2 + b^2 - 2ab\\cos(\\alpha)$. Mindestabstand: $[[o.v]] : 2$ m.',
      '$d = \\sqrt{[[o.a]]^2 + [[o.b]]^2 - 2 \\cdot [[o.a]] \\cdot [[o.b]] \\cdot \\cos([[o.al]]^\\circ)}$ (1) [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_065 Dachfenster
V = []
for g, c, a in G.grid([81, 75, 85, 78, 70], [1.6, 1.5, 1.8, 1.4], [0.7, 0.6, 0.8, 0.9], n=100):
    al = deg(math.asin(a * sin(g) / c))
    be = 180 - al - g
    A = 0.5 * a * c * sin(be)
    addmc(V, [u(A, 'm²', 3), u(0.5 * a * c * sin(g), 'm²', 3), u(0.5 * a * c, 'm²', 3), u(0.5 * a * c * sin(al), 'm²', 3)], g=g, c=dm(c), a=dm(a))
G.mc('dachfenster-flaeche-sinussatz', 'B_065', 'Dachfenster', 2, 3, TAGS + ['sinussatz', 'flaecheninhalt'], V, 4, 'Dachfenster', C_TRIG,
     '''Ein dreieckiges Dachfenster $ABC$ soll neu verglast werden. Bekannt sind $\\gamma = [[o.g]]^\\circ$ (Winkel bei $C$), $\\overline{AB} = [[o.c]]$ m und $\\overline{BC} = [[o.a]]$ m.

Kreuzen Sie den Flächeninhalt der Fensteröffnung an.''',
     'Mit dem Sinussatz zuerst $\\alpha$ berechnen, dann $\\beta = 180^\\circ - \\alpha - \\gamma$ und $A = \\frac{1}{2} \\cdot a \\cdot c \\cdot \\sin(\\beta)$.',
     '$\\sin(\\alpha) = \\frac{[[o.a]] \\cdot \\sin([[o.g]]^\\circ)}{[[o.c]]}$, $\\beta = 180^\\circ - \\alpha - \\gamma$, $A = \\frac{1}{2} \\cdot [[o.a]] \\cdot [[o.c]] \\cdot \\sin(\\beta)$ [[o.A]].')

# ---------------------------------------------------------------- B_241 Erlebnisgarten
V = []
for p, q, g in G.grid([66, 60, 70, 55, 75], [79, 72, 85, 90], [93, 88, 100, 105, 97], n=100):
    x = kos(p, q, g)
    addmc(V, [u(x, 'm', 1), u(math.sqrt(p * p + q * q), 'm', 1), u(math.sqrt(p * p + q * q + 2 * p * q * cos(g)), 'm', 1), u(p + q - x / 4, 'm', 1)], p=p, q=q, g=g)
G.mc('erlebnisgarten-weglaenge-kosinussatz', 'B_241', 'Erlebnisgarten', 1, 2, TAGS + ['kosinussatz'], V, 4, 'Erlebnisgarten', C_TRIG,
     '''Vom Eingang $E$ zum Blockhaus $B$ soll ein geradliniger Barfußweg der Länge $x$ angelegt werden. Der bestehende Garten ist ein Dreieck $EDB$ mit $\\overline{ED} = [[o.p]]$ m, $\\overline{DB} = [[o.q]]$ m und dem Winkel $[[o.g]]^\\circ$ bei $D$.

Kreuzen Sie die Länge $x$ des Weges an.''',
     'Kosinussatz mit dem eingeschlossenen Winkel bei $D$.',
     '$x = \\sqrt{[[o.p]]^2 + [[o.q]]^2 - 2 \\cdot [[o.p]] \\cdot [[o.q]] \\cdot \\cos([[o.g]]^\\circ)}$ [[o.A]].')

V = []
for x, cb, gc in G.grid([105, 98, 112, 120, 90], [60, 55, 65, 50], [82, 78, 85, 75], n=100):
    e = deg(math.asin(cb * sin(gc) / x))
    bb = 180 - gc - e
    A = 0.5 * x * cb * sin(bb)
    addmc(V, [u(A, 'm²', 0), u(0.5 * x * cb * sin(gc), 'm²', 0), u(0.5 * x * cb, 'm²', 0), u(0.5 * x * cb * sin(e), 'm²', 0)], x=x, cb=cb, gc=gc)
G.mc('erlebnisgarten-erweiterung-flaeche', 'B_241', 'Erlebnisgarten', 2, 3, TAGS + ['sinussatz', 'flaecheninhalt'], V, 4, 'Erlebnisgarten', C_TRIG,
     '''In einem anderen Erlebnisgarten ist der Weg $\\overline{EB}$ bereits $[[o.x]]$ m lang. Der Garten soll um das Dreieck $EBC$ erweitert werden; dabei gilt $\\overline{CB} = [[o.cb]]$ m, und der Winkel bei $C$ beträgt $[[o.gc]]^\\circ$.

Kreuzen Sie den Flächeninhalt der Erweiterung an.''',
     'Sinussatz liefert den Winkel bei $E$, dann den Winkel bei $B$ und den Flächeninhalt mit $\\frac{1}{2} \\cdot \\overline{EB} \\cdot \\overline{CB} \\cdot \\sin(\\angle B)$.',
     '$\\sin(\\angle E) = \\frac{[[o.cb]] \\cdot \\sin([[o.gc]]^\\circ)}{[[o.x]]}$, $\\angle B = 180^\\circ - [[o.gc]]^\\circ - \\angle E$, Fläche [[o.A]].')
merge('BHS_TEIL_B', ['erlebnisgarten-weglaenge-kosinussatz', 'erlebnisgarten-erweiterung-flaeche'])

# ---------------------------------------------------------------- B_247 Kinderspielplatz (Sonnendach)
V = []
for a, b, al, vs, pr in G.grid([3.5, 3, 4, 3.2], [4, 4.5, 3.8, 5], [69.11, 65, 72, 60, 75], [10, 15, 12], [11.95, 9.9, 13.5, 12.4], n=200):
    A = 0.5 * a * b * sin(al)
    g1 = [u(A, 'm²'), u(a * b * sin(al), 'm²'), u(0.5 * a * b * cos(al), 'm²')]
    g2 = [f'€ ${r(A * (1 + vs / 100) * pr, 2)}$', f'€ ${r(A * pr, 2)}$', f'€ ${r(A * (1 - vs / 100) * pr, 2)}$']
    addgap(V, g1, g2, a=dm(a), b=dm(b), al=dm(al), vs=vs, pr=dm(pr, 2))
G.gap('sonnendach-flaeche-stoffkosten', 'B_247', 'Kinderspielplatz', 1, 3, TAGS + ['flaecheninhalt', 'prozent'], V, 5, 'Kinderspielplatz', C_TRIG,
      f'''Auf einem Spielplatz wird ein dreieckiges Sonnendach angebracht. Zwei Seiten des Dreiecks sind $[[o.a]]$ m und $[[o.b]]$ m lang und schließen den Winkel $\\alpha = [[o.al]]^\\circ$ ein. Für die Produktion rechnet man mit $[[o.vs]]\\,\\%$ Verschnitt; $1$ m² des Stoffes kostet € $[[o.pr]]$.

{GAPTXT}

Der Flächeninhalt des Sonnendaches beträgt **(1)**; die Stoffkosten betragen **(2)**.''',
      '$A = \\frac{1}{2} \\cdot a \\cdot b \\cdot \\sin(\\alpha)$; benötigte Stoffmenge $= A \\cdot (1 + \\text{Verschnitt})$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_186 Grundstück (Diagonale und Fläche)
V = []
for p, q, g, s, t in G.grid([25, 22, 28, 30], [42, 40, 45, 38], [125, 118, 130, 110], [51, 48, 55, 50], [34, 36, 30, 40], n=200):
    d = kos(p, q, g)
    if not (abs(s - t) < d < s + t):
        continue
    hs = (s + t + d) / 2
    A2 = math.sqrt(hs * (hs - s) * (hs - t) * (hs - d))
    A = 0.5 * p * q * sin(g) + A2
    g1 = [u(d, 'm', 1), u(math.sqrt(p * p + q * q), 'm', 1), u(math.sqrt(p * p + q * q + 2 * p * q * cos(g)), 'm', 1)]
    g2 = [u(A, 'm²', 0), u(0.5 * p * q * sin(g) + 0.5 * s * t, 'm²', 0), u(A2, 'm²', 0)]
    addgap(V, g1, g2, p=p, q=q, g=g, s=s, t=t)
G.gap('grundstueck-diagonale-flaeche', 'B_186', 'Geplante Betriebsneuerungen', 2, 4, TAGS + ['kosinussatz', 'flaecheninhalt'], V, 5, 'Geplante Betriebsneuerungen', C_TRIG,
      f'''Ein Landwirt möchte den Flächeninhalt eines viereckigen Grundstücks berechnen. Eine Diagonale $d$ teilt es in zwei Dreiecke: Im ersten Dreieck schließen die Seiten $[[o.p]]$ m und $[[o.q]]$ m den Winkel $[[o.g]]^\\circ$ ein; das zweite Dreieck hat die Seiten $[[o.s]]$ m, $[[o.t]]$ m und $d$.

{GAPTXT}

Die Diagonale ist **(1)** lang; das Grundstück hat einen Flächeninhalt von **(2)**.''',
      'Kosinussatz für $d$. Fläche: $\\frac{1}{2} ab\\sin(\\gamma)$ im ersten Dreieck, im zweiten z. B. Kosinussatz für einen Winkel oder die Heron\'sche Formel.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_357 Roboschiff
V = []
for h, al, be, ep in G.grid([12, 10, 15, 8, 14], [25, 30, 20, 35], [40, 35, 45, 28], [70, 80, 95, 110, 60], n=200):
    d1, d2 = h / tan(al), h / tan(be)
    x = kos(d1, d2, ep)
    s1, s2 = h / sin(al), h / sin(be)
    addmc(V, [u(x, 'm', 1), u(kos(s1, s2, ep), 'm', 1), u(kos(h * tan(al), h * tan(be), ep), 'm', 1), u(math.sqrt(d1 * d1 + d2 * d2), 'm', 1)], h=h, al=al, be=be, ep=ep)
G.mc('roboschiff-bojenabstand-tiefenwinkel', 'B_357', 'Roboschiff', 2, 4, TAGS + ['kosinussatz', 'tiefenwinkel'], V, 7, 'Roboschiff', C_TRIG,
     '''Auf der Spitze eines Segelmasts ist in der Höhe $h = [[o.h]]$ m über dem Wasserspiegel ein Messgerät $K$ montiert. Es erkennt eine Markierungsboje $B_1$ unter dem Tiefenwinkel $\\alpha = [[o.al]]^\\circ$. Nach Schwenken um den Horizontalwinkel $\\varepsilon = [[o.ep]]^\\circ$ erkennt es eine weitere Boje $B_2$ unter dem Tiefenwinkel $\\beta = [[o.be]]^\\circ$.

Kreuzen Sie den Abstand $x$ der beiden Bojen an.''',
     'Horizontale Entfernungen vom Mastfuß: $\\frac{h}{\\tan(\\alpha)}$ und $\\frac{h}{\\tan(\\beta)}$; sie schließen den Winkel $\\varepsilon$ ein.',
     '$x^2 = d_1^2 + d_2^2 - 2 d_1 d_2 \\cos(\\varepsilon)$ mit $d_1 = \\frac{h}{\\tan(\\alpha)}$, $d_2 = \\frac{h}{\\tan(\\beta)}$: [[o.A]].')

# ---------------------------------------------------------------- B_358 Plexiglasprismen (mehrdeutiger Fall)
V = []
for c, a, al in G.grid([9, 8, 10, 12, 11], [5, 6, 7, 4.5], [25, 30, 22, 35, 28], n=200):
    sg = c * sin(al) / a
    if not (a < c and sg < 1):
        continue
    g1 = deg(math.asin(sg))
    g2 = 180 - g1
    b1, b2 = 180 - al - g1, 180 - al - g2
    if b2 <= 0 or b1 <= 90:
        continue
    A2, A1 = 0.5 * a * c * sin(b2), 0.5 * a * c * sin(b1)
    addmc(V, [u(A2, 'cm²'), u(A1, 'cm²'), u(0.5 * a * c * sin(al), 'cm²'), u(0.5 * a * c * sin(g1), 'cm²')], c=c, a=dm(a), al=al)
G.mc('prisma-grundflaeche-mehrdeutig', 'B_358', 'Plexiglasprismen', 3, 4, TAGS + ['sinussatz', 'flaecheninhalt', 'mehrdeutigkeit'], V, 11, 'Plexiglasprismen', C_TRIG,
     '''Von der dreieckigen Grundfläche eines Prismas sind $c = [[o.c]]$ cm, $a = [[o.a]]$ cm und $\\alpha = [[o.al]]^\\circ$ bekannt ($\\alpha$ liegt der Seite $a$ gegenüber). Mit diesen Angaben ist das Dreieck nicht eindeutig bestimmt.

Kreuzen Sie den Flächeninhalt der Grundfläche unter der Annahme an, dass der Winkel $\\beta < 90^\\circ$ ist.''',
     'Sinussatz: $\\sin(\\gamma) = \\frac{c \\cdot \\sin(\\alpha)}{a}$ hat zwei Lösungen $\\gamma$ und $180^\\circ - \\gamma$. Prüfen, für welche $\\beta = 180^\\circ - \\alpha - \\gamma$ spitz ist.',
     'Mit dem stumpfen $\\gamma$ ist $\\beta$ spitz; $A = \\frac{1}{2} \\cdot a \\cdot c \\cdot \\sin(\\beta)$ [[o.A]].')

# ---------------------------------------------------------------- B_230 Bergwandern
V = []
for al, be, de, s in G.grid([2.8, 3.2, 2.5, 3.5], [18.7, 16.5, 20, 15], [24.2, 23, 26, 21.5], [2.5, 2, 3, 1.5], n=200):
    if de - al - be <= 0.8:
        continue
    pa = s * sin(be) / sin(de - be)
    pb = s * sin(al + be) / sin(de - al - be)
    addmc(V, [u(pb - pa, 'km'), u(pb, 'km'), u(pb + pa, 'km'), u(pa, 'km')],
          al=dm(al), be=dm(be), de=dm(de), s=dm(s))
G.mc('bergwandern-gipfelentfernung', 'B_230', 'Bergwandern', 3, 4, TAGS + ['sinussatz', 'hoehenwinkel'], V, 20, 'Bergwandern', C_TRIG,
     '''Von einem Punkt $P_1$ aus sieht man die Bergspitze $A$ unter dem Höhenwinkel $\\beta = [[o.be]]^\\circ$ und die Bergspitze $B$ unter dem Höhenwinkel $\\beta + \\alpha$ mit $\\alpha = [[o.al]]^\\circ$. Geht man $[[o.s]]$ km horizontal in Richtung der Berge zum Punkt $P_2$, so liegen $A$ und $B$ von dort aus genau hintereinander auf einer Sichtlinie mit dem Höhenwinkel $\\delta = [[o.de]]^\\circ$ (alle Punkte in einer vertikalen Ebene).

Kreuzen Sie die Entfernung der Bergspitzen $A$ und $B$ an.''',
     'Dreiecke $P_1 P_2 A$ und $P_1 P_2 B$ mit dem Sinussatz: die Winkel bei $A$ bzw. $B$ sind $\\delta - \\beta$ bzw. $\\delta - \\alpha - \\beta$.',
     '$\\overline{P_2 A} = \\frac{[[o.s]] \\cdot \\sin(\\beta)}{\\sin(\\delta - \\beta)}$, $\\overline{P_2 B} = \\frac{[[o.s]] \\cdot \\sin(\\alpha + \\beta)}{\\sin(\\delta - \\alpha - \\beta)}$, Differenz [[o.A]].')

# ---------------------------------------------------------------- B_030 Infrarotheizung (Viereck)
V = []
for a, b, d, be, de in G.grid([71.4, 68, 75, 70], [36.9, 35, 40, 38], [59.1, 56, 62, 60], [94, 90, 98, 100], [84.3, 80, 88, 86], n=200):
    e = kos(a, b, be)
    sc = d * sin(de) / e
    if sc >= 1:
        continue
    gC = deg(math.asin(sc))
    aA = 180 - de - gC
    c = e * sin(aA) / sin(de)
    A = 0.5 * a * b * sin(be) + 0.5 * c * d * sin(de)
    g1 = [u(A, 'cm²', 0), u(0.5 * a * b * sin(be) + 0.5 * a * d * sin(de), 'cm²', 0), u(a * b * sin(be), 'cm²', 0)]
    g2 = [u(a + b + c + d, 'cm', 1), u(a + b + e + d, 'cm', 1), u(2 * (a + b), 'cm', 1)]
    addgap(V, g1, g2, a=dm(a), b=dm(b), d=dm(d), be=be, de=dm(de))
G.gap('infrarotheizung-viereck-flaeche-umfang', 'B_030', 'Infrarotheizung', 3, 5, TAGS + ['kosinussatz', 'sinussatz', 'flaecheninhalt'], V, 20, 'Infrarotheizung', C_TRIG,
      f'''Die Vorderseite einer Infrarotheizung hat die Form eines Vierecks $ABCD$ mit $a = \\overline{{AB}} = [[o.a]]$ cm, $b = \\overline{{BC}} = [[o.b]]$ cm und $d = \\overline{{DA}} = [[o.d]]$ cm. Die Winkel sind $\\beta = [[o.be]]^\\circ$ (bei $B$) und $\\delta = [[o.de]]^\\circ$ (bei $D$).

{GAPTXT}

Der Flächeninhalt des Vierecks beträgt **(1)**, sein Umfang **(2)**.''',
      'Diagonale $\\overline{AC}$ mit dem Kosinussatz im Dreieck $ABC$; im Dreieck $ACD$ mit dem Sinussatz den Winkel bei $C$ und daraus $c$ bestimmen.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- B_250 Fernsehturm c)
V = []
for t, ga, s in G.grid([113.66, 110, 118, 105, 120], [24.2, 22, 26, 28], [2, 2.5, 3, 1.8], n=100):
    al = 180 - t - ga
    x = s * sin(al) / sin(t)
    A = 0.5 * s * x * sin(ga)
    g1 = [u(x, 'm'), u(s * sin(ga) / sin(t), 'm'), u(s * sin(t) / sin(al), 'm')]
    g2 = [u(A, 'm²', 3), u(0.5 * s * x, 'm²', 3), u(0.5 * s * x * sin(t), 'm²', 3)]
    addgap(V, g1, g2, t=dm(t), ga=dm(ga), s=dm(s))
G.gap('sektor-dreieck-sinussatz-flaeche', 'B_250', 'Fernsehturm', 2, 3, TAGS + ['sinussatz', 'flaecheninhalt'], V, 21, 'Fernsehturm', C_TRIG,
      f'''Ein Sektor vor einem Turm hat die Form eines Dreiecks. Die Grundseite ist $[[o.s]]$ m lang. Der der Grundseite gegenüberliegende Winkel beträgt $[[o.t]]^\\circ$, der Winkel am rechten Ende der Grundseite $[[o.ga]]^\\circ$. $x$ ist die Seite zwischen dem rechten Ende der Grundseite und der Spitze.

{GAPTXT}

Die Seitenlänge $x$ beträgt **(1)**; der Flächeninhalt des Dreiecks beträgt **(2)**.''',
      'Dritter Winkel: $180^\\circ - [[o.t]]^\\circ - [[o.ga]]^\\circ$, er liegt $x$ gegenüber. Sinussatz, dann $A = \\frac{1}{2} \\cdot [[o.s]] \\cdot x \\cdot \\sin([[o.ga]]^\\circ)$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- Rechtwinkelige Dreiecke
G2 = Gen('Trigonometrie_Rechtwinkeliges_Dreieck', fmt='BHS_TEIL_B', grade=11, seed=12102)

V = []
for b1, b2, L in G2.grid([1.2, 1, 1.5, 0.8, 1.4], [5, 6, 4.5, 5.5, 7], [4, 5, 3.5, 4.5, 6], n=125):
    al = 2 * deg(math.atan((b2 - b1) / 2 / L))
    addmc(V, [w(al), w(al / 2), w(deg(math.atan((b2 - b1) / L))), w(2 * deg(math.atan(b2 / 2 / L)))], b1=dm(b1), b2=dm(b2), L=dm(L))
G2.mc('miststreuer-streuwinkel', 'B_286', 'Miststreuer', 1, 2, TAGS + ['tangens'], V, 37, 'Miststreuer', C_TRIG,
      '''Ein Miststreuer hat eine Breite von $[[o.b1]]$ m. Im Stand streut er bis zu einer Breite von $[[o.b2]]$ m und wirft den Mist bis zu $[[o.L]]$ m weit; der bestreute Bereich ist ein symmetrisches Trapez. Verlängert man die beiden schrägen Seiten des Trapezes nach hinten, so schneiden sie einander unter dem Winkel $\\alpha$.

Kreuzen Sie den Winkel $\\alpha$ an.''',
      'Halbe Verbreiterung $\\frac{[[o.b2]] - [[o.b1]]}{2}$ auf der Länge $[[o.L]]$: $\\tan\\left(\\frac{\\alpha}{2}\\right)$.',
      '$\\tan\\left(\\frac{\\alpha}{2}\\right) = \\frac{([[o.b2]] - [[o.b1]]) : 2}{[[o.L]]}$ liefert $\\alpha$ [[o.A]].')

V = []
for Lm, hj, hs, bs, d in G2.grid([61, 58, 64, 60], [9, 8, 10], [16, 15, 18, 17], [23, 20, 25, 22], [2, 1.5, 3], n=200):
    off = Lm / 2 - bs / 2 - d
    dh = hs - hj
    if off <= 0:
        continue
    al = deg(math.atan(dh / off))
    if Lm / 2 * sin(al) < dh:
        continue
    addmc(V, [w(al), w(deg(math.atan(hs / off))), w(deg(math.atan(dh / (Lm / 2 - bs / 2)))), w(90 - al)], Lm=Lm, hj=hj, hs=hs, bs=bs, d=dm(d))
G2.mc('klappbruecke-oeffnungswinkel', 'B_361', 'Sightseeing in London', 2, 3, TAGS + ['tangens'], V, 39, 'Sightseeing in London', C_TRIG,
      '''Bei einer Klappbrücke können die beiden Brückenarme des $[[o.Lm]]$ m langen Mittelteils hochgeklappt werden; jeder Arm ist halb so lang wie der Mittelteil. Die Gelenke liegen $[[o.hj]]$ m über der Wasseroberfläche. Ein $[[o.bs]]$ m breites und $[[o.hs]]$ m hohes Schiff fährt genau in der Flussmitte und soll so durchfahren, dass zwischen der Oberkante des Schiffs und jedem Brückenarm horizontal mindestens $[[o.d]]$ m Abstand bleiben.

Kreuzen Sie den Winkel $\\alpha$ an, um den jeder Brückenarm mindestens aus der Horizontalen hochgeklappt werden muss.''',
      'Auf der Höhe der Schiffsoberkante ($[[o.hs]] - [[o.hj]]$ m über dem Gelenk) darf der Arm horizontal höchstens bis $\\frac{[[o.Lm]]}{2} - \\frac{[[o.bs]]}{2} - [[o.d]]$ m vom Gelenk reichen.',
      '$\\tan(\\alpha) = \\frac{[[o.hs]] - [[o.hj]]}{[[o.Lm]] : 2 - [[o.bs]] : 2 - [[o.d]]}$ liefert [[o.A]].')

V = []
for rr, h in G2.grid([10, 8, 12, 15, 9, 11], [12, 10, 14, 16, 13, 11, 18], n=42):
    k = h - rr
    if not (0 < k < rr):
        continue
    sh = math.sqrt(rr * rr - k * k)
    al = math.acos(k / rr)
    tri = 0.5 * k * sh
    free = (rr * rr * al - k * sh) / (math.pi * rr * rr) * 100
    g1 = [u(tri, 'cm²'), u(k * sh, 'cm²'), u(0.5 * rr * sh, 'cm²')]
    g2 = [f'$\\approx {r(free, 1)}\\,\\%$', f'$\\approx {r((rr * rr * al) / (math.pi * rr * rr) * 100, 1)}\\,\\%$', f'$\\approx {r((2 * rr - h) / (2 * rr) * 100, 1)}\\,\\%$']
    addgap(V, g1, g2, rr=rr, h=h)
G2.gap('rohr-wasserstand-dreieck-freie-flaeche', 'B_178', 'Rohre', 3, 4, TAGS + ['kosinus', 'kreissegment', 'prozent'], V, 39, 'Rohre', C_TRIG,
       f'''Ein Rohr mit dem Innenradius $r = [[o.rr]]$ cm ist bis zur Höhe $h = [[o.h]]$ cm mit Wasser gefüllt. Im Querschnitt bilden der Mittelpunkt $M$, der Punkt der Wasseroberfläche senkrecht über $M$ und ein Randpunkt der Wasseroberfläche ein rechtwinkeliges Dreieck mit der Hypotenuse $r$; $\\alpha$ ist dessen Winkel bei $M$.

{GAPTXT}

Das Dreieck hat einen Flächeninhalt von **(1)**; von der Rohrquerschnittsfläche sind **(2)** frei.''',
       '$\\cos(\\alpha) = \\frac{h - r}{r}$. Die freie Fläche ist das Kreissegment über der Wasseroberfläche: Kreissektor mit Winkel $2\\alpha$ minus Dreieck aus $M$ und den beiden Randpunkten.',
       '(1) [[o.g1a]]; (2) [[o.g2a]]')
