"""最后一遍：把长空段和空墙补成一小组一小组有来由的陈设（内容在 vignette_sets.py）。
已经摆好的东西一件不动，只往空处加；加的都没有碰撞、不能打开、不带脚本。
不靠近任务物件、有台词的人、出生点、门、升降梯和战斗区中央；同一屏里同一款不超过两件，同一组不在附近重复。"""
import collections, functools, re, zlib
import numpy as np
import anchors, decor, own, tiles
from town import dims, look, base, topc
import vignette_sets as sets

OWN = re.compile(r"(\*?)((?:%s)|feed)([12]?)$" % "|".join(sorted(decor.PIECES, key=len, reverse=True)))
SKIP = ("sfllight", "sfllift")
DOOR = re.compile(r"door|gate|hatch|portal|teleport|beacon|shiplock|exit", re.I)
SCREEN = 80, 45      # 2560 x 1440 下 4 倍的一屏；同一款不超过两件
# 地图用哪套陈设；chap.PLACE 里有的不用写
PLACE = dict(sflk17="dock", sflhuie="c1", sfldig="c1", sflfront="c1", sflloaf="c5", sflscales="c8", sflsupper="market")
# (x0, y0, x1, y1) 之内整块不碰
KEEP = dict(
    sflsupper=[(56, 128, 156, 140), (158, 134, 288, 146), (140, 103, 214, 110), (214, 111, 292, 116), (306, 114, 372, 124), (384, 104, 404, 122), (150, 96, 214, 107), (216, 120, 263, 144)],   # 夹具、检修机和拖爪走的路，佟婶身后的破口
    sflloaf=[(150, 50, 172, 66), (186, 30, 232, 90), (232, 50, 262, 100), (150, 66, 395, 150), (440, 64, 548, 150)],                        # 担架、护城河和桥、门楼里的机关
    sflscales=[(136, 57, 300, 66)])                                                               # 宴会厅的灯位
# 某一段换一套陈设：(x0, y0, x1, y1, 陈设名)
ZONE = dict(sflsupper=[(100, 90, 300, 103, "hold"), (206, 103, 420, 122, "hold")])
# 必须真的暗下来的地方：不加任何发光的陈设
DARK = dict(sflscales=[(136, 38, 302, 70)], sflloaf=[(0, 0, 548, 150)], sflsupper=[(300, 100, 410, 130)])
# 打架的地方也要补，但只放矮的、不发光的
LOW = dict(sflsupper=[(300, 100, 374, 124)], sflscales=[(366, 38, 497, 90)])
# 零重力战场没有走道
SOIL = set("dirt sand snow sflchalk sandstoneblock cobblestone moonrock".split())
SPACE = set("sflbelt sflorbit sflblock sflbreakout sfldefend sflfinal sflheir sflnighta sflnightb sflscalesout sflseven sflyard".split())


@functools.lru_cache(None)
def kind(n):
    M = tiles.mat(n); return M.kind if M else "block"


def grids(m):
    K = [kind(q[0]) if q else "none" for q in m.mats]
    return np.array([k not in ("platform", "none") for k in K])[m.fg], np.array([k == "platform" for k in K])[m.fg]


def runs(v):
    d = np.diff(np.concatenate(([0], np.asarray(v, np.int8), [0]))); return list(zip(np.nonzero(d == 1)[0].tolist(), np.nonzero(d == -1)[0].tolist()))


def paths(solid, plat):
    """floors as lists of (x, y); y is the cell the feet stand in, steps of one cell belong to the same path"""
    H, W = solid.shape; ok = np.zeros((H, W), bool); ok[1:-5] = solid[:-6] | plat[:-6]
    for j in range(5): ok[:-5] &= ~solid[j:H - 5 + j]
    ok[H - 5:] = False
    R = sorted((a, b, int(y)) for y in np.nonzero(ok.any(1))[0] for a, b in runs(ok[y])); by = collections.defaultdict(list)
    for r in R: by[(r[0], r[2])].append(r)
    used, out = set(), []
    for r in R:
        if r in used: continue
        L = []
        while r and r not in used:
            used.add(r); L += [(x, r[2]) for x in range(r[0], r[1])]
            r = next((q for dy in (1, -1) for q in by.get((r[1], r[2] + dy), []) if q not in used), None)
        if len(L) >= 16: out.append(L)
    return out


