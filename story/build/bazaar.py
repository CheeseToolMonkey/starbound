"""夜市底层的楼。原来二十四栋全是同一个 house()，换成十六栋各做各生意的房子，每种只有一栋。画法和 dwell.py 一样用 Lot。"""
from dwell import Lot, KINDS
import shops
from trades import racks, drawers, tiers, B
from town import E_
import dwell

GOODS = """sfld_market_plant sfld_market_plant1 sfld_market_plant2 sfld_market_crate sfld_market_crate1 sfld_market_crate2 sfld_market_cratel sfld_market_cab sfld_market_cab1 sfld_market_cab2 sfld_market_seat sfld_market_lamp1 ne:deco_1 sc:deco_3 nt:plant_4
 nt:plant_6 lu:storage_5 lu:pot_1 lu:pot_2 burlapsack floursack ricebasket orangebasket tomatobasket wickerbasket3 mi:urbanTallPlant_2 mi:greenFuelCanister ly:deco_2 ly:storage_1 ne:storage_4 nt:storage_4 sc:storage_3 hylotltrashcan barrel""".split()
HUNG = """sfld_market_ledge sfld_market_ledge1 sfld_market_ledge2 sfld_market_pics sfld_market_pics1 sfld_market_pics2 sfld_market_pic sfld_market_pic1 sfld_market_pic2 sfld_market_dial lu:walldeco_1 lu:walldeco_4 lu:walldeco_5 lu:walldeco_6 mi:poster_3 mi:poster_4 mi:poster_5
 sc:poster_1 sc:poster_2 mi:notice_1 hylotlmovieposter1 hylotlmovieposter2 hylotlmovieposter3 hylotlstyleposter nt:scroll_5""".split()


