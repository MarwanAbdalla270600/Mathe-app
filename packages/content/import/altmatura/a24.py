"""Altmatura AHS, Haupttermin 2015 (2015-PT1) – Teil 2 (Aufgaben 1–4). Die Grafik zur Intervallbreite (Altersbestimmung b2)
wird verbal beschrieben."""
import itertools, math, random, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de

R = random.Random(2024)


def grid(*lists, n=200):
    c = list(itertools.product(*lists))
    R.shuffle(c)
    return c[:n]


def fr(q):
    q = Fr(q).limit_denominator(1000)
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return f'{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def bisect(f, a, b):
    for _ in range(80):
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


# ---------------------------------------------------------------- 1 200-m-Lauf
T = Alt('ahs-2015-PT1-2-01', 'lauf-weg-zeit-polynom', 'Lauftraining: Weg-Zeit-Funktion dritten Grades',
        ['typ 2', 'weg-zeit-funktion', 'wendestelle', 'mittelwertsatz', 'geschwindigkeit', 'bewegung'], grade=12, diff=3, mins=20)
T.context = ('Bei einem Trainingslauf über [[o.D]] m wurden $[[o.T]]$ s gemessen. Der zurückgelegte Weg wird durch $s(t) = -[[o.k]] t^3 + [[o.m]] t^2$ modelliert '
             '($s(t)$ in m, $t$ in s).')
T.mc('a1', 'AN 3.3', 'Wo liegt die Wendestelle von $s$, und was bedeutet sie für die Geschwindigkeit?', '$s\'\'(t) = 0$ lösen.',
     '$s\'\'(t) = -[[o.k6]] t + [[o.m2]] = 0 \\Rightarrow t = [[o.tw]]$ s: Dort erreicht die Läuferin ihre Höchstgeschwindigkeit.')
T.mc('a2', 'AN 1.3', 'Wie groß ist die Höchstgeschwindigkeit der Läuferin?', '$s\'$ an der Wendestelle auswerten.', '$s\'([[o.tw]]) = [[o.vmax]]$ m/s')
T.mc('b1', 'AN 1.3', 'Wie groß ist die mittlere Geschwindigkeit für die gesamte Strecke?', 'Gesamtweg durch Gesamtzeit.', '$\\frac{[[o.D]]}{[[o.T]]} \\approx [[o.vm]]$ m/s')
T.mc('b2', 'AN 1.3', 'Was besagt der Mittelwertsatz der Differenzialrechnung für $s$ im Intervall $\\lbrack 0; [[o.T]] \\rbrack$?', '$s\'(t_0) = \\frac{s(b) - s(a)}{b - a}$.',
     'Es gibt mindestens einen Zeitpunkt, zu dem die Momentangeschwindigkeit gleich der mittleren Geschwindigkeit ist.')