def reach(solid, start):
    """free space a body of 2 x 4 cells can get to from the start, doors and lifts taken as open"""
    from scipy.ndimage import label
    f = ~solid; b = f.copy()
    for j in range(4):
        for i in range(2): b &= np.pad(f, ((0, j), (0, i)))[j:, i:]
    L, _ = label(b); x, y = start; w = L[max(0, y - 6):y + 8, max(0, x - 6):x + 7]; w = w[w > 0]
    if not len(w): return b
    k = L == np.bincount(w).argmax(); k[:, 1:] |= k[:, :-1]; return k


def crowded(P, x, y, most=2):
    """would one more piece at x, y be the third of its look on some screen?"""
    Q = [(a, b) for a, b in P if abs(a - x) < SCREEN[0] and abs(b - y) < SCREEN[1]]
    if len(Q) < most: return False
    for a in {q[0] for q in Q} | {x}:
        for b in {q[1] for q in Q} | {y}:
            if a <= x < a + SCREEN[0] and b <= y < b + SCREEN[1] and sum(a <= p < a + SCREEN[0] and b <= q < b + SCREEN[1] for p, q in Q) >= most: return True
    return False


def parse(t):
    out = []
    for l in (t or "").strip().splitlines():
        a, f, w = (q.strip() for q in l.split("|")); out.append((a, [len(k) if set(k) == {"."} else k for k in f.split()], w.split()))
    return out


FURN = re.compile(r"\*?(desk|cab|cabl|shelf|table)[12]?\b")


