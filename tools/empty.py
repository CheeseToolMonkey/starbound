"""Where is a map empty, and where does it repeat itself? Works on the dumps of tools/census.py.
usage: python3 empty.py <label> [world ...]            one line per map
       python3 empty.py <label> <label2> [world ...]   before and after
       -v also lists the longest empty stretches
Every floor a player can get to is followed as one path (steps of one cell are part of it, short ledges under 16 cells are left out).
  walk     cells of floor
  filled   share of the floor with an object on it or on the wall up to 12 cells above it (lights and people do not count)
  gap      longest stretch of floor with nothing at all; long = share of the floor that lies in stretches of 20 cells and more
  wall     longest stretch without anything on the back wall (4 to 14 cells above the floor)
  same     screens (54 x 30 cells) that show the same piece three times or more, and the highest count
  alone    floor pieces with nothing else within 7 cells"""
import collections, glob, os, pickle, sys
sys.path[:0] = ["/home/user/tools", "/home/user/story/build"]
import numpy as np
import tiles
from town import dims, look
from vignette import SPACE, grids, paths, reach

SKIP = ("sfllight", "sfllift")

def boxes(m):
    for (x, y), l in m["ents"].items():
        for e in l:
            if e[0] != "object" or e[1].startswith(SKIP): continue
            a, b, c, d = dims(e[1]); yield e[1], x + a, y + b, x + c, y + d, "parameters" in e[2]


def runs(v):
    d = np.diff(np.concatenate(([0], np.asarray(v, np.int8), [0]))); return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))


def measure(m, limit=None):
    H, W = m["fg"].shape; occ = np.zeros((H + 20, W), bool); B = list(boxes(m))
    for n, a, b, c, d, _ in B: occ[max(0, b):d, max(0, a):c] = True
    M = type("M", (), m); solid, plat = grids(M); start = next((k for k, l in m["ents"].items() for e in l if e[0] == "playerstart"), None)
    ok = reach(solid, start) if start else ~solid; P = [L for L in paths(solid, plat) if np.mean([ok[y, x] for x, y in L[::4]]) > .3]; r = dict(walk=0, filled=0, gap=0, long=0, wall=0, same=0, screens=0, most=0, alone=0, gaps=[])
    floor = collections.defaultdict(list)
    for i, (n, a, b, c, d, s) in enumerate(B): floor[b].append((a, c, i))
    xs = np.array([(a + c) / 2 for _, a, b, c, d, _ in B]); ys = np.array([(b + d) / 2 for _, a, b, c, d, _ in B]); names = np.array([look(q[0]) for q in B])
    for L in P:
        any_, wall = [], []
        for x, y in L:
            top = y + 12
            for q in range(y + 2, min(H, y + 12)):
                if solid[q, x]: top = q; break
            any_.append(occ[y:top, x].any()); wall.append(occ[y + 4:min(H, y + 14), x].any() or top - y < 7)
        r["walk"] += len(L); r["filled"] += sum(any_)
        for a, b in runs(~np.array(any_)):
            r["gap"] = max(r["gap"], b - a)
            if b - a >= 20: r["long"] += b - a; r["gaps"].append((int(b - a), L[a][0], L[a][1]))
        for a, b in runs(~np.array(wall)): r["wall"] = max(r["wall"], b - a)
        for i in range(0, max(1, len(L) - 20), 14):
            x, y = L[min(len(L) - 1, i + 27)]
            k = (abs(xs - x) < 27) & (abs(ys - y - 5) < 15)
            if not k.any(): continue
            c = np.unique(names[k], return_counts=True)[1].max(); r["screens"] += 1; r["same"] += c >= 3; r["most"] = max(r["most"], int(c))
        x0, x1, y0 = L[0][0], L[-1][0], L[0][1]
        for a, c, i in floor.get(y0, ()):
            if x0 <= a <= x1 and not occ[y0:y0 + 9, max(0, a - 7):a].any() and not occ[y0:y0 + 9, c:c + 7].any(): r["alone"] += 1
    r["gaps"].sort(reverse=True); return r


def line(r): return "%6d  %3d%%  %4d  %3d%%  %4d  %3d%% (%d)  %4d" % (r["walk"], 100 * r["filled"] / max(1, r["walk"]), r["gap"], 100 * r["long"] / max(1, r["walk"]), r["wall"], 100 * r["same"] / max(1, r["screens"]), r["most"], r["alone"])


def one(f): return os.path.basename(f)[:-4], measure(pickle.load(open(f, "rb")))


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    args = [a for a in sys.argv[1:] if a != "-v"]; labels = [a for a in args if os.path.isdir("/tmp/census/" + a)]; want = [a for a in args if a not in labels]
    R = {}
    with ProcessPoolExecutor(3) as p:
        for l in labels: R[l] = dict(p.map(one, [f for f in sorted(glob.glob("/tmp/census/%s/*.pkl" % l)) if (os.path.basename(f)[:-4] in want or not want) and os.path.basename(f)[:-4] not in SPACE]))
    print("%-16s %-6s   walk filled  gap  long  wall  same (most) alone" % ("map", ""))
    for w in R[labels[0]]:
        for l in labels:
            if w in R[l]:
                r = R[l][w]; print("%-16s %-6s %s" % (w, l, line(r)))
                if "-v" in sys.argv: print("      ", " ".join("%d@%d,%d" % g for g in r["gaps"][:12]))
    for l in labels:
        T = R[l].values(); W = sum(r["walk"] for r in T); print("%-16s %-6s %6d  %3d%%        %3d%%        %3d%%       %4d" % ("all", l, W, 100 * sum(r["filled"] for r in T) / W, 100 * sum(r["long"] for r in T) / W, 100 * sum(r["same"] for r in T) / max(1, sum(r["screens"] for r in T)), sum(r["alone"] for r in T)))
