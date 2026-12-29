"""Framework of the later chapters: one Level per place, one registry for quests, dialogue, destinations and foes."""
import json, os, functools, numpy as np
from town import Town, dims, full
from maplib import PLACES
from dialogs import o, n, d, one
import anchors, story
NE_="arcana_steelblades_tile" if 0 else "steelblades_tile"; WO_="workshop_tile"; A="arcana_npc_"; S7=["human","hylotl","avian","apex","novakid","floran","glitch"]
class Reg:
    dialogs={}; quests=[]; dests=[]; table=[]; hawk=[]; links={}; built=[]; battles=[]
R=Reg
def talk(id,*a,**k): R.dialogs[id]=d(*a,**k)
def note(id,*pages,who="none"): R.dialogs[id]=one(who,list(pages))
def quest(id,title,text,done,who,stages,money,rewards=(),**k): R.quests.append((id,title,text,done,who,stages,money,rewards,k))
st=story.st
def dest(text,world,need,no=None,at=None): R.dests.append(dict(text=text,world=world,need=need,no=no,at=at))
def link(a,b,uid): R.links.setdefault(a,[]).append([b,uid])
# ---- foes: Arcana's soldiers by name, with this story's names and strength
FOES={
 "rot":("graverotten","迷失的船员",95,.5,["human","apex"]),"spurn":("cryptspurn","低语者",70,.5,["human","hylotl"]),"scrap":("arcana_scavenger_normal","拾荒掠夺者",75,.5,["human","apex","glitch"]),"scrapx":("arcana_scavenger_elite","掠夺者头目",130,.55,["human","apex"]),"scrapd":("arcana_scavenger_demolisher","掠夺者爆破手",80,.5,["human","glitch"]),
 "omen":("horizon_omenkyrie","静默教团女武神",130,.45,["human","avian"]),"cryo":("horizon_cryoHoplite","静默教团寒甲兵",140,.4,["human","hylotl"]),"cryom":("horizon_cryomancer","静默教团凝霜师",85,.35,["human","hylotl"]),"disc":("horizon_horizonDisciple","静默教团信徒",70,.5,S7),"discl":("horizon_horizonDiscipleLeader","静默教团司祭",150,.5,["human","avian"]),"abyss":("horizon_abyssEnforcer","静默教团深渊卫士",130,.5,["human","apex"]),"volt":("horizon_voltabolt","静默教团雷击兵",100,.5,["human"]),"pyro":("horizon_pyroHoplite","静默教团炎甲兵",140,.4,["human"]),"fence":("horizon_erexenoFencer","终律剑卫",120,.4,["human"]),"hunt":("horizon_erexenoHunter","终律猎兵",110,.4,["human"]),"free":("horizon_horizonLiberator","终律督军",190,.5,["human"]),
 "goon":("anarkyons_goon","偷猎者",70,.45,["human","apex","glitch"]),"goonx":("anarkyons_elite","偷猎者头领",140,.45,["human","apex"]),"carn":("carnival_bloodAssassin","宴席侍者",85,.45,["human"]),"butch":("carnival_butcher","宴席屠夫",140,.45,["human"]),
 "knight":("glitchChampion","无名王的骑士",130,.5,["glitch"]),"gral":("gilten_gralsenKnight","无名王的近卫",190,.35,["gilten"]),"ice":("ice_iceKnight","旧王朝骑士",80,.55,["glitch"]),"icem":("ice_iceMage","旧王朝术士",65,.5,["glitch"]),
 "sunw":("solar_solarWarrior","圣山日卫",130,.5,["avian"]),"suns":("solar_solarShadow","圣山影卫",85,.5,["avian"]),"shg":("shrineGuardianGun","守殿者",85,.45,["avian"]),"shs":("shrineGuardianSword","守殿剑士",95,.5,["avian"]),"shm":("shrineGuardianSpell","守殿祭司",80,.45,["avian"]),
 "mini":("miniknogElite","大猿亲卫",150,.5,["apex"]),"minis":("miniknogScout","监视员",80,.5,["apex"]),
 "sec":("workshop_section8Elite","铸炉武装",140,.5,["human","glitch"]),"seco":("workshop_section8Officer","铸炉监工",120,.5,["human","apex"]),"seca":("workshop_section8Assembler","铸炉装配工",80,.5,["human","glitch"]),"tech":("arcana_technomancers_magic","铸星者残影",75,.5,["human"]),"techm":("arcana_technomancers_melee","铸星者执刃",85,.5,["human"]),
 "shade":("shadowGuardian","环墓影卫",130,.45,["human"]),"shadew":("shadowWarrior","环墓影将",230,.45,["human"]),"ori":("orion_neutralizer_hostile","叛变的护卫",120,.5,["human","hylotl"]),"orir":("orion_roboticist_hostile","叛变的技师",100,.5,["human"])}
