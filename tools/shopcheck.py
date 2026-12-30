"""Every shop and stall of the ship: is there a counter or a clerk a player can walk to, and a list of goods that can really be bought?
usage: python3 shopcheck.py <census label> [-v] [--md file]
Needs a finished build (story/out) and the dump of tools/census.py from the same build. For each entry of objects/sfl/shops/list.config:
  counter  the object is on the final map at that place, is no chest, opens the trade window and names a file that exists
  reach    a player without any tech can walk from the start to a spot within 4 cells of the counter
  clerk    stands on a floor, not in a wall, and that floor can be reached
  goods    3 or more items, all known (item files, or /tmp/items_game.json with names the running game confirmed), all with a price, none from a quest and none of the mod's own story items
  task     no quest object within the counter's own cells
Then it lists shop-like pieces that do not trade, so that a stall without goods cannot slip through."""
import collections, json, os, pickle, re, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "/home/user/iso/tools", "/home/user/iso/story/build"]
from town import dims
from vignette import grids, reach
A = [a for a in sys.argv[1:] if not a.startswith("-")]; LAB = A[0]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../story/out/StarforgedLegacy")
if not os.path.isdir(OUT): OUT = "/home/user/iso/story/out/StarforgedLegacy"
I = pickle.load(open("/tmp/items.pkl", "rb")); L = json.load(open(OUT + "/objects/sfl/shops/list.config")); L = L.get("shops", L) if isinstance(L, dict) else L; rows = list(L.values()) if isinstance(L, dict) else L
LOOKS = re.compile(r"stall|vend(?!er)|(?<!milk)cart(?!on)|store_|(?<!work)shop|sflstreet0[45]|kiosk|arcana_misc_ramen|merchant", re.I); GAME = set(json.load(open("/tmp/items_game.json"))) if os.path.exists("/tmp/items_game.json") else set(); fails = []; done = []; W = {}


def kind(n): import tiles; f = tiles.OBJS().get(n); return tiles.J(f[0]).get("objectType", "object") if f else "unknown"


def world(n):
    n = n if n.startswith("sfl") else "sflmorningstar" if n == "dock" else "sflms" + n
    if n not in W:
        m = pickle.load(open("/tmp/census/%s/%s.pkl" % (LAB, n), "rb")); g = type("M", (), m); solid, plat = grids(g); st = next(k for k, l in m["ents"].items() for e in l if e[0] == "playerstart"); W[n] = m, solid, plat, reach(solid, st)
    return W[n]


for r in rows:
    m, solid, plat, ok = world(r["world"]); x, y = r["at"]; why = []; a, b, c, d = r["box"]; H, Wd = solid.shape
    e = next((e for e in m["ents"].get((x, y), []) if e[0] == "object" and e[1] == r["obj"]), None); p = e and e[2].get("parameters", {})
    if not e: why.append("counter is gone")
    elif kind(e[1]) == "container": why.append("counter is a chest and only opens its slots")
    elif p.get("interactAction") != "OpenMerchantInterface": why.append("counter does not trade")
    elif not isinstance(p["interactData"], dict): why.append("goods must stand in the map itself, a path crashes the client")
    else:
        g = [q["item"] for q in p["interactData"]["items"]]
        if g != [q["item"] for q in json.load(open(OUT + "/objects/sfl/shops/%s.config" % r["id"]))["items"]]: why.append("clerk and counter sell different things")
        if len(g) < 3: why.append("only %d items" % len(g))
        for n in g:
            if n.startswith("sfl"): why.append("story item " + n)
            elif n not in I and n not in GAME: why.append("unknown item " + n)
            elif n in I and not I[n]["price"]: why.append("no price " + n)
    if not any(ok[v, u] for v in range(max(0, b - 4), min(H, d + 2)) for u in range(max(0, a - 4), min(Wd, c + 4))): why.append("cannot be reached")
    q = r.get("clerk")
    if q:
        u, v, t = q; v -= 3
        if not any(k[0] == u and abs(k[1] - v) < 5 and any(z[0] == "npc" and t in json.dumps(z) for z in l) for k, l in m["ents"].items()): why.append("clerk is gone")
        if not (solid[v - 1, u] or plat[v - 1, u]) or solid[v:v + 4, u].any(): why.append("clerk in the air or in a wall")
        if not any(ok[w, z] for w in range(v - 1, v + 2) for z in range(u - 3, u + 4)): why.append("clerk cannot be reached")
    for k, l in m["ents"].items():
        for z in l:
            if z[0] == "object" and "sfl" in z[2].get("parameters", {}) and a <= k[0] < c and b <= k[1] < d: why.append("covers quest object %s" % z[1])
    done.append((r, why)); why and fails.append((r["id"], r["name"], why))
C = collections.Counter(r["world"] for r in rows); print("shops", len(rows), "with clerk", sum("clerk" in r for r in rows), "themes", len({r["theme"] for r in rows}), "goods", sum(len(r["items"]) for r in rows), "different", len({i for r in rows for i in r["items"]})); print(dict(C)); print("failed", len(fails)); [print("  ", *f) for f in fails]
own = collections.Counter(); dumb = collections.defaultdict(list); SHIP = lambda k: "sflmorningstar" if k == "dock" else "sflms" + k; at = {(SHIP(r["world"]), *r["at"]) for r in rows}
import glob, shops
for f in sorted(glob.glob("/tmp/census/%s/sflm*.pkl" % LAB)):
    n = os.path.basename(f)[:-4]; m = world(n)[0] if any(SHIP(r["world"]) == n for r in rows) else pickle.load(open(f, "rb"))
    for (x, y), l in m["ents"].items():
        for e in l:
            if e[0] == "object" and LOOKS.search(e[1]) and (n, x, y) not in at: (own.update([e[1]]) if shops.NATIVE.search(e[1]) else dumb[e[1]].append((n, x, y)))
print("machines with their own goods", dict(own)); print("look like a shop but do not trade:"); [print("  ", k, v if "-v" in sys.argv else len(v)) for k, v in sorted(dumb.items())]
if "--md" in sys.argv:
    z = sys.argv[sys.argv.index("--md") + 1]; f = open(z, "w"); f.write("| 编号 | 店名 | 位置 | 柜台 | 店员 | 货品数 | 结果 |\n|---|---|---|---|---|---|---|\n")
    for r, why in done: f.write("| %s | %s | %s %d,%d | %s | %s | %d | %s |\n" % (r["id"], r["name"], r["world"], *r["at"], r["obj"], "有" if "clerk" in r else "自助", len(r["items"]), "通过" if not why else "；".join(why)))
sys.exit(bool(fails))
