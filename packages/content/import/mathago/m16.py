"""Mathago Finanzmathematik (BHS Teil B, Cluster HAK/HUM): B_091, B_182, B_146, B_222, B_142, B_337, B_211, B_122,
B_201, B_125, B_139, B_120, B_170."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Finanzmathematik', fmt='BHS_TEIL_B', grade=12, seed=11601)
R = G.R
TAGS = ['finanzmathematik']
C_RENTE = ['B-HAK 3.3', 'B-HUM 3.3']
C_KREDIT = ['B-HAK 3.4', 'B-HUM 3.4']
C_ZINS = ['B-HAK 3.2', 'B-HUM 3.2']


def E(x, d=2):
    s = f'{x:,.{d}f}'.replace(',', 'X').replace('.', '{,}').replace('X', '\\,')
    return f'€ ${s}$'


def P(x, d=2):
    return f'$\\approx {r(100 * x, d)}\\,\\%$'


def j12(i):
    return (1 + i) ** (1 / 12) - 1


def bw(n, j):  # Barwertfaktor nachschüssig
    return (1 - (1 + j) ** -n) / j


def ew(n, j):  # Endwertfaktor nachschüssig
    return ((1 + j) ** n - 1) / j


def solve(f, lo=1e-7, hi=0.2):
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- Sonnensegel b) (Anzahl der Raten)
V = []
for K, Rt, i in G.grid([12500, 9800, 15400, 11200, 18000], [360, 290, 420, 480, 330], [2.4, 3, 1.8, 3.6, 2.1], n=125):
    j = j12(i / 100)
    if K * j / Rt >= 1:
        continue
    n = -math.log(1 - K * j / Rt) / math.log(1 + j)
    jn = i / 1200
    n2 = -math.log(1 - K * jn / Rt) / math.log(1 + jn)
    if abs(n - n2) < 0.02:
        continue
    addmc(V, [f'$n \\approx {r(n, 2)}$', f'$n \\approx {r(n2, 2)}$', f'$n \\approx {r(K / Rt, 2)}$', f'$n \\approx {r(math.log(1 + K * j / Rt) / math.log(1 + j), 2)}$'],
          K=E(K, 0), Rt=E(Rt, 0), i=dm(i))
G.mc('sonnensegel-anzahl-monatsraten', 'B_091', 'Sonnensegel', 2, 4, TAGS + ['rente', 'laufzeit', 'aequivalenter-zinssatz'], V, 4, 'Sonnensegel', C_RENTE,
     '''Die Kosten für die Herstellung eines Sonnensegels inklusive Montage betragen [[o.K]]. Die Firma möchte diesen Betrag in Form von gleichbleibenden nachschüssigen Monatsraten zu je [[o.Rt]] bezahlen.

Kreuzen Sie an, wie viele Raten $n$ bei einem Zinssatz von $[[o.i]]\\,\\%$ p. a. zu entrichten sind (exakter Wert, die letzte Rate fällt kleiner aus).''',
     'Äquivalenter Monatszinssatz $i_{12} = \\sqrt[12]{1 + i} - 1$. Barwert der nachschüssigen Rente $= R \\cdot \\frac{1 - (1 + i_{12})^{-n}}{i_{12}}$ nach $n$ auflösen.',
     '$i_{12} = \\sqrt[12]{1 + \\frac{[[o.i]]}{100}} - 1$; [[o.K]] $=$ [[o.Rt]] $\\cdot \\frac{1 - (1 + i_{12})^{-n}}{i_{12}}$ liefert [[o.A]].')

# ---------------------------------------------------------------- Maschinenring a) (vorschüssige Ansparrate mit Rücklage)
V = []
for Pz, Rk, i, n in G.grid([150000, 120000, 180000, 95000], [30000, 20000, 40000, 15000], [1.5, 2, 1.2, 2.5], [10, 8, 12], n=120):
    q = 1 + i / 100
    rest = Pz - Rk * q ** n
    Rv = rest / (q * ew(n, i / 100))
    addmc(V, [E(Rv), E(rest / ew(n, i / 100)), E((Pz - Rk) / (q * ew(n, i / 100))), E((Pz - Rk) / n)], Pz=E(Pz, 0), Rk=E(Rk, 0), i=dm(i), n=n)
G.mc('maschinenring-vorschuessige-ansparraten', 'B_182', 'Maschinenring', 2, 4, TAGS + ['rente', 'vorschuessig', 'endwert'], V, 5, 'Maschinenring', C_RENTE,
     '''Ein Maschinenring plant, in genau $[[o.n]]$ Jahren einen neuen Mähdrescher um voraussichtlich [[o.Pz]] zu kaufen. Für die Anschaffung wurden bereits [[o.Rk]] an Rücklagen gebildet; der Rest soll in Form von vorschüssigen Jahresraten über die $[[o.n]]$ Jahre angespart werden. Der Zinssatz wird mit $[[o.i]]\\,\\%$ p. a. angenommen.

Kreuzen Sie die Höhe der Jahresraten an.''',
     'Bezugszeitpunkt in $[[o.n]]$ Jahren: Endwert der Rücklage plus Endwert der vorschüssigen Rente $=$ Kaufpreis.',
     '[[o.Rk]] $\\cdot q^{[[o.n]]} + R \\cdot q \\cdot \\frac{q^{[[o.n]]} - 1}{q - 1} =$ [[o.Pz]] mit $q = 1 + \\frac{[[o.i]]}{100}$ liefert $R =$ [[o.A]].')

# ---------------------------------------------------------------- Startkapital a) (Endwert eines Zahlungsstroms)
V = []
for A1, A2, Rm, i in G.grid([20000, 15000, 25000, 10000], [75000, 60000, 50000, 40000], [450, 300, 600, 380], [2.1, 1.8, 2.5, 3], n=120):
    q = 1 + i / 100
    j = j12(i / 100)
    EV = A1 * q ** 10 + A2 * q ** 7 + Rm * (1 + j) * ew(36, j)
    addmc(V, [E(EV), E(A1 * q ** 10 + A2 * q ** 7 + Rm * ew(36, j)), E(A1 * q ** 9 + A2 * q ** 6 + Rm * (1 + j) * ew(36, j)), E(A1 * q ** 10 + A2 * q ** 7 + 36 * Rm)],
          A1=E(A1, 0), A2=E(A2, 0), Rm=E(Rm, 0), i=dm(i))
G.mc('startkapital-endwert-zahlungsstrom', 'B_146', 'Startkapital', 3, 5, TAGS + ['endwert', 'vorschuessig', 'aequivalenter-zinssatz'], V, 11, 'Startkapital', C_ZINS + ['B-HAK 3.3'],
     '''Simon hat während der letzten $10$ Jahre folgende Zahlungen auf ein mit $[[o.i]]\\,\\%$ p. a. verzinstes Sparbuch getätigt: zu Beginn des 1. Jahres [[o.A1]], zu Beginn des 4. Jahres [[o.A2]] und ab dem Beginn des 8. Jahres monatlich vorschüssige Raten in Höhe von je [[o.Rm]].

Kreuzen Sie den Betrag an, über den Simon nach diesen $10$ Jahren verfügen kann.''',
     'Jede Zahlung bis zum Ende des 10. Jahres aufzinsen: die Einmalzahlungen $10$ bzw. $7$ Jahre, die $36$ vorschüssigen Monatsraten mit $i_{12} = \\sqrt[12]{1 + i} - 1$.',
     '$E =$ [[o.A1]] $\\cdot q^{10} +$ [[o.A2]] $\\cdot q^{7} +$ [[o.Rm]] $\\cdot q_{12} \\cdot \\frac{q_{12}^{36} - 1}{q_{12} - 1}$, das sind [[o.A]].')

# ---------------------------------------------------------------- Sparbuch a) und c)
V = []
for Rm, Rest, i, n in G.grid([200, 150, 250, 300], [1500, 2000, 1000, 2500], [1.5, 2, 1.2, 2.5], [10, 8, 12], n=120):
    j = j12(i / 100)
    q = 1 + i / 100
    B = Rm * bw(12 * n, j) + Rest * q ** -n
    addmc(V, [E(B), E(Rm * bw(12 * n, j) + Rest), E(12 * n * Rm + Rest * q ** -n), E(Rm * bw(12 * n, i / 1200) + Rest * q ** -n)],
          Rm=E(Rm, 0), Rest=E(Rest, 0), i=dm(i), n=n)
G.mc('sparbuch-anfangsbetrag-abhebungen', 'B_222', 'Sparbuch', 2, 4, TAGS + ['barwert', 'rente', 'aequivalenter-zinssatz'], V, 14, 'Sparbuch', C_RENTE,
     '''Von einem Sparbuch soll über $[[o.n]]$ Jahre hinweg jeweils am Monatsende ein Betrag von [[o.Rm]] abgehoben werden. Unmittelbar nach der letzten Abhebung sollen noch [[o.Rest]] auf dem Sparbuch verbleiben. Der Zinssatz beträgt $[[o.i]]\\,\\%$ p. a.

Kreuzen Sie den Betrag an, der zu Beginn auf das Sparbuch einbezahlt werden muss (ohne Berücksichtigung der KESt).''',
     'Barwert der nachschüssigen Monatsrente plus abgezinster Restbetrag. $i_{12} = \\sqrt[12]{1 + i} - 1$.',
     '$B =$ [[o.Rm]] $\\cdot \\frac{1 - (1 + i_{12})^{-12 \\cdot [[o.n]]}}{i_{12}} +$ [[o.Rest]] $\\cdot (1 + i)^{-[[o.n]]}$, das sind [[o.A]].')

V = []
for K0, Rj, n in G.grid([25000, 20000, 30000, 18000], [2300, 2000, 2800, 1900], [12, 10, 15], n=48):
    if Rj * n <= K0:
        continue
    i = solve(lambda x: Rj * bw(n, x) - K0)
    addmc(V, [P(i), P((Rj * n - K0) / K0 / n), P(Rj / K0), P((Rj * n / K0) ** (1 / n) - 1)], K0=E(K0, 0), Rj=E(Rj, 0), n=n)
G.mc('sparbuch-jahreszinssatz-abhebungen', 'B_222', 'Sparbuch', 3, 4, TAGS + ['zinssatz', 'rente'], V, 14, 'Sparbuch', C_RENTE,
     '''Auf einem anderen Sparbuch stehen zu Jahresbeginn [[o.K0]] zur Verfügung. In den folgenden $[[o.n]]$ Jahren sollen jeweils am Jahresende [[o.Rj]] abgehoben werden können, sodass das Guthaben dann zur Gänze aufgebraucht ist.

Kreuzen Sie den entsprechenden Jahreszinssatz an (ohne Berücksichtigung der KESt).''',
     'Ansatz: [[o.K0]] $=$ [[o.Rj]] $\\cdot \\frac{1 - (1 + i)^{-[[o.n]]}}{i}$ – mit Technologie nach $i$ lösen.',
     'Die Gleichung [[o.K0]] $=$ [[o.Rj]] $\\cdot \\frac{1 - (1 + i)^{-[[o.n]]}}{i}$ liefert $i$ [[o.A]].')
merge('BHS_TEIL_B', ['sparbuch-anfangsbetrag-abhebungen', 'sparbuch-jahreszinssatz-abhebungen'])

# ---------------------------------------------------------------- Erweiterung der Produktpalette b) (Monatsrate eines Kredits)
V = []
for K, n, i in G.grid([400000, 250000, 320000, 180000, 500000], [10, 8, 15, 12], [3.7, 4.2, 2.9, 5.1], n=100):
    j = j12(i / 100)
    addmc(V, [E(K / bw(12 * n, j)), E(K / bw(12 * n, i / 1200)), E(K * (1 + i / 100) ** n / (12 * n)), E(K / bw(n, i / 100) / 12)], K=E(K, 0), n=n, i=dm(i))
G.mc('produktpalette-kredit-monatsrate', 'B_142', 'Erweiterung der Produktpalette', 2, 3, TAGS + ['kredit', 'rente', 'aequivalenter-zinssatz'], V, 15, 'Erweiterung der Produktpalette', C_KREDIT,
     '''Ein Unternehmer benötigt einen Kredit in Höhe von [[o.K]]. Die Rückzahlung erfolgt durch nachschüssige Monatsraten der Höhe $R$ über einen Zeitraum von $[[o.n]]$ Jahren bei einem Jahreszinssatz von $[[o.i]]\\,\\%$.

Kreuzen Sie die Höhe der Monatsraten an.''',
     'Kreditbetrag $=$ Barwert der Monatsraten; der Jahreszinssatz muss in den äquivalenten Monatszinssatz umgerechnet werden.',
     '[[o.K]] $= R \\cdot \\frac{1 - (1 + i_{12})^{-12 \\cdot [[o.n]]}}{i_{12}}$ mit $i_{12} = \\sqrt[12]{1 + \\frac{[[o.i]]}{100}} - 1$ liefert $R =$ [[o.A]].')

# ---------------------------------------------------------------- Produktionserweiterung_2 b) (letzte Zeile des Tilgungsplans)
V = []
for ip, A, S11 in G.grid([4, 3.5, 5, 4.5, 3], [10000, 8000, 12000], [13177.89, 10500, 14200, 9600], n=60):
    Z12 = S11 * ip / 100
    T12 = A - Z12
    S12 = S11 - T12
    if not 0 < S12 < A:
        continue
    Z13 = S12 * ip / 100
    row = lambda z, t, a: f'Zinsanteil {E(z)}, Tilgungsanteil {E(t)}, Annuität {E(a)}'
    addmc(V, [row(Z13, S12, S12 + Z13), row(Z13, A - Z13, A), row(Z12, S12, S12 + Z12), row(Z13, S12 - Z13, S12)],
          ip=dm(ip), Ann=E(A), Z12=E(Z12), T12=E(T12), S12=E(S12))
G.mc('tilgungsplan-letzte-zeile', 'B_337', 'Produktionserweiterung_2', 2, 4, TAGS + ['tilgungsplan', 'kredit'], V, 17, 'Produktionserweiterung_2', C_KREDIT,
     '''Für eine Produktionshalle wurde ein Kredit aufgenommen. Ein Auszug aus dem Tilgungsplan der Annuitätenschuld zeigt für das Jahr 12: Zinsanteil [[o.Z12]], Tilgungsanteil [[o.T12]], Annuität [[o.Ann]], Restschuld [[o.S12]]. Der Jahreszinssatz in diesem Zeitraum beträgt $[[o.ip]]\\,\\%$.

Die Schuld soll am Ende des Jahres 13 vollständig getilgt sein. Kreuzen Sie die zutreffende Zeile für das Jahr 13 an.''',
     'Im letzten Jahr wird die gesamte Restschuld getilgt; die Zinsen werden von der Restschuld des Vorjahres berechnet.',
     'Zinsanteil $= [[o.ip]]\\,\\%$ von [[o.S12]], Tilgungsanteil $=$ Restschuld [[o.S12]], Annuität $=$ Summe: [[o.A]].')

# ---------------------------------------------------------------- Effektivzinssatz mit Bearbeitungsgebühr (Gerätekauf b), Photovoltaik (1) b))
for slug, ref, title, page, ctx, Ks, Rs, ns, fees in [
    ('geraetekauf-effektivzinssatz-gebuehr', 'B_211', 'Gerätekauf', 30,
     'Eine Familie erhält für den Kauf von Geräten folgendes Kreditangebot: Kreditbetrag [[o.K]], Bearbeitungsgebühr $[[o.f]]\\,\\%$ des Kreditbetrags (bei Kreditabschluss fällig), $[[o.n]]$ nachschüssige Monatsraten zu je [[o.Rm]].',
     [10000, 8000, 12000, 15000], [185, 150, 220, 280], [60, 48, 72], [2, 1.5, 3]),
    ('photovoltaik-effektivzinssatz-gebuehr', 'B_201', 'Photovoltaik (1)', 31,
     'Eine Bank bietet einen Kredit über [[o.K]] für die Finanzierung einer Photovoltaikanlage an. Der Kredit soll durch $[[o.n]]$ nachschüssige Monatsraten in Höhe von je [[o.Rm]] getilgt werden. Eine Bearbeitungsgebühr von $[[o.f]]\\,\\%$ der Kreditsumme wird bei der Auszahlung von der Kreditsumme abgezogen.',
     [12560, 9800, 14200, 11000], [98, 80, 110, 90], [180, 144, 156], [3, 2, 2.5])]:
    V = []
    for K, Rm, n, f in G.grid(Ks, Rs, ns, fees, n=150):
        pay = K * (1 - f / 100)
        if Rm * n <= K:
            continue
        j = solve(lambda x: Rm * bw(n, x) - pay, hi=0.05)
        j0 = solve(lambda x: Rm * bw(n, x) - K, hi=0.05)
        if not 0.02 < (1 + j) ** 12 - 1 < 0.12:
            continue
        addmc(V, [P((1 + j) ** 12 - 1), P((1 + j0) ** 12 - 1), P(12 * j), P(j, 3)], K=E(K, 0), Rm=E(Rm, 0), n=n, f=dm(f))
    G.mc(slug, ref, title, 3, 5, TAGS + ['effektivzinssatz', 'kredit'], V, page, title, C_KREDIT,
         ctx + '\n\nKreuzen Sie den zugrunde liegenden effektiven Jahreszinssatz an.',
         'Ausbezahlt wird nur der Kreditbetrag abzüglich Gebühr. Monatszinssatz mit Technologie aus der Barwertgleichung, dann $i = (1 + i_{12})^{12} - 1$.',
         'Aus [[o.K]] $\\cdot (1 - \\frac{[[o.f]]}{100}) = $ [[o.Rm]] $\\cdot \\frac{1 - (1 + i_{12})^{-[[o.n]]}}{i_{12}}$ folgt $i_{12}$ und $i = (1 + i_{12})^{12} - 1$ [[o.A]].')

# ---------------------------------------------------------------- Kreditkonditionen a) (vorschüssige Monatsraten)
V = []
for K, i, n in G.grid([100000, 80000, 120000, 150000, 60000], [4.2, 3.6, 4.8, 2.9], [10, 15, 20, 8], n=100):
    j = j12(i / 100)
    Rv = K / (bw(12 * n, j) * (1 + j))
    addmc(V, [E(Rv), E(K / bw(12 * n, j)), E(K / (bw(12 * n, i / 1200) * (1 + i / 1200))), E(K * (1 + i / 100) ** n / (12 * n))], K=E(K, 0), i=dm(i), n=n)
G.mc('kreditkonditionen-vorschuessige-monatsraten', 'B_122', 'Kreditkonditionen', 2, 3, TAGS + ['kredit', 'vorschuessig', 'aequivalenter-zinssatz'], V, 31, 'Kreditkonditionen', C_KREDIT,
     '''Eine Hausbank bietet einen Kredit in Höhe von [[o.K]] zu folgenden Konditionen an: Rückzahlung durch vorschüssige Monatsraten bei einem Zinssatz von $[[o.i]]\\,\\%$ p. a. und einer Laufzeit von $[[o.n]]$ Jahren.

Kreuzen Sie die Höhe der Monatsraten an.''',
     'Vorschüssig: Barwertfaktor zusätzlich mit $q_{12} = 1 + i_{12}$ multiplizieren.',
     '[[o.K]] $= R \\cdot q_{12} \\cdot \\frac{1 - q_{12}^{-12 \\cdot [[o.n]]}}{i_{12}}$ liefert $R =$ [[o.A]].')

# ---------------------------------------------------------------- Rücklage b) (Barwertdifferenz)
V = []
for Rm, jm, n in G.grid([375, 300, 450, 250], [0.2, 0.15, 0.25, 0.3], [60, 48, 72], n=48):
    j = jm / 100
    Bv = Rm * bw(n, j) * (1 + j)
    addmc(V, [E(Rm * n - Bv, 0), E(Rm * n - Rm * bw(n, j), 0), E(Rm * n * j * n / 2, 0), E(Rm * n * (1 + j) ** n - Rm * n, 0)], Rm=E(Rm, 0), jm=dm(jm), n=n, tot=E(Rm * n, 0))
G.mc('ruecklage-barwert-differenz', 'B_125', 'Rücklage', 2, 4, TAGS + ['barwert', 'vorschuessig'], V, 31, 'Rücklage', C_RENTE,
     '''Martin erhält von seinen Eltern einmalig [[o.tot]] als Rücklage. Lisa erhält ab demselben Zeitpunkt $[[o.n]]$-mal monatlich vorschüssig [[o.Rm]] – das ergibt ebenfalls [[o.tot]]. Die Verzinsung beträgt $[[o.jm]]\\,\\%$ p. m.

Kreuzen Sie die Differenz zwischen dem Geldbetrag, den Martin erhält, und dem Barwert der Ratenzahlung bei Lisa an (auf Euro gerundet).''',
     'Barwert der vorschüssigen Rente: $R \\cdot q \\cdot \\frac{1 - q^{-n}}{q - 1}$ mit $q = 1 + \\frac{[[o.jm]]}{100}$.',
     'Differenz $=$ [[o.tot]] $-$ Barwert der Raten $=$ [[o.A]].')

# ---------------------------------------------------------------- Wohnungsrenovierung a) (quartalsmäßige Verzinsung, Monatsrate)
V = []
for K, nom, n in G.grid([30000, 25000, 40000, 20000], [4, 3.2, 4.8, 6], [10, 8, 12, 15], n=64):
    i4 = nom / 400
    j = (1 + i4) ** (1 / 3) - 1
    g1 = [f'$i_{{12}} \\approx {r(100 * j, 4)}\\,\\%$', f'$i_{{12}} \\approx {r(nom / 12, 4)}\\,\\%$', f'$i_{{12}} \\approx {r(100 * j12(nom / 100), 4)}\\,\\%$']
    g2 = [E(K / bw(12 * n, j)), E(K / bw(12 * n, j12(nom / 100))), E(K / bw(12 * n, nom / 1200))]
    addgap(V, g1, g2, K=E(K, 0), nom=dm(nom), n=n)
G.gap('wohnungsrenovierung-quartalszins-monatsrate', 'B_139', 'Wohnungsrenovierung', 3, 5, TAGS + ['kredit', 'aequivalenter-zinssatz', 'nominalzinssatz'], V, 32, 'Wohnungsrenovierung', C_KREDIT,
      f'''Thomas benötigt einen Kredit in Höhe von [[o.K]] mit einer Laufzeit von $[[o.n]]$ Jahren. Er soll bei einem Zinssatz von nominell $[[o.nom]]\\,\\%$ p. a. und quartalsmäßiger Verzinsung durch nachschüssige Monatsraten getilgt werden.

{GAPTXT}

Der äquivalente Monatszinssatz beträgt **(1)**; die Ratenhöhe beträgt **(2)**.''',
      'Quartalszinssatz $i_4 = \\frac{[[o.nom]]\\,\\%}{4}$. Drei Monate ergeben ein Quartal: $(1 + i_{12})^3 = 1 + i_4$.',
      '(1) $i_{12} = \\sqrt[3]{1 + i_4} - 1$ [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- Sparkonto b) (Anzahl der Abhebungen, Restbetrag)
V = []
for K, i, Rm in G.grid([10000, 8000, 12000, 15000], [1.2, 1.5, 0.9, 2], [200, 150, 250, 300], n=64):
    j = j12(i / 100)
    n = -math.log(1 - K * j / Rm) / math.log(1 + j)
    nf = math.floor(n)
    rest = (K * (1 + j) ** nf - Rm * ew(nf, j))
    if rest < 1:
        continue
    g1 = [f'${nf}$-mal', f'${nf + 1}$-mal', f'${math.floor(K / Rm)}$-mal']
    g2 = [E(rest), E(rest * (1 + j)), E(K * (1 + j) ** nf - nf * Rm)]
    addgap(V, g1, g2, K=E(K, 0), i=dm(i), Rm=E(Rm, 0))
G.gap('sparkonto-abhebungen-restbetrag', 'B_120', 'Sparkonto', 3, 5, TAGS + ['rente', 'laufzeit', 'restbetrag'], V, 33, 'Sparkonto', C_RENTE,
      f'''Karin hat einen Betrag in Höhe von [[o.K]] angespart. Er wird mit einem Zinssatz von $[[o.i]]\\,\\%$ p. a. weiter verzinst (Nebengebühren und Steuern sind berücksichtigt). Karin möchte davon monatlich nachschüssig je [[o.Rm]] abheben.

{GAPTXT}

Karin kann genau diesen Betrag **(1)** abheben; unmittelbar nach der letzten dieser Abhebungen verbleiben **(2)** auf dem Konto.''',
      'Laufzeit aus der Barwertgleichung, abrunden. Restbetrag: Endwert des Kapitals nach $n$ Monaten minus Endwert der $n$ Abhebungen.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')

# ---------------------------------------------------------------- Stallbaufinanzierung a) (fehlender Betrag)
V = []
for Rj, ij, n, K0, i0, m in G.grid([2800, 2400, 3200], [2.3, 2, 2.6], [14, 12, 16], [65000, 50000, 80000], [1.8, 1.5, 2.1], [22, 18, 20], n=100):
    q = 1 + ij / 100
    have = Rj * q * ew(n, ij / 100) + K0 * (1 + i0 / 100) ** m
    tot = 375000
    addmc(V, [E(tot - have), E(tot - Rj * ew(n, ij / 100) - K0 * (1 + i0 / 100) ** m), E(tot - Rj * n - K0), E(tot - Rj * q * ew(n, ij / 100) - K0 * (1 + ij / 100) ** m)],
          Rj=E(Rj, 0), ij=dm(ij), n=n, K0=E(K0, 0), i0=dm(i0), m=m)
G.mc('stallbau-fehlender-betrag', 'B_170', 'Stallbaufinanzierung', 2, 4, TAGS + ['endwert', 'vorschuessig'], V, 33, 'Stallbaufinanzierung', C_RENTE,
     '''Ein Landwirt möchte einen Stall bauen; der Kostenvoranschlag beläuft sich auf € $375\\,000$. Er spart seit $[[o.n]]$ Jahren jährlich vorschüssig [[o.Rj]], die zu $[[o.ij]]\\,\\%$ p. a. verzinst werden. Zusätzlich hat er vor $[[o.m]]$ Jahren [[o.K0]] auf ein Sparbuch gelegt, das mit $[[o.i0]]\\,\\%$ p. a. verzinst wird. (Steuern und Gebühren sind in den Zinssätzen berücksichtigt.)

Kreuzen Sie an, wie viel Geld er für den Stallbau zusätzlich zu seinem vorhandenen Kapital aufbringen muss.''',
     'Endwert der vorschüssigen Rente: $R \\cdot q \\cdot \\frac{q^n - 1}{q - 1}$; Sparbuch: $K_0 \\cdot q_0^{[[o.m]]}$.',
     'Vorhanden: [[o.Rj]] $\\cdot q \\cdot \\frac{q^{[[o.n]]} - 1}{q - 1} +$ [[o.K0]] $\\cdot q_0^{[[o.m]]}$; es fehlen [[o.A]].')