V = []
for m, tw, D in grid([Fr(7, 10), Fr(3, 5), Fr(4, 5), Fr(3, 4), Fr(13, 20)], [15, 14, 16, 12, 13], [200, 150, 100]):
    k = m / (3 * tw)
    smax = Fr(4, 3) * m * tw * tw
    if smax < D * 1.02:
        continue
    s = lambda t: -float(k) * t ** 3 + float(m) * t ** 2
    Tt = bisect(lambda t: s(t) - D, 0.1, 2 * tw)
    vmax = m * tw
    vm = D / Tt
    V.append(dict(D=D, T=dm(round(Tt, 2)), k=fr(k), m=dm(float(m)), k6=fr(6 * k), m2=dm(float(2 * m)), tw=tw, vmax=dm(float(vmax)), vm=dm(round(vm, 2)),
                  a1A=f'$t = {tw}$ s: Höchstgeschwindigkeit', a1B=f'$t = {tw}$ s: die Läuferin bleibt stehen', a1C=f'$t = {2 * tw}$ s: Höchstgeschwindigkeit',
                  a1D=f'$t = {fr(Fr(2 * tw, 3))}$ s: Höchstgeschwindigkeit',
                  a2A=f'${dm(float(vmax))}$ m/s', a2B=f'${dm(round(vm, 2))}$ m/s', a2C=f'${dm(round(s(tw) / tw, 2))}$ m/s', a2D=f'${dm(float(2 * vmax))}$ m/s',
                  b1A=f'$\\approx {dm(round(vm, 2))}$ m/s', b1B=f'$\\approx {dm(round(float(vmax) / 2, 2))}$ m/s', b1C=f'$\\approx {dm(round(Tt / D * 100, 2))}$ m/s', b1D=f'$\\approx {dm(round(D / tw, 2))}$ m/s',
                  b2A='Mindestens einmal ist die Momentangeschwindigkeit gleich der mittleren Geschwindigkeit.', b2B='Die Läuferin läuft die ganze Zeit mit der mittleren Geschwindigkeit.',
                  b2C='Genau zur Hälfte der Zeit ist die Momentangeschwindigkeit gleich der mittleren Geschwindigkeit.', b2D='Die Höchstgeschwindigkeit ist doppelt so groß wie die mittlere Geschwindigkeit.'))
T.write(V)

# ---------------------------------------------------------------- 2 Altersbestimmung
T = Alt('ahs-2015-PT1-2-02', 'radiokohlenstoff-altersbestimmung', 'Radiokohlenstoffdatierung', ['typ 2', 'exponentialfunktion', 'halbwertszeit', 'logarithmus', 'differenzengleichung'],
        grade=12, diff=3, mins=20)
T.context = ('Für die Anzahl der $^{14}$C-Atome $t$ Jahre nach dem Tod eines Organismus gilt $N(t) = N_0 \\cdot e^{-\\lambda t}$ mit $\\lambda = 1{,}21 \\cdot 10^{-4}$ pro Jahr.')
T.mc('a1', 'FA 5.3', 'Wie groß ist die Halbwertszeit von $^{14}$C?', '$e^{-\\lambda \\tau} = \\frac{1}{2}$.', '$\\tau = \\frac{\\ln 2}{\\lambda} \\approx 5728$ Jahre')
T.mc('a2', 'FA 5.3', 'Die Nachweisgrenze liegt bei $[[o.lim]]$ der ursprünglichen Menge. Nach wie vielen vollen Halbwertszeiten ist sie erstmals unterschritten?', '$\\left(\\frac{1}{2}\\right)^n < [[o.lim]]$.',
     '$\\left(\\frac{1}{2}\\right)^{[[o.nh]]} \\approx [[o.q]] < [[o.lim]]$, aber $\\left(\\frac{1}{2}\\right)^{[[o.nh1]]} \\ge [[o.lim]]$: nach [[o.nh]] Halbwertszeiten')
T.mc('b1', 'FA 5.2', 'Bei einem Fund sind $[[o.p]] \\% \\pm [[o.e]] \\%$ der ursprünglichen $^{14}$C-Atome zerfallen. In welchem Intervall liegt das Alter?', 'Für beide Grenzen $N = N_0 \\cdot (1 - p)$ nach $t$ auflösen.',
     '$t_1 = \\frac{\\ln([[o.r1]])}{-\\lambda} \\approx [[o.t1]]$, $t_2 = \\frac{\\ln([[o.r2]])}{-\\lambda} \\approx [[o.t2]]$: $\\lbrack [[o.t1]]; [[o.t2]] \\rbrack$ Jahre')
T.mc('b2', 'FA 5.3', 'Wie ändert sich die Breite des Altersintervalls (gleicher Messfehler), wenn der Fund erst viel später gemacht wird?', 'Der Graph von $N$ wird mit wachsendem $t$ flacher.',
     'Das Intervall wird breiter: Bei flacherem Graphen gehört zur gleichen Spanne auf der $N$-Achse ein größeres Zeitintervall.')
