"""晨星号: joins the twelve districts: portals, bulkhead gates, residents, light, air, sound and the station map."""
import json, os, numpy as np
from PIL import Image
import ms, anchors, jobs
from town import dims, full
S7=["human","hylotl","avian","apex","novakid","floran","glitch"]; A="arcana_npc_"
# key, name, line for the station map, haze (top, horizon), light, music, light objects, residents (type, species), merchants, lines, first impression
D=[
("engine","引擎圣堂","十二座反应堆，每十一秒跳一次。",(26,14,10),(120,66,30),150,"/music/cinders.ogg","fire",[(A+"titancorp_friendlyAssembler",["human","apex"]),(A+"steelblades_aegisDefender",["glitch","human"]),(A+"gilten_priest",["gilten"]),("arcana_crewmember_machinist",S7)],[],
 ["听见了吗？停了一拍。没事，它在换气。","十二座堆，三座是原装的。另外九座，别问。","我爷爷在这儿上班，我爸在这儿上班，我也在这儿上班。我们家没见过行星。","反应堆前面不许说“大概”。它们听得懂。","值班表排到了四十年以后。我孙子那天上夜班，他还没出生。","圣堂的规矩：先鞠躬，再看仪表。鞠躬能让人把头低下来，头低下来才看得见漏油。","舰长每年来一次，不说话，就站在第七座堆前面。他太太以前管那座堆。","耳塞免费，听力不免费。"],
 "引擎圣堂。十二座反应堆摞成三层，像轮流跳动的心脏。上夜班的人从它们面前走过时，都会轻轻点一下头。"),
("dock","船坞","护卫舰、改装台，和你的船。",(16,30,54),(70,110,150),175,"/music/space-explorer.ogg","cool",[(A+"orion_shipcrew",S7),(A+"arcanian_astralPilot",["arcanian","human"]),(A+"titancorp_friendlyAssembler",["human","apex"]),(A+"gilten_seekerguard",["gilten"])],[("merchant","human")],
 ["别站在黄线里面。那条线就是给站在里面的人画的。","那艘护卫舰是你开回来的？左舷少了一半，右舷多了一半，奇迹。","船坞有十五个泊位，十四艘船。空着的那个，我们每天还是照样擦。","飞行员分两种：老的，和大胆的。没有又老又大胆的。","昨晚三号吊车自己动了一下。班长说是风。这里没有风。","新来的？头盔往左拧。往右拧的人已经不需要头盔了。","你要是在外面看见一艘涂着鸭子的船，替我打个招呼。那是我哥。","补给单上写着“勇气，一箱”。仓库居然真的发了，是辣酱。"],""),
("forge","铸造坊","船壳上每一块补丁都是这里浇的。",(40,10,4),(196,84,26),150,"/music/pedal-to-the-metal.ogg","fire",[(A+"steelblades_aegisDefender",["glitch","human"]),(A+"steelblades_aegisSharpshooter",["apex","human"]),(A+"titancorp_friendlyElite",["human"]),("arcana_crewmember_roboticist",S7)],[("blacksmith","glitch")],
 ["船壳上每一块补丁我都认识。有几块还有名字。","热？你该夏天来。开玩笑的，这里没有夏天。","这炉铁水昨天还是赤环的驱逐舰。","整间铸造坊就这一口主炉，从来没有停过。停过一次，那天舰长结婚。","我师父说，铁会记仇。所以浇之前要先跟它道个歉。","你那把刀拿来我看看……嗯。它没事，是你握得太紧。","他们要我造一口钟。我造了十一年了，每次敲都像锅。","眉毛？铸造坊的人不需要眉毛。"],
 "铸造坊。废舰从最上层进来，到最下层出去的时候，已经是一张新的船壳。没有人抬头看铁水。"),
("homes","居住区","三十万人睡在这里。你的舱房也在。",(20,18,40),(140,96,86),165,"/music/by-the-fireplace.ogg","warm",[(A+"romantic_villager",["human"]),(A+"arcanian_villager",["arcanian"]),(A+"gelsemis_villager",["gelsemis"]),(A+"romantic_artist",["human"]),("villager",S7),(A+"romantic_butler",["human"])],[("arcana_npc_gilten_clothesMerchant","gilten")],
 ["我家在六层，走到大教堂要一个小时。我奶奶坚持每天走。","隔壁又在练小号。十一公里长的船，偏偏住我隔壁。","孩子问我，天为什么是黑的。我说天就是黑的，画上那个蓝的才是假的。","顶楼的花盆是谁的？再掉一次我就报告舰长。","新船员？房租用故事付也行，房东喜欢听着陆的故事，他没着过陆。","楼下那只猫是军官编制。别笑，它的军衔比我高。","昨晚灯灭了四秒。整条街的人都走出来，谁也没说话，就站着数。","我结婚那天全楼的人都来了，因为我们家的墙塌了。"],
 "居住区。窗户一格一格亮着，每一格里都有人在吵架、做饭、睡觉。有人把被子晒在离真空只有两米的地方。"),
("market","夜市","二十五种语言，同一种砍价的表情。",(30,8,44),(150,36,120),140,"/music/Six-Umbrellas-Metropolis.ogg","cool",[(A+"scorpio_guard",["human"]),(A+"misc_adventurer",S7),(A+"luye_officer",["human"]),("arcana_crewmember_gamer",S7),("villager",S7),(A+"gelsemis_rat",["gelsemis"])],[(A+"arcanian_astralMerchantFabric","arcanian"),(A+"arcanian_astralMerchantPottery","arcanian"),("arcana_runicmerchantpotion","human"),("arcana_spectwingmerchant1","spectwing"),("merchant","floran"),("arcana_runicmerchant","human")],
 ["叶族那个厨子又把试吃的人吓哭了。菜倒是真香。","买两串送一串，买三串送一句实话。","我这儿什么都卖，除了消息。消息要另外算钱。","招牌坏了一个字，生意反而好了。现在没人敢修。","你要找人？先吃面。面吃完了，人就自己来了。","这个绝对是先驱者的古董，上星期刚做的。","夜市没有白天。老板说白天要交税。","别跟穿风衣的那位下棋。他每次都让你赢，然后你就欠他一次。"],
 "夜市。霓虹灯从地面一直亮到龙骨。二十五种语言在讨价还价，用的是同一种表情。"),
("races","七族街","七个种族，七种盖房子的办法。",(18,26,52),(120,110,150),180,"/music/time-will-show.ogg","warm",[("villager",["hylotl"]),("villager",["floran"]),("villager",["glitch"]),("villager",["avian"]),("villager",["apex"]),("villager",["novakid"]),("villager",["human"])],[],
 ["七族街的规矩：吵架可以，隔着桥吵。","那边的翼族老人每天早上张开手站在屋顶边上，从来不跳。他说他在跟天空冷战。","我们这栋楼的电子人把城堡搬上船了，一块砖都没少。运费比城堡贵。","鲛人的茶要泡三遍。第一遍给客人，第二遍给自己，第三遍给不在的人。","星之子的酒馆晚上不开灯。他们自己亮。","猿族那条街的灯永远最整齐，也永远最早熄。他们习惯了宵禁，怎么劝都没用。","叶族说我们的楼是死的。上个月他们在楼里种了一棵树，现在电梯不走了。","在这条街上，别问“你从哪里来”。问“你后来去了哪里”。"],
 "七族街。鲛人的飞檐、叶族的绿穹顶、电子人的石头城堡、翼族的阶梯神庙、猿族的铁楼、星之子的木酒馆，还有人类的白房子，一栋挨着一栋。"),
("garden","穹顶花园","一片森林，坐着船。",(24,60,104),(150,190,200),215,"/music/over-the-spring-horizon.ogg","leaf",[(A+"arcanian_villager",["arcanian"]),("villager",["floran","hylotl"]),(A+"romantic_royalty",["human"]),("arcana_runicvillager",["human"]),(A+"gelsemis_villager",["gelsemis"])],[],
 ["别踩草。这片草坐过三趟方舟。","中间那棵大树是从地球上带来的。它不知道地球没了，我们也没告诉它。","樱花开了十一年了，园丁说它可能是忘了怎么谢。","悬在天上那几块地是切下来的山顶。每一块都来自一颗回不去的星球。","湖里有鱼。鱼不知道自己在飞。","在这里约会要预约。上次排到我的时候，我们已经离婚了。","玻璃外面是真空，玻璃里面在刮风。没有人说得清风是从哪里来的。","你听，鸟叫。其实是通风管，不过它学得很像。"],
 "穹顶花园。玻璃外面是真空，玻璃里面是一片森林，几座切下来的山顶悬在树冠上空。"),
("cathedral","名字大教堂","没有回来的人，名字都在玻璃上。",(22,24,44),(120,110,120),150,"/music/elegy-of-the-star.ogg","warm",[(A+"gilten_priest",["gilten"]),(A+"arcanian_astralVillager",["arcanian"]),("arcana_runicmage",["human"]),("villager",["avian","glitch"]),(A+"gilten_arkGuard",["gilten"])],[],
 ["小声一点。名字也要睡觉。","我每天来擦一块玻璃。擦到我丈夫那块要一百三十年。","雕像没有脸，是因为第一任舰长不肯留照片。她说，记得船就行。","下面的墓穴里没有尸体。尸体都在太空里。下面放的是他们没寄出去的信。","合唱团少一个男低音，少了六年了。我们唱到那一段就停下来等他。","新来的人都问，名字写满了怎么办。写满了，就再造一扇窗。","有的名字旁边留了空。那是还在等的人自己要求的。","我是抄写员。今天没有新名字，所以我抄了一首诗。"],
 "名字大教堂。每死一个人，玻璃上就多一小块颜色。午后的光穿过去的时候，整个地面都是他们。"),
("farm","农业舱","五层田，一湖水，永远是上午。",(60,120,170),(210,226,200),240,"/music/Ever_So_Friendly.ogg","day",[("villager",["floran","human","hylotl"]),(A+"luye_officer",["human"]),(A+"gelsemis_villager",["gelsemis"]),("farm" and "villager",["apex","novakid"])],[("arcana_npc_misc_winterFroggMerchant","human")],
 ["这层是麦子，那层是药。中间那层，我们也不确定是什么，但它长得很高兴。","在这里永远是上午十点。种地的人都忘了下午是什么样子。","水是循环的。别去想它循环过多少次。","稻草人昨天换了地方。没有人承认。","三十万张嘴，一天三顿。你说谁才是舰长？","鱼塘底下就是装甲板。鱼要是知道，会很有安全感。","土是我太爷爷从老家背上来的，一袋一袋背。现在它比我们家的人都多。","下雨？每周二下午三点，十五分钟，自己带伞。"],
 "农业舱。空气是甜的。这艘船有一半的力气，花在让这里保持上午。"),
("academy","学院与医疗舱","左边治无知，右边治别的。",(24,60,84),(130,190,200),205,"/music/bright-blue-fog.ogg","cool",[(A+"orion_sensor",["human","hylotl"]),(A+"orion_shipcrew",S7),("arcana_crewmember_fieldmedic",S7),("arcana_crewmember_hazmat",["human"]),("villager",S7)],[],
 ["期末考试：请写出从船尾到船头一共有多少盏灯。标准答案每天都在变。","医生说我得多走路。我住船头，在船尾上班，我还要走多少？","学生问我战争什么时候结束。我说，下课以后。","天文台的望远镜一直对着同一个方向。那边什么都没有，所以才要看着。","今天送来十一个伤员，走出去十二个。多出来那个，我们正在查。","图书馆第九层在闹鬼。鬼把书都按作者名排好了，我们决定不赶它走。","我的论文题目是《先驱者为什么不洗杯子》。别笑，导师批了。","打针不疼。我说的是我。"],
 "学院与医疗舱。走廊尽头有个孩子在背星座的名字，背错了一个。那颗星已经不在了，所以没有人纠正。"),
("archive","档案馆","星图厅。伊洛和赛弥在这里。",(16,10,34),(80,44,120),175,"/music/arcana-sealed.ogg","cool",[("arcana_runicvillager",["human"]),("arcana_runicmage",["human"]),(A+"arcanian_astralCrew",["arcanian"]),("arcana_runicprotector",["glitch","human"]),("arcana_tenant_arcanianMage",["arcanian"])],[],
 ["别碰墙。墙会记住你的手。","伊洛小姐三天没睡了。她说那些字在她睡着的时候会换位置。","那扇门从来没开过。有时候里面有人敲。","这里的书分三类：看得懂的、看不懂的，和看着你的。","那圈星光是十二口钟的位置。每次亮一颗，管理员就把那个书架锁上。","借书要签名。用你自己的名字，别用将来的。","我在这儿干了二十年，昨天才发现这层楼有窗户。今天去找，又没了。","嘘。它们在翻页。"],
 "档案馆。墙壁不是人类造的，灯也不是。它们只是同意留在船上。"),
("bridge","舰桥","霍克舰长在最前面的窗边。",(10,16,40),(60,80,130),165,"/music/voyager.ogg","warm",[(A+"gilten_seeker",["gilten"]),(A+"gilten_seekerguard",["gilten"]),(A+"misc_koelOfficer",["human"]),(A+"arcanian_astralCrew",["arcanian"]),(A+"arcanian_astralGuard",["arcanian"])],[],
 ["前面那扇窗擦一遍要九个人、两天。","舰长站在那儿的时候，我们都假装很忙。","航向稳定。目的地未定。跟过去十一年一样。","旗帜厅里一共有六十一面旗，四十面属于已经不存在的星球。每天早上我们照样升一遍。","军官食堂的汤比较好。因为厨师以前是炮兵，他对时间很准。","舰长的椅子坐垫是歪的。没有人敢告诉他。","左边第三块屏幕永远是黑的。它在等一艘船报到，等了二十年。","你问赤环的元帅？她以前就坐你现在站的地方。"],
 "舰桥。窗户比你见过的大多数教堂都高，窗外什么都没有，一直没有到很远的地方。"),
]
KEYS=[d[0] for d in D]; WORLD={k:"sflmorningstar" if k=="dock" else "sflms"+k for k in KEYS}; NPC=60
def spot(s,w=36,want=None,y=None):
    """a stretch of the main street without houses, shafts or story things"""
    y=y or s.levels[0]; want=want or s.W//2; H=[(a-2,a+c+2) for a,b,c,_ in s.houses if b==y]+[(l[0]-10,l[0]+18) for l in s.lifts if l[2]<=y+4]+[(p[0]-9,p[0]+9) for p in s.m.places.values() if p[1]<y+12]+[(q[0]-2,q[2]+2) for q in getattr(s.m,"keepout",()) if q[1]<y+31 and q[3]>y]      # 大机器前面不开门
    m=s.m; best=None
    for x in range(24,s.W-24-w):
        if any(x<b and x+w>a for a,b in H) or not (m.fg[y-1,x:x+w]>0).all() or m.fg[y:y+22,x:x+w].any(): continue
        d=abs(x+w/2-want)
        if best is None or d<best[0]: best=(d,x)
    return best and best[1]
