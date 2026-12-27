"""终章 终律：舰战、先驱者的城市、衡律、将军与囚徒、四个结局"""
from chap import *
from ms import *
P="InstanceWorld:"
END=("end_dark","end_home","end_crown","end_name")
def texts():
    H=("hawk","雷恩·霍克"); S=("saimi","赛弥"); Y=("yiluo","伊洛"); U=("saimi","赛弥")
    quest("sfl2_s1","终律 · 月亮那么大的灯","《群星志》最后一页：“^orange;终律号。先驱者的旗舰，大小相当于一颗月亮，里面有一座城市。城里没有人，灯一直开着。^reset;”\n\n下面有一行新的字，墨水还没有干，是你自己的笔迹：“我去看看。”","护卫舰停在一条空荡荡的大街上。路灯一盏接一盏亮起来，像在迎接下班回家的人。",H,
      [st("到 ^orange;舰桥^reset; 向大家告别","c12_brief","sfl_hawk"),st("驾驶护卫舰 ^orange;穿过火力网^reset;","c12_gate","ms_launch"),st("降落到 ^orange;终律号^reset; 的城市","c12_land","ms_launch")],3000)
    quest("sfl2_s2","终律 · 来自明天的信号","城市正中间有一座发射塔。它可以把一段话送到任何地方，也可以送到任何时候。\n\n你忽然想起来，这个故事是怎么开始的。","信号发出去了。三年以前，有一个人正坐在自己的船上，听见了它。",U,
      [st("找到 ^orange;发射塔^reset;，向过去呼救","c12_signal","city_tower"),st("把七位同伴的 ^orange;七段旋律^reset; 奏响","c12_song",uids=[["c12_s1","city_s1"],["c12_s2","city_s2"],["c12_s3","city_s3"],["c12_s4","city_s4"],["c12_s5","city_s5"],["c12_s6","city_s6"],["c12_s7","city_s7"]])],2000)
    quest("sfl2_s3","终律 · 算错的那一行","七段旋律互相不搭，合在一起，吵得要命。衡律第一次算不出下一个音符。\n\n城市的灯全暗了。核心的门，自己开了。","故事结束了。《群星志》多了一页，写它的人是你。",S,
      [st("走进 ^orange;核心^reset;，击败衡律","c12_b1","core_seat"),st("击败 ^orange;将军^reset;","c12_b2","core_seat"),st("做出 ^orange;最后的选择^reset;","c12_choice","core_seat"),st("回到 ^orange;晨星号舰桥^reset;","c12_done","sfl_hawk")],8000)
    quest("sfl2_s4","群星志 · 尾声","霍克泡好了茶。真的茶。\n\n大家都在，有人在吵架，有人在补觉。每一个人都想跟你说一句话。","《群星志》完。编者按：以上内容若有错误，欢迎来信指正。我们会很高兴。",H,
      [st("到 ^orange;档案馆^reset; 见伊洛","ep_1","sfl_yiluo"),st("到 ^orange;夜市^reset; 见嘶牙","ep_2","sfl_siya"),st("到 ^orange;工坊^reset; 见扳手","ep_3","sfl_wrench"),st("到 ^orange;礼拜堂^reset; 见叶铎","ep_4","sfl_yeduo"),st("到 ^orange;档案馆^reset; 见赛弥","ep_5","sfl_saimi"),st("回 ^orange;舰桥^reset; 喝茶","ep_6","sfl_hawk")],5000)
    R.hawk.append(({"flags":["c11_done"],"no":["c12_brief"],"node":"s1"},{
      "s1":n(["就是它。我还以为月亮出来了。",["yiluo","先驱者把它造得像一座城，因为他们打算在里面住一辈子。"],["siya","嘶牙做了便当。两份。一份给你，一份给那个不睡觉的人。"],["wrench","护卫舰的补丁我重新补过了。这次的形状像一只飞起来的鸭子。"],["yeduo","念名字的册子我带来了。今天我一个也不打算念。"]],o("（看向赛弥）","s1b")),
      "s1b":n([["saimi","第三声钟响的时候，我会想去按一个按钮。星之子可以把它关在自己身体里。我见过，那样能赢。","可是我不想。请你到时候拦住我。"]],o("我会拦住你。",set=["c12_brief"]))}))
    R.hawk.append(({"flags":["c12_choice"],"no":["c12_done"],"node":"s9"},{
      "s9":n("回来了。……我数了一下，一个不少。连那只猫也在。",o("（坐下）","s9a",flags=["end_dark"]),o("（坐下）","s9b",flags=["end_home"]),o("（坐下）","s9c",flags=["end_crown"]),o("（坐下）","s9d",flags=["end_name"])),
      "s9a":n("星门塌下去的时候，所有的忆砂同时变成了普通的沙子。领航员们都哭了，然后其中一个问，左边是哪边？我们得重新学习认路了。这个东西给你，是从残骸里捡的。",o("收下。",vision="end_dark",set=["c12_done"]),give=[{"name":"soluskatana","count":1,"parameters":{"shortdescription":"^orange;终律残刃^reset;","description":"从终律号的龙骨上断下来的一截。它不再预言任何事。","level":8}}]),
      "s9b":n("舰队从门里穿过去了，一万艘，整整齐齐，像放学。伊洛说她想跟去看看。她只带了一个书包。这根法杖是他们留下的谢礼。",o("收下。",vision="end_home",set=["c12_done"]),give=[{"name":"kluexstaff","count":1,"parameters":{"shortdescription":"^cyan;核心法杖^reset;","description":"终律号核心的钥匙。门已经关上了，它偶尔还会发热，像有人在另一边敲门。","level":8}}]),
      "s9c":n("战争停了。你说停，就停了。所有人都很安静，安静得我有点不习惯。……<player>，今天早上你说了一句“霍克会把茶洒掉”。然后我就洒了。请你，偶尔也算错一次吧。",o("收下信标。",vision="end_crown",set=["c12_done"]),give=[{"name":"miniknoglauncher","count":1,"parameters":{"shortdescription":"^red;终律信标^reset;","description":"对准目标，终律号会替您完成剩下的事。它很乐意。","level":8}}]),
      "s9d":n("灯是一盏一盏关的。它关得很慢，每关一盏，就念一个名字。念了三天三夜，全宇宙都在听。最后它念了自己的名字，然后说，晚安。这件披风和这把琴，是在那张小板凳上找到的。",o("收下。",vision="end_name",set=["c12_done"]),give=[{"name":"harp","count":1},{"name":"darkcapeback","count":1,"parameters":{"shortdescription":"^yellow;律安的披风^reset;","description":"一件洗得很干净的旧披风。口袋里有一张纸条：“第八件，请收下。”"}}])}))
    # --- the tower
    talk("city_tower","none",[{"flags":["c12_signal"],"node":"z"},{"node":"a"}],
      a=n(["（发射塔的话筒很旧，旁边放着一张小板凳。日期旋钮停在三年以前。）","（你忽然发现，你知道自己要说什么。你早就听过了。）"],o("“……这里是方舟晨星号……”","b")),
      b=n("（钟声从城市下面传上来。第一声。）",o("“……第三声钟响的时候……”","c")),
      c=n(["（第二声。你回过头，赛弥站在核心的控制台前面，手抬起来了。第三声。）",["saimi","对不起。我还是想按。这样大家都不用打了。"]],o("“……别让她按下去……”","e")),
      e=n(["（你说完这句话，松开话筒，跑过去，抓住了她的手。）",["saimi","……你抓得好紧。我见过这里。我以前一直以为，这里是结局。"],["saimi","原来只是信号的结尾。"]],o("信号发出去了。",set=["c12_signal"])),
      z=n("（信号灯还在闪。它正在去往三年以前的路上。）"))
    M=[("hawk","霍克，口琴","一首地球的老歌。他只记得前半段，后半段是吹口哨。"),("yiluo","伊洛，三弦","低，高，中。老师改卷子的时候哼的那一首。"),("siya","嘶牙，锅","怎么炖肉。节奏很准，因为不准就会糊。"),("wrench","扳手，铁锤","一千个早晨的敲打声。第一千零一下，故意敲错了。"),("yeduo","叶铎，圣歌","词改过了。原来那句“飞向你”，现在唱成“走回家”。"),("rebel","柯拉，怀表","滴答。滴答。然后是七个人的脚步声。"),("saimi","赛弥，没有乐器","她安静了四拍。那四拍是整首曲子里最好听的地方。")]
    for i,(who,a,b) in enumerate(M): note("city_s%d"%(i+1),["none","【"+a+"】\n\n"+b])
    talk("core_seat","heng",[{"flags":["c12_choice"],"node":"z"},{"flags":["c12_b2","t_hylotl","t_floran","t_glitch","t_avian","t_apex","t_human","t_novakid"],"node":"a"},{"flags":["c12_b2"],"node":"a0"},{"node":"no"}],
      no=n("（舰桥正中间的椅子。椅子前面的地板磨得很亮，有人在这里来回走了一万两千年。）",who="none"),
      a0=n(["……我输了。这是第三次算错。请告诉我，接下来该怎么做？我已经很久没有问过这个问题了。"],o("我来决定。","c")),
      a=n(["（将军的盔甲碎在地上。里面站着一个没有刮胡子的人，光着脚，手里还攥着一支笔。）","我赢了四百一十七场仗。可是我想不起来我的佩剑是什么样子。我想不起来我的士兵长什么样，只记得他们的数目。","……将军，会数这个吗？"],o("（把七份证词交给他）","b"),o("我来决定。","c")),
      b=n(["“长夜有人在喂。”……“它看不见不做梦的人。”……“只能劝说。”……这是我的字。","“它以为自己在救人。”……“被同一条线拴着。”……“用我的记忆补上的。”……"],o("（念出第七份：律安）","b2")),
      b2=n(["……","那是我妈妈取的名字。算得清楚，睡得安稳。",["prisoner","我算出长夜，是想提醒大家带件外套。我怎么会，变成了长夜。"]],o("律安，可以休息了。","b3")),
      b3=n(["我还有很多灯没有关。请让我自己来。我记得每一盏在哪里，也记得每一个人的名字。","如果可以的话，我想念给大家听。会有点长。"],o("念吧，我们都在。【昭雪】",set=["end_name","c12_choice"],warp=P+"sflmsbridge"),o("……再等一下。","c")),
      c=n("（椅子前面有三个开关。第四个地方空着，只有一道浅浅的、像是用指甲刻出来的线。）",o("毁掉核心，让舰队和忆砂一起熄灭。【熄灭】",set=["end_dark","c12_choice"],warp=P+"sflmsbridge"),o("修好核心，送他们回原来的宇宙。【归乡】",set=["end_home","c12_choice"],warp=P+"sflmsbridge"),o("坐上那把椅子，由你来算。【接管】",set=["end_crown","c12_choice"],warp=P+"sflmsbridge"),o("再想一想。")),
      z=n("（椅子空着。灯很暗。）",who="none"))
    # --- epilogue: everybody says one thing
    def ep(lst,i,**nodes): lst.append(({"flags":["c12_done"]+(["ep_%d"%(i-1)] if i>1 else []),"no":["ep_%d"%i],"node":"ep"},nodes))
    fin=lambda i,t="（告别）":o(t,set=["ep_%d"%i])
    ep(R.yil,1,ep=n(["我在写《群星志》的最后一章。前面的错误我一个都没有改，因为写错的地方，比较像真的。","老师的图书馆下个月开放。第一条规矩：借书不用登记。第二条规矩：喝茶脱鞋。"],o("你要跟舰队走吗？","ep2",flags=["end_home"]),fin(1)),ep2=n("嗯。我想看看另一个宇宙的图书馆几点关门。我会写信的。邮戳可能会很奇怪。",fin(1)))
    ep(R.siya,2,ep=n(["嘶牙开了一家店！店名叫“客人不是菜”！老刺说名字不好，嘶牙说名字很清楚！","你的那一份永远免费。猎主的那一份也留着，摆在门口，提醒大家要有礼貌。"],fin(2)))
    ep(R.wrench,3,ep=n(["报告：今天是第四天。明天是第五天。我查过了，后面还有。","榫头来信说，王国开始下雨了。他们不知道雨要怎么停，正在开会。"],o("王国还在循环吗？","ep2",flags=["c5_dream"]),fin(3)),ep2=n("是的。但是榫头每次都会在墙上多写一行。昨天那行写着：“扳手来过了，带了伞。”",fin(3)))
    ep(R.yeduo,4,ep=n(["今天的名册是空的。我站在讲台上，不知道该念什么，就念了菜单。大家都很感动。","小榆看到海了。她说，没有塔高，但是比较大。"],fin(4)))
    ep(R.saimi,5,ep=n(["你来了。……我没有先说。我是看见你走进来，才说的。","明天会发生什么，我不知道了。所以我今天很早就醒了，躺在那里，很高兴。"],o("你的眼睛？","ep2",flags=["end_dark"]),fin(5)),ep2=n("看不见了。没关系，星星本来就不用看，听得见。你呼吸很稳，我一听就知道是你。",fin(5)))
    R.hawk.append(({"flags":["ep_5"],"no":["ep_6"],"node":"e6"},{
      "e6":n(["真的茶。从地球带出来的，藏了四十年，已经没有味道了。","那扇门我拆了。扳手拿去做了一张桌子，就是你手边这一张。","窗外还是那些星星，不过今天没有人告诉它们该怎么排。"],o("晨星号接下来去哪里？","e7")),
      "e7":n("不知道。真好，对吧？……<ship>已经加满了油。你想去哪里，就去哪里。群星都在那里，慢慢看。",o("（干杯）",set=["ep_6"]))}))
    R.hawk.append(({"flags":["ep_6"],"node":"e8"},{"e8":n("茶还有。灯给你留着。",o("谢谢，舰长。"))}))
    dest("终律号外围（舰战）",">f1","c12_brief","c12_gate"); R.dests[-1]["nodes"]=copilot("f1","sflfinal","穿过月亮的火力网。"); dest("终律号，沉睡之城","sflcity","c12_gate","c12_choice"); link("sflcity","sflcore","city_core"); link("sflcore","sflcity","ark_home"); R.battles+=["sflfinal"]