T.mc('c1', 'AN 1.3', 'Wie ist $N\'(t)$ zu interpretieren?', 'Ableitung der Anzahl nach der Zeit.', 'Als momentane Zerfallsgeschwindigkeit (Abnahmerate der Anzahl der $^{14}$C-Atome) zum Zeitpunkt $t$.')
T.mc('c2', 'FA 5.4', 'Pro Zeiteinheit zerfällt ein konstanter Prozentsatz $p$ der vorhandenen Atome. Welche Differenzengleichung beschreibt das?', 'Die Abnahme ist proportional zum Bestand.',
     '$N(t + 1) - N(t) = -p \\cdot N(t)$')
LIM = [('\\frac{1}{1000}', 1 / 1000), ('\\frac{1}{100}', 1 / 100), ('\\frac{1}{10\\,000}', 1 / 10000), ('\\frac{1}{500}', 1 / 500), ('\\frac{1}{50}', 1 / 50)]
V = []
lam = 1.21e-4
for (ls, lv), p, e in grid(LIM, [47, 35, 60, 25, 52, 70], [0.5, 1, 0.3, 2]):
    nh = math.ceil(math.log(lv) / math.log(0.5) + 1e-12)
    if 0.5 ** nh >= lv:
        nh += 1
    r1, r2 = 1 - (p - e) / 100, 1 - (p + e) / 100
    t1, t2 = math.log(r1) / -lam, math.log(r2) / -lam
    V.append(dict(lim=ls, nh=nh, nh1=nh - 1, q=dm(round(0.5 ** nh, 6)), p=p, e=dm(e), r1=dm(round(r1, 4)), r2=dm(round(r2, 4)), t1=dm(round(t1)), t2=dm(round(t2)),
                  a1A='rund 5728 Jahre', a1B='rund 8264 Jahre', a1C='rund 3970 Jahre', a1D='rund 2864 Jahre',
                  a2A=f'nach {nh} Halbwertszeiten', a2B=f'nach {nh - 1} Halbwertszeiten', a2C=f'nach {nh + 2} Halbwertszeiten', a2D=f'nach {round(1 / lv / 100) if round(1 / lv / 100) not in (nh, nh - 1, nh + 2) else nh + 5} Halbwertszeiten',
                  b1A=f'$\\lbrack {dm(round(t1))}; {dm(round(t2))} \\rbrack$ Jahre', b1B=f'$\\lbrack {dm(round(math.log((p - e) / 100) / -lam))}; {dm(round(math.log((p + e) / 100) / -lam))} \\rbrack$ Jahre' if p + e < 100 and round(math.log((p + e) / 100) / -lam) != round(t2) else f'$\\lbrack {dm(round(t1 * 0.9))}; {dm(round(t2 * 0.9))} \\rbrack$ Jahre',
                  b1C=f'$\\lbrack {dm(round(t1 * math.log(10)))}; {dm(round(t2 * math.log(10)))} \\rbrack$ Jahre', b1D=f'$\\lbrack {dm(round((p - e) / 100 * 5728 * 2))}; {dm(round((p + e) / 100 * 5728 * 2))} \\rbrack$ Jahre',
                  b2A='Es wird breiter.', b2B='Es wird schmäler.', b2C='Es bleibt gleich breit.', b2D='Es verschiebt sich, ohne die Breite zu ändern.',
                  c1A='momentane Zerfallsgeschwindigkeit zum Zeitpunkt $t$', c1B='Anzahl der bis $t$ zerfallenen Atome', c1C='mittlere Zerfallsgeschwindigkeit bis $t$', c1D='Halbwertszeit zum Zeitpunkt $t$',
                  c2A='$N(t + 1) - N(t) = -p \\cdot N(t)$', c2B='$N(t + 1) - N(t) = -p$', c2C='$N(t + 1) - N(t) = -p \\cdot t$', c2D='$N(t + 1) - N(t) = p \\cdot N(t)$'))
T.write(V)

