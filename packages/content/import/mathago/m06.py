"""Mathago Statistik (AHS Teil 1), Teil 3: 1_475, 1_681, 1_474, 1_402, 1_330, 1_162, 1_140."""
import sys, pathlib, itertools, statistics as st
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Statistik', fmt='AHS_TYP_1', area='ws', grade=10, seed=9601)
R = G.R
TAGS = ['statistik']


def uniq(true, false):
    true = list(dict.fromkeys(true))
    return true, [f for f in dict.fromkeys(false) if f not in true]


def med(xs):
    return st.median(xs)


# ---------------------------------------------------------------- 1_475 Beladung von LKWs (Lückentext, Histogramm-Höhen)
V = []
for (b0, b1, b2, b3), (n0, n1, n2) in G.grid([(0, 1, 3, 6), (0, 2, 3, 5), (0, 1, 2, 4), (0, 2, 4, 8), (0, 1, 4, 6)], [(R.randrange(10, 60), 2 * R.randrange(10, 40), 6 * R.randrange(4, 16)) for _ in range(30)], n=150):
    w = [b1 - b0, b2 - b1, b3 - b2]
    h = [n / d for n, d in zip((n0, n1, n2), w)]
    if any(abs(x - round(x, 1)) > 1e-9 for x in h):
        continue
    j = max((1, 2), key=lambda i: w[i])
    addgap(V, [f'${r(h[0], 1)}$', f'${n0}$', f'${r(n0 / sum((n0, n1, n2)) * 100, 1)}$'],
           [f'${r(h[j], 1)}$', f'${[n0, n1, n2][j]}$', f'${r([n0, n1, n2][j] * w[j], 1)}$'],
           b1=b1, b2=b2, b3=b3, n0=n0, n1=n1, n2=n2, N=n0 + n1 + n2, jl=f'{[b0, b1, b2][j]}\\,\\text{{t}} \\leq Ü < {[b1, b2, b3][j]}\\,\\text{{t}}')
G.gap('lkw-ueberladung-histogramm-rechteckshoehen', '1_475', 'Beladung von LKWs', 2, 3, TAGS + ['histogramm', 'klasseneinteilung'], V, 16, 'Beladung von LKWs', 'WS 1.2',
      f'''Bei einer Verkehrskontrolle wurde die Beladung von LKWs überprüft. $[[o.N]]$ der überprüften LKWs waren überladen. Details der Kontrolle sind in der nachstehenden Tabelle zusammengefasst.

Die Daten sollen durch ein Histogramm dargestellt werden, bei dem die absoluten Häufigkeiten als Flächeninhalte von Rechtecken abgebildet werden (waagrechte Achse: Überladung in Tonnen).

{GAPTXT}

Das Rechteck über der Klasse $Ü < [[o.b1]]\\,\\text{{t}}$ hat die Höhe **(1)**, das Rechteck über der Klasse $[[o.jl]]$ hat die Höhe **(2)**.''',
      'Fläche $=$ Breite $\\cdot$ Höhe, also Höhe $=$ absolute Häufigkeit durch Klassenbreite.',
      'Höhe $=$ Anzahl durch Klassenbreite: (1) [[o.g1a]], (2) [[o.g2a]].',
      figs=tablefig(['Überladung $Ü$ in Tonnen', '$Ü < [[o.b1]]\\,\\text{t}$', '$[[o.b1]]\\,\\text{t} \\leq Ü < [[o.b2]]\\,\\text{t}$', '$[[o.b2]]\\,\\text{t} \\leq Ü < [[o.b3]]\\,\\text{t}$'],
                    [['Anzahl der LKWs', '$[[o.n0]]$', '$[[o.n1]]$', '$[[o.n2]]$']]))

