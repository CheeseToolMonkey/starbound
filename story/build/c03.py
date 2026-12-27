"""第三章 潮下档案馆；往事 老师的最后一封信"""
from chap import *
from ms import *
MAGE=dict(OBSID,shell=AS+"13",street=OBSID["street"])
P="InstanceWorld:"
def texts():
    Y=("yiluo","伊洛"); V=("curator","泷")
    quest("sfl2_e1","潮下档案馆 · 不存在的地方","《群星志》：“海底城的居民会告诉你三件事：茶要泡三遍，鞋要脱在门口，海底城底下什么都没有。前两件是真的。”\n\n审判记录里的七份证词，第一份托付给了一个住在水边的种族。伊洛知道那是哪里，她只是花了很久才肯说。","泷把茶倒了第三遍。她说，这一遍是给你老师的。伊洛没有哭，她只是把杯子端得很稳。",Y,
      [st("在 ^orange;档案馆^reset; 听伊洛说完","c3_brief","ms_table"),st("从船坞出发，前往 ^orange;潮下城^reset;","c3_land","ms_launch"),st("拜访档案总管 ^orange;泷^reset;","c3_curator","sea_curator"),st("用扫描的耐心，检视 ^orange;老师留下的三样东西^reset;","c3_clues",uids=[["c3_k1","sea_k1"],["c3_k2","sea_k2"],["c3_k3","sea_k3"]])],1200)
    quest("sfl2_e2","潮下档案馆 · 三口水钟","老师的字条是一段旋律：低，高，中。\n\n潮下城的水钟敲对了，海水会让出一条路。敲错了也没关系，只是邻居会不高兴。","水退下去的时候，露出一段向下的台阶。台阶上没有海藻，像是有人每天都在打扫。",V,
      [st("敲响 ^orange;低音水钟^reset;","c3_b1","sea_bell1"),st("敲响 ^orange;高音水钟^reset;","c3_b2","sea_bell2"),st("敲响 ^orange;中音水钟^reset;","c3_b3","sea_bell3"),st("沿台阶走进 ^orange;先驱者图书馆^reset;","c3_enter","lib_door")],900)
    quest("sfl2_e3","潮下档案馆 · 字与字之间","静默教团比你们早到一步。他们说，这里的每一本书都是神谕。伊洛说，这里的每一本书都是菜谱、借条和投诉信。\n\n他们可能都对。","先驱者的军令，和教团的神谕，一个字都不差。伊洛把两张纸叠在一起，对着光看了很久。",Y,
      [st("在图书馆找到 ^orange;军令原件^reset;","c3_order","lib_order"),st("击败 ^orange;档案守卫^reset;","c3_boss","lib_case"),st("取走囚徒的 ^orange;第一份证词^reset;","c3_test","lib_case"),st("回 ^orange;晨星号档案馆^reset;，把两张纸给伊洛看","c3_done","sfl_yiluo")],1600)
    quest("sfl2_m2","往事 · 老师的最后一封信","伊洛从袖子里拿出一封信。信封没有拆，邮戳是六年前的。\n\n^orange;“我一直告诉别人，我没有收到。”^reset;","伊洛把信重新折好，这一次没有放回袖子里，而是放进了书架，按作者姓名排序。",Y,
      [st("陪 ^orange;伊洛^reset; 把信拆开","m2_go","sfl_yiluo"),st("在老师的书房里，读完 ^orange;三张草稿^reset;","m2_read",uids=[["m2_a","mem2_a"],["m2_b","mem2_b"],["m2_c","mem2_c"]]),st("替伊洛写一封 ^orange;回信^reset;","m2_done","mem2_desk")],900)
    R.table.append(({"flags":["x1_done"],"no":["c3_brief"],"node":"e1"},{
      "e1":n(["七份证词。我把审判记录又读了一遍，有一句话我之前当成了笔误：“托付给住在水边的人，因为他们写字从来不会写错。”",["saimi","她昨天晚上就知道是哪里了。她把灯关了又开，一共十一次。"],"……是潮下城。我老师最后一次写信给我，就是从那里寄出的。"],o("你老师怎么了？","e1b"),o("我去看看。","e1c")),
      "e1b":n("她说她找到了一座图书馆，就在城底下，还在运转。她想在地球的紧急峰会上公布。我劝她……先等一等。后来地球没有了，峰会也没有了，她也没有再写信来。",o("我去看看。","e1c")),
      "e1c":n("去找档案总管泷。她会请你喝茶，会说那底下什么都没有。请你把茶喝完，然后不要相信她。",o("出发。"),set=["c3_brief"])}))
    talk("curator","curator",[{"flags":["c3_boss"],"node":"z"},{"flags":["c3_clues"],"node":"c"},{"flags":["c3_curator"],"node":"b"},{"node":"a"}],
      a=n(["请脱鞋。……谢谢。第一遍茶给客人。","我是泷，潮下城的档案总管。您一定听说过城底下的事。底下什么都没有。我每天早上都亲自下去确认一遍。"],o("您每天下去确认？","a2"),o("我在找伊洛的老师。","a3")),
      a2=n("……第二遍茶，给自己。您问问题的方式很像一个人，她也专门听人说漏嘴的地方。",o("伊洛的老师？","a3")),
      a3=n(["汐老师。她在这里住了四个月，把整座城的字画都看了一遍，尤其是没有人看的那些。","她留下了三样东西：一幅挂反的画，一本借出去没还的书，一张贴在澡堂的字条。我什么都不能告诉您。我只能说，请您慢慢看。"],o("谢谢您的茶。",set=["c3_curator"])),
      b=n("挂反的画在茶楼，没还的书在书店，字条在澡堂。我什么都没说。"),
      c=n(["低，高，中。……原来她谱成了曲子。我听她哼过，我以为她只是心情好。","水钟有三口。年轻的时候我敲过一次，敲错了，淹了半条街。那以后我们就告诉孩子，底下什么都没有。",["curator","教团的人昨天也来喝茶了。他们没有脱鞋。请小心。"]],o("我去敲钟。")),
      z=n("第三遍茶，给不在的人。……请坐吧。从今天起，我不用再每天早上下去确认了。"))
    note("sea_k1","（一幅山水画，挂反了。倒过来看，山是倒影，水才是真的。画的背面有一行小字：“^orange;先敲最低的那口。^reset;”）")
    note("sea_k2","（《潮下城水利志》，借书人一栏写着“汐”，应还日期是六年前。第一百零四页夹着一片海藻，压着一句话：“^orange;然后是最高的。^reset;”）")
    note("sea_k3","（澡堂的字条：“洗头水请自备。另：^orange;最后敲中间那口，要轻一点，它怕疼。^reset;——汐”）")
    note("lib_order","【先驱者军令，抄录件】\n\n“征召沿海诸族。以梦示之：绿色的邻居将在第三个夏天登岸。先动手者得救。”",["yiluo","这一段……和鲛人传说里“海神的警告”一字不差。叶族入侵的那场战争，两百年，死了那么多人。原来是有人写好了，再让我们去梦见。"])
    note("lib_log1","【借阅登记】\n\n“第 7 排的《家常炖菜》已外借四千年，催还三百二十次。借书人每次都说快看完了。”")
    note("lib_log2","【读者来信】\n\n“贵馆的钟太响，吵得我写不出悲剧。如果你们坚持要报时，请至少报一个好一点的时间。”")
    talk("lib_case","prisoner",[{"flags":["c3_test"],"node":"z"},{"flags":["c3_boss"],"node":"a"},{"node":"no"}],
      no=n("（玻璃柜锁着。守卫就站在你身后，它在等你伸手。）",who="none"),
      a=n(["（柜子里是一段影像。一个没有刮胡子的人坐在牢房里，对着你挥手。）","第一份证词。你好，看这段东西的人。我算不出你是谁，这让我非常高兴。","证词是这样的：“^orange;长夜不是天灾，是有人在喂它。^reset;”每一次危机来的时候，请查一查，是谁先梦见的。","这份就交给鲛人了。他们抄书从来不抄错，哪怕心里不同意。"],o("（收好第一份证词）",set=["c3_test","t_hylotl"])),
      z=n("（影像停在他挥手的那一刻。）",who="none"))
    R.yil=[({"flags":["c3_test"],"no":["c3_done"],"node":"e3"},{
      "e3":n(["让我看看……军令。神谕。军令。神谕。","一样的。连错别字都一样。教团的神，从一万两千年前就在发军令。"],o("你老师是对的。","e3b")),
      "e3b":n(["是啊。她是对的，而我让她等一等。","她的名字不在城里的死亡名单上，也不在离港名单上。泷说，她最后一次下楼梯的时候，在哼那首曲子。"],o("你还好吗？","e3c")),
      "e3c":n("不太好。可是我现在有事情要做了，这样比较好。……<player>，晚一点你能再来一趟吗？有一封信，我一个人拆不开。",o("我会来的。",set=["c3_done"]))}),
     ({"flags":["c3_done"],"no":["m2_done"],"node":"m2"},{
      "m2":n(["就是这一封。六年了。","忆砂可以让人回到写信的那一刻。赛弥帮我称好了分量。我不敢一个人去。"],o("（和伊洛一起拆开）",set=["m2_go"],warp=P+"sflmemtwo"),o("再等一会儿。"))})]
    note("mem2_a","【草稿一】\n\n“伊洛：我找到它了！整座图书馆！有人欠了四千年的炖菜书没还！你一定要——”","（划掉了。旁边写着：太激动，重写。）")
    note("mem2_b","【草稿二】\n\n“伊洛：你劝我等一等，我生了三天的气。第四天我想明白了，你不是怕真相，你是怕我出事。”","“可是孩子，怕我出事的人，全世界只有你一个。所以我决定把你的话也算作证据。”")
    note("mem2_c","【草稿三】\n\n“伊洛：他们说地球的峰会取消了。我不懂，昨天还好好的。我打算再下去一次，把最重要的那一柜锁好。”","“如果我没有回来，请不要替我难过。我在世界上最大的图书馆里，而且没有闭馆时间。”")
    talk("mem2","yiluo",[{"flags":["m2_done"],"node":"z"},{"flags":["m2_a","m2_b","m2_c"],"node":"a"},{"node":"no"}],
      no=n("（书桌上铺着信纸。先把老师的三张草稿看完吧。）",who="none"),
      a=n(["六年了，我每天都在想，回信的第一句该写什么。","你帮我选吧。我怕我会写成论文。"],o("“老师，您是对的。”","b"),o("“老师，那本炖菜书我替您还了。”","c"),o("“老师，今天有人陪我一起拆信。”","e")),
      b=n("……嗯。她会用红笔在旁边批：这不是重点。",o("（把信寄出去）",set=["m2_done"],warp=P+"sflmsarchive")),
      c=n("（伊洛笑出了声，然后用袖子挡住了脸。）她会笑的。她一定会笑的。",o("（把信寄出去）",set=["m2_done"],warp=P+"sflmsarchive")),
      e=n("……谢谢你。这句最好。",o("（把信寄出去）",set=["m2_done"],warp=P+"sflmsarchive")),
      z=n("（信已经寄出去了。）",o("（离开书房）",warp=P+"sflmsarchive")))
    dest("潮下城，鲛人海底城","sflsea","c3_brief","c3_test"); link("sflsea","sfllib","lib_door"); link("sfllib","sflsea","ark_home")
