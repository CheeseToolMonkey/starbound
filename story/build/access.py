"""0.16.6：能走的坡道、驱逐舰泊位、传送门地基、首尾环廊、值班房、货柜堆场。
全部在一个区的其他东西都放好之后才做，只改点名的几处，别处的陈设不会跟着变。"""
import json, os
import numpy as np
from PIL import Image, ImageDraw
from town import dims
import trades

D = "/objects/sfl/"
RAMP = "sflrampplatform"          # 看不见的走道面：垫在画好的斜坡和阳台下面，能站、能从下往上跳、按下能落
DUTY = (("sflduty1", 112, 40, "屏幕上每个亮点都是一艘等着进坞的船。调度员刚把驱逐舰旁的泊位划成了禁停区。"), ("sflduty2", 56, 32, "点火钥匙还在。十五号泊位那一栏，挂钩上只有一道干净的印子。"),
        ("sflduty3", 96, 56, "蓝绳牵引，红绳制动。两副吊钩的锁舌上都抹了新油。"), ("sflduty4", 48, 40, "钢索一圈圈排在卷筒上，最外一圈还沾着甲板上的金漆。"))
FREIGHT = ["sflfreight%02d" % i for i in range(1, 9)]
SHIP = "sfldestroyer"; SW, SH = 288, 80; COLS, ROWS = 4, 2      # 舰体切成八块：一屏放不下的整图只看见锚点附近
RING = "本区环廊：往前走还是%s，不会到别的城区。"


def holder(w, h, t):
    """成品图没到时的占位图：能看出位置和大小"""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle([0, 0, w - 1, h - 1], fill=(62, 74, 98, 235), outline=(214, 172, 84, 255), width=2); d.line([0, 0, w, h], fill=(120, 134, 160, 255)); d.text((4, 4), t, fill=(240, 230, 200, 255)); return im