# 每个区两扇相邻舱门的位置（大致的中心，gateway 找最近的空处）。两门之间是主路，一定经过这个区的主地标和传送门；门外的街面是支路
GATES=dict(engine=(None,1020),dock=(630,1262),forge=(545,1240),homes=(530,970),market=(610,985),races=(470,1350),garden=(430,1160),cathedral=(540,960),farm=(400,1085),academy=(490,1110),archive=(520,1070),bridge=(480,None))
def things(m): return {(q,e[1]) for q,l in m.ents.items() for e in l if e[0]=="object" and not e[1].startswith("sfllight")}
def gateway(s,want,taken,name):
    """街边一座舱门间：画在后墙上，不挡路。返回舱门的左边缘"""
    m=s.m; Y=s.levels[0]; S=s.s; w=18; best=None
    H=[(a-1,a+c+1) for a,b,c,_ in s.houses if b==Y]+[(l[0]-4,l[0]+l[1]+4) for l in s.lifts if l[2]<=Y+4<=l[3]]+[(p[0]-7,p[0]+9) for p in m.places.values() if abs(p[1]-Y)<10]+[(q[0],q[2]) for q in getattr(m,"keepout",()) if q[1]<Y+15 and q[3]>Y]+taken
    for x in range(20,s.W-20-w):
        if any(x<b and x+w>a for a,b in H) or not (m.fg[Y-1,x:x+w]>0).all() or m.fg[Y:Y+15,x:x+w].any(): continue
        d=abs(x+w/2-want)
        if best is None or d<best[0]: best=(d,x)
    assert best and best[0]<70,(s.name,"no room for the gate",want,best); x=best[1]
    had=things(m); s.clear(x,Y,w,15); [print("  gate took",s.name,q) for q in sorted(had-things(m))]
    m.rect(x,Y,w,15,S["mass"],"bg"); m.rect(x+1,Y,1,14,S["line"],"bg"); m.rect(x+w-2,Y,1,14,S["line"],"bg"); m.rect(x-1,Y+14,w+2,2,S["rib"],"bg"); m.rect(x-1,Y+15,w+2,1,S["trim2"],"bg"); m.rect(x+4,Y,10,12,S["dark"],"bg")
    s.block(x-1,Y,w+2,16); m.__dict__.setdefault("keepout",[]).append((x-2,Y,x+w+2,Y+15)); print("  gate",s.name,name,"at",x+9,"wanted",want); return x+4
