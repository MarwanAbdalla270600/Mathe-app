"""Altmatura AHS, Haupttermin 2020 – Teil 2 (Aufgaben 26–28). Fallschirmsprung ist vollständig als SRDP-Aufgaben vorhanden."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip

R = random.Random(2010)
GT = 'Ergänzen Sie die Textlücken so, dass eine richtige Aussage entsteht.'


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


skip('ahs-2020-PT1-2-25', 'im-srdp-pool', 'Fallschirmsprung: alle Teile als SRDP-Aufgaben (Zeitpunkt/Beschleunigung, Fallgesetz, Luftwiderstand)')

# ---------------------------------------------------------------- 26 Wachstumsprozesse
T = Alt('ahs-2020-PT1-2-26', 'wachstumsprozesse', 'Wachstumsprozesse', ['typ 2', 'differenzengleichung', 'beschraenktes-wachstum', 'gleichungssystem', 'exponentialfunktion'],
        grade=12, diff=4, mins=25)
T.context = ('Die Differenzengleichung $N_{t+1} - N_t = r \\cdot (S - N_t)$ beschreibt ein Wachstum ($N_t$ … Bestand zum Zeitpunkt $t$, $r > 0$ … Wachstumskonstante, '
             '$S$ … obere Kapazitätsgrenze).')
T.mc('a1', 'FA 5.4', 'Auf einem Kreuzfahrtschiff mit [[o.P]] Passagieren erkranken ab $t = 0$ (niemand ist krank) jeden Tag [[o.pp]] % der noch nicht erkrankten Passagiere. '
     '$N_t$ ist die Anzahl der Erkrankten nach $t$ Tagen. Welche Differenzengleichung gilt?', 'Neu erkrankt pro Tag = Prozentsatz · (noch Gesunde).',
     '$N_{t+1} = N_t + [[o.p]] \\cdot ([[o.P]] - N_t)$ mit $N_0 = 0$')
T.mc('a2', 'FA 5.4', 'Nach wie vielen Tagen sind erstmals mehr als [[o.g]] % der Passagiere erkrankt?',
     'Es gilt $N_t = [[o.P]] \\cdot (1 - [[o.q]]^t)$ – oder die Differenzengleichung schrittweise anwenden.',
     '$1 - [[o.q]]^t > [[o.gd]] \\Leftrightarrow t > \\frac{\\ln([[o.rest]])}{\\ln([[o.q]])} \\approx [[o.tx]]$, also nach [[o.td]] Tagen')
T.mc('b1', 'AG 2.1', 'Die Differenzengleichung lässt sich in der Form $N_{t+1} = a \\cdot N_t + b$ schreiben. Wie lassen sich $r$ und $S$ durch $a$ und $b$ ausdrücken?',
     'Ausmultiplizieren: $N_{t+1} = (1 - r) \\cdot N_t + r S$, dann Koeffizienten vergleichen.', '$a = 1 - r$, $b = r S$ ⇒ $r = 1 - a$, $S = \\frac{b}{1 - a}$')
T.mc('b2', 'AG 2.5', 'Eine Bakterienkultur bedeckt zum Zeitpunkt $t$ (in h) die Fläche $N_t$ (in cm²): $N_0 = [[o.N0]]$, $N_1 = [[o.N1]]$, $N_2 = [[o.N2]]$. '
     'Für welche Werte von $a$ und $b$ gilt $N_{t+1} = a \\cdot N_t + b$?', 'Zwei Gleichungen: $N_1 = a N_0 + b$ und $N_2 = a N_1 + b$.',
     '$[[o.N1]] = [[o.N0]] a + b$, $[[o.N2]] = [[o.N1]] a + b$ ⇒ $a \\approx [[o.av]]$, $b \\approx [[o.bv]]$')
T.mc('c1', 'FA 5.2', 'Ein neuer Impfstoff: In der ersten Woche kaufen ihn [[o.K1T]] Personen. Die Anzahl der Käufer/innen innerhalb von $t$ Wochen ist $f(t) = [[o.MM]] \\cdot (1 - e^{-k \\cdot t})$. '
     'Wie groß ist $k$?', '$f(1) = [[o.K1]]$ nach $k$ lösen.', '$e^{-k} = 1 - \\frac{[[o.K1]]}{[[o.MM]]} \\Rightarrow k \\approx [[o.kv]]$')
T.mc('c2', 'FA 5.2', 'Nach wie vielen Wochen haben erstmals [[o.HT]] Personen den Impfstoff gekauft?', '$f(t_0) = [[o.H]]$ nach $t_0$ lösen.',
     '$t_0 = -\\frac{\\ln(1 - [[o.hq]])}{k} \\approx [[o.t0]]$ Wochen')
V = []
for (P, pp, g), (N0, a0, b0), (MM, K1, H) in grid([(2000, 5, 25), (1500, 4, 30), (3000, 6, 40), (2400, 8, 50), (1800, 3, 20)],
                                                  [(5.0, 0.96, 5.0), (4.0, 0.92, 6.0), (6.0, 0.95, 4.0), (3.0, 0.9, 7.0), (5.0, 0.94, 5.5)],
                                                  [(1000000, 15000, 500000), (800000, 20000, 400000), (500000, 12000, 300000), (1200000, 30000, 600000)]):
    p = pp / 100
    q = 1 - p
    tx = math.log(1 - g / 100) / math.log(q)
    td = math.floor(tx) + 1
    N1 = round(a0 * N0 + b0, 2)
    N2 = round(a0 * N1 + b0, 2)
    av = (N2 - N1) / (N1 - N0)
    bv = N1 - av * N0
    k = -math.log(1 - K1 / MM)
    t0 = -math.log(1 - H / MM) / k
    V.append(dict(P=P, pp=pp, p=dm(p), q=dm(q), g=g, gd=dm(g / 100), rest=dm(1 - g / 100), tx=dm(round(tx, 2)), td=td,
                  a1A=f'$N_{{t+1}} = N_t + {dm(p)} \\cdot ({P} - N_t)$', a1B=f'$N_{{t+1}} = N_t + {dm(p)} \\cdot N_t$',
                  a1C=f'$N_{{t+1}} = {dm(p)} \\cdot ({P} - N_t)$', a1D=f'$N_{{t+1}} = N_t + {dm(p)} \\cdot {P}$',
                  a2A=f'nach {td} Tagen', a2B=f'nach {td - 1} Tagen', a2C=f'nach {math.ceil(g / pp)} Tagen' if math.ceil(g / pp) not in (td, td - 1) else f'nach {td + 2} Tagen',
                  a2D=f'nach {math.ceil(math.log(g / 100) / math.log(q))} Tagen' if math.ceil(math.log(g / 100) / math.log(q)) not in (td, td - 1) else f'nach {td + 3} Tagen',
                  b1A='$r = 1 - a$, $S = \\frac{b}{1 - a}$', b1B='$r = a - 1$, $S = \\frac{b}{a - 1}$', b1C='$r = 1 - a$, $S = b \\cdot (1 - a)$', b1D='$r = a$, $S = \\frac{b}{a}$',
                  N0=dm(N0), N1=dm(N1), N2=dm(N2), av=dm(round(av, 4)), bv=dm(round(bv, 3)),
                  b2A=f'$a \\approx {dm(round(av, 4))}$, $b \\approx {dm(round(bv, 3))}$', b2B=f'$a \\approx {dm(round(N1 / N0, 4))}$, $b = 0$',
                  b2C=f'$a \\approx {dm(round(N2 / N1, 4))}$, $b \\approx {dm(round(N1 - N2 / N1 * N0, 3))}$', b2D=f'$a \\approx {dm(round(bv, 4))}$, $b \\approx {dm(round(av, 3))}$',
                  MM=MM, K1=K1, K1T=th(K1), H=H, HT=th(H), hq=dm(H / MM), kv=dm(round(k, 5)), t0=dm(round(t0, 2)),
                  c1A=f'$k \\approx {dm(round(k, 5))}$', c1B=f'$k \\approx {dm(round(K1 / MM, 5))}$', c1C=f'$k \\approx {dm(round(math.log(MM / K1), 5))}$',
                  c1D=f'$k \\approx {dm(round(-math.log(K1 / MM) / 100, 5))}$',
                  c2A=f'nach rund {de(round(t0, 2))} Wochen', c2B=f'nach rund {de(round(H / K1, 2))} Wochen', c2C=f'nach rund {de(round(t0 / 2, 2))} Wochen',
                  c2D=f'nach rund {de(round(-math.log(H / MM) / k, 2))} Wochen' if abs(H / MM - 0.5) > 0.01 else f'nach rund {de(round(t0 * 1.44, 2))} Wochen'))
T.write(V)

# ---------------------------------------------------------------- 27 Quiz mit Spielbrett
T = Alt('ahs-2020-PT1-2-27', 'quiz-mit-spielbrett', 'Quiz mit Spielbrett', ['typ 2', 'baumdiagramm', 'binomialverteilung', 'erwartungswert', 'normalverteilung', 'wendestelle'],
        grade=12, diff=4, mins=25)
T.context = ('Bei einem Quiz werden Ja/Nein-Fragen gestellt. Eine Spielfigur steht zu Beginn auf dem Feld 0 eines Spielbretts mit den Feldern …, −2, −1, 0, 1, 2, …. '
             'Bei jeder richtigen Antwort wird sie um ein Feld nach rechts, bei jeder falschen um ein Feld nach links gezogen. Jede Frage wird unabhängig von den anderen beantwortet.')
T.mc('a1', 'WS 2.3', 'Das Quiz endet, sobald die Figur auf dem Feld 2 steht. $A$ ist das Ereignis, dass die Figur nach höchstens 4 Fragen auf Feld 2 steht; jede Frage wird mit '
     'Wahrscheinlichkeit $p$ richtig beantwortet. Welcher Term beschreibt $P(A)$?',
     'Feld 2 kann man nur nach einer geraden Anzahl von Fragen erreichen. Nach 4 Fragen: 3 richtig, 1 falsch – aber nicht die ersten beiden richtig.',
     'Nach 2 Fragen: $p^2$. Nach genau 4 Fragen: Pfade „falsch, richtig, richtig, richtig“ und „richtig, falsch, richtig, richtig“, also $P(A) = p^2 + 2p^3(1-p)$.')
T.mc('a2', 'AN 3.3', 'Für welches $p \\in [0; 1]$ wächst $P(A) = p^2 + 2p^3(1-p)$ am stärksten?',
     'Die Änderungsrate ist am größten, wo die 2. Ableitung null ist.', '$P\'\'(p) = 2 + 12p - 24p^2 = 0 \\Rightarrow p = \\frac{3 + \\sqrt{21}}{12} \\approx 0{,}632$')
T.mc('b1', 'WS 3.1', 'Maria werden genau [[o.n]] Fragen gestellt; sie beantwortet jede mit Wahrscheinlichkeit [[o.pT]] richtig. $Y$ ist das Feld, auf dem die Figur danach steht. '
     'Wie groß ist $E(Y)$?', 'Mit $X$ = Anzahl der richtigen Antworten gilt $Y = X - ([[o.n]] - X) = 2X - [[o.n]]$.',
     '$E(Y) = 2 \\cdot E(X) - [[o.n]] = 2 \\cdot [[o.EX]] - [[o.n]] = [[o.EY]]$')
T.mc('b2', 'WS 3.4', '$Y$ wird durch eine normalverteilte Zufallsvariable $Z$ mit $E(Z) = E(Y)$ und $\\sigma = [[o.s]]$ angenähert. '
     'Für welches um $E(Z)$ symmetrische Intervall $[z_1; z_2]$ gilt $P(z_1 \\leq Z \\leq z_2) = [[o.cT]]$ %?', '[[o.hint]]',
     '$\\lbrack [[o.EY]] - [[o.zk]] \\cdot [[o.s]]; [[o.EY]] + [[o.zk]] \\cdot [[o.s]] \\rbrack$, also [[o.b2A]]')
T.mc('c1', 'WS 2.3', 'Maria rät bei jeder Frage (Wahrscheinlichkeit 0,5 für richtig). Für gerades $n \\geq 2$ ist $M(n) = \\binom{n}{n/2} \\cdot 0{,}5^n$. Was gibt $M(n)$ an?',
     'Wann gilt $\\binom{n}{n/2}$? – genau die Hälfte der Antworten richtig.', 'Die Wahrscheinlichkeit, dass die Figur nach $n$ Fragen wieder auf dem Feld 0 steht.')
T.mc('c2', 'FA 3.2', 'Für gerades $n \\geq 10$ gilt näherungsweise $\\tilde M(n) = \\sqrt{\\frac{2}{\\pi \\cdot n}}$. Für welches $n^*$ gilt $\\tilde M(n^*) = [[o.fr]] \\cdot \\tilde M(n)$?',
     '$\\tilde M$ ist proportional zu $\\frac{1}{\\sqrt{n}}$.', '$\\frac{1}{\\sqrt{n^*}} = [[o.fr]] \\cdot \\frac{1}{\\sqrt{n}} \\Rightarrow n^* = [[o.fac]] n$')
ZK = {95.4: (2, 'Etwa 95,4 % liegen im Bereich $\\mu \\pm 2\\sigma$.'), 68.3: (1, 'Etwa 68,3 % liegen im Bereich $\\mu \\pm \\sigma$.'),
      99.7: (3, 'Etwa 99,7 % liegen im Bereich $\\mu \\pm 3\\sigma$.')}
V = []
for n, pT, s, cc, (fr, fac) in grid([100, 50, 80, 120], [0.8, 0.7, 0.6, 0.75], [4, 5, 6, 8], [95.4, 68.3, 99.7],
                                    [('\\frac{1}{2}', 4), ('\\frac{1}{3}', 9), ('\\frac{1}{4}', 16), ('2', '\\frac{1}{4}')]):
    EX = n * pT
    EY = 2 * EX - n
    if EY != int(EY):
        continue
    EY = int(EY)
    zk, hint = ZK[cc]
    iv = lambda a, b: f'$[{a}; {b}]$'
    V.append(dict(n=n, pT=de(pT), EX=dm(EX), EY=EY, s=s, cT=de(cc), zk=zk, hint=hint, fr=fr, fac=fac,
                  a1A='$p^2 + 2p^3 \\cdot (1-p)$', a1B='$p^2 + p^3 \\cdot (1-p)$', a1C='$p^2 + 4p^3 \\cdot (1-p)$', a1D='$p^2 + p^4$',
                  a2A='$p \\approx 0{,}632$', a2B='$p = 0{,}5$', a2C='$p = 1$', a2D='$p \\approx 0{,}842$',
                  b1A=f'$E(Y) = {EY}$', b1B=f'$E(Y) = {dm(EX)}$', b1C=f'$E(Y) = {dm(n - EX)}$', b1D=f'$E(Y) = {n}$',
                  b2A=iv(EY - zk * s, EY + zk * s), b2B=iv(EY - s, EY + s) if zk != 1 else iv(EY - 2 * s, EY + 2 * s),
                  b2C=iv(round(EX - zk * s), round(EX + zk * s)), b2D=iv(EY - zk * s * s // 2, EY + zk * s * s // 2) if s != 2 else iv(EY - 9, EY + 9),
                  c1A='die Wahrscheinlichkeit, dass die Figur nach $n$ Fragen auf dem Feld 0 steht',
                  c1B='die Wahrscheinlichkeit, dass die Figur nach $n$ Fragen auf dem Feld $\\frac{n}{2}$ steht',
                  c1C='die erwartete Anzahl richtiger Antworten bei $n$ Fragen',
                  c1D='die Wahrscheinlichkeit, dass mindestens die Hälfte der $n$ Antworten richtig ist',
                  c2A=f'$n^* = {fac} n$', c2B='$n^* = 2 n$',
                  c2C='$n^* = \\sqrt{2} \\cdot n$' if fac != '\\frac{1}{4}' else '$n^* = \\frac{1}{2} n$', c2D='$n^* = \\frac{n}{2}$' if fac != '\\frac{1}{4}' else '$n^* = \\frac{1}{16} n$'))
T.write(V)

# ---------------------------------------------------------------- 28 Ozonmessungen
T = Alt('ahs-2020-PT1-2-28', 'ozonmessungen', 'Ozonmessungen', ['typ 2', 'bewegung', 'indirekte-proportionalitaet', 'kugel', 'quadratische-funktion', 'integral'],
        grade=12, diff=4, mins=25)
T.context = 'Mithilfe von Wetterballons werden Ozonkonzentrationen in unterschiedlichen Atmosphärenschichten gemessen.'
T.mc('a1', 'AN 4.3', 'Ein Wetterballon startet auf [[o.h0]] m Seehöhe aus dem Stillstand und steigt lotrecht mit der konstanten Beschleunigung [[o.aT]] m/s², bis er zum Zeitpunkt $t_1$ '
     'die Geschwindigkeit [[o.vT]] m/s erreicht. Wie hoch über der Station ist er zum Zeitpunkt $t_1$?',
     '$v(t) = [[o.a]] t$, $s(t) = \\frac{[[o.a]]}{2} t^2$.', '$t_1 = \\frac{[[o.v]]}{[[o.a]]} = [[o.t1]]$ s, $s(t_1) = \\frac{[[o.a]]}{2} \\cdot [[o.t1]]^2 = [[o.s1]]$ m')
T.mc('a2', 'AN 4.3', 'Ab $t_1$ steigt der Ballon mit konstant [[o.vT]] m/s weiter. Das Messgerät startet auf 2 km Seehöhe. Wie viele Sekunden nach dem Start beginnt die Aufzeichnung?',
     'Restliche Höhe bis 2000 m Seehöhe mit konstanter Geschwindigkeit.', '$t_1 + \\frac{2000 - [[o.h0]] - [[o.s1]]}{[[o.v]]} \\approx [[o.tg]]$ s')
T.mc('b1', 'FA 1.7', 'Ein Ballon hat bei 1013,25 hPa das Volumen [[o.V0T]] m³. Für den Luftdruck gilt $p(h) = 1013{,}25 \\cdot \\left(1 - \\frac{0{,}0065 \\cdot h}{288{,}15}\\right)^{5{,}255}$ '
     '($h$ in m, $p$ in hPa). Luftdruck und Ballonvolumen $V(h)$ sind indirekt proportional. Welche Gleichung beschreibt $V(h)$?',
     'Indirekt proportional: $p(h) \\cdot V(h)$ ist konstant.', '$V(h) \\cdot p(h) = [[o.V0]] \\cdot 1013{,}25 \\Rightarrow$ [[o.b1A]]')
T.mc('b2', 'AG 4.1', 'Der Ballon ist näherungsweise kugelförmig und zerplatzt auf [[o.hbT]] m Seehöhe. Wie groß ist dann sein Durchmesser?',
     'Volumen $V(h)$ berechnen, dann $V = \\frac{\\pi d^3}{6}$ nach $d$ lösen.', '$V \\approx [[o.Vb]]$ m³, $d = \\sqrt[3]{\\frac{6V}{\\pi}} \\approx [[o.d]]$ m')
T.mc('c1', 'FA 2.2', 'Die Gesamtozondichte wird durch eine quadratische Funktion $f$ beschrieben ($h$ in km, $f(h)$ in DU/km). Der höchste Wert [[o.fm]] DU/km tritt in [[o.hm]] km Höhe auf, '
     'in [[o.h2]] km Höhe beträgt er [[o.f2]] DU/km. Welche Funktionsgleichung hat $f$?', 'Scheitelform $f(h) = a \\cdot (h - [[o.hm]])^2 + [[o.fm]]$.',
     '$[[o.f2]] = a \\cdot [[o.dd2]] + [[o.fm]] \\Rightarrow a = [[o.af]]$')
T.mc('c2', 'AN 4.3', '1 DU entspricht einer 0,01 mm dicken Schicht reinen Ozons. Die Schichtdicke für das Gesamtozon zwischen [[o.u]] km und [[o.h2]] km ist $\\int_{[[o.u]]}^{[[o.h2]]} f(h)\\,\\mathrm{d}h$ DU. '
     'Wie dick ist diese Schicht?', 'Integral berechnen (in DU) und mit 0,01 mm multiplizieren.', '$\\int_{[[o.u]]}^{[[o.h2]]} f(h)\\,\\mathrm{d}h \\approx [[o.I]]$ DU, also [[o.c2A]]')


def pr(h):
    return 1013.25 * (1 - 0.0065 * h / 288.15) ** 5.255


V = []
for (h0, a, v), (V0, hb), (fm, hm, h2, f2, u) in grid([(220, 0.125, 6), (180, 0.1, 5), (250, 0.2, 6), (300, 0.15, 4.5), (200, 0.25, 5)],
                                                     [(6.3, 27873.6), (5.5, 30000), (7.0, 25000), (6.0, 32000), (4.8, 28500)],
                                                     [(36, 22, 37, 1, 7), (32, 24, 38, 2, 10), (40, 20, 35, 4, 5), (30, 23, 36, 3, 10)]):
    t1 = v / a
    s1 = a / 2 * t1 ** 2
    tg = t1 + (2000 - h0 - s1) / v
    Vb = V0 * 1013.25 / pr(hb)
    d = (6 * Vb / math.pi) ** (1 / 3)
    af = (f2 - fm) / (h2 - hm) ** 2
    assert fm + af * (u - hm) ** 2 >= 0
    I = af * ((h2 - hm) ** 3 - (u - hm) ** 3) / 3 + fm * (h2 - u)
    V.append(dict(h0=h0, a=dm(a), aT=de(a), v=dm(v), vT=de(v), t1=dm(t1), s1=dm(round(s1, 2)), tg=dm(round(tg, 2)),
                  a1A=f'{de(round(s1, 2))} m', a1B=f'{de(round(a * t1 ** 2, 2))} m', a1C=f'{de(round(s1 + h0, 2))} m', a1D=f'{de(round(v * t1 ** 2 / 2, 2))} m',
                  a2A=f'rund {de(round(tg, 2))} s', a2B=f'rund {de(round(2000 / v, 2))} s', a2C=f'rund {de(round((2000 - h0) / v, 2))} s',
                  a2D=f'rund {de(round(t1 + (2000 - s1) / v, 2))} s',
                  V0T=de(V0), V0=dm(V0), hbT=th(hb) if hb == int(hb) else de(hb),
                  b1A=f'$V(h) = \\frac{{{dm(V0)}}}{{\\left(1 - \\frac{{0{{,}}0065 \\cdot h}}{{288{{,}}15}}\\right)^{{5{{,}}255}}}}$',
                  b1B=f'$V(h) = {dm(V0)} \\cdot \\left(1 - \\frac{{0{{,}}0065 \\cdot h}}{{288{{,}}15}}\\right)^{{5{{,}}255}}$',
                  b1C=f'$V(h) = \\frac{{{dm(V0)}}}{{1013{{,}}25 \\cdot \\left(1 - \\frac{{0{{,}}0065 \\cdot h}}{{288{{,}}15}}\\right)^{{5{{,}}255}}}}$',
                  b1D=f'$V(h) = {dm(V0)} \\cdot 1013{{,}}25 \\cdot \\left(1 - \\frac{{0{{,}}0065 \\cdot h}}{{288{{,}}15}}\\right)^{{5{{,}}255}}$',
                  Vb=dm(round(Vb, 1)), d=dm(round(d, 2)),
                  b2A=f'rund {de(round(d, 2))} m', b2B=f'rund {de(round((3 * Vb / (4 * math.pi)) ** (1 / 3), 2))} m', b2C=f'rund {de(round((6 * V0 / math.pi) ** (1 / 3), 2))} m',
                  b2D=f'rund {de(round(Vb ** 0.5, 2))} m',
                  fm=fm, hm=hm, h2=h2, f2=f2, u=u, dd2=(h2 - hm) ** 2, af=dm(round(af, 5)), I=dm(round(I, 2)),
                  c1A=f'$f(h) = {dm(round(af, 5))} \\cdot (h - {hm})^2 + {fm}$', c1B=f'$f(h) = {dm(round(-af, 5))} \\cdot (h - {hm})^2 + {fm}$',
                  c1C=f'$f(h) = {dm(round(af, 5))} \\cdot (h + {hm})^2 + {fm}$', c1D=f'$f(h) = {dm(round((f2 - fm) / (h2 - hm), 5))} \\cdot (h - {hm})^2 + {fm}$',
                  c2A=f'rund {de(round(I * 0.01, 3))} mm', c2B=f'rund {de(round(I, 2))} mm', c2C=f'rund {de(round(I * 0.1, 3))} mm', c2D=f'rund {de(round(I * 0.001, 4))} mm'))
T.write(V)
