"""Altmatura BHS – Teil B 2017-PT2, Teile ohne SRDP-Gegenstück: Deiche BAfEP (a, b2), Ebbe und Flut HTL (b). Servomotor: a im SRDP-Pool, b grafikgebunden."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid

seed(32138)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Deiche (BAfEP)
T = Alt('bhs-2017-PT2-B-BAFEP-deiche an der nordseeküste', 'deiche-trapez-querschnitt-boeschungswinkel-mengen', 'Deiche an der Nordseeküste: Trapezquerschnitt, Böschungswinkel und Schnittmenge',
        ['teil b', 'trapez', 'flaeche', 'trigonometrie', 'mengen'], grade=11, diff=2, mins=15)
T.context = 'Um das Land vor Sturmfluten zu schützen, baut man Deiche. Der Querschnitt eines Deichs ist ein Trapez: unten die Breite des Deichs, oben die Deichkrone, dazwischen die Außen- und die Innenböschung.'
T.mc('a1', ['B-BAFEP 2.2', 'A2 2.10'], 'Der Deich hat eine Höhe von [[o.h]] m, die Deichkrone ist [[o.k]] m breit, und der Inhalt der Querschnittsfläche beträgt [[o.A]] m². Wie breit ist der Deich?',
     '$A = \\frac{(b + k) \\cdot h}{2}$ nach $b$ umformen.', '[[o.a1A]]')
T.mc('a2', ['B-BAFEP 2.2', 'A2 2.12'], 'Die Außenböschung dieses Deichs ist [[o.L]] m lang. Wie groß ist ihr Neigungswinkel $\\alpha$ gegenüber dem Boden?', 'Rechtwinkliges Dreieck mit Gegenkathete $h$ und Hypotenuse $L$.', '[[o.a2A]]')
T.mc('b', ['B-BAFEP 1.1', 'A1 1.1'], 'Die Deiche einer Region sind in Abschnitte unterteilt. $W$ ist die Menge der Deichabschnitte, die von Schafen [[o.wv]], $M$ die Menge der Abschnitte, die [[o.mv]]. Was bedeutet $[[o.op]]$?',
     '[[o.hint]]', '[[o.bA]]')
V = []
ops = [('W \\cap M', 'Schnittmenge: in beiden Mengen'), ('W \\cup M', 'Vereinigungsmenge: in mindestens einer der Mengen'), ('W \\setminus M', 'Differenzmenge: in $W$, aber nicht in $M$'), ('M \\setminus W', 'Differenzmenge: in $M$, aber nicht in $W$')]
for (h, k), A, L, (op, hint) in grid([(6, 5), (5, 4), (7, 6), (8, 5), (6, 3)], [150, 180, 192, 210, 240], [30, 32, 36.5, 40], ops):
    b = 2 * A / h - k
    if b <= k + 10 or L <= h * 2 or L >= b - k:
        continue
    o = dict(h=h, k=k, A=A, L=de(L), wv='beweidet werden', mv='gemäht werden', op=op, hint=hint)
    mm = lambda x: f'{de(round(x, 2))} m'
    o.update(four('a1', mm(b), [mm(A / h - k), mm(2 * A / h + k), mm(A / h), mm(2 * A / h)]))
    al = math.degrees(math.asin(h / L))
    dg = lambda x: f'$\\alpha \\approx {dm(round(x, 2))}°$'
    o.update(four('a2', dg(al), [dg(math.degrees(math.atan(h / L))), dg(90 - al), dg(math.degrees(math.acos(h / L))), dg(math.degrees(math.asin(h / L / 2)))]))
    txt = {'W \\cap M': 'alle Deichabschnitte, die sowohl beweidet als auch gemäht werden',
           'W \\cup M': 'alle Deichabschnitte, die beweidet oder gemäht werden (mindestens eines davon)',
           'W \\setminus M': 'alle Deichabschnitte, die beweidet, aber nicht gemäht werden',
           'M \\setminus W': 'alle Deichabschnitte, die gemäht, aber nicht beweidet werden'}
    extra = ['alle Deichabschnitte, die weder beweidet noch gemäht werden', 'alle Deichabschnitte, die genau eine der beiden Pflegearten erhalten']
    o.update(four('b', txt[op], [v for kk, v in txt.items() if kk != op] + extra))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Ebbe und Flut (HTL)
T = Alt('bhs-2017-PT2-B-HTL-ebbe und flut', 'ebbe-flut-hafenbecken-cosinus-interpretation-ableitung', 'Ebbe und Flut: Wassertiefe im Hafenbecken als Cosinusfunktion',
        ['teil b', 'winkelfunktion', 'cosinus', 'interpretation', 'ableitung', 'extremstellen'], grade=12, diff=2, mins=15)
T.context = 'Die Wassertiefe in einem Hafenbecken wird näherungsweise durch $H(t) = [[o.m]] + [[o.a]] \\cdot \\cos([[o.w]] \\cdot t)$ beschrieben ($t$ … Zeit nach Mitternacht in h, $H(t)$ … Wassertiefe in m).'
T.mc('b1', ['B-HTL 3.3', 'A3 3.4'], 'Was bedeutet die Zahl $[[o.m]]$ im gegebenen Sachzusammenhang?', 'Um welchen Wert schwankt die Wassertiefe?', '[[o.b1A]]')
T.mc('b2', ['B-HTL 3.3', 'A3 3.2'], 'Wie groß ist die Wassertiefe um [[o.uhr]] Uhr?', 'Uhrzeit in Stunden nach Mitternacht umrechnen; Taschenrechner im Bogenmaß.', '[[o.b2A]]')
T.mc('b3', ['B-HTL 4.4', 'A4 4.3'], 'Welche Zeitpunkte werden durch die Lösungen der Gleichung $H\'(t) = 0$ berechnet?', '$H\'$ beschreibt die momentane Änderungsrate der Wassertiefe.', '[[o.b3A]]')
V = []
for m, a, w, (hh, mi) in grid([6, 5, 7, 4.5, 8], [1.8, 1.5, 2.2, 1.2], [0.507, 0.5, 0.52], [(8, 20), (7, 40), (9, 15), (10, 45), (6, 30), (14, 10)]):
    if a >= m:
        continue
    t = hh + mi / 60
    o = dict(m=dm(m), a=dm(a), w=dm(w), uhr=f'{hh}:{mi:02d}')
    o.update(four('b1', f'mittlere Wassertiefe ({de(m)} m), um die die Tiefe schwankt',
                  [f'maximale Wassertiefe ({de(m)} m)', f'minimale Wassertiefe ({de(m)} m)', f'Wassertiefe um Mitternacht ({de(m)} m)', f'Unterschied zwischen Hoch- und Niedrigwasser ({de(m)} m)']))
    H = m + a * math.cos(w * t)
    hm = lambda x: f'rund {de(round(x, 2))} m'
    cands = [m + a * math.cos(w * (hh + mi / 100)), m + a * math.cos(math.radians(w * t)), m + a * math.sin(w * t), m - a * math.cos(w * t), m + a * math.cos(w * hh), m + a * math.cos(w * (hh + 0.5))]
    fb = four('b2', hm(H), [hm(c) for c in cands if abs(c - H) > 0.05])
    if not fb:
        continue
    o.update(fb)
    o.update(four('b3', 'die Zeitpunkte, zu denen die Wassertiefe maximal oder minimal ist (Hoch- und Niedrigwasser)',
                  ['die Zeitpunkte, zu denen die Wassertiefe null ist', 'die Zeitpunkte, zu denen sich die Wassertiefe am schnellsten ändert',
                   f'die Zeitpunkte, zu denen die Wassertiefe {de(m)} m beträgt', 'die Zeitpunkte, zu denen das Wasser am schnellsten steigt']))
    V.append(o)
T.write(V)

skip('bhs-2017-PT2-B-HTL-servomotor', 'im-srdp-pool', 'a im SRDP-Pool (srdp-bhs-a-servomotor-gedaempfte-schwingung); b nur am v-t-Diagramm lösbar (grafikgebunden)')
