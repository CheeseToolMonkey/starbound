"""Did the last pass leave everything else alone? Compares two dumps of tools/census.py: blocks, people, enemies, things of the story, and what was added.
usage: python3 same.py <before> <after>      exit code 1 if anything else changed"""
import collections, glob, json, os, pickle, re, sys
sys.path[:0] = ["/home/user/tools", "/home/user/story/build"]
import numpy as np
import anchors, decor, tiles
from town import dims
from vignette_sets import MOVE, CUBE

anchors.real("x"); A, B = sys.argv[1:3]; bad = 0; kinds = collections.Counter(); total = 0; swaps = 0; W = 0; cubes = 0
key = lambda e: json.dumps(e, sort_keys=True, ensure_ascii=False, default=str)
MAKE = re.compile(r"(sfld_[a-z0-9]+_(?:%s))[12]?" % "|".join(sorted(decor.PIECES, key=len, reverse=True)))
make = lambda n: (MAKE.fullmatch(n) or [None, None])[1]       # a set's three makes of one piece may stand in for each other, nothing else
POSTS = {"sflmsmarket": "the posts of the two dragon signs"}
plain = lambda e: e[0] == "object" and "parameters" not in e[2]
for f in sorted(glob.glob("/tmp/census/%s/*.pkl" % A)):
    w = os.path.basename(f)[:-4]; a, b = pickle.load(open(f, "rb")), pickle.load(open("/tmp/census/%s/%s.pkl" % (B, w), "rb")); W += 1
    for l in ("fg", "bg"):
        same = np.array([b["mats"].index(m) if m in b["mats"] else -1 for m in a["mats"]])[a[l]] == b[l]
        put = ~same & (b[l] > 0) & (a[l] == 0)
        if l == "bg" and w in POSTS and (put | same).all(): print(w, "back wall added in", int(put.sum()), "empty cells:", POSTS[w])
        elif not same.all(): bad += 1; print(w, l, "differs in", int((~same).sum()), "cells")
    f1 = {(p, key(e)) for p, l in a["ents"].items() for e in l if not plain(e)}; f2 = {(p, key(e)) for p, l in b["ents"].items() for e in l if not plain(e)}
    if f1 != f2: bad += 1; print(w, "people, enemies or things of the story differ:", len(f1 - f2), len(f2 - f1), list(f1 ^ f2)[:2])
    o1 = collections.Counter((p, e[1]) for p, l in a["ents"].items() for e in l if plain(e)); o2 = collections.Counter((p, e[1]) for p, l in b["ents"].items() for e in l if plain(e))
    gone = o1 - o2; new = o2 - o1; at = {p: n for p, n in new}
    for n, x, y, X, Y, *q in MOVE.get(w, ()):
        t = q[0] if q else n
        if gone[((x, y), n)] and new[((X, Y), t)]: del gone[((x, y), n)], new[((X, Y), t)]; print(w, "moved by the list:", n, (x, y), "->", t, (X, Y))
    for (x, y), n in list(gone):
        t = next((q for q in new if q[0] == (x + dims(n)[0], y) and re.fullmatch(r"sfld_[a-z0-9]+_(table|div)[12]?", q[1])), None) if n == CUBE else None
        if t: del gone[((x, y), n)], new[t]; cubes += 1
    lift = [(x + dims(e[1])[0], y, x + dims(e[1])[2], y + int(e[1].split("_")[-1])) for (x, y), l in a["ents"].items() for e in l if e[0] == "object" and e[1].startswith("sfllift")]
    def inside(n, x, y): q = dims(n); return any(x + q[0] < L[2] and x + q[2] > L[0] and y + q[1] < L[3] and y + q[3] > L[1] for L in lift)
    for (x, y), n in list(gone):
        t = next((q for q in new if q[1] == n and q[0][1] == y and abs(q[0][0] - x) < 40 and not inside(n, *q[0])), None) if inside(n, x, y) else None
        if t: del gone[((x, y), n)], new[t]; print(w, "moved out of a lift:", n, (x, y), "->", t[0])
    for p, n in gone:
        m = at.get(p)
        if m and make(m) and make(m) == make(n): swaps += 1; del new[(p, m)]
        else: bad += 1; print(w, "missing", n, p)
    for p, n in new: kinds[n] += 1; total += 1
for n in kinds:
    c = tiles.J(anchors.real(n)[0]); O = c.get("orientations") or [{}]
    why = [k for k in ("scripts", "interactAction", "inputNodes", "outputNodes") if c.get(k)] + (["container"] if c.get("objectType") == "container" else []) + (["solid"] if any(o.get("collision", "none") != "none" or o.get("collisionSpaces") for o in O) else []) + (["interactive"] if c.get("interactive") else [])
    if why: bad += 1; print("added", n, kinds[n], why)
print(W, "maps,", total, "pieces of", len(kinds), "kinds added,", swaps, "changed to another make,", cubes, "cubes replaced,", bad, "problems")
sys.exit(1 if bad else 0)
