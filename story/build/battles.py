"""Ship battle maps."""
import numpy as np, json, os
from maplib import Map
from wreck import noise
import nav, fleet
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt
def sky(main=(120,160,220),planet=None,light=110,**k):
    c=lambda f:[int(v*f) for v in main]
    s={"dayLength":10000,"surfaceLevel":100,"spaceLevel":101,"seed":77,"skyType":"barren","horizonImages":[],"satellites":[],
       "skyColoring":{"mainColor":list(main),**{t+"Colors":[c(.10),c(.05)] for t in("morning","day","evening","night")},**{t+"LightColor":[light]*3 for t in("morning","day","evening","night")}}}
    if planet: s["planet"]=planet
    s.update(k); return s
def asteroid(m,cx,cy,r,mat,rng):
    n=noise(4*r,4*r,max(3,r//3),rng)
    for y in range(-2*r+1,2*r-1):
        for x in range(-2*r+1,2*r-1):
            d=(x*x*.6+y*y)**.5/r
            if d<.55+n[y+2*r,x+2*r]*.8: m.set(cx+x,cy+y,mat); m.set(cx+x,cy+y,mat,"bg")
def dock(m,x,y):
    """a broken pier; the engine drops the player start onto the next floor, so there has to be one"""
    m.both(x,y-3,34,3,"steelmetal"); m.both(x-2,y-3,3,16,"steelmetal"); m.rect(x+1,y,30,9,"metallicbrick","bg"); m.both(x,y+9,30,2,"steelmetal")
    for i in range(4): m.rect(x+6+i*7,y,1,9,"rustymetal","bg")
SHAPES={}
def finished(name):
    """Codex 重绘的舰体；大船分成几片，从左到右拼回去"""
    d=next((p for p in(os.path.dirname(os.path.abspath(__file__))+"/../../docs/art/fleet/monsters/sfl/","/home/user/starbound/docs/art/fleet/monsters/sfl/") if os.path.isdir(p)),None)
    if not d or name=="ark_short": return None
    L=[d+name+".png"] if os.path.exists(d+name+".png") else [d+"%s_%d.png"%(name,i) for i in range(9) if os.path.exists(d+"%s_%d.png"%(name,i))]
    if not L: return None
    I=[Image.open(p).convert("RGBA") for p in L]; o=Image.new("RGBA",(sum(i.width for i in I),I[0].height)); x=0
    for i in I: o.paste(i,(x,0)); x+=i.width
    return o
def hulk(m,x,y,name,seed,cut=(0,1),flip=False,red=False,scale=1.,dmg=.36,roll=0):
    """the carcass of a painted ship in blocks: torn ends, open ribs, lit nowhere. x, y = lower left cell; cut = part of the length that is left"""
    if name not in SHAPES: SHAPES[name]=finished(name) or fleet.cached(name)[0]
    im=SHAPES[name]; im=im.resize((round(im.width*scale/8),round(im.height*scale/8)),Image.BOX)
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    if roll: im=im.rotate(roll,expand=True,resample=Image.BILINEAR)
    a=np.array(im).astype(int)[::-1]; h,w=a.shape[:2]; k=a[...,3]>130; rng=np.random.default_rng(seed); X=np.arange(w)[None]; n=noise(h,w,7,rng); f=noise(h,w,3,rng); jag=(noise(h,w,9,rng)-.5)*26
    k&=(X+jag>cut[0]*w)&(X+jag<cut[1]*w); k&=~((n>1-dmg)&(f>.35)); r,g,b,_=np.moveaxis(a,2,0); l=(r+g+b)/3; d=edt(np.pad(k,1))[1:-1,1:-1]
    H,D,O,R=("exousia_tile17","exousia_tile16","exousia_tile22","exousia_tile20") if red else ("aurea_tile1","exousia_tile17","exousia_tile21","aurea_tile11")
    shell=k&(d<=3.2); ribs=k&(X%14<2)&(f>.3); acc=k&(r>g*1.45)&(r>90)
    y0,x0=max(0,-y),max(0,-x); y1,x1=min(h,m.h-y),min(w,m.w-x); S=(slice(y0,y1),slice(x0,x1)); T=(slice(y+y0,y+y1),slice(x+x0,x+x1))
    for q,mt,lay in((k,O,"bg"),(k&(l>105),D,"bg"),(k&(f>.62),"orion_tile3","bg"),(ribs,H,"bg"),(shell,H if not red else H,"fg"),(shell&(l<95),D,"fg"),(acc&shell,R,"fg"),(acc,R,"bg")):
        z=np.zeros((m.h,m.w),bool); z[T]=q[S]; m.mask(z,mt,lay)
def rocks(m,spots,rng):
    for x,y,r in spots:
        asteroid(m,x,y,r,"moonrock" if rng.random()<.6 else "meteoriterock",rng)
def pier(m,x,y):
    """launch pier behind the frigate; the engine drops the player start onto the next floor"""
    m.both(x,y-4,46,4,"aurea_tile1"); m.both(x+2,y-7,34,3,"exousia_tile17"); m.both(x-3,y-4,4,26,"aurea_tile1"); m.rect(x+1,y,40,16,"aurea_tile13","bg"); m.both(x,y+16,42,4,"aurea_tile1"); m.rect(x+1,y+15,40,1,"aurea_tile11","bg")
    for i in range(5): m.rect(x+4+i*9,y,2,16,"exousia_tile15","bg")
def finish(m,B,out,key,W,H):
    B["nav"]="/scripts/sfl/nav_%s.config"%key; nav.build(m,B,out+B["nav"]); json.dump(B,open(out+"/scripts/sfl/battle_%s.config"%key,"w"),ensure_ascii=False,indent=1)
g=lambda t,n,**k:{"type":"sfl"+t,"count":n,**k}
def belt(out):
    W,H=3840,416; m=Map(W,H); rng=np.random.default_rng(11); Y=208
    # graveyard of ships that have not been built yet: the lane in the middle stays open
    for i,(x,y,n,k) in enumerate([(300,272,"destroyer",dict(cut=(0,.62),scale=1.5)),(430,-30,"ark_short",dict(cut=(.0,.42),scale=.8,dmg=.3)),(900,285,"dread",dict(cut=(.45,1),scale=.8,red=True)),(1160,-22,"dread",dict(cut=(0,.55),scale=1,red=True,flip=True)),(1370,288,"ark_short",dict(cut=(.52,1),scale=.75,dmg=.28)),(1690,14,"destroyer",dict(cut=(.3,1),scale=1.4,red=True,roll=12)),(1960,300,"destroyer",dict(cut=(0,.7),scale=1.5,flip=True)),(2140,-40,"ark_short",dict(cut=(.3,.8),scale=.8,dmg=.33))]): hulk(m,x,y,n,40+i,**k)
    pts=[]
    for _ in range(900):
        x,y,r=int(rng.integers(230,2700)),int(rng.integers(8,H-8)),int(rng.integers(3,10))
        if abs(y-Y)<62+r or len(pts)>54 or any(np.hypot(x-a,y-b)<r+c+16 for a,b,c in pts) or m.bg[max(0,y-r-6):y+r+6,max(0,x-r-8):x+r+8].any(): continue
        pts.append((x,y,r))
    rocks(m,pts,rng); m.air(40,Y-60,190,120,None); pier(m,20,Y-14); m.start(34,Y-13)
    m.stage(110,Y,"sflbattle","director",battle="/scripts/sfl/battle_belt.config",cell=[110,Y]); c=m.save(out,"/dungeons/sfl/belt","sflbelt",protected=True); m.preview("/tmp/belt.png",.5)
    B={"start":[118,Y],"bounds":[0,H],"flag":"p_belt","copilot":"wrench","exit":"InstanceWorld:sflmorningstar","exitDelay":11,
     "doneText":"跟随晨星号的引导光束","lostRadio":[["wrench","电子人不会晕船。电子人会散架。备用框架启动，再来。"]],
     "phases":[
      {"objective":"W A S D 推进，离开船坞","radio":[["wrench","兴奋。它动了。推进器响应正常，用 W A S D 驾驶。"],["wrench","鼠标瞄准，左键开火。两座炮塔都听你的。"]],"until":{"type":"reach","at":[330,Y],"within":14}},
      {"objective":"清除磁性水雷","radio":[["wrench","警告。磁性水雷。它们会被船体吸过来，隔远一点打。"],["wrench","按 G 可以切换主炮。等离子炮一发能带走一串。"]],"spawn":[g("mine",10,at=[480,Y],jitter=[60,40])],"until":{"type":"kill"},"start":[330,Y]},
      {"objective":"击退截击艇","radio":[["enemy","这里是赤环第七突击队。目标船只，熄火，交出黑匣子。"],["wrench","拒绝。补充：右键放出蜂群导弹，它们会自己找目标。"]],"spawn":[g("fighter",5,delay=2),g("fighter",6,delay=5,afterKills=2,side=-1),g("fighter",6,delay=9,afterKills=4)],"until":{"type":"kill"},"start":[480,Y]},
      {"objective":"穿过飞船坟场","radio":[["wrench","建议。空格冲刺，冲刺的一瞬间炮弹打不中我们。按住 Shift 举盾。"],["wrench","这些船……我认得它们的编号。它们都还没有出厂。"]],"spawn":[g("mine",9,at=[860,Y],jitter=[80,45]),g("fighter",5,delay=6),g("gunboat",1,delay=9),g("mine",9,at=[1180,Y],jitter=[70,40])],"until":{"type":"reach","at":[1360,Y],"within":18},"start":[540,Y]},
      {"objective":"击沉赤环炮艇","radio":[["enemy","他们有战舰？那艘破船应该已经死了三年！"],["wrench","纠正。是还有三年才死。"]],"spawn":[g("gunboat",3,delay=1),g("fighter",5,delay=6),g("gunboat",2,delay=8,afterKills=3,side=-1)],"until":{"type":"kill"},"start":[1360,Y]},
      {"objective":"击沉驱逐舰“铁誓”","radio":[["enemy","驱逐舰“铁誓”就位。元帅要活的，黑匣子要完整的。"],["wrench","坍缩鱼雷充能中。充满之后按 H，对准最密集的地方。"]],"spawn":[g("destroyer",1,ahead=150,spread=5,delay=1.5),g("fighter",5,delay=9),g("fighter",5,delay=22),g("gunboat",2,delay=30)],"until":{"type":"kill"},"start":[1800,Y]},
      {"objective":"打掉旗舰“赤冕”的四座炮塔","radio":[["enemy","这里是旗舰“赤冕”。所有船只，封锁出口。"],["wrench","它的船体打不穿。炮塔可以。红色瞄准线亮起来的时候，马上离开那条线！"]],"spawn":[g("dread",1,delay=3.5,at=[3080,Y+4],goal=[2860,Y+4],params={"invulnerable":True,"facing":-1,"cruiseSpeed":26}),g("fighter",5,delay=12),g("fighter",5,delay=34,side=-1)],"until":{"type":"guns","count":4},"start":[2540,Y]},
      {"objective":"坚持住","keep":True,"barrier":10,"radio":[["hawk","前面那艘小船，低头。"],["hawk","这里是方舟晨星号。全炮门，开火。"]],"spawn":[g("morningstar",1,delay=2.5,near=[-760,66],nearGoal=[60,66],friendly=True,params={"invulnerable":True,"facing":1,"cruiseSpeed":150})],"orders":[{"type":"sfldread","delay":14,"goal":[3700,Y+40],"speed":60}],"until":{"type":"time","time":24},"start":[2540,Y-60]}],
     "doneRadio":[["enemy","……撤退！那是晨星号！全舰撤退！"],["hawk","我是雷恩·霍克，方舟晨星号的舰长。飞得不错，就是修得太丑。"],["hawk","跟着引导光束进机库。你带着的那只黑匣子，我找了十一年。"]]}
    finish(m,B,out,"belt",W,H); return c
def orbit(out):
    W,H=3840,416; m=Map(W,H); rng=np.random.default_rng(31); Y=208
    for i,(x,y,n,k) in enumerate([(760,-34,"destroyer",dict(cut=(0,.75),scale=1.7)),(1300,300,"dread",dict(cut=(0,.5),scale=.8,red=True)),(1750,-30,"destroyer",dict(cut=(.2,1),scale=1.6,red=True)),(2360,308,"destroyer",dict(cut=(0,.8),scale=1.5,flip=True))]): hulk(m,x,y,n,70+i,**k)
    pts=[]
    for _ in range(700):
        x,y,r=int(rng.integers(260,3400)),int(rng.integers(8,H-8)),int(rng.integers(3,8))
        if abs(y-Y)<88+r or len(pts)>40 or any(np.hypot(x-a,y-b)<r+c+16 for a,b,c in pts) or m.bg[max(0,y-r-6):y+r+6,max(0,x-r-8):x+r+8].any(): continue
        pts.append((x,y,r))
    rocks(m,pts,rng); m.air(40,Y-60,190,120,None); pier(m,20,Y-14); m.start(34,Y-13); m.stage(110,Y,"sflbattle","director",battle="/scripts/sfl/battle_orbit.config",cell=[110,Y]); c=m.save(out,"/dungeons/sfl/orbit","sflorbit",protected=True)
    m.preview("/tmp/orbit.png",.5)
    B={"start":[118,Y],"bounds":[0,H],"flag":"c1_orbit","exit":"InstanceWorld:sflhuie","exitDelay":8,"doneText":"随空降船着陆","convoyCount":4,"convoyMin":1,
     "convoyLost":[["colonel","……最后一艘也没了。所有单位退回集结点，我们再来一次。"]],"lostRadio":[["hawk","弹射舱回收成功。下一艘护卫舰已经在机库点火，回到编队里去。"]],
     "phases":[
      {"objective":"与空降船队会合","convoy":{"at":[520,Y],"path":[],"speed":0},"radio":[["colonel","同盟第三团，罗莎·简。四艘空降船，六百人，全挤在铁皮罐头里等你们。"],["hawk","他们会一直往前飞，不会停。你的活儿就是让前面没有东西挡着。"]],"until":{"type":"reach","at":[330,Y],"within":14}},
      {"objective":"护送船队穿过外层防线","convoy":{"at":[520,Y],"path":[[1300,Y]],"speed":15},"radio":[["colonel","船队出发。各船保持队形，别回头看。"]],"spawn":[g("fighter",5,delay=4),g("mine",9,at=[900,Y],jitter=[80,50]),g("fighter",6,delay=15,side=-1),g("gunboat",3,delay=22),g("fighter",7,delay=34),g("gunboat",2,delay=42)],"until":{"type":"convoy","at":[1300,Y]},"start":[430,Y]},
      {"objective":"击沉拦截的驱逐舰","convoy":{"at":[1300,Y],"path":[],"speed":0},"radio":[["enemy","这里是赤环第二封锁线。灰垩属于霸权。掉头，或者变成光环的一部分。"],["saimi","他们的炮口都看着空降船。你飞近一点，他们就会改看你。"]],"spawn":[g("destroyer",1,ahead=150,spread=5,delay=1),g("gunboat",2,delay=18),g("destroyer",1,ahead=150,spread=20,delay=20,afterKills=1),g("fighter",5,delay=30)],"until":{"type":"kill"},"start":[1340,Y]},
      {"objective":"护送船队进入轨道","convoy":{"at":[1300,Y],"path":[[2420,Y]],"speed":17},"radio":[["colonel","缺口打开了，全速通过！"],["siya","嘶牙闻到烧焦的铁。好闻！"]],"spawn":[g("mine",10,at=[1850,Y],jitter=[90,50]),g("fighter",6,delay=7),g("gunboat",3,delay=18,side=-1),g("fighter",7,delay=30),g("destroyer",1,delay=40,ahead=150),g("gunboat",3,delay=50)],"until":{"type":"convoy","at":[2420,Y]},"start":[1340,Y]},
      {"objective":"摧毁轨道炮台“灰冕”：先打掉四座炮塔","convoy":{"at":[2420,Y],"path":[],"speed":0},"radio":[["hawk","那就是“灰冕”。只要它还在转，谁也别想活着落地。"],["yiluo","四座炮塔给核心供盾。先拆炮塔，核心才会露出来。"]],"spawn":[g("platform",1,delay=3,at=[2860,Y],params={"facing":1}),g("fighter",4,delay=20),g("gunboat",2,delay=40,side=-1),g("fighter",4,delay=60)],"until":{"type":"property","name":"sfl_platform_down"},"start":[2560,Y]},
      {"objective":"掩护船队下降","convoy":{"at":[2420,Y],"path":[[3300,60]],"speed":30},"radio":[["colonel","炮台没了！全体下降，下降！"],["colonel","晨星号的小船，跟着我们下来。地上的事，还得有人扛枪。"]],"spawn":[g("fighter",6,delay=3)],"until":{"type":"time","time":16},"start":[2600,Y]}],
     "doneRadio":[["hawk","干得漂亮。登陆艇已经准备好。灰垩的沙子不是普通的沙子，别摘面罩。"]]}
    finish(m,B,out,"orbit",W,H); return c
WORLDS={}
def arena(out,key,seed,hulks,flag,exit,doneText,phases,done,lost=None,W=3840,H=416,clearance=88,nrock=40,build=None,**extra):
    """a ship battle on its own map: wrecks along the edges, rocks, a pier, and the phases"""
    m=Map(W,H); rng=np.random.default_rng(seed); Y=208
    for i,(x,y,n,k) in enumerate(hulks): hulk(m,x,y,n,seed+i,**k)
    pts=[]
    for _ in range(700):
        x,y,r=int(rng.integers(260,W-440)),int(rng.integers(8,H-8)),int(rng.integers(3,8))
        if abs(y-Y)<clearance+r or len(pts)>nrock or any(np.hypot(x-a,y-b)<r+c+16 for a,b,c in pts) or m.bg[max(0,y-r-6):y+r+6,max(0,x-r-8):x+r+8].any(): continue
        pts.append((x,y,r))
    rocks(m,pts,rng); build and build(m); m.air(40,Y-60,190,120,None); pier(m,20,Y-14); m.start(34,Y-13); m.stage(110,Y,"sflbattle","director",battle="/scripts/sfl/battle_%s.config"%key,cell=[110,Y]); c=m.save(out,"/dungeons/sfl/"+key,"sfl"+key,protected=True)
    B={"start":[118,Y],"bounds":[0,H],"flag":flag,"exit":exit,"exitDelay":8,"doneText":doneText,"lostRadio":lost or [["wrench","弹射舱回收完毕。下一艘已经焊好了，大部分。再来。"]],"phases":phases,"doneRadio":done,**extra}
    finish(m,B,out,key,W,H); return c
