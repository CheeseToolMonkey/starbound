"""空段里摆什么。一行是一组有来由的小场景：题目 | 地上从左到右 | 墙上（@后面是离地几格，^ 挂在天花板下）。
desk、crate1 这类名字是这个地方自己的陈设；前面带 * 表示三款里挑同屏最少见的一款；x:名字 是这个地方的大件；
其余是按名字引用的原版或依赖模组物件。/ 二选一，. 空一格（几个点空几格）。~ 开头的组只用在野外的土地上，^ 开头的只用在平屋顶，> 开头的只用在天桥上。"""
THEME = dict(
kitchen="""
等水开 | cookingpot firewood . woodstool medievalbucket | *ledge@6 kitchentools@6
刚洗完的碗 | dishstackdirty medievalbucket . woodstool dishstack | *ledge@5
择到一半的菜 | carrotbasket *seat tomatobasket wickerbasket3 | *pics@7
今天的面包 | *table breadloaf . floursack burlapsack | *ledge@6
两个人的茶 | *seat *table *seat . *plant | *pic@7
米和鸡蛋 | ricebasket eggbasket . *crate milkcarton | *ledge@6 *dial@8
留给晚归的人 | *table takeoutbag . woodenbroom | *pics@6
""",
shop="""
修到一半 | *cratel protectoratetoolbox/farmtools . *seat *crate | garagetools@6 *ledge@6
换下来的零件 | metalbarrel2b *crate . rollingcart | *dial@7 wreckvent@7
工具领用处 | *desk *cab . farmtools | garagetools@6 *sign@8
地上的油还没擦 | woodenbroom medievalbucket . *cratel | vent@6 *pics@7
等下一班 | *seat *crate *seat | *dial@7 fireextinguisher@4
配件货架 | *shelf *crate . *cab | *pic@7
""",
study="""
摊开的书 | protectoratebooks/protectoratebooks2 *desk *seat . paperstack | *ledge@7 *pic@7
没还的书 | *cratel protectoratebooks/protectoratebooks2 . *cab | *pics@6 *dial@8
抄写角 | *seat *table paperstack . *plant | *ledge@7
看书看睡着了 | *seat protectoratebooks/protectoratebooks2 . *lamp *plant | *pic@7
书架旁 | *shelf protectoratebooks/protectoratebooks2 . *seat | *pics@7
黑板前 | *seat . *seat . paperstack | chalkboard@6
""",
camp="""
围着火 | sleepingbaggreen/sleepingbagred firewood . cookingpot *seat | *flag@6
刚打好的铺盖 | sleepingbagred/cardboardbed *crate . medievalbucket | *pics@6
分剩下的干粮 | burlapsack ricebasket . *cratel breadloaf | *ledge@6
守夜的位置 | *seat *lamp . *crate firewood | *flag@6
晾着的衣服 | clothingrack . medievalbucket *seat | hangingcoatrack@5
包袱没解开 | *crate cardboardbed . teddybearplush | *pic@7
""",
green="""
刚浇过水 | *plant medievalbucket . *plant gardeningtools | *ledge@6
换盆 | gardeningtools flowerbox . burlapsack *plant | *pics@6 flowerbasket1^
窗下的花 | lavenderflowerpot tulipflowerpot . *seat | *pic@7 flowerbasket2^
没人认领的花盆 | weatheredplanter . *plant signplantpot | *ledge@6
坐一会儿 | *plant *seat *seat *plant | *pic@7
收下来的果子 | applebasket orangebasket . *seat farmtools | *dial@7
""",
sleep="""
没叠的被子 | *bed *cab . bunnyplush | *pic@7 *ledge@6
熨好的衣服 | clothingrack . *cratel *seat | hangingcoatrack@5 *pics@7
睡前读物 | *bed protectoratebooks/protectoratebooks2 . *lamp | *ledge@6
孩子的一角 | toycar teddybearplush . *seat plushteddy | *pics@5
换季 | *crate *cratel . clothingrack | *dial@7
""",
duty="""
值班台 | *desk *seat . *cab | *sign@7 *dial@7
交接记录 | *seat *table paperstack . *crate | officenoticeboard/corkboard@6
刚换过岗 | *div . *seat *lamp | *flag@6 *pics@7
待签的单子 | *cab paperstack . *desk | corkboard/dryeraseboard@6
急用物资 | *cratel *crate . *cab | fireextinguisher@4 *sign@7
仪表都正常 | *desk *cabl | *dial@7 vent@7
""",
wild="""
~歇脚的地方 | firewood cookingpot . *seat *crate |
~落下的行李 | *crate burlapsack . *seat |
~谁种的花 | *plant weatheredplanter . *plant |
~路标 | signplantpot . *lamp *cratel |
~补给点 | *cratel *crate . medievalbucket *flag |
~守夜 | *lamp *seat . firewood |
~围栏边 | *div . *plant wickerbasket1 |
~拾柴的人 | firewood firewood . wickerbasket4 |
~新翻的土 | farmtools burlapsack . *plant *plant |
""",
roof="""
^晒被子 | clothingrack . wickerbasket3 |
^屋顶菜园 | flowerbox tomatobasket . medievalbucket |
^乘凉 | *seat *table *seat |
^看星星 | telescope . woodstool |
^没修完的烟道 | *cratel farmtools |
^花盆搬上来晒太阳 | *plant weatheredplanter *plant |
^一个人的早饭 | *seat takeoutbag . *plant |
^接雨水 | medievalbucket medievalbucket . woodenbroom |
^晒干货 | wickerbasket1 wickerbasket4 . sfltea_jar |
^旧家具 | *seat *crate . *lamp |
^猫的瞭望台 | cattower . *plant |
^工具没收 | rollingcart *crate |
""",
span="""
>歇脚的长椅 | *lamp *seat *seat |
>花箱 | *plant flowerbox . *plant |
>推到一半的车 | rollingcart *crate . *lamp |
>看远处的灯 | telescope . *seat |
>换桥灯 | *lamp . protectoratetoolbox/farmtools woodstool |
>等人 | *seat takeoutbag . *lamp |
>搬运队歇一歇 | *cratel *crate . *seat |
>扫桥面 | woodenbroom medievalbucket . *plant |
>桥头小桌 | *seat *table *seat . *lamp |
>护栏边 | *div . *plant *lamp |
>落下的包袱 | *crate burlapsack . *lamp |
>小摊歇了 | *desk *seat . *plant |
""")
TAGS = dict(market="kitchen", dock="shop duty", homes="kitchen sleep green study", engine="shop duty", forge="shop", races="kitchen green study",
    garden="green study", cathedral="study green", farm="green kitchen", academy="study duty", archive="study", bridge="duty study",
    c1="camp duty shop", c2="duty shop", c3="study kitchen", c4="kitchen green camp", c5="camp kitchen", c6="camp study kitchen", c7="duty study",
    c8="study duty", c9="shop duty", c10="study green", c11="camp duty shop", c12="study green sleep")
