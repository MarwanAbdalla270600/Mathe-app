"""Altmatura BHS – Teil B 2022-PT1, Teile ohne SRDP-Gegenstück: Lärm BAfEP (b), Wasser BAfEP (a, b, c), Autokauf HAK/HUM (b, c, d)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, linreg

seed(33164)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Lärm (BAfEP)
T = Alt('bhs-2022-PT1-B-BAFEP-lärm', 'laerm-schallpegel-logarithmus-entfernung-umformfehler', 'Lärm: Schallpegel mit dem Zehnerlogarithmus, Entfernung berechnen und Behauptungen prüfen',
        ['teil b', 'logarithmus', 'logarithmusfunktion', 'gleichung-loesen', 'argumentieren'], grade=11, diff=2, mins=12)
T.context = 'Der Schallpegel eines Lautsprechers in Abhängigkeit von der Entfernung $r$ (in m) wird durch $L(r) = [[o.L0]] - 20 \\cdot \\lg(r)$ mit $r \\geq 1$ beschrieben ($L(r)$ in dB).'
T.mc('b2', ['B-BAFEP 3.3', 'A3 3.3'], 'In welcher Entfernung beträgt der Schallpegel [[o.Lz]] dB?', '$\\lg(r) = \\frac{[[o.L0]] - [[o.Lz]]}{20}$', '[[o.b2A]]')
T.mc('b3', ['B-BAFEP 3.3', 'A3 3.3'], 'Jemand behauptet: „Wenn ich meine Entfernung von [[o.r1]] m auf [[o.r2]] m vergrößere, sinkt der Schallpegel auf die Hälfte.“ Was stimmt?', '$L([[o.r1]])$ und $L([[o.r2]])$ vergleichen', '[[o.b3A]]')
T.mc('b4', ['B-BAFEP 3.3', 'A1 1.2'], 'Beim Umformen nach $r$ schreibt jemand: $\\frac{L - [[o.L0]]}{-20} = \\lg(r) \\Rightarrow e^{\\frac{L - [[o.L0]]}{-20}} = r$. Welcher Fehler wurde gemacht?', '$\\lg$ ist der Logarithmus zur Basis 10', '[[o.b4A]]')
V = []
for L0, Lz, r1 in grid([110, 100, 105, 95, 120], [75, 70, 80, 65, 60], [10, 5, 8, 4]):
    if Lz >= L0 - 10:
        continue
    r = 10 ** ((L0 - Lz) / 20)
    r2 = 2 * r1
    l1, l2 = L0 - 20 * math.log10(r1), L0 - 20 * math.log10(r2)
    o = dict(L0=L0, Lz=Lz, r1=r1, r2=r2)
    m = lambda v: f'rund ${dm(round(v, 1))}$ m'
    o.update(four('b2', m(r), [m(math.exp((L0 - Lz) / 20)), m((L0 - Lz) / 20), m(10 ** (Lz / 20)), m(10 ** ((L0 - Lz) / 40))]))
    o.update(four('b3', f'Die Behauptung ist falsch: $L({r1}) \\approx {dm(round(l1, 1))}$ dB, $L({r2}) \\approx {dm(round(l2, 1))}$ dB; der Pegel sinkt nur um rund $6$ dB.',
                  [f'Die Behauptung ist richtig, weil $\\lg({r2}) = 2 \\cdot \\lg({r1})$ gilt.', f'Die Behauptung ist richtig: Der Pegel sinkt von ${dm(round(l1, 1))}$ dB auf ${dm(round(l1 / 2, 1))}$ dB.',
                   f'Die Behauptung ist falsch: Der Pegel sinkt um $20$ dB.', f'Die Behauptung ist falsch: Der Pegel steigt, weil $\\lg$ eine steigende Funktion ist.']))
    o.update(four('b4', 'Statt mit der Basis $e$ hätte mit der Basis $10$ potenziert werden müssen: $r = 10^{\\frac{L - [[o.L0]]}{-20}}$.'.replace('[[o.L0]]', str(L0)),
                  ['Beim Dividieren durch $-20$ hätte sich das Vorzeichen von $L$ nicht ändern dürfen.', 'Man hätte zuerst $20$ von $L$ subtrahieren müssen.', 'Die Umformung ist richtig; $e$ und $10$ führen zum selben Ergebnis.', f'Statt zu potenzieren hätte man mit $\\lg({L0})$ multiplizieren müssen.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wasser (BAfEP)
T = Alt('bhs-2022-PT1-B-BAFEP-wasser', 'wasser-verbrauchskategorien-overshoot-regression-wassermolekuel', 'Wasser: Verbrauchskategorien, Reduktion in Prozent, Regression zum Earth Overshoot Day und Wassermolekül',
        ['teil b', 'prozentrechnung', 'lineare-regression', 'zehnerpotenzen', 'sinussatz', 'gleichschenkeliges-dreieck'], grade=11, diff=2, mins=22)
T.context = 'Wasser ist eine lebenswichtige Ressource.'
T.mc('a1', ['A1 1.4', 'A5 5.1'], 'Der tägliche Wasserverbrauch pro Person (in L): [[o.wv]]. Wie viel Liter entfallen auf die Kategorie $K_1$ (Duschen, Baden und Körperpflege) und auf $K_4$ (Wäschewaschen, Geschirrspülen, Wohnungsreinigung, Gartenbewässerung)?', 'Teilwerte addieren', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 1.1', 'A1 1.4'], 'Der weltweite jährliche Süßwasserbedarf liegt bei [[o.B]] km³, die Grenze der nachhaltigen Nutzung bei [[o.G]] km³. Um wie viel Prozent müsste der Bedarf reduziert werden?', 'Differenz bezogen auf den aktuellen Bedarf', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 5.1', 'A5 5.4'], 'Anzahl der Tage im Defizit nach dem Earth Overshoot Day ($t$ in Jahren ab 1990): [[o.tab]]. Welche Gleichung hat die lineare Regressionsfunktion, und nach welcher Zeit wären es gemäß diesem Modell 364 Tage?', 'Regression mit Technologie, dann $f(t) = 364$', '[[o.b2A]]')
T.mc('b3', ['B-BAFEP 5.1', 'A5 5.4'], 'Der Korrelationskoeffizient beträgt $r \\approx [[o.r]]$. Was folgt daraus?', '$|r|$ nahe 1', '[[o.b3A]]')
T.mc('c1', ['A1 1.2'], 'In einem Wassermolekül beträgt der Abstand zwischen Sauerstoff- und Wasserstoffatom $w = [[o.w]]$ nm. Wie viel Meter sind das?', '1 nm $= 10^{-9}$ m', '[[o.c1A]]')
T.mc('c2', ['B-BAFEP 2.2', 'A2 2.11'], 'Das Molekül wird als gleichschenkeliges Dreieck mit den Schenkeln $w$ und dem Winkel $[[o.g]]°$ am Sauerstoffatom modelliert. Wie lang ist der Abstand $x$ der beiden Wasserstoffatome?', '$x = 2 w \\cdot \\sin\\left(\\frac{[[o.g]]°}{2}\\right)$', '[[o.c2A]]')
T.mc('c3', ['B-BAFEP 2.2', 'A2 2.11'], '$\\alpha$ ist einer der beiden Basiswinkel dieses Dreiecks. Welcher Zusammenhang gilt **nicht**?', 'Winkelsumme, Sinussatz, Cosinussatz prüfen', '[[o.c3A]]')
V = []
parts = [('Duschen, Baden', 44), ('WC-Spülung', 40), ('Wäschewaschen', 15), ('Körperpflege', 9), ('Geschirrspülen', 6), ('Kochen, Trinken', 3), ('Wohnungsreinigung', 8), ('Gartenbewässerung', 5)]
ts = [0, 5, 10, 15, 20, 25, 26, 27]
ys0 = [82, 89, 100, 129, 147, 150, 150, 154]
for sh, (B, G), (w, g) in grid([0, 1, 2, 3, 4], [(4370, 4000), (4500, 4000), (4250, 3900), (4600, 4100)], [(0.09584, 104.45), (0.0958, 104.5), (0.096, 104.4)]):
    vals = [v + (R.choice([-2, -1, 0, 1, 2]) if sh else 0) for _, v in parts]
    k1, k4 = vals[0] + vals[3], vals[2] + vals[4] + vals[6] + vals[7]
    ys = [y + (R.choice([-3, -2, 0, 2, 3]) if sh else 0) for y in ys0]
    k, d = linreg(ts, ys)
    mx, my = sum(ts) / 8, sum(ys) / 8
    r = sum((a - mx) * (b - my) for a, b in zip(ts, ys)) / math.sqrt(sum((a - mx) ** 2 for a in ts) * sum((b - my) ** 2 for b in ys))
    t364 = (364 - d) / k
    o = dict(wv='; '.join(f'{n}: {v}' for (n, _), v in zip(parts, vals)), B=et(B, 0), G=et(G, 0), tab='; '.join(f'$({t} \\mid {y})$' for t, y in zip(ts, ys)), r=dm(round(r, 3)), w=dm(w), g=dm(g))
    l = lambda a, b: f'$K_1$: {a} L, $K_4$: {b} L'
    o.update(four('a1', l(k1, k4), [l(vals[0], k4), l(k1, k4 - vals[7]), l(k1 + vals[5], k4), l(k4, k1)]))
    pc = lambda v: f'um rund {de(round(v, 2))} %'
    o.update(four('b1', pc((B - G) / B * 100), [pc((B - G) / G * 100), pc(G / B * 100), pc((B - G) / 100), pc(B / G * 100 - 100 + 2)]))
    rr = lambda kk, dd, tt: f'$f(t) \\approx {dm(round(kk, 2))} \\cdot t + {dm(round(dd, 1))}$; nach rund {de(round(tt, 1))} Jahren'
    o.update(four('b2', rr(k, d, t364), [rr(k, d, 364 / k), rr(k, d, (364 - ys[0]) / k), rr(d, k, (364 - k) / d), rr(k, d, t364 + 1990)]))
    o.update(four('b3', 'Der lineare Zusammenhang ist stark positiv; die lineare Regressionsfunktion ist ein geeignetes Modell.',
                  ['Es besteht kein linearer Zusammenhang.', 'Der Zusammenhang ist stark negativ; die Anzahl der Tage im Defizit nimmt ab.', f'Die Anzahl der Tage im Defizit steigt pro Jahr um {de(round(r, 3))}.', 'Die Regressionsgerade verläuft durch alle Messpunkte.']))
    e = lambda ex: f'${dm(round(w * 100, 3))} \\cdot 10^{{{ex}}}$ m'
    o.update(four('c1', e(-11), [e(-9), e(-8), e(-10), e(-12)]))
    x = 2 * w * math.sin(math.radians(g / 2))
    nm = lambda v: f'rund ${dm(round(v, 4))}$ nm'
    o.update(four('c2', nm(x), [nm(2 * w * math.cos(math.radians(g / 2))), nm(w * math.sin(math.radians(g / 2))), nm(math.sqrt(2) * w), nm(2 * w)]))
    o.update(four('c3', '$\\sin(\\alpha) = \\frac{x}{2 w}$', [f'$2 \\alpha = 180° - {dm(g)}°$', f'$\\frac{{w}}{{\\sin(\\alpha)}} = \\frac{{x}}{{\\sin({dm(g)}°)}}$', '$w^2 = x^2 + w^2 - 2 \\cdot x \\cdot w \\cdot \\cos(\\alpha)$', '$\\cos(\\alpha) = \\frac{x}{2 w}$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Autokauf (HAK, HUM)
T = Alt('bhs-2022-PT1-B-HAK-autokauf', 'autokauf-monatszinssatz-tilgungsplan-spareinlagen-wertverlust', 'Autokauf: äquivalenter Monatszinssatz, Tilgungsplan, Werte von Spareinlagen und linearer Wertverlust',
        ['teil b', 'aequivalenter-zinssatz', 'tilgungsplan', 'zinseszins', 'lineare-funktion'], grade=12, diff=2, mins=18, also=['bhs-2022-PT1-B-HUM-autokauf'])
T.context = 'Clara möchte ein neues Auto kaufen.'
T.mc('b1', ['B-HAK 3.2', 'B-HUM 3.1'], 'Eine Bank bietet einen Kredit über € [[o.K]] zu [[o.i]] % p.a. an, rückzahlbar in nachschüssigen Monatsraten zu € [[o.R]]. Wie groß ist der äquivalente Monatszinssatz, und wie hoch ist die Restschuld nach dem 1. Monat?', '$i_{12} = \\sqrt[12]{1 + i} - 1$; Restschuld = K − (R − Zinsanteil)', '[[o.b1A]]')
T.mc('c1', ['B-HAK 3.1', 'B-HUM 3.1'], 'Clara hat vor [[o.n1]] Jahren den Betrag $B_1$ und vor [[o.n2]] Jahren den Betrag $B_2$ eingezahlt (Zinssatz [[o.p]] % p.a.). Mit welchem Ausdruck wird die Summe der Werte beider Spareinlagen [[o.when]] berechnet?', 'Jeden Betrag bis zum gefragten Zeitpunkt aufzinsen', '[[o.c1A]]')
T.mc('d', ['B-HAK 3.5', 'B-HUM 3.5', 'A3 3.3'], 'Der Wert eines Autos beträgt [[o.t1]] Jahr(e) nach dem Kauf € [[o.W1]] und [[o.t2]] Jahre nach dem Kauf € [[o.W2]]. Im Intervall $\\lbrack [[o.t1]];\\ [[o.t2]] \\rbrack$ wird er durch eine lineare Funktion $f$ beschrieben. Welche Gleichung hat $f$, und was bedeutet die Steigung?', 'Steigung = Wertänderung pro Jahr', '[[o.dA]]')
V = []
for (K, i, R_), (n1, n2, p), (t1, W1, t2, W2), when in grid([(15000, 6.2, 219.35), (12000, 5.4, 228.4), (18000, 4.8, 253.1), (20000, 7.1, 298.6)], [(5, 3, 1), (6, 2, 1.5), (4, 1, 2)],
                                                          [(1, 15000, 3, 10000), (2, 18000, 5, 12000), (1, 22000, 4, 14800), (1, 12500, 3, 9100)], [0, 1]):
    i12 = (1 + i / 100) ** (1 / 12) - 1
    z = K * i12
    rs = K - (R_ - z)
    o = dict(K=et(K, 0), i=de(i), R=et(R_, 2), n1=n1, n2=n2, p=de(p), t1=t1, W1=et(W1, 0), t2=t2, W2=et(W2, 0),
             when='zum heutigen Zeitpunkt' if when == 0 else f'zum Zeitpunkt der Einzahlung von $B_2$')
    r = lambda a, b: f'$i_{{12}} \\approx {dm(round(a * 100, 4))}\\,\\%$; Restschuld {eur(b)}'
    o.update(four('b1', r(i12, rs), [r(i / 1200, K - (R_ - K * i / 1200)), r(i12, K - R_), r(i12, K + z - R_ + 2 * z), r(i12 * 12, rs)]))
    q = dm(1 + p / 100)
    tm = lambda B, a: B if a == 0 else (f'{B} \\cdot {q}' if a == 1 else f'{B} \\cdot {q}^{{{a}}}')
    ex = lambda a, b: f'${tm("B_1", a)} + {tm("B_2", b)}$'
    ok = ex(n1, n2) if when == 0 else ex(n1 - n2, 0)
    o.update(four('c1', ok, [ex(n1, n2), ex(n1 - n2, 0), ex(n1, n1 - n2), ex(n2, n1), f'$B_1 + B_2 \\cdot {q}^{{-{n1 - n2}}}$']))
    k = (W2 - W1) / (t2 - t1)
    d = W1 - k * t1
    f = lambda kk, dd, s: f'$f(t) = {dm(round(kk, 2))} \\cdot t + {dm(round(dd, 2))}$; {s}'
    s_ok = f'der Wert sinkt um € {et(-k, 2)} pro Jahr'
    o.update(four('d', f(k, d, s_ok), [f(-k, d, s_ok), f(k, W1, s_ok), f(k, d, f'der Wert sinkt um {de(round(-k / W1 * 100, 2))} % pro Jahr'), f(k, d, f'der Wert beträgt nach einem Jahr € {et(-k, 2)}')]))
    V.append(o)
T.write(V)
