"""各区自己的建筑：不是一排排住宅，而是这个地方干活用的结构。棚、罐、架、台、廊，每种只在一两个区出现。
坐标都是格，y 向上。画在背景墙上的结构不挡路；能站人的地方一律是踏板或实地，隔四格一级，普通人跳得上去。"""
import math, numpy as np
from town import dims, full, E_

LOST = []


# ---- 小零件
def B(s, x, y, w, h, k): s.m.rect(int(x), int(y), int(w), int(h), s.s.get(k, k), "bg")
def F(s, x, y, w, h, k): s.m.rect(int(x), int(y), int(w), int(h), s.s.get(k, k) if k else None)
def G(s, k): return s.s.get(k, k)
def bay(s, x, y, w, h): s.__dict__.setdefault("bays", []).append((int(x), int(y), int(w), int(h)))


def keep(s, a, b): s.__dict__.setdefault("avoid", []).append((a, b))      # 通往地下的楼梯不开在这里


def clearway(s, *q): s.m.__dict__.setdefault("keepout", []).append(q)      # 操作通道和大机器跟前：最后一遍补景也不摆东西


def row(s, y, things, d="right"):
    """(物件, 中心) 一件一件摆：摆不下就记下来，不硬塞"""
    for n, cx, *q in things:
        for e in (0, 1, -1, 2, -2, 3, -3):
            if s.mid(n, cx + e, y, q[0] if q else d):
                if y == s.levels[0]: a, _, b, _ = dims(s.last[0]); keep(s, s.last[1] + a - 1, s.last[1] + b + 1)
                break
        else: LOST.append((s.name, n, cx, y))


def rungs(s, x, y0, y1, w=6):
    """爬梯：每四格一级踏板，两边有立杆"""
    B(s, x - 1, y0, 1, y1 - y0, "frame"); B(s, x + w, y0, 1, y1 - y0, "frame")
    for y in range(y0 + 4, y1, 4): F(s, x, y - 1, w, 1, "plat")
    s.block(x - 1, y0, w + 2, y1 - y0 + 5)


def catwalk(s, a, b, y, at=None, y0=None, posts=0):
    """一条踏板走道，at = 爬梯的位置，从 y0 上来"""
    s.bridge(a, b, y)
    for q in range(a + 2, b - 2, posts) if posts else (): B(s, q, y0, 2, y - 2 - y0, "rib")
    for x in at if isinstance(at, (list, tuple)) else [at] if at is not None else []: rungs(s, x, y0, y)