class Fill:
    def __init__(s, m, world, place, lifts=(), tops=(), fights=(), arenas=()):
        s.m, s.world, s.place = m, world, place; s.H, s.W = m.fg.shape; s.rng = np.random.default_rng(zlib.crc32(world.encode()))
        s.solid, s.plat = grids(m); s.occ = np.zeros((s.H, s.W), bool); s.thing = s.occ.copy(); s.guard = s.occ.copy(); s.seen = collections.defaultdict(list)
        s.deck = np.zeros_like(s.plat)       # 天桥：连着二十四格以上的踏板，跳台和楼梯不算
        for y in np.nonzero(s.plat.any(1))[0]:
            for a, b in runs(s.plat[y]):
                if b - a >= 24: s.deck[y, a:b] = True
        s.used = collections.defaultdict(list); s.new = []; s.fights, s.arenas = list(fights), list(arenas); s.start = None
        s.bg = m.bg.copy(); s.tops = [(x, t, x + w, k) for k, x, t, w, *_ in tops]
        for y, x, free, c, _ in m.far: q = s.bg[y:y + free.shape[0], x:x + free.shape[1]]; q[free & (q == c)] = 0        # 街后面的假楼存盘前会拆掉
        s.soil = np.array([bool(q) and q[0] in SOIL for q in m.mats])[m.fg]
        s.rock = np.array([bool(q) and (q[0] in SOIL or q[0].endswith("bark")) for q in m.mats])[m.bg]
        s.glass = np.array([bool(q and re.search("glass|window", q[0])) for q in m.mats])[m.bg]
        for (x, y), l in list(m.ents.items()):
            for e in l:
                if e[0] == "playerstart": s.start = (x, y); s.keep(x - 6, y - 4, x + 7, y + 9)
                elif e[0] == "npc":
                    q = e[1].get("parameters", {}); r = 4 if q.get("scriptConfig", {}).get("dialogId") or q.get("scriptConfig", {}).get("uid") else 3
                    if e[1]["kind"] == "npc": s.keep(x - r, y - 4, x + r, y + 5)
                elif e[0] == "object":
                    a, b, c, d = dims(e[1]); a, b, c, d = x + a, y + b, x + c, y + d; s.box(s.occ, a, b, c, d)
                    if e[1].startswith(SKIP):
                        if e[1].startswith("sfllift"): s.keep(a - 2, b - 1, c + 2, d + 4)
                        continue
                    s.box(s.thing, a, b, c, d); s.seen[look(e[1])].append(((a + c) / 2, (b + d) / 2))
                    p = e[2].get("parameters", {})
                    if "uniqueId" in p or "sfl" in p: s.keep(a - 3, b - 1, c + 3, d + 3)
                    elif DOOR.search(e[1]): s.keep(a - 4, b - 1, c + 4, d + 2)
        for l in lifts: s.keep(l[0] - 3, l[2] - 1, l[0] + 11, l[3] + 8)
        for x, t, c, k in s.tops:
            if k != "flat": s.keep(x - 6, t, c + 6, t + max(10, (c - x) // 3))       # 坡顶、飞檐和圆顶上不放东西
        for q in list(KEEP.get(world, ())) + list(getattr(m, "keepout", ())): s.keep(*q)
        s.works = place in own.ONCE and world[:5] in ("sflms", "sflmo")       # 按职能搭好的城区：机器和结构是主角，补景少一半，不拿桌椅柜子填空

    def box(s, g, a, b, c, d): g[max(0, int(b)):max(0, int(d)), max(0, int(a)):max(0, int(c))] = True

    def keep(s, *q): s.box(s.guard, *q)

    def names(s, w, place):
        """the objects a word may stand for, first choice first"""
        out = []
        for q in w.split("/"):
            k = OWN.match(q)
            if q.startswith("x:"): out.append("sflx_%s_%s" % (place, q[2:])); continue
            if not k: out.append(q); continue
            star, pc, v = k.groups(); n = "sfld_%s_%s" % (place, pc)
            out += [n + v] if not star else sorted((n + t for t in ("", "1", "2") if n + t in anchors.NAME), key=lambda q: (len(s.seen[look(q)]) and sum(abs(a - s.at[0]) < 80 and abs(b - s.at[1]) < 40 for a, b in s.seen[look(q)]), s.rng.random()))
        return [q for q in out if q in anchors.NAME]

    def free(s, n, X, Y, hold, wall, hand=False):
        a, b, c, d = dims(n); a, b, c, d = X + a, Y + b, X + c, Y + d
        if a < 2 or b < 2 or c >= s.W - 2 or d >= s.H - 2: return None
        k = (slice(b, d), slice(a, c))
        if s.occ[k].any() or s.solid[k].any() or not hand and s.guard[k].any() or any(a < C and A < c and b < D and B < d for A, B, C, D in hold): return None
        if any(p[0] < c + 1 and p[2] > a - 1 and p[1] < d and p[3] > b for p in s.dark) and s.lit(n): return None
        o = anchors.orient(n)
        if not any(anchors.support(s.m, X, Y, q) is None for q in o[:1]): return None
        if wall:
            if not s.bg[k].all() or s.glass[k].any() or s.rock[k].any() or s.plat[k].any(): return None
        elif "top" not in o[0][0]:
            xs = [X + i for i, j in o[0][1] if j == min(q[1] for q in o[0][1])]
            if s.plat[k].any() or not (s.solid[b - 1, xs] | s.deck[b - 1, xs]).all() or "background" in o[0][0] and not s.bg[k].all(): return None
        if wall and any(abs(p - (a + c) / 2) < 14 and abs(q - (b + d) / 2) < 9 for p, q in s.seen[look(n)]) and not hand: return None
        if "_seat" in n and not hand and any(abs(p - (a + c) / 2) < 60 and abs(q - (b + d) / 2) < 5 for p, q in s.seen[look(n)]): return None      # 凳子每处只有一款：同一层隔开放
        if crowded(s.seen[look(n)] + [q[4] for q in s.plan if look(q[0]) == look(n)], (a + c) / 2, (b + d) / 2): return None
        return a, b, c, d

    def lit(s, n):
        c = tiles.J(anchors.real(n)[0]); l = c.get("lightColor") or c.get("lightColors") or [0]
        return bool(l if isinstance(l, dict) else any(l))

    def trial(s, g, x, y, end, place, low=False, flip=False):
        """plan a group with its left edge at x; returns (pieces, right edge) or None"""
        t, F, W = g; s.at = (x, y); s.plan = []; hold = []; q = x; want = 0; F = F[::-1] if flip else F
        for w in F:
            if isinstance(w, int): q += w; continue
            want += 1
            for n in s.names(w, place):
                a, b, c, d = dims(n)
                if low and (d - b > 5 or s.lit(n)): continue
                for sh in (0, 1, 2):
                    if q + sh + c - a > end: break
                    X, Y = q + sh - a, y - base(n); r = s.free(n, X, Y, hold, False)
                    if r: hold.append(r); s.plan.append((n, X, Y, look(n), ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), r)); q = r[2] + int(s.rng.random() < .3); break
                else: continue
                break
        done = len(s.plan)
        if want and done < min(want, 2) or want >= 4 and done < 3: return None
        right = max(q, x + 8 if not want else q); n0 = len(W)
        for i, w in enumerate(() if s.soil[y - 1, min(s.W - 1, x + 2)] else W[::-1] if flip else W):       # 树干和土坡上不挂东西
            k = re.match(r"(.+?)(?:@(\d+)|(\^))$", w); cx = x + (right - x) * (i + .5) / n0; s.wall(k, cx, y, place, hold)
        return s.plan, right, len(s.plan) - done

    def wall(s, k, cx, y, place, hold):
        for n in s.names(k[1], place):
            a, b, c, d = dims(n); X0 = round(cx - (c - a) / 2) - a
            if k[3]:
                top = next((v for v in range(y + 7, min(s.H - 2, y + 17)) if s.solid[v, int(cx)]), None)
                spots = [(X0 + e, top - topc(n)) for e in (0, 2, -2, 4, -4)] if top else []
            else: spots = [(X0 + e, y + int(k[2]) + h - min(b, 0)) for h in (0, 1, -1, 2) for e in (0, 1, -1, 3, -3)]
            for X, Y in spots:
                if Y + d < y + 4: continue
                r = s.free(n, X, Y, hold, not k[3])
                if r: hold.append(r); s.plan.append((n, X, Y, look(n), ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), r)); return True
        return False

    def hand(s, L):
        s.plan = []; s.at = (0, 0)
        for n, x, y in L:
            a, b, c, d = dims(n); X = x - a; wall = "background" in anchors.orient(n)[0][0]
            if y == "top": y = next(v for v in range(s.start[1] + 6, s.H) if s.solid[v, x]) - topc(n); Y = y
            else: Y = y - (min(b, 0) if wall else base(n))
            r = s.free(n, X, Y, [], wall, True)
            if r: s.commit([(n, X, Y, look(n), ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), r)])
            else: print("  no room for", n, x, y)

    def commit(s, plan):
        for n, X, Y, lk, c, r in plan:
            s.m.obj(X, Y, n, "right"); s.box(s.occ, *r); s.box(s.thing, *r); s.seen[lk].append(c); s.new.append((n, X, Y))

    def groups(s, x, y):
        p = s.place
        for a, b, c, d, q in ZONE.get(s.world, ()):
            if a <= x < c and b <= y < d: p = q
        own = sets.OWN.get(p, ""); th = [sets.THEME[t] for t in sets.TAGS.get(p, "").split()]
        return ("market" if p == "hold" else p), parse(own), [g for t in th for g in parse(t)], parse(sets.THEME["wild"]), parse(sets.THEME["roof"]), parse(sets.THEME["span"])

    def roof(s, x, y): return any(a - 1 <= x <= c and y == t for a, t, c, k in s.tops)

    def inside(s, x, y): return s.bg[y + 2:y + 8, max(0, x - 3):x + 12].mean() > .6

    def zone(s, x, y):
        if any(a <= x < c and b <= y < d for a, b, c, d in LOW.get(s.world, ())): return 3
        for k, L in ((2, s.arenas), (1, s.fights)):
            if any(a <= x < c and b - 2 <= y < d for a, b, c, d in L): return k
        return 0

    def order(s, G, x, y):
        """groups not seen nearby first"""
        out = []
        for i, L in enumerate(G):
            for g in L:
                near = sum(abs(a - x) < 100 and abs(b - y) < 44 for a, b in s.used[g[0]])
                if near: continue
                out.append((sum(abs(a - x) < 260 for a, b in s.used[g[0]]) + i * .6 + s.rng.random(), g[0], g))
        return [g for _, _, g in sorted(out, key=lambda t: t[:2])]

    def floor(s, L):
        ys = [q[1] for q in L]; busy = np.array([s.thing[y:y + 9, x].any() for x, y in L]); held = np.array([s.guard[y:y + 5, x] .any() for x, y in L])
        for a, b in runs(~(busy | held)):
            i = a + int(s.rng.integers(2, 5))
            if b - a < 9: continue
            while i < b - 6:
                x, y = L[i]; z = s.zone(x, y); e = i
                while e < b and L[e][1] == y: e += 1
                if e - i < 5: i = e; continue
                p, own, th, wild, tops, span = s.groups(x, y); soil, top, air = s.soil[y - 1, x], s.roof(x, y), s.deck[y - 1, x] and not s.inside(x, y)
                if s.works: own, th, wild, tops, span = ([g for g in q if not FURN.search(" ".join(map(str, g[1])))] or (q if q is own else []) for q in (own, th, wild, tops, span))
                G = s.order([tops] if top else [span] if air else [own, th] if not soil else [own, wild], x, y)
                end = L[min(e, b - (2 if e == b else 0)) - 1][0] + 1; best = None
                for g in G[:26]:
                    r = s.trial(g, x, y, end, p, low=z >= 2, flip=s.rng.random() < .5)
                    if not r: continue
                    k = len(r[0]) + .5 * r[2]
                    if best is None or k > best[0]: best = (k, r, g)
                    if k >= 4: break
                if best is None: i += 3; continue
                s.commit(best[1][0]); s.used[best[2][0]].append((x, y)); s.count[best[2][0]] += 1
                gap = s.rng.integers(*((4, 9), (9, 17), (16, 28), (7, 13))[z]) if not (soil or top or air) else s.rng.integers(8, 16)
                if s.works: gap = gap * 3 + 10
                i += best[1][1] - x + int(gap)

    WALLS = [("墙", [], w.split()) for w in ("*pic@7 *flag@6", "*pics@7 *dial@8", "*ledge@7 *pics@8", "*sign@8", "*flag@6 *pic@7 *flag@6", "*pic@8", "*ledge@7 *pic@8", "*pics@8 *pics@6")]

    def walls(s, L):
        """long bare stretches of back wall over a floor that is already in use"""
        v = np.array([s.thing[y + 4:y + 14, x].any() or not s.bg[y + 5:y + 10, x].all() or s.solid[y + 1:y + 8, x].any() for x, y in L])
        for a, b in runs(~v):
            if b - a < 14: continue
            i = a + int(s.rng.integers(3, 6))
            while i < b - 6:
                x, y = L[i]; p = s.groups(x, y)[0]; z = s.zone(x, y); s.at = (x, y)
                for j in s.rng.permutation(len(s.WALLS)):
                    r = s.trial((None, [], s.WALLS[j][2]), x, y, x + 12, p)
                    if r and r[2]: s.commit(r[0]); break
                i += int(s.rng.integers(*((16, 24), (22, 34), (30, 44), (16, 24))[z])) * (3 if s.works else 1)

    def run(s):
        s.dark = DARK.get(s.world, []); s.count = collections.Counter(); ok = reach(s.solid, s.start) if s.start else ~s.solid
        P = [L for L in paths(s.solid, s.plat) if np.mean([ok[y, x] for x, y in L[::4]]) > .3]
        s.moved = shafts(s); s.hand(sets.HAND.get(s.world, ()))
        for L in P: s.floor(L)
        for L in P: s.walls(L)
        return s