# ---------------------------------------------------------------- 1_681 Median Klassenschülerzahlen (1 aus 4)
V = []
tries = 0
while len(V) < 60 and tries < 4000:
    tries += 1
    lo = R.choice([18, 19, 20, 21])
    k = 9
    vals = list(range(lo, lo + k))
    freq = [R.randrange(0, 7) for _ in vals]
    n = sum(freq)
    if n < 18 or n > 32 or freq[0] == 0 or freq[-1] == 0:
        continue
    data = [v for v, f in zip(vals, freq) for _ in range(f)]
    m = med(data)
    mean = sum(data) / n
    mid = (vals[0] + vals[-1]) / 2
    modus = vals[freq.index(max(freq))]
    if freq.count(max(freq)) > 1:
        continue
    cand = [m, mean, mid, modus, med(vals)]
    lab = [f'${r(c, 2)}$' for c in cand]
    if lab[0] in lab[1:] or len(set(lab[1:])) < 3:
        continue
    wr = list(dict.fromkeys(l for l in lab[1:] if l != lab[0]))[:3]
    addmc(V, [lab[0]] + wr, n=n, **{f'v{i}': vals[i] for i in range(k)}, **{f'f{i}': freq[i] for i in range(k)}, m=r(m, 2))
G.mc('median-klassenschuelerzahlen-haeufigkeitstabelle', '1_681', 'Median Klassenschülerzahlen', 1, 2, TAGS + ['median', 'haeufigkeitstabelle'], V, 18, 'Median Klassenschülerzahlen', 'WS 1.3',
     '''In einer Schule wurden in den $[[o.n]]$ Unterstufenklassen folgende Klassenschülerzahlen erhoben:

Kreuzen Sie den Median der Klassenschülerzahlen in der Unterstufe dieser Schule an.''',
     'Ordnen Sie die $n$ Werte der Größe nach (die Tabelle ist bereits geordnet) und suchen Sie den mittleren Wert bzw. bei geradem $n$ das Mittel der beiden mittleren Werte.',
     'Bei $[[o.n]]$ Werten liegt der Median in der Mitte der geordneten Liste: $[[o.m]]$.',
     figs=tablefig(['Klassenschülerzahl'] + [f'[[o.v{i}]]' for i in range(9)], [['Anzahl Klassen'] + [f'[[o.f{i}]]' for i in range(9)]]))

# ---------------------------------------------------------------- 1_474 Eishockeytore (1 aus 4, Säulendiagramm)
V = []
tries = 0
while len(V) < 60 and tries < 4000:
    tries += 1
    freq = [0] + [R.choice([0, 0, 1, 2, 3, 4, 5, 6, 7, 8]) for _ in range(11)]
    n = sum(freq)
    if not 18 <= n <= 30 or max(freq) > 8:
        continue
    data = [g for g in range(12) for _ in range(freq[g])]
    m = med(data)
    mean = sum(data) / n
    modus = freq.index(max(freq))
    if freq.count(max(freq)) > 1:
        continue
    occ = [g for g in range(12) if freq[g]]
    cand = [m, mean, modus, med(occ), (occ[0] + occ[-1]) / 2]
    lab = [f'${r(c, 2)}$' for c in cand]
    if lab[0] in lab[1:]:
        continue
    wr = list(dict.fromkeys(lab[1:]))[:3]
    if len(wr) < 3:
        continue
    kw = {f'h{g}': freq[g] for g in range(12)}
    addmc(V, [lab[0]] + wr, n=n, m=r(m, 2), **kw)
EL = ''.join(f"          - {{ type: polygon, points: [[{g - 0.35}, 0], [{g + 0.35}, 0], [{g + 0.35}, {{ calc: 'o.h{g}' }}], [{g - 0.35}, {{ calc: 'o.h{g}' }}]], fill: true }}\n" for g in range(1, 12))
FIG = f'''    figures:
      - kind: diagram
        xRange: [0, 12.5]
        yRange: [0, 9]
        axes: true
        xLabel: 'Anzahl der Tore'
        yLabel: 'Anzahl der Spiele'
        elements:
{EL}        description: 'Säulendiagramm: Für jede Toranzahl von 1 bis 11 ist die Anzahl der Spiele als Säule dargestellt.'
'''
G.mc('eishockeytore-median-saeulendiagramm', '1_474', 'Eishockeytore', 1, 2, TAGS + ['median', 'saeulendiagramm'], V, 20, 'Eishockeytore', 'WS 1.3',
     '''In einer Eishockeyliga wurde über einen bestimmten Zeitraum erfasst, in wie vielen Spielen jeweils eine bestimmte Anzahl an Toren erzielt wurde. Das nachstehende Säulendiagramm stellt das Ergebnis dieser Auswertung dar (insgesamt $[[o.n]]$ Spiele).

Kreuzen Sie den Median der Datenliste an, die dem Säulendiagramm zugrunde liegt.''',
     'Die Datenliste enthält jede Toranzahl so oft, wie die Säule hoch ist. Gesucht ist der mittlere Wert der geordneten Liste.',
     'Die geordnete Liste hat $[[o.n]]$ Werte; der Median ist $[[o.m]]$.', figs=FIG)

