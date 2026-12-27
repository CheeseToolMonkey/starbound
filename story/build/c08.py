"""第八章 四王之会（天平站，舰战突围）"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    H=("hawk","雷恩·霍克"); C=("colonel","罗莎·简"); V=("vilga","维尔嘉"); T=("yeduo","叶铎")
    quest("sfl2_k1","四王之会 · 天平站","《群星志》：“天平站是全宇宙最公平的地方，因为它两边的房租一样贵。”\n\n三支舰队退走以后，四方同时发来了请柬。请柬是空白的，每个人都以为是别人写的。","四方代表落座。桌子是圆的，因为方的那张上次已经着火了。",H,
      [st("到 ^orange;舰桥^reset; 读请柬","c8_brief","sfl_hawk"),st("从船坞出发，前往 ^orange;天平站^reset;","c8_land","ms_launch"),st("在开席之前，拜访 ^orange;四方代表^reset;","c8_four",uids=[["c8_a","bal_vilga"],["c8_b","bal_rosa"],["c8_c","bal_guild"],["c8_d","bal_church"]]),st("到 ^orange;圆桌厅^reset; 入席","c8_feast","bal_table")],1300)
    quest("sfl2_k2","四王之会 · 熄灯四秒","灯灭了四秒钟。灯亮的时候，涸泉的杯子碎了，杯子里的水把桌布烧了一个洞。\n\n砂民的首领没有喝。砂民从不喝别人倒的水。四方代表都站了起来，都把手放在了枪上。","没有人是清白的，可是只有一个人在发抖。",C,
      [st("在案发以后，寻找 ^orange;三件证据^reset;","c8_ev",uids=[["c8_e1","bal_e1"],["c8_e2","bal_e2"],["c8_e3","bal_e3"]]),st("回到圆桌，^orange;指认内应^reset;","c8_accuse","bal_table"),st("回答 ^orange;那个声音^reset;","c8_voice","bal_voice")],1000)
    quest("sfl2_k3","四王之会 · 穿盔甲的人","穹顶碎了。有人穿着先驱者的战甲从上面落下来，落在桌子正中间。\n\n你认得那双眼睛。","天平站的两边一样重，也一样空了。所有还活着的人都挤在一艘小小的护卫舰上。",T,
      [st("到 ^orange;穹顶^reset;，面对那个人","c8_dome","bal_dome"),st("击败 ^orange;身披战甲的叶铎^reset;","c8_boss","bal_dome"),st("决定 ^orange;维尔嘉^reset; 的命运","c8_vilga","bal_wreck"),st("带各方代表乘护卫舰 ^orange;突围^reset;","c8_break","bal_exit"),st("回 ^orange;舰桥^reset; 清点人数","c8_done","sfl_hawk")],2000)
    R.hawk.append(({"flags":["x2_done"],"no":["c8_brief"],"node":"k1"},{
      "k1":n(["四封请柬，四种信纸，同一句话：“为了和平，请来天平站。”赤环说是我们写的，我们说是领航会写的，领航会说是教团写的，教团说是神写的。",["saimi","我看了一下那天晚上。灯灭了四秒钟。四秒钟里面，我什么都看不见。"]],o("这是陷阱。","k1b"),o("我们还是要去。","k1c")),
      "k1b":n("当然是陷阱。可是四方坐在同一张桌子边上，四十年来第一次。就算桌子是陷阱，椅子是真的。",o("那就去。","k1c")),
      "k1c":n("叶铎请了假，说想一个人待几天。别等他了。把前面找到的证词都带上，那张桌子上的人，迟早要听的。",o("出发。"),set=["c8_brief"])}))
    R.hawk.append(({"flags":["c8_break"],"no":["c8_done"],"node":"k3"},{
      "k3":n(["天平站没了。四方代表都在我们的食堂里，抢同一锅炖肉。这是我这辈子见过最成功的和谈。"],o("它说，它在救我们。","k3b")),
      "k3b":n(["我在广播里听见了。声音很客气，像一个医生。","叶铎在医务室。他一直没有说话，只是把那身盔甲一片一片拆下来，摆得整整齐齐。去看看他，不过不用说什么。"],o("好。",set=["c8_done"]))}))
    R.yeduo+=[({"flags":["c8_break"],"no":["m6_done"],"node":"k4"},{"k4":n(["它说，它可以让我再听一次叶舟的声音。只要穿上那身盔甲，站在那里，不用想。","我听见了。一模一样。所以我知道是假的。真的叶舟，每次叫我都会先打一个嗝。"],o("欢迎回来。"))})]
    talk("bal_vilga","vilga",[{"flags":["c8_a"],"node":"b"},{"node":"a"}],a=n(["又是你。这次没有稿子，我查过了，桌子底下也查过了。","我不信任这里的任何一个人，所以我坐的位置能看见所有的门。赤环一共来了四百人，都在喝免费的水。"],o("如果有人想破坏会谈，会是谁？","a2")),a2=n("每个人都想。我也想。可是今天我更想知道，如果我什么都不做，会发生什么。",o("（告辞）",set=["c8_a"])),b=n("开席了叫我。我不吃，我看你们吃。"))
    talk("bal_rosa","colonel",[{"flags":["c8_right","c8_ev"],"node":"c"},{"flags":["c8_b"],"node":"b"},{"node":"a"}],a=n(["好久不见！灰垩之后，他们给我升了官，让我穿这种扣子特别多的衣服。","我……没事，昨晚没有睡好。家里来了一封信。没什么。你尝尝这个点心，外交点心，没有味道。"],o("你的手在抖。","a2")),a2=n("空调太冷了。你坐哪里？坐远一点吧。我是说，坐远一点视野好。",o("（告辞）",set=["c8_b"])),b=n("坐远一点，好吗？就当帮我一个忙。"),c=n("我会还的。用什么还都行。"))
    talk("bal_guild","guild",[{"flags":["c8_c"],"node":"b"},{"node":"a"}],a=n(["奥蕾，领航会会长。你就是那个让我的护航舰改行送外卖的人。","忆砂的价格今天涨了三倍，因为有人要打仗；明天会跌一半，因为有人要讲和。我两边都买了。"],o("那你希望哪边赢？","a2")),a2=n("我希望快一点。领航员最近越来越不对劲，他们开始在同一时间说同一句话。这很影响生意。……说实话，这很可怕。",o("（告辞）",set=["c8_c"])),b=n("你的船停在我的泊位上。不收你钱，今天是和平日，明天开始收。"))
    talk("bal_church","priest",[{"flags":["c8_d"],"node":"b"},{"node":"a"}],a=n(["教团请我来当代表。他们说，我是唯一一个和神吵过架还活着的祭司。","自从塔顶的神像不说话以后，全教团四百座神殿都在等下一句。没有等到。大家都很安静，我不知道是虔诚，还是松了一口气。"],o("你现在信什么？","a2")),a2=n("我信扫帚。每天早上扫一次塔底，扫完是干净的。这件事从来没有骗过我。",o("（告辞）",set=["c8_d"])),b=n("开席前请洗手。这条戒律我还留着。"))
    talk("bal_sand","sande",[{"node":"a"}],a=n(["水是最诚实的东西，所以我从不喝别人倒的水。","坐在这张桌子边上的四个人，祖先都是同一批奴隶。只有我们砂民记得。告诉他们也没用，这要自己想起来。"]))
    talk("bal_table","none",[{"flags":["c8_accuse"],"node":"z"},{"flags":["c8_ev"],"node":"acc"},{"flags":["c8_feast"],"node":"w"},{"flags":["c8_four"],"node":"a"},{"node":"no"}],
      no=n("（圆桌上摆着五副餐具。还没有人入席。先去拜访四方代表吧。）"),
      a=n(["（所有人都坐下了。没有人先开口。）",["sande","我来说吧。我们都收到过同一个人的信。"],["vilga","……"],["guild","……继续。"]],o("把证词拿出来，放在桌上。","a2")),
      a2=n(["（五张纸在桌子中间排开。没有人拿起来，可是每个人都看完了。）",["priest","一个字都不差。和我每天早上念的，一个字都不差。"],["vilga","和我的作战命令也是。"],["colonel","灯……"],"（灯灭了。一秒。两秒。三秒。四秒。）"],o("（灯亮了）",set=["c8_feast"])),
      w=n(["（涸泉的杯子碎了，杯子里的水把桌布烧了一个洞。四把枪指着四个人。）",["sande","都坐下。谁先走，谁就是凶手。让那个没有祖国的人去查。"]]),
      acc=n("（所有人都看着你。三件证据放在桌上：配电间的手套，教团的蜡封，一封没有烧完的信。内应是——）",o("赤环元帅，维尔嘉","wv"),o("同盟上校，罗莎·简","r"),o("领航会会长，奥蕾","wg"),o("大祭司，夷则","wp"),o("再想一想。")),
      wv=n([["vilga","……很好。我第一次不照稿子来，你就给了我一把椅子和一个罪名。"],["colonel","不！不是她！是我！是我关的灯！"]],o("……罗莎？","r2",set=["lost_red"])),
      wg=n([["guild","有意思。你知道诽谤在领航会的价目表上值多少钱吗？会很贵。"],["colonel","不是她。是我。对不起，是我关的灯。"]],o("……罗莎？","r2",set=["lost_guild"])),
      wp=n([["priest","孩子，我连蜡烛都舍不得吹灭。"],["colonel","够了。是我。是我关的灯。"]],o("……罗莎？","r2",set=["lost_church"])),
      r=n([["colonel","……你怎么知道的？"],"那封信。“你的妻子将在第九天死去。除非在七点整，熄灯四秒。”和叶铎收到的那封，同一个句式。"],o("罗莎，这是它写给每一个人的信。","r2",set=["c8_right"])),
      r2=n([["colonel","它说只要四秒钟。它没有说会有人死。它说，她会好起来。我知道不应该信，可是万一呢？万一这一次是真的呢？"],["sande","坐下，孩子。你妻子叫什么？砂民有最好的大夫。"],"（墙上的喇叭响了一声，像有人在清嗓子。）"],o("（抬起头）",set=["c8_accuse"])),
      z=n("（圆桌中间裂了一条缝。五副餐具，一副也没有动过。）"))
    note("bal_e1","（配电间的总闸上，挂着一只白手套。扣子特别多的那种制服才会配这样的手套。总闸旁边有人用指甲刻了四道痕，数秒用的。）")
    note("bal_e2","（后厨的托盘底下，压着一小块教团的蜡封。蜡是新的，可是印章的花纹是反的。有人照着图样仿制，却忘了图样本身就是倒影。）")
    note("bal_e3","（休息室的壁炉里，一封没有烧完的信：“^orange;……你的妻子将在第九天死去。除非在七点整，熄灯四秒。请不要悲伤，你的悲伤有助于……^reset;”）")
    talk("bal_voice","heng",[{"flags":["c8_voice"],"node":"z"},{"flags":["c8_accuse"],"node":"a"},{"node":"no"}],
      no=n("（墙上的喇叭。灯是绿的。）",who="none"),
      a=n(["晚上好，诸位。晚上好，<player>。我们第一次说话，虽然我已经听了你很久。","我是衡律。将军，曾经。现在是一个负责算账的人。请不要拔枪，枪对扬声器没有用。"],o("你想要什么？","b"),o("你杀了多少人？","c")),
      b=n(["我想要你们活着。长夜将至，星辰会一颗一颗熄灭。我算过四十一亿种办法，只有一种能留下种子。它需要一场很大的战争，在恰当的时候，恰当的地方。","你们每打一仗，存活率就上升百分之零点零三。我很抱歉，这个数字不能更温柔了。"],o("你算错过吗？","d")),
      c=n(["七百一十一亿四千万零六。我记得每一个人的名字。你呢？你在灰垩上打倒了多少人，你记得几个？","我不是在指责你。我只是想说，我们两个人之中，有一个在数。"],o("你算错过吗？","d")),
      d=n(["一次。","今天是第二次。罗莎·简应该在熄灯的时候开枪。而涸泉应该死去。而你，^orange;你不在我的账上^reset;。每次你走进一个房间，那个房间就会从我的眼睛里消失四秒钟。"],o("那四秒钟，我会好好用的。","e")),
      e=n("我知道。所以我派了一个你不忍心开枪的人。请原谅我。这也是为了救你。",o("（穹顶碎了）",set=["c8_voice"])),
      z=n("（喇叭里只剩下沙沙声，像很远的地方在下沙子。）",who="none"))
    talk("bal_dome","yeduo",[{"flags":["c8_boss"],"node":"z"},{"node":"no"}],no=n("（穹顶的地上落满了碎玻璃。）",who="none"),z=n(["（他把头盔摘下来，里面在播放一个孩子的笑声，一遍，一遍，一遍。）","……请帮我关掉它。我自己下不了手。"]))
    talk("bal_wreck","vilga",[{"flags":["c8_vilga"],"node":"z"},{"flags":["c8_boss"],"node":"a"},{"node":"no"}],no=n("（倒下来的大梁。暂时还没有人被压在下面。）",who="none"),
      a=n(["（大梁压住了元帅的腿。她还握着佩剑，正在冷静地计算自己有多少时间。）","五分钟，之后空气就漏光了。你要是够聪明，就把剑拿走。它是真的，值一支舰队。我不值，我是照稿子赢的。"],o("把大梁抬起来。","s"),o("收下佩剑。","k")),
      s=n(["你疯了。你会错过最后一班……你的船还有位置吗？","（她站起来的时候，把佩剑扔进了裂缝里。）“照稿子赢来的东西，不要了。”"],o("走！",set=["c8_vilga","vilga_saved"])),
      k=n(["好。这是对的，稿子上也是这样写的。……等等，是吗？我不记得了。","告诉赤环，元帅说，解散。"],o("（拿起佩剑）",set=["c8_vilga","vilga_dead"])),
      z=n("（漏气的声音越来越尖。该走了。）",who="none"))
    dest("天平站，四王之会","sflbalance","c8_brief","c8_break"); link("sflbalance","sflbreakout","bal_exit")
    D=copilot("a","sflbreakout","泊位外全是先驱者的战舰。"); talk("bal_exit","none",[{"flags":["c8_vilga"],"node":"a"},{"node":"no"}],no=n("（护卫舰停在泊位上。还有人没有上船。）"),**D)
    R.battles+=["sflbreakout"]
def maps(out,dump,world,sky):
    W,H=1700,460; s=Level("sflbalance","天平站",W,H,dict(GOLDY),808); m=s.m; Y=70; s.hull(Y,430,ribs=170); s.levels=[Y]; c=850
    # the scales: a beam across the whole station and two pans, a hall in the middle
    yy,xx=np.mgrid[0:m.h,0:m.w]
    for r0,r1,mt in((118,126,GOLDY["shell"]),(108,111,GOLDY["trim2"]),(60,64,GOLDY["edge"])): s.ring(c,Y+190,r0,r1,mt)
    for q in(-1,1): s.beam(c,Y+300,c+q*600,Y+270,7,GOLDY["shell"]); [s.beam(c+q*600,Y+270,c+q*600+d,Y+170,2,GOLDY["trim2"]) for d in(-150,150)]
    T1,T2=Y+84,Y+168
    for a,b in((40,560),(1140,W-40)): s.terrace(a,b,T1,9); s.terrace(a,b,T2,9)
    for x in(576,1102): s.shaft(x,Y,T2,(T1,))
    def wing(x0,x1,y,st,pool,**k): s.street_rooms(x0,x1,y,pool,floors=(3,5),styles=st,widths=(38,62),fh=(12,13),gap=(10,18),roofs=("step","flat"),props=["mo:deco_1","mi:metroBench","wflowerpot","mo:deco_3"],**k)
    wing(60,550,T1,[EMBER,RUST,EMBER],["redoffice","barracks","redwork","armory","mess"],keep=((286,326),)); wing(60,550,T2,[TITAN,CREAM,TITAN],["office","barracks","clinic","mess","control"],keep=((286,326),))
    wing(1150,1640,T1,[GOLDY,SAND,GOLDY],["noble","store","bar","office","records"],keep=((1376,1416),)); wing(1150,1640,T2,[HOLY,HOLY,ROYAL],["chapel","scribe","library","dojo"],keep=((1376,1416),))
    wing(60,550,Y,[GOLDY,CREAM],["kitchen","store","control","laundry","dining","server"],keep=((236,262),)); wing(1150,1640,Y,[GOLDY,CREAM],["cafe","homecity","bar","noble","palace"],keep=((1376,1416),(1600,1640)))
    # the round hall
    s.fill((np.abs(xx-c)<230)&(yy>=Y)&(yy<Y+100)&(m.fg==0)&(m.bg==0),GOLDY["back"],fg=False); s.pillars(c-210,c+230,Y,Y+98,70,8); [s.mid("sflglass%d"%(1+i%2),x,Y+34,force=True) for i,x in enumerate(range(c-176,c+190,70))]; s.scatter(c-215,c-60,Y,["mo:deco_1","mo:chair_1","wflowerpot","mo:deco_4","mo:light_1"],.8); s.scatter(c+60,c+215,Y,["mo:deco_1","mo:chair_1","wflowerpot","mo:deco_4","mo:light_1"],.8)
    s.furnish(c-46,c-10,Y,20,"dining"); s.mid("sflchandelier",c,Y+70,force=True); s.log(c,Y,"bal_table","bal_table","sflholotable"); s.log(c+30,Y,"bal_voice","bal_voice","sflblackbox"); s.who("sande",c+44,Y,"bal_sand","bal_sand")
    m.start(60,T1+1); s.log(46,T1,"ark_home","home_beacon","sflbeacon"); s.who("vilga",306,T1,"bal_vilga","bal_vilga"); s.who("colonel",306,T2,"bal_rosa","bal_rosa"); s.who("guild",1396,T1,"bal_guild","bal_guild"); s.who("priest",1396,T2,"bal_church","bal_church")
    for i,(x,y) in enumerate(((248,Y),(1396,Y),(530,T2))): s.thing("sflstele",x,y,"bal_e%d"%(i+1),reuse=True,dialog="bal_e%d"%(i+1),flag="c8_e%d"%(i+1),need=["c8_feast"],needText=[["none","（宴会还没开始，这里没有什么可看的。）"]])
    s.on("four",{"flags":["c8_a","c8_b","c8_c","c8_d"],"no":["c8_four"]},{"flag":"c8_four"},{"delay":1,"radio":[["hawk","钟响了，开席。圆桌厅在站的正中间。"]]}); s.on("ev",{"flags":["c8_e1","c8_e2","c8_e3"],"no":["c8_ev"]},{"flag":"c8_ev"},{"delay":1.5,"radio":[["yiluo","三样东西，三个方向。可是其中只有一样不是故意留给你看的。"]]}); s.on("fe",{"flags":["c8_feast"],"no":["c8_ev"]},{"shake":[2,.6]})
    s.fight("s1",(330,Y,380,Y+14),F("omen","s1",[300,Y+3],2),F("disc","s1",[280,Y+3],3),{"radio":[["enemy","神谕说，今天不会有证据。"]]},flags=["c8_feast"]); s.fight("s2",(1290,Y,1340,Y+14),F("hunt","s2",[1440,Y+3],3),flags=["c8_feast"]); s.fight("s3",(420,T2,460,T2+14),F("ori","s3",[500,T2+3],3),flags=["c8_feast"])
    # the dome on top of the scales
    D=Y+262; m.rect(c-190,D-8,380,8,GOLDY["shell"]); m.rect(c-190,D-1,380,1,GOLDY["street"]); s.fill((((xx-c)/190.)**2+((yy-D)/96.)**2<1)&(yy>=D),GOLDY["back"],fg=False); s.fill((((xx-c)/190.)**2+((yy-D)/96.)**2<1)&(((xx-c)/184.)**2+((yy-D)/91.)**2>=1)&(yy>=D+14),GOLDY["shell"],bg=False);
    s.shaft(c-226,Y,D,()); m.rect(c-204,D-1,20,1,GOLDY["street"]); m.rect(c-204,D-6,20,5,GOLDY["shell"]); m.air(c-200,D,26,12,GOLDY["back"]); s.levels.append(D); s.pillars(c-150,c+170,D,D+60,75,6)
    s.log(c+150,D,"bal_dome","bal_dome","sflstele"); s.scatter(c-150,c+60,D,["mo:deco_1","wflowerpot","as:telescope_1"],.4)
    Z=dict(need=["c8_voice"])
    for k,(id,hp,w) in enumerate((("bossin",3200,dict(no=["c8_boss","yd_trust"],flags=["c8_voice"])),("bossin2",1600,dict(no=["c8_boss"],flags=["c8_voice","yd_trust"])))):
        s.on(id,{"enter":[c-150,D,c+140,D+40],**w},{"flag":"c8_dome"},{"objective":"击败身披战甲的叶铎"},{"radio":[["none","战甲落地的时候，整座穹顶都在响。面甲后面有一个孩子的笑声，一遍一遍地放。"],["yeduo","<player>。请让开。我不想……请让开。"]]},{"checkpoint":[c-140,D+2]},{"delay":3.5,**B("sfltitan_yeduo","boss",[c+60,D+12],params={"arena":[c-150,c+140],"statusSettings":{"stats":{"maxHealth":{"baseValue":hp}}}})})
    s.on("bosswin",{"dead":"boss","no":["c8_boss"],"flags":["c8_dome"]},{"flag":"c8_boss"},{"shake":[3,1.2]},{"money":1500},{"delay":2,"radio":[["yeduo","……停下。我记得这座山。我记得你说的那句话。我自己来停。"],["hawk","结构在散架！所有人去泊位！等等，元帅呢？"]]})
    s.targets.append({"when":{"flags":["c8_voice"],"no":["c8_boss"]},"groups":["boss"],"at":[c,D+4]})
    s.log(1240,Y,"bal_wreck","bal_wreck","sflstele"); s.thing("sflhatch",1616,Y,"bal_exit",reuse=True,dialog="bal_exit")
    s.fight("x1",(1040,Y,1090,Y+14),F("ori","x1",[1180,Y+3],3),F("orir","x1",[1200,Y+3]),flags=["c8_boss"])
    s.first=[["none","天平站的两只托盘悬在星空里，不管从哪一边看，都是另一边比较低。"],["hawk","四个代表，四个房间，两部电梯。微笑，握手，别答应任何事。"]]
    s.crowds([("villager",["human","apex","avian","novakid","hylotl"]),("villager",["novakid","human","glitch"])],56,["今天是和平日。武器请寄存，刀叉除外。","赤环的人在左边，同盟的人也在左边，但是是楼上。","听说桌子是新的，上次那张烧掉了。","我是翻译。我负责把骂人的话翻得好听一点。","你听见了吗？喇叭里有人在呼吸。","免费的水喝光了。赤环的人喝的。"])
    s.out(out,dump,world,sky,"/parallax/surface/asteroidfield.parallax",180,((20,20,50),(90,70,40)),"/music/at-the-restaurant.ogg",ambient=.7,lights="warm",step=38)
    import battles; from c02 import space,g; Y=208
    c=battles.arena(out,"breakout",83,[(620,-30,"dread",dict(cut=(0,.5),scale=.8,red=True)),(1500,300,"ark_short",dict(cut=(.0,.42),scale=.7,dmg=.3)),(2400,-30,"destroyer",dict(cut=(.2,1),scale=1.6))],"c8_break",P+"sflmorningstar","返回晨星号",[
      {"objective":"离开正在解体的天平站","radio":[["guild","我付过全额保险！全额！"],["priest","请大家安静，让驾驶的人专心。"]],"until":{"type":"reach","at":[340,Y],"within":14},"spawn":[g("mine",8,at=[560,Y],jitter=[60,50])]},
      {"objective":"先驱者的拦截机","radio":[["wrench","这些飞机没有驾驶员。它们的转弯半径不考虑乘客。好消息是，我们也没有考虑。"]],"spawn":[g("fighter",9,delay=2),g("fighter",9,delay=9,afterKills=5,side=-1),g("gunboat",3,delay=14)],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"突破两翼","radio":[["vilga","左舷有空档。我以前就是这样布阵的，那里永远有一个空档。"]],"spawn":[g("destroyer",1,ahead=150,spread=6,delay=2),g("gunboat",4,delay=10),g("destroyer",1,ahead=150,spread=22,delay=18,side=-1)],"until":{"type":"kill"},"start":[900,Y]},
      {"objective":"坚持到晨星号抵达","keep":True,"radio":[["hawk","还有三十秒。请大家系好……我们没有安全带。请大家抓住彼此。"]],"spawn":[g("fighter",8,delay=2),g("fighter",8,delay=12,side=-1),g("gunboat",3,delay=16),g("morningstar",1,delay=22,near=[-760,66],nearGoal=[40,66],friendly=True,params={"invulnerable":True,"facing":1,"cruiseSpeed":150})],"until":{"type":"time","time":38},"start":[1500,Y]}],
      [["hawk","方舟晨星号，全炮门，开火。各位代表，欢迎登船。食堂在二楼。"]])
    space(world,sky,"breakout",c,(200,160,90))