SAY={"rot":["钟……还没响……","回去睡觉。所有人都回去睡觉。","引擎在说话，你听不见吗？"],"spurn":["它叫过你的名字。","嘘，它在听。"],"scrap":["这层甲板现在归我们！","把船拆了，连你一起卖！"],"disc":["神谕里没有你。","安静！它在说话！"],"goon":["剥了皮能卖双倍！","林子里又多了一头！"],"carn":["宴席还缺一道菜。","请您坐到盘子里去。"],"knight":["以没有名字的王之名！","第三夜还没过完！"],"ice":["城墙是空的。"],"sun":["塔顶在等你跳。","不飞的人不许上山！"],"sh":["神殿正在合眼。"],"mini":["公民，出示你的编号。","大猿看着你！"],"sec":["产量！产量！","生产线上不许有活人。"],"tech":["图纸已经画到了你。"],"shad":["你昨天已经死在这里了。","往回走，时间是往回走的。"],"omen":["长夜是恩典。"],"ori":["对不起，它答应让我女儿回来。"],"fence":["执行军令。","终律号不接受访客。"]}
def lines(k):
    for q in sorted(SAY,key=len,reverse=True):
        if k.startswith(q): return SAY[q]
    return SAY["fence"] if k in("hunt","free") else SAY["omen"]
def kit(b):
    """借用的兵种里有人会放捕捉舱，凭空多出几只宠物。返回去掉捕捉舱的装备表，没有就返回空。"""
    import glob, chars
    for f in glob.glob("/home/user/arc/npcs/**/%s.npctype"%b,recursive=True):
        t=chars.rj(f).get("items")
        if t and "npcpetcapturepod" in json.dumps(t):
            for l in t.get("override",[]):
                for w in l[1]: w["primary"]=[q for q in w.get("primary",[]) if q!="npcpetcapturepod"] or w.get("sheathedprimary",[])
            return {"items":t}
    return {}
def foes(out,dump):
    for k,(b,name,hp,pw,sp) in FOES.items():
        L=lines(k); b=b if b.startswith("arcana") else A+b; dump({"type":"sflf"+k,"baseType":b,**kit(b),"scripts":["/npcs/bmain.lua","/scripts/sfl/scale.lua"],"persistent":False,"npcname":name,"nametagColor":[255,120,100],"levelVariance":[0,0],"dropPools":["sflsoldier"],"damageTeamType":"enemy","damageTeam":2,
          "scriptConfig":{"questGenerator":{"pools":[],"enableParticipation":False},"dialog":{x:{q:{"default":L} for q in ["default"]+S7+["gilten"]} for x in("attack","reattack","converse","greeting")}},
          "statusControllerSettings":{"stats":{"maxHealth":{"baseValue":hp},"powerMultiplier":{"baseValue":pw},"breathProtection":{"baseValue":1.0}}}},out,"/npcs/sfl/foes/%s.npctype"%k)
def F(k,g,at,count=1,**e):
    """a group of soldiers"""
    if k.startswith("sfl"): return {"spawn":"npc","type":k,"group":g,"at":at,"count":count,"step":[6,0],"species":["human","human","apex"],**e}
    return {"spawn":"npc","type":"sflf"+k,"group":g,"at":at,"count":count,"step":[6,0],"species":FOES[k][4],**e}
def B(t,g,at,name=None,hp=60,pw=.5,count=1,**e):
    """a borrowed monster or boss"""
    q={"dropPools":[]}; q.update({"shortdescription":name} if name else {}); return {"spawn":"monster","type":t if t.startswith(("sfl","arcana")) else "arcana_monster_"+t,"group":g,"at":at,"count":count,"step":[7,0],"foe":[hp,pw],"params":q,**e} if not t.startswith("sfl") else {"spawn":"monster","type":t,"group":g,"at":at,"count":count,"step":[7,0],**e}
