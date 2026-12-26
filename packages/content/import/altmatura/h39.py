"""Altmatura BHS – Teil B 2017-PT3, Teile ohne SRDP-Gegenstück: Federpendel HTL (b, c), Sitzreihen BAfEP (a, c)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, roots

seed(32139)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Federpendel (HTL)
T = Alt('bhs-2017-PT3-B-HTL-federpendel', 'federpendel-integral-periode-maximale-steigung-gedaempft', 'Federpendel: Integral über eine Periode, maximale Steigung und gedämpfte Auslenkung',
        ['teil b', 'winkelfunktion', 'integral', 'ableitung', 'gedaempfte-schwingung', 'ungleichung'], grade=12, diff=3, mins=20)
T.context = 'Ein an einer Feder befestigter Körper bewegt sich unter dem Einfluss der Federkraft. Seine Geschwindigkeit ist $v(t) = A \\cdot \\sin(\\omega \\cdot t + \\varphi)$ mit $A, \\omega > 0$.'
T.mc('b1', ['B-HTL 4.5', 'A4 4.8'], 'Für welches $t_2 \\neq t_1$ gilt sicher $\\int_{t_1}^{t_2} A \\cdot \\sin(\\omega t + \\varphi)\\,dt = 0$ (für jedes $t_1$)?', 'Über eine volle Periode heben sich positive und negative Flächen auf.', '[[o.b1A]]')
T.mc('b2', ['B-HTL 4.4', 'A4 4.3'], 'Für $A = [[o.A]]$ und $\\omega = [[o.w]]$: Welche Aussage über die maximale Steigung von $v$ ist richtig?', '$v\'(t) = A \\omega \\cos(\\omega t + \\varphi)$, und $\\cos$ ist höchstens 1.', '[[o.b2A]]')
T.mc('c', ['B-HTL 3.3', 'A3 3.2'], 'Die Bewegung wird durch Reibung gedämpft; für die Auslenkung gilt $f(t) = e^{-[[o.k]] t} \\cdot \\sin([[o.om]] \\cdot t)$ mit $t \\geq 0$ ($t$ in s, $f(t)$ in m). In welchen Intervallen ist der Betrag der Auslenkung größer als [[o.c]] m?',
     'Schnittstellen von $f$ mit $y = [[o.c]]$ und $y = -[[o.c]]$ mit Technologie bestimmen.', '[[o.cA]]')
V = []
for (A, w), (k, om, c) in grid([(2, 3), (1.5, 2), (4, 0.5), (0.8, 5), (3, 1.5), (2.5, 4)], [(1, 3, 0.2), (1, 3, 0.3), (0.5, 2, 0.3), (0.5, 4, 0.4), (0.8, 3, 0.25), (0.3, 2, 0.5), (0.6, 5, 0.3)]):
    o = dict(A=dm(A), w=dm(w), k=dm(k) if k != 1 else '', om=dm(om), c=de(c))
    o.update(four('b1', '$t_2 = t_1 + \\frac{2}{\\omega} \\cdot \\pi$', ['$t_2 = t_1 + \\frac{1}{\\omega} \\cdot \\pi$', '$t_2 = t_1 + 2\\omega \\cdot \\pi$', '$t_2 = t_1 + \\frac{1}{2\\omega} \\cdot \\pi$',
                                                                        '$t_2 = t_1 + \\omega \\cdot \\pi$', '$t_2 = t_1 + \\frac{\\pi}{2}$']))
    aw = A * w
    st = lambda x: f'Die maximale Steigung ist ${dm(round(x, 2))}$, weil $|\\cos(\\omega t + \\varphi)| \\leq 1$ gilt.'
    o.update(four('b2', st(aw), [st(A), st(w), st(A / w), st(A * w * w)]))
    f = lambda t: math.exp(-k * t) * math.sin(om * t)
    up = roots(lambda t: f(t) - c, 0, 10)
    dn = roots(lambda t: f(t) + c, 0, 10)
    if not up or len(up) % 2 or len(dn) % 2:
        continue
    iv = [(up[i], up[i + 1]) for i in range(0, len(up), 2)] + [(dn[i], dn[i + 1]) for i in range(0, len(dn), 2)]
    iv.sort()
    fmt = lambda L: '; '.join(f'$({dm(round(a, 3))};\\ {dm(round(b, 3))})$' for a, b in L)
    alt1 = [(up[i], up[i + 1]) for i in range(0, len(up), 2)]
    up2 = roots(lambda t: f(t) - c / 2, 0, 10)
    alt2 = [(up2[i], up2[i + 1]) for i in range(0, len(up2) - 1, 2)]
    g = lambda t: math.exp(-t) * math.sin(om * t) if k != 1 else math.sin(om * t) * math.exp(-0.5 * t)
    u3 = roots(lambda t: g(t) - c, 0, 10)
    alt3 = [(u3[i], u3[i + 1]) for i in range(0, len(u3) - 1, 2)]
    alt4 = [(a, b) for a, b in iv] + [(iv[-1][1] + 0.3, iv[-1][1] + 0.5)]
    cands = [fmt(L) for L in (alt1, alt2, alt3, alt4) if L]
    if len(dn) == 0:
        cands = [fmt(L) for L in (alt2, alt3, alt4) if L] + [fmt([(a / 2, b / 2) for a, b in iv])]
    fc = four('c', fmt(iv), cands)
    if not fc:
        continue
    o.update(fc)
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Sitzreihen (BAfEP)
T = Alt('bhs-2017-PT3-B-BAFEP-sitzreihen', 'sitzreihen-arithmetische-folge-rekursiv-interpretation', 'Sitzreihen: arithmetische Folge begründen, rekursiv darstellen und explizites Gesetz interpretieren',
        ['teil b', 'arithmetische-folge', 'rekursiv', 'explizit', 'interpretation'], grade=11, diff=1, mins=15)
T.context = 'Eine Schule plant eine Theateraufführung im Turnsaal; die Zuschauerstühle werden in mehreren Sektoren um die Bühne aufgebaut.'
T.mc('a1', 'B-BAFEP 3.2', 'Im Sektor I stehen in der ersten Sitzreihe [[o.a1]] Stühle; in jeder folgenden Sitzreihe erhöht sich die Anzahl der Stühle jeweils um [[o.d]]. Warum bilden die Anzahlen $a_n$ eine arithmetische Folge?',
     'Was ist bei einer arithmetischen Folge konstant?', '[[o.a1A]]')
T.mc('a2', 'B-BAFEP 3.2', 'Welches rekursive Bildungsgesetz beschreibt die Anzahlen $a_n$ im Sektor I?', 'Jedes Glied entsteht aus dem vorigen.', '[[o.a2A]]')
T.mc('c1', 'B-BAFEP 3.2', 'Für den Sektor III gilt $a_n = [[o.b1]] + (n - 1) \\cdot [[o.e]]$. Was bedeuten die Zahlen [[o.b1]] und [[o.e]]?', '$a_1$ und die Differenz $d$', '[[o.c1A]]')
T.mc('c2', 'B-BAFEP 3.2', 'Wie viele Stühle stehen im Sektor III in der [[o.m]]. Sitzreihe?', '$n = [[o.m]]$ einsetzen.', '[[o.c2A]]')
V = []
for (a1, d), (b1, e), m in grid([(8, 3), (6, 2), (10, 4), (12, 3), (7, 5)], [(5, 4), (6, 3), (4, 2), (9, 5), (8, 2)], [6, 7, 9, 10, 12]):
    if (a1, d) == (b1, e):
        continue
    o = dict(a1=a1, d=d, b1=b1, e=e, m=m)
    o.update(four('a1', f'Die Differenz aufeinanderfolgender Glieder ist konstant: $a_{{n+1}} - a_n = {d}$.',
                  [f'Der Quotient aufeinanderfolgender Glieder ist konstant: $a_{{n+1}} : a_n = {d}$.', 'Die Anzahlen nehmen immer zu.',
                   f'Die erste Reihe hat {a1} Stühle, also ist $a_n = {a1} \\cdot n$.', f'Jede Reihe hat {d}-mal so viele Stühle wie die vorige.']))
    rr = lambda s: f'${s}$'
    o.update(four('a2', rr(f'a_{{n+1}} = a_n + {d} \\text{{ mit }} a_1 = {a1}'),
                  [rr(f'a_{{n+1}} = a_n \\cdot {d} \\text{{ mit }} a_1 = {a1}'), rr(f'a_{{n+1}} = a_n + {a1} \\text{{ mit }} a_1 = {d}'),
                   rr(f'a_{{n+1}} = a_n + {d} \\cdot n \\text{{ mit }} a_1 = {a1}'), rr(f'a_{{n+1}} = a_n + {d} \\text{{ mit }} a_1 = 0')]))
    o.update(four('c1', f'{b1} … Anzahl der Stühle in der ersten Reihe; {e} … Zunahme der Stühle von Reihe zu Reihe',
                  [f'{b1} … Zunahme der Stühle von Reihe zu Reihe; {e} … Anzahl der Stühle in der ersten Reihe', f'{b1} … Anzahl der Reihen; {e} … Stühle pro Reihe',
                   f'{b1} … Anzahl der Stühle in der ersten Reihe; {e} … Anzahl der Reihen', f'{b1} … Stühle in der letzten Reihe; {e} … Abnahme der Stühle von Reihe zu Reihe']))
    v = b1 + (m - 1) * e
    o.update(four('c2', f'{v} Stühle', [f'{b1 + m * e} Stühle', f'{v - e} Stühle', f'{b1 * m} Stühle', f'{m * e} Stühle', f'{(b1 + v) * m // 2} Stühle']))
    V.append(o)
T.write(V)
