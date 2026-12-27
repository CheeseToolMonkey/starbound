"""第二章 沉睡的方舟；间章一 审判日；断航之危"""
from chap import *
from ms import *
from battles import g
P="InstanceWorld:"
def texts():
    H=("hawk","雷恩·霍克"); Y=("yiluo","伊洛"); W=("wrench","扳手"); RF=("refugee","阿娣"); E=("envoy","珀西瓦")
    quest("sfl2_d1","沉睡的方舟 · 三万张床","《群星志》：“晨星号全长十一公里。直到第二次白沙之战以后，才有人想起来问，剩下的那九公里里住着谁。”\n\n灰垩之战把三万名难民送到了船坞门口。亮着灯的城区住不下，只能打开封了四十年的^orange;沉睡甲板^reset;。","供电恢复了一层。四十年没亮过的灯管闪了几下，像是有人刚睡醒，在找眼镜。",H,
      [st("到 ^orange;舰桥^reset; 见霍克","c2_call","sfl_hawk"),st("到 ^orange;船坞^reset; 的发射台，选择“晨星号深层”","c2_land","ms_launch"),st("和难民代表 ^orange;阿娣^reset; 谈谈","c2_adi","deck_adi"),st("合上三处 ^orange;供电闸^reset;","c2_power",uids=[["c2_pw1","deck_pw1"],["c2_pw2","deck_pw2"],["c2_pw3","deck_pw3"]])],900,rewards=[("salve",4)])
    quest("sfl2_d2","沉睡的方舟 · 引擎的低语","下层甲板里有人。他们在这里住了四十年，把引擎的低语当成神谕，墙上写满了日期。\n\n有一个日期是今天。","守夜人散成一地细碎的紫色晶体。他的本子留在台子上，翻开的那一页写着你的名字，墨水是四十年前的。",RF,
      [st("读一读墙边的 ^orange;航行日志^reset;","c2_logs",uids=[["c2_lg1","deck_lg1"],["c2_lg2","deck_lg2"],["c2_lg3","deck_lg3"]]),st("到 ^orange;低语礼堂^reset; 见守夜人","c2_talk","deck_watch"),st("击败 ^orange;守夜人^reset;","c2_boss","deck_book"),st("看看 ^orange;守夜人的本子^reset;","c2_book","deck_book")],1200,rewards=[("sfl_tkt",1)] if 0 else ())
    quest("sfl2_d3","沉睡的方舟 · 船坞保卫战","供电恢复的那一刻，晨星号的信号亮了四十倍。拾荒舰队闻着味道来了。","掠夺者丢下七艘残骸跑了。船坞的人在残骸上刷了一行字：“欢迎参观，请勿触摸。”",W,
      [st("到 ^orange;船坞^reset; 发射台，迎战掠夺者舰队","c2_dock","ms_launch"),st("向 ^orange;霍克^reset; 汇报","c2_done","sfl_hawk")],1500)
    quest("sfl2_m1","往事 · 地球的最后一天","霍克喝了半杯茶，把另外半杯推到你面前。\n\n^orange;“你翻到日志里我签的那个名字了。坐下。我只讲一遍。”^reset;","霍克把杯子洗干净，放回架子上原来的位置，和另外两只并排。那两只从来没有人用过。",H,
      [st("在 ^orange;舰桥^reset; 听霍克讲那一天","m1_go","sfl_hawk"),st("沿着街道跑到 ^orange;发射塔^reset;","m1_run","mem1_door"),st("替霍克做出 ^orange;那个决定^reset;","m1_done","mem1_door")],800)
    quest("sfl2_i1","千年间章 · 审判日","伊洛把灰垩的石碑拓片铺满了一整张桌子。拼起来以后，它不是碑文，是一份法庭记录，缺了最后一行。\n\n一万两千年前，写下它的人是一名书记员。^orange;今天，那个人是你。^reset;","你合上记录。桌上的拓片里多了一行字，伊洛发誓说，刚才那里是空的。",Y,
      [st("在 ^orange;档案馆^reset; 的星图厅触摸拓片","i1_go","ms_table"),st("旁听审判，走到 ^orange;被告^reset; 面前","i1_hear","trial_prisoner"),st("在 ^orange;书记台^reset; 写下最后一行","i1_done","trial_desk")],800)
    quest("sfl2_x1","断航之危","领航会宣布，从今天起不再向晨星号出售忆砂。没有忆砂，领航员就看不见路，十一公里长的方舟只能停在原地。\n\n特使^orange;珀西瓦^reset;在档案馆等你，他带来了一份合同，和一支舰队。","十一公里长的船重新动了起来。没有人欢呼，大家只是都扶了一下桌子。",E,
      [st("到 ^orange;档案馆^reset; 见领航会特使","x1_met","sfl_envoy"),st("选一条路，解除封锁","x1_done",uids=[["x1_done","ms_launch","x1_force"],["x1_done","ms_table","x1_trade"],["x1_done","ms_sealterm","x1_truth"]])],2000)
    # --- Hawk
    R.hawk.append(({"flags":["c1_done"],"no":["c2_call"],"node":"h2"},{
      "h2":n(["灰垩守住了，可是灰垩上的人没地方住了。三万人，现在就在船坞外面的运输船里，一个挨一个坐着。","亮灯的城区只有两公里。再往下，有九公里我们从来没打开过。"],o("为什么一直没打开？","h2b"),o("我去把它打开。","h2c")),
      "h2b":n("四十年前这艘船下水的时候，下层有一批维护船员没有上来。通讯断了，闸门是从里面焊死的。当时我还是个孩子。大人们说，他们睡着了。",o("我去叫醒他们。","h2c")),
      "h2c":n("难民里有个人叫阿娣，胆子很大，她已经带着第一批人在七号闸门底下扎营了。从船坞的发射台下去。带上灯。",o("出发。"),set=["c2_call"])}))
    R.hawk.append(({"flags":["c2_dock"],"no":["c2_done"],"node":"h2d"},{
      "h2d":n(["三万张床，今天晚上都有人睡了。居住区的面包店从下午起就没关过门。","还有这个。扳手把守夜人的本子交给我了。上面有你的名字，也有我的。"],o("你的名字？","h2e")),
      "h2e":n(["“第一千零四十页：男孩雷恩，在地球的最后一天，会关上一扇门。”","写这一页的时候我七岁。"],o("那扇门是真的吗？","h2f")),
      "h2f":n("……你先去休息。等我泡好茶，再来找我。",o("好。"),set=["c2_done"])}))
    R.hawk.append(({"flags":["c2_done"],"no":["m1_done"],"node":"m1a"},{
      "m1a":n(["坐。茶是假的，水是循环的，杯子是真的，从地球带出来的。","那天早上七点零九分，我收到一条没有署名的消息：“今天。带上能带的人。别回头。”我有一座发射塔，一艘能装四千人的船，和三个小时。"],o("你相信了？","m1b")),
      "m1b":n("我没有时间不相信。你闭上眼睛，把那天早上想成你的。",o("（闭上眼睛）",set=["m1_go"],warp=P+"sflmemone"),o("改天再听。"))}))
    # --- the briefing in the archive for the trial
    R.table.append(({"flags":["m1_done"],"no":["i1_done"],"node":"i1"},{
      "i1":n(["这些拓片我拼了十九天。它在讲一场审判。被告是一位律算师，他算出帝国会倒下，然后是一万两千年的长夜。法庭判他扰乱人心。",["saimi","纸上有忆砂。你碰一下，就会变成当时写字的那个人。时间不会很久，大概是一盏茶。"]],o("（把手放上去）",set=["i1_go"],warp=P+"sfltrial"),o("让我准备一下。"))}))
    R.table.append(({"flags":["x1_trade"],"no":["x1_done"],"node":"x1t"},{
      "x1t":n(["我已经和涸泉通过话了。砂民可以把自己采的忆砂直接给我们，条件只有一个：晨星号的净水机，分他们一半的水。",["saimi","一半的水，换一船的路。我觉得这是我听过最便宜的买卖。"]],o("成交。",set=["x1_done"]),o("我再想想。"))}))
    talk("ms_sealed","yiluo",[{"flags":["x1_done"],"node":"z"},{"flags":["x1_truth"],"node":"a"},{"node":"z0"}],
      z0=n("【舱段隔离中】\n\n先驱者内室。\n状态：从里面锁上了。上锁时间：晨星号下水之前四千年。",who="none"),z=n("（终端上是十二口钟的航图。内室的门还是锁着，里面的灯亮着。）",who="none"),
      a=n(["这台终端连着先驱者留下的航标。所有的路，本来就写在上面，根本不需要忆砂。领航会知道，他们瞒了三百年。","按下去，每一艘船都会收到完整的航图。领航会的生意，今天就结束了。"],o("（发送）",set=["x1_done"]),o("再等等。")))
    talk("envoy","envoy",[{"flags":["x1_done"],"node":"end"},{"flags":["x1_met"],"node":"wait"},{"flags":["i1_done"],"node":"a"},{"node":"early"}],
      early=n("珀西瓦，领航会特使。我来得早了一点。对领航员来说，早到是一种礼貌，也是一种炫耀。"),
      a=n(["又见面了。啊，抱歉，对你来说是第一次。","合同很简单：晨星号今后只走领航会批准的航线。作为交换，我们不让你们在黑暗里饿死。外面的六艘护航舰只是装饰，请不要介意它们的炮口。"],o("我们可以冲过去。","f"),o("砂民手里也有忆砂。","t"),o("你们卖的东西，本来就是免费的吧。","r"),set=["x1_met"]),
      f=n("那会很吵。我个人不喜欢吵。请便，发射台在船坞。",o("就这么办。（武力）",set=["x1_force"]),o("等等，换个办法。","a")),
      t=n("砂民？他们连水都没有。……哦。你们有水。真讨厌，我怎么没想到。",o("就这么办。（交易）",set=["x1_trade"]),o("等等，换个办法。","a")),
      r=n(["……这句话，你从哪里听来的？","那台终端就在楼下，对吧。如果我是你，我会按下去。当然我不是你，我有养老金。"],o("就这么办。（真相）",set=["x1_truth"]),o("等等，换个办法。","a")),
      wait=n("我不着急。急的是你们的蓄电池。"),end=n("路通了。会长会很生气。我打算在她消气之前，一直待在你们的夜市里。"))
    # --- deck
    talk("adi","refugee",[{"flags":["c2_boss"],"node":"z"},{"flags":["c2_power"],"node":"c"},{"flags":["c2_adi"],"node":"b"},{"node":"a"}],
      a=n(["别踩那根线，那是我们的晾衣绳，也是我们的边境。","我是阿娣。我在灰垩种了十五年的瓜，瓜和灰垩都没了，我还在。这底下有人，夜里会唱歌。不是坏人的那种唱法，是忘了怎么停的那种。"],o("他们伤人吗？","a2"),o("我需要让这里通电。","a3")),
      a2=n("第一天晚上走丢了两个孩子。第二天早上，两个孩子都回来了，口袋里装满了罐头，谁也不肯说罐头是谁给的。所以我不知道。",o("我需要让这里通电。","a3")),
      a3=n("供电闸有三处：上街、农场，还有下街尽头。下面有拾荒的混进来了，他们可不唱歌，他们开枪。",o("我去合闸。",set=["c2_adi"])),
      b=n("灯亮一盏，我就搬一家人进去。你别管搬家的事，你管灯。"),
      c=n("亮了，全亮了！孩子们在数灯管。……墙上那些字，你看见了吗？每条走廊都有，写的都是日子。最后一个日子是今天。"),
      z=n("第一批瓜种下去了，就在他以前唱歌的地方。阿娣的规矩：不管底下以前发生过什么，先种瓜。"))
    note("deck_lg1","【维护日志】 下水后第 3 天\n\n通讯断了。上面的人以为我们在下面，我们以为上面的人会下来。\n\n我们决定先睡一觉。")
    note("deck_lg2","【维护日志】 下水后第 412 天\n\n引擎在说话。只有埃德蒙听得懂。他每天早上念给我们听：谁会生病，谁会结婚，哪根管子会裂。\n\n一次都没有错过。","我们不需要上去了。上面的人不知道明天会发生什么，多可怜。")
    note("deck_lg3","【维护日志】 下水后第 9000 天\n\n埃德蒙说，第 14611 天，会有一个人从七号闸门下来，手里提着灯。\n\n他把那个人的名字写在了墙上。","（墙上写着：^orange;<player>^reset;。）")
    talk("watch","watcher",[{"flags":["c2_boss"],"node":"z"},{"flags":["c2_logs","c2_power"],"node":"a"},{"node":"no"}],
      no=n("你来早了。书上写着，你是在读完三篇日志、点亮三盏灯以后，才走到这里的。请按顺序来。"),
      a=n(["<player>。你迟到了四分钟。不，是我的表快。","我替他们守了四十年的夜。它说话，我就记下来。它说会有三万个人搬进来，说灯会亮，说你会站在这里问我一个问题。"],o("“它”是谁？","b"),o("你可以带他们上去。","c")),
      b=n("引擎。钟。我不知道它的名字，它没有写过自己的名字。这是它唯一不肯告诉我的事。",o("你可以带他们上去。","c")),
      c=n(["上去？上面没有人知道明天。","书上的最后一页写着，我今天会死，死在你手里。我花了四十年，想找一种不照着它做的办法。","……我没有找到。请你原谅我。它要出来了。"],o("（拔出武器）",set=["c2_talk"])),
      z=n("（长椅上只剩一件空袍子。）",who="none"))
    note("deck_book","【守夜人的本子，最后一页】\n\n“第 14611 天。<player>来了。\n我今天没有念给大家听。我告诉他们，今天的那一页是空白的。\n他们很害怕，但是都笑了。”","（在那下面，有另一种笔迹。字很工整，像是印上去的。）\n\n“^orange;此人不在记录之内。重新计算。^reset;”")
    # --- the last day of Earth
    talk("mem1","none",[{"flags":["m1_done"],"node":"z"},{"flags":["m1_run"],"node":"a"},{"node":"a"}],
      a=n(["（舱门的开关在你手里。船里站着三千九百六十二个人。坡道上还有一百多个，正在跑。）","（天空从正中间裂开了。通讯器里有人在喊：还有四十秒。）",["hawk","我妻子在坡道上。她抱着别人的孩子，所以跑得很慢。"]],o("再等十秒。","b"),o("关门。","c")),
      b=n(["（你等了十秒。又进来十九个人。她离门还有三十步。她停下来，把孩子往前一推，朝你摇了摇头。）",["hawk","我等过这十秒。每个听故事的人都会等。门还是关上了。"]],o("（关门）","c")),
      c=n(["（门关上的声音很轻。你以为它会更响一点。）",["hawk","后来我查过那条消息是谁发的。没有发件人。但是发送的时间，是地球毁灭之后三个小时。","hawk"][:2],["hawk","好了，故事讲完了。去吧，杯子我来洗。"]],o("（睁开眼睛）",set=["m1_run","m1_done"],warp=P+"sflmsbridge")),
      z=n("（记忆到这里就结束了。）",o("（睁开眼睛）",warp=P+"sflmsbridge")))
    # --- the trial
    talk("tr_judge","judge",[{"node":"a"}],a=n(["书记员，你迟到了。坐下，把笔蘸满。","本庭今日审理：律算师，姓名从略。罪名是算出了不该算的数。"],o("他算出了什么？","b"),o("（坐下）")),b=n("他算出我们会倒下。更糟的是，他算对了，还告诉了厨师、门卫和三个小学生。恐慌从厨房开始蔓延。",o("（坐下）")))
    talk("tr_gen","none",[{"node":"a"}],a=n(["（一位没有戴勋章的将军靠在柱子上。他看起来是全场唯一站着睡觉的人。）","“你写字的手别抖。他们判不了未来有罪，所以判了报信的人。等我打完这一仗，我去把他接出来。”","（记录显示：将军在七天之后战死。）"]))
    talk("prisoner","prisoner",[{"flags":["i1_done"],"node":"z"},{"node":"a"}],
      a=n(["你是写字的那个人？太好了。我说，你写。放心，都是些小事。","长夜有一万两千年。如果没有人动手脚，这是定数。但是律算有三个漏洞，我没有告诉法官，因为他没有问。"],o("哪三个漏洞？","b")),
      b=n(["第一，它算不准一个人。它只会算一大群。","第二，如果大家都知道了预言，预言就会变。","第三，没有写下来的事，它看不见。"],o("那我写下来，岂不是帮了它？","c")),
      c=n(["所以请你写错一点。","我把真正的答案拆成了七份，托七位不识字的朋友带走了。他们会讲给孩子听，当作睡前故事。七代人以后，会有一个不在任何账本上的人，把它们收齐。","……你长得就很不像在账本上的人。"],o("（回到书记台）",set=["i1_hear"])),
      z=n("（他在用手指敲桌子，敲的是一首儿歌。）"))
    talk("tr_desk","none",[{"flags":["i1_done"],"node":"z"},{"flags":["i1_hear"],"node":"a"},{"node":"no"}],
      no=n("（记录还没写完。先去听听被告说了什么。）"),
      a=n("（记录只剩最后一行。写什么，后人就会看见什么。）",o("“被告承认全部罪行。”","b1"),o("“被告请求把椅子还给厨师。”","b2"),o("（什么也不写，留一行空白。）","b3")),
      b1=n("（法官很满意。被告朝你眨了一下眼：你写错了，写得很好。）",o("（放下笔）",set=["i1_done","i1_guilty"],warp=P+"sflmsarchive")),
      b2=n("（法官皱着眉读了三遍，没找出哪里不对。被告笑出了声。）",o("（放下笔）",set=["i1_done","i1_chair"],warp=P+"sflmsarchive")),
      b3=n("（一万两千年以后，一位叫伊洛的学者会为这一行空白失眠十九个晚上。）",o("（放下笔）",set=["i1_done","i1_blank"],warp=P+"sflmsarchive")),
      z=n("（墨水已经干了。）",o("（离开）",warp=P+"sflmsarchive")))
    dest("晨星号深层，沉睡甲板","sfldeck","c2_call","c2_book"); dest("迎战掠夺者舰队（舰战）",">defend","c2_book","c2_dock"); dest("冲破领航会封锁（舰战）",">block","x1_force","x1_done")
    R.dests[-2]["nodes"]=copilot("defend","sfldefend","掠夺者舰队正在逼近船坞。"); R.dests[-1]["nodes"]=copilot("block","sflblock","六艘护航舰，外加一座航标炮台。"); R.battles+=["sfldefend","sflblock"]