# ---------------------------------------------------------------- 3 Blutgruppen
T = Alt('ahs-2015-PT1-2-03', 'blutgruppen-wahrscheinlichkeiten', 'Blutgruppen', ['typ 2', 'relative-haeufigkeit', 'binomialverteilung', 'konfidenzintervall', 'baumdiagramm', 'interpretieren'],
        grade=12, diff=3, mins=25)
T.context = ('Relative Häufigkeiten der Blutgruppen (AB0-System): Österreich A 41 %, 0 37 %, B 15 %, AB 7 %; Deutschland A 43 %, 0 41 %, B 11 %, AB 5 %; weltweit A 40 %, 0 45 %, B 11 %, AB 4 %.\n\n'
             '| | A+ | A– | B+ | B– | 0+ | 0– | AB+ | AB– |\n|---|---|---|---|---|---|---|---|---|\n| Österreich | 33 % | 8 % | 12 % | 3 % | 30 % | 7 % | 6 % | 1 % |\n\n'
             'Verträglichkeit: 0– kann allen spenden, 0+ allen Rhesus-positiven; A– an A–, A+, AB–, AB+; A+ an A+, AB+; B– an B–, B+, AB–, AB+; B+ an B+, AB+; AB– an AB–, AB+; AB+ nur an AB+.')
T.mc('a1', 'WS 1.1', 'Welche Blutgruppen sind sowohl in Österreich als auch in Deutschland häufiger als im weltweiten Durchschnitt?', 'Werte vergleichen.', 'A und AB')
T.mc('a2', 'WS 1.3', '„Blutgruppe B hat in Deutschland und Österreich zusammen eine relative Häufigkeit von 13 %.“ Stimmt das?', 'Darf man die beiden Prozentsätze einfach mitteln?',
     'Nein: $\\frac{15 \\% + 11 \\%}{2} = 13 \\%$ gilt nur bei gleich vielen Einwohner/innen; die Länder sind verschieden groß, der gemeinsame Anteil liegt näher bei 11 %.')
T.mc('b1', 'WS 2.2', 'Person X (Österreich) hat Blutgruppe [[o.G]]. Mit welcher Wahrscheinlichkeit ist X als Spender/in für eine zufällig gewählte Person Y in Österreich geeignet?',
     'Anteile aller Empfängergruppen von [[o.G]] addieren.', '[[o.recv]] $= [[o.pr]] \\%$')
T.mc('b2', 'WS 3.4', 'Wie viele von [[o.n]] zufällig gewählten Österreicher/innen kommen als Spender/in für X infrage? Gesucht ist ein um den Erwartungswert symmetrisches 90-%-Intervall.',
     'Spendergruppen für [[o.G]]: [[o.dons]]; $\\mu \\pm 1{,}645\\sigma$.', '$p = [[o.pd]]$, $\\mu = [[o.mu]]$, $\\sigma \\approx [[o.sg]]$: $\\lbrack [[o.lo]]; [[o.hi]] \\rbrack$')
T.mc('c1', 'WS 4.1', 'Von [[o.nc]] Blutspender/innen einer Gemeinde hatten [[o.xc]] Blutgruppe A. Welches symmetrische 95-%-Konfidenzintervall ergibt sich für den Anteil?', '$h \\pm 1{,}96\\sqrt{\\frac{h(1-h)}{n}}$.',
     '$h = [[o.hc]]$: [[o.c1A]]')
T.mc('c2', 'WS 4.1', 'Wie kann man das Intervall bei gleichem Stichprobenergebnis schmäler machen?', 'Wovon hängt die Breite ab?', 'Größere Stichprobe oder geringeres Konfidenzniveau.')
T.mc('d1', 'WS 2.3', 'Eltern mit den Blutgruppen [[o.par]] haben zwei Kinder. Wahrscheinlichkeiten für ein Kind: [[o.dist]]. Wie groß ist die Wahrscheinlichkeit, dass beide Kinder dieselbe Blutgruppe haben?',
     'Für jede Blutgruppe $p^2$, dann addieren.', '[[o.sq]] $= [[o.ps]]$')
