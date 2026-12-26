"""Altmatura BHS – Teil B 2019-PT1, Teile ohne SRDP-Gegenstück: Speiseeis HAK (a, c, d), Alkoholfreie Cocktails HUM (a2, b2, c1)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid

seed(32146)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


def vec(v):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(str(x) for x in v) + ' \\end{pmatrix}'


# ---------------------------------------------------------------- Speiseeis (HAK)
T = Alt('bhs-2019-PT1-B-HAK-speiseeis', 'speiseeis-verflechtungsmatrix-rohstoffbedarf-vierfeldertafel', 'Speiseeis: Verflechtungsmatrix, Rohstoffbedarf, Kosten je Nachspeise und abhängige Ereignisse',
        ['teil b', 'matrizen', 'verflechtung', 'vierfeldertafel', 'unabhaengigkeit'], grade=12, diff=2, mins=20)
T.context = ('Ein Restaurant stellt aus 6 Rohstoffen (Milch, Obers, Eier, Zucker, Schokolade, Vanille) Schokoladeeis $Z_1$ und Vanilleeis $Z_2$ her. Gramm je Portion: '
             'Schokoladeeis $[[o.z1]]$, Vanilleeis $[[o.z2]]$ (jeweils in der Reihenfolge der Rohstoffe). Portionen je Nachspeise (Schokoladeeis | Vanilleeis): '
             'Früchtebecher $E_1$: $([[o.e11]] \\mid [[o.e21]])$, Bananensplit $E_2$: $([[o.e12]] \\mid [[o.e22]])$. Die Verflechtungsmatrix $V$ gibt den Rohstoffbedarf je Nachspeise an.')
T.mc('a1', ['B-HAK 2.3', 'A1 1.3'], 'Welche Spalte der Verflechtungsmatrix $V$ gehört zum Früchtebecher $E_1$?', '$V = A \\cdot B$ (Rohstoffe–Zwischenprodukte mal Zwischenprodukte–Nachspeisen)', '[[o.a1A]]')
T.mc('a2', ['B-HAK 2.3', 'A1 1.3'], 'Das Restaurant braucht täglich [[o.n1]] Früchtebecher und [[o.n2]] Bananensplits. Welcher Vektor gibt den täglichen Rohstoffbedarf (in g) an?', '$V \\cdot \\begin{pmatrix} [[o.n1]] \\\\ [[o.n2]] \\end{pmatrix}$', '[[o.a2A]]')
T.mc('c', ['B-HAK 2.3', 'A1 1.3'], 'Der Vektor $\\vec{p}$ enthält die Preise der 6 Rohstoffe pro Gramm. Was wird durch $\\vec{p}^{\\,T} \\cdot V$ berechnet, und welches Format hat das Ergebnis?', 'Zeilen- mal Spaltenanzahl beachten: $(1 \\times 6) \\cdot (6 \\times 2)$', '[[o.cA]]')
T.mc('d', ['B-HAK 5.4', 'A5 5.1'], 'Die Milch ist zu einem Zeitpunkt mit [[o.pa]] % verdorben (Ereignis $A$), die Eier mit [[o.pb]] % ($B$), beide mit [[o.pab]] %. Welche Aussage ist richtig?', 'Unabhängig genau dann, wenn $P(A \\cap B) = P(A) \\cdot P(B)$.', '[[o.dA]]')
V = []
Zs = [((10, 40, 20, 5, 20, 0), (25, 30, 15, 10, 0, 10)), ((15, 35, 25, 10, 25, 0), (20, 40, 10, 15, 0, 5)), ((20, 30, 15, 8, 30, 0), (30, 25, 20, 12, 0, 8))]
Es = [((2, 1), (0, 3)), ((2, 1), (1, 2)), ((3, 0), (1, 2))]
for (z1, z2), ((e11, e21), (e12, e22)), (n1, n2), (pa, pb, pab) in grid(Zs, Es, [(50, 30), (40, 20), (60, 25)], [(1, 2, 0.5), (2, 3, 0.2), (1.5, 2.5, 1), (3, 4, 0.12)]):
    c1 = [a * e11 + b * e21 for a, b in zip(z1, z2)]
    c2 = [a * e12 + b * e22 for a, b in zip(z1, z2)]
    tup = lambda v: '(' + ' \\mid '.join(map(str, v)) + ')'
    o = dict(z1=tup(z1), z2=tup(z2),
             e11=e11, e21=e21, e12=e12, e22=e22, n1=n1, n2=n2, pa=de(pa), pb=de(pb), pab=de(pab))
    cw = [a * e11 + b * e12 for a, b in zip(z1, z2)]
    vv = lambda v: f'${vec(v)}$'
    o.update(four('a1', vv(c1), [vv(c2), vv(cw), vv([a + b for a, b in zip(z1, z2)]), vv([a * e11 for a in z1]), vv([a * e21 + b * e11 for a, b in zip(z1, z2)])]))
    need = [n1 * a + n2 * b for a, b in zip(c1, c2)]
    o.update(four('a2', vv(need), [vv([n1 * a + n2 * b for a, b in zip(c2, c1)]), vv([n1 * a + n2 * b for a, b in zip(z1, z2)]), vv([(n1 + n2) * a for a in c1]), vv([n1 * a for a in c1])]))
    o.update(four('c', 'die Rohstoffkosten für je eine Nachspeise $E_1$ bzw. $E_2$; Format $1 \\times 2$',
                  ['die Rohstoffkosten für je eine Nachspeise $E_1$ bzw. $E_2$; Format $2 \\times 1$', 'die Rohstoffkosten je Portion $Z_1$ bzw. $Z_2$; Format $1 \\times 2$',
                   'die benötigten Rohstoffmengen je Nachspeise; Format $6 \\times 2$', 'die gesamten täglichen Rohstoffkosten; Format $1 \\times 1$']))
    prod = pa * pb / 100
    dep = abs(prod - pab) > 1e-9
    ok = (f'$P(A) \\cdot P(B) = {dm(round(prod, 4))}\\,\\% \\neq {dm(pab)}\\,\\% = P(A \\cap B)$, also sind $A$ und $B$ abhängig.' if dep else
          f'$P(A) \\cdot P(B) = {dm(round(prod, 4))}\\,\\% = P(A \\cap B)$, also sind $A$ und $B$ unabhängig.')
    wr = [f'$P(A) + P(B) = {dm(pa + pb)}\\,\\% \\neq {dm(pab)}\\,\\%$, also sind $A$ und $B$ abhängig.',
          (f'$P(A) \\cdot P(B) \\neq P(A \\cap B)$, also sind $A$ und $B$ unabhängig.' if dep else f'$P(A \\cap B) \\neq 0$, also sind $A$ und $B$ abhängig.'),
          f'$P(A \\cap B) < P(A)$, also sind $A$ und $B$ unabhängig.', f'$A$ und $B$ sind unvereinbar, weil $P(A \\cap B)$ klein ist.']
    o.update(four('d', ok, wr))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Alkoholfreie Cocktails (HUM)
T = Alt('bhs-2019-PT1-B-HUM-alkoholfreie cocktails', 'alkoholfreie-cocktails-ungleichung-interpretation-zielfunktion', 'Alkoholfreie Cocktails: Mindestverhältnis als Ungleichung, Bedeutung einer Einschränkung und Zielfunktion',
        ['teil b', 'lineare-optimierung', 'ungleichung', 'zielfunktion', 'interpretation'], grade=12, diff=2, mins=15)
T.context = 'Eine Bar stellt alkoholfreie Cocktails her; die Mengen werden mit linearer Optimierung geplant.'
T.mc('a2', ['B-HUM 2.1', 'A2 2.6'], 'Es werden $x$ Cocktails [[o.c1]] und $y$ Cocktails [[o.c2]] hergestellt. Man braucht mindestens [[o.fw]] so viele [[o.c1]] wie [[o.c2]]. Welche Ungleichung beschreibt diese Bedingung?', 'Die Anzahl [[o.c1]] ist mindestens das [[o.f]]-Fache der Anzahl [[o.c2]].', '[[o.a2A]]')
T.mc('b2', ['B-HUM 2.1', 'A2 2.6'], 'Für $x$ Cocktails Targa 911 und $y$ Cocktails Tropic Star gilt unter anderem $x \\geq [[o.m]]$. Was bedeutet diese Ungleichung?', '$x$ … Anzahl Targa 911', '[[o.b2A]]')
T.mc('c1', ['B-HUM 2.2', 'A2 2.5'], 'Für $x$ Cocktails Augustsüße und $y$ Cocktails Goldener Oktober gilt: Ein Goldener Oktober kostet in der Produktion um [[o.p]] % mehr als eine Augustsüße. Welche Zielfunktion beschreibt die gesamten Produktionskosten (bis auf einen positiven Faktor)?',
     'Kosten Augustsüße $= 1$ setzen.', '[[o.c1A]]')
V = []
names = [('Yellow Fun', 'Exotic Punch'), ('Virgin Colada', 'Fruit Punch'), ('Safari', 'Sunrise')]
for (c1, c2), (f, fw), m, p in grid(names, [(2, 'doppelt'), (3, 'dreimal'), (4, 'viermal'), (1.5, 'eineinhalbmal')], [20, 15, 10, 25, 30], [50, 20, 25, 40, 30]):
    o = dict(c1=c1, c2=c2, f=de(f), fw=fw, m=m, p=p)
    ie = lambda s: f'${s}$'
    o.update(four('a2', ie(f'x \\geq {dm(f)} \\cdot y'), [ie(f'y \\geq {dm(f)} \\cdot x'), ie(f'x \\leq {dm(f)} \\cdot y'), ie(f'x + y \\geq {dm(f)}'), ie(f'{dm(f)} \\cdot x \\geq y')]))
    o.update(four('b2', f'Es werden mindestens {m} Cocktails Targa 911 zubereitet.',
                  [f'Es werden höchstens {m} Cocktails Targa 911 zubereitet.', f'Es werden mindestens {m} Cocktails Tropic Star zubereitet.',
                   f'Es werden insgesamt mindestens {m} Cocktails zubereitet.', f'Es werden mindestens {m} Cocktails Targa 911 mehr als Tropic Star zubereitet.']))
    k = 1 + p / 100
    z = lambda a, b: f'$Z(x, y) = {a} + {b}$'
    o.update(four('c1', z('x', f'{dm(k)} \\cdot y'), [z(f'{dm(k)} \\cdot x', 'y'), z('x', f'{dm(p / 100)} \\cdot y'), z('x', f'{p} \\cdot y'), z(f'{dm(p / 100)} \\cdot x', 'y')]))
    V.append(o)
T.write(V)
