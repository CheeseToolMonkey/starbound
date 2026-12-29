"""Did the last pass leave everything else alone? Compares two dumps of tools/census.py: blocks, people, enemies, things of the story, and what was added.
usage: python3 same.py <before> <after>"""
import collections, glob, json, os, pickle, sys
sys.path[:0] = ["/home/user/tools", "/home/user/story/build"]
import numpy as np
import anchors, tiles
from town import dims

anchors.real("x"); A, B = sys.argv[1:3]; bad = 0; kinds = collections.Counter(); total = 0; swaps = 0; W = 0
key = lambda e: json.dumps(e, sort_keys=True, ensure_ascii=False, default=str)
plain = lambda e: e[0] == "object" and "parameters" not in e[2]
for f in sorted(glob.glob("/tmp/census/%s/*.pkl" % A)):
    w = os.path.basename(f)[:-4]; a, b = pickle.load(open(f, "rb")), pickle.load(open("/tmp/census/%s/%s.pkl" % (B, w), "rb")); W += 1
    for l in ("fg", "bg"):
        same = np.array([b["mats"].index(m) if m in b["mats"] else -1 for m in a["mats"]])[a[l]] == b[l]
        if not same.all(): bad += 1; print(w, l, "differs in", int((~same).sum()), "cells")
    f1 = {(p, key(e)) for p, l in a["ents"].items() for e in l if not plain(e)}; f2 = {(p, key(e)) for p, l in b["ents"].items() for e in l if not plain(e)}
    if f1 != f2: bad += 1; print(w, "people, enemies or things of the story differ:", len(f1 - f2), len(f2 - f1), list(f1 ^ f2)[:2])
    o1 = collections.Counter((p, e[1]) for p, l in a["ents"].items() for e in l if plain(e)); o2 = collections.Counter((p, e[1]) for p, l in b["ents"].items() for e in l if plain(e))
    gone = o1 - o2; new = o2 - o1; at = {p: n for p, n in new}
    for p, n in gone:
        m = at.get(p)
        if m and m[:-1].rstrip("12") == n[:-1].rstrip("12") or m and m.rstrip("12") == n.rstrip("12"): swaps += 1; del new[(p, m)]
        else: bad += 1; print(w, "missing", n, p)
    for p, n in new: kinds[n] += 1; total += 1
for n in kinds:
    c = tiles.J(anchors.real(n)[0]); O = c.get("orientations") or [{}]
    why = [k for k in ("scripts", "interactAction", "inputNodes", "outputNodes") if c.get(k)] + (["container"] if c.get("objectType") == "container" else []) + (["solid"] if any(o.get("collision", "none") != "none" or o.get("collisionSpaces") for o in O) else []) + (["interactive"] if c.get("interactive") else [])
    if why: bad += 1; print("added", n, kinds[n], why)
print(W, "maps,", total, "pieces of", len(kinds), "kinds added,", swaps, "changed to another make,", bad, "problems")
