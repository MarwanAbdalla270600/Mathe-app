"""Altmatura AHS, 2. Nebentermin 2017 (Jänner 2018) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, eu
from t1lib import frac, col, poly

seed(17031)
P = 'ahs-2017-PT3-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
cv = lambda v: f'\\begin{{pmatrix}} {v[0]} \\\\ {v[1]} \\end{{pmatrix}}'
SOL2 = 'Zutreffend sind die Aussagen „[[o.a1R1]]“ und „[[o.a1R2]]“'


def pick(tr, fa, n=4):
    out = []
    for _ in range(n):
        t2, f3 = R.sample(tr, 2), R.sample(fa, 3)
        out.append(dict(a1R1=t2[0], a1R2=t2[1], a1F1=f3[0], a1F2=f3[1], a1F3=f3[2]))
    return out


def four(ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'a1{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- 01 Anzahl der Personen in einem Autobus
T = Alt(P + '01', 'autobus-passagiere-lenker-gleichung-aufstellen', 'Anzahl der Personen in einem Autobus', ['typ 1', 'gleichungen', 'modellierung', 'textaufgabe'], grade=9, diff=2)
T.mc('a1', 'AG 2.2', 'Die Variable $F$ bezeichnet die Anzahl der weiblichen Passagiere in einem [[o.fz]], $M$ die Anzahl der männlichen Passagiere. Zusammen mit [[o.crew]] sind [[o.rel]] in diesem [[o.fz]]. ([[o.note]] nicht bei den Passagieren mitgezählt.)\n\nKreuzen Sie die Gleichung an, die diesen Zusammenhang richtig beschreibt.',
     'Zählen Sie zuerst alle Männer und alle Frauen (inklusive Personal) und setzen Sie dann die Vielfachen-Beziehung an.', '[[o.why]], also [[o.a1A]]')
term = lambda v, a: v if a == 0 else f'{v} + {a}'
mul = lambda k, s: s if k == 1 else (f'{k} \\cdot ({s})' if '+' in s else f'{k} \\cdot {s}')
V = []
for fz, (crew, note, dm_, dw), k, men_more in grid(['Autobus', 'Zug', 'Flugzeug', 'Schiff'], [('dem Lenker (männlich)', 'Der Lenker wird', 1, 0), ('der Lenkerin (weiblich)', 'Die Lenkerin wird', 0, 1),
                                                     ('dem Lenker (männlich) und einer Begleiterin (weiblich)', 'Lenker und Begleiterin werden', 1, 1), ('zwei Fahrerinnen (weiblich)', 'Die Fahrerinnen werden', 0, 2)], [2, 3, 4], [True, False]):
    Ms, Fs = term('M', dm_), term('F', dw)
    if men_more:
        rel = {2: 'doppelt', 3: 'dreimal', 4: 'viermal'}[k] + ' so viele Männer wie Frauen'
        ok = f'${Ms} = {mul(k, Fs)}$'
        wr = [f'${mul(k, Ms)} = {Fs}$', f'$M = {mul(k, Fs)}$', f'${Ms} = {mul(k, "F")}$' if dw else f'$M + {dm_ + 1} = {mul(k, Fs)}$', f'$F = {mul(k, "M")} + 1$', f'${mul(k, "F")} = M$', f'${term("M", max(dm_ - 1, 0) if dm_ else 1)} = {mul(k, Fs)}$']
        why = f'Männer insgesamt: ${Ms}$, Frauen insgesamt: ${Fs}$; es gibt ${k}$-mal so viele Männer'
    else:
        rel = {2: 'doppelt', 3: 'dreimal', 4: 'viermal'}[k] + ' so viele Frauen wie Männer'
        ok = f'${Fs} = {mul(k, Ms)}$'
        wr = [f'${mul(k, Fs)} = {Ms}$', f'$F = {mul(k, Ms)}$', f'${Fs} = {mul(k, "M")}$' if dm_ else f'$F + {dw + 1} = {mul(k, Ms)}$', f'$M = {mul(k, "F")} + 1$', f'${mul(k, "M")} = F$', f'${term("F", max(dw - 1, 0) if dw else 1)} = {mul(k, Ms)}$']
        why = f'Frauen insgesamt: ${Fs}$, Männer insgesamt: ${Ms}$; es gibt ${k}$-mal so viele Frauen'
    o = four(ok, wr)
    if o:
        V.append(dict(fz=fz, crew=crew, note=note, rel=rel, why=why, **o))
T.write(V)

# ---------------------------------------------------------------- 02 Fahrzeit von Zügen
T = Alt(P + '02', 'zwei-zuege-begegnung-fahrzeit-gleichung', 'Fahrzeit von Zügen', ['typ 1', 'gleichungen', 'bewegung', 'lineare gleichung'], grade=9, diff=2)
T.mc('a1', 'AG 2.2', 'Um $[[o.h0]]$ Uhr fährt ein Güterzug von [[o.X]] in Richtung [[o.Y]] ab. Vom $[[o.D]]$ km entfernten Bahnhof [[o.Y]] fährt [[o.del]] später ein Schnellzug Richtung [[o.X]] ab. Die mittlere Geschwindigkeit des Güterzugs beträgt $[[o.v1]]$ km/h, jene des Schnellzugs $[[o.v2]]$ km/h. Mit $t$ wird die Fahrzeit des Güterzugs (in Stunden) bis zur Begegnung bezeichnet.\n\nKreuzen Sie die zutreffende Gleichung samt Lösung an.',
     'Bis zur Begegnung legen beide Züge zusammen die gesamte Strecke zurück; der Schnellzug ist um [[o.del]] kürzer unterwegs.', '[[o.a1A]]')
DEL = {Fr(1, 2): ('eine halbe Stunde', '0{,}5'), Fr(1, 4): ('eine Viertelstunde', '0{,}25'), Fr(1): ('eine Stunde', '1')}
V = []
for (X, Y), D, d, v1, v2 in grid([('Salzburg', 'Linz'), ('Wien', 'Graz'), ('Innsbruck', 'Bregenz'), ('Linz', 'Wien'), ('Graz', 'Klagenfurt')], [124, 150, 180, 200, 240], list(DEL), [80, 90, 100, 120], [140, 150, 160]):
    t = (D + v2 * d) / (v1 + v2)
    if t <= d:
        continue
    ds, dd = DEL[d]
    eq = lambda a, b, c: f'${v1} \\cdot {a} + {v2} \\cdot {b} = {D}$, $t \\approx {dm(round(float(c), 3))}$ h'
    ok = eq('t', f'(t - {dd})', t)
    wr = [eq('t', f'(t + {dd})', (D - v2 * d) / (v1 + v2)), eq('t', 't', Fr(D, v1 + v2)), f'${v2} \\cdot t - {v1} \\cdot (t - {dd}) = {D}$, $t \\approx {dm(round(float((D - v1 * d) / (v2 - v1)), 3))}$ h',
          eq(f'(t - {dd})', 't', (D + v1 * d) / (v1 + v2))]
    o = four(ok, wr)
    if o:
        V.append(dict(h0=R.choice(['8{:}00', '7{:}30', '9{:}15', '6{:}45']), X=X, Y=Y, D=D, del_=ds, v1=v1, v2=v2, **o))
for v in V:
    v['del'] = v.pop('del_')
T.write(V)

skip(P + '03', 'dublette', 'am-ahs1-quadratische-gleichung-loesungsanzahl-aus-vorzeichen')

# ---------------------------------------------------------------- 04 Orthogonale Vektoren
T = Alt(P + '04', 'differenzvektor-normal-parameter-berechnen', 'Orthogonale Vektoren', ['typ 1', 'vektoren', 'skalarprodukt', 'normal'], grade=10, diff=2)
T.mc('a1', 'AG 3.5', 'Gegeben sind die Vektoren $\\vec{a} = [[o.a]]$, $\\vec{b} = \\begin{pmatrix} x \\\\ 0 \\end{pmatrix}$ mit $x \\in \\mathbb{R}$, $\\vec{c} = [[o.c]]$ und $\\vec{d} = \\vec{a} - \\vec{b}$.\n\nKreuzen Sie den Wert von $x$ an, für den die Vektoren $\\vec{c}$ und $\\vec{d}$ aufeinander normal stehen.',
     'Es muss $\\vec{c} \\cdot \\vec{d} = 0$ gelten, wobei $\\vec{d} = \\begin{pmatrix} [[o.a1_]] - x \\\\ [[o.a2]] \\end{pmatrix}$.', '$[[o.c1]] \\cdot ([[o.a1_]] - x) + [[o.c2]] \\cdot [[o.a2p]] = 0$, also [[o.a1A]]')
V = []
for a1, a2, c1, c2 in grid([2, 3, -1, 4, 1, -3], [2, 1, -2, 3, 5], [1, 2, -1, 3, 4], [1, 3, -2, 2, 5]):
    x = a1 + Fr(c2 * a2, c1)
    wr = [a1 - Fr(c2 * a2, c1), Fr(c2 * a2, c1), -x, a1 + Fr(c1 * a2, c2), Fr(-c2 * a2, c1)]
    o = four(f'$x = {fr(x)}$', [f'$x = {fr(w)}$' for w in wr])
    if o:
        V.append(dict(a=cv((a1, a2)), c=cv((c1, c2)), a1_=a1, a2=a2, c1=c1, c2=c2 if c2 > 0 else f'({c2})', a2p=a2 if a2 > 0 else f'({a2})', **o))
T.write(V)

# ---------------------------------------------------------------- 05 Gefälle einer Regenrinne
T = Alt(P + '05', 'neigung-hoehenunterschied-laenge-winkel-formel', 'Gefälle einer Regenrinne', ['typ 1', 'trigonometrie', 'rechtwinkeliges dreieck', 'formeln'], grade=10, diff=1)
T.mc('a1', 'AG 4.1', '[[o.ctx]] hat die Länge $l$ (in Metern) und ist unter dem Winkel $\\alpha$ zur Horizontalen geneigt. Dadurch ergibt sich zwischen den beiden Endpunkten ein Höhenunterschied von $h$ Metern und ein horizontaler Abstand von $d$ Metern.\n\nKreuzen Sie die zutreffende Formel für $[[o.tg]]$ an.',
     'Die Länge $l$ ist die Hypotenuse, $h$ die Gegenkathete und $d$ die Ankathete von $\\alpha$.', '[[o.a1A]]')
FORMS = {'h_l': ('h', 'h = l \\cdot \\sin(\\alpha)'), 'd_l': ('d', 'd = l \\cdot \\cos(\\alpha)'), 'l_h': ('l', 'l = \\frac{h}{\\sin(\\alpha)}'), 'l_d': ('l', 'l = \\frac{d}{\\cos(\\alpha)}'),
         'h_d': ('h', 'h = d \\cdot \\tan(\\alpha)'), 'd_h': ('d', 'd = \\frac{h}{\\tan(\\alpha)}')}
ALT = {'h': ['h = l \\cdot \\cos(\\alpha)', 'h = l \\cdot \\tan(\\alpha)', 'h = \\frac{l}{\\sin(\\alpha)}', 'h = \\frac{\\sin(\\alpha)}{l}', 'h = d \\cdot \\sin(\\alpha)', 'h = \\frac{d}{\\tan(\\alpha)}'],
       'd': ['d = l \\cdot \\sin(\\alpha)', 'd = \\frac{l}{\\cos(\\alpha)}', 'd = h \\cdot \\tan(\\alpha)', 'd = l \\cdot \\tan(\\alpha)', 'd = \\frac{h}{\\sin(\\alpha)}'],
       'l': ['l = h \\cdot \\sin(\\alpha)', 'l = \\frac{h}{\\cos(\\alpha)}', 'l = d \\cdot \\cos(\\alpha)', 'l = \\frac{d}{\\sin(\\alpha)}', 'l = h \\cdot \\tan(\\alpha)']}
V = []
for ctx, key, rep in grid(['Eine Regenrinne', 'Eine Rollstuhlrampe', 'Eine Wasserrutsche', 'Ein Förderband', 'Eine Seilbahnstrecke (geradlinig)'], list(FORMS), range(2)):
    tg, ok = FORMS[key]
    givens = {'h_l': 'h$ in Abhängigkeit von $l$ und $\\alpha', 'd_l': 'd$ in Abhängigkeit von $l$ und $\\alpha', 'l_h': 'l$ in Abhängigkeit von $h$ und $\\alpha',
              'l_d': 'l$ in Abhängigkeit von $d$ und $\\alpha', 'h_d': 'h$ in Abhängigkeit von $d$ und $\\alpha', 'd_h': 'd$ in Abhängigkeit von $h$ und $\\alpha'}[key]
    src = key.split('_')[1]
    wr = [w for w in ALT[tg] if (src in w.split('=')[1])]
    if len(wr) < 3:
        wr = ALT[tg]
    V.append(dict(ctx=ctx, tg=givens, **four(f'${ok}$', [f'${w}$' for w in wr])))
T.write(V)

skip(P + '06', 'dublette', 'am-ahs1-einheitskreis-winkel-aus-sinus-cosinus-beziehung')

# ---------------------------------------------------------------- 07 Stefan-Boltzmann-Gesetz
T = Alt(P + '07', 'formel-funktion-einer-groesse-funktionstyp-erkennen', 'Stefan-Boltzmann-Gesetz', ['typ 1', 'funktionstypen', 'potenzfunktion', 'formeln'], grade=10, diff=2)
T.gap('a1', 'FA 1.2', '[[o.intro]]\n\nErgänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.\n\n[[o.cond]], ist $[[o.Y]]$ eine Funktion **(1)**; es handelt sich dabei um eine **(2)**.',
      'Nur die Größe, die nicht als konstant bzw. bekannt angegeben ist, kommt als Variable in Frage. Achten Sie darauf, ob sie als Basis (Potenz) oder im Exponenten steht.', '[[o.a1g1a]], [[o.a1g2a]]')
FS = [('Die Leuchtkraft $L$ eines Sterns ist $L = 4 \\cdot \\pi \\cdot R^2 \\cdot T^4 \\cdot \\sigma$ ($R$ … Sternradius, $T$ … Oberflächentemperatur, $\\sigma$ … Konstante).', 'L',
       [('Für verschiedene Sterne mit gleichem, bekanntem Sternradius $R$', 'der Oberflächentemperatur $T$', 'Potenzfunktion'), ('Für verschiedene Sterne mit gleicher, bekannter Oberflächentemperatur $T$', 'des Sternradius $R$', 'Potenzfunktion')],
       ['des Sternradius $R$', 'der Oberflächentemperatur $T$', 'der Konstanten $\\sigma$']),
      ('Die kinetische Energie eines Körpers ist $E = \\frac{m \\cdot v^2}{2}$ ($m$ … Masse, $v$ … Geschwindigkeit).', 'E',
       [('Für Körper mit gleicher, bekannter Masse $m$', 'der Geschwindigkeit $v$', 'Potenzfunktion'), ('Für Körper mit gleicher, bekannter Geschwindigkeit $v$', 'der Masse $m$', 'linearen Funktion')],
       ['der Masse $m$', 'der Geschwindigkeit $v$', 'der Zahl $2$']),
      ('Ein Kapital $K_0$ wächst bei einem Jahreszinssatz $i$ in $n$ Jahren auf $K = K_0 \\cdot (1 + i)^n$ an.', 'K',
       [('Bei gleichem, bekanntem Anfangskapital $K_0$ und gleichem Zinssatz $i$', 'der Laufzeit $n$', 'Exponentialfunktion'), ('Bei gleichem, bekanntem Zinssatz $i$ und gleicher Laufzeit $n$', 'des Anfangskapitals $K_0$', 'linearen Funktion')],
       ['des Anfangskapitals $K_0$', 'der Laufzeit $n$', 'des Zinssatzes $i$']),
      ('Die Gravitationskraft zwischen zwei Körpern ist $F = G \\cdot \\frac{m_1 \\cdot m_2}{r^2}$ ($m_1, m_2$ … Massen, $r$ … Abstand, $G$ … Konstante).', 'F',
       [('Für Körper mit gleichen, bekannten Massen $m_1$ und $m_2$', 'des Abstands $r$', 'Potenzfunktion'), ('Für gleichen, bekannten Abstand $r$ und gleiche Masse $m_2$', 'der Masse $m_1$', 'linearen Funktion')],
       ['der Masse $m_1$', 'des Abstands $r$', 'der Konstanten $G$']),
      ('Die Anzahl der Atomkerne eines radioaktiven Stoffes ist $N = N_0 \\cdot \\mathrm{e}^{-\\lambda \\cdot t}$ ($N_0$ … Anfangsanzahl, $\\lambda$ … Zerfallskonstante, $t$ … Zeit).', 'N',
       [('Bei gleicher, bekannter Anfangsanzahl $N_0$ und Zerfallskonstante $\\lambda$', 'der Zeit $t$', 'Exponentialfunktion'), ('Bei gleicher, bekannter Zerfallskonstante $\\lambda$ und Zeit $t$', 'der Anfangsanzahl $N_0$', 'linearen Funktion')],
       ['der Anfangsanzahl $N_0$', 'der Zeit $t$', 'der Zerfallskonstanten $\\lambda$']),
      ('Das Volumen einer Kugel mit Radius $r$ ist $V = \\frac{4}{3} \\cdot \\pi \\cdot r^3$.', 'V',
       [('Für verschiedene Kugeln', 'des Radius $r$', 'Potenzfunktion')], ['des Radius $r$', 'der Zahl $\\pi$', 'der Zahl $\\frac{4}{3}$']),
      ('Der Flächeninhalt eines Rechtecks mit den Seitenlängen $a$ und $b$ ist $A = a \\cdot b$.', 'A',
       [('Für Rechtecke mit gleicher, bekannter Seitenlänge $a$', 'der Seitenlänge $b$', 'linearen Funktion'), ('Für Rechtecke mit gleicher, bekannter Seitenlänge $b$', 'der Seitenlänge $a$', 'linearen Funktion')],
       ['der Seitenlänge $a$', 'der Seitenlänge $b$', 'des Flächeninhalts $A$'])]
FS += [('Der Weg eines aus dem Stillstand gleichmäßig beschleunigten Körpers ist $s = \\frac{a}{2} \\cdot t^2$ ($a$ … Beschleunigung, $t$ … Zeit).', 's',
        [('Für gleiche, bekannte Beschleunigung $a$', 'der Zeit $t$', 'Potenzfunktion'), ('Für gleiche, bekannte Zeit $t$', 'der Beschleunigung $a$', 'linearen Funktion')],
        ['der Beschleunigung $a$', 'der Zeit $t$', 'der Zahl $2$']),
       ('Die Anzahl der Bakterien in einer Kultur ist $N = N_0 \\cdot 2^{\\frac{t}{d}}$ ($N_0$ … Anfangsanzahl, $d$ … Verdopplungszeit, $t$ … Zeit).', 'N',
        [('Bei gleicher, bekannter Anfangsanzahl $N_0$ und Verdopplungszeit $d$', 'der Zeit $t$', 'Exponentialfunktion'), ('Bei gleicher, bekannter Verdopplungszeit $d$ und Zeit $t$', 'der Anfangsanzahl $N_0$', 'linearen Funktion')],
        ['der Anfangsanzahl $N_0$', 'der Zeit $t$', 'der Verdopplungszeit $d$']),
       ('Die Schwingungsdauer eines Fadenpendels ist $T = 2 \\cdot \\pi \\cdot \\sqrt{\\frac{l}{g}}$ ($l$ … Pendellänge, $g$ … Fallbeschleunigung).', 'T',
        [('Bei gleicher, bekannter Fallbeschleunigung $g$', 'der Pendellänge $l$', 'Potenzfunktion')], ['der Pendellänge $l$', 'der Fallbeschleunigung $g$', 'der Zahl $\\pi$']),
       ('Für die elektrische Spannung gilt $U = R \\cdot I$ ($R$ … Widerstand, $I$ … Stromstärke).', 'U',
        [('Bei gleichem, bekanntem Widerstand $R$', 'der Stromstärke $I$', 'linearen Funktion'), ('Bei gleicher, bekannter Stromstärke $I$', 'des Widerstands $R$', 'linearen Funktion')],
        ['der Stromstärke $I$', 'des Widerstands $R$', 'der Spannung $U$']),
       ('Die Oberfläche eines Würfels mit Kantenlänge $a$ ist $O = 6 \\cdot a^2$.', 'O', [('Für verschiedene Würfel', 'der Kantenlänge $a$', 'Potenzfunktion')], ['der Kantenlänge $a$', 'der Zahl $6$', 'der Oberfläche $O$'])]
TYPES = ['linearen Funktion', 'Potenzfunktion', 'Exponentialfunktion']
V = []
for intro, Y, cases, vars_ in FS:
    for cond, var, typ in cases:
        for rep in range(3):
            o1 = [v for v in vars_ if v != var]
            o2 = [t for t in TYPES if t != typ]
            R.shuffle(o1); R.shuffle(o2)
            V.append(dict(intro=intro, Y=Y, cond=cond, a1g1a=var, a1g1b=o1[0], a1g1c=o1[1], a1g2a=typ if typ != 'linearen Funktion' else 'lineare Funktion',
                          a1g2b=o2[0].replace('linearen', 'lineare'), a1g2c=o2[1].replace('linearen', 'lineare')))
T.write(V)

skip(P + '08', 'im-srdp-pool', 'srdp-ag-schnittpunkte-quadratische-gleichung')

# ---------------------------------------------------------------- 09 Steigung einer linearen Funktion
T = Alt(P + '09', 'steigung-aus-zwei-allgemeinen-punkten', 'Steigung einer linearen Funktion', ['typ 1', 'lineare funktion', 'steigung', 'parameter'], grade=9, diff=2)
T.mc('a1', 'FA 2.3', 'Der Graph einer linearen Funktion $f$ verläuft durch die Punkte $A = ([[o.A]])$ und $B = ([[o.B]])$ mit $a, b \\in \\mathbb{R} \\setminus \\{0\\}$.\n\nKreuzen Sie die Steigung $k$ der Funktion $f$ an.',
     'Verwenden Sie $k = \\frac{y_B - y_A}{x_B - x_A}$.', '$k = \\frac{[[o.dy]]}{[[o.dx]]}$, also [[o.a1A]]')
def lin(c, v):
    return '0' if c == 0 else (v if c == 1 else ('-' + v if c == -1 else f'{c} \\cdot {v}'))
def kfrac(q):
    q = Fr(q); s = '-' if q < 0 else ''
    num = 'b' if abs(q.numerator) == 1 else f'{abs(q.numerator)} \\cdot b'
    den = 'a' if q.denominator == 1 else f'{q.denominator} \\cdot a'
    return f'{s}\\frac{{{num}}}{{{den}}}'
V = []
for m1, n1, m2, n2 in grid([1, 2, -1, 3], [1, -1, 2, 3], [5, 3, -2, 4, 2], [-3, 2, -1, 4, 5]):
    if m1 == m2 or n1 == n2:
        continue
    k = Fr(n2 - n1, m2 - m1)
    if k == 0:
        continue
    A = f'{lin(m1, "a")} \\mid {lin(n1, "b")}'; B = f'{lin(m2, "a")} \\mid {lin(n2, "b")}'
    wr = [Fr(m2 - m1, n2 - n1), -k, Fr(n2 + n1, m2 - m1) if n2 + n1 else 2 * k, Fr(n2, m2)]
    ok = f'$k = {kfrac(k)}$'
    wr = [f'$k = {kfrac(w)}$' for w in wr if w != k] + [f'$k = {kfrac(k).replace("{b}", "{X}").replace("{a}", "{b}").replace("{X}", "{a}").replace(" b}", " X}").replace(" a}", " b}").replace(" X}", " a}")}$']
    o = four(ok, wr)
    if o:
        V.append(dict(A=A, B=B, dy=f'{lin(n2, "b")} - ({lin(n1, "b")})', dx=f'{lin(m2, "a")} - ({lin(m1, "a")})', **o))
T.write(V)

# ---------------------------------------------------------------- 10 Änderungsprozess
T = Alt(P + '10', 'exponentialgleichung-aenderungsprozess-zuordnen', 'Änderungsprozess', ['typ 1', 'exponentialfunktion', 'prozent', 'wachstum'], grade=10, diff=1)
T.mc('a1', 'FA 5.3', 'Durch die Gleichung $N(t) = [[o.c]] \\cdot [[o.q]]^t$ wird ein Änderungsprozess einer Größe $N$ in Abhängigkeit von der Zeit $t$ beschrieben.\n\nKreuzen Sie den Änderungsprozess an, der durch diese Gleichung beschrieben werden kann.',
     'Der Faktor $[[o.q]]$ gibt an, welcher Anteil der jeweils vorhandenen Menge nach einer Zeiteinheit vorhanden ist.', '$[[o.q]] = 1 [[o.pm]] [[o.pd]]$ bedeutet eine [[o.art]] um $[[o.p]]\\,\\%$ pro Zeiteinheit, also: [[o.a1A]]')
V = []
for c, p, up in grid([1.2, 2.5, 3, 4.8, 10, 0.6], [2, 3, 5, 8, 12, 15, 25], [True, False]):
    q = 1 + p / 100 if up else 1 - p / 100
    if up:
        ok = R.choice([f'Der Wert einer Immobilie steigt pro Zeiteinheit um ${p}\\,\\%$.', f'Die Einwohnerzahl eines Landes nimmt pro Zeiteinheit um ${p}\\,\\%$ zu.', f'Ein Guthaben wächst pro Zeiteinheit um ${p}\\,\\%$.'])
    else:
        ok = R.choice([f'Pro Zeiteinheit nimmt die Temperaturdifferenz eines Körpers zur Umgebung um ${p}\\,\\%$ ab.', f'Von einer radioaktiven Substanz zerfallen pro Zeiteinheit ${p}\\,\\%$ der vorhandenen Menge.', f'Der Wert eines Autos sinkt pro Zeiteinheit um ${p}\\,\\%$.'])
    wr = [f'Von einer radioaktiven Substanz zerfallen pro Zeiteinheit ${dm(p / 100)}\\,\\%$ der vorhandenen Menge.', f'In ein Speicherbecken fließen pro Zeiteinheit ${dm(p / 100)}$ m³ Wasser zu.',
          f'Vom Wirkstoff eines Medikaments werden pro Zeiteinheit ${dm(c)}$ mg abgebaut.', f'Die Einwohnerzahl eines Landes nimmt pro Zeiteinheit um ${dm(c)}\\,\\%$ zu.',
          f'Der Wert einer Immobilie {"sinkt" if up else "steigt"} pro Zeiteinheit um ${p}\\,\\%$.', f'Eine Größe nimmt pro Zeiteinheit um ${dm(round(q * 100, 1))}\\,\\%$ zu.']
    V.append(dict(c=dm(c), q=dm(q), pm='+' if up else '-', pd=dm(p / 100), art='Zunahme' if up else 'Abnahme', p=p, **four(ok, wr)))
T.write(V)

# ---------------------------------------------------------------- 11 Halbwertszeiten
T = Alt(P + '11', 'zerfallsdaten-halbwertszeit-zuordnen', 'Halbwertszeiten', ['typ 1', 'exponentialfunktion', 'halbwertszeit', 'zuordnen'], grade=10, diff=2)
T.match('a1', 'FA 5.5', 'Die Menge $M(t)$ (in mg) von vier radioaktiven Substanzen nimmt jeweils exponentiell mit der Zeit $t$ (in Tagen) ab. Von jeder Substanz sind zwei Messwerte bekannt.\n\nOrdnen Sie den vier Substanzen jeweils die entsprechende Halbwertszeit zu.',
        'Bestimmen Sie, wie oft sich die Menge zwischen den beiden Zeitpunkten halbiert hat.', '[[o.sol]]')
HL = [1, 2, 3, 5, 10, 20]
LBL = {1: '$1$ Tag', 2: '$2$ Tage', 3: '$3$ Tage', 5: '$5$ Tage', 10: '$10$ Tage', 20: 'mehr als $10$ Tage'}
V = []
for _ in range(80):
    hs = R.sample(HL, 4)
    left = []
    for i, h in enumerate(hs):
        M0 = R.choice([40, 80, 120, 160, 200, 320])
        if h == 20:
            t = R.choice([10, 15, 20]); val = M0 * 2 ** (-t / 20)
            left.append(f'Substanz {"ABCD"[i]}: $M(0) = {M0}$ und $M({t}) \\approx {dm(round(val, 1))}$')
        else:
            n = R.choice([1, 2, 3]); t = n * h
            left.append(f'Substanz {"ABCD"[i]}: $M(0) = {M0}$ und $M({t}) = {dm(M0 / 2 ** n)}$')
    rest = [h for h in HL if h not in hs]
    V.append(dict(sol='; '.join(f'{l.split(":")[0]} ↔ {LBL[h]}' for l, h in zip(left, hs)), **{f'a1l{i + 1}': l for i, l in enumerate(left)}, **{f'a1r{i + 1}': LBL[h] for i, h in enumerate(hs)}, a1r5=LBL[rest[0]], a1r6=LBL[rest[1]]))
T.write(V)

skip(P + '12', 'im-srdp-pool', 'srdp-fa-sinusfunktion-parameter-aus-nullstellen')

# ---------------------------------------------------------------- 13 Radioaktiver Zerfall
T = Alt(P + '13', 'ausdruck-fuer-aenderungsmass-auswaehlen-menge', 'Radioaktiver Zerfall', ['typ 1', 'änderungsmaße', 'relative änderung', 'differenzenquotient'], grade=10, diff=1)
T.mc('a1', 'AN 1.1', 'Der Wert $[[o.f]](t)$ bezeichnet [[o.what]] nach $t$ [[o.u]].\n\nKreuzen Sie den Ausdruck an, der [[o.q]] innerhalb der ersten $[[o.b]]$ [[o.u]] beschreibt.',
     'Absolute Änderung: Differenz. Relative Änderung: Differenz durch Ausgangswert. Mittlere Änderungsrate: Differenz durch Zeitspanne.', '[[o.a1A]]')
V = []
for (f, what, u), b, kind in grid([('m', 'die vorhandene Menge eines radioaktiven Stoffes', 'Tagen'), ('N', 'die Anzahl der Bakterien in einer Kultur', 'Stunden'), ('K', 'den Kontostand eines Sparbuchs', 'Jahren'), ('h', 'die Höhe einer Pflanze', 'Wochen')],
                                  [2, 3, 4, 5, 6], ['rel', 'abs', 'mean', 'fac']):
    E = {'rel': f'\\frac{{{f}({b}) - {f}(0)}}{{{f}(0)}}', 'abs': f'{f}({b}) - {f}(0)', 'mean': f'\\frac{{{f}({b}) - {f}(0)}}{{{b}}}', 'fac': f'\\frac{{{f}({b})}}{{{f}(0)}}',
         'x1': f'\\frac{{{f}({b}) - {f}(0)}}{{{f}({b})}}', 'x2': f"{f}'({b})", 'x3': f'\\frac{{{f}({b}) - {f}(0)}}{{{f}(0) - {f}({b})}}'}
    Q = {'rel': 'die relative Änderung', 'abs': 'die absolute Änderung', 'mean': 'die mittlere Änderungsrate', 'fac': 'den Änderungsfaktor'}[kind]
    V.append(dict(f=f, what=what, u=u, b=b, q=Q, **four(f'${E[kind]}$', [f'${E[x]}$' for x in E if x != kind])))
T.write(V)

# ---------------------------------------------------------------- 14 Ableitung
T = Alt(P + '14', 'funktion-mit-ableitungsbeziehung-auswaehlen', 'Ableitung', ['typ 1', 'ableitung', 'exponentialfunktion', 'ableitungsregeln'], grade=11, diff=2)
T.mc('a1', 'AN 2.1', 'Gegeben sind Funktionsgleichungen mit einem Parameter $k \\in \\mathbb{Z} \\setminus \\{0\\}$.\n\nKreuzen Sie die Funktionsgleichung an, für die der Zusammenhang $[[o.rel]]$ für alle $x \\in \\mathbb{R}$ gilt.',
     'Leiten Sie jede Funktion ab und vergleichen Sie mit der geforderten Beziehung.', '[[o.why]], also [[o.a1A]]')
F = {'exp': ('f(x) = \\mathrm{e}^{k \\cdot x}', "f'(x) = k \\cdot f(x)", "f'(x) = k \\cdot \\mathrm{e}^{k \\cdot x} = k \\cdot f(x)"),
     'sin': ('f(x) = \\sin(k \\cdot x)', "f''(x) = -k^2 \\cdot f(x)", "f''(x) = -k^2 \\cdot \\sin(k \\cdot x)"),
     'lin': ('f(x) = k \\cdot x', "f'(x) = k", "f'(x) = k"),
     'pow': ('f(x) = x^k', "x \\cdot f'(x) = k \\cdot f(x)", "x \\cdot k \\cdot x^{k-1} = k \\cdot x^k"),
     'const': ('f(x) = k', "f'(x) = 0", "die Ableitung einer Konstanten ist $0$"),
     'cos': ('f(x) = \\cos(k \\cdot x)', "f'(x) = -k \\cdot \\sin(k \\cdot x)", "f'(x) = -k \\cdot \\sin(k \\cdot x)")}
EXTRA = ['f(x) = \\frac{k}{x}', 'f(x) = k \\cdot \\mathrm{e}^x', 'f(x) = \\mathrm{e}^{x + k}']
V = []
for key, rep in grid(list(F), range(6)):
    fx, rel, why = F[key]
    if key == 'const' and rep > 2:
        continue
    wr = [F[k][0] for k in F if k != key] + EXTRA
    if key == 'lin':
        wr = [w for w in wr if 'x + k' not in w]
    V.append(dict(rel=rel, why=(why if why.startswith('die') else f'${why}$'), **four(f'${fx}$', [f'${w}$' for w in wr])))
T.write(V)

# ---------------------------------------------------------------- 15 Flächeninhalt
T = Alt(P + '15', 'flaecheninhalt-aus-stammfunktionswerten-vorzeichen', 'Flächeninhalt', ['typ 1', 'integral', 'flächeninhalt', 'stammfunktion'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', 'Eine Polynomfunktion $f$ hat die Nullstellen $0$ und $[[o.b]]$ und verläuft im Intervall $(0; [[o.b]])$ [[o.pos]] der $x$-Achse. $F$ ist eine Stammfunktion von $f$ mit $F(0) = [[o.F0]]$ und $F([[o.b]]) = [[o.Fb]]$.\n\nKreuzen Sie den Inhalt des Flächenstücks an, das der Graph von $f$ im Intervall $\\lbrack 0; [[o.b]] \\rbrack$ mit der $x$-Achse einschließt.',
     'Berechnen Sie $\\int_0^{[[o.b]]} f(x)\\,\\mathrm{d}x = F([[o.b]]) - F(0)$ und beachten Sie das Vorzeichen.', '$\\int_0^{[[o.b]]} f(x)\\,\\mathrm{d}x = [[o.Fb]] - ([[o.F0]]) = [[o.I]]$, der Flächeninhalt ist daher $[[o.A]]$ FE, also [[o.a1A]]')
V = []
for b, F0, d, above in grid([2, 3, 4, 5, 6], [-3, -1, 0, 2, 5], [3, 4, 6, 8, 10, 12], [True, False]):
    Fb = F0 + d if above else F0 - d
    I = Fb - F0
    wr = [Fb, Fb + F0, -d, abs(Fb), 2 * d]
    o = four(f'${d}$ FE', [f'${w}$ FE' for w in wr if w != d])
    if o:
        V.append(dict(b=b, F0=F0, Fb=Fb, pos='oberhalb' if above else 'unterhalb', I=I, A=d, **o))
T.write(V)

# ---------------------------------------------------------------- 16 Wendestelle
T = Alt(P + '16', 'wendestelle-aus-ableitungsfunktion-pruefen', 'Wendestelle', ['typ 1', 'wendestelle', 'zweite ableitung', 'polynomfunktion'], grade=11, diff=2)
T.mc('a1', 'AN 3.3', 'Eine Polynomfunktion dritten Grades $f$ hat die Ableitungsfunktion $f\'$ mit $f\'(x) = [[o.fd]]$.\n\nKreuzen Sie die zutreffende Aussage über die Stelle $x = [[o.x]]$ an.',
     'Eine Polynomfunktion dritten Grades hat genau eine Wendestelle, nämlich die Nullstelle von $f\'\'$.', "$f''(x) = [[o.f2]]$, $f''([[o.x]]) = [[o.v]]$, also: [[o.a1A]]")
V = []
for a, w, c, is_w in grid([3, 6, 12, -3, -6, 9], [Fr(1, 6), Fr(1, 3), 1, 2, -1, Fr(1, 2), 3], [-8, 4, -2, 5, 0], [True, False]):
    b = -2 * a * w
    if b.denominator != 1:
        continue
    b = int(b)
    x = w if is_w else R.choice([w + 1, w - 2, 6, -w if w != 0 else 2])
    if not is_w and x == w:
        continue
    v = 2 * a * x + b
    fd = poly([a, b, c]); f2 = poly([2 * a, b]) if b else f'{2 * a} \\cdot x'
    if is_w:
        ok = f'$f$ hat an der Stelle $x = {fr(x)}$ eine Wendestelle, weil $f\'\'({fr(x)}) = 0$ ist und $f\'\'$ dort das Vorzeichen wechselt.'
    else:
        ok = f'$f$ hat an der Stelle $x = {fr(x)}$ keine Wendestelle, weil $f\'\'({fr(x)}) \\neq 0$ ist.'
    wr = [f'$f$ hat an der Stelle $x = {fr(x)}$ eine Wendestelle, weil $f\'({fr(x)}) \\neq 0$ ist.', f'$f$ hat an der Stelle $x = {fr(x)}$ keine Wendestelle, weil $f\'({fr(x)}) \\neq 0$ ist.',
          f'$f$ hat an der Stelle $x = {fr(x)}$ eine Wendestelle, weil $f\'\'({fr(x)}) = 0$ ist und $f\'\'$ dort das Vorzeichen wechselt.', f'$f$ hat an der Stelle $x = {fr(x)}$ keine Wendestelle, weil $f\'\'({fr(x)}) \\neq 0$ ist.',
          f'$f$ hat an der Stelle $x = {fr(x)}$ eine Extremstelle und daher keine Wendestelle.' if a * x * x + b * x + c != 0 else f'$f$ hat an der Stelle $x = {fr(x)}$ einen Sattelpunkt.', f'Ob $f$ an der Stelle $x = {fr(x)}$ eine Wendestelle hat, hängt von der Integrationskonstanten ab.']
    V.append(dict(fd=fd, f2=f2, x=fr(x), v=fr(v), **four(ok, wr)))
T.write(V)

skip(P + '17', 'im-srdp-pool', 'srdp-an-vorzeichen-bestimmter-integrale')

# ---------------------------------------------------------------- 18 Schadstoffausstoß
T = Alt(P + '18', 'integral-momentanrate-gesamtmenge-deuten', 'Schadstoffausstoß', ['typ 1', 'integral', 'änderungsrate', 'deutung'], grade=12, diff=2)
T.mc('a1', 'AN 4.3', '[[o.ctx]] Die Funktion $[[o.f]]$ beschreibt in Abhängigkeit von der Zeit $t$ [[o.rate]], wobei $[[o.f]](t)$ in [[o.U]] und $t$ in Stunden ($t = 0$ entspricht 0 Uhr) gemessen wird.\n\nKreuzen Sie die zutreffende Deutung des Ausdrucks $\\int_{[[o.a]]}^{[[o.b]]} [[o.f]](t)\\,\\mathrm{d}t$ an.',
     'Das Integral einer momentanen Rate über ein Zeitintervall liefert die gesamte Menge in diesem Zeitintervall.', '[[o.a1A]]')
CT = [('An einem Wintertag wird der Schadstoffausstoß eines Kamins gemessen.', 'A', 'den momentanen Schadstoffausstoß', 'Gramm pro Stunde', 'Gramm Schadstoff', 'ausgestoßen'),
      ('In einen Speicherteich fließt Wasser zu.', 'Z', 'die momentane Zuflussrate', 'Kubikmetern pro Stunde', 'Kubikmeter Wasser', 'zugeflossen'),
      ('Bei einem Musikfestival betreten laufend Personen das Gelände.', 'E', 'die momentane Eintrittsrate', 'Personen pro Stunde', 'Personen', 'auf das Gelände gekommen'),
      ('Eine Photovoltaikanlage erzeugt elektrische Energie.', 'P', 'die momentane Leistung', 'Kilowatt', 'Kilowattstunden elektrische Energie', 'erzeugt')]
V = []
for (ctx, f, rate, U, menge, verb), a, d in grid(CT, [0, 6, 8, 10, 12, 14], [2, 3, 4, 6]):
    b = a + d
    ok = f'Der Ausdruck gibt an, wie viele {menge} zwischen {a} Uhr und {b} Uhr insgesamt {verb} wurden.'.replace('Personen zwischen', 'Personen zwischen')
    if 'Personen' in menge:
        ok = f'Der Ausdruck gibt an, wie viele Personen zwischen {a} Uhr und {b} Uhr insgesamt auf das Gelände gekommen sind.'
    wr = [f'Der Ausdruck gibt {rate} um {b} Uhr an.', f'Der Ausdruck gibt die mittlere Änderung {rate.replace("die ", "der ").replace("momentane", "momentanen")} zwischen {a} Uhr und {b} Uhr an.',
          f'Der Ausdruck gibt die Zunahme {rate.replace("die ", "der ").replace("momentane", "momentanen")} zwischen {a} Uhr und {b} Uhr an.', f'Der Ausdruck gibt den durchschnittlichen Wert {rate.replace("die ", "der ").replace("momentane", "momentanen")} zwischen {a} Uhr und {b} Uhr an.']
    V.append(dict(ctx=ctx, f=f, rate=rate, U=U, a=a, b=b, **four(ok, wr)))
T.write(V)

# ---------------------------------------------------------------- 19 Statistische Darstellungen
T = Alt(P + '19', 'staengel-blatt-diagramm-boxplot-kennzahlen', 'Statistische Darstellungen', ['typ 1', 'boxplot', 'stängel-blatt-diagramm', 'quartile'], grade=10, diff=2)
T.mc('a1', 'WS 1.1', 'Bei einer Messstelle wurden an den $31$ Tagen eines Monats die Tageshöchsttemperaturen (in °C) aufgezeichnet:\n\n| Stängel | Blätter |\n|---|---|\n[[o.sb]]\n\nKreuzen Sie die Kennzahlen an, die für das zugehörige Kastenschaubild (Boxplot) benötigt werden.',
     'Ordnen Sie die $31$ Werte: Der Median ist der $16$. Wert, das untere Quartil der $8$. und das obere Quartil der $24$. Wert.', '[[o.a1A]]')
V = []
for _ in range(300):
    base = R.choice([18, 22, 25])
    data = sorted(R.randint(base, base + 16) for _ in range(31))
    q = lambda i: data[i - 1]
    mn, q1, me, q3, mx = data[0], q(8), q(16), q(24), data[-1]
    if len({mn, q1, me, q3, mx}) < 5 or q(7) == q(8) == q(9):
        continue
    stems = sorted({x // 10 for x in data})
    sb = '\n'.join(f'| ${s}$ | ' + ' '.join(f'${x % 10}$' for x in data if x // 10 == s) + ' |' for s in stems)
    fmt = lambda t: f'Minimum ${t[0]}$, unteres Quartil ${t[1]}$, Median ${t[2]}$, oberes Quartil ${t[3]}$, Maximum ${t[4]}$'
    mean = round(sum(data) / 31)
    wr = [(mn, q(9), me, q(23), mx), (mn, q1, mean, q3, mx) if mean != me else (mn, q1, me + 1, q3, mx), (mn, q(16 - 8 + 1), me, q(24 + 1), mx), (q1, mn, me, mx, q3), (mn, q(10), q(15), q(22), mx)]
    o = four(fmt((mn, q1, me, q3, mx)), [fmt(w) for w in wr if w != (mn, q1, me, q3, mx)])
    if o:
        V.append(dict(sb=sb, **o))
    if len(V) >= 40:
        break
T.write(V)

skip(P + '20', 'im-srdp-pool', 'srdp-ws-arithmetisches-mittel-werte-entfernen')

# ---------------------------------------------------------------- 21 Prüfung
T = Alt(P + '21', 'baumdiagramm-summenterm-deuten-pruefung', 'Prüfung', ['typ 1', 'wahrscheinlichkeit', 'baumdiagramm', 'deutung'], grade=10, diff=2)
T.mc('a1', 'WS 2.3', 'Studierende mussten entweder in [[o.A]] oder in [[o.B]] eine Prüfung ablegen. Ein Anteil von $[[o.p]]$ der Studierenden trat in [[o.A]] an, die übrigen in [[o.B]]. In [[o.A]] waren $[[o.pa]]$, in [[o.B]] $[[o.pb]]$ der Prüfungsergebnisse positiv.\n\nDer Prüfungsakt einer bzw. eines angetretenen Studierenden wird zufällig ausgewählt. Kreuzen Sie die zutreffende Deutung des Ausdrucks $[[o.ex]]$ an.',
     'Folgen Sie den Pfaden im Baumdiagramm: Produkte entlang eines Pfades, Summen über mehrere Pfade.', '[[o.a1A]]')
V = []
for (A, B), p, pa, pb, kind in grid([('Spanisch', 'Englisch'), ('Französisch', 'Italienisch'), ('Mathematik', 'Physik'), ('Latein', 'Griechisch')], [Fr(7, 10), Fr(6, 10), Fr(3, 10), Fr(45, 100)], [Fr(9, 10), Fr(8, 10), Fr(75, 100)], [Fr(8, 10), Fr(7, 10), Fr(85, 100)], ['pos', 'neg', 'Apos', 'Bneg']):
    if pa == pb:
        continue
    d = lambda x: dm(float(x))
    ex = {'pos': f'{d(p)} \\cdot {d(pa)} + (1 - {d(p)}) \\cdot {d(pb)}', 'neg': f'{d(p)} \\cdot (1 - {d(pa)}) + (1 - {d(p)}) \\cdot (1 - {d(pb)})',
          'Apos': f'{d(p)} \\cdot {d(pa)}', 'Bneg': f'(1 - {d(p)}) \\cdot (1 - {d(pb)})'}[kind]
    T_ = {'pos': 'Wahrscheinlichkeit, dass das Prüfungsergebnis positiv ist', 'neg': 'Wahrscheinlichkeit, dass das Prüfungsergebnis negativ ist',
          'Apos': f'Wahrscheinlichkeit, dass die Prüfung in {A} abgelegt wurde und positiv ist', 'Bneg': f'Wahrscheinlichkeit, dass die Prüfung in {B} abgelegt wurde und negativ ist',
          'x1': f'Wahrscheinlichkeit, dass die Prüfung in {A} abgelegt wurde', 'x2': f'Wahrscheinlichkeit, dass eine Prüfung in {A} positiv ist, wenn bekannt ist, dass sie in {A} abgelegt wurde',
          'x3': f'Wahrscheinlichkeit, dass die Prüfung in {A} abgelegt wurde und negativ ist', 'x4': f'Wahrscheinlichkeit, dass die Prüfung in {B} abgelegt wurde und positiv ist'}
    pre = 'Der Ausdruck gibt die '
    V.append(dict(A=A, B=B, p=d(p), pa=d(pa), pb=d(pb), ex=ex, **four(pre + T_[kind] + ' an.', [pre + T_[x] + ' an.' for x in T_ if x != kind])))
T.write(V)

# ---------------------------------------------------------------- 22 Wahrscheinlichkeit
T = Alt(P + '22', 'gegenwahrscheinlichkeit-aus-einzelwahrscheinlichkeiten', 'Wahrscheinlichkeit', ['typ 1', 'wahrscheinlichkeit', 'gegenereignis', 'zufallsvariable'], grade=10, diff=1)
T.mc('a1', 'WS 3.1', 'Die Zufallsvariable $X$ hat den Wertebereich $\\{0, 1, \\ldots, [[o.n]]\\}$. Gegeben sind die Wahrscheinlichkeiten [[o.given]].\n\nKreuzen Sie den Wert von $[[o.ask]]$ an.',
     'Die Summe aller Wahrscheinlichkeiten ist $1$. Verwenden Sie das Gegenereignis.', '$[[o.ask]] = [[o.calc]]$, also [[o.a1A]]')
V = []
for n, k, ps in grid([8, 10, 12, 15], [2, 3], [(35, 38, 12), (20, 25, 30), (10, 22, 28), (5, 15, 25), (40, 30, 10), (12, 18, 24)]):
    probs = [Fr(x, 100) for x in ps[:k]]
    given = ', '.join(f'$P(X = {i}) = {dm(float(p))}$' for i, p in enumerate(probs))
    mode = R.choice(['ge', 'gt'])
    ask = f'P(X \\geq {k})' if mode == 'ge' else f'P(X > {k - 1})'
    val = 1 - sum(probs)
    calc = '1 - ' + ' - '.join(dm(float(p)) for p in probs) + f' = {dm(float(val))}'
    wr = [sum(probs), 1 - probs[-1], 1 - sum(probs[:-1]), val / 2, 1 - probs[0] * probs[1]]
    o = four(f'${dm(float(val))}$', [f'${dm(round(float(w), 4))}$' for w in wr])
    if o:
        V.append(dict(n=n, given=given, ask=ask, calc=calc, **o))
T.write(V)

skip(P + '23', 'im-srdp-pool', 'srdp-ws-rosenstoecke-wahrscheinlichkeiten-vergleichen')
skip(P + '24', 'dublette', 'am-ahs1-konfidenzniveau-aus-intervall-ermitteln')