T.mc('d2', 'WS 2.3', 'Ein Kind hat Blutgruppe 0. Welche Blutgruppe kann der leibliche Vater sicher nicht haben?', 'Bei welchem Elternteil kommt nie ein Kind mit Blutgruppe 0 vor?', 'AB')
AT = {'A+': 33, 'A–': 8, 'B+': 12, 'B–': 3, '0+': 30, '0–': 7, 'AB+': 6, 'AB–': 1}
GIVE = {'0–': list(AT), '0+': ['0+', 'A+', 'B+', 'AB+'], 'A–': ['A–', 'A+', 'AB–', 'AB+'], 'A+': ['A+', 'AB+'], 'B–': ['B–', 'B+', 'AB–', 'AB+'], 'B+': ['B+', 'AB+'],
        'AB–': ['AB–', 'AB+'], 'AB+': ['AB+']}
PAR = [('A und 0', {'A': 0.75, '0': 0.25}), ('A und B', {'A': 0.1875, 'B': 0.1875, 'AB': 0.5625, '0': 0.0625}), ('A und AB', {'A': 0.5, 'B': 0.125, 'AB': 0.375}),
       ('AB und 0', {'A': 0.5, 'B': 0.5}), ('A und A', {'A': 0.9375, '0': 0.0625}), ('AB und AB', {'A': 0.25, 'B': 0.25, 'AB': 0.5}), ('B und AB', {'A': 0.125, 'B': 0.5, 'AB': 0.375})]
V = []
for G, n, (nc, xc), (par, dist) in grid(['A–', 'B–', 'A+', '0+', 'B+', 'AB–'], [100, 200, 50], [(150, 72), (200, 84), (120, 50), (180, 70), (250, 104)], PAR):
    rec = GIVE[G]
    pr = sum(AT[r] for r in rec)
    dons = [d for d, rs in GIVE.items() if G in rs]
    pd = sum(AT[d] for d in dons) / 100
    mu = n * pd
    sg = math.sqrt(n * pd * (1 - pd))
    lo, hi = math.ceil(mu - 1.645 * sg), math.floor(mu + 1.645 * sg)
    hc = xc / nc
    e = 1.96 * math.sqrt(hc * (1 - hc) / nc)
    ps = sum(v * v for v in dist.values())
    iv = lambda a_, b_: f'$\\lbrack {dm(round(a_, 3))}; {dm(round(b_, 3))} \\rbrack$'
    wrong = [d for d in AT if d not in rec]
    V.append(dict(G=G, recv=' + '.join(f'{AT[r]} %' for r in rec), pr=pr, n=n, dons=', '.join(dons), pd=dm(pd), mu=dm(round(mu, 2)), sg=dm(round(sg, 2)), lo=lo, hi=hi,
                  nc=nc, xc=xc, hc=dm(round(hc, 3)), par=par, dist=', '.join(f'{k}: ${dm(v * 100)} \\%$' for k, v in dist.items()),
                  sq=' + '.join(f'${dm(v)}^2$' for v in dist.values()), ps=dm(round(ps, 4)),
                  a1A='A und AB', a1B='A und 0', a1C='B und AB', a1D='nur 0',
                  a2A='Nein, die Länder haben verschieden viele Einwohner/innen; das einfache Mittel ist falsch.', a2B='Ja, das Mittel aus 15 % und 11 % ist 13 %.', a2C='Ja, weil beide Länder Nachbarländer sind.', a2D='Nein, zusammen sind es 26 %.',
                  b1A=f'${pr} \\%$', b1B=f'${AT[G]} \\%$', b1C=f'${sum(AT[d] for d in dons)} \\%$' if sum(AT[d] for d in dons) != pr else f'${100 - pr} \\%$', b1D=f'${100 - pr} \\%$' if 100 - pr != sum(AT[d] for d in dons) else f'${pr + 7} \\%$',
                  b2A=f'$\\lbrack {lo}; {hi} \\rbrack$', b2B=f'$\\lbrack {math.ceil(mu - 1.96 * sg)}; {math.floor(mu + 1.96 * sg)} \\rbrack$' if (math.ceil(mu - 1.96 * sg), math.floor(mu + 1.96 * sg)) != (lo, hi) else f'$\\lbrack {lo - 2}; {hi + 2} \\rbrack$',
                  b2C=f'$\\lbrack {math.ceil(mu - 1.645 * sg * sg)}; {math.floor(mu + 1.645 * sg * sg)} \\rbrack$' if round(sg, 2) != 1 else f'$\\lbrack {lo + 1}; {hi - 1} \\rbrack$',
                  b2D=f'$\\lbrack {max(0, round(mu) - 2)}; {round(mu) + 2} \\rbrack$' if (max(0, round(mu) - 2), round(mu) + 2) != (lo, hi) else f'$\\lbrack {lo - 1}; {hi + 3} \\rbrack$',
                  c1A=iv(hc - e, hc + e), c1B=iv(hc - e / 1.96, hc + e / 1.96), c1C=iv(hc - 1.645 * e / 1.96, hc + 1.645 * e / 1.96), c1D=iv(hc - 2.576 * e / 1.96, hc + 2.576 * e / 1.96),
                  c2A='größere Stichprobe oder geringeres Konfidenzniveau', c2B='kleinere Stichprobe oder höheres Konfidenzniveau', c2C='größere Stichprobe oder höheres Konfidenzniveau',
                  c2D='kleinere Stichprobe oder geringeres Konfidenzniveau',
                  d1A=f'${dm(round(ps, 4))}$', d1B=f'${dm(round(max(dist.values()), 4))}$', d1C=f'${dm(round(sum(dist.values()) / len(dist), 4))}$' if abs(sum(dist.values()) / len(dist) - ps) > 0.001 else f'${dm(round(ps / 2, 4))}$',
                  d1D=f'${dm(round(sum(v * v for v in dist.values()) * 2, 4))}$' if ps * 2 <= 1 else f'${dm(round(1 - ps, 4))}$',
                  d2A='AB', d2B='A', d2C='0', d2D='B'))
