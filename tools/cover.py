"""How full are the houses? Share of the clear room area covered by furniture, wall pieces and lamps, per house shape.
usage: python3 cover.py [district ...]   (default: homes market)"""
import collections, contextlib, io, sys
sys.path.insert(0, "/home/user/story/build")
import numpy as np
import ms, town

log = []
section, house = town.Town.section, town.Town.house


def logged_section(s, x, y, d, *a, **k):
    log.append((d["id"], x, y, d["width"], d["height"]))
    return section(s, x, y, d, *a, **k)


def logged_house(s, x, y, w, kinds, fh=9, *a, **k):
    top = house(s, x, y, w, kinds, fh, *a, **k)
    log.append(("house", x, y, w, (top or y + fh * len(kinds)) - y - 2))
    return top


town.Town.section, town.Town.house = logged_section, logged_house
for name in sys.argv[1:] or ["homes", "market"]:
    log.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        s = ms.D[name]()
        ms.finish(s)
    objects = [(x, y, e[1]) for (x, y), l in s.m.ents.items() for e in l if e[0] == "object" and not e[1].startswith("sfllight")]
    used = np.zeros((s.H, s.W), bool)
    for x, y, n in objects:
        d = town.dims(n)
        used[y + d[1]:y + d[3], x + d[0]:x + d[2]] = True
    rows = collections.defaultdict(list)
    for shape, x, y, w, h in log:
        clear = s.m.fg[y:y + h, x + 2:x + w - 2] == 0
        share = (used[y:y + h, x + 2:x + w - 2] & clear).sum() / clear.sum()
        rows[shape].append((share, sum(x <= q < x + w and y <= r < y + h for q, r, _ in objects)))
    for shape, v in sorted(rows.items()):
        print("%-8s %-6s %3d houses  cover %2.0f%%  objects %2.0f" % (name, shape, len(v), 100 * np.mean([q[0] for q in v]), np.mean([q[1] for q in v])))
