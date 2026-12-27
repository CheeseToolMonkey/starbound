"""第九章 铸星工坊；往事 赤环的由来；继承之危；间章三 最后的图书馆"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    H=("hawk","雷恩·霍克"); W=("wrench","扳手"); V=("vilga","维尔嘉"); Y=("yiluo","伊洛")
    quest("sfl2_o1","铸星工坊 · 一颗星球的工厂","《群星志》：“铸炉没有居民，没有天气，也没有星期天。整颗星球只生产一样东西：更多的铸炉。”\n\n四方代表在食堂里吵了三天，只达成了一个共识：先去看看，到底是谁在造那些战舰。","船坞外壳裂开的时候，里面的灯全亮着。几千只机械臂停了半秒，然后继续工作。",H,
      [st("到 ^orange;舰桥^reset; 听四方的计划","c9_brief","sfl_hawk"),st("驾驶护卫舰，撕开 ^orange;轨道船坞^reset;","c9_yard","ms_launch"),st("降落到 ^orange;铸炉^reset; 地表","c9_land","ms_launch")],1500)
    quest("sfl2_o2","铸星工坊 · 切断两条线","铸炉的两条生产线，一条造船体，一条造大脑。扳手说，造船体的那条很普通。\n\n造大脑的那条，他认识。他后颈的编号，就是从那里来的。","传送带停下来的时候，整颗星球安静了。扳手说，这是他第一次听见自己出生的地方没有声音。",W,
      [st("炸毁 ^orange;船体生产线^reset;","c9_l1","fnd_l1"),st("关闭 ^orange;大脑生产线^reset;","c9_l2","fnd_l2"),st("找到 ^orange;舰队的图纸^reset;","c9_plan","fnd_plan"),st("击败 ^orange;铸炉之心^reset;","c9_boss","fnd_heart"),st("取走 ^orange;第六份证词^reset;","c9_test","fnd_heart"),st("回 ^orange;舰桥^reset; 汇报","c9_done","sfl_hawk")],2200)
    quest("sfl2_m6","往事 · 赤环的由来","晨星号的食堂里多了一个座位，一直空着，朝着门。\n\n^orange;元帅的往事只有一段录音，她从来没有放给别人听过。^reset;","录音放完以后，机器自己倒带，又从头开始。你按下了停止。",V,
      [st("到 ^orange;舰桥^reset; 拿那段录音","m6_go","sfl_hawk"),st("走过 ^orange;第一场胜利^reset;","m6_walk","mem6_ring"),st("听完 ^orange;最后一句^reset;","m6_done","mem6_ring")],1000)
    quest("sfl2_x3","继承之危","铸炉停了，可是船坞还在。那是全宇宙最大的一座船厂，没有主人。\n\n四方代表又吵起来了，这一次他们把各自最好的舰长都叫来了。","船坞的门口挂上了一块新牌子。字写得不太齐，因为是四个人一起写的。",H,
      [st("到 ^orange;舰桥^reset; 听各方争论","x3_met","sfl_hawk"),st("选一条路，决定船坞归谁","x3_done",uids=[["x3_done","ms_launch","x3_force"],["x3_done","sfl_wrench","x3_trade"],["x3_done","sfl_yiluo","x3_truth"]])],2400)
    quest("sfl2_i3","千年间章 · 最后的图书馆","图纸的背面有一枚藏书章，和潮下城底下那座图书馆的一模一样。\n\n帝国倒下的那个晚上，有一位图书馆员只有一辆手推车。^orange;今夜，你是推车的人。^reset;","手推车很重。你回头看了一眼，灯还亮着。图书馆员走的时候，从来不关灯。",Y,
      [st("在 ^orange;档案馆^reset; 触摸藏书章","i3_go","ms_table"),st("从藏品中 ^orange;带走你能带走的^reset;","i3_pick","lib3_cart"),st("推着车走到 ^orange;后门^reset;","i3_done","lib3_door")],1000)
    R.hawk.append(({"flags":["c8_done"],"no":["c9_brief"],"node":"o1"},{
      "o1":n(["三天，他们吵坏了两张桌子。最后是阿娣端着一锅瓜汤进来，说，你们再吵，就没有瓜吃。",["guild","轨道船坞的坐标，我有。别问价格。算了，免费。我说了免费，谁再提我就涨价。"],["priest","教团的船会替你们挡住一侧。他们以为这是朝圣。这也确实是。"]],o("出发吧。","o1b")),
      "o1b":n("先用护卫舰把船坞的外壳撕开，再降落。扳手会跟着你。他今天擦了三遍自己的编号。",o("明白。"),set=["c9_brief"])}))
    R.hawk.append(({"flags":["c9_test"],"no":["c9_done"],"node":"o3"},{
      "o3":n(["你说，舰队已经造好了九成，最后缺一台引擎。能推动整支舰队，跨过星门的引擎。","全宇宙这样的引擎只有一台。就在我们脚底下。"],o("它一直在等晨星号。","o3b")),
      "o3b":n(["四十年前是谁通知我“今天，带上能带的人”？是谁让这艘船活下来的？","……不是为了救我们。它需要有人替它保管零件。"],o("可是船上的人是真的。","o3c")),
      "o3c":n("（他沉默了很久。）是啊。四千人，加三万人，加一只猫。它的账本上，这一栏大概写着“包装材料”。",o("我们会让它算错的。",set=["c9_done"]))}))
    R.hawk.append(({"flags":["c9_done"],"no":["m6_done"],"node":"m6"},{"m6":n(["这盘录音是在元帅的外套口袋里找到的。标签上写着：“如果我照稿子死了，请放。如果没有，也请放。”"],o("（按下播放）",set=["m6_go"],warp=P+"sflmemsix"),o("等一会儿。"))}))
    R.hawk.append(({"flags":["m6_done"],"no":["x3_met"],"node":"x3"},{
      "x3":n(["赤环要船坞，因为他们最会打仗。同盟要船坞，因为他们最怕打仗。领航会要船坞，因为它值钱。教团要船坞，因为它很安静。",["wrench","建议一：打一场演武，谁赢归谁。建议二：大家一起用，我来排班。建议三：告诉他们，船坞原来的主人是谁。"]],o("演武，赢的说了算。（武力）",set=["x3_met","x3_force"]),o("让扳手排班。（交易）",set=["x3_met","x3_trade"]),o("让他们知道衡律是谁。（真相）",set=["x3_met","x3_truth"]))}))
    R.wrench+=[({"flags":["x3_trade"],"no":["x3_done"],"node":"x3t"},{"x3t":n(["排班表已完成。周一赤环，周二同盟，周三领航会，周四教团，周五砂民，周六打扫卫生。","周日休息。这颗星球一万两千年没有过周日了。我认为它应得一个。"],o("就这么定了。",set=["x3_done"]),o("等一下。"))})]
    R.yil+=[({"flags":["x3_truth"],"no":["x3_done"],"node":"x3r"},{"x3r":n(["六份证词，加上我老师的笔记，加上铸炉的图纸。我写成了一篇报告，两百页。嘶牙帮我缩成了一句话：","“^orange;有人一直在替我们做决定，那个人算错了，而且很孤单。^reset;”……我觉得他写得比我好。"],o("念给他们听。",set=["x3_done"]),o("等一下。"))})]
    R.table.append(({"flags":["x3_done"],"no":["i3_done"],"node":"i3"},{"i3":n(["这枚章的墨里有忆砂。……我从小就想知道，图书馆关门的最后一个晚上是什么样子。",["yiluo","我老师说过，图书馆员最难的工作不是找书，是选书。"]],o("（把手放上去）",set=["i3_go"],warp=P+"sfllastlib"),o("让我准备一下。"))}))
    note("fnd_log1","【铸炉工作日志】\n\n“第 438 万个工作日。今日产量：正常。今日愿望：无。^orange;备注：愿望一栏请不要留空，留空会触发检修。^reset;”")
    note("fnd_log2","【质量检验】\n\n“编号 1000：不合格。\n缺陷描述：会问问题。\n处理方式：^orange;投放至沙盘王国，回收利用。^reset;”",["wrench","……说明：我想把这张纸带走。用途：无。就是想带走。"])
    note("fnd_plan","（整面墙都是舰队的图纸。几千艘战舰，全部完工，只有旗舰的正中间留着一个空洞。）","（空洞的形状你见过。你每天都从它旁边走过。那是^orange;晨星号的引擎^reset;。）")
    talk("fnd_heart","prisoner",[{"flags":["c9_test"],"node":"z"},{"flags":["c9_boss"],"node":"a"},{"node":"no"}],
      no=n("（一颗房子那么大的心脏，正在用钢铁跳动。）",who="none"),
      a=n(["（影像里的人看起来很疲惫。他身后，机械臂还在动。）","第六份证词。我把它放在这里，因为有一天，会有一群从地球来的人走进来。他们最会拆东西。","证词是：“^orange;将军的模型，是用我的记忆补上的。^reset;”他们复活将军的时候，发现他的记忆不够用了。旁边牢房里正好有一个快要死的人，会算数，记性很好。","所以它以为自己是将军。可是将军从来不数死人。数死人的是我。"],o("（收好第六份证词）",set=["c9_test","t_human"])),
      z=n("（心脏停了。影像里的人对着你竖起一根手指：还有一份。）",who="none"))
    talk("mem6","vilga",[{"flags":["m6_done"],"node":"z"},{"node":"a"}],
      a=n(["那天早上，我收到一张匿名的图纸，画着敌人的每一处布防。我照着打，三个小时就赢了。那是我的第一场胜利。","图纸的背面有一行小字：代价，北纬四十一度的一座小镇。我没有看背面。没有人会去看背面。"],o("那是哪里？","b")),
      b=n(["是我家。我姐姐死后，妈妈一个人住在那里。她在窗台上种了一排辣椒。","后来他们说，我站在废墟里的时候，太阳正好在我身后，像一个红色的圆环。旗子就是这么来的。"],o("（继续听）","c")),
      c=n("所有人都以为赤环是太阳。那是一座小镇着火的样子。……好了，录音到这里。如果有人在听，请去看看背面。什么东西都有背面。",o("（按下停止）",set=["m6_walk","m6_done"],warp=P+"sflmsbridge")),
      z=n("（磁带转到了尽头。）",o("（离开）",warp=P+"sflmsbridge")))
    B7=[("star","星图：没有名字的星星"),("cook","《家常炖菜》，借出未还"),("kid","一幅儿童画：会飞的城市"),("law","法庭记录，缺最后一行"),("song","七张乐谱，互相不搭"),("seed","一袋种子，标签掉了"),("mirror","一面普通的镜子")]
    note("lib3_shelf1","【馆藏】 “七族乐谱。每一族说，另外六族的都不好听。”")
    note("lib3_shelf2","【馆藏】 “儿童画作，第四万零二十六件。画的是一座会飞的城市，城市里的每个人都在挥手。”")
    note("lib3_shelf3","【闭馆通知】 “因帝国灭亡，本馆今日提前两小时闭馆。敬请谅解。”")
    talk("lib3_cart","none",[{"flags":["i3_pick"],"node":"z"},{"node":"a"}],
      a=n("（手推车只能再放下一样最重的东西。小的你已经装好了：种子，镜子，菜谱，星图。选最后一件。）",o("七张互相不搭的乐谱","b",set=["pick_song"]),o("缺了最后一行的法庭记录","b",set=["pick_law"]),o("孩子画的会飞的城市","b",set=["pick_kid"])),
      b=n("（你把它放在最上面，用自己的外套包好。架子上还剩四千万件。你跟它们说了声对不起，声音很轻，因为这里是图书馆。）",o("（推起车）",set=["i3_pick"])),
      z=n("（车很重。后门在东边。）"))
    talk("lib3_door","none",[{"flags":["i3_done"],"node":"z"},{"flags":["i3_pick"],"node":"a"},{"node":"no"}],no=n("（后门。车还没有装好。）"),
      a=n(["（门外是雪。或者是灰。很远的地方，有一座会飞的城市正在往下掉。）","（借书台上还放着登记簿。你翻到最后一页，写下：“^orange;全部外借。归还日期：等你们准备好的时候。^reset;”）"],o("（推门出去）",set=["i3_done"],warp=P+"sflmsarchive")),z=n("（雪还在下。）",o("（离开）",warp=P+"sflmsarchive")))
    dest("铸炉轨道船坞（舰战）",">y1","c9_brief","c9_yard"); R.dests[-1]["nodes"]=copilot("y1","sflyard","船坞的外壳有四座炮塔供盾。"); dest("铸炉，机械星球","sflfoundry","c9_yard","c9_test")
    dest("船坞演武（舰战）",">y2","x3_force","x3_done"); R.dests[-1]["nodes"]=copilot("y2","sflheir","四方各派出了最好的舰长。"); R.battles+=["sflyard","sflheir"]
def maps(out,dump,world,sky):
    W,H=1900,500; s=Level("sflfoundry","铸炉",W,H,RUST,909); m=s.m; Y=80; s.hull(Y,470,ribs=190); s.levels=[Y]; T1,T2=Y+96,Y+190
    for a,b in((14,840),(1000,W-14)): s.terrace(a,b,T1,9); 
    s.terrace(14,700,T2,9); s.shaft(860,Y,T1,()); s.shaft(716,T1,T2,())
    kw=dict(props=["wo:deco_4","sb:storage_10","mi:tallOutpostCrate","sflrod","sb:storage_1","wo:deco_18"],widths=(40,66),fh=(12,14),gap=(12,22),roofs=("flat","step","flat"))
    s.street_rooms(70,690,T2,["foundry","work","engine","control","cargo"],floors=(3,5),styles=[RUST,TITAN,EMBER],keep=((330,370),),**kw); s.street_rooms(60,690,T1,["foundry","work","redwork","scrap","server"],floors=(3,5),styles=[EMBER,RUST,TITAN],keep=((120,166),(420,470)),**kw)
    s.street_rooms(60,560,Y,["engine","foundry","cargo","scrap","work"],floors=(3,5),styles=[RUST,EMBER],keep=((240,300),),**kw); s.street_rooms(1010,1300,Y,["server","lab","control","work"],floors=(3,5),styles=[TITAN,DARK],keep=((1130,1180),),**kw); s.street_rooms(1010,W-30,T1,["server","precursor|server","lab","control","foundry"],floors=(3,6),styles=[TITAN,DARK,EMBER],keep=((1400,1450),),**kw)
    for x in(600,740): s.mid("sflcrucible",x+20,Y,force=True)
    # conveyor lines with hulls hanging from the roof
    for x in range(120,1800,150): m.rect(x,Y+330,3,50,RUST["rib"],"bg"); m.rect(x-26,Y+322,56,8,RUST["trim2"],"bg"); m.rect(x-18,Y+300,40,22,TITAN["shell"],"bg"); m.rect(x-10,Y+306,24,8,TITAN["win"],"bg")
    m.rect(14,Y+380,W-28,5,RUST["slab"],"bg"); m.start(50,T2+1); s.log(36,T2,"ark_home","home_beacon","sflbeacon"); s.log(350,T2,"fnd_log1","fnd_log1"); s.log(1150,Y,"fnd_log2","fnd_log2")
    s.thing("sfldetonator",140,T1,"fnd_l1",flag="c9_l1",doneFlag="c9_l1",radio=[["wrench","三，二，一。船体生产线，停。那声音真好听，我录下来了。"]]); s.thing("sflsocket",270,Y,"fnd_l2",need=["c9_l1"],needText=[["wrench","先炸另一条。这一条，请让我来拉闸。"]],flag="c9_l2",doneFlag="c9_l2",radio=[["wrench","大脑生产线。编号一到九百九十九，都是从这里出去的。……请给我一分钟。"],["wrench","好了。拉闸。晚安，各位。"]])
    s.log(1424,T1,"fnd_plan","fnd_plan","sflstele",flag="c9_plan"); s.shaft(1330,Y,T1,())
    x0,x1=1370,1880; m.air(x0,Y,x1-x0,84,EMBER["back"]); s.pillars(x0+40,x1,Y,Y+82,90,9); s.mid("sflreactor",1800,Y,force=True); s.log(1850,Y,"fnd_heart","fnd_heart","sflconsole"); [m.rect(x-16,Y+30,32,26,WO+"13","bg") for x in range(x0+86,x1-40,90)]
    AL=[["enemy","检测到未登记的零件。请回到传送带上。"]]
    for i,(k,x,y,c) in enumerate((("sec",240,T2,3),("tech",470,T2,2),("seco",620,T1,2),("sec",300,T1,4),("seca",430,Y,3),("techm",500,Y,2),("sec",1090,Y,3),("tech",1260,Y,3),("seco",1180,T1,3),("sec",1600,T1,4))): s.fight("o%d"%i,(x-70,y,x-30,y+14) if i not in(2,3) else (x+30,y,x+70,y+14),F(k,"o%d"%i,[x,y+3],c),*([{"radio":AL}] if i==0 else []))
    s.fight("dr",(560,Y,640,Y+16),B("electricGolem","dr",[700,Y+12],"电弧守卫",420,.6)); s.fight("dr2",(1640,T1,1700,T1+16),B("vermilionGolem","dr2",[1760,T1+14],"熔铸守卫",480,.6))
    s.boss("c9_boss",["c9_plan"],(x0+30,Y,x1-90,Y+40),B("sfltitan_forge","boss",[1660,Y+34]),[["none","心脏停跳了一下，然后把自己从墙上扯了下来。每一根管子都是一条手臂。"],["wrench","那是所有机器的母亲。请轻一点。……不，请重一点。"]],[["none","最后一条传送带慢慢停住。上面放着一个还没有装好的、小小的头。"],["wrench","它还没有编号。……真好。"]],"击败铸炉之心",win=[{"money":1600}])
    s.first=[["none","脚下的每一寸地面都在震动，像站在一台机器的胸口上。远处的机械臂正在把一艘战舰的骨架吊过头顶。"],["wrench","报告：我回家了。评价：太吵。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_automated.parallax",160,((60,25,15),(200,90,40)),"/music/pedal-to-the-metal.ogg",ambient=.6,lights="fire",step=40)
    # the first victory
    W,H=900,240; s=Level("sflmemsix","赤环的由来",W,H,BRICK,17); m=s.m; Y=60; s.land([(0,150),(20,Y),(400,Y),(460,Y+6),(W-20,Y+6),(W,160)],"dirt","cobblestone",amp=1); s.levels=[Y];
    s.pad(14,400,Y); s.pad(470,W-14,Y+6); s.street_rooms(80,390,Y,["barracks","armory","mess"],floors=(2,3),styles=[EMBER,RUST],widths=(34,50),fh=(10,11),gap=(14,24),roofs=("flat",),props=["sflsandbag","mi:tallOutpostCrate","sb:storage_10"]); s.street_rooms(500,780,Y+6,["home","kitchen","bunk","home|kitchen"],floors=(2,3),styles=[BRICK,WOOD],widths=(28,40),fh=(10,11),gap=(12,20),roofs=("gable",),props=["wflowerpot","mi:metroBench"])
    m.start(40,Y+1); s.log(28,Y,"ark_home","mem_leave","sflbeacon"); s.log(830,Y+6,"mem6_ring","mem6","sflstele"); [s.mid("sfllight_fire",x,Y+20,force=True) for x in(520,600,680,760)]
    s.enter("a",(200,Y,230,Y+12),{"radio":[["vilga","我的兵都在唱歌。没有人死。一个也没有。我以为我是天才。"]]}); s.enter("b",(430,Y,470,Y+20),{"radio":[["vilga","然后有人说，前面还有一座小镇。说它“在射程的误差之内”。"]]},{"shake":[4,1.5]}); s.enter("c",(700,Y,740,Y+20),{"radio":[["vilga","第三家。窗台上有一排花盆。"]]},{"flag":"m6_walk"})
    s.first=[["vilga","（录音）这是第一场胜利的早晨。空气很好，我记得很清楚。"]]; s.out(out,dump,world,sky,"/parallax/surface/scorched.parallax",175,((150,50,40),(255,140,80)),"/music/cinders.ogg",ambient=.75,lights="fire",step=34,surface=60)
    # the last library
    W,H=900,260; s=Level("sfllastlib","最后的图书馆",W,H,dict(SAND,rib=SAND["skirt"],line=SAND["trim2"],mass=SAND["slab"]),18); m=s.m; Y=50; s.hull(Y,235,ribs=112); s.levels=[Y]
    s.street_rooms(70,800,Y,["library|stacks","stacks|scribe","library","stacks","library|library"],floors=(5,8),styles=[SAND,HOLY,SAND],widths=(56,90),fh=(14,16),gap=(16,26),roofs=("dome","step"),props=["as:bookcase_1","as:deco_2","as:telescope_1","wflowerpot"],keep=((180,196),(400,416),(560,600),(700,716)))
    m.start(46,Y+1); s.log(34,Y,"ark_home","mem_leave","sflbeacon"); s.log(186,Y,"lib3_shelf1","lib3_shelf1"); s.log(406,Y,"lib3_shelf2","lib3_shelf2"); s.log(706,Y,"lib3_shelf3","lib3_shelf3"); s.log(576,Y,"lib3_cart","lib3_cart","sfllocker"); s.log(860,Y,"lib3_door","lib3_door","sflconsole")
    s.enter("a",(300,Y,330,Y+12),{"shake":[3,1]},{"radio":[["none","远处有什么倒塌了。架子上的书全都往外挪了半寸，又停住，好像在等你说可以。"]]}); s.first=[["none","你穿着软底鞋，因为这里是图书馆。外面的天空正在一块一块地暗下去。"]]
    s.out(out,dump,world,sky,"/parallax/sfl/inarchive.parallax",165,((40,40,80),(170,120,100)),"/music/by-the-fireplace.ogg",ambient=.7,lights="warm",step=30,surface=50)
    import battles; from c02 import space,g; Y=208
    c=battles.arena(out,"yard",91,[(700,-30,"destroyer",dict(cut=(0,.75),scale=1.6)),(1600,300,"dread",dict(cut=(0,.6),scale=.9)),(2300,-34,"ark_short",dict(cut=(.4,1),scale=.7,dmg=.3))],"c9_yard",P+"sflmorningstar","返回晨星号",[
      {"objective":"接近轨道船坞","radio":[["guild","前面就是。以前我们管它叫“幽灵航标”，绕着走，多收三成。"],["priest","教团的船在你右边。他们在唱歌，请不要按喇叭。"]],"until":{"type":"reach","at":[340,Y],"within":14},"spawn":[g("morningstar",1,delay=.5,near=[-180,74],nearGoal=[-120,74],friendly=True,params={"invulnerable":True,"facing":1,"cruiseSpeed":20})]},
      {"objective":"清除刚下线的战机","radio":[["wrench","这些机器出厂还不到五分钟。请允许我为它们感到遗憾，然后开火。"]],"spawn":[g("fighter",10,delay=2),g("mine",10,at=[800,Y],jitter=[80,50]),g("fighter",10,delay=10,afterKills=6,side=-1),g("gunboat",3,delay=14)],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"击沉两艘守卫驱逐舰","spawn":[g("destroyer",1,ahead=150,spread=8,delay=2),g("destroyer",1,ahead=150,spread=8,delay=9,side=-1),g("gunboat",4,delay=16)],"radio":[["hawk","它们装的是我们的炮管！那是同盟去年丢的货！"]],"until":{"type":"kill"},"start":[900,Y]},
      {"objective":"撕开船坞外壳：先打掉四座炮塔","spawn":[g("platform",1,delay=2,at=[2000,Y],params={"facing":1}),g("fighter",8,delay=14),g("gunboat",3,delay=30,side=-1),g("fighter",8,delay=44)],"radio":[["yiluo","外壳靠炮塔供盾。四座都灭掉，外壳就只是一块铁皮。"]],"until":{"type":"property","name":"sfl_platform_down"},"start":[1680,Y]}],
      [["wrench","外壳打开了。里面还亮着灯。它们……在加班。"],["hawk","准备空降。带上爆破筒。"]])
    space(world,sky,"yard",c,(210,110,60))
    c=battles.arena(out,"heir",97,[(900,300,"destroyer",dict(cut=(0,.75),scale=1.5)),(1900,-30,"destroyer",dict(cut=(.2,1),scale=1.6))],"x3_done",P+"sflmorningstar","返回晨星号",[
      {"objective":"进入演武场","radio":[["colonel","规则很简单：打到冒烟为止，不许打到冒火。"]],"until":{"type":"reach","at":[340,Y],"within":14}},
      {"objective":"第一场：领航会的护航队","radio":[["guild","他们能看见下一秒。不过我扣了他们的奖金，所以他们今天心不在焉。"]],"spawn":[g("gunboat",5,delay=2),g("fighter",8,delay=8)],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"第二场：教团与同盟的王牌","radio":[["priest","愿你……算了，加油。"]],"spawn":[g("fighter",9,delay=2),g("destroyer",1,ahead=150,spread=8,delay=8),g("fighter",9,delay=20,side=-1),g("destroyer",1,ahead=150,spread=8,delay=26,side=-1)],"until":{"type":"kill"},"start":[900,Y]},
      {"objective":"第三场：赤环旗舰","radio":[["enemy","元帅教过我们，左舷永远留一个空档。你知道空档在哪里吗？"]],"spawn":[g("dread",1,ahead=170,spread=4,params={"hpFactor":0.3},delay=3),g("gunboat",3,delay=14),g("fighter",8,delay=26,side=-1)],"until":{"type":"kill"},"start":[1400,Y]}],
      [["guild","好吧。船坞归会飞的那个人。钥匙在这里。租金另谈。"],["wrench","我还是会排班的。"]])
    space(world,sky,"heir",c,(120,150,190))
