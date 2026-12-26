"""Altmatura BHS – Teil A 2024-PT3, Teilaufgaben ohne SRDP-Gegenstück: Kinderfreundliches Restaurant (a), Wiener U-Bahn (a, c), Beryllium (b)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, et, eu, r0, r1, r2, r3, r4

seed(42736)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Kinderfreundliches Restaurant (a)
T = Alt('bhs-2024-PT3-A-kinderfreundliches restaurant', 'kindertuer-parabel-symmetrie-gleichungssystem', 'Kinderfreundliches Restaurant: Symmetrie einer Parabel und Gleichungssystem aus Hochpunkt und Punkt',
        ['teil a', 'quadratische-funktion', 'symmetrie', 'gleichungssystem'], grade=10, diff=1)
T.context = 'Die obere Begrenzungslinie einer Kindertür wird durch den Graphen der quadratischen Funktion $f(x) = a x^2 + b x + c$ mit dem Hochpunkt $H = ([[o.hx]] \\mid [[o.hy]])$ beschrieben ($x$, $y$ in cm).'
T.mc('a1', 'A3 3.2', 'Zwei verschiedene Punkte $A = (x_A \\mid y_A)$ und $B = (x_B \\mid y_B)$ des Graphen liegen auf gleicher Höhe. Welche Gleichung trifft zu?', 'Der Graph ist symmetrisch zur senkrechten Geraden durch den Hochpunkt.', '[[o.a1A]]')
T.mc('a2', 'A3 3.3', 'Der Graph verläuft auch durch $P = ([[o.px]] \\mid [[o.py]])$. Welches Gleichungssystem liefert $a$, $b$ und $c$?', 'Zwei Punktbedingungen und die Bedingung für den Hochpunkt $f\'([[o.hx]]) = 0$.', '[[o.a2A]]')
V = []
for (hx, hy), (dx, dy) in grid([(50, 120), (45, 110), (55, 125), (40, 100), (60, 130), (48, 115)], [(30, 30), (25, 20), (35, 40), (20, 15)]):
    px, py = hx - dx, hy - dy
    o = dict(hx=hx, hy=hy, px=px, py=py)
    o.update(four('a1', f'$x_B = {2 * hx} - x_A$', [f'$x_B = -x_A$', f'$x_B = {hy} + x_A$', f'$x_B = {hx} - x_A$', f'$x_B = x_A$', f'$x_B = {4 * hx} - x_A$']))
    sy = lambda *e: '; '.join(f'${x}$' for x in e)
    I, II, III = f'{hx * hx} a + {hx} b + c = {hy}', f'{px * px} a + {px} b + c = {py}', f'{2 * hx} a + b = 0'
    o.update(four('a2', sy(I, II, III), [sy(I, II, f'{2 * hx} a + b = {hy}'), sy(I, II, f'{hx * hx} a + {hx} b = 0'), sy(f'{2 * hx} a + {hx} b + c = {hy}', f'{2 * px} a + {px} b + c = {py}', III), sy(I, II, f'{2 * px} a + b = 0')]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wiener U-Bahn (a, c)
T = Alt('bhs-2024-PT3-A-wiener u bahn', 'u-bahn-fahrstrecke-grundwert-rolltreppe-steigung', 'Wiener U-Bahn: Gesamte Fahrstrecke aus einem Anteil und Steigung einer Rolltreppe',
        ['teil a', 'prozent', 'grundwert', 'trigonometrie', 'steigung'], grade=10, diff=1)
T.context = 'Die Wiener U-Bahn hat unterirdische und oberirdische Streckenabschnitte.'
T.mc('a1', 'A1 1.5', 'Bei einer Linie verlaufen [[o.p]] % der Fahrstrecke unterirdisch, das sind [[o.u]] km. Wie lang ist die gesamte Fahrstrecke?', 'Grundwert $G = \\frac{W}{p}$.', '[[o.a1A]]')
T.mc('c1', 'A2 2.12', 'Eine Rolltreppe hat einen Neigungswinkel von [[o.al]]°. Wie groß ist ihre Steigung in Prozent?', 'Steigung $= \\tan(\\alpha)$.', '[[o.c1A]]')
T.mc('c2', 'A2 2.12', 'Nach anderen Angaben ist die Rolltreppe [[o.L]] m lang und überwindet eine Höhendifferenz von [[o.h]] m. Welcher Neigungswinkel ergibt sich daraus?', 'Die Länge der Rolltreppe ist die Hypotenuse: $\\sin(\\alpha) = \\frac{h}{L}$.', '[[o.c2A]]')
V = []
for (p, u), al, (L, h) in grid([(67.187, 12.9), (58.4, 9.6), (72.5, 14.2), (45.3, 7.8), (81.2, 15.1)], [24.5, 30, 27.3, 22, 35], [(53, 17.7), (48, 16.2), (60, 21.5), (42, 14.8), (55, 20.1)]):
    G = u / (p / 100)
    o = dict(p=de(p), u=de(u), al=de(al), L=L, h=de(h))
    o.update(four('a1', f'rund {de(round(G, 2))} km', [f'rund {de(round(u * p / 100, 2))} km', f'rund {de(round(u / (1 - p / 100), 2))} km', f'rund {de(round(u + u * p / 100, 2))} km', f'rund {de(round(G - u, 2))} km']))
    t = math.tan(math.radians(al)) * 100
    o.update(four('c1', f'rund {de(round(t, 1))} %', [f'rund {de(round(math.sin(math.radians(al)) * 100, 1))} %', f'rund {de(round(al / 90 * 100, 1))} %', f'rund {de(round(al / 360 * 100, 1))} %', f'rund {de(round(math.cos(math.radians(al)) * 100, 1))} %']))
    a = math.degrees(math.asin(h / L))
    o.update(four('c2', f'rund {de(round(a, 1))}°', [f'rund {de(round(math.degrees(math.atan(h / L)), 1))}°', f'rund {de(round(math.degrees(math.acos(h / L)), 1))}°', f'rund {de(round(math.degrees(math.asin(h / math.hypot(L, h))), 1))}°', f'rund {de(round(90 - math.degrees(math.atan(h / L)), 1))}°']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Beryllium (b)
T = Alt('bhs-2024-PT3-A-beryllium', 'beryllium-gehalt-einheiten-vergleich', 'Beryllium: Gehalte in mg/kg und µg/kg vergleichen',
        ['teil a', 'einheiten', 'verhaeltnis'], grade=9, diff=1)
T.context = 'Beryllium ist ein chemisches Element, das auf der Erde selten vorkommt.'
T.mc('b1', 'A1 1.3', '[[o.s1]] hat einen Berylliumgehalt von [[o.a]] mg/kg, [[o.s2]] von [[o.b]] µg/kg. Wie viel Mal so viel Beryllium enthält 1 kg [[o.s1]] wie 1 kg [[o.s2]]?', '1 mg = 1 000 µg.', '[[o.b1A]]')
V = []
for (s1, a), (s2, b) in grid([('Kohlenasche', 46.2), ('Flugasche', 38.5), ('Granit', 5.4), ('Tonschiefer', 12.6), ('Basalt', 1.8)], [('Kidneybohnen', 2200), ('Erdnüsse', 1700), ('Kopfsalat', 330), ('Kartoffeln', 120), ('Reis', 80)]):
    r = a * 1000 / b
    if r < 1.5:
        continue
    o = dict(s1=s1, s2=s2, a=de(a), b=et(b, 0))
    o.update(four('b1', f'rund das {de(round(r, 1))}-Fache' if r < 1000 else f'rund das {et(r, 0)}-Fache', [f'rund das {de(round(a / b, 4))}-Fache', f'rund das {et(r * 1000, 0)}-Fache', f'rund das {de(round(r / 10, 2))}-Fache', f'rund das {de(round(b / a, 1))}-Fache']))
    V.append(o)
T.write(V)
