"""Altmatura AHS, 2. Nebentermin 2014 (Jänner 2015) – Teil 1 (Aufgaben 1–24).
Grafik- und Zeichenaufgaben werden mit Termen, Tabellen oder Beschreibungen als Auswahlformat umgesetzt."""
import math, sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid
from t1lib import frac, poly

seed(14031)
P = 'ahs-2014-PT3-1-'
fr = lambda q: frac(Fr(q).limit_denominator(1000))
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


skip(P + '01', 'dublette', 'am-ahs1-konkrete-zahlen-zahlenmengen-zugehoerigkeit')

# ---------------------------------------------------------------- 02 Praxisgemeinschaft
T = Alt(P + '02', 'miete-aufteilen-gleichung-fuer-ausscheidende', 'Praxisgemeinschaft', ['typ 1', 'gleichungen', 'gleichung aufstellen', 'textaufgabe'], grade=9, diff=2)
T.mc('a1', 'AG 2.2', '[[o.ctx]]\n\nKreuzen Sie die Gleichung an, mit der die Anzahl $x$ derjenigen [[o.who]], die [[o.leave]], berechnet werden kann.',
     'Der Gesamtbetrag bleibt gleich: alte Anzahl mal alter Anteil = neue Anzahl mal neuer Anteil.', '[[o.a1A]]')
V = []
CT = [('In einer Gemeinschaftspraxis teilen sich $[[n]]$ Therapeutinnen und Therapeuten die Monatsmiete zu gleichen Teilen auf. Am Jahresende verlassen einige Mitglieder die Praxisgemeinschaft. Daher muss der Mietanteil der Verbleibenden um jeweils € $[[d]]$ erhöht werden und beträgt nun monatlich € $[[p]]$.', 'Mitglieder', 'die Praxisgemeinschaft verlassen'),
      ('$[[n]]$ Freundinnen und Freunde mieten gemeinsam eine Ferienwohnung und teilen sich den Preis zu gleichen Teilen. Kurz vor der Reise sagen einige ab, wodurch sich der Anteil für jede verbleibende Person um € $[[d]]$ auf € $[[p]]$ erhöht.', 'Personen', 'abgesagt haben'),
      ('Eine Klasse mit $[[n]]$ Schülerinnen und Schülern teilt die Kosten für einen Bus zu gleichen Teilen auf. Weil einige erkranken und nicht mitfahren, steigt der Anteil für jede mitfahrende Person um € $[[d]]$ auf € $[[p]]$.', 'Schülerinnen und Schüler', 'nicht mitfahren')]
for ctx, who, leave in CT:
    for n, old, x in [(6, 40, 2), (8, 30, 2), (10, 18, 4), (12, 25, 2), (5, 48, 1), (9, 20, 3), (24, 15, 4), (20, 12, 4)]:
        if (n * old) % (n - x):
            continue
        new = n * old // (n - x)
        d = new - old
        ok = f'${n} \\cdot {old} = ({n} - x) \\cdot {new}$'
        wr = [f'${n} \\cdot {new} = ({n} - x) \\cdot {old}$', f'${n} \\cdot {old} = ({n} + x) \\cdot {new}$', f'${n} \\cdot {old} = {n} \\cdot {new} - x$', f'$({n} - x) \\cdot {d} = {n} \\cdot {old}$', f'${n} \\cdot {old} + x \\cdot {d} = {n} \\cdot {new}$']
        V.append(dict(ctx=ctx.replace('[[n]]', str(n)).replace('[[d]]', str(d)).replace('[[p]]', str(new)), who=who, leave=leave, **four(ok, wr)))
T.write(V)

skip(P + '03', 'dublette', 'am-ahs1-quadratische-gleichung-parameter-c-loesungsanzahl')
skip(P + '04', 'im-srdp-pool', 'srdp-ag-lineares-gleichungssystem-grundmenge-n')
skip(P + '05', 'dublette', 'am-ahs1-normalvektor-gerade-durch-zwei-punkte')
skip(P + '06', 'dublette', 'am-ahs1-parallele-gerade-normalvektorform-durch-punkt')
skip(P + '07', 'grafikgebunden', 'Schnittpunkt mit einem nur grafisch gegebenen Funktionsgraphen')
skip(P + '08', 'im-srdp-pool', 'srdp-fa-kostenfunktion-variable-kosten-fixkosten')
skip(P + '09', 'im-srdp-pool', 'srdp-fa-parabeln-vorzeichen-zuordnen')
skip(P + '10', 'im-srdp-pool', 'srdp-fa-symmetrische-polynomfunktion-tiefpunkt')
skip(P + '11', 'dublette', 'am-ahs1-exponentialfunktion-aus-zwei-punkten-bestimmen')
skip(P + '12', 'dublette', 'am-ahs1-sinusfunktionen-amplitude-periode-zuordnen')
skip(P + '13', 'dublette', 'am-ahs1-aktienkurs-aenderungsmasse-deuten')