def files(out, dump):
    os.makedirs(out + D, exist_ok=True); os.makedirs(out + "/tiles/sfl", exist_ok=True)
    base = lambda n, desc, **k: {"objectName": n, "rarity": "Common", "printable": False, "category": "decorative", "price": 0, "description": desc, "shortdescription": "晨星号", "race": "generic", "inventoryIcon": "sflblackbox_full.png:idle", "unbreakable": True, "smashable": False, **k}
    def pic(n, w, h, alias=()):
        holder(w, h, n[3:]).save(out + D + n + ".png"); dump({"frameGrid": {"size": [w, h], "dimensions": [1, 1], "names": [["default"]]}, **({"aliases": {a: "default" for a in alias}} if alias else {})}, out, D + n + ".frames")
    def still(n, desc, w, h, layer, light=(0, 0, 0), crop="", name=None, spaces=None):
        dump(base(name or n, desc, lightColor=list(light), lightPosition=[w // 2, h // 2], orientations=[{"imageLayers": [{"image": n + ".png:default" + crop, "fullbright": True}], "imagePosition": [0, 0], "spaces": spaces or [[w // 2, 0]], "anchors": [], "renderLayer": layer, "metaBoundBox": [0, 0, w, h]}]), out, D + (name or n) + ".object")
    for n, w, h, desc in DUTY: pic(n, w, h); still(n, desc, w // 8, h // 8, "Object-5", (70, 74, 70))
    for n in FREIGHT: pic(n, 192, 72); still(n, "箱角的吊孔磨得发亮，门闩上还扣着出港时的封条。", 24, 9, "Object-13", spaces=[[12, 8]])
    pic(SHIP, SW * 8, SH * 8); w, h = SW // COLS, SH // ROWS
    for i in range(COLS * ROWS): c, r = i % COLS, i // COLS; still(SHIP, "新下水的驱逐舰。舰名还蒙着布，船坞里的人已经先给它起了三个外号。", w, h, "Platform-1", (54, 58, 66), "?crop=%d;%d;%d;%d" % (c * w * 8, r * h * 8, (c + 1) * w * 8, (r + 1) * h * 8), part(i), [[w // 2, h * 5 // 8]])
    # 斜坡面：一块贴着画走的斜板。方块台阶做不出这么缓的坡，走路的人会从中间穿过去
    dump(base("sflrampwalk", "", objectType="physics", interactive=False, orientations=[{"image": "/objects/sfl/sfllight_warm.png:default", "imagePosition": [0, 0], "spaces": [[0, 0]], "anchors": [], "renderLayer": "Object-9", "metaBoundBox": [-1, -1, SLOPE + 1, 26]}],
              physicsCollisions={"slope": {"collision": [[0, 0], [SLOPE, 24], [SLOPE, 23.2], [3, -.1]], "collisionKind": "platform", "position": [0, 0]}}), out, D + "sflrampwalk.object")
    n = "sflringsign"; pic(n, 64, 32, ("idle", "used"))
    dump(base(n, "本区环廊。", interactive=True, lightColor=[60, 110, 120], lightPosition=[4, 2], orientations=[{"image": n + ".png:default", "imagePosition": [0, 0], "spaces": [[x, y] for x in range(8) for y in range(4)], "anchors": [], "renderLayer": "Object-3"}], animation="/objects/sfl/prop.animation", animationParts={"prop": D + n + ".png", "lit": D + n + ".png"}, animationPosition=[0, 0], scripts=["/objects/sfl/prop.lua"], scriptDelta=5), out, D + n + ".object")
    Image.new("RGBA", (64, 72), (0, 0, 0, 0)).save(out + "/tiles/sfl/%s.png" % RAMP)
    dump({"materialId": 63418, "materialName": RAMP, "collisionKind": "platform", "particleColor": [200, 190, 160, 0], "itemDrop": "", "description": "画好的坡道下面那一层看不见的走道面。", "shortdescription": "坡道面", "footstepSound": "/sfx/blocks/footstep_metal2.ogg", "health": 1, "category": "materials",
          "renderTemplate": "/tiles/platformtemplate.config", "renderParameters": {"texture": RAMP + ".png", "variants": 1, "lightTransparent": True, "occludesBelow": False, "multiColored": True, "zLevel": 0}}, out, "/tiles/sfl/%s.material" % RAMP)


def part(i): return SHIP + ("_%d" % (i + 1) if i else "")


def k_(s, *names):
    for n in names:
        if n in s.s: return s.s[n]
    raise KeyError(names)


def plats(m): return np.array([bool(q) and "latform" in q[0] for q in m.mats])[m.fg]


def names(m, x0, y0, x1, y1): return sorted((x, y, e[1]) for (x, y), l in m.ents.items() for e in l if e[0] == "object" and x0 <= x < x1 and y0 <= y < y1 and not e[1].startswith("sfllight"))


def light(m, x, y, k="warm"):
    if (x, y) not in m.ents and not m.fg[y, x]: m.obj(x, y, "sfllight_" + k)


def clear(s, x, y, w, h):
    """腾地方。龙门吊、地板包边这些整幅的大件，锚点可能落在这一块里而画在别处，一律放回去"""
    big = [(q, e) for q, l in s.m.ents.items() for e in l if e[0] == "object" and e[1].startswith("sflk_")]; s.clear(x, y, w, h)
    for q, e in big: e in s.m.ents.get(q, []) or s.m.ents.setdefault(q, []).append(e)


# ---- 传送门：整扇门都站在实心地基上
GATE = dict(dock=1010, forge=578, bridge=578)      # 原来压着楼梯口的三处，移到旁边；其余的门不动


def portal(s, key, st):
    m = s.m; Y = s.levels[0]; (x0, y0), e = next((q, e) for q, l in m.ents.items() for e in l if e[0] == "object" and e[1] == "sflportal"); x = GATE.get(key, x0)
    if x != x0:
        m.ents[(x0, y0)].remove(e); clear(s, x - 1, Y, 30, 31); m.obj(x, y0, "sflportal", "right", **e[2]["parameters"]); st["at"] = [x + 18, Y + 3]
    if key == "garden":      # 池塘上的木栈桥：门下换成石台，三道墩子落到池底，墩子之间照样是水
        f, r = k_(s, "slab"), k_(s, "rib"); m.rect(x - 1, Y - 3, 30, 3, f); m.liq[Y - 3:Y, x - 1:x + 29] = 0
        for q in (x, x + 12, x + 24):
            for c in range(q, q + 4):
                for y in range(Y - 4, Y - 14, -1):
                    if m.fg[y, c] and m.mats[m.fg[y, c]][0] != r: break
                    m.set(c, y, r); m.liq[y, c] = 0
    P = plats(m)[Y - 6:Y, x:x + 28]; g = m.fg[Y - 6:Y, x:x + 28]
    if key == "farm": g[-1] = m.mid(k_(s, "slab"))
    # 看得见的承重：两端箱梁、中间横梁、楼板下的立柱和斜撑
    a, b, c = m.mid(k_(s, "frame", "rib")), m.mid(k_(s, "trim2")), m.mid(k_(s, "line", "edge")); n = 2 if key == "garden" else 4
    m.fg[Y - 1 - n:Y - 1, x:x + 28] = b; [m.fg.__setitem__((slice(Y - 1 - n, Y - 1), slice(x + q, x + q + 3)), a) for q in (0, 8, 17, 25)]; m.fg[Y - 2, x + 3:x + 25] = c
    if not m.fg[Y - 9, x:x + 28].any():
        t = Y - 6; f = next(y for y in range(t - 1, 0, -1) if m.fg[y, x + 2] and not P[0, 0]) + 1; r = k_(s, "rib", "frame")
        for q in (x + 1, x + 24): m.rect(q, f, 3, t - f, r, "bg"); m.rect(q + 1, f, 1, t - f, k_(s, "line", "edge"), "bg")
        s.beam(x + 4, t - 8, x + 12, t, 2, r); s.beam(x + 24, t - 8, x + 16, t, 2, r); m.rect(x + 1, t - 1, 26, 1, r, "bg")
    fg = m.fg[Y - 2:Y, x:x + 28]; assert (fg > 0).all() and not plats(m)[Y - 2:Y, x:x + 28].any(), key + ": the portal stands on air"
    for q in (x + 3, x + 24): light(m, q, Y + 5, "cool")
    light(m, x + 14, Y + 26, "cool"); return "%s %d -> %d" % (key, x0, x)


# ---- 首尾相接：地图左右两端是同一处，把两段实心墙打通成一条敞开的环廊
def specks(m, Y, r=26):
    """墙和八角砖拆掉以后，原来藏在它们后面的背景碎块就悬空了。只看接缝两边、八角砖那一段高度；挂着东西的底板不动"""
    from scipy.ndimage import find_objects, label
    j = lambda a: np.concatenate([(a > 0)[:, -r:], (a > 0)[:, :r]], 1); b, f = j(m.bg), j(m.fg); g, n = label(b | f, np.ones((3, 3))); c = 0
    for i, q in enumerate(find_objects(g), 1):
        v = g[q] == i; y0, x0 = q[0].start, q[1].start
        if v.sum() >= 60 or x0 == 0 or q[1].stop == 2 * r or (v & f[q]).any() or y0 < Y + 4 or q[0].stop > Y + 32: continue
        at = [((x + x0 - r) % m.w, y + y0) for y, x in zip(*np.nonzero(v))]
        if any(e[0] == "object" and not e[1].startswith("sfllight") for p in at for e in m.ents.get(p, [])): continue
        for x, y in at: m.bg[y, x] = 0; c += 1
    return c


def ring(s, key, name, kind):
    m = s.m; W, H = s.W, s.H; Y = s.levels[0]; N = 32; X = [(W - 16 + u) % W for u in range(N)]; lc, rc = 18, W - 19
    R, L_, E = k_(s, "rib"), k_(s, "line", "edge"), k_(s, "trim2"); F = k_(s, "frame", "rib"); SK = k_(s, "skirt", "panel"); hall = {"bg": None}
    P = plats(m); sol = (m.fg > 0) & ~P
    for a, b in ((14, 21), (W - 21, W - 14)):                                                # 半空中的八角砖，连同挂在下面的灯
        clear(s, a, Y + 7, b - a, 5)
        for x in range(a, b):
            for y in range(Y + 12, Y + 18):
                if sol[y, x]: m.fg[y, x] = 0; m.bg[y, x] = m.bg[Y + 18, x]
    sol = (m.fg > 0) & ~plats(m)
    from scipy.ndimage import label                                                          # 原来贴着墙的零星背景块，墙没了就悬空
    for a, b in ((14, 32), (W - 32, W - 14)):
        q = m.bg[Y + 6:Y + 30, a:b]; g, n = label(q > 0); far = -1 if a == 14 else 0
        for i in range(1, n + 1):
            v = g == i
            if v.sum() < 70 and not v[:, far].any() and not v[-1].any() and not v[0].any(): q[v] = 0
    def runs(c):
        d = np.diff(np.concatenate(([0], sol[:, c].astype(int), [0]))); return [(int(a), int(b)) for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])]
    A, B = [[q for q in runs(c) if q[1] - q[0] >= 6] for c in (lc, rc)]                     # 左边界和右边界的楼板，(底, 顶)
    roof = max(A[-1][0], B[-1][0]) if A[-1][1] == H else H; hl, hr = A[-1][0], B[-1][0]
    fgL, bgL, fgR, bgR = m.fg[:, lc].copy(), m.bg[:, lc].copy(), m.fg[:, rc].copy(), m.bg[:, rc].copy()
    fg = np.zeros((H, N), m.fg.dtype); bg = np.zeros((H, N), m.bg.dtype); I = m.mid
    def box(u, y, w, h, k, a=bg): a[max(0, y):max(0, y + h), max(0, u):max(0, u + w)] = I(k)
    def line(u0, y0, u1, y1, k, t=2):
        n = max(abs(u1 - u0), abs(y1 - y0)) * 2
        for i in range(n + 1): box(round(u0 + (u1 - u0) * i / n), round(y0 + (y1 - y0) * i / n), t, 1, k)
    # 楼板：两边一样高的接平；只有一边有的，铺过去一段，尽头立一扇星窗
    both = [q for q in A[:-1] if any(abs(q[1] - p[1]) == 0 for p in B)]; tops = sorted(q[1] for q in both); steps = None
    def slab(b, t, u0, u1, f, g):
        for y in range(b, t): fg[y, u0:u1] = f[y]; bg[y, u0:u1] = g[y] or f[y]
    for a in both:
        b = next(p for p in B if p[1] == a[1]); slab(a[0], a[1], 16, N, fgL, bgL); slab(b[0], b[1], 0, 16, fgR, bgR)
    real = lambda q, c, d: np.mean([sol[q[1] - 1, c + d * i] for i in range(0, 60, 3)]) > .8       # 屋顶和台阶不算楼板
    alone = [(q, "L") for q in A[:-1] if q not in both and real(q, lc, 1)] + [(q, "R") for q in B[:-1] if not any(q[1] == p[1] for p in both) and real(q, rc, -1)]
    if len(alone) == 2 and alone[0][1] != alone[1][1] and abs(alone[0][0][1] - alone[1][0][1]) < 24:      # 一高一低：中间接一道楼梯
        (l, _), (r, _) = alone; slab(l[0], l[1], 25, N, fgL, bgL); slab(r[0], r[1], 0, 6, fgR, bgR); hi, lo, d = (r, l, -1) if r[1] > l[1] else (l, r, 1); n = hi[1] - lo[1]; steps = n
        for i in range(n): box((24 - i) if d < 0 else (6 + i), lo[1] + i, 1, 1, k_(s, "plat"), fg)
        if n < 19: box(6, r[1] - 1, 19 - n, 1, k_(s, "plat"), fg) if d < 0 else box(6 + n, l[1] - 1, 19 - n, 1, k_(s, "plat"), fg)
        tops += [l[1], r[1]]; alone = []
    ends = []
    for (b, t), side in alone:
        f, g = (fgL, bgL) if side == "L" else (fgR, bgR); slab(b, t, 6 if side == "L" else 0, N if side == "L" else 26, f, g); ends.append((t, side))
    # 船壳和封底
    X0 = np.linspace(hr, hl, N).round().astype(int)
    for u in range(N):
        h = X0[u]; fg[h:, u] = I(k_(s, "mass")); bg[h:, u] = I(k_(s, "mass")); fg[h:h + 3, u] = I(k_(s, "shell")); fg[h + 3, u] = I(E)
    # 每一层：镂空的肋、桁架、星窗、护墙和导引灯带
    floors = [t for t in sorted({q[1] for q in both} | {q[0][1] for q in alone})]; ceil = lambda t: min([q[0] for q in both if q[0] >= t] + [q[0][0] for q in alone if q[0][0] >= t] + [int(X0.min())])
    lamps, signs = [], []
    for t in floors:
        c = ceil(t); h = c - t
        if h < 6: continue
        if t < Y: box(0, t, N, h, k_(s, "back", "wall"))                                      # 楼板底下的一层在船腹里，看不到外面
        for u in (2, 14, 26):                                                                # 三道肋：两根细柱，中间是空的，隔几格一根横撑
            for v in (0, 3): box(u + v, t, 1, h, R)
            for y in range(t + 3, c - 1, 5): box(u + 1, y, 2, 1, F)
        box(0, t, N, 2, SK); box(0, t + 2, N, 1, E); [box(u, t + 2, 3, 1, L_) for u in range(1, N, 5)]        # 护墙和灯带
        if h > 24:                                                                                      # 星窗：八角框，窗里就是外面，开在指示牌上方
            q, z = t + 11, 10
            for a, b in ((6, 14), (18, 26)):
                box(a + 2, q, b - a - 4, 1, F); box(a + 2, q + z - 1, b - a - 4, 1, F); box(a, q + 2, 1, z - 4, F); box(b - 1, q + 2, 1, z - 4, F); [box(v, w, 1, 1, F) for v in (a + 1, b - 2) for w in (q + 1, q + z - 2)]
        g = c - 1
        while g - 7 > t + 18:                                                                               # 分层桁架，往上每隔一段一道
            box(0, g, N, 1, R); box(0, g - 6, N, 1, R)
            for u in range(0, N, 8): line(u, g - 5, u + 3, g - 1, F, 1); line(u + 7, g - 5, u + 4, g - 1, F, 1)
            g -= 34
        if h <= 26 and h > 9: box(0, c - 1, N, 1, R); box(0, c - 3, N, 1, F)
        lamps += [(u, t + 4) for u in (4, 16, 28)] + [(16, y) for y in range(t + 22, c - 4, 30)]; signs.append(t)
    for (b, t) in both: b = max(b, t - 9); box(15, b, 2, t - b, E, fg); box(15, t - 1, 2, 1, L_, fg)      # 接缝边线
    for t, side in ends:                                                                                          # 断头的一层：尽头一面星窗，走不出去
        u = 6 if side == "L" else 24; h = min(8, ceil(t) - t); box(u, t, 2, h, F, fg); box(u, t, 2, h, F); fg[t + 2:t + h - 1, u:u + 2] = I(k_(s, "win"))
    for u, x in enumerate(X): m.fg[:, x] = fg[:, u]; m.bg[:, x] = bg[:, u]
    m.liq[:, X] = 0
    for u, y in lamps:
        x = X[u]
        if not m.fg[y, x] and (x, y) not in m.ents: m.obj(x, y, "sfllight_" + kind)
    for t in signs:
        if t < Y and Y - t > 30: continue
        x = X[6 if key == "engine" and t == Y else 17]
        if t in [q[0] for q in ends]: continue
        m.obj(x, t + 5, "sflringsign", "right", sfl={"reuse": True, "label": "本区环廊，往前仍是%s" % name, "radio": [["none", RING % name + "去别的城区，走街上的舱门或星门。"]]})
    s.occ[:, X] = True
    m.sweep = Y      # 远处的假楼到存盘前才拆，碎块那时才看得出来（maplib.clear_far）
    for (x, y), l in m.ents.items():      # 引擎圣堂和舰桥各有一扇真的外舱门，立在环廊里
        for e in l:
            q = e[0] == "object" and e[1] == "sflhatch" and e[2].get("parameters", {}).get("sfl", {})
            if q and "radio" in q and x in X: q["radio"] = [["none", "这扇是外舱门，外面就是真空。门上有人写：“到头了，回去吃饭。”旁边补了一行：“顺着环廊走，还是%s。”" % name]]
    return "%s decks %s%s%s" % (key, [q[1] for q in both], " stairs %d" % steps if steps else "", " ends %s" % ends if ends else "")


# ---- 船坞
RX = 1146                                                       # 斜桥往左挪 14 格，右端才放得下回主路的楼梯
SLOPE = 93                                                      # 坡面长，从贴图上量的：93 格升 24 格，后面 27 格是平台
SX, SY = 1000, 62                                               # 驱逐舰左下角


def berth(s):
    m = s.m; Y = s.levels[0]; T1 = Y + 70; U = T1 + 6; S = s.s; plat = S["plat"]
    # 腾地方：主路上一艘、上层两艘护卫舰和它们的吊架，驱逐舰前后的零碎
    a, b = 955, 1190; ribs = [(1015, 1026), (1185, 1196)]; free = np.ones(m.w, bool)
    for p, q in ribs: free[p:q] = False
    clear(s, 1040, Y, 249, 29); clear(s, a, U, b - a, 60); clear(s, 955, 92, 50, 20)
    m.fg[T1 - 4:U + 40, a:b] = 0
    X = np.nonzero(free[a:b])[0] + a; m.bg[Y + 24:150, X] = 0
    for x in (1030, 1130): m.bg[U:U + 58, x - 42:x + 42] = np.where(free[x - 42:x + 42], 0, m.bg[U:U + 58, x - 42:x + 42])
    X = np.nonzero(free[1040:1289])[0] + 1040; m.bg[Y:Y + 24, X] = 0
    for p, q in ribs: m.bg[T1 - 4:U, p:q] = m.bg[T1 - 6, p:q]
    m.rect(a - 1, T1 - 4, 1, 10, S["trim2"])
    # 舰体
    w, h = SW // COLS, SH // ROWS
    for i in range(COLS * ROWS): m.obj(SX + i % COLS * w, SY + i // COLS * h, part(i), "right")
    # 坡道：贴图原样，脚下垫一块看不见的斜板，和画里的坡面重合
    e = ["object", "sflk_medramp", {"direction": "right", "parameters": {"animationPosition": [-472, 0]}}]; old = [q for q, l in m.ents.items() if any(v[1] == "sflk_medramp" for v in l if v[0] == "object")]
    for q in old: m.ents[q] = [v for v in m.ents[q] if v[1] != "sflk_medramp"]; m.ents[q] or m.ents.pop(q)
    m.ent(RX + 59, Y, e); m.obj(RX, Y, "sflrampwalk", "right")
    top = Y + 24; m.rect(RX + SLOPE, top - 1, 120 - SLOPE, 1, RAMP)
    for i in range(22): m.set(RX + 120 + i, top - 2 - i, plat)      # 右端下到主路。最低一级不接地，沿主路往回走的人从下面直通；从左边来的人在坡脚按下加跳就落到桥下
    # 检修廊：坡顶折返六级上到气闸高度（最低一级不接地：来回走坡的人不会被带上去，跳一下就上），沿船腹走到舰尾，再上到顶层
    A = SY + 14; q0 = RX + 110
    for i in range(1, A - top): m.set(q0 - i, top + i, plat)
    x1 = q0 - (A - top) + 1; m.rect(SX + 95, A - 1, x1 - SX - 95, 1, plat); m.rect(SX + 57, A - 1, 38, 1, RAMP); m.rect(SX + 7, A - 1, 50, 1, plat)
    x = SX + 6
    for i in range(23): m.set(x - i, A + i, plat)
    m.rect(x - 28, A + 22, 6, 1, plat); x -= 29
    for i in range(23): m.set(x - i, A + 23 + i, plat)
    assert x - 22 == a and A + 45 == U - 1, (x - 22, A + 45, U)
    m.rect(a, U - 1, b - a, 1, plat)                                # 顶层走道横过舰桥前面，接回原来的右段楼梯
    # 舱门挪到坡道左边，主路走到这里就能进铸造坊
    (gx, gy), g = next((q, v) for q, l in m.ents.items() for v in l if v[0] == "object" and v[2].get("parameters", {}).get("uniqueId") == "ark_gate_r"); n = 1106
    m.ents[(gx, gy)].remove(g); M = S["mass"]; o = n - 4
    m.rect(o, Y, 18, 15, M, "bg"); m.rect(o + 1, Y, 1, 14, S["line"], "bg"); m.rect(o + 16, Y, 1, 14, S["line"], "bg"); m.rect(o - 1, Y + 14, 20, 2, S["rib"], "bg"); m.rect(o - 1, Y + 15, 20, 1, S["trim2"], "bg"); m.rect(o + 4, Y, 10, 12, S["dark"], "bg")
    m.obj(n, Y, "sflhatch", "right", **g[2]["parameters"])
    m.obj(1072, Y, "sflstreet02", "right")
    # 光：甲板、检修廊、舰桥前
    for x in range(SX + 12, x1, 22): light(m, x, A + 5, "cool" if x // 22 % 2 else "warm")
    for x in range(a + 8, b, 26): light(m, x, U + 6, "warm")
    for x in range(1150, 1290, 26): light(m, x, Y + 6, "warm")
    # 看点：按 E 有说明
    say = lambda x, y, t: m.obj(x, y, "sflterminal", "right", sfl={"reuse": True, "label": t[0], "radio": [["none", t[1]]]})
    say(SX + 66, A, ("气闸", "气闸两侧的压力表都归了零。门上挂着船务员的手牌：“舰内抽空查漏，请走外侧检修廊。”")); say(SX + 14, A, ("主推进器", "三具喷口里的蓝光来自检修灯。点火钥匙还挂在值班室，等最后一名检修员下船才能取走。"))
    say(SX + 84, U, ("舰桥", "前窗亮着，驾驶席上却没有人。值班室正在从岸上逐块测试舰桥显示屏。")); say(SX + 122, U, ("主炮", "炮管正对着船坞外壁。炮闩已经拆下，装在楼下的封存箱里。")); say(SX + 200, A, ("前炮", "炮座边留了一串细小的油印。顺着看过去，最后一个爪印停在检修廊的栏杆上。"))
    return n


def duty(s):
    """值班房楼上写班表和看泊位，楼下理钢索；另外两处同款半层台换掉重样的陈设"""
    m = s.m; Y = s.levels[0]; clear(s, 971, Y, 34, 9); clear(s, 971, Y + 10, 34, 9)
    m.obj(974, Y + 10, "sflduty1", "right"); m.obj(991, Y + 13, "sflduty2", "right"); m.obj(973, Y, "sflduty3", "right"); m.obj(990, Y, "sflduty4", "right"); s.mid("sfld_dock_seat", 1001, Y + 10, force=True); s.mid("sfld_dock_lamp2", 1000, Y, force=True)
    def out(x, y, n):
        l = m.ents[(x, y)]; l.remove(next(e for e in l if e[0] == "object" and e[1] == n))
    out(298, 270, "sfld_dock_plant"); out(305, 270, "officecomputer"); s.mid("sfld_dock_shelf1", 298, 270, force=True); s.mid("sfld_dock_table1", 305, 270, force=True)
    out(720, 212, "officecomputer"); s.mid("sfld_dock_desk2", 721, 212, force=True)
    light(m, 981, Y + 15); light(m, 995, Y + 15); light(m, 979, Y + 6); light(m, 994, Y + 6)


def freight(s):
    """两处堆场：每只箱子一张图，箱角对箱角，左右上下都不同款"""
    m = s.m; Y = s.levels[0]; n = 0; import anchors
    wall = {(q[1], q[2]) for q in anchors.check(m, "yard", prune=False, quiet=True) if q[3:] == ("no back wall",) or q[-1] == "no back wall"}
    for (x, y), l in list(m.ents.items()):      # 原来钉在方块假箱上的牌子和灭火器，跟着假箱一起撤
        if (x, y) in wall and Y <= y < Y + 46 and (204 <= x < 322 or 1336 <= x < 1502): l[:] = [e for e in l if e[0] != "object"]; l or m.ents.pop((x, y))
    for x, cols, seed in ((214, (3, 1, 4, 2), 1), (1338, (2, 4, 5, 3, 5, 1), 3)):
        got = {}; r = np.random.default_rng([x, seed, 6]); q = x - 8 if x == 214 else x; p = plats(m)[Y - 1]
        for i, k in enumerate(cols):
            while p[q:q + 24].any(): q += 1                         # 箱子不压下行的楼梯口
            for j in range(k):
                near = {got.get(q) for q in ((i - 1, j), (i, j - 1), (i - 1, j - 1), (i - 1, j + 1), (i, j - 2), (i - 2, j))}; use = [f for f in FREIGHT if f not in near]; cnt = lambda f: sum(v == f for v in got.values()); low = min(map(cnt, use)); use = [f for f in use if cnt(f) == low]
                f = got[(i, j)] = use[int(r.integers(len(use)))]; m.obj(q, Y + j * 9, f, "right"); n += 1
            q += 26
    return n


def run(s, key, name, kind, st, gl):
    out = [portal(s, key, st)]
    if key == "dock": gl[1] = berth(s); duty(s); out.append("freight %d" % freight(s))
    out.append(ring(s, key, name, kind)); return out
