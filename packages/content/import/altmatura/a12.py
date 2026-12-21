"""Altmatura AHS, Haupttermin 2019 – Teil 2 (Aufgaben 25–28)."""
import itertools, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2012)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def th(x):
    return f'{x:,}'.replace(',', '.')


# ---------------------------------------------------------------- 25 Zuverlässigkeit eines Systems
T = Alt('ahs-2019-PT1-2-25', 'zuverlaessigkeit-eines-systems', 'Zuverlässigkeit eines Systems', ['typ 2', 'wahrscheinlichkeit', 'seriensystem', 'parallelsystem', 'monotonie'],
        grade=11, diff=4, mins=25)
T.context = ('Ein System besteht aus Bauteilen, die unabhängig voneinander funktionieren oder ausfallen. Die Zuverlässigkeit ist die Wahrscheinlichkeit, dass ein Bauteil bzw. '
             'das System funktioniert; die Gegenwahrscheinlichkeit heißt Ausfallwahrscheinlichkeit. Ein **Seriensystem** funktioniert genau dann, wenn alle Bauteile '
             'funktionieren; ein **Parallelsystem** genau dann, wenn mindestens ein Bauteil funktioniert.')
T.mc('a1', 'WS 2.3', 'System A ist ein Seriensystem aus den Bauteilen $T_1$ (Zuverlässigkeit $p_1$) und $T_2$ (Zuverlässigkeit $p_2$). Welche Formel beschreibt seine Zuverlässigkeit $z_A$?',
     'Beide Bauteile müssen funktionieren.', '$z_A(p_1, p_2) = p_1 \\cdot p_2$')
T.mc('a2', 'WS 2.3', 'Bei einem Seriensystem aus zwei Bauteilen mit je $p = [[o.p]]$ soll die Ausfallwahrscheinlichkeit auf [[o.frT]] des aktuellen Werts gesenkt werden. '
     'Welche Zuverlässigkeit $p_{neu}$ muss jedes Bauteil dann haben?', 'Aktuelle Ausfallwahrscheinlichkeit $1 - p^2$; neue: [[o.frT]] davon.',
     '$1 - p_{neu}^2 = [[o.fr]] \\cdot (1 - [[o.p]]^2) = [[o.an]] \\Rightarrow p_{neu} \\approx [[o.pn]]$')
T.mc('b1', 'WS 2.3', 'System B ist ein Parallelsystem aus zwei Bauteilen mit je der Zuverlässigkeit $p$. Welche Funktionsgleichung hat $z_B(p)$?',
     'Gegenereignis: beide fallen aus.', '$z_B(p) = 1 - (1 - p)^2 = 2p - p^2$')
T.mc('b2', 'AN 3.3', 'Wie zeigt man, dass $z_B(p) = 2p - p^2$ auf $(0; 1)$ streng monoton steigend ist?', 'Vorzeichen der 1. Ableitung untersuchen.',
     '$z_B\'(p) = 2 - 2p > 0$ für alle $p < 1$.')
T.mc('c1', 'WS 2.3', 'System C (je zwei Bauteile parallel, diese beiden Blöcke in Serie) hat $z_C(p) = p^4 - 4p^3 + 4p^2$. Wie groß ist $\\frac{1 - z_C([[o.q1]])}{1 - z_C([[o.q2]])}$, '
     'und was bedeutet dieser Wert?', 'Zähler und Nenner sind Ausfallwahrscheinlichkeiten.', '$\\frac{[[o.f1]]}{[[o.f2]]} \\approx [[o.Q]]$')
T.mc('c2', 'WS 2.3', 'System D besteht aus zwei parallel geschalteten Ketten mit je zwei Bauteilen in Serie (gleiche Zuverlässigkeit $p$). Warum gilt $z_C(p) > z_D(p)$ für $0 < p < 1$?',
     'Vergleichen Sie, welche Ausfallkombinationen die Systeme überstehen – oder berechnen Sie $z_D(p) = 2p^2 - p^4$.',
     '$z_C(p) - z_D(p) = 2p^4 - 4p^3 + 2p^2 = 2p^2(1-p)^2 > 0$. Anschaulich: D übersteht jeden Ausfall, den auch C übersteht, aber nicht umgekehrt.')
