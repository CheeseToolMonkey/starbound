"""第十一章 万舰之夜（两场舰战，三座锚塔）"""
from chap import *
from ms import *
P="InstanceWorld:"
def texts():
    H=("hawk","雷恩·霍克"); S=("saimi","赛弥")
    quest("sfl2_r1","万舰之夜 · 谁来了","《群星志》：“天喉是一颗快要死的恒星。它旁边的星门有一百公里宽，据说能通往另一个宇宙。门票价格：^orange;一颗恒星^reset;。”\n\n终律舰队正在星门前集结。它们只差一台引擎，而那台引擎，正在朝它们开过去。","星图上，友军的绿点一个接一个亮起来。有的你认识，有的你不认识，有的你打过。",H,
      [st("到 ^orange;舰桥^reset; 清点援军","c11_brief","sfl_hawk"),st("驾驶护卫舰，在 ^orange;巨舰之间^reset; 撕开缺口","c11_n1","ms_launch"),st("回舰桥，^orange;分派盟友^reset;","c11_plan","sfl_hawk"),st("击沉歼星舰 ^orange;“裁定者”^reset;","c11_n2","ms_launch")],3000)
    quest("sfl2_r2","万舰之夜 · 三座锚塔","星门靠三座锚塔定在天上。塔倒了，门就关不上，也开不全。\n\n裁定者的残骸正好撞在门框上，像一座搭好的桥。桥的另一头，全是敌人。","第三座塔熄灭的时候，整扇星门歪了一下。门后面，露出一颗月亮那么大的灯。",H,
      [st("从残骸登上 ^orange;星门^reset;","c11_land","ms_launch"),st("关闭 ^orange;第一座锚塔^reset;","c11_t1","gate_t1"),st("关闭 ^orange;第二座锚塔^reset;","c11_t2","gate_t2"),st("击败守塔的 ^orange;终律骑士^reset;","c11_boss","gate_t3"),st("关闭 ^orange;第三座锚塔^reset;","c11_t3","gate_t3"),st("回 ^orange;舰桥^reset;。晨星号着火了","c11_done","sfl_hawk")],3000)
    # the muster: who comes depends on what was done before
    come=lambda f,no,t,to:o(t,to,flags=f,no=no)
    R.hawk.append(({"flags":["i4_done"],"no":["c11_brief"],"node":"r1"},{
      "r1":n(["天喉。四十年前我从地球出发的时候，导航仪上的默认目的地就是这里。我一直以为是出厂设置。","舰队快齐了。你想听谁来了，还是直接出发？"],o("谁来了？","r2"),o("出发。","r9")),
      "r2":n("自己看吧。问到谁，谁就在。",
        come(["vilga_saved"],[],"赤环来了吗？","ra"),come(["vilga_dead"],[],"赤环来了吗？","rb"),come(["lost_guild"],[],"领航会来了吗？","rc"),come([],["lost_guild"],"领航会来了吗？","rd"),come(["c5_break"],[],"那个王国呢？","re"),come(["c5_dream"],[],"那个王国呢？","rf"),o("还有呢？","r3")),
      "r3":n(["叶族来了四百条船，船上全是锅。鲛人把整座城浮上来了，说是顺便换换水。砂民带了水，自己的水。","还有几架飞碟，开飞碟的是企鹅。他们说自己是雇佣兵，要价一百万。我付了十块钱和一箱罐头鱼，成交。"],come(["c6_truth"],[],"翼族呢？","rg"),come(["c6_faith"],[],"翼族呢？","rh"),come(["lost_church"],[],"教团呢？","ri"),o("够了。出发。","r9")),
      "ra":n([["vilga","来了。全部。稿子上写的是，赤环今晚按兵不动。所以我让他们把灯全打开，喇叭也打开。"]],o("还有谁？","r2")),
      "rb":n("元帅的佩剑挂在舰桥上。今天早上有十一艘赤环的船，自己开过来了。他们说，看见剑了。只有十一艘。",o("还有谁？","r2")),
      "rc":n("没有来。奥蕾寄来一张发票，“诽谤费”，金额写的是零。我想，这是她道歉的方式，或者是她祝我们好运的方式。",o("还有谁？","r2")),
      "rd":n([["guild","来了来了。我今天免费。这句话我只说一次，你们最好录下来。"]],o("还有谁？","r2")),
      "re":n([["smith","来了！第四百三十二天！我们造了一艘船！形状像城堡，因为我们只会造城堡！"]],o("还有谁？","r2")),
      "rf":n("他们没有来。他们今天是集市日。不过榫头寄来一箱面包，刚刚出炉。",o("还有谁？","r2")),
      "rg":n([["pilgrim","来了！我叫小榆，四十一号！我们不会飞，所以我们学了开飞机！"]],o("还有谁？","r2")),
      "rh":n([["priest","来了。经文上说，神让我们回家。我查了一下地图，回家的路上有点堵，得先清一清。"]],o("还有谁？","r2")),
      "ri":n("教团没有来。他们说，被冤枉的人需要一点时间。夷则自己来了，带着一把扫帚。",o("还有谁？","r2")),
      "r9":n(["第一波你去。护卫舰小，巨舰的炮转得慢。在它们中间撕一条缝，晨星号跟着进来。","对了，赛弥说，今天晚上晨星号会着火。她见过。……我告诉她，那就让它烧得好看一点。"],o("出发。",set=["c11_brief"]))}))
    R.hawk.append(({"flags":["c11_n1"],"no":["c11_plan"],"node":"r5"},{
      "r5":n(["缺口开了，可是合得很快。“裁定者”堵在正中间，它一艘顶我们一支舰队。","盟友只能派往一个方向。你来定。"],o("全力支援护卫舰（拨 3000 像素改装经费）","r6",set=["ally_ship"]),o("登陆星门（锚塔守军更少）",set=["c11_plan","ally_gate"]),o("保护晨星号的居民（影响结局）",set=["c11_plan","ally_home"])),
      "r6":n("好。船坞的改装台今晚通宵，经费在这里。把能装的都装上。",o("出发。",set=["c11_plan"]),give=[{"name":"money","count":3000}])}))
    R.hawk.append(({"flags":["c11_t3"],"no":["c11_done"],"node":"r7"},{
      "r7":n(["（舰桥在晃。舷窗外面，十一公里的船身有三公里在烧。和你第一天看见的幻象一模一样。）","引擎还能用。我可以把晨星号撞进终律号，引擎就毁了，舰队就永远缺那一台。船上只需要留一个人关门。","我关过一次。我有经验。"],o("这一次，门不用关。","r7b"),o("让我留下来。","r7c")),
      "r7b":n([["wrench","补充：引擎可以拆。用时：四小时。我已经拆了三小时五十分钟。我没有告诉舰长，因为他会说服我。"],["hawk","……你们。"],["siya","舰长坐下！吃饭！"]],o("我们走正门。","r7d")),
      "r7c":n([["hawk","不行。你还没有喝过我泡的茶。真的茶，我藏了四十年。"],["wrench","打断一下。引擎已经拆下来了。没有引擎，谁也撞不了谁。请大家冷静。"]],o("……那就走正门。","r7d")),
      "r7d":n("（他慢慢坐了下来，手还放在那扇门的开关上。然后，他把手拿开了。）\n\n门开着。去吧，<player>。我给你留灯。",o("（敬礼）",set=["c11_done"]))}))
    for i,(a,b) in enumerate((("第一座锚塔的控制台。按钮上写着：“^orange;请勿按下。这是为了你们好。^reset;”","塔灭了。星门的左边垂了下来，像一扇掉了合页的门。"),("第二座锚塔的控制台。同一行字，下面多了一行：“^orange;请再考虑一下。^reset;”","塔灭了。远处的舰队乱了一下，它们的队形第一次不整齐。"),("第三座锚塔的控制台。只有一句话：“^orange;拜托了。^reset;”","塔灭了。星门歪在天上，后面透出一颗月亮那么大的灯。"))):
        f="c11_t%d"%(i+1); need=[["c11_land"],["c11_t1"],["c11_boss"]][i]
        talk("gate_t%d"%(i+1),"none",[{"flags":[f],"node":"z"},{"flags":need,"node":"a"},{"node":"no"}],no=n("（控制台锁着。）" if i<2 else "（控制台锁着。有人站在塔顶上看着你。）"),a=n("（"+a+"）",o("（按下去）",set=[f]),o("等一下。")),z=n("（"+b+"）"))
    dest("天喉外围，第一波（舰战）",">n1","c11_brief","c11_n1"); R.dests[-1]["nodes"]=copilot("n1","sflnighta","巨舰的炮转得慢。钻到它们中间去。")
    dest("歼星舰“裁定者”（舰战）",">n2","c11_plan","c11_n2"); R.dests[-1]["nodes"]=copilot("n2","sflnightb","先拆炮台，再打反应堆。"); dest("天喉星门，锚塔","sflanchor","c11_n2","c11_t3"); R.battles+=["sflnighta","sflnightb"]