def unrepeat(m, place, keep=()):
    """a third piece of one look on a screen becomes another make of the same size; nothing else of the map changes"""
    seen = collections.defaultdict(list); n_ = 0
    P = [(x, y, e) for (x, y), l in sorted(m.ents.items()) for e in l if e[0] == "object" and e[1].startswith("sfld_")]
    at = lambda x, y, n: (x + (dims(n)[0] + dims(n)[2]) / 2, y + (dims(n)[1] + dims(n)[3]) / 2)
    for x, y, e in P: seen[look(e[1])].append(at(x, y, e[1]))
    for x, y, e in P:
        n = e[1]; k = re.match(r"(sfld_\w+?_(?:%s))([12]?)$" % "|".join(sorted(decor.PIECES, key=len, reverse=True)), n)
        if not k or "parameters" in e[2] or (x, y) in keep: continue
        c = at(x, y, n); rest = list(seen[look(n)]); rest.remove(c)
        # 同一层上挨着的一对也换开，三款都用过就换成离得最远的那款；灯和栅栏本来就成排
        near = lambda L: min((abs(a - c[0]) for a, b in L if abs(b - c[1]) < 4), default=999)
        pair = not re.search("_(lamp|hang|div)", k[1]) and near(rest) < 40; far = near(rest)
        if not crowded(rest, *c) and not pair: continue
        for q in sorted((k[1] + v for v in ("", "1", "2") if k[1] + v != n and k[1] + v in anchors.NAME), key=lambda q: (-min(near(seen[look(q)]), 40), len(seen[look(q)]))):
            if dims(q) == dims(n) and [o[:2] for o in anchors.orient(q)] == [o[:2] for o in anchors.orient(n)] and not crowded(seen[look(q)], *c) and (not pair or near(seen[look(q)]) > far):
                seen[look(n)].remove(c); seen[look(q)].append(c); e[1] = q; n_ += 1; break
    return n_