V = []
for p, (fr, frT), (q1, q2) in grid([0.6, 0.7, 0.75, 0.8, 0.85, 0.9], [(0.25, 'ein Viertel'), (0.5, 'die Hälfte'), (0.2, 'ein Fünftel'), (1 / 3, 'ein Drittel')],
                                    [(0.9, 0.8), (0.95, 0.9), (0.8, 0.7), (0.9, 0.7), (0.99, 0.9)]):
    an = fr * (1 - p * p)
    pn = math.sqrt(1 - an)
    zC = lambda x: x ** 4 - 4 * x ** 3 + 4 * x ** 2
    f1, f2 = 1 - zC(q1), 1 - zC(q2)
    Q = f1 / f2
    V.append(dict(p=dm(p), fr=dm(round(fr, 4)), frT=frT, an=dm(round(an, 4)), pn=dm(round(pn, 4)), q1=dm(q1), q2=dm(q2), f1=dm(round(f1, 6)), f2=dm(round(f2, 6)),
                  Q=dm(round(Q, 4)),
                  a1A='$z_A = p_1 \\cdot p_2$', a1B='$z_A = p_1 + p_2$', a1C='$z_A = 1 - (1 - p_1)(1 - p_2)$', a1D='$z_A = 1 - p_1 \\cdot p_2$',
                  a2A=f'$p_{{neu}} \\approx {dm(round(pn, 4))}$', a2B=f'$p_{{neu}} \\approx {dm(round(1 - fr * (1 - p), 4))}$',
                  a2C=f'$p_{{neu}} \\approx {dm(round(math.sqrt(p * p / fr), 4))}$' if p * p / fr < 1 else f'$p_{{neu}} \\approx {dm(round(1 - an, 4))}$',
                  a2D=f'$p_{{neu}} \\approx {dm(round(1 - an, 4))}$' if p * p / fr < 1 else f'$p_{{neu}} \\approx {dm(round(pn * pn * pn, 4))}$',
                  b1A='$z_B(p) = 2p - p^2$', b1B='$z_B(p) = p^2$', b1C='$z_B(p) = 2p$', b1D='$z_B(p) = 1 - p^2$',
                  b2A="$z_B'(p) = 2 - 2p > 0$ für $0 < p < 1$", b2B="$z_B''(p) = -2 < 0$ für alle $p$", b2C='$z_B(0) = 0$ und $z_B(1) = 1$',
                  b2D="$z_B'(p) = 0$ hat die Lösung $p = 1$",
                  c1A=f'rund {de(round(Q, 4))}: Bei Bauteilzuverlässigkeit {de(q1)} statt {de(q2)} beträgt die Ausfallwahrscheinlichkeit des Systems nur rund {de(round(Q * 100, 2))} % der ursprünglichen.',
                  c1B=f'rund {de(round(Q, 4))}: Die Zuverlässigkeit des Systems steigt um rund {de(round(Q * 100, 2))} %.',
                  c1C=f'rund {de(round(1 / Q, 4))}: Die Ausfallwahrscheinlichkeit des Systems sinkt auf das {de(round(1 / Q, 4))}-Fache.',
                  c1D=f'rund {de(round(Q, 4))}: Das System fällt mit einer Wahrscheinlichkeit von rund {de(round(Q * 100, 2))} % aus.',
                  c2A='$z_C(p) - z_D(p) = 2p^2(1-p)^2 > 0$; C übersteht alle Ausfälle, die D übersteht, und zusätzlich manche andere.',
                  c2B='System C hat mehr Bauteile als System D.',
                  c2C='$z_D(p) = p^4$ ist für $0 < p < 1$ immer kleiner als $z_C(p)$.',
                  c2D='Seriensysteme sind immer zuverlässiger als Parallelsysteme.'))
T.write(V)

# ---------------------------------------------------------------- 26 Algenteppich
T = Alt('ahs-2019-PT1-2-26', 'algenteppich', 'Algenteppich', ['typ 2', 'exponentialfunktion', 'logistisches-wachstum', 'mittlere-aenderungsrate', 'extremstelle'],
        grade=12, diff=4, mins=25)