T.write(V)

# ---------------------------------------------------------------- 4 Füllen eines Gefäßes
T = Alt('ahs-2015-PT1-2-04', 'fuellen-eines-gefaesses', 'Füllen eines Gefäßes', ['typ 2', 'lineare-funktion', 'integral', 'volumen', 'aenderungsrate', 'quadratische-gleichung'],
        grade=12, diff=4, mins=20)
T.context = ('Ein [[o.H]] cm hohes Gefäß hat in jeder Höhe $h$ einen rechteckigen Querschnitt. Die Länge beträgt am Boden [[o.L0]] cm und nimmt linear bis auf [[o.L1]] cm am Rand zu; '
             'die Breite ist überall [[o.W]] cm. Das leere Gefäß wird mit konstant $q\'(t) = [[o.r]]$ ml/s befüllt.')
T.mc('a1', 'FA 2.2', 'Welche Formel gilt für die Länge $a(h)$ des Querschnitts in der Höhe $h$?', '$a(0) = [[o.L0]]$, $a([[o.H]]) = [[o.L1]]$.', '$a(h) = [[o.k]] h + [[o.L0]]$')
T.mc('a2', 'AN 4.3', 'Was bedeutet $[[o.W]] \\cdot \\int_0^{[[o.x]]} a(h)\\,\\mathrm{d}h$?', 'Querschnittsfläche über die Höhe integriert.', 'Das Flüssigkeitsvolumen in ml, wenn das Gefäß bis zur Höhe [[o.x]] cm gefüllt ist.')
T.mc('b1', 'AN 1.3', 'Wie lange dauert es, das Gefäß bis zum Rand zu füllen?', 'Gesamtvolumen durch Zuflussrate.', '$V = [[o.W]] \\cdot \\int_0^{[[o.H]]} a(h)\\,\\mathrm{d}h = [[o.Vt]]$ ml; $\\frac{[[o.Vt]]}{[[o.r]]} \\approx [[o.tf]]$ s')
T.mc('c1', 'AN 4.3', 'Wie hoch steht die Flüssigkeit, wenn [[o.Vq]] ml eingefüllt sind?', '$\\int_0^x ([[o.A1]] h + [[o.A0]])\\,\\mathrm{d}h = [[o.Vq]]$ lösen.',
     '$[[o.A12]] x^2 + [[o.A0]] x = [[o.Vq]] \\Rightarrow x \\approx [[o.xh]]$ cm')