def shafts(s):
    """原有的摆设有几件伸进了升降道：挪到旁边最近的空位，任务物件和彩窗不动"""
    L = []; n = 0
    for (x, y), l in s.m.ents.items():
        for e in l:
            if e[0] == "object" and e[1].startswith("sfllift"): a, _, c, _ = dims(e[1]); L.append((x + a, y, x + c, y + int(e[1].split("_")[-1])))
    for (x, y), l in list(s.m.ents.items()):
        for e in list(l):
            if e[0] != "object" or "parameters" in e[2] or e[1].startswith(("sfllight", "sfllift", "sflglass")): continue
            a, b, c, d = dims(e[1]); hit = lambda X: any(X + a < q[2] and X + c > q[0] and y + b < q[3] and y + d > q[1] for q in L)
            if not hit(x): continue
            o = [q[0] for q in anchors.orient(e[1])[:1]][0]; s.plan = []; g, s.guard = s.guard, np.zeros_like(s.guard)
            X = next((x + k * t for k in range(1, 40) for t in (1, -1) if not hit(x + k * t) and s.free(e[1], x + k * t, y, [], "background" in o)), None); s.guard = g
            if X is None: continue
            l.remove(e); s.m.ents.setdefault((X, y), []).append(e); s.box(s.occ, X + a, y + b, X + c, y + d); s.box(s.thing, X + a, y + b, X + c, y + d); n += 1
    for k in [k for k, l in s.m.ents.items() if not l]: del s.m.ents[k]
    return n