SK=dict()
LAND={"sfldeck":"c2_land","sflsea":"c3_land","sfljungle":"c4_land","sflking":"c5_land","sflmount":"c6_land","sflape":"c7_land","sflbalance":"c8_land","sflfoundry":"c9_land","sfltomb":"c10_land","sflanchor":"c11_land","sflcity":"c12_land"}
PLACE=dict(sfldeck="c2",sflmemone="homes",sfltrial="cathedral",sflsea="c3",sfllib="c3",sflmemtwo="c3",sfljungle="c4",sflmemthree="c4",sflking="c5",sflsiege="c5",sflmemfour="c5",sflmount="c6",sflmemfive="c6",sflape="c7",sflapelab="c7",sflrevolt="c7",sflbalance="c8",sflscales="c8",sflsupper="market",sflfoundry="c9",sflmemsix="c9",sfllastlib="archive",sfltomb="c10",sflmemseven="c10",sflgens="homes",sflanchor="c11",sflcity="c12",sflcore="c12")   # whose furniture a world uses
class Level(Town):
    def __init__(s,world,name,W,H,style,seed):
        super().__init__(name,W,H,style,seed); s.world=world; s.place=PLACE.get(world); s.ev=[]; s.targets=[]; s.spawners=[]; s.stage_at=None; s.checks={}; s.mobs=[]; s.first=None; s.hx=np.zeros(W,int)
    # ---- ground
    def land(s,pts,top,deep,amp=3,cell=30,depth=8,bg=True):
        from chapter1 import curve; from wreck import noise
        m=s.m; r=np.random.default_rng(int(s.rng.integers(1e6))); b=curve(s.W,pts); k=(noise(1,s.W,cell,r)[0]-.5)*2*amp+(noise(1,s.W,9,r)[0]-.5)*1.5; s.hx=np.round(b+k).astype(int); q=noise(s.H,s.W,8,r); t,u=m.mid(top),m.mid(deep)
        for x in range(s.W):
            h=int(s.hx[x]); e=int(depth+q[h%s.H,x]*6); m.fg[0:h,x]=u; m.fg[max(0,h-e):h,x]=t
            if bg: m.bg[0:max(0,h-2),x]=u
        s.top,s.deep=top,deep
    def pad(s,x0,x1,y=None,mat=None,clear=70,th=10):
        """level ground for a building"""
        y=y or int(np.median(s.hx[x0:x1])); m=s.m; m.fg[y:y+clear,x0:x1]=0; m.rect(x0,y-th,x1-x0,th,mat or s.top); s.hx[x0:x1]=y
        for e,dr in((x0-1,-1),(x1,1)):          # steps of one cell up to the untouched ground
            q=e; h=y
            while 2<q<s.W-2 and abs(int(s.hx[q])-h)>1:
                h+=1 if s.hx[q]>h else -1; m.fg[h:h+30,q]=0; m.rect(q,h-6,1,6,s.top); s.hx[q]=h; q+=dr
        return y
    def g(s,x): return int(s.hx[int(x)])
    # ---- people and things
    def free(s,x,y,w,h):
        """nearest place on the floor y where w x h cells are empty and stand on something"""
        m=s.m; x=int(x)
        for k in range(0,60):
            for q in(x+k,x-k):
                if 2<q<s.W-w-2 and not m.fg[y:y+h,q:q+w].any() and (m.fg[y-1,q:q+w]>0).all(): return q
        print("  !",s.name,"no room at",x,y); return x
    def who(s,char,x,y,uid=None,dlg=None,**k): x=s.free(x-1,y,3,5)+1; s.person(x,y,char,uid=uid,**({"dialogId":dlg} if dlg else {}),**k); s.block(x-2,y,5,6)
    def thing(s,name,x,y,uid,**p):
        a,b,c,e=dims(name); x=s.free(x+a,y,c-a,min(e,12))-a if "gate" not in name else x
        s.clear(int(x),y,dims(name)[2],dims(name)[3]); s.put(name,x,y,force=True,uid=uid,**p); s.block(x,y,dims(name)[2],dims(name)[3])
    def log(s,x,y,uid,dlg,obj="sflterminal",**k): s.thing(obj,x,y,uid,reuse=True,dialog=dlg,**k)
    # ---- events
    def on(s,id,when,*act): s.ev.append({"id":id,"when":when,"act":list(act)}); return id
    def enter(s,id,rect,*act,**w): return s.on(id,{"enter":list(rect),**w},*act)
    def fight(s,id,rect,*act,**w):
        """enemies that appear when somebody walks in; they stay dead for this visit"""
        return s.on(id,{"enter":list(rect),**w},*act)
    def floors(s,h,fh,n):
        x,y,w,_=h; return [(x+3,y+i*fh,x+w-3,y+i*fh+fh-2) for i in range(n)]
    def boss(s,flag,need,rect,spawn,intro,outro,objective,win=(),group="boss",**w):
        if spawn["type"].startswith("sfltitan"): spawn["params"]={**spawn.get("params",{}),"arena":[rect[0],rect[2]]}
        s.on("bossin",{"enter":list(rect),"flags":need,"no":[flag],**w},{"objective":objective},{"radio":intro},{"checkpoint":[rect[0]+6,rect[1]+2]},{"delay":3.5,**spawn})
        s.on("bosswin",{"dead":group,"no":[flag]},{"flag":flag},{"shake":[3,1.2]},*({"delay":2,"radio":outro},) if outro else (),*win)
        s.targets.append({"when":{"flags":need,"no":[flag]},"groups":[group],"at":[(rect[0]+rect[2])//2,rect[1]+4]})
    def tower(s,x,y,w,kinds,fh=14,st=None,roof="flat",up=False,**k):
        s.house(x,y,w,kinds,fh,st,roof,up=up,**k); return (x,y,w,fh*len(kinds))
    def crowds(s,types,n,lines):
        """residents with lines of their own"""
        import hub; T=[]
        for j,(t,sp) in enumerate(types): T.append((s.world+"r%d"%j,sp)); s.mobs.append((s.world+"r%d"%j,t,lines))
        hub.crowd(s,T,n); s.T=T
    # ---- output
    def out(s,out,dump,world,sky,parallax,light,colors,music,threat=4,ambient=.5,space=False,liquid=None,gravity=80,surface=None,weather=None,lights="warm",step=36,**kw):
        import hub; m=s.m; s.link(); import own,interiors; [print("  no room for",n) for n in interiors.feature(s)]; s.place and own.signatures(s,s.place)
        if lights: hub.lights(s,lights,step)
        if getattr(s,"mod",None):                       # grass, moss or snow on every open top of the soil
            a=m.mid(s.top); c=np.zeros(m.fg.shape,bool); c[:-1]=(m.fg[:-1]==a)&(m.fg[1:]==0); c[:, :8]=0; m.fg[c]=m.mid((s.top,s.mod))
        bad=anchors.check(m,s.name,prune=True,quiet=True)
        for b in bad: print("  !",s.name,*b)
        hub.LIFTS.update((d_,b-a) for _,_,a,b,d_ in s.lifts)
        for n_,t,L in s.mobs: hub.resident(out,dump,n_,t,L)
        p0=[k for k,v in m.ents.items() if ["playerstart"] in v]; assert p0,s.name+" has no start"; p0=p0[0]; cell=[p0[0],p0[1]+6]; m.stage(*cell,"sflscene","director",scene="/scripts/sfl/scene_%s.config"%s.world,cell=cell)
        s.start=p0; s.ev.insert(0,{"id":"cp0","act":[{"checkpoint":list(p0)}]})
        f=LAND.get(s.world)                             # the step "travel there" is done on arrival
        if f and not any(a.get("flag")==f for e in s.ev for a in e["act"]): s.ev.insert(1,{"id":"landed","when":{"no":[f]},"act":[{"flag":f}]})
        import vision; seen,pic=vision.opening(s.world)
        if s.first: s.ev.insert(1,{"id":"hello","when":{"no":["see_"+s.world],**({"flags":[seen]} if seen else {})},"act":[{"flag":"see_"+s.world},{"delay":1.2,"radio":s.first}]})
        s.ev[1:1]=pic
        dump({"events":s.ev,"targets":s.targets,"spawners":s.spawners},out,"/scripts/sfl/scene_%s.config"%s.world)
        import vignette; bad=vignette.run(m,s.world,s.place,s,s.ev) or (); [print("  !",s.name,*b) for b in bad]
        c=m.save(out,"/dungeons/sfl/"+s.world,s.world,protected=kw.pop("protected",True)); top,hor=colors; b=s.world+"b"
        dump({"name":b,"friendlyName":s.name,"airless":False,"mainBlock":getattr(s,"top","exousia_tile21"),"subBlocks":[],"parallax":parallax,"spawnProfile":{"groups":[],"monsterParameters":{}},"statusEffects":[],"hueShiftOptions":[0]},out,"/biomes/surface/%s.biome"%b)
        z=sky(top,light=light)
        if not space: z["skyType"]="atmospheric"; z["surfaceLevel"]=surface or 90; z["spaceLevel"]=4000; z["skyColoring"].update({t+"Colors":[list(top),list(hor)] for t in("morning","day","evening","night")})
        world(s.world,[s.W,s.H],s.H,z,music,c,gravity,threat=threat,biome=b,light=[int(light*ambient)]*3,**({"surface":surface} if surface else {}),inst={"beamUpRule":"Anywhere",**kw.pop("inst",{})},**kw)
        R.built.append(s); link(s.world,"sflmorningstar",kw.get("home","ark_home")); return c
    def walk(s,quiet=False):
        """every story thing, person, floor and fight must be reachable from the start"""
        import walk; pl={k:tuple(v) for k,v in s.m.places.items() if "gate" not in k}
        for e in s.ev:
            q=e.get("when",{}).get("enter")
            if q: x0,y0,x1,y1=q; c=[(x,y) for x in range(max(1,x0),min(s.W-1,x1),2) for y in range(max(1,y0),min(s.H-6,y1)) if not s.m.fg[y:y+4,x:x+1].any() and s.m.fg[y-1,x]]; pl["enter:"+e["id"]]=min(c,key=lambda p:abs(p[0]-(x0+x1)/2)+abs(p[1]-(y0+y1)/2)) if c else (x0,y0)
        p0=[k for k,v in s.m.ents.items() if ["playerstart"] in v][0]; walk.check(s.m,(p0[0],p0[1]),pl,s.world,lifts=s.lifts)
CH=[]
def modules():
    import importlib; return [importlib.import_module(q[:-3]) for q in sorted(os.listdir(os.path.dirname(os.path.abspath(__file__)))) if q.startswith("c") and q[1:3].isdigit() and q.endswith(".py")]+[importlib.import_module("loaf"),importlib.import_module("scales"),importlib.import_module("supper")]
def texts():
    """dialogue, quests and destinations of every chapter; maps come later"""
    for m in modules(): m.texts()
def finish_dialogs(D):
    """star map, launch console and Hawk get their entries from the chapters"""
    D.update(R.dialogs)
    for ent,nodes in R.table: D["ms_table"]["entries"].insert(0,ent); D["ms_table"]["nodes"].update(nodes)
    for npc,l in(("yiluo_ms",getattr(R,"yil",[])),("siya_ms",getattr(R,"siya",[])),("wrench_ms",getattr(R,"wrench",[])),("yeduo_ms",getattr(R,"yeduo",[])),("saimi_ms",getattr(R,"saimi",[]))):
        for ent,nodes in l: D[npc]["entries"].insert(0,ent); D[npc]["nodes"].update(nodes)
    for ent,nodes in R.hawk: D["hawk_ms"]["entries"].insert(0,ent); D["hawk_ms"]["nodes"].update(nodes)
    L=D["ms_launch"]; no=L["nodes"]["no"]; orb=L["nodes"]["a"]; b=L["nodes"]["b"]
    first=[o("灰垩轨道（舰战）","orb",flags=["c1_brief"],no=["c1_orbit"]),o("灰垩，沙海",flags=["c1_orbit"],no=["c1_front"],warp="InstanceWorld:sflhuie"),o("灰垩，白沙前线",flags=["c1_front"],no=["c1_walker"],warp="InstanceWorld:sflfront")]
    now=[o(q["text"],flags=[q["need"]],no=[q["no"]] if q["no"] else [],**dst(q)) for q in R.dests]
    old=[("灰垩，沙海","c1_front","InstanceWorld:sflhuie"),("灰垩，白沙前线","c1_walker","InstanceWorld:sflfront")]+[(q["text"],q["no"],q) for q in R.dests if q["no"]]
    pages=[old[i:i+5] for i in range(0,len(old),5)]
    nodes={"no":no,"orb":orb,"b":b,"a":n("星图上亮着的目的地：",*first,*now,o("重访去过的地方","old0"),o("重飞残骸带",warp="InstanceWorld:sflbelt"),o("试玩样板：最后一炉","loaf"),o("试玩样板：天平站","scales"),o("试玩支线：多出来的一份夜饭","supper"),o("离开。"))}
    nodes["loaf"]=n("（第五章的试玩样板，和主线进度无关。一座每三天复位一次的王国，桥上有一个送面包的孩子。）",o("出发。",quest="sfl2_loaf",warp="InstanceWorld:sflloaf"),o("返回。","a"))
    nodes["scales"]=n("（第八章的试玩样板，和主线进度无关。四方代表坐在一张桌子上，灯灭了四秒。）",o("出发。",quest="sfl2_scales",warp="InstanceWorld:sflscales"),o("返回。","a"))
    nodes["supper"]=n("（支线的试玩片段，和主线进度无关。夜市打烊以后，餐车又吐出一张加单。）",o("过去看看。",quest="sfl2_supper",warp="InstanceWorld:sflsupper"),o("返回。","a"))
    for i,p in enumerate(pages): nodes["old%d"%i]=n("去过的地方（敌人可能已经回来了）：",*[o(t,flags=[f],**(dst(w) if isinstance(w,dict) else {"warp":w})) for t,f,w in p],*([o("下一页","old%d"%(i+1))] if i+1<len(pages) else []),o("返回。","a"))
    for q in R.dests: nodes.update(q.get("nodes",{}))
    D["home_beacon"]=d("none",[{"node":"a"}],a=n("（撤离信标。可以随时返回晨星号，进度会保留。）",o("返回晨星号",warp="InstanceWorld:sflmorningstar"),o("留下。")))
    D["mem_leave"]=d("none",[{"node":"a"}],a=n("（离开这段记忆？以后可以重新开始。）",o("离开",warp="InstanceWorld:sflmorningstar"),o("留下。")))
    no["options"]=[o("试玩样板：最后一炉","loaf"),o("试玩样板：天平站","scales")]+no.get("options",[o("离开。")])
    D["ms_launch"]=d("none",[{"no":["c1_brief"],"node":"no"},{"node":"a"}],**nodes)
def dst(q): return {"to":q["world"][1:]} if q["world"].startswith(">") else {"warp":"InstanceWorld:"+q["world"]}
def copilot(node,world,text):
    """choose who flies along, for a ship battle"""
    CP=[("wrench","扳手：紧急抢修，恢复船体"),("hawk","霍克：聚焦护盾，正面更硬"),("yiluo","伊洛：弱点扫描，伤害提高"),("siya","嘶牙：跳帮破坏，瘫痪敌舰"),("yeduo","叶铎：导弹齐射"),("saimi","赛弥：弹道预见，敌弹变慢")]
    return {node:n(text+" 选择副驾驶，战斗中按 F 使用对方的能力。",*[o(t,node+"go",data={"copilot":k}) for k,t in CP]),node+"go":n("副驾驶就位。<ship>请求离港。",o("出发！",warp="InstanceWorld:"+world),o("换一个人。",node))}
def quests(out,dump):
    ids=[q[0] for q in R.quests]
    for i,(id,title,text,done,who,stages,money,rew,k) in enumerate(R.quests): story.quest(out,dump,id,title,text,done,who,stages,money,rewards=rew,nxt=ids[i+1] if i+1<len(ids) else None,**k)
    for q in getattr(R,"extra",[]): story.quest(out,dump,*q)      # 试玩样板，不接在主线后面
    return ids
def maps(out,dump,world,sky):
    foes(out,dump)
    for m in modules(): m.maps(out,dump,world,sky)
