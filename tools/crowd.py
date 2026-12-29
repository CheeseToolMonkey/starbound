"""Is a map getting crowded, and does it repeat itself on one screen? Compares two dumps of tools/census.py window by window.
usage: python3 crowd.py <before> <after> [80x45] [world ...] [-v]
80 x 45 cells is what a 2560 x 1440 screen shows at 4x zoom. The windows slide by a quarter of a screen over every floor a player can get to.
Lights and people do not count. Two makes that look alike count as one (town.look).
  pieces   things on a screen, middle value and the fullest twentieth
  3+ / 4+  share of the screens that show one look three / four times or more
  most     the highest count of one look on a screen
  mine     the highest count of one look among the pieces that were added
-v lists the worst screens and the looks that were added most"""
import collections, glob, os, pickle, sys
sys.path[:0] = ["/home/user/tools", "/home/user/story/build"]
import numpy as np
from town import dims, look
from vignette import SPACE, grids, paths, reach

A = [a for a in sys.argv[1:] if a != "-v"]; size = next((a for a in A if a[0].isdigit()), "80x45"); A = [a for a in A if a != size]
OLD, NEW, WANT = A[0], A[1], A[2:]; SW, SH = map(int, size.split("x"))


def things(m):
    out = []
    for (x, y), l in m["ents"].items():
        for e in l:
            if e[0] != "object" or e[1].startswith(("sfllight", "sfllift")): continue
            a, b, c, d = dims(e[1]); out.append((look(e[1]), x + (a + c) / 2, y + (b + d) / 2, (x, y, e[1])))
    return out


def one(w):
    a, b = (pickle.load(open("/tmp/census/%s/%s.pkl" % (l, w), "rb")) for l in (OLD, NEW)); M = type("M", (), b); solid, plat = grids(M)
    s = next((k for k, l in b["ents"].items() for e in l if e[0] == "playerstart"), None); ok = reach(solid, s) if s else ~solid
    win = sorted({(x // (SW // 4) * (SW // 4), y // (SH // 4) * (SH // 4)) for L in paths(solid, plat) if np.mean([ok[y, x] for x, y in L[::4]]) > .3 for x, y in L[::5]})
    T = [things(a), things(b)]; had = {t[3] for t in T[0]}; T.append([t for t in T[1] if t[3] not in had]); R = []
    G = [(np.array([t[0] for t in t_] or [""]), np.array([t[1] for t in t_] or [-999]), np.array([t[2] for t in t_] or [-999])) for t_ in T]
    for x, y in win:
        x0, y0 = x - SW // 2, y - SH // 3; q = []
        for n, X, Y in G:
            k = (X >= x0) & (X < x0 + SW) & (Y >= y0) & (Y < y0 + SH); c = collections.Counter(n[k].tolist()); q.append((int(k.sum()), *(c.most_common(1)[0][::-1] if c else (0, ""))))
        R.append((q, (x0, y0)))
    return w, R, collections.Counter(t[0] for t in T[2])


def line(R, i):
    P = [q[i][0] for q, _ in R]; C = np.array([q[i][1] for q, _ in R]); return "%4d %4d  %3d%% %3d%%  %3d" % (np.median(P), np.percentile(P, 95), 100 * (C >= 3).mean(), 100 * (C >= 4).mean(), C.max())


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    W = [os.path.basename(f)[:-4] for f in sorted(glob.glob("/tmp/census/%s/*.pkl" % NEW))]; W = [w for w in W if w not in SPACE and (w in WANT or not WANT)]; allR = []; kinds = collections.Counter()
    print("%-16s %-7s pieces 95%%    3+   4+  most   mine" % (size, "screens"))
    with ProcessPoolExecutor(3) as p:
        for w, R, k in p.map(one, W):
            allR += [(q, (w, *at)) for q, at in R]; kinds += k; print("%-16s %5d   %s\n%-24s%s  %4d" % (w, len(R), line(R, 0), "", line(R, 1), max(q[2][1] for q, _ in R)))
    print("%-16s %5d   %s\n%-24s%s  %4d" % ("all", len(allR), line(allR, 0), "", line(allR, 1), max(q[2][1] for q, _ in allR)))
    worse = [r for r in allR if r[0][1][1] > max(2, r[0][0][1])]; better = [r for r in allR if r[0][1][1] < r[0][0][1] and r[0][0][1] > 2]
    print("screens whose highest repeat went up to 3+:", len(worse), " went down from 3+:", len(better))
    if "-v" in sys.argv:
        def show(t, L):
            print(t)
            for q, at in L: print("  %-14s %5d,%4d  before %3d pieces, most %d %-26s after %3d pieces, most %d %-26s added most %d %s" % (*at, *q[0], *q[1], q[2][1], q[2][2]))
        def far(L, n):
            out = []
            for r in L:
                if not any(r[1][0] == o[1][0] and abs(r[1][1] - o[1][1]) < SW and abs(r[1][2] - o[1][2]) < SH for o in out): out.append(r)
                if len(out) == n: break
            return out
        show("most repeats:", far(sorted(allR, key=lambda r: -r[0][1][1]), 12)); show("got worse:", far(sorted(worse, key=lambda r: -(r[0][1][1] - r[0][0][1])), 12))
        show("fullest:", far(sorted(allR, key=lambda r: -r[0][1][0]), 8)); show("most added:", far(sorted(allR, key=lambda r: -r[0][2][0]), 8)); print("added most:", kinds.most_common(25))