T.context = ('Auf einem [[o.S]] m² großen Teich wächst ein Algenteppich. Am Ende jeder Woche wird sein Flächeninhalt $A(t)$ (in m², $t$ in Wochen) gemessen:\n\n'
             '| $t$ | 0 | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|---|\n| $A(t)$ | [[o.tab]] |')
T.mc('a1', 'FA 5.1', 'In den ersten Wochen wächst der Algenteppich näherungsweise exponentiell. Welche Funktionsgleichung beschreibt $A$?',
     'Quotienten aufeinanderfolgender Werte bilden.', 'Wöchentlicher Faktor $\\approx [[o.q]]$, also Zunahme um [[o.pp]] % pro Woche: $A(t) = [[o.A0]] \\cdot [[o.q]]^t$')
T.mc('a2', 'FA 5.3', 'Ab dem Ende der 5. Woche werden nach jeder Messung [[o.h]] m² Algen geerntet, danach wächst der Teppich weiter um denselben Prozentsatz. Wie oft kann geerntet werden?',
     'Schrittweise rechnen: ernten, dann mit dem Wachstumsfaktor multiplizieren.', 'Bestände vor der Ernte: [[o.seq]] – also [[o.a2A]]')
T.mc('b1', 'AN 1.1', 'Wie groß ist die durchschnittliche wöchentliche Änderung des Flächeninhalts vom Ende der 2. bis zum Ende der 4. Woche?', 'Differenzenquotient.',
     '$\\frac{[[o.A4]] - [[o.A2]]}{2} = [[o.dq]]$ m² pro Woche')
T.mc('b2', 'AN 3.3', 'Die Wachstumsgeschwindigkeit wird durch $w(A) = k \\cdot A \\cdot ([[o.S]] - A)$ mit $k > 0$ modelliert. Bei welchem Flächeninhalt ist sie am größten?',
     '$w$ ist eine nach unten offene Parabel in $A$.', '$w\'(A) = k \\cdot ([[o.S]] - 2A) = 0 \\Rightarrow A_1 = [[o.S2]]$ m²')
T.mc('c1', 'FA 5.2', 'Im Modell $A_2(t) = \\frac{[[o.S]]}{1 + [[o.cc]] \\cdot e^{-[[o.S]] \\cdot k \\cdot t}}$ soll $A_2(5) = [[o.A5]]$ gelten. Welchen Wert hat $k$?',
     'Gleichung nach $e^{-5 \\cdot [[o.S]] k}$ umformen, dann logarithmieren.', '$e^{-[[o.S5]] k} = \\frac{[[o.S]] / [[o.A5]] - 1}{[[o.cc]]} \\Rightarrow k \\approx [[o.kv]]$')
