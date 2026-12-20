import sys, math, itertools
import pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

C = ['A3 1.3']
E, LN = math.exp, math.log


def r(x, d=2):
    v = round(x, d)
    if d <= 0 or float(v).is_integer():
        v = int(round(v))
    return dm(v)


def distinct(*xs):
    return len(set(xs)) == len(xs)


def opts(vals, d, pre='', post=''):
    return [f'{pre}${r(v, d)}${post}' for v in vals]


def grid(*lists, n=60):
    R = G.R
    combos = list(itertools.product(*lists))
    R.shuffle(combos)
    return combos[:n]


def addmc(V, lab, **kw):
    if distinct(*lab):
        V.append({**kw, 'A': lab[0], 'B': lab[1], 'C': lab[2], 'D': lab[3]})


def addgap(V, g1, g2, **kw):
    if distinct(*g1) and distinct(*g2):
        V.append({**kw, 'g1a': g1[0], 'g1b': g1[1], 'g1c': g1[2], 'g2a': g2[0], 'g2b': g2[1], 'g2c': g2[2]})


GAPTXT = 'Ergänzen Sie die Textlücken im folgenden Satz durch Auswahl der jeweils richtigen Satzteile so, dass eine korrekte Aussage entsteht.'



def init(g):
    global G
    G = g