OWN = dict(
market="""
备餐摊 | desk2 tomatobasket carrotbasket . burlapsack | kitchentools@6 *ledge@6
下一锅的料 | shroombasket ricebasket . cookingpot firewood | *sign@8 *ledge@6
刚到的一车菜 | marketcart1/marketcart2 . wickerbasket1 orangebasket | marketsign@6 *pics@7
收摊前的甜饼 | *table breadloaf2 takeoutbag . woodstool | *sign@7
打烊的布摊 | clothingrack *cratel . wickerbasket3 yarnbasket | *flag@6 *pics@7
拼桌 | woodstool *table woodstool . assortedbottles | *pic@7 *hang^
鱼贩歇手 | feed medievalbucket . fishdumplingsobject *crate | *sign@8
点心出笼 | meatdumplingsobject *desk . dishstack | *ledge@6 *hang^
排队的人放下的 | takeoutbag fruitbasket . *seat *plant | *pic@7
后厨门口 | dishstackdirty burlapsack . woodenbroom *crate | vent@7 *ledge@6
算今天的账 | *desk woodstool paperstack . *lamp | *dial@7 *pics@7
酱缸 | sfltea_jar sfltea_jar . woodstool sfltea_kettle | sfltea_leaf@6
""",
dock="""
焊到一半 | *cabl *crate . protectoratetoolbox/farmtools | garagetools@6 outpostcrane^
等检修的助推器 | *cratel *div . *seat | hangingbooster^ *sign@7
工具车 | rollingcart metalbarrel2b . *crate | garagetools@6 *dial@7
检修单 | *desk *seat . *cab | corkboard@6 *pics@7
吊钩下面 | *cratel *crate . *div | outpostcrane^ *sign@7
换班柜 | *cab *cab . *seat clothingrack | *dial@8 hangingcoatrack@5
漏油 | medievalbucket woodenbroom . metalbarrel2b | wreckvent@7 pipes1^
绕好的管线 | *div . *cratel rollingcart | vent@7 fireextinguisher@4
卸货的歇一口气 | *seat *cratel . takeoutbag milkcarton | *pic@7
备用发电机 | outpostgenerator . *crate protectoratewastebin | *sign@7 pipes3^
船坞广播 | *table hamradioandmic . *seat | *flag@6 *pics@7
""",
homes="""
晾衣服 | medievalbucket wickerbasket3 . *plant | x:laundry@6
窗边读书 | *seat protectoratebooks/protectoratebooks2 . *lamp *plant | *pic@7 *ledge@7
猫占了位置 | cattower . yarnbasket *seat | *pics@6
给孩子留的地方 | toycar plushteddy . *cratel bunnyplush | *pics@5 *ledge@7
阳台菜园 | flowerbox tomatobasket . gardeningtools *plant | flowerbasket1^ *pic@7
门口的鞋 | sfltea_shoes *cab . woodenbroom | sfltea_coat@5 *dial@8
周末补衣服 | *seat yarnbasket . clothingrack | sfltea_thread@6 *pics@7
下棋的人回去吃饭了 | *seat *table *seat . teatray | *pic@7
搬家没拆完 | *crate *cratel . paperstack teddybearplush | *pics@7
泡茶 | *table teapot1 . *seat *plant | *ledge@6 *dial@8
鱼缸前 | pagodaaquarium . *seat protectoratebooks/protectoratebooks2 | *pic@7
练琴 | *seat protectorateguitar . *lamp paperstack | *flag@6
""",
engine="""
抄表 | *desk *seat . paperstack | *dial@7 *sign@7
备用滤芯 | *crate *cratel . *cab | wreckvent@7 pipes1^
听机器的人 | *seat medievalbucket . *plant | *dial@7 *pics@7
接管子 | *div protectoratetoolbox/farmtools . *cratel | vent@7 pipes3^
炉边的热茶 | *table teapot1 . *seat firewood | *ledge@6 *hang^
冷却液换桶 | metalbarrel2b *crate . rollingcart | fireextinguisher@4 *sign@7
""",
forge="""
淬火 | medievalbucket medievalbucket . *cratel | garagetools@6 *ledge@6
等着开刃 | *table *seat . *crate | *flag@6 *pics@7
下料 | *cratel firewood . *desk | *ledge@6 fireplacetools/*dial@7
学徒的凳子 | *seat *crate . woodenbroom | *pic@7 *hang^
打好的甲 | medievalarmor . *shelf | *flag@6
炉灰 | burlapsack woodenbroom . *plant | vent@7 *sign@7
""",
races="""
客人的茶席 | zenteatray *seat . hylotlshojiscreen *plant | *pic@7 *hang^
晒草药 | sfltea_jar wickerbasket1 . *plant | sfltea_leaf@6 sfltea_herbs^
换贝壳 | *desk *seat . *crate | *sign@7 *flag@6
调香 | *table assortedbottles . *plant | *ledge@6 *pics@7
织了一半 | yarnbasket *seat . *div | sfltea_thread@6
各族的点心 | fruitbasket *table meatdumplingsobject . *seat | *flag@6 *pic@7
乐手歇着 | protectorateguitar *seat . takeoutbag | *pics@7 *hang^
守护像前 | holidaycandles *plant . *div | *flag@6 *dial@7
""",
garden="""
播种 | gardeningtools burlapsack . *cratel | *ledge@6 *hang^
修枝 | *div wickerbasket4 . farmtools | *pics@7 flowerbasket1^
写生 | *seat paperstack . *plant *plant | *pic@7
新苗 | flowerbox medievalbucket . lavenderflowerpot | *ledge@6
下午茶 | *seat *table teatray . *seat | *flag@6 *hang^
标本 | *desk *seat . *shelf | *pics@7 *dial@7
""",
cathedral="""
点过的蜡烛 | holidaycandles *plant . *seat | *flag@6 *pics@7
抄经 | *desk *seat . protectoratebooks/protectoratebooks2 | *ledge@7 *pic@7
唱诗班的凳子 | *seat *seat *seat . paperstack | *flag@6
献花 | tulipflowerpot lavenderflowerpot . *plant | *pic@7 *dial@8
换蜡 | *cratel medievalbucket . woodenbroom | *ledge@6
给迟到的人留的座 | *seat . *seat *lamp | *pics@7
""",
farm="""
收工 | farmtools burlapsack . medievalbucket *seat | *pics@7 *hang^
今天的收成 | tomatobasket carrotbasket . orangebasket *crate | *ledge@6 *sign@7
喂鸡 | eggbasket burlapsack . *seat | *pic@7
菌架 | shroombasket *plant . *plant | *ledge@6 vent@7
脱粒 | ricebasket floursack . *cratel woodenbroom | *flag@6
育苗 | flowerbox gardeningtools . *plant *cratel | *dial@7 flowerbasket2^
尝一口 | *table applebasket . *seat | *sign@7 *pics@7
""",
academy="""
答疑 | *seat *desk *seat . paperstack | chalkboard@6 *dial@8
显微镜前 | *table *seat . *cab | *ledge@6 *sign@7
观星记录 | telescope . paperstack *seat | *pic@7 *pics@7
写错的草稿 | paperstack protectoratewastebin . *desk | dryeraseboard@6
培养箱 | *plant *cratel . *shelf | *ledge@6 *dial@7
小组讨论 | *seat *table *seat . protectoratebooks/protectoratebooks2 | corkboard@6 *flag@6
""",
archive="""
待归档 | *cratel paperstack . *cab | *ledge@7 *pics@7
修书 | *desk *seat . protectoratebooks/protectoratebooks2 | *pic@7 *hang^
借阅台 | *desk *lamp . *seat | *sign@7 *dial@7
旧地图 | *table *seat . *crate | treasuremap@6 *pics@7
没有题目的书 | protectoratebooks/protectoratebooks2 *plant . *div | *flag@6 *ledge@7
守夜人的茶 | *seat teapot1 . *lamp | *pic@7
""",
bridge="""
航线图 | *table *seat . *cab | treasuremap@6 *dial@7
舰长的客人 | *seat *table *seat . *plant | *pic@7 *flag@6
签到 | *desk *seat . *div | officenoticeboard@6 *sign@7
模型船 | shipinabottle *cab . *seat | *ledge@7 *pics@7
仪仗 | *div *lamp . *plant | *flag@6 *pic@7 *flag@6
通讯角 | hamradioandmic *desk . *seat | *dial@7 *sign@7
""",
c1="""
滤水 | medievalbucket *cratel . woodstool | *ledge@6 *hang^
考察队的早饭 | cookingpot firewood . *seat *crate | *flag@6
沙子扫不完 | woodenbroom burlapsack . *plant | *pics@7 vent@7
量好的骨头 | *table *seat . paperstack | corkboard@6 *pic@7
电台 | hamradioandmic *desk . *seat | *dial@7 *flag@6
枪油 | *crate metalbarrel2b . *seat | garagetools@6 *pics@7
""",
c2="""
解冻名单 | *desk *seat . *cab | *sign@7 *dial@7
晶簇长到这儿了 | *plant . *plant *crate | wreckvent@7 *pics@7
样本 | *table *shelf . *seat | *ledge@6 *pic@7
没人来接的行李 | *crate *cratel . teddybearplush | *pics@7 *flag@6
漏水 | medievalbucket . *div metalbarrel2b | wreckscreen/vent@7 pipes1^
守灯 | *seat *lamp . paperstack | *flag@6
""",
c3="""
晾书 | *cratel protectoratebooks/protectoratebooks2 . medievalbucket | *ledge@7 *pic@7
潮水表 | *desk *seat . paperstack | *dial@7 chalkboard/*sign@6
贝壳账 | *table *seat . *crate | *ledge@6 *pics@7
补网 | yarnbasket *seat . wickerbasket1 | sfltea_reel@6 *flag@6
抄本 | *shelf *seat . *lamp | *pic@7 *hang^
潮气太重 | woodenbroom medievalbucket . *plant | *pics@7 vent@7
""",
c4="""
待客 | *seat *table *seat . fruitbasket | *flag@6 *hang^
药草 | *plant wickerbasket1 . sfltea_jar | sfltea_leaf@6 sfltea_herbs^
分猎物 | *cratel *crate . firewood cookingpot | *dial@7 *pics@7
编筐 | wickerbasket3 *seat . wickerbasket4 wickerbasket5 | *ledge@6
菌子汤 | shroombasket cookingpot . *seat | *sign@7 *hang^
祭过的果子 | applebasket holidaycandles . *plant | *flag@6 *pic@7
""",
c5="""
避难的一家 | sleepingbaggreen cardboardbed . teddybearplush *crate | *flag@6 *ledge@6
炉边物资 | firewood floursack burlapsack . breadloaf | *ledge@6 fireplacetools/*pics@7
排队领面包 | baguettebox *table . *seat *seat | *sign@7
伤员的位置 | cardboardbed medievalbucket . *seat *lamp | *pic@7 *flag@6
拆下来的桌子当路障 | *div *cratel . *table | *flag@6 *pics@7
没收走的早市 | marketcart2 . eggbasket *crate | marketsign@6
给守城的补盔甲 | medievalarmor *seat . *crate | *flag@6 *ledge@6
打水 | medievalbucket medievalbucket . woodstool *plant | *pics@7
一条毯子两个人 | sleepingbagred *seat . firewood bunnyplush | *pic@7
磨面 | floursack ricebasket . woodenbroom *cratel | *dial@7 *ledge@6
""",
c6="""
没寄出的信 | paperstack *desk . *seat | *ledge@7 *pic@7
风筝线 | yarnbasket *seat . *crate | sfltea_reel@6 *flag@6
香灰 | holidaycandles *plant . woodenbroom | *flag@6 *pics@7
朝圣者的铺位 | sleepingbagred *crate . *seat | *pic@7
供果 | fruitbasket *plant . *table | *ledge@6 *hang^
修翅膀 | *table *seat . *cratel | *pics@7 *dial@7
""",
c7="""
检查站 | *desk *seat . *div | *sign@7 officenoticeboard@6
没收的东西 | *cratel teddybearplush . protectorateguitar *crate | *pics@7 *dial@7
打字的人不在 | *desk paperstack . *cab | *flag@6 *pic@7
隔离观察 | *div *seat . *plant | *dial@7 *sign@7
化验 | *table *shelf . *seat | *ledge@6 vent@7
标语撕了一半 | paperstack protectoratewastebin . *lamp | *flag@6 corkboard@6
""",
c8="""
候船的行李 | *crate *cratel . *seat protectoratebooks/protectoratebooks2 | *sign@7 *dial@7
换班 | *cab clothingrack . *seat *lamp | hangingcoatrack@5 *dial@8
代表们的茶 | *seat teatray *seat . *plant | *pic@7 *flag@6
改了七遍的草案 | *desk paperstack . *seat protectoratewastebin | *pics@7 corkboard@6
行李寄存 | *shelf *crate . *cratel | *sign@7 *pics@7
口译间 | *seat *desk hamradioandmic . *cab | *ledge@7 *flag@6
等消息的一夜 | *seat takeoutbag . *seat milkcarton | *dial@7 *pic@7
清洁工先走了 | woodenbroom medievalbucket . *plant | vent@7 *pics@7
送错的花 | tulipflowerpot *plant . paperstack | *flag@6 *pic@7
安检篮 | *table wickerbasket1 . *div | *sign@7
""",
c9="""
铸模 | *cratel *table . *seat | garagetools@6 *ledge@6
下班没关的灯 | *desk *seat . *lamp | *dial@7 *sign@7
罢工前的茶水 | *table teapot1 . *seat *crate | *flag@6 *pics@7
烫伤药 | *cab medievalbucket . *seat | fireextinguisher@4 *pic@7
废料 | metalbarrel2b *crate . rollingcart | wreckvent@7 pipes1^
编号 | *shelf *cratel . paperstack | *sign@7 *pics@7
""",
c10="""
上过香 | holidaycandles *plant . *div | *flag@6 *pics@7
守墓人的凳子 | *seat *lamp . protectoratebooks/protectoratebooks2 | *dial@7 *pic@7
拓碑 | paperstack *table . *seat | *ledge@7 *pics@7
刻了一半的名字 | *cratel *seat . *crate | *flag@6 *ledge@6
永远差一刻 | *cabl *plant . *seat | *dial@8 *hang^
扫落叶 | woodenbroom wickerbasket4 . *plant | *pics@7
""",
c11="""
沙袋后面 | *cabl *seat . *crate | *flag@6 *pics@7
野战电话 | hamradioandmic *desk . *seat | *sign@7 corkboard@6
弹药清点 | *cratel *crate paperstack . *lamp | *ledge@6 *dial@7
换药 | cardboardbed medievalbucket . *cab | *pic@7 *flag@6
打牌 | *seat *table *seat . assortedbottles | *pics@7 *hang^
给家里写信 | *seat paperstack . sleepingbaggreen | *pic@7 *ledge@6
""",
c12="""
哄睡 | *bed teddybearplush . *lamp | *pics@6 *hang^
玩具收好 | *cratel toycar bunnyplush . *seat | *ledge@7 *pic@7
机器人浇的花 | *plant medievalbucket . *plant | *pics@7 *dial@7
画在墙上的身高 | *seat *table . *plant | *pics@4 *pics@7 *pics@10
课本 | protectoratebooks/protectoratebooks2 *desk *seat . paperstack | chalkboard@6
空出来的一间 | *cratel *cratel . *lamp | *flag@6 *pic@7
""")
# 单独一段路换另一套：夜饭船底的旧货舱
OWN["hold"] = """
旧隔舱：封条还在 | *cratel metalbarrel2b . protectoratetoolbox/farmtools | wreckvent@6 *sign@7
有人在这儿过过夜 | sleepingbaggreen takeoutbag . *seat milkcarton | *pics@6 sfltea_coat@5
等着报废 | *div rollingcart . *crate | wreckscreen@6 vent@8
漏水接了一桶 | medievalbucket woodenbroom . *crate | wreckvent@7 pipes1^
记账的铅笔还在 | *table paperstack . woodstool | corkboard@6 *dial@7
旧摊布 | clothingrack *cratel . wickerbasket3 | *flag@6 vent@7
打翻的碗筷 | dishstackdirty burlapsack . *crate | *ledge@6
"""
TAGS["hold"] = "shop"
# 亲手摆的：(物件, 左边缘的格, 底边的格)。地上的写街面高度，墙上的写离街面几格
HAND = {}
CUBE = "monarch_deco_1"      # 看上去像缺图的方块，全部换掉
# 原有摆设换位置：(物件, 原来的 x, y, 新的 x, y[, 换成哪件])
MOVE = dict(sflking=[("sflx_c5_knight", 781, 125, 712, 122),       # 提线甲挂到城楼正中、王座上方
                    ("medievalmap", 810, 125, 773, 125)],        # 原来悬在升降道的箭头前
            sflmsmarket=[("sfld_market_desk1", 441, 73, 441, 73, "sfld_market_desk"), ("sfld_market_crate", 484, 75, 484, 75, "sfld_market_crate2")],
            sflmorningstar=[("sfld_dock_flag", 623, 33, 623, 35, "sfld_dock_pics1")])