# ---------------------------------------------------------------- 14 Freier Fall
T = Alt(P + '14', 'momentangeschwindigkeit-aus-weg-zeit-funktion', 'Freier Fall', ['typ 1', 'ableitung', 'momentangeschwindigkeit', 'weg-zeit'], grade=11, diff=1)
T.mc('a1', 'AN 1.3', '[[o.ctx]] kann näherungsweise durch $s(t) = [[o.c]] \\cdot t^2$ beschrieben werden ($t$ in Sekunden, $s(t)$ in Metern).\n\nKreuzen Sie [[o.ask]] an.',
     'Die Momentangeschwindigkeit ist die erste Ableitung der Weg-Zeit-Funktion: $v(t) = s\'(t)$. Die mittlere Geschwindigkeit ist ein Differenzenquotient.', '[[o.a1A]]')
V = []
CT = ['Der Weg, den ein Stein im freien Fall zurücklegt,', 'Der Weg, den eine Kugel auf einer schiefen Ebene aus dem Stillstand zurücklegt,', 'Der Weg, den ein anfahrendes Auto in den ersten Sekunden zurücklegt,']
for ctx, c in [(CT[0], 5), (CT[0], 4.9), (CT[1], 0.8), (CT[1], 1.5), (CT[2], 1.2), (CT[2], 2)]:
    for t0, kind in grid([2, 3, 4, 1.5, 5], ['inst', 'inst', 'mean']):
        g = lambda x: f'${dm(round(x, 2))}\\,\\text{{m/s}}$'
        if kind == 'inst':
            ask = f'die Geschwindigkeit, die nach einer Zeit von $t = {dm(t0)}$ Sekunden erreicht ist,'
            ok, wr = 2 * c * t0, [c * t0 ** 2, c * t0, c * t0 ** 2 / 2, 2 * c * t0 ** 2]
        else:
            ask = f'die mittlere Geschwindigkeit im Zeitintervall $\\lbrack 0\\,\\text{{s}}; {dm(t0)}\\,\\text{{s}} \\rbrack$'
            ok, wr = c * t0, [2 * c * t0, c * t0 ** 2, c * t0 / 2, 2 * c]
        o = four(g(ok), [g(w) for w in wr if abs(w - ok) > 1e-9])
        if o:
            V.append(dict(ctx=ctx, c=dm(c), ask=ask, **o))
T.write(V)

skip(P + '15', 'grafikgebunden', 'Skizze des Ableitungsgraphen zu einem nur grafisch gegebenen Polynom')
skip(P + '16', 'grafikgebunden', 'Monotonieintervall aus einem nur grafisch gegebenen Funktionsgraphen ablesen')

# ---------------------------------------------------------------- 17 Funktionsgleichungen
T = Alt(P + '17', 'zwei-stammfunktionen-einer-polynomfunktion-erkennen', 'Funktionsgleichungen', ['typ 1', 'stammfunktion', 'ableitung', 'polynomfunktion'], grade=12, diff=1)
T.mc2('a1', 'AN 4.2', 'Gegeben ist die Funktion $f$ mit der Gleichung $f(x) = [[o.f]]$.\n\nKreuzen Sie die beiden Funktionen an, deren Ableitungsfunktion die Funktion $f$ ist.',
      'Leiten Sie die angegebenen Funktionen ab. Stammfunktionen derselben Funktion unterscheiden sich nur durch eine additive Konstante.', SOL2)
V = []
for a, b in grid([3, 6, 9, -3, 12], [2, -4, 5, 1, -1]):
    A = Fr(a, 3)
    lead = lambda q, e: ('' if q == 1 else ('-' if q == -1 else f'{fr(q)} \\cdot ')) + f'x^{e}' if e > 1 else (('' if q == 1 else ('-' if q == -1 else f'{fr(q)} \\cdot ')) + 'x')
    sg = lambda q: f' + {fr(q)}' if q > 0 else f' - {fr(-q)}'
    def cub(c3, c1, c0=0, c2=0):
        s = lead(c3, 3)
        if c2:
            s += (' + ' if c2 > 0 else ' - ') + lead(abs(c2), 2)
        if c1:
            s += (' + ' if c1 > 0 else ' - ') + lead(abs(c1), 1)
        if c0:
            s += sg(c0)
        return f'$F(x) = {s}$'
    tr = [cub(A, b), cub(A, b, R.choice([3, -5, 7, 10])), cub(A, b, R.choice([-2, 1, 4, 100]))]
    fa = [f'$F(x) = {fr(2 * a)} \\cdot x$', cub(a, b), cub(A, 0, b), cub(A, Fr(b, 2), 0, 0), cub(A, b * 2), cub(A, 0, 0, b) if b > 0 else cub(A, 0, 0, b), cub(3 * a, b)]
    tr = list(dict.fromkeys(tr)); fa = list(dict.fromkeys(x for x in fa if x not in tr))
    f = f'{fr(a)} \\cdot x^2' if a not in (1, -1) else ('x^2' if a == 1 else '-x^2')
    f += sg(b)
    V += [dict(f=f, **x) for x in pick(tr, fa, 1)]
