"""Altmatura AHS, Haupttermin 2025 – Teil 2 (Aufgaben 25–28). Zeichen- und Grafikteile sind weggelassen."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2501)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def clock(h):
    m = round(h * 60)
    return f'{m // 60:02d}:{m % 60:02d}'


# ---------------------------------------------------------------- 25 Garten
T = Alt('ahs-2025-PT1-2-25', 'garten', 'Garten', ['typ 2', 'quadratische-funktion', 'parameter', 'integral', 'logistisches-wachstum', 'grenzwert'],
        grade=12, diff=2, mins=15)
T.gap('a1', 'FA 1.7',
      'Ein Blumenbeet wird von drei geradlinigen Seiten und dem Graphen von $f(x) = a \\cdot x^2 + b$ mit $-3 \\le x \\le 3$ begrenzt ($x$ und $f(x)$ in m). '
      'Es gilt $f(0) = [[o.y0]]$ und $f(-3) = f(3) = [[o.y1]]$.\n\n'
      f'{GT} Für den Parameter $a$ gilt **(1)**; für den Parameter $b$ gilt **(2)**.',
      '$b = f(0)$; $a$ folgt aus $f(3) = 9a + b$.', '$b = [[o.y0]]$, $a = \\frac{[[o.y1]] - [[o.y0]]}{9} \\approx [[o.av]]$')
T.mc('a2', 'AN 4.3',
     'Das Beet (zwischen $x$-Achse und Graph von $f$, $-3 \\le x \\le 3$) wird in ein flächengleiches Rechteck mit der Länge 6 m und der Breite $c$ umgestaltet. '
     'Mit welcher Formel berechnet man $c$?',
     'Flächeninhalt des Beets = $6 \\cdot c$.', '$6c = \\int_{-3}^{3} f(x)\\,\\mathrm{d}x \\Rightarrow c = \\frac{1}{6}\\int_{-3}^{3} f(x)\\,\\mathrm{d}x$')
T.mc('b1', 'FA 5.2',
     'Die Höhe einer Fichte wird durch $h(t) = \\frac{[[o.S]]}{1 + 7 \\cdot e^{-[[o.k]] \\cdot t}} - [[o.d]]$ modelliert ($t$ in Jahren, $h(t)$ in m). '
     'Für unbeschränkt wachsende $t$ nähert sich die Höhe dem Wert $G$. Wie groß ist $G$?',
     'Für $t \\to \\infty$ geht $e^{-kt}$ gegen 0.', '$G = \\frac{[[o.S]]}{1 + 0} - [[o.d]] = [[o.G]]$ m')
V = []
for (y0, y1), S, k, d in grid([(y0, y1) for y0 in (1, 1.5, 2, 2.5, 3, 4) for y1 in (0, 0.5, 4, 6, 9, 12, 14) if y1 != y0], [30, 32, 35, 38, 40], [0.05, 0.06, 0.07, 0.08], [2, 3, 4, 5]):
    a = (y1 - y0) / 9
    if abs(a - 1) < 0.05 or abs(a) < 0.03:
        continue
    V.append(dict(y0=dm(y0), y1=dm(y1), av=dm(round(a, 3)),
                  a1g1a=['$a < 0$', '$0 < a < 1$', '$a > 1$'][(a > 0) + (a > 1)],
                  a1g1b=['$a < 0$', '$0 < a < 1$', '$a > 1$'][((a > 0) + (a > 1) + 1) % 3],
                  a1g1c=['$a < 0$', '$0 < a < 1$', '$a > 1$'][((a > 0) + (a > 1) + 2) % 3],
                  a1g2a='$b > 0$', a1g2b='$b = 0$', a1g2c='$b < 0$',
                  a2A='$c = \\frac{1}{6} \\cdot \\int_{-3}^{3} f(x)\\,\\mathrm{d}x$', a2B='$c = \\int_{-3}^{3} f(x)\\,\\mathrm{d}x$',
                  a2C='$c = 6 \\cdot \\int_{-3}^{3} f(x)\\,\\mathrm{d}x$', a2D='$c = \\frac{1}{6} \\cdot \\int_{0}^{3} f(x)\\,\\mathrm{d}x$',
                  S=S, k=dm(k), d=d, G=S - d,
                  b1A=f'{S - d} m', b1B=f'{S} m', b1C=f'{de(round(S / 8 - d, 3))} m', b1D=f'{de(round(S / 7 - d, 3))} m'))
T.write(V)

# ---------------------------------------------------------------- 26 Wirkstoffe
T = Alt('ahs-2025-PT1-2-26', 'wirkstoffe', 'Wirkstoffe', ['typ 2', 'tangente', 'ableitung', 'binomialverteilung', 'unabhaengigkeit'],
        grade=12, diff=3, mins=20)
T.mc('b1', 'AN 3.3',
     'Die Menge eines Wirkstoffs im Körper wird durch $m(t) = [[o.c]] \\cdot t \\cdot e^{-[[o.k]] \\cdot t}$ beschrieben ($t$ in min, $m(t)$ in mg). '
     'Ab $t = [[o.t0]]$ wird sie durch eine lineare Funktion $f$ beschrieben, die an der Stelle $t = [[o.t0]]$ denselben Funktionswert und dieselbe Steigung wie $m$ hat. '
     'Welche Funktionsgleichung hat $f$ (Koeffizienten gerundet)?',
     '$f$ ist die Tangente an $m$ an der Stelle $t_0$: $f(t) = m\'(t_0) \\cdot (t - t_0) + m(t_0)$.',
     '$m([[o.t0]]) \\approx [[o.mv]]$, $m\'(t) = [[o.c]] \\cdot e^{-[[o.k]] t} \\cdot (1 - [[o.k]] t)$, $m\'([[o.t0]]) \\approx [[o.sv]]$. '
     'Damit gilt $f(t)$ = [[o.b1A]].')
T.mc('c1', 'WS 3.2',
     'Bei einem Wirkstoff tritt mit einer Wahrscheinlichkeit von [[o.p]] % Übelkeit auf. Es werden $n$ Personen zufällig ausgewählt (Anzahl mit Übelkeit binomialverteilt). '
     'Was beschreibt die Lösung der Ungleichung $1 - [[o.q]]^n \\ge [[o.g]]$ im Sachzusammenhang?',
     '$[[o.q]]^n$ ist die Wahrscheinlichkeit, dass bei keiner Person Übelkeit auftritt.',
     '$1 - [[o.q]]^n$ ist die Wahrscheinlichkeit, dass bei mindestens einer von $n$ Personen Übelkeit auftritt. Gesucht sind die $n$, für die diese mindestens [[o.gp]] % beträgt.')
T.mc('c2', 'WS 2.3',
     'Müdigkeit tritt mit der Wahrscheinlichkeit $a$ auf, unabhängig von der Übelkeit (Wahrscheinlichkeit [[o.p]] %). Die Wahrscheinlichkeit, dass beide Nebenwirkungen auftreten, '
     'beträgt $[[o.both]]$. Wie groß ist $a$?', 'Unabhängig: $P(M \\cap U) = P(M) \\cdot P(U)$.',
     '$a \\cdot [[o.pq]] = [[o.both]] \\Rightarrow a = [[o.av]]$')
V = []
for c, k, t0, p, g, a in grid([0.9, 1.019, 1.1, 1.2], [0.02, 0.025, 0.03], [180, 200, 240, 300], [8, 10, 12, 14, 15], [0.8, 0.9, 0.95], [0.05, 0.06, 0.08, 0.09, 0.12]):
    m = c * t0 * math.exp(-k * t0)
    s = c * math.exp(-k * t0) * (1 - k * t0)
    d = m - s * t0
    lin = lambda kk, dd: f'${dm(round(kk, 4))} \\cdot t {"+" if dd >= 0 else "-"} {dm(abs(round(dd, 2)))}$'
    q = 1 - p / 100
    both = round(a * p / 100, 4)
    V.append(dict(c=dm(c), k=dm(k), t0=t0, mv=dm(round(m, 2)), sv=dm(round(s, 4)),
                  b1A=lin(s, d), b1B=lin(s, m), b1C=lin(m / t0, 0), b1D=lin(-s, m + s * t0),
                  p=p, q=dm(q), g=dm(g), gp=round(g * 100),
                  c1A=f'Alle Stichprobengrößen $n$, bei denen mit einer Wahrscheinlichkeit von mindestens {round(g * 100)} % bei mindestens einer Person Übelkeit auftritt.',
                  c1B=f'Alle Stichprobengrößen $n$, bei denen mit einer Wahrscheinlichkeit von mindestens {round(g * 100)} % bei keiner Person Übelkeit auftritt.',
                  c1C=f'Alle Stichprobengrößen $n$, bei denen mit einer Wahrscheinlichkeit von mindestens {round(g * 100)} % bei genau einer Person Übelkeit auftritt.',
                  c1D=f'Alle Stichprobengrößen $n$, bei denen mit einer Wahrscheinlichkeit von mindestens {round(g * 100)} % bei allen Personen Übelkeit auftritt.',
                  pq=dm(p / 100), both=dm(both), av=dm(a),
                  c2A=f'${dm(a)}$', c2B=f'${dm(round(both + p / 100, 4))}$', c2C=f'${dm(round(both * p / 100, 6))}$', c2D=f'${dm(round(1 - a, 2))}$'))
T.write(V)

# ---------------------------------------------------------------- 27 Mount-Everest-Marathon
T = Alt('ahs-2025-PT1-2-27', 'mount-everest-marathon', 'Mount-Everest-Marathon', ['typ 2', 'steigung', 'trigonometrie', 'exponentielle-abnahme', 'potenz', 'indirekte-proportionalitaet'],
        grade=11, diff=3, mins=20)
T.mc('a1', 'AG 4.1', 'Die Landebahn eines Flughafens hat eine konstante Steigung von [[o.s]] % und überwindet einen Höhenunterschied von [[o.H]] m. Wie lang ist die (schräge) Landebahn?',
     'Steigung = $\\tan(\\alpha)$; die Landebahn ist die Hypotenuse.',
     '$\\alpha = \\arctan([[o.sq]]) \\approx [[o.al]]°$, Länge $= \\frac{[[o.H]]}{\\sin(\\alpha)} \\approx [[o.a1A]]$',
     mist=[('B', 'Die waagrechte Länge berechnet.', 'Gefragt ist die Länge der schrägen Bahn (Hypotenuse).')])
T.mc('a2', 'FA 5.3',
     'Der Luftdruck nimmt mit der Höhe exponentiell ab: pro [[o.dh]] m Höhenzunahme um 1 %. Am Flughafen (2860 m) beträgt er [[o.p0]] hPa. '
     'Wie groß ist er im Basislager auf 5364 m?', 'Höhenunterschied in [[o.dh]]-m-Schritte umrechnen: Faktor $0{,}99$ pro Schritt.',
     '$[[o.p0]] \\cdot 0{,}99^{\\frac{2504}{[[o.dh]]}} \\approx [[o.a2A]]$')
T.mc('b1', 'FA 5.1',
     'Für die erwartete Gesamtlaufzeit gilt $t_3 = t_1 \\cdot \\left(\\frac{42{,}195}{17{,}3}\\right)^k$ ($t_1$ … Laufzeit bis zum Streckenpunkt nach 17,3 km in h). '
     'Eine Läuferin mit $k = [[o.k]]$ startet um 07:00 Uhr und erreicht diesen Streckenpunkt um [[o.c1]] Uhr. Wann erreicht sie gemäß Modell das Ziel?',
     '$t_1$ in Stunden umrechnen, $t_3$ berechnen und zur Startzeit addieren.', '$t_1 = [[o.t1]]$ h, $t_3 \\approx [[o.t3]]$ h, Ankunft um rund [[o.b1A]] Uhr.')
T.gap('c1', 'AG 2.1',
      'Die Pace $c$ (in min/km) gibt an, wie viele Minuten pro Kilometer benötigt werden; $v$ ist die Durchschnittsgeschwindigkeit in km/h.\n\n'
      f'{GT} Die Pace kann mit **(1)** berechnet werden und wird bei doppelter Durchschnittsgeschwindigkeit **(2)**.',
      'Eine Stunde hat 60 Minuten; in dieser Zeit legt man $v$ km zurück.', '$c = \\frac{60}{v}$; $c$ ist indirekt proportional zu $v$, also halbiert.')
V = []
for (s, H), dh, p0, k, m1 in grid([(s, H) for s in (8, 10, 11.7, 12, 14) for H in (45, 52, 61, 70)], [75, 80, 85, 90], [700, 705, 708, 712, 716], [1.05, 1.073, 1.09, 1.1], [75, 80, 85, 90, 95, 100, 105]):
    al = math.atan(s / 100)
    L, hor = H / math.sin(al), H / math.tan(al)
    p = p0 * 0.99 ** (2504 / dh)
    t1 = m1 / 60
    t3 = t1 * (42.195 / 17.3) ** k
    V.append(dict(s=de(s), sq=dm(s / 100), H=H, al=dm(round(math.degrees(al), 2)),
                  a1A=f'{de(round(L, 1))} m', a1B=f'{de(round(hor, 1))} m', a1C=f'{de(round(H * 100 / s / 10, 1))} m', a1D=f'{de(round(H / math.sin(math.radians(s)), 1))} m',
                  dh=dh, p0=p0, a2A=f'{de(round(p, 1))} hPa', a2B=f'{de(round(p0 * (1 - 0.01 * 2504 / dh), 1))} hPa',
                  a2C=f'{de(round(p0 * 0.99 ** (5364 / dh), 1))} hPa', a2D=f'{de(round(p0 - 2504 / dh, 1))} hPa',
                  k=dm(k), c1=clock(7 + t1), t1=dm(round(t1, 4)), t3=dm(round(t3, 4)),
                  b1A=clock(7 + t3), b1B=clock(7 + t1 * 42.195 / 17.3), b1C=clock(t3), b1D=clock(7 + t1 * (42.195 / 17.3) ** (k + 0.3)),
                  c1g1a='$c = \\frac{60}{v}$', c1g1b='$c = \\frac{1}{v}$', c1g1c='$c = \\frac{3{,}6}{v}$',
                  c1g2a='halbiert', c1g2b='verdoppelt', c1g2c='vervierfacht'))
T.write(V)

# ---------------------------------------------------------------- 28 Schokolade
T = Alt('ahs-2025-PT1-2-28', 'schokolade', 'Schokolade', ['typ 2', 'gleichungssystem', 'mischung', 'mittlere-aenderungsrate', 'extremstelle'],
        grade=12, diff=3, mins=20)
T.context = ('Eine neue Schokoladesorte besteht aus Vollmilchschokolade und weißer Schokolade. Je 100 g enthalten:\n\n'
             '| | Zucker | Kakao | Milchpulver | Sonstiges |\n|---|---|---|---|---|\n'
             '| Vollmilchschokolade | [[o.zv]] g | [[o.kv]] g | [[o.mv]] g | 2 g |\n| weiße Schokolade | [[o.zw]] g | [[o.kw]] g | [[o.mw]] g | 2 g |\n\n'
             'Für eine [[o.M]]-g-Tafel braucht man $v$ Gramm Vollmilchschokolade und $w$ Gramm weiße Schokolade; der Kakaoanteil der Tafel beträgt [[o.q]] %.')
T.mc('a1', 'AG 2.5', 'Wie groß sind $v$ und $w$?', 'Zwei Gleichungen: Gesamtmasse und Kakaomasse.',
     'I: $v + w = [[o.M]]$, II: $[[o.kvq]] v + [[o.kwq]] w = [[o.kakao]]$. Lösung: [[o.a1A]].')
T.mc('a2', 'AG 2.1', 'Für 1 kg Milchpulver braucht man 7 Liter Milch. Wie viele Liter Milch braucht man für das Milchpulver einer Tafel?',
     'Milchpulver der Tafel aus $v$ und $w$ berechnen, dann mit 7 L/kg multiplizieren.',
     'Milchpulver $= [[o.mvq]] \\cdot v + [[o.mwq]] \\cdot w \\approx [[o.mp]]$ g, Milch $\\approx [[o.a2A]]$')
T.mc('b1', 'AN 1.3',
     'Die Temperatur der Schokolade in einer Maschine wird durch $T(t) = -\\frac{304}{27} t^5 + \\frac{392}{27} t^4 + \\frac{1100}{27} t^3 - 62 t^2 + 45$ mit $0 \\le t \\le 1{,}5$ '
     'beschrieben ($t$ in h, $T(t)$ in °C). Bis zum Zeitpunkt $t_1$ nimmt die Temperatur ab, danach zu. Wie groß ist die mittlere Änderungsrate im Intervall $[0; t_1]$ in °C/min?',
     '$t_1$ ist die Minimumstelle ($T\'(t) = 0$); Zeit in Minuten umrechnen.',
     '$t_1 \\approx [[o.t1]]$ h, $T(t_1) \\approx [[o.Tt1]]$ °C, mittlere Änderungsrate $\\frac{T(t_1) - 45}{60 \\cdot t_1} \\approx [[o.b1A]]$')
V = []


def T5(t):
    return -304 / 27 * t ** 5 + 392 / 27 * t ** 4 + 1100 / 27 * t ** 3 - 62 * t * t + 45


def dT(t):
    return -1520 / 27 * t ** 4 + 1568 / 27 * t ** 3 + 3300 / 27 * t * t - 124 * t


lo, hi = 0.2, 1.4
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if dT(mid) < 0 else (lo, mid)
t1 = lo
rate = (T5(t1) - 45) / (60 * t1)
for M, q, (zv, kv, mv, zw, kw, mw) in grid([200, 250, 300, 400], [32, 33, 35, 36, 38, 40], [(35, 42, 21, 38, 30, 30), (36, 44, 18, 40, 28, 30), (34, 45, 19, 37, 31, 30), (35, 40, 23, 39, 29, 30)]):
    if not kw < q < kv:
        continue
    v = M * (q - kw) / (kv - kw)
    w = M - v
    mp = mv / 100 * v + mw / 100 * w
    V.append(dict(M=M, q=q, zv=zv, kv=kv, mv=mv, zw=zw, kw=kw, mw=mw, kvq=dm(kv / 100), kwq=dm(kw / 100), kakao=dm(round(M * q / 100, 2)),
                  mvq=dm(mv / 100), mwq=dm(mw / 100), mp=dm(round(mp, 1)),
                  a1A=f'$v \\approx {dm(round(v, 1))}$ g, $w \\approx {dm(round(w, 1))}$ g', a1B=f'$v \\approx {dm(round(w, 1))}$ g, $w \\approx {dm(round(v, 1))}$ g',
                  a1C=f'$v = {dm(M / 2)}$ g, $w = {dm(M / 2)}$ g', a1D=f'$v \\approx {dm(round(M * q / kv, 1))}$ g, $w \\approx {dm(round(M - M * q / kv, 1))}$ g',
                  a2A=f'{de(round(mp * 7 / 1000, 3))} L', a2B=f'{de(round(mp * 7 / 100, 3))} L', a2C=f'{de(round(M * 7 / 1000, 3))} L',
                  a2D=f'{de(round(mp / 7 / 1000, 4))} L',
                  t1=dm(round(t1, 4)), Tt1=dm(round(T5(t1), 2)),
                  b1A=f'{de(round(rate, 3))} °C/min', b1B=f'{de(round(rate * 60, 2))} °C/min', b1C=f'{de(round(-rate, 3))} °C/min',
                  b1D=f'{de(round((T5(1.5) - 45) / 90, 3))} °C/min'))
T.write(V)