# ---------------------------------------------------------------- 1_402 Nettojahreseinkommen (1 aus 4, gewichtetes Mittel)
GR = [('Arbeiter:innen', 'Angestellte', 'Vertragsbedienstete', 'Beamt:innen'), ('Vertrieb', 'Produktion', 'Verwaltung', 'Management'),
      ('Lehrlinge', 'Fachkräfte', 'Meister:innen', 'Leitung')]
V = []
for names, ps, base in G.grid(GR, [(40, 47, 8, 5), (30, 50, 15, 5), (25, 45, 20, 10), (52, 30, 12, 6), (35, 40, 18, 7)], [(14062, 24141, 22853, 35708), (18500, 26400, 23400, 41200), (12800, 21900, 27300, 38600)], n=60):
    w = sum(p * b for p, b in zip(ps, base)) / 100
    cand = [w, sum(base) / 4, st.median(base), sum(p * b for p, b in zip(sorted(ps), base)) / 100]
    lab = [f'rund ${th(round(c))}$ Euro' for c in cand]
    if len(set(lab)) < 4:
        continue
    addmc(V, lab, **{f'g{i}': names[i] for i in range(4)}, **{f'p{i}': ps[i] for i in range(4)}, **{f'b{i}': th(base[i]) for i in range(4)}, w=th(round(w)))
G.mc('durchschnittseinkommen-gewichtetes-mittel', '1_402', 'Nettojahreseinkommen', 2, 2, TAGS + ['arithmetisches-mittel', 'gewichtetes-mittel'], V, 21, 'Nettojahreseinkommen', 'WS 1.3',
     '''In einem Land verteilen sich die unselbstständig Erwerbstätigen einer Branche wie folgt: $[[o.p0]]\\,\\%$ [[o.g0]], $[[o.p1]]\\,\\%$ [[o.g1]], $[[o.p2]]\\,\\%$ [[o.g2]] und $[[o.p3]]\\,\\%$ [[o.g3]].

Die nachstehende Tabelle zeigt das durchschnittliche Nettojahreseinkommen (arithmetisches Mittel) dieser Gruppen.

Kreuzen Sie das durchschnittliche Nettojahreseinkommen (arithmetisches Mittel) aller Erwerbstätigen dieser Branche an.''',
     'Gewichtetes arithmetisches Mittel: Jeder Gruppenmittelwert zählt mit seinem Anteil.',
     '$\\bar{x} = 0{,}[[o.p0]] \\cdot [[o.b0]] + \\ldots \\approx [[o.w]]$ Euro (gewichtet mit den Anteilen).',
     figs=tablefig(['Gruppe', 'arithmetisches Mittel des Nettojahreseinkommens (in Euro)'], [[f'[[o.g{i}]]', f'$[[o.b{i}]]$'] for i in range(4)]), calc=True)

# ---------------------------------------------------------------- 1_330 Boxplot-Analyse (2 aus 5)
Q = ['mi', 'q1', 'md', 'q3', 'ma']
V = []
tries = 0
while len(V) < 60 and tries < 6000:
    tries += 1
    M = sorted(R.sample(range(1, 15), 5))
    B = sorted(R.sample(range(0, 13), 5))
    true, false = [], []
    true.append(f'Mindestens $75\\,\\%$ der befragten Mädchen haben einen Schulweg von mindestens ${M[1]}$ km.')
    (true if M[2] == B[2] else false).append('Der Median der erhobenen Daten ist bei Burschen und Mädchen gleich.')
    for x in sorted(set(M[1:4]) & set(B[1:4])):
        pm = 50 if x >= M[2] else (25 if x >= M[1] else None)
        pb = 75 if x >= B[3] else (50 if x >= B[2] else None)
        if pm and pb:
            true.append(f'Mindestens ${pm}\\,\\%$ der Mädchen und mindestens ${pb}\\,\\%$ der Burschen haben einen Schulweg, der kürzer oder gleich ${x}$ km ist.')
    true.append(f'Mindestens $50\\,\\%$ der befragten Burschen haben einen Schulweg zwischen ${B[1]}$ km und ${B[3]}$ km.')
    false.append(f'Höchstens $40\\,\\%$ der befragten Burschen haben einen Schulweg zwischen ${B[1]}$ km und ${B[3]}$ km.')
    (true if M[4] - M[0] == B[4] - B[0] else false).append('Die Spannweite ist bei den Umfragedaten der Burschen genauso groß wie bei den Umfragedaten der Mädchen.')
    (true if M[3] - M[1] > B[3] - B[1] else false).append('Der Interquartilsabstand ist bei den Mädchen größer als bei den Burschen.')
    false.append(f'Genau $25\\,\\%$ der Burschen wohnen genau ${B[1]}$ km von der Schule entfernt.')
    true, false = uniq(true, false)
    kw = {f'm{q}': v for q, v in zip(Q, M)}
    kw.update({f'b{q}': v for q, v in zip(Q, B)})
    add2(V, R, true, false, **kw)
