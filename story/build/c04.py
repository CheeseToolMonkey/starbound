"""第四章 千年狩猎；往事 第一次狩猎"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    S=("siya","嘶牙"); L=("elder","老刺")
    quest("sfl2_f1","千年狩猎 · 不许打猎的林子","《群星志》：“叶族什么都吃，只有一片林子例外。外人以为那是圣地。叶族说不是，那是冰箱，里面关着的东西想吃我们。”\n\n第二份证词托付给了“不会做梦的人”。嘶牙说，叶族从来不做梦。","老刺嗅了嗅你，往后退了半步，又嗅了嗅。“你可以留下吃饭。”他说，“不是当饭。”",S,
      [st("到 ^orange;夜市^reset; 找嘶牙","c4_brief","sfl_siya"),st("从船坞出发，前往 ^orange;青冠丛林^reset;","c4_land","ms_launch"),st("拜见族长 ^orange;老刺^reset;","c4_elder","jun_elder"),st("沿着 ^orange;四处痕迹^reset; 追踪林子里的东西","c4_track",uids=[["c4_t1","jun_t1"],["c4_t2","jun_t2"],["c4_t3","jun_t3"],["c4_t4","jun_t4"]])],1200)
    quest("sfl2_f2","千年狩猎 · 做一桌菜","痕迹说明一件事：它醒了，而且饿了。\n\n老刺的办法很简单。它想吃，就请它吃。部落要做一桌四千年没做过的菜，把它从巢里引出来。","菜摆好了。整个部落躲在桌子底下，只有嘶牙坐在主位上，系着围裙。",L,
      [st("采 ^orange;会笑的蘑菇^reset;","c4_i1","jun_i1"),st("取 ^orange;发光的蜂蜜^reset;，小心蜂巢的房客","c4_i2","jun_i2"),st("从偷猎者营地拿回 ^orange;部落的盐^reset;","c4_i3","jun_i3"),st("把材料交给 ^orange;老刺^reset;","c4_feast","jun_elder")],900)
    quest("sfl2_f3","千年狩猎 · 猎主","先驱者的菜单上，叶族排在第三道，配白酒。写菜单的那位食客还活着，就睡在林子最深处。\n\n它听见开饭的铃声了。","猎主倒下的地方长出了一圈蘑菇，全都在笑。嘶牙尝了一个，说有点咸。",S,
      [st("敲响 ^orange;开饭铃^reset;，走进宴席洞","c4_bell","jun_bell"),st("击败 ^orange;猎主^reset;","c4_boss","jun_test"),st("找到囚徒的 ^orange;第二份证词^reset;","c4_test","jun_test"),st("回 ^orange;夜市^reset; 告诉嘶牙","c4_done","sfl_siya")],1600)
    quest("sfl2_m3","往事 · 第一次狩猎","嘶牙第一次没有问你饿不饿。\n\n^orange;“嘶牙讲一个故事。故事里嘶牙很小，林子很大。”^reset;","嘶牙把那只旧弓挂回墙上，弓弦早就断了。“不是断的，”嘶牙说，“是嘶牙自己剪的。”",S,
      [st("听 ^orange;嘶牙^reset; 讲第一次狩猎","m3_go","sfl_siya"),st("跟着脚印走到 ^orange;林子尽头^reset;","m3_walk","mem3_prey"),st("替小嘶牙决定，^orange;放不放箭^reset;","m3_done","mem3_prey")],900)
    R.siya=[({"flags":["m2_done"],"no":["c4_brief"],"node":"f1"},{
      "f1":n(["嘶牙等你很久了！炖肉都等成两份了。","伊洛说，第二份给“不会做梦的人”。叶族不做梦！睡觉就是黑的，然后就饿了。嘶牙知道是哪里。嘶牙不喜欢那里。"],o("为什么不喜欢？","f1b"),o("带我去。","f1c")),
      "f1b":n("嘶牙的部落守着一片林子。林子里不许打猎。叶族不打猎！你想想！小嘶牙问为什么，长老说，因为林子里有一个东西，比我们更会打猎。",o("带我去。","f1c")),
      "f1c":n("去青冠丛林，找老刺。见面先让他闻，不要躲。躲的都是菜。",o("明白了。"),set=["c4_brief"])}),
     ({"flags":["c4_test"],"no":["c4_done"],"node":"f3"},{
      "f3":n(["吃完了？谁吃了谁？……好！是你吃了它！嘶牙就知道！","嘶牙闻到你身上有证词的味道。旧纸，灰，还有一点笑。"],o("它说，它们看不见叶族。","f3b")),
      "f3b":n("当然看不见！叶族是草，草不吸沙子，草不做梦。那个会算的东西，账本上没有草。所以……所以它写的所有打仗，都没有算到嘶牙。嘿。嘿嘿。",o("这很有用。","f3c")),
      "f3c":n("晚上来。嘶牙给你讲一个嘶牙不给别人讲的故事。带着空肚子来，听完就不饿了。",o("好。",set=["c4_done"]))}),
     ({"flags":["c4_done"],"no":["m3_done"],"node":"m3"},{
      "m3":n(["坐。今天不吃。","叶族吸不了忆砂，所以嘶牙求赛弥帮忙，用你的脑袋来装嘶牙的故事。你来当小嘶牙。小嘶牙手里有一把弓，腿在抖。"],o("（闭上眼睛）",set=["m3_go"],warp=P+"sflmemthree"),o("改天。"))})]
    talk("elder","elder",[{"flags":["c4_boss"],"node":"z"},{"flags":["c4_feast"],"node":"e"},{"flags":["c4_i1","c4_i2","c4_i3"],"node":"d1"},{"flags":["c4_track"],"node":"c"},{"flags":["c4_elder"],"node":"b"},{"node":"a"}],
      a=n(["（他凑过来，从你的头顶闻到鞋尖。）","铁。面包。害怕，一点点。没有沙子。好。老刺是老刺。这里是青冠。这里的规矩：站着的是客人，躺着的是菜。"],o("林子里有什么？","a2")),
      a2=n(["老刺的爷爷的爷爷的爷爷，跟一个亮亮的人打赌。亮亮的人很高，很有礼貌，拿着叉子。他说，谁先饿，谁就输。","他睡着了，睡了四千年。昨天，林子里少了两头熊。"],o("我去看看痕迹。",set=["c4_elder"])),
      b=n("往东走，看地上。它走路很轻，但是它吃东西很吵。"),
      c=n(["脚印只有左脚。他单脚站着吃饭！老刺的爷爷说过！他真的醒了！","不打。先请他吃饭。菜单老刺背得出来：会笑的蘑菇，发光的蜂蜜，还有我们的盐。盐被偷猎的抢走了。"],o("我去找材料。")),
      d1=n(["（他把三样东西放进锅里，搅了四下，闻了闻，又放回去一个蘑菇。）","好了。难吃得很正宗。铃在洞口，你去敲。敲完不要坐下。坐下的是菜。"],o("我去敲铃。",set=["c4_feast"])),
      e=n("老刺在桌子底下。老刺不是怕，老刺在检查桌子腿。"),
      z=n("赌赢了！四千年！老刺先饿的，但是他先死的！规则没说这个！"))
    for i,t in enumerate(("（一只脚印，三米长，只有左脚。旁边的树皮上刻着一个整齐的叉号，像是有人在点菜。）","（半头熊。切口平整，摆得很好看，旁边配了三片叶子作装饰。）","（树干上钉着一张纸：“肉质偏柴。此地的绿色小点心较往年瘦。三星。”墨迹还没有干。）","（巨大的餐巾挂在树枝上，绣着先驱者的字：“^orange;请勿与食物交谈。^reset;”）")): note("jun_t%d"%(i+1),t)
    talk("jun_test","prisoner",[{"flags":["c4_test"],"node":"z"},{"flags":["c4_boss"],"node":"a"},{"node":"no"}],
      no=n("（树洞里有光。猎主的影子挡在前面。）",who="none"),
      a=n(["（影像里的人这次在啃一块面包。）","第二份证词，给叶族。他们不识字，也不做梦，所以我唱给他们听，唱了十一遍，他们终于不想吃我了。","证词是：“^orange;它看不见不做梦的人。^reset;”律算靠梦收集人心。谁不做梦，谁就是账本上的一个洞。","如果你需要对它撒谎，就请叶族替你去说。"],o("（收好第二份证词）",set=["c4_test","t_floran"])),
      z=n("（影像里的人还在啃面包。）",who="none"))
    talk("mem3","siya",[{"flags":["m3_done"],"node":"z"},{"node":"a"}],
      a=n(["（猎物就在前面。它也很小，和小嘶牙一样小。它也是绿色的。）",["siya","他们说，第一次狩猎要带回最难打的东西。小嘶牙追了三天。追到的是隔壁部落的小孩。她手里也有一把弓，也在抖。"]],o("放箭。","b"),o("放下弓。","c")),
      b=n(["（箭飞出去，钉在她旁边的树上。她吓得把弓扔了。）",["siya","嘶牙射歪了。大家都说嘶牙射歪了。嘶牙从来没有射歪过。"]],o("（睁开眼睛）",set=["m3_walk","m3_done"],warp=P+"sflmsmarket")),
      c=n(["（两把弓都放在了地上。她从口袋里掏出半块肉，掰成两半。）",["siya","这就是嘶牙第一次做饭。火生得很难看。她说好吃。嘶牙后来就一直做饭。"]],o("（睁开眼睛）",set=["m3_walk","m3_done"],warp=P+"sflmsmarket")),
      z=n("（记忆到这里就结束了。）",o("（睁开眼睛）",warp=P+"sflmsmarket")))
    dest("青冠丛林，叶族禁猎地","sfljungle","c4_brief","c4_test")
def tree(s,x,y,h,w=14,seed=0,leaf=("leafpile",)):
    """a giant tree behind everything, painted with blocks of the background"""
    m=s.m; r=np.random.default_rng(seed)
    for i in range(h): ww=int(w*(1.5-.9*i/h))+(int(10*(1-i/14)) if i<14 else 0); q=x+int(4*np.sin(i/23+seed)); m.rect(q-ww//2,y+i,ww,1,WOODY,"bg"); m.rect(q-ww//2,y+i,2,1,WOODY2,"bg")
    yy,xx=np.mgrid[0:m.h,0:m.w]
    for _ in range(11): a,b,c=x+int(r.normal(0,w*2.2)),y+h+int(r.normal(-6,16)),int(r.integers(14,30)); k=((xx-a)**2+((yy-b)*1.4)**2<c*c)&(m.bg==0)&(m.fg==0); m.bg[k]=m.mid(LEAFY if r.random()<.6 else LEAFY2)
WOODY,WOODY2,LEAFY,LEAFY2="penumbralbark","aenlog","jadeMorass_tile1","polar_tile5"
def maps(out,dump,world,sky):
    W,H=1800,430; s=Level("sfljungle","青冠丛林",W,H,FLORA,404); m=s.m
    s.land([(0,250),(30,150),(70,110),(420,110),(520,126),(760,118),(840,150),(1080,142),(1180,120),(1330,120),(1400,96),(1700,96),(1740,150),(W,280)],"grass" if 0 else FLORA["soil"] if "soil" in FLORA else "dirt","mud",amp=5); Y=110; s.levels=[Y]; s.mod="grass"
    for i,x in enumerate(range(90,1330,74)): tree(s,x+(i%3)*9,s.g(x)-3,110+(i*37)%90,12+(i%4)*3,i)
    s.pad(60,420,Y); kw=dict(styles=[FLORA],props=["ga:deco_6","ga:deco_4","ga:light_2","xp:deco_28","xp:deco_27","ga:deco_5","or:deco_11"],widths=(28,46),fh=(10,12),gap=(8,16))
    s.street_rooms(96,400,Y,["ruin","green","florist","homesand","kitchen","tea"],floors=(2,5),roofs=("dome","step"),keep=((214,262),),**kw)
    m.start(76,Y+1); s.log(64,Y,"ark_home","home_beacon","sflbeacon"); s.who("elder",240,Y,"jun_elder","elder"); s.mid("sfltree3",240,Y,force=True)
    # ruins of the hunter's estate in the wood
    for x,w,kd in((560,60,["ruin","ruin|crypt","ruin"]),(880,70,["ruin|green","ruin","precursor"]),(1090,60,["ruin","palace"])): y=s.pad(x-4,x+w+4); s.tower(x,y,w,kd,13,dict(OBSID,plat=FLORA["plat"]),"step")
    y=s.pad(720,790); s.tower(724,y,62,["bunk","store|cargo"],12,RUST); s.scatter(700,722,y,["mi:tallOutpostCrate","sb:storage_10"],.8)
    for i,x in enumerate((470,640,850,1040)): s.log(x,s.g(x),"jun_t%d"%(i+1),"jun_t%d"%(i+1),"sflstele",flag="c4_t%d"%(i+1)) if 0 else s.log(x,s.pad(x-2,x+8,clear=24),"jun_t%d"%(i+1),"jun_t%d"%(i+1),"sflstele",flag="c4_t%d"%(i+1))
    s.on("trk",{"flags":["c4_t1","c4_t2","c4_t3","c4_t4"],"no":["c4_track"]},{"flag":"c4_track"},{"delay":1.5,"radio":[["siya","写点评的那个！老刺的爷爷的爷爷跟他打过赌！快回去！不要走直线！"]]})
    for i,(x,t) in enumerate(((600,"蘑菇笑得很大声。你一边道歉一边把它摘了下来。"),(960,"蜂蜜在罐子里发着光，还在小声嗡嗡叫。"),(756,"一袋盐，袋子上缝着部落的爪印。"))): y=s.free(x,s.pad(x-4,x+8,clear=1) if 0 else s.g(x),6,6); s.thing(("sflurn","sflurn","sfllocker")[i],x,s.g(x),"jun_i%d"%(i+1),need=["c4_track"],needText=[["siya","先别碰！先问老刺！"]],flag="c4_i%d"%(i+1),doneFlag="c4_i%d"%(i+1),radio=[["none",t]])
    s.fight("j1",(500,90,540,170),F("goon","j1",[580,140],3)); s.fight("j2",(690,90,720,170),F("goon","j2",[760,s.g(760)+4],3),F("goonx","j2",[775,s.g(760)+4]),{"radio":[["enemy","谁？这片林子的皮子我们包了！"]]}); s.fight("j3",(920,110,970,190),B("primoPoptop","j3",[1000,s.g(1000)+6],None,150,.5,2),flags=["c4_track"]); s.fight("j4",(1080,100,1130,180),F("carn","j4",[1160,s.g(1160)+4],3),F("butch","j4",[1175,s.g(1175)+4]),{"radio":[["enemy","客人请这边走。主人已经铺好餐巾了。"]]})
    # the banquet cave
    C=96; s.s=dict(OBSID); m.air(1400,C,310,120); s.fill((m.fg==0)&(np.arange(m.h)[:,None]>=C)&(np.arange(m.h)[:,None]<C+120)&(np.arange(m.w)[None]>=1400)&(np.arange(m.w)[None]<1710),OBSID["back"],fg=False); s.hx[1400:1710]=C; m.rect(1400,C-1,310,1,OBSID["street"])
    n_=np.random.default_rng(5); 
    for x in range(1396,1716): t=C+int(96-60*((x-1555)/160)**2*.6+n_.integers(0,3)); m.rect(x,t,1,30,"mud")
    s.pillars(1430,1700,C,C+70,64,8); s.furnish(1440,1520,C,20,"dining"); s.furnish(1600,1660,C,20,"dining"); s.furnish(1530,1590,C,20,"palace")
    s.thing("sflthumper",1364,s.pad(1356,1380,clear=20),"jun_bell",need=["c4_feast"],flag="c4_bell",doneFlag="c4_bell",needText=[["elder","还没有菜！没有菜敲铃，我们就是菜！"]],radio=[["none","叮。林子里所有的鸟同时不叫了。"]]); s.log(1680,C,"jun_test","jun_test","sflstele")
    s.boss("c4_boss",["c4_bell"],(1440,C,1670,C+40),B("sfltitan_gourmet","boss",[1590,C+22]),[["none","一张比帆还大的餐巾从洞顶飘下来。“晚上好。”一个很有教养的声音说，“今天的主菜居然是自己走进来的。”"],["siya","嘶牙不是主菜！嘶牙是厨师！"]],[["none","“……火候刚好。”那个声音说，“四星。”然后就再也没有说话。"],["elder","赢了！老刺赢了！桌子底下的都出来！"]],"击败猎主",win=[{"money":1200}])
    s.first=[["none","青冠丛林。树冠遮住了整片天空，光是绿色的，连影子也是绿色的。没有人打猎，所以这里安静得不像叶族的地方。"],["siya","先让老刺闻！不要躲！"]]
    s.crowds([("villager",["floran"])],34,["外来的！闻一闻！……没坏。","青冠不打猎。青冠种土豆。土豆不会跑，很没意思。","老刺昨天数了三遍，熊少了两头。","晚上别往东走。东边有人在磨刀叉。","你的朋友嘶牙？他小时候射箭从来不会歪。就歪过一次。","叶族睡觉是黑的。你们睡觉有画？真可怕。"])
    s.out(out,dump,world,sky,"/parallax/surface/arcana_verdant.parallax",200,((40,90,70),(130,190,120)),"/music/woodland-trance.ogg",ambient=.7,lights="leaf",step=40,surface=100)
    # ---------------- first hunt
    W,H=620,230; s=Level("sflmemthree","第一次狩猎",W,H,FLORA,14); m=s.m; s.land([(0,150),(30,70),(200,64),(330,84),(480,70),(580,74),(620,160)],"dirt","mud",amp=3); s.levels=[70]; s.mod="grass"
    for i,x in enumerate(range(60,600,58)): tree(s,x,s.g(x)-3,70+(i*31)%50,10,i+40)
    m.start(50,s.g(50)+1); s.log(38,s.pad(34,60,clear=30),"ark_home","mem_leave","sflbeacon"); y=s.pad(530,552,clear=30); s.log(540,y,"mem3_prey","mem3","sflstele"); s.scatter(100,500,70,["ga:deco_6"],0)
    s.enter("a",(180,40,220,110),{"radio":[["siya","第一天。小嘶牙数了四十棵树。每一棵都比小嘶牙大。"]]}); s.enter("b",(340,60,380,130),{"radio":[["siya","第二天。脚印很轻。小嘶牙想，这个猎物一定很厉害，因为它也在绕圈子。"]]}); s.enter("c",(490,50,520,120),{"flag":"m3_walk"},{"radio":[["siya","第三天。小嘶牙闻到了。不是肉，是另一个害怕。"]]})
    s.out(out,dump,world,sky,"/parallax/surface/arcana_viridescent.parallax",150,((30,60,50),(90,150,100)),"/music/frozen-in-time.ogg",ambient=.65,lights="leaf",step=30,surface=70)
