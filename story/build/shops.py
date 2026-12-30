"""店铺：十二城区里每一处对外营业的柜台。货单固定，按 E 打开游戏自带的交易窗口。
柜台就是店里原来那件家具（拉面台、当铺长桌、摊车……），由这里在整张地图摆完以后加上交易功能；大一点的店再站一位不走动的店员，和柜台开同一张货单。
后厨（s.kitchens）、住户自己的作坊、货仓不卖东西。货单里没有任务物品，也没有这个模组自己的东西。"""
import re
from town import dims, full

# 主题: 店名 | 招呼 | 货单。价格 = 物品自己的标价
T = dict(
noodle=("面馆", "汤底是昨晚那一锅，一直没断过火", "meatdumplings fishdumplings mushroomrice boiledrice spicyribs seafoodgratin hothothotpot bottledwater arcana_food_roubao arcana_food_oolongTea"),
snackbar=("映前小卖部", "电影是旧的，爆米花是新的", "popcorn sweetpopcorn candiedcorn candyapple chocolate boltos soda reefcola oculemonade snowcone"),
pawn=("当铺", "只问价钱，不问来路", "goldvase1 goldenurn vaseclassiclarge1 vaseclassiclarge2 grandfatherclock medievalglobe trophygold goldvase3 frontiergramophone diamond"),
curry=("热锅摊", "辣度分三级：会哭，会喊，会安静", "chili stickyribs spicyribs hotbone coralcreepcurry meatstew rice boiledrice"),
grill=("烤架摊", "认得出形状的才烤", "cookedham cookedbacon cookedpoultry cookedribmeat cookedfish corncob roastedcarrot bread"),
dumpling=("蒸笼摊", "掀盖之前先往后站", "meatdumplings fishdumplings ricecake arcana_food_roubao arcana_food_blackSesameRoll mushroomrice pearlpeabroth"),
juice=("鲜榨摊", "杯子可以带走，吸管要还", "carrotjuice grapejuice kiwijuice pineapplejuice tomatojuice avesmingojuice tropicalpunch bottledwater"),
sweet=("甜品摊", "先吃甜的，万一呢", "applecrumble cake carrotcake chocolatecake ricepudding avesmingoicecream bananaicecream snowcone candyapple"),
fry=("油锅摊", "什么都能裹面糊", "fishnchips fishfingers batteredbanana potatogrids apexfritter bakedpotato pearlpeaparcels"),
karaoke=("歌厅吧台", "润喉的在上面，壮胆的在下面", "soda reefcola oculemonade sweetpunch tropicalpunch popcorn boltos microphone microphonefem harmonica"),
herbs=("药铺", "抽屉三百六十个，拉错了照样付钱", "bandage salve medkit antidote burnspray bottledhealingwater redstim bluestim greenstim yellowstim"),
arcade=("奖品柜台", "彩票兑完了，现在只收像素", "unicornplush teddybearplush bearplush turtleplush petball paperplane beachball bowlingball firework fireworkblue"),
limbs=("义肢铺", "左手比右手贵，因为右手卖得多", "siliconboard battery smallbattery electronicgoods autochip syringe bandage medkit cog screws"),
diner=("列车餐厅", "本次列车不再开了，请慢慢吃", "hamburger cheeseburger baconpancakes omelette toast quichelorraine pizzaslice coffee flatwhite mocha"),
bath=("澡堂柜台", "毛巾先押后还", "bottledwater milk oculemonade boiledpearlpeas ricecake salve bottledhealingwater cottonwool workoutchest coolchest"),
carlift=("改装车行", "装得上去的都算原厂件", "mechhornairhorn mechhornbikebell mechhornbull mechhornclownhorn mechhornfoghorn mechhorntruck mechboostersimple battery solidfuel protectoratetoolbox garagetools"),
tea=("茶铺", "头一泡敬客人，第二泡才算钱", "arcana_teabag_greenTeabag arcana_teabag_blackTeabag arcana_teabag_oolongTeabag arcana_food_oolongTea arcana_food_mangoTea ricecake sushi arcana_food_blackSesameRoll"),
boxing=("拳台装备柜", "赢了退一半，输了送绷带", "boxingglove brassknuckles gauntlet clawglove targetdummy bandage redstim salve headbandhead workoutchest"),
aquarium=("水族铺", "活的不退，会咬人的加钱", "apexaquarium1 apexaquarium2 pagodaaquarium seaweedpot coralmirror fishingrod durablefishingrod fishinglurelight fishingreelfast fishingluresinking"),
tavern=("高脚酒台", "楼梯只有一条，喝完慢点下", "juicekeg grapejuice sweetpunch thornjuice ultimatejuice tropicalpunch reefcola boltos popcorn"),
dye=("染坊", "颜色会认人，洗三遍才肯走", "blackdye bluedye browndye greendye greydye orangedye pinkdye purpledye reddye whitedye yellowdye canvas"),
octopus=("章鱼烧摊", "第一颗烫嘴，第二颗正好", "cookedtentacle rawtentacle fishfingers sushi seafoodgratin fishstew oceansurprise reefcola bottledwater"),
tailor=("社区裁缝铺", "改衣两天，补扣子现在就好", "tshirtchest hoodiechest sweatervestchest traditionalchest kimonochest coolchest noblechest shortcapeback simplecapeback fabric thread string"),
baker=("早餐铺", "多做的那一笼不卖", "bread toast beakseedbread carrotbread mushroombread pasty arcana_food_roubao arcana_food_blackSesameRoll milk coffee"),
potter=("陶器铺", "裂的那只不卖，老板自己用", "claypot1 claypot2 claypot3 bigjar1 midjar1 craftingwheel fireflowerpot glasscoffeemug"),
cafe=("街角咖啡", "豆子是农业舱的，牛奶也是", "coffee flatwhite mocha milk coffeecake toast chocolate arcana_food_fishSandwich arcana_food_cannedCoffee"),
toys=("玩具铺", "先试玩，后哭闹", "unicornplush teddybearplush bearplush turtleplush petball paperplane beachball noveltybanana firework"),
books=("旧书铺", "书脊朝外的卖，朝里的不卖", "protectoratebooks librarybookcaseS1 medievalbookcase woodenbookcase hylotlclassicbookcase medievalglobe giantglobe medievaldesk studylamp"),
potions=("药水摊", "喝之前先看一眼颜色", "redstim bluestim greenstim yellowstim orangestim bottledhealingwater antidote burnspray"),
greens=("蔬菜摊", "早上还在土里，土还在上面", "carrot tomato potato corn automato pearlpea beakseed redapple orange banana"),
wok=("锅具摊", "锅比人耐用", "fryingpan rusticoven kitchentools kitchenshelf medievallargecookingpot oven1 kitchenstovetop glasscoffeemug"),
grain=("粮食摊", "按袋卖，不拆", "rice wheat sugar cocoa coffeebeans egg cheese"),
yarn=("布料摊", "一匹布能裹两个人，或者一张床", "cotton cottonwool fabric silk silkfibre canvas leather string thread"),
curios=("杂货摊", "上面的东西互相都不认识", "torch flare flashlight climbingrope lamp woodencrate1 medievalbucket mininglantern foldingchair broom bugnet"),
flea=("手推车", "明天就不在这儿了", "torch flare climbingrope bandage redapple orange bottledwater bread firework fireworkblue fireworkgreen"),
fruit=("水果摊", "捏一下要付半价", "redapple orange banana grapes kiwi pineapple avesmingo oculemon neonmelon applebasket"),
seeds=("种子车", "发不发芽，三天后才知道", "carrotseed tomatoseed potatoseed cornseed wheatseed riceseed sugarcaneseed cottonseed grapesseed beakseedseed hoe grassseeds flowerygrassseeds"),
tackle=("观赏鱼摊", "缸和鱼食分开算", "apexaquarium1 seaweedpot fishingrod fishinglurelight fishingluresinking fishingreelfast fishingreelstrong"),
saloon=("星之子酒馆", "晚上不开灯，看得见老板就行", "juicekeg thornjuice cactusjuice grapejuice sweetpunch chili cornpeckers stickyribs cookedribmeat harmonica banjo"),
teahouse=("鲛人茶社", "水开三遍，话说一遍", "arcana_teabag_greenTeabag arcana_teabag_oolongTeabag arcana_food_oolongTea ricecake sushi hylotlcalligraphy1 hylotlpainting1 koto"),
)
# 店员：称呼、种族、衣服、招呼。衣服是原版物品
W = dict(
chef=({"head": ("chefhead", 0), "chest": ("chefchest", 0), "legs": ("cheflegs", 0)}), seller=({"head": ("bandithat1", 3), "chest": ("merchantchest", 0), "legs": ("merchantlegs", 0)}), smart=({"head": ("berethead", 1), "chest": ("smartchest", 3), "legs": ("smartpants", 3)}),
crafts=({"chest": ("craftsmenchest", 1), "legs": ("craftsmenlegs", 1)}), monk=({"chest": ("monkchest", 4), "legs": ("monklegs", 4)}), mech=({"head": ("weldershelmethead", 0), "chest": ("jumpsuitchest", 3), "legs": ("jumpsuitlegs", 3)}), plain=({"chest": ("tshirtchest", 4), "legs": ("jeans2legs", 0)}), hood=({"chest": ("hoodiechest", 4), "legs": ("jeans3legs", 0)}), peasant=({"head": ("floppyhathead", 2), "chest": ("peasantchest", 2), "legs": ("peasantlegs", 2)}))
K = dict(   # 主题: 种族, 衣服
noodle=("human", "chef"), snackbar=("apex", "smart"), pawn=("avian", "smart"), curry=("floran", "chef"), karaoke=("novakid", "smart"), herbs=("hylotl", "monk"), arcade=("human", "hood"), limbs=("apex", "mech"), diner=("human", "chef"), bath=("hylotl", "plain"), carlift=("glitch", "mech"), tea=("hylotl", "crafts"), boxing=("glitch", "plain"),
aquarium=("hylotl", "peasant"), tavern=("novakid", "seller"), dye=("floran", "crafts"), octopus=("human", "chef"), tailor=("human", "smart"), baker=("human", "chef"), potter=("avian", "crafts"), cafe=("apex", "plain"), toys=("glitch", "smart"), books=("avian", "monk"), seeds=("floran", "peasant"), saloon=("novakid", "seller"), teahouse=("hylotl", "monk"))
NATIVE = re.compile(r"arcana_misc_(cafeVendor|vendingMachine_\d)$|arcana_luye_vendor_[35]$|^(stationvendingmachine|vendingmachine|hylotldrinks)$")      # 自带货单的机器，照原样留着
LOOSE = [(re.compile("^marketcart1$"), "flea"), (re.compile("^arcana_nether_stall_[12]$"), "herbs"), (re.compile("^marketstall[1245]$"), "fruit"), (re.compile("^marketstall3$"), "grain"), (re.compile("^fumerchantcart$"), "seeds"), (re.compile("^sflstreet05$"), "octopus"), (re.compile("^sflstreet04$"), "tailor")]
# 这两件原来是箱子，按 E 只会打开格子，不会交易；当柜台用的换成外观相同、不能存东西的同款（图仍按名字用原模组的）
CLONE = {"fumerchantcart": ("sflshop_cart", "/objects/generic/farm/fumerchantcart.png:default", [-48, 0], "商人的货车"), "fuwoodbarrels": ("sflshop_kegs", "/objects/generic/farm/woodstorage/fuwoodbarrels.png:default", [-4, 0], "木制酒桶")}
LIST = {}       # 店的编号 -> 说明，给检查脚本用


