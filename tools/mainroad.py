"""The main road of the Morning Star, on foot: from the stern to the bow through the gates between the districts, on finished maps (tools/census.py).
usage (in story/build): python3 ../../tools/mainroad.py <label> [<label of the maps before>]
For every district: where one arrives, both gates, the start, the portal; the shortest way between the gates in steps, there and back,
with a body of 2 x 4 cells that jumps 5 cells, without lifts, movement tech or the portal's menu; every gate must lead to the gate that leads back."""
import glob, os, pickle, sys
from collections import deque
from concurrent.futures import ProcessPoolExecutor
sys.path[:0] = [os.getcwd(), os.path.dirname(os.path.abspath(__file__))]
KEYS = "engine dock forge homes market races garden cathedral farm academy archive bridge".split()
WORLD = {k: "sflmorningstar" if k == "dock" else "sflms" + k for k in KEYS}


def read(a):
    import walk
    label, k = a; m = pickle.load(open("/tmp/census/%s/%s.pkl" % (label, WORLD[k]), "rb")); M = type("M", (), m); g, start = {}, None
    for (x, y), l in m["ents"].items():
        for e in l:
            if e[0] == "playerstart": start = (x, y)
            if e[0] == "object" and e[2].get("parameters", {}).get("uniqueId") in ("ark_gate_l", "ark_gate_r", "ark_portal"):
                p = e[2]["parameters"]; g[p["uniqueId"][4:]] = (x + (5 if "gate" in p["uniqueId"] else 18), y, p.get("sfl", {}).get("warp"))
    l, r = g["gate_l"], g["gate_r"]; st, G, stand, F = walk.explore(M, (l[0], l[1])); cell = {n: walk.settle(stand, F, q) for n, q in (("l", l), ("r", r), ("portal", g["portal"]), ("start", start))}

    def dist(a):
        d = {cell[a]: 0}; q = deque([cell[a]])
        while q:
            n = q.popleft()
            for b in sorted(G.get(n, ()), key=lambda b: abs(b[0] - n[0])):
                c = d[n] + max(1, abs(b[0] - n[0]))
                if b not in d or c < d[b]: d[b] = c; q.append(b)
        return d
    A, B = dist("l"), dist("r"); W = m["w"]
    return k, dict(W=W, l=l, r=r, start=start, portal=g["portal"], there=A.get(cell["r"]), back=B.get(cell["l"]), from_l={n: A.get(c) for n, c in cell.items()}, from_r={n: B.get(c) for n, c in cell.items()}, fits={n: bool(c and abs(c[0] - q[0]) <= 2 and abs(c[1] - q[1]) <= 3) for (n, c), q in zip(cell.items(), (l, r, g["portal"], start))})


def tour(label):
    with ProcessPoolExecutor(4) as p: R = dict(p.map(read, [(label, k) for k in KEYS]))
    bad = 0; tot = [0, 0]
    for i, k in enumerate(KEYS):
        q = R[k]; ok = q["there"] and q["back"] and all(q["from_l"].values()) is not None and None not in q["from_l"].values() and None not in q["from_r"].values() and all(q["fits"].values()); bad += not ok
        tot[0] += q["there"] or 0; tot[1] += q["back"] or 0
        print("%-10s width %d  gates %4d %4d  start %4d  portal %4d  there %5s back %5s  %s" % (k, q["W"], q["l"][0], q["r"][0], q["start"][0], q["portal"][0], q["there"], q["back"], "ok" if ok else "BAD %s" % q))
    for a, b in zip(KEYS, KEYS[1:]):      # the pair of gates between two neighbours: each lands in front of the other
        for src, dst, s, d in ((a, b, "r", "l"), (b, a, "l", "r")):
            w = R[src][s][2] or ""; world, _, at = w.partition("="); x, y = map(float, at.split(".")) if at else (-99, -99); t = R[dst][d]
            ok = world == "InstanceWorld:" + WORLD[dst] and abs(x - t[0]) <= 16 and 0 <= y - t[1] <= 4; bad += not ok; print("  %-9s -> %-9s lands %s, gate back at %s  %s" % (src, dst, at, t[:2], "ok" if ok else "BAD " + w))
    print(label, "whole way: there", tot[0], "back", tot[1], "problems", bad); return tot, bad


if __name__ == "__main__":
    T = [tour(l) for l in sys.argv[1:3]]
    if len(T) > 1: print("shorter by %.0f%%" % (100 * (1 - T[0][0][0] / T[1][0][0])))
    sys.exit(bool(T[0][1]))
