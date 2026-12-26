"""Mathago Typ 2 (AHS): 2_110 Hurrikans (a), 2_102 CO2 und Klimaschutz (a)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcommon import *

# ---------------------------------------------------------------- 2_110 Hurrikans – weder linear noch exponentiell
G = Gen('Aenderungsmasse', fmt='AHS_TYP_2', area='fa', grade=10, seed=10001)
R = G.R
FIG = tablefig(['Kategorie', '1', '2', '3', '4', '5'], [['Schadenspotenzial'] + [f'$[[o.v{i}]]$' for i in range(1, 6)]])
V = []
for _ in range(400):
    v = [R.choice([1, 2, 3, 5])]
    for _ in range(4):
        v.append(v[-1] * R.choice([2, 3, 4, 5, 10]))
    if v[-1] > 6000:
        continue
    d = [b - a for a, b in zip(v, v[1:])]
    q = [b / a for a, b in zip(v, v[1:])]
    dp = [(i, j) for i in range(4) for j in range(i + 1, 4) if d[i] != d[j]]
    qp = [(i, j) for i in range(4) for j in range(i + 1, 4) if q[i] != q[j]]
    if not dp or not qp:
        continue
    i, j = R.choice(dp)
    k, l = R.choice(qp)
    true = [f'Es gilt ${v[i + 1]} - {v[i]} = {d[i]}$, aber ${v[j + 1]} - {v[j]} = {d[j]}$. Daher ist der Zusammenhang nicht linear.',
            f'Es gilt ${v[k + 1]} : {v[k]} = {r(q[k])}$, aber ${v[l + 1]} : {v[l]} = {r(q[l])}$. Daher ist der Zusammenhang nicht exponentiell.',
            'Bei einem exponentiellen Zusammenhang müsste das Schadenspotenzial von Kategorie zu Kategorie stets mit demselben Faktor multipliziert werden; das ist hier nicht der Fall.',
            'Bei einem linearen Zusammenhang müsste das Schadenspotenzial von Kategorie zu Kategorie stets um denselben Wert zunehmen; das ist hier nicht der Fall.']
    false = ['Da das Schadenspotenzial mit jeder Kategorie zunimmt, ist der Zusammenhang exponentiell.',
             'Da die Differenzen aufeinanderfolgender Werte nicht konstant sind, ist der Zusammenhang exponentiell.',
             'Da die Quotienten aufeinanderfolgender Werte nicht konstant sind, ist der Zusammenhang linear.',
             'Bei einem linearen Zusammenhang müssten die Quotienten aufeinanderfolgender Werte konstant sein.',
             'Bei einem exponentiellen Zusammenhang müssten die Differenzen aufeinanderfolgender Werte konstant sein.',
             f'Da das Schadenspotenzial von Kategorie 1 bis Kategorie 5 auf das ${r(v[4] / v[0])}$-Fache steigt, ist der Zusammenhang linear.']
    t = R.sample(true[2:], 1)
    add2(V, R, [R.choice(true[:2])] + t, false, v1=v[0], v2=v[1], v3=v[2], v4=v[3], v5=v[4])
G.mc2('hurrikans-schadenspotenzial', '2_110', 'Hurrikans – tropische Wirbelstürme', 2, 5, ['typ 2', 'lineare-funktion', 'exponentialfunktion', 'tabelle'], V, 29,
      'Hurrikans – tropische Wirbelstürme', 'FA 2.5',
      '''Eine Skala teilt tropische Wirbelstürme anhand ihrer Windgeschwindigkeit in fünf Kategorien ein – von Kategorie 1 (schwach) bis Kategorie 5 (verwüstend). Jeder Kategorie ist ein Schadenspotenzial zugeordnet, das den verursachten Schaden beschreibt (fiktive Werte, siehe Tabelle).

Kreuzen Sie die beiden Aussagen an, die zutreffend begründen, dass der Zusammenhang zwischen der Kategorie und dem Schadenspotenzial nicht linear bzw. nicht exponentiell ist.''',
      'Linear: konstante Differenzen aufeinanderfolgender Werte. Exponentiell: konstante Quotienten aufeinanderfolgender Werte.',
      'Richtig sind: [[o.R1]] [[o.R2]]', nR=2, nF=3, figs=FIG, calc=True)