T.mc('c2', 'AN 1.3', 'Die Querschnittsfläche ist $A(h) = [[o.A1]] h + [[o.A0]]$. Was gibt $[[o.A1]]$ an?', 'Steigung einer linearen Funktion.', 'Um so viele cm² nimmt die Querschnittsfläche pro cm Höhe zu.')
V = []
for (H, L0, L1, W), r, (xf, vf) in grid([(20, 10, 16, 12), (25, 8, 18, 10), (30, 12, 21, 10), (20, 15, 25, 8), (24, 10, 22, 12), (18, 9, 15, 14)], [80, 50, 100, 60],
                                        [(0.75, 0.6), (0.5, 0.4), (0.6, 0.75), (0.8, 0.5)]):
    k = Fr(L1 - L0, H)
    A1, A0 = W * k, W * L0
    Vt = W * (L0 * H + k * H * H / 2)
    x = int(H * xf)
    Vq = int(round(float(Vt) * vf, -2))
    xh = (-A0 + math.sqrt(A0 * A0 + 2 * float(A1) * Vq)) / float(A1)
    V.append(dict(H=H, L0=L0, L1=L1, W=W, r=r, k=dm(float(k)), x=x, Vt=dm(float(Vt)), tf=dm(round(float(Vt) / r, 2)), Vq=Vq, A1=dm(float(A1)), A0=A0, A12=dm(float(A1) / 2), xh=dm(round(xh, 2)),
                  a1A=f'$a(h) = {dm(float(k))} h + {L0}$', a1B=f'$a(h) = {dm(float(k))} h + {L1}$', a1C=f'$a(h) = {dm(round(L1 / H, 3))} h + {L0}$', a1D=f'$a(h) = {dm(float(-k))} h + {L1}$',
                  a2A=f'Volumen bis zur Höhe {x} cm', a2B=f'Querschnittsfläche in der Höhe {x} cm', a2C=f'Volumen oberhalb der Höhe {x} cm', a2D=f'Füllzeit bis zur Höhe {x} cm',
                  b1A=f'$\\approx {dm(round(float(Vt) / r, 1))}$ s', b1B=f'$\\approx {dm(round(W * L1 * H / r, 1))}$ s', b1C=f'$\\approx {dm(round(W * L0 * H / r, 1))}$ s', b1D=f'$\\approx {dm(round(float(Vt) / r / 60, 2))}$ s',
                  c1A=f'$\\approx {dm(round(xh, 1))}$ cm', c1B=f'$\\approx {dm(round(Vq / A0, 1))}$ cm', c1C=f'$\\approx {dm(round(Vq / (W * L1), 1))}$ cm', c1D=f'$\\approx {dm(round(H * vf, 1))}$ cm' if abs(H * vf - xh) > 0.1 else f'$\\approx {dm(round(xh + 2, 1))}$ cm',
                  c2A='Zunahme der Querschnittsfläche pro cm Höhe in cm²', c2B='Querschnittsfläche am Boden in cm²', c2C='Zunahme der Länge pro cm Höhe in cm', c2D='Volumenzunahme pro Sekunde in ml'))
T.write(V)
