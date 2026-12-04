"""Susunan bulatan 15 mm bagi huruf kecil (bentuk standard, g satu tingkat).
Koordinat dalam mm: asal = batang kiri di garis dasar, y ke atas.
Jarak pusat-ke-pusat dilaraskan ~17.6 mm (jurang tepi ~2.6 mm). Tiada bulatan bertindih.
"""
import math, itertools

D = 15.0
S = 17.6            # jarak pusat ke pusat sasaran
MIN_D = 16.8        # jarak pusat minimum (jurang >= 1.8 mm)
X = 5 * S           # tinggi huruf x = 88
A = 7 * S           # tinggi huruf berbatang naik = 123.2

def res(poly, closed=False):
    d = [0.0]
    for a, b in zip(poly, poly[1:]):
        d.append(d[-1] + math.dist(a, b))
    L = d[-1]
    n = max(1, round(L / S))
    out = []
    for k in range(n + (0 if closed else 1)):
        s = L * k / n
        i = min(max(j for j in range(len(d)) if d[j] <= s + 1e-9), len(poly) - 2)
        f = (s - d[i]) / (d[i + 1] - d[i]) if d[i + 1] > d[i] else 0
        out.append((poly[i][0] + f * (poly[i + 1][0] - poly[i][0]),
                    poly[i][1] + f * (poly[i + 1][1] - poly[i][1])))
    return out

def line(p0, p1, n=200):
    return [(p0[0] + (p1[0] - p0[0]) * t / n, p0[1] + (p1[1] - p0[1]) * t / n) for t in range(n + 1)]

def arc(cx, cy, rx, ry, a0, a1, n=360):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * t / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * t / n))) for t in range(n + 1)]

def ring(cx, cy, rx, ry, th0):
    return res(arc(cx, cy, rx, ry, th0, th0 + 360), closed=True)

def vl(x, y0, y1): return res(line((x, y0), (x, y1)))
def hl(y, x0, x1): return res(line((x0, y), (x1, y)))

# ---------------- pembina setiap huruf: param -> senarai rantaian dot ----------------
def n_(w, **k):
    return [vl(0, 0, X), res(arc(w / 2, 52.8, w / 2, 35.2, 180, 0) + line((w, 52.8), (w, 52.8 - 1e-6), 2)[:0]
            + line((w, 52.8), (w, 0))), ]

def arch_right(w, top=X, y0=52.8, x0=0):
    return res(arc(x0 + w / 2, y0, w / 2, top - y0, 180, 0) + line((x0 + w, y0), (x0 + w, 0)))

def n_(w, **k): return [vl(0, 0, X), arch_right(w)]
def h_(w, **k): return [vl(0, 0, A), arch_right(w)]
def m_(w, a1, a2, **k):
    return [vl(0, 0, X), vl(w, 0, X),
            res(arc(w / 2, 52.8, w / 2, 35.2, 180, a1)),
            res(arc(1.5 * w, 52.8, w / 2, 35.2, a2, 0) + line((2 * w, 52.8), (2 * w, 0)))]
def r_(w, **k): return [vl(0, 0, X), res(arc(w / 2, 52.8, w / 2, 35.2, 180, 40))]
def l_(**k): return [vl(0, 0, A)]
def t_(**k): return [vl(0, 0, 6 * S), hl(X, -2 * S, 2 * S)]
def f_(w, **k): return [vl(0, 0, 6 * S), res(arc(w / 2, 6 * S, w / 2, S, 180, 55)), hl(X, -2 * S, 2 * S)]

def bowl_dims(cx): return cx, 44.0
def perim(rx, ry): return math.pi * (3 * (rx + ry) - math.sqrt((3 * rx + ry) * (rx + 3 * ry)))

def b_(cx, th, **k):
    return [vl(0, 0, A), ring(cx, 44, cx, 44, th)]
def d_(cx, th, **k):
    return [vl(2 * cx, 0, A), ring(cx, 44, cx, 44, th)]
def p_(cx, th, **k):
    return [vl(0, X, -2 * S), ring(cx, 44, cx, 44, th)]
def g_(cx, th, **k):
    return [vl(2 * cx, X, -S), ring(cx, 44, cx, 44, th), res(arc(cx, -S, cx, 24, 0, -150))]
def j_(cx, **k):
    return [vl(0, X, -S), res(arc(-cx, -S, cx, 24, 0, -150)), [(0.0, X + 26.4)]]