def moves(m, world):
    for n, x, y, X, Y, *q in sets.MOVE.get(world, ()):
        l = m.ents.get((x, y), []); e = next((e for e in l if e[0] == "object" and e[1] == n), None)
        if e is None: print("  nothing to move", n, x, y); continue
        l.remove(e); e[1] = q[0] if q else n; m.ents.setdefault((X, Y), []).append(e)
        if not l: del m.ents[(x, y)]


def cubes(m, place):
    """奥法秘境的“巨型抽象方块”是画好的成品，但黑白大方格看上去就是缺图：换成本地点等尺寸（5 x 4 格）的桌子或矮栏"""
    n = 0; seen = collections.defaultdict(list)
    for (x, y), l in m.ents.items():
        for e in l:
            if e[0] == "object" and e[1].startswith("sfld_"): seen[look(e[1])].append((x + 2.5, y + 2))
    C = [q for q in ("sfld_%s_%s%s" % (place, k, v) for v in ("", "1", "2") for k in ("table", "div")) if q in anchors.NAME and dims(q) == (0, 0, 5, 4)]
    for (x, y), l in sorted(m.ents.items()):
        for e in list(l):
            if e[0] != "object" or e[1] != sets.CUBE or "parameters" in e[2]: continue
            X = x + dims(e[1])[0]; c = X + 2.5, y + 2
            near = lambda q: min((abs(a - c[0]) + abs(b - c[1]) for a, b in seen[look(q)]), default=999)
            q = next((q for q in sorted(C, key=near, reverse=True) if any(anchors.support(m, X, y, o) is None for o in anchors.orient(q))), None)
            l.remove(e); n += 1
            if not l: del m.ents[(x, y)]
            if q: m.ents.setdefault((X, y), []).append(["object", q, dict(e[2])]); seen[look(q)].append(c)
            else: print("  cube taken away", x, y)
    return n


