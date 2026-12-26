"""Altmatura BHS – Teil B 2019-PT1 BAfEP, Teile ohne SRDP-Gegenstück: Lauftraining (a1–a3), Studienabschlüsse (b, c2)."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from altgen import Alt, dm, de
from hlib import R, seed, grid, linreg

seed(32145)


def four(p, ok, wrong):
    w = list(dict.fromkeys(x for x in wrong if x != ok))
    return {f'{p}{k}': v for k, v in zip('ABCD', [ok] + R.sample(w, 3))} if len(w) >= 3 else None


# ---------------------------------------------------------------- Lauftraining
T = Alt('bhs-2019-PT1-B-BAFEP-lauftraining', 'lauftraining-geometrische-arithmetische-folge-rekursiv', 'Lauftraining: geometrische und arithmetische Folge nachweisen und rekursiv darstellen',
        ['teil b', 'geometrische-folge', 'arithmetische-folge', 'rekursiv'], grade=11, diff=1, mins=10)
T.context = 'Anna und Beate bereiten sich auf einen Laufwettbewerb vor. Die Längen ihrer Trainingsstrecken an den ersten 3 Tagen (in km): Anna $[[o.a1]]$; $[[o.a2]]$; $[[o.a3]]$ – Beate $[[o.a1]]$; $[[o.b2]]$; $[[o.b3]]$.'
T.mc('a1', 'B-BAFEP 3.2', 'Wie zeigt man, dass Annas Streckenlängen eine geometrische Folge bilden?', 'Quotienten aufeinanderfolgender Glieder berechnen.', '[[o.a1A]]')
T.mc('a2', 'B-BAFEP 3.2', 'Welches rekursive Bildungsgesetz beschreibt Annas Streckenlängen $a_n$?', 'Geometrisch: mit dem konstanten Quotienten multiplizieren.', '[[o.a2A]]')
T.mc('a3', 'B-BAFEP 3.2', 'Welches rekursive Bildungsgesetz beschreibt Beates Streckenlängen $b_n$?', 'Arithmetisch: die konstante Differenz addieren.', '[[o.a3A]]')
V = []
for s1, q, d in grid([1.5, 2, 1.2, 2.5, 3, 1.8], [1.1, 1.2, 1.3, 1.4], [0.5, 0.25, 0.4, 0.3]):
    a2, a3 = round(s1 * q, 4), round(s1 * q * q, 4)
    if abs((a2 - s1) - d) < 0.01:
        continue
    o = dict(a1=dm(s1), a2=dm(a2), a3=dm(a3), b2=dm(s1 + d), b3=dm(s1 + 2 * d))
    o.update(four('a1', f'${dm(a2)} : {dm(s1)} = {dm(a3)} : {dm(a2)} = {dm(q)}$ – der Quotient aufeinanderfolgender Glieder ist konstant.',
                  [f'${dm(round(a2 - s1, 4))}$ und ${dm(round(a3 - a2, 4))}$ – die Differenz aufeinanderfolgender Glieder ist konstant.', 'Die Streckenlängen nehmen von Tag zu Tag zu.',
                   f'${dm(a3)} - {dm(s1)} = 2 \\cdot ({dm(a2)} - {dm(s1)})$ – die Glieder wachsen gleichmäßig.', f'${dm(s1)} + {dm(a2)} = {dm(round(s1 + a2, 4))}$ – die Summe ist konstant.']))
    r = lambda e, a0: f'$a_{{n+1}} = {e}$ mit $a_1 = {dm(a0)}$'
    o.update(four('a2', r(f'a_n \\cdot {dm(q)}', s1), [r(f'a_n + {dm(q)}', s1), r(f'a_n + {dm(round(a2 - s1, 4))}', s1), r(f'a_n \\cdot {dm(round(q - 1, 4))}', s1), r(f'{dm(s1)} \\cdot {dm(q)}^n', s1)]))
    rb = lambda e, a0: f'$b_{{n+1}} = {e}$ mit $b_1 = {dm(a0)}$'
    o.update(four('a3', rb(f'b_n + {dm(d)}', s1), [rb(f'b_n \\cdot {dm(round((s1 + d) / s1, 4))}', s1), rb(f'b_n + {dm(d)} \\cdot n', s1), rb(f'b_n + {dm(s1)}', d), rb(f'{dm(s1)} + {dm(d)} \\cdot n', s1)]))
    V.append(o)
T.write(V)

# ---------------------------------------------------------------- Studienabschlüsse
T = Alt('bhs-2019-PT1-B-BAFEP-studienabschlüsse', 'studienabschluesse-regression-korrelation-prognose-anteil', 'Studienabschlüsse: lineare Regression, Korrelationskoeffizient, Prognose und Anteile',
        ['teil b', 'lineare-regression', 'korrelationskoeffizient', 'prognose', 'relative-haeufigkeit'], grade=11, diff=2, mins=15)
T.context = 'Anzahl der Studienabschlüsse an öffentlichen Universitäten: [[o.tab]].'
T.mc('b1', ['B-BAFEP 5.1', 'A3 3.3'], 'Die Anzahl soll durch eine lineare Funktion $f$ beschrieben werden ($t$ in Jahren, $t = 0$ für das Jahr [[o.j0]]). Welche Regressionsgleichung ergibt sich, und welche Prognose liefert sie für [[o.jp]]?',
     'Lineare Regression mit Technologie; dann $t = [[o.tp]]$ einsetzen.', '[[o.b1A]]')
T.mc('b2', ['B-BAFEP 5.1', 'A5 5.4'], 'Wie groß ist der Korrelationskoeffizient $r$, und ist die lineare Funktion ein geeignetes Modell?', '$r$ nahe bei $\\pm 1$: starker linearer Zusammenhang', '[[o.b2A]]')
T.mc('c', 'A5 5.2', 'Jemand behauptet: „In der Fachrichtung [[o.fach]] ist der Frauenanteil bei den Abschlüssen von [[o.p1]] % auf [[o.p2]] % gestiegen. Also haben viel mehr Frauen als früher diese Fachrichtung abgeschlossen.“ Warum ist diese Argumentation unzulässig?',
     'Ein Anteil bezieht sich auf einen Grundwert.', '[[o.cA]]')
V = []
base = [22121, 23910, 27232, 27926, 31115, 34460, 37312, 34300]
facher = [('individuelles Studium', 19.7, 67.8), ('Veterinärmedizin', 62.1, 81.3), ('Technik', 18.4, 24.9), ('Bodenkultur', 39.5, 52.2), ('Theologie', 30.1, 41.6), ('Montanistik', 15.2, 23.8)]
for sc, (fach, p1, p2), j0 in grid([1, 0.9, 1.1, 0.8, 1.25], facher, [2007, 2009, 2011]):
    ys = [round(y * sc * R.uniform(0.97, 1.03)) for y in base]
    xs = list(range(8))
    k, d = linreg(xs, ys)
    mx, my = sum(xs) / 8, sum(ys) / 8
    r = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    jp = j0 + R.choice([11, 12, 13])
    tp = jp - j0
    o = dict(tab='; '.join(f'{j0 + x}: ${y}$' for x, y in zip(xs, ys)), j0=j0, jp=jp, tp=tp, fach=fach, p1=de(p1), p2=de(p2))
    eq = lambda kk, dd, t: f'$f(t) = {dm(round(kk, 1))} \\cdot t + {dm(round(dd, 1))}$; Prognose rund ${round(kk * t + dd)}$'
    o.update(four('b1', eq(k, d, tp), [eq(k, d, tp - 1), eq(k, ys[0], tp), eq((ys[-1] - ys[0]) / 7, ys[0], tp), eq(k, d, jp - 2000)]))
    rr = lambda v, ok: f'$r \\approx {dm(round(v, 3))}$; ' + ('starker positiver linearer Zusammenhang, das Modell ist geeignet.' if ok else 'kein linearer Zusammenhang, das Modell ist ungeeignet.')
    o.update(four('b2', rr(r, True), [rr(r, False), rr(r * r, False), rr(-r, True), rr(r * r, True)]))
    o.update(four('c', 'Ohne die Gesamtzahl der Abschlüsse in beiden Jahren (Grundwerte) kann man aus den Anteilen nicht auf die Anzahl der Frauen schließen.',
                  [f'Der Anstieg beträgt nur {de(round(p2 - p1, 1))} Prozentpunkte, das ist wenig.', 'Prozentangaben dürfen nur für dasselbe Jahr verglichen werden, weil sie sich auf 100 beziehen.',
                   'Weil der Anteil gestiegen ist, muss die Gesamtzahl der Abschlüsse gesunken sein.', 'Man müsste den Männeranteil addieren, um die Anzahl der Frauen zu erhalten.']))
    V.append(o)
T.write(V)