WRECKD=dict(RUST,plat=RUST["plat"])
def maps(out,dump,world,sky):
    # ---------------- the sleeping decks
    W,H=1500,430; s=Level("sfldeck","晨星号深层",W,H,WRECKD,202); m=s.m; Y=40; s.hull(Y,400,ribs=150); s.levels=[Y]; T3,T2,T1=Y+84,Y+168,Y+252
    for y in(T1,T2,T3): s.terrace(14,W-14,y,10)
    s.shaft(1420,T2,T1); s.shaft(60,T3,T2); s.shaft(1420,Y,T3)
    pool=["bunk","scrap","kitchen","store","laundry","cargo","home","work"]; kw=dict(styles=[RUST,TITAN,WOOD],props=["xs:deco_1" if 0 else "wo:container_12","sb:storage_10","wo:deco_17","mi:yellowScaffold","xp:deco_8"],roofs=("flat",),widths=(34,58),fh=(11,13),gap=(6,14))
    # camp of the refugees at gate seven
    s.block(20,T1,150,40); m.start(40,T1+1); s.who("refugee",112,T1,"deck_adi","adi"); s.log(28,T1,"ark_home","home_beacon","sflbeacon"); s.scatter(60,104,T1,["mi:metroBench","gi:deco_2","sb:storage_10","mi:tallOutpostCrate"],.9); s.tower(124,T1,44,["bunk","kitchen","bunk|mess"],11,CREAM)
    s.street_rooms(190,1400,T1,pool,floors=(3,6),**kw)
    s.street_rooms(100,1400,T2,["farm" if 0 else "green","kitchen","store","sealab","bunk","alchem","cargo"],floors=(3,5),**dict(kw,styles=[LEAF,BARN,RUST]))
    s.street_rooms(100,1400,T3,pool+["records","arcade","office"],floors=(3,5),**dict(kw,styles=[RUST,SLATE,DARK]))
    # the whispering hall
    s.s=dict(RUST); x0,x1=300,1010; m.air(x0,Y,x1-x0,72,"hephaestus_tile2"); 
    for x in range(x0,x1+1,71): m.rect(x-3,Y,7,72,NE_+"3","bg"); m.rect(x,Y,1,72,WO_+"13","bg")
    for x in(480,820): s.mid("sflreactor",x,Y,force=True); s.ring(x,Y+35,34,44,NE_+"7")
    s.scatter(320,440,Y,["ha:chair_3","sb:storage_10"],.6); s.thing("sflurn",650,Y,"deck_book",reuse=True,dialog="deck_book",need=["c2_boss"],flag="c2_book",needText=[["none","（本子合着。它的主人还站在旁边。）"]]); s.who("watcher",640,Y,"deck_watch","watch")
    s.street_rooms(30,290,Y,pool,floors=(3,5),**kw); s.street_rooms(1030,1400,Y,["crypt","bunk","store","chapel","server"],floors=(3,5),**kw)
    for i,(x,y) in enumerate(((760,T1),(700,T2),(1200,T3))): s.thing("sflsocket",x,y,"deck_pw%d"%(i+1),flag="c2_pw%d"%(i+1),doneFlag="c2_pw%d"%(i+1),radio=[["wrench",("第一处供电恢复。灯管已经四十年没有工作了，请给它们一点掌声。","第二处。农场的水泵醒了，它在咳嗽。","第三处。全部恢复。补充：现在整个星区都能看见我们。")[i]]])
    for i,(x,y) in enumerate(((1180,T1),(330,T2),(820,T3))): s.log(x,y,"deck_lg%d"%(i+1),"deck_lg%d"%(i+1),flag="c2_lg%d"%(i+1))
    s.first=[["none","七号闸门在你身后合上。这里的空气有四十年没有被人呼吸过，闻起来像一本受潮的字典。"],["refugee","这边！提着灯的那位！"]]
    s.fight("a1",(420,T1,470,T1+20),F("scrap","a1",[500,T1+3],3),F("scrapd","a1",[540,T1+3])); s.fight("a2",(880,T1,930,T1+20),F("scrap","a2",[960,T1+3],2),F("scrapx","a2",[990,T1+3])); s.fight("a3",(1290,T1,1340,T1+20),F("rot","a3",[1370,T1+3],3))
    s.fight("b1",(1100,T2,1160,T2+20),F("rot","b1",[1060,T2+3],3),F("spurn","b1",[1040,T2+3],2)); s.fight("b2",(560,T2,620,T2+20),F("scrap","b2",[520,T2+3],3),F("scrapx","b2",[490,T2+3])); s.fight("b3",(160,T2,210,T2+20),F("spurn","b3",[130,T2+3],3))
    s.fight("d1",(300,T3,350,T3+20),F("rot","d1",[390,T3+3],3),F("spurn","d1",[420,T3+3],2)); s.fight("d2",(900,T3,950,T3+20),F("rot","d2",[990,T3+3],4)); s.fight("d3",(1290,Y,1340,Y+20),F("spurn","d3",[1240,Y+3],4))
    s.on("pow",{"flags":["c2_pw1","c2_pw2","c2_pw3"],"no":["c2_power"]},{"flag":"c2_power"},{"delay":2,"radio":[["refugee","灯！全都亮了！我们搬得过来！"],["none","走廊尽头，有人停下了歌声。"]]})
    s.on("lgs",{"flags":["c2_lg1","c2_lg2","c2_lg3"],"no":["c2_logs"]},{"flag":"c2_logs"},{"delay":2,"radio":[["yiluo","那个日期是今天，名字是你。……请你站在那里别动，让我想一想该害怕什么。"]]})
    s.boss("c2_boss",["c2_talk"],(500,Y,1000,Y+40),B("sfltitan_watcher","boss",[720,Y+24]),[["watcher","对不起。书上写着，我会说对不起。"],["none","紫色的晶体从他的袖口长出来，沿着管道爬满了整面墙。"]],[["none","歌声停了。甲板上第一次安静得能听见水管滴水。"],["refugee","他们都坐下了……下面的人，全都坐下了，像是刚走完很长的路。"]],"击败守夜人",win=[{"money":900}])
    lines_=["你也是搬来的？我分到了四十七号，窗户对着一根特别漂亮的管子。","我家孩子说，夜里有人给他盖被子。我没有盖过。","昨天在这儿找到一双拖鞋，摆得整整齐齐，等了四十年。","灰垩的沙子还在我鞋里。我舍不得倒。"]
    import hub
    for q,(x,y) in enumerate(((60,T1),(76,T1),(90,T1),(136,T1),(150,T1+11),(140,T1+22))): s.folk(x,y,"sfldeckr0",S7[q%7])
    s.mobs.append(("sfldeckr0","villager",lines_))
    s.out(out,dump,world,sky,"/parallax/sfl/inforge.parallax",150,((14,10,20),(70,44,36)),"/music/distortion.ogg",ambient=.5,lights="fire",step=34)
    # ---------------- the last day of Earth
    W,H=900,240; s=Level("sflmemone","地球的最后一天",W,H,CREAM,11); m=s.m; Y=60; s.land([(0,120),(20,Y),(W-30,Y),(W,140)],"concrete" if 0 else "aurea_tile3","exousia_tile21",amp=0); s.levels=[Y]; s.pad(14,W-14,Y)
    s.skyline(20,W-20,Y,60,130,["exousia_tile21","aurea_tile6"],["exousia_tile28","orion_tile13"],lit=.3); s.street_rooms(60,640,Y,["homecity","cafe","home","office","kitchen","grocer","class"],floors=(3,6),styles=[CREAM,BRICK,SLATE,WHITE],widths=(30,46),gap=(10,18),roofs=("flat","gable"),props=["mi:metroBench","xp:deco_22","gi:deco_2","mi:vendingMachine_1"],keep=((24,56),))
    m.start(36,Y+1); s.log(24,Y,"ark_home","mem_leave","sflbeacon"); s.s=dict(TITAN); s.hall(690,Y,150,90,t=6,c=12,pitch=50,bays="p",lamps=False,skirt=0); m.air(678,Y,20,10,TITAN["dark"]); m.rect(678,Y-1,20,1,TITAN["street"]); s.mid("sflfrigatedock",780,Y,force=True); s.thing("sflcontrol",716,Y,"mem1_door",reuse=True,dialog="mem1")
    s.first=[["hawk","七点十二分。街上的人还在买早餐。"],["none","你手里握着一只还热的杯子，指节比你自己的粗。这是霍克的手。"]]
    s.enter("r1",(200,Y,260,Y+20),{"shake":[4,.8]},{"radio":[["hawk","第一次震动。有人以为是地铁。"]]}); s.enter("r2",(380,Y,440,Y+20),{"shake":[6,1.4]},{"radio":[["hawk","天上的云一下子全散了，好像有人掀开了一层布。底下有东西在看我们。"]]},{"projectile":{"type":"sflshell","at":[470,Y+100],"count":3,"jitter":[60,10],"dir":[.1,-1]},"delay":1})
    s.enter("r3",(600,Y,660,Y+20),{"flag":"m1_run"},{"shake":[8,2]},{"radio":[["hawk","我敲了每一扇门。有的门开了。"]]})
    for i,x in enumerate(range(90,660,38)): s.folk(x,Y,"sflmemoner0",S7[0] if i%4 else S7[i%7])
    s.mobs.append(("sflmemoner0","villager",["早啊，霍克。你跑什么？","今天的云真怪。","发射塔今天有演习吗？我可没接到通知。","等一下，我拿上我的猫！","你先走，我锁个门就来。"]))
    s.out(out,dump,world,sky,"/parallax/surface/scorchedcity.parallax",190,((150,70,60),(255,170,110)),"/music/elegy-of-the-star.ogg",ambient=.75,surface=60,lights=None)
    # ---------------- the trial
    W,H=560,220; HL=dict(HOLY); s=Level("sfltrial","审判日",W,H,HL,12); m=s.m; Y=40; s.hull(Y,190,ribs=80); s.levels=[Y]; m.air(16,Y,W-32,130,HL["back"]); s.pillars(60,W-40,Y,Y+130,64,7)
    m.start(40,Y+1); s.log(26,Y,"ark_home","mem_leave","sflbeacon")
    for i in range(10): m.rect(360+i*2,Y+i,140-i*4,1,HL["street"])
    s.mid("sflcolossus_clean",430,Y+10,force=True); s.who("judge",440,Y+10,"trial_judge","tr_judge"); s.who("prisoner",300,Y,"trial_prisoner","prisoner"); s.who("heng",180,Y,"trial_general","tr_gen",name="将军") if 0 else s.log(180,Y,"trial_general","tr_gen","sflstele"); s.thing("sflconsole",340,Y,"trial_desk",reuse=True,dialog="tr_desk")
    s.furnish(70,170,Y,20,"chapel"); s.furnish(200,280,Y,20,"scribe"); s.furnish(500,540,Y,20,"precursor")
    for x in(100,240,380,500): s.mid("sflrose" if x==240 else "sflglass1",x,Y+50,force=True)
    for i,x in enumerate(range(80,280,18)): s.folk(x,Y,"sfltrialr0","human")
    s.mobs.append(("sfltrialr0",A+"gilten_priest",["肃静。","他昨天还给我修过炉子。","一万两千年？那跟我们有什么关系。","听说他连判决书的字数都算出来了。"]))
    s.first=[["none","你坐在一张不属于你的椅子上，手指间夹着一支笔。所有人都比你高出两个头，所有人都发着淡淡的蓝光。"]]
    s.out(out,dump,world,sky,"/parallax/sfl/inacademy.parallax",170,((20,40,70),(70,130,160)),"/music/arcana-sealed.ogg",ambient=.6,lights="cool",step=26)
    # ---------------- ship battles
    import battles; from chap import R; Y=208
    c=battles.arena(out,"defend",61,[(700,-30,"destroyer",dict(cut=(0,.75),scale=1.7)),(1700,300,"dread",dict(cut=(0,.5),scale=.8,red=True)),(2500,-34,"destroyer",dict(cut=(.2,1),scale=1.6))],"c2_dock",P+"sflmorningstar","返回船坞",[
      {"objective":"离开船坞，迎向掠夺者","radio":[["wrench","掠夺者舰队，十一点方向。他们的船是用别人的船拼的，请不要对审美抱期待。"]],"until":{"type":"reach","at":[340,Y],"within":14},"spawn":[g("morningstar",1,delay=.5,near=[-180,74],nearGoal=[-120,74],friendly=True,params={"invulnerable":True,"facing":1,"cruiseSpeed":20})]},
      {"objective":"第一波：截击艇","radio":[["enemy","嘿，好大一条船！拖回去够吃一百年！"]],"spawn":[g("fighter",7,delay=2),g("fighter",7,delay=8,afterKills=4,side=-1),g("mine",9,at=[760,Y],jitter=[80,50])],"until":{"type":"kill"},"start":[400,Y]},
      {"objective":"第二波：炮艇编队","radio":[["hawk","别让他们靠近船坞。那里面有三万个刚分到床的人。"]],"spawn":[g("gunboat",4,delay=2),g("fighter",6,delay=9),g("gunboat",3,delay=16,afterKills=4,side=-1)],"until":{"type":"kill"},"start":[700,Y]},
      {"objective":"第三波：两艘拼装驱逐舰","radio":[["enemy","老大说了，那艘小的也要！"],["siya","嘶牙不是小的！"]],"spawn":[g("destroyer",1,ahead=150,spread=5,delay=2),g("gunboat",2,delay=14),g("destroyer",1,ahead=150,spread=25,delay=20,side=-1),g("fighter",7,delay=30)],"until":{"type":"kill"},"start":[1100,Y]}],
      [["enemy","撤！撤！这船会咬人！"],["hawk","干得好。回来吧，面包店给你留了一份。"]])
    space(world,sky,"defend",c,(70,110,190))
    c=battles.arena(out,"block",67,[(900,296,"destroyer",dict(cut=(0,.75),scale=1.5)),(1900,-30,"destroyer",dict(cut=(.2,1),scale=1.6))],"x1_done",P+"sflmorningstar","返回船坞",[
      {"objective":"接近封锁线","radio":[["envoy","领航会护航舰队向你问好。请掉头。……好吧，至少飞得漂亮一点。"]],"until":{"type":"reach","at":[340,Y],"within":14}},
      {"objective":"击沉护航舰","spawn":[g("gunboat",4,delay=1),g("fighter",8,delay=6),g("destroyer",1,ahead=150,spread=5,delay=14),g("gunboat",3,delay=24,side=-1)],"radio":[["saimi","他们都看得见下一秒。所以，请你做一件自己也没想好的事。"]],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"摧毁航标炮台：先打掉四座炮塔","spawn":[g("platform",1,delay=2,at=[1500,Y],params={"facing":1}),g("fighter",5,delay=16),g("gunboat",3,delay=34,side=-1)],"radio":[["yiluo","炮台的核心靠炮塔供盾，和灰垩那座一样。"]],"until":{"type":"property","name":"sfl_platform_down"},"start":[1180,Y]}],
      [["guild","……晨星号，这笔账，领航会记下了。通行。"],["saimi","路开了。真好看。"]])
    space(world,sky,"block",c,(150,120,200))
def space(world,sky,key,c,col,biome="sflfleetspace",music="/music/ocean-battle1-loop.ogg",**k): world("sfl"+key,[3840,416],416,sky(col,light=205,**k),music,c,0,True,biome=biome,light=[125,125,130])