def posts(s):
    """夜市上空的两块灯龙招牌原来悬在半空：加两根立柱，落到下面的屋顶或天桥上。只补背墙，招牌本身不动"""
    n = 0
    if not s.m.far: return n
    rib = s.m.mid(s.m.far[0][4][0])
    for (x, y), l in s.m.ents.items():
        if not any(e[0] == "object" and e[1] == "sflx_market_dragon" for e in l): continue
        for a in (x + 2, x + 14):
            b = y - 1
            while b > 1 and not (s.solid[b, a:a + 2] | s.plat[b, a:a + 2]).any():
                k = s.bg[b, a:a + 2] == 0; s.m.bg[b, a:a + 2][k] = rib; n += int(k.sum()); b -= 1
    return n


def rects(ev):
    """places of a scene where enemies appear, and the halls of the bosses"""
    F, A = [], []
    for e in ev:
        r = (e.get("when") or {}).get("enter")
        if not r or len(r) != 4: continue
        if e.get("id") == "bossin": A.append(r)
        elif any("type" in a or "spawn" in a for a in e.get("act", ())) and r[2] - r[0] < 260: F.append(r)
    return F, A


def run(m, world, place=None, s=None, ev=()):
    if world in SPACE or world == "sflmemfour": return       # 第五章的记忆是七间一样的屋子，差别就是线索
    anchors.real("x"); place = PLACE.get(world) or place
    if not place: return
    moves(m, world); w = cubes(m, place); n = unrepeat(m, place, {q[3:5] for q in sets.MOVE.get(world, ())}); F, A = rects(ev); f = Fill(m, world, place, getattr(s, "lifts", ()), getattr(s, "tops", ()), F, A).run(); k = len(f.new); world == "sflmsmarket" and posts(f)
    before = {id(e) for l in m.ents.values() for e in l}; bad = anchors.check(m, world, prune=True, quiet=True); lost = len(before) - len({id(e) for l in m.ents.values() for e in l})
    print("  scenes", world, "%d groups of %d kinds, %d pieces, %d makes changed, %d moved out of lifts, %d cubes replaced, %d refused" % (sum(f.count.values()), len(f.count), k, n, f.moved, w, lost)); return bad
