"""Altmatura BHS – Teil B 2026-PT1, Teile ohne SRDP-Gegenstück: Stricktuch BAfEP (a3, c), Waschmaschinen HAK/HUM (b1, b3, c1),
Mikroplastik BAfEP (a, b1), Pensionskasse HAK/HUM (b1, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, zq, Phi, solve, et

seed(33491)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Stricktuch (BAfEP)
T = Alt('bhs-2026-PT1-B-BAFEP-stricktuch', 'stricktuch-vollstaendige-reihen-wollfaden-symmetrisches-intervall', 'Stricktuch: Vollständige Reihen in begrenzter Zeit und Fadenlängen als Normalverteilung',
        ['teil b', 'arithmetische reihe', 'quadratische ungleichung', 'normalverteilung', 'symmetrisches intervall'], grade=11, diff=2, mins=10)
T.context = 'Lena strickt ein Schultertuch. Die Gesamtanzahl der Maschen bis zur $n$-ten Reihe ist $s_n = [[o.k]] \\cdot n + n^2$.'
T.mc('a3', ['B-BAFEP 3.2'], 'Sie strickt [[o.h]] Stunden lang mit [[o.m]] Maschen pro Minute, beginnend bei der 1. Reihe. Wie viele vollständige Reihen schafft sie?', '$s_n \\leq$ Anzahl der Maschen; größte ganze Lösung', '[[o.a3A]]')
T.mc('c1', ['B-BAFEP 5.2'], 'Die Fadenlänge $X$ eines Knäuels ist normalverteilt mit $\\mu = [[o.mu]]$ m und $\\sigma = [[o.s]]$ m. In welchem um $\\mu$ symmetrischen Intervall liegt sie mit [[o.g]] % Wahrscheinlichkeit?', '$\\mu \\pm z \\cdot \\sigma$ mit $\\Phi(z) = [[o.gg]]$', '[[o.c1A]]')
T.mc('c2', ['B-BAFEP 5.2'], 'Für eine andere Wolle ist $Y$ normalverteilt mit $\\mu_Y = [[o.muy]]$ m und $\\sigma_Y = [[o.sy]]$ m. Welche Aussage über $P(X \\leq [[o.x]])$ und $P(Y \\geq [[o.x]])$ trifft zu?', 'Beide Werte standardisieren und vergleichen', '[[o.c2A]]')
V = []
for (k, h, m), (mu, s, g), (t, sy) in grid([(8, 2, 50), (6, 1.5, 40), (10, 3, 45), (8, 2.5, 35), (12, 2, 60)], [(150, 3, 90), (200, 4, 95), (120, 2.5, 80), (180, 5, 99)], [(1, 2), (0.5, 1.5), (1.25, 2.5)]):
    M = h * 60 * m
    n = int((-k + math.sqrt(k * k + 4 * M)) / 2)
    # zweite Wolle so gewählt, dass x bei beiden t Standardabweichungen auf der jeweils anderen Seite liegt
    x = mu - s * t
    muy = x - sy * t
    o = dict(k=k, h=de(h), m=m, mu=mu, s=dm(s), g=g, gg=dm(0.5 + g / 200), muy=dm(muy), sy=dm(sy), x=dm(x))
    rr = lambda v: f'${v}$ vollständige Reihen'
    o.update(four('a3', rr(n), [rr(n + 1), rr(n - 2), rr(int(math.sqrt(M))), rr(n - 1)]))
    z = zq(0.5 + g / 200)
    iv = lambda zz: f'$[{dm(round(mu - zz * s, 2))};\\ {dm(round(mu + zz * s, 2))}]$'
    o.update(four('c1', iv(z), [iv(zq(g / 100)), iv(g / 100 * 2), iv(1), iv(z / 2)]))
    px = Phi((x - mu) / s)
    o.update(four('c2', f'Beide Wahrscheinlichkeiten sind gleich (rund ${dm(round(100 * px, 2))}$ %), weil $[[x]]$ bei beiden um ${dm(t)}$ Standardabweichungen auf der jeweils anderen Seite vom Erwartungswert liegt.'.replace('[[x]]', dm(x)),
                  [f'$P(X \\leq {dm(x)})$ ist größer, weil $\\mu_X > \\mu_Y$ ist.', f'$P(Y \\geq {dm(x)})$ ist größer, weil $\\sigma_Y$ kleiner ist.',
                   f'Beide Wahrscheinlichkeiten betragen $50$ %.', f'Die Summe beider Wahrscheinlichkeiten ist $1$.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Waschmaschinen (HAK, HUM)
T = Alt('bhs-2026-PT1-B-HAK-waschmaschinen', 'waschmaschinen-gewinn-eindeutigkeit-kostenfunktion-sigma-asymmetrisch', 'Waschmaschinen: Gewinn, Eindeutigkeit einer kubischen Kostenfunktion und σ aus einem Intervall',
        ['teil b', 'gewinn', 'kostenfunktion', 'gleichungssystem', 'normalverteilung', 'standardabweichung'], grade=12, diff=2, mins=10, also=['bhs-2026-PT1-B-HUM-waschmaschinen'])
T.context = 'Ein Unternehmen produziert Waschmaschinen und Wäschetrockner.'
T.mc('b1', ['B-HAK 4.1', 'B-HUM 4.1'], 'Für ein Modell gilt $K(x) = x^3 - [[o.b]] x^2 + [[o.c]] x + [[o.F]]$ (in Euro), der Verkaufspreis beträgt [[o.p]] Euro pro Stück. Wie hoch ist der Gewinn bei [[o.x]] verkauften Stück?', '$G(x) = [[o.p]] x - K(x)$', '[[o.b1A]]')
T.mc('b3', ['B-HAK 4.1', 'B-HUM 4.1'], 'Für einen Trockner sind die Kosten bei [[o.n]] Produktionsmengen bekannt. Daraus soll $K_1(x) = a x^3 + b x^2 + c x + d$ ($a, b, c, d \\neq 0$) aufgestellt werden. Warum ist das [[o.ist]] eindeutig möglich?', 'Anzahl der Bedingungen vs. Anzahl der Unbekannten', '[[o.b3A]]')
T.mc('c1', ['B-HAK 5.1', 'B-HUM 5.1'], 'Der Wasserverbrauch pro Waschgang ist normalverteilt mit $\\mu = [[o.mu]]$ L. Mit [[o.P]] % Wahrscheinlichkeit liegt er zwischen [[o.lo]] L und [[o.hi]] L. Wie groß ist $\\sigma$?', '$P([[o.lo]] < X < [[o.hi]]) = [[o.PP]]$ mit Technologie nach $\\sigma$ lösen', '[[o.c1A]]')
V = []
for (b, c, F, p, x), n, (mu, lo, hi, P) in grid([(55, 1100, 1000, 500, 24), (60, 1300, 1200, 600, 30), (45, 900, 800, 450, 20), (50, 1000, 1500, 550, 26)], [3, 4, 2],
                                                [(50, 40, 55, 80), (45, 38, 50, 75), (60, 50, 66, 85), (40, 32, 45, 70), (55, 48, 64, 82)]):
    G = p * x - (x ** 3 - b * x * x + c * x + F)
    o = dict(b=b, c=c, F=F, p=p, x=x, n=n, mu=mu, lo=lo, hi=hi, P=P, PP=dm(P / 100))
    o['ist'] = 'nicht' if n < 4 else 'unter Umständen'
    gg = lambda v: f'${dm(round(v, 2))}$ Euro'
    o.update(four('b1', gg(G), [gg(-G), gg(p * x), gg(x ** 3 - b * x * x + c * x + F), gg(G + F)]))
    if n < 4:
        ok = f'Es gibt nur {n} Bedingungen für 4 Unbekannte; das Gleichungssystem hat unendlich viele Lösungen.'
    else:
        ok = 'Vier Bedingungen für vier Unbekannte – das Gleichungssystem kann eine eindeutige Lösung haben.'
    o.update(four('b3', ok, [f'Es gibt nur {n} Bedingungen für 3 Unbekannte; das System ist überbestimmt.' if n < 4 else 'Es gibt vier Bedingungen für fünf Unbekannte; das System hat unendlich viele Lösungen.',
                             'Kubische Funktionen können nie durch vorgegebene Punkte gelegt werden.', 'Weil $d$ die Fixkosten sind, ist $d = 0$ vorgeschrieben.',
                             'Eine Kostenfunktion muss immer quadratisch sein.']))
    s = solve(lambda sg: Phi((hi - mu) / sg) - Phi((lo - mu) / sg) - P / 100, 0.01, 100)
    sg = lambda v: f'$\\sigma \\approx {dm(round(v, 2))}$ L'
    o.update(four('c1', sg(s), [sg((hi - lo) / 2 / zq(0.5 + P / 200)), sg((mu - lo) / zq(0.5 + P / 200)), sg((hi - mu) / zq(0.5 + P / 200)), sg((hi - lo) / 4)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Mikroplastik (BAfEP)
T = Alt('bhs-2026-PT1-B-BAFEP-mikroplastik', 'mikroplastik-logarithmusmodell-parameter-abweichung-wochenmenge', 'Mikroplastik: Logarithmisches Produktionsmodell und aufgenommene Menge',
        ['teil b', 'logarithmusfunktion', 'parameter', 'prozent', 'proportionalitaet'], grade=11, diff=2, mins=9)
T.context = 'Die jährlich weltweit produzierte Menge an Plastik wird durch $f(t) = a + b \\cdot \\ln(t + 1)$ beschrieben ($t$ in Jahren ab [[o.y0]], $f(t)$ in Millionen Tonnen). Im Jahr [[o.y0]] wurden rund [[o.M0]] Millionen Tonnen produziert; bis [[o.y1]] soll sich diese Menge [[o.fw]] haben.'
T.mc('a1', ['B-BAFEP 3.3'], 'Welche Werte haben $a$ und $b$?', '$f(0) = a$; $f([[o.n]]) = [[o.fac]] \\cdot a$', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 3.3'], 'Eine Schätzung besagt, dass sich die Menge von [[o.y0]] bis [[o.y2]] verdoppelt hat. Um wie viel Prozent weicht der Modellwert für [[o.y2]] davon ab?', '$\\frac{f([[o.m]]) - 2 a}{2 a}$', '[[o.a2A]]')
T.mc('b1', ['B-BAFEP 3.3'], 'Bei einer Person gelangen durchschnittlich [[o.w]] g Mikroplastik pro Woche in den Körper (1 Jahr = 52 Wochen). Nach wie vielen Jahren ist insgesamt 1 kg aufgenommen?', '$\\frac{1000}{[[o.w]] \\cdot 52}$', '[[o.b1A]]')
fw = {3: 'verdreifacht', 2: 'verdoppelt', 4: 'vervierfacht'}
V = []
for (y0, M0), (y1, fac), (y2, w) in grid([(2017, 348), (2015, 322), (2019, 368), (2016, 335)], [(2050, 3), (2060, 3), (2045, 2), (2070, 4)], [(2024, 5), (2023, 4), (2025, 6), (2026, 5.5)]):
    n = y1 - y0
    m = y2 - y0
    b = (fac - 1) * M0 / math.log(n + 1)
    fm = M0 + b * math.log(m + 1)
    dev = (fm - 2 * M0) / (2 * M0) * 100
    o = dict(y0=y0, y1=y1, y2=y2, M0=M0, fw=fw[fac], fac=fac, n=n, m=m, w=de(w))
    ab = lambda aa, bb: f'$a = {dm(round(aa, 1))}$, $b \\approx {dm(round(bb, 2))}$'
    o.update(four('a1', ab(M0, b), [ab(M0, fac * M0 / math.log(n + 1)), ab(M0, (fac - 1) * M0 / math.log(n)), ab(0, fac * M0 / math.log(n + 1)), ab(M0, (fac - 1) * M0 / n)]))
    pc = lambda v: f'um rund ${dm(round(v, 1))}$ %'
    o.update(four('a2', pc(abs(dev)), [pc(abs(dev) * 2), pc(abs(fm - 2 * M0) / fm * 100 + 1.5), pc(abs(fm - M0) / M0 * 100), pc(abs(dev) / 2)]))
    yy = lambda v: f'nach rund ${dm(round(v, 2))}$ Jahren'
    o.update(four('b1', yy(1000 / (w * 52)), [yy(1000 / w / 12), yy(1000 / w / 365), yy(100 / (w * 52)), yy(1000 / (w * 52) * 7)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Pensionskasse (HAK, HUM)
T = Alt('bhs-2026-PT1-B-HAK-pensionskasse', 'pensionskasse-ansparvarianten-monatszinssatz-vorschuessig-vollraten', 'Pensionskasse: Vergleich von Ansparvarianten, äquivalenter Monatszinssatz und Anzahl der Vollraten',
        ['teil b', 'rentenrechnung', 'vorschuessig', 'aequivalenter zinssatz', 'endwert', 'barwert'], grade=12, diff=3, mins=12, also=['bhs-2026-PT1-B-HUM-pensionskasse'])
T.context = 'Eine Pensionskasse verzinst Einzahlungen mit einem positiven, konstanten Zinssatz.'
T.mc('b1', ['B-HAK 3.3', 'B-HUM 3.3'], 'Welche Ansparvariante ergibt nach [[o.N]] Jahren den höchsten Endwert?', 'Doppelt so hohe Beträge früher eingezahlt werden am längsten verzinst', '[[o.b1A]]')
T.mc('c1', ['B-HAK 3.2', 'B-HUM 3.2'], 'Die Kasse verspricht [[o.i]] % p.a. Wie groß ist der äquivalente Monatszinssatz?', '$i_{12} = \\sqrt[12]{1 + i} - 1$', '[[o.c1A]]')
T.mc('c3', ['B-HAK 3.3', 'B-HUM 3.3'], 'Ein angespartes Kapital von € [[o.K]] wird in monatlich vorschüssigen Raten zu je € [[o.r]] ausgezahlt ([[o.i]] % p.a., äquivalenter Monatszinssatz). Wie viele Vollraten gibt es?', '$K = r \\cdot \\frac{q^n - 1}{q - 1} \\cdot \\frac{1}{q^{n-1}}$ nach $n$ lösen, abrunden', '[[o.c3A]]')
V = []
for N, i, (r_m, yrs) in grid([40, 30, 36, 24], [2, 2.5, 1.5, 3], [(100, 30), (150, 25), (200, 20), (120, 35), (80, 30)]):
    H = N // 2
    vars_ = [f'{N} Jahre lang jährlich $R$, erste Zahlung sofort', f'{N} Jahre lang jährlich $R$, erste Zahlung nach einem Jahr',
             f'in den ersten {H} Jahren jährlich $2 R$, erste Zahlung sofort', f'in den ersten {H} Jahren jährlich $2 R$, erste Zahlung nach einem Jahr',
             f'in den letzten {H} Jahren jährlich $2 R$, letzte Zahlung am Ende']
    o = dict(N=N, i=de(i))
    o.update(four('b1', vars_[2], [vars_[0], vars_[1], vars_[3], vars_[4]]))
    q = (1 + i / 100) ** (1 / 12)
    pm = lambda v: f'$i_{{12}} \\approx {dm(round(v * 100, 4))}$ %'
    o.update(four('c1', pm(q - 1), [pm(i / 1200), pm((1 + i / 100) ** 12 - 1), pm(i / 100 / 12 * 1.1), pm(math.sqrt(1 + i / 100) - 1)]))
    K = r_m * (q ** (12 * yrs) - 1) / (q - 1) * q
    K = round(K, -1)
    months = R.choice([240, 300, 180, 270])
    r = round(K * (q - 1) / (q * (1 - q ** -months)) * 0.997, 2)
    n = math.floor(math.log(1 - K * (q - 1) / (r * q)) / math.log(1 / q))
    o.update(dict(K=et(K, 0), r=et(r, 2)))
    nn = lambda v: f'${v}$ Vollraten'
    o.update(four('c3', nn(n), [nn(n + 1), nn(int(K / r)), nn(n - 12), nn(months)]))
    V.append(o)
T.write(V)
