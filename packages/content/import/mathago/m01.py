"""Mathago Änderungsmaße (AHS Teil 1): 1_385, 1_675, 1_627, 1_408."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Aenderungsmasse', fmt='AHS_TYP_1', area='an', grade=11, seed=9101)
TAGS = ['aenderungsmasse']

# ---------------------------------------------------------------- 1_385 Elektrische Spannung (1 aus 4)
CTX = [('U', 'die elektrische Spannung während eines physikalischen Experiments', 'U(t)', 'Volt', 'Spannung'),
       ('P', 'die Leistung einer Photovoltaikanlage im Laufe eines Tages', 'P(t)', 'Kilowatt', 'Leistung'),
       ('N', 'die Anzahl der Bakterien in einer Nährlösung', 'N(t)', 'Stück', 'Bakterienanzahl'),
       ('W', 'den Wasserstand eines Flusses an einer Messstelle', 'W(t)', 'Zentimeter', 'Wasserstand'),
       ('K', 'den Kurs einer Aktie', 'K(t)', 'Euro', 'Aktienkurs'),
       ('T', 'die Temperatur in einem Kühlraum', 'T(t)', '°C', 'Temperatur'),
       ('h', 'die Höhe einer Kerze während des Abbrennens', 'h(t)', 'Zentimeter', 'Höhe der Kerze'),
       ('V', 'das Wasservolumen in einem Speicherbecken', 'V(t)', 'Kubikmeter', 'Wasservolumen')]
TU = [('Sekunden', 's'), ('Minuten', 'min'), ('Stunden', 'h')]
V = []
for (f, what, ft, unit, name), (tu, ts), kind in G.grid(CTX, TU, range(4), n=200):
    terms = [f'\\frac{{{f}(t_2) - {f}(t_1)}}{{{f}(t_1)}}', f'{f}(t_2) - {f}(t_1)',
             f'\\frac{{{f}(t_2) - {f}(t_1)}}{{t_2 - t_1}}', f'\\frac{{{f}(t_2)}}{{{f}(t_1)}}']
    ints = [f'die relative Änderung der {name} im Zeitintervall $[t_1; t_2]$',
            f'die absolute Änderung der {name} (in {unit}) im Zeitintervall $[t_1; t_2]$',
            f'die mittlere Änderungsrate der {name} (in {unit} pro {tu[:-1] if tu != "Minuten" else "Minute"}) im Zeitintervall $[t_1; t_2]$',
            f'das Verhältnis der {name} zum Zeitpunkt $t_2$ zur {name} zum Zeitpunkt $t_1$ (Änderungsfaktor)']
    wrong = [ints[j] for j in range(4) if j != kind]
    if kind == 3:
        wrong[0] = f'die momentane Änderungsrate der {name} zum Zeitpunkt $t_2$'
    addmc(V, [ints[kind]] + wrong, f=f, what=what, ft=ft, unit=unit, tu=tu, term=terms[kind])
G.mc('spannung-term-interpretieren', '1_385', 'Elektrische Spannung', 1, 2, TAGS + ['relative-aenderung', 'absolute-aenderung', 'differenzenquotient'], V, 7, 'Elektrische Spannung', 'AN 1.1',
     '''Die Funktion $[[o.f]]$ beschreibt [[o.what]] in Abhängigkeit von der Zeit $t$ ($[[o.ft]]$ in [[o.unit]], $t$ in [[o.tu]]). Es gilt $t_1 < t_2$.

Kreuzen Sie an, was der Term $[[o.term]]$ in diesem Zusammenhang angibt.''',
     'Differenz $=$ absolute Änderung, Differenz durch Anfangswert $=$ relative Änderung, Differenz durch Zeitdifferenz $=$ mittlere Änderungsrate, Quotient der Werte $=$ Änderungsfaktor.',
     'Der Term $[[o.term]]$ gibt [[o.A]] an.', calc=False)

# ---------------------------------------------------------------- 1_675 Flüssigkeitsvolumen (2 aus 5)
def integ(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


SUB = '₀₁₂₃₄'
V = []
R = G.R
for t1, t3, d4, amp, lift in G.grid([2, 3], [6, 7, 8], [2, 3], [2.5, 3, 4], [0.6, 0.15, -0.4, -0.8, -1.3], n=300):
    t4 = t3 + d4
    t2 = (t1 + t3) // 2 + R.choice([0, 1]) if t3 - t1 > 3 else t1 + 2
    if not t1 < t2 < t3:
        continue
    T = [0, t1, t2, t3, t4]
    # V'' proportional zu (t - t1)(t - t3): Maximum von V' bei t1, Minimum bei t3 (Höhendifferenz amp)
    raw = lambda t: t ** 3 / 3 - (t1 + t3) / 2 * t * t + t1 * t3 * t
    sc = amp / (raw(t1) - raw(t3))
    base = -raw(t3) * sc + lift * amp / 2
    vp = lambda t: raw(t) * sc + base
    if vp(0) < 0.3:
        continue
    cs = [sc / 3, -sc * (t1 + t3) / 2, sc * t1 * t3, base]
    vt = [integ(vp, 0, t) for t in T]
    true, false = [], []
    # Monotonie auf Teilintervallen mit festem Vorzeichen
    for a in range(5):
        for b in range(a + 1, 5):
            vals = [vp(T[a] + (T[b] - T[a]) * j / 40) for j in range(41)]
            iv = f'im Zeitintervall $[t_{a}; t_{b}]$'
            if min(vals) > 0.05:
                true.append(f'Das Flüssigkeitsvolumen im Gefäß nimmt {iv} zu.')
                false.append(f'Das Flüssigkeitsvolumen im Gefäß nimmt {iv} ab.')
            elif max(vals) < -0.05:
                true.append(f'Das Flüssigkeitsvolumen im Gefäß nimmt {iv} ab.')
                false.append(f'Das Flüssigkeitsvolumen im Gefäß nimmt {iv} zu.')
    # Vergleiche
    for a in range(1, 5):
        for b in range(a + 1, 5):
            if abs(vt[a] - vt[b]) > 0.4:
                lo, hi = (a, b) if vt[a] < vt[b] else (b, a)
                true.append(f'Das Flüssigkeitsvolumen im Gefäß ist zum Zeitpunkt $t_{lo}$ kleiner als zum Zeitpunkt $t_{hi}$.')
                false.append(f'Das Flüssigkeitsvolumen im Gefäß ist zum Zeitpunkt $t_{hi}$ kleiner als zum Zeitpunkt $t_{lo}$.')
                false.append(f'Das Flüssigkeitsvolumen im Gefäß ist zu den Zeitpunkten $t_{a}$ und $t_{b}$ gleich groß.')
    xs = [t4 * j / 200 for j in range(201)]
    vv = [integ(vp, 0, x, 40) for x in xs]
    xmax = xs[max(range(201), key=lambda j: vv[j])]
    for i in range(1, 5):
        s = f'Das Flüssigkeitsvolumen im Gefäß ist zum Zeitpunkt $t_{i}$ am größten.'
        if abs(xmax - T[i]) < 0.05 and all(vt[i] - vt[j] > 0.3 for j in range(5) if j != i):
            true.append(s)
        elif abs(xmax - T[i]) > 0.5:
            false.append(s)
    rates = [vp(t) for t in T]
    xs2 = [t4 * j / 400 for j in range(401)]
    jmin = min(range(401), key=lambda j: vp(xs2[j]))
    jmaxr = max(range(401), key=lambda j: vp(xs2[j]))
    for i in range(5):
        s = f'Das Flüssigkeitsvolumen im Gefäß weist zum Zeitpunkt $t_{i}$ die niedrigste momentane Änderungsrate im Intervall $[t_0; t_4]$ auf.'
        ok = abs(xs2[jmin] - T[i]) < 0.05 and all(rates[i] < rates[j] - 0.2 for j in range(5) if j != i)
        if ok:
            true.append(s)
        elif i in (1, 3, 4) and abs(xs2[jmin] - T[i]) > 0.05:
            false.append(s)
        s = f'Das Flüssigkeitsvolumen im Gefäß weist zum Zeitpunkt $t_{i}$ die höchste momentane Änderungsrate im Intervall $[t_0; t_4]$ auf.'
        ok = abs(xs2[jmaxr] - T[i]) < 0.05 and all(rates[i] > rates[j] + 0.2 for j in range(5) if j != i)
        if ok:
            true.append(s)
        elif i in (0, 3, 4) and abs(xs2[jmaxr] - T[i]) > 0.05:
            false.append(s)
    true, false = sorted(set(true)), sorted(set(false) - set(true))
    ymin = min(0, min(vp(x) for x in xs2)) - 0.6
    ymax = max(vp(x) for x in xs2) + 0.8
    pts = {f'x{i}': T[i] for i in range(5)}
    pts.update({f'y{i}': round(rates[i], 3) for i in range(5)})
    for _ in range(3):
        add2(V, R, true, false, vpe=pex([round(c, 6) for c in cs]), ym=round(ymin, 2), yM=round(ymax, 2), xM=t4 + 0.6, **pts)
FIG = funcfig("Graph der Funktion V′ im Intervall [t₀; t₄]; die Zeitpunkte t₀ bis t₄ sind auf dem Graphen markiert. V′ hat bei t₁ ein lokales Maximum und bei t₃ ein lokales Minimum.",
              [('vpe', "V′")], ('-0.3', 'o.xM'), ('o.ym', 'o.yM'),
              [(f'o.x{i}', f'o.y{i}', f't{SUB[i]}') for i in range(5)])
G.mc2('fluessigkeitsvolumen-aenderungsrate-graph', '1_675', 'Veränderung eines Flüssigkeitsvolumens', 2, 3, TAGS + ['momentane-aenderungsrate', 'monotonie', 'graph-ablesen'], V, 12, 'Veränderung', 'AN 1.3',
      '''Das in einem Gefäß enthaltene Flüssigkeitsvolumen $V$ ändert sich im Laufe der Zeit $t$ im Zeitintervall $[t_0; t_4]$.

Die nachstehende Abbildung zeigt den Graphen der Funktion $V'$, die die momentane Änderungsrate des im Gefäß enthaltenen Flüssigkeitsvolumens in diesem Zeitintervall angibt.

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      "Wo $V' > 0$ ist, nimmt das Volumen zu, wo $V' < 0$ ist, nimmt es ab. Die momentane Änderungsrate liest man direkt als Funktionswert von $V'$ ab.",
      "Das Vorzeichen von $V'$ entscheidet über Zu- oder Abnahme von $V$; die Funktionswerte von $V'$ sind die momentanen Änderungsraten. Richtig: [[o.R1]] [[o.R2]]",
      nR=2, nF=3, figs=FIG, calc=False)

# ---------------------------------------------------------------- 1_627 Abkühlungsprozess (1 aus 4)
CTX = [('Eine Flüssigkeit wird abgekühlt.', 'der Flüssigkeit', 'T', '°C', 'Minuten', 'min', 'Minute', 'Temperatur'),
       ('Ein Becher Tee kühlt ab.', 'des Tees', 'T', '°C', 'Minuten', 'min', 'Minute', 'Temperatur'),
       ('Ein Werkstück wird nach dem Härten abgeschreckt.', 'des Werkstücks', 'T', '°C', 'Sekunden', 's', 'Sekunde', 'Temperatur'),
       ('Aus einem Ballon entweicht Gas.', 'des Gases im Ballon', 'p', 'bar', 'Stunden', 'h', 'Stunde', 'Druck'),
       ('Ein Akku wird entladen.', 'des Akkus', 'Q', 'mAh', 'Minuten', 'min', 'Minute', 'Ladung')]
V = []
for (intro, of, f, u, tu, ts, t1u, name), t0, rate in G.grid(CTX, [5, 10, 15, 20, 25, 30, 40], [0.97, 0.45, 1.2, 2.3, 0.6, 3.5], n=300):
    if name == 'Druck':
        rate = round(rate / 10, 3)
    elif name == 'Ladung':
        rate = round(rate * 10, 1)
    rs = dm(rate)
    addmc(V, [f'{t0} {tu} nach Beginn nimmt die {name} {of} momentan mit einer Geschwindigkeit von ${rs}$ {u} pro {t1u} ab.',
              f'In den ersten {t0} {tu} nimmt die {name} {of} um ${rs}$ {u} ab.',
              f'In den ersten {t0} {tu} nimmt die {name} {of} durchschnittlich um ${rs}$ {u} pro {t1u} ab.',
              f'{t0} {tu} nach Beginn beträgt die {name} {of} ${dm(-rate)}$ {u}.'],
           intro=intro, of=of, f=f, u=u, tu=tu, ts=ts, t0=t0, rs=dm(-rate), name=name)
G.mc('abkuehlungsprozess-ableitung-interpretieren', '1_627', 'Abkühlungsprozess', 1, 2, TAGS + ['momentane-aenderungsrate', 'ableitung-interpretieren'], V, 13, 'Abkühlungsprozess', 'AN 1.3',
     '''[[o.intro]] Die Funktion $[[o.f]]$ beschreibt modellhaft diesen Vorgang. Dabei gibt $[[o.f]](t)$ die [[o.name]] [[o.of]] zum Zeitpunkt $t \\geq 0$ an ($[[o.f]](t)$ in [[o.u]], $t$ in [[o.tu]]). Der Vorgang startet zum Zeitpunkt $t = 0$.

Es gilt: $[[o.f]]'([[o.t0]]) = [[o.rs]]$

Kreuzen Sie die zutreffende Interpretation dieser Gleichung an.''',
     "Der Wert der Ableitung an einer Stelle ist die momentane Änderungsrate zu diesem Zeitpunkt (Einheit: Einheit der Größe pro Zeiteinheit). Ein negativer Wert bedeutet Abnahme.",
     "$[[o.f]]'([[o.t0]])$ ist die momentane Änderungsrate zum Zeitpunkt $t = [[o.t0]]$: [[o.A]]", calc=False)

# ---------------------------------------------------------------- 1_408 Mittlere Änderungsrate der Temperatur (1 aus 4)
CTX = [('T', 'Ein bestimmter Temperaturverlauf', 'Temperatur', 'Minuten', 'Grad Celsius', '°C/min', 60),
       ('h', 'Die Höhe eines Heißluftballons', 'Höhe', 'Sekunden', 'Metern', 'm/s', 120),
       ('s', 'Der zurückgelegte Weg eines Radfahrers', 'Weg', 'Sekunden', 'Metern', 'm/s', 300),
       ('V', 'Die Wassermenge in einem Becken', 'Wassermenge', 'Stunden', 'Kubikmetern', 'm³/h', 24),
       ('N', 'Die Anzahl der Besucher:innen auf einer Messe', 'Besucherzahl', 'Stunden', 'Personen', 'Personen/h', 10)]
V = []
for (f, intro, name, tu, unit, ru, tmax), (a, b), pick in G.grid(CTX, [(20, 30), (10, 25), (5, 8), (2, 6), (3, 5), (12, 18), (40, 50), (1, 4)], range(6), n=300):
    if b > tmax:
        continue
    d = b - a
    pool = [f'$D = {f}({b}) - {f}({a})$', f'$D = \\frac{{{f}({b}) - {f}({a})}}{{{f}({a})}}$', f'$D = \\frac{{{f}({a}) - {f}({b})}}{{{d}}}$',
            f'$D = \\frac{{{f}({b}) + {f}({a})}}{{2}}$', f'$D = {f}\'({b})$', f'$D = \\frac{{{f}({b}) - {f}({a})}}{{{b}}}$']
    w = [pool[(pick + j) % 6] for j in range(3)]
    addmc(V, [f'$D = \\frac{{{f}({b}) - {f}({a})}}{{{d}}}$'] + w, f=f, intro=intro, name=name, tu=tu, unit=unit, ru=ru, a=a, b=b, tmax=tmax)
G.mc('mittlere-aenderungsrate-term-temperatur', '1_408', 'Mittlere Änderungsrate der Temperatur', 1, 2, TAGS + ['mittlere-aenderungsrate', 'differenzenquotient'], V, 15, 'Mittlere Änderungsrate der Temperatur', 'AN 1.3',
     '''[[o.intro]] wird modellhaft durch eine Funktion $[[o.f]]\\colon [0; [[o.tmax]]] \\to \\mathbb{R}$ beschrieben. Dabei wird die Zeit $t$ in [[o.tu]] und $[[o.f]](t)$ in [[o.unit]] angegeben.

Kreuzen Sie den Term an, der die mittlere Änderungsrate $D$ der [[o.name]] im Zeitintervall $\\lbrack [[o.a]]; [[o.b]] \\rbrack$ (in [[o.ru]]) angibt.''',
     'Mittlere Änderungsrate $=$ Differenzenquotient: Änderung der Größe geteilt durch die Länge des Zeitintervalls.',
     'Die mittlere Änderungsrate ist der Differenzenquotient [[o.A]].', calc=False)