T.mc('c2', 'FA 5.2', 'Wann bedeckt der Algenteppich in diesem Modell erstmals [[o.g]] % der Teichoberfläche?', '$A_2(t) = [[o.gS]]$ nach $t$ lösen.', '$t \\approx [[o.tg]]$ Wochen')
V = []
for (A0, q, S), h, g in grid([(4, 1.75, 800), (5, 1.6, 900), (3, 1.8, 600), (6, 1.5, 1000), (4, 1.7, 750)], [20, 25, 30, 35, 40], [80, 90, 95]):
    vals = [A0 * q ** t for t in range(6)]
    tab = ' | '.join(de(round(v, 2)) for v in vals)
    A = vals[5]
    seq, cnt = [], 0
    while A >= h and cnt < 30:
        seq.append(A)
        A = (A - h) * q
        cnt += 1
    if cnt >= 30 or cnt < 1:
        continue
    cc = S / A0 - 1
    A5 = round(vals[5], 2)
    kv = -math.log((S / A5 - 1) / cc) / (5 * S)
    gS = S * g / 100
    tg = -math.log((S / gS - 1) / cc) / (S * kv)
    V.append(dict(S=S, tab=tab, A0=A0, q=dm(q), pp=round((q - 1) * 100), h=h, seq=', '.join(de(round(v, 2)) for v in seq[:6]) + (' …' if len(seq) > 6 else ''),
                  A2=dm(round(vals[2], 2)), A4=dm(round(vals[4], 2)), dq=dm(round((round(vals[4], 2) - round(vals[2], 2)) / 2, 3)), S2=S // 2,
                  cc=dm(round(cc, 4)), A5=dm(A5), S5=5 * S, kv=dm(round(kv, 7)), g=g, gS=dm(gS), tg=dm(round(tg, 2)),
                  a1A=f'$A(t) = {A0} \\cdot {dm(q)}^t$', a1B=f'$A(t) = {A0} \\cdot {dm(round(q - 1, 2))}^t$', a1C=f'$A(t) = {A0} + {dm(round(vals[1] - A0, 2))} \\cdot t$',
                  a1D=f'$A(t) = {dm(q)} \\cdot {A0}^t$',
                  a2A=f'{cnt}-mal', a2B=f'{cnt + 1}-mal', a2C=f'{max(cnt - 1, 0) if cnt > 1 else cnt + 3}-mal', a2D=f'{cnt + 2}-mal',
                  b1A=f'rund {de(round((round(vals[4], 2) - round(vals[2], 2)) / 2, 3))} m² pro Woche', b1B=f'rund {de(round(round(vals[4], 2) - round(vals[2], 2), 3))} m² pro Woche',
                  b1C=f'rund {de(round((vals[4] + vals[2]) / 2, 3))} m² pro Woche', b1D=f'rund {de(round(vals[4] / vals[2], 3))} m² pro Woche',
                  b2A=f'$A_1 = {S // 2}$ m²', b2B=f'$A_1 = {S}$ m²', b2C=f'$A_1 = {S // 4}$ m²', b2D=f'$A_1 = {round(S * 0.9)}$ m²',
                  c1A=f'$k \\approx {dm(round(kv, 7))}$', c1B=f'$k \\approx {dm(round(kv * S, 5))}$', c1C=f'$k \\approx {dm(round(math.log(q) / S, 7))}$' if abs(math.log(q) / S - kv) > 1e-6 else f'$k \\approx {dm(round(kv * 2, 7))}$',
                  c1D=f'$k \\approx {dm(round(kv / 5, 7))}$',
                  c2A=f'nach rund {de(round(tg, 2))} Wochen', c2B=f'nach rund {de(round(math.log(gS / A0) / math.log(q), 2))} Wochen', c2C=f'nach rund {de(round(tg / 2, 2))} Wochen',
                  c2D=f'nach rund {de(round(tg + 5, 2))} Wochen'))
T.write(V)

# ---------------------------------------------------------------- 27 Vornamen in Österreich
T = Alt('ahs-2019-PT1-2-27', 'vornamen-in-oesterreich', 'Vornamen in Österreich', ['typ 2', 'binomialverteilung', 'gegenereignis', 'quadratische-funktion', 'standardabweichung'],
        grade=12, diff=4, mins=25)
T.context = 'Von den im Jahr 2015 geborenen Kindern (40 777 Mädchen, 43 604 Buben) erhielten 2 144 Mädchen den Vornamen Anna und 1 511 Buben den Vornamen Lukas.'
T.mc('a1', 'WS 3.2', 'Aus dem Jahrgang 2015 werden zufällig [[o.n]] Mädchen und [[o.n]] Buben ausgewählt. Wie groß ist die Wahrscheinlichkeit, dass mindestens ein Mädchen Anna heißt?',
     'Gegenereignis: keines der [[o.n]] Mädchen heißt Anna.', '$1 - \\left(1 - \\frac{2144}{40777}\\right)^{[[o.n]]} \\approx [[o.PA]]$')
T.mc('a2', 'WS 3.2', 'Wie groß ist die Wahrscheinlichkeit, dass mindestens ein Mädchen Anna **und** mindestens ein Bub Lukas heißt?', 'Die beiden Ereignisse sind unabhängig – multiplizieren.',
     '$[[o.PA]] \\cdot \\left(1 - \\left(1 - \\frac{1511}{43604}\\right)^{[[o.n]]}\\right) \\approx [[o.PAL]]$')
