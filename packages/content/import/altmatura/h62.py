"""Altmatura BHS – Teil B 2021-PT3, Teile ohne SRDP-Gegenstück: Körpermaße HTL/BAfEP (a, c), Abfindung HAK/HUM (c, d),
Desinfektion BAfEP (a), Seifenkisten HTL (b1, c2, c3), Sinkgeschwindigkeit von Fässern HTL (a, b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, gauss

seed(32962)

T975 = {4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179}


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'


def eu_sci(v):
    e = int(math.floor(math.log10(v)))
    return f'{dm(round(v / 10 ** e, 3))} \\cdot 10^{{{e}}}'

# ---------------------------------------------------------------- Körpermaße (HTL, BAfEP)
T = Alt('bhs-2021-PT3-B-HTL-körpermaße', 'koerpermasse-stichprobe-vertrauensbereich-polynom-diskriminante', 'Körpermaße: Stichprobenkennzahlen, t-Vertrauensbereich, Polynom 3. Grades und Diskriminante',
        ['teil b', 'standardabweichung', 'konfidenzintervall', 't-verteilung', 'polynomfunktion', 'diskriminante'], grade=13, diff=2, mins=20, also=['bhs-2021-PT3-B-BAFEP-körpermaße'])
T.context = 'In einer Schule werden Körpermaße von Jugendlichen erhoben.'
T.mc('a1', ['B-HTL 5.3', 'B-BAFEP 5.1', 'A5 5.2'], 'Die Oberarmlängen von [[o.n]] Mädchen (in cm) sind: [[o.smp]]. Wie groß sind Stichprobenmittelwert $\\bar{x}$ und Stichprobenstandardabweichung $s_{n-1}$?', '$s_{n-1} = \\sqrt{\\frac{1}{n-1} \\sum (x_i - \\bar{x})^2}$', '[[o.a1A]]')
T.mc('a2', ['B-HTL 5.3', 'A5 5.6'], 'Die Oberarmlänge von Burschen ist annähernd normalverteilt. Eine Stichprobe von [[o.m]] Burschen ergibt $\\bar{x} = [[o.xb]]$ cm und $s_{n-1} = [[o.s]]$ cm. Welches ist der zweiseitige 95-%-Vertrauensbereich für den Erwartungswert?', '$\\bar{x} \\pm t_{n-1;\\,0{,}975} \\cdot \\frac{s}{\\sqrt{n}}$', '[[o.a2A]]')
T.mc('c2', ['B-HTL 3.3', 'B-BAFEP 4.1', 'A3 3.3'], 'Der Median des Körperfettanteils (in %) beträgt mit 10, 12, 14, 16 Jahren [[o.f]]. Er wird durch $f(t) = a t^3 + b t^2 + c t + d$ modelliert. Welche Koeffizienten hat $f$?', 'Gleichungssystem aus 4 Punkten', '[[o.c2A]]')
T.mc('c3', ['B-HTL 4.4', 'A4 4.4'], 'Eine Polynomfunktion 3. Grades $h$ hat 2 lokale Extremstellen. Welches Vorzeichen hat die Diskriminante der Gleichung $h\'(x) = 0$?', '$h\'$ ist quadratisch', '[[o.c3A]]')
V = []
for n, (m, xb, s), fv in grid([6, 7, 8, 5], [(9, 34.7, 0.4), (10, 35.2, 0.5), (8, 34.1, 0.6), (12, 35.8, 0.45)], [(18.9, 17.8, 14.1, 15.7), (19.4, 18.1, 15.0, 15.9), (18.2, 17.5, 14.6, 15.2), (20.1, 18.6, 15.3, 16.4), (19.0, 17.2, 14.4, 15.5)]):
    smp = [round(R.gauss(37, 0.7), 1) for _ in range(n)]
    x = sum(smp) / n
    sd = math.sqrt(sum((v - x) ** 2 for v in smp) / (n - 1))
    sdn = math.sqrt(sum((v - x) ** 2 for v in smp) / n)
    o = dict(n=n, smp=', '.join(de(v) for v in smp), m=m, xb=dm(xb), s=dm(s), f=', '.join(de(v) for v in fv))
    r = lambda a, b: f'$\\bar{{x}} \\approx {dm(round(a, 2))}$ cm, $s_{{n-1}} \\approx {dm(round(b, 3))}$ cm'
    o.update(four('a1', r(x, sd), [r(x, sdn), r(x, sd ** 2), r(sorted(smp)[n // 2], sd), r(x, sd / math.sqrt(n))]))
    t = T975[m - 1]
    h = t * s / math.sqrt(m)
    iv = lambda w: f'$\\lbrack {dm(round(xb - w, 2))};\\ {dm(round(xb + w, 2))} \\rbrack$'
    o.update(four('a2', iv(h), [iv(1.96 * s / math.sqrt(m)), iv(t * s), iv(T975[m] * s / math.sqrt(m) + 0.03), iv(t * s / m)]))
    co = gauss([[tt ** 3, tt * tt, tt, 1] for tt in (10, 12, 14, 16)], list(fv))
    cf = lambda a, b, c, d: f'$a \\approx {dm(round(a, 4))}$, $b \\approx {dm(round(b, 3))}$, $c \\approx {dm(round(c, 2))}$, $d \\approx {dm(round(d, 1))}$'
    o.update(four('c2', cf(*co), [cf(*[-v for v in co]), cf(co[3] / 1000, co[2] / 100, co[1], co[0]), cf(co[0] * 2, co[1], co[2], co[3]), cf(co[0], co[1], co[2], fv[0])]))
    o.update(four('c3', 'positiv, weil die quadratische Gleichung $h\'(x) = 0$ zwei verschiedene Lösungen haben muss',
                  ['negativ, weil $h$ zwei Extremstellen hat', 'null, weil Extremstellen doppelte Nullstellen von $h\'$ sind', 'positiv, weil $h$ drei Nullstellen haben muss', 'negativ, weil $h\'$ eine nach unten offene Parabel ist']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Abfindung (HAK, HUM)
T = Alt('bhs-2021-PT3-B-HAK-abfindung', 'abfindung-quartalsraten-restzahlung-letzte-tilgungszeile', 'Abfindung: Quartalsraten mit Restzahlung und letzte Zeile eines Tilgungsplans',
        ['teil b', 'rentenrechnung', 'aequivalenter-zinssatz', 'restzahlung', 'tilgungsplan'], grade=12, diff=3, mins=20, also=['bhs-2021-PT3-B-HUM-abfindung'])
T.context = 'Eine Abfindung von € [[o.P]] (fällig zum Zeitpunkt 0) wird durch Quartalsraten von je € [[o.r]] und eine Restzahlung ausgezahlt. Die erste Rate ist nach 1 Jahr fällig, der Zinssatz beträgt [[o.i]] % p.a.'
T.mc('c1', ['B-HAK 3.2', 'B-HUM 3.1'], 'Was bedeutet das Ergebnis der Berechnung $\\sqrt[4]{[[o.q]]} - 1 \\approx [[o.i4]]$?', 'Äquivalenter Zinssatz', '[[o.c1A]]')
T.mc('c2', ['B-HAK 3.3', 'B-HUM 3.2'], 'Wie viele volle Quartalsraten werden bezahlt, und wie hoch ist die Restzahlung 1 Quartal nach der letzten vollen Rate?', 'Barwert der Raten mit dem Quartalszinssatz; Restschuld aufzinsen', '[[o.c2A]]')
T.mc('d', ['B-HAK 3.4', 'B-HUM 3.3'], 'Die vorletzte Zeile (Jahr [[o.y]]) eines Tilgungsplans lautet: Zinsanteil € [[o.Z]], Tilgungsanteil € [[o.Tg]], Annuität € [[o.A]], Restschuld € [[o.Rs]]. Wie lautet die letzte Zeile (Zinsanteil, Tilgungsanteil, Annuität)?', 'Zinssatz $= \\frac{Z}{Rs + Tg}$', '[[o.dA]]')
V = []
for (P, r), i, (A, ii, Rs, y) in grid([(80000, 4000), (60000, 3000), (90000, 5000), (50000, 2500), (72000, 3600)], [2, 2.5, 1.5, 3], [(10000, 0.03, 966.95, 15), (8000, 0.025, 1520.4, 12), (12000, 0.04, 2310.75, 14), (6000, 0.035, 845.2, 10)]):
    q = 1 + i / 100
    q4 = q ** 0.25
    B = P * q4 ** 3
    n = 0
    while B * q4 >= r:
        B = B * q4 - r
        n += 1
    rest = B * q4
    R14 = (Rs + A) / (1 + ii)
    Z, Tg = round(R14 * ii, 2), round(A - R14 * ii, 2)
    R14 = Rs + Tg
    o = dict(P=et(P, 0), r=et(r, 0), i=de(i), q=dm(q), i4=dm(round(q4 - 1, 6)), y=y, Z=et(Z, 2), Tg=et(Tg, 2), A=et(A, 2), Rs=et(Rs, 2))
    o.update(four('c1', f'Der zu {de(i)} % p.a. äquivalente Quartalszinssatz beträgt rund {de(round((q4 - 1) * 100, 4))} %.',
                  [f'Der Quartalszinssatz beträgt {de(i / 4)} %.', f'Pro Quartal wächst die Schuld um {de(round((q4 - 1) * 100, 4))} € an.', f'Der effektive Jahreszinssatz beträgt rund {de(round((q4 - 1) * 100, 4))} %.', 'Es werden rund 0,5 % der Abfindung pro Quartal getilgt.']))
    c = lambda k, v: f'{k} volle Raten; Restzahlung {eur(v)}'
    o.update(four('c2', c(n, rest), [c(n + 1, rest), c(n, B), c(n, rest * q4), c(n - 1, rest + r)]))
    zl = round(Rs * ii, 2)
    d = lambda a, b, s: f'Zinsanteil {eur(a)}, Tilgungsanteil {eur(b)}, Annuität {eur(s)}'
    o.update(four('d', d(zl, Rs, Rs + zl), [d(zl, Rs, A), d(Z, Rs, Rs + Z), d(round(Rs * 0.05, 2), Rs, Rs + round(Rs * 0.05, 2)), d(zl, Rs - zl, Rs)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Desinfektion (BAfEP)
T = Alt('bhs-2021-PT3-B-BAFEP-desinfektion', 'desinfektion-heisswasser-exponentialfunktion-einwirkzeit', 'Desinfektion: Einwirkzeit bei heißem Wasser als Exponentialfunktion',
        ['teil b', 'exponentialfunktion', 'logarithmus', 'modell-pruefen'], grade=11, diff=2, mins=12)
T.context = 'Die benötigte Einwirkzeit (in s) zur Abtötung bestimmter Krankheitserreger hängt von der Wassertemperatur ab: [[o.tab]]. Sie wird durch $f(x) = c \\cdot a^x$ ($x$ in °C) beschrieben; $f$ soll bei [[o.x1]] °C und [[o.x2]] °C die Tabellenwerte annehmen.'
T.mc('a1', ['B-BAFEP 3.3', 'A3 3.3'], 'Welche Gleichung hat $f$?', '$a^{[[o.dx]]} = \\frac{f([[o.x2]])}{f([[o.x1]])}$', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 3.3', 'A3 3.3'], 'Stimmt der Funktionswert bei [[o.x3]] °C mit dem Tabellenwert überein, und bei welcher Temperatur beträgt die Einwirkzeit [[o.mn]] Minuten?', '$f(x) = [[o.sec]]$ mit Logarithmus lösen', '[[o.a2A]]')
V = []
for (x1, y1, fac), y3d, mn in grid([(70, 30000, 10), (65, 24000, 8), (60, 50000, 10), (70, 18000, 6), (75, 40000, 12)], [1, 1.2, 0.8], [10, 5, 2, 20, 15]):
    x2, x3 = x1 + 10, x1 + 20
    y2 = y1 / fac
    y3 = round(y2 / fac * y3d)
    a = (1 / fac) ** 0.1
    c = y1 / a ** x1
    sec = mn * 60
    xs = x1 + math.log(sec / y1) / math.log(a)
    if not x1 - 5 < xs < x3 + 15:
        continue
    o = dict(tab=f'{x1} °C: {et(y1, 0)}; {x2} °C: {et(round(y2), 0)}; {x3} °C: {et(y3, 0)}', x1=x1, x2=x2, x3=x3, dx=10, mn=mn, sec=sec)
    fx = lambda cc, aa: f'$f(x) = {eu_sci(cc)} \\cdot {dm(round(aa, 4))}^x$'
    o.update(four('a1', fx(c, a), [fx(c, 1 / a), fx(y1, a), fx(c, 1 - 1 / fac), fx(c * 10, a)]))
    f3 = c * a ** x3
    same = abs(f3 - y3) < 1
    v = 'stimmt überein' if same else f'stimmt nicht überein ($f({x3}) \\approx {dm(round(f3))}$)'
    vn = f'stimmt nicht überein ($f({x3}) \\approx {dm(round(f3 * 1.3))}$)' if same else 'stimmt überein'
    tt = lambda val: f'rund {de(round(val, 1))} °C'
    o.update(four('a2', f'{v}; {tt(xs)}', [f'{vn}; {tt(xs)}', f'{v}; {tt(x1 + math.log(mn / y1) / math.log(a))}', f'{v}; {tt(x1 + math.log(y1 / sec) / math.log(a))}', f'{v}; {tt(xs + 10)}']))
    V.append(o)

T.write(V)

# ---------------------------------------------------------------- Seifenkisten (HTL)
T = Alt('bhs-2021-PT3-B-HTL-seifenkisten', 'seifenkiste-raddrehzahl-logarithmusfunktion-steigungswinkel', 'Seifenkisten: Drehzahl eines Rades und Logarithmusfunktion mit Steigungswinkel',
        ['teil b', 'kreisumfang', 'einheiten', 'logarithmusfunktion', 'steigungswinkel'], grade=12, diff=2, mins=12)
T.context = 'Seifenkisten sind einfache Fahrzeuge ohne Motor.'
T.mc('b1', ['B-HTL 2.1', 'A1 1.4'], 'Ein Rad hat einen Außendurchmesser von [[o.d]] cm. Die Seifenkiste fährt mit [[o.v]] km/h. Wie viele Umdrehungen pro Minute macht das Rad?', 'Weg pro Minute durch Umfang', '[[o.b1A]]')
T.mc('c2', ['B-HTL 4.1', 'A3 3.3'], 'Die untere Begrenzungslinie der bemalten Seitenfläche wird durch $g(x) = a \\cdot \\ln(x)$ beschrieben ($x$, $g(x)$ in dm); es gilt $g([[o.x0]]) = [[o.y0]]$. Wie groß ist $a$, und an welcher Stelle hat $g$ den Steigungswinkel $[[o.w]]°$?', '$g\'(x) = \\frac{a}{x} = \\tan([[o.w]]°)$', '[[o.c2A]]')
V = []
for (d, v), (x0, y0), w in grid([(45, 36), (40, 30), (50, 45), (36, 25), (42, 40)], [(5, 1.3), (6, 1.5), (4, 1.2), (8, 1.8)], [30, 20, 25, 35, 15]):
    rpm = v * 1000 / 60 / (d / 100 * math.pi)
    a = y0 / math.log(x0)
    xw = a / math.tan(math.radians(w))
    if xw < 0.3:
        continue
    o = dict(d=d, v=v, x0=x0, y0=dm(y0), w=w)
    u = lambda val: f'rund ${dm(round(val, 1))}$ Umdrehungen pro Minute'
    o.update(four('b1', u(rpm), [u(rpm / 2), u(rpm * 2), u(v / 3.6 * 60 / (d / 100 * math.pi)), u(v * 1000 / 60 / (d / 100))]))
    r = lambda aa, xx: f'$a \\approx {dm(round(aa, 4))}$; an der Stelle $x \\approx {dm(round(xx, 3))}$'
    o.update(four('c2', r(a, xw), [r(a, a * math.tan(math.radians(w))), r(y0 * math.log(x0), xw), r(a, a / math.radians(w)), r(y0 / x0, xw)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sinkgeschwindigkeit von Fässern (HTL)
T = Alt('bhs-2021-PT3-B-HTL-sinkgeschwindigkeit von fässern', 'faesser-sinkgeschwindigkeit-dgl-aufstellen-inhomogen-loesen', 'Sinkgeschwindigkeit von Fässern: Differenzialgleichung aufstellen und inhomogen lösen',
        ['teil b', 'differenzialgleichung', 'trennen-der-variablen', 'inhomogene-dgl'], grade=13, diff=2, mins=12)
T.context = 'Über Jahre hinweg wurden Fässer mit Problemstoffen illegal im Meer versenkt.'
T.mc('a1', ['B-HTL 4.6', 'A4 4.8'], 'Die momentane Änderungsrate der Sinkgeschwindigkeit $v_S$ ist direkt proportional zur Differenz zwischen der Endgeschwindigkeit $S$ und der aktuellen Sinkgeschwindigkeit (Proportionalitätsfaktor $k$). Welche Gleichung beschreibt das?', 'Änderungsrate $= k \\cdot$ Differenz', '[[o.a1A]]')
T.mc('b2', ['B-HTL 4.6'], 'Für bestimmte Fässer gilt $\\frac{dv}{dt} + [[o.k]] \\cdot v = [[o.c]]$ ($t$ in s, $v$ in m/s). Die homogene Lösung ist $v_h(t) = C \\cdot e^{-[[o.k]] t}$. Wie lautet die allgemeine Lösung der inhomogenen Gleichung?', 'Konstante partikuläre Lösung: $v_p = \\frac{[[o.c]]}{[[o.k]]}$', '[[o.b2A]]')
V = []
for k, c in grid([0.25, 0.2, 0.5, 0.4, 0.125, 0.8], [2, 3, 1.5, 4, 2.5]):
    o = dict(k=dm(k), c=dm(c))
    d = lambda s: f'$\\frac{{dv_S}}{{dt}} = {s}$'
    o.update(four('a1', d('k \\cdot (S - v_S)'), [d('k \\cdot S - v_S'), d('S - k \\cdot v_S'), d('\\frac{k}{S - v_S}'), d('S - \\frac{k}{v_S}')]))
    g = lambda p: f'$v(t) = C \\cdot e^{{-{dm(k)} t}} + {dm(round(p, 3))}$'
    o.update(four('b2', g(c / k), [g(c * k), g(c), f'$v(t) = C \\cdot e^{{-{dm(k)} t}} \\cdot {dm(round(c / k, 3))}$', g(k / c)]))
    V.append(o)
T.write(V)
