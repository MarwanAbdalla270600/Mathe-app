"""Altmatura BHS – Teil A, Teilaufgaben ohne SRDP-Gegenstück: Vergnügungspark (2015-PT2), Gondelbahn auf den Untersberg (b, c),
Klimawandel und Ozon (b), Section-Control (c), Blutkreislauf (a, b), Batterien (a, b) (2016-PT1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, gauss, sci, r0, r1, r2, r3, r4

seed(41717)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def bcdf(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


# ---------------------------------------------------------------- Vergnügungspark (2015-PT2)
T = Alt('bhs-2015-PT2-A-vergnügungspark', 'vergnuegungspark-torbogen-festwagen-polynomgrad-kinoleinwand', 'Vergnügungspark: Festwagen unter dem Torbogen, Grad einer Polynomfunktion und Höhe einer Leinwand',
        ['teil a', 'quadratische-funktion', 'integral', 'polynomfunktion', 'trigonometrie'], grade=11, diff=2, schools=['BAFEP', 'HAK', 'HTL'])
T.context = 'Ein Torbogen am Eingang eines Vergnügungsparks wird durch den Graphen von $y = [[o.H]] - [[o.kx]]$ oberhalb der $x$-Achse beschrieben ($x$, $y$ in m; der ebene Boden liegt auf der $x$-Achse).'
T.mc('a1', ['A2 2.8', 'A4 4.8'], 'Ein [[o.h]] m hoher Festwagen soll durch den Torbogen geschoben werden; nach oben muss ein senkrechter Abstand von mindestens 10 cm bleiben. Wie breit darf der Festwagen höchstens sein, und wie viel Folie braucht man, um das Tor zu verschließen?',
     'Breite: $y = [[o.h]] + 0{,}1$ setzen und die beiden $x$-Werte bestimmen. Folie: Fläche zwischen Bogen und $x$-Achse.', '[[o.a1A]]')
T.mc('b1', 'A3 3.1', 'Ein Teilstück der Hochschaubahn wird durch eine Polynomfunktion modelliert, deren Graph [[o.feat]] hat. Welchen Grad muss die Polynomfunktion mindestens haben?',
     'Eine Polynomfunktion vom Grad $n$ hat höchstens $n - 1$ Extremstellen und höchstens $n - 2$ Wendestellen.', '[[o.b1A]]')
T.mc('c1', 'A2 2.12', 'Im Kino sitzt eine Person [[o.a]] m von der Leinwand entfernt. Der Höhenwinkel zum unteren Ende der Leinwand beträgt $\\alpha = [[o.al]]°$, zum oberen Ende $\\beta = [[o.be]]°$. Wie lautet eine Formel für die Höhe $h$ der Leinwand, und wie hoch ist sie?',
     'Beide Höhen über Augenhöhe mit dem Tangens berechnen und subtrahieren.', '[[o.c1A]]')
V = []
for (H, k), h, feat, (a, al, be) in grid([(9, 1), (8, 0.5), (6, 0.4), (7.5, 0.6), (10, 1.2)], [4, 3.5, 3, 4.5], [('3 lokale Extrempunkte', 4), ('2 lokale Extrempunkte und 1 Wendepunkt', 3), ('4 lokale Extrempunkte', 5), ('2 Wendepunkte', 4), ('3 Wendepunkte', 5)],
                                          [(12, 8, 25), (15, 6, 20), (10, 10, 30), (18, 5, 18), (14, 7, 24)]):
    if h + 0.1 >= H:
        continue
    b = 2 * math.sqrt((H - h - 0.1) / k)
    bw = 2 * math.sqrt((H - h) / k)
    r = math.sqrt(H / k)
    A = 4 / 3 * H * r
    hh = a * (math.tan(math.radians(be)) - math.tan(math.radians(al)))
    kx = 'x^2' if k == 1 else f'{dm(k)} x^2'
    deg = feat[1]
    o = dict(H=dm(H), kx=kx, h=de(h), feat=feat[0], a=a, al=al, be=be)
    o.update(four('a1', f'$b \\approx {r2(b)}$ m; Folie $\\approx {r2(A)}$ m²', [f'$b \\approx {r2(bw)}$ m; Folie $\\approx {r2(A)}$ m²', f'$b \\approx {r2(b / 2)}$ m; Folie $\\approx {r2(A)}$ m²',
                                                                              f'$b \\approx {r2(b)}$ m; Folie $\\approx {r2(A / 2)}$ m²', f'$b \\approx {r2(b)}$ m; Folie $\\approx {r2(2 * r * H)}$ m²']))
    o.update(four('b1', f'Grad {deg}', [f'Grad {deg - 1}', f'Grad {deg + 1}', f'Grad {deg - 2}', f'Grad {deg + 2}']))
    o.update(four('c1', f'$h = a \\cdot (\\tan(\\beta) - \\tan(\\alpha))$; $h \\approx {r2(hh)}$ m', [f'$h = a \\cdot \\tan(\\beta - \\alpha)$; $h \\approx {r2(a * math.tan(math.radians(be - al)))}$ m',
                                                                                              f'$h = a \\cdot (\\sin(\\beta) - \\sin(\\alpha))$; $h \\approx {r2(a * (math.sin(math.radians(be)) - math.sin(math.radians(al))))}$ m',
                                                                                              f'$h = \\frac{{a}}{{\\tan(\\beta) - \\tan(\\alpha)}}$; $h \\approx {r2(a / (math.tan(math.radians(be)) - math.tan(math.radians(al))))}$ m',
                                                                                              f'$h = a \\cdot (\\tan(\\beta) + \\tan(\\alpha))$; $h \\approx {r2(a * (math.tan(math.radians(be)) + math.tan(math.radians(al))))}$ m']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Gondelbahn auf den Untersberg (2016-PT1)
T = Alt('bhs-2016-PT1-A-gondelbahn auf den untersberg', 'gondelbahn-steigungswinkel-seil-parabel-gleichungssystem', 'Gondelbahn: Steigungswinkel eines Seilabschnitts und durchhängendes Seil als Parabel',
        ['teil a', 'steigungswinkel', 'trigonometrie', 'gleichungssystem', 'quadratische-funktion'], grade=11, diff=2)
T.context = 'Das Tragseil einer Gondelbahn verläuft von der Talstation $(0 \\mid [[o.y0]])$ über Stütze I $([[o.x1]] \\mid [[o.y1]])$ und Stütze II $([[o.x2]] \\mid [[o.y2]])$ zur Bergstation ($x$ … horizontaler Abstand von der Talstation in m, $y$ … Seehöhe in m).'
T.mc('b1', ['A2 2.12', 'A3 3.2'], 'Zwischen Stütze I und Stütze II wird der Seilverlauf als linear angenommen. Ist der Steigungswinkel in diesem Abschnitt kleiner als [[o.w]]°?',
     '$\\tan(\\varphi) = \\frac{\\Delta y}{\\Delta x}$.', '[[o.b1A]]')
T.mc('c1', 'A2 2.7', 'Zwischen Talstation und Stütze I hängt das Seil durch und wird durch $y = a x^2 + b x + c$ beschrieben; es verläuft außerdem durch $([[o.xm]] \\mid [[o.ym]])$. Welche Koeffizienten ergeben sich?',
     'Die drei Punkte einsetzen und das Gleichungssystem lösen.', '[[o.c1A]]')
V = []
for (y0, x1, y1, xm, ym), (dx, dy), w in grid([(456, 1385, 1148, 740, 740), (480, 1300, 1120, 700, 760), (520, 1450, 1210, 800, 820), (430, 1200, 1050, 600, 690), (500, 1350, 1180, 720, 790)],
                                             [(327, 234), (400, 260), (350, 310), (300, 280), (420, 300)], [30, 35, 40, 45]):
    x2, y2 = x1 + dx, y1 + dy
    phi = math.degrees(math.atan(dy / dx))
    if abs(phi - w) < 0.5:
        continue
    a, b, c = gauss([[0, 0, 1], [xm * xm, xm, 1], [x1 * x1, x1, 1]], [y0, ym, y1])
    if a <= 0:
        continue
    yes = phi < w
    o = dict(y0=y0, x1=eu(x1, 0), y1=eu(y1, 0), x2=eu(x2, 0), y2=eu(y2, 0), w=w, xm=xm, ym=ym)
    tx = lambda s, ang: f'{s}: Der Steigungswinkel beträgt rund {de(round(ang, 1))}°.'
    o.update(four('b1', tx('Ja' if yes else 'Nein', phi), [tx('Nein' if yes else 'Ja', phi), tx('Ja' if 90 - phi < w else 'Nein', 90 - phi), tx('Ja' if math.degrees(math.atan(y2 / x2)) < w else 'Nein', math.degrees(math.atan(y2 / x2))),
                                                         tx('Ja' if math.degrees(math.asin(min(1, dy / dx))) < w else 'Nein', math.degrees(math.asin(min(1, dy / dx))))]))
    fa = lambda v: dm(float(f'{v:.3g}'))
    cf = lambda A_, B_, C_: f'$a \\approx {fa(A_)}$; $b \\approx {fa(B_)}$; $c = {C_}$'
    a2, b2, c2 = gauss([[1, 0, 0], [1, xm, xm * xm], [1, x1, x1 * x1]], [y0, ym, y1])
    o.update(four('c1', cf(a, b, round(c)), [cf(a, b, ym), cf(-a, b + 2 * a * x1, round(c)), cf(a * 10, b / 10, round(c)), cf((y1 - y0) / x1 ** 2, 0, y0)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Klimawandel und Ozon (2016-PT1, b)
T = Alt('bhs-2016-PT1-A-klimawandel und ozon', 'ozon-prozentuelle-abnahme-halbwertszeit-deuten', 'Klimawandel und Ozon: jährliche prozentuelle Abnahme und Bedeutung einer Gleichung',
        ['teil a', 'exponentialfunktion', 'prozent', 'halbwertszeit', 'interpretation'], grade=11, diff=1)
T.context = 'Bei einer Messstation wird die Ozonmenge pro Quadratmeter näherungsweise durch $N(t) = N_0 \\cdot [[o.q]]^t$ beschrieben ($t$ … Zeit in Jahren, $N_0$ … Ozonmenge zur Zeit $t = 0$).'
T.mc('b1', 'A3 3.5', 'Um wie viel Prozent nimmt die Ozonmenge pro Quadratmeter jährlich ab?', 'Abnahme = $1 - q$.', '[[o.b1A]]')
T.mc('b2', ['A3 3.5', 'A2 2.10'], 'Die Gleichung $[[o.f]] = [[o.q]]^t$ wird gelöst. Was bedeutet die Lösung, und wie groß ist sie?', 'Die rechte Seite gibt den Anteil von $N_0$ an, der nach $t$ Jahren noch vorhanden ist.', '[[o.b2A]]')
V = []
for q, (f, ftxt) in grid([0.9917, 0.9905, 0.9932, 0.988, 0.985, 0.9895, 0.9941, 0.9868], [(0.5, 'auf die Hälfte'), (0.75, 'auf drei Viertel'), (0.9, 'auf 90 %'), (0.8, 'auf 80 %')]):
    t = math.log(f) / math.log(q)
    o = dict(q=dm(q), f=dm(f))
    o.update(four('b1', f'um {de(round((1 - q) * 100, 2))} %', [f'um {de(round(q * 100, 2))} %', f'um {de(round((1 - q) * 10, 3))} %', f'um {de(round((1 / q - 1) * 100, 3))} %', f'um {de(round((1 - q) * 1000, 1))} %']))
    o.update(four('b2', f'Nach rund {de(round(t, 1))} Jahren ist die Ozonmenge {ftxt} des Anfangswerts gesunken.', [f'Nach rund {de(round(t, 1))} Jahren ist die Ozonmenge um {de(round(f * 100))} % gesunken.',
                                                                                                         f'Nach rund {de(round(f / (1 - q), 1))} Jahren ist die Ozonmenge {ftxt} des Anfangswerts gesunken.', f'Nach rund {de(round(t, 1))} Jahren beträgt die Ozonmenge {de(f)} pro Quadratmeter.',
                                                                                                         f'Nach rund {de(round(math.log(1 - f) / math.log(q), 1))} Jahren ist die Ozonmenge {ftxt} des Anfangswerts gesunken.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Section-Control (2016-PT1, c)
T = Alt('bhs-2016-PT1-A-section control', 'section-control-lineare-abnahme-anfangsgeschwindigkeit', 'Section-Control: Anfangsgeschwindigkeit bei linear abnehmender Geschwindigkeit',
        ['teil a', 'bewegung', 'formel-aufstellen', 'flaeche-unter-kurve'], grade=11, diff=2)
T.context = 'Ein Fahrzeug fährt durch einen von einer Section-Control überwachten Abschnitt. Seine Geschwindigkeit nimmt dabei linear von $v_A$ auf $v_E$ ab. Fahrzeit $t$ und Weg $s$ sind bekannt.'
T.mc('c1', 'A2 2.6', 'Welche Formel gibt die Anfangsgeschwindigkeit $v_A$ an?', 'Der Weg ist die Fläche unter dem Geschwindigkeit-Zeit-Graphen (Trapez).', '[[o.c1A]]')
T.mc('c2', 'A2 2.6', 'Für den Abschnitt gilt $s = [[o.s]]$ km, $t = [[o.t]]$ min und $v_E = [[o.vE]]$ km/h. Wie groß ist $v_A$?', 'Einheiten anpassen: $t$ in Stunden.', '[[o.c2A]]')
V = []
for s, t, vE in grid([5, 6, 8, 10, 4.5, 7], [3, 4, 5, 6, 7, 8], [50, 60, 70, 80, 90]):
    th = t / 60
    vA = 2 * s / th - vE
    if not vE < vA < 160:
        continue
    o = dict(s=dm(s), t=t, vE=vE)
    o.update(four('c1', '$v_A = \\frac{2 s}{t} - v_E$', ['$v_A = \\frac{s}{t} - v_E$', '$v_A = \\frac{2 s}{t} + v_E$', '$v_A = \\frac{s}{2 t} - v_E$', '$v_A = 2 \\cdot (\\frac{s}{t} - v_E)$']))
    o.update(four('c2', f'$v_A \\approx {r1(vA)}$ km/h', [f'$v_A \\approx {r1(s / th - vE)}$ km/h' if s / th - vE > 0 else f'$v_A \\approx {r1(s / th)}$ km/h', f'$v_A \\approx {r1(2 * s / th + vE)}$ km/h', f'$v_A \\approx {r1(s / th)}$ km/h' if s / th - vE > 0 else f'$v_A \\approx {r1(vA + 10)}$ km/h',
                                                    f'$v_A \\approx {r1(2 * (s / th - vE))}$ km/h' if s / th > vE else f'$v_A \\approx {r1(vA - 10)}$ km/h']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Blutkreislauf (2016-PT1, a, b)
T = Alt('bhs-2016-PT1-A-blutkreislauf', 'blutkreislauf-blutzellen-pro-mm3-pumpleistung-linear', 'Blutkreislauf: Blutzellen pro Kubikmillimeter und lineare Abnahme der Pumpleistung',
        ['teil a', 'gleitkommazahl', 'einheiten', 'lineare-funktion', 'interpretation'], grade=10, diff=1)
T.context = 'Blut versorgt die Organe des menschlichen Körpers mit Sauerstoff. Das Herz pumpt das Blut in einem Kreislaufsystem durch den Körper.'
T.mc('a1', ['A1 1.2', 'A1 1.3'], 'Ein Erwachsener hat ca. [[o.L]] Liter Blut mit ca. $[[o.rb]]$ roten Blutkörperchen, $[[o.bp]]$ Blutplättchen und $[[o.wb]]$ weißen Blutkörperchen. Wie viele Blutzellen befinden sich insgesamt in 1 mm³ Blut?',
     '1 L = 1 dm³ = $10^6$ mm³.', '[[o.a1A]]')
T.mc('b1', 'A3 3.2', 'Die Pumpleistung des Herzens beträgt bei [[o.a1]]-Jährigen [[o.p1]] L/min und bei [[o.a2]]-Jährigen [[o.p2]] L/min und wird als linear angenommen. Wie lautet $P(x)$ ($x$ … Alter in Jahren), und was bedeutet die Steigung?',
     'Steigung aus zwei Punkten; Einheit der Steigung: L/min pro Jahr.', '[[o.b1A]]')
V = []
for (L, rb, bp, wb), (a1, p1, a2, p2) in grid([(5, (25, 12), (15, 11), (3, 10)), (6, (30, 12), (18, 11), (4, 10)), (4.5, (22, 12), (12, 11), (3, 10)), (5.5, (27, 12), (16, 11), (5, 10)), (5, (24, 12), (13, 11), (6, 10))],
                                              [(20, 5, 70, 2.5), (20, 6, 80, 3), (25, 5.5, 75, 3), (30, 5, 70, 3), (20, 5.2, 60, 3.6)]):
    tot = rb[0] * 10 ** rb[1] + bp[0] * 10 ** bp[1] + wb[0] * 10 ** wb[1]
    per = tot / (L * 1e6)
    k = (p2 - p1) / (a2 - a1)
    d = p1 - k * a1
    o = dict(L=de(L), rb=f'{rb[0]} \\cdot 10^{{{rb[1]}}}', bp=f'{bp[0]} \\cdot 10^{{{bp[1]}}}', wb=f'{wb[0]} \\cdot 10^{{{wb[1]}}}', a1=a1, p1=de(p1), a2=a2, p2=de(p2))
    o.update(four('a1', f'rund ${sci(per)}$', [f'rund ${sci(tot / (L * 1e3))}$', f'rund ${sci(tot / (L * 1e9))}$', f'rund ${sci(tot / L)}$', f'rund ${sci(rb[0] * 10 ** rb[1] / (L * 1e6))}$']))
    P = lambda kk, dd: f'$P(x) = {dm(round(kk, 3))} x + {dm(round(dd, 2))}$'
    o.update(four('b1', f'{P(k, d)}; pro Lebensjahr sinkt die Pumpleistung um {de(round(-k, 3))} L/min.', [f'{P(k, d)}; pro Lebensjahr sinkt die Pumpleistung um {de(round(-k * 100, 1))} %.', f'{P(k, d)}; pro L/min mehr Pumpleistung sinkt das Alter um {de(round(-k, 3))} Jahre.',
                                                                                                    f'{P(-k, p1 + k * a1)}; pro Lebensjahr steigt die Pumpleistung um {de(round(-k, 3))} L/min.', f'{P(k, p1)}; pro Lebensjahr sinkt die Pumpleistung um {de(round(-k, 3))} L/min.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Batterien (2016-PT1, a, b)
T = Alt('bhs-2016-PT1-A-batterien', 'batterien-stichprobe-binomial-erwartungswert-deuten', 'Batterien: defekte Batterien in einer Stichprobe und Bedeutung eines Erwartungswerts',
        ['teil a', 'binomialverteilung', 'erwartungswert', 'interpretation'], grade=11, diff=1)
T.context = 'Ein Unternehmen produziert Batterien; erfahrungsgemäß sind [[o.p]] % defekt.'
T.mc('a1', 'A5 5.5', 'Ein Händler entnimmt einer umfangreichen Lieferung eine Zufallsstichprobe von [[o.n]] Batterien. Mit welcher Wahrscheinlichkeit sind höchstens [[o.k]] davon defekt?', 'Binomialverteilung: $P(X \\leq [[o.k]])$.', '[[o.a1A]]')
T.mc('b1', 'A5 5.5', 'Batterien werden in [[o.m]]er-Packungen verpackt. Ein Einzelhändler erhält $a$ solcher Packungen; eine Batterie ist mit Wahrscheinlichkeit $p$ defekt. Was wird mit dem Ausdruck $[[o.expr]]$ berechnet?',
     'Erwartungswert der Binomialverteilung: $n \\cdot p$ mit $n$ = Anzahl aller Batterien.', '[[o.b1A]]')
V = []
for p, n, k, (m, kind) in grid([2, 3, 1.5, 4, 2.5], [40, 50, 30, 60], [1, 2, 3], [(4, 'E'), (6, 'E'), (4, 'G'), (8, 'E'), (6, 'G')]):
    pp = p / 100
    P = bcdf(n, pp, k)
    o = dict(p=de(p), n=n, k=k, m=m)
    o.update(four('a1', f'$\\approx {r4(P)}$', [f'$\\approx {r4(1 - P)}$', f'$\\approx {r4(bcdf(n, pp, k - 1))}$', f'$\\approx {r4(math.comb(n, k) * pp ** k * (1 - pp) ** (n - k))}$', f'$\\approx {r4(1 - bcdf(n, pp, k - 1))}$']))
    if kind == 'E':
        o['expr'] = f'{m} \\cdot a \\cdot p'
        ok = 'die erwartete Anzahl defekter Batterien in der gesamten Lieferung'
    else:
        o['expr'] = f'{m} \\cdot a \\cdot (1 - p)'
        ok = 'die erwartete Anzahl funktionsfähiger Batterien in der gesamten Lieferung'
    o.update(four('b1', ok[0].upper() + ok[1:] + '.', ['Die Wahrscheinlichkeit, dass alle Batterien der Lieferung defekt sind.', 'Die erwartete Anzahl defekter Packungen in der Lieferung.',
                                                                                    'Die Wahrscheinlichkeit, dass mindestens eine Batterie der Lieferung defekt ist.', 'Die erwartete Anzahl defekter Batterien in einer einzelnen Packung.']))
    V.append(o)
T.write(V)
