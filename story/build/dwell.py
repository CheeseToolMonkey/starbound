"""居住区的房子。十二种剖面，每种有自己的承重、楼梯和户外空间，没有共用的楼层模板：
商铺宅、退台花园、错层中庭、连桥双塔、吊舱、玻璃天井、船壳屋、拱廊院、货柜屋、绕塔梯、锯齿天窗画室、过街楼。
坐标是这块地里的格，h 从街面向上；flip 把整栋左右翻过来。每户有一套家具（FURN）和一门手艺（TRADE），同一套在附近不出现第二次。"""
import numpy as np
from town import dims, full, topc
from trades import eaves

# 家具：床 | 起居 | 灶间 | 墙上。+ 连着的一起放
FURN = dict(
wood="woodenbed+woodenendtable woodencabinet2 woodenlamp2|woodencouch2 woodenlamp2 woodenbookcase woodenarmchair1|woodensink+oven1 woodchair+woodtable+woodchair fridge|woodenceilingcabinet1 woodenceilingbookcase1 genericpainting1",
cabin="cabinbunkbed cabinstooltable cabinlamp|cabinchair cabinstooltable cabinchair cabinlamp|cabinstove woodstool+cabintable+woodstool firewood|cabinornament",
classic="classicbed classiccupboard vaseclassiclarge1|classicchair+classictable+classicchair classicbookcase|classicchina classicdesk fridge+oven1|paintingmonalisa paintingstarrynight",
executive="executivebed executivetable plasticplant|executivechair+executivetable+executivechair mi:urbanFloorLamp|mi:urbanFridge_5+mi:urbanStoveCounter_1 mi:urbanLongTable_1|mi:wallMonitor mi:painting_1",
frontier="frontierbed frontierclock saloonspittoon|frontierchair frontiergramophone frontierchair frontierfurnace|frontierfurnace frontierwaterpump woodchair+woodtable|frontierpainting1 frontierhatrack frontierpainting3",
geometric="geometricbed geometricchair+geometrictable apexlamp2|geometricchair+geometrictable+geometricchair apexcoolbookcase|apexfridge+apexsink+apexoven geometrictable|apexpainting1 apexpainting3",
gothic="gothicbed gothicbookcase gothiccouch|gothiccouch gothicbookcase spookyclock|spookycauldron gothicchair+altar1|paintinggothic paintingpearlearring",
island="islandhammock islandcabinet hylotlplant1|islandchair+islandtable+islandchair islandcabinet seaweedpot|juicekeg islandchair+islandtable applebasket orangebasket|kitchenshelf mask3 mask5",
opulent="opulentbed opulentchair+opulenttable goldvase1|opulentchair+opulenttable+opulentchair goldenurn vaseclassiclarge2|opulenttable minifridge+microwave opulentchair|paintingbirthofvenus paintingscream",
pastel="pastelbed pastelwardrobe pastelbunnyplush|pastelchair+pasteltable+pastelchair pastelcabinet unicornplush|minifridge+microwave pastelchair+pasteltable+pastelstool pastelcabinet|pastelwallclock wargroovebanner2",
retro="retroscifibed retroscifidresser|retroscifichair retroscifitv retroscifichair retroscificabinet|largecooler1+microwave retroscifitable retroscifichair vendingmachine|mi:poster_2 mi:poster_5 mi:calendar_1",
sea="seabed sealamp seaweedpot|seachair apexaquarium1 seachair sealamp|kitchenstovetop apexaquarium2 seaweedpot|coralmirror hylotlpainting2",
serene="serenebed serenechair+serenetable hylotlplant1|serenechair+serenetable+serenechair hylotlfloorornament|watermachine serenetable serenechair minifridge|hylotlcalligraphy1 hylotlcalligraphy3 hylotlpainting1",
steam="steampunkbed steampunkglobe|steampunkarmchair steampunkglobe steampunkarmchair steampunkdesk|cookingpot steampunkarmchair woodtable coppershelf|steampunkshelf",
wave="woodenbed2 wavechair+wavetable|wavechair+wavetable+wavechair basictv fireflowerpot|minifridge+nanostove wavetable wavechair|apexwallpainting1 mi:poster_4",
hylotl="hylotlbed2 hylotlclassicwardrobe1 hylotlfloorornament|hylotlclassicchair+hylotlclassictable+hylotlclassicchair hylotlclassicbookcase hylotlmusicbox|hylotlclassiccabinet1 hylotldrinks hylotlshorttable ricebasket|hylotlcalligraphy2 hylotlpainting3 hylotlcalligraphy5",
apex="apexbed apexwardrobe apexlamp2|apexcouch apexrecordplayer apexcomfychair apexwoodenshelves|apexfridge+apexsink+apexoven apexwoodenchair+apextable+apexwoodenchair|apexpainting5 apexpainting3",
urban="mi:urbanBed_1 mi:urbanCloset mi:urbanFloorLamp|mi:urbanBookshelf mi:urbanChair_1+mi:urbanTable_2 mi:greenTelevision mi:urbanTallPlant_1|mi:urbanFridge_3+mi:urbanStoveCounter mi:urbanLongTable mi:urbanChair_2|mi:poster_3 mi:notice_1 mi:calendar_1",
bunk="mi:urbanBed_4 mi:urbanTallPlant_2|mi:urbanPublicChair mi:urbanTable_1+mi:urbanChair mi:urbanChest|mi:urbanFridge_4+mi:urbanSlidingCabinet mi:urbanSmallTable+mi:urbanChair_1|mi:poster_1 mi:poster_4 mi:wallMonitorLong",
studio="st:bed_1 st:storage_7 st:storage_1 st:deco_2|st:chair_1 st:table_2 st:chair_1 st:storage_1|st:storage_2+st:storage_3 st:table_3+mi:urbanChair st:deco_2|st:painting_1 st:painting_2",
romantic="ro:bed_1 ro:deco_9 ro:storage_2|ro:chair_3 ro:deco_10 ro:chair_1 ro:storage_4|ro:storage_5 ro:chair_2+ro:table_3+ro:chair_2 ro:deco_13|ro:deco_6 paintingshakespeare",
quilt="sfltea_quilt sfld_homes_lamp1 sfld_homes_cab|sfld_homes_seat+sfld_homes_table+sfld_homes_seat sfld_homes_shelf sfltea_jar|sfltea_kettle sfltea_jar sfld_homes_cab2 sfld_homes_seat|sfltea_coat sfld_homes_pics1 sfltea_hooks",
painted="sfld_homes_bed sfld_homes_cab1 sfld_homes_plant1|sfld_homes_shelf2 sfld_homes_seat+sfld_homes_table1 sfld_homes_div1 sfld_homes_plant|sfld_homes_cabl1 sfld_homes_table sfld_homes_seat sfltea_jar|sfld_homes_pic sfld_homes_ledge1 sfld_homes_dial",
crew="outpostbed outpostlocker|outpostchair+outposttable+outpostchair outpostmonitor outpostcabinet|outpostfridge+outpostcookingtable+outpostmicrowave outposttable outpostbarstool|outpostpeacekeeperposter hylotlcityposter",
dorm="protectoratedormbed protectoratedormmirror|protectorategamesconsole protectoratebookcabinet protectorateguitar|protectoratewaterdispenser minifridge+microwave protectorategardenbench|protectorateposter1 protectorateposter2",
stone="medievalbed medievalcabinet medievaldresser|medievalfireplace medievalchair+medievaltable+medievalchair medievalbookcase|medievalfurnace medievallargecookingpot medievalcounter|medievalwallshelf medievalmap medievalclock",
)
# 手艺：地上 | 墙上 | 露台、屋顶或门口晾着摆着的
TRADE = dict(
baker="craftingfurnace+rusticoven floursack floursack breadloaf+woodtable baguettebox|kitchentools kitchenshelf|applebasket firewood",
watch="sfld_homes_cab1 studylamp grandfatherclock medievalclock|owlclock sfld_homes_dial medievalclock|frontierclock",
potter="craftingwheel claypot1 claypot3 bigjar1 craftingfurnace claypot2|coppershelf sfld_homes_ledge2|claypot2 bigjar1 claypot1",
painter="st:storage_1 stepladder mannequin|paintingstarrynight paintingcreationofpixel st:painting_2|stepladder woodenbookcase",
music="sflx_homes_piano protectorateguitar protectorateamp|hylotlstyleposter mi:poster_4|protectorateguitar sfld_homes_seat",
cats="sfld_homes_seat sflx_homes_cat milkcarton burlapsack|sfld_homes_pics2 paintingapexpixellisa|milkcarton sfld_homes_seat",
botany="gardeningtools tulipflowerpot weatheredplanter giantflowerlamp|plantrack sfld_homes_ledge|flowerbed1 gardeningtools lavenderflowerpot",
tailor="sfld_homes_cabl mannequin clothingrack mannequin|sfltea_thread hangingcoatrack|clothingrack sfltea_shoes",
books="librarybookcaseN2 protectoratebooks+medievaldesk medievalglobe librarybookcaseS1|chalkboard medievalmap|protectoratebooks woodenbookcase",
stars="sfld_homes_desk sunmodel saturnmodel telescope jupitermodel|sfld_homes_pic2 mi:wallMonitor|telescope sfld_homes_seat",
barber="hylotlclassicchair ro:deco_9 mi:urbanPublicChair medievalcounter apexcomfychair|bathroomsink ro:deco_6 genericpainting1|salesign",
carpenter="craftingfurniture woodencrate2 sawblade stepladder woodencrate1|garagetools|largewoodencrate wheelbarrow",
radio="capturestation tvstation basictv tesla datastation|mi:wallMonitorLong bunkerpanel1|outpostradardish antenna",
post="cardboard1+cardboard3 officescanner hylotlmailbox cardboard2+cardboard1 officedesk|officenoticeboard corkboard|hylotlmailbox cardboard3",
chess="chessking glitchchess chessqueenblack woodenarmchair1 chessrook|sfld_homes_dial paintinggothic|woodstool+woodtable+woodstool chessknight",
wash="basicbath sfltea_jar medievalbucket mi:urbanLongTable clothingrack|bathroomhanddryer sfltea_hooks|medievalbucket clothingrack",
arcade="arcadegame arcadered arcadeblue garagetools arcadeyellow|softdrinksign arcadesign|vendingmachine",
teacher="woodenchair+woodendesk giantglobe woodenchair+woodendesk officelamp|chalkboard medievalmap|toycar teddybearplush",
gym="targetdummy hockeytable trophygold shootingtarget|wargroovebanner1 wargroovebanner3|targetdummy",
pilot="shipwheel propeller mi:mapHologramBase liftoffseat|mi:carSign mi:metroSign|satellite",
digger="fossilstation sandstonestatuehuman goldvase2 claypot3 sandstonestatueavian|kluexmap1 paintingapexpearlearring|wheelbarrow claypot1",
knit="medievalfireplace woodenarmchair1 craftingwheel sfltea_quilt|sfltea_thread sfld_homes_pics|sfld_homes_seat sfld_homes_plant",
brewer="barrellarge juicekeg refinery barrellarge woodstool|kitchenshelf penguinbarsign|barrel barrellarge",
garage="mi:tallOutpostCrate protectoratetoolbox mi:redFuelCanister craftinganvil mi:steelShelf_1|garagetools dangersignh|mi:redFuelCanister mi:tallOutpostCrate",
press="persistenceofpixels officescanner paperstack officedesk paperstack inventorstable|corkboard mi:notice_1 mi:notice_2|newspaperstack paperstack",
stage="mannequin ro:deco_9 clothingrack saloonpiano|mask1 mask2 mask4 mask6|mannequin clubspeaker",
toys="toycar plushteddy unicornplush toychest teddybearplush sfld_homes_cabl2|wargroovebanner4 sfld_homes_pics|sflx_homes_tent",
herbs="craftingmedical sfltea_jar sfld_homes_cab2 weatheredplanter|sfltea_herbs plantrack kitchenshelf|weatheredplanter tulipflowerpot",
fish="apexaquarium1 seaweedpot apexaquarium2 anchor hylotlcounter|hylotlpainting3 hylotlneon|seaweedpot barrel",
cafe="mi:cafeVendor mi:urbanChair_1+mi:urbanTable+mi:urbanChair_2 mi:floorSign|mi:directionSign_1 mi:calendar_1|mi:urbanChair+mi:urbanSmallTable+mi:urbanChair",
)
# 屋顶和露台怎么用
ROOF = dict(
wash="medievalbucket sfltea_jar clothingrack woodstool", tea="woodstool+woodtable+woodstool sfld_homes_plant2 deckchair", beds="flowerbed1 gardeningtools flowerbed2 medievalbucket", dish="outpostradardish sfld_homes_crate1 deckchair",
sky="telescope sfld_homes_seat sfld_homes_lamp2 sfld_homes_plant", nap="deckchair mi:urbanSmallTable deckchair sfld_homes_plant1", fire="woodstool campfire woodstool firewood", jam="protectorateguitar protectorateamp sfld_homes_seat",
play="sflx_homes_tent toycar plushteddy", board="glitchchess woodstool chessknight woodstool", ping="hockeytable sfld_homes_lamp", birds="kennel haypile medievalbucket", tank="protectoratewatertank medievalbucket", mast="antenna mi:urbanChest", box="weatheredplanter tulipflowerpot lavenderflowerpot weatheredplanter")
LOST = []
SMALL = """sfld_homes_plant sfld_homes_plant1 sfld_homes_plant2 sfld_homes_seat sfld_homes_crate sfld_homes_crate1 sfld_homes_crate2 sfld_homes_cratel sfld_homes_cratel1 sfld_homes_cratel2 sfld_homes_cab sfld_homes_cab2 mi:urbanTallPlant
 mi:urbanTallPlant_1 mi:urbanTallPlant_2 hylotlplant1 vaseclassiclarge1 vaseclassiclarge2 claypot1 claypot3 ro:deco_1 ro:deco_4 ro:deco_5 st:deco_2 plasticplant wickerbasket4 wickerbasket5 teddybearplush toycar paperstack fireplacetools minifridge
 sfltea_jar ro:deco_13 hylotlfloorornament medievalglobe woodenendtable woodencabinet3 woodencabinet1 protectoratewastebin st:storage_7 st:storage_5 ro:storage_5 islandcabinet hylotlmailbox goldenurn seaweedpot tulipflowerpot weatheredplanter
 lavenderflowerpot mi:urbanSmallTable mi:urbanChest medievaldresser frontierwaterpump turtleplush bearplush protectoratelobbyplant""".split()
