"""学院中央的四座楼：通高阅览井、退台疗养楼、阶梯课室、海洋实验室。原来是四个同样的 house(…,"dome")。画法和 dwell.py 一样用 Lot。"""
from dwell import Lot


class Hall(Lot):
    small = """sfld_academy_plant sfld_academy_plant1 sfld_academy_plant2 sfld_academy_seat sfld_academy_crate sfld_academy_crate1 sfld_academy_crate2 sfld_academy_cratel sfld_academy_cratel1 sfld_academy_cab sfld_academy_cab1 sfld_academy_cab2 or:deco_4 or:deco_5 or:deco_13 or:storage_9
 or:storage_12 xs:crate_1 xs:storage_1 xs:chair_1 xs:deco_1 st:deco_2 or:chair_2 apexcoolserver officecabinet paperstack hazardmicroscope""".split()
    walls = """sfld_academy_ledge sfld_academy_ledge1 sfld_academy_ledge2 sfld_academy_pic sfld_academy_pic1 sfld_academy_pic2 sfld_academy_pics sfld_academy_pics1 sfld_academy_pics2 sfld_academy_dial or:poster_1 or:poster_3 or:poster_4 or:walldeco_1 or:walldeco_2 or:walldeco_3 st:painting_1 bunkerpanel1
 officenoticeboard medievalmap""".split()
    lamps = ["sfld_academy_hang", "sfld_academy_hang1", "sfld_academy_hang2", "xs:light_1", "st:light_4"]
    def fill(s, a, b, h, t, floor, wall="", back=True, more=1.8, kind="cool", lamp=True):
        s.spot(a, b, h, "hall"); back and s.back(a, b, h, t); s.put(a + 1, b - 1, h, floor, more=more); t >= 8 and s.pins(a + 1, b - 1, h + (6 if t >= 10 else 5), wall, True)
        n = max(1, round((b - a) / 24)); lamp and [s.lamp(a + int((b - a) * (i + .5) / n), h + t) for i in range(n)]; [s.light(q, h + 5, kind if i % 2 else "warm") for i, q in enumerate(range(a + 7, b, 15))]