def truss(s, a, b, y, h=7, p=10):
    B(s, a, y, b - a, 1, "rib"); B(s, a, y + h, b - a, 2, "rib"); B(s, a, y + h + 1, b - a, 1, "line")
    for q in range(a, b - p + 1, p): s.beam(q, y, q + p // 2, y + h, 1, G(s, "rib")); s.beam(q + p // 2, y + h, q + p, y, 1, G(s, "rib"))


def crane(s, a, b, y, hooks=()):
    """吊运轨：轨道、小车、链条和吊着的料。hooks = (x, 链长, 料的宽, 料的高)"""
    B(s, a, y, b - a, 3, "rib"); B(s, a, y, b - a, 1, "line")
    for q in range(a + 6, b - 6, 34): B(s, q, y + 3, 3, 5, "rib")
    for x, n, w, h in hooks:
        B(s, x - 5, y - 3, 11, 4, "frame"); B(s, x - 3, y - 2, 7, 1, "line")
        for i in range(n): i % 3 and B(s, x, y - 4 - i, 1, 1, "trim2")
        q = y - 4 - n - (w // 4 if h > 3 else 0) - h
        if w and h > 3: [B(s, x + d * j, y - 4 - n - j // 2, 1, 1, "trim2") for j in range(w // 2) for d in (-1, 1)]
        if w: B(s, x - w // 2, q, w, h, "frame"); B(s, x - w // 2, q, w, 1, "edge")


def pipe(s, pts, w=3, line="line"):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        a, b, c, d = min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1); B(s, a, b, c - a + w, d - b + w, "rib"); B(s, a + w // 2, b + w // 2, max(1, c - a + 1), max(1, d - b + 1), line)
        for q in range(a + 9, c, 18) if c > a else (): B(s, q, b - 1, 2, w + 2, "frame")
        for q in range(b + 9, d, 18) if d > b else (): B(s, a - 1, q, w + 2, 2, "frame")
    for x, y in pts: B(s, x - 1, y - 1, w + 2, w + 2, "frame")


def vessel(s, cx, y, w, h, legs=6, glow="line", k="frame"):
    """立式罐：圆角罐身、箍、观察窗、支腿"""
    x = cx - w // 2; [B(s, q, y, 2, legs + 2, "rib") for q in (x + 2, x + w - 4)]
    s.oct(x, y + legs, w, h, max(3, w // 5), G(s, k), fg=False); s.oct(x + 1, y + legs + 1, w - 2, h - 2, max(3, w // 5), G(s, "back"), fg=False)
    for q in range(y + legs + 6, y + legs + h - 4, 9): B(s, x, q, w, 2, k); B(s, x, q, w, 1, "edge")
    if glow: B(s, cx - 2, y + legs + 4, 4, h - 9, "dark"); B(s, cx - 1, y + legs + 5, 2, int((h - 11) * .7), glow)


def hopper(s, cx, y, w, h, k="frame"):
    """料斗：上宽下窄，底下有闸门"""
    s.poly([(cx - w // 2, y + h), (cx + w // 2, y + h), (cx + 4, y + 5), (cx - 4, y + 5)], G(s, k), fg=False); s.poly([(cx - w // 2 + 3, y + h - 2), (cx + w // 2 - 3, y + h - 2), (cx + 2, y + 8), (cx - 2, y + 8)], G(s, "dark"), fg=False)
    B(s, cx - w // 2, y + h, w, 2, "edge"); B(s, cx - 3, y + 2, 7, 4, "rib"); [B(s, q, y, 2, h, "rib") for q in (cx - w // 2 + 1, cx + w // 2 - 3)]


def arcade(s, a, b, y, h, p=26, w=6, k="back", flues=()):
    """砖墩和拱：拱洞留空，看得见后面的船壳"""
    for q in range(a, b - p + 1, p):
        for i in range(p):
            u = abs((i - 2 + .5) / (p - 2) * 2 - 1); o = int(h * .5 + (1 - u * u) ** .5 * h * .34) if u < 1 - w / p * 1.2 else 0
            B(s, q + i, y + o, 1, h - o, k)
        B(s, q, y, 2, h, "post")
    B(s, a, y + h, b - a, 2, "trim2")
    for x, t in flues: B(s, x, y + h, 7, t, k); B(s, x + 1, y + h, 1, t, "post"); B(s, x - 1, y + h + t, 9, 2, "trim2")


def cabin(s, x, y, w, h=10, lift=0, things=(), at=None, glass=True, roof=True):
    """小间：玻璃面的控制室，lift = 架高多少格，at = 爬梯在左 (-1) 还是右 (1)"""
    f = y + lift; m = s.m
    if lift: [B(s, q, y, 3, lift - 2, "rib") for q in (x + 3, x + w // 2 - 1, x + w - 6)]; F(s, x, f - 2, w, 2, "shell"); F(s, x, f - 1, w, 1, "slab")
    B(s, x, f, w, h, "back"); B(s, x, f, w, 3, "skirt"); B(s, x, f + 3, w, 1, "edge")
    if glass:
        for q in range(x + 3, x + w - 6, 8): B(s, q, f + 4, 7, h - 6, "frame"); B(s, q + 1, f + 5, 5, h - 8, "win")
    F(s, x - 1, f + h, w + 2, 2, "shell"); B(s, x - 1, f + h, w + 2, 2, "shell"); F(s, x - 2, f + h + 1, w + 4, 1, "trim2") if roof else None
    for q in (x, x + w - 2): F(s, q, f + 7, 2, h - 7, "shell"); B(s, q, f, 2, h, "shell")
    if lift:
        q = x - 9 if at == -1 else x + w + 2; s.bridge(min(q - 1, x + w if at != -1 else q), max(x if at == -1 else 0, q + 7), f, False); rungs(s, q, y, f)
    row(s, f, things); s.glow(x + 4, f + 6, x + w - 3, f + 8, "cool", 12); s.houses.append((x, f, w, h))


def plates(s, x, y, w, n, k="edge"):
    """码好的成品板，画在后墙上"""
    for i in range(n): B(s, x + (i % 3), y + i * 2, w - (i % 2) * 2, 1, k); B(s, x + (i % 3), y + i * 2 + 1, w - (i % 2) * 2, 1, "trim2" if i % 4 == 0 else "rib")
    [B(s, q, y, 1, n * 2 + 3, "post") for q in (x - 1, x + w + 2)]


def hulk(s, x, y, w, h):
    """拆到一半的船壳：右半边还有板，左半边只剩肋骨"""
    m = s.m; c = y + h // 2
    for i in range(w):
        u = i / w; r = h / 2 * min(1, (1.15 - u) ** .45 * 1.02) * min(1, .55 + u * 2.4); a, b = int(c - r), int(c + r * .8); torn = u < .52
        if not torn: B(s, x + i, a, 1, b - a, "shell"); B(s, x + i, a + 2, 1, max(1, b - a - 4), "back" if i % 14 else "post"); B(s, x + i, c + 3, 1, 1, "trim2"); B(s, x + i, c - 5, 1, 2, "skirt")
        elif i % 9 < 2: B(s, x + i, a, 1, b - a, "rib"); B(s, x + i, a, 1, 2, "trim2"); B(s, x + i, b - 2, 1, 2, "trim2")
        if torn: B(s, x + i, a, 1, 2, "rib"); B(s, x + i, c - 4, 1, 1, "rib"); (i // 5) % 3 and B(s, x + i, b - 1, 1, 1, "rib")
    e = x + int(w * .52); r = np.random.default_rng([x, y])
    for j in range(h): t = int(r.integers(0, 6)); B(s, e, y + j, t, 1, None) if False else None
    for q in range(5): B(s, e + 12 + q * 9, c + 5, 5, 4, "frame"); B(s, e + 13 + q * 9, c + 6, 3, 2, "win" if q % 2 else "dark")
    for q in (x + 14, x + w // 2 - 4, x + w - 30): B(s, q, y - 0, 7, int(h * .28), "rib"); B(s, q - 3, y, 13, 2, "frame")


def tops(s, x, t, w, y0):
    """登记一片平屋顶，屋顶设备和最后一遍补景要用"""
    s.__dict__.setdefault("tops", []).append(("flat", x, t, w, False, x, x)); s.__dict__.setdefault("beams", []).append((s.s, [], y0))


class Style:
    """with Style(s, WHITE): 这一段用另一套砖"""
    def __init__(q, s, st): q.s, q.st = s, st
    def __enter__(q): q.old = q.s.s; q.s.s = dict(q.old, **q.st)
    def __exit__(q, *a): q.s.s = q.old


def tiers(s, x, y, n, d=1, run=9, back="skirt", things=(), top=6):
    """阶梯席：一级一格高、run 格深，全是踏板，下面照样能走。things = 每一级上放什么"""
    m = s.m
    for i in range(n):
        q = x + i * run * d - (run if d < 0 else 0); f = y + 1 + i; F(s, q, f - 1, run, 1, "plat"); B(s, q, y, run, i + 1, back); B(s, q, f - 1, run, 1, "edge")
    e = x + n * run * d - (top if d < 0 else 0); F(s, e, y + n - 1, top, 1, "plat"); B(s, e, y, top, n, back)
    for i, t in things:
        if t: row(s, y + 1 + i, [(t, x + int((i + .5) * run) * d)], "right" if d < 0 else "left")
    w = n * run + top; bay(s, x if d > 0 else x - w, y, w, 16)


def racks(s, x, y, w, levels, gap, items, at=(), posts=12, k="frame", board=None):
    """多层架：每层一条踏板，立柱和横梁；items 按层取"""
    for q in range(x, x + w, posts): B(s, q, y, 1, levels * gap + 3, k)
    B(s, x + w - 1, y, 1, levels * gap + 3, k)
    for i in range(levels + 1):
        f = y + i * gap
        if i: F(s, x, f - 1, w, 1, "plat"); B(s, x, f - 2, w, 1, k)
        if board and i < levels: B(s, x, f, w, gap - 2, board)
    for q in at: rungs(s, q, y, y + levels * gap)
    for i in range(levels + 1):
        L = items[i % len(items)] if items else ()
        q = x + 2; j = 0
        while L and q < x + w - 3:
            n = L[j % len(L)]; j += 1
            if n is None: q += 5; continue
            v = s.put(n, q, y + i * gap); q += max(3, v + 1 + int(s.rng.integers(0, 3)))
    bay(s, x, y, w, levels * gap)


def great(s, n, cx, y, w, h, glows=()):
    """两座巨构：整图按高度切三段，落在同一根中线上。glows = 发光点，相对底边中点。人从前面走过，脚下和炉口留空"""
    from landmarks import slices
    for i, (a, b) in enumerate(slices(h * 8)): s.m.obj(cx - w // 2, y + a, n + ("_%d" % (i + 1) if i else ""), "right")
    for k, dx, dy in glows: s.m.obj(cx + dx, y + dy, k, "right")
    s.block(cx - w // 2, y, w, h); clearway(s, cx - w // 2 - 2, y, cx + w // 2 + 2, y + h); keep(s, cx - w // 2 - 2, cx + w // 2 + 2)


# ---- 铸造坊
def machine(s, n, cx, y, w=32, h=28, d="right"):
    """大机器按画板落位，不看图里画了多少，换成品图时位置不变"""
    s.m.obj(cx - w // 2, y, n, d); s.block(cx - w // 2 - 2, y, w + 4, h); clearway(s, cx - w // 2 - 3, y, cx + w // 2 + 3, y + h); y == s.levels[0] and keep(s, cx - w // 2 - 2, cx + w // 2 + 2)


def forge(s, Y):
    """上层拆船分拣，中层精炼锻造，下层浇铸、辊压、冷却、检测、发运。料从左上往右下走一遍"""
    W, H, m = s.W, s.H, s.m; M, U = Y + 84, Y + 164; R = U + 18
    s.levels = [Y]
    # 楼板：中间的浇铸井一直通到顶，只有走道横过去
    s.terrace(14, 676, M, 12); s.terrace(828, 1300, M, 12); s.terrace(1356, W - 14, M, 12)
    s.terrace(14, 640, U, 10); s.terrace(1010, 1300, R, 10); s.terrace(1356, W - 14, R, 10)
    s.shaft(262, Y, U, (M,)); s.shaft(1318, Y, R, (M,))
    s.bridge(676, 828, M); s.bridge(640, 992, U); s.flight(992, U, 18, 1)
    # 楼板和井道是红砖，设备一律用冷灰的钢：吊轨、管道、料仓和成品板才分得清，也衬得出铁水
    brick = s.s; s.s = dict(s.s, frame="workshop_tile2", rib="workshop_tile10", edge="steelblades_tile6", post="workshop_tile6", trim2="steelblades_tile6")
    # ---- 下层：主炉
    c = 752; great(s, "sflgreatkiln", c, Y, 112, 168, [("sflkilnglow", q, h) for q, h in ((0, 9), (-9, 11), (2, 36), (0, 75), (-20, 118), (18, 150))])
    for q, w, y0 in ((c - 26, 9, 160), (c, 13, 162), (c + 26, 9, 160)):                                      # 三根烟道，从炉顶接到穹顶
        B(s, q - w // 2, Y + y0, w, H - 74 - Y - y0, "rib"); B(s, q, Y + y0, 1, H - 74 - Y - y0, "line"); [B(s, q - w // 2 - 1, v, w + 2, 3, "frame") for v in range(Y + y0 + 14, H - 80, 26)]; B(s, q - w // 2 - 2, H - 76, w + 4, 4, "trim2")
    B(s, 610, Y + 4, 90, 1, "line"); B(s, 610, Y + 2, 90, 2, "rib"); [B(s, q, Y, 2, 3, "frame") for q in range(612, 700, 11)]                  # 左边：水冷流槽
    B(s, 802, Y + 5, 390, 2, "rib"); B(s, 802, Y + 7, 390, 1, "line"); [B(s, q, Y, 2, 5, "frame") for q in range(812, 1190, 13)]      # 右边：一条辊道串起四台机器
    for n, x in (("sflrollmill", 872), ("sflcoolbath", 978), ("sflplatescan", 1094)): machine(s, n, x, Y)
    crane(s, 816, 1300, Y + 50, ((846, 10, 18, 2), (926, 22, 0, 0), (1036, 8, 26, 2), (1180, 24, 22, 5)))
    for x in (924, 1038): plates(s, x - 6, Y + 8, 12, 5)
    plates(s, 1136, Y + 6, 30, 9); plates(s, 1176, Y + 6, 24, 14); plates(s, 1212, Y + 2, 34, 6)
    row(s, Y, [("wo:container_12", 1236), ("wo:deco_16", 1160), ("wo:deco_12", 1204), ("sflx_forge_ingots", 1268), ("wo:console_2", 1126)])
    s.oct(1366, Y, 104, 58, 8, G(s, "rib"), fg=False); s.oct(1370, Y, 96, 54, 8, G(s, "dark"), fg=False)                            # 发运闸：一整面卷门
    for y in range(Y + 18, Y + 52, 5): B(s, 1374, y, 88, 3, "frame"); B(s, 1374, y, 88, 1, "edge")
    row(s, Y, [("wo:container_12", 1386), ("wo:container_11", 1414), ("wo:deco_13", 1440)]); bay(s, 1366, Y, 104, 40); bay(s, 1130, Y, 120, 30); bay(s, 900, Y, 40, 30)
    # 左边：砂型、模具、淬火和手工锻
    arcade(s, 304, 560, Y, 46, 32, 7, "skirt", ((330, 16), (462, 16)))
    for x, w, h in ((318, 18, 12), (350, 22, 8), (382, 14, 16), (414, 20, 10)): B(s, x, Y + 2, w, h, "frame"); B(s, x + 2, Y + 4, w - 4, h - 4, "dark"); B(s, x + w // 2 - 1, Y + 2, 2, h, "edge")   # 靠墙的大砂箱
    row(s, Y, [("sflx_forge_hammer", 452), ("sflx_forge_quench", 474), ("sflx_forge_bell", 330), ("hephaestus_deco_3", 400), ("he:deco_1", 494), ("auto:foundry_1", 376)]); bay(s, 310, Y, 120, 30); bay(s, 440, Y, 70, 30)
    crane(s, 300, 690, Y + 50, ((352, 12, 16, 6), (506, 26, 0, 0), (640, 16, 14, 4)))
    for x, h in ((34, 30), (62, 44), (92, 36)): vessel(s, x, Y, 20, h, 5, G(s, "win") if x != 62 else "line")                             # 冷却水和燃气
    pipe(s, [(34, Y + 40), (34, Y + 48), (256, Y + 48)], 3); pipe(s, [(62, Y + 52), (62, Y + 58), (256, Y + 58)], 3)
    row(s, Y, [("lavatanklarge", 124), ("wo:deco_17", 146), ("auto:coalgenerator_1", 172), ("sb:deco_6", 200), ("wo:deco_5", 228)]); bay(s, 110, Y, 120, 26)
    # ---- 中层：电弧炉在井的左沿，液压机在右沿
    machine(s, "sflarcvat", 604, M)
    s.beam(622, M + 6, 700, M - 26, 4, G(s, "rib")); s.beam(622, M + 7, 700, M - 25, 1, G(s, "line"))          # 溜槽把钢水引到主炉炉腰
    for x, y in ((566, M + 34), (548, M + 40), (530, M + 46)): B(s, x, y, 60 if x == 530 else 34, 1, "trim2")                           # 三相电缆
    s.oct(520, M, 26, 40, 4, G(s, "frame"), fg=False); [B(s, 524, M + 6 + i * 8, 18, 5, "dark") or B(s, 526 + i * 3, M + 8 + i * 8, 6, 1, "line") for i in range(4)]
    for i, (x, w, h) in enumerate(((306, 26, 40), (340, 22, 54), (370, 28, 34), (406, 20, 48))): hopper(s, x + w // 2, M, w, h)                   # 合金料仓，高低不一
    pipe(s, [(300, M + 57), (440, M + 57), (440, M + 30), (512, M + 30)], 4, "edge"); catwalk(s, 296, 436, M + 28, 298, M)
    row(s, M, [("lavatankcascade", 460), ("sb:storage_10", 336), ("auto:extractor_1", 392), ("wo:deco_9", 488), ("xe:crate_2", 420)]); bay(s, 300, M, 130, 26); bay(s, 446, M, 60, 26)
    # 中层最左：热处理炉，一排拱门，火在里面
    arcade(s, 24, 232, M, 40, 26, 6, "skirt", ((40, 28), (118, 28), (196, 28)))
    for i, x in enumerate(range(34, 220, 26)):
        if i in (2, 5): continue
        B(s, x, M, 16, 12, "dark"); B(s, x + 2, M, 12, 7, "line"); B(s, x + 4, M, 8, 4, "exousia_tile20"); m.obj(x + 8, M + 10, "sfllight_fire")
    row(s, M, [("sflx_forge_hammer", 92), ("anvil", 80), ("sflx_forge_quench", 172), ("hephaestus_deco_2", 188), ("sb:canister_1", 214)]); bay(s, 30, M, 190, 30)
    # 中层右：液压冲压机，锻件流水，工具库，架高的控制室
    machine(s, "sflhydropress", 882, M)
    crane(s, 834, 1296, M + 46, ((930, 16, 20, 4), (1010, 6, 0, 0), (1206, 20, 16, 7)))
    for i, x in enumerate((924, 946, 972)): plates(s, x, M, (14, 18, 12)[i], (4, 7, 3)[i])
    cabin(s, 1050, M, 58, 11, 18, [("wo:console_2", 1062), ("sb:deco_5", 1084), ("xt:console_1", 1098)], -1)
    row(s, M, [("auto:lathe_1", 1070), ("auto:assembler_1", 1094), ("metallicmachine4", 1146), ("sb:storage_5", 1180), ("wo:container_7", 1192), ("minecrushermachine", 1222), ("wo:deco_11", 1252), ("outpostgenerator", 1010), ("sflx_forge_ingots", 990)]); bay(s, 1050, M, 60, 16); bay(s, 1130, M, 120, 26); bay(s, 920, M, 100, 26)
    B(s, 1136, M + 24, 130, 20, "frame"); B(s, 1138, M + 26, 126, 16, "dark"); [B(s, 1142 + i * 10, M + 28 + (i * 7) % 5, 2, 10 - (i * 7) % 5, "edge") or B(s, 1140 + i * 10, M + 36, 6, 3, "frame") for i in range(12)]   # 墙上挂的一排大钳子
    for x, h in ((1376, 46), (1404, 30), (1430, 56), (1456, 38)): vessel(s, x, M, 22, h, 6, "line" if x % 4 else None)
    row(s, M, [("wo:deco_17", 1392), ("wo:deco_18", 1418)]); bay(s, 1366, M, 100, 26)
    # ---- 上层：拆船，分拣，料斗
    hulk(s, 306, U + 2, 230, 58); truss(s, 290, 640, U + 84, 9, 14); crane(s, 290, 640, U + 80, ((340, 14, 0, 0), (398, 10, 14, 3)))
    machine(s, "sflgantry", 590, U)
    row(s, U, [("wo:deco_13", 330), ("drillmachine", 372), ("wo:deco_4", 412), ("sb:deco_7", 470), ("wreckturbine2", 500), ("wreckgenerator", 548)]); bay(s, 306, U, 220, 30)
    for i, (x, w, h) in enumerate(((30, 34, 26), (72, 28, 34), (108, 40, 22), (158, 26, 38), (194, 36, 28))):                            # 分拣仓：敞口的隔间，堆着不同颜色的料
        B(s, x, U, w, h, "frame"); B(s, x + 2, U + 1, w - 4, h - 3, "dark"); q = np.random.default_rng(x)
        for j in range(w - 4): t = int((h - 9) * (.45 + .4 * math.sin(j / (w - 4) * 3.1)) + q.integers(0, 3)); B(s, x + 2 + j, U + 1, 1, max(1, t), ["hephaestus_tile3", "steelblades_tile6", "workshop_tile2", "steelblades_tile1", "workshop_tile6"][i]); q.random() < .3 and B(s, x + 2 + j, U + 1 + int(q.integers(0, max(1, t))), 1, 1, "line")
    truss(s, 20, 246, U + 58, 9, 14); crane(s, 20, 246, U + 54, ((90, 8, 12, 5), (176, 4, 0, 0))); row(s, U, [("auto:node_iron_top", 50), ("wo:deco_14", 100), ("lootcrates" if 0 else "wo:deco_3", 146), ("minecrushermachine", 184), ("wo:container_9", 226)]); bay(s, 30, U, 200, 26)
    s.beam(560, U + 20, 690, U - 40, 5, G(s, "rib")); s.beam(560, U + 21, 690, U - 39, 1, G(s, "edge")); s.poly([(676, U - 26), (712, U - 26), (700, U - 46), (688, U - 46)], G(s, "frame"), fg=False)     # 废钢溜槽
    # 上层右：废料进港口，第二台磁吊，切割台
    machine(s, "sflgantry", 1174, R)
    for x, w, h in ((1020, 40, 16), (1066, 26, 24), (1100, 34, 12)): B(s, x, R, w, h, "frame"); B(s, x + 2, R + 1, w - 4, h - 3, "steelblades_tile6"); [B(s, x + 3 + j, R + h - 2, 2, 1 + j % 3, "steelblades_tile1") for j in range(0, w - 6, 3)]
    row(s, R, [("wreckturbines", 1046), ("wo:deco_15" if 0 else "wo:deco_14", 1084), ("wo:deco_9", 1122), ("SIV_shipNovakidEngineSmallFront", 1222), ("wreckgenerator", 1258), ("sb:canister_1", 1282)]); bay(s, 1020, R, 110, 26); bay(s, 1200, R, 80, 26)
    s.oct(1362, R, 112, 74, 12, G(s, "rib"), fg=False); s.oct(1367, R, 102, 68, 11, None, fg=False); [B(s, q, R, 2, 68, "rib") for q in (1400, 1434)]                                 # 进料闸：开着，看得见外面
    row(s, R, [("wo:deco_16", 1376), ("wreckturbine2", 1392), ("wo:deco_11", 1422), ("wo:container_12", 1446)]); bay(s, 1366, R, 104, 26)
    # 顶上：烟囱一根一个高度，后墙中段留空
    for x, y0, w in ((318, U + 96, 9), (476, U + 96, 6), (1196, R + 90, 8), (1262, R + 74, 11)): B(s, x, y0, w, H - 60 - y0, "skirt"); B(s, x + w // 2, y0, 1, H - 60 - y0, "line"); B(s, x - 2, y0, w + 4, 3, "trim2")
    for a, b, y in ((20, 250, M), (300, 580, M), (840, 1290, M), (20, 250, U), (300, 630, U), (1016, 1290, R), (1362, 1476, R), (1362, 1476, M)): s.glow(a, y + 8, b, y + 48, "fire" if y == M else "warm", 26)
    s.s = brick; s.glow(20, Y + 8, 690, Y + 56, "warm", 26); s.glow(796, Y + 10, 1300, Y + 56, "cool", 30); s.glow(1370, Y + 8, 1470, Y + 40, "warm", 22)


# ---- 引擎圣堂：供能和维护
def turbine(s, x, y, w, h=26):
    """卧式汽轮机：一节比一节粗，底座、轴承、进汽管"""
    c = y + 5 + h // 2; n = 5; a = w // n
    B(s, x - 2, y, w + 4, 5, "skirt"); B(s, x - 2, y + 4, w + 4, 1, "edge")
    for i in range(n): r = int(h / 2 * (.5 + .5 * (i + 1) / n)); B(s, x + i * a, c - r, a, 2 * r, "back"); [B(s, x + i * a + j, c - r, 1, 2 * r, "frame") for j in (0, 1, a // 2)]; B(s, x + i * a, c + r - 2, a, 1, "trim2"); B(s, x + i * a, c - r + 2, a, 1, "line")
    B(s, x - 8, c - 1, w + 14, 3, "rib"); B(s, x - 8, c, w + 14, 1, "line"); s.ring(x + w + 1, c, h // 2 - 3, h // 2 + 1, G(s, "frame")); bay(s, x, y, w, 20)


def breakers(s, x, y, n, h=34, order="bmivbm"):
    """配电墙：两三只柜子一组，柜子宽窄高低和门面都不一样；组与组之间换成汇流排、绝缘子架或仪表检修位，四周留空，看得见后面的船壳"""
    r = np.random.default_rng([x, y]); end = x + n * 9 + 2; q = x; k = 0; duct = y + h + 8; tops_ = []

    def cabinet(q, w, t, kind):
        B(s, q, y, w, t, "frame"); B(s, q + 1, y + 1, w - 2, t - 2, "dark"); B(s, q, y + t, w, 1, "edge")
        if kind == 0:                                       # 抽屉式：几只断路器
            for i, v in enumerate(range(y + 3, y + t - 5, 7)): B(s, q + 2, v, w - 4, 4, "skirt"); B(s, q + 3, v + 1, 2 if i % 3 else w - 6, 1, "line" if i % 3 != 1 else "rib")
        elif kind == 1:                                     # 通风柜：上半截百叶，下半截一扇门
            for v in range(y + t // 2 + 2, y + t - 3, 2): B(s, q + 2, v, w - 4, 1, "rib")
            B(s, q + 2, y + 2, w - 4, t // 2 - 2, "back"); B(s, q + w - 4, y + t // 4, 1, 3, "trim2")
        else:                                               # 刀闸柜：一道长手柄，一只小表
            B(s, q + w // 2, y + 5, 1, t - 16, "trim2"); B(s, q + w // 2 - 1, y + 4 + (t - 16) * 2 // 3, 3, 3, "edge"); B(s, q + 2, y + t - 8, w - 4, 5, "back"); B(s, q + 3, y + t - 6, 2, 1, "win")
        tops_.append((q + w // 2, y + t))

    def busbar(q, w):                                       # 三根裸露的铜排，高低错开，卡在绝缘座上
        for i, c in enumerate((q + 2, q + w // 2, q + w - 3)):
            t = h + (6, 14, 2)[i]; B(s, c, y + 5, 1, t - 5, "trim2"); B(s, c - 1, y, 3, 5, "rib")
            for v in range(y + 11 + i * 3, y + t - 2, 12): B(s, c - 1, v, 3, 2, "edge")
        B(s, q, y + 7, w, 1, "rib")

    def insul(q, w):                                        # 一座矮架，两串瓷瓶，垂下来的电缆
        B(s, q, y, w, 3, "frame"); B(s, q, y + 3, w, 1, "edge")
        for c, m_ in ((q + 2, 5), (q + w - 3, 3)):
            for v in range(m_): B(s, c - 1, y + 4 + v * 3, 3, 2, "post"); B(s, c, y + 6 + v * 3, 1, 1, "rib")
        a, b = (q + 2, y + 19), (q + w - 3, y + 13)
        for c in range(a[0], b[0] + 1): u = (c - a[0]) / max(1, b[0] - a[0]); B(s, c, int(a[1] + (b[1] - a[1]) * u - 5 * math.sin(u * math.pi)), 1, 1, "rib")
        s.beam(a[0], a[1], a[0], duct, 1, G(s, "rib")); s.beam(b[0], b[1], b[0], y + h - 4, 1, G(s, "rib")); B(s, b[0], y + h - 5, end - b[0] if k > 5 else 6, 1, "rib")

    def meter(q, w):                                        # 检修位：一只大表、几只小灯、开着的线盒
        c = q + w // 2; v = y + 20; s.ring(c, v, 3, 5, G(s, "frame")); s.ring(c, v, 0, 3, G(s, "dark")); s.beam(c, v, c + 2, v + 2, 1, G(s, "line")); B(s, c, v + 5, 1, duct - v - 5, "rib")
        B(s, q + 1, y + 7, w - 2, 6, "frame"); B(s, q + 2, y + 8, w - 4, 4, "dark"); [B(s, q + 3 + i * 2, y + 9 + i % 2, 1, 2, ("line", "win", "edge")[i % 3]) for i in range((w - 5) // 2)]; B(s, c - 1, y, 2, 7, "rib")

    while q < end - 7:
        m = 2 + int(r.integers(0, 2))
        for i in range(m):
            w = (8, 10, 7, 9)[(k + i * 3) % 4]
            if q + w > end: break
            cabinet(q, w, h - (0, 9, 4, 14, 6)[(k * 2 + i) % 5], (k + i) % 3); q += w + (1 if i % 2 == 0 else 0)
        q += 3; w = 12 + 2 * (k % 2)
        if q + w > end: break
        {"b": busbar, "m": meter, "i": insul, "v": busbar}[order[k % len(order)]](q, w); q += w + 3; k += 1
    for c, t in tops_[::2]: B(s, c, t + 1, 1, duct - t - 1, "rib")          # 不是每只柜子都往上接线
    B(s, x + 4, duct, max(8, tops_[-1][0] - x), 1, "rib"); [B(s, c, duct - 1, 2, 3, "frame") for c in range(x + 10, tops_[-1][0], 26)]
    bay(s, x, y, n * 9, 18)


def engine(s, Y):
    W, H, m = s.W, s.H, s.m; T1, T2, T3 = Y + 76, Y + 160, Y + 240; C = 750
    # 左翼只有两层高厅，右翼四层，都通井道
    s.terrace(14, 300, T2, 10); s.terrace(1200, W - 14, T1); s.terrace(1200, W - 14, T2); s.terrace(1290, W - 14, T3); s.bridge(1186, 1290, T3)
    s.terrace(370, 688, T1, 10); s.terrace(812, 1130, T1, 10); s.terrace(470, 700, T2 + 14, 10); s.terrace(800, 1030, T2 + 14, 10); s.bridge(688, 812, T1); s.bridge(700, 800, T2 + 14)
    s.shaft(316, Y, T2, (T1,)); s.shaft(1164, Y, T3, (T1, T2)); s.bridge(341, 370, T1); s.bridge(1130, 1161, T1); s.bridge(341, 470, T2, False); s.bridge(1030, 1161, T2, False); s.flight(455, T2, 14, 1); s.flight(1044, T2, 14, -1)
    # 主堆：十二座环堆的能量都并到中间这一座，堆顶三股导管接上去
    B(s, C - 50, Y, 100, 26, "back"); B(s, C - 50, Y + 26, 100, 1, "trim2"); [m_light(s, C + q, Y + 7, "cool") for q in (-38, -14, 14, 38)]      # 基座的缝里看得见墙，不漏远景；脚下照亮
    great(s, "sflheartcore", C, Y, 112, 176, [("sflcoreglow", q, h) for q, h in ((0, 23), (0, 50), (0, 76), (-8, 114), (0, 122), (9, 130))])
    for q, w in ((C - 22, 9), (C, 15), (C + 22, 9)):
        B(s, q - w // 2, Y + 170, w, 134, "rib"); B(s, q - 1, Y + 170, 3, 134, "line"); [B(s, q - w // 2 - 1, v, w + 2, 4, "frame") for v in range(Y + 194, Y + 300, 30)]
    for y in (Y + 206, Y + 262): B(s, C - 34, y, 68, 5, "frame"); B(s, C - 34, y + 2, 68, 1, "edge")
    for d in (-1, 1):                                                                                        # 两边楼板的收边：斜撑托住板头，板头立一根灯柱
        a = C + 62 * d; s.beam(a, T1 - 11, a - 9 * d + (18 * d), T1 - 30, 3, G(s, "frame")); B(s, a + (0 if d > 0 else -2), T1, 2, 12, "frame"); B(s, a + (0 if d > 0 else -2), T1 + 10, 2, 2, "line"); m.obj(a, T1 + 13, "sfllight_fire")
    V = Y + 108                                                                                              # 观景桥：正对堆芯。左边一部小升降井停三层，右边一架长梯
    s.shaft(645, T1, T2 + 14, (V,)); s.bridge(671, 838, V); s.bridge(700, 800, V, True); rungs(s, 830, T1, V); [s.beam(q, V - 2, r, V - 16, 2, G(s, "frame")) for q, r in ((690, 672), (810, 828))]
    row(s, V, [("as:telescope_1", 684), ("mi:metroBench", 676), ("mi:metroBench", 820)]); m.obj(676, V + 6, "sfllight_cool"); m.obj(824, V + 6, "sfllight_cool"); clearway(s, 690, V, 812, V + 30)
    for y, xs in ((Y, (410, 540, 960, 1090)), (T1, (440, 600, 880, 1060)), (T2 + 14, (520, 650, 850, 980))):
        for i, x in enumerate(xs):
            s.mid("sflreactor", x, y, force=True); clearway(s, x - 34, y, x + 34, y + 40); y == Y and keep(s, x - 36, x + 36); d = 1 if x < C else -1; o = 74 if y == T2 + 14 else 64 if i in (0, 3) else 58
            pipe(s, [(x, y + 58), (x, y + o - 2 + 4), (C - 22 * d, y + o + 2)] if 0 else [(x - 2, y + 60), (x - 2, y + o)] + [(C - (50 if y < T2 else 30) * d, y + o)], 4)
        row(s, y, [("wo:deco_2" if 0 else "sb:deco_6", xs[0] + 66), ("wo:deco_16", xs[2] + 56)])
    # 左下：三座冷却塔，前面一条巡检走道
    for x, w, h, g in ((60, 52, 96, "line"), (142, 40, 122, None), (228, 62, 84, "exousia_tile28")): vessel(s, x, Y, w, h, 9, g)
    pipe(s, [(60, Y + 107), (60, Y + 134), (228, Y + 134), (228, Y + 95)], 5); catwalk(s, 20, 304, T1, (100, 268), Y, 40)
    row(s, Y, [("steamboiler1", 28), ("sflx_engine_coolant", 92), ("steamboiler3", 180), ("wo:deco_17", 118), ("outpostgenerator", 200), ("steamboiler2", 286)]); bay(s, 20, Y, 270, 24); bay(s, 40, T1, 220, 20)
    # 左上：汽轮机厅
    turbine(s, 36, T2, 100, 34); turbine(s, 166, T2, 80, 24); truss(s, 20, 298, T2 + 62, 9, 16); crane(s, 20, 298, T2 + 58, ((92, 8, 20, 5), (214, 14, 0, 0)))
    row(s, T2, [("metallicmachine5", 150), ("wo:deco_18", 262), ("sflx_engine_gauges" if 0 else "wo:console_2", 276)])
    # 右翼：下层维修坞，二层配电，三层值班和祭台，顶层排汽
    crane(s, 1204, 1480, Y + 46, ((1262, 8, 24, 6), (1330, 20, 0, 0), (1420, 12, 14, 8)))
    s.oct(1226, Y, 74, 40, 10, G(s, "frame"), fg=False); s.oct(1230, Y, 66, 36, 9, G(s, "dark"), fg=False); s.ring(1262, Y + 17, 9, 14, G(s, "rib")); s.ring(1262, Y + 17, 4, 6, G(s, "line"))      # 拆开检修的一座堆：只剩壳
    row(s, Y, [("wo:deco_9", 1244), ("wo:deco_5", 1318), ("auto:lathe_1", 1346), ("sflx_engine_piston", 1376), ("wo:container_7", 1396), ("auto:generator", 1420), ("wo:deco_6", 1448)]); bay(s, 1230, Y, 70, 26); bay(s, 1330, Y, 130, 24)
    breakers(s, 1212, T1, 13, 38); breakers(s, 1358, T1, 5, 28, "mib"); breakers(s, 1424, T1, 5, 46, "ibm"); row(s, T1, [("wo:console_1", 1340), ("sb:deco_5", 1414)])
    cabin(s, 1214, T2, 76, 12, 0, [("wo:console_2", 1226), ("xt:console_1", 1244), ("sfld_engine_seat", 1236), ("metallicmachine3", 1262), ("wo:deco_8", 1280)]); tops(s, 1214, T2 + 14, 76, T2)
    arcade(s, 1312, 1468, T2, 44, 30, 6, "back"); row(s, T2, [("sflx_engine_altar", 1390), ("wo:deco_3" if 0 else "steamboiler2", 1330), ("steamboiler2", 1450)]); [m.obj(q, T2 + 20, "sfllight_fire") for q in (1372, 1408)]; bay(s, 1312, T2, 150, 26)
    for x, w, h in ((1310, 24, 50), (1350, 34, 74), (1396, 20, 38), (1430, 30, 62)): B(s, x, T3, w, h, "skirt"); B(s, x + 2, T3, 1, h, "post"); B(s, x + w // 2 - 1, T3 + 6, 3, h - 12, "line"); B(s, x - 2, T3 + h, w + 4, 3, "trim2")
    row(s, T3, [("wo:deco_17", 1342), ("steamboiler1", 1390), ("wo:deco_18", 1424)]); bay(s, 1300, T3, 170, 20)
    for a, b, y in ((20, 300, Y), (20, 300, T1), (20, 300, T2), (1204, 1480, Y), (1204, 1480, T1), (1300, 1480, T2), (1300, 1480, T3)): s.glow(a, y + 8, b, y + 44, "warm", 26)


# ---- 船坞：检修和空港
def hangar(s, x, y, w, h, k="back"):
    """拱顶机库：前面敞开，拱肋一道一道，顶上一条天窗"""
    r = h // 2
    for i in range(w):
        u = abs((i + .5) / w * 2 - 1); t = int(h - r + r * (1 - u * u) ** .5); B(s, x + i, y, 1, t, k); F(s, x + i, y + t, 1, 2, "shell"); B(s, x + i, y + t, 1, 2, "shell"); B(s, x + i, y, 1, 3, "skirt"); B(s, x + i, y + 3, 1, 1, "edge")
        if i % 16 in (0, 1): B(s, x + i, y, 1, t, "post")
        elif u < .55: B(s, x + i, y + t - 9, 1, 4, "win")
    s.block(x - 1, y + h - r, w + 2, r + 4)


def boxes(s, x, y, cols, seed=1, w=24, h=9):
    """集装箱堆场。方块画的假箱只占位置，别的陈设照原样避让；存盘前拆掉，换成一箱一图的货柜（access.freight）"""
    box = slice(y, y + max(cols) * h + 1), slice(x - 1, x + len(cols) * (w + 2) + 3); old = s.m.bg[box].copy()
    r = np.random.default_rng([x, seed]); C = [("workshop_tile8", "workshop_tile13"), ("aurea_tile13", "aurea_tile4"), ("hephaestus_tile5", "hephaestus_tile3"), ("orion_tile9", "orion_tile13"), ("steelblades_tile6", "steelblades_tile7"), ("elysia_tile2", "elysia_tile4")]; last = -1
    for i, n in enumerate(cols):
        for j in range(n):
            c = int(r.integers(len(C))); c = (c + 1) % len(C) if c == last else c; last = c; a, b = C[c]; q = x + i * (w + 2) + int(r.integers(0, 3)); f = y + j * h
            B(s, q, f, w, h - 1, a); B(s, q, f, w, 1, "frame"); B(s, q, f + h - 2, w, 1, b); [B(s, q + v, f + 1, 1, h - 3, "frame") for v in range(3, w - 1, 4)]; B(s, q + w - 7, f + 2, 5, h - 5, b); B(s, q + w - 5, f + 2, 1, h - 5, "frame"); B(s, q, f, 1, h - 1, "trim2"); B(s, q + w - 1, f, 1, h - 1, "trim2")
    drawn = s.m.bg[box].copy(); s.m.__dict__.setdefault("after", []).append((unbox, box, old, drawn)); bay(s, x, y, len(cols) * (w + 2), 20)


def unbox(m, box, old, drawn):
    q = m.bg[box]; mine = (q == drawn) & (drawn != old); q[mine] = old[mine]


def dock_wings(s, Y, T1, T2, T3):
    W, m = s.W, s.m
    # 左翼检修：底层干船坞，二层发动机，三层气密试验，顶层调度塔
    hangar(s, 24, Y, 176, 56); hulk(s, 58, Y + 1, 112, 24)
    catwalk(s, 40, 180, Y + 26, (44,), Y); row(s, Y, [("sflx_dock_pump", 60), ("wo:deco_9", 92), ("arcana_misc_yellowScaffold", 124), ("wo:container_7", 156), ("arcana_misc_yellowScaffold", 176)]); bay(s, 30, Y, 160, 40)
    boxes(s, 214, Y, (3, 1, 4, 2)); row(s, Y, [("wo:deco_13", 246), ("au:storage_11", 300)])
    crane(s, 20, 326, T1 + 46, ((74, 10, 26, 8), (170, 18, 0, 0), (270, 6, 18, 5))); B(s, 30, T1, 280, 34, "back"); [B(s, q, T1, 3, 40, "post") for q in range(30, 312, 40)]; B(s, 30, T1 + 34, 283, 2, "trim2")
    for i, x in enumerate((52, 132, 212)): s.ring(x, T1 + 17, 9, 12, G(s, "frame")); s.ring(x, T1 + 17, 5, 7, G(s, "line")) if i != 1 else None
    row(s, T1, [("sflx_dock_nozzle", 52), ("wo:deco_5", 92), ("arcana_exousia_ship_booster_1", 132), ("auto:lathe_1", 172), ("sflx_dock_nozzle", 212), ("wo:deco_9", 248), ("arcana_exousia_props_deco_5", 286)]); bay(s, 30, T1, 280, 26)
    for x, w, h in ((56, 40, 40), (118, 34, 30), (178, 46, 46)): s.ring(x, T2 + h // 2 + 4, h // 2 - 2, h // 2 + 2, G(s, "shell")); s.ring(x, T2 + h // 2 + 4, 0, h // 2 - 2, G(s, "dark")); s.ring(x, T2 + h // 2 + 4, h // 2 - 6, h // 2 - 5, G(s, "line")); B(s, x - 10, T2, 20, 5, "frame")
    cabin(s, 224, T2, 84, 12, 0, [("sflx_dock_suits", 236), ("sflx_dock_suits", 262), ("au:storage_10", 280), ("or:deco_14", 296)]); tops(s, 224, T2 + 14, 84, T2)
    row(s, T2, [("or:deco_18", 88), ("or:deco_14", 146), ("wo:deco_18", 208)]); bay(s, 30, T2, 180, 26)
    B(s, 150, T3, 26, 58, "back"); [B(s, q, T3, 2, 62, "post") for q in (150, 174)]; [B(s, 152, v, 22, 1, "edge") for v in range(T3 + 6, T3 + 58, 8)]
    cabin(s, 126, T3, 74, 14, 34, [("xt:console_1", 140), ("au:deco_8", 154), ("au:mission_2", 170), ("or:console_4", 184)], -1); tops(s, 126, T3 + 50, 74, T3 + 34); row(s, T3, [("outpostradardish", 60), ("au:deco_20", 90), ("solarpanel", 230), ("outpostradardish", 268), ("or:server_2", 162)]); bay(s, 40, T3, 60, 20); bay(s, 220, T3, 80, 20)
    # 右翼空港：底层货场，二层分拣，三层登船口，顶层燃料
    boxes(s, 1338, Y, (2, 4, 5, 3, 5, 1), 3); crane(s, 1334, 1560, Y + 52, ((1500, 12, 24, 7),)); row(s, Y, [("wo:deco_12", 1392), ("au:storage_12", 1444), ("wo:deco_16", 1346)])
    for f, a, b in ((T1 + 5, 1340, 1560), (T1 + 19, 1420, 1670)): B(s, a, f, b - a, 2, "rib"); B(s, a, f + 2, b - a, 1, "line"); [B(s, q, T1, 2, f - T1, "frame") for q in range(a + 4, b, 22)]; [B(s, q, f + 3, 7, 5, ("workshop_tile13", "aurea_tile13", "orion_tile9")[q % 3]) or B(s, q, f + 3, 7, 1, "frame") for q in range(a + 9, b - 9, 19)]
    s.beam(1558, T1 + 6, 1590, T1 + 19, 3, G(s, "rib")); s.oct(1500, T1, 36, 30, 5, G(s, "frame"), fg=False); s.oct(1504, T1 + 3, 28, 23, 4, G(s, "dark"), fg=False); [B(s, q, T1 + 4, 1, 14, "line") for q in range(1507, 1531, 3)]      # 安检门帘
    row(s, T1, [("wo:deco_11", 1370), ("auto:assembler_1", 1450), ("wo:container_9", 1560), ("au:storage_11", 1620), ("wo:deco_14", 1650)]); bay(s, 1340, T1, 320, 22)
    B(s, 1340, T2, 330, 40, "back"); B(s, 1340, T2 + 40, 330, 2, "trim2")
    for i, x in enumerate((1356, 1440, 1524, 1608)):                                                                                                       # 四个登船口，各有一扇看得见外面的窗
        s.oct(x, T2 + 6, 44, 30, 6, G(s, "frame"), fg=False); s.oct(x + 2, T2 + 8, 40, 26, 5, None, fg=False); B(s, x + 21, T2 + 8, 2, 26, "frame"); B(s, x + 52, T2, 14, 16, "frame"); B(s, x + 54, T2, 10, 14, "dark"); B(s, x + 54, T2 + 18, 10, 3, "line" if i != 2 else "rib")
    s.pin("sflx_dock_berths", 1500, T2 + 24) if 0 else None; row(s, T2, [("mi:metroBench", 1368), ("mi:metroBench", 1384), ("mi:vendingMachine_3", 1430), ("mi:metroBench", 1470), ("au:storage_3", 1514), ("mi:metroBench", 1548), ("mi:metroBench", 1564), ("au:deco_20", 1600), ("mi:metroBench", 1636)]); bay(s, 1340, T2, 330, 24)
    for x, w, h in ((1366, 40, 40), (1424, 52, 54), (1492, 36, 34), (1552, 60, 48), (1630, 44, 60)): vessel(s, x, T3, w, h, 6, "line" if w > 40 else None, "shell")
    pipe(s, [(1366, T3 + 52), (1366, T3 + 70), (1630, T3 + 70)], 4); row(s, T3, [("wo:deco_17", 1396), ("sflx_dock_pump", 1460), ("wo:deco_18", 1516), ("wo:deco_17", 1594)]); bay(s, 1350, T3, 300, 20)
    for a, b in ((20, 326), (1334, W - 20)):
        for y in (Y, T1, T2, T3): s.glow(a, y + 8, b, y + 46, "cool" if a > 900 else "warm", 26)


# ---- 夜市：摊子、备餐、冷库
WARES = {"marketstall1": "greens", "marketstall2": "fruit", "marketstall3": "grain", "as:deco_3": "wok", "ru:deco_12": "potter", "nt:stall_1": "potions", "nt:stall_2": "herbs", "as:deco_4": "yarn", "lu:deco_9": "tea", "ru:deco_11": "curios", "sflx_market_tank": "tackle"}      # 摊上的主货 -> 货单


def stall(s, x, y, w, sign, goods, c=("lunar_tile14", "lunar_tile1"), loft=True):
    """一个摊：柜台后面是货，头上是条纹篷，再上面一间放货的小阁楼"""
    B(s, x, y, w, 9, "back"); B(s, x, y, w, 3, "skirt"); [B(s, q, y, 1, 13, "post") for q in (x, x + w - 1)]
    for i in range(w + 4): B(s, x - 2 + i, y + 9 + (0 if 2 < i < w + 1 else -1), 1, 3, c[(i // 3) % 2])
    B(s, x - 2, y + 12, w + 4, 1, "trim2")
    if loft: B(s, x + 2, y + 13, w - 4, 8, "back"); B(s, x + 2, y + 21, w - 4, 2, "shell"); B(s, x + 4, y + 15, w // 3, 4, "win")
    if sign: s.pin(sign, x + w * .68 if loft else x + w / 2, y + 15)
    q = x + 1
    for n in goods:
        v = s.put(n, q, y); q += v + 1
    s.lamp("sfld_market_hang", x + w // 2, y + 9) if 0 else m_light(s, x + w // 2, y + 7); bay(s, x, y, w, 12); th = WARES.get(goods[0])
    if th: import shops; from town import full; shops.site(s, th, x - 1, x + w + 1, y, y, "^" + full(goods[0]) + "$", False)


def m_light(s, x, y, k="warm"): s.m.obj(int(x), int(y), "sfllight_" + k)


def hoods(s, x, y, w, things, duct):
    """明档厨房：一排灶，每两口灶一只烟罩，全并进上面一根风管"""
    B(s, x, y, w, 14, "back"); B(s, x, y, w, 4, "shell"); B(s, x, y + 4, w, 1, "edge"); q = x + 2; i = 0
    B(s, x, duct, w, 6, "rib"); B(s, x, duct + 2, w, 1, "line")
    for a in range(x + 4, x + w - 18, 24): s.poly([(a, y + 9), (a + 18, y + 9), (a + 12, y + 17), (a + 6, y + 17)], G(s, "frame"), fg=False); B(s, a, y + 8, 19, 1, "trim2"); B(s, a + 7, y + 17, 5, duct - y - 17, "rib"); m_light(s, a + 9, y + 7)
    while q < x + w - 6: v = s.put(things[i % len(things)], q, y); i += 1; q += v + 2 + int(s.rng.integers(0, 4))
    bay(s, x, y, w, 14); s.__dict__.setdefault("kitchens", []).append((x - 2, y - 1, x + w + 2, y + 16))      # 后厨，不对外卖


def market_up(s, Y, T):
    W, m = s.W, s.m; r = s.rng; ne = ["mi:neonSign_1", "mi:neonSign_4", "or:walldeco_7", "mi:neonSign_3", "mi:neonSign_6", "or:walldeco_9", "mi:neonSign_5", "or:walldeco_8"]
    C = [("lunar_tile14", "lunar_tile1"), ("orion_tile14", "exousia_tile17"), ("hephaestus_tile3", "aurea_tile1"), ("bleuark_tile12", "exousia_tile17"), ("astral_tile8", "hephaestus_tile5")]
    wares = [["marketstall1", "tomatobasket", "carrotbasket"], ["as:deco_3", "cookingpot"], ["ru:deco_12", "as:pot_1", "as:pot_2"], ["nt:stall_1", "nt:potion_1"], ["marketstall3", "ricebasket", "burlapsack"], ["mi:cafeVendor"], ["as:deco_4", "wickerbasket1", "yarnbasket"], ["lu:deco_9", "teapot1", "lu:chair_5"], ["ru:deco_11", "as:pot_2", "burlapsack"], ["nt:stall_2", "nt:potion_5"], ["marketstall2", "orangebasket"], ["ly:vendor_3", "ly:vendor_5"], ["mi:vendingMachine_2", "mi:vendingMachine_3"], ["sflx_market_tank", "medievalbucket"]]
    # 二层：摊街，一个挨一个，宽窄不同
    k = 0
    for a, b in ((22, 526), (1062, W - 22)):
        x = a
        while x < b - 22:
            w = int(r.integers(17, 27)); stall(s, x, T[0], w, ne[k % len(ne)] if k % 2 else None, wares[k % len(wares)], C[k % len(C)], k % 3 != 1); k += 1; x += w + int(r.integers(7, 16))
    # 三层左：备餐厨房；三层右：冷库和干货仓
    fire = ["cookingpot", "mi:urbanStoveCounter_1", "tomatobasket", "lu:storage_5", "carrotbasket", "campfire" if 0 else "mi:urbanLongTable_1", "floursack", "sflx_market_ramen", "dishstack", "ricebasket"]
    y = T[1]; hoods(s, 24, y, 150, fire, y + 34); hoods(s, 196, y, 156, fire[4:] + fire[:4], y + 28); racks(s, 400, y, 112, 3, 9, [["burlapsack", "floursack", "ricebasket", None, "burlapsack"], ["wickerbasket1", "orangebasket", "applebasket", None], ["tomatobasket", None, "carrotbasket", "eggbasket"], [None, "wickerbasket3"]], (404,))
    with Style(s, dict(back="orion_tile7", shell="orion_tile10", skirt="orion_tile5", win="orion_tile13", edge="orion_tile13")):
        cabin(s, 1226, y, 118, 26, 0, [("arcana_exousia_modern_fridge_2", 1240), ("arcana_exousia_modern_fridge_2", 1250), ("ly:storage_3", 1268), ("arcana_exousia_modern_storage_7", 1290), ("ly:storage_2", 1310), ("milkcarton", 1322), ("arcana_exousia_modern_fridge_2", 1332)], glass=False); tops(s, 1226, y + 28, 118, y)
        for q in range(1236, 1336, 9): B(s, q, y + 13, 1, 11, "frame"); B(s, q - 2, y + 9 + q % 4, 5, 5, ("hephaestus_tile3", "lunar_tile14", "orion_tile9")[q % 3])              # 挂着的整扇肉和鱼
    racks(s, 1362, y, 108, 4, 8, [["burlapsack", "ricebasket", "floursack"], ["wickerbasket3", None, "yarnbasket"], ["as:pot_1", "as:pot_2", None], ["orangebasket", None, "applebasket"], []], (1366, 1460)); hoods(s, 1490, y, 90, fire[2:], y + 30)
    row(s, y, [("fumerchantcart", 1080), ("marketcart1", 1106), ("ly:storage_9", 1160)]); bay(s, 1070, y, 110, 16)
    # 顶层：左边露天食桌，右边游乐和水族
    y = T[2]
    for i, x in enumerate(range(34, 340, 38)): B(s, x, y, 2, 14, "post"); s.poly([(x - 13, y + 14), (x + 15, y + 14), (x + 3, y + 21), (x - 1, y + 21)], C[i % 5][0], fg=False); row(s, y, [("sfld_market_table", x + 1), ("sfld_market_seat", x - 5), ("sfld_market_seat", x + 8)]); m_light(s, x + 1, y + 12)
    bay(s, 30, y, 310, 16)
    with Style(s, dict(back="horizon_tile5", shell="horizon_tile8")):
        B(s, 1236, y, 340, 26, "back"); B(s, 1236, y + 26, 340, 2, "shell"); [B(s, q, y + 20, 9, 2, "win") for q in range(1244, 1566, 18)]; [B(s, q, y, 2, 26, "post") for q in range(1236, 1580, 57)]
    row(s, y, [("sflx_market_claw", 1252), ("sflx_market_claw", 1264), ("sflx_market_claw", 1276), ("sc:storage_6", 1306), ("sflx_market_tank", 1346), ("sflx_market_tank", 1366), ("pagodaaquarium", 1392), ("ne:deco_4", 1424), ("sc:deco_1", 1448), ("sc:deco_2", 1470), ("saloonpiano", 1510), ("mi:vendingMachine_1", 1548)]); s.glow(1244, y + 8, 1570, y + 18, "cool", 24); bay(s, 1240, y, 330, 20)


# ---- 七族街：七种屋子，底层是工坊，二层是茶社和酒馆，顶层是仪式
def eaves(s, x, y, w, k="roof", up=7):
    """翘檐：一层比一层窄，两角往上挑"""
    for i in range(up):
        o = 7 - i * 2 if i < 4 else -(i - 3) * 5
        if w + 2 * o > 6: F(s, x - o, y + i, w + 2 * o, 1, k); B(s, x - o, y + i, w + 2 * o, 1, k)
    for q in (x - 9, x + w + 7): F(s, q, y + 1, 2, 1, "trim2"); F(s, q - (1 if q < x else -1), y + 2, 1, 1, "trim2")


def teahall(s, x, y, w, h, things, rope=True):
    """鲛人：架在矮桩上的敞厅，纸门一扇一扇，檐下挂灯"""
    F(s, x - 4, y, w + 8, 1, "plat"); [B(s, q, y - 0, 2, 1, "post") for q in range(x, x + w, 8)]; f = y + 1
    B(s, x, f, w, h, "back"); [B(s, q, f, 1, h, "post") for q in range(x, x + w, 9)]; B(s, x, f + h - 3, w, 1, "edge")
    for i, q in enumerate(range(x + 1, x + w - 8, 9)): i % 3 != 1 and (B(s, q + 1, f + 1, 6, h - 5, "win"), [B(s, q + 1, v, 6, 1, "frame") for v in range(f + 3, f + h - 5, 3)])
    eaves(s, x, f + h, w); row(s, f, things); s.glow(x + 5, f + 6, x + w - 4, f + 7, "warm", 12); bay(s, x, f, w, h)


def vinehut(s, x, y, w, h, things, leaf="polar_tile4", ribs="gaea_tile4"):
    """叶族：几根活的藤弯成穹顶，中间不封，顶上开花"""
    c = x + w // 2
    for i in range(w):
        u = (i + .5) / w * 2 - 1; t = int(h * (1 - u * u) ** .5) + 1; e = int(2 * math.sin(i * .9)); B(s, x + i, y, 1, t, "back") if abs(u) > .3 or i % 5 else None; F(s, x + i, y + max(8, t) + e, 1, 2, leaf) if t > 9 else None; B(s, x + i, y + t + e, 1, 2, leaf)
        if i % 11 == 5: [B(s, x + i + int(3 * math.sin(v / 5)), y + v, 2, 1, ribs) for v in range(t)]
        if i % 7 == 3 and t > 14: [B(s, x + i, y + t - v, 1, 1, leaf) for v in range(3 + i % 6)]
    row(s, y, things); s.glow(c - w // 4, y + 8, c + w // 4 + 1, y + 9, "leaf", 14); s.block(x, y + 8, w, h); bay(s, x + 4, y, w - 8, 14)


def castle(s, x, y, w, h, things, towers=(0, 1), gate=None):
    """电子人：城墙、垛口、拱门和两座塔。墙在后面，路从门里穿过去"""
    B(s, x, y, w, h, "shell"); [B(s, x + q + (v % 4) * 2, y + v, 3, 1, "back") for v in range(2, h, 3) for q in range(0, w - 8, 9)]
    [B(s, q, y + h, 4, 3, "shell") for q in range(x, x + w - 3, 7)]; B(s, x, y + h - 2, w, 1, "trim2")
    for a in range(x + 8, x + w - 20, 30):
        for i in range(18): u = abs((i + .5) / 9 - 1); B(s, a + i, y, 1, int(9 + 7 * (1 - u * u) ** .5), "back")
        B(s, a + 8, y + 9, 2, 5, "win")
    for k in towers:
        q = x - 4 if k == 0 else x + w - 12; B(s, q, y, 16, h + 16, "shell"); B(s, q + 2, y + 1, 12, h + 13, "back"); [B(s, q - 1 + i, y + h + 16, 4, 3, "shell") for i in (0, 7, 14)]; B(s, q + 6, y + h + 4, 4, 7, "win"); B(s, q - 1, y + h + 14, 18, 2, "trim2"); s.poly([(q + 8, y + h + 19), (q + 8, y + h + 30), (q + 18, y + h + 26)], G(s, "roof"), fg=False)
    row(s, y, things); s.glow(x + 6, y + 9, x + w - 5, y + 10, "warm", 16); bay(s, x, y, w, 16)


def ziggurat(s, x, y, w, n, things, top=None):
    """翼族：阶梯神庙，两边的台阶能走上去，底下穿堂而过"""
    st = max(4, (w // 2 - 9) // n)
    for i in range(n):
        a, b = x + i * st, x + w - i * st; B(s, a, y + i * 2, b - a, 2, "shell" if i % 2 else "slab"); B(s, a, y + i * 2 + 1, b - a, 1, "edge")
        for q in (a, b - st): F(s, q, y + i * 2 + 1, st, 1, "plat")
    a, b, f = x + n * st, x + w - n * st, y + n * 2; F(s, a - 1, f - 1, b - a + 2, 1, "plat"); [B(s, q, f, 3, 12, "shell") for q in (a, b - 3)]; B(s, a - 2, f + 12, b - a + 4, 2, "slab"); B(s, a, f + 14, b - a, 2, "edge"); B(s, a + 3, f, b - a - 6, 12, "back")
    c = x + w // 2; B(s, c - 9, y, 18, min(11, n * 2 - 3), "dark") if n > 5 else None; row(s, y, things); top and row(s, f, [(top, c)]); s.glow(c - 1, f + 8, c + 1, f + 9, "warm", 4); s.glow(x + 10, y + 5, x + w - 8, y + 6, "warm", 22); s.block(a - 2, f, b - a + 4, 14); bay(s, x, y, w, 10)


def labblock(s, x, y, w, h, things, rails=3):
    """猿族：编号的实验楼，横条窗、外挂管道、监视屏"""
    B(s, x, y, w, h, "back"); B(s, x, y + h, w, 3, "shell"); B(s, x + w // 3, y + h + 3, w // 4, 6, "shell"); B(s, x + w // 3 + 3, y + h + 9, 1, 12, "trim2")
    for v in range(y + 13, y + h - 5, 9): B(s, x + 2, v, w - 4, 4, "frame"); [B(s, q, v + 1, 6, 2, "win" if (q * 7 + v) % 5 else "dark") for q in range(x + 4, x + w - 8, 8)]
    for i in range(rails): B(s, x + w + 1 + i * 3, y, 2, h - i * 6, "rib"); B(s, x + w - 2, y + h - i * 6, 5 + i * 3, 2, "rib")
    B(s, x, y, w, 3, "skirt"); B(s, x, y + 3, w, 1, "trim2"); row(s, y, things); s.glow(x + 6, y + 8, x + w - 5, y + 9, "cool", 14); bay(s, x, y, w, 12)


def saloon(s, x, y, w, h, things, tank=True):
    """星之子：假门脸、廊檐、水塔"""
    B(s, x, y, w, h, "back"); B(s, x + 6, y + h, w - 12, 7, "shell"); B(s, x + 14, y + h + 7, w - 28, 3, "shell"); B(s, x + 10, y + h + 2, w - 20, 3, "win"); B(s, x, y + h - 1, w, 2, "trim2")
    s.poly([(x - 6, y + 11), (x + w + 5, y + 11), (x + w, y + 14), (x, y + 14)], G(s, "roof"), fg=False); [B(s, q, y, 1, 11, "post") for q in range(x - 5, x + w + 5, 11)]
    [B(s, q, y + 17, 5, h - 21, "frame") or B(s, q + 1, y + 18, 3, h - 23, "win") for q in range(x + 5, x + w - 8, 12)]
    if tank: q = x + w + 8; [s.beam(q + d, y, q + 8 + d // 4, y + 26, 1, G(s, "post")) for d in (0, 16)]; B(s, q, y + 26, 18, 14, "shell"); [B(s, q, v, 18, 1, "trim2") for v in (y + 28, y + 34, y + 38)]; s.poly([(q - 2, y + 40), (q + 19, y + 40), (q + 9, y + 47), (q + 8, y + 47)], G(s, "roof"), fg=False)
    row(s, y, things); s.glow(x + 5, y + 8, x + w - 4, y + 9, "warm", 14); bay(s, x, y, w, 12)


def dome(s, x, y, w, things, mast=True):
    """人类：半球形的前哨工坊，一格一格的蒙皮，门廊和天线"""
    r = w / 2
    for i in range(w):
        u = (i + .5) / r - 1; t = int(r * .8 * (1 - u * u) ** .5) + 2; B(s, x + i, y, 1, t, "back" if i % 9 else "post"); B(s, x + i, y + t, 1, 2, "shell")
        for v in range(y + 11, y + t, 8): B(s, x + i, v, 1, 1, "edge")
    B(s, x + w // 2 - 7, y + 12, 14, 6, "frame"); B(s, x + w // 2 - 6, y + 13, 12, 4, "win")
    if mast: B(s, x + w // 2, y + int(r * .8) + 3, 1, 16, "trim2"); [B(s, x + w // 2 - j, y + int(r * .8) + 8 + j * 4, 2 * j + 1, 1, "trim2") for j in (1, 2, 1)]
    row(s, y, things); s.glow(x + 8, y + 8, x + w - 7, y + 9, "cool", 14); bay(s, x + 3, y, w - 6, 12)


def races(s, Y, B7):
    """B7 = 七族的砖。每族一段，三层：工坊、茶社、仪式。楼板高低不同，之间有桥"""
    W, m = s.W, s.m; n = 7; span = (W - 40) // n
    H1 = [92, 78, 104, 86, 98, 80, 92]; H2 = [78, 74, 80, 84, 76, 72, 78]; prev = None
    for i, (nm, st) in enumerate(B7):
        a = 20 + i * span; b = a + span - 12; y1 = Y + H1[i]; y2 = y1 + H2[i]; dk = dict(st, mass=st["shell"], inset=st["back"], street=st["slab"]); s.terrace(a, b, y1, 8, dk); s.terrace(a + 24, b - 24, y2, 8, dk); s.shaft(b - 54, Y, y2, (y1,)); L = a + 4; R = b - 62
        with Style(s, st):
            if nm == "hylotl":
                teahall(s, L + 4, Y, 62, 16, [("lu:crafting_1", L + 14), ("sflx_races_hylotl", L + 30), ("lu:deco_9", L + 48), ("zenteatray", L + 58)]); teahall(s, L + 88, Y, 50, 22, [("lu:deco_10", L + 96), ("lu:deco_1", L + 108), ("lu:deco_10", L + 120), ("lu:deco_15", L + 131)])
                teahall(s, L + 10, y1, 118, 18, [("lu:chair_1", L + 18), ("lu:table_1", L + 23), ("lu:chair_1", L + 28), ("hylotlshojiscreen", L + 42), ("lu:chair_1", L + 56), ("lu:table_1", L + 61), ("teapot1", L + 70), ("lu:deco_4", L + 86), ("lu:chair_1", L + 102), ("lu:table_1", L + 108)])
                import shops; shops.site(s, "teahouse", L + 8, L + 130, y1, y1 + 3, "lunar_deco_4 lunar_table")
                teahall(s, L + 44, y2, 44, 24, [("hylotlclassicgong", L + 66), ("lu:deco_3", L + 52), ("lu:deco_3", L + 80)]); row(s, y2, [("lu:light_3", L + 30), ("lu:deco_4", L + 102)])
            elif nm == "floran":
                import ms; ms.bigtree(s, L + 78, Y - 3, 70, ms.GREENS, "studio_tile8", 7)
                vinehut(s, L, Y, 56, 30, [("floranshelf", L + 14), ("sflx_races_floran", L + 28), ("crystalloom", L + 42)]); vinehut(s, L + 88, Y, 54, 24, [("ga:deco_2", L + 100), ("totempole1", L + 114), ("burlapsack", L + 128)])
                vinehut(s, L + 4, y1, 84, 26, [("cookingpot", L + 22), ("woodstool", L + 30), ("ga:deco_4", L + 46), ("woodstool", L + 58), ("ga:deco_5", L + 72)]); vinehut(s, L + 98, y1, 44, 34, [("or:deco_11", L + 120)])
                vinehut(s, L + 34, y2, 74, 38, [("totempole2", L + 48), ("floranshelf" if 0 else "elderaltar", L + 71), ("totempole3", L + 94)])
            elif nm == "glitch":
                castle(s, L + 6, Y, 128, 28, [("medievalworkstation", L + 26), ("anvil", L + 48), ("medievalfurnace", L + 62), ("mo:deco_10", L + 84), ("medievalweaponrack", L + 102), ("medievalarmorarmed", L + 120)])
                castle(s, L + 12, y1, 104, 22, [("medievalkitchencounter", L + 24), ("medievaldiningtable", L + 48), ("mo:chair_3", L + 38), ("mo:chair_3", L + 59), ("fuwoodbarrels", L + 78), ("medievaldiningtable", L + 98)], (1,))
                castle(s, L + 38, y2, 66, 30, [("sflx_races_glitch", L + 71), ("medievalflagpole", L + 50), ("medievalflagpole", L + 92)], ())
            elif nm == "avian":
                ziggurat(s, L, Y, 140, 8, [("so:pot_1", L + 40), ("ru:storage_4", L + 56), ("kluexstatue2", L + 84), ("so:pot_2", L + 100)], "sflx_races_avian")
                ziggurat(s, L + 4, y1, 84, 4, [("ru:deco_12", L + 30), ("ru:deco_4", L + 58)], "ru:table_2"); row(s, y1, [("ru:chair_2", L + 100), ("ru:table_6", L + 108), ("so:deco_4", L + 124)])
                ziggurat(s, L + 26, y2, 92, 7, [], "fukluexstatue5"); row(s, y2, [("so:deco_2", L + 30), ("so:deco_2", L + 114)])
            elif nm == "apex":
                labblock(s, L, Y, 62, 50, [("sflx_races_apex", L + 12), ("electronmicroscope", L + 28), ("xs:table_1", L + 42), ("centrifuge2", L + 54)]); labblock(s, L + 80, Y, 56, 36, [("xp:deco_8", L + 90), ("industrialcentrifuge", L + 104), ("metallicmachine3", L + 122)], 2)
                labblock(s, L + 6, y1, 120, 22, [("apexcoolshelf1", L + 16), ("mi:metroBench", L + 36), ("mi:vendingMachine_3", L + 52), ("mi:metroBench", L + 68), ("stationvendingmachine", L + 84), ("xo:deco_2", L + 104)], 1)
                labblock(s, L + 40, y2, 60, 40, [("classicapestatue", L + 70), ("xp:deco_7", L + 52), ("xp:deco_7", L + 88)], 0)
            elif nm == "novakid":
                saloon(s, L + 6, Y, 78, 26, [("frontierfurnace", L + 16), ("sp:storage_1", L + 32), ("steamboiler3", L + 48), ("toolshelf", L + 64), ("fuwoodbarrels", L + 76)]); row(s, Y, [("frontierwindmill", L + 128), ("fuhaystackwheelbarrow", L + 116)])
                saloon(s, L + 10, y1, 104, 30, [("saloonpiano", L + 22), ("sp:light_1" if 0 else "fuwoodbarrels", L + 36), ("woodstool", L + 48), ("sp:deco_7", L + 60), ("woodstool", L + 72), ("sflx_races_novakid", L + 92)], False)
                import shops; shops.site(s, "saloon", L + 8, L + 118, y1, y1 + 3, "fuwoodbarrels sflx_races_novakid")
                saloon(s, L + 46, y2, 48, 20, [("sp:deco_2", L + 56), ("sp:deco_2", L + 84), ("steamclock", L + 70)], False)
            else:
                dome(s, L, Y, 74, [("wo:deco_9" if 0 else "or:model_1", L + 14), ("or:deco_6", L + 30), ("or:console_4", L + 44), ("or:storage_7", L + 58)]); dome(s, L + 86, Y, 52, [("or:deco_18", L + 112), ("or:storage_12", L + 98), ("or:deco_1", L + 124)], False)
                dome(s, L + 8, y1, 58, [("mi:cafeVendor", L + 22), ("mi:urbanTable_1", L + 38), ("mi:urbanChair_1", L + 32), ("mi:urbanChair_2", L + 44)]); dome(s, L + 78, y1, 50, [("mi:urbanTable_2", L + 94), ("mi:urbanChair_1", L + 88), ("or:deco_11", L + 110)], False)
                dome(s, L + 36, y2, 72, [("sflx_races_human", L + 72), ("or:deco_4", L + 58), ("or:deco_4", L + 86)])
        if prev: q = min(prev, y1); s.bridge(a - 12, a, q, False) if abs(prev - y1) < 1 else s.bridge(a - 12, a + (8 if prev > y1 else 0), prev, False); d = y1 - prev; d and rungs(s, a - 9 if d > 0 else a + 1, q, max(prev, y1))
        if prev and y1 > prev: s.bridge(a - 10, a, y1, False)
        prev = y1


# ---- 穹顶花园：亭子、玻璃花房、观景台
def pavilion(s, x, y, w, h, roof, things=(), posts=4):
    """亭子：几根柱子一片顶，四面都是风"""
    [B(s, x + (w - 2) * i // (posts - 1), y, 2, h, "post") for i in range(posts)]; B(s, x, y + h - 2, w, 1, "edge"); [B(s, q, y + 2, 1, 1, "trim2") for q in range(x + 3, x + w - 2, 2)]; B(s, x + 2, y + 3, w - 4, 1, "trim2") if posts > 3 else None
    if roof == "pagoda": eaves(s, x, y + h, w)
    elif roof == "gable": s.poly([(x - 3, y + h), (x + w + 2, y + h), (x + w // 2 + 1, y + h + w // 4), (x + w // 2 - 1, y + h + w // 4)], G(s, "roof"))
    else: s.poly([(x - 2, y + h), (x + w + 1, y + h), (x + w - 4, y + h + w // 5), (x + w // 2, y + h + w // 3), (x + 3, y + h + w // 5)], G(s, "roof"))
    s.block(x - 6, y + h, w + 12, 10); row(s, y, things); m_light(s, x + w // 2, y + h - 3); bay(s, x, y, w, h)


def glasshouse(s, x, y, w, h, beds, k="win", rib="frame", shelf=True, things=()):
    """玻璃房：拱顶骨架，玻璃透光，里面两层花架"""
    r = min(w // 2, h - 9)
    for i in range(w):
        u = abs((i + .5) / w * 2 - 1); t = int(h - r + r * (1 - u ** 2.4) ** .5); F(s, x + i, y + t, 1, 1, rib); B(s, x + i, y + t, 1, 1, rib)
        if i % 8 in (0,): B(s, x + i, y, 1, t, rib)
        else: B(s, x + i, y + t - 2, 1, 2, k); (i // 8) % 2 and B(s, x + i, y + 9, 1, max(0, t - 11), k)
    for v in range(y + 9, y + h - 4, 9): B(s, x + 1, v, w - 2, 1, rib)
    s.block(x - 1, y + h - r, w + 2, r + 2)
    if shelf and w > 30: racks(s, x + 10, y, w - 20, 2, 6, beds, (x + 10,), 11, rib)
    elif beds: racks(s, x + 4, y, w - 8, 0, 6, beds, (), 11, rib)
    row(s, y, things); s.glow(x + 6, y + 8, x + w - 5, y + h - 4, "leaf" if s.name == "garden" else "day", 16); bay(s, x, y, w, 14)


def lookout(s, x, y, w=44, lift=22, things=(), at=-1):
    """观景台：细柱子托着一片平台，上面一架望远镜"""
    f = y + lift; [s.beam(x + w // 2, y, x + w // 2 + d, f - 2, 2, G(s, "post")) for d in (-w // 2 + 3, 0, w // 2 - 3)]; F(s, x, f - 1, w, 1, "plat"); B(s, x, f - 2, w, 1, "trim2"); B(s, x, f, w, 1, "fence") if s.s.get("fence") else None
    rungs(s, x + (2 if at < 0 else w - 8), y, f); row(s, f, things); m_light(s, x + w // 2, f + 8, "cool"); bay(s, x + 10, f, w - 12, 10)


# ---- 名字大教堂：纪念和礼仪
def niches(s, x, y, w, h, lit=.4):
    """龛墙：一格一个名字，有人来过的那几格亮着"""
    r = np.random.default_rng([x, y]); B(s, x, y, w, h, "shell"); B(s, x, y + h, w, 2, "edge")
    for v in range(y + 5, y + h - 4, 6):
        for q in range(x + 3, x + w - 5, 6): B(s, q, v, 4, 4, "back"); B(s, q + 1, v + 4, 2, 1, "back"); r.random() < lit and B(s, q + 1, v, 2, 2, "astral_tile11" if r.random() < .7 else "exousia_tile28")
    [B(s, q, y, 3, h + 6, "post") for q in (x - 2, x + w // 2 - 1, x + w - 1)]; bay(s, x, y, w, 18)


def chapel(s, x, y, w, h, things, glass=True):
    """尖拱小堂：两道扶壁夹一扇长窗"""
    c = x + w / 2
    for i in range(w): u = abs((i + .5) / w * 2 - 1); t = int(h * (.55 + .45 * (1 - u ** 1.5))); B(s, x + i, y, 1, t, "back"); F(s, x + i, y + t, 1, 2, "shell"); B(s, x + i, y + t, 1, 2, "shell")
    for q in (x - 4, x + w + 1): B(s, q, y, 3, int(h * .62), "post"); B(s, q, y + int(h * .62), 3, 4, "trim2")
    B(s, x, y, w, 3, "skirt"); B(s, x, y + 3, w, 1, "edge"); s.block(x, y + int(h * .5), w, h // 2 + 4)
    if glass: s.occ[y + 14:y + h, x:x + w] = False; s.mid("sflglass%d" % (1 + x // 10 % 2), int(c), y + int(h * .32), force=True); s.block(x, y + 12, w, h)
    row(s, y, things); s.glow(x + 6, y + 8, x + w - 5, y + 9, "warm", 16); bay(s, x, y, w, 14)


def belfry(s, x, y, w, h, bells=((0, 0),)):
    """钟架：木构一层层往上，钟挂在每层中间"""
    for q in (x, x + w - 3): B(s, q, y, 3, h, "post")
    for v in range(y + 18, y + h, 20): B(s, x - 2, v, w + 4, 3, "frame"); B(s, x - 2, v + 2, w + 4, 1, "edge"); s.beam(x + 2, v - 12, x + 10, v, 2, G(s, "frame")); s.beam(x + w - 3, v - 12, x + w - 11, v, 2, G(s, "frame"))
    for i, v in enumerate(range(y + 18, y + h, 20)):
        c = x + w // 2 + (-5 if i % 2 else 4); r = 7 - i % 3; B(s, c, v - 4, 1, 4, "trim2")
        for j in range(r + 4): u = int(r * (.45 + .55 * (j / (r + 3)) ** 1.6)); B(s, c - u, v - 5 - j, 2 * u + 1, 1, "astral_tile8" if j < r + 2 else "edge")
        B(s, c, v - 7 - r, 1, 2, "trim2")
    s.poly([(x - 5, y + h), (x + w + 4, y + h), (x + w // 2 + 1, y + h + w // 2), (x + w // 2 - 1, y + h + w // 2)], G(s, "roof"), fg=False); bay(s, x, y, w, 14)


def scriptorium(s, x, y, w, h, n=4):
    """抄写堂：高窗一扇扇斜照下来，每扇窗下一张斜面桌"""
    B(s, x, y, w, h, "back"); F(s, x - 2, y + h, w + 4, 2, "shell"); B(s, x - 2, y + h, w + 4, 2, "shell"); B(s, x, y, w, 2, "skirt"); p = w // n
    for i in range(n):
        q = x + i * p; B(s, q, y, 2, h, "post"); c = q + p // 2 + 1
        for j in range(-5, 6): t = int(8 * (1 - abs(j) / 6) ** .6); B(s, c + j, y + 11, 1, h - 22 + t, "frame"); abs(j) < 5 and B(s, c + j, y + 12, 1, h - 24 + t, "win")
        row(s, y, [("sfld_cathedral_desk" + ("", "1", "2")[i % 3], c - 1), ("sfld_cathedral_seat", c + 5)] if i % 3 != 2 else [("ha:bookcase_1", c)]); m_light(s, c, y + 9)
    bay(s, x, y, w, 14)


def cathedral_wings(s, Y, T1, T2):
    W, m = s.W, s.m
    # 左：龛墙，抄写堂，钟架。右：三座小堂，唱诗班，灯庭
    niches(s, 26, Y, 150, 58); niches(s, 206, Y, 74, 40, .25); chapel(s, 302, Y, 46, 56, [("sflx_cathedral_candles", 325)])
    row(s, Y, [("sflx_cathedral_candles", 62), ("ha:chair_3", 88), ("gl:deco_2", 102), ("ha:chair_3", 122), ("tombstatueavian", 146), ("sflx_cathedral_candles", 188), ("ha:chair_3", 226), ("ha:chair_3", 252)])
    scriptorium(s, 28, T1, 132, 40, 4); racks(s, 182, T1, 72, 4, 8, [["ha:bookcase_1", "ha:storage_2"], ["ar:storage_3", None, "ar:storage_2"], ["ha:bookcase_1", None], ["ar:storage_3", "ha:bookcase_1"], []], (184,), 14, "frame", "skirt"); scriptorium(s, 274, T1, 84, 34, 3)
    belfry(s, 60, T2, 54, 96); belfry(s, 156, T2, 40, 62); belfry(s, 236, T2, 62, 112); row(s, T2, [("ha:pillar_1", 36), ("sflx_cathedral_booth", 134), ("ha:chair_3", 212), ("ha:deco_7", 226), ("ha:chair_3", 320), ("gl:deco_2", 340)]); bay(s, 30, T2, 300, 14)
    chapel(s, 1142, Y, 60, 66, [("ha:chair_3", 1156), ("ha:deco_9" if 0 else "sflx_cathedral_candles", 1172), ("ha:chair_3", 1190)]); chapel(s, 1226, Y, 84, 50, [("ha:chair_3", 1240), ("knightstatue", 1268), ("ha:chair_3", 1296)], False); chapel(s, 1334, Y, 54, 72, [("sflx_cathedral_booth", 1346), ("ha:chair_3", 1362), ("gl:deco_2", 1376)]); niches(s, 1410, Y, 60, 48, .5); row(s, Y, [("sflx_cathedral_candles", 1440)])
    B(s, 1150, T1, 130, 48, "back"); F(s, 1148, T1 + 48, 134, 2, "shell"); [B(s, q, T1, 3, 48, "post") for q in (1150, 1190, 1237, 1277)]; row(s, T1, [("sflx_cathedral_organ", 1166)])
    tiers(s, 1200, T1, 6, 1, 9, "skirt", [(0, "ha:chair_3"), (1, "ha:chair_3"), (3, "ha:chair_3"), (4, "ha:chair_3")], 14); s.glow(1160, T1 + 10, 1276, T1 + 44, "warm", 22)
    chapel(s, 1304, T1, 74, 60, [("ha:table_3", 1322), ("gothicorgan", 1342), ("ha:table_3", 1364)]); niches(s, 1402, T1, 70, 36, .3); row(s, T1, [("ha:chair_3", 1420), ("ha:chair_3", 1450)])
    for i, x in enumerate(range(1146, 1478, 24)):                                                                              # 灯庭：高高低低的纸灯，一盏一个还没回来的人
        t = 40 + (i * 13) % 34; B(s, x, T2 + 14 + i * 5 % 11, 1, t, "trim2"); q = T2 + 14 + i * 5 % 11; B(s, x - 2, q - 4, 5, 5, "edge"); B(s, x - 1, q - 3, 3, 3, "astral_tile11"); m_light(s, x, q - 2)
    B(s, 1140, T2 + 78, 344, 3, "frame"); [B(s, q, T2, 4, 80, "post") for q in (1140, 1226, 1312, 1398, 1480)]
    row(s, T2, [("ha:chair_3", 1160), ("or:deco_11", 1184), ("knightstatue2", 1250), ("ha:chair_3", 1284), ("or:deco_11", 1340), ("classicapestatue" if 0 else "ha:deco_7", 1366), ("ha:chair_3", 1424), ("or:deco_11", 1452)]); bay(s, 1146, T2, 330, 14)


# ---- 农业舱：育苗、灌溉、收成
def tower_water(s, cx, y, w, h, tank):
    [s.beam(cx + d, y, cx + d * 2 // 3, y + h, 2, G(s, "post")) for d in (-w // 2, w // 2)]; [B(s, cx - w // 2 + 2, v, w - 4, 1, "post") for v in range(y + 9, y + h, 10)]
    B(s, cx - w // 2 - 2, y + h, w + 4, tank, "shell"); B(s, cx - w // 2 + 2, y + h + 3, w - 4, tank - 7, "win"); [B(s, cx - w // 2 - 2, v, w + 4, 1, "trim2") for v in (y + h, y + h + tank - 1)]; s.poly([(cx - w // 2 - 4, y + h + tank), (cx + w // 2 + 3, y + h + tank), (cx + 1, y + h + tank + 8), (cx - 1, y + h + tank + 8)], G(s, "roof"), fg=False); B(s, cx - 1, y, 3, h, "rib"); bay(s, cx - w // 2, y, w, 14)


def barn(s, x, y, w, h, things):
    """谷仓：前面全敞，人字大梁，阁楼上堆草"""
    B(s, x, y, w, h, "back"); [B(s, q, y, 2, h, "post") for q in (x, x + w // 3, x + 2 * w // 3, x + w - 2)]; s.poly([(x - 5, y + h), (x + w + 4, y + h), (x + w * 5 // 6, y + h + w // 5), (x + w // 2, y + h + w // 3), (x + w // 6, y + h + w // 5)], G(s, "roof"))
    s.poly([(x + 2, y + h), (x + w - 3, y + h), (x + w * 5 // 6 - 3, y + h + w // 5 - 3), (x + w // 2, y + h + w // 3 - 4), (x + w // 6 + 3, y + h + w // 5 - 3)], None, bg=False); s.poly([(x + 2, y + h), (x + w - 3, y + h), (x + w * 5 // 6 - 3, y + h + w // 5 - 3), (x + w // 2, y + h + w // 3 - 4), (x + w // 6 + 3, y + h + w // 5 - 3)], G(s, "skirt"), fg=False)
    F(s, x + 2, y + h - 1, w - 4, 1, "plat"); rungs(s, x + w - 12, y, y + h); row(s, y, things); row(s, y + h, [("fuhaypilewheelbarrow", x + w // 3), ("burlapsack", x + w // 2)]); s.block(x - 4, y + h, w + 8, w // 3); s.glow(x + 6, y + 8, x + w - 5, y + 9, "warm", 18); bay(s, x, y, w, h)


def farm_works(s, side, i, y, a, b):
    """每层田头的那一座：左右两边八座，各干各的"""
    seeds = [["or:deco_7", "or:deco_8", "or:deco_7"], ["or:deco_4", "ly:deco_3", "or:deco_4"], ["or:deco_8", None, "xp:deco_25"]]
    k = (side, i)
    if k == (0, 0): barn(s, a + 6, y, 72, 24, [("sflx_farm_tractor", a + 24), ("fuhaystackwheelbarrow", a + 48), ("sp:storage_1", a + 60)]); tower_water(s, a + 108, y, 22, 26, 18)
    elif k == (0, 1): glasshouse(s, a + 6, y, 74, 36, seeds, things=()); row(s, y, [("sflx_farm_windpump", a + 96), ("gardeningtools", a + 112)])
    elif k == (0, 2): racks(s, a + 6, y, 104, 4, 7, [["or:deco_7", "or:deco_8", None], ["or:deco_4", "or:deco_7"], ["ly:deco_3", None, "or:deco_8"], ["xp:deco_25", "or:deco_4"], []], (a + 8, a + 102), 13, "frame"); [B(s, a + 6, y + v, 104, 1, "elysia_tile2") for v in (5, 12, 19, 26)]; vessel(s, a + 122, y, 16, 26, 5, "win", "shell")
    elif k == (0, 3): glasshouse(s, a + 4, y, 48, 28, seeds[1:]); glasshouse(s, a + 60, y, 60, 42, seeds)
    elif k == (1, 0): tower_water(s, a + 24, y, 28, 32, 22); pipe(s, [(a + 24, y + 38), (a + 60, y + 38), (a + 60, y + 4), (a + 126, y + 4)], 3, "win"); row(s, y, [("liquidpumpwell", a + 46), ("wo:deco_17" if 0 else "nightarwatertank", a + 76), ("ly:storage_2", a + 92), ("farmwell", a + 110)])
    elif k == (1, 1): barn(s, a + 6, y, 58, 20, [("sflx_farm_coop", a + 18), ("burlapsack", a + 34), ("sp:storage_1", a + 46)]); glasshouse(s, a + 76, y, 46, 30, seeds)
    elif k == (1, 2):
        for j, (o, h) in enumerate(((16, 48), (42, 38), (68, 56))): vessel(s, a + o, y, 22, h, 6, "elysia_tile2" if j == 1 else None, "shell")
        pipe(s, [(a + 16, y + 56), (a + 16, y + 62), (a + 68, y + 62)], 3); row(s, y, [("fumerchantcart", a + 98), ("burlapsack", a + 114), ("floursack", a + 120)])
    else: glasshouse(s, a + 6, y, 100, 46, seeds, things=()); row(s, y, [("sflx_farm_sunflowers", a + 118)])


# ---- 学院与医疗舱
def academy_wings(s, Y, T1, T2, T3):
    W, m = s.W, s.m
    # 学院：阶梯教室，实验廊，机器人工房，天文台
    B(s, 24, Y, 190, 44, "back"); F(s, 24, Y + 44, 190, 2, "shell"); [B(s, q, Y, 2, 44, "post") for q in (24, 212)]; tiers(s, 100, Y, 9, 1, 11, "skirt", [(i, "or:chair_1") for i in range(9) if i != 4], 8); row(s, Y, [("or:table_2", 78), ("as:telescope_1", 38), ("or:console_1", 92)])
    B(s, 34, Y + 14, 58, 26, "frame"); B(s, 36, Y + 16, 54, 22, "dark"); s.occ[Y + 14:Y + 40, 34:92] = False; s.pin("sflx_academy_board", 63, Y + 20); B(s, 40, Y + 33, 46, 1, "line"); s.glow(30, Y + 10, 210, Y + 40, "cool", 24)
    B(s, 236, Y, 186, 30, "back"); F(s, 236, Y + 30, 186, 2, "shell"); [B(s, q, Y + 6, 14, 14, "frame") or B(s, q + 1, Y + 7, 12, 12, "win") for q in range(246, 410, 23)]; row(s, Y, [("sflx_academy_helix", 246), ("xs:table_1", 262), ("electronmicroscope", 276), ("or:deco_18", 300), ("xs:storage_3" if 0 else "or:deco_14", 318), ("xs:table_1", 336), ("electronmicroscope2", 350), ("sflx_academy_orrery", 382), ("or:deco_18", 408)]); s.glow(244, Y + 9, 416, Y + 10, "cool", 22); bay(s, 236, Y, 186, 14)
    for x, w, h in ((40, 26, 34), (78, 32, 44), (120, 24, 28)): vessel(s, x, T1, w, h, 5, "win", "shell")
    pipe(s, [(40, T1 + 40), (40, T1 + 52), (120, T1 + 52), (120, T1 + 34)], 3); labgap = [("or:console_4", 58), ("xs:chair_1", 100), ("industrialcentrifuge", 146)]; row(s, T1, labgap); bay(s, 26, T1, 130, 16)
    B(s, 176, T1, 246, 34, "back"); F(s, 176, T1 + 34, 246, 2, "shell"); crane(s, 178, 420, T1 + 27, ((220, 3, 0, 0), (312, 5, 12, 3), (388, 2, 0, 0))); row(s, T1, [("wo:deco_9" if 0 else "or:crafting_1", 192), ("or:model_2", 220), ("or:deco_3", 256), ("or:model_4", 288), ("or:storage_11", 322), ("or:model_1", 352), ("or:console_1", 376), ("arcana_generator_orion", 404)]); s.glow(184, T1 + 9, 418, T1 + 10, "cool", 24); bay(s, 176, T1, 240, 16)
    # 借阅塔廊：书架一直顶到楼板，梯子滑来滑去
    racks(s, 28, T2, 168, 5, 8, [["as:bookcase_1", "or:bookcase_1", None, "as:storage_1"], ["as:bookcase_1", None], ["or:bookcase_1", "as:bookcase_1"], [None, "as:storage_1", "as:bookcase_1"], ["or:bookcase_1", None, None], []], (30, 110, 188), 14, "frame", "skirt")
    B(s, 218, T2, 200, 24, "back"); F(s, 218, T2 + 24, 200, 2, "shell"); [B(s, q, T2 + 5, 20, 14, "win") for q in range(226, 404, 26)]; row(s, T2, [("or:chair_2", 232), ("or:table_1", 240), ("or:chair_2", 268), ("or:deco_11", 290), ("or:table_1", 314), ("or:chair_2", 322), ("as:telescope_1", 350), ("or:deco_12", 376), ("or:chair_2", 402)]); s.glow(226, T2 + 9, 412, T2 + 10, "warm", 26); bay(s, 218, T2, 196, 16)
    for x, w, n in ((40, 92, "sflx_academy_telescope"), (176, 58, "sflx_academy_orrery" if 0 else "telescope"), (262, 128, "sflglobe" if 0 else "sflx_academy_telescope")):
        r = w / 2
        for i in range(w):
            u = (i + .5) / r - 1; t = int(r * .86 * (1 - u * u) ** .5) + 6; slot = .12 < u < .42; B(s, x + i, T3, 1, t, "back" if not slot else "dark"); slot or B(s, x + i, T3 + t, 1, 2, "shell"); i % 12 == 0 and B(s, x + i, T3, 1, t, "post")
        s.beam(x + w // 2 - 3, T3 + 14, x + int(w * .74), T3 + int(w * .36), 6 if w > 80 else 4, G(s, "frame")); s.beam(x + w // 2, T3 + 15, x + int(w * .74), T3 + int(w * .36), 2, G(s, "line")); B(s, x + w // 2 - 5, T3, 7, 14, "frame"); row(s, T3, [(n, x + w // 4), ("or:console_1", x + int(w * .66)), ("or:server_2", x + int(w * .8))]); s.glow(x + 12, T3 + 9, x + w - 10, T3 + 10, "cool", 20); bay(s, x + 4, T3, w - 8, 14)
    # 医疗：急诊长廊，手术层，病房，药园。床只有病床
    with Style(s, dict(back="elysia_tile3", shell="elysia_tile4", skirt="elysia_tile1", edge="elysia_tile2")):
        ward(s, 1186, Y, 190, 22, 9, True); B(s, 1400, Y, 176, 40, "back"); F(s, 1400, Y + 40, 176, 2, "shell"); s.oct(1418, Y, 60, 34, 6, G(s, "frame"), fg=False); s.oct(1421, Y, 54, 31, 5, G(s, "dark"), fg=False); [B(s, 1422, v, 52, 2, "edge") for v in range(Y + 20, Y + 30, 4)]
        row(s, Y, [("mi:flyingVan_2", 1446), ("xm:storage_1", 1492), ("mi:metroBench", 1512), ("mi:metroBench", 1528), ("xm:storage_2", 1548), ("or:deco_4", 1564)]); s.glow(1408, Y + 9, 1570, Y + 10, "cool", 24); bay(s, 1486, Y, 86, 14)
        for x, n in ((1190, "sflx_academy_scanner"), (1300, "xm:bed_1"), (1410, "sflx_academy_scanner")):                                      # 手术间：高顶，无影灯，隔着玻璃
            w = 86; B(s, x, T1, w, 38, "back"); F(s, x - 2, T1 + 38, w + 4, 2, "shell"); B(s, x + 6, T1 + 24, w - 12, 9, "frame"); B(s, x + 7, T1 + 25, w - 14, 7, "win"); c = x + w // 2; B(s, c, T1 + 17, 1, 21, "post"); B(s, c - 7, T1 + 15, 15, 2, "frame"); B(s, c - 5, T1 + 14, 11, 1, "line"); m_light(s, c, T1 + 12, "cool"); [B(s, q, T1, 2, 38, "post") for q in (x, x + w - 2)]
            row(s, T1, [(n, c), ("xm:storage_1" if n[0] == "x" else "or:console_4", x + 14), ("xm:deco_1" if n[0] == "x" else "or:deco_14", x + w - 12)]); s.glow(x + 8, T1 + 8, x + w - 6, T1 + 9, "cool", 30); bay(s, x, T1, w, 14)
        row(s, T1, [("mi:metroBench", 1514), ("or:deco_11", 1532), ("xm:storage_2", 1552)]); ward(s, 1180, T2, 150, 20, 7, False); ward(s, 1350, T2, 220, 28, 9, True)
        glasshouse(s, 1186, T3, 120, 50, [["or:deco_7", "or:deco_8", None], ["or:deco_4", None, "ly:deco_3"], ["or:deco_8", "or:deco_7"]]); pavilion(s, 1330, T3, 44, 16, "dome", [("or:chair_2", 1342), ("or:deco_11", 1360)]); glasshouse(s, 1400, T3, 64, 34, [["or:deco_4", "or:deco_7"], ["or:deco_8", None], []]); row(s, T3, [("mi:metroBench", 1488), ("or:deco_12", 1508), ("mi:metroBench", 1530), ("or:deco_11", 1556)])


def ward(s, x, y, w, h, pitch, rail):
    """病房：长长一间，一张床一道帘子，床脚对着窗"""
    B(s, x, y, w, h, "back"); F(s, x - 2, y + h, w + 4, 2, "shell"); B(s, x - 2, y + h, w + 4, 2, "shell"); B(s, x, y, w, 2, "skirt"); B(s, x, y + 2, w, 1, "edge"); [B(s, q, y, 2, h, "post") for q in (x, x + w - 2)]
    beds = ["xm:bed_1", "ly:bed_2", "ho:bed_1"]; p = 21; k = 0
    if rail: B(s, x + 2, y + 12, w - 4, 1, "frame")
    for q in range(x + 4, x + w - p, p):
        if k % 4 == 3: row(s, y, [("xm:deco_1" if k % 8 == 3 else "or:server_2", q + 6), ("xs:chair_1", q + 14)])
        else: row(s, y, [(beds[k % 3], q + 7), ("xm:storage_2" if k % 2 else "xm:storage_1", q + 16)]); rail and [B(s, q + 18 + j, y + 4 + (j % 2), 1, 8 - (j % 2), "win") for j in range(3)]; B(s, q + 3, y + 14 if h > 20 else y + 9, 9, 5, "frame"); B(s, q + 4, y + 15 if h > 20 else y + 10, 7, 3, "win")
        k += 1
    s.glow(x + 8, y + 8, x + w - 6, y + 9, "cool", 21); bay(s, x, y, w, 14)


# ---- 档案馆：归档和修复
BOOKS = ["lunar_tile14", "aurea_tile1", "bleuark_tile12", "horizon_tile10", "hephaestus_tile3", "astral_tile8", "monarch_tile9"]
def stackwall(s, x, y, w, h, ladders=(), walks=(), dens=.8):
    """书墙：整面墙的书脊，一格五行，每隔一段有走道和梯子"""
    r = np.random.default_rng([x, y, h]); B(s, x, y, w, h, "frame"); pal = [s.m.mid(q) for q in BOOKS]
    for v in range(y + 1, y + h - 5, 6):
        for q in range(x + 2, x + w - 1):
            if (q - x) % 12 == 0: continue
            if r.random() < dens: c = pal[int(r.integers(len(pal)))]; t = int(r.integers(3, 5)); s.m.bg[v:v + t, q] = c; s.m.bg[v + t:v + 5, q] = s.m.mid(G(s, "dark"))
            else: s.m.bg[v:v + 5, q] = s.m.mid(G(s, "dark"))
    B(s, x - 1, y + h, w + 2, 2, "trim2"); m = [y] + [y + k for k in walks]
    for a, b in zip(m, m[1:]): s.bridge(x, x + w, b, False)
    for i, q in enumerate(ladders): rungs(s, q, m[i % (len(m) - 1)] if len(m) > 1 else y, m[i % (len(m) - 1) + 1] if len(m) > 1 else y + h - 8)
    s.glow(x + 8, y + 9, x + w - 6, y + h - 4, "cool", 22); [bay(s, x, a, w, 16) for a in m]


def drawers(s, x, y, w, h):
    """卡片柜墙：几千只小抽屉，几只开着"""
    r = np.random.default_rng([x, w]); B(s, x, y, w, h, "shell")
    for v in range(y + 2, y + h - 3, 4):
        for q in range(x + 2, x + w - 5, 6): B(s, q, v, 5, 3, "skirt" if r.random() > .06 else "dark"); B(s, q + 2, v + 1, 1, 1, "edge")
    B(s, x - 1, y + h, w + 2, 2, "trim2"); bay(s, x, y, w, 16)


def mender(s, x, y, w, h, panels, things):
    """修复间：吊着的大幅残片，下面一张长台，光从台面往上打"""
    B(s, x, y, w, h, "back"); F(s, x - 2, y + h, w + 4, 2, "shell"); B(s, x - 2, y + h, w + 4, 2, "shell"); [B(s, q, y, 2, h, "post") for q in (x, x + w - 2)]; r = np.random.default_rng(x)
    for q, a, b in panels:
        [B(s, x + q + d, y + 14 + b, 1, h - 14 - b, "trim2") for d in (2, a - 3)]; B(s, x + q, y + 13, a, b, "frame"); B(s, x + q + 1, y + 14, a - 2, b - 2, "dark")
        for v in range(y + 15, y + 11 + b, 3):
            e = x + q + 2
            while e < x + q + a - 4: t = int(r.integers(1, 5)); r.random() < .72 and B(s, e, v, t, 1, "line" if r.random() < .3 else "edge"); e += t + 1
    row(s, y, things); s.glow(x + 8, y + 8, x + w - 6, y + 9, "warm", 20); bay(s, x, y, w, 14)


def archive_wings(s, Y, T1, T2, T3):
    W, m = s.W, s.m
    with Style(s, dict(frame="bleuark_tile5", trim2="bleuark_tile8")):
        stackwall(s, 24, Y, 90, 62, (40, 92), (24, 48)); stackwall(s, 132, Y, 58, 44, (148,), (20,)); stackwall(s, 212, Y, 124, 60, (230, 320), (28, 48)); stackwall(s, 356, Y, 70, 36, (), ())
    row(s, Y, [("sflx_archive_ladder", 160), ("ru:storage_13" if 0 else "ho:deco_4", 122), ("sflx_archive_reader", 202), ("ho:deco_4", 344), ("precursorobelisk", 392)])
    mender(s, 28, T1, 138, 46, ((10, 46, 24), (72, 52, 18)), [("sfld_archive_desk", 46), ("sfld_archive_seat", 54), ("electronmicroscope", 80), ("precursortable", 104), ("sfld_archive_lamp", 122), ("sfld_archive_desk1", 142)]); mender(s, 190, T1, 90, 38, ((8, 70, 20),), [("precursormonitorhuge", 206), ("sfld_archive_desk2", 230), ("fossildisplay1", 254)])
    drawers(s, 302, T1, 122, 50); row(s, T1, [("ho:storage_8", 330), ("sfld_archive_seat", 352), ("sflx_archive_reader", 384)])
    # 封存库：一排厚门，后面的光不一样
    for i, x in enumerate((40, 118, 196, 274, 352)):
        s.oct(x, T2, 58, 50 - (i % 3) * 7, 9, G(s, "shell"), fg=False); s.oct(x + 4, T2, 50, 45 - (i % 3) * 7, 8, G(s, "dark"), fg=False); s.oct(x + 12, T2, 34, 32 - (i % 3) * 5, 7, G(s, "frame"), fg=False); B(s, x + 28, T2, 2, 30 - (i % 3) * 5, "line" if i % 2 else "edge")
    row(s, T2, [("sflx_archive_eyedoor", 146), ("precursorcrystal2", 108), ("precursorpillar1", 186), ("precursorcrystal2", 264), ("precursorpillar1", 342)]); s.glow(44, T2 + 10, 410, T2 + 11, "cool", 26); bay(s, 40, T2, 370, 14)
    for i, (x, h) in enumerate(((40, 30), (96, 48), (150, 22), (208, 60), (270, 38), (330, 52), (388, 26))): s.poly([(x - 8, T3), (x + 8, T3), (x + 4, T3 + h), (x, T3 + h + 8), (x - 4, T3 + h)], G(s, ("frame", "slab", "shell")[i % 3]), fg=False); B(s, x - 1, T3 + 5, 2, h - 6, "line"); m_light(s, x, T3 + h // 2, "cool")
    row(s, T3, [("precursorcrystal2", 66), ("precursorobelisk", 124), ("precursorcrystal3", 180), ("ho:deco_6", 238), ("precursorcrystal2", 300), ("precursorobelisk", 360)]); bay(s, 30, T3, 380, 16)
    # 右翼：登记，陈列，大书井，抄录
    drawers(s, 1172, Y, 160, 58); B(s, 1172, Y, 160, 10, "back"); row(s, Y, [("sfld_archive_desk", 1190), ("sfld_archive_seat", 1198), ("precursorcomputer", 1226), ("sfld_archive_desk1", 1258), ("sfld_archive_seat", 1266), ("sflx_archive_reader", 1300), ("ho:deco_4", 1342)]); mender(s, 1360, Y, 210, 50, ((14, 40, 22), (66, 72, 28), (152, 42, 16)), [("sfld_archive_desk2", 1380), ("electronmicroscope2", 1410), ("fossildisplay3", 1444), ("sfld_archive_lamp", 1470), ("precursortable", 1496), ("fossildisplay1", 1530), ("ho:storage_8", 1554)])
    B(s, 1172, T1, 400, 32, "back"); F(s, 1172, T1 + 32, 400, 2, "shell"); [B(s, q, T1, 4, 32, "post") for q in range(1172, 1572, 57)]
    row(s, T1, [("arcana_archaic_deco_2", 1202), ("fossildisplay5", 1256), ("ancientserpentstatue", 1316), ("knightstatue2", 1374), ("precursorartifact", 1404), ("fossildisplay3", 1430), ("fukluexstatue", 1486), ("astralobelisk", 1522), ("precursorartifact", 1550)]); s.glow(1186, T1 + 14, 1566, T1 + 15, "warm", 28); bay(s, 1172, T1, 396, 16)
    with Style(s, dict(frame="bleuark_tile5", trim2="bleuark_tile8")): stackwall(s, 1180, T2, 148, 54, (1200, 1310), (20, 40)); stackwall(s, 1352, T2, 60, 36, (1370,), (24,)); stackwall(s, 1436, T2, 132, 56, (1450, 1550), (28, 48))
    row(s, T2, [("sflx_archive_ladder", 1382), ("ho:deco_4", 1340), ("ho:deco_4", 1424)]); mender(s, 1180, T3, 120, 36, ((10, 44, 14), (66, 44, 18)), [("sfld_archive_desk", 1198), ("sfld_archive_seat", 1206), ("sflx_archive_flying", 1240), ("sfld_archive_desk1", 1278)])
    B(s, 1326, T3, 240, 40, "back"); F(s, 1326, T3 + 40, 240, 2, "shell"); s.oct(1346, T3 + 9, 200, 26, 8, G(s, "frame"), fg=False); s.oct(1349, T3 + 12, 194, 20, 7, G(s, "dark"), fg=False); r = np.random.default_rng(4); [B(s, int(r.integers(1352, 1540)), T3 + int(r.integers(13, 31)), 1, 1, ("line", "edge", "win")[j % 3]) for j in range(130)]
    row(s, T3, [("precursormonitorhuge", 1346), ("precursorchair", 1370), ("precursortable", 1400), ("precursorchair", 1430), ("precursorcomputer", 1460), ("precursorcrystal2", 1500), ("precursorobelisk", 1540)]); s.glow(1336, T3 + 8, 1560, T3 + 9, "cool", 28); bay(s, 1326, T3, 238, 14)


# ---- 舰桥：航图和指挥
def chartwall(s, x, y, w, h, seed=1):
    """海图墙：航线、等距圈、星点，亮着的一条是现在的航向"""
    B(s, x, y, w, h, "frame"); B(s, x + 2, y + 2, w - 4, h - 4, "dark"); r = np.random.default_rng([x, seed])
    for q in range(x + 12, x + w - 4, 14): B(s, q, y + 2, 1, h - 4, "rib")
    for v in range(y + 10, y + h - 3, 10): B(s, x + 2, v, w - 4, 1, "rib")
    P = [(x + 6 + (w - 14) * i // 6, y + 6 + int(r.integers(0, h - 14))) for i in range(7)]
    for a, b in zip(P, P[1:]): s.beam(*a, *b, 1, "aurea_tile4")
    for a, b in P: B(s, a - 1, b - 1, 3, 3, "orion_tile13")
    for _ in range(w * h // 60): B(s, x + 3 + int(r.integers(0, w - 6)), y + 3 + int(r.integers(0, h - 6)), 1, 1, ("orion_tile13", "exousia_tile28", "aurea_tile1")[int(r.integers(3))])


def mast(s, x, y, h, dishes=()):
    """信号桅：格构塔身，抛物面天线，一盏一盏的航灯"""
    for i in range(h): e = int(7 * (1 - i / h)) + 1; B(s, x - e, y + i, 1, 1, "post"); B(s, x + e, y + i, 1, 1, "post"); i % 9 == 0 and B(s, x - e, y + i, 2 * e + 1, 1, "post"); B(s, x - e + (i % 9) * 2 * e // 9, y + i, 1, 1, "rib")
    B(s, x, y + h, 1, 14, "trim2")
    for v, r, d in dishes:
        for j in range(-r, r + 1): e = int((r - (r * r - j * j) ** .5) * .8); B(s, x + d * (6 + e if 0 else 5 + r // 3 - 0 + e), y + v + j, 2, 1, "shell"); j % 5 == 0 and B(s, x + d * (5 + r // 3 + e), y + v + j, 2, 1, "trim2")
        B(s, min(x, x + d * (6 + r)), y + v, 6 + r, 1, "post"); B(s, x + d * (7 + r), y + v - 1, 2, 3, "line")


def bridge_wings(s, Y, T1, T2, T3):
    W, m = s.W, s.m
    # 海图室
    B(s, 24, Y, 240, 52, "back"); F(s, 24, Y + 52, 240, 2, "shell"); chartwall(s, 34, Y + 14, 150, 34); tiers(s, 188, Y, 5, 1, 11, "skirt", [(i, "au:chair_1") for i in range(5)], 14)
    row(s, Y, [("sflx_bridge_table", 60), ("au:deco_8", 92), ("sflx_bridge_table", 128), ("au:mission_2", 158), ("au:deco_5", 176)]); s.glow(34, Y + 10, 256, Y + 48, "cool", 26)
    chartwall(s, 292, Y + 13, 92, 30, 5); B(s, 286, Y, 200, 11, "back"); B(s, 286, Y + 11, 200, 1, "edge"); [B(s, q, Y, 2, 44, "post") for q in (286, 388, 484)]; row(s, Y, [("or:console_4", 302), ("au:deco_8", 324), ("au:chair_1", 332), ("or:console_4", 356), ("sflx_bridge_trophies", 414), ("au:storage_9", 440), ("au:deco_20", 464)]); s.glow(292, Y + 8, 480, Y + 9, "warm", 26); bay(s, 286, Y, 196, 12)
    # 信号室：两座桅杆穿过楼板的缺口，前面一排收发台
    for i, x in enumerate((44, 92, 118, 206, 232)): B(s, x, T1, 20, 40 - i % 3 * 6, "frame"); [B(s, x + 2, v, 16, 5, "dark") or B(s, x + 3 + (v * 3 + i) % 9, v + 2, 4, 1, "line") for v in range(T1 + 12, T1 + 32 - i % 3 * 6, 7)]
    row(s, T1, [("or:server_2", 34), ("xt:console_1", 74), ("au:chair_1", 82), ("or:console_1", 148), ("or:server_2", 160), ("xt:console_1", 180), ("au:chair_1", 188), ("or:deco_14", 264)]); bay(s, 30, T1, 240, 14); s.glow(36, T1 + 8, 268, T1 + 9, "cool", 24)
    cabin(s, 292, T1, 88, 12, 20, [("or:console_4", 306), ("au:chair_1", 316), ("sflx_bridge_helm", 336), ("xt:console_1", 366)], -1); tops(s, 292, T1 + 34, 88, T1 + 20); racks(s, 404, T1, 84, 3, 10, [["au:storage_9", "au:storage_10", None], ["flaggilten", None, "au:storage_3"], ["or:model_1", None, "or:model_2"], []], (406,), 14)
    # 作战指挥：大屏幕朝着一级一级的席位
    B(s, 24, T2, 250, 56, "back"); F(s, 24, T2 + 56, 250, 2, "shell"); s.oct(34, T2 + 13, 104, 38, 6, G(s, "frame"), fg=False); s.oct(37, T2 + 16, 98, 32, 5, G(s, "dark"), fg=False); s.occ[T2 + 13:T2 + 51, 34:138] = False; s.pin("sflx_bridge_radar", 58, T2 + 27); [s.pin("mi:mapHologram", q, T2 + 28) for q in (84, 106)]; s.pin("sflx_bridge_radar", 126, T2 + 27)
    tiers(s, 146, T2, 8, 1, 14, "skirt", [(0, "au:deco_8"), (1, "au:chair_1"), (2, "or:console_4"), (3, "au:chair_1"), (4, "au:deco_8"), (5, "au:chair_1"), (6, "xt:console_1"), (7, "au:chair_1")], 14); row(s, T2, [("sflx_bridge_helm", 88), ("au:mission_2", 48), ("au:mission_2", 130)]); s.glow(34, T2 + 9, 270, T2 + 50, "cool", 28)
    B(s, 296, T2, 194, 30, "back"); F(s, 296, T2 + 30, 194, 2, "shell"); [s.pin("au:deco_14" if i % 2 else "au:deco_17", q, T2 + 12) for i, q in enumerate(range(312, 480, 28))]; row(s, T2, [("sflx_bridge_table", 340), ("au:chair_2", 316), ("au:chair_2", 366), ("sflx_bridge_trophies", 404), ("au:deco_1", 428), ("au:chair_2", 448), ("au:deco_20", 470)]); s.glow(302, T2 + 9, 484, T2 + 10, "warm", 26); bay(s, 296, T2, 190, 14)
    # 顶上露天：桅杆、测距仪、观测台
    mast(s, 74, T3, 84, ((40, 13, 1), (62, 8, -1))); mast(s, 250, T3, 62, ((34, 10, -1),)); mast(s, 408, T3, 96, ((50, 15, 1), (76, 7, -1))); lookout(s, 128, T3, 64, 24, [("sflx_academy_telescope" if 0 else "telescope", 150), ("au:deco_8", 172)]); lookout(s, 300, T3, 60, 16, [("corsairstelescope", 322), ("au:chair_1", 342)], 1)
    row(s, T3, [("outpostradardish", 40), ("satellite" if 0 else "or:server_2", 106), ("outpostradardish", 218), ("au:storage_9", 284), ("outpostradardish", 376), ("au:mission_2", 446), ("au:deco_20", 470)]); bay(s, 30, T3, 90, 14); bay(s, 206, T3, 80, 14); bay(s, 370, T3, 110, 14)


def keel(s, Y, a, b):
    """龙骨下面：主炮的扬弹井、弹架和测距通道"""
    n = 0
    for x in range(a + 10, b - 60, 84):
        B(s, x, Y, 60, 66, "back"); s.oct(x + 17, Y, 26, 62, 5, G(s, "frame"), fg=False); s.oct(x + 20, Y, 20, 59, 4, G(s, "dark"), fg=False); [B(s, x + 22, v, 16, 6, "edge" if (v // 11 + n) % 3 else "rib") for v in range(Y + 4 + n * 3 % 9, Y + 52, 11)]; B(s, x + 29, Y, 2, 62, "line")
        for q in (x + 2, x + 9, x + 46, x + 53): B(s, q, Y + 2, 5, 22 + (n * 5 + q) % 14, "shell"); B(s, q + 1, Y + 24 + (n * 5 + q) % 14, 3, 3, "trim2"); B(s, q, Y + 8, 5, 1, "line")
        n += 1
    catwalk(s, a, b, Y + 38, (a + 72, b - 14), Y); crane(s, a, b, Y + 68, ((a + 120, 6, 14, 4), (a + 300, 12, 0, 0), (a + 470, 8, 18, 5)))
    row(s, Y, [("wo:deco_16", a + 76), ("wo:container_7", a + 166), ("au:deco_4", a + 250), ("au:storage_12", a + 330), ("wo:deco_9", a + 420), ("au:deco_4_2", a + 500), ("wo:deco_13", a + 544)]); s.glow(a + 6, Y + 8, b - 6, Y + 60, "warm", 28); bay(s, a, Y, b - a, 16); bay(s, a, Y + 38, b - a, 14)


def isles(s, isl, pr):
    """浮岛：每座岛一个用处，亭子、花房、观景台、养蜂场"""
    from ms import HOLY, WOOD, LEAF, BARN
    for i, (a, b, y) in enumerate(isl):
        c = (a + b) // 2
        if i == 0:
            with Style(s, LEAF): glasshouse(s, a + 6, y, 46, 30, [["or:deco_7", "or:deco_4", None], ["xp:deco_25", "or:deco_8"], ["ha:deco_7", None]])
            with Style(s, WOOD): pavilion(s, 440, y, 48, 14, "pagoda", [("zenteatray", 456), ("lu:chair_1", 446), ("lu:chair_1", 474)])
        elif i == 1:
            with Style(s, WOOD): pavilion(s, a + 16, y, 40, 16, "pagoda", [("as:telescope_1", a + 36)])
            with Style(s, HOLY): pavilion(s, a + 76, y, 62, 18, "dome", [("ha:chair_3", a + 88), ("sflx_garden_fountain", a + 106), ("ha:chair_3", a + 126)], 6); lookout(s, b - 54, y, 44, 20, [("as:telescope_1", b - 30)], 1)
        elif i == 2:
            with Style(s, BARN): pavilion(s, a + 20, y, 54, 14, "gable", [("sflx_garden_bees", a + 32), ("sflx_garden_bees", a + 46), ("wickerbasket1", a + 62)]); lookout(s, a + 104, y, 56, 26, [("telescope", a + 126), ("ha:chair_3", a + 148)])
        elif i == 3:
            with Style(s, LEAF): glasshouse(s, a + 22, y, 96, 46, [["or:deco_8", None, "or:deco_7"], ["or:deco_4", "xp:deco_25"], ["ha:deco_7", "or:deco_4"]])
            with Style(s, HOLY): pavilion(s, a + 148, y, 36, 14, "dome", [("ha:chair_3", a + 166)])
        elif i == 5:
            with Style(s, WOOD): pavilion(s, a + 24, y, 58, 18, "pagoda", [("sfld_garden_table", a + 52), ("sfld_garden_seat", a + 42), ("sfld_garden_seat", a + 62)], 5)
            with Style(s, HOLY): lookout(s, b - 72, y, 50, 18, [("sflx_garden_swing" if 0 else "as:telescope_1", b - 46)], 1)
        elif i == 6:
            with Style(s, HOLY): pavilion(s, a + 18, y, 34, 16, "dome", [("saloonpiano", a + 34)]); pavilion(s, a + 74, y, 92, 20, "dome", [("ha:chair_3", a + 88), ("ha:chair_3", a + 104), ("sflx_garden_bloom", a + 122), ("ha:chair_3", a + 142), ("ha:chair_3", a + 154)], 7)
        s.scatter(a + 8, b - 8, y, pr, .5, (4, 12))


def folly(s, k, x, y, w):
    """林间的小建筑，轮着来，挨着的不一样"""
    from ms import HOLY, WOOD, LEAF, BARN
    c = x + w // 2
    if k % 4 == 0:
        with Style(s, WOOD): pavilion(s, x, y, w, 13, "pagoda", [("sfld_garden_table", c), ("sfld_garden_seat", c - 8)])
    elif k % 4 == 1:
        with Style(s, LEAF): glasshouse(s, x, y, w, 24, [["or:deco_7", "or:deco_4", None]], shelf=False)
    elif k % 4 == 2:
        with Style(s, HOLY): pavilion(s, x, y, w, 15, "dome", [("ha:chair_3", c - 8), ("sflx_garden_bloom" if k % 8 == 2 else "sflx_garden_swing", c + 4)])
    else:
        with Style(s, BARN): lookout(s, x, y, w, 17, [("as:telescope_1", c)])