T.mc('b1', 'FA 2.5', 'Der Anteil der zehn beliebtesten Bubennamen betrug 1995 37,07 %, 2005 24,28 % und 2015 20,91 %. Er wird durch $f(t) = a t^2 + b t + c$ modelliert ($t$ in Jahren ab 1995, '
     '$f(0) = 0{,}3707$). Welche Funktionsgleichung ergibt sich?', 'Drei Gleichungen mit $t = 0$, $t = 10$ und $t = 20$ aufstellen.',
     '$c = 0{,}3707$; $100a + 10b = -0{,}1279$; $400a + 20b = -0{,}1616$ ⇒ $a = 0{,}0004710$, $b = -0{,}017500$')
T.mc('b2', 'FA 2.5', 'In welchem Jahr unterschreitet der Anteil in diesem Modell erstmals [[o.gT]]?', '$f(t) = [[o.g]]$ lösen (kleinere Lösung) und das Jahr bestimmen.',
     '$f(t) = [[o.g]] \\Rightarrow t \\approx [[o.tx]]$, also im Jahr [[o.yy]]')
T.mc('c1', 'WS 3.2', '$X$ ist die Anzahl der Annas unter den [[o.NT]] im Jahr 2015 in einem Bundesland geborenen Mädchen, binomialverteilt mit $p = [[o.p]]$. Wie groß sind $\\mu$ und $\\sigma$?',
     '$\\mu = n p$, $\\sigma = \\sqrt{n p (1 - p)}$.', '$\\mu \\approx [[o.mu]]$, $\\sigma \\approx [[o.sg]]$')
T.mc('c2', 'WS 3.2', 'Tatsächlich hießen [[o.x]] dieser Mädchen Anna. Es gilt $[[o.x]] - \\mu = c \\cdot \\sigma$. Wie groß ist $c$, und was bedeutet es?',
     '$c = \\frac{[[o.x]] - \\mu}{\\sigma}$.', '$c \\approx [[o.cv]]$: [[o.c2A]]')
f = lambda t: 0.000471 * t * t - 0.0175 * t + 0.3707
V = []
for n, (g, gT), (N, p, x) in grid([20, 30, 40, 50, 25], [(1 / 3, 'ein Drittel'), (0.3, '30 %'), (0.35, '35 %'), (0.25, '25 %')],
                                  [(7041, 0.0526, 494), (6500, 0.0526, 420), (8200, 0.05, 470), (5900, 0.055, 380), (7041, 0.05, 400)]):
    pA, pL = 2144 / 40777, 1511 / 43604
    PA = 1 - (1 - pA) ** n
    PL = 1 - (1 - pL) ** n
    tx = next(t / 100 for t in range(0, 3000) if f(t / 100) < g)
    yy = 1995 + math.ceil(tx)
    mu = N * p
    sg = math.sqrt(N * p * (1 - p))
    cv = (x - mu) / sg
    V.append(dict(n=n, PA=dm(round(PA, 4)), PAL=dm(round(PA * PL, 4)), g=dm(round(g, 4)), gT=gT, tx=dm(round(tx, 2)), yy=yy, NT=th(N), p=dm(p), mu=dm(round(mu, 1)),
                  sg=dm(round(sg, 2)), x=x, cv=dm(round(cv, 2)),
                  a1A=f'rund {de(round(PA * 100, 2))} %', a1B=f'rund {de(round(pA * n * 100, 2))} %' if pA * n < 1 else f'rund {de(round(pA * 100, 2))} %',
                  a1C=f'rund {de(round((1 - pA) ** n * 100, 2))} %', a1D=f'rund {de(round(pA ** 1 * (1 - pA) ** (n - 1) * n * 100, 2))} %',
                  a2A=f'rund {de(round(PA * PL * 100, 2))} %', a2B=f'rund {de(round((PA + PL) * 50, 2))} %', a2C=f'rund {de(round((1 - (1 - pA) ** n * (1 - pL) ** n) * 100, 2))} %',
                  a2D=f'rund {de(round(PL * 100, 2))} %',
                  b1A='$f(t) = 0{,}000471 t^2 - 0{,}0175 t + 0{,}3707$', b1B='$f(t) = -0{,}000471 t^2 + 0{,}0175 t + 0{,}3707$',
                  b1C='$f(t) = 0{,}00128 t^2 - 0{,}0256 t + 0{,}3707$', b1D='$f(t) = 0{,}000471 t^2 - 0{,}0175 t + 0{,}2091$',
                  b2A=str(yy), b2B=str(yy + 1), b2C=str(yy - 1), b2D=str(yy + 3),
                  c1A=f'$\\mu \\approx {dm(round(mu, 1))}$, $\\sigma \\approx {dm(round(sg, 2))}$', c1B=f'$\\mu \\approx {dm(round(mu, 1))}$, $\\sigma \\approx {dm(round(sg * sg, 2))}$',
                  c1C=f'$\\mu \\approx {dm(round(mu, 1))}$, $\\sigma \\approx {dm(round(math.sqrt(N * p), 2))}$', c1D=f'$\\mu \\approx {dm(round(N * (1 - p), 1))}$, $\\sigma \\approx {dm(round(sg, 2))}$',
                  c2A=(f'Die tatsächliche Anzahl liegt rund {de(round(cv, 2))} Standardabweichungen über dem Erwartungswert.' if cv > 0 else
                       f'Die tatsächliche Anzahl liegt rund {de(round(-cv, 2))} Standardabweichungen unter dem Erwartungswert.'),
                  c2B=f'Die tatsächliche Anzahl ist um rund {de(round(abs(cv), 2))} % größer als der Erwartungswert.',
                  c2C=f'Die Wahrscheinlichkeit für genau {x} Annas beträgt rund {de(round(abs(cv), 2))} %.',
                  c2D=f'Die tatsächliche Anzahl liegt rund {de(round(abs(x - mu), 2))} Standardabweichungen vom Erwartungswert entfernt.'))
