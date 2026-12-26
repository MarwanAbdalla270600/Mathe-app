"""Mathago Gozinto-Graphen und Matrizenrechnung (BHS Teil B, Cluster HAK): B_367, B_196, B_164, B_368, B_162, B_219, B_462, B_163."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

G = Gen('Gozinto_Matrix', fmt='BHS_TEIL_B', grade=12, seed=12001)
R = G.R
TAGS = ['matrizen']
C_MOD = ['B-HAK 2.1']
C_RECH = ['B-HAK 2.2']
C_GOZ = ['B-HAK 2.3']


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def col(v):
    return [[x] for x in v]


def fm(x):
    return dm(round(x, 4)) if isinstance(x, float) else (f'{x:,}'.replace(',', '\\,') if abs(x) >= 10000 else str(x))


def pm(M):
    return '\\begin{pmatrix} ' + ' \\\\ '.join(' & '.join(fm(x) for x in row) for row in M) + ' \\end{pmatrix}'


def vec(v):
    return pm(col(v))


def rvec(v):
    return pm([v])


def num(x):
    s = f'{x:,.2f}'.rstrip('0').rstrip('.') if isinstance(x, float) else f'{x:,}'
    return s.replace(',', 'X').replace('.', '{,}').replace('X', '\\,')


def me(x, d=2):
    return f'$\\approx {r(x, d)}$ ME'


def jitter(v, k=None):
    w = list(v)
    i = R.randrange(len(w)) if k is None else k
    w[i] = w[i] + R.choice([-1, 1]) * max(1, round(abs(w[i]) * 0.1))
    return w


# ---------------------------------------------------------------- B_367 Elektronische Geräte
V = []
for z1, z2, z3, e2, e3, f3, g1, g2, x1, x2 in G.grid([20, 15, 25], [30, 25, 35], [10, 12, 8], [10, 8, 12], [15, 10, 20], [3, 2, 4], [2, 3, 1], [0, 1],
                                                     [200, 250, 150], [300, 280, 350], n=300):
    # Reihenfolge B1 B2 B3 Z E1 E2; A[i][j] = Menge von i für 1 Stück j
    A = [[0, 0, 0, z1, 0, 0], [0, 0, 0, z2, e2, 0], [0, 0, 0, z3, 0, e3], [0, 0, 0, 0, f3, g1], [0] * 6, [0] * 6]
    n = [0, R.choice([5000, 6000, 4000]), R.choice([3000, 2000, 4000]), R.choice([200, 100, 150]), x1, x2]
    # x = (E - A)^{-1} n, hier per Rücksubstitution
    x = n[:]
    x[3] = n[3] + f3 * x[4] + g1 * x[5]
    x[0] = n[0] + z1 * x[3]
    x[1] = n[1] + z2 * x[3] + e2 * x[4]
    x[2] = n[2] + z3 * x[3] + e3 * x[5]
    wrong1 = [x[i] - n[i] for i in range(6)]
    wrong2 = [round(x[i] / 2) for i in range(6)]
    wrong3 = n[:3] + [x[3] - f3 * x[4]] + n[4:]
    addmc(V, [f'$\\vec n = {vec(n)}$', f'$\\vec n = {vec(wrong1)}$', f'$\\vec n = {vec(wrong3)}$', f'$\\vec n = {vec(jitter(n, 3))}$'],
          MA=pm(A), xv=vec(x))
G.mc('elektronik-direkte-nachfrage-leontief', 'B_367', 'Elektronische Geräte', 2, 4, TAGS + ['gozinto', 'produktionsvektor', 'nachfragevektor'], V, 3,
     'Elektronische Geräte', C_GOZ + C_RECH,
     '''Für die Herstellung eines elektronischen Geräts benötigt man die Bausteine $B_1$, $B_2$ und $B_3$. Daraus werden eine Platine $Z$ als Zwischenprodukt und $2$ Geräte $E_1$ und $E_2$ als Endprodukte hergestellt. Zusätzlich gibt es eine direkte Nachfrage nach Bausteinen und Platinen.

Die Matrix $A$ beschreibt die Produktionsverflechtung (Reihenfolge $B_1, B_2, B_3, Z, E_1, E_2$; das Element in Zeile $i$ und Spalte $j$ gibt an, wie viele Stück von $i$ für $1$ Stück von $j$ benötigt werden). Der Produktionsvektor $\\vec x$ beschreibt die benötigten Gesamtmengen:
$$A = [[o.MA]], \\qquad \\vec x = [[o.xv]]$$

Kreuzen Sie den Vektor $\\vec n$ der direkt nachgefragten Mengen an.''',
     'Leontief-Modell: $\\vec x = A \\cdot \\vec x + \\vec n$, also $\\vec n = (E - A) \\cdot \\vec x$.',
     '$\\vec n = \\vec x - A \\cdot \\vec x$ liefert [[o.A]].')

V = []
for z1, z2, z3, c1, c2, c3 in G.grid([20, 15, 25, 18], [30, 25, 35, 28], [10, 12, 8, 15], [0.9, 0.8, 1.1], [0.7, 0.6, 0.75], [0.8, 0.85, 0.95], n=200):
    k = z1 * c1 + z2 * c2 + z3 * c3
    addmc(V, [f'€ ${r(k, 2)}$', f'€ ${r((z1 + z2 + z3) * (c1 + c2 + c3) / 3, 2)}$', f'€ ${r(z1 * c3 + z2 * c2 + z3 * c1, 2)}$', f'€ ${r(c1 + c2 + c3, 2)}$'],
          z1=z1, z2=z2, z3=z3, c1=dm(c1, 2), c2=dm(c2, 2), c3=dm(c3, 2))
G.mc('elektronik-bausteinkosten-platine', 'B_367', 'Elektronische Geräte', 1, 2, TAGS + ['skalarprodukt', 'kosten'], V, 3, 'Elektronische Geräte', C_RECH,
     '''Für die Herstellung einer Platine $Z$ werden $[[o.z1]]$ Bausteine $B_1$, $[[o.z2]]$ Bausteine $B_2$ und $[[o.z3]]$ Bausteine $B_3$ benötigt. $B_1$ kostet $[[o.c1]]$ €/Stück, $B_2$ $[[o.c2]]$ €/Stück und $B_3$ $[[o.c3]]$ €/Stück.

Kreuzen Sie die gesamten Kosten für die Bausteine an, die bei der Herstellung einer Platine anfallen.''',
     'Bedarfsvektor $\\vec r$ und Preisvektor skalar multiplizieren.',
     '$\\vec r \\cdot \\vec p = [[o.z1]] \\cdot [[o.c1]] + [[o.z2]] \\cdot [[o.c2]] + [[o.z3]] \\cdot [[o.c3]]$, das sind [[o.A]].')
merge('BHS_TEIL_B', ['elektronik-direkte-nachfrage-leontief', 'elektronik-bausteinkosten-platine'])

# ---------------------------------------------------------------- B_196 Konfiserie
BASE = [[5, 3, 4, 4], [4, 3, 5, 0], [2, 3, 3, 4], [1, 3, 0, 4]]
V = []
for b1, b2, b3, b4, sw in G.grid([12, 10, 15, 8], [11, 9, 14, 7], [9, 13, 6, 10], [5, 8, 12, 6], [0, 1, 2], n=200):
    M = [row[:] for row in BASE]
    if sw == 1:
        M = [[row[1], row[0], row[3], row[2]] for row in M]
    elif sw == 2:
        M = [row[::-1] for row in M]
    b = [b1, b2, b3, b4]
    p = [sum(M[i][j] * b[j] for j in range(4)) for i in range(4)]
    v = lambda w: f'$B_1$: ${w[0]}$, $B_2$: ${w[1]}$, $B_3$: ${w[2]}$, $B_4$: ${w[3]}$'
    addmc(V, [v(b), v([b2, b1, b4, b3]), v(jitter(b)), v(b[::-1])], MP=pm(M), pv=vec(p))
G.mc('konfiserie-bonbonnieren-gleichungssystem', 'B_196', 'Konfiserie', 2, 3, TAGS + ['gleichungssystem', 'inverse-matrix'], V, 4, 'Konfiserie', C_RECH + C_MOD,
     '''Eine Konditorei stellt $4$ verschiedene Bonbonnieren $B_1$ bis $B_4$ aus den Pralinensorten Marzipan, Nougat, Kokos und Krokant zusammen. Die Matrix $M$ gibt an, wie viele Stück jeder Pralinensorte (Zeilen: Marzipan, Nougat, Kokos, Krokant) in jeder Bonbonniere (Spalten: $B_1$ bis $B_4$) enthalten sind. Aus den im Vektor $\\vec p$ angegebenen Pralinenmengen wurden Bonbonnieren zusammengestellt, wobei alle Pralinen verbraucht wurden:
$$M = [[o.MP]], \\qquad \\vec p = [[o.pv]]$$

Kreuzen Sie an, wie viele Bonbonnieren jeder Sorte hergestellt wurden.''',
     'Gleichungssystem $M \\cdot \\vec b = \\vec p$ lösen, z. B. $\\vec b = M^{-1} \\cdot \\vec p$ mit Technologie.',
     '$\\vec b = M^{-1} \\cdot \\vec p$ liefert [[o.A]].')

V = []
for vk, g in G.grid([2.5, 2, 3, 1.8, 2.2, 3.5], [10, 15, 20, 12], n=24):
    q = dm(1 + g / 100, 2)
    vkt = dm(vk, 2)
    addmc(V, [f'$\\vec P = {q} \\cdot (M^T \\cdot \\vec K + {vkt} \\cdot \\vec e)$', f'$\\vec P = {q} \\cdot M \\cdot \\vec K + {vkt} \\cdot \\vec e$',
              f'$\\vec P = {q} \\cdot (M \\cdot \\vec K + {vkt} \\cdot \\vec e)$', f'$\\vec P = M^T \\cdot \\vec K + {q} \\cdot {vkt} \\cdot \\vec e$'], vk=vkt, g=g)
G.mc('konfiserie-verkaufspreise-matrixformel', 'B_196', 'Konfiserie', 2, 2, TAGS + ['matrizenmultiplikation', 'preise'], V, 4, 'Konfiserie', C_MOD,
     '''Die Herstellungskosten pro Praline (Marzipan, Nougat, Kokos, Krokant) sind im Spaltenvektor $\\vec K$ zusammengefasst. Die Matrix $M$ enthält – wie oben – in den Zeilen die Pralinensorten und in den Spalten die Bonbonnieren $B_1$ bis $B_4$. Für die Verpackung fallen Materialkosten von € $[[o.vk]]$ pro Bonbonniere an; pro Bonbonniere wird ein Gewinn von $[[o.g]]\\,\\%$ aufgeschlagen. $\\vec e$ ist der Vektor, dessen $4$ Einträge alle $1$ sind.

Kreuzen Sie die Formel an, mit der der Vektor $\\vec P$ der Verkaufspreise der $4$ Bonbonnieren berechnet werden kann.''',
     'Kosten einer Bonbonniere: Spalte von $M$ mal Kostenvektor – das ist eine Zeile von $M^T \\cdot \\vec K$. Der Gewinnaufschlag gilt auf die gesamten Kosten.',
     'Richtig ist [[o.A]].', calc=False)
merge('BHS_TEIL_B', ['konfiserie-bonbonnieren-gleichungssystem', 'konfiserie-verkaufspreise-matrixformel'])

# ---------------------------------------------------------------- B_164 Kosten und Gewinn
V = []
for a, c, b1, b2, n1, n2 in G.grid([2, 1, 3], [1, 2, 3], [2, 3], [4, 3, 5], [100, 80, 120, 60], [70, 50, 90, 40], n=200):
    A = [[a, 1, 0, 0], [0, c, 1, 0], [0, 0, 2, 2]]
    B = [[b1, 4], [1, 4], [0, 3], [1, b2]]
    C = mul(A, B)
    s = [row[0] * n1 + row[1] * n2 for row in C]
    v = lambda w: f'$n_1 = {w[0]}$, $n_2 = {w[1]}$'
    addmc(V, [v((n1, n2)), v((n2, n1)), v((n1 + 10, n2 - 10)), v((round(s[0] / sum(C[0])), round(s[0] / sum(C[0]))))], MA=pm(A), MB=pm(B), sv=vec(s))
G.mc('rohstoffe-lagerbestand-nachfrage', 'B_164', 'Kosten und Gewinn', 2, 4, TAGS + ['gozinto', 'matrizenmultiplikation', 'gleichungssystem'], V, 5, 'Kosten und Gewinn', C_GOZ + C_RECH,
     '''Ein Betrieb stellt aus den Rohstoffen $R_1$, $R_2$, $R_3$ die Zwischenprodukte $Z_1$ bis $Z_4$ und daraus die Endprodukte $P_1$, $P_2$ her. Die Matrix $A$ beschreibt den Mengenbedarf an Rohstoffen für die Zwischenprodukte, die Matrix $B$ den Mengenbedarf an Zwischenprodukten für die Endprodukte (in ME):
$$A = [[o.MA]], \\qquad B = [[o.MB]]$$
Der Materialbestand im Lager (in ME von $R_1$, $R_2$, $R_3$) ist durch den Vektor $\\vec s = [[o.sv]]$ gegeben und soll vollständig verbraucht werden.

Kreuzen Sie die Nachfrage $\\vec n = \\begin{pmatrix} n_1 \\\\ n_2 \\end{pmatrix}$ nach den Endprodukten an, die damit erfüllt werden kann.''',
     'Rohstoffbedarf für die Endprodukte: $C = A \\cdot B$. Dann $C \\cdot \\vec n = \\vec s$ lösen.',
     '$C = A \\cdot B$; $C \\cdot \\vec n = \\vec s$ liefert [[o.A]].')

V = []
for k2, k1, F, e2, e1 in G.grid([2.5, 2, 3, 1.5], [59, 50, 65, 45], [80, 100, 60], [6, 5, 4, 7], [187, 160, 200, 175], n=150):
    xm = (e1 - k1) / (2 * (k2 + e2))
    if xm <= 0:
        continue
    zs = [4 * xm, 4 * xm, 3 * xm, 3 * xm]
    g1 = [me(xm), me(e1 / (2 * e2)), me((e1 - k1) / (k2 + e2))]
    g2 = [f'$Z_1$: ${r(zs[0], 1)}$, $Z_2$: ${r(zs[1], 1)}$, $Z_3$: ${r(zs[2], 1)}$, $Z_4$: ${r(zs[3], 1)}$ ME',
          f'$Z_1$: ${r(4 * e1 / (2 * e2), 1)}$, $Z_2$: ${r(4 * e1 / (2 * e2), 1)}$, $Z_3$: ${r(3 * e1 / (2 * e2), 1)}$, $Z_4$: ${r(3 * e1 / (2 * e2), 1)}$ ME',
          f'$Z_1$: $4$, $Z_2$: $4$, $Z_3$: $3$, $Z_4$: $3$ ME']
    addgap(V, g1, g2, k2=dm(k2), k1=k1, F=F, e2=e2, e1=e1)
G.gap('endprodukt-gewinnmaximum-zwischenprodukte', 'B_164', 'Kosten und Gewinn', 2, 3, TAGS + ['gewinnfunktion', 'gozinto'], V, 5, 'Kosten und Gewinn', C_GOZ + ['B-HAK 4.2'],
      f'''Für $1$ ME eines Endprodukts $P_2$ werden $4$ ME von $Z_1$, $4$ ME von $Z_2$, $3$ ME von $Z_3$ und $3$ ME von $Z_4$ benötigt. Die Kostenfunktion $K$ und die Erlösfunktion $E$ für $P_2$ sind
$$K(x) = [[o.k2]] \\cdot x^2 + [[o.k1]] \\cdot x + [[o.F]] \\qquad E(x) = -[[o.e2]] \\cdot x^2 + [[o.e1]] \\cdot x$$
($x$ in ME, $K(x)$, $E(x)$ in GE).

{GAPTXT}

Der maximale Gewinn wird bei $x_{{max}} =$ **(1)** erzielt; dafür werden **(2)** benötigt.''',
      '$G(x) = E(x) - K(x)$, $G\'(x) = 0$. Bedarf an Zwischenprodukten $=$ Bedarf pro ME mal $x_{max}$.',
      '(1) [[o.g1a]]; (2) [[o.g2a]]')
merge('BHS_TEIL_B', ['rohstoffe-lagerbestand-nachfrage', 'endprodukt-gewinnmaximum-zwischenprodukte'])

# ---------------------------------------------------------------- B_368 Medikamentenherstellung
V = []
for a11, a12, a21, a31, a32, b1, b2 in G.grid([5, 4, 6], [7, 6, 8], [3, 2, 4], [10, 9, 12], [4, 5, 3], [8, 6, 9], [12, 10, 14], n=200):
    A = [[a11, a12], [a21, 0], [a31, a32]]
    Bv = [b1, b2]
    r_ = [A[i][0] * b1 + A[i][1] * b2 for i in range(3)]
    w1 = [A[i][0] * b2 + A[i][1] * b1 for i in range(3)]
    w2 = [A[i][0] + A[i][1] for i in range(3)]
    w3 = [(A[i][0] + A[i][1]) * (b1 + b2) for i in range(3)]
    v = lambda w: f'$R_1$: ${w[0]}$ ME, $R_2$: ${w[1]}$ ME, $R_3$: ${w[2]}$ ME'
    addmc(V, [v(r_), v(w1), v(w2), v(w3)], a11=a11, a12=a12, a21=a21, a31=a31, a32=a32, b1=b1, b2=b2)
G.mc('medikament-rohstoffbedarf-pro-einheit', 'B_368', 'Medikamentenherstellung', 1, 3, TAGS + ['gozinto', 'matrizenmultiplikation'], V, 6,
     'Medikamentenherstellung', C_GOZ,
     '''Ein Pharmaunternehmen stellt aus den Rohstoffen $R_1$, $R_2$, $R_3$ die Zwischenprodukte $Z_1$, $Z_2$ und daraus das Medikament $E$ her. Laut Gozinto-Graph gilt (alle Angaben in ME):

- für $1$ ME $Z_1$: $[[o.a11]]$ ME $R_1$, $[[o.a21]]$ ME $R_2$, $[[o.a31]]$ ME $R_3$
- für $1$ ME $Z_2$: $[[o.a12]]$ ME $R_1$, $[[o.a32]]$ ME $R_3$
- für $1$ ME $E$: $[[o.b1]]$ ME $Z_1$, $[[o.b2]]$ ME $Z_2$

Kreuzen Sie den Rohstoffbedarf für $1$ ME des Medikaments $E$ an.''',
     'Bedarf über beide Stufen: Rohstoffmatrix $A$ mal Bedarfsvektor $\\vec b$ der Zwischenprodukte.',
     '$A \\cdot \\vec b$ liefert [[o.A]].')

V = []
for a11, a12, a21, a31, a32, b1, b2, m in G.grid([5, 4, 6], [7, 6, 8], [3, 2, 4], [10, 9, 12], [4, 5, 3], [8, 6, 9], [12, 10, 14], [600, 500, 400], n=300):
    r_ = [a11 * b1 + a12 * b2, a21 * b1, a31 * b1 + a32 * b2]
    S = [round(r_[i] * m * R.choice([1.1, 1.2, 1.25]), -2) for i in range(3)]
    rest = [S[i] - r_[i] * m for i in range(3)]
    if min(rest) <= 0:
        continue
    v = lambda w: f'$R_1$: ${num(w[0])}$ ME, $R_2$: ${num(w[1])}$ ME, $R_3$: ${num(w[2])}$ ME'
    w1 = [S[i] - (a11 + a12, a21, a31 + a32)[i] * m for i in range(3)]
    w2 = [S[i] - r_[i] * m / 2 for i in range(3)]
    w3 = [r_[i] * m for i in range(3)]
    if min(w1) < 0:
        w1 = [abs(x) for x in w1]
    addmc(V, [v(rest), v(w1), v([int(x) for x in w2]), v(w3)], a11=a11, a12=a12, a21=a21, a31=a31, a32=a32, b1=b1, b2=b2, m=m,
          s1=num(int(S[0])), s2=num(int(S[1])), s3=num(int(S[2])))
G.mc('medikament-lager-restbestand', 'B_368', 'Medikamentenherstellung', 2, 3, TAGS + ['gozinto', 'matrizenmultiplikation'], V, 6,
     'Medikamentenherstellung', C_GOZ + C_RECH,
     '''In einem anderen Werk gilt für die Herstellung (alle Angaben in ME): $1$ ME $Z_1$ benötigt $[[o.a11]]$ ME $R_1$, $[[o.a21]]$ ME $R_2$ und $[[o.a31]]$ ME $R_3$; $1$ ME $Z_2$ benötigt $[[o.a12]]$ ME $R_1$ und $[[o.a32]]$ ME $R_3$; $1$ ME des Medikaments $E$ benötigt $[[o.b1]]$ ME $Z_1$ und $[[o.b2]]$ ME $Z_2$.

Im Lager befinden sich $[[o.s1]]$ ME von $R_1$, $[[o.s2]]$ ME von $R_2$ und $[[o.s3]]$ ME von $R_3$. Daraus werden $[[o.m]]$ ME des Medikaments hergestellt.

Kreuzen Sie an, wie viel von den Rohstoffen im Lager übrig bleibt.''',
     'Rohstoffbedarf: $(A \\cdot B) \\cdot [[o.m]]$; vom Lagerbestand abziehen.',
     'Lagerbestand $- (A \\cdot B) \\cdot [[o.m]]$ ergibt [[o.A]].')
merge('BHS_TEIL_B', ['medikament-rohstoffbedarf-pro-einheit', 'medikament-lager-restbestand'])

# ---------------------------------------------------------------- B_162 Rohstoffbedarf
V = []
for A0, B0, n1, n2 in G.grid([((10, 5, 0), (15, 0, 25)), ((8, 6, 0), (12, 0, 20)), ((10, 4, 2), (14, 0, 22))],
                             [((30, 35), (25, 20), (0, 10)), ((20, 30), (25, 15), (0, 12)), ((30, 25), (20, 20), (5, 10))], [200, 150, 250, 300], [350, 300, 400, 250], n=200):
    A = [list(x) for x in A0]
    B = [list(x) for x in B0]
    C = mul(A, B)
    need = [C[i][0] * n1 + C[i][1] * n2 for i in range(2)]
    zw = [B[i][0] * n1 + B[i][1] * n2 for i in range(3)]
    v = lambda w: f'$R_1$: ${num(w[0])}$ ME, $R_2$: ${num(w[1])}$ ME'
    w1 = [C[i][0] * n2 + C[i][1] * n1 for i in range(2)]
    w2 = [sum(A[i][k] * zw[k] for k in range(3)) // 2 for i in range(2)]
    w3 = [sum(A[i]) * (n1 + n2) for i in range(2)]
    addmc(V, [v(need), v(w1), v(w2), v(w3)], MA=pm(A), MB=pm(B), n1=n1, n2=n2)
G.mc('zweistufig-rohstoffbedarf-nachfrage', 'B_162', 'Rohstoffbedarf', 2, 3, TAGS + ['gozinto', 'matrizenmultiplikation'], V, 7, 'Rohstoffbedarf', C_GOZ,
     '''In einem zweistufigen Produktionsverfahren werden aus den Rohstoffen $R_1$, $R_2$ die Zwischenprodukte $Z_1$, $Z_2$, $Z_3$ und daraus die Endprodukte $E_1$, $E_2$ hergestellt. Die Matrix $A$ gibt an, wie viele ME der Rohstoffe für $1$ ME der Zwischenprodukte benötigt werden, die Matrix $B$, wie viele ME der Zwischenprodukte für $1$ ME der Endprodukte benötigt werden:
$$A = [[o.MA]], \\qquad B = [[o.MB]]$$
Von $E_1$ werden $[[o.n1]]$ ME und von $E_2$ $[[o.n2]]$ ME nachgefragt.

Kreuzen Sie den gesamten Rohstoffbedarf an.''',
     'Rohstoffbedarf für die Endprodukte: $C = A \\cdot B$. Gesamtbedarf $C \\cdot \\vec n$.',
     '$A \\cdot B \\cdot \\begin{pmatrix} [[o.n1]] \\\\ [[o.n2]] \\end{pmatrix}$ ergibt [[o.A]].')

V = []
for B0, n1, n2 in G.grid([((30, 35), (25, 20), (0, 10)), ((20, 30), (25, 15), (0, 12)), ((30, 25), (20, 20), (5, 10)), ((15, 25), (30, 10), (10, 5))],
                         [200, 150, 250, 300], [350, 300, 400, 250], n=64):
    B = [list(x) for x in B0]
    z = [B[i][0] * n1 + B[i][1] * n2 for i in range(3)]
    addmc(V, [f'einen $3 \\times 1$-Vektor: Es werden ${num(z[0])}$ ME $Z_1$, ${num(z[1])}$ ME $Z_2$ und ${num(z[2])}$ ME $Z_3$ benötigt.',
              f'einen $1 \\times 3$-Vektor: Es werden ${num(z[0])}$ ME $E_1$, ${num(z[1])}$ ME $E_2$ und ${num(z[2])}$ ME $E_3$ hergestellt.',
              f'einen $3 \\times 1$-Vektor: Es werden ${num(z[0])}$ ME Rohstoffe für $Z_1$, $Z_2$, $Z_3$ benötigt.',
              f'eine $3 \\times 2$-Matrix: Für $1$ ME jedes Endprodukts werden ${num(z[0])}$ ME $Z_1$ benötigt.'], MB=pm(B), n1=n1, n2=n2)
G.mc('zweistufig-zwischenproduktbedarf-deutung', 'B_162', 'Rohstoffbedarf', 1, 2, TAGS + ['matrizenmultiplikation', 'interpretation'], V, 7, 'Rohstoffbedarf', C_MOD,
     '''In einem anderen Betrieb beschreibt die Matrix $B$ den Bedarf an Zwischenprodukten $Z_1$, $Z_2$, $Z_3$ (Zeilen) für $1$ ME der Endprodukte $E_1$, $E_2$ (Spalten). Berechnet wird
$$B \\cdot \\begin{pmatrix} [[o.n1]] \\\\ [[o.n2]] \\end{pmatrix} \\quad \\text{mit} \\quad B = [[o.MB]]$$

Kreuzen Sie die zutreffende Aussage an. Das Ergebnis ist …''',
     'Zeilenzahl von $B$ mal Spaltenzahl des Vektors; die Zeilen entsprechen den Zwischenprodukten.',
     'Das Ergebnis ist [[o.A]]', calc=False)
merge('BHS_TEIL_B', ['zweistufig-rohstoffbedarf-nachfrage', 'zweistufig-zwischenproduktbedarf-deutung'])

# ---------------------------------------------------------------- B_219 Kekse (Element einer Verflechtungsmatrix deuten)
NAMES = ['Taler', 'Sterne', 'Ringe', 'P_1', 'P_2', 'P_3']
V = []
for t1, t2, s2, s3, g1, g3 in G.grid([9, 8, 10], [10, 12, 6], [10, 8, 9], [5, 6, 4], [6, 7, 5], [12, 10, 9], n=200):
    edges = {(0, 3): t1, (0, 4): t2, (1, 4): s2, (1, 5): s3, (2, 3): g1, (2, 5): g3}
    (i, j), v = R.choice(list(edges.items()))
    kind = ['Taler', 'Sterne', 'Ringe'][i]
    pk = ['P_1', 'P_2', 'P_3'][j - 3]
    wrong_pk = ['P_1', 'P_2', 'P_3'][(j - 3 + 1) % 3]
    other = ['Taler', 'Sterne', 'Ringe'][(i + 1) % 3]
    addmc(V, [f'In einer Packung ${pk}$ sind ${v}$ {kind}.', f'In einer Packung ${wrong_pk}$ sind ${v}$ {kind}.',
              f'In einer Packung ${pk}$ sind ${v}$ {other}.', f'Insgesamt werden ${v}$ Packungen ${pk}$ hergestellt.'],
          ij=f'{i + 1}{j + 1}', t1=t1, t2=t2, s2=s2, s3=s3, g1=g1, g3=g3)
G.mc('kekse-verflechtungsmatrix-element', 'B_219', 'Kekse', 1, 2, TAGS + ['gozinto', 'interpretation'], V, 7, 'Kekse', C_GOZ,
     '''Kekse werden in verschiedenen Packungen $P_1$, $P_2$ und $P_3$ zusammengestellt. Eine Packung $P_1$ enthält $[[o.t1]]$ Taler und $[[o.g1]]$ Ringe, eine Packung $P_2$ enthält $[[o.t2]]$ Taler und $[[o.s2]]$ Sterne, eine Packung $P_3$ enthält $[[o.s3]]$ Sterne und $[[o.g3]]$ Ringe.

Die Verflechtung wird durch eine quadratische $6 \\times 6$-Matrix $A = (a_{ij})$ beschrieben; Zeilen und Spalten sind in der Reihenfolge Taler, Sterne, Ringe, $P_1$, $P_2$, $P_3$ angeordnet, $a_{ij}$ gibt an, wie viele Stück von $i$ in $1$ Stück von $j$ enthalten sind.

Kreuzen Sie die richtige Interpretation des Elements $a_{[[o.ij]]}$ an.''',
     'Zeile $i$: was eingeht, Spalte $j$: wohinein es eingeht.',
     '$a_{[[o.ij]]}$: [[o.A]]', calc=False)

# ---------------------------------------------------------------- B_462 Zweistufige Produktionsprozesse b) (Unbekannte in Matrixgleichung)
V = []
for C0, n1, x in G.grid([((10, 10), (11, 7), (14, 18)), ((8, 12), (9, 5), (12, 15)), ((6, 10), (13, 8), (10, 16)), ((12, 9), (7, 11), (15, 13))],
                        [10, 12, 8, 15], [5, 4, 6, 7, 3, 8], n=96):
    C = [list(c) for c in C0]
    s = [C[i][0] * n1 + C[i][1] * x for i in range(3)]
    addmc(V, [f'$x = {x}$', f'$x = {round((s[0] - C[0][1] * n1) / C[0][0], 2)}$'.replace('.', '{,}'), f'$x = {x + 1}$', f'$x = {round(s[2] / C[2][1], 2)}$'.replace('.', '{,}')],
          MC=pm(C), n1=n1, sv=vec(s), s3=s[2])
G.mc('zweistufig-unbekannte-endproduktmenge', 'B_462', 'Zweistufige Produktionsprozesse', 1, 2, TAGS + ['matrizenmultiplikation', 'gleichungssystem'], V, 10,
     'Zweistufige Produktionsprozesse', C_RECH,
     '''Der Mengenbedarf an den Rohstoffen $R_1$, $R_2$, $R_3$ für die Herstellung der Endprodukte $E_1$, $E_2$ wird durch die Matrix $C = [[o.MC]]$ beschrieben. In einem Produktionsprozess sollen $[[o.n1]]$ ME von $E_1$ und $x$ ME von $E_2$ hergestellt werden, und es gilt
$$C \\cdot \\begin{pmatrix} [[o.n1]] \\\\ x \\end{pmatrix} = [[o.sv]]$$
Die Zahl $[[o.s3]]$ gibt dabei die benötigte Menge an $R_3$ in ME an.

Kreuzen Sie den Wert von $x$ an.''',
     'Eine Zeile der Matrixgleichung genügt, z. B. die erste: $c_{11} \\cdot [[o.n1]] + c_{12} \\cdot x = s_1$.',
     'Aus jeder Zeile folgt [[o.A]].', calc=False)

# ---------------------------------------------------------------- B_163 Zweistufige Produktion
V = []
for A0, B0 in G.grid([((2.1, 1.2, 4.3), (3.4, 2.5, 1.6)), ((1.8, 1.5, 4), (3, 2.2, 1.4)), ((2.4, 1, 3.6), (3.2, 2.8, 1.5)), ((2, 1.4, 4.1), (3.6, 2.4, 1.8))],
                     [((2.0, 1.3, 0), (3.1, 2.4, 0), (0, 4.5, 2.8)), ((1.5, 1.2, 0), (2.8, 2, 0), (0, 4, 3)), ((2.2, 1, 0), (3, 2.5, 0), (0, 5, 2.5)),
                      ((1.8, 1.6, 0), (2.5, 2.2, 0), (0, 3.5, 2.6)), ((2.5, 1.4, 0), (3.3, 2.1, 0), (0, 4.2, 3.2)), ((1.6, 1.1, 0), (2.9, 2.6, 0), (0, 4.8, 2.2))], n=24):
    A = [list(x) for x in A0]
    B = [list(x) for x in B0]
    C = mul(A, B)
    need = [sum(C[i]) for i in range(2)]
    v = lambda w: f'$R_1$: ${r(w[0], 2)}$ ME, $R_2$: ${r(w[1], 2)}$ ME'
    w1 = [sum(A[i]) * 3 for i in range(2)]
    w2 = [sum(A[i][k] * B[k][0] for k in range(3)) for i in range(2)]
    w3 = [sum(A[i]) + sum(sum(row) for row in B) / 2 for i in range(2)]
    addmc(V, [v(need), v(w1), v(w2), v(w3)], MA=pm(A), MB=pm(B))
G.mc('zweistufig-rohstoffbedarf-je-eine-einheit', 'B_163', 'Zweistufige Produktion', 2, 3, TAGS + ['gozinto', 'matrizenmultiplikation'], V, 13, 'Zweistufige Produktion', C_GOZ,
     '''In einem Unternehmen werden aus den Rohstoffen $R_1$, $R_2$ die Zwischenprodukte $Z_1$, $Z_2$, $Z_3$ und daraus die Endprodukte $E_1$, $E_2$, $E_3$ hergestellt (Angaben in ME). Die Matrix $A$ beschreibt den Bedarf an Rohstoffen für die Zwischenprodukte, die Matrix $B$ den Bedarf an Zwischenprodukten für die Endprodukte:
$$A = [[o.MA]], \\qquad B = [[o.MB]]$$

Kreuzen Sie den Bedarf an Rohstoffen an, wenn von jedem Endprodukt $1$ ME hergestellt wird.''',
     '$C = A \\cdot B$ ist der Rohstoffbedarf je Endprodukt; für je $1$ ME die Zeilensummen von $C$ bilden.',
     '$A \\cdot B \\cdot \\begin{pmatrix} 1 \\\\ 1 \\\\ 1 \\end{pmatrix}$ ergibt [[o.A]].')

V = []
for C0, p1, p2, n in G.grid([((8, 25, 12), (15, 18, 5)), ((6, 20, 10), (12, 16, 4)), ((9, 22, 14), (14, 20, 6)), ((7, 24, 11), (13, 17, 8))],
                            [20, 25, 18], [50, 40, 45], [(100, 160, 140), (80, 120, 100), (120, 150, 90)], n=108):
    C = [list(c) for c in C0]
    need = [sum(C[i][j] * n[j] for j in range(3)) for i in range(2)]
    k = p1 * need[0] + p2 * need[1]
    addmc(V, [f'€ ${num(k)}$', f'€ ${num(p2 * need[0] + p1 * need[1])}$', f'€ ${num((p1 + p2) * sum(n))}$', f'€ ${num(p1 * sum(C[0]) + p2 * sum(C[1]))}$'],
          MC=pm(C), nv=vec(list(n)), p1=p1, p2=p2)
G.mc('zweistufig-gesamtkosten-rohstoffe', 'B_163', 'Zweistufige Produktion', 2, 2, TAGS + ['matrizenmultiplikation', 'kosten'], V, 13, 'Zweistufige Produktion', C_RECH,
     '''Die Matrix $C$ beschreibt den Mengenbedarf an Rohstoffen $R_1$, $R_2$ für die Herstellung der Endprodukte $E_1$, $E_2$, $E_3$, der Spaltenvektor $\\vec n$ die Nachfrage nach den Endprodukten. Der Zeilenvektor $\\vec p = ([[o.p1]] \\;\\; [[o.p2]])$ beschreibt die Preise der Rohstoffe in €/ME.
$$C = [[o.MC]], \\qquad \\vec n = [[o.nv]]$$

Kreuzen Sie die Gesamtkosten für die Rohstoffe an.''',
     'Gesamtkosten $= \\vec p \\cdot C \\cdot \\vec n$.',
     '$\\vec p \\cdot C \\cdot \\vec n =$ [[o.A]]', calc=True)

V = []
for C0, n1, n2 in G.grid([((8, 25, 12), (15, 18, 5)), ((6, 20, 10), (12, 16, 4)), ((9, 22, 14), (14, 20, 6)), ((7, 24, 11), (13, 17, 8))], [10, 8, 12, 6, 5, 14], [6, 9, 4, 11, 7], n=120):
    C = [list(c) for c in C0]
    s = [C[i][0] * n1 + C[i][1] * n2 + C[i][2] * 2 * n1 for i in range(2)]
    v = lambda a, b, c: f'$n_1 = {a}$, $n_2 = {b}$, $n_3 = {c}$'
    addmc(V, [v(n1, n2, 2 * n1), v(n2, n1, 2 * n2), v(n1 + 1, n2 - 1, 2 * n1 + 2), v(n1 - 1, n2 + 2, 2 * n1 - 2)], MC=pm(C), sv=vec(s))
G.mc('zweistufig-lager-restlos-verbrauchen', 'B_163', 'Zweistufige Produktion', 2, 3, TAGS + ['gleichungssystem', 'matrizenmultiplikation'], V, 13, 'Zweistufige Produktion', C_RECH + C_MOD,
     '''Im Lager eines anderen Betriebs sind Rohstoffmengen vorhanden, die bei der Produktion restlos verbraucht werden sollen. Die Nachfrage nach dem Endprodukt $E_3$ ist doppelt so hoch wie jene nach $E_1$. Es gilt
$$[[o.sv]] = [[o.MC]] \\cdot \\begin{pmatrix} n_1 \\\\ n_2 \\\\ 2 \\cdot n_1 \\end{pmatrix}$$

Kreuzen Sie die Mengen der Endprodukte an, die mit den vorhandenen Rohstoffen hergestellt werden können.''',
     'Die Matrixgleichung liefert $2$ lineare Gleichungen in $n_1$ und $n_2$.',
     'Das Gleichungssystem hat die Lösung [[o.A]].')
merge('BHS_TEIL_B', ['zweistufig-rohstoffbedarf-je-eine-einheit', 'zweistufig-gesamtkosten-rohstoffe', 'zweistufig-lager-restlos-verbrauchen'])