def maps(out,dump,world,sky):
    # ---------------- the city under the tide
    W,H=1600,420; s=Level("sflsea","潮下城",W,H,WOOD,303); m=s.m; Y=70
    s.land([(0,300),(26,180),(60,Y),(560,Y),(600,Y+14),(1000,Y+14),(1040,Y),(1380,Y),(1430,Y+40),(1540,190),(W,330)],BL+"3",BL+"1",amp=2)
    s.levels=[Y]; s.pad(50,560,Y); s.pad(604,996,Y+14); s.pad(1044,1376,Y)
    # three glass domes over the quarters
    for a,b,y,h in((44,566,Y,210),(598,1002,Y+14,250),(1036,1384,Y,200)):
        c=(a+b)/2; r=(b-a)/2; yy,xx=np.mgrid[0:m.h,0:m.w]; d0=((xx-c)/r)**2+((yy-y)/h)**2; d1=((xx-c)/(r-5))**2+((yy-y)/(h-5))**2; k=(d0<1)&(d1>=1)&(yy>=y); s.fill(k,BL+"5",bg=False);  ang=np.arctan2(yy-y,xx-c); s.fill((d0<1)&(yy>=y)&(np.abs((ang*8/np.pi)%1-.5)<.03),BL+"8",fg=False)
    for x in(560,996): m.air(x,Y,60,26,SEA["back"]); [m.rect(x+q,Y-10,1,10+min(14,max(0,(q-6)//2 if x==560 else (40-q)//2)),BL+"3") for q in range(60)]; m.rect(x,Y+26,60,4,BL+"5")
    PO=["homelunar","noodle","tea","dojo","homelunar|homelunar","boutique","scribe","library","potion","kitchen","spice"]; PR_=["lu:deco_4","lu:deco_3","lu:light_3","lu:deco_14","lu:deco_1","lu:chair_4"]
    s.terrace(130,470,Y+74,8,dict(WOOD,mass=WOOD["shell"],street=LU+"10")); s.shaft(484,Y,Y+74); kw=dict(styles=[WOOD,SEA,WOOD],props=PR_,roofs=("pagoda","pagoda","flat"),widths=(30,46),fh=(10,12),gap=(8,14))
    s.street_rooms(96,470,Y,PO,floors=(3,5),**kw); s.street_rooms(150,460,Y+74,PO,floors=(2,4),**kw)
    s.street_rooms(616,980,Y+14,["stacks","class","records","tea","clinic","homelunar"],floors=(4,8),keep=((770,830),),**kw); s.street_rooms(1060,1300,Y,["sealab","store","homelunar","bunk","arms"],floors=(3,6),**kw)
    m.start(66,Y+1); s.log(54,Y,"ark_home","home_beacon","sflbeacon"); s.who("curator",800,Y+14,"sea_curator","curator"); s.mid("lu:deco_4",790,Y+14); s.mid("lu:chair_4",808,Y+14)
    for i,(x,y) in enumerate(((190,Y),(690,Y+14),(1150,Y))): s.log(x,y,"sea_k%d"%(i+1),"sea_k%d"%(i+1),"sflstele",flag="c3_k%d"%(i+1))
    T=("低音水钟响了。水面往下退了一拳。","高音水钟响了。整条街的风铃都跟着响。","中音水钟响了，很轻。城底下传来一声很长的叹气，是水流走的声音。")
    for i,(x,y) in enumerate(((440,Y),(960,Y+14),(1320,Y))): s.thing("sflthumper",x,y,"sea_bell%d"%(i+1),need=["c3_clues"]+(["c3_b%d"%i] if i else []),flag="c3_b%d"%(i+1),doneFlag="c3_b%d"%(i+1),needText=[["none","水钟的边缘长着青苔。顺序不对的话，会淹掉半条街。先弄清楚该怎么敲。"]],radio=[["none",T[i]]])
    s.on("clues",{"flags":["c3_k1","c3_k2","c3_k3"],"no":["c3_clues"]},{"flag":"c3_clues"},{"delay":1.5,"radio":[["yiluo","低，高，中。……是她每次改完卷子都会哼的那首。"]]})
    s.thing("sflhatch",1346,Y,"lib_door",reuse=True,need=["c3_b3"],needText=[["none","门上刻着一口钟。水还没有退，门推不开。"]],flag="c3_enter",warp=P+"sfllib")
    s.fight("s1",(1070,Y,1120,Y+20),F("disc","s1",[1180,Y+3],3),F("discl","s1",[1210,Y+3]),{"radio":[["enemy","海神的门只为信徒打开。脱鞋？异教徒才脱鞋。"]]},flags=["c3_clues"]); s.fight("s2",(1240,Y,1290,Y+20),F("cryom","s2",[1320,Y+3],2),F("cryo","s2",[1310,Y+3]),flags=["c3_clues"])
    s.first=[["none","潮下城。三座玻璃穹顶扣在海底，像三只倒放的茶碗。街上的人走路都没有声音。"],["yiluo","请……替我看看茶楼还在不在。二楼靠窗的位子。"]]
    s.crowds([("villager",["hylotl"]),("arcana_runicvillager",["hylotl"]),(A+"gelsemis_villager",["gelsemis"])],46,["请轻一点。上面的海还在睡觉。","泷大人今天又下楼梯去了。底下明明什么都没有。","茶泡三遍，话只说一遍。","我奶奶说，叶族登岸那年，大家前一天晚上做了同一个梦。","您的鞋很脏，可是您的心很客气。","有个学者以前住我隔壁，一直哼一首歌。现在我也会哼了。","教团的人来买了四百根蜡烛。海底点蜡烛，真是不会过日子。"])
    s.out(out,dump,world,sky,"/parallax/surface/arcana_oceanfloor.parallax",165,((16,60,110),(40,130,160)),"/music/tidesoftheserpent.ogg",ambient=.6,lights="cool",step=34,surface=60)
    # ---------------- the library below
    W,H=1300,430; s=Level("sfllib","先驱者图书馆",W,H,dict(MAGE,plat=MAGE["plat"]),304); m=s.m; Y=40; s.hull(Y,400,ribs=130); s.levels=[Y]; T1,T2=Y+250,Y+130
    s.terrace(14,1180,T1,10); s.terrace(120,W-14,T2,10); s.shaft(1220,T2,T1); s.shaft(60,Y,T2)
    m.start(40,T1+1); s.log(26,T1,"ark_home","home_beacon","sflbeacon")
    PL=["library","stacks","scribe","library|stacks","records","precursor","class","stacks|library"]; kw=dict(styles=[MAGE,HOLY,OBSID],props=["ar:deco_1","as:deco_2","ha:deco_6"],roofs=("step","flat"),widths=(44,76),fh=(13,16),gap=(12,22))
    s.street_rooms(90,1170,T1,PL,floors=(3,5),**kw); s.street_rooms(130,1190,T2,PL,floors=(3,5),**kw)
    # flooded stacks: a canal through the middle floor
    m.rect(560,T2-1,0,0,None)
    s.log(420,T1,"lib_log1","lib_log1"); s.log(900,T1,"lib_log2","lib_log2"); s.log(640,T2,"lib_order","lib_order","sflstele",flag="c3_order")
    x0,x1=380,1080; m.air(x0,Y,x1-x0,100,MAGE["back"]); s.pillars(x0+40,x1,Y,Y+100,80,9); [s.mid("sflglass%d"%(1+i%2),x,Y+12,force=True) for i,x in enumerate(range(x0+80,x1-40,80))]; s.fill((m.fg==0)&(np.arange(m.h)[:,None]>=Y)&(np.arange(m.h)[:,None]<Y+100)&(np.arange(m.w)[None]>=x0)&(np.arange(m.w)[None]<x1)&(np.arange(m.h)[:,None]%25>21),AS+"2",fg=False); s.scatter(x0+20,x1-20,Y,["as:bookcase_1","as:deco_2","ar:deco_1","sflorb","as:telescope_1","as:light_1"],.6); [s.furnish(x-36,x+36,Y+25+25*k,18,"stacks") for k in range(0)]
    s.thing("sflsocket",1040,Y,"lib_case",reuse=True,dialog="lib_case",flag=None) if 0 else s.log(1040,Y,"lib_case","lib_case","sflstele"); s.street_rooms(90,370,Y,PL,floors=(3,5),**kw); s.street_rooms(1100,W-20,Y,["precursor","crypt","scribe"],floors=(3,5),**kw)
    s.fight("l1",(210,T1,260,T1+20),F("disc","l1",[300,T1+3],4)); s.fight("l2",(620,T1,670,T1+20),F("cryom","l2",[710,T1+3],2),F("cryo","l2",[740,T1+3],2)); s.fight("l3",(1030,T1,1080,T1+20),F("discl","l3",[1110,T1+3]),F("omen","l3",[1130,T1+3]))
    s.fight("l4",(1000,T2,1060,T2+20),F("abyss","l4",[960,T2+3],2),F("disc","l4",[930,T2+3],3)); s.fight("l5",(700,T2,750,T2+20),F("omen","l5",[660,T2+3],2),F("cryom","l5",[630,T2+3])); s.fight("l6",(230,T2,280,T2+20),F("abyss","l6",[190,T2+3],2),F("cryo","l6",[170,T2+3]))
    s.first=[["none","门在身后合上，灯在前面亮起，一盏接一盏，一直亮到看不见的地方。每一层书架都比船坞还高。"],["yiluo","先别说话。……我听见翻页声了。老师。"]]
    s.boss("c3_boss",["c3_order"],(560,Y,1070,Y+40),B("sfltitan_librarian","boss",[840,Y+16]),[["none","书架后面升起四把剑，剑身上全是字。它不是在守着书，它就是由书签做的。"],["yiluo","它在问你有没有借书证！"]],[["none","剑一把一把落在地上，变回了书签。"],["yiluo","柜子开了。……第七排。她锁好的那一柜。"]],"击败档案守卫",win=[{"money":1200}])
    s.out(out,dump,world,sky,"/parallax/sfl/inarchive.parallax",150,((12,10,30),(60,50,110)),"/music/arcana-sealed.ogg",ambient=.5,lights="cool",step=30)
    # ---------------- the teacher's study
    W,H=420,180; s=Level("sflmemtwo","老师的书房",W,H,WOOD,13); m=s.m; Y=40; s.hull(Y,150,ribs=70); s.levels=[Y]; s.house(50,Y,300,["library|scribe|homelunar|stacks","tea|library|scribe"],18,WOOD,"flat"); m.start(30,Y+1); s.log(20,Y,"ark_home","mem_leave","sflbeacon")
    for i,(x,q) in enumerate(((100,"mem2_a"),(180,"mem2_b"),(300,"mem2_c"))): s.log(x,Y,q,q,"sflstele",flag="m2_"+"abc"[i])
    s.thing("sflconsole",240,Y,"mem2_desk",reuse=True,dialog="mem2"); s.on("mr",{"flags":["m2_a","m2_b","m2_c"],"no":["m2_read"]},{"flag":"m2_read"})
    s.first=[["yiluo","这是她的书房。椅子还是歪的，她总说要修。"],["none","桌上的茶还冒着热气。六年前的热气。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_azureSea.parallax",190,((30,60,90),(90,150,170)),"/music/drift-far.ogg",ambient=.8,lights="warm",step=22)
