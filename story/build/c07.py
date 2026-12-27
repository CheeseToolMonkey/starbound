"""第七章 大猿的影子；七族之危；间章二 起义之夜"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    C=("rebel","柯拉"); H=("hawk","雷恩·霍克"); Y=("yiluo","伊洛"); W=("wrench","扳手")
    quest("sfl2_j1","大猿的影子 · 微笑是义务","《群星志》：“该城市没有犯罪，没有垃圾，也没有笑话。游客须知第一条：请微笑。第二条：请不要笑出声。”\n\n第五份证词托付给了“被看着的人”。赤环的 VEP，也是从这座城市流出来的。","制服有点紧，袖口缝着别人的名字。监视器从你脸上扫过去，绿灯亮了一下。",H,
      [st("到 ^orange;舰桥^reset; 听霍克布置任务","c7_brief","sfl_hawk"),st("从船坞出发，前往 ^orange;大猿都市^reset;","c7_land","ms_launch"),st("在地下通道找到反抗军 ^orange;柯拉^reset;","c7_cora","ape_cora"),st("取得一套 ^orange;检查员制服^reset;","c7_suit","ape_suit")],1200)
    quest("sfl2_j2","大猿的影子 · 今日演讲","大猿每天中午发表演讲，三百年来从不缺席。没有人见过他本人。\n\n柯拉说，如果有一天中午没有演讲，这座城市会不知道该几点吃饭。","广播停了四秒钟。四秒钟里，整座城市第一次听见了自己的脚步声。",C,
      [st("潜入 ^orange;三座监视站^reset;，换掉录像","c7_cams",uids=[["c7_v1","ape_v1"],["c7_v2","ape_v2"],["c7_v3","ape_v3"]]),st("进入 ^orange;广播塔^reset;，改掉今天的演讲","c7_speech","ape_mic"),st("在塔顶会见 ^orange;演讲稿的主人^reset;","c7_vilga","ape_vilga")],900)
    quest("sfl2_j3","大猿的影子 · 零号","维尔嘉给了你一张通行证，没有说为什么。通行证上写着：“地下十九层，零号。”\n\n那里关着第一个喝下 VEP 的人。也有人说，那里关着大猿。","零号闭上眼睛的时候，全城的监视器同时关了。人们站在街上，不知道该看哪里，于是互相看。",C,
      [st("乘电梯下到 ^orange;地下十九层^reset;","c7_lab","ape_lift"),st("查清 ^orange;VEP 的来源^reset;","c7_vep","lab_vep"),st("击败 ^orange;零号^reset;","c7_boss","lab_core"),st("取出 ^orange;第五份证词^reset;","c7_test","lab_core"),st("回 ^orange;舰桥^reset; 向霍克汇报","c7_done","sfl_hawk")],1700)
    quest("sfl2_i2","千年间章 · 起义之夜","柯拉给了你一只旧怀表。表盖里嵌着一粒忆砂。\n\n三十年前的今天晚上，反抗军的第一次起义在这座城市开始，也在这座城市结束。^orange;今夜，你是带头的那个人。^reset;","官方的记录上写，那天晚上只有七个人走上街。怀表里一共刻着七个名字，都还看得清。",C,
      [st("在 ^orange;舰桥^reset; 打开怀表","i2_go","sfl_hawk"),st("敲开 ^orange;三扇门^reset;","i2_doors",uids=[["i2_a","rv_a"],["i2_b","rv_b"],["i2_c","rv_c"]]),st("走到 ^orange;广场^reset;","i2_square","rv_square"),st("留下 ^orange;一句话^reset;","i2_done","rv_square")],900)
    quest("sfl2_x2","七族之危","五份证词，五个种族。消息走漏了。静默教团说晨星号窃取神谕，赤环说晨星号煽动叛乱，领航会说晨星号欠钱。\n\n三支舰队正在合围。他们彼此憎恨，今天却排着同一个队形。","三支舰队各自回家，谁也没有承认自己来过。霍克在星图上画了一个圈，说，下次他们会是真的一起来。",H,
      [st("到 ^orange;舰桥^reset; 商量对策","x2_met","sfl_hawk"),st("选一条路，瓦解合围","x2_done",uids=[["x2_done","ms_launch","x2_force"],["x2_done","sfl_siya","x2_trade"],["x2_done","sfl_yiluo","x2_truth"]])],2200)
    R.hawk.append(({"flags":["m5_done"],"no":["c7_brief"],"node":"j1"},{
      "j1":n(["第五份，被看着的人。那只能是猿族的首都。我年轻的时候去过一次，外交访问，四天。我笑了四天，脸疼了一个月。","赤环的 VEP 配方就是从那里来的。那东西把普通士兵变成怪物，也让他们再也离不开它。"],o("怎么进城？","j1b")),
      "j1b":n("地下通道有个叫柯拉的，反抗军。找到她，换一套制服。没有制服也能走，只不过每个路口都会有人想请你去谈谈。",o("明白。"),set=["c7_brief"])}))
    R.hawk.append(({"flags":["c7_test"],"no":["c7_done"],"node":"j3"},{
      "j3":n(["演讲稿写到了今天？连你进城的时间都写了？","……<player>，那台机器不是在预测我们。它在给我们排练。"],o("可是它写错了一个字。","j3b")),
      "j3b":n("哪个字？",o("稿子上写的是，我会微笑。","j3c")),
      "j3c":n("（他愣了一下，然后笑出了声。整个舰桥的人都回过头来。）好。很好。去休息吧，柯拉在我这里留了样东西给你。",o("好。",set=["c7_done"]))}))
    R.hawk.append(({"flags":["c7_done"],"no":["i2_done"],"node":"i2"},{"i2":n(["就是这只怀表。她说，官方的记录把那天晚上写成了一行字，她想让你看看原来有多长。"],o("（打开怀表）",set=["i2_go"],warp=P+"sflrevolt"),o("等一下。"))}))
    R.hawk.append(({"flags":["i2_done"],"no":["x2_met"],"node":"x2"},{
      "x2":n(["三支舰队，三个方向，同一个队形。教团、赤环、领航会，上一次他们坐在同一张桌子边，桌子着火了。",["yiluo","他们收到了同一份情报，一个字都不差。发件人留空。"],"三个办法。第一，打穿他们。第二，嘶牙认识三支舰队的伙夫，伙夫都是要做生意的。第三，把那三份一模一样的情报，同时发给他们三个。"],o("打穿他们。（武力）",set=["x2_met","x2_force"]),o("去找嘶牙。（交易）",set=["x2_met","x2_trade"]),o("让他们看看彼此的信。（真相）",set=["x2_met","x2_truth"]))}))
    R.siya+=[({"flags":["x2_trade"],"no":["x2_done"],"node":"x2t"},{"x2t":n(["三个伙夫！嘶牙都认识！教团的伙夫三年没放过盐，赤环的伙夫只有罐头，领航会的伙夫，嗯，他只会摆盘。","嘶牙请他们吃饭。炖肉。告诉他们，明天还有。但是舰队要是打过来，锅就翻了。伙夫会告诉船长的。船长都听伙夫的。"],o("开饭。",set=["x2_done"]),o("等一下。"))})]
    R.yil+=[({"flags":["x2_truth"],"no":["x2_done"],"node":"x2r"},{"x2r":n(["三封信都在这里。给教团的叫“神谕”，给赤环的叫“军令”，给领航会的叫“行情”。除了抬头，完全一样。","我准备好了，三份一起，发给三位指挥官。他们会先生对方的气，然后，会生同一个人的气。"],o("发送。",set=["x2_done"]),o("等一下。"))})]
    talk("cora","rebel",[{"flags":["c7_boss"],"node":"z"},{"flags":["c7_vilga"],"node":"d"},{"flags":["c7_cams"],"node":"c"},{"flags":["c7_suit"],"node":"b"},{"flags":["c7_cora"],"node":"b0"},{"node":"a"}],
      a=n(["别笑。这里是地下，监视器照不到，可以不笑。","我是柯拉。反抗军第四十支队，也是唯一一支。前三十九支都是大猿自己成立的，用来抓人的。"],o("那我怎么知道你不是？","a2")),
      a2=n("你不知道。我也不知道你是不是。所以我们先一起干一票，谁跑了谁就是。上面的洗衣房里有检查员的制服，去拿一套。",o("成交。",set=["c7_cora"])),
      b0=n("洗衣房在通道东边的楼里。拿了就走，别等找零。"),
      b=n("合身。……看着让人想揍你，说明很合身。三座监视站，换掉录像带，让他们看昨天的街。昨天的街跟今天一模一样，谁也看不出来。"),
      c=n("录像都换好了！广播塔现在是瞎的。中午之前上去，那篇演讲稿就在话筒旁边。随便你改什么，哪怕只改一个字。"),
      d=n("你见到她了？维尔嘉？她没有开枪？……她以前是我们的人。第一次起义，是她姐姐带的头。"),
      z=n("监视器全黑了！你听，有人在街上笑！笑得真难听！太好了！"))
    note("ape_news","【今日新闻】\n\n“昨日无事发生。今日无事发生。^orange;明日无事发生。^reset;”")
    note("ape_rule","【微笑条例】\n\n“标准微笑：露出六颗牙齿，持续时间不少于 8 小时。\n哭泣须提前三个工作日申请。”")
    talk("ape_mic","none",[{"flags":["c7_speech"],"node":"z"},{"flags":["c7_cams"],"node":"a"},{"node":"no"}],
      no=n("（监视站的红灯还亮着。现在碰话筒，全城都会看见你。）"),
      a=n(["（话筒旁边放着今天的演讲稿。纸是温的，刚打印出来。）","“公民们。^orange;今天中午十二点零七分，一个名叫<player>的人会走进这间屋子，读到这一行，然后微笑。^reset;请不要惊慌，一切都在安排之中。”"],o("（撕掉，念：今天没有演讲。）","b"),o("（撕掉，念：请大家不用再笑了。）","b"),o("（撕掉，念：你们旁边的人叫什么名字？）","b")),
      b=n(["（你的声音从全城的喇叭里传出去。四秒钟，没有人动。）","（然后，街上有一个人停下来，转过头，看了看旁边的人。）"],o("（往塔顶走）",set=["c7_speech"])),
      z=n("（话筒还开着。能听见外面的风。）"))
    talk("vilga_ape","vilga",[{"flags":["c7_vilga"],"node":"z"},{"flags":["c7_speech"],"node":"a"},{"node":"no"}],
      no=n("（一个穿元帅制服的人背对着你站在窗前。现在过去，太早了。）",who="none"),
      a=n(["坐。椅子是空的，大猿三百年没有坐过了。他死了三百年了。","我知道你会来。演讲稿上写了。上面还写着，我会在十二点十一分朝你开枪。"],o("现在十二点十二分。","b")),
      b=n(["是啊。所以我很好奇。","我带赤环打了二十年仗，每一场都按稿子赢。我告诉自己，稿子是人写的，总有一天我会见到写稿子的人。去年我才知道，没有人。"],o("那你还打？","c")),
      c=n("一支军队停下来的时候，最容易摔倒的是最前面的人。……拿着。地下十九层。别告诉他是我让你来的。他是我姐姐的……算了。去吧。",o("（接过通行证）",set=["c7_vilga"])),
      z=n("还不走？我的枪里有子弹，我只是今天不想照着稿子来。"))
    note("lab_vep","【VEP 配方，原件】\n\n“成分：忆砂（提纯），先驱者神经引导液。\n^orange;效果：使对象能够接收指令，并以为是自己的念头。^reset;\n\n副作用：对象不再做梦。”","（配方右上角印着一个小小的天平。）",["hawk","忆砂提纯……所以它不是兴奋剂。是天线。"])
    note("lab_log","【零号观察记录】\n\n“第 1 天：对象自愿。对象说，他想替大家分担一点。\n第 40 天：对象能听见全城的广播。\n第 400 天：全城的广播都是他。”")
    talk("lab_core","prisoner",[{"flags":["c7_test"],"node":"z"},{"flags":["c7_boss"],"node":"a"},{"node":"no"}],
      no=n("（玻璃后面有什么东西在呼吸，和全城的喇叭同一个节奏。）",who="none"),
      a=n(["（影像里的人压低了声音，好像在躲什么人。）","第五份证词。猿族问我，为什么交给他们。我说，因为你们最懂什么叫被看着。","证词是：“^orange;被看着的人，和看着的人，被同一条线拴着。^reset;”它看我们的时候，我们也能看见它。线的另一头，有门。"],o("（收好第五份证词）",set=["c7_test","t_apex"])),
      z=n("（影像里的人把食指放在嘴唇上。）",who="none"))
    for k,t in (("a",["（门开了一条缝。）","“今天晚上？……我女儿刚睡着。你等我拿件外套。”"]),("b",["（门后面沉默了很久。）","“我不去。对不起。……你把这个带上，是热的。”（一袋土豆。）"]),("c",["（门没有开。门缝底下塞出来一张纸条。）","“我在三楼窗口替你们看着街。我不敢下去。我叫欧文。请记一下。”"])): note("rv_"+k,*t)
    talk("rv_square","none",[{"flags":["i2_done"],"node":"z"},{"flags":["i2_doors"],"node":"a"},{"node":"no"}],
      no=n("（广场很空。再去敲敲门吧。）"),
      a=n(["（广场上站着七个人。你数了两遍。你本来以为会有七千个。）",["vilga","姐姐，就我们几个吗？"],"（说话的孩子大约十岁，穿着大人的外套。探照灯正在转过来。）"],o("“七个就够开始了。”","b"),o("“维尔嘉，回家去。”","b"),o("“记住今天晚上谁在这里。”","b")),
      b=n(["（灯照到你脸上的时候，你没有笑。）","（怀表停在十一点五十二分。）"],o("（合上怀表）",set=["i2_square","i2_done"],warp=P+"sflmsbridge")),
      z=n("（怀表已经停了。）",o("（合上怀表）",warp=P+"sflmsbridge")))
    dest("大猿都市，微笑之城","sflape","c7_brief","c7_test"); link("sflape","sflapelab","ape_lift"); link("sflapelab","sflape","ark_home")
    dest("三方合围（舰战）",">x2f","x2_force","x2_done"); R.dests[-1]["nodes"]=copilot("x2f","sflseven","三支舰队正在合围。")
    R.battles+=["sflseven"]
APEC=dict(APEXY)
def maps(out,dump,world,sky):
    W,H=1900,470; s=Level("sflape","大猿都市",W,H,APEXY,707); m=s.m; Y=100; U=60
    s.land([(0,200),(20,Y),(W-20,Y),(W,200)],E_+"3","concrete",amp=0); s.levels=[Y]; s.pad(12,W-12,Y); T1=Y+70
    s.skyline(14,W-14,Y,200,340,[E_+"16",E_+"9",E_+"22"],[E_+"28",O_+"13",E_+"20"],lit=.3)
    kw=dict(styles=[APEXY,DARK,TITAN],props=["mi:metroBench","mi:tallSign_1","xt:deco_1","xt:deco_2","xp:deco_22","xs:light_1"],widths=(30,54),fh=(10,12),gap=(8,14))
    s.street_rooms(90,560,Y,["bunk","office","redoffice","mess","laundry","class","bunk|bunk"],floors=(4,8),keep=((300,340),),**kw); s.street_rooms(620,1180,Y,["office","server","redoffice","control","barracks","clinic"],floors=(5,9),keep=((880,930),),**kw); s.street_rooms(1500,1860,Y,["office","lab","redwork","bunk","store"],floors=(4,8),keep=((1660,1700),),**kw)
    for x,y in((240,190),(480,240),(820,220),(1010,260),(1130,200),(1640,210),(1800,250)): s.billboard(x,y,64,36,["mi:mapHologram","xp:deco_22"],E_+"7",E_+"20")
    # metro below: the resistance
    m.air(120,Y-46,560,30,E_+"9"); m.rect(120,Y-47,560,1,E_+"3"); s.shaft(330-22,Y-46,Y,()); s.furnish(140,300,Y-46,18,"bunk"); s.furnish(360,470,Y-46,18,"scrap"); s.furnish(500,660,Y-46,18,"arms")
    # the broadcast tower: a palace of the great ape
    BX=1230; s.house(BX,Y,60,["redoffice"]*2+["server","control"]*3,14,APEXY,"step"); s.house(BX+190-20,Y,60,["redoffice"]*2+["control","server"]*3,14,APEXY,"step"); m.rect(BX+62,Y,106,150,E_+"9","bg"); s.pillars(BX+84,BX+168,Y,Y+146,60,7); TP=Y+150; m.rect(BX+56,TP-6,120,6,APEXY["shell"]); m.rect(BX+56,TP-1,120,1,E_+"3"); s.shaft(BX+104,Y,TP,())
    s.furnish(BX+64,BX+100,TP,16,"control"); m.rect(BX+60,TP,112,34,E_+"9","bg"); m.rect(BX+56,TP+34,120,5,APEXY["shell"]); [m.rect(x,TP+8,10,16,E_+"28","bg") for x in range(BX+70,BX+165,18)]
    m.start(66,Y+1); s.log(54,Y,"ark_home","home_beacon","sflbeacon"); s.who("rebel",440,Y-46,"ape_cora","cora"); s.log(320,Y,"ape_news","ape_news","sflstele"); s.log(900,Y,"ape_rule","ape_rule","sflstele")
    s.thing("sfllocker",600,Y,"ape_suit",need=["c7_cora"],needText=[["none","洗衣房的柜子，锁着。里面挂着一排一模一样的制服。"]],flag="c7_suit",doneFlag="c7_suit",radio=[["none","制服穿好了。袖口缝着一个陌生人的名字。"],["rebel","现在你是检查员了。走路的时候，请看起来很失望。"]])
    for i,(x,t) in enumerate(((720,"昨天的街，换进去了。画面上的每个人都在同样的位置，同样地笑着。"),(1130,"第二盘。监视员从你身边走过，敬了个礼，什么也没看出来。"),(1560,"第三盘。红灯灭了。整座城市现在看的都是昨天。"))): s.thing("sflsocket",x,Y,"ape_v%d"%(i+1),need=["c7_suit"],needText=[["rebel","没有制服别碰那个！警报会响到下个礼拜！"]],flag="c7_v%d"%(i+1),doneFlag="c7_v%d"%(i+1),radio=[["none",t]])
    s.on("cams",{"flags":["c7_v1","c7_v2","c7_v3"],"no":["c7_cams"]},{"flag":"c7_cams"},{"delay":2,"radio":[["rebel","全瞎了！去广播塔，快到中午了！"]]})
    s.log(BX+82,TP,"ape_mic","ape_mic","sflconsole"); s.who("vilga",BX+158,TP,"ape_vilga","vilga_ape"); s.thing("sflhatch",1680,Y,"ape_lift",reuse=True,need=["c7_vilga"],needText=[["none","电梯需要元帅签发的通行证。"]],flag="c7_lab",warp=P+"sflapelab")
    AL=[["enemy","公民！你的微笑只有五颗牙齿！请跟我们走一趟！"]]
    for i,(x,k,c) in enumerate(((560,"minis",3),(780,"minis",3),(1050,"mini",2),(1200,"minis",4),(1530,"mini",3))): s.fight("g%d"%i,(x-70,Y,x-30,Y+16),F(k,"g%d"%i,[x,Y+3],c),*([{"radio":AL}] if i==0 else []),no=["c7_suit"])
    s.fight("t1",(1600,Y,1640,Y+16),F("mini","t1",[1700,Y+3],3),{"radio":[["enemy","演讲不对！检查员也不对！全城戒严！"]]},flags=["c7_speech"])
    s.first=[["none","每一块屏幕上都是同一张微笑的脸。街道干净得能照出人影，人影也都在微笑。"],["hawk","地下通道在西边第一个路口。下去之前，记得笑。"]]
    s.crowds([("villager",["apex"]),("villager",["apex","human"])],70,["今天很好。昨天很好。明天很好。","请微笑，公民。监视器在看。","我申请了星期四下午哭泣，批准了二十分钟。","大猿爱你。请排队。","嘘。……我是说，今天很好！","演讲快开始了，我把水杯都摆好了。","你的牙齿露得不够多。我是为你好。"])
    s.out(out,dump,world,sky,"/parallax/surface/scorchedcity.parallax",150,((50,20,30),(170,60,50)),"/music/Six-Umbrellas-Metropolis.ogg",ambient=.65,lights="cool",step=42,surface=90)
    # ---------------- nineteen floors down
    W,H=1100,330; s=Level("sflapelab","地下十九层",W,H,WHITE,708); m=s.m; Y=50; s.hull(Y,300,ribs=110); s.levels=[Y]; T1=Y+90; s.terrace(14,560,T1,9); s.shaft(580,Y,T1,())
    kw=dict(styles=[WHITE,TITAN,APEXY],props=["xs:chair_1","xs:deco_1","sflcell","sfllocker","or:server_2"],widths=(36,60),fh=(12,14),gap=(10,18),roofs=("flat",))
    s.street_rooms(80,550,T1,["lab","clinic","server","office","lab|clinic","control"],floors=(3,5),**kw); s.street_rooms(60,540,Y,["lab","alchem","clinic|lab","store","server"],floors=(3,4),**kw); m.start(44,T1+1); s.log(30,T1,"ark_home","home_beacon","sflbeacon"); s.log(300,T1,"lab_log","lab_log"); s.log(330,Y,"lab_vep","lab_vep","sflstele",flag="c7_vep")
    x0,x1=640,1070; m.air(x0,Y,x1-x0,130,E_+"9"); s.pillars(x0+30,x1,Y,Y+128,72,8); [s.mid("sflcell",x,Y,force=True) for x in range(x0+60,x1-40,60)]; [m.rect(x-14,Y+40,28,34,E_+"28","bg") for x in range(x0+66,x1-30,72)]; s.log(1040,Y,"lab_core","lab_core","sflconsole"); s.mid("sflreactor",860,Y,force=True)
    s.fight("a",(130,T1,170,T1+12),F("mini","a",[220,T1+3],3)); s.fight("b",(400,T1,440,T1+12),F("minis","b",[480,T1+3],4),{"radio":[["enemy","访客须知第十九条：没有访客。"]]}); s.fight("c",(440,Y,480,Y+12),F("tech","c",[400,Y+3],2),F("techm","c",[380,Y+3])); s.fight("d",(200,Y,240,Y+12),F("mini","d",[150,Y+3],3))
    s.boss("c7_boss",["c7_vep"],(x0+40,Y,x1-40,Y+50),B("sfltitan_speaker","boss",[880,Y+40]),[["none","全城的喇叭同时吸了一口气。“公民。你没有，微笑。”"],["rebel","那是大猿的声音！三百年的演讲，都是他！"]],[["none","“谢谢，”那个声音很轻地说，“今天，没有演讲了。”"]],"击败零号",win=[{"money":1400}])
    s.first=[["none","电梯门开了。这里的灯是白的，墙是白的，连声音都是白的。"]]
    s.out(out,dump,world,sky,"/parallax/sfl/inacademy.parallax",170,((40,50,60),(120,140,150)),"/music/electromadness.ogg",ambient=.6,lights="cool",step=28)
    # ---------------- the night of the rising
    W,H=1000,330; s=Level("sflrevolt","起义之夜",W,H,APEXY,709); m=s.m; Y=70; s.land([(0,180),(20,Y),(W-20,Y),(W,180)],E_+"3","concrete",amp=0); s.levels=[Y]; s.pad(12,W-12,Y); s.skyline(14,W-14,Y,110,220,[E_+"16",E_+"9"],[E_+"20",E_+"28"],lit=.15)
    s.street_rooms(70,700,Y,["bunk","mess","bunk|bunk","laundry","class","kitchen"],floors=(3,6),styles=[APEXY,BRICK,DARK],props=["xs:light_1","mi:metroBench"],widths=(30,50),fh=(10,11),gap=(12,20),roofs=("flat",),keep=((170,186),(360,376),(560,576)))
    m.start(40,Y+1); s.log(28,Y,"ark_home","mem_leave","sflbeacon"); [s.log(x,Y,u,u,"sflterminal",flag="i2_"+u[-1]) for x,u in((176,"rv_a"),(366,"rv_b"),(566,"rv_c"))]; s.on("dr",{"flags":["i2_a","i2_b","i2_c"],"no":["i2_doors"]},{"flag":"i2_doors"},{"delay":1.5,"radio":[["none","十一点四十分。该去广场了。"]]})
    s.mid("sflstatue",860,Y,force=True); s.log(840,Y,"rv_square","rv_square","sflstele"); [s.folk(790+i*13,Y,"sflrevoltr0","apex") for i in range(7) if i!=4]; s.mobs.append(("sflrevoltr0","villager",["我来了。就我一个人来了。","我带了灯。","手别抖。……是我的手。"]))
    s.enter("i2",(780,Y,820,Y+14),{"flag":"i2_square"},{"shake":[3,1]},flags=["i2_doors"]); s.fight("p1",(260,Y,300,Y+12),F("minis","p1",[330,Y+3],2),{"radio":[["enemy","宵禁！谁在那里！"]]}); s.fight("p2",(460,Y,500,Y+12),F("minis","p2",[540,Y+3],3))
    s.first=[["none","你的手上有机油，袖子短了一截。怀表是新的，指针指着十一点。"],["vilga","姐姐，等等我！"]]
    s.out(out,dump,world,sky,"/parallax/surface/scorchedcity.parallax",105,((20,20,45),(90,40,60)),"/music/time-will-show.ogg",ambient=.6,lights="cool",step=34,surface=60)
    import battles; from c02 import space,g; Y=208
    c=battles.arena(out,"seven",71,[(800,-30,"destroyer",dict(cut=(0,.75),scale=1.6)),(1700,296,"dread",dict(cut=(0,.5),scale=.8,red=True)),(2500,300,"destroyer",dict(cut=(.2,1),scale=1.6))],"x2_done",P+"sflmorningstar","返回船坞",[
      {"objective":"冲向合围圈","radio":[["hawk","三支舰队，一支我们。先打教团，他们祈祷的时候不开炮。"]],"until":{"type":"reach","at":[340,Y],"within":14},"spawn":[g("morningstar",1,delay=.5,near=[-180,74],nearGoal=[-120,74],friendly=True,params={"invulnerable":True,"facing":1,"cruiseSpeed":20})]},
      {"objective":"静默教团的截击机群","radio":[["enemy","窃取神谕者，归还你的声音。"]],"spawn":[g("fighter",9,delay=2),g("fighter",9,delay=9,afterKills=5,side=-1),g("gunboat",2,delay=14)],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"领航会的护航舰","radio":[["guild","我们只是来收账的。请把船停好。"]],"spawn":[g("gunboat",5,delay=2),g("mine",12,at=[1200,Y],jitter=[110,50]),g("destroyer",1,ahead=150,spread=8,delay=12)],"until":{"type":"kill"},"start":[860,Y]},
      {"objective":"赤环主力：无畏舰","radio":[["vilga","……按稿子，这一仗你会输。打给我看。"]],"spawn":[g("destroyer",1,ahead=150,spread=8,delay=2),g("fighter",7,delay=10),g("dread",1,ahead=170,spread=4,params={"hpFactor":0.25},delay=20)],"until":{"type":"kill"},"start":[1400,Y]}],
      [["vilga","稿子又错了。撤。"],["hawk","他们退了！三支都退了！谁去给伙夫们放个假！"]])
    space(world,sky,"seven",c,(170,80,90))
