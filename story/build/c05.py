"""第五章 第一千零一个王国；往事 第一千次醒来"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    W=("wrench","扳手"); K=("king","无名王"); J=("smith","榫头")
    quest("sfl2_g1","第一千零一个王国 · 第一天","《群星志》：“该王国每三天陷落一次。旅行者请避开第三天晚上，第一天早上的集市则值得一看，面包总是刚出炉的。”\n\n第三份证词托付给了“没有主人的人”。扳手说，那是他醒来以前住过的地方。","钟敲了十二下，城墙倒了。天亮的时候，城墙又站在原来的位置上，面包刚刚出炉。",W,
      [st("到 ^orange;工坊^reset; 找扳手","c5_brief","sfl_wrench"),st("从船坞出发，前往 ^orange;第一千零一个王国^reset;","c5_land","ms_launch"),st("觐见 ^orange;无名王^reset;","c5_king","king_king"),st("在城墙上守到 ^orange;午夜^reset;","c5_loop1","king_bell")],1200)
    quest("sfl2_g2","第一千零一个王国 · 又是第一天","面包刚刚出炉。卖面包的人对你说了和昨天一模一样的话。\n\n只有铁匠^orange;榫头^reset;看见你的时候，锤子停了一下。","榫头把第一千根刻痕划掉，在旁边另起了一行。",J,
      [st("和 ^orange;铁匠榫头^reset; 谈谈","c5_smith","king_smith"),st("为第三夜做 ^orange;三样准备^reset;","c5_prep",uids=[["c5_p1","king_p1"],["c5_p2","king_p2"],["c5_p3","king_p3"]]),st("再次敲响 ^orange;城头的钟^reset;","c5_night","king_bell")],900)
    quest("sfl2_g3","第一千零一个王国 · 第三夜","影子从田野尽头涌上来。它们没有攻城梯，因为它们从来不需要。以前的一千次，城门都是从里面打开的。\n\n这一次，请守到天亮。","太阳升起来了。全城的人都站在街上看，没有人知道第四天的早上该说什么。",K,
      [st("守住 ^orange;城门^reset;","c5_hold","siege_gate"),st("击败 ^orange;无名王^reset;","c5_boss","siege_throne"),st("替王国 ^orange;做出选择^reset;","c5_choice","siege_throne"),st("回 ^orange;工坊^reset; 告诉扳手","c5_done","sfl_wrench")],1600)
    quest("sfl2_m4","往事 · 第一千次醒来","扳手的后颈上有一个小小的编号。他说那不是编号，是次数。\n\n^orange;“您想看看第一千次吗？前面的九百九十九次都差不多。”^reset;","扳手把后颈的编号擦掉了。擦了很久，他说，因为刻得很认真。",W,
      [st("到 ^orange;工坊^reset; 找扳手","m4_go","sfl_wrench"),st("走过 ^orange;七个一样的早晨^reset;","m4_walk","mem4_door"),st("打开 ^orange;那扇门^reset;","m4_done","mem4_door")],900)
    R.wrench=[({"flags":["m3_done"],"no":["c5_brief"],"node":"g1"},{
      "g1":n(["说明：我找到了第三份证词的位置。补充说明：我不想去。再补充：所以我们应该尽快去。","那是一个电子人王国。它没有名字，因为每次有人起名字，三天以后就没有人记得了。"],o("为什么是三天？","g1b"),o("出发吧。","g1c")),
      "g1b":n("建造它的程序写的就是三天。第一天集市，第二天宴会，第三天夜里灭亡。观众散场，道具复位，重新开始。没有人告诉演员，观众已经一万年没有来过了。",o("出发吧。","g1c")),
      "g1c":n("请记住：不要告诉他们真相。不是因为他们会伤心，是因为他们会在三天以后忘记，然后您就得再说一遍。我说过四十次。",o("我记住了。"),set=["c5_brief"])}),
     ({"flags":["c5_choice"],"no":["c5_done"],"node":"g3"},{
      "g3":n(["您身上有王国的灰。……是第四天的灰。我从来没有见过第四天的灰。","请让我检测一下。成分：石灰，面包屑，和一点点，嗯，我的分析仪没有这个词。"],o("他们问起过你。","g3b")),
      "g3b":n(["榫头？他还在？他是我的……我们用同一批零件。他总说我拧螺丝太用力。","谢谢您，<player>。请晚一点再来，我需要先整理一下情绪。预计用时：很久。"],o("好。",set=["c5_done"]))}),
     ({"flags":["c5_done"],"no":["m4_done"],"node":"m4"},{
      "m4":n(["我准备好了。情绪已按颜色分类。","我的记忆可以直接播放，不需要忆砂。唯一的问题是，前九百九十九次是同一段录像。"],o("（接上数据线）",set=["m4_go"],warp=P+"sflmemfour"),o("改天。"))})]
    talk("king","king",[{"flags":["c5_loop1"],"no":["c5_night"],"node":"b"},{"flags":["c5_king"],"node":"a3"},{"node":"a"}],
      a=n(["欢迎，旅行者！今天是集市日，明天是宴会日，后天嘛，后天还没有安排！","您来得正好！听说北边的田里有些影子。不要紧，我们的城墙有四十尺厚，从来没有倒过！"],o("从来没有？","a2"),o("我愿意帮忙守城。",set=["c5_king"])),
      a2=n("从来没有！我每天早上都去摸一摸，它总是新的。这难道不是好兆头吗？",o("我愿意帮忙守城。",set=["c5_king"])),
      a3=n("好极了！城头有一口钟，影子来了就敲它。请放心，城门很结实，钥匙只有我有！"),
      b=n(["欢迎，旅行者！今天是集市日，明天是宴会日，后天嘛，后天还没有安排！","……咦。您的靴子上有灰。我们的城墙是新的，哪里来的灰呢？"],o("（他真的不记得了。）")))
    talk("smith","smith",[{"flags":["c5_smith"],"node":"b"},{"flags":["c5_loop1"],"node":"a"},{"node":"early"}],
      early=n("第一天。旅行者，盔甲修一修吗？……我是说，欢迎。我说的是欢迎，对吧？第一天该说欢迎。"),
      a=n(["您也记得。昨天晚上城墙倒了，您在城墙上。别否认，您的靴子上有灰。","我每次醒来就在墙上刻一道。九百九十九道。我以前有个伙计，他刻到第一千道的时候，把锤子放下，走出去了。我没敢走。"],o("他叫扳手。","a2")),
      a2=n(["他有名字了！……好。好。","听着：城门每次都是从里面打开的。只有陛下有钥匙。影子不是从外面来的，它们是从王座底下来的。先准备三样东西：把城头的弩装好，把护城河的油倒上，把城门的铰链焊死。"],o("我去准备。",set=["c5_smith"])),
      b=n("弩，油，铰链。都弄好就去敲钟。这次我不躲在炉子后面了，我站您旁边。"))
    talk("siege_throne","king",[{"flags":["c5_choice"],"node":"z"},{"flags":["c5_boss"],"node":"a"},{"node":"no"}],
      no=n("（王座空着。城门那边有声音。）",who="none"),
      a=n(["……原来是我开的门。每一次都是我。有个声音告诉我，戏该结束了，请陛下谢幕。","那个声音很有礼貌。它说，没有观众的戏，演多少次都不算数。可是我的面包师每天早上都起得那么早。"],o("那个声音叫什么？","b")),
      b=n(["它没有说过。但是有一个客人说过。他一万年前来的，没有刮胡子，坐在第三排，看完了整场戏，还鼓了掌。他在王座底下留了一样东西，说给下一位观众。",["prisoner","第三份证词。你好。电子人没有主人，所以我把这一句交给他们：“^orange;它不能强迫，只能劝说。^reset;”每一扇门，都是我们自己开的。"]],o("（收好第三份证词）","c",set=["t_glitch"])),
      c=n("现在，请您告诉我。王座底下有一个开关。扳下去，明天就是第四天，会冷，会下雨，会有人真的死。不扳，明天早上面包刚刚出炉，没有人会记得今晚。您是唯一的观众，我听您的。",o("扳下开关，迎接第四天。","d",set=["c5_break"]),o("让他们留在梦里。","e",set=["c5_dream"])),
      d=n(["（咔哒一声，整座城里所有的钟同时走快了一格。）","第四天。……我不知道第四天该说什么。早上好？",["smith","早上好，陛下。这样就行。"]],o("早上好。",set=["c5_choice"])),
      e=n(["（你把手从开关上移开了。天边开始发白，城墙上的裂缝自己合拢了。）","谢谢您。明天早上我会忘记这件事。请替我记得。",["smith","……我也留下。总得有人记得，今天是第几天。"]],o("我会记得。",set=["c5_choice"])),
      z=n("早上好，旅行者。面包刚刚出炉。"))
    talk("king_bell","none",[{"flags":["c5_prep"],"node":"b"},{"flags":["c5_loop1"],"node":"w"},{"flags":["c5_king"],"node":"a"},{"node":"no"}],no=n("（一口很大的警钟。）"),a=n("（影子正从田野那边过来。敲响警钟，然后守到午夜？）",o("（敲钟）",set=["c5_ring1"]),o("再等一下。")),w=n("（你昨天敲过这口钟。钟上的凹痕不见了。先去找铁匠榫头谈谈，再把三样准备做完。）"),b=n("（三样准备都做好了。敲响它，第三夜就会开始。）",o("（敲钟，进入第三夜）",set=["c5_night"],warp=P+"sflsiege"),o("再等一下。")))
    talk("siege_smith","smith",[{"flags":["c5_choice"],"node":"z"},{"flags":["c5_hold"],"node":"b"},{"node":"a"}],a=n("别跟我说话，看田野！"),b=n("去王座厅！穿过内城一直往东！"),z=n("第四天，还是第一千零一次的第一天，都行。今天的炉子我来生。"))
    note("king_wall","（铁匠铺后墙上，密密麻麻的刻痕。每十道一组，刻得很整齐。最后一组旁边有另一种更用力的笔迹：“^orange;第一千次。我走了。锤子给你。^reset;”）")
    note("king_menu","【面包铺】\n\n“今日新鲜出炉。”\n\n（木牌的背面写着：“今日新鲜出炉。”）")
    note("king_play","【宫廷剧目单】\n\n“第一幕：集市。第二幕：宴会。第三幕：陷落。\n主办方：先驱者第四文娱司。\n观众席：六万。\n^orange;本季上座率：0。^reset;”")
    talk("mem4","wrench",[{"flags":["m4_done"],"node":"z"},{"flags":["m4_walk"],"node":"a"},{"node":"a"}],
      a=n(["第一千次。同样的早晨，同样的锤子，同样的面包香味。唯一的区别是，那天早上我的手很疼。","前一天晚上我扶过一根倒下来的房梁。第二天房梁好了，我的手没有好。我想，原来有一样东西不会复位。"],o("（推开门）","b")),
      b=n(["门外面在下雨。我从来没有见过雨，剧本里没有雨。","我站在雨里，说了我自己的第一句话。您想知道是什么吗？",["wrench","我说：“说明：很湿。”"]],o("（回到工坊）",set=["m4_walk","m4_done"],warp=P+"sflmsforge")),
      z=n("（雨还在下。）",o("（回到工坊）",warp=P+"sflmsforge")))
    dest("第一千零一个王国","sflking","c5_brief","c5_night"); link("sflking","sflsiege","king_bell"); link("sflsiege","sflking","ark_home")
    dest("第一千零一个王国，第三夜","sflsiege","c5_night","c5_choice")
def castle(world,name,night,out,dump,wf,sky):
    W,H=1700,430; s=Level(world,name,W,H,CASTLE,505); m=s.m; Y=84
    s.land([(0,220),(30,120),(60,Y),(540,Y),(700,Y+6),(720,Y+6),(1500,Y+6),(1560,Y+30),(1640,170),(W,280)],"dirt","cobblestone",amp=2); s.levels=[Y]; s.mod=None if night else "grass"
    s.pad(50,560,Y); C=Y+6; s.pad(640,1510,C)
    # moat and bridge, outer wall with towers, gate
    m.air(566,Y-30,66,30,None); m.rect(566,Y-30,66,30,"cobblestone","bg"); m.rect(562,Y-1,76,1,CASTLE["street"]); m.rect(562,Y-3,76,2,CASTLE["slab"]); [m.rect(x,Y-30,3,28,CASTLE["rib"],"bg") for x in(580,600,620)]
    for i in range(6): m.rect(636+i,Y,1,i+1,CASTLE["street"])
    def rampart(x,w,h): 
        m.rect(x,C,w,h,CASTLE["mass"],"bg"); m.rect(x,C+h,w,3,CASTLE["mass"]); m.rect(x-2,C+h+3,w+4,1,CASTLE["street"])
        for q in range(x-2,x+w+2,5): m.rect(q,C+h+4,3,3,CASTLE["mass"],"bg")
        for y in range(C+6,C+h-4,12): [m.rect(q,y,2,6,CASTLE["win"],"bg") for q in range(x+4,x+w-4,12)]
    for x,w,h in((652,40,72),(692,60,44),(752,40,72),(1440,48,80)): rampart(x,w,h)
    kw=dict(styles=[CASTLE,WOOD,CASTLE],props=["medievalstreetlamp","medievalflagpole","medievalarmor","medievallargecookingpot","medievalstock","sb:storage_10","medievalstreetlamp"],widths=(28,44),fh=(10,12),gap=(8,14))
    s.street_rooms(100,530,Y,["keephome","keepkitchen","keephome|keepkitchen","work","keephome","store","keephall"],floors=(2,3),roofs=("gable","gable","flat"),keep=((260,300),),**kw)
    s.street_rooms(804,1040,C,["work","keepkitchen","keephome","keephall","noble","keephall|keephome"],floors=(3,5),roofs=("gable","flat"),keep=((860,900),),**kw)
    # keep: a great hall between two towers
    KX=1060; s.tower(KX,C,56,["keephall","noble","keephall","library","noble","keephome","scribe"],13,CASTLE,"gable"); s.tower(KX+310,C,56,["dining","keephall","chapel","noble","keephall","scribe","crypt"],13,CASTLE,"gable")
    x0,x1=KX+62,KX+304; m.rect(x0,C,x1-x0,96,CASTLE["back"],"bg"); m.rect(x0-4,C+96,x1-x0+8,4,CASTLE["mass"]); [m.rect(q,C+100,4,4,CASTLE["mass"],"bg") for q in range(x0-4,x1,8)]; s.pillars(x0+30,x1,C,C+96,60,8)
    for i in range(8): m.rect(x0+100+i*3,C+i,x1-x0-104-i*6,1,CASTLE["street"])
    for i,x in enumerate(range(x0+60,x1-20,60)): s.mid("sflrose" if i==1 else "sflglass%d"%(1+i%2),x,C+44,force=True)
    TX=x1-60; TY=C+8
    for x in range(x0+30,x1-20,44): s.mid("sflsconce",x,C+20 if x<x0+120 else C+28,force=True)
    s.scatter(x0+4,x0+90,C,["medievalarmor","medievaldiningtable","medievalarmorarmed","mo:deco_1"],.8); m.start(74,Y+1); s.log(62,Y,"ark_home","home_beacon","sflbeacon")
    rm=[]
    if not night:
        s.who("king",TX,TY,"king_king","king"); s.who("smith",280,Y,"king_smith","smith"); s.log(292,Y,"king_wall","king_wall","sflstele"); s.log(140,Y,"king_menu","king_menu","sflstele"); s.log(x0+20,C,"king_play","king_play","sflstele")
        N=[["smith","都弄完了？那就去敲钟。"]]
        for i,(x,y,t) in enumerate(((766,C+48,"八张大弩都上好了弦。弩臂上刻着射手的名字，同一个名字刻了一千遍。"),(548,Y,"油顺着沟槽流进护城河，闻起来像厨房。"),(880,C,"铰链焊死了。一千年来，这扇门第一次真的关上。"))): s.thing(("sflcontrol","sflurn","sflcoupler")[i],x,y,"king_p%d"%(i+1),need=["c5_smith"],needText=[["none","（现在动它没有意义。明天早上它会回到原位。先找一个记得昨天的人。）"]],flag="c5_p%d"%(i+1),doneFlag="c5_p%d"%(i+1),radio=[["none",t]])
        s.shaft(796,C,C+48,()); m.rect(752,C+47,44,1,CASTLE["street"])
        s.on("prep",{"flags":["c5_p1","c5_p2","c5_p3"],"no":["c5_prep"]},{"flag":"c5_prep"},{"delay":1.5,"radio":N})
        s.mid("sflbell",714,C+48,force=True); s.thing("sflthumper",738,C+48,"king_bell",reuse=True,need=["c5_king"],needText=[["king","那是警钟！没有影子的时候不要敲它，会吓到面包师的！"]],dialog="king_bell"); s.first=[["none","面包刚刚出炉。整条街都是香味，太阳正好照在旗子上，一切都像画出来的一样。"],["wrench","是画出来的。请不要碰花，花是固定在地上的。"]]
        s.crowds([("villager",["glitch"])],44,["高兴：欢迎来到集市日！","得意：我们的城墙从来没有倒过！","困惑：你有没有觉得，这句话我好像说过？","热情：面包！刚刚出炉的面包！","期待：明天是宴会日！我已经准备好了三天的胃口！","不安：昨天晚上我梦见城墙倒了。真是奇怪的梦，电子人是不做梦的。"])
        s.on("night1",{"flags":["c5_ring1"],"no":["c5_loop1"]},{"shake":[6,3]},{"radio":[["king","影子来了！不要紧，城门很结实！……咦，城门怎么是开着的？"],["none","火从田野烧到城墙，钟敲了十二下。你听见城墙倒下的声音，听见面包师在喊别人先走。"],["none","然后，天亮了。面包刚刚出炉。"]]},{"delay":16,"flag":"c5_loop1"},{"delay":18,"radio":[["wrench","说明：现在是第一天早上。又一次。请去找一个会停下锤子的人。"]]})
        s.out(out,dump,wf,sky,"/parallax/surface/arcana_goldenForest.parallax",225,((90,140,210),(250,220,170)),"/music/gallyri-islands.ogg",ambient=.8,lights="day",step=44,surface=80)
    else:
        s.log(TX,TY,"siege_throne","siege_throne","sflconsole"); s.who("smith",690,C,"siege_smith","smith"); s.log(706,C,"siege_gate","king_play","sflgyro")
        G=lambda i,k,x,c,**e: F(k,"w%d"%i,[x,Y+3],c,**e)
        s.on("w1",{"enter":[640,C,740,C+30],"no":["c5_hold"]},{"objective":"守住城门：第一波"},{"radio":[["smith","它们来了！弩！放！"]]},G(1,"shade",470,4),G(1,"ice",500,2))
        s.on("w2",{"dead":"w1"},{"objective":"守住城门：第二波"},{"radio":[["smith","油！点火！"]]},{"projectile":{"type":"sflshell","at":[590,Y+60],"count":6,"jitter":[30,10],"dir":[0,-1]},"delay":1},{"delay":3,**G(2,"ice",490,4)},{"delay":4,**G(2,"icem",460,1)},{"delay":9,**G(2,"shade",480,3)})
        s.on("w3",{"dead":"w2"},{"objective":"守住城门：第三波"},{"radio":[["smith","门在响。……不是外面，是里面！身后！"]]},{"delay":3,**F("knight","w3",[830,C+3],3)},{"delay":4,**G(3,"shadew",520,2)})
        s.on("w4",{"dead":"w3","no":["c5_hold"]},{"flag":"c5_hold"},{"radio":[["smith","守住了！门没有开！……可是陛下在哪里？"],["king","谢谢各位的演出。请各位退场。"]]})
        s.fight("k1",(900,C,960,C+20),F("knight","k1",[1010,C+3],3),flags=["c5_hold"]); s.fight("k2",(1080,C,1112,C+10),F("gral","k2",[x0+60,C+3],1),flags=["c5_hold"])
        s.boss("c5_boss",["c5_hold"],(x0+40,C,x1-30,C+40),B("sfltitan_king","boss",[x0+150,C+24]),[["king","这是第三夜。第三夜，王国陷落。这句台词我练习了一千遍。"],["wrench","那不是他。他被别的东西拿着。请把他打醒，用力适中。"]],[["king","……咳。我的王冠歪了吗？我好像，睡着了。"]],"击败被操纵的无名王",win=[{"money":1300}])
        s.first=[["none","钟敲了第一下。田野尽头的黑暗站了起来，排成队，开始走。"],["smith","我在城门口。快来！"]]
        s.crowds([("villager",["glitch"])],14,["坚定：这次我不躲了！","害怕：城门真的焊死了吗？","惊讶：我记得你！我真的记得你！"])
        for x in(180,330,470,900,1010): s.mid("sfllight_fire",x,Y+12,force=True)
        s.out(out,dump,wf,sky,"/parallax/surface/arcana_nightmist.parallax",110,((60,20,40),(190,70,50)),"/music/stg_bs010.ogg",ambient=.6,lights="fire",step=40,surface=80)
CASTLE=dict(ROYAL,mass=ROYAL['slab'],street=ROYAL['slab'],rib=ROYAL['skirt'],line=ROYAL['trim2'])
def morning(s,x,y,i):
    """the same room every day, to the last chair; only what the voice speaks of has changed"""
    m=s.m; S=CASTLE; m.rect(x+2,y,72,2,S["skirt"],"bg"); m.rect(x+2,y+2,72,1,S["edge"],"bg")
    for q in(x+22,x+50): m.rect(q,y,2,16,S["post"],"bg")
    put=lambda n,q,d="right": s.put(n,x+q,y,d)
    put("medievalbed",6); put("medievaldresser",13); put("medievalbookcase",19); put("craftinganvil",27); put("medievalcabinet",46); put("medievalarmorarmed" if i==6 else "medievalarmor",35)
    if i<6: put("medievalfurnace",54); put("medievalchair",61); put("medievaldiningtable",63); put("medievallargecookingpot",51)
    for n,q,h in(("medievalshelf",12,7),("medievalaxedisplay",30,8),("medievalmap",42,7),("medievalclock",59,9)): s.pin(n,x+q,y+h)
    for q in(15,36,62): s.hang("medievalchandelier",x+q,y+16)
    if i==2: s.pin("medievalplate",x+66,y+6); put("sflloafsack",40)                                   # the burnt loaf's flour stands ready again
    if i>=3: [m.rect(x+44+2*k,y+4,1,3,S["win"],"bg") for k in range(i-2)]                               # he starts to count on the wall
    if i==4: put("medievalbucket",42)                                                                  # the hammer fell, the bucket with it
    if i>=5: [m.rect(x+38+k,y+14-k//2,2,2,WOOD["shell"],"bg") for k in range(16 if i==5 else 26)]           # the beam: held on the last day but one
def maps(out,dump,world,sky):
    castle("sflking","第一千零一个王国",False,out,dump,world,sky); castle("sflsiege","王国的第三夜",True,out,dump,world,sky)
    W,H=760,150; s=Level("sflmemfour","第一千次醒来",W,H,CASTLE,15); m=s.m; Y=40; s.hull(Y,120,ribs=95); s.levels=[Y]
    for i in range(7): s.house(50+i*92,Y,76,[""],18,CASTLE,"gable",side=0); morning(s,50+i*92,Y,i)
    for i in range(6): s.enter("d%d"%i,(60+i*92,Y,80+i*92,Y+12),{"radio":[["wrench",("第九百九十四次。醒来，拿起锤子，修盔甲。","第九百九十五次。醒来，拿起锤子，修盔甲。","第九百九十六次。面包有点糊。我以为我记错了。","第九百九十七次。面包没有糊。原来我没有记错，我记得昨天。","第九百九十八次。我问榫头记不记得。他把锤子掉在了脚上。","第九百九十九次。房梁倒下来的时候，我没有躲开，我扶住了它。")[i]]]})
    m.start(30,Y+1); s.log(20,Y,"ark_home","mem_leave","sflbeacon"); s.log(720,Y,"mem4_door","mem4","sflterminal"); s.enter("mw",(650,Y,690,Y+12),{"flag":"m4_walk"}); s.first=[["wrench","这是我的早晨。请不要拿错锤子。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_goldenForest.parallax",170,((90,140,210),(250,220,170)),"/music/frozen-in-time.ogg",ambient=.8,lights="warm",step=24)