G.mc2('schulweg-zwei-boxplots-aussagen', '1_330', 'Boxplot-Analyse', 2, 3, TAGS + ['boxplot', 'quartile'], V, 22, 'Boxplot-Analyse', 'WS 1.3',
      '''Alle Mädchen und Burschen einer Schulklasse wurden über die Länge ihres Schulweges befragt. Die beiden Kastenschaubilder (Boxplots) geben Auskunft über ihre Antworten (Entfernung des Wohnortes in km).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Zwischen benachbarten Kennzahlen (Minimum, Quartile, Maximum) liegt jeweils etwa ein Viertel der Daten. Spannweite $=$ Maximum $-$ Minimum, Interquartilsabstand $= q_3 - q_1$.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=boxfig([('Mädchen', 'm'), ('Burschen', 'b')], ('0', '15'), 1, 'Zwei Boxplots der Schulweglängen in km: Mädchen mit Minimum [[o.mmi]], Quartilen [[o.mq1]], [[o.mmd]], [[o.mq3]] und Maximum [[o.mma]]; Burschen mit Minimum [[o.bmi]], Quartilen [[o.bq1]], [[o.bmd]], [[o.bq3]] und Maximum [[o.bma]].', unit='km'))

# ---------------------------------------------------------------- 1_162 Geordnete Urliste (2 aus 5)
NAMES = ['Fritz', 'Susi', 'Michael', 'Martin', 'Angelika', 'Paula', 'Max', 'Hubert', 'Lisa', 'Emre', 'Lena']
V = []
tries = 0
while len(V) < 60 and tries < 6000:
    tries += 1
    n = R.choice([7, 9])
    xs = sorted(R.choice(range(0, 11)) for _ in range(n))
    m, mean = med(xs), sum(xs) / n
    cnt = {v: xs.count(v) for v in xs}
    mo = [v for v in cnt if cnt[v] == max(cnt.values())]
    if len(mo) > 1 or abs(m - mean) < 0.2:
        continue
    nm = NAMES[:n]
    true, false = [], []
    ys = xs[:]
    ys[0] += 1
    (true if med(ys) > m else false).append(f'Der Median würde sich erhöhen, wenn {nm[0]} um eine Stunde mehr fernsehen würde.')
    (true if m < mean else false).append('Der Median ist kleiner als das arithmetische Mittel der Fernsehstunden.')
    (true if m > mean else false).append('Der Median ist größer als das arithmetische Mittel der Fernsehstunden.')
    true.append(f'Die Spannweite der Fernsehstunden beträgt ${xs[-1] - xs[0]}$.')
    for wrong in (xs[-1] - xs[1], xs[-2] - xs[0], xs[-1]):
        if wrong != xs[-1] - xs[0]:
            false.append(f'Die Spannweite der Fernsehstunden beträgt ${wrong}$.')
            break
    true.append(f'Das arithmetische Mittel würde sich erhöhen, wenn {nm[-1]} anstelle von ${xs[-1]}$ Stunden ${xs[-1] + 2}$ Stunden fernsehen würde.')
    false.append(f'Der Median würde sich erhöhen, wenn {nm[-1]} anstelle von ${xs[-1]}$ Stunden ${xs[-1] + 2}$ Stunden fernsehen würde.')
    true.append(f'Der Modus ist ${mo[0]}$.')
    if xs[-1] != mo[0]:
        false.append(f'Der Modus ist ${xs[-1]}$.')
    true, false = uniq(true, false)
    kw = {f'n{i}': nm[i] if i < n else '–' for i in range(9)}
    kw.update({f'x{i}': xs[i] if i < n else '–' for i in range(9)})
    add2(V, R, true, false, n=n, **kw)
G.mc2('geordnete-urliste-fernsehstunden', '1_162', 'Geordnete Urliste', 1, 3, TAGS + ['median', 'modus', 'arithmetisches-mittel', 'spannweite'], V, 22, 'Geordnete Urliste', 'WS 1.3',
      '''$[[o.n]]$ Kinder wurden dahingehend befragt, wie viele Stunden sie am Wochenende fernsehen. Die nachstehende Tabelle gibt ihre Antworten wieder (Zeilen mit „–“ bleiben leer).

Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      'Median: mittlerer Wert der geordneten Liste; Modus: häufigster Wert; Spannweite: größter minus kleinster Wert. Der Median ändert sich nur, wenn sich die Mitte der Liste ändert.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3,
      figs=tablefig(['Kind', 'Fernsehstunden'], [[f'[[o.n{i}]]', f'[[o.x{i}]]'] for i in range(9)]))

