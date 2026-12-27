"""第六章 断翼圣山；往事 神的回信"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    T=("yeduo","叶铎"); I=("priest","夷则"); U=("pilgrim","小榆")
    quest("sfl2_h1","断翼圣山 · 朝圣者","《群星志》：“翼族相信，从圣山塔顶跳下去的人会飞到神的身边。塔底的清洁工对此有不同看法，但是没有人问过他。”\n\n第四份证词托付给了“抬头看天的人”。叶铎沉默了一整个晚上，然后开始擦盔甲。","小榆十六岁。她把号码牌别在翅膀上，四十一号。她说，数字很吉利。",T,
      [st("到 ^orange;礼拜堂^reset; 找叶铎","c6_brief","sfl_yeduo"),st("从船坞出发，前往 ^orange;断翼圣山^reset;","c6_land","ms_launch"),st("和山脚下的朝圣者 ^orange;小榆^reset; 谈谈","c6_pil","mt_pil"),st("爬上 ^orange;中殿^reset;，见大祭司夷则","c6_priest","mt_priest")],1200)
    quest("sfl2_h2","断翼圣山 · 三面镜子","献祭在日落开始。塔门由光来开：三面铜镜，从低到高，把光一层一层送上去。\n\n砂民的使者说，这机关是他们的祖先造的。大祭司说，他们的祖先不会造机关。","光打在塔门上，照出了一幅很旧的壁画。壁画上，砂民和翼族站在一起，都有翅膀。",T,
      [st("转动 ^orange;低处的铜镜^reset;","c6_m1","mt_m1"),st("转动 ^orange;中层的铜镜^reset;","c6_m2","mt_m2"),st("转动 ^orange;高处的铜镜^reset;","c6_m3","mt_m3"),st("看清 ^orange;塔门上的壁画^reset;","c6_mural","mt_mural")],900)
    quest("sfl2_h3","断翼圣山 · 神的声音","塔顶的神像开口说话了。它说，四十一个人，一个也不能少。\n\n叶铎说，他从小就熟悉这个声音。昨天，他在引擎室里又听见了一次。","翅膀是用来飞的。塔底的清洁工说，今天是他工作四十年来最轻松的一天。",T,
      [st("登上 ^orange;塔顶^reset;","c6_top","mt_idol"),st("击败 ^orange;克鲁艾克斯的回声^reset;","c6_boss","mt_idol"),st("在神像里找到 ^orange;第四份证词^reset;","c6_test","mt_idol"),st("决定对 ^orange;朝圣者^reset; 说什么","c6_choice","mt_crowd"),st("回 ^orange;礼拜堂^reset; 见叶铎","c6_done","sfl_yeduo")],1600)
    quest("sfl2_m5","往事 · 神的回信","叶铎还是祭司的时候，给神写过一封信。神回了信。\n\n^orange;“我一直没有告诉别人，信上写了什么。”^reset;","叶铎把信折成一只纸鸟，从礼拜堂的窗口放了出去。它飞得很稳。",T,
      [st("到 ^orange;礼拜堂^reset; 找叶铎","m5_go","sfl_yeduo"),st("在 ^orange;寒冷的神殿^reset; 读完神的回信","m5_done","mem5_letter")],900)
    R.yeduo=[({"flags":["m4_done"],"no":["c6_brief"],"node":"h1"},{
      "h1":n(["第四份在圣山。我知道是哪一座塔。我在那里当过祭司。","明天是献翼日。每一年，四十一个人从塔顶跳下去，飞向克鲁艾克斯。经文说，祂会接住他们。"],o("祂接住过吗？","h1b"),o("我们去阻止。","h1c")),
      "h1b":n("我当祭司的时候数过。三百一十二个，祂一个也没有接住。我在讲台上说了出来，然后走得比他们的箭快。……可是昨天夜里，我还是祈祷了。习惯比信心活得久。",o("我们去阻止。","h1c")),
      "h1c":n("请不要伤害朝圣者。他们是认真的。认真的人最难劝，因为他们也在劝自己。",o("出发。"),set=["c6_brief"])}),
     ({"flags":["c6_choice","c6_truth"],"no":["c6_done"],"node":"h3"},{
      "h3":n(["你当着所有人的面说了。我站在下面，听见四百年的经文，一页一页地掉在地上。","有人哭了，有人骂我。小榆问我，那她以后该往哪里飞。我说，随便哪里。她想了很久，说，这好可怕。"],o("我做错了吗？","h3b")),
      "h3b":n("没有。可是我需要一点时间。我想知道，一个没有神的战士，早上起来应该先做什么。",o("我陪你想。",set=["c6_done"]))}),
     ({"flags":["c6_choice","c6_faith"],"no":["c6_done"],"node":"h4"},{
      "h4":n(["你说，神让他们活着。他们都相信了。四百年来第一次，献翼日结束的时候，塔底是干净的。","你替他们保住了信仰。也替我保住了。谢谢你。……可是我知道那不是真的，对吗？"],o("你自己决定。","h4b")),
      "h4b":n("嗯。知道真相，然后继续祈祷。也许这才叫信心。我会记住你今天的好意。",o("回去吧。",set=["c6_done","yd_trust"]))}),
     ({"flags":["c6_done"],"no":["m5_done"],"node":"m5"},{
      "m5":n(["那时候我还是祭司。我的孩子病得很重。我爬上神殿的屋顶，给神写了一封信，绑在风筝上。","第二天早上，风筝回来了。上面有回信。"],o("（看看那封信）",set=["m5_go"],warp=P+"sflmemfive"),o("改天。"))})]
    talk("pil","pilgrim",[{"flags":["c6_choice"],"node":"z"},{"flags":["c6_pil"],"node":"b"},{"node":"a"}],
      a=n(["你也是来献翼的吗？啊，你没有翅膀。那你一定是来送行的。谢谢你！","我是四十一号，最后一个。我奶奶说，最后一个最光荣，因为神会记得最清楚。"],o("你不害怕吗？","a2")),
      a2=n("害怕呀。昨天晚上我练习了一百次，每次都是跳到一半就醒了。可是神跟我说话了。真的！就在梦里，祂叫我的名字，声音特别温柔。",o("祂还说了什么？","a3")),
      a3=n("祂说，一个也不能少。",o("（记下这句话）",set=["c6_pil"])),
      b=n("大祭司在中殿。上山的路很长，台阶有四千级，不过石头是暖的。"),
      z=n("我现在有好多时间啊。我想先去看海。你说，海有没有塔高？"))
    talk("priest","priest",[{"flags":["c6_choice"],"node":"z"},{"flags":["c6_mural"],"node":"c"},{"flags":["c6_priest"],"node":"b"},{"node":"a"}],
      a=n(["外乡人，请收起你的武器。这里只有一种死法，是自愿的。","我知道你想说什么。我也年轻过。我第一次看献翼的时候九岁，负责拿花。"],o("祂真的会接住他们吗？","a2")),
      a2=n(["我每天晚上都听见祂的声音。四百年来，每一任大祭司都听见同样的话，一个字都不差。","你告诉我，除了神，还有谁能四百年不改口？"],o("……机器。","a3")),
      a3=n("……塔门由光来开。日落之前，如果你能走到神像面前，就亲自去问祂。我不会拦你。我也想知道答案。",o("我会去问。",set=["c6_priest"])),
      b=n("镜子一共三面，从低到高。小心守殿的人，他们比我更不想知道答案。"),
      c=n("那幅壁画，历代大祭司都见过。我们用一块布把它盖住了。布每十年换一次。"),
      z=n("四百年，一个字都不差。原来那不是忠诚，是录音。……我去拿扫帚。塔底以后归我扫。"))
    talk("sandguide","sandman",[{"node":"a"}],a=n(["我们的祖先也有翅膀。来到沙漠以后，风沙太大，就慢慢收起来了。","涸泉大人说，这座山是我们一起造的。后来有一个声音对山上的人说，山下的人不配；又对山下的人说，山上的人是骗子。同一个声音，同一天晚上。"],o("我会去看看塔门。")))
    note("mt_mural","（光照亮了整扇门。壁画上，两群人一起推着一块大石头。一群住在山上，一群住在山下，都有翅膀。）","（右下角有一行先驱者的小字：“^orange;合并信仰效率过低。建议拆分，令其竞争。^reset;——衡律”）",["yeduo","……我学会的第一首圣歌，唱的就是山下的骗子。"])
    talk("mt_idol","prisoner",[{"flags":["c6_test"],"node":"z"},{"flags":["c6_boss"],"node":"a"},{"node":"no"}],
      no=n("（神像的眼睛是一对旧喇叭。它正在说话。声音很温柔。）",who="none"),
      a=n(["（神像裂开了，里面是空的，只有一张小板凳，和一段影像。）","第四份证词。我坐在神的肚子里录这一段，这里回声很好。","证词是：“^orange;它没有敌人。它以为自己在救人。^reset;”它的每一次杀戮，账本上都写着“挽救”。请不要恨它，恨会让它更有把握。","这份交给翼族。他们抬头看天看得最久，应该最先知道，天上没有人。对不起。"],o("（收好第四份证词）",set=["c6_test","t_avian"])),
      z=n("（小板凳还在里面。）",who="none"))
    talk("mt_crowd","priest",[{"flags":["c6_choice"],"node":"z"},{"flags":["c6_test"],"node":"a"},{"node":"no"}],
      no=n("四十一个人都在这里等日落。风很好。"),
      a=n(["声音停了。四百年来第一次。所有人都在看你，外乡人。","告诉我们。祂说了什么？"],o("神像是空的，里面是一台喇叭。","t"),o("神说：都回家去吧。","f")),
      t=n(["（没有人说话。过了很久，第一个人摘下了号码牌。然后是第二个。）","……谢谢你没有骗我们。请给我们一点时间，不恨你。"],o("（离开塔顶）",set=["c6_choice","c6_truth"])),
      f=n(["（有人跪了下来，有人笑了。小榆问：“祂真的说了让我们回家？”）",["yeduo","……祂说了。"],"那就回家。把花也带回去。"],o("（离开塔顶）",set=["c6_choice","c6_faith"])),
      z=n("风很好。适合散步。"))
    talk("mem5","yeduo",[{"flags":["m5_done"],"node":"z"},{"node":"a"}],
      a=n(["（风筝挂在屋檐上，信纸冻得很硬。上面的字工整得像印刷：）","“^orange;叶铎：你的孩子将在第九天死去。此事无法更改。请不要悲伤，你将因此成为一名优秀的军官。你的悲伤有助于此。^reset;”"],o("（继续读）","b")),
      b=n(["孩子在第九天死了。我以为这是神迹。祂预先告诉了我，祂一定很在乎我。","这么多年，我一直觉得最后那句话是祝福。昨天我又看了一遍。那不是祝福，那是一份……配方。"],o("你不是谁的配方。","c"),o("你的孩子叫什么名字？","d")),
      c=n("……嗯。我现在知道了。",o("（把信收好）",set=["m5_done"],warp=P+"sflmscathedral")),
      d=n("叶舟。八岁。最喜欢折纸鸟。已经很多年没有人问过我了。",o("（把信收好）",set=["m5_done"],warp=P+"sflmscathedral")),
      z=n("（屋檐上还挂着半截风筝线。）",o("（离开）",warp=P+"sflmscathedral")))
    dest("断翼圣山，翼族神殿","sflmount","c6_brief","c6_choice")
def maps(out,dump,world,sky):
    W,H=1100,900; s=Level("sflmount","断翼圣山",W,H,AZTEC,606); m=s.m; Y=70; X=np.arange(W)
    # the mountain is a stack of terraces that swing from side to side; each one is a quarter of the temple city
    s.land([(0,200),(30,110),(60,Y),(330,Y),(420,Y+10),(520,Y+50),(1040,Y+60),(1080,220),(W,300)],"aztec","aztec",amp=0,depth=3); s.levels=[Y]
    s.pad(50,330,Y); core=AS+"13"
    LV=[(398,1046,Y+66),(420,960,Y+172),(450,940,Y+282),(480,910,Y+396),(510,880,Y+514)]
    for a,b,y in LV: m.rect(a,y-10,b-a,10,"aztec"); m.rect(a,y-1,b-a,1,AZTEC["street"]); m.rect(a+4,y-14,b-a-8,4,AZTEC["edge"],"bg"); [m.rect(x,y-24,4,14,"aztec","bg") for x in range(a+14,b-10,26)]
    s.levels+= [y for _,_,y in LV]; [m.rect(x,Y-10,1,LV[0][2]-Y,"aztec") for x in range(396,1046)]
    for i,(a,b,y) in enumerate(LV):                    # the temple wall behind every terrace: bays, pillars, tall windows
        t=LV[i+1][2]-10 if i+1<len(LV) else y+190; k=(m.fg[y:t,a+12:b-12]==0)&(m.bg[y:t,a+12:b-12]==0); m.bg[y:t,a+12:b-12][k]=m.mid(AS+"12")
        for x in range(a+34,b-20,46): m.rect(x-3,y,7,t-y,AS+"5","bg"); m.rect(x-6,t-5,13,5,AS+"3","bg"); m.rect(x-6,y,13,3,AS+"3","bg"); m.rect(x+17,y+(t-y)//2,12,(t-y)//3,AS+"13","bg"); m.rect(x+20,y+(t-y)//2+3,6,(t-y)//3-6,AS+"11","bg")
        m.rect(a+6,t-9,b-a-12,3,AS+"8","bg"); m.rect(a+12,y+(t-y)//2-8,b-a-24,2,AS+"8","bg")
    # stairs from the foot of the mountain to the first terrace, then a lift shaft in the rock on alternating sides
    m.air(330,Y,60,90); 
    for i in range(66): m.rect(330+i,Y-6,1,6+i+1,"aztec"); 
    m.fg[Y+66:Y+110,380:400]=0
    for i,((a,b,y),(a2,b2,y2)) in enumerate(zip(LV,LV[1:])): s.shaft((b2-26) if i%2==0 else (a2+4),y,y2)
    kw=dict(styles=[AZTEC,SAND,AZTEC],props=["as:deco_2","so:deco_1","so:light_1","sflsconce","ho:deco_4"],roofs=("step","flat","dome"),widths=(34,56),fh=(12,14),gap=(12,20))
    s.street_rooms(96,320,Y,["homesand","tea","kitchen","green","cloth"],floors=(2,3),**kw)
    s.street_rooms(430,918,LV[0][2],["chapel","homesand","scribe","tea","dojo"],floors=(3,4),keep=((640,740),),**kw)
    s.street_rooms(492,880,LV[1][2],["library","chapel","dojo","scribe"],floors=(3,4),keep=((650,730),),**kw)
    s.street_rooms(516,870,LV[2][2],["crypt","chapel","scribe","precursor"],floors=(3,4),keep=((660,740),),**kw)
    s.street_rooms(552,840,LV[3][2],["chapel","crypt","palace"],floors=(2,4),keep=((640,760),),**kw)
    m.start(78,Y+1); s.log(66,Y,"ark_home","home_beacon","sflbeacon"); s.who("pilgrim",230,Y,"mt_pil","pil"); s.who("sandman",290,Y,"mt_sand","sandguide"); s.who("priest",700,LV[1][2],"mt_priest","priest")
    TX=[("光穿过中殿的窗户，落在上一层的台阶上。","mt_m1",900,LV[1][2]),("第二束光。守殿的人开始往后退，他们从来没有见过塔里这么亮。","mt_m2",492,LV[2][2]),("第三束光打在塔门上。门上的布烧了起来，烧得很慢，像在等人看清楚。","mt_m3",860,LV[3][2])]
    for i,(t,u,x,y) in enumerate(TX): s.thing("sflgyro",x,y,u,need=["c6_priest"]+(["c6_m%d"%i] if i else []),needText=[["none","铜镜生了锈，转不动。前面的光还没有照到这里。"]],flag="c6_m%d"%(i+1),doneFlag="c6_m%d"%(i+1),radio=[["none",t]])
    s.log(700,LV[3][2],"mt_mural","mt_mural","sflstele",flag="c6_mural")
    y=LV[4][2]; s.mid("sflcolossus_clean",700,y,force=True)
    for q in(-1,1): 
        for k in range(3): m.rect(700+q*(60+k*34)-3,y,7,70-k*14,"aztec","bg"); m.rect(700+q*(60+k*34)-5,y+70-k*14,11,3,AZTEC["edge"],"bg")
    s.log(700,y,"mt_idol","mt_idol","sflconsole"); s.thing("sflstele",800,y,"mt_crowd",reuse=True,dialog="mt_crowd"); [s.folk(770+i*8,y,"sflmountr0","avian") for i in range(8)]
    for x in(640,760): s.mid("sflbell",x,LV[2][2],force=True)
    for i,k in enumerate((("sunw",560,0,3),("suns",620,1,3),("shg",840,1,2),("shs",620,2,3),("shm",800,2,2),("sunw",620,3,3),("shs",800,3,3))): t,x,l,nn=k; yy_=LV[l][2]; s.fight("m%d"%i,(x-60,yy_,x-20,yy_+16),F(t,"m%d"%i,[x,yy_+3],nn),flags=["c6_priest"] if l<2 else [])
    s.boss("c6_boss",["c6_mural"],(560,y,860,y+50),B("sfltitan_echo","boss",[700,y+40]),[["none","神像睁开了眼睛。那声音像母亲，像老师，像所有你愿意相信的人。“四十一个。一个也不能少。”"],["yeduo","闭嘴。你不是祂。"]],[["none","“一个也不能……一个也……一个……”声音越来越慢，像一盘卷住的磁带。"],["yeduo","原来祂的声音，是会卡住的。"]],"击败克鲁艾克斯的回声",win=[{"money":1300},{"flag":"c6_top"}])
    s.enter("top",(560,y,860,y+30),{"flag":"c6_top"},flags=["c6_mural"])
    s.first=[["none","圣山从云里长出来，一层一层的神殿像台阶一样叠上去。山脚下排着长长的队，每个人的翅膀上都别着一个号码。"],["yeduo","这里比较轻。你跳起来的时候，会觉得有人托着你。小时候，我以为那就是神。"]]
    s.crowds([("villager",["avian"])],40,["四十一个号码，今年都发完了。","圣山的石头是暖的，你摸摸看。","别看山下那些人。他们没有翅膀，也没有经文。","祂昨天晚上又说话了，一个字都不差。","我爷爷是那一年的十七号。我们全家都很光荣。","塔底的清洁工从来不参加庆典，真没有礼貌。"])
    s.out(out,dump,world,sky,"/parallax/surface/arcana_cloudpeak.parallax",225,((90,150,220),(255,210,160)),"/music/over-the-spring-horizon.ogg",ambient=.8,lights="day",step=46,surface=60,gravity=48)
    W,H=440,220; s=Level("sflmemfive","神的回信",W,H,SAND,16); m=s.m; Y=60; s.land([(0,150),(30,Y),(410,Y),(440,150)],"snow","ice",amp=2); s.levels=[Y]; s.pad(20,420,Y)
    s.house(110,Y,90,["chapel","scribe|chapel","crypt"],14,SAND,"step"); s.house(220,Y,60,["homesand","chapel"],14,AZTEC,"step"); s.house(300,Y,70,["library|scribe","chapel"],14,SAND,"dome"); m.start(50,Y+1); s.log(38,Y,"ark_home","mem_leave","sflbeacon"); s.log(390,Y,"mem5_letter","mem5","sflstele"); s.mid("sflbell",90,Y,force=True)
    s.enter("a",(150,Y,180,Y+12),{"radio":[["yeduo","第一天，我每隔一小时出来看一次风筝。"]]}); s.enter("b",(280,Y,300,Y+12),{"radio":[["yeduo","孩子问我神回信了没有。我说，邮路很远。"]]}); s.first=[["yeduo","那年冬天特别长。神殿的水缸都冻裂了。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_eminsnowForest.parallax",170,((90,120,170),(190,200,220)),"/music/permafrost.ogg",ambient=.8,lights="warm",step=26,surface=60)
