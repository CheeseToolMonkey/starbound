"""街面、外翼和上层的空处：一段一段有承重、有用途的小构筑物。平视镜头里原来只有一排小箱子和一大片空墙的地方，用它们分出前后层次。
十四种形状，每个城区只用自己的五六种，配自己的用料和成套的东西；同一种形状、同一套东西在附近不出现第二次。
每条主路另放一件 Codex 画的街面大件（sflstreet01 到 12），旁边配一组相关的小物。都在后墙一侧，人从前面走过；半层的廊子有梯子能上去。"""
import numpy as np
from dwell import Lot, known
from town import dims, full


class Bay(Lot):
    key = None
    def things(s, k): return s.sets[k]
    def low(s, a, b, h, n=1.8): s.put(a, b, h, s.g, more=n)
    def high(s, a, b, h, n=2.4): s.put(a, b, h, s.u, more=n)
    def wal(s, a, b, h): s.pins(a, b, h, s.p, False)
    def glow(s, *q): [s.light(a, h, s.k0) for a, h in q]
    def up(s, a, h, h0=0): s.rungs(a, h0, h)


def arcade(L, w):
    """拱廊，拱里一明一暗，顶上一条窄廊"""
    n = max(2, round(w / 13)); p = w / n; L.bg(0, 0, w, 13, "back"); L.bg(0, 0, w, 3, "skirt"); L.bg(0, 3, w, 1, "edge")
    for i in range(n):
        a = int(i * p); b = int((i + 1) * p); [L.bg(q, 0, 2, 13, "post") for q in (a, b - 2)]; [L.bg(a + 2 + j, 12 - (3 - j), 1, 4 - j, "post") or L.bg(b - 3 - j, 12 - (3 - j), 1, 4 - j, "post") for j in range(3)]; i % 2 == L.v % 2 and (L.bg(a + 4, 5, b - a - 8, 5, "win"), L.bg((a + b) // 2, 5, 1, 5, "frame"))
    L.low(6, w - 1, 0); L.deck(0, w, 14, True); L.up(1, 14); L.high(7, w - 1, 14); L.glow(*[(int((i + .5) * p), 7) for i in range(n)]); L.light(w // 2, 18); return 20


def leanto(L, w):
    """靠墙的斜棚：两根柱子撑着，棚下干活，棚顶晾东西"""
    L.bg(1, 0, w - 2, 9, "back"); L.bg(1, 0, w - 2, 3, "skirt"); [L.bg(q, 0, 2, 10, "post") for q in (1, w - 3)]; [L.beam(q, 7, q + 4 * d, 10, 1, "frame") for q, d in ((3, 1), (w - 4, -1))]
    for q in range(w): t = 10 + int(6 * (1 - q / w)); L.bg(q, t, 1, 2, ("roof", "slab")[(q // 3) % 2]); L.bg(q, 9, 1, t - 9, "trim2")
    L.low(3, w - 3, 0); L.wal(4, w - 4, 5); L.glow((w // 4, 7), (3 * w // 4, 7)); return 18


def mezz(L, w):
    """半层台：宽台阶上去，台上有顶，台下是铺面"""
    b = w - 13; L.bg(0, 0, b, 8, "back"); L.bg(0, 0, b, 2, "skirt"); L.deck(0, b, 10, True); L.stair(w - 2, 0, 10, -1, cut=False); L.deck(b, w - 12, 10)
    [L.bg(q, 0, 2, 8, "post") for q in range(0, b, max(8, (b - 2) // 3))]; [L.beam(q + 1, 4, q + 5, 8, 1, "frame") for q in range(0, b - 6, max(8, (b - 2) // 3))]; c = b * 2 // 3; L.bg(1, 10, c, 9, "back"); L.win(4, 14, max(5, c - 8), 4); L.bg(1, 10, 1, 10, "post"); L.bg(c, 10, 1, 10, "post")
    for q in range(-1, c + 3): 0 <= q and L.bg(q, 20 + (1 if abs(q - c // 2) < c // 4 else 0), 1, 2, "roof")
    L.low(2, b - 1, 0); L.high(2, b - 1, 10); L.glow((b // 3, 6), (b // 3, 13), (b - 3, 6)); return 23


def twin(L, w):
    """一高一矮两间小屋，中间一条过廊"""
    a = int(w * .36); b = int(w * .64); L.bg(0, 0, a, 11, "back"); L.bg(0, 0, a, 3, "skirt"); L.bg(b, 0, w - b, 17, "inset"); L.bg(b, 0, w - b, 3, "skirt"); [L.bg(q, 0, 1, t, "post") for q, t in ((0, 12), (a - 1, 12), (b, 18), (w - 1, 18))]
    for q in range(-1, a + 1): 0 <= q and L.bg(q, 11 + min(q + 1, a - q) // 3, 1, 2, "roof")
    L.bg(b - 1, 17, w - b + 1, 2, "roof"); L.win(3, 5, max(4, a - 7), 4); L.win(b + 3, 11, max(4, w - b - 7), 4); L.deck(a - 1, w, 10, True); L.up(a + 1, 10); L.low(1, a - 1, 0); L.put(b + 1, w - 1, 0, L.u, more=2); L.high(b + 1, w - 1, 10); L.glow((a // 2, 7), ((b + w) // 2, 6), ((b + w) // 2, 13)); return 20


def window(L, w):
    """大橱窗：窗里还有一层，能看见里面的架子和灯"""
    L.bg(0, 0, w, 18, "frame"); L.bg(0, 0, w, 3, "skirt"); L.bg(1, 3, w - 2, 1, "edge"); L.bg(2, 4, w - 4, 12, "inset"); r = L.r
    for h in (7, 11):
        q = 3
        while q < w - 6: n = int(r.integers(2, 6)); t = int(r.integers(1, 4)); L.bg(q, h, n, t, ("win", "slab", "trim2")[int(r.integers(3))]); q += n + int(r.integers(1, 4))
        L.bg(3, h - 1, w - 6, 1, "trim2")
    [L.bg(q, 4, 1, 12, "frame") for q in range(2 + (w - 4) // 3, w - 4, (w - 4) // 3)]; L.bg(0, 18, w, 2, "roof"); L.bg(1, 16, w - 2, 1, "edge"); L.low(1, w - 1, 0, 2.6); L.glow((w // 4, 9), (3 * w // 4, 9)); return 20


def tent(L, w):
    """两根杆子撑一张布，布底下一圈座位"""
    c = w / 2; [L.bg(q, 0, 1, 18, "frame") for q in (3, w - 4)]; 
    for q in range(w): u = abs(q + .5 - c) / c; t = int(11 + 4 * (1 - abs(u - .55) / .6) if u < .9 else 9); L.bg(q, t, 1, 3, ("roof", "win")[(q // 4) % 2]); q % 4 == 0 and L.bg(q, t - 1, 1, 1, "edge")
    L.bg(2, 0, w - 4, 1, "slab"); L.low(4, w - 4, 0); L.glow((w // 3, 8), (2 * w // 3, 8)); return 19


def steps(L, w):
    """三级台：一级比一级高，最上面靠着一堵矮墙"""
    n = w // 3
    for i in range(3): h = 4 * i; a = i * n; b = (i + 1) * n if i < 2 else w; L.bg(a, 0, b - a, h + 7 + 2 * i, "back"); h and L.bg(a, 0, b - a, h - 1, "skirt"); h and L.deck(a, b, h); L.bg(a, h + 7 + 2 * i, b - a, 1, "trim2"); L.put(a + 1, b - 1, h, (L.g, L.u, L.g2)[i], more=2); L.light((a + b) // 2, h + 5, L.k0); L.bg(b - 1, 0, 1, h + 8, "post")
    L.wal(2 * n, w - 1, 13); return 21


def gantry(L, w):
    """龙门架：横梁上走一只吊钩，一侧腿上挂着操作台"""
    [L.bg(q, 0, 3, 20, "post") for q in (0, w - 3)]; [L.bg(q + 1, 1, 1, 18, "edge") for q in (0, w - 3)]; L.bg(0, 20, w, 4, "frame"); L.bg(0, 21, w, 1, "edge"); [L.bg(q, 22, 2, 1, "trim2") for q in range(3, w - 3, 5)]; [L.beam(q, 14, q + 6 * d, 20, 1, "frame") for q, d in ((3, 1), (w - 4, -1))]
    c = int(w * .62); L.bg(c, 11, 1, 9, "trim2"); L.bg(c - 3, 9, 7, 2, "frame"); L.bg(c - 5, 5, 11, 4, "slab"); L.bg(c - 5, 7, 11, 1, "edge"); e = max(14, w // 3); L.deck(0, e, 9, True); L.bg(3, 9, e - 5, 7, "back"); L.win(5, 12, max(4, e - 9), 3); L.up(1, 9); L.high(6, e, 9); L.low(8, w - 4, 0, 2.6); L.glow((e // 2, 13), (c, 4), (e + 2, 7)); return 24


def trellis(L, w):
    """爬藤架：格栅从地面长到顶，藤有疏有密"""
    L.bg(0, 0, w, 2, "skirt"); [L.bg(q, 0, 1, 17, "frame") for q in range(0, w, 5)]; L.bg(w - 1, 0, 1, 17, "frame"); [L.bg(0, h, w, 1, "frame") for h in (6, 11, 16)]
    for q in range(w): n = int(5 + 5 * np.sin(q / 4.3 + L.v) + L.r.integers(0, 4)); n > 0 and L.bg(q, 17 - n, 1, n, ("polar_tile4", "gaea_tile2")[int(L.r.random() < .25)]); L.r.random() < .3 and L.bg(q, 2, 1, int(L.r.integers(1, 5)), "polar_tile4")
    L.low(1, w - 1, 0); L.glow((w // 3, 8), (2 * w // 3, 12)); return 18


def niches(L, w):
    """壁龛墙：大小不一的格子，有的亮着"""
    L.bg(0, 0, w, 19, "back"); L.bg(0, 0, w, 3, "skirt"); [L.bg(q, 0, 1, 20, "post") for q in (0, w - 1)]; L.bg(0, 19, w, 2, "trim2"); h = 5
    for t in (3, 5, 3):
        q = 2 + int(L.r.integers(0, 3))
        while q < w - 5: n = int(L.r.integers(3, 6)); v = L.r.random(); L.bg(q, h, min(n, w - 2 - q), t, "win" if v < .3 else "dark"); v < .3 and L.light(q + 1, h + 1, L.k0); L.bg(q, h - 1, min(n, w - 2 - q), 1, "edge"); q += n + 2
        h += t + 2
    L.low(1, w - 1, 0, 2.6); return 21


def stack(L, w):
    """集装箱：错着码两层，上面一只开着门，里面住着东西"""
    n = w // 2
    for a, h, t, k in ((0, 0, 8, "frame"), (n + 1, 0, 8, "inset"), (n // 2, 8, 8, "roof")):
        L.bg(a, h, n - 1, t, k); L.bg(a, h, n - 1, 1, "trim2"); L.bg(a, h + t - 1, n - 1, 1, "trim2"); [L.bg(q, h + 1, 1, t - 2, "trim2") for q in range(a + 2, a + n - 2, 3)]
    a = n // 2; L.bg(a + 2, 9, n - 6, 6, "back"); L.deck(a - 1, a + n, 9); L.up(a + n - 5, 9); L.high(a + 1, a + n - 5, 9); L.low(1, w - 1, 0, 2.6); L.glow((a + 3, 13), (3, 6), (w - 5, 6)); return 18


def kiosk(L, w):
    """八角小亭，尖顶，两边长凳"""
    c = w // 2; T = L.T; T.oct(L.X(c - 7, 14), L.y, 14, 12, 3, L.k("back"), fg=False); L.bg(c - 7, 0, 14, 4, "skirt"); L.bg(c - 7, 4, 14, 1, "edge"); L.win(c - 5, 6, 10, 4, True)
    for q in range(c - 9, c + 9): u = 1 - abs(q + .5 - c) / 9; L.bg(q, 12 + int(6 * u * u), 1, 2, "roof")
    L.bg(c, 19, 1, 5, "frame"); L.bg(c - 1, 22, 3, 1, "edge"); [L.bg(q, 0, 1, 9, "frame") or L.bg(q - 1, 9, 3, 1, "edge") or L.light(q, 8, L.k0) for q in (2, w - 3)]; L.put(c - 6, c + 6, 0, L.g.split()[0], more=2); L.put(4, c - 7, 0, L.u, more=2.4); L.put(c + 7, w - 4, 0, L.g2, more=2.4); L.light(c, 8); return 22


def board(L, w):
    """图板：立在两条腿上的一整面图，线和点都是画上去的"""
    [L.bg(q, 0, 2, 6, "post") for q in (4, w - 6)]; L.bg(1, 5, w - 2, 14, "frame"); L.bg(2, 6, w - 4, 12, "dark"); r = L.r; P = sorted({int(r.integers(4, w - 5)): int(r.integers(8, 16)) for _ in range(max(4, w // 6))}.items())
    for (a, h), (b, g) in zip(P, P[1:]): L.beam(a, h, b, g, 1, "edge")
    [L.bg(a - 1, h, 3, 1, "win") or L.bg(a, h - 1, 1, 3, "win") for a, h in P]; L.bg(0, 19, w, 1, "trim2"); L.low(1, w - 1, 0, 2.6); L.glow((w // 4, 12), (3 * w // 4, 12)); return 20


def tanks(L, w):
    """立罐：高低三只，管子串着，腰上一圈检修走道"""
    n = max(2, w // 13); p = w / n; H = [17, 13, 20, 15]
    for i in range(n):
        a = int(i * p) + 1; b = int((i + 1) * p) - 2; h = H[(i + L.v) % 4]; L.bg(a, 2, b - a, h - 2, "frame"); L.bg(a + 1, h, b - a - 2, 1, "frame"); L.bg(a + 1, 2, 1, h - 2, "trim2"); [L.bg(q, 0, 1, 2, "post") for q in (a + 1, b - 2)]; L.bg((a + b) // 2 - 1, 5, 2, h - 8, "win" if i % 2 == 0 else "line"); L.bg(a, h // 2, b - a, 1, "edge"); i and L.bg(a - 4, 11, 5, 2, "rib"); L.light((a + b) // 2, h - 4, L.k0)
    L.deck(0, w, 9, True); L.up(w - 6, 9); L.high(1, w - 7, 9); L.low(1, w - 7, 0, 2.6); return 21


WIDE = dict(arcade=(26, 44), leanto=(20, 34), mezz=(34, 46), twin=(34, 46), window=(22, 36), tent=(22, 32), steps=(27, 39), gantry=(34, 48), trellis=(18, 34), niches=(20, 38), stack=(28, 36), kiosk=(28, 36), board=(24, 38), tanks=(26, 42)); HIGH = dict(arcade=20, leanto=18, mezz=23, twin=20, window=20, tent=19, steps=21, gantry=24, trellis=18, niches=21, stack=18, kiosk=24, board=20, tanks=21)
# 城区: 形状 | 灯 | 成套的东西（地上 ; 墙上 ; 半层上）
P = dict(
engine=("tanks gantry mezz window arcade twin", "fire", """sfld_engine_desk sfld_engine_seat sfld_engine_cab;sfld_engine_dial sfld_engine_pic;officecomputer sfld_engine_plant
steamboiler1 sfld_engine_cratel barrel;boilervalve sfld_engine_pics;sfld_engine_shelf stepladder
wo:container_7 sfld_engine_cabl craftinganvil;garagetools dangersignh;protectoratetoolbox sfld_engine_crate
sfld_engine_table1 sfld_engine_seat watercooler;sfld_engine_flag sfld_engine_ledge;sfld_engine_plant1 mi:metroBench
xt:console_1 wo:console_1 sfld_engine_cab1;sfld_engine_sign sfld_engine_dial;sfld_engine_seat wo:console_2
sb:deco_5 refinery sfld_engine_crate2;bunkerpanel1 sfld_engine_pic1;outpostgenerator"""),
dock=("gantry stack leanto mezz window tent", "cool", """sfld_dock_desk sfld_dock_seat sfld_dock_cab;sfld_dock_pic sfld_dock_dial;officecomputer sfld_dock_plant
wo:deco_13 protectoratetoolbox sfld_dock_cratel;garagetools sfld_dock_sign;stepladder sfld_dock_crate
propeller sfld_dock_cabl anchor;sfld_dock_flag sfld_dock_pics;sfld_dock_shelf wo:container_4
sfld_dock_table1 sfld_dock_seat watercooler;sfld_dock_ledge hylotlcityposter;mi:metroBench sfld_dock_plant1
xt:console_1 outpostradardish sfld_dock_cab1;bunkerpanel1 sfld_dock_ledge1;satellite
solarpanel sfld_dock_shelf1 wo:deco_16;sfld_dock_pic1 dangersignh;sfld_dock_seat craftinganvil"""),
forge=("leanto gantry stack tanks steps arcade", "fire", """anvil sfld_forge_cratel craftinganvil;garagetools sfld_forge_ledge;stepladder sfld_forge_crate
sfld_forge_desk sfld_forge_seat sfld_forge_cab;sfld_forge_dial sfld_forge_pic;officecomputer sfld_forge_plant
he:deco_1 craftingfurnace sfld_forge_shelf;sfld_forge_pics dangersignh;sfld_forge_cabl
sfld_forge_table1 sfld_forge_seat watercooler;sfld_forge_flag sfld_forge_ledge1;sfld_forge_plant1 medievalbucket
sb:deco_5 wo:container_7 sfld_forge_crate1;bunkerpanel1 sfld_forge_pic1;protectoratetoolbox sfld_forge_seat
wo:deco_13 sfld_forge_cabl1 barrel;sfld_forge_sign sfld_forge_ledge2;sfld_forge_shelf1"""),
homes=("trellis leanto twin kiosk window steps", "warm", """mi:metroBench hylotlmailbox sfld_homes_plant;sfld_homes_ledge mi:notice_1;sfld_homes_plant1 deckchair
medievalbucket clothingrack sfltea_jar;sfltea_hooks sfld_homes_pics;sfld_homes_seat sfld_homes_plant2
glitchchess woodstool sfld_homes_lamp1;sfld_homes_dial mi:calendar_1;woodstool sfld_homes_plant
gardeningtools weatheredplanter lavenderflowerpot;plantrack sfld_homes_ledge1;tulipflowerpot flowerbed1
hockeytable sfld_homes_seat;sfld_homes_pic1 sfld_homes_flag;toycar sfld_homes_crate
sfld_homes_shelf2 studylamp sfld_homes_seat;corkboard sfld_homes_pics1;protectoratebooks sfld_homes_plant1"""),
market=("tent kiosk twin stack leanto window", "cool", """sfld_market_table sfld_market_seat sfld_market_lamp;sfld_market_pics lu:walldeco_1;sfld_market_plant sfld_market_seat
sfld_market_shelf sfld_market_crate burlapsack;mi:poster_3 sfld_market_ledge;floursack sfld_market_crate1
barrellarge sfld_market_cratel ricebasket;lu:walldeco_4 mi:poster_4;sfld_market_cab
mi:orangeBench sfld_market_plant1 neonhologram;sc:poster_1 sfld_market_pic1;sfld_market_lamp1 sfld_market_seat
glitchchess outpostbarstool sfld_market_plant2;hylotlmovieposter1 sfld_market_dial;outpostbarstool sfld_market_table1"""),
races=("tent arcade steps twin trellis kiosk", "warm", """medievalarmorarmed sfld_races_desk medievalweaponrack;sfld_races_flag medievalclock;sfld_races_seat medievalglobe
lu:chair_1 lu:table_1 lu:chair_1;lu:walldeco_4 sfld_races_pics;hylotlfloorornament sfld_races_plant
so:pot_1 so:pot_2 kluexstatue2;kluexmap1 sfld_races_pic;so:deco_4 sfld_races_crate
floranshelf crystalloom ga:deco_4;sfld_races_ledge mask1;ga:deco_2 sfld_races_plant1
fuwoodbarrels woodstool sp:storage_1;frontierpainting1 frontierhatrack;frontierchair sfld_races_lamp
xp:deco_8 xs:table_1 sfld_races_cab;apexpainting1 sfld_races_dial;apexwoodenchair sfld_races_plant2
sfld_races_table1 sfld_races_seat sfld_races_shelf;mask3 sfld_races_pics1;hylotldrinks"""),
garden=("trellis kiosk steps leanto", "leaf", """gardeningtools weatheredplanter wheelbarrow;plantrack sfld_garden_ledge;tulipflowerpot sfld_garden_plant
sfld_garden_seat sfld_garden_table sfld_garden_seat;sfld_garden_pics sfld_garden_flag;sfld_garden_plant1 lavenderflowerpot
flowerbed1 xp:deco_29 flowerbed2;sfld_garden_ledge1 kluexmap1;xp:deco_25 sfld_garden_crate
as:telescope_1 mi:metroBench sfld_garden_lamp;sfld_garden_dial sfld_garden_pic;sfld_garden_seat giantflowerlamp
ae:deco_2 sfld_garden_cab medievalbucket;sfld_garden_pic1 plantshelf;sfld_garden_plant2"""),
cathedral=("arcade niches steps window", "warm", """ha:chair_3 sfld_cathedral_lamp ha:chair_3;sfld_cathedral_flag sfld_cathedral_pics;sfld_cathedral_plant ha:chair_2
sfld_cathedral_desk ha:bookcase_1 sfld_cathedral_seat;sfld_cathedral_ledge medievalclock;protectoratebooks sfld_cathedral_seat
ar:storage_2 ha:deco_3 sfld_cathedral_cab;sfld_cathedral_pic sfld_cathedral_dial;vaseclassiclarge1 ha:deco_7
tombstatueavian sfld_cathedral_plant1 ha:deco_3;sfld_cathedral_pic1 sfld_cathedral_ledge1;goldenurn sfld_cathedral_crate"""),
farm=("trellis tanks leanto stack kiosk twin", "day", """wheelbarrow floursack gardeningtools;plantrack sfld_farm_ledge;weatheredplanter sfld_farm_crate
liquidpumpwell sfld_farm_cratel barrel;boilervalve sfld_farm_dial;medievalbucket sfld_farm_plant
sfld_farm_desk sfld_farm_seat sfld_farm_shelf;sfld_farm_pic corkboard;officecomputer sfld_farm_plant1
haypile sfld_farm_crate1 kennel;sfld_farm_pics garagetools;haystack sfld_farm_seat
refinery ly:storage_2 sfld_farm_cab;kitchenshelf sfld_farm_ledge1;ly:deco_3 burlapsack
sfld_farm_table1 sfld_farm_seat applebasket;sfld_farm_flag mi:calendar_1;orangebasket sfld_farm_plant2"""),
academy=("window board kiosk mezz steps trellis", "cool", """sfld_academy_desk sfld_academy_seat sfld_academy_shelf;sfld_academy_pics or:poster_4;or:chair_2 sfld_academy_plant
or:table_1 or:chair_2 or:model_1;sfld_academy_ledge or:poster_1;sfld_academy_seat protectoratebooks
electronmicroscope sfld_academy_cabl xs:chair_1;sfld_academy_dial bunkerpanel1;industrialcentrifuge
or:deco_7 mi:metroBench or:deco_8;sfld_academy_flag sfld_academy_pic;or:deco_4 sfld_academy_plant1
or:console_1 or:server_2 sfld_academy_crate;sfld_academy_ledge1 or:poster_3;or:console_4
giantglobe sfld_academy_shelf1 sfld_academy_seat;medievalmap sfld_academy_pic1;telescope sfld_academy_plant2"""),
archive=("niches board arcade mezz steps", "leaf", """sfld_archive_desk sfld_archive_seat sfld_archive_shelf;sfld_archive_pics sfld_archive_dial;protectoratebooks sfld_archive_seat
precursorcrate precursorcrystal2 precursorcomputer;sfld_archive_ledge sfld_archive_pic;precursorcrystal3 sfld_archive_crate
fossildisplay1 sfld_archive_cab bl:deco_8;kluexmap1 sfld_archive_flag;bl:deco_9 sfld_archive_plant
ho:storage_8 ho:canister_2 sfld_archive_cabl;sfld_archive_ledge1 sfld_archive_pic1;ho:deco_4 sfld_archive_cratel
electronmicroscope sfld_archive_table1 sfld_archive_seat;medievalmap sfld_archive_pics1;medievalglobe sfld_archive_plant1"""),
bridge=("board window arcade mezz gantry", "warm", """sfld_bridge_desk sfld_bridge_seat sfld_bridge_cab;sfld_bridge_dial sfld_bridge_pic;officecomputer sfld_bridge_plant
or:console_1 or:server_2 xt:console_1;bunkerpanel1 sfld_bridge_ledge;or:console_4
au:chair_1 sfld_bridge_table1 au:chair_1;sfld_bridge_flag sfld_bridge_pics;au:deco_5 sfld_bridge_plant1
au:storage_9 sfld_bridge_shelf au:deco_8;medievalmap sfld_bridge_sign;protectoratebooks sfld_bridge_seat
or:model_1 mi:metroBench sfld_bridge_plant2;sfld_bridge_pic1 or:poster_4;as:telescope_1
capturestation sfld_bridge_cabl outpostradardish;sfld_bridge_ledge1 mi:wallMonitor;gi:deco_2 sfld_bridge_crate"""))
# 街面大件: 想放的位置；左右两边配的小物
STREET = dict(engine=("sflstreet01", 868, "sfld_engine_seat watercooler", "sfld_engine_cabl protectoratetoolbox"), dock=("sflstreet02", 1163, "sfld_dock_crate sfld_dock_cab", "sfld_dock_seat sfld_dock_lamp"), forge=("sflstreet03", 648, "mannequin sfld_forge_seat", "sfld_forge_cab sfld_forge_lamp"),
 market=("sflstreet05", 632, "sfld_market_seat sfld_market_table sfld_market_seat", "sfld_market_seat+sfld_market_table1 sfld_market_lamp1"), races=("sflstreet06", 1180, "woodstool lu:chair_1", "frontierchair ga:deco_4 medievalchair"), garden=("sflstreet07", 1070, "sfld_garden_seat flowerbed1", "xp:deco_25 mi:metroBench"), cathedral=("sflstreet08", 690, "ha:chair_3 vaseclassiclarge1", "ha:chair_3"),
 farm=("sflstreet09", 655, "sfld_farm_crate flowerbed1", "sfld_farm_seat+sfld_farm_table1"), academy=("sflstreet10", 905, "xs:table_1 xs:chair_1", "or:chair_2 or:deco_7"), archive=("sflstreet11", 885, "sfld_archive_shelf sfld_archive_seat", "protectoratebooks sfld_archive_lamp"), bridge=("sflstreet12", 880, "sfld_bridge_seat sfld_bridge_cab", "sfld_bridge_plant mi:metroBench"))


class View:
    """哪里是空的：没有前景方块、后墙一片同色、上方没有东西"""
    def __init__(v, s, key=None):
        from vignette import grids
        m = s.m; v.s = s; H, W = m.fg.shape; v.solid, v.plat = grids(m); back = m.bg.astype(int).copy()
        for a, b, free, c, _ in m.far: q = back[a:a + free.shape[0], b:b + free.shape[1]]; q[free & (q == c)] = 0      # 远处的假楼存盘前会拆掉，算空
        x = np.where(m.fg > 0, m.fg.astype(int) + 100000, back); same = np.ones((H, W), bool)
        for ax in (0, 1):
            for d in (-1, 1): same &= np.roll(x, d, ax) == x
        v.same = same; v.tall = np.zeros((H, W), bool); v.hold = np.zeros((H, W), bool)
        for (a, b), l in m.ents.items():
            for e in l:
                if e[0] == "object" and not e[1].startswith("sfllight"):
                    q = dims(e[1]); y0, y1 = max(0, b + q[1]), b + q[3]; v.tall[y0:y1, max(0, a + q[0]):a + q[2]] = True
                    if "uniqueId" in e[2].get("parameters", {}) or e[1].startswith("sflx") or q[3] - q[1] > 7: v.hold[y0:y1, max(0, a + q[0] - 1):a + q[2] + 1] = True
                elif e[0] in ("npc", "stagehand", "playerstart"): v.hold[max(0, b - 5):b + 4, max(0, a - 4):a + 5] = True
        for a, b, c, d in getattr(m, "keepout", ()): v.hold[int(b):int(d), max(0, int(a)):int(c)] = True
        for a, b, c, d in s.houses: v.hold[int(b):int(b + d), max(0, int(a)):int(a + c)] = True
        if key in ("dock", "market"):
            import kit
            for r in kit.table() + kit.LATER:
                if r["world"] == ("sflmorningstar" if key == "dock" else "sflms" + key) and r["variant"] != "repair" and int(r["height"]) > 2: v.hold[int(r["bottom"]):int(r["bottom"]) + int(r["height"]), int(r["left"]) - 1:int(r["left"]) + int(r["width"]) + 1] = True
        for l in s.lifts: v.hold[l[2]:l[3] + 4, max(0, l[0] - 8):l[0] + 16] = True
        for a, b in m.places.values(): v.hold[max(0, int(b) - 3):int(b) + 14, max(0, int(a) - 6):int(a) + 7] = True
    def ok(v, x, y, w, h, clean=.93):
        q = slice(y, y + h), slice(x, x + w)
        return x > 16 and x + w < v.s.W - 16 and y + h < v.s.H - 8 and (v.solid[y - 1, x:x + w] | v.plat[y - 1, x:x + w]).all() and not v.s.m.fg[q].any() and not v.hold[q].any() and not v.tall[y + 7:y + h, x:x + w].any() and not v.s.occ[y + 7:y + h, x:x + w].any() and v.same[q][3:].mean() > clean
    def took(v, x, y, w, h): v.hold[y:y + h, x:x + w] = True


def behind(L, key, a):
    """街面大件身后的一点背景，每区一种轮廓，只画后墙，不出大件左右各两格；居住区和七族街的大件自己有檐和串旗，不加"""
    R = lambda q, h, w, t, k: L.bg(a + q, h, w, t, k)
    if key == "engine":      # 冷却管从右侧上去，拐向罐顶
        R(25, 0, 2, 19, "steelblades_tile6"); R(17, 17, 9, 2, "steelblades_tile6"); [R(24, h, 4, 1, k) for h, k in ((0, "frame"), (5, "edge"), (11, "edge"))]; [R(q, 16, 1, 4, "edge") for q in (17, 22)]
    elif key == "forge":      # 右侧一垛隔热砖，外沿一级级矮下去
        for q, t in ((23, 14), (24, 14), (25, 11), (26, 11), (27, 6)): R(q, 0, 1, t, "roof"); [R(q, h, 1, 1, "slab") for h in range(2 + (q // 2) % 2, t, 4)]; R(q, t, 1, 1, "post")
    elif key == "garden":      # 两侧矮花台
        for q, l in ((-2, (1, 2, 2, 1, 1)), (23, (1, 1, 2, 3, 1))): R(q, 0, 5, 2, "post"); R(q, 1, 5, 1, "slab"); [R(q + i, 2, 1, n, "jadeMorass_tile2") for i, n in enumerate(l)]
    elif key == "cathedral":      # 三级矮阶座
        [R(-2 + i, i, 30 - 2 * i, 1, k) for i, k in enumerate(("post", "slab", "post"))]
    elif key == "farm":      # 右侧一片葡萄架
        [R(q, 0, 1, 14, "frame") for q in (23, 27)]; [R(23, h, 5, 1, "frame") for h in (5, 9, 13)]
        for q, h, t in ((23, 11, 4), (24, 12, 3), (25, 10, 5), (26, 12, 3), (27, 9, 6), (24, 8, 2), (26, 7, 3), (27, 4, 2)): R(q, h, 1, t, "jadeMorass_tile2")
    elif key == "academy":      # 左侧一根仪器柱
        R(-2, 0, 4, 1, "frame"); R(-1, 1, 2, 15, "post"); R(-2, 16, 4, 1, "frame"); R(-1, 17, 2, 1, "edge"); [R(-1, h, 2, 2, "edge") for h in (4, 8, 12)]
    elif key == "archive":      # 半高墙裙
        R(-2, 0, 30, 8, "back"); R(-2, 0, 30, 1, "skirt"); [R(q, 1, 1, 7, "post") for q in range(-2, 28, 5)]; R(27, 1, 1, 7, "post"); R(-2, 8, 30, 1, "trim2")
    elif key == "bridge":      # 右侧接出两根信号线，进墙边的线盒
        [R(21, h, 4, 1, "orion_tile13") for h in (6, 9)]; R(24, 4, 3, 8, "frame"); R(25, 5, 1, 6, "win")


def rack(L, a):
    """吊架：两根柱子一根横梁"""
    [L.bg(q, 0, 1, 21, "post") for q in (a - 1, a + 26)]; L.bg(a - 2, 21, 30, 1, "trim2"); L.bg(a - 1, 20, 28, 1, "edge"); [L.beam(q, 17, q + 3 * d, 20, 1, "frame") for q, d in ((a, 1), (a + 25, -1))]


def swap(m, L, key, a, box, old, drawn):
    """吊架只留在船坞；别处先让它占着格子，后面挂画的随机顺序才不会变，存盘前拆掉，换成这个区自己的背景"""
    q = m.bg[box]; mine = (q == drawn) & (drawn != old); q[mine] = old[mine]; behind(L, key, a)


def piece(s, key, V, x0, x1):
    """街面大件：主路上离想放的位置最近、放得下的一处"""
    n, want, left, right = STREET[key]; Y = s.levels[0]; m = s.m; best = None
    if key == "market":      # 夜市主路只剩工棚和楼梯之间这一格宽的空当，不立棚柱，正好放下
        x = 940; assert not m.fg[Y:Y + 18, x + 1:x + 25].any() and not V.hold[Y:Y + 18, x + 1:x + 25].any(); s.clear(x + 1, Y, 24, 18); s.occ[Y:Y + 18, x + 1:x + 25] = False; m.obj(x + 1, Y, n, "right"); s.block(x + 1, Y, 24, 18); m.__dict__.setdefault("keepout", []).append((x + 1, Y, x + 25, Y + 19)); V.took(x + 1, Y, 24, 20); Lot(s, x, Y, 26, {}).light(13, 16); return "%s at %d,%d" % (n, x + 1, Y)
    for x in range(x0 + 4, x1 - 28):
        for y in range(Y - 4, Y + 9):
            if not (V.solid[y - 1, x:x + 26] | V.plat[y - 1, x:x + 26]).all() or m.fg[y:y + 19, x:x + 26].any() or V.hold[y:y + 19, x:x + 26].any(): continue
            d = abs(x + 13 - want); best = (d, x, y) if best is None or d < best[0] else best
    assert best and best[0] < 130, (key, "no room for", n, best); _, x, y = best; s.clear(x - 1, y, 28, 19); s.occ[y:y + 19, x - 1:x + 27] = False; L = Bay(s, x - 9, y, 44, {}); a = 9
    box = slice(y, y + 22), slice(x - 2, x + 28); old = m.bg[box].copy(); rack(L, a); L.light(a + 13, 18); key == "dock" or m.__dict__.setdefault("after", []).append((swap, L, key, a, box, old, m.bg[box].copy()))
    s.m.obj(x + 1, y, n, "right"); s.block(x + 1, y, 24, 18); m.__dict__.setdefault("keepout", []).append((x - 1, y, x + 27, y + 19)); V.took(x - 2, y, 30, 22); L.put(0, 8, 0, left, more=5); L.put(a + 27, 44, 0, right, more=5); return "%s at %d,%d" % (n, x + 1, y)


def fill(s, key, V, floors, gap, tag):
    shapes, light, sets = P[key]; sets = [q.split(";") for q in sets.split("\n")]; G = globals(); n = 0; C = {}; new = []
    small = ["sfld_%s_%s%s" % (key, q, v) for q in ("plant", "crate", "cab", "seat", "cratel") for v in ("", 1, 2) if known("sfld_%s_%s%s" % (key, q, v))]
    for a, b, y in floors:
        x = a + int(s.rng.integers(2, 9))
        while x < b - 18:
            done = 0; probe = Lot(s, x, y, 1, {}); O = shapes.split(); U = s.__dict__.setdefault("fronts", [])
            cost = lambda q: sum(3 if abs(u - x) < 110 and abs(v - y) < 60 else 1 for u, v, z in U if z == q and abs(u - x) < 260 and abs(v - y) < 110) + float(s.rng.random()) * .4
            for q in sorted(O, key=cost):
                lo, hi = WIDE[q]
                if any(z == q and abs(u - x) < 90 and abs(v - y) < 40 for u, v, z in U): continue
                for w in range(hi, lo - 1, -3):
                    if x + w <= b and V.ok(x, y, w, HIGH[q] + 1, .6 if key == "forge" else .93): done = w; break
                if done: break
            if not done: x += 3; continue
            L = Bay(s, x, y, w, {}, bool(s.rng.random() < .5), int(s.rng.integers(0, 4))); L.small = small; L.k0 = light; k = L.near(range(len(sets)), w // 2, 0, 260, "set"); L.g, L.p, L.u = sets[k]; L.g2 = sets[(k + 1 + int(s.rng.integers(0, len(sets) - 1))) % len(sets)][0]
            G[q](L, w); U.append((x, y, q)); V.took(x, y, w, HIGH[q] + 1); C[q] = C.get(q, 0) + 1; n += 1; new.append((x, y, w, HIGH[q])); x += w + int(s.rng.integers(*gap))
    s.__dict__.setdefault("fronted", []).extend(new); return "%s %d %s" % (tag, n, C)


def flats(V, start):
    """走得到的平地：一段一段 (x0, x1, y)"""
    from vignette import paths, reach
    ok = reach(V.solid, start); out = []
    for L in paths(V.solid, V.plat):
        if np.mean([ok[y, x] for x, y in L[::4]]) < .3: continue
        i = 0
        while i < len(L):
            j = i
            while j + 1 < len(L) and L[j + 1][1] == L[i][1]: j += 1
            if j - i >= 24: out.append((L[i][0], L[j][0] + 1, L[i][1]))
            i = j + 1
    return sorted(out, key=lambda q: (q[2], q[0]))


def run(s, key, gates, portal):
    Y = s.levels[0]; s.m.__dict__.setdefault("keepout", []).append((portal - 2, Y, portal + 38, Y + 32)); V = View(s, key); x0, x1 = gates[0] or 16, (gates[1] or s.W - 26) + 10; out = []
    if key in STREET: out.append(piece(s, key, V, x0, x1))
    F = flats(V, (portal + 20, Y)); road = [q for q in F if abs(q[2] - Y) < 7]; out.append(fill(s, key, V, road, (8, 15), "street")); out.append(fill(s, key, V, [q for q in F if abs(q[2] - Y) >= 7 and q[2] > 30], (12, 26), "upper")); return out
