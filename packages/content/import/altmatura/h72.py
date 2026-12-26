"""Altmatura BHS – Teil B 2023-PT1, Teile ohne SRDP-Gegenstück: Federung von Mountainbikes HTL (b), Wasserversorgung BAfEP (a2, a3, b, c);
Pferdesport, Tennissocken und Vogelhäuschen im SRDP-Pool bzw. grafikgebunden."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de, skip
from hlib import R, seed, grid, et, zq

seed(33472)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Federung von Mountainbikes (HTL)
T = Alt('bhs-2023-PT1-B-HTL-federung von mountainbikes', 'federkonstante-zufallsstreubereich-stichprobenmittel-pruefen', 'Federkonstante: Zufallsstreubereich für Stichprobenmittelwerte und Prüfung einer Stichprobe',
        ['teil b', 'normalverteilung', 'stichprobenmittelwert', 'zufallsstreubereich'], grade=13, diff=2, mins=8)
T.context = 'Die Federkonstante einer Feder ist annähernd normalverteilt mit $\\mu = [[o.mu]]$ N/cm und $\\sigma = [[o.s]]$ N/cm. In der Qualitätskontrolle werden Stichproben vom Umfang $n = [[o.n]]$ untersucht.'
T.mc('b1', ['B-HTL 5.2'], 'In welchem zum Erwartungswert symmetrischen Bereich liegen erwartungsgemäß [[o.g]] % aller Stichprobenmittelwerte?', '$\\mu \\pm z \\cdot \\frac{\\sigma}{\\sqrt{n}}$', '[[o.b1A]]')
T.mc('b2', ['B-HTL 5.2'], 'Eine Stichprobe ergab (in N/cm): [[o.smp]]. Liegt ihr arithmetisches Mittel in diesem Bereich?', 'Mittelwert berechnen und mit den Grenzen vergleichen', '[[o.b2A]]')
V = []
for mu, s, n, g, shift in grid([80, 75, 90, 60], [3, 2.5, 4], [8, 6, 10], [99, 95], [0, 1]):
    z = zq((1 + g / 100) / 2)
    w = z * s / math.sqrt(n)
    lo, hi = mu - w, mu + w
    target = mu + (R.uniform(-0.5, 0.5) * w if shift == 0 else R.choice([-1, 1]) * w * R.uniform(1.2, 1.6))
    smp = [round(R.gauss(target, s * 0.6), 1) for _ in range(n)]
    d = target - sum(smp) / n
    smp = [round(v + d, 1) for v in smp]
    xb = sum(smp) / n
    if abs(abs(xb - mu) - w) < 0.08:
        continue
    o = dict(mu=mu, s=dm(s), n=n, g=g, smp='; '.join(de(v) for v in smp))
    iv = lambda ww: f'$\\lbrack {dm(round(mu - ww, 2))};\\ {dm(round(mu + ww, 2))} \\rbrack$'
    o.update(four('b1', iv(w), [iv(z * s), iv(z * s / n), iv(zq(g / 100) * s / math.sqrt(n)), iv((1.96 if g == 99 else 2.576) * s / math.sqrt(n))]))
    inside = lo <= xb <= hi
    yes = f'Ja: $\\bar{{x}} \\approx {dm(round(xb, 2))}$ liegt im Bereich.'
    no = f'Nein: $\\bar{{x}} \\approx {dm(round(xb, 2))}$ liegt außerhalb des Bereichs.'
    o.update(four('b2', yes if inside else no, [no if inside else yes, f'Ja: Alle Messwerte liegen zwischen {de(min(smp))} und {de(max(smp))}.', 'Das lässt sich ohne die Standardabweichung der Stichprobe nicht entscheiden.', f'Nein: Der Median {de(sorted(smp)[n // 2])} weicht vom Erwartungswert ab.']))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Wasserversorgung (BAfEP)
T = Alt('bhs-2023-PT1-B-BAFEP-wasserversorgung', 'wasserversorgung-ausreisser-stollen-cosinussatz-korrelation', 'Wasserversorgung: Ausreißer-Prüfung, neuer Stollen mit Cosinussatz und Korrelationskoeffizienten zuordnen',
        ['teil b', 'standardabweichung', 'ausreisser', 'cosinussatz', 'sinussatz', 'korrelation'], grade=11, diff=2, mins=14)
T.context = 'Es geht um die Wasserversorgung im antiken Rom und heute.'
T.mc('a2', ['A5 5.2'], 'Die Längen der wichtigsten Aquädukte (in km): [[o.L]]. Ein Wert gilt als Ausreißer, wenn er um mehr als das 1,5-Fache der Standardabweichung vom arithmetischen Mittel abweicht. Was ergibt die Prüfung (Standardabweichung $s_{n-1}$)?', 'Grenzen $\\bar{x} \\pm 1{,}5 \\cdot s$', '[[o.a2A]]')
T.mc('b1', ['B-BAFEP 2.2', 'A2 2.11'], 'Zwei aneinander anschließende Stollen mit den Längen $a = [[o.a]]$ km und $b = [[o.b]]$ km (Richtungsänderung um $\\alpha = [[o.al]]°$ an der Verbindungsstelle) sollen durch einen geraden Stollen der Länge $x$ ersetzt werden. Wie lang ist $x$, und welchen Winkel schließt er mit dem Stollen $a$ ein?', 'Im Dreieck liegt $x$ der Winkel $180° - \\alpha$ gegenüber.', '[[o.b1A]]')
T.mc('c1', ['B-BAFEP 5.1', 'A5 5.4'], 'Zusammenhang $W$: [[o.W]] Zusammenhang $K$: [[o.K]] Die Korrelation für $W$ ist [[o.cmp]] als jene für $K$. Welche Zuordnung der Korrelationskoeffizienten ist richtig?', 'Vorzeichen: gleichsinnig oder gegensinnig; Stärke: Betrag von $r$', '[[o.c1A]]')
base = [16, 64, 91, 20, 25, 21, 33]
rel = {'pos': ('Steigt der Wohlstand in einer Region, so verbessert sich die Wasserversorgung.', 'Steigt die Wasserversorgung, so steigt die Lebenserwartung.'),
       'neg': ('Verbessert sich die Wasserversorgung, so sinkt die Ausbreitung von Krankheiten.', 'Steigt der Wasserpreis, so sinkt der Wasserverbrauch.')}
V = []
for dl, (a, b, al), (sw, sk), weaker in grid([0, 4, -3, 8], [(8, 3.6, 11.9), (7.5, 4.2, 14.5), (9, 3, 9.8), (6.4, 5, 17.2)], [('pos', 'neg'), ('neg', 'pos'), ('pos', 'pos')], [True, False]):
    Ls = [v + (dl if i % 2 else 0) for i, v in enumerate(base)]
    if dl == 8:
        Ls[2] = 70
    n = len(Ls)
    m = sum(Ls) / n
    s = math.sqrt(sum((v - m) ** 2 for v in Ls) / (n - 1))
    outs = [v for v in Ls if abs(v - m) > 1.5 * s]
    o = dict(L=', '.join(str(v) for v in Ls), a=dm(a), b=dm(b), al=dm(al))
    res = lambda mm, ss, out: f'$\\bar{{x}} \\approx {dm(round(mm, 2))}$ km, $s \\approx {dm(round(ss, 2))}$ km; ' + (f'{", ".join(str(v) for v in out)} km {"ist ein Ausreißer" if len(out) == 1 else "sind Ausreißer"}.' if out else 'es gibt keinen Ausreißer.')
    sn = math.sqrt(sum((v - m) ** 2 for v in Ls) / n)
    o.update(four('a2', res(m, s, outs), [res(m, s, [] if outs else [max(Ls)]), res(sorted(Ls)[n // 2], s, outs), res(m, s * s, []), res(m, s, [v for v in Ls if abs(v - m) > 0.75 * s])]))
    x = math.sqrt(a * a + b * b + 2 * a * b * math.cos(math.radians(al)))
    phi = math.degrees(math.asin(b * math.sin(math.radians(al)) / x))
    xw = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(al)))
    r = lambda xx, pp: f'$x \\approx {dm(round(xx, 2))}$ km; Winkel rund ${dm(round(pp, 2))}°$'
    o.update(four('b1', r(x, phi), [r(xw, math.degrees(math.asin(min(1, b * math.sin(math.radians(al)) / xw)))), r(a + b, 0.5 * al), r(x, al - phi), r(x, math.degrees(math.asin(a * math.sin(math.radians(al)) / x)))]))
    vals = {('pos', True): '0{,}72', ('pos', False): '0{,}93', ('neg', True): '-0{,}72', ('neg', False): '-0{,}93'}
    rw = vals[(sw, weaker)]
    rk = vals[(sk, not weaker)]
    if rw == rk:
        continue
    texts_w = rel[sw][0]
    texts_k = rel[sk][1] if sk == sw else rel[sk][0]
    o.update(dict(W=texts_w, K=texts_k, cmp='schwächer' if weaker else 'stärker'))
    z = lambda u, v: f'$W$: $r = {u}$; $K$: $r = {v}$'
    allv = list(vals.values()) + ['0']
    o.update(four('c1', z(rw, rk), [z(rk, rw), z(rw.lstrip('-') if rw.startswith('-') else '-' + rw, rk), z(rw, '0'), z(vals[(sw, not weaker)], vals[(sk, weaker)])]))
    V.append(o)
T.write(V)
skip('bhs-2023-PT1-B-HTL-pferdesport', 'im-srdp-pool', 'a und b3 im SRDP-Pool; b1, b2 und c grafikgebunden')
skip('bhs-2023-PT1-B-HAK-tennissocken', 'im-srdp-pool', 'c im SRDP-Pool; a und b nur mit Gozinto-Graph')
skip('bhs-2023-PT1-B-HUM-vogelhäuschen', 'im-srdp-pool', 'a im SRDP-Pool; b und c grafikgebunden')
