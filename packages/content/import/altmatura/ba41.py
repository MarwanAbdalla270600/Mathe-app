"""Altmatura BHS – Teil A 2026-PT2, Teilaufgaben ohne SRDP-Gegenstück: Neugeborene (a, b, c1, c3)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42741)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


T = Alt('bhs-2026-PT2-A-neugeborene', 'neugeborene-wahrscheinlichkeit-vorname-koerpermasse-aenderung', 'Neugeborene: Wahrscheinlichkeiten, Term deuten und Änderungen der Körpermasse',
        ['teil a', 'wahrscheinlichkeit', 'binomialverteilung', 'mittlere-aenderungsrate', 'lineare-funktion', 'prozent'], grade=11, diff=1)
T.context = 'Neugeborene werden statistisch erfasst.'
T.mc('a1', 'A5 5.3', 'In einem Jahr kamen in einem Land [[o.N]] Kinder zur Welt, davon [[o.B]] Buben. Mit welcher Wahrscheinlichkeit ist ein zufällig ausgewähltes dieser Kinder ein Bub?', 'Günstige durch mögliche Fälle.', '[[o.a1A]]')
T.mc('b1', 'A5 5.4', '[[o.p]] % aller neugeborenen Buben eines Jahres erhielten den Vornamen [[o.name]]. In einer Zufallsstichprobe von [[o.n]] Buben gilt $1 - [[o.q]]^{[[o.n]]} \\approx [[o.r]]$. Wie ist das Ergebnis zu deuten?', '$[[o.q]]^{[[o.n]]}$ ist die Wahrscheinlichkeit, dass keiner so heißt.', '[[o.b1A]]')
T.mc('c1', 'A3 3.1', 'Die Körpermasse eines Buben beträgt bei der Geburt [[o.m0]] kg, mit 12 Monaten [[o.m1]] kg und mit 24 Monaten [[o.m2]] kg. Welche Aussage trifft **nicht** zu?', 'Absolute, relative und mittlere Änderung unterscheiden.', '[[o.c1A]]')
T.mc('c3', 'A3 3.3', 'Im 2. Lebensjahr wird die Körpermasse durch die lineare Funktion $m$ durch $P_1 = (12 \\mid [[o.m1d]])$ und $P_2 = (24 \\mid [[o.m2d]])$ beschrieben ($t$ … Alter in Monaten, $m(t)$ in kg). Welche Gleichung hat $m$?', 'Steigung $k = \\frac{[[o.m2d]] - [[o.m1d]]}{12}$, dann $d$ aus $m(12) = [[o.m1d]]$.', '[[o.c3A]]')
V = []
for (N, B), (p, name, n), (m0, m1, m2), nf in grid([(83603, 42934), (85535, 43890), (78212, 40166), (86078, 44203), (80950, 41522)], [(3, 'Lukas', 15), (2, 'Elias', 20), (4, 'Paul', 12), (2.5, 'Felix', 18)],
                                                [(3.5, 10, 12.7), (3.3, 9.6, 12.2), (3.6, 10.4, 13.1), (3.2, 9.2, 11.8), (3.4, 9.9, 12.4)], [0, 1, 2]):
    q = round(1 - p / 100, 3)
    r = 1 - q ** n
    o = dict(N=et(N, 0), B=et(B, 0), p=de(p), name=name, n=n, q=dm(q), r=dm(round(r, 2)), m0=de(m0), m1=de(m1), m2=de(m2), m1d=dm(m1), m2d=dm(m2))
    o.update(four('a1', f'$\\approx {r4(B / N)}$', [f'$\\approx {r4((N - B) / N)}$', f'$\\approx {r4(B / (N - B))}$', '$= 0{,}5$', f'$\\approx {r4(B / (N + B))}$']))
    o.update(four('b1', f'Mit rund {round(r * 100)} % Wahrscheinlichkeit heißt mindestens 1 der {n} Buben {name}.', [f'Mit rund {round(r * 100)} % Wahrscheinlichkeit heißt genau 1 der {n} Buben {name}.',
                                                                                                      f'Mit rund {round(r * 100)} % Wahrscheinlichkeit heißt keiner der {n} Buben {name}.',
                                                                                                      f'Rund {round(r * 100)} % der {n} Buben heißen {name}.', f'Mit rund {round(r * 100)} % Wahrscheinlichkeit heißen alle {n} Buben {name}.']))
    d1, d2 = m1 - m0, m2 - m1
    true = [f'Die Körpermasse nimmt im 1. Lebensjahr um {de(round(d1, 1))} kg zu.', f'Die Körpermasse nimmt im 1. Lebensjahr um durchschnittlich rund {de(round(d1 / 12, 2))} kg pro Monat zu.',
            'Die mittlere Änderungsrate der Körpermasse ist im 1. Lebensjahr größer als im 2. Lebensjahr.', f'Die Körpermasse nimmt im 1. Lebensjahr um rund {round(d1 / m0 * 100)} % zu.']
    false = [f'Die Körpermasse nimmt im 1. Lebensjahr um durchschnittlich rund {de(round(d1 / 24, 2))} kg pro Monat zu.', f'Die Körpermasse nimmt im 1. Lebensjahr um rund {round(d1 / m1 * 100)} % zu.',
             f'Die Körpermasse nimmt im 2. Lebensjahr um {de(round(d2 + 1, 1))} kg zu.']
    o.update(four('c1', false[nf], true))
    k = (m2 - m1) / 12
    d = m1 - 12 * k
    o.update(four('c3', f'$m(t) = {dm(round(k, 3))} \\cdot t + {dm(round(d, 2))}$', [f'$m(t) = {dm(round(k, 3))} \\cdot t + {dm(m1)}$', f'$m(t) = {dm(round(m2 - m1, 2))} \\cdot t - {dm(round(12 * (m2 - m1) - m1, 2))}$' if 12 * (m2 - m1) > m1 else f'$m(t) = {dm(round(m2 - m1, 2))} \\cdot t + {dm(round(m1 - 12 * (m2 - m1), 2))}$',
                                                                                     f'$m(t) = {dm(round(k, 3))} \\cdot t + {dm(m0)}$', f'$m(t) = {dm(round(12 / (m2 - m1), 3))} \\cdot t + {dm(round(d, 2))}$']))
    V.append(o)
T.write(V)
