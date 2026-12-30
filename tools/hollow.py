"""How hollow does a district look to somebody who walks through it? Works on the dumps of tools/census.py.
usage: python3 hollow.py <label> [label2] [world ...] [-v]
The camera is the one of the game: 80 x 45 cells, the player in the middle, feet 20 cells above the lower edge. Only what is above the feet is judged (80 x 25 cells).
A cell counts as empty when no object covers it and the block there is the same as all its neighbours. Lights, lifts and the painted far view count as nothing.
  road     longest stretch of the main road (gate to gate) without any object up to 14 cells above the floor
  hole     share of the screen that is one single empty rectangle: middle value and worst screen on the main road
  blank    screens whose largest empty rectangle is 40% of the screen or more: on the main road, and on all floors a player can get to
  things   share of the screen covered by objects, middle value on the main road"""
import glob, os, pickle, sys
from concurrent.futures import ProcessPoolExecutor
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "/home/user/tools", "/home/user/story/build"]
import numpy as np
from town import dims
from vignette import grids, paths, reach

KEYS = "engine dock forge homes market races garden cathedral farm academy archive bridge".split(); W_ = {k: "sflmorningstar" if k == "dock" else "sflms" + k for k in KEYS}
SW, SH, STEP = 80, 25, 10


def runs(v):
    d = np.diff(np.concatenate(([0], np.asarray(v, np.int8), [0]))); return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))


def rect(e):
    """largest all-true rectangle"""
    h = np.zeros(e.shape[1] + 1, int); best = (0, 0, 0, 0, 0)
    for r, row in enumerate(e):
        h[:-1] = np.where(row, h[:-1] + 1, 0); st = []
        for i, v in enumerate(h):
            j = i
            while st and st[-1][1] >= v:
                j, u = st.pop()
                if u * (i - j) > best[0]: best = (u * (i - j), j, r - u + 1, i - j, u)
            st.append((j, v))
    return best


def one(a):
    lab, k = a; m = pickle.load(open("/tmp/census/%s/%s.pkl" % (lab, W_[k]), "rb")); fg, bg = m["fg"], m["bg"]; H, W = fg.shape
    obj = np.zeros((H, W), bool); gate = {}; start = None
    for (x, y), l in m["ents"].items():
        for e in l:
            if e[0] == "playerstart": start = (x, y)
            if e[0] != "object" or e[1].startswith(("sfllight", "sfllift")): continue
            a, b, c, d = dims(e[1]); obj[max(0, y + b):y + d, max(0, x + a):x + c] = True; u = e[2].get("parameters", {}).get("uniqueId")
            if u in ("ark_gate_l", "ark_gate_r"): gate[u[-1]] = (x, y)
    v = np.where(fg > 0, fg + 1000, bg); same = np.ones((H, W), bool)
    for ax in (0, 1):
        for d in (-1, 1): same &= np.roll(v, d, ax) == v
    empty = same & ~obj; Y = gate["l"][1]; x0, x1 = gate["l"][0], gate["r"][0]
    low = ~obj[Y:Y + 14, x0:x1].any(0); G = sorted(((b - a, a + x0) for a, b in runs(low)), reverse=True)

    def screen(x, y):
        x = min(max(x, SW // 2), W - SW // 2); q = slice(y, min(H, y + SH)), slice(x - SW // 2, x + SW // 2); r = rect(empty[q]); return r[0] / (SW * SH), obj[q].mean(), (int(x - SW // 2 + r[1]), int(y + r[2]), r[3], r[4])
    M = [(x,) + screen(x, Y) for x in range(x0, x1 + 1, STEP)]
    g = type("M", (), m); solid, plat = grids(g); ok = reach(solid, start); A = []
    for L in paths(solid, plat):
        if np.mean([ok[y, x] for x, y in L[::4]]) > .3 and len(L) >= 16: A += [(x,) + screen(x, y) + (y,) for x, y in L[len(L) % STEP // 2::STEP]]
    h = np.array([q[1] for q in M])
    return dict(k=k, road=G[0][0], at=G[:4], hole=float(np.median(h)), worst=float(h.max()), wat=max(M, key=lambda q: q[1]), blank=int((h >= .4).sum()), n=len(M), ablank=sum(q[1] >= .4 for q in A), an=len(A), things=float(np.median([q[2] for q in M])), bad=sorted((q for q in A if q[1] >= .4), key=lambda q: -q[1]))


if __name__ == "__main__":
    A = [a for a in sys.argv[1:] if a != "-v"]; labs = [a for a in A if a not in KEYS]; ks = [a for a in A if a in KEYS] or KEYS
    with ProcessPoolExecutor(4) as p: R = list(p.map(one, [(l, k) for l in labs for k in ks]))
    for i, l in enumerate(labs):
        r = R[i * len(ks):(i + 1) * len(ks)]; print("%-10s road  hole mid/worst  blank main road   blank all floors   things   (%s)" % ("", l))
        for q in r:
            print("%-10s %4d   %3d%% / %3d%%    %3d of %3d (%3d%%)   %4d of %4d (%3d%%)   %3d%%" % (q["k"], q["road"], q["hole"] * 100, q["worst"] * 100, q["blank"], q["n"], 100 * q["blank"] / q["n"], q["ablank"], q["an"], 100 * q["ablank"] / q["an"], q["things"] * 100))
            if "-v" in sys.argv: print("     gaps", q["at"], "worst screen", q["wat"][0], q["wat"][3]); print("     blank", [(b[0], b[4], "%d%%" % (100 * b[1]), b[3]) for b in q["bad"][:14]])
        n = lambda a: sum(q[a] for q in r); print("%-10s %4d                    %3d of %3d (%3d%%)   %4d of %4d (%3d%%)" % ("all", max(q["road"] for q in r), n("blank"), n("n"), 100 * n("blank") / n("n"), n("ablank"), n("an"), 100 * n("ablank") / n("an")))