class Shop(Lot):
    small, walls = GOODS, HUNG
    lamps = ["sfld_market_hang", "sfld_market_hang1", "sfld_market_hang2", "cy:light_1", "cy:light_2", "nt:light_3"]
    def fill(s, a, b, h, t, floor, wall="", back=True, lamp=True, more=1.6, kind="warm"):
        s.spot(a, b, h, "shop"); back and s.back(a, b, h, t); s.put(a + 1, b - 1, h, floor, more=more); t >= 8 and s.pins(a + 1, b - 1, h + (6 if t >= 10 else 5), wall, True)
        n = max(1, round((b - a) / 22)); lamp and [s.lamp(a + int((b - a) * (i + .5) / n), h + t) for i in range(n)]; [s.light(q, h + 5, kind if i % 2 else "warm") for i, q in enumerate(range(a + 7, b, 14))]
    def counter(s, a, h, n, theme, reach=9):
        """柜台：n 放在 a 附近第一处放得下的地方，登记成店面，店员由 shops.py 安排"""
        from town import dims, full
        n = full(n); x0, _, x1, _ = dims(n); w = x1 - x0
        for d in sorted(range(-reach, reach + 1), key=abs):
            X = s.X(a + d, w)
            if s.T.fits(n, X - x0, s.y + h) and s.T.put(n, X, s.y + h, force=True): break
        else: raise AssertionError((theme, "no room for the counter", s.x, s.y + h))
        shops.site(s.T, theme, X - x0, X - x0, s.y + h, s.y + h, "^" + n.rstrip("012") + r"\d?$")
    def sells(s, theme, at, a=0, b=None, h=0, t=8, clerk=True, name=None):
        b = b or s.w; shops.site(s.T, theme, s.X(a, b - a) - 1, s.X(a, b - a) + b - a + 1, s.y + h, s.y + h + t, at, clerk, name)
    def neon(s, a, h, w, t, sign):
        """伸出屋面的招牌架"""
        s.bg(a, h, w, t, "dark"); s.bg(a - 1, h - 1, w + 2, 1, "edge"); s.bg(a - 1, h + t, w + 2, 1, "edge"); [s.bg(q, h - 3, 1, 2, "frame") for q in (a + 1, a + w - 2)]; s.T.pin(sign, s.X(a + w // 2), s.y + h + 1, force=True); s.light(a + w // 2, h + t + 2, "cool")


def cinema(T, x, y, st, flip):
    """放映厅：座位一排比一排高，银幕占满一面墙；门厅楼上是放映间，从最后一排的后门进去"""
    L = Shop(T, x, y, 70, st, flip); e = 30; L.wall(0, 0, e); L.wall(68, 0, e); L.floor(0, 70, e + 2); L.plain(2, 68, 0, e, low=2); L.door(0, 0); L.door(68, 0)
    L.wall(20, 6, 15); L.bg(20, 0, 2, 6, "shell"); L.floor(2, 22, 15); L.wall(20, 21, e); L.door(20, 15)
    L.fill(2, 20, 0, 13, "sc:storage_6 sfld_market_table mi:vendingMachine_3", "hylotlmovieposter2 hylotlmovieposter3"); L.fill(2, 20, 15, 13, "ne:deco_4 tvstation sc:deco_5 sfld_market_seat", "bunkerpanel1")
    for i in range(5): a = 46 - i * 6; L.deck(a - 6, a, 3 * (i + 1)) ; L.put(a - 6, a, 3 * (i + 1), "sc:chair_1 sc:chair_1" if i % 2 else "sc:chair_1"); L.bg(a - 6, 0, 6, 3 * i + 1, "skirt")
    L.win(50, 9, 16, 12); L.T.pin("mi:neonSign_2", L.X(58), y + 13, force=True); L.put(48, 67, 0, "sc:deco_1 sfld_market_div sc:deco_1"); L.light(57, 15, "cool"); L.light(34, 24, "cool"); L.light(44, 6); L.spot(24, 34, 12, "seats")
    L.neon(8, e + 6, 14, 5, "mi:neonSign_6"); L.rungs(60, 0, e + 2); L.yard(24, 60, e + 2, "sfld_market_seat+sfld_market_table1+sfld_market_seat sfld_market_plant neonhologram sfld_market_lamp", rail=True); L.sells("snackbar", "scorpio_storage_6"); return L.done(70, e)


def bathhouse(T, x, y, st, flip):
    """澡堂：高出街面的热水池，从池上的木桥走过去；锅炉房顶着一根大烟囱，楼上是歇脚的席子间"""
    L = Shop(T, x, y, 66, st, flip); f = 17; e = 30; L.wall(0, 0, e); L.wall(64, 0, e); L.floor(0, 66, f); L.floor(0, 66, e); L.door(0, 0); L.door(64, 0)
    L.plain(2, 64, 0, 15, "bleuark_tile2", "bleuark_tile5", 6)
    L.both(14, 0, 1, 4, "slab"); L.both(43, 0, 1, 4, "slab"); L.m.liquid(L.X(15, 28), y, 28, 3, "water"); L.stair(9, 0, 5, 1, cut=False); L.deck(14, 44, 5, True); L.stair(48, 0, 5, -1, cut=False); L.spot(20, 36, 5, "pool")
    [L.bg(q, 8 + (q % 5), 1, 1, "orion_tile2") for q in range(16, 42, 3)]; L.pins(16, 42, 10, "lu:walldeco_3 hylotlpainting2 coralmirror"); [L.light(q, 9, "cool") for q in (18, 29, 40)]
    L.counter(50, 0, "sfld_market_desk", "bath", 4); L.fill(55, 64, 0, 15, "refinery craftingfurnace", "medievalclock", back=False); L.put(2, 9, 0, "clothingrack"); L.bg(56, 15, 5, 30, "rib"); L.bg(57, 15, 1, 30, "edge"); L.bg(55, 45, 7, 2, "rib")
    L.rungs(3, 0, f); L.wall(38, f + 6, e - 2); L.bg(38, f, 2, 6, "shell"); L.fill(9, 38, f, 11, "hylotlclassicchair+hylotlclassictable+hylotlclassicchair lu:deco_15 teapot1 lu:chair_2", "hylotlcalligraphy1 hylotlpainting1"); L.fill(40, 54, f, 11, "bathroomstall bathroomstall lu:storage_3", "bathroomhanddryer")
    from trades import eaves; eaves(T, L.X(0, 66), y + e, 66); T.block(L.X(0, 66), y + e, 66, 12); return L.done(66, e)


def traindiner(T, x, y, st, flip):
    """列车餐厅：两节退役的车厢停在轨道上当厨房，站台雨棚就是二楼的露天座"""
    L = Shop(T, x, y, 68, st, False); f = 15; L.bg(0, 0, 68, 1, "rib"); [L.bg(q, 0, 2, 1, "edge") for q in range(1, 66, 5)]
    for q in (3, 24, 45, 64): L.bg(q, 0, 2, f - 1, "post"); L.beam(q + 1, f - 6, q + 5, f - 2, 1, "frame")
    T.put("mi:metroTrainBack", x + 8, y + 1, force=True); T.put("mi:metroTrainMid", x + 30, y + 1, force=True); L.block(8, 1, 46, 9); L.counter(58, 0, "sfld_market_cabl1", "diner"); L.put(1, 8, 0, "mi:floorSign")
    L.deck(0, 68, f, True); L.rungs(58, 0, f); L.spot(10, 40, f, "deck"); L.put(1, 57, f, "sfld_market_seat+sfld_market_table+sfld_market_seat sfld_market_lamp sflx_market_ramen sfld_market_seat+sfld_market_table1+sfld_market_seat sfld_market_plant1", more=3)
    [L.bg(q, f, 2, 15, "post") for q in (4, 33, 62)]; [L.both(q, f + 15 + (q // 4) % 2, 1, 2, ("roof", "trim2")[(q // 4) % 2]) for q in range(0, 68)]; [L.light(q, f + 8) for q in (12, 33, 56)]; [L.light(q, 11, "cool") for q in (18, 42)]; [L.lamp(q, f + 15) for q in (12, 24, 44, 56)]
    L.block(0, f + 15, 68, 4); L.neon(26, f + 21, 14, 4, "mi:neonSign_5"); return L.done(68, f + 17)


def hawker(T, x, y, st, flip):
    """熟食中心：四面没有墙，三层摊位绕着中间一部来回折的宽梯，一个大屋顶盖着"""
    L = Shop(T, x, y, 72, st, flip); e = 41; H = (0, 14, 27)
    for q in (2, 24, 46, 68): L.bg(q, 0, 2, e, "post"); L.bg(q, 0, 1, e, "edge")
    for h in H[1:]: L.deck(0, 72, h); L.rail(0, 26, h); L.rail(46, 72, h)
    L.stair(28, 0, 14, 1, cut=False); L.stair(42, 14, 27, -1, cut=False)
    G = (("lu:deco_9 sfld_market_seat sfld_market_table", "sfld_market_shelf2 sfld_market_cabl marketstall1"), ("marketcart1 sfld_market_seat+sfld_market_table1", "nt:stall_1 nt:potion_3 sfld_market_desk"), ("marketstall3 sfld_market_cabl1", "sfld_market_shelf sfld_market_seat+sfld_market_table2+sfld_market_seat"))
    for h, (a, b) in zip(H, G):
        for p, q, t in ((1, 26, a), (46, 71, b)): L.spot(p, q, h, "stall"); L.bg(p + 1, h, q - p - 2, 3, "skirt"); L.bg(p + 1, h + 9, q - p - 2, 2, "roof"); L.put(p + 1, q - 1, h, t, more=2); L.light((p + q) // 2, h + 7); L.lamp(p + 5, h + (13 if h == 0 else 12) - 0) if h < 27 else None
    for q in range(-2, 74): u = 1 - abs(q + .5 - 36) / 38; t = int(6 * u) ; 0 <= L.X(q) and L.both(q, e + t, 1, 2, "roof")
    L.bg(0, e - 1, 72, 1, "edge"); L.neon(30, 32, 12, 5, "mi:neonSign_3"); L.block(0, e, 72, 9); [L.sells(th, at, a, b, h, 3, c) for th, at, a, b, h, c in (("curry", "lunar_deco_9", 1, 26, 0, True), ("greens", "marketstall", 46, 71, 0, False), ("juice", "marketcart1", 1, 26, 14, False), ("potions", "nether_stall", 46, 71, 14, False), ("grain", "marketstall", 1, 26, 27, False), ("sweet", "sfld_market_(cabl|shelf)", 46, 71, 27, False))]; return L.done(72, 14)


def dancehall(T, x, y, st, flip):
    """游戏厅楼上是舞池：楼梯在正面橱窗里，舞池高两层，边上吊着一圈卡座"""
    L = Shop(T, x, y, 60, st, flip); f = 14; e = 40; L.wall(0, 0, e); L.wall(58, 0, e); L.floor(0, 60, f); L.floor(0, 60, e); L.door(0, 0); L.door(58, 0)
    L.counter(51, 0, "sfld_market_cabl2", "arcade", 4); L.fill(16, 50, 0, 12, "arcadestarbound arcadered arcadepurple arcadedance arcadeblue mi:vendingMachine_2", "arcadesign softdrinksign", kind="cool"); L.plain(2, 16, 0, 12); L.stair(2, 0, f, 1)
    L.plain(2, 58, f, e - f - 2, low=2); L.win(20, f + 4, 22, 4); L.spot(20, 40, f, "dance"); L.put(17, 57, f, "sc:deco_1 sc:deco_2 sc:deco_1 clubdecks", more=4); L.T.hang("sc:light_1", L.X(30), y + e - 2, force=True); [L.light(q, f + 7, "cool") for q in (12, 30, 50)]; L.pins(16, 56, f + 9, "sc:deco_6 ne:deco_9 sc:poster_1")
    L.deck(2, 18, f + 13, True); L.deck(42, 58, f + 13, True); L.deck(18, 42, f + 13) if 0 else None; L.rungs(4, f, f + 13); L.rungs(50, f, f + 13); L.put(10, 18, f + 13, "ne:chair_2"); L.put(42, 50, f + 13, "ne:chair_3"); [L.light(q, f + 18) for q in (10, 50)]; L.spot(10, 17, f + 13, "box"); L.spot(43, 49, f + 13, "box")
    L.neon(18, e + 4, 24, 5, "ne:deco_2"); L.T.pin("mi:neonSign_7", L.X(37), y + e + 5, force=True); return L.done(60, e)


def pawnshop(T, x, y, st, flip):
    """当铺：从地面到屋顶一整墙货架，掌柜坐在半空那间吊着的小账房里"""
    L = Shop(T, x, y, 56, st, flip); e = 40; L.wall(0, 0, e); L.wall(54, 0, e); L.floor(0, 56, e); L.door(0, 0); L.door(54, 0); L.plain(2, 54, 0, e - 2, low=3)
    for j, h in enumerate((11, 20, 29)):
        L.deck(2, 20, h); L.deck(38, 54, h); [L.put(a, b, h, t, more=1.2) for a, b, t in ((9, 20, ("medievalarmor goldenurn", "frontiergramophone vaseclassiclarge1", "sandstonestatuehuman goldvase1")[j]), (38, 47, ("grandfatherclock trophygold", "protectorateguitar propellerx", "medievalglobe sfld_market_crate2")[j]))]
        L.spot(10, 19, h, "rack"); L.light(12, h + 4); L.light(42, h + 4)
    for h0, h1 in ((0, 11), (11, 20), (20, 29)): L.rungs(3, h0, h1); L.rungs(48, h0, h1)
    L.fill(9, 47, 0, 9, "sfld_market_shelf1 sfld_market_desk2 sfld_market_cab giantglobex frontiervault sfld_market_cratel2", "paintingcreationofpixel", back=False, lamp=False)
    [L.bg(q, 27, 1, 11, "frame") for q in (23, 34)]; L.both(21, 14, 16, 12, "shell"); L.fg(23, 16, 12, 8, None); L.bg(23, 16, 12, 8, "trim2"); L.win(25, 19, 8, 3); L.fg(21, 16, 2, 6, None); L.fg(35, 16, 2, 6, None); L.deck(20, 21, 16); L.stair(20, 11, 16, 1, cut=False) if 0 else L.deck(20, 23, 16); L.deck(35, 38, 16); L.put(23, 35, 16, "sfld_market_desk1 sfld_market_seat"); L.light(29, 21); L.spot(24, 33, 16, "office")
    L.neon(20, e + 4, 16, 5, "or:walldeco_9"); L.sells("pawn", "sfld_market_desk sfld_market_cab"); return L.done(56, e)


def karaoke(T, x, y, st, flip):
    """歌厅：一根柱子两边挂小包厢，一左一右一间比一间高，中间一架直梯"""
    L = Shop(T, x, y, 60, st, flip); L.bg(26, 0, 8, 44, "rib"); L.bg(29, 0, 2, 44, "edge"); L.fill(1, 25, 0, 9, "ne:storage_3 sfld_market_desk ne:chair_3", back=False, lamp=False); L.fill(35, 59, 0, 9, "ne:deco_4 ne:table_3 ne:chair_2 ne:deco_1", back=False, lamp=False)
    h0 = 0
    for i, h in enumerate((11, 18, 25, 32)):
        a = 4 if i % 2 == 0 else 34; L.both(a, h - 2, 22, 13, "shell"); L.fg(a + 2, h, 18, 9, None); L.bg(a + 2, h, 18, 9, ("horizon_tile5", "lunar_tile8", "orion_tile9", "exousia_tile12")[i]); L.bg(a + 2, h, 18, 1, "edge"); L.bg(a + 2, h + 8, 18, 1, "edge"); d = 24 if a == 4 else 34; L.fg(d, h, 2, 6, None); L.block(d - 1, h, 4, 6)
        L.deck(26, 34, h); L.put(a + 3, a + 19, h, ("ne:chair_2 cy:table_1 ne:deco_8", "sc:chair_1 sc:table_1 sc:chair_1 sc:deco_3", "lu:chair_2 lu:table_1 lu:chair_1", "ne:chair_3 cy:table_2 cy:deco_1")[i], more=2); L.pins(a + 3, a + 19, h + 5, ("ne:deco_2", "sc:poster_2", "lu:walldeco_3", "ne:deco_9")[i], False); L.light(a + 10, h + 5, "cool" if i % 2 else "warm"); L.spot(a + 6, a + 16, h, "box")
        L.rungs(28, h0, h) ; h0 = h
    L.neon(20, 47, 20, 5, "sc:deco_4"); L.sells("karaoke", "sfld_market_desk neonwave_storage_3 neonwave_table"); return L.done(60, 9)


def mushroom(T, x, y, st, flip):
    """高脚酒台：一根粗柱子顶着一只大圆盘，酒吧在盘上，盘底下是没有顶的啤酒园"""
    L = Shop(T, x, y, 56, st, flip); f = 25; L.bg(22, 0, 12, f - 2, "shell"); L.bg(24, 0, 8, f - 2, "back"); [L.beam(q, f - 11, r, f - 2, 2, "post") for q, r in ((23, 8), (32, 47))]; L.floor(3, 53, f); L.bg(0, f - 2, 56, 1, "edge"); L.deck(0, 3, f); L.deck(53, 56, f); L.rungs(26, 0, f)
    L.put(1, 21, 0, "sfld_market_seat+sfld_market_table2+sfld_market_seat sfld_market_lamp1 barrellarge", more=2); L.put(35, 55, 0, "mi:orangeBench juicekeg sfld_market_seat+sfld_market_table1", more=2); L.spot(4, 18, 0, "garden"); L.spot(36, 50, 0, "garden")
    L.rail(0, 56, f); L.sells("tavern", "penguinbartop", 0, 28, f); L.put(2, 25, f, "penguinbartop outpostbarstool outpostbarstool sc:storage_6"); L.put(32, 55, f, "cy:chair_1+cy:table_2+cy:chair_2 sfld_market_plant cy:deco_2", more=2); L.spot(4, 20, f, "bar"); L.spot(34, 50, f, "bar")
    for q in range(56): u = abs((q + .5) / 56 * 2 - 1); t = int(9 * (1 - u ** 2) ** .5); L.both(q, f + 13 + t // 2, 1, 2, "roof")
    [L.bg(q, f, 2, 14, "post") for q in (6, 27, 48)]; [L.lamp(q, f + 13 + 3) for q in (16, 40)]; [L.light(q, h) for q, h in ((10, 6), (45, 6), (14, f + 7), (42, f + 7))]; L.block(0, f + 13, 56, 8); L.neon(18, f + 23, 20, 4, "penguinbarsign"); return L.done(56, 24)


def carlift(T, x, y, st, flip):
    """改装车行：两座升降台，一辆车举在半空，另一辆正拆到一半；零件夹层在车位后面"""
    L = Shop(T, x, y, 68, st, flip); e = 32; [L.bg(q, 0, 3, e, "shell") for q in (0, 32, 65)]; L.plain(3, 65, 0, e, "back", "skirt", 4); L.floor(0, 68, e + 2); [L.fg(q, 8, 3, e - 8, "shell") for q in (0, 65)]
    for c, h, n in ((17, 13, "mi:flyingCarBetter_1"), (49, 5, "mi:roxyCar")): [L.bg(c + d, 0, 2, h + 1, "frame") for d in (-8, 7)]; L.bg(c - 9, h, 19, 1, "edge"); T.mid(n if "roxy" not in n else "mi:brokenCar", L.X(c), y + h + 1, force=True); L.block(c - 8, h, 17, 7)
    L.deck(3, 65, 21); L.rungs(29, 0, 21); L.rail(3, 28, 21); L.put(4, 28, 21, "mi:steelShelf_1 protectoratetoolbox mi:steelShelf_2", more=2); L.put(36, 64, 21, "wo:deco_13 mi:tallOutpostCrate tungstenchair wo:auto_paint craftinganvil", more=2); L.spot(6, 24, 21, "parts"); L.spot(40, 60, 21, "parts")
    L.put(4, 28, 0, "mi:redFuelCanister protectoratetoolbox stepladder", more=3); L.counter(56, 0, "sfld_market_cabl", "carlift", 6); L.put(36, 55, 0, "mi:hazardFence craftinganvil mi:greenFuelCanister", more=3); L.pins(5, 28, 7, "garagetools dangersignh"); [L.light(q, h, k) for q, h, k in ((12, 9, "cool"), (50, 14, "warm"), (16, 26, "warm"), (50, 26, "cool"))]
    L.rungs(60, 21, e + 2); L.yard(4, 58, e + 2, "outpostgenerator mi:largeOutpostCrate sfld_market_lamp antenna"); L.neon(24, e + 10, 16, 5, "mi:neonSign_1") if 0 else None; return L.done(68, e)


def tankshop(T, x, y, st, flip):
    """水族铺：一面从地到顶的水墙，喂鱼的人走在缸顶的廊上"""
    L = Shop(T, x, y, 60, st, flip); e = 36; L.wall(0, 0, e); L.wall(58, 0, e); L.floor(0, 60, e); L.door(0, 0); L.door(58, 0); L.plain(2, 58, 0, e - 2, low=2)
    for a, w, t in ((5, 14, 20), (22, 16, 26), (41, 14, 17)): L.bg(a - 1, 3, w + 2, t + 2, "frame"); L.bg(a, 4, w, t, "bleuark_tile12"); [L.bg(a + int(L.r.integers(1, w - 1)), 5 + int(L.r.integers(0, t - 4)), 1, 1, "orion_tile2") for _ in range(9)]; [L.bg(q, 4, 1, int(L.r.integers(2, 8)), "polar_tile4") for q in range(a + 1, a + w - 1, 3)]; L.light(a + w // 2, t // 2, "cool")
    L.counter(48, 0, "sfld_market_desk1", "aquarium"); L.put(3, 47, 0, "sflx_market_tank apexaquarium1 pagodaaquarium sflx_market_tank apexaquarium2", more=2); L.deck(2, 58, 23, True); L.rungs(3, 0, 23); L.put(9, 57, 23, "seaweedpot sfld_market_crate1 seachair barrel sfld_market_cab2 anchorx coralmirror", more=3); L.pins(10, 56, 27, "hylotlpainting3 neonhylotlhead hylotlneon"); L.spot(12, 50, 23, "walk"); L.light(20, 28); L.light(44, 28); L.neon(20, e + 4, 18, 6, "hylotlsign1b"); return L.done(60, 22)


def apothecary(T, x, y, st, flip):
    """药铺：一座窄塔，四面抽屉一直排到顶，三圈细廊，一部贴墙的梯子"""
    L = Shop(T, x, y, 40, st, flip); e = 44; L.wall(0, 0, e); L.wall(38, 0, e); L.floor(0, 40, e); L.door(0, 0); L.door(38, 0); L.bg(2, 0, 36, e - 2, "back")
    for h in range(8, e - 6, 4):
        for q in range(4, 36, 4): L.bg(q, h, 3, 3, "skirt"); L.bg(q + 1, h + 1, 1, 1, "edge")
    for i, h in enumerate((12, 22, 32)): L.deck(2, 38, h); L.rungs(31, h - (12 if i == 0 else 10), h); L.put(3, 30, h, ("nt:storage_5 nt:plant_4 sfltea_jar", "medievalcodex nt:potion_3 nt:storage_4 nt:plant_6", "nt:storage_6 spookycauldron sfltea_jar")[i], more=2); L.spot(6, 26, h, "ring"); L.light(16, h + 4, "cool" if i % 2 else "warm")
    L.put(3, 30, 0, "nt:stall_2 craftingmedical sfld_market_desk2", more=2); L.light(14, 6); L.T.hang("sfltea_herbs", L.X(12), y + 10, force=True); L.T.hang("sfltea_herbs", L.X(22), y + 10, force=True); L.neon(12, e + 4, 16, 5, "or:walldeco_7") if 0 else None; L.sells("herbs", "nether_stall"); return L.done(40, 10)


def dyeworks(T, x, y, st, flip):
    """染坊：一口口染缸，长布从高架上垂下来，人在布中间的竹桥上走"""
    L = Shop(T, x, y, 64, st, flip); C = ("lunar_tile14", "bleuark_tile12", "astral_tile8", "elysia_tile2", "orion_tile14", "hephaestus_tile3", "orion_tile13")
    [L.bg(q, 0, 2, 42, "post") for q in (2, 22, 42, 60)]; [L.bg(0, h, 64, 1, "frame") for h in (29, 41)]
    for i, q in enumerate(range(6, 60, 4)):
        if q in (22, 42): continue
        n = 12 + (i * 7) % 11; h = 41 if i % 3 else 29; L.bg(q, h - n, 3, n, C[i % 7]); L.bg(q, h - n, 3, 1, "trim2")
    L.counter(44, 0, "sfld_market_desk2", "dye"); L.fill(3, 42, 0, 10, "barrellarge sfltea_jar barrellarge clothingrack refinery barrellarge ru:deco_11 sfltea_shoes mannequin", back=False, lamp=False); L.deck(0, 64, 16, True); L.stair(34, 0, 16, -1, cut=False); L.put(2, 60, 16, "clothingrack mannequin sfld_market_seat yarnbasket sfld_market_div1", more=5); L.spot(4, 16, 16, "bridge"); L.spot(44, 60, 16, "bridge")
    L.rungs(52, 16, 30); L.deck(40, 64, 30, True); L.put(40, 51, 30, "medievalbucket sfld_market_seat"); [L.light(q, h) for q, h in ((12, 6), (48, 6), (12, 21), (46, 21), (50, 35))]; return L.done(64, 14)


def pagoda(T, x, y, st, flip):
    """茶塔：一层比一层小，每层一圈飞檐一圈外廊，楼梯在塔心里转"""
    from trades import eaves
    L = Shop(T, x, y, 62, st, flip); R = [(6, 56, 0, 12), (12, 50, 14, 11), (18, 44, 27, 10)]
    for i, (a, b, h, t) in enumerate(R):
        L.wall(a, h, h + t); L.wall(b - 2, h, h + t); L.back(a + 2, b - 2, h, t); L.floor(a - 5, b + 5, h + t + 2) if i < 2 else L.floor(a - 3, b + 3, h + t + 2)
        L.door(a, h); L.door(b - 2, h); [L.both(q, h + t + 1 + abs(k) , 1, 1, "roof") for q, k in ((a - 7, 1), (a - 6, 0), (b + 5, 0), (b + 6, 1)) if 0 <= q < 62]; i and L.rail(a - 11 + 6, a, h); i and L.rail(b, b + 5, h)
    L.stair(21, 0, 14, 1); L.stair(38, 14, 27, -1)
    for (a, b, h, t), (l, r) in zip(R, (("lu:chair_1+lu:table_1+lu:chair_1", "lu:storage_7 lu:deco_11 sfld_market_cab1"), ("lu:deco_9", "lu:storage_4 lu:pot_2"), ("lu:chair_2+lu:table_1+lu:chair_1 lu:deco_3", ""))):
        if h < 27: L.put(a + 3, 20 if h == 0 else 24, h, l); L.put(36 if h == 0 else 39, b - 3, h, r, more=2)
        else: L.put(a + 3, b - 3, h, l, more=2)
        L.pins(a + 4, b - 4, h + 6, "lu:walldeco_4 lu:walldeco_3 lu:walldeco_6", True); [L.light(q, h + 5) for q in (a + 8, b - 9)]; L.spot(a + 3, b - 3, h, "tea"); L.lamp(a + 6, h + t); L.lamp(b - 7, h + t)
    eaves(T, L.X(15, 32), y + 39, 32); L.block(12, 39, 38, 12); L.sells("tea", "lunar_deco_9", 0, 62, 0, 30); return L.done(50, 27, 6)


def ring(T, x, y, st, flip):
    """拳台：擂台在正中，两边是看台，头顶吊着灯架和计分屏"""
    L = Shop(T, x, y, 74, st, flip); e = 34; [L.bg(q, 0, 2, e, "post") for q in (0, 24, 48, 72)]; L.bg(0, e, 74, 3, "rib"); L.bg(0, e + 1, 74, 1, "edge"); [L.beam(q, e, q + 5, e + 3, 1, "frame") for q in range(2, 70, 10)]
    L.deck(24, 50, 5); L.bg(24, 0, 26, 4, "skirt"); [L.bg(q, 5, 1, 6, "edge") for q in (24, 49)]; [L.bg(24, h, 26, 1, "lunar_tile14") for h in (7, 9)]; L.stair(19, 0, 5, 1, cut=False); L.stair(54, 0, 5, -1, cut=False); L.put(27, 47, 5, "targetdummy outpostbarstool targetdummy")
    for i in range(3):
        L.deck(1 + 0, 16 - 5 * i, 4 * (i + 1)); L.deck(58 + 5 * i, 73, 4 * (i + 1)); L.put(11 - 5 * i, 16 - 5 * i, 4 * (i + 1), "mi:urbanPublicChair outpostbarstool"); L.put(58 + 5 * i, 63 + 5 * i, 4 * (i + 1), "outpostbarstool mi:urbanPublicChair") if i else L.counter(58, 4, "sfld_market_desk", "boxing", 2)
    L.bg(27, 18, 20, 9, "frame"); L.bg(28, 19, 18, 7, "dark"); T.pin("mi:neonSign_7", L.X(37), y + 21, force=True); [L.bg(q, 27, 1, 7, "trim2") for q in (30, 43)]; [L.light(q, h, k) for q, h, k in ((37, 12, "warm"), (30, 16, "cool"), (44, 16, "cool"), (8, 16, "warm"), (66, 16, "warm"))]; L.spot(28, 46, 5, "ring"); L.spot(2, 6, 12, "stand"); L.spot(69, 72, 12, "stand")
    L.T.pin("wargroovebanner1", L.X(12), y + 22, force=True); return L.done(74, 5)


def limbs(T, x, y, st, flip):
    """义肢铺：楼下试手试脚，楼上无尘间隔着玻璃看得见师傅干活，屋顶是他养的机器鸟"""
    L = Shop(T, x, y, 54, st, flip); f = 14; e = 27; L.wall(0, 0, e); L.wall(52, 0, f); L.floor(0, 54, f); L.door(0, 0); L.door(52, 0); L.floor(0, 36, e); L.wall(34, f, e); L.door(34, f)
    L.fill(2, 38, 0, 12, "mannequin sfld_market_desk mannequin shootingtarget ne:storage_2", "bunkerpanel2 sc:deco_6", kind="cool"); L.plain(39, 52, 0, 12); L.stair(38, 0, f, 1)
    L.fill(2, 34, f, 11, "craftingmedical techlabconsole2 mechassemblystation capturestation", "bunkerdisplay2 mi:wallMonitor", kind="cool"); L.win(10, f + 5, 14, 3); L.yard(36, 54, f, "sfld_market_plant2 mi:urbanChair_2+mi:urbanSmallTable"); L.rungs(3, f, e); L.yard(8, 36, e, "tesla kennel satellite sfld_market_lamp2"); L.neon(38, 20, 14, 5, "mi:neonSign_4"); L.sells("limbs", "sfld_market_desk"); return L.done(54, f)


def noodles(T, x, y, st, flip):
    """面馆：灶台对着街，烟从中间一只大烟罩走；客人从外面的楼梯上二楼，靠窗一条长桌"""
    L = Shop(T, x, y, 70, st, flip); a, b = 0, 56; f = 14; e = 26; L.wall(a, 0, e); L.wall(b - 2, 0, e); L.floor(a, b, f); L.floor(a, b, e); L.door(a, 0); L.door(b - 2, 0); L.door(b - 2, f)
    L.plain(2, 54, 0, 12); L.poly([(16, 8), (40, 8), (33, 12), (23, 12)], "frame", fg=False); L.bg(25, 12, 6, 28, "rib"); L.bg(26, 12, 1, 28, "edge"); L.fill(2, 54, 0, 12, "sfld_market_shelf sfld_market_seat sflx_market_ramen sfld_market_seat cookingpot mi:urbanStoveCounter_1 lu:storage_2", back=False)
    L.stair(69, 0, f, -1, cut=False); L.deck(56, 57, f); L.back(2, 54, f, 10); L.win(6, f + 4, 16, 4, True); L.win(34, f + 4, 16, 4, True); L.fill(2, 54, f, 10, "sfld_market_seat sfld_market_table sfld_market_seat sfld_market_seat sfld_market_table1 sfld_market_seat lu:storage_6 lu:deco_3", back=False)
    for q in range(-1, 58): L.X(q) >= 0 and L.both(q, e + int(7 * (1 - abs(q - 28) / 30)), 1, 2, "roof"); 0 <= q < 56 and L.bg(q, e, 1, int(7 * (1 - abs(q - 28) / 30)), "skirt")
    L.block(0, e, 57, 11); L.put(58, 69, 0, "") ; L.T.pin("sfld_market_sign2", L.X(12), y + 9, force=True); L.sells("noodle", "sflx_market_ramen"); return L.done(56, e)


def street(T, Y, st):
    D, P, W, S, B_, H = st
    def go(x0, x1, plan):
        w = sum(q[1] for q in plan); g = (x1 - x0 - w) / len(plan); assert g >= 3, (g, w); x = x0 + g / 2
        for f, w, s, fl in plan: f(T, int(x), Y, s, fl); x += w + g
    go(18, 532, [(noodles, 70, W, False), (cinema, 70, P, False), (pawnshop, 56, S, True), (hawker, 72, D, False), (karaoke, 60, P, True), (apothecary, 40, D, False), (dancehall, 60, D, True), (limbs, 54, H, False)])
    go(1040, 1582, [(traindiner, 68, W, False), (bathhouse, 66, B_, True), (carlift, 68, D, False), (pagoda, 62, W, False), (ring, 74, P, False), (tankshop, 60, D, True), (mushroom, 56, W, False), (dyeworks, 64, S, False)])