def c_(cx, a, **k):
    return [res(arc(cx, 44, cx, 44, a, 360 - a))]
def s_(rx, ta, tb, **k):
    up = arc(rx, 66, rx, 22, ta, 270)
    lo = arc(rx, 22, rx, 22, 90, -(180 - tb))
    return [res(up), res(lo)]
def y_(w, qi, **k):
    right = res(line((w, X), (0.3 * w, -S * 2)))
    Q = right[qi]
    return [right, res(line((0, X), Q))]
def w_(a, **k):
    return [res(line((0, X), (a, 0))), res(line((a, 0), (2 * a, X))),
            res(line((2 * a, X), (3 * a, 0))), res(line((3 * a, 0), (4 * a, X)))]
def z_(w, **k):
    return [hl(X, 0, w), res(line((w, X), (0, 0))), hl(0, 0, w)]
def k_(w, **k):
    J = (S, 44.0)
    return [vl(0, 0, A), res(line(J, (J[0] + w, X))), res(line(J, (J[0] + w, 0)))]

def build(chains):
    dots = []
    for ch in chains:
        for p in ch:
            if all(math.dist(p, q) >= MIN_D for q in dots):
                dots.append(p)
    return dots

def cost(dots, ncomp=1):
    if not dots: return 1e9
    nn = []
    for i, a in enumerate(dots):
        nn.append(min(math.dist(a, b) for j, b in enumerate(dots) if j != i))
    c = sum(max(0, v - 18.8) ** 2 for v in nn) + 4 * sum(max(0, 17.3 - v) ** 2 for v in nn)
    # komponen bersambung (pautan <= 21 mm)
    par = list(range(len(dots)))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            if math.dist(dots[i], dots[j]) <= 21: par[f(i)] = f(j)
    comps = len({f(i) for i in range(len(dots))})
    return c + 1000 * abs(comps - ncomp)

def frange(a, b, st):
    v = a
    while v <= b + 1e-9:
        yield v; v += st

def ring_n(cx): return max(8, round(perim(cx, 44) / S))

GRID = {
    "n": (n_, {"w": list(frange(58, 84, 1))}),
    "h": (h_, {"w": list(frange(58, 84, 1))}),
    "m": (m_, {"w": list(frange(46, 70, 1)), "a1": list(range(10, 70, 6)), "a2": list(range(110, 170, 6))}),
    "r": (r_, {"w": list(frange(36, 62, 1))}),
    "l": (l_, {}),
    "t": (t_, {}),
    "f": (f_, {"w": list(frange(34, 60, 1))}),
    "b": (b_, {"cx": list(frange(34, 50, 1)), "th": list(range(0, 24, 2))}),
    "d": (d_, {"cx": list(frange(34, 50, 1)), "th": list(range(0, 24, 2))}),
    "p": (p_, {"cx": list(frange(34, 50, 1)), "th": list(range(0, 24, 2))}),
    "g": (g_, {"cx": list(frange(34, 50, 1)), "th": list(range(0, 24, 2))}),
    "j": (j_, {"cx": list(frange(24, 44, 1))}),
    "c": (c_, {"cx": list(frange(34, 50, 1)), "a": list(range(30, 56, 2))}),
    "s": (s_, {"rx": list(frange(20, 36, 1)), "ta": list(range(20, 50, 4)), "tb": list(range(20, 50, 4))}),
    "y": (y_, {"w": list(frange(64, 86, 1)), "qi": [3, 4, 5, 6]}),
    "w": (w_, {"a": list(frange(22, 40, 1))}),
    "z": (z_, {"w": list(frange(52, 80, 0.8))}),
    "k": (k_, {"w": list(frange(40, 60, 1))}),
}

_cache = {}
def huruf(ch):
    """Kembalikan (dots, kos) terbaik untuk huruf ch."""
    if ch in _cache: return _cache[ch]
    fn, grid = GRID[ch]
    names = list(grid)
    best = None
    for vals in itertools.product(*[grid[n] for n in names]):
        kw = dict(zip(names, vals))
        try:
            dots = build(fn(**kw))
        except Exception:
            continue
        c = cost(dots, 2 if ch == 'j' else 1)
        if best is None or c < best[0]: best = (c, dots, kw)
    _cache[ch] = best
    return best

if __name__ == "__main__":
    for ch in GRID:
        c, dots, kw = huruf(ch)
        print(ch, len(dots), round(c, 1), kw)