def hop(s,a,b):
    """主路上的楼梯从街面第一级就接上，按住方向键的人会被带上楼。拿掉最低一级：上楼跳一下，走路从下面过"""
    m=s.m; Y=s.levels[0]; pl=np.array([bool(q) and "latform" in q[0] for q in m.mats])[m.fg]; out=[]
    for x in range(a,b):
        for d in(-1,1):
            if pl[Y,x] and not pl[Y,x-d] and all(pl[Y+n,x+d*n] for n in range(4)): out.append(x)
    for x in out: m.fg[Y,x]=0
    return out
def build(out,dump,world,sky):
    import chap, kit, interiors
    P=out+"/parallax/images/"; inner(out,dump); st=[]; import maplib
    for i,(key,name,text,top,hor,light,music,glow,folk,shops,lines,first) in enumerate(D):
        s=ms.D[key](); w=WORLD[key]; Y=s.levels[0]; m=s.m; ms.below(s); s.link(); [print("  no room for",n) for n in interiors.feature(s)]
        # portal
        x=spot(s,want={"dock":1050,"bridge":540,"forge":585,"engine":632}.get(key)); assert x,key+": no room for the portal"
        big=things(m); s.clear(x+2,Y,32,31); [print("  portal took",key,q) for q in sorted(big-things(m))]; s.mid("sflportal",x+18,Y,uid="ark_portal",force=True,reuse=True,portal=i); s.block(x+2,Y,32,31); st.append({"name":name,"text":text,"world":w,"at":[x+20,Y+3]})
        # 舱门在主街上，不在街的尽头：从船尾走到船头只走每个区中间的一段，外翼从同一条街接着走就能到
        gl=[None,None]
        for side,j in((0,i-1),(1,i+1)):
            nb=D[j] if 0<=j<len(D) else None; edge=4 if not side else s.W-14
            if not nb: s.put("sflhatch",edge,Y,force=True,uid="ark_gate_%s"%("lr"[side]),reuse=True,radio=[["none","再往外就是真空了。门上有人写：“到头了，回去吃饭。”"]]); continue
            gx=gateway(s,GATES[key][side],[(x-2,x+38)],nb[1]); gl[side]=gx
            s.put("sflhatch",gx,Y,force=True,uid="ark_gate_%s"%("lr"[side]),reuse=True,warp=("L" if side else "R",WORLD[nb[0]]),label=("往船头：%s" if side else "往船尾：%s")%nb[1])
            m.rect(edge,Y,10,12,s.s["mass"])           # 街尽头原来的门洞封死
        import street; print("  street",key,*street.run(s,key,gl,x),sep=" | ")       # 大件、铺面、半层廊
        print("  first steps taken off",key,hop(s,gl[0] or 14,gl[1] or s.W-14))
        import own; got=own.signatures(s,key,once=key in own.ONCE); print("  set",key,got)
        # residents
        T=jobs.types(key); jobs.run(out,dump,key,lines); G=[]
        for t,sp in folk:
            if t=="villager" or t in USED: continue
            USED.add(t); n="sflg%s%d"%(key,len(G)); G.append((n,sp)); resident(out,dump,n,t,lines)
            if len(G)==2: break
        pairs(s,key); crowd(s,(T+G[:1])*2+G[1:] if G else T,NPC-sum(q[6] for q in getattr(s,'shopsites',()))); lights(s,glow,26 if key in("cathedral","archive") else 34)
        q=[h for h in places(s) if h[1]==Y]; q=sorted(q,key=lambda h:abs(h[0]-x))
        for (t,sp),h in zip(shops,q[1:]): s.folk(h[0]+h[2]//2,Y,t,sp)
        bad=anchors.check(m,name,prune=True,quiet=True)
        if key in("dock","market"): kit.place(s,w); bad+=anchors.check(m,name,prune=True,quiet=True)
        if key in("dock","homes"): import setmix; print("  set",key,setmix.mix(s,key)); key=="homes" and print("  set",key,setmix.tidy(s,key))
        if key=="dock": import roofs; print("  roofs",*roofs.finish(s)); bad+=anchors.check(m,name,prune=True,quiet=True)
        if key in("dock","market","homes"): import lampmix; print("  mix",key,lampmix.mix(s,key)); bad+=anchors.check(m,name,prune=True,quiet=True)
        for b in bad: print("  ark",name,*b)
        if key!="dock": m.start(s.W//2 if m.fg[Y-1,s.W//2] and not m.fg[Y:Y+5,s.W//2].any() else x+20,Y+1); 
        S0=[k for k,v in m.ents.items() if ["playerstart"] in v][0]; cell=[S0[0],S0[1]+6]; m.stage(*cell,"sflscene","director",scene="/scripts/sfl/scene_%s.config"%w,cell=cell)
        import vignette; [print("  ark",name,*b) for b in vignette.run(m,w,key,s) or []]       # 最后一遍：空段和空墙
        for f,*q in m.__dict__.get("after",()): f(m,*q)
        import access; print("  access",*access.run(s,key,name,glow,st[-1],gl),sep=" | ")       # 坡道、驱逐舰、传送门地基、首尾环廊、值班房、堆场
        bad=[b for b in anchors.check(m,name,prune=False,quiet=True)]; [print("  ark",name,"access",*b) for b in bad]
        import shops; [print("  shop",name,*b) for b in shops.run(s,key,out,dump)]       # 柜台和店员，放在所有换款之后
        s.info=dict(w=w,Y=Y,W=s.W,gates=gl,start=S0,first=first,key=key,sky=(top,hor,light),music=music); st[-1]["s"]=s
    # gates know their targets only after all districts have a size
    for a in st:
        for (x,y),l in a["s"].m.ents.items():
            for e in l:
                p=e[0]=="object" and e[2].get("parameters",{}).get("sfl",{}); 
                if p and isinstance(p.get("warp"),tuple):
                    side,wd=p["warp"]; b=[q["s"] for q in st if q["world"]==wd][0].info; p["warp"]="InstanceWorld:%s=%d.%d"%(wd,b["gates"][side=="R"]+5,b["Y"]+3)      # 落在对面那扇门前
    import extra
    for a in st:
        s=a.pop("s"); q=s.info; c=s.m.save(out,"/dungeons/sfl/"+q["w"],q["w"],protected=True); ev=[{"id":"cp","act":[{"checkpoint":list(q["start"])}]}]
        if q["key"]=="dock":
            ev+=[{"id":"first","when":{"flags":["p_belt"],"no":["p_dock"]},"act":[{"flag":"p_dock"},{"delay":1.5,"radio":[["none","晨星号。从船尾到船头，十一公里，十二个城区。你的船滑进船坞的时候，三层泊位上的人都停下手里的活，看着它。"],["hawk","欢迎登船。舰桥在最前面，离你九公里。走进蓝色的传送门，选“舰桥”。"],["wrench","也可以走过去，每个城区两头都有闸门。上一个这么干的人，路上结了婚。"]]}]},
                 {"id":"back","when":{"flags":["c1_vision"],"no":["c1_done"]},"act":[{"delay":1.5,"radio":[["hawk","到舰桥来。把你看见的，一样一样告诉我。"]]}]}]
        if q["key"]=="market":
            shake=lambda u,**a:{"send":[u,"sfl_nudge",a]}
            ev+=[{"id":"mk_pull","when":{"flags":["mk_never"]},"act":[shake("mk_basket",shift=[0,3],time=2.4),shake("mk_pot",angle=38,time=2.4),{"delay":2.6,"rearm":["mk_pull"]}]},{"id":"mk_swap","when":{"flags":["mk_never"]},"act":[shake("mk_pot",shift=[0,.6],time=.8)]},
                 {"id":"mk_up","when":{"flags":["mk_never"]},"act":[{"delay":3.5,"radio":[["none","（焊工摘下手套，用两只手端起碗。）"]]}]}]
        if q["key"]!="dock" and q["first"]: ev.append({"id":"see","when":{"no":["see_"+q["key"]]},"act":[{"flag":"see_"+q["key"]},{"delay":1.2,"radio":[["none",q["first"]]]}]})
        dump({"events":ev},out,"/scripts/sfl/scene_%s.config"%q["w"])
        n=q["w"][3:]; top,hor,lt=q["sky"]; dump({"name":"sflin"+q["key"],"friendlyName":"晨星号","airless":False,"mainBlock":"exousia_tile21","subBlocks":[],"parallax":"/parallax/sfl/in%s.parallax"%q["key"],"spawnProfile":{"groups":[],"monsterParameters":{}},"statusEffects":[],"hueShiftOptions":[0]},out,"/biomes/surface/sflin%s.biome"%q["key"])
        tint="%02x%02x%02x"%tuple(min(255,int(60+v*1.0)) for v in hor); space=q["key"] in("dock","garden","bridge"); L=lambda k,p,**e:{"kind":k,"nohueshift":True,"repeatY":True,"parallax":p,**e}
        sp=json.load(open("/home/user/osb/run/assets/packed/parallax/space/space.parallax"))["layers"]
        dump({"layers":[kit.backdrop("dock",850)] if q["key"]=="dock" else [kit.backdrop("market",800)] if q["key"]=="market" else sp if space else [L("sflinner1",3.2,directives="?multiply=%sff"%tint),L("sflinner2",5.5,directives="?multiply=%sff"%tint)]},out,"/parallax/sfl/in%s.parallax"%q["key"])
        z=sky(hor,light=lt,**({"planet":{"pos":[.7,.62],"layers":[{"scale":.16,"image":"/celestial/system/gas_giant/gas_giant_base.png?hueshift=190"},{"scale":.16,"image":"/celestial/system/gas_giant/gas_giant_clouds_0.png?hueshift=200?addmask=/celestial/system/gas_giant/gas_giant_dynamics/3.png+/celestial/system/gas_giant/gas_giant_dynamics/29.png"},{"scale":.16,"image":"/celestial/system/gas_giant/shadows/3.png"}]}} if space else {}))
        if not space: z["skyType"]="atmospheric"; z["surfaceLevel"]=60; z["spaceLevel"]=4000; z["skyColoring"].update({t+"Colors":[list(top),list(hor)] for t in("morning","day","evening","night")})
        world(q["w"],[s.W,s.H],s.H,z,q["music"],c,80,threat=1,biome="sflin"+q["key"],light=[int(lt*.62)]*3,inst={"beamUpRule":"Anywhere","worldProperties":{"nonCombat":True}})
        LIFTS.update((d,b-a) for _,_,a,b,d in s.lifts)
    dump(shops.LIST,out,"/objects/sfl/shops/list.config"); chap.maps(out,dump,world,sky); import landmarks; landmarks.run(out,dump,LIFTS)
    dump(links(),out,"/scripts/sfl/links.config")
    dump({"stations":st},out,"/interface/sfl/stations.config")
LIFTS=set(); USED=set()   # USED: Arcana townsfolk already living in another district
def places(s): return list(s.houses)+list(getattr(s,"bays",()))      # 房子，加上各区敞开的工位
def pairs(s,key):
    """neighbours who have something to say to each other stand side by side: every talk twice, on streets and decks"""
    m=s.m; H=places(s); N={k[0]:("sflr%s%d"%(key,i),k[2]) for i,k in enumerate(jobs.J[key])}; n=0
    for (a,b),_ in jobs.T[key]*2:
        for _ in range(60):
            h=H[int(s.rng.integers(len(H)))]; x=h[0]+h[2]+3+int(s.rng.integers(0,14)); y=h[1]
            if x+10<s.W-16 and not m.fg[y:y+4,x:x+9].any() and (m.fg[y-1,x:x+9]>0).all() and not any(abs(x-u)<14 and y==v for u,v in s.__dict__.setdefault("talkers",[])):
                s.talkers.append((x,y)); s.folk(x+1,y,N[a][0],s.pick(N[a][1])); s.folk(x+7,y,N[b][0],s.pick(N[b][1])); n+=1; break
    print("  talks",key,n,s.talkers)
def lights(s,kind,step):
    """soft light for the open air between the houses"""
    m=s.m; H=[(x-1,y-1,x+w+1,y+h+1) for x,y,w,h in s.houses]
    for j,y in enumerate(range(s.levels[0]+9,m.h-30,step)):
        for x in range(20+(step//2 if j%2 else 0),s.W-20,step):
            if m.bg[y,x] and not m.fg[y-1:y+2,x-1:x+2].any() and (x,y) not in m.ents and not any(a<=x<c and b<=y<d for a,b,c,d in H): m.obj(x,y,"sfllight_"+(kind if (x//step+j)%4 else "warm"))
def resident(out,dump,n,t,lines):
    """an Arcana or vanilla townsperson with lines of this story"""
    crew=t.startswith("arcana_crewmember"); dump({"type":n,"baseType":"villager" if crew else t,**(outfit(t) if crew else {}),"persistent":True,"levelVariance":[0,0],"scriptConfig":{"questGenerator":{"pools":[],"enableParticipation":False},"dialog":{k:{q:{"default":lines} for q in ["default"]+S7+["arcanian","gilten","gelsemis","spectwing"]} for k in("converse","greeting")}}},out,"/npcs/sfl/ark/%s.npctype"%n)
def outfit(t):
    import tiles; r=tiles.J("/home/user/arc/npcs/crew/%s.npctype"%t); q=r.get("items"); u=r["scriptConfig"]["crew"]["defaultUniform"]
    return {"items":{"override":[[0,[{k:[{"name":v}] for k,v in u.items()}]]]}}
def links():
    """ways between the worlds: world -> [[world, unique id of the way out], ...]"""
    w=list(WORLD.values()); L={a:[[b,"ark_portal"] for b in w if b!=a] for a in w}
    import chap
    L["sflmorningstar"]+=[["sflorbit","ms_launch"],["sflhuie","ms_launch"],["sflfront","ms_launch"],["sflbelt","ms_launch"]]
    L["sflhuie"]=[["sfldig","huie_dig"],["sflmorningstar","huie_beacon"]]; L["sfldig"]=[["sflfront","dig_exit"],["sflhuie","dig_exit"]]; L["sflfront"]=[["sflmorningstar","sfl_colonel"]]; L["sflk17"]=[["sflmorningstar","k17_launch"]]
    for q in chap.R.dests:
        if not q["world"].startswith(">"): L["sflmorningstar"].append([q["world"],"ms_launch"])
    for a,l in chap.R.links.items(): L.setdefault(a,[]).extend(l)
    return L
def crowd(s,types,n):
    """residents: two thirds in the houses and on the decks near them, the rest on the streets"""
    m=s.m; k=0; t=0; H=places(s); r=s.rng
    while k<n and t<n*30:
        t+=1; h=H[int(r.integers(len(H)))]; ty,sp=types[k%len(types)]
        if k%2: h=min((H[int(r.integers(len(H)))] for _ in range(5)),key=lambda q:q[1])
        if k%3==0: x,y=h[0]+h[2]//2+int(r.integers(-5,6)),h[1]
        else: x,y=h[0]-4 if r.random()<.5 else h[0]+h[2]+3,h[1]
        if k%3==2: x=int(np.clip(x+r.integers(-20,20),20,s.W-20))
        if not (m.fg[y:y+4,x:x+2]).any() and m.fg[y-1,x] and m.fg[y-1,x+1]: s.folk(x,y,ty,s.pick(sp)); k+=1
def inner(out,dump):
    """the far side of the hull, seen through haze: decks, towers and thousands of windows"""
    for n,seed,h0,h1,den,dk in(("sflinner1",3,260,560,.5,(62,64,72)),("sflinner2",8,300,600,.42,(100,102,112))):
        r=np.random.default_rng(seed); W,H=1024,640; a=np.zeros((H,W,4),np.uint8); x=0
        while x<W:
            w=int(r.integers(26,80)); h=int(r.integers(h0,h1)); w=min(w,W-x); v=np.array(dk)*r.uniform(.8,1.15); a[H-h:,x:x+w,:3]=v; a[H-h:,x:x+w,3]=255; a[H-h:H-h+2,x:x+w,:3]=np.minimum(255,v*1.5); a[H-h:,x:x+1,:3]=v*.7
            for yy in range(H-h+8,H-4,8):
                for xx in range(x+4,x+w-5,7):
                    if r.random()<den: a[yy:yy+3,xx:xx+3,:3]=(255,236,190) if r.random()<.75 else (190,236,255)
            x+=w+int(r.integers(0,16))
        for yy in range(90,H,128): a[yy:yy+5,:,:3]=np.array(dk)*1.35; a[yy+5:yy+7,:,:3]=np.array(dk)*.5; a[yy:yy+7,:,3]=255
        p=out+"/parallax/images/%s/base/1.png"%n; os.makedirs(os.path.dirname(p),exist_ok=True); Image.fromarray(a).save(p)
