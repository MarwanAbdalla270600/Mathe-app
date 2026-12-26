"""Altmatura BHS – Teil B 2026-PT1, Teile ohne SRDP-Gegenstück: Elektroschrott HTL (a3, b1 mit beschriebenem Ableitungsgraphen)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt
from hlib import R, seed, grid

seed(33493)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


T = Alt('bhs-2026-PT1-B-HTL-elektroschrott', 'elektroschrott-korrelationskoeffizient-wendestelle-aus-ableitungsgraph', 'Elektroschrott: Passender Korrelationskoeffizient und Wendestellen aus dem Verlauf der Ableitung',
        ['teil b', 'korrelation', 'wendestelle', 'ableitung', 'monotonie'], grade=12, diff=2, mins=5)
T.context = 'Es werden Daten zu verkauften Elektrogeräten und gesammeltem Elektroschrott ausgewertet.'
T.mc('a3', ['B-HTL 5.4'], 'Die jährlich gesammelte Masse an Elektroschrott [[o.desc]] mit der Masse der jährlich verkauften Elektrogeräte. Welcher Korrelationskoeffizient passt dazu?', 'Vorzeichen ↔ Richtung, Betrag nahe 1 ↔ nahezu linear', '[[o.a3A]]')
T.mc('b1', ['B-HTL 4.4'], 'Für die bis zur Zeit $t$ gesammelte Masse $m(t)$ gilt: Der Graph von $m\'$ ist im Intervall $]0; [[o.T]][$ [[o.mono]]. Warum hat $m$ in diesem Intervall keine Wendestelle?', 'Wendestelle von $m$ ↔ Extremstelle von $m\'$', '[[o.b1A]]')
descs = [('steigt nahezu linear', '$r = 0{,}98$', ['$r = -0{,}98$', '$r = 0{,}12$', '$r = -0{,}35$', '$r = 1{,}4$']),
         ('sinkt nahezu linear', '$r = -0{,}97$', ['$r = 0{,}97$', '$r = -0{,}15$', '$r = 0{,}4$', '$r = -1{,}3$']),
         ('hängt kaum linear zusammen', '$r = 0{,}05$', ['$r = 0{,}96$', '$r = -0{,}95$', '$r = 1$', '$r = -1{,}2$']),
         ('steigt tendenziell, aber mit großer Streuung', '$r = 0{,}55$', ['$r = -0{,}55$', '$r = 0{,}99$', '$r = -0{,}05$', '$r = 1{,}55$'])]
monos = [('streng monoton steigend', 'Weil $m\'$ dort streng monoton steigend ist, hat $m\'$ keine Extremstelle; also hat $m$ keine Wendestelle.'),
         ('streng monoton fallend', 'Weil $m\'$ dort streng monoton fallend ist, hat $m\'$ keine Extremstelle; also hat $m$ keine Wendestelle.')]
V = []
for (desc, ok, wr), (mono, mok), T_ in grid(descs, monos, [9, 8, 10, 12]):
    o = dict(desc=desc, mono=mono, T=T_)
    o.update(four('a3', ok, wr))
    o.update(four('b1', mok, ['Weil $m\'$ dort keine Nullstelle hat, hat $m$ keine Wendestelle.', 'Weil $m\'$ dort positiv ist, hat $m$ keine Wendestelle.',
                              'Weil $m$ dort streng monoton steigend ist, hat $m$ keine Wendestelle.', 'Weil $m\'\'$ dort eine Nullstelle hat, hat $m$ keine Wendestelle.']))
    V.append(o)
T.write(V)