def maps(out,dump,world,sky):
    W,H=2000,460; s=Level("sflanchor","天喉星门",W,H,dict(HOLY),1111); m=s.m; Y=110; s.land([(0,150),(30,Y),(560,Y),(640,Y+14),(1180,Y+14),(1260,Y+30),(W-30,Y+30),(W,190)],"exousia_tile17","exousia_tile22",amp=0); s.levels=[Y]; A1,A2=Y+14,Y+30; s.pad(14,560,Y); s.pad(650,1180,A1); s.pad(1270,W-14,A2)
    # the frame of the gate: a wall of the Precursors below, spans with lights
    for x in range(20,W-20,64): y=int(s.hx[x]); m.rect(x,y-70,10,60,"precursorsloped","bg"); m.rect(x+2,max(6,y-104),6,30,"precursorpipe","bg")
    for x0,x1,y in((60,540,Y),(660,1170,A1),(1280,1960,A2)): m.rect(x0,y-2,x1-x0,1,"slopedshinygold")
    # wreck of the star destroyer at the left end: where the player lands
    s.street_rooms(70,330,Y,["redwork","server","control","engine","bunk"],floors=(2,4),styles=[TITAN,RUST],widths=(38,58),fh=(11,12),gap=(12,20),roofs=("flat",),props=["mi:tallOutpostCrate","sflsandbag","sb:storage_10"]); s.scatter(336,372,Y,["sflsandbag","mi:tallOutpostCrate"],.7)
    kw=dict(styles=[HOLY,OBSID,SEA],props=["precursorobelisk","precursorcrystal2","ho:deco_4","sflsandbag","precursorpillar1"],widths=(40,64),fh=(12,14),gap=(14,24),roofs=("step","dome","flat"))
    s.street_rooms(680,880,A1,["precursor","server","armory","control"],floors=(3,5),**kw); s.street_rooms(1290,1660,A2,["precursor","server|precursor","barracks","lab","control"],floors=(3,6),**kw)
    def anchor(x,y,h):
        """an anchor tower: tapering, with a burning crown"""
        for i in range(h): w=int(34-16*i/h); m.rect(x-w//2,y+i,w,1,"precursorsloped","bg"); (m.rect(x-w//2,y+i,3,1,"slopedshinygold","bg"),m.rect(x+w//2-3,y+i,3,1,"slopedshinygold","bg"))
        for k in range(y+14,y+h-10,24): m.rect(x-20,k,40,3,"precursordetail","bg"); m.rect(x-3,k+6,6,12,AS+"11","bg")
        s.ring(x,y+h+16,14,19,"slopedshinygold"); s.ring(x,y+h+16,0,9,AS+"11"); [m.obj(x,y+k,"sfllight_cool") for k in range(20,h,30)]
    for i,(x,y) in enumerate(((450,Y),(1040,A1),(1820,A2))): anchor(x,y,190); s.log(x-2,y,"gate_t%d"%(i+1),"gate_t%d"%(i+1),"sflconsole")
    m.start(48,Y+1); s.log(34,Y,"ark_home","home_beacon","sflbeacon"); s.enter("ld",(60,Y,120,Y+14),{"flag":"c11_land"})
    for i,(k,x,y,c) in enumerate((("sec",300,Y,3),("ori",470,Y,3),("orir",500,Y,1),("shade",740,A1,3),("tech",860,A1,2),("omen",980,A1,3),("shadew",1080,A1,2),("ice",1380,A2,4),("techm",1500,A2,2),("knight",1640,A2,3))):
        kw2=dict(no=["ally_gate"]) if i in(1,4,7,8) else {}; s.fight("g%d"%i,(x-80,y,x-40,y+14),F(k,"g%d"%i,[x,y+3],c),*([{"radio":[["enemy","诸位迟到了一万两千年。请回去重新排队。"]]}] if i==0 else []),**kw2)
    s.on("al",{"flags":["ally_gate","c11_land"]},{"delay":2,"radio":[["colonel","第三团到了！左边交给我们，你只管往前走！"]]})
    s.on("bt",{"enter":[560,Y,640,Y+30]},{"shake":[4,1]},{"radio":[["wrench","晨星号中弹。左舷的补丁飞走了。形状确实像一只鸭子。"]]},{"projectile":{"type":"sflshell","at":[700,Y+140],"count":5,"jitter":[80,20],"dir":[-.2,-1]},"delay":1})
    s.boss("c11_boss",["c11_t2"],(1690,A2,1900,A2+50),B("sfltitan_lastknight","boss",[1840,A2+10]),[["none","他从塔顶跳下来，落地的时候没有声音。盔甲里面是空的，只有一团火，烧成人的形状。"],["heng","他叫阿德里安，死于第十一军团。我记得他。请不要让他再死第二次，如果可以的话。"]],[["heng","……第二次。记下了。"]],"击败终律骑士",win=[{"money":2000}])
    s.first=[["none","裁定者的残骸架在星门的门框上。头顶是一万艘船，像一场倒着下的雪。"],["hawk","三座塔，一座一座来。你们头上的事，交给我们。"]]
    s.out(out,dump,world,sky,"/parallax/surface/arcana_empyrean.parallax",160,((30,10,30),(190,80,50)),"/music/stg_bs010.ogg",ambient=.6,lights="cool",step=42,surface=90,gravity=66)
    import battles; from c02 import space,g; Y=208
    c=battles.arena(out,"nighta",111,[(560,-34,"dread",dict(cut=(0,.6),scale=1)),(1300,296,"destroyer",dict(cut=(.2,1),scale=1.7)),(2000,-30,"ark_short",dict(cut=(0,.45),scale=.7,dmg=.3)),(2700,300,"dread",dict(cut=(.3,1),scale=.9))],"c11_n1",P+"sflmorningstar","返回晨星号",[
      {"objective":"跟随联军进入战场","radio":[["hawk","所有船只，这里是晨星号。今天没有稿子。大家随便打。"]],"until":{"type":"reach","at":[340,Y],"within":14},"spawn":[g("morningstar",1,delay=.5,near=[-180,74],nearGoal=[-120,74],friendly=True,params={"invulnerable":True,"facing":1,"cruiseSpeed":20})]},
      {"objective":"钻进巨舰之间","radio":[["siya","四百口锅！开火！"],["guild","企鹅在我左边。他们在编队飞行。他们在……唱歌？"]],"spawn":[g("fighter",10,delay=2),g("gunboat",4,delay=8),g("fighter",10,delay=14,afterKills=6,side=-1)],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"击沉三艘驱逐舰","spawn":[g("destroyer",1,ahead=150,spread=8,delay=2),g("destroyer",1,ahead=150,spread=8,delay=8,side=-1),g("fighter",8,delay=14),g("destroyer",1,ahead=150,spread=14,delay=22)],"radio":[["saimi","它们知道下一秒。你们不知道。所以，你们比较快。"]],"until":{"type":"kill"},"start":[1100,Y]},
      {"objective":"坚持到缺口打开","keep":True,"spawn":[g("fighter",9,delay=2),g("gunboat",4,delay=10,side=-1),g("mine",10,at=[2300,Y],jitter=[90,50]),g("fighter",9,delay=20)],"radio":[["heng","你们的损失已经超过百分之三十。按照记录，你们现在应该撤退了。"],["hawk","记录里有写我们今天早饭吃了什么吗？"]],"until":{"type":"time","time":40},"start":[1900,Y]}],
      [["heng","……没有。"],["hawk","缺口开了！全体跟进！"]])
    space(world,sky,"nighta",c,(230,120,70))
    c=battles.arena(out,"nightb",117,[(700,300,"destroyer",dict(cut=(0,.75),scale=1.6)),(1500,-34,"dread",dict(cut=(0,.5),scale=.9,red=True)),(2500,300,"destroyer",dict(cut=(.2,1),scale=1.6))],"c11_n2",P+"sflmorningstar","返回晨星号",[
      {"objective":"冲向“裁定者”","radio":[["yiluo","裁定者。先驱者语里，这个词和“橡皮”是同一个词。"]],"until":{"type":"reach","at":[340,Y],"within":14}},
      {"objective":"清除护航","spawn":[g("fighter",9,delay=2),g("gunboat",4,delay=6),g("destroyer",1,ahead=150,spread=8,delay=14)],"until":{"type":"kill"},"start":[460,Y]},
      {"objective":"拆掉“裁定者”的四座炮塔","radio":[["heng","它有四千年没有输过。因为它四千年没有打过仗。"],["wrench","船体打不穿。炮塔可以。老规矩。"]],"spawn":[g("dread",1,delay=3.5,at=[2100,Y+4],goal=[1880,Y+4],params={"invulnerable":True,"facing":-1,"cruiseSpeed":26,"skin":"arbiter_","shortdescription":"歼星舰“裁定者”"}),g("fighter",6,delay=14),g("fighter",6,delay=36,side=-1)],"until":{"type":"guns","count":4},"start":[1500,Y]},
      {"objective":"摧毁反应堆：先打掉护盾塔","radio":[["hawk","它张开嘴了！反应堆就在里面！"]],"spawn":[g("platform",1,delay=3,at=[2900,Y],params={"facing":1,"skin":"arbiter_","shortdescription":"裁定者的反应堆"}),g("gunboat",4,delay=16,side=-1),g("fighter",8,delay=34)],"until":{"type":"property","name":"sfl_platform_down"},"start":[2560,Y]}],
      [["none","裁定者慢慢地折成两半。前半截撞在星门的门框上，卡住了。"],["hawk","它给我们搭了一座桥。登陆队，上！"]])
    space(world,sky,"nightb",c,(230,90,60))