T.write(V)

# ---------------------------------------------------------------- 28 Wings for Life World Run
T = Alt('ahs-2019-PT1-2-28', 'wings-for-life-world-run', 'Wings for Life World Run', ['typ 2', 'bewegung', 'term-aufstellen', 'prozent', 'integral', 'geschwindigkeit'],
        grade=12, diff=3, mins=22)
T.context = ('Bei einem Volkslauf starten alle Läufer/innen um 11:00 Uhr. 30 Minuten später startet ein Catcher-Car; wer überholt wird, scheidet aus. Geschwindigkeiten des Catcher-Cars:\n\n'
             '| Uhrzeit | 11:30–12:30 | 12:30–13:30 | 13:30–14:30 | 14:30–16:30 | ab 16:30 |\n|---|---|---|---|---|---|\n| km/h | [[o.c1]] | [[o.c2]] | [[o.c3]] | [[o.c4]] | 35 |')
T.mc('a1', 'AG 2.1', 'Eine Person läuft mit der konstanten Geschwindigkeit $v$ (in km/h) und wird während der ersten Phase des Catcher-Cars überholt. Mit welchem Term berechnet man '
     'ihre Laufzeit $t$ (in h)?', 'Gleiche Wege: $v \\cdot t = [[o.c1]] \\cdot (t - 0{,}5)$.', '$t = \\frac{[[o.hc]]}{[[o.c1]] - v}$')
T.mc('a2', 'FA 1.4', 'Eine Person lief im ersten Jahr konstant [[o.v0]] km/h, im Jahr darauf um [[o.r]] % schneller (beide Male in der ersten Phase überholt). '
     'Um wie viel Prozent erhöhte sich ihre zurückgelegte Strecke?', '$s = v \\cdot t = \\frac{[[o.hc]] \\cdot v}{[[o.c1]] - v}$ für beide Geschwindigkeiten berechnen.',
     '$s_1 \\approx [[o.s1]]$ km, $s_2 \\approx [[o.s2]]$ km ⇒ Zunahme um rund [[o.a2A]]')
T.mc('b1', 'AN 4.3', 'Eine Person legt in der ersten Stunde [[o.L1]] km zurück, danach gilt für ihre Geschwindigkeit $v(t)$ (in km/h, $t$ in h ab dem Start, $t \\geq 1$). '
     'Was gibt $[[o.L1]] + \\int_1^b v(t)\\,\\mathrm{d}t$ mit $b \\geq 1$ an?', 'Integral der Geschwindigkeit = zurückgelegter Weg.',
     'Die Länge der Strecke (in km), die die Person in den ersten $b$ Stunden zurücklegt.')
