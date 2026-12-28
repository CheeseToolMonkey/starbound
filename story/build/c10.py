"""第十章 环墓；往事 最后一次领航；间章四 七代人"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    S=("saimi","赛弥"); Y=("yiluo","伊洛"); H=("hawk","雷恩·霍克")
    quest("sfl2_q1","环墓 · 先有墓碑","《群星志》这一页是空白的。编者在页脚写道：“^orange;我去过。我不记得了。请不要相信我以前写的。^reset;”\n\n赛弥说，最后一份证词在时间倒着流的地方。去那里的路，要从终点开始走。","你在墓碑上看见了自己的朋友。日期都是同一天，还没有到。",S,
      [st("到 ^orange;档案馆^reset; 见赛弥","c10_brief","sfl_saimi"),st("从船坞出发，前往 ^orange;环墓^reset;","c10_land","ms_launch"),st("走过 ^orange;七座墓碑^reset;","c10_graves",uids=[["c10_g1","tomb_g1"],["c10_g2","tomb_g2"],["c10_g3","tomb_g3"],["c10_g4","tomb_g4"],["c10_g5","tomb_g5"],["c10_g6","tomb_g6"]])],1600)
    quest("sfl2_q2","环墓 · 三段记忆","环墓里，结果总是先到。门先打开，然后你才需要去找钥匙。\n\n找到三段记忆：一位将军，一名仆从，一个囚徒。它们会告诉你，这座墓到底是给谁修的。","墓是空的。墓碑上的名字被人仔细地磨平过，又被人用指甲重新刻上去。那不是将军的名字。",S,
      [st("读取 ^orange;将军的记忆^reset;","c10_m1","tomb_m1"),st("读取 ^orange;仆从的记忆^reset;","c10_m2","tomb_m2"),st("读取 ^orange;囚徒的记忆^reset;","c10_m3","tomb_m3"),st("打开 ^orange;主墓室^reset;，击败衡律之影","c10_boss","tomb_core"),st("取走 ^orange;第七份证词^reset;","c10_test","tomb_core"),st("回 ^orange;档案馆^reset; 见赛弥","c10_done","sfl_saimi")],2400)
    quest("sfl2_m7","往事 · 最后一次领航","赛弥把灯关了，又打开，一共十一次。\n\n^orange;“我见过我自己的最后一天。你在里面。所以我一直知道你会来。”^reset;","赛弥把灯关了。这一次，没有再打开。黑暗里，她睡得很好。",S,
      [st("到 ^orange;档案馆^reset; 陪赛弥坐一会儿","m7_go","sfl_saimi"),st("走到 ^orange;驾驶舱^reset;","m7_walk","mem7_helm"),st("陪她看完 ^orange;最后一段航线^reset;","m7_done","mem7_helm")],1100)
    quest("sfl2_i4","千年间章 · 七代人","决战前的最后一个晚上。食堂里坐满了人，谁也没有说要去睡觉。\n\n伊洛把七份证词排成一排，发现背面连起来，是一条走廊。^orange;一万两千年，七代人，一个接一个。^reset;","走廊的尽头是食堂。灯亮着，大家都在。",Y,
      [st("在 ^orange;档案馆^reset; 把证词翻过来","i4_go","ms_table"),st("走过 ^orange;七代人^reset;","i4_walk","gen_7"),st("在走廊尽头，^orange;接过火种^reset;","i4_done","gen_7")],1100)
    R.saimi=[({"flags":["i3_done"],"no":["c10_brief"],"node":"q1"},{
      "q1":n(["你来了。你走进来以前，我说了一句“你来了”。这样比较节省时间。","第七份在环墓。那里的时间是倒着走的。我在那里不会头疼，因为在那里，记得以后，和记得以前，是一样的。"],o("为什么交给星之子？","q1b"),o("我们走。","q1c")),
      "q1b":n("因为我们会忘记。每一个星之子都会忘。他们以为这是病。……其实是有人很久以前，请我们忘掉的。他说，最安全的地方，是一个不记得自己保管过什么的人。",o("我们走。","q1c")),
      "q1c":n("你会在那里看见一些墓碑。请不要难过。那上面写的只是一种可能。我见过很多种，这一种里面，花最多。",o("出发。"),set=["c10_brief"])}),
     ({"flags":["c10_test"],"no":["c10_done"],"node":"q3"},{
      "q3":n(["名字。你看见名字了。","一万两千年，没有人叫过他的名字。大家叫他衡律，叫他神，叫他将军。难怪他一直在数数，他怕数到自己的时候，不知道该写什么。"],o("我们有七份证词了。","q3b")),
      "q3b":n(["嗯。这样，就有第四种结局了。我以前只看见过三种。","第四种，我看不见。……真好。我真的看不见。",["saimi","你晚一点能再来吗？我想给你看一段航线。很短的。"]],o("我会来的。",set=["c10_done"]))}),
     ({"flags":["c10_done"],"no":["m7_done"],"node":"m7"},{"m7":n(["坐这里。这个位子能看见所有的钟。","星之子记得自己的死，就像你记得生日。我一直没说，因为大家听了就会对我特别客气。"],o("（和她一起看）",set=["m7_go"],warp=P+"sflmemseven"),o("等一下。"))})]
    R.table.append(({"flags":["m7_done"],"no":["i4_done"],"node":"i4"},{"i4":n(["七份证词，七种字迹。正面是给我们看的。背面……背面是路。",["hawk","明天早上出发。今天晚上，你想看什么就看什么。"]],o("（把证词翻过来）",set=["i4_go"],warp=P+"sflgens"),o("再等一等。"))}))
    G=[("雷恩·霍克","他关上了一扇门，打开了一艘船。"),("伊洛","她的回信，寄到了。"),("嘶牙","很好吃。大家都这么说。"),("扳手","说明：很湿。"),("叶铎","他没有飞。他走过来的。"),("赛弥","她早就知道。她还是来了。")]
    for i,(a,b) in enumerate(G): note("tomb_g%d"%(i+1),"（一座还没有落灰的墓碑。）\n\n^orange;%s^reset;\n“%s”\n\n（日期是十一天以后。）"%(a,b))
    note("tomb_m1","【将军的记忆】\n\n“我打了四十年仗，记不清死了多少人。副官问我，我说，很多。\n临走前我去看了那个算数的囚徒。他说我七天以后会死。我说，那你数一下，看准不准。”","“他真的在数。他眼睛红红的。他是唯一一个为我数数的人。”")
    note("tomb_m2","【仆从的记忆】\n\n“他们让我们把将军复活。我负责倒液体。液体不够了，工头说，旁边牢房里那个也快死了，掺一点。\n掺了大半桶。”","“我看见那台机器睁开眼睛。它说的第一句话是：^orange;请问，今天死了多少人？^reset;\n那天晚上，我们起义了。”")
    note("tomb_m3","【囚徒的记忆】\n\n“我算出了长夜，也算出了没有人会信。我算出了一万两千年以后，有一个人会走到这里，读到这一行。\n^orange;我算不出这个人会做什么。^reset;我把这件事反复算了三遍，高兴得一晚上没睡。”")
    talk("tomb_core","prisoner",[{"flags":["c10_test"],"node":"z"},{"flags":["c10_boss"],"node":"a"},{"node":"no"}],
      no=n("（石棺的盖子开着。先有打开的棺材，然后才有埋进去的人。）",who="none"),
      a=n(["（石棺是空的，只有最后一段影像。那个人刮了胡子，穿着一件干净的衬衫。）","第七份证词。最后一份，所以我打扮了一下。星之子，谢谢你们愿意替我忘记。","证词是我的名字：“^orange;律安。^reset;”我妈妈取的。意思是，算得清楚，睡得安稳。","如果有一天，你见到那台以为自己是将军的机器，请不要关掉它。请叫它一声。它可能会吓一跳。它已经很久没有睡过觉了。"],o("（收好第七份证词）",set=["c10_test","t_novakid"])),
      z=n("（影像里的人躺下来，把手枕在脑后，闭上了眼睛。）",who="none"))
    talk("mem7","saimi",[{"flags":["m7_done"],"node":"z"},{"node":"a"}],
      a=n(["这是我的最后一次领航。你看，仪表都是暗的，可是星星很亮。","以前我每次看到这里，都会听见有人坐在我旁边。我不知道是谁。我只记得那个人的呼吸，很稳。"],o("（坐下）","b")),
      b=n(["……啊。原来是你。","我以为记得自己的死，是一件孤单的事。原来只是因为还没有轮到你坐下来。"],o("那一天是什么时候？","c"),o("我会一直坐在这里。","e")),
      c=n("不告诉你。你会对我特别客气。……你看，天亮了。",o("（看着星星）",set=["m7_walk","m7_done"],warp=P+"sflmsarchive")),
      e=n("我知道。我说过，我一直都知道。……你看，天亮了。",o("（看着星星）",set=["m7_walk","m7_done"],warp=P+"sflmsarchive")),
      z=n("（天已经亮了。）",o("（离开）",warp=P+"sflmsarchive")))
    N=["第一代 · 信使\n\n“船坞着火了。我把消息送到最后一座营地：起义赢了，将军是假的，请记住囚徒的名字。\n营地里只剩下一个孩子。我就告诉了那个孩子。”","第二代 · 画匠\n\n“我不识字，所以我把它画在门上。两群有翅膀的人，推着一块大石头。他们用布把它盖起来了。盖起来也好，颜色不会褪。”","第三代 · 抄书人\n\n“我抄了四十年，手抄坏了。有一句话我不同意，可是我还是抄对了。”","第四代 · 猎人\n\n“我听不懂。但是那个人唱得真好听。我把歌教给孩子们，歌词改成了怎么炖肉。”","第五代 · 铁匠\n\n“第七百二十次醒来。我又忘了。但是锤子上刻着：别忘了。我不知道别忘了什么，所以我每天都很认真地想。”","第六代 · 实验员\n\n“他们让我销毁那份档案。我写了‘已销毁’，然后把它放进了我女儿的书包。”"]
    for i,t in enumerate(N): note("gen_%d"%(i+1),"【"+t.split("\n\n")[0]+"】\n\n"+t.split("\n\n")[1])
    talk("gen_7","yiluo",[{"flags":["i4_done"],"node":"z"},{"node":"a"}],
      a=n(["第七代。这一页是空的。",["hawk","因为还没有写。"],["siya","因为大家还在吃饭！"],["wrench","报告：我们缺一个人。椅子已经留好。"],["saimi","坐这里。汤是热的。"]],o("（坐下）","b")),
      b=n(["明天之后，我会把今天晚上写下来。不写谁赢了，只写谁坐在谁旁边，汤是什么味道。","有人会读到的。总会有人读到的。"],o("（吃饭）",set=["i4_walk","i4_done"],warp=P+"sflmsarchive")),
      z=n("（汤还是热的。）",o("（回去）",warp=P+"sflmsarchive")))
    dest("环墓，时间倒流之地","sfltomb","c10_brief","c10_test")
def maps(out,dump,world,sky):
    T=dict(OBSID); W,H=1600,560; s=Level("sfltomb","环墓",W,H,T,1010); m=s.m; Y=60; s.hull(Y,530,ribs=160); s.levels=[Y]; c=800; R=170; cy=Y+260; yy,xx=np.mgrid[0:m.h,0:m.w]
    for r0,r1,mt in((R,R+12,"precursorsloped"),(R+4,R+7,"slopedshinygold"),(R-34,R-28,HO+"10"),(70,76,"precursordetail"),(0,70,HO+"6"),(34,37,AS+"8")): s.ring(c,cy,r0,r1,mt)
    for a in range(24): t=a*math.pi/12; s.beam(c+78*math.cos(t),cy+78*math.sin(t),c+R*math.cos(t),cy+R*math.sin(t),2 if a%2 else 5,"precursorpipe")
    r=np.random.default_rng(3); [s.put("sflorb",int(c+q*math.cos(t)),int(cy+q*math.sin(t))) for t,q in zip(r.uniform(0,6.28,50),r.uniform(6,160,50))]
    T1,T2,T3=Y+110,Y+226,Y+340
    for a,b,y in((14,560,T1),(1040,W-14,T1),(14,560,T2),(1040,W-14,T2),(14,560,T3)): s.terrace(a,b,y,10)
    s.shaft(576,T2,T3,()); s.shaft(40,T1,T2,()); s.shaft(576,Y,T1,()); s.shaft(1002,Y,T2,(T1,))
    kw=dict(styles=[OBSID,SAND,HOLY],props=["precursorobelisk","precursorcrystal2","ho:deco_4","sflurn","precursorpillar1","as:deco_2"],roofs=("step","dome","flat"),widths=(44,72),fh=(13,15),gap=(16,26))
    s.street_rooms(300,550,T3,["crypt","precursor","crypt|precursor"],floors=(3,5),**kw); s.street_rooms(90,550,T2,["precursor","scribe","crypt","library"],floors=(3,5),keep=((280,320),),**kw); s.street_rooms(70,560,T1,["crypt","chapel","precursor"],floors=(3,5),keep=((280,320),),**kw); s.street_rooms(60,550,Y,["ruin","crypt","precursor"],floors=(4,6),keep=((280,320),),**kw)
    s.street_rooms(1060,W-30,T1,["precursor","scribe","crypt","sealab"],floors=(3,5),keep=((1300,1340),),**kw); s.street_rooms(1060,W-30,T2,["library","precursor","chapel"],floors=(3,6),keep=((1300,1340),),**kw); s.street_rooms(1060,W-30,Y,["crypt","ruin","precursor"],floors=(4,6),**kw)
    m.start(50,T3+1); s.log(34,T3,"ark_home","home_beacon","sflbeacon"); [s.log(90+i*32,T3,"tomb_g%d"%(i+1),"tomb_g%d"%(i+1),"sflstele",flag="c10_g%d"%(i+1)) for i in range(6)]; [s.scatter(76+i*32,86+i*32,T3,["wflowerpot"],1) for i in range(6)]
    s.on("gr",{"flags":["c10_g%d"%i for i in range(1,7)],"no":["c10_graves"]},{"flag":"c10_graves"},{"delay":2,"radio":[["saimi","没有你的。我找过了。每一次都没有你的。"]]})
    for i,(x,y) in enumerate(((300,T1),(1320,T1),(1320,T2))): s.log(x,y,"tomb_m%d"%(i+1),"tomb_m%d"%(i+1),"sflstele",flag="c10_m%d"%(i+1))
    s.log(960,Y,"tomb_core","tomb_core","sflconsole"); s.pillars(640,980,Y,Y+70,80,7); [s.mid("precursorobelisk",x,Y,force=True) for x in(660,760,860,940)]
    for i,(k,x,y,n_) in enumerate((("shade",420,T3,3),("shade",400,T2,3),("shadew",200,T2,2),("shade",200,T1,4),("shadew",450,T1,2),("shade",400,Y,3),("shade",1180,T1,3),("shadew",1450,T1,2),("shade",1200,T2,4),("knight",1460,T2,2))): d=-1 if (y==T2 and x<600) else 1; s.fight("t%d"%i,(x-70*d-20,y,x-70*d+20,y+14),F(k,"t%d"%i,[x,y+3],n_),*([{"radio":[["enemy","你已经打倒我们了。现在，请开始。"]]}] if i==0 else []),flags=["c10_graves"] if i==0 else [])
    s.boss("c10_boss",["c10_m1","c10_m2","c10_m3"],(630,Y,940,Y+40),B("sfltitan_shadow","boss",[800,Y+44]),[["none","石棺上方，所有的指针同时开始倒转。影子站起来，拿着和你一样的武器，摆出和你一样的姿势。"],["heng","这一仗你已经赢了，<player>。我只是想看看，你是怎么赢的。"]],[["heng","……原来是这样。没有规律。你自己也不知道，对吗？"]],"击败衡律之影",win=[{"money":1700}])
    s.first=[["none","你听见自己的脚步声，然后才迈出脚。面前是六座墓碑，碑前的花还是新的。"],["saimi","往前走，就是往回走。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_timeless.parallax",155,((25,15,50),(110,80,140)),"/music/aeon.ogg",ambient=.6,lights="cool",step=36,gravity=62)
    # the last pilotage
    W,H=520,200; s=Level("sflmemseven","最后一次领航",W,H,dict(TITAN),19); m=s.m; Y=50; s.levels=[Y];
    m.rect(0,Y-10,W,10,TITAN["shell"]); m.rect(0,Y-1,W,1,TITAN["street"]); m.rect(0,Y+76,W,8,TITAN["shell"]); m.rect(0,Y,8,76,TITAN["shell"]); m.rect(W-8,Y,8,76,TITAN["shell"])
    for x in range(8,W-8,56): m.rect(x,Y,8,76,TITAN["rib"],"bg"); m.rect(x+8,Y,48,14,TITAN["back"],"bg"); m.rect(x+8,Y+58,48,18,TITAN["back"],"bg")
    s.furnish(70,180,Y,18,"control"); s.furnish(200,300,Y,18,"server"); s.furnish(320,400,Y,18,"control"); s.mid("sflx_c10_dial",190,Y); m.start(40,Y+1); s.log(26,Y,"ark_home","mem_leave","sflbeacon"); s.log(440,Y,"mem7_helm","mem7","sflconsole"); s.who("saimi",456,Y,"mem7_s","mem7")
    s.enter("a",(150,Y,180,Y+12),{"radio":[["saimi","这艘船还没有造。你走路小心，前面第三块地板以后会松。"]]}); s.enter("b",(300,Y,330,Y+12),{"flag":"m7_walk"},{"radio":[["saimi","这里本来应该很害怕的。我每次都在这里害怕。今天没有。"]]}); s.first=[["none","舷窗外面全是星星，近得好像伸手就能碰到。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_illuminated.parallax",130,((10,10,40),(60,50,120)),"/music/voyager.ogg",ambient=.65,lights="cool",step=30)
    # seven generations
    W,H=1100,170; s=Level("sflgens","七代人",W,H,dict(SAND,mass=SAND["slab"],rib=SAND["skirt"],line=SAND["trim2"]),20); m=s.m; Y=44; s.hull(Y,140,ribs=156); s.levels=[Y]
    for i,(st,k) in enumerate(((EMBER,"cargo|bunk"),(AZTEC,"studio|crypt"),(WOOD,"scribe|library"),(FLORA,"kitchen|green"),(ROYAL,"work|keephall"),(WHITE,"lab|office"),(TITAN,"mess|kitchen"))): s.house(40+i*146,Y,120,[k],22,st,"flat"); s.log(100+i*146,Y,"gen_%d"%(i+1),"gen_%d"%(i+1),"sflstele" if i<6 else "sflholotable")
    for i,ch in enumerate(("hawk","yiluo","siya","wrench","yeduo","saimi")): s.who(ch,950+i*8,Y,"gen_"+ch,"gen_7")
    m.start(26,Y+1); s.log(16,Y,"ark_home","mem_leave","sflbeacon"); s.enter("a",(860,Y,890,Y+12),{"flag":"i4_walk"},{"radio":[["none","最后一扇门后面有炖肉的味道。"]]}); s.first=[["none","走廊很长。每一扇门后面都亮着一盏灯，灯是同一盏。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_runicDesert.parallax",180,((60,50,90),(200,160,110)),"/music/Ever_So_Friendly.ogg",ambient=.8,lights="warm",step=24)