T.write(V)

# ---------------------------------------------------------------- 18 Integral
T = Alt(P + '18', 'integrale-punktsymmetrischer-funktion-aus-flaeche', 'Integral', ['typ 1', 'integral', 'symmetrie', 'flächeninhalt'], grade=12, diff=2)
T.mc2('a1', 'AN 4.3', 'Eine Funktion $f$ ist [[o.sym]]. Im Intervall $\\lbrack 0; [[o.a]] \\rbrack$ verläuft ihr Graph [[o.pos]] der $x$-Achse; die Fläche zwischen dem Graphen und der $x$-Achse in diesem Intervall hat den Inhalt $[[o.A]]$.\n\nKreuzen Sie die beiden zutreffenden Gleichungen an.',
      'Bei Punktsymmetrie liegt die Fläche links von $0$ auf der anderen Seite der $x$-Achse, bei Achsensymmetrie auf derselben Seite. Integrale über Flächen unterhalb der $x$-Achse sind negativ.', SOL2)
V = []
I = lambda lo, hi: f'\\int_{{{lo}}}^{{{hi}}} f(x)\\,\\mathrm{{d}}x'
for a, A, odd, up in grid([3, 2, 4, 1, 5], [Fr(27, 4), 6, Fr(5, 2), 12, Fr(9, 2)], [True, False], [True, False]):
    s = A if up else -A
    left = -s if odd else s
    vals = {I(0, a): s, I(-a, 0): left, I(-a, a): s + left, I(a, 0): -s, I(0, -a): -left}
    tr, fa = [], []
    for k, v in vals.items():
        tr.append(f'${k} = {dm(float(v))}$')
        for w in {A, -A, 2 * A, -2 * A, 0} - {v}:
            fa.append(f'${k} = {dm(float(w))}$')
    V += [dict(sym='punktsymmetrisch bezüglich des Ursprungs, d. h. $f(-x) = -f(x)$' if odd else 'symmetrisch bezüglich der senkrechten Achse, d. h. $f(-x) = f(x)$',
               a=a, pos='oberhalb' if up else 'unterhalb', A=dm(float(A)), **x) for x in pick(tr, fa, 1)]
T.write(V)

skip(P + '19', 'grafikgebunden', 'Aussagen über Boxplots realer Temperaturdaten (Braunschweig 2002–2006)')

# ---------------------------------------------------------------- 20 Änderung statistischer Kennzahlen
T = Alt(P + '20', 'datenliste-aendern-unveraenderte-kennzahl', 'Änderung statistischer Kennzahlen', ['typ 1', 'statistik', 'kennzahlen', 'median', 'arithmetisches mittel'], grade=10, diff=2)
T.mc('a1', 'WS 1.3', 'Gegeben ist eine der Größe nach geordnete Liste mit $[[o.n]]$ Werten $a_1 \\leq a_2 \\leq \\ldots \\leq a_{[[o.n]]}$. [[o.chg]] Die restlichen Werte bleiben unverändert; dadurch kann eine nicht geordnete Liste entstehen.\n\nKreuzen Sie diejenige statistische Kennzahl an, die durch diese Änderung in keinem Fall verändert wird.',
     'Prüfen Sie für jede Kennzahl, ob sie von der Summe der Werte, vom mittleren Wert der geordneten Liste oder von den Extremwerten abhängt, und suchen Sie gegebenenfalls ein Gegenbeispiel.', '[[o.a1A]]')
V = []
KZ = ['das arithmetische Mittel', 'der Median', 'der Modus', 'die Spannweite', 'die Standardabweichung']
for n, k in grid([9, 7, 11, 15], [5, 2, 3, 10]):
    for kind in ['swap', 'max', 'min']:
        if kind == 'swap':
            chg = f'Der Wert $a_1$ wird um ${k}$ vergrößert, der Wert $a_{{{n}}}$ wird um ${k}$ verkleinert.'
            ok = KZ[0]
        elif kind == 'max':
            chg = f'Der größte Wert $a_{{{n}}}$ wird um ${k}$ vergrößert.'
            ok = KZ[1]
        else:
            chg = f'Der kleinste Wert $a_1$ wird um ${k}$ verkleinert.'
            ok = KZ[1]
        V.append(dict(n=n, chg=chg, **four(ok[0].upper() + ok[1:], [x[0].upper() + x[1:] for x in KZ if x != ok])))
T.write(V)

skip(P + '21', 'dublette', 'am-ahs1-grundraum-und-ereignisse-als-mengen-angeben')
skip(P + '22', 'grafikgebunden', 'Wahrscheinlichkeiten nur im abgebildeten Baumdiagramm angegeben')
skip(P + '23', 'im-srdp-pool', 'srdp-ws-wahrscheinlichkeitsverteilung-erwartungswert-aus-graph')
skip(P + '24', 'im-srdp-pool', 'srdp-ws-wuerfeln-wahrscheinlichkeit-zuordnen')