HAND["sflking"] = [("sfld_c5_hang1", 703, "top"), ("sfld_c5_hang2", 724, "top")]      # 提线甲两侧各一盏灯，不然只剩轮廓
Y, L, F = 120, 96, 104      # 夜饭：夜市和绞盘房的街面，船底旧轨，旧隔舱
HAND["sflsupper"] = [
    # 夜市尽头，收摊前：左边是关了一半的小摊，汤锅旁在备料，取饭台右边是洗碗和还托盘的地方
    ("sfld_market_flag", 23, Y + 8), ("sfld_market_hang1", 28, "top"), ("sfld_market_shelf1", 22, Y), ("sfld_market_pics1", 33, Y + 9), ("sfld_market_div", 49, Y),
    ("woodstool", 72, Y), ("woodstool", 75, Y), ("tomatobasket", 92, Y), ("carrotbasket", 94, Y), ("ricebasket", 101, Y), ("kitchentools", 94, Y + 5),
    ("dishstackdirty", 111, Y), ("sfld_market_desk1", 113, Y), ("medievalbucket", 119, Y), ("dishstack", 121, Y), ("sfld_market_ledge", 119, Y + 4), ("woodenbroom", 125, Y),  ("sfld_market_hang", 88, "top"),
    # 绞盘房：宇航服旁边的换班柜；吊着的三只箱子底下要留空
    ("sfld_dock_sign", 268, Y + 10), ("sfld_dock_seat", 182, Y), ("rollingcart", 196, Y), ("garagetools", 196, Y + 7), ("fireextinguisher", 210, Y + 4), ("milkcarton", 209, Y), ("corkboard", 170, Y + 6),
    # 船底旧轨：检修机要来回跑，地上不放东西，只在墙上留下旧标记和通风口
    ("wreckvent", 156, L + 5), ("sfld_dock_pics2", 163, L + 5), ("corkboard", 170, L + 4), ("vent", 178, L + 6), ("sfld_dock_ledge1", 182, L + 4), ("fireextinguisher", 195, L + 4), ("wreckvent", 198, L + 7),
    # 旧隔舱：反抗军躲过一夜的走廊。打架的地方，只放矮的、不发光的
    ("officenoticeboard", 308, F + 5), ("sleepingbaggreen", 305, F), ("takeoutbag", 311, F), ("milkcarton", 313, F), ("medievalbucket", 325, F), ("sfld_dock_crate", 327, F), ("sfltea_shoes", 331, F),
    ("cardboardbed", 337, F), ("teddybearplush", 343, F), ("sfld_dock_pics", 339, F + 5), ("sfltea_coat", 343, F + 4), ("sfld_market_table", 348, F), ("woodstool", 354, F), ("paperstack", 356, F),
    ("dishstackdirty", 367, F), ("burlapsack", 369, F), ("woodenbroom", 377, F), ("wreckscreen", 374, F + 4), ("vent", 326, F + 5),
    # 佟婶这边：一只凳子，一壶水，等人来
    ("woodstool", 386, F), ("teapot1", 388, F)]