T.mc('c1', 'AN 1.3', 'Eine Gruppe wird während der Phase mit [[o.c4]] km/h überholt. Juri folgert, dass sie zwischen [[o.j1]] km und [[o.j2]] km zurückgelegt hat. Leo sagt: „Stimmt, aber '
     'es gibt ein kleineres zutreffendes Intervall.“ Welche Aussage ist richtig?', 'Wo ist das Catcher-Car zu Beginn und am Ende dieser Phase?',
     'Das Catcher-Car hat zu Beginn der Phase [[o.w1]] km und am Ende [[o.w2]] km zurückgelegt – Leo hat recht.')
T.mc('c2', 'AN 1.1', 'Die schnellste Teilnehmerin legte [[o.ST]] km zurück, bis sie überholt wurde. Wie groß war ihre durchschnittliche Geschwindigkeit?',
     'Zuerst den Zeitpunkt bestimmen, zu dem das Catcher-Car [[o.ST]] km zurückgelegt hat.', 'Überholzeitpunkt $t \\approx [[o.tu]]$ h nach dem Start ⇒ $v = \\frac{[[o.S]]}{[[o.tu]]} \\approx [[o.vv]]$ km/h')
V = []
for (c1, c2, c3, c4), (v0, r), (L1), S in grid([(15, 16, 17, 20), (14, 15, 16, 18), (12, 14, 16, 20), (15, 17, 18, 22)], [(9, 10), (8, 15), (10, 10), (11, 5), (7, 20)],
                                               [12, 10, 11], [51.72, 55.3, 49.5, 58.0]):
    v1 = v0 * (1 + r / 100)
    if v1 >= c1:
        continue
    hc = c1 * 0.5
    s1 = v0 * hc / (c1 - v0)
    s2 = v1 * hc / (c1 - v1)
    w1 = c1 + c2 + c3
    w2 = w1 + 2 * c4
    if not (w1 < S < w2):
        continue
    tu = 3.5 + (S - w1) / c4
    j1 = w1 - 8
    V.append(dict(c1=c1, c2=c2, c3=c3, c4=c4, hc=dm(hc), v0=v0, r=r, s1=dm(round(s1, 2)), s2=dm(round(s2, 2)), L1=L1, j1=j1, j2=w2, w1=w1, w2=w2, S=dm(S), ST=de(S),
                  tu=dm(round(tu, 4)), vv=dm(round(S / tu, 2)),
                  a1A=f'$t = \\frac{{{dm(hc)}}}{{{c1} - v}}$', a1B=f'$t = \\frac{{{dm(hc)}}}{{v - {c1}}}$', a1C=f'$t = \\frac{{{c1}}}{{{c1} - v}}$', a1D=f'$t = \\frac{{{dm(hc)}}}{{{c1} + v}}$',
                  a2A=f'{de(round((s2 / s1 - 1) * 100, 1))} %', a2B=f'{r} %', a2C=f'{de(round((v1 / v0) ** 2 * 100 - 100, 1))} %',
                  a2D=f'{de(round((s2 - s1), 1))} %',
                  b1A=f'die Länge der Strecke (in km), die die Person in den ersten $b$ Stunden zurücklegt',
                  b1B='die Geschwindigkeit (in km/h) der Person zum Zeitpunkt $b$', b1C='die mittlere Geschwindigkeit (in km/h) der Person im Zeitintervall $[1; b]$',
                  b1D='die Länge der Strecke (in km), die die Person zwischen $t = 1$ und $t = b$ zurücklegt',
                  c1A=f'Leo hat recht: Die Gruppe hat zwischen {w1} km und {w2} km zurückgelegt.', c1B=f'Leo hat unrecht: Das kleinstmögliche Intervall ist [{j1} km; {w2} km].',
                  c1C=f'Leo hat recht: Die Gruppe hat zwischen {j1} km und {w1} km zurückgelegt.', c1D=f'Juris Aussage ist falsch, da die Gruppe mehr als {w2} km zurückgelegt hat.',
                  c2A=f'rund {de(round(S / tu, 2))} km/h', c2B=f'rund {de(round(S / (tu - 0.5), 2))} km/h', c2C=f'rund {de(round((c1 + c2 + c3 + c4) / 4, 2))} km/h',
                  c2D=f'rund {de(round(S / 3.5, 2))} km/h'))
T.write(V)