def readwell(T, x, y, st):
    """图书馆：正中一口井从地面通到顶，两边的书廊高低错开，三座短桥横过井口；二层的侧门接升降井的天桥，最上面一圈看得见整个方庭"""
    L = Hall(T, x, y, 92, st); e = 118; A = [14 * k for k in range(1, 9)]; R = [21 + 14 * k for k in range(0, 7)]
    L.bg(2, 0, 88, e, "back"); [L.wall(a, 0, e) for a in (0, 90)]; L.door(0, 0); L.door(90, 0); L.door(0, 70); L.door(90, 0)
    for h in range(18, e - 12, 16): L.win(38, h, 16, 12); L.bg(45, h, 2, 12, "frame")                  # 井底朝方庭的高窗
    [L.bg(q, 0, 2, e, "post") for q in (25, 34, 56, 65)]; [L.bg(q, 0, 1, e, "edge") for q in (25, 66)]
    B = ["as:bookcase_1 or:bookcase_1 sfld_academy_shelf1", "sfld_academy_shelf2 sfld_academy_desk", "or:bookcase_3 as:storage_2 or:bookcase_2", "sfld_academy_cabl sfld_academy_shelf1", "as:storage_1 protectoratebooks as:bookcase_1", "or:bookcase_2 xo:storage_10 sfld_academy_seat"]
    for i, h in enumerate(A):
        L.deck(2, 26, h); L.rail(20, 26, h) if h not in (28, 70, 98) else None; L.put(9, 25, h, B[i % 6], more=2); L.spot(10, 20, h, "stack"); L.light(14, h + 6, "warm"); L.rungs(3, h - 14, h); i % 2 and L.pins(9, 25, h + 8, "sfld_academy_pics sfld_academy_ledge")
    for i, h in enumerate(R):
        L.deck(66, 90, h); L.put(67, 83, h, B[(i + 3) % 6], more=2); L.spot(70, 80, h, "stack"); L.light(77, h + 6, "warm"); L.rungs(84, h - (21 if i == 0 else 14), h); i % 2 == 0 and L.pins(67, 83, h + 8, "sfld_academy_ledge1 sfld_academy_pic")
    L.deck(26, 60, 28, True); L.stair(59, 28, 35, 1, cut=False); L.deck(32, 66, 63, True); L.stair(32, 63, 70, -1, cut=False); L.deck(26, 60, 98, True); L.stair(59, 98, 105, 1, cut=False)
    # 底层阅览厅
    L.bg(2, 0, 88, 3, "skirt"); L.bg(2, 3, 88, 1, "edge"); L.put(9, 82, 0, "sfld_academy_shelf1 or:chair_2+as:table_1+or:chair_2 librarybookcaseN2 as:chair_2+as:table_2+as:chair_2 librarybookcaseN2 or:chair_2+or:table_1+or:chair_2 sfld_academy_shelf2", more=3); L.spot(20, 70, 0, "read"); [L.light(q, h) for q in (16, 34, 52, 74) for h in (7,)]
    for h, a, w in ((44, 40, 12), (82, 42, 8)): L.bg(a + w // 2, h + 6, 1, (63 if h < 60 else 98) - h - 7, "trim2"); T.oct(L.X(a), y + h, w, 6, 2, L.k("frame"), fg=False); L.bg(a + 2, h + 2, w - 4, 2, "win"); L.light(a + w // 2, h - 1, "warm")
    # 顶上的观景圈，接最高一层天桥
    L.floor(0, 92, e + 2); L.rungs(3, 112, e + 2); L.deck(26, 28, 112) if 0 else None; f = e + 2
    [L.bg(q, f, 2, 18, "post") for q in (8, 30, 60, 82)]; L.deck(6, 86, 140, True); L.rail(8, 84, f); L.rungs(42, f, 140); L.fill(10, 41, f, 18, "sflx_academy_telescope or:chair_2 sfld_academy_lamp", "", back=False, lamp=False); L.fill(50, 84, f, 18, "or:deco_11 mi:metroBench sfld_academy_plant", "", back=False, lamp=False); L.bg(8, 136, 76, 2, "edge")
    L.put(10, 40, 140, "or:deco_12 mi:metroBench", more=5); L.put(48, 82, 140, "as:telescope_1 sfld_academy_lamp1", more=5); L.spot(20, 30, 140, "crown"); L.light(26, 146, "cool"); L.light(66, 146, "cool")
    return L.done(92, e)


def sanatorium(T, x, y, st):
    """医教楼：朝方庭的一面一层退一层，每层有一片能晒灯的花园；楼梯和器械通道在靠升降井的一侧。屋顶是救护艇的停机坪"""
    L = Hall(T, x, y, 92, st); n = 8; h0 = 14; E = [0, 0, 12, 12, 24, 24, 36, 48]
    U = [("mi:metroBench xm:storage_1 sflx_academy_scanner xm:storage_2 sfld_academy_desk", "sfld_academy_sign2 protectorateposter1"), ("xm:deco_1 xs:table_1 xm:bed_1 sfld_academy_shelf xm:bed_1", "bunkerpanel2 sfld_academy_ledge"), ("sfld_academy_desk1 xm:bed_1 sfld_academy_cabl2 xm:storage_1", "sfld_academy_ledge1"),
         ("electronmicroscope xs:table_1 sfld_academy_cabl1 xs:storage_3", "bunkerpanel1 sfld_academy_pic1"), ("hockeytable shootingtarget mi:metroBench", "or:poster_2 sfld_academy_dial"), ("sfld_academy_shelf industrialcentrifuge xs:storage_1 xs:deco_3", "sfld_academy_ledge2"), ("sfld_academy_cabl2 xm:bed_1 sfld_academy_plant", "sfld_academy_pic2"), ("or:chair_2+or:table_1+or:chair_2 sfld_academy_shelf1", "sfld_academy_pics")]
    for k in range(n):
        h = h0 * k; a = E[k]; nx = E[k + 1] if k + 1 < n else a; L.plain(a + 2, 90, h, 12, low=2 + k % 3); L.wall(a, h, h + 14); L.wall(90, h, h + 14); L.floor(a, 92, h + 14); L.door(a, h); [L.win(q, h + 6, 6, 4) for q in range(a + 8, 66, 22)]
        fl, wl = U[k]; L.fill(a + 3, 73, h, 12, fl, wl, back=False); d = 1 if k % 2 == 0 else -1; k < n - 1 and L.stair(75 if d > 0 else 88, h, h + 14, d)
        if nx > a: L.yard(a, nx, h + 14, ("flowerbed1 sfld_academy_plant", "or:deco_7 or:chair_2 or:deco_8", "or:deco_4 deckchair or:deco_5", "sfld_academy_plant1 mi:urbanChair_2 or:deco_7")[(k // 2) % 4]); L.pergola(a + 1, nx - 1, h + 14, 8, "elysia_tile2")
    L.door(90, 0); L.door(90, 70); t = h0 * n; [L.beam(q, t, r, 138, 2, "post") for q, r in ((60, 44), (82, 86), (70, 66))]; L.rungs(76, t - 14, t); L.rungs(76, t, 140)
    L.yard(48, 74, t, "sfld_academy_plant sfld_academy_lamp deckchair flowerbed2 deckchair"); L.deck(36, 92, 140, True); L.bg(36, 137, 56, 1, "edge"); T.put("mi:flyingVan_2", L.X(46), y + 141, force=True); L.block(45, 140, 14, 8); L.put(60, 75, 140, "xm:storage_1 sfld_academy_lamp2"); L.spot(62, 72, 140, "pad"); L.light(52, 148, "cool"); L.light(68, 146, "cool")
    L.block(0, t, 48, 6); return L.done(92, t)


def lecture(T, x, y, st):
    """阶梯课室：从后门的高处进来，一排排往下走到讲台；讲台一侧另有平地的门，座席底下是教具库"""
    L = Hall(T, x, y, 54, st); e = 27; L.wall(0, 0, 14); L.wall(52, 0, e - 6); L.door(0, 0); L.door(52, 0); L.wall(0, 14, e + 4); L.door(0, 15); L.plain(2, 52, 0, e, low=2)
    for i in range(5): a = 2 + 6 * i; h = 15 - 3 * i; L.fg(a, h - 1, 6 if i else 8, 1, "plat"); L.bg(a, h - 2, 6, 2, "slab"); L.bg(a, 0, 6, h - 2, "skirt"); L.put(a + 1, a + 6, h, "or:chair_1+or:table_4" if i % 2 else "xs:chair_1"); L.light(a + 3, h + 6)
    T.pin("sflx_academy_board", L.X(42), y + 7, force=True); L.put(33, 51, 0, "or:console_1 sfld_academy_cabl"); L.put(3, 22, 0, "sfld_academy_crate1 sfld_academy_crate2 or:model_1"); L.spot(36, 48, 0, "desk"); L.spot(3, 7, 15, "back"); L.light(42, 17, "cool")
    for q in range(-1, 55): t = e + 5 - int(q * 10 / 54); 0 <= q < 54 and L.both(q, t, 1, 2, "roof"); 0 <= q < 54 and L.bg(q, e - 8, 1, max(0, t - e + 8), "back")
    L.stair(-14 + 0, 0, 15, 1, cut=False) if 0 else None
    for i in range(15): c = -15 + i; L.fg(c, i, 1, 1, "plat"); i and L.bg(c, i - 1, 1, 1, "edge"); L.block(c, i, 1, 5)
    [L.lamp(q, e - 1) for q in ()]; L.block(0, e - 5, 54, 14); return L.done(54, 22)


def sealab(T, x, y, st):
    """海洋实验室：一只圆水柱从地面通到顶，绕着它两圈检修廊；门在半空，从外面的坡梯上来，底下是湿坞"""
    L = Hall(T, x, y, 54, st); e = 40; L.wall(0, 0, e); L.wall(52, 0, e); L.floor(0, 54, e + 2); L.plain(2, 52, 0, e, low=3); L.door(0, 0); L.door(52, 0); L.door(52, 13)
    L.bg(17, 0, 20, e, "frame"); L.bg(18, 2, 18, e - 4, "bleuark_tile12"); [L.bg(18 + int(L.r.integers(0, 18)), int(L.r.integers(3, e - 4)), 1, 1, "orion_tile2") for _ in range(34)]; [L.bg(q, 2, 1, int(L.r.integers(3, 15)), "polar_tile4") for q in range(19, 35, 2)]; [L.bg(16, h, 22, 1, "edge") for h in (2, 14, 27, e - 3)]; [L.light(27, h, "cool") for h in (6, 18, 31)]
    for h, i in ((13, 0), (26, 1)): L.deck(2, 52, h, True); L.put(9, 46, h, ("sfld_academy_desk1 sfld_academy_seat or:console_2 xs:table_1", "sfld_academy_shelf2 seaweedpot sfld_academy_cabl1 apexaquarium1")[i], more=4); L.spot(12, 40, h, "ring"); L.light(8, h + 6); L.light(46, h + 6)
    L.rungs(3, 0, 13); L.rungs(46, 13, 26); L.rungs(3, 26, e + 2); L.put(8, 46, 0, "anchor sfld_academy_cratel2 barrel or:deco_18x xs:crate_2 seachair", more=4); L.spot(12, 40, 0, "dock"); L.light(8, 6); L.light(45, 6)
    L.yard(10, 54, e + 2, "outpostradardish or:deco_5 mi:metroBench or:storage_9 sfld_academy_lamp1")
    for i in range(13): c = 66 - i; L.fg(c, i, 1, 1, "plat"); i and L.bg(c, i - 1, 1, 1, "edge"); L.block(c, i, 1, 5)
    return L.done(54, e)
