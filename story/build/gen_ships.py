"""Sprites, projectiles and monster types for the ship battles."""
import json, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art import hull, shrink, SRC
import yard, fleet, arms_art
V="/home/user/osb/run/assets/packed"
def save(im,out,p): os.makedirs(os.path.dirname(out+p),exist_ok=True); im.save(out+p)
def dump(o,out,p): os.makedirs(os.path.dirname(out+p),exist_ok=True); json.dump(o,open(out+p,"w"),ensure_ascii=False,indent=1)
def tone(im,mul,accent=None,rows=None):
    a=np.array(im).astype(float); a[...,:3]*=mul
    if accent is not None:
        H=a.shape[0]; lum=a[...,:3].mean(-1,keepdims=True)/150
        for y0,y1 in rows:
            k=np.zeros(a.shape[:2],bool); k[int(H*y0):int(H*y1)]=True; k&=(a[...,3]>0)&(a[...,:3].mean(-1)>45)
            a[k,:3]=(np.array(accent)*lum)[k]
    return Image.fromarray(a.clip(0,255).astype("uint8"),"RGBA")
def lit(im):
    """bright warm pixels (windows) as a separate fullbright layer"""
    a=np.array(im); r,g,b=[a[...,i].astype(int) for i in range(3)]
    k=(r>215)&(g>170)&(b<215)&(a[...,3]>0); o=np.zeros_like(a); o[k]=[255,226,150,255]; return Image.fromarray(o,"RGBA")
def poly(im,n=12):
    """convex-ish outline in blocks from the sprite silhouette"""
    a=np.array(im)[...,3]>0; H,W=a.shape; top=[];bot=[]
    for i in range(n+1):
        x=min(W-1,int(i*(W-1)/n)); xs=a[:,max(0,x-3):x+4].any(1); ys=np.nonzero(xs)[0]
        if len(ys): top.append(((x-W/2)/8,(H/2-ys[0])/8*.88)); bot.append(((x-W/2)/8,(H/2-ys[-1])/8*.88))
    pts=top+bot[::-1]
    P=sorted(set(pts))
    def half(P):
        h=[]
        for p in P:
            while len(h)>=2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])<=0: h.pop()
            h.append(p)
        return h
    h=half(P)[:-1]+half(P[::-1])[:-1]
    return [[round(x*.94,2),round(y,2)] for x,y in h]
def glow(w,h,col,core=(255,255,255)):
    y,x=np.mgrid[0:h,0:w]; d=np.sqrt(((x-w*.6)/(w*.42))**2+((y-(h-1)/2)/(h*.5))**2)
    o=np.zeros((h,w,4),np.uint8)
    o[d<1]=[*[int(c*.55) for c in col],170]; o[d<.8]=[*col,255]; o[d<.45]=[*core,255]; return Image.fromarray(o,"RGBA")
def frames(out,p,w,h,n,first=0): dump({"frameGrid":{"size":[w,h],"dimensions":[n,1],"names":[[str(i+first) for i in range(n)]]}},out,p)
def gunhouse(kind):
    """destroyable turret of the big ships: (base 112x72 standing on its lower edge, barrel 176x56 with the pivot in the middle)"""
    b=yard.Ship(112,72,fleet.RED,3); b.plate([(4,71),(10,52),(28,44),(84,44),(102,52),(108,71)],4,"mid",bevel=6,h=7,seams=(20,10)); b.plate([(20,52),(28,26),(48,12),(70,12),(90,28),(96,52)],10,"hull",bevel=8,h=9,seams=(22,14)); b.plate([(36,24),(50,14),(68,14),(80,26),(72,30),(44,30)],16,"gold",bevel=3,h=3); b.windows(26,92,58,step=8,w=3,h=2,col=fleet.OR,on=1)
    g=yard.Ship(176,56,fleet.RED,4)
    if kind=="battery":
        for y in(10,33): g.rect(88,y,78,12,4,"hull",bevel=5,h=6,seams=(26,20)); g.rect(150,y-2,22,16,9,"mid",c=3,bevel=4,h=4); g.bar(154,y+4,14,4,fleet.RD)
    elif kind=="flak":
        for y in(8,18,31,41): g.rect(88,y,64,7,4,"hull",bevel=3,h=4); g.rect(140,y-1,14,9,7,"mid",bevel=2,h=3); g.bar(143,y+2,9,3,fleet.OR)
    else:
        g.rect(74,6,62,44,6,"hull",c=5,bevel=5,h=6,seams=(22,22))
        for i in range(3):
            for j in range(2): g.rect(118,10+i*13,16,10,12,"dark",c=2,bevel=2,h=-2,cut=True); g.bar(124,13+i*13,8,4,fleet.RD)
    g.plate([(62,14),(74,6),(100,6),(112,16),(112,40),(100,50),(74,50),(62,42)],12,"hull",bevel=6,h=8,seams=(18,12)); g.plate([(76,20),(88,15),(100,20),(100,36),(88,41),(76,36)],18,"dark",bevel=3,h=3); g.bar(82,26,12,4,fleet.RD)
    return b.render(),g.render()