def objects(out, dump):
    for n, img, at, title in CLONE.values():
        dump({"objectName": n, "rarity": "Common", "printable": False, "category": "decorative", "price": 0, "description": "按 E 看看有什么卖。", "shortdescription": title, "race": "generic", "inventoryIcon": "/objects/sfl/sflblackbox_full.png:idle", "unbreakable": True, "smashable": False,
              "orientations": [{"image": img, "imagePosition": at, "spaceScan": 0.1, "anchors": ["bottom"]}]}, out, "/objects/sfl/shops/%s.object" % n)


def site(s, theme, x0, x1, y0, y1, at, clerk=True, name=None):
    """登记一处店面：at = 哪件家具是柜台（正则，按顺序挑）"""
    s.__dict__.setdefault("shopsites", []).append((theme, int(x0), int(x1), int(y0), int(y1), at, clerk, name))


def stock(theme):
    title, sub, items = T[theme]; return title, sub, items.split()


def data(theme, name=None):
    title, sub, items = stock(theme)
    return {"config": "/interface/windowconfig/merchant.config", "paneLayoutOverride": {"windowtitle": {"title": " " + (name or title), "subtitle": " ^#b9b5b2;" + sub}}, "buyFactor": 1.0, "sellFactor": 0.2, "items": [{"item": n} for n in items]}