WALLS = """sfld_homes_ledge sfld_homes_ledge1 sfld_homes_ledge2 sfld_homes_pics sfld_homes_pics1 sfld_homes_pics2 sfld_homes_pic sfld_homes_pic1 sfld_homes_pic2 sfltea_hooks sfltea_coat sfltea_thread sfltea_leaf mi:poster_1 mi:poster_2 mi:poster_3 mi:calendar_1
 mi:notice_1 kitchenshelf owlclock medievalclock st:painting_1 st:painting_2 ro:deco_6 genericpainting1 frontierhatrack frontierpainting2 hangingcoatrack woodenceilingcabinet2 hylotllibraryposter1 paintingpearlearring apexpainting3 protectorateposter1 hylotlwallshelf""".split()


def known(n):
    import anchors
    try: return bool(anchors.orient(full(n)))
    except Exception: return False


class Lot:
    """一块地上的一栋房子"""
    small = SMALL; walls = WALLS
    lamps = ["sfld_homes_hang", "sfld_homes_hang1", "sfld_homes_hang2", "ro:light_2", "ro:light_3", "woodenlamp3", "frontierlamp", "copperceilinglight", "apexlamp3"]
    def __init__(s, T, x, y, w, st, flip=False, v=0):
        s.T, s.m, s.x, s.y, s.w, s.flip, s.v = T, T.m, int(x), int(y), int(w), flip, v; s.S = dict(T.s, **st); s.r = np.random.default_rng([int(x), int(y), 9]); s.top = 0
    def X(s, a, w=1): return s.x + (s.w - a - w if s.flip else a)
    def k(s, k): return s.S.get(k, k) if k else None
    def bg(s, a, h, w, t, k): s.m.rect(s.X(a, w), s.y + h, w, t, s.k(k), "bg")
    def fg(s, a, h, w, t, k): s.m.rect(s.X(a, w), s.y + h, w, t, s.k(k)); s.top = max(s.top, h + t) if k else s.top
    def both(s, a, h, w, t, k): s.bg(a, h, w, t, k); s.fg(a, h, w, t, k)
    def block(s, a, h, w, t): s.T.block(s.X(a, w), s.y + h, w, t)
    def pts(s, l): return [(s.x + (s.w - 1 - a if s.flip else a), s.y + h) for a, h in l]
    def poly(s, l, k, fg=True): s.T.poly(s.pts(l), s.k(k), fg=fg)
    def beam(s, a, h, b, g, t, k): (p, q) = s.pts([(a, h), (b, g)]); s.T.beam(*p, *q, t, s.k(k))
    # ---- 结构
    def back(s, a, b, h, t):
        """一间屋的后墙：七种墙裙，和隔壁、楼上楼下都不同"""
        x = s.X(a, b - a); s.T.panels(x, x + b - a, s.y + h, t + 2, s.S)
    def plain(s, a, b, h, t, k="back", trim="skirt", low=3): s.bg(a, h, b - a, t, k); trim and s.bg(a, h, b - a, low, trim); trim and s.bg(a, h + low, b - a, 1, "edge")
    def floor(s, a, b, h, t=2): s.both(a, h - t, b - a, t, "shell"); s.fg(a, h - 1, b - a, 1, "slab")
    def deck(s, a, b, h, rail=None):
        """踏板地面，下面能穿上来；rail = 栏杆"""
        s.fg(a, h - 1, b - a, 1, "plat"); s.bg(a, h - 2, b - a, 2, "trim2"); rail and s.rail(a, b, h)
    def rail(s, a, b, h): [s.bg(q, h, 1, 3, "frame") for q in range(a, b, 4)]; s.bg(b - 1, h, 1, 3, "frame"); s.bg(a, h + 2, b - a, 1, "trim2")
    def wall(s, a, h0, h1, w=2): s.both(a, h0, w, h1 - h0, "shell")
    def door(s, a, h, w=2, t=6): s.fg(a, h, w, t, None); s.bg(a, h, w, t, "skirt"); s.bg(a, h + t, w, 1, "edge"); s.block(a - 1, h, w + 2, t)
    def stair(s, a, h0, h1, d=1, cut=True):
        """一格一级，从 a 开始朝 d 走，楼板在梯段上方打开"""
        n = h1 - h0; c0 = a if d > 0 else a - n + 1
        if cut: s.fg(c0, h1 - 2, n, 2, None); s.bg(c0, h1 - 2, n, 2, "back"); s.fg(c0, h1 - 1, n, 1, "plat"); s.block(c0, h1 - 1, n, 5)
        for i in range(n): c = a + i * d; s.fg(c, h0 + i, 1, 1, "plat"); i and s.bg(c, h0 + i - 1, 1, 1, "edge"); s.block(c, h0 + i, 1, 5)
        s.block(a - 2 if d > 0 else a + 1, h0, 2, 5); s.block(a + n * d if d > 0 else a - n - 1, h1, 2, 5)
    def rungs(s, a, h0, h1, w=5, deep=0):
        """爬梯：每四格一级"""
        s.fg(a, h1 - 2, w, 2, None); s.fg(a, h1 - 1, w, 1, "plat"); s.bg(a, h0, 1, h1 - h0, "frame"); s.bg(a + w - 1, h0, 1, h1 - h0, "frame")
        deep and s.fg(a, h1 - 2 - deep, w, deep, None)
        for h in range(h0 + 4, h1 - 1, 4): s.fg(a + 1, h - 1, w - 2, 1, "plat")
        s.block(a, h0, w, h1 - h0 + 5)
    def win(s, a, h, w, t, open_=False): s.bg(a - 1, h - 1, w + 2, t + 2, "frame"); s.bg(a, h, w, t, None if open_ else "win"); [s.bg(q, h, 1, t, "frame") for q in range(a + 4, a + w - 2, 5)]; t > 6 and s.bg(a, h + t // 2, w, 1, "frame")
    def awning(s, a, b, h, c=("roof", "slab")):
        """条纹雨篷，前沿有细柱撑着"""
        [s.fg(q, h, 1, 2, c[(q // 2) % 2]) for q in range(a, b)]; e = a if a < s.w / 2 else b - 1; s.bg(e, 0, 1, h, "frame")
    def bracket(s, a, h, n, d): s.beam(a, h - 2 - n, a + d * n, h - 2, 1, "post")
    def gable(s, a, b, h, up=None, k="roof", over=2, attic=True):
        """坡顶，下面是空的阁楼"""
        c = (a + b) / 2; n = (b - a) / 2 + over; up = up or n * .7
        for q in range(a - over, b + over):
            u = 1 - abs(q + .5 - c) / n; t = int(round(up * max(0, u))); s.both(q, h + t, 1, 3, k)
            if a <= q < b and t > 0: s.bg(q, h, 1, t, "back" if attic else "skirt")
        if not attic and up > 8: s.bg(int(c) - 3, h + 2, 6, 5, "frame"); s.bg(int(c) - 2, h + 3, 4, 3, "win")
        s.block(a - over, h + 3 if attic else h, b - a + 2 * over, int(up) + 4) if not attic else None
    def shed(s, a, b, h0, h1, k="roof"):
        for q in range(a, b): t = int(round(h0 + (h1 - h0) * (q - a) / max(1, b - a - 1))); s.both(q, t, 1, 3, k); s.bg(q, min(h0, h1) - 1, 1, t - min(h0, h1) + 1, "back")
    def pergola(s, a, b, h, t=8, leaf="polar_tile4"):
        """花架：几根细柱一道横梁，藤叶从梁上垂下来，全在背景里，不挡路"""
        [s.bg(q, h, 1, t, "frame") for q in range(a, b, 6)]; s.bg(b - 1, h, 1, t, "frame"); s.bg(a - 1, h + t, b - a + 2, 1, "frame")
        for q in range(a - 1, b + 1): n = int(s.r.integers(1, 5)); s.bg(q, h + t - n + 1, 1, n, leaf); s.r.random() < .6 and s.bg(q, h + t + 1, 1, 1, leaf)
    def spot(s, a, b, h, use): s.T.__dict__.setdefault("spots", []).append((s.X((a + b) // 2), s.y + h, use))
    def light(s, a, h, k="warm"):
        x, y = s.X(a), s.y + h
        if 0 < y < s.T.H and not s.m.fg[y, x] and (x, y) not in s.m.ents: s.m.obj(x, y, "sfllight_" + k)
    # ---- 摆设
    def put(s, a, b, h, things, tight=False, more=0):
        """从 a 到 b 均匀摆开；放不下的从后面减掉，记到 LOST"""
        g = []
        for t in things if isinstance(things, list) else things.split():
            q = [n for n in t.split("+") if known(n)]
            if q: g.append([(n, dims(full(n))[2] - dims(full(n))[0]) for n in q])
        W = lambda e: sum(w for _, w in e)
        while g and sum(map(W, g)) > b - a: LOST.append((s.T.name, g[-1][0][0], s.x, s.y + h)); g.pop()
        for i in range(9):                                       # 还空着的地方补小件，一处一样，和附近不重
            if not more or b - a - sum(map(W, g)) <= more * (len(g) + 1): break
            n = s.near([q for q in s.small if known(q)], (a + b) // 2, h, 110, "s"); w = dims(full(n))[2] - dims(full(n))[0]
            if w <= b - a - sum(map(W, g)): g.insert(1 + (i * 2) % (len(g) + 1) if i else len(g), [(n, w)])
        if not g: return
        g = g[::-1] if s.flip else g; free = b - a - sum(map(W, g)); gap = free / (len(g) + (0 if tight else 1)); x = s.X(a, b - a) + (0 if tight else gap); end = s.X(a, b - a) + b - a
        for e in g:
            q = x
            for n, w in e:
                for d in (0, 1, -1, 2, -2, 3, -3, 4):
                    if q + d >= end - w + 1: continue
                    if s.T.put(n, int(round(q + d)), s.y + h): q = max(q, round(q + d)); break
                else: LOST.append((s.T.name, n, int(q), s.y + h))
                q += w
            x += W(e) + gap
    def pins(s, a, b, h, things, more=False):
        l = [n for n in things.split() if known(n)]
        if more:
            for i in range(9):
                if sum(dims(full(n))[2] - dims(full(n))[0] + 3 for n in l) + 5 > b - a: break
                l.insert((i * 2 + 1) % (len(l) + 1), s.near([q for q in s.walls if known(q)], (a + b) // 2, h, 110, "w"))
        for i, n in enumerate(l):
            c = s.X(a, b - a) + (b - a) * (i + .5) / len(l)
            any(s.T.pin(n, c + d, s.y + h + e) for e in (0, 1, -1, 2) for d in (0, 2, -2, 4, -4, 6, -6))
    def lamp(s, c, h, n=None): s.T.lamp(n or s.near(s.lamps, c, h, 44), s.X(c), s.y + h)
    def near(s, l, a, h, reach=150, tag=None):
        """附近用得最少的一款"""
        U = s.T.__dict__.setdefault("dwelt", {}); X, Y = s.X(a), s.y + h; l = list(l); r = s.r.random(len(l))
        def cost(i): return sum(1 + 3 * (abs(x - X) < 60) for x, y in U.get((tag, l[i]), ()) if abs(x - X) < reach and abs(y - Y) < 60) + .02 * len(U.get((tag, l[i]), ())) + .01 * r[i]
        n = l[min(range(len(l)), key=cost)]; U.setdefault((tag, n), []).append((X, Y)); return n
    def room(s, a, b, h, t, use, back=True, lamp=True):
        """use: bed live kit 加一套家具名（bed:cabin），或 work:手艺；不写名字就挑附近没有的。a..b 是净宽，t 是净高"""
        s.spot(a, b, h, use); back and s.back(a, b, h, t); kind, _, n = use.partition(":"); w = b - a
        if kind == "work": n = n or s.near(TRADE, (a + b) // 2, h, 260, "t"); fl, wl, _ = TRADE[n].split("|"); s.did = n
        else: n = n or s.near(FURN, (a + b) // 2, h, 200, "f"); p = FURN[n].split("|"); fl, wl = p[dict(bed=0, live=1, kit=2)[kind]], p[3]
        once = s.T.__dict__.setdefault("tenants", {}); up = 0
        if kind == "work" and n in TENANT and n not in once and w >= 17 and t >= 9: up = 8; once[n] = (s.x + a, s.y + h); fl = TENANT[n] + " " + fl
        if w >= 30 and kind != "work": fl += " " + FURN[n].split("|")[1 if kind != "live" else 0].split()[0]
        s.put(a + 1, b - 1, h, fl, more=1.6); t >= 8 and s.pins(a + 1, b - 1, h + (min(up, t - 4) if up else 6 if t >= 10 else 5), wl, True)
        if lamp: [s.lamp(a + int((b - a) * (i + .5) / max(1, round(w / 22))), h + t) for i in range(max(1, round(w / 22)))]
        for q in range(a + 7, b, 15): s.light(q, h + 5)
    def shop(s, theme, a, b, n="sfld_homes_cabl"):
        """临街的铺面：门边一张柜台，店员守着"""
        import shops; x = s.X(a, b - a); assert s.T.put(n, x, s.y, force=True); s.T.block(x, s.y, 6, 4); shops.site(s.T, theme, x - 1, x + 1, s.y, s.y, "^sfld_homes_cabl")
    def yard(s, a, b, h, use=None, rail=True):
        """露台、屋顶、阳台：有用途，有栏杆"""
        s.spot(a, b, h, "yard"); rail and s.rail(a, b, h); n = use or s.near([k for k in ROOF if sum(dims(full(q))[2] - dims(full(q))[0] for e in ROOF[k].split() for q in e.split("+") if known(q)) <= b - a - 1] or ["box"], (a + b) // 2, h, 200, "r")
        s.put(a + (1 if b - a > 12 else 0), b - (1 if b - a > 12 else 0), h, ROOF.get(n, n), more=3); s.light((a + b) // 2, h + 5)
    def done(s, w=None, h=None, a=0):
        w = w or s.w; s.T.houses.append((s.X(a, w), s.y, w, h or s.top)); return s
TENANT = dict(botany="sfltenant1", watch="sfltenant2", potter="sfltenant3", cats="sfltenant4", painter="sfltenant5", music="sfltenant6")


# ---- 十二种房子。use = 指定给各间的用途，按顺序取，用完自动挑
def uses(l):
    it = iter(l or ())
    return lambda d: next(it, None) or d


def shophouse(T, x, y, st, flip=False, v=0, use=()):
    """底商上宅：楼下一间通铺，两侧雨篷；楼上每层朝不同方向挂阳台，里面的楼梯左右换边"""
    L = Lot(T, x, y, 62, st, flip, v); U = uses(use); f1, f2 = 14, 26; e = 38
    for a, b, h, t in ((10, 52, 0, 12), (10, 52, f1, 10), (10, 52, f2, 10)): L.plain(a, b, h, t)
    [L.wall(a, 0, e) for a in (8, 52)]; L.floor(8, 54, f1); L.floor(8, 54, f2); L.floor(8, 54, e)
    L.stair(38, 0, f1, 1); L.stair(23, f1, f2, -1)
    L.door(8, 0); L.door(52, 0); L.win(12, 7, 22, 4); use0 = U("work:cafe"); L.shop(use0.partition(":")[2], 11, 17); L.room(17, 37, 0, 12, use0, back=False); L.awning(1, 8, 10); L.awning(54, 61, 10)
    L.room(25, 38, f1, 10, U("live")); L.put(39, 51, f1, "sfld_homes_plant1 sfld_homes_crate"); L.pins(40, 52, f1 + 6, "sfld_homes_pics")
    L.room(24, 52, f2, 10, U("bed"))
    L.door(8, f1); L.deck(0, 8, f1); L.bracket(8, f1, 6, -1); L.yard(0, 8, f1, "tulipflowerpot deckchair"); L.door(52, f2); L.deck(54, 62, f2); L.bracket(53, f2, 6, 1); L.yard(54, 62, f2, "sfld_homes_plant woodstool sfld_homes_plant2")
    if v % 2: L.rungs(12, f2, e); L.yard(18, 52, e, "sflx_homes_tent woodstool+woodtable+woodstool sfld_homes_plant1");
    else: L.gable(8, 34, e, 11, attic=False); L.rungs(44, f2, e); L.yard(37, 54, e, "deckchair sfld_homes_plant deckchair")
    L.pins(14, 34, 9, "sfld_homes_sign") ; return L.done(46, e, 8)


def terraces(T, x, y, st, flip=False, v=0, use=()):
    """退台花园：一户一层，每层往回收二十二格，屋顶就是上一户的院子；露天楼梯一路上去，不穿过别人家"""
    L = Lot(T, x, y, 92, st, flip, v); U = uses(use); H = (0, 13, 26, 39); E = (78, 56, 34)
    for i in range(3):
        L.plain(2, E[i] - 2, H[i], 11); L.wall(E[i] - 2, H[i], H[i + 1]); L.wall(0, H[i], H[i + 1]); L.floor(0, E[i], H[i + 1]); L.door(E[i] - 2, H[i])
    L.door(0, 0); L.stair(90, 0, 13, -1, cut=False); L.stair(69, 13, 26, -1, cut=False); L.stair(47, 26, 39, -1, cut=False)
    L.wall(39, 6, 11); L.bg(39, 0, 2, 6, "shell"); L.block(38, 0, 4, 2); L.room(2, 38, 0, 11, U("bed")); L.room(42, 76, 0, 11, U("live"))
    L.wall(27, 19, 24); L.bg(27, 13, 2, 6, "shell"); L.block(26, 13, 4, 2); L.room(2, 26, 13, 11, U("bed")); L.room(30, 54, 13, 11, U("work"))
    L.room(2, 32, 26, 11, U("bed"))
    L.put(80, 91, 0, "sfld_homes_plant1 mi:metroBench"); L.rail(71, 78, 13); L.put(71, 78, 13, "flowerbed1"); L.put(57, 62, 13, "weatheredplanter sfld_homes_plant2"); L.rail(49, 56, 26); L.put(49, 56, 26, "flowerbed2"); L.put(35, 41, 26, "lavenderflowerpot sfld_homes_plant")
    L.yard(0, 34, 39, U("botany" if v % 2 else "beds") if v % 2 == 0 else "gardeningtools flowerbed1 woodstool+woodtable+woodstool weatheredplanter")
    L.pergola(58, 77, 13); L.pergola(36, 55, 26); L.pergola(6, 28, 39, 9); [L.light(a, h + 7) for a, h in ((66, 13), (44, 26), (12, 39))]
    return L.done(78, 39)


def atrium(T, x, y, st, flip=False, v=0, use=(), n=4):
    """通高中庭：左右两边的楼板错开半层，中间一口天井从地面通到玻璃顶，六级一段的短梯把两边串起来"""
    L = Lot(T, x, y, 60, st, flip, v); U = uses(use); A = [12 * i for i in range(n)]; B = [0] + [18 + 12 * i for i in range(n - 2)]; ha, hb = A[-1] + 12, B[-1] + 12
    L.bg(22, 0, 16, ha, "back"); [L.bg(q, 0, 1, ha, "post") for q in (22, 30, 37)]
    for h in range(8, ha - 5, 12): L.win(24, h, 5, 7, True); L.win(32, h, 4, 7, True)
    L.wall(0, 0, ha); L.wall(58, 0, hb); L.door(0, 0); L.door(58, 0)
    for i, h in enumerate(A): L.floor(0, 22, h + 12); L.back(2, 22, h, 10)
    L.back(38, 58, 0, 16); L.floor(38, 60, 18); [(L.floor(38, 60, h + 12), L.back(38, 58, h, 10)) for h in B[1:]]
    L.stair(36, 0, 12, -1, cut=False); L.deck(22, 31, 12)
    for i in range(1, n - 1):
        L.stair(31, 12 * i, 12 * i + 6, 1, cut=False); L.deck(29, 38, 12 * i + 6); L.stair(29, 12 * i + 6, 12 * i + 12, -1, cut=False); L.deck(22, 24 if i == n - 1 else 31, 12 * i + 12)
    L.stair(31, A[-1], A[-1] + 6, 1, cut=False)
    for i, h in enumerate(A): L.room(2, 21, h, 10, U(("live", "bed", "work", "bed")[i % 4]), back=False)
    L.room(39, 58, 0, 16, U("work"), back=False); L.pins(40, 57, 11, "sfld_homes_flag sfld_homes_pic1")
    for i, h in enumerate(B[1:]): L.room(39, 58, h, 10, U(("bed", "kit", "bed")[i % 3]), back=False)
    L.yard(38, 60, hb); s0 = ha + 2                                                     # 右边的屋顶矮半层，从左边顶楼走半段梯子上去
    L.both(0, ha, 22, 1, "slab"); [L.both(q, ha + int(5 * (1 - abs(q - 30) / 9)), 1, 1, "frame") for q in range(21, 39)]; [L.bg(q, ha, 1, int(5 * (1 - abs(q - 30) / 9)), "win") for q in range(22, 38)]
    for h in range(6, ha, 11): L.light(30, h, "cool")
    return L.done(60, ha)


def towers(T, x, y, st, flip=False, v=0, use=(), low=False):
    """连桥双塔：两座塔架在柱子上，底下是能坐能走的街；上塔的梯子在中间，两座桥一低一高。左塔里是爬梯，右塔里是折梯"""
    L = Lot(T, x, y, 78, st, flip, v); U = uses(use); b0 = 13; hA, hB = (49, 37) if v % 2 == 0 else (37, 49)
    if low: hA, hB = hA - 12, hB - 12
    for a, top in ((4, hA), (50, hB)):
        for q in (a + 2, a + 19): L.bg(q, 0, 3, b0 - 2, "shell"); L.bg(q + 1, 0, 1, b0 - 2, "edge"); L.beam(q + 1, b0 - 7, q + (6 if q == a + 2 else -4), b0 - 2, 1, "post")
        L.floor(a, a + 24, b0)
        for h in range(b0, top, 12): L.back(a + 2, a + 22, h, 10); L.wall(a, h, h + 12); L.wall(a + 22, h, h + 12); L.floor(a, a + 24, h + 12)
    for h in range(b0, hA - 12, 12): L.rungs(6, h, h + 12)
    for i, h in enumerate(range(b0, hB - 12, 12)): L.stair(*((70, h, h + 12, -1) if i % 2 else (54, h, h + 12, 1)))
    L.stair(33, 0, b0, 1, cut=False); L.deck(28, 50, b0, True); L.door(26, b0); L.door(50, b0); [L.beam(28 + 0, b0 + 9, 39, b0 + 3, 1, "frame"), L.beam(39, b0 + 3, 49, b0 + 9, 1, "frame")]
    lo = min(hA, hB); L.deck(28, 50, lo, True); L.door(26 if hA > hB else 50, lo); L.put(33, 45, lo, "sfld_homes_plant2 sfld_homes_seat")
    for i, h in enumerate(range(b0, hA, 12)): L.room(12 if h < hA - 12 else 6, 26, h, 10, U(("live", "bed", "work")[i % 3]), back=False)
    for i, h in enumerate(range(b0, hB, 12)): L.room(*((52, 72) if h >= hB - 12 else (66, 72)), h, 10, U(("bed", "work", "bed")[i % 3] if h >= hB - 12 else "sill"), back=False) if h >= hB - 12 else (L.put(66, 72, h, "sfld_homes_cab2"), L.put(56, 64, h, "sfld_homes_crate2"), L.pins(53, 71, h + 6, "sfld_homes_pics"), L.light(68, h + 5))
    if hA > hB: L.yard(50, 74, hB, "protectoratewatertank medievalbucket sfld_homes_plant deckchair"); L.gable(4, 28, hA, 9, attic=False)
    else: L.yard(4, 28, hA, "clothingrack medievalbucket outpostradardish deckchair"); L.gable(50, 74, hB, 9, attic=False)
    L.put(5, 27, 0, U("mi:urbanChair_1+mi:urbanSmallTable+mi:urbanChair_2 sfld_homes_lamp mi:vendingMachine_4")); L.put(52, 73, 0, U("hockeytable mi:metroBench sfld_homes_plant1")); L.light(14, 7); L.light(62, 7); L.light(40, 8)
    return L.done(78, max(hA, hB))


def pods(T, x, y, st, flip=False, v=0, use=()):
    """吊舱：一副龙门架，四只舱用钢索吊在梁上，高低不一；底下整个是共用工坊。上下靠一架长梯和几段短桥"""
    L = Lot(T, x, y, 72, st, flip, v); U = uses(use); top = 53
    for a in (1, 67): L.bg(a, 0, 4, top, "rib"); L.bg(a + 1, 0, 1, top, "edge"); [L.beam(a, h, a + 3, h + 5, 1, "frame") for h in range(4, top - 6, 9)]
    L.bg(0, top, 72, 4, "rib"); L.bg(0, top + 1, 72, 1, "edge"); [L.beam(q, top, q + 6, top + 4, 1, "frame") for q in range(4, 64, 12)]
    P = [(5, 15, 23, "bed"), (45, 20, 22, "work"), (20, 34, 27, "live"), (52, 39, 17, "bed")] if v % 2 == 0 else [(5, 20, 22, "work"), (46, 15, 21, "bed"), (20, 35, 26, "bed"), (4, 40, 14, "live")]
    for a, h, w, k in P:
        for q in (a + 4, a + w - 5): L.bg(q, h + 12, 1, top - h - 12, "trim2"); [L.bg(q - 1, j, 3, 1, "frame") for j in range(h + 14, top, 7)]
        c = L.X(a, w); T.oct(c, y + h - 3, w, 16, 4, L.k("shell")); T.oct(c + 1, y + h - 1, w - 2, 13, 3, L.k("trim2"), fg=False); L.fg(a + 2, h, w - 4, 10, None); L.fg(a + 3, h + 10, w - 6, 1, None); L.fg(a + 1, h - 1, w - 2, 1, "slab"); L.block(a, h + 10, w, 6)
    if v % 2 == 0:
        L.door(26, 15); L.door(45, 20); L.door(45, 34); L.door(52, 39)
        L.deck(28, 44, 15, True); L.rungs(35, 0, 15); L.stair(39, 15, 20, 1, cut=False); L.deck(44, 45, 20); L.rungs(30, 15, 34, deep=2); L.deck(47, 52, 34); L.stair(47, 34, 39, 1, cut=False); L.deck(51, 52, 39)
    else:
        L.door(25, 20); L.door(46, 15); L.door(20, 35); L.door(16, 40)
        L.deck(28, 46, 15, True); L.rungs(38, 0, 15); L.stair(32, 15, 20, -1, cut=False); L.deck(27, 28, 20); L.rungs(35, 15, 35, deep=2); L.deck(18, 20, 35); L.stair(23, 35, 40, -1, cut=False); L.fg(18, 34, 6, 1, "plat")
    for i, (a, h, w, k) in enumerate(P):
        if (a, h) == ((20, 34) if v % 2 == 0 else (20, 35)):
            j = 10 if v % 2 == 0 else 15; L.back(a + 2, a + w - 2, h, 9); L.room(a + j + 6, a + w - 2, h, 10, U(k), back=False) if a + w - 2 - a - j - 6 > 8 else L.put(a + j + 5, a + w - 2, h, "sfld_homes_cab"); L.put(a + 4 if v % 2 else a + 2, a + j, h, "sfld_homes_seat sfld_homes_table1" if v % 2 == 0 else "sfld_homes_bed"); L.light(a + 6, h + 6)
        else: L.room(a + 2, a + w - 2, h, 10, U(k))
        L.win(a + w // 2 - 3, h + 4, 6, 3)
    L.plain(6, 66, 0, 9, "skirt", None) if False else [L.bg(q, 0, 1, 10, "frame") for q in (6, 65)]
    w = U("work:garage"); L.room(6, 34 if v % 2 == 0 else 37, 0, 13, w, back=False, lamp=False); L.room(42 if v % 2 == 0 else 44, 66, 0, 13, U("work:carpenter"), back=False, lamp=False)
    return L.done(72, 34)


def lightwell(T, x, y, st, flip=False, v=0, use=()):
    """玻璃天井：左右两栋各有各的坡顶和阁楼，中间一条窄院子盖着玻璃，楼梯在院子里折两次；左栋阁楼从屋里爬梯子，右栋阁楼从院子直接进"""
    L = Lot(T, x, y, 66, st, flip, v); U = uses(use); f = 13; g = 25
    for a, b in ((0, 24), (42, 66)):
        L.back(a + 2, b - 2, 0, 11); L.back(a + 2, b - 2, f, 10); [L.wall(q, 0, g + 2) for q in (a, b - 2)]; L.floor(a, b, f); L.floor(a, b, g); L.door(a, 0); L.door(b - 2, 0); L.gable(a, b, g + 2, 15 if a else 12)
        L.bg(a + 2, g, b - a - 4, 3, "back"); [L.door(q, f) for q in ((22,) if a == 0 else (42,))]
    L.door(42, g); L.bg(24, 0, 18, g + 4, "win"); [L.bg(q, 0, 1, g + 6, "frame") for q in range(24, 42, 6)]; [L.bg(24, h, 18, 1, "frame") for h in range(7, g + 4, 8)]
    for q in range(24, 42): t = g + 9 + int(4 * (1 - abs(q - 32.5) / 9)); L.both(q, t, 1, 1, "frame"); L.bg(q, g + 4, 1, t - g - 4, "win")
    L.stair(39, 0, f, -1, cut=False); L.deck(24, 42, f); L.stair(29, f, g, 1, cut=False); L.deck(41, 42, g)
    L.rungs(3, f, g); L.room(2, 22, 0, 11, U("live"), back=False); L.room(44, 64, 0, 11, U("work"), back=False); L.room(9, 22, f, 10, U("kit"), back=False); L.room(44, 64, f, 10, U("bed"), back=False)
    L.put(9, 21, g, U("sfld_homes_bed sfld_homes_seat")); L.put(45, 63, g, U("sfltea_quilt sfld_homes_cab2 sfld_homes_crate1")); [L.win(a, g + 5, 4, 4, True) for a in (10, 52)]; [L.light(a, g + 4) for a in (12, 54)]; [L.light(33, h, "cool") for h in (4, 17, 30)]
    L.put(24, 27, 0, "sfld_homes_plant"); L.pins(25, 41, 3, "") ; return L.done(66, g + 3)


def hull_home(T, x, y, st, flip=False, v=0, use=()):
    """船壳屋：退役的渡船架在船台上住人。舱里一条长间，甲板是院子，驾驶室是书房；船底下修东西"""
    L = Lot(T, x, y, 72, st, flip, v); U = uses(use); f = 11; d = 23
    L.poly([(2, d - 1), (8, f - 4), (14, f - 6), (52, f - 6), (62, f - 1), (68, d - 1)], "shell"); L.poly([(4, d - 3), (9, f - 1), (56, f - 1), (62, d - 3)], "back", fg=False)
    for h in range(f, d - 2): a = 8 - (h - f) // 4; b = 57 + (h - f) // 3; L.fg(a, h, b - a, 1, None); L.bg(a, h, b - a, 1, "back")
    L.fg(9, f - 1, 49, 1, "slab"); L.bg(9, f, 48, 3, "skirt"); L.bg(9, f + 3, 48, 1, "edge"); L.floor(1, 69, d); L.bg(1, d - 3, 68, 1, "edge")
    for q in (12, 30, 48): L.bg(q, 0, 5, f - 6, "rib"); L.bg(q - 2, 0, 9, 2, "rib"); L.bg(q + 2, 0, 1, f - 6, "edge")
    L.fg(56, f, 8, 6, None); L.bg(57, f, 6, 6, "skirt"); L.block(55, f, 9, 6); L.deck(57, 62, f); [L.fg(71 - i, i, 1, 7, None) for i in range(11)]; [L.bg(71 - i, i, 1, 7, "skirt") for i in range(4, 11)]; L.stair(71, 0, f, -1, cut=False); L.fg(60, f - 1, 2, 1, "plat")
    L.stair(24, f, d, -1); L.wall(33, f + 6, d - 2); L.bg(33, f, 2, 6, "shell"); L.block(32, f, 4, 2)
    L.room(25, 33, f, 10, "live", back=False) if False else L.put(26, 32, f, "sfld_homes_cab1"); L.room(35, 55, f, 10, U("bed"), back=False); [L.win(q, f + 5, 3, 3) for q in (28, 38, 44, 50)]
    # 驾驶室
    L.back(28, 48, d, 9); L.wall(26, d, d + 11); L.wall(48, d, d + 11); L.floor(24, 52, d + 13); L.door(26, d); L.door(48, d); L.win(30, d + 4, 16, 4, True); L.room(28, 48, d, 11, U("work:pilot"), back=False)
    L.yard(1, 11, d, "deckchair sfld_homes_plant2"); L.yard(52, 69, d, "sflx_homes_tent sfld_homes_plant1" if v % 2 else "woodstool+woodtable+woodstool sfld_homes_plant"); L.rungs(20, d, d + 13); L.deck(20, 24, d + 13); L.yard(26, 52, d + 13, "outpostradardish deckchair shipwheel sfld_homes_plant" if v % 2 == 0 else "telescope sfld_homes_seat flagpole flowerbed1")
    L.put(4, 56, 0, U("mi:tallOutpostCrate protectoratetoolbox stepladder propeller mi:redFuelCanister craftinganvil sfld_homes_crate2")); L.light(20, 3); L.light(44, 3)
    return L.done(72, d)


def arcade_court(T, x, y, st, flip=False, v=0, use=()):
    """拱廊院：四个券洞四户人家，进深朝里，只有一层半；屋顶连成一整片菜园，中间一座亭子。两头各一部宽梯"""
    L = Lot(T, x, y, 84, st, flip, v); U = uses(use); h = 15
    for i in range(4):
        a = 8 + i * 17; L.back(a + 2, a + 17, 0, 12)
        for q in range(17): u = abs((q + .5) / 17 * 2 - 1); t = 8 + int(5 * (1 - u ** 2) ** .5); L.both(a + q, t, 1, h - t, "shell")
        L.bg(a, 0, 2, 9, "post"); L.bg(a, 8, 17, 1, "edge") if False else None
    L.bg(76, 0, 2, 9, "post"); L.floor(6, 78, h); L.fg(76, 8, 2, 7, "shell")
    for i, k in enumerate(("work", "bed", "kit", "work")): a = 8 + i * 17; L.room(a + 2, a + 17, 0, 9, U(k), back=False, lamp=False); L.lamp(a + 9, 13)
    L.rungs(1, 0, h); L.deck(1, 6, h); L.rungs(78, 0, h); L.deck(78, 83, h); L.rail(6, 78, h)
    L.put(8, 30, h, "flowerbed1 gardeningtools flowerbed2 sfld_homes_plant1"); L.put(56, 77, h, "weatheredplanter juicekeg woodstool+woodtable+woodstool lavenderflowerpot")
    a, b = 32, 54; [L.bg(q, h, 2, 11, "post") for q in (a, a + 10, b - 2)]; L.put(a + 2, b - 2, h, U("sfld_homes_seat+sfld_homes_table+sfld_homes_seat glitchchess")); L.gable(a - 2, b + 2, h + 11, 7, attic=False); L.bg(a, h + 9, b - a, 1, "edge"); L.light(43, h + 6); L.lamp(38, h + 11); [L.light(q, h + 5) for q in (18, 66)]
    return L.done(72, h, 6)


BOXC = (("aurea_tile13", "aurea_tile3"), ("hephaestus_tile3", "hephaestus_tile5"), ("bleuark_tile3", "bleuark_tile2"), ("romantic_tile1", "romantic_tile3"), ("elysia_tile1", "elysia_tile2"), ("studio_tile2", "studio_tile6"))


def containers(T, x, y, st, flip=False, v=0, use=()):
    """货柜屋：五只旧货柜错开叠起来，压着下面的半截就是上面人家的露台；梯子从柜子底板的洞里上去"""
    L = Lot(T, x, y, 70, st, flip, v); U = uses(use); C = [(0, 0, 25), (31, 0, 25), (11, 13, 28), (44, 13, 26), (22, 26, 26)]; K = ["work", "live", "bed", "bed", "kit"]
    for i, (a, h, w) in enumerate(C):
        k, e = BOXC[(i + v) % len(BOXC)]; L.both(a, h - (0 if h == 0 else 1), w, 13 if h == 0 else 13, k); L.fg(a + 1, h, w - 2, 10, None); L.fg(a, h, 1, 7, None); L.fg(a + w - 1, h, 1, 7, None)
        L.fg(a, h + 11, w, 1, k); [L.bg(q, h, 1, 10, e) for q in range(a + 2, a + w - 1, 3)]; L.bg(a + 1, h + 9, w - 2, 1, "edge"); h and L.fg(a, h - 1, w, 1, k); L.win(a + w // 2 - 3, h + 5, 7, 3)
        for q in (a, a + w - 1): L.block(q - 1, h, 3, 7)
    L.rungs(25, 0, 13); L.deck(39, 44, 13); L.rungs(39, 13, 26)
    L.room(1, 24, 0, 10, U("work"), back=False); L.room(32, 55, 0, 10, U("live"), back=False); L.room(12, 24, 13, 10, U("bed"), back=False); L.put(31, 38, 13, "sfld_homes_cab2"); L.room(45, 69, 13, 10, U("bed"), back=False); L.room(23, 38, 26, 10, U("kit"), back=False)
    L.yard(0, 11, 12, "tulipflowerpot deckchair sfld_homes_plant2"); L.yard(11, 22, 25, "clothingrack medievalbucket"); L.yard(48, 70, 25, "telescope sfld_homes_seat flowerbed1" if v % 2 else "campfire woodstool deckchair flowerbed2"); L.yard(22, 48, 38, "outpostradardish sfld_homes_crate1 antenna deckchair")
    L.rungs(43, 26, 38); L.put(58, 69, 0, "wheelbarrow"); L.light(62, 6); return L.done(70, 38)


def helter(T, x, y, st, flip=False, v=0, use=(), n=3):
    """绕塔梯：一间一层的圆塔，屋里没有楼梯；露天的梯子绕着塔走，一层在左一层在右，每个拐角一块平台"""
    L = Lot(T, x, y, 54, st, flip, v); U = uses(use); H = [0] + [14 + 13 * i for i in range(n - 1)]; top = H[-1] + 12
    for i, h in enumerate(H): t = (H + [top])[i + 1] - h; L.back(16, 38, h, t - 2); L.wall(14, h, h + t); L.wall(38, h, h + t); L.floor(14, 40, h + t)
    L.door(14, 0); L.door(38, 0); L.stair(53, 0, 14, -1, cut=False); L.door(38, 14); L.door(14, 14); L.deck(0, 14, 14, True)
    if n > 2: L.stair(1, 14, 27, 1, cut=False); L.door(14, 27); L.door(38, 27)
    if n > 3: L.deck(40, 54, 27, True); L.stair(52, 27, 40, -1, cut=False); L.door(38, 40)
    elif n > 2: L.deck(40, 50, 27); L.bracket(39, 27, 8, 1); L.yard(40, 50, 27, "sfld_homes_plant1 deckchair")
    L.bracket(14, 14, 11, -1); n > 3 and L.bracket(39, 27, 11, 1)
    for i, h in enumerate(H): L.room(16, 38, h, (12 if i == 0 else 11 if i < n - 1 else 10), U(("work", "live", "bed", "bed")[i]), back=False); L.win(24, h + 5, 6, 4, i % 2 == 1)
    L.put(1, 13, 0, "sfld_homes_plant mi:metroBench sfld_homes_crate"); L.put(42, 52, 0, "sfld_homes_plant2 sfld_homes_crate1"); L.put(2, 9, 14, "") ; r = 13
    for q in range(26): u = abs((q + .5) / 26 * 2 - 1); t = int(8 * (1 - u ** 2) ** .5); L.both(14 + q, top + t, 1, 2, "roof"); L.bg(14 + q, top, 1, t, "skirt")
    L.win(24, top + 2, 6, 3); L.bg(26, top + 9, 2, 5, "frame"); L.block(12, top, 30, 16); return L.done(26, top, 14)


def sawtooth(T, x, y, st, flip=False, v=0, use=()):
    """锯齿天窗：一间打通的大画室，北窗一齿一齿排过去；半层夹层是卧室，隔着栏杆看得见楼下干活"""
    L = Lot(T, x, y, 68, st, flip, v); U = uses(use); e = 19; m = 9
    L.plain(2, 66, 0, e + 1, low=2); [L.bg(q, 0, 1, e, "post") for q in (22, 45)]; [L.wall(a, 0, e + 2) for a in (0, 66)]; L.door(0, 0); L.door(66, 0)
    for i in range(3):
        a = 1 + i * 22
        for q in range(22): t = e + 9 - int(q * 8 / 22); L.both(a + q, t, 1, 2, "roof"); L.bg(a + q, e, 1, t - e, "back")
        L.bg(a, e + 1, 2, 9, "win"); L.fg(a, e + 1, 1, 8, "frame"); L.bg(a, e + 9, 3, 1, "edge"); L.beam(a, e, a + 22, e, 1, "post"); [L.win(a + 5 + 7 * j, e - 5 + 0, 5, 4) for j in range(2)]
    L.deck(2, 30, m + 1, True) if v % 2 else L.deck(24, 54, m + 1, True); 
    a = 40 if v % 2 else 13; L.stair(a, 0, m + 1, -1 if v % 2 else 1, cut=False); L.deck(a - 10, a - 8, m + 1) if v % 2 else L.deck(a + 9, a + 12, m + 1)
    if v % 2: L.room(2, 28, m + 1, 8, U("bed"), back=False, lamp=False); L.room(2, 28, 0, 8, U("kit"), back=False, lamp=False); L.room(42, 65, 0, 18, U("work"), back=False, lamp=False); 
    else: L.room(27, 53, m + 1, 8, U("bed"), back=False, lamp=False); L.room(27, 53, 0, 8, U("live"), back=False, lamp=False); L.put(2, 11, 0, U("ro:deco_9 sfld_homes_plant")); L.pins(3, 25, 7, "sfld_homes_flag sfld_homes_pic", True); L.room(55, 66, 0, 18, U("work"), back=False, lamp=False)
    for q in (9, 32, 54): L.lamp(q, e + 2 + 0) if False else L.light(q, e - 1)
    L.block(0, e + 2, 68, 12); return L.done(68, e + 2)


def gatehouse(T, x, y, st, flip=False, v=0, use=()):
    """过街楼：街从房子肚子底下穿过去。左右两个桥墩里住人，一边折梯一边爬梯，上面一条长屋横跨两头"""
    L = Lot(T, x, y, 64, st, flip, v); U = uses(use); f = 18; e = 30
    for a in (0, 46): L.back(a + 2, a + 16, 0, 15); L.wall(a, 0, f); L.wall(a + 16, 0, f); L.door(a, 0); L.door(a + 16, 0)
    L.floor(0, 64, f); L.floor(0, 64, e); [L.wall(a, f, e) for a in (0, 62)]; L.back(2, 62, f, 10)
    for q in range(28): u = abs((q + .5) / 28 * 2 - 1); t = 10 + int(6 * (1 - u ** 2) ** .5); L.both(18 + q, t, 1, f - t - 1, "shell"); t < 15 and L.bg(18 + q, t - 1, 1, 1, "edge")
    L.rungs(3, 0, f); L.rungs(56, 0, f); L.put(9, 15, 0, "sfld_homes_cab"); L.put(48, 55, 0, U("sfld_homes_cab1")); L.pins(8, 16, 8, "sfld_homes_pics"); L.pins(48, 55, 8, "sfld_homes_pics2"); L.light(10, 6); L.light(52, 6)
    L.lamp(26, 15); L.lamp(38, 15); L.light(32, 8); L.put(20, 44, 0, U("mi:metroBench sfld_homes_lamp hylotlmailbox")); 
    L.wall(33, f + 6, e - 2); L.bg(33, f, 2, 6, "shell"); L.block(32, f, 4, 2); L.room(9, 32, f, 10, U("bed"), back=False); L.room(36, 55, f, 10, U("work"), back=False); [L.win(a, f + 5, 4, 3) for a in (16, 26, 40, 48)]
    if v % 2: L.rungs(57, f, e); L.yard(0, 62, e, "flowerbed1 woodstool+woodtable+woodstool sfld_homes_plant telescope deckchair sfld_homes_plant1 flowerbed2 clothingrack")
    else:
        L.gable(0, 24, e, 9, attic=False); L.gable(40, 64, e, 9, attic=False) if v % 4 else L.gable(24, 64, e, 13, attic=False)
    L.pins(24, 40, 7, "sfld_homes_sign1") ; return L.done(64, f + 12)


KINDS = dict(shop=(shophouse, 62, 42), step=(terraces, 92, 43), well=(atrium, 60, 54), twin=(towers, 78, 58), pods=(pods, 72, 57), glass=(lightwell, 66, 42), hull=(hull_home, 72, 38), court=(arcade_court, 84, 33), box=(containers, 70, 40), helter=(helter, 54, 60), saw=(sawtooth, 68, 30), gate=(gatehouse, 64, 43))


def row(T, x0, x1, y, plan):
    """按顺序把一段街排满：plan = (种类, 用料, 翻不翻, 变化号, 指定用途, 别的)。空隙平均分开，排不下就从后面少一栋"""
    P = list(plan)
    while sum(KINDS[k][1] for k, *_ in P) + 4 * (len(P) - 1) > x1 - x0: print("  left out", T.name, y, P.pop()[0])
    g = (x1 - x0 - sum(KINDS[k][1] for k, *_ in P)) / max(1, len(P)); x = x0 + g / 2; at = []
    for k, st, fl, v, *q in P: KINDS[k][0](T, int(x), y, st, fl, v, q[0] if q else (), **(q[1] if len(q) > 1 else {})); at.append((int(x), KINDS[k][1])); x += KINDS[k][1] + g
    return at


def district(s, Y0, T1, T2, st):
    """居住区全图。st = 用料：米白、红砖、石板、黑松、白板、旧木"""
    C, B, S, W, H, N = st; low = dict(low=True)
    tea = next(d for d in s.sections() if d.get("outside")); s.section(26, Y0, tea, [], W, "flat", False, True); x = 26 + tea["width"] + 9
    row(s, x, 470, Y0, [("saw", H, False, 0, ("bed", "live", "", "work:painter")), ("twin", S, False, 0, (), low), ("box", C, False, 0), ("court", B, False, 0), ("hull", W, True, 1)])
    row(s, 546, 700, Y0, [("gate", C, False, 0, ("sfld_homes_shelf", "mi:metroBench hylotlmailbox", "bed", "work:cats")), ("glass", W, False, 0, ("live", "work:watch"))])
    row(s, 802, 954, Y0, [("shop", B, True, 0, ("work:potter",)), ("well", H, False, 1, ("live", "bed", "work", "bed", "work:music"))])
    row(s, 1030, 1480, Y0, [("pods", S, False, 0), ("shop", N, False, 1, ("work:baker",)), ("twin", W, True, 1, (), low), ("saw", B, True, 1), ("helter", C, False, 0), ("hull", H, False, 0)])
    row(s, 20, 464, T1, [("shop", H, False, 0, ("work:books",)), ("pods", W, True, 1), ("glass", C, True, 1), ("step", S, True, 0), ("helter", B, True, 0, (), dict(n=4)), ("gate", N, False, 1)])
    row(s, 561, 731, T1, [("step", C, True, 1, ("bed", "live", "bed", "work:botany")), ("pods", H, False, 0)]); row(s, 790, 940, T1, [("well", B, True, 0), ("helter", W, False, 1, (), dict(n=4))])
    row(s, 1036, 1480, T1, [("twin", H, False, 0), ("box", W, True, 1), ("court", S, True, 1), ("hull", C, True, 1), ("glass", B, False, 2)])
    row(s, 20, 328, T2, [("gate", S, True, 2), ("step", N, False, 1), ("box", H, True, 2), ("well", C, False, 0, (), dict(n=5))]); row(s, 1174, 1480, T2, [("helter", N, True, 0, (), dict(n=4)), ("saw", W, False, 0), ("shop", S, True, 1, ("work:toys",)), ("twin", C, True, 1)])
    plaza(s, 736, 786, T1)


def plaza(s, a, b, y):
    """中央露台的小广场：一棵树，树下的座位，孩子的帐篷，晾在两栋楼之间的衣服"""
    from trades import B, m_light
    L = Lot(s, a, y, b - a, {}); c = (b - a) // 2; [L.bg(c - 6 + i, 0, 1, 3, "shell") for i in range(12)]; L.put(c - 3, c + 3, 0, "ro:deco_11"); L.put(2, c - 7, 0, "sflx_homes_tent toycar sfld_homes_lamp1"); L.put(c + 7, b - a - 2, 0, "mi:metroBench sfld_homes_lamp2 deckchair")
    for q in (1, b - a - 3): L.bg(q, 0, 2, 18, "post"); L.bg(q - 1, 18, 4, 1, "trim2")
    [L.bg(q, 16 - int(3 * (1 - (abs(q - c) / c) ** 2)), 1, 1, "trim2") for q in range(3, b - a - 3)]; [m_light(s, a + q, y + 8) for q in (8, c, b - a - 9)]