def tiled(im,out,p,lim=1536):
    """cut a wide ship into pieces that fit a texture; returns [(image, x offset in blocks)]"""
    if im.width<=2000: save(im,out,p+".png"); return [(p+".png",0)]
    r=[]
    for i,x in enumerate(range(0,im.width,lim)):
        q=im.crop((x,0,min(im.width,x+lim),im.height)); save(q,out,p+"_%d.png"%i); r.append((p+"_%d.png"%i,(x+q.width/2-im.width/2)/8))
    return r
def ships(out):
    MS="/monsters/sfl/"; arms_art.run(out)
    hb=Image.new("RGBA",(400,62),(7,12,20,150)); d=ImageDraw.Draw(hb); d.rectangle([0,0,399,61],outline=(58,104,126,255)); d.rectangle([2,2,397,59],outline=(24,42,54,255)); d.line([146,18,146,56],fill=(46,82,100,255))
    for x,y in((1,1),(395,1),(1,57),(395,57)): d.rectangle([x,y,x+3,y+3],fill=(206,160,66,255))
    save(hb,out,"/interface/sfl/hudback.png")
    # projectiles, distant wrecks and fleets for the parallax
    rng=np.random.default_rng(5); names=["human/humanT8","apex/apexT8","glitch/glitchT7","hylotl/hylotlT6","avian/avianT8","human/humanT5","apex/apexT5","novakid/novakidT6"]
    raw={n:hull(n,(120,120,130),(120,120,130))[0] for n in names}
    for kind,cnt,sc,col,al in(("sflwrecks1",7,(.35,.6),(30,40,64),255),("sflwrecks2",13,(.12,.25),(22,28,48),255),("sflfleet1",9,(.18,.32),(52,40,58),255),("sflfleet2",26,(.05,.11),(38,34,54),255)):
        T=Image.new("RGBA",(2048,1024)); 
        for i in range(cnt):
            im=raw[names[int(rng.integers(len(names)))]] if "wreck" in kind else raw[["apex/apexT5","apex/apexT8","human/humanT8"][int(rng.integers(3))]]
            f=float(rng.uniform(*sc)); q=im.resize((int(im.width*f),int(im.height*f)),Image.BOX); a=np.array(q).astype(float)
            l=a[...,:3].mean(-1,keepdims=True)/255; a[...,:3]=np.array(col)*(.55+l*1.1); a[...,3]=np.where(a[...,3]>120,al,0)
            q=Image.fromarray(a.clip(0,255).astype("uint8"),"RGBA")
            if "wreck" in kind:
                q=q.rotate(float(rng.uniform(-50,50)),expand=True,resample=Image.NEAREST)
                cut=int(q.width*rng.uniform(.45,1)); q=q.crop((0,0,cut,q.height)) if rng.random()<.6 else q
            elif i%2: q=q.transpose(Image.FLIP_LEFT_RIGHT)
            T.alpha_composite(q,(int(rng.integers(0,2048-q.width)),int(rng.integers(0,1024-q.height))))
        save(T,out,"/parallax/images/%s/base/1.png"%kind)
    sp=json.load(open(V+"/parallax/space/space.parallax"))["layers"]
    L=lambda k,p: {"kind":k,"nohueshift":True,"repeatY":True,"parallax":p}
    dump({"layers":[L("sflwrecks1",2.6),L("sflwrecks2",4.2)]+sp[3:]},out,"/parallax/sfl/wreck.parallax")
    dump({"layers":[L("sflfleet1",3),L("sflfleet2",4.6)]+sp[3:]},out,"/parallax/sfl/fleet.parallax")
    spr={k:fleet.cached(k) for k in("fighter","gunboat","destroyer","transport","platform","dread","morningstar")}
    mi=yard.Ship(48,48,fleet.RED,2)
    for k in range(8): c,n=math.cos(k*math.pi/4),math.sin(k*math.pi/4); mi.plate([(24+c*8-n*3,24+n*8+c*3),(24+c*23,24+n*23),(24+c*8+n*3,24+n*8-c*3)],3,"gold",bevel=1,h=2)
    y,x=np.mgrid[0:48,0:48]; r=np.hypot(x-23.5,y-23.5); mi.plate(r<15,8,"hull",bevel=8,h=9); mi.plate(r<7,14,"dark",bevel=2,h=2); mi.light(r<5,(255,90,64)); spr["mine"]=mi.render()
    red=dict(projectile="sflredbolt"); hv=dict(projectile="sflheavybolt",sound="heavy"); ms=dict(projectile="sflredmissile",sound="missile"); W2=lambda x,y:[(x-1120)/8,(500-y)/8]
    mounts=[dict(type="sflturretflak",at=W2(300,344)),dict(type="sflturretbattery",at=W2(1450,336)),dict(type="sflturretlauncher",at=W2(1640,372)),dict(type="sflturretbattery",at=W2(1880,286)),
            dict(type="sflturretlauncher",at=W2(560,812),under=True),dict(type="sflturretflak",at=W2(800,890),under=True),dict(type="sflturretbattery",at=W2(1150,890),under=True),dict(type="sflturretflak",at=W2(1560,778),under=True)]
    # name, health, ship: speeds in blocks per second, offsets in blocks, power against a hull of 4500 and a shield of 2400
    defs={
     "fighter":("赤环截击艇",650,dict(ai="fighter",speed=58,force=460,turning=True,salvage=1,guns=[dict(forward=True,offset=[7,-1.5],cooldown=1.6,burst=4,burstGap=.09,speed=115,power=62,range=60,**red)])),
     "gunboat":("赤环炮艇",3600,dict(ai="gunboat",speed=34,force=280,deathTime=.8,repairChance=.5,salvage=4,big=False,guns=[dict(offset=[4,5],cooldown=2.1,burst=5,burstGap=.12,speed=92,power=80,range=95,lead=.6,**red),dict(offset=[16,0],cooldown=5,burst=1,speed=74,power=230,range=95,lead=.8,**hv)])),
     "destroyer":("赤环驱逐舰",15000,dict(ai="destroyer",speed=19,force=150,deathTime=2.4,big=True,repairChance=1,bar="Default",salvage=16,guns=[
        dict(offset=[6,11.5],cooldown=2.6,burst=6,burstGap=.11,speed=90,power=56,range=120,lead=.6,**red),dict(offset=[-7,-12],cooldown=3.1,burst=6,burstGap=.11,speed=90,power=56,range=120,lead=.4,**red),
        dict(offset=[47,0],cooldown=5,burst=2,burstGap=.35,speed=74,power=200,range=130,lead=.8,**hv),dict(offset=[-12,14],cooldown=8,burst=5,burstGap=.2,speed=62,power=115,range=140,spread=.7,**ms)])),
     "dread":("旗舰“赤冕”",240000,dict(ai="cruise",speed=30,force=160,deathTime=6,big=True,bar="Special",fixedFacing=True,level=True,salvage=80,mounts=mounts,spinal=dict(offset=[134,-5.6],wait=15,charge=2.4,power=1700))),
     "transport":("同盟空降船",9000,dict(ai="hold",friendly=True,speed=14,force=90,deathTime=1.2,big=True,guns=[dict(offset=[10,5],cooldown=2.6,burst=3,burstGap=.12,projectile="sflshipbolt",speed=120,power=150,range=90)])),
     "morningstar":("方舟“晨星号”",900000,dict(ai="cruise",friendly=True,speed=40,force=420,deathTime=9,big=True,fixedFacing=True,level=True,bar="None",guns=[dict(offset=[x,y],cooldown=1.5+i*.23,burst=3,burstGap=.18,projectile="sflstarshell",speed=120,power=2600,range=420,lead=.2,spread=.03,sound="heavy") for i,(x,y) in enumerate(((-385,26),(-217,26),(-19,26),(135,26),(330,26),(-410,-36),(-210,-36),(-100,-36),(10,-36),(120,-36),(230,-36),(340,-36)))])),
     "platform":("轨道炮台“灰冕”",32000,dict(ai="hold",speed=1,force=60,deathTime=5,big=True,bar="Special",fixedFacing=True,level=True,salvage=40,deathMessage="sfl_platform_down",mountsShield=True,mounts=[dict(type="sflturretbattery",at=[-19,24]),dict(type="sflturretflak",at=[19,24]),dict(type="sflturretlauncher",at=[-19,-24],under=True),dict(type="sflturretbattery",at=[19,-24],under=True)],
        guns=[dict(offset=[0,0],cooldown=6,burst=16,burstGap=.05,ring=16,speed=58,power=110,range=190,**hv)])),
     "mine":("磁性水雷",150,dict(ai="mine",speed=24,force=140,spin=1.2,triggerRange=26,blast=620,repairChance=.12)),
     "turretbattery":("重型炮塔",6000,dict(ai="mounted",speed=1,force=1,deathTime=.9,repairChance=1,salvage=8,guns=[dict(barrel=8,cooldown=3.6,burst=2,burstGap=.25,speed=84,power=260,range=170,lead=.8,**hv)])),
     "turretflak":("速射炮塔",4200,dict(ai="mounted",speed=1,force=1,deathTime=.9,repairChance=1,salvage=6,guns=[dict(barrel=7.5,cooldown=2.2,burst=9,burstGap=.08,speed=98,power=70,range=150,lead=.6,spread=.07,**red)])),
     "turretlauncher":("导弹发射台",4500,dict(ai="mounted",speed=1,force=1,deathTime=.9,repairChance=1,salvage=6,guns=[dict(barrel=6,cooldown=6,burst=6,burstGap=.14,speed=66,power=170,range=190,spread=.8,**ms)])),
    }
    for n,(name,hp,ship) in defs.items():
        if not ship.get("friendly"):
            for q in ship.get("guns",[]): q["power"]=round(q["power"]*(.85 if n=="destroyer" else .52 if n[:6]=="turret" else .7))
            if "spinal" in ship: ship["spinal"]["power"]=1300
        layers=[]
        if n[:6]=="turret":
            (b,bl),(g,gl)=gunhouse(n[6:])
            for k,im in(("base",b),("baselit",bl),("barrel",g),("barrellit",gl)): save(im,out,MS+"%s_%s.png"%(n,k))
            I=lambda k:MS+"%s_%s.png"%(n,k); layers=[(I("barrel"),[0,4.6],["barrel","body"],1),(I("barrellit"),[0,4.6],["barrel","body"],2),(I("base"),[0,4.4],["body"],3),(I("baselit"),[0,4.4],["body"],4)]; w,h=7,9; pl=[[-6,0],[-6,4],[-2,8.4],[2,8.4],[6,4],[6,0]]; ship["size"]=[14,9]; box=[-12,-9,12,9]; ship["pivot"]=[0,4.6]
        else:
            im,li=spr[n]; ship["size"]=[im.width/8,im.height/8]; w,h=im.width/16,im.height/16; box=[-w,-h,w,h]; pl=poly(im)
            for img,ox in tiled(im,out,MS+n): layers.append((img,[ox,0],["body"],1))
            for img,ox in tiled(li,out,MS+n+"lit"): layers.append((img,[ox,0],["body"],2))
        ship["scale"]=1
        parts={"p%d"%i:{"properties":{"zLevel":z,"offset":o,"transformationGroups":g,"fullbright":True},"partStates":{"body":{"idle":{"properties":{"image":(img.replace(MS,MS+"<skin>") if n in("dread","platform") else img)+("<mark>" if z in(1,3) else "")}}}}} for i,(img,o,g,z) in enumerate(layers)}
        an={"globalTagDefaults":{"mark":"","skin":""},"animatedParts":{"stateTypes":{"body":{"default":"idle","states":{"idle":{}}}},"parts":parts},
            "transformationGroups":{"body":{"interpolated":True},"barrel":{"interpolated":True}},"effects":{"blink":{"type":"flash","time":0,"directives":"fade=ffffff;0.5"}},
            "particleEmitters":{"smoke":{"active":False,"emissionRate":min(60,8+w),"offsetRegion":[-w*.6,-h*.5,w*.6,h*.5],"particles":[{"particle":"burningvehiclesmokefront"}]},"stun":{"active":False,"emissionRate":30,"offsetRegion":[-w*.5,-h*.5,w*.5,h*.5],"particles":[{"particle":"boosterblue"}]}},
            "sounds":{"fire":["/sfx/gun/plasma_mp1.ogg","/sfx/gun/plasma_mp2.ogg"],"heavy":["/sfx/gun/omnicannon_shot3.ogg"],"missile":["/sfx/gun/omnicannon_shot1.ogg"],"charge":["/sfx/interface/mech_energy_low.ogg"]}}
        dump(an,out,MS+n+".animation"); dump({"name":"sfl"+n,"category":"sfl"+n,"type":"body","frames":{"body":layers[0][0]}},out,MS+n+".monsterpart")
        st=lambda v:{"baseValue":v}
        dump({"type":"sfl"+n,"shortdescription":name,"description":name,"categories":["sfl"+n],"parts":["body"],"animation":n+".animation","dropPools":[],"baseParameters":{
            "scripts":["/monsters/sfl/ship.lua"],"scriptDelta":2,"ship":ship,"facingMode":"transformation","seeThroughLiquid":False,
            "metaBoundBox":box,**({"renderLayer":"Object-1" if n in("dread","morningstar") else "Object"} if n in("dread","platform","morningstar","destroyer") or n[:6]=="turret" else {}),"scale":1.0,"bodyMaterialKind":"robotic","knockoutTime":.05,"knockoutEffect":"","deathParticles":"","knockoutAnimationStates":{},
            "movementSettings":{"collisionPoly":pl,"mass":10,"gravityEnabled":False,"airFriction":0,"bounceFactor":.2,"flySpeed":ship["speed"],"airForce":ship["force"],"collisionEnabled":n in("fighter","gunboat","mine")},
            "healthLevelFunction":"sflflat","powerLevelFunction":"sflflat",
            "statusSettings":{"statusProperties":{"targetMaterialKind":"robotic"},"appliesEnvironmentStatusEffects":False,"appliesWeatherStatusEffects":False,"minimumLiquidStatusEffectPercentage":1,"primaryScriptSources":["/stats/sfl/ship_primary.lua"],"primaryScriptDelta":5,
              "stats":{"maxHealth":st(hp),"protection":st(0),"healthRegen":st(0),"powerMultiplier":st(1),"knockbackThreshold":st(100000),"knockbackStunTime":st(0),"grit":st(1),"fireStatusImmunity":st(1),"iceStatusImmunity":st(1),"electricStatusImmunity":st(1),"poisonStatusImmunity":st(1)},
              "resources":{"stunned":{"deltaValue":-1,"initialValue":0},"health":{"maxStat":"maxHealth","deltaStat":"healthRegen","defaultPercentage":100}}},
            "mouthOffset":[0,0],"feetOffset":[0,-h],"capturable":False}},out,MS+n+".monstertype")
    return spr
if __name__=="__main__":
    s=ships("/tmp/armsout"); print({k:v[0].size for k,v in s.items()})