def run(s, key, out, dump):
    """整张图摆完以后：给柜台装上交易功能，安排店员。返回没办成的店。
    物件的 interactData 必须是货单本身：写成文件路径，按 E 会把玩家踢回标题画面（实测）。"""
    from vignette import grids
    m = s.m; bad = []; used = set(); n = 0; O = [(x, y, e) for (x, y), l in m.ents.items() for e in l if e[0] == "object"]; solid, plat = grids(m); stand = []

    def box(x, y, e): a, b, c, d = dims(e[1]); return x + a, y + b, x + c, y + d

    def swap(x, y, e):
        if e[1] not in CLONE: return e
        l = m.ents[(x, y)]; i = l.index(e); l[i] = type(e)([e[0], CLONE[e[1]][0], *e[2:]]); return l[i]

    def open_(theme, x, y, e, clerk, name):
        nonlocal n
        n += 1; i = "%s%02d" % (key, n); p = e[2].setdefault("parameters", {}); used.add((x, y, e[1])); e = swap(x, y, e); a, b, c, d = box(x, y, e); u = p.setdefault("uniqueId", "shop_" + i)
        dump(data(theme, name), out, "/objects/sfl/shops/%s.config" % i); p.update(interactAction="OpenMerchantInterface", interactData=data(theme, name), interactive=True); row = dict(world=s.name, id=i, uid=u, theme=theme, name=name or T[theme][0], obj=e[1], at=[x, y], box=[a, b, c, d], items=stock(theme)[2])
        if clerk:
            sp, wear = K[theme]; y0 = next((v for v in range(b, b - 3, -1) if solid[v - 1, (a + c) // 2] or plat[v - 1, (a + c) // 2]), b)
            spots = sorted((q for q in range(a - 5, c + 5) if all((solid[y0 - 1, q + k] or plat[y0 - 1, q + k]) and not solid[y0:y0 + 5, q + k].any() and not plat[y0:y0 + 2, q + k].any() for k in (0, 1, -1))), key=lambda q: (any(abs(q - v) < 3 and abs(w - y0) < 3 for v, w in stand), abs(q - (c + 1)) if q > (a + c) / 2 else abs(q - (a - 2)) + .5))
            if not spots: bad.append((i, "no place for the clerk", x, y))
            else:
                q = spots[0]; stand.append((q, y0)); t = "sflv_" + i; person(out, dump, t, theme, name, i); m.npc(q, y0 + 3, sp, t); s.people += 1; row["clerk"] = [q, y0 + 3, t]
        LIST[i] = row

    for theme, x0, x1, y0, y1, at, clerk, name in s.__dict__.get("shopsites", ()):
        c = [(x, y, e) for x, y, e in O if (x, y, e[1]) not in used and x0 <= x <= x1 and y0 <= y <= y1]; hit = None
        for r in at.split(): hit = hit or next((q for q in sorted(c, key=lambda q: q[1]) if re.search(r, q[2][1])), None)
        if hit and NATIVE.search(hit[2][1]):
            used.add((hit[0], hit[1], hit[2][1])); continue
        open_(theme, *hit, clerk, name) if hit else bad.append((theme, name, "no counter", x0, y0, sorted({q[2][1] for q in c})[:8]))
    for x, y, e in O:
        if (x, y, e[1]) in used or {"sfl", "uniqueId"} & set(e[2].get("parameters", {})) or any(a <= x <= b and c <= y <= d for a, c, b, d in s.__dict__.get("kitchens", ())): continue
        th = next((t for r, t in LOOSE if r.search(e[1])), None); th and open_(th, x, y, e, e[1].startswith("sflstreet"), None)
    return bad


def person(out, dump, t, theme, name, i):
    sp, wear = K[theme]; title, sub, _ = stock(theme)
    dump({"type": t, "baseType": "villager", "persistent": True, "levelVariance": [0, 0], "npcname": name or title, "nametagColor": [240, 214, 150], "scripts": ["/npcs/bmain.lua", "/npcs/sfl/clerk.lua"], "dropPools": [], "items": {"override": [[0, [{q: [{"name": n, "parameters": {"colorIndex": c}}] for q, (n, c) in W[wear].items()}]]]},
          "scriptConfig": {"questGenerator": {"pools": [], "enableParticipation": False}, "shop": "/objects/sfl/shops/%s.config" % i, "hello": sub}}, out, "/npcs/sfl/ark/%s.npctype" % t)


if __name__ == "__main__":
    import pickle, chars; I = pickle.load(open("/tmp/items.pkl", "rb")); C = chars.items()
    for k, v in T.items():
        for n in v[2].split():
            if n.startswith("arcana_food") or n.startswith("arcana_teabag"): continue
            if n not in I or not I[n]["price"]: print(k, n, I.get(n) and I[n]["price"])
    for w in W.values():
        for n, _ in w.values(): n in C or print("no clothes", n)
    print(len(T), "themes", {k for k in K if k not in T})
