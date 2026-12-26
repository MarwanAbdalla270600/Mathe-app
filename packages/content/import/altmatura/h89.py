"""Altmatura BHS – Teil B 2025-PT3, Teile ohne SRDP-Gegenstück: Musikschule BAfEP (b, c), Videoplattform HAK/HUM (b2, b3),
Kinderspielhaus BAfEP (a1, b1, c2), Restaurant-Eröffnung HAK/HUM (a, b, c), Punschstand HTL (b1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et

seed(33489)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


eur = lambda v: f'€ {et(round(v, 2), 2)}'

# ---------------------------------------------------------------- Musikschule (BAfEP)
T = Alt('bhs-2025-PT3-B-BAFEP-musikschule', 'musikschule-uebungszeit-folgen-erste-woche-venn-instrumente', 'Musikschule: Arithmetische und geometrische Übungszeiten und Instrumente im Venn-Diagramm',
        ['teil b', 'arithmetische folge', 'geometrische folge', 'mengen', 'venn-diagramm'], grade=10, diff=1, mins=9)
T.context = 'In einer Musikschule werden Übungszeiten geplant und Instrumente erhoben. $B$ … Personen, die Blockflöte spielen, $K$ … Klavier, $G$ … Geige.'
T.mc('b1', ['B-BAFEP 3.2'], 'In der 1. Woche wird [[o.t1]] min geübt, in der 2. Woche [[o.t2]] min. Wie lange wird in der 3. Woche geübt, wenn es sich um eine arithmetische bzw. um eine geometrische Folge handelt?', 'arithmetisch: $+d$; geometrisch: $\\cdot q$', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 3.2'], 'Die Übungszeit in der $n$-ten Woche ist $b_n = [[o.b1]] \\cdot [[o.q]]^{n-1}$ (in min). Ab welcher Woche beträgt sie erstmals mehr als [[o.G]] min?', 'Ungleichung $b_n > [[o.G]]$ mit Logarithmus lösen, aufrunden', '[[o.b2A]]')
T.mc('c2', ['B-BAFEP 1.1'], 'Eine Person liegt in der Menge $[[o.set]]$. Welche Aussage trifft zu?', 'Durchschnitt: beides; Differenz: ohne', '[[o.c2A]]')
inst = {'B': 'Blockflöte', 'K': 'Klavier', 'G': 'Geige'}
sets = [('(K \\cap B) \\setminus G', 'Sie spielt Klavier und Blockflöte, aber nicht Geige.'), ('K \\setminus (B \\cup G)', 'Sie spielt Klavier, aber weder Blockflöte noch Geige.'),
        ('(B \\cap G) \\setminus K', 'Sie spielt Blockflöte und Geige, aber nicht Klavier.'), ('K \\cap B \\cap G', 'Sie spielt alle drei Instrumente.'),
        ('G \\setminus (K \\cup B)', 'Sie spielt Geige, aber weder Klavier noch Blockflöte.')]
V = []
for (t1, t2), (b1, q, G), (st, ok) in grid([(45, 60), (40, 50), (30, 45), (60, 75), (36, 48)], [(20, 1.25, 60), (15, 1.2, 50), (25, 1.15, 70), (10, 1.3, 80)], sets):
    d = t2 - t1
    r = t2 / t1
    n = math.floor(math.log(G / b1) / math.log(q)) + 2
    while b1 * q ** (n - 2) > G:
        n -= 1
    o = dict(t1=t1, t2=t2, b1=b1, q=dm(q), G=G, set=st)
    tt = lambda a, g: f'arithmetisch: ${dm(round(a, 2))}$ min, geometrisch: ${dm(round(g, 2))}$ min'
    o.update(four('b1', tt(t2 + d, t2 * r), [tt(t2 * r, t2 + d), tt(t2 + d, t1 * r), tt(t2 + 2 * d, t2 * r * r), tt(t1 + t2, t2 * r)]))
    wk = lambda k: f'ab der {k}. Woche'
    o.update(four('b2', wk(n), [wk(n - 1), wk(n + 1), wk(math.ceil(G / b1 / q)), wk(n + 2)]))
    o.update(four('c2', ok, [s[1] for s in sets if s[1] != ok]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Videoplattform (HAK, HUM)
T = Alt('bhs-2025-PT3-B-HAK-videoplattform', 'videoplattform-logistisch-abweichung-wendestelle-kruemmung', 'Videoplattform: Logistisches Modell – Abweichung vom Messwert und Verlauf vor und nach der Wendestelle',
        ['teil b', 'logistisches wachstum', 'wendepunkt', 'kruemmung', 'monotonie'], grade=12, diff=2, mins=7, also=['bhs-2025-PT3-B-HUM-videoplattform'])
T.context = 'Die Anzahl der Aufrufe eines Videos bis zur Zeit $t$ (in min) wird durch $N_2(t) = \\frac{[[o.c]]}{1 + [[o.a]] \\cdot e^{-[[o.k]] t}}$ für $0 \\leq t \\leq 120$ beschrieben.'
T.mc('b2', ['B-HAK 3.5', 'B-HUM 3.5'], 'Nach [[o.t]] min wurden tatsächlich [[o.y]] Aufrufe gezählt. Um wie viele Aufrufe weicht $N_2([[o.t]])$ davon ab?', '$N_2([[o.t]])$ berechnen und mit dem Messwert vergleichen', '[[o.b2A]]')
T.mc('b3', ['B-HAK 3.5', 'B-HUM 3.5'], 'Die Gleichung $N_2\'\'(t) = 0$ hat die Lösung $t \\approx [[o.tw]]$. Welche Aussagen treffen auf die Intervalle $[0; [[o.tw0]]]$ bzw. $\\lbrack [[o.tw1]]; 120 \\rbrack$ zu?', 'Vor der Wendestelle positiv gekrümmt, danach nimmt die Steigung ab', '[[o.b3A]]')
V = []
for (c, a, k), (t, y) in grid([(800, 39, 0.094), (1200, 49, 0.08), (600, 29, 0.11), (1000, 59, 0.09), (900, 44, 0.1)], [(15, 88), (10, 60), (20, 140), (25, 210), (30, 260)]):
    N = c / (1 + a * math.exp(-k * t))
    tw = math.log(a) / k
    o = dict(c=c, a=a, k=dm(k), t=t, y=y, tw=dm(round(tw, 1)), tw0=int(tw), tw1=int(tw) + 1)
    dd = lambda v: f'um rund ${dm(round(v, 1))}$ Aufrufe'
    o.update(four('b2', dd(abs(N - y)), [dd(N), dd(abs(c / (1 + a) - y)), dd(abs(N - y) * 2 + 5), dd(abs(c / 2 - y))]))
    o.update(four('b3', 'davor: $N_2$ ist positiv gekrümmt; danach: die Steigung von $N_2$ nimmt ab',
                  ['davor: die Steigung von $N_2$ nimmt ab; danach: $N_2$ ist positiv gekrümmt', 'davor: die Steigung von $N_2$ ist negativ; danach: $N_2$ ist positiv gekrümmt',
                   'davor: $N_2$ ist positiv gekrümmt; danach: die Steigung von $N_2$ ist negativ', 'davor: es liegt eine Wendestelle; danach: die Steigung von $N_2$ ist negativ']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Kinderspielhaus (BAfEP)
T = Alt('bhs-2025-PT3-B-BAFEP-kinderspielhaus', 'kinderspielhaus-fuenfeck-winkel-rutsche-gleichungssystem-dreiecksflaeche', 'Kinderspielhaus: Winkel im Fünfeck, Bedingungen für die Rutsche und Dreiecksfläche',
        ['teil b', 'cosinussatz', 'sinussatz', 'polynomfunktion', 'gleichungssystem', 'flaecheninhalt'], grade=11, diff=2, mins=11)
T.context = 'Ein Kinderspielhaus mit Rutsche wird geplant (Maße in cm).'
T.mc('a1', ['B-BAFEP 2.2'], 'In einem Dreieck der Vorderseite gilt $c = [[o.c]]$, $d = [[o.d]]$, der eingeschlossene Winkel ist $\\delta = [[o.de]]°$. Die dritte Seite heißt $z$; $\\varphi_1$ liegt $c$ gegenüber. Wie groß ist $\\varphi_1$?', 'Erst $z$ mit dem Cosinussatz, dann Sinussatz', '[[o.a1A]]')
T.mc('b1', ['B-BAFEP 3.1'], 'Die Rutsche ist der Graph einer Polynomfunktion $f$ 4. Grades. In $H = ([[o.xh]] \\mid 0)$ und $T = ([[o.xt]] \\mid -[[o.yt]])$ hat sie waagrechte Tangenten, bei $x = [[o.xw]]$ einen Wendepunkt. Welches Gleichungssystem trifft zu?', 'Punkte → $f$, waagrecht → $f\' = 0$, Wendestelle → $f\'\' = 0$', '[[o.b1A]]')
T.mc('c2', ['B-BAFEP 2.2'], 'Ein dreieckiger Teil der Vorderseite hat die Seiten $a_2$ und $b$ mit dem eingeschlossenen Winkel $\\gamma$. Welche Formel liefert seinen Flächeninhalt $A_2$?', '$A = \\frac{1}{2} \\cdot a \\cdot b \\cdot \\sin\\gamma$', '[[o.c2A]]')
V = []
for (c, d, de_), (xh, xw, xt, yt) in grid([(116, 78, 80), (120, 80, 75), (110, 70, 85), (100, 75, 70), (124, 82, 78)], [(95, 130, 193, 70), (80, 120, 180, 65), (100, 140, 200, 75), (90, 125, 185, 60), (85, 118, 170, 55)]):
    z = math.sqrt(c * c + d * d - 2 * c * d * math.cos(math.radians(de_)))
    p1 = math.degrees(math.asin(math.sin(math.radians(de_)) * c / z))
    p2 = math.degrees(math.asin(math.sin(math.radians(de_)) * d / z))
    o = dict(c=c, d=d, de=de_, xh=xh, xt=xt, yt=yt, xw=xw)
    ang = lambda v: f'$\\varphi_1 \\approx {dm(round(v, 2))}°$'
    o.update(four('a1', ang(p1), [ang(p2), ang(180 - p1), ang(math.degrees(math.atan(c / d))), ang(180 - de_ - p1 + 5)]))
    sys_ = lambda e: '; '.join(e)
    ok = sys_([f'$f({xh}) = 0$', f'$f({xt}) = -{yt}$', f"$f'({xh}) = 0$", f"$f'({xt}) = 0$", f"$f''({xw}) = 0$"])
    o.update(four('b1', ok, [sys_([f'$f({xh}) = 0$', f'$f({xt}) = -{yt}$', f"$f'({xh}) = 0$", f"$f'({xt}) = 0$", f"$f'({xw}) = 0$"]),
                             sys_([f'$f({xh}) = 0$', f'$f({xt}) = -{yt}$', f"$f''({xh}) = 0$", f"$f''({xt}) = 0$", f"$f'({xw}) = 0$"]),
                             sys_([f'$f(0) = {xh}$', f'$f(-{yt}) = {xt}$', f"$f'({xh}) = 0$", f"$f'({xt}) = 0$", f"$f''({xw}) = 0$"]),
                             sys_([f'$f({xh}) = 0$', f'$f({xt}) = {yt}$', f"$f'({xh}) = 0$", f"$f'({xt}) = 0$", f"$f''({xw}) = 0$"])]))
    o.update(four('c2', '$A_2 = \\frac{1}{2} \\cdot a_2 \\cdot b \\cdot \\sin(\\gamma)$', ['$A_2 = \\frac{1}{2} \\cdot a_2 \\cdot b \\cdot \\cos(\\gamma)$', '$A_2 = a_2 \\cdot b \\cdot \\sin(\\gamma)$', '$A_2 = \\frac{1}{2} \\cdot a_2 \\cdot b$', '$A_2 = \\frac{1}{2} \\cdot a_2 \\cdot b \\cdot \\tan(\\gamma)$']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Restaurant-Eröffnung (HAK, HUM)
T = Alt('bhs-2025-PT3-B-HAK-restaurant eröffnung', 'restaurant-eroeffnung-gleiche-betraege-ratenpause-tilgungsplan-zinssatz-kredithoehe', 'Restaurant-Eröffnung: Gleich hohe Rückzahlungen, Ratenpause und Rückrechnung aus dem Tilgungsplan',
        ['teil b', 'barwert', 'rentenrechnung', 'tilgungsplan', 'zeitachse', 'kredit'], grade=12, diff=3, mins=14, also=['bhs-2025-PT3-B-HUM-restaurant eröffnung'])
T.context = 'Herr Koch finanziert die Eröffnung eines Restaurants mit mehreren Krediten.'
T.mc('a1', ['B-HAK 3.2', 'B-HUM 3.2'], 'Einen Privatkredit über € [[o.P]] zahlt er durch 3 gleich hohe Beträge $B$ nach [[o.t1]], [[o.t2]] und [[o.t3]] Jahren zurück (Jahreszinssatz $i > 0$). Welche Gleichung trifft zu, und welcher Wert ist für $B$ möglich?', 'Barwerte summieren; bei $i > 0$ ist $B > \\frac{[[o.P]]}{3}$', '[[o.a1A]]')
T.mc('b2', ['B-HAK 3.1', 'B-HUM 3.1'], 'Ein Bankkredit wird mit nachschüssigen Quartalsraten $R$ getilgt (Quartalszinssatz [[o.iq]] %). Nach der [[o.m]]. Rate setzt er [[o.s]] Raten aus; der fehlende Betrag wird zusätzlich mit $K = R \\cdot \\frac{[[o.qs]]^{[[o.s]]} - 1}{[[o.qs]] - 1} \\cdot [[o.qs]]^{[[o.e]]}$ bezahlt. Zu welchem Zeitpunkt wird $K$ gezahlt?', 'Endwert der ausgesetzten Raten zum Zeitpunkt der letzten ausgesetzten Rate, dann aufzinsen', '[[o.b2A]]')
T.mc('c1', ['B-HAK 3.4', 'B-HUM 3.4'], 'Im Tilgungsplan eines weiteren Kredits (jährliche nachschüssige Annuitäten) lautet die Zeile für das Jahr [[o.j]]: Zinsanteil € [[o.Z]], Tilgungsanteil € [[o.Tt]], Annuität € [[o.A]], Restschuld € [[o.K]]. Wie hoch sind der Jahreszinssatz und die ursprüngliche Kredithöhe?', '$i = \\frac{\\text{Zinsanteil}}{K_{j-1}}$ mit $K_{j-1} = K_j + \\text{Tilgungsanteil}$; dann $K_j = K_0 q^j - A \\frac{q^j - 1}{q - 1}$', '[[o.c1A]]')
V = []
for (P, ts, ib), (iq, m, s, e), (K0, ip, n, j) in grid([(20000, (3, 6, 8), 0.04), (30000, (2, 4, 7), 0.035), (25000, (1, 4, 6), 0.05), (15000, (2, 5, 9), 0.03)],
                                                      [(0.75, 3, 4, 3), (1, 5, 2, 4), (0.5, 4, 3, 2), (1.25, 2, 4, 5)], [(80000, 2.5, 20, 10), (60000, 3, 15, 6), (120000, 2, 25, 12)]):
    t1, t2, t3 = ts
    B = P / sum((1 + ib) ** -t for t in ts)
    o = dict(P=et(P, 0), t1=t1, t2=t2, t3=t3, iq=de(iq), m=m, s=s, e=e, qs=dm(1 + iq / 100), j=j)
    eq = lambda a, b, c_: f'${P} = \\frac{{B}}{{(1 + i)^{{{a}}}}} + \\frac{{B}}{{(1 + i)^{{{b}}}}} + \\frac{{B}}{{(1 + i)^{{{c_}}}}}$'
    pos = lambda v: f'{eq(t1, t2, t3)}; $B \\approx$ {eur(v)}'
    o.update(four('a1', pos(B), [pos(P / 3 * 0.93), f'{eq(1, 2, 3)}; $B \\approx$ {eur(B)}', f'${P} = 3 \\cdot B \\cdot (1 + i)^{{{t3}}}$; $B \\approx$ {eur(B)}', pos(P / 3)]))
    when = m + s + e
    qq = lambda k: f'am Ende des {k}. Quartals'
    o.update(four('b2', qq(when), [qq(when - 1), qq(m + e), qq(m + s), qq(when + 1)]))
    q = 1 + ip / 100
    A = K0 * (q - 1) / (1 - q ** -n)
    Kj = K0 * q ** j - A * (q ** j - 1) / (q - 1)
    Kj1 = K0 * q ** (j - 1) - A * (q ** (j - 1) - 1) / (q - 1)
    Z = Kj1 * (q - 1)
    Tt = A - Z
    o.update(dict(Z=et(Z, 2), Tt=et(Tt, 2), A=et(A, 2), K=et(Kj, 2)))
    ans = lambda ii, k0: f'$i \\approx {dm(round(ii, 2))}$ %; $K_0 \\approx$ {eur(k0)}'
    o.update(four('c1', ans(ip, K0), [ans(100 * Z / Kj, K0), ans(ip, Kj + j * Tt), ans(ip, A * n), ans(100 * Z / A, K0)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Punschstand (HTL)
T = Alt('bhs-2025-PT3-B-HTL-punschstand', 'punschstand-stueckkostenfunktion-eigenschaften', 'Punschstand: Eigenschaften der Stückkostenfunktion bei linearen Kosten',
        ['teil b', 'stueckkosten', 'asymptote', 'kruemmung', 'monotonie'], grade=11, diff=1, mins=4)
T.context = 'Die Gesamtkosten für $x$ Tassen Punsch sind $K(x) = [[o.F]] + [[o.v]] \\cdot x$ (in Euro); $\\bar K(x) = \\frac{K(x)}{x}$ sind die Stückkosten für $x > 0$.'
T.mc('b1', ['B-HTL 3.2'], 'Welche Aussage über $\\bar K$ trifft zu?', '$\\bar K(x) = \\frac{[[o.F]]}{x} + [[o.v]]$', '[[o.b1A]]')
props = [('$\\bar K$ hat die horizontale Asymptote $y = [[V]]$.', ['$\\bar K$ ist streng monoton steigend.', '$\\bar K$ ist negativ gekrümmt.', '$\\bar K$ hat eine Nullstelle.', '$\\bar K$ hat eine Wendestelle.', '$\\bar K$ hat die horizontale Asymptote $y = [[F]]$.']),
         ('$\\bar K$ ist streng monoton fallend und positiv gekrümmt.', ['$\\bar K$ ist streng monoton fallend und negativ gekrümmt.', '$\\bar K$ ist streng monoton steigend.', '$\\bar K$ hat bei $x = [[F]]$ ein Minimum.', '$\\bar K$ ist eine lineare Funktion.']),
         ('$\\bar K(x)$ ist für jedes $x > 0$ größer als $[[V]]$.', ['$\\bar K(x)$ ist für große $x$ kleiner als $[[V]]$.', '$\\bar K(x) = 0$ für $x = [[F]]$.', '$\\bar K$ hat eine Wendestelle bei $x = [[V]]$.', '$\\bar K(x)$ nähert sich für große $x$ dem Wert $[[F]]$.'])]
V = []
for (F, v), (ok, wr) in grid([(165.5, 1.8), (180, 2), (120, 1.5), (200, 2.5), (150, 1.2), (95, 1.6), (240, 2.2), (130, 1.9)], props):
    sub = lambda t: t.replace('[[V]]', dm(v)).replace('[[F]]', dm(F))
    o = dict(F=dm(F), v=dm(v))
    o.update(four('b1', sub(ok), [sub(w) for w in wr]))
    V.append(o)
T.write(V)