# ---------------------------------------------------------------- 1_140 Eigenschaften des arithmetischen Mittels (2 aus 5)
TRUE = ['Das arithmetische Mittel kann durch Ausreißer stark beeinflusst werden.',
        'Multipliziert man das arithmetische Mittel mit der Anzahl der Messwerte, so erhält man immer die Summe aller Messwerte.',
        'Das arithmetische Mittel liegt immer zwischen dem kleinsten und dem größten Messwert (einschließlich).',
        'Erhöht man jeden Messwert um denselben Betrag $c$, so erhöht sich auch das arithmetische Mittel um $c$.',
        'Die Summe der Abweichungen aller Messwerte vom arithmetischen Mittel ist null.',
        'Verdoppelt man jeden Messwert, so verdoppelt sich auch das arithmetische Mittel.']
FALSE = ['Das arithmetische Mittel teilt die geordnete Liste der Messwerte immer in eine untere und eine obere Teilliste mit jeweils gleich vielen Messwerten.',
         'Das arithmetische Mittel kann für alle Arten von Daten (auch für Merkmale wie Lieblingsfarben) sinnvoll berechnet werden.',
         'Das arithmetische Mittel ist immer gleich einem der Messwerte.',
         'Das arithmetische Mittel ist immer gleich dem häufigsten Messwert.',
         'Das arithmetische Mittel ändert sich nicht, wenn man einen Messwert durch einen größeren ersetzt.',
         'Das arithmetische Mittel ist immer größer als der Median.',
         'Das arithmetische Mittel zweier Teillisten ist immer der Mittelwert der beiden Teilmittelwerte.']
V = []
for t in itertools.combinations(TRUE, 2):
    for f in itertools.combinations(FALSE, 3):
        V.append({'R1': t[0], 'R2': t[1], 'F1': f[0], 'F2': f[1], 'F3': f[2]})
R.shuffle(V)
G.mc2('eigenschaften-arithmetisches-mittel', '1_140', 'Eigenschaften des arithmetischen Mittels', 1, 2, TAGS + ['arithmetisches-mittel'], V[:60], 24, 'Eigenschaften des arithmetischen Mittels', 'WS 1.4',
      '''Gegeben ist das arithmetische Mittel $\\bar{x}$ von Messwerten.

Welche der folgenden Eigenschaften treffen für das arithmetische Mittel zu? Kreuzen Sie die beiden zutreffenden Aussagen an.''',
      '$\\bar{x} = \\frac{x_1 + x_2 + \\ldots + x_n}{n}$. Überlegen Sie bei jeder Aussage ein kleines Gegenbeispiel, etwa die Liste $1, 2, 9$.',
      'Richtig sind: [[o.R1]] [[o.R2]] Gegenbeispiel $1, 2, 9$: $\\bar{x} = 4$ ist kein Messwert und teilt die Liste nicht in gleich große Hälften.', nR=2, nF=3)
