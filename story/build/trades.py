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


def row(s, y, things, d="right"):
    """(物件, 中心) 一件一件摆：摆不下就记下来，不硬塞"""
    for n, cx, *q in things:
        for e in (0, 1, -1, 2, -2, 3, -3):
            if s.mid(n, cx + e, y, q[0] if q else d): break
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


def plates(s, x, y, w, n, k="frame"):
    """码好的成品板，画在后墙上"""
    for i in range(n): B(s, x + (i % 3), y + i * 2, w - (i % 2) * 2, 1, k); B(s, x + (i % 3), y + i * 2 + 1, w - (i % 2) * 2, 1, "edge" if i % 4 == 0 else "rib")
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


# ---- 铸造坊
def machine(s, n, cx, y, w=32, h=28, d="right"):
    """大机器按画板落位，不看图里画了多少，换成品图时位置不变"""
    s.m.obj(cx - w // 2, y, n, d); s.block(cx - w // 2 - 2, y, w + 4, h)


def forge(s, Y):
    """上层拆船分拣，中层精炼锻造，下层浇铸、辊压、冷却、检测、发运。料从左上往右下走一遍"""
    W, H, m = s.W, s.H, s.m; M, U = Y + 84, Y + 164; R = U + 18
    s.levels = [Y]
    # 楼板：中间的浇铸井一直通到顶，只有走道横过去
    s.terrace(14, 676, M, 12); s.terrace(828, 1300, M, 12); s.terrace(1356, W - 14, M, 12)
    s.terrace(14, 640, U, 10); s.terrace(1010, 1300, R, 10); s.terrace(1356, W - 14, R, 10)
    s.shaft(262, Y, U, (M,)); s.shaft(1318, Y, R, (M,))
    s.bridge(676, 828, M); s.bridge(640, 992, U); s.flight(992, U, 18, 1)
    # ---- 下层：主炉
    c = 752; machine(s, "sflcrucible", c, Y, 46, 60)
    pipe(s, [(c + 34, Y + 40), (c + 34, Y + 74), (c + 58, Y + 74), (c + 58, H - 70)], 5)                  # 排烟管，绕开炉子
    B(s, 610, Y + 4, 90, 1, "line"); B(s, 610, Y + 2, 90, 2, "rib"); [B(s, q, Y, 2, 3, "frame") for q in range(612, 700, 11)]                  # 左边：水冷流槽
    B(s, 792, Y + 5, 400, 2, "rib"); B(s, 792, Y + 7, 400, 1, "line"); [B(s, q, Y, 2, 5, "frame") for q in range(796, 1190, 13)]      # 右边：一条辊道串起四台机器
    for n, x in (("sflrollmill", 872), ("sflcoolbath", 978), ("sflplatescan", 1094)): machine(s, n, x, Y)
    crane(s, 800, 1300, Y + 50, ((846, 10, 18, 2), (926, 22, 0, 0), (1036, 8, 26, 2), (1180, 24, 22, 5)))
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
    s.beam(622, M + 6, 700, M - 26, 4, G(s, "rib")); s.beam(622, M + 7, 700, M - 25, 1, G(s, "line")); hopper(s, 716, M - 44, 20, 16)          # 溜槽把钢水引到主炉上方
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
    for i, x in enumerate((924, 946, 972)): plates(s, x, M, (14, 18, 12)[i], (4, 7, 3)[i], "hephaestus_tile3")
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
    s.glow(20, Y + 8, 690, Y + 56, "warm", 26); s.glow(796, Y + 10, 1300, Y + 56, "cool", 30); s.glow(1370, Y + 8, 1470, Y + 40, "warm", 22)


# ---- 引擎圣堂：供能和维护
def turbine(s, x, y, w, h=26):
    """卧式汽轮机：一节比一节粗，底座、轴承、进汽管"""
    c = y + 5 + h // 2; n = 5; a = w // n
    B(s, x - 2, y, w + 4, 5, "skirt"); B(s, x - 2, y + 4, w + 4, 1, "edge")
    for i in range(n): r = int(h / 2 * (.5 + .5 * (i + 1) / n)); B(s, x + i * a, c - r, a, 2 * r, "back"); [B(s, x + i * a + j, c - r, 1, 2 * r, "frame") for j in (0, 1, a // 2)]; B(s, x + i * a, c + r - 2, a, 1, "trim2"); B(s, x + i * a, c - r + 2, a, 1, "line")
    B(s, x - 8, c - 1, w + 14, 3, "rib"); B(s, x - 8, c, w + 14, 1, "line"); s.ring(x + w + 1, c, h // 2 - 3, h // 2 + 1, G(s, "frame")); bay(s, x, y, w, 20)


def breakers(s, x, y, n, h=34):
    """开关柜墙：一格一格的闸，亮着的和灭着的"""
    r = np.random.default_rng([x, y]); B(s, x, y, n * 9 + 2, h, "frame")
    for i in range(n):
        q = x + 2 + i * 9; t = int(h - 4 - r.integers(0, 3) * 4); B(s, q, y + 1, 7, t, "dark")
        for v in range(y + 4, y + t - 3, 6): B(s, q + 1, v, 5, 3, "skirt"); B(s, q + 2, v + 1, 1 + int(r.integers(1, 3)), 1, "line" if r.random() < .7 else "rib")
        B(s, q + 3, y + t + 1, 1, h - t + 6, "line")
    B(s, x, y + h + 6, n * 9 + 2, 2, "rib"); bay(s, x, y, n * 9, 18)


def engine(s, Y):
    W, H, m = s.W, s.H, s.m; T1, T2, T3 = Y + 76, Y + 160, Y + 240; C = 750
    # 左翼只有两层高厅，右翼四层，都通井道
    s.terrace(14, 300, T2, 10); s.terrace(1200, W - 14, T1); s.terrace(1200, W - 14, T2); s.terrace(1290, W - 14, T3); s.bridge(1186, 1290, T3)
    s.terrace(370, 700, T1, 10); s.terrace(800, 1130, T1, 10); s.terrace(470, 700, T2 + 14, 10); s.terrace(800, 1030, T2 + 14, 10); s.bridge(700, 800, T1); s.bridge(700, 800, T2 + 14)
    s.shaft(316, Y, T2, (T1,)); s.shaft(1164, Y, T3, (T1, T2)); s.bridge(341, 370, T1); s.bridge(1130, 1161, T1); s.bridge(341, 470, T2, False); s.bridge(1030, 1161, T2, False); s.flight(455, T2, 14, 1); s.flight(1044, T2, 14, -1)
    # 主汇流柱：十二座堆的能量都并到中间这一根
    B(s, C - 20, Y, 40, 300, "rib"); B(s, C - 15, Y, 30, 300, "dark"); B(s, C - 4, Y + 4, 8, 290, "line"); B(s, C - 1, Y + 4, 2, 290, "exousia_tile28")
    for i, y in enumerate(range(Y + 26, Y + 290, 34)): w = 30 - (i % 3) * 5; B(s, C - w, y, 2 * w, 5, "frame"); B(s, C - w, y + 2, 2 * w, 1, "edge")
    for y, xs in ((Y, (410, 540, 960, 1090)), (T1, (440, 600, 880, 1060)), (T2 + 14, (520, 650, 850, 980))):
        for i, x in enumerate(xs):
            s.mid("sflreactor", x, y, force=True); d = 1 if x < C else -1; o = 74 if y == T2 + 14 else 64 if i in (0, 3) else 58
            pipe(s, [(x, y + 58), (x, y + o - 2 + 4), (C - 22 * d, y + o + 2)] if 0 else [(x - 2, y + 60), (x - 2, y + o)] + [(C - 24 * d, y + o)], 4)
        row(s, y, [("wo:deco_2" if 0 else "sb:deco_6", xs[0] + 66), ("wo:deco_16", xs[2] + 56)])
    # 左下：三座冷却塔，前面一条巡检走道
    for x, w, h, g in ((60, 52, 96, "line"), (142, 40, 122, None), (228, 62, 84, "exousia_tile28")): vessel(s, x, Y, w, h, 9, g)
    pipe(s, [(60, Y + 107), (60, Y + 134), (228, Y + 134), (228, Y + 95)], 5); catwalk(s, 20, 304, T1, (100, 268), Y, 40)
    row(s, Y, [("steamboiler1", 28), ("sflx_engine_coolant", 100), ("steamboiler3", 180), ("wo:deco_17", 118), ("outpostgenerator", 200), ("steamboiler2", 270)]); bay(s, 20, Y, 270, 24); bay(s, 40, T1, 220, 20)
    # 左上：汽轮机厅
    turbine(s, 36, T2, 100, 34); turbine(s, 166, T2, 80, 24); truss(s, 20, 298, T2 + 62, 9, 16); crane(s, 20, 298, T2 + 58, ((92, 8, 20, 5), (214, 14, 0, 0)))
    row(s, T2, [("metallicmachine5", 150), ("wo:deco_18", 262), ("sflx_engine_gauges" if 0 else "wo:console_2", 276)])
    # 右翼：下层维修坞，二层配电，三层值班和祭台，顶层排汽
    crane(s, 1204, 1480, Y + 46, ((1262, 8, 24, 6), (1330, 20, 0, 0), (1420, 12, 14, 8)))
    s.oct(1226, Y, 74, 40, 10, G(s, "frame"), fg=False); s.oct(1230, Y, 66, 36, 9, G(s, "dark"), fg=False); s.ring(1262, Y + 17, 9, 14, G(s, "rib")); s.ring(1262, Y + 17, 4, 6, G(s, "line"))      # 拆开检修的一座堆：只剩壳
    row(s, Y, [("wo:deco_9", 1244), ("wo:deco_5", 1318), ("auto:lathe_1", 1346), ("sflx_engine_piston", 1376), ("wo:container_7", 1396), ("auto:generator", 1420), ("wo:deco_6", 1448)]); bay(s, 1230, Y, 70, 26); bay(s, 1330, Y, 130, 24)
    breakers(s, 1212, T1, 13, 38); breakers(s, 1350, T1, 6, 28); breakers(s, 1424, T1, 5, 46); row(s, T1, [("wo:console_1", 1340), ("sb:deco_5", 1414)])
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
    """集装箱堆场：一列几只，颜色各异，箱门、编号和角件画在箱面上"""
    r = np.random.default_rng([x, seed]); C = [("workshop_tile8", "workshop_tile13"), ("aurea_tile13", "aurea_tile4"), ("hephaestus_tile5", "hephaestus_tile3"), ("orion_tile9", "orion_tile13"), ("steelblades_tile6", "steelblades_tile7"), ("elysia_tile2", "elysia_tile4")]; last = -1
    for i, n in enumerate(cols):
        for j in range(n):
            c = int(r.integers(len(C))); c = (c + 1) % len(C) if c == last else c; last = c; a, b = C[c]; q = x + i * (w + 2) + int(r.integers(0, 3)); f = y + j * h
            B(s, q, f, w, h - 1, a); B(s, q, f, w, 1, "frame"); B(s, q, f + h - 2, w, 1, b); [B(s, q + v, f + 1, 1, h - 3, "frame") for v in range(3, w - 1, 4)]; B(s, q + w - 7, f + 2, 5, h - 5, b); B(s, q + w - 5, f + 2, 1, h - 5, "frame"); B(s, q, f, 1, h - 1, "trim2"); B(s, q + w - 1, f, 1, h - 1, "trim2")
    bay(s, x, y, len(cols) * (w + 2), 20)


def dock_wings(s, Y, T1, T2, T3):
    W, m = s.W, s.m
    # 左翼检修：底层干船坞，二层发动机，三层气密试验，顶层调度塔
    hangar(s, 24, Y, 176, 56); s.mid("sflfrigatedock", 110, Y + 8, force=True); B(s, 78, Y, 5, 9, "rib"); B(s, 138, Y, 5, 9, "rib")
    catwalk(s, 40, 180, Y + 26, (44,), Y); row(s, Y, [("sflx_dock_pump", 60), ("wo:deco_9", 92), ("wo:container_7", 128), ("wo:deco_4", 158), ("arcana_misc_yellowScaffold", 176)]); bay(s, 30, Y, 160, 40)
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
    boxes(s, 1338, Y, (2, 4, 5, 3, 5, 1), 3); crane(s, 1334, 1480, Y + 52, ((1400, 0, 24, 7),)); row(s, Y, [("wo:deco_12", 1392), ("au:storage_12", 1444), ("wo:deco_16", 1346)])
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
def stall(s, x, y, w, sign, goods, c=("arcana_lunar_tile14", "arcana_lunar_tile1"), loft=True):
    """一个摊：柜台后面是货，头上是条纹篷，再上面一间放货的小阁楼"""
    B(s, x, y, w, 9, "back"); B(s, x, y, w, 3, "skirt"); [B(s, q, y, 1, 13, "post") for q in (x, x + w - 1)]
    for i in range(w + 4): B(s, x - 2 + i, y + 9 + (0 if 2 < i < w + 1 else -1), 1, 3, c[(i // 3) % 2])
    B(s, x - 2, y + 12, w + 4, 1, "trim2")
    if loft: B(s, x + 2, y + 13, w - 4, 8, "back"); B(s, x + 2, y + 21, w - 4, 2, "shell"); B(s, x + 4, y + 15, w // 3, 4, "win")
    if sign: s.pin(sign, x + w * .68 if loft else x + w / 2, y + 15)
    q = x + 1
    for n in goods:
        v = s.put(n, q, y); q += v + 1
    s.lamp("sfld_market_hang", x + w // 2, y + 9) if 0 else m_light(s, x + w // 2, y + 7); bay(s, x, y, w, 12)


def m_light(s, x, y, k="warm"): s.m.obj(int(x), int(y), "sfllight_" + k)


def hoods(s, x, y, w, things, duct):
    """明档厨房：一排灶，每两口灶一只烟罩，全并进上面一根风管"""
    B(s, x, y, w, 14, "back"); B(s, x, y, w, 4, "shell"); B(s, x, y + 4, w, 1, "edge"); q = x + 2; i = 0
    B(s, x, duct, w, 6, "rib"); B(s, x, duct + 2, w, 1, "line")
    for a in range(x + 4, x + w - 18, 24): s.poly([(a, y + 9), (a + 18, y + 9), (a + 12, y + 17), (a + 6, y + 17)], G(s, "frame"), fg=False); B(s, a, y + 8, 19, 1, "trim2"); B(s, a + 7, y + 17, 5, duct - y - 17, "rib"); m_light(s, a + 9, y + 7)
    while q < x + w - 6: v = s.put(things[i % len(things)], q, y); i += 1; q += v + 2 + int(s.rng.integers(0, 4))
    bay(s, x, y, w, 14)


def market_up(s, Y, T):
    W, m = s.W, s.m; r = s.rng; LU = "arcana_lunar_tile"; ne = ["mi:neonSign_1", "mi:neonSign_4", "or:walldeco_7", "mi:neonSign_3", "mi:neonSign_6", "or:walldeco_9", "mi:neonSign_5", "or:walldeco_8"]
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
    for i, x in enumerate(range(34, 340, 38)): B(s, x, y, 2, 14, "post"); s.poly([(x - 13, y + 14), (x + 15, y + 14), (x + 3, y + 21), (x - 1, y + 21)], C[i % 5][0], fg=False); row(s, y, [("sfld_market_table", x + 1), ("sfld_market_seat", x - 5), ("sfld_market_seat1", x + 8)]); m_light(s, x + 1, y + 12)
    bay(s, 30, y, 310, 16)
    with Style(s, dict(back="horizon_tile5", shell="horizon_tile8")):
        B(s, 1236, y, 340, 26, "back"); B(s, 1236, y + 26, 340, 2, "shell"); [B(s, q, y + 20, 9, 2, "win") for q in range(1244, 1566, 18)]; [B(s, q, y, 2, 26, "post") for q in range(1236, 1580, 57)]
    row(s, y, [("sflx_market_claw", 1252), ("sflx_market_claw", 1264), ("sflx_market_claw", 1276), ("sc:storage_6", 1306), ("sflx_market_tank", 1346), ("sflx_market_tank", 1366), ("pagodaaquarium", 1392), ("ne:deco_4", 1424), ("sc:deco_1", 1448), ("sc:deco_2", 1470), ("saloonpiano", 1510), ("mi:vendingMachine_1", 1548)]); s.glow(1244, y + 8, 1570, y + 18, "cool", 24); bay(s, 1240, y, 330, 20)