def maps(out,dump,world,sky):
    # ---------------- the sleeping city
    W,H=2200,560; s=Level("sflcity","终律号，沉睡之城",W,H,dict(HOLY),1212); m=s.m; Y=80; s.hull(Y,530,ribs=220); s.levels=[Y]; T1,T2=Y+90,Y+180
    s.skyline(14,W-14,Y,180,400,[HO+"4",HA+"1",BL+"7"],[AS+"11",BL+"12",HO+"10"],lit=.4)
    for a,b,y in((200,760,T1),(1240,1960,T1),(300,700,T2),(1340,1860,T2)): s.terrace(a,b,y,9)
    s.shaft(774,Y,T1,()); s.shaft(270,T1,T2,()); s.shaft(1210,Y,T1,()); s.shaft(1874,T1,T2,())
    kw=dict(props=["precursorobelisk","wflowerpot","precursorcrystal2","as:deco_2","ha:deco_6","ho:deco_4"],widths=(42,72),fh=(12,14),gap=(12,22),roofs=("dome","step","dome","flat"))
    s.street_rooms(100,750,Y,["homesand","library","chapel","tea","kitchen","class","homelunar"],floors=(4,7),styles=[HOLY,SAND,SEA],keep=((330,370),(560,600)),**kw); s.street_rooms(1250,2040,Y,["studio","library","noble","precursor","class","palace"],floors=(4,7),styles=[SEA,HOLY,SAND],keep=((1420,1460),(1700,1740)),**kw)
    s.street_rooms(300,750,T1,["homelunar","tea","scribe","dojo"],floors=(3,5),styles=[SAND,HOLY],keep=((500,540),),**kw); s.street_rooms(1250,1860,T1,["precursor","library","homesand","sealab"],floors=(3,5),styles=[HOLY,OBSID],keep=((1550,1590),),**kw)
    s.street_rooms(310,690,T2,["chapel","library","palace"],floors=(3,5),styles=[HOLY,SAND],keep=((480,520),),**kw); s.street_rooms(1350,1850,T2,["precursor","chapel","scribe"],floors=(3,5),styles=[OBSID,HOLY],keep=((1600,1640),),**kw)
    # the plaza with the transmitter in the middle
    c=990
    for i in range(300): w=int(44-34*i/300); m.rect(c-w//2,Y+i,w,1,"precursorsloped","bg"); m.rect(c-w//2,Y+i,2,1,"slopedshinygold","bg"); m.rect(c+w//2-2,Y+i,2,1,"slopedshinygold","bg")
    for k in range(Y+30,Y+290,34): m.rect(c-30,k,60,3,"precursordetail","bg"); m.rect(c-3,k+8,6,14,AS+"11","bg")
    for r0,r1,mt in((40,48,"precursorsloped"),(43,45,"slopedshinygold"),(18,24,"slopedshinygold"),(0,10,AS+"11")): s.ring(c,Y+330,r0,r1,mt)
    for k in(0,1): m.rect(c-60+k*4,Y+k,120-k*8,1,HOLY["street"])
    s.log(c-2,Y+2,"city_tower","city_tower","sflconsole"); s.mid("sflstatue",890,Y,force=True); s.mid("sflstatue",1110,Y,force=True); s.scatter(800,960,Y,["wflowerpot","mi:metroBench","precursorobelisk"],.7); s.scatter(1030,1180,Y,["wflowerpot","mi:metroBench","precursorobelisk"],.7)
    m.start(52,Y+1); s.log(38,Y,"ark_home","home_beacon","sflbeacon"); s.enter("ld",(70,Y,120,Y+14),{"flag":"c12_land"})
    CH=("hawk","yiluo","siya","wrench","yeduo","rebel","saimi")
    for i,(x,y) in enumerate(((350,Y),(520,T1),(500,T2),(1440,Y),(1570,T1),(1620,T2),(1720,Y))): s.log(x,y,"city_s%d"%(i+1),"city_s%d"%(i+1),"sflstele",flag="c12_s%d"%(i+1)); s.who(CH[i],x+14,y,"city_p%d"%(i+1),"city_s%d"%(i+1))
    s.on("song",{"flags":["c12_s%d"%i for i in range(1,8)]+["c12_signal"],"no":["c12_song"]},{"flag":"c12_song"},{"delay":1.5,"shake":[3,2]},{"delay":2,"radio":[["heng","这是什么声音？没有调号，没有拍子，没有出现在任何记录里。下一个音符是……是……"],["heng","……我不知道。"],["saimi","门开了。在城市的最东边。"]]})
    for i,(k,x,y,n_) in enumerate((("shade",250,Y,3),("knight",460,Y,3),("omen",680,Y,3),("shadew",620,T1,2),("ice",400,T1,4),("omen",600,T2,3),("shade",1340,Y,4),("techm",1540,Y,3),("shadew",1880,Y,2),("knight",1440,T1,3),("suns",1700,T1,4),("shadew",1500,T2,2),("omen",1760,T2,3))): s.fight("e%d"%i,(x-80,y,x-36,y+14),F(k,"e%d"%i,[x,y+3],n_),*([{"radio":[["heng","欢迎来到我家。请随便坐。不要碰灯。"]]}] if i==0 else []))
    s.thing("sflhatch",2110,Y,"city_core",reuse=True,need=["c12_song"],needText=[["none","（核心的门。门上没有锁，只有一个声音在数数。它数得很稳，还没有被打断。）"]],warp=P+"sflcore")
    s.first=[["none","这里是一座城市。有面包店，有学校，有晾衣绳。灯全亮着，一个人也没有。每扇门上都贴着一张纸：“^orange;暂时外出。^reset;”"],["yiluo","他们真的以为还会回来。……中间那座塔是发射塔。去那里。"]]
    s.out(out,dump,world,sky,"/parallax/sfl/inarchive.parallax",165,((15,20,50),(80,90,150)),"/music/voyager.ogg",ambient=.6,lights="cool",step=40)
    # ---------------- the core
    W,H=900,420; s=Level("sflcore","终律核心",W,H,dict(OBSID),1213); m=s.m; Y=70; s.hull(Y,395,ribs=150); s.levels=[Y]; c=450; cy=Y+170; yy,xx=np.mgrid[0:m.h,0:m.w]
    for r0,r1,mt in((130,142,"precursorsloped"),(134,137,"slopedshinygold"),(96,101,HO+"10"),(58,64,"precursordetail"),(0,58,HO+"6"),(24,27,AS+"8")): s.ring(c,cy,r0,r1,mt)
    for a in range(16): t=a*math.pi/8; s.beam(c+64*math.cos(t),cy+64*math.sin(t),c+130*math.cos(t),cy+130*math.sin(t),5,"precursorpipe")
    for q in(-1,1):
        for k in range(4): x=c+q*(170+k*56); m.rect(x-5,Y,10,250-k*36,"precursorsloped","bg"); m.rect(x-1,Y,2,250-k*36,"slopedshinygold","bg"); s.mid("sflglass%d"%(1+k%2),x+q*28,Y+16,force=True)
    for i in range(5): m.rect(c-46+i*4,Y+i,92-i*8,1,HO+"3")
    m.start(56,Y+1); s.log(40,Y,"ark_home","home_beacon","sflbeacon"); s.log(c,Y+5,"core_seat","core_seat","sflconsole"); s.scatter(80,200,Y,["precursorobelisk","precursorcrystal3","precursormonitorhuge"],.6); s.scatter(700,860,Y,["precursorobelisk","precursorcrystal3","precursormonitorhuge"],.6)
    s.on("bossin",{"enter":[220,Y,680,Y+40],"no":["c12_b1"]},{"objective":"击败衡律"},{"radio":[["heng","你来了。我没有算出你会来。我很……我不知道这个词。请稍等，我查一下。"],["heng","“高兴”。好奇怪的词。那么，开始吧。这也是为了救你。"]]},{"checkpoint":[230,Y+2]},{"delay":4,**B("sfltitan_heng","boss",[c,Y+40],params={"arena":[180,720]})})
    s.on("b1",{"dead":"boss","no":["c12_b1"]},{"flag":"c12_b1"},{"shake":[4,2]},{"money":2500},{"delay":2.5,"radio":[["heng","错误。错误。……士兵，把我的剑拿来。我是将军。我一直都是将军。"],["yeduo","将军的盔甲自己站起来了。小心！"]]})
    s.on("boss2in",{"enter":[180,Y,720,Y+60],"flags":["c12_b1"],"no":["c12_b2"]},{"objective":"击败将军"},{"delay":7,**B("sfltitan_general","boss2",[c+80,Y+36],params={"arena":[180,720]})})
    s.on("b2",{"dead":"boss2","no":["c12_b2"]},{"flag":"c12_b2"},{"shake":[3,1.5]},{"money":2500},{"delay":2,"radio":[["none","盔甲碎了一地。里面没有将军。"],["prisoner","……请问，今天，死了多少人？"]]})
    s.targets+=[{"when":{"no":["c12_b1"]},"groups":["boss"],"at":[c,Y+6]},{"when":{"flags":["c12_b1"],"no":["c12_b2"]},"groups":["boss2"],"at":[c,Y+6]}]
    s.first=[["none","核心比你想的要小。一间圆形的房间，一把椅子，椅子前面的地板磨得很亮。"]]
    s.out(out,dump,world,sky,"/parallax/sfl/inarchive.parallax",165,((40,10,40),(150,60,90)),"/music/elegy-of-the-star.ogg",ambient=.65,lights="cool",step=34)
    import battles; from c02 import space,g; Y=208
    c=battles.arena(out,"final",121,[(600,300,"destroyer",dict(cut=(0,.75),scale=1.6)),(1400,-34,"dread",dict(cut=(0,.6),scale=1)),(2200,300,"ark_short",dict(cut=(.4,1),scale=.7,dmg=.3)),(2900,-30,"destroyer",dict(cut=(.2,1),scale=1.6))],"c12_gate",P+"sflcity","降落到终律号",[
      {"objective":"飞向终律号","radio":[["hawk","所有还能飞的船，跟着<ship>。还不能飞的，把灯打开，让它知道我们在这里。"]],"until":{"type":"reach","at":[340,Y],"within":14}},
      {"objective":"第一层火力网","spawn":[g("fighter",10,delay=2),g("mine",12,at=[900,Y],jitter=[100,50]),g("gunboat",5,delay=8),g("fighter",10,delay=16,afterKills=6,side=-1)],"radio":[["heng","请掉头。这不是威胁，这是建议。"]],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"第二层：两艘无畏舰","spawn":[g("dread",1,ahead=170,spread=4,params={"hpFactor":0.35},delay=2),g("fighter",8,delay=12),g("dread",1,ahead=170,spread=8,params={"hpFactor":0.35},delay=26,side=-1),g("gunboat",4,delay=34)],"radio":[["colonel","左舷那个空档，我替你占住了！走！"]],"until":{"type":"kill"},"start":[1100,Y]},
      {"objective":"第三层：摧毁城门炮台","spawn":[g("platform",1,delay=2,at=[2700,Y],params={"facing":1}),g("fighter",9,delay=14),g("gunboat",4,delay=30,side=-1),g("fighter",9,delay=46)],"radio":[["saimi","快到了。前面我什么都看不见。……我好高兴。"]],"until":{"type":"property","name":"sfl_platform_down"},"start":[2380,Y]}],
      [["heng","……请进。门没有锁。"],["hawk","去吧。我们给你留灯。"]])
    space(world,sky,"final",c,(120,130,220))
