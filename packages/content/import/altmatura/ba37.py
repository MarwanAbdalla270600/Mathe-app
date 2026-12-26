"""Altmatura BHS – Teil A 2025-PT1, Teilaufgaben ohne SRDP-Gegenstück: Erderwärmung (b, c), Kunststoff (a, b, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, sci, r0, r1, r2, r3, r4

seed(42737)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Erderwärmung (b, c)
T = Alt('bhs-2025-PT1-A-erderwärmung', 'erderwaermung-temperaturanomalie-exponentialmodell', 'Erderwärmung: Eigenschaften eines Exponentialmodells, Wachstumsfaktor deuten und Zeitpunkt berechnen',
        ['teil a', 'exponentialfunktion', 'wachstumsfaktor', 'logarithmus', 'kruemmung'], grade=11, diff=2)
T.context = ('Die Temperaturanomalie (Abweichung der weltweiten Durchschnittstemperatur eines Jahres vom Durchschnitt des 20. Jahrhunderts) wird modellhaft durch '
             '$E(t) = [[o.E0]] \\cdot [[o.a]]^t$ beschrieben ($t$ … Zeit in Jahren mit $t = 0$ für 1980, $E(t)$ in °C). Ein zweites Modell ist die quadratische Funktion $Q$.')
T.mc('b1', 'A3 3.2', 'Welche Aussage trifft **nicht** zu?', 'Exponentialfunktion mit Basis größer als 1: Wie verlaufen Monotonie und Krümmung, welche Art von Funktion sind die Ableitungen?', '[[o.b1A]]')
T.mc('c1', 'A3 3.3', 'Wie ist die Zahl $[[o.a]]$ im Sachzusammenhang zu deuten?', 'Der Wachstumsfaktor gibt die Veränderung pro Jahr an.', '[[o.c1A]]')
T.mc('c2', 'A3 3.3', 'Nach welcher Zeit beträgt die Temperaturanomalie gemäß diesem Modell $[[o.Z]]$ °C?', '$[[o.E0]] \\cdot [[o.a]]^t = [[o.Z]]$ mit dem Logarithmus lösen.', '[[o.c2A]]')
V = []
for E0, a, Z, nf in grid([0.23, 0.2, 0.25, 0.18, 0.21], [1.037, 1.042, 1.03, 1.035, 1.045], [2.5, 2, 3, 1.5], [0, 1, 2]):
    p = round((a - 1) * 100, 1)
    t = math.log(Z / E0) / math.log(a)
    o = dict(E0=dm(E0), a=dm(a), Z=dm(Z))
    nok = ['Der Graph der Funktion $E$ ist negativ gekrümmt.', 'Die Funktion $E$ ist streng monoton fallend.', 'Die 1. Ableitungsfunktion $E\'$ ist eine lineare Funktion.'][nf]
    o.update(four('b1', nok, ['Die Funktion $E$ ist streng monoton steigend.', 'Die 2. Ableitungsfunktion $E\'\'$ ist eine Exponentialfunktion.', 'Die 1. Ableitungsfunktion $Q\'$ ist eine lineare Funktion.',
                              'Der Graph der Funktion $E$ ist positiv gekrümmt.', 'Die 2. Ableitungsfunktion $Q\'\'$ ist eine konstante Funktion.']))
    o.update(four('c1', f'Die Temperaturanomalie nimmt gemäß diesem Modell pro Jahr um {de(p)} % zu.', [f'Die Temperaturanomalie nimmt gemäß diesem Modell pro Jahr um {de(a)} °C zu.',
                                                                                                   f'Die Temperaturanomalie nimmt gemäß diesem Modell pro Jahr um {de(round(a * 100, 1))} % zu.',
                                                                                                   f'Die Temperaturanomalie nimmt gemäß diesem Modell pro Jahr um {de(round(p / 100, 3))} °C zu.',
                                                                                                   f'Die Temperaturanomalie beträgt im Jahr 1980 rund {de(a)} °C.']))
    o.update(four('c2', f'nach rund {de(round(t, 1))} Jahren', [f'nach rund {de(round(math.log(Z) / math.log(a), 1))} Jahren', f'nach rund {de(round((Z - E0) / (a - 1) / E0, 1))} Jahren',
                                                              f'nach rund {de(round(math.log(Z / E0) / a, 1))} Jahren', f'nach rund {de(round(math.log(Z - E0) / math.log(a), 1))} Jahren']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kunststoff (a, b, c)
T = Alt('bhs-2025-PT1-A-kunststoff', 'kunststoff-muellmenge-rueckrechnen-exponentiell-teile-pro-flaeche', 'Kunststoff: Müllmenge zurückrechnen, lineares oder exponentielles Modell und Kunststoffteile pro m²',
        ['teil a', 'exponentialfunktion', 'differenzenquotient', 'einheiten', 'gleitkommadarstellung'], grade=11, diff=1)
T.context = 'Kunststoff wird weltweit in großen Mengen produziert und landet häufig im Müll.'
T.mc('a1', 'A3 3.3', 'Die Menge an Kunststoffmüll eines Landes stieg im Zeitraum von [[o.y0]] bis [[o.y1]] jährlich um [[o.p]] % im Vergleich zum Vorjahr. Im Jahr [[o.y1]] betrug sie rund [[o.M]] Tonnen. Wie groß war sie im Jahr [[o.y0]]?',
     '$M_{[[o.y1]]} = M_{[[o.y0]]} \\cdot [[o.qd]]^{[[o.n]]}$', '[[o.a1A]]')
T.mc('b1', 'A3 3.1', 'Die weltweiten Produktionsmengen betrugen [[o.m0]] Mio. t im Jahr [[o.j0]], [[o.m1]] Mio. t im Jahr [[o.j1]] und [[o.m2]] Mio. t im Jahr [[o.j2]]. Welche Aussage trifft zu?', 'Vergleichen Sie Differenzenquotienten bzw. Quotienten aufeinanderfolgender Werte.', '[[o.b1A]]')
T.mc('b2', 'A3 3.3', 'Die Entwicklung wird durch $f(t) = [[o.m0]] \\cdot a^t$ beschrieben ($t$ … Zeit in Jahren ab [[o.j0]]). Wie groß ist $a$?', '$f([[o.d]]) = [[o.m1]]$ liefert $a^{[[o.d]]} = [[o.fac]]$.', '[[o.b2A]]')
T.mc('c1', 'A1 1.3', 'In einem Müllteppich befinden sich auf einer Wasseroberfläche von [[o.F]] Millionen km² insgesamt $[[o.N]]$ Kunststoffteile. Wie viele Kunststoffteile sind das durchschnittlich pro m²?', '1 km² = $10^6$ m².', '[[o.c1A]]')
V = []
for (y0, y1, p, M), (m0, k, d), (F, N) in grid([(1994, 2012, 0.8, 875000), (1995, 2015, 1.2, 920000), (2000, 2018, 0.6, 780000), (1990, 2010, 1.5, 1050000), (1998, 2014, 1.0, 680000)],
                                               [(50, 2, 13), (40, 2, 12), (60, 1.5, 10), (30, 2, 11), (45, 1.6, 9)], [(1.6, 1.8e12), (1.2, 1.5e12), (2.1, 2.4e12), (0.9, 1.1e12), (3.4, 5.1e12)]):
    n = y1 - y0
    q = 1 + p / 100
    M0 = M / q ** n
    m1, m2 = m0 * k, m0 * k * k
    a = k ** (1 / d)
    o = dict(y0=y0, y1=y1, p=de(p), M=et(M, 0), qd=dm(q), n=n, m0=m0, m1=et(m1, 0), m2=et(m2, 0), j0=1976, j1=1976 + d, j2=1976 + 2 * d, d=d, fac=dm(k), F=de(F), N=sci(N))
    o.update(four('a1', f'rund {et(M0, 0)} t', [f'rund {et(M * (1 - p / 100 * n), 0)} t', f'rund {et(M / q ** (n / 2), 0)} t', f'rund {et(M / q, 0)} t',
                                               f'rund {et(M * q ** n, 0)} t']))
    s1, s2 = (m1 - m0) / d, (m2 - m1) / d
    o.update(four('b1', f'Die Differenzenquotienten {de(round(s1, 2))} und {de(round(s2, 2))} (Mio. t pro Jahr) sind verschieden, daher ist ein lineares Modell ungeeignet.',
                  [f'Die Zunahmen {et(m1 - m0, 0)} und {et(m2 - m1, 0)} Mio. t sind verschieden groß, aber die Zeitabstände sind gleich, daher ist ein lineares Modell geeignet.',
                   f'Die Differenzenquotienten sind beide gleich {de(round(s1, 2))} Mio. t pro Jahr, daher ist ein lineares Modell geeignet.',
                   'Die Produktionsmenge nimmt zu, daher ist ein lineares Modell geeignet.',
                   f'Der Quotient aufeinanderfolgender Werte ist jeweils {de(k)}, daher ist ein lineares Modell geeignet.']))
    o.update(four('b2', f'$a \\approx {dm(round(a, 4))}$', [f'$a \\approx {dm(round(k / d, 4))}$', f'$a \\approx {dm(round(1 + (k - 1) / d, 4))}$', f'$a \\approx {dm(round(k ** d, 2))}$' if k ** d < 1e6 else f'$a = {dm(k)}$', f'$a \\approx {dm(round(math.log(k) / d, 4))}$']))
    c = N / (F * 1e6 * 1e6)
    o.update(four('c1', f'rund {de(round(c, 3))} Teile pro m²', [f'rund {et(c * 1e6, 0)} Teile pro m²', f'rund {de(round(c / 1e3, 6))} Teile pro m²', f'rund {et(c * 1e3, 0)} Teile pro m²',
                                                               f'rund {de(round(1 / c, 3))} Teile pro m²']))
    V.append(o)
T.write(V)
