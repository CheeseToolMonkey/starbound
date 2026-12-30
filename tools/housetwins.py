"""Do neighbouring houses share one build? Works on the dumps of tools/census.py and on the house boxes the map code registers.
usage: python3 housetwins.py boxes <label> [build folder]     collects the boxes of a tree into /tmp/census/<label>.houses.pkl
       python3 housetwins.py <label> [label2] [world ...] [-v]
Each house is reduced to its floors, stairs and walls (foreground blocks), scaled to 48 x 32. Two houses match when these overlap by 60% or more, straight or mirrored, with up to two steps of shift. Colours and furniture are left out on purpose.
  houses   boxes on the final map
  pairs    neighbours (centres within 160 cells across and 60 up) that match, of all neighbours
  largest  the biggest group of houses in the district that match each other
  builds   number of different builds"""
import os, pickle, sys
import numpy as np
KEYS = "engine dock forge homes market races garden cathedral farm academy archive bridge".split(); NAME = {k: "sflmorningstar" if k == "dock" else "sflms" + k for k in KEYS}


def boxes(label, build):
    sys.path[:0] = ["/home/user/iso/tools", build]
    import ms
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as p: r = dict(p.map(box, [k for k in KEYS if k in ms.D]))
    pickle.dump(r, open("/tmp/census/%s.houses.pkl" % label, "wb")); print({k: len(v) for k, v in r.items()})


def box(k):
    import ms, contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): s = ms.D[k]()
    return k, [tuple(int(v) for v in h) for h in s.houses]


def shape(fg, h):
    x, y, w, t = h; q = fg[y:y + t + 2, max(0, x):x + w] > 0; H, W = q.shape; out = np.zeros((32, 48), bool)
    if not H or not W: return out
    Y, X = np.nonzero(q); out[(Y * 32 // H), (X * 48 // W)] = True
    return out


def match(a, b):
    best = 0
    for c in (b, b[:, ::-1]):
        for dy in (-1, 0, 1):
            for dx in (-2, -1, 0, 1, 2):
                d = np.roll(np.roll(c, dy, 0), dx, 1); best = max(best, (a & d).sum() / max(1, (a | d).sum()))
    return best


def grow(a): return a | np.roll(a, 1, 1) | np.roll(a, 1, 0)


def one(label, k):
    m = pickle.load(open("/tmp/census/%s/%s.pkl" % (label, NAME[k]), "rb")); B = [h for h in pickle.load(open("/tmp/census/%s.houses.pkl" % label, "rb"))[k] if h[2] >= 20 and h[3] >= 10]; S = [grow(shape(m["fg"], h)) for h in B]; n = len(B); same = np.eye(n, dtype=bool); near = 0; P = []
    for i in range(n):
        for j in range(i):
            (a, b, w, t), (c, d, v, u) = B[i], B[j]; alike = .7 < w / v < 1.43 and .7 < t / u < 1.43 and match(S[i], S[j]) >= .6; same[i, j] = same[j, i] = alike
            if abs(a + w / 2 - c - v / 2) <= 160 and abs(b - d) <= 60: near += 1; alike and P.append((B[j], B[i]))
    left = set(range(n)); G = []
    while left: i = max(left, key=lambda q: sum(same[q, r] for r in left)); g = {r for r in left if same[i, r]}; G.append(len(g)); left -= g
    return k, n, len(P), near, max(G, default=0), len(G), P


if __name__ == "__main__":
    if sys.argv[1] == "boxes": boxes(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "../story/build")); sys.exit()
    A = [a for a in sys.argv[1:] if a != "-v"]; L = [a for a in A if os.path.isdir("/tmp/census/" + a)]; K = [a for a in A if a in KEYS] or KEYS
    for l in L:
        T = [0] * 5; print(l)
        for k in K:
            r = one(l, k); print("  %-10s houses %2d | pairs %3d of %3d | largest %2d | builds %2d" % r[:6]); T = [T[0] + r[1], T[1] + r[2], T[2] + r[3], max(T[3], r[4]), T[4] + r[5]]; "-v" in sys.argv and print("     ", r[6])
        print("  all        houses %2d | pairs %3d of %3d | largest %2d | builds %2d" % tuple(T))
