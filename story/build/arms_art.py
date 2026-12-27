"""Warship weapons: turrets, bolts, blasts, icons, the frigate's own files and every projectile of the ship battles."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
import fx, fleet
from yard import Ship
from fx import FIRE, BLUE, GOLD, VIOL, RED
P="/projectiles/sfl/"; V="/vehicles/sfl/"
MIXED=dict(hull=(196,190,178),dark=(74,78,92),mid=(128,130,138),gold=(206,160,66),pipe=(98,92,88))
def save(im,out,p): os.makedirs(os.path.dirname(out+p),exist_ok=True); im.save(out+p)
def dump(o,out,p): os.makedirs(os.path.dirname(out+p),exist_ok=True); json.dump(o,open(out+p,"w"),ensure_ascii=False,indent=1)
def sheet(im,n,out,p,cols=None,first=0):
    """strip of n frames -> image file (wrapped to `cols` per row) and its frames file"""
    w,h=im.width//n,im.height; cols=cols or n; rows=-(-n//cols); S=Image.new("RGBA",(w*cols,h*rows))
    for i in range(n): S.paste(im.crop((i*w,0,i*w+w,h)),(i%cols*w,i//cols*h))
    names=[[str(r*cols+c+first) if r*cols+c<n else None for c in range(cols)] for r in range(rows)]
    save(S,out,p+".png"); dump({"frameGrid":{"size":[w,h],"dimensions":[cols,rows],"names":names}},out,p+".frames"); return w,h
def circle(r,n=10): return [[round(r*math.cos(2*math.pi*i/n)),round(r*math.sin(2*math.pi*i/n))] for i in range(n)]
def turret(kind):
    """gun house seen from the side; the pivot is the middle of the 136x48 picture"""
    s=Ship(136,48,MIXED,{"pulse":2,"plasma":3,"lance":4,"arc":5}[kind]); c,cy=68,24
    if kind=="pulse":
        for y in(6,15,28,37): s.rect(76,y,52,6,4,"hull",bevel=2,h=3); s.rect(116,y-1,13,8,7,"mid",c=1,bevel=2,h=2); s.bar(119,y+2,8,2,(120,226,255))
        s.rect(70,8,18,33,8,"dark",c=4,bevel=4,h=5); a=(120,226,255)
    elif kind=="plasma":
        s.rect(74,14,48,20,5,"mid",c=3,bevel=6,h=8); s.rect(116,10,12,28,9,"dark",c=4,bevel=4,h=5); a=(255,200,90)
        for x in(84,94,104): s.rect(x,11,5,26,12,"gold",c=2,bevel=2,h=3); s.bar(x+6,16,2,16,a)
        s.bar(124,16,4,16,a)
    elif kind=="lance":
        a=(150,240,255)
        for y in(9,33): s.plate([(66,y),(132,y+(2 if y<20 else 1)),(132,y+(5 if y<20 else 4)),(66,y+7)],7,"hull",bevel=3,h=4,seams=(16,9)); s.rect(74,y+2,50,1,12,"gold",bevel=1,h=1)
        s.rect(70,18,50,12,2,"dark",bevel=4,h=4); s.bar(78,22,50,4,a)
        for x in(86,98,110): s.rect(x,17,4,14,6,"gold",bevel=2,h=2)
    else:
        a=(214,140,255); s.rect(74,20,44,8,3,"dark",bevel=3,h=4)
        for i,x in enumerate((80,90,100,110)): r=13-i*2; s.rect(x,cy-r,5,r*2,8,"gold",c=2,bevel=2,h=3); s.bar(x+6,cy-2,3,4,a)
        s.plate(s.mask([(x,y-s.oy) for x,y in [(122+7*math.cos(t),24+7*math.sin(t)) for t in np.linspace(0,6.28,12)]]),6,"mid",bevel=4,h=5); s.bar(120,22,5,5,a)
    s.plate([(44,14),(54,6),(80,5),(90,14),(90,34),(80,43),(54,42),(44,33)],14,"hull",bevel=5,h=7,seams=(20,14)); s.plate([(50,20),(62,16),(74,20),(74,28),(62,32),(50,28)],19,"dark",bevel=2,h=3); s.bar(56,22,12,4,a); s.rect(46,10,40,3,19,"gold",bevel=1,h=1)
    return s.render()[0]
def missile(a,big=False):
    s=Ship(44,16,MIXED,1); s.plate([(8,4),(32,4),(41,8),(32,12),(8,12)],6,"hull",bevel=3,h=5); s.rect(20,3,4,10,8,"gold",bevel=1,h=1); s.plate([(4,1),(12,1),(17,5),(8,5)],4,"mid",bevel=1,h=2); s.plate([(4,15),(12,15),(17,11),(8,11)],4,"mid",bevel=1,h=2); s.bar(34,6,4,4,a); s.bar(5,6,4,4,a)
    return s.render()[0]
def icon(name):
    I=Image.new("RGBA",(32,32)); C=lambda im,f=None: I.alpha_composite(im.resize(f,Image.NEAREST) if f else im,((32-(f or im.size)[0])//2,(32-(f or im.size)[1])//2))
    fr=lambda im,n,i: im.crop((im.width//n*i,0,im.width//n*(i+1),im.height)); r=lambda im: im.rotate(45,expand=True,resample=0)
    if name=="pulse":
        b=fx.bolt(26,8,BLUE,1); [I.alpha_composite(r(b),q) for q in((0,0),(9,0),(0,9),(9,9))]
    elif name=="plasma": C(fx.glowball(28,GOLD,1))
    elif name=="lance": C(r(fx.beam(36,12,BLUE,1)).crop((1,1,33,33)))
    elif name=="arc": C(r(fx.arc(38,16,VIOL,1)).crop((3,3,35,35)))
    elif name=="swarm":
        m=r(missile((255,150,90)).resize((26,9),Image.NEAREST)); [I.alpha_composite(m,q) for q in((-0,0),(7,7))]
    elif name=="nova": C(fr(fx.ringfx(32,10,VIOL),10,5))
    elif name=="hull":
        s=Ship(32,32,MIXED,1); s.plate([(4,5),(16,2),(27,5),(27,18),(16,29),(4,18)],6,"hull",bevel=4,h=6,seams=(9,8)); s.plate([(14,3),(17,3),(17,27),(14,27)],9,"gold",bevel=1,h=1); C(s.render()[0])
    elif name=="shield": C(fr(fx.boom(32,10,BLUE,3,sparks=0),10,5))
    else: C(r(fx.bolt(34,14,BLUE,1)).crop((1,1,33,33)))
    return I
def warn():
    a=np.zeros((6,6144,4),np.uint8); x=np.arange(6144); a[2:4,:]=(255,90,64,150); a[:,(x%48<20)]=(255,120,90,200); a[2:4,3072:]=(255,200,180,220); return Image.fromarray(a)
def run(out):
    fr,li=fleet.cached("frigate"); save(fr,out,V+"frigate.png"); save(li,out,V+"frigatelit.png")
    for k in("pulse","plasma","lance","arc"): save(turret(k),out,V+"gun_%s.png"%k)
    for k,p in(("pulse",BLUE),("plasma",GOLD),("lance",BLUE),("arc",VIOL)): sheet(fx.flash(96,64,p),4,out,V+"flash_"+k,first=1)
    sheet(fx.beam(256,40,BLUE,4),4,out,V+"beam",cols=1,first=1); sheet(fx.beam(256,40,GOLD,4,5),4,out,V+"beamwide",cols=1,first=1)
    n=4; E=Image.new("RGBA",(112*n,72)); parts=[fx.bolt(w,h,BLUE,n,seed=i+2,head=.86,wob=.5) for i,(w,h) in enumerate(((84,20),(110,26),(84,20)))]
    for i in range(n):
        for (w,h),b,cy in zip(((84,20),(110,26),(84,20)),parts,(16,36,56)): E.alpha_composite(b.crop((i*w,0,i*w+w,h)),(i*112+112-w,cy-h//2))
    sheet(E,n,out,V+"engine",first=1)
    # hexagon shield
    w,h=520,220; yy,xx=np.mgrid[0:h,0:w].astype(float); r=np.hypot((xx-w/2+.5)/(w/2-3),(yy-h/2+.5)/(h/2-3)); sz=13.; qx=(xx*3**.5/3-yy/3)/sz; ry=yy*2/3/sz; cz=-qx-ry; a,b,c=np.round(qx),np.round(ry),np.round(cz); da,db,dc=abs(a-qx),abs(b-ry),abs(c-cz)
    a=np.where((da>db)&(da>dc),-b-c,a); b=np.where((db>da)&(db>dc),-a-c,b); u,v=qx-a,ry-b; hexd=np.maximum.reduce([abs(u-v),abs(2*v+u),abs(2*u+v)]); line=hexd>.86; rng=np.random.default_rng(2); cell=rng.random((200,200))[(a.astype(int)%200),(b.astype(int)%200)]
    fs=[]
    for i,am in enumerate((.8,.6,.35,.15)):
        rim=np.clip((r-.5)/.5,0,1)**2; al=rim*150+line*rim*150+(cell>.8-.1*i)*rim*70; al=np.where(r>.975,255,al)*am*(r<=1); o=np.zeros((h,w,4),np.uint8); o[...,:3]=np.where((line|(r>.975))[...,None],(190,244,255),(70,170,250)); o[...,3]=al.clip(0,255); fs.append(o)
    sheet(fx.strip(fs),4,out,V+"shield",cols=1,first=1)
    # projectiles
    S={"bolt":lambda:(fx.bolt(64,16,BLUE),4),"bolt2":lambda:(fx.bolt(88,22,BLUE,seed=8),4),"plasma":lambda:(fx.glowball(64,GOLD),4),"ember":lambda:(fx.glowball(22,GOLD,4,3),4),"arc":lambda:(fx.arc(256,56,VIOL,4),4),"torpedo":lambda:(fx.glowball(48,VIOL,4,5),4),
       "starshell":lambda:(fx.bolt(120,40,BLUE,seed=21,head=.8),4),"warnline":lambda:(warn(),2),"spinal":lambda:(fx.beam(3072,96,RED,1,7),1),
       "redbolt":lambda:(fx.bolt(52,16,RED,seed=4),4),"heavybolt":lambda:(fx.glowball(44,FIRE,4,6),4),"spark":lambda:(fx.boom(64,6,BLUE,11,sparks=12,smoke=False),6),"redspark":lambda:(fx.boom(64,6,RED,12,sparks=12,smoke=False),6),"archit":lambda:(fx.boom(88,6,VIOL,13,sparks=16,smoke=False),6),
       "lancehit":lambda:(fx.boom(80,5,BLUE,14,ring=False,sparks=22,smoke=False),5),"boom":lambda:(fx.boom(192,10,FIRE,1),10),"plasmablast":lambda:(fx.boom(224,10,GOLD,2),10),"bigboom":lambda:(fx.boom(480,12,FIRE,6,sparks=60),12),"novablast":lambda:(fx.ringfx(640,12,VIOL,3),12),"novapull":lambda:(fx.ringfx(512,20,VIOL,9),20)}
    size={}
    for k,f in S.items():
        im,c=f()
        if k=="novapull": im=im.crop((0,0,512*6,512)); c=6
        size[k]=(*sheet(im,c,out,P+k,cols=1 if k=="warnline" else 4 if c*im.height>2000 else None),c)
    for k,c in(("missile",(255,170,100)),("missile2",(120,226,255)),("redmissile",(255,80,60))):
        im=missile(c)
        if k[0]=="r": q=np.array(im); q[...,:3]=(q[...,:3]*[.9,.5,.5]).astype("uint8"); im=Image.fromarray(q)
        size[k]=(*sheet(im,1,out,P+k),1)
    m=Image.new("RGBA",(20,20)); d=ImageDraw.Draw(m); d.rounded_rectangle([1,1,18,18],4,fill=(40,120,70,255),outline=(160,255,190,255)); d.rectangle([9,5,10,14],fill=(220,255,230,255)); d.rectangle([5,9,14,10],fill=(220,255,230,255)); size["repair"]=(*sheet(m,1,out,P+"repair"),1)
    def proj(name,img,cyc,**k):
        w,h,n=size[img]; dump({"projectileName":"sfl"+name,"image":img+".png","animationCycle":cyc,"frameNumber":n,"physics":"laser","flippable":False,"bounces":0,"piercing":False,"fullbright":True,"damageType":"IgnoresDef","damageKind":"plasma","supportsProcessing":True,**k},out,P+name+".projectile")
    snd=lambda *f,**k:{"time":0,"repeat":False,"action":"sound","options":["/sfx/"+x for x in f]}
    reap=lambda t,f=0:[{"action":"projectile","type":"sfl"+t,"inheritDamageFactor":f,"angle":0}]; box=lambda a,b:[[-a,-b],[a,-b],[a,b],[-a,b]]
    L={"b":[50,130,190],"g":[190,130,50],"v":[140,70,200],"r":[170,50,35],"f":[210,120,50]}
    fly=dict(power=10,speed=150,timeToLive=2,pointLight=True); sm=dict(emitters=["rocketsmoke"],scripts=[P+"homing.lua"],scriptDelta=2,initialSpeed=34)
    fire=("gun/grenadeblast_fire1.ogg","gun/grenadeblast_fire2.ogg")
    proj("pulse","bolt",.2,damagePoly=box(24,6),actionOnReap=reap("spark"),lightColor=L["b"],**fly); proj("pulse2","bolt2",.2,**{**fly,"piercing":True,"damagePoly":box(34,8),"actionOnReap":reap("spark"),"actionOnHit":reap("spark"),"lightColor":L["b"]})
    proj("shipbolt","bolt",.2,damagePoly=box(24,6),actionOnReap=reap("spark"),lightColor=L["b"],**fly)
    proj("plasma","plasma",.25,damagePoly=circle(22),lightColor=L["g"],scripts=[P+"plasma.lua"],**{**fly,"power":1,"timeToLive":2.4}); proj("ember","ember",.25,damagePoly=circle(9),lightColor=L["g"],actionOnReap=reap("spark"),rotationRate=5,**{**fly,**sm,"emitters":[],"timeToLive":2.5})
    proj("swarm","missile",1,damagePoly=box(18,6),lightColor=L["f"],rotationRate=8,actionOnReap=reap("boom"),**{**fly,**sm,"speed":125,"timeToLive":4}); proj("swarm2","missile2",1,damagePoly=box(18,6),lightColor=L["b"],rotationRate=10,actionOnReap=reap("plasmablast",.4),**{**fly,**sm,"speed":145,"timeToLive":4})
    proj("torpedo","torpedo",.2,damagePoly=circle(16),lightColor=L["v"],scripts=[P+"torpedo.lua"],scriptDelta=1,**{**fly,"power":1,"speed":85,"timeToLive":3})
    en=dict(scripts=[P+"enemybolt.lua"],scriptDelta=6)
    proj("redbolt","redbolt",.2,damagePoly=box(20,5),lightColor=L["r"],actionOnReap=reap("redspark"),**{**fly,**en,"timeToLive":3}); proj("heavybolt","heavybolt",.25,damagePoly=circle(15),lightColor=L["f"],actionOnReap=reap("boom"),**{**fly,**en,"timeToLive":4})
    proj("starshell","starshell",.25,damagePoly=circle(26),lightColor=L["b"],actionOnReap=reap("bigboom"),**{**fly,"timeToLive":5})
    proj("warnline","warnline",.3,timeToLive=2.4,speed=0,power=0,damagePoly=[],lightColor=L["r"],pointLight=False); proj("spinal","spinal",.16,timeToLive=.9,speed=0,power=1700,piercing=True,damageRepeatTimeout=5,damagePoly=box(1536,30),lightColor=L["r"],pointLight=True)
    proj("redmissile","redmissile",1,damagePoly=box(18,6),lightColor=L["r"],rotationRate=1.9,actionOnReap=reap("boom"),**{**fly,**sm,"scripts":[P+"homing.lua",P+"enemybolt.lua"][:1],"speed":60,"timeToLive":6})
    still=dict(speed=0,power=0,piercing=True,animationLoops=False,pointLight=True,onlyHitTerrain=False,damageRepeatTimeout=5)
    def blast(name,img,t,poly,light,s=None,**k): proj(name,img,t,timeToLive=t,damagePoly=poly,lightColor=light,**{**still,**({"periodicActions":[snd(*s)]} if s else {}),**k})
    blast("spark","spark",.22,[],L["b"]); blast("redspark","redspark",.22,[],L["r"]); blast("archit","archit",.26,circle(26),L["v"]); blast("lancehit","lancehit",.18,circle(22),L["b"]); blast("boom","boom",.5,circle(56),L["f"],fire); blast("plasmablast","plasmablast",.55,circle(92),L["g"],fire)
    blast("bigboom","bigboom",1.1,[],L["f"],fire); blast("mineblast","boom",.45,circle(90),L["f"],fire); blast("novablast","novablast",.9,circle(290,16),L["v"],("gun/omnicannon_shot3.ogg",)); blast("novapull","novapull",.9,[],L["v"],None,scripts=[P+"novapull.lua"],scriptDelta=1)
    blast("arc","arc",.13,[],L["v"])
    proj("repair","repair",1,**{"physics":"mechbattery","bounces":-1,"lightColor":[30,90,50],"speed":3,"power":0,"damagePoly":[],"onlyHitTerrain":True,"timeToLive":18,"scripts":[P+"repair.lua"],"scriptDelta":4,"heal":.09,"damageTeam":{"type":"ghostly"}})
    # vehicle animation
    tag=lambda i:{"body":{"idle":{"properties":{"image":i}}}}; full=lambda z,g,**k:{"zLevel":z,"transformationGroups":g,"fullbright":True,**k}; G=[9.5,3.6]; G2=[1.5,-6.4]
    parts={"seat":{"properties":{"zLevel":-1,"transformationGroups":["tilt"],"seatPosition":[-3,4]}},
      "engine":{"properties":full(1,["flame","tilt"],offset=[-29.2,-.35]),"partStates":{"engine":{"on":{"properties":{"image":"engine.png:<frame>"}}}}},
      "gun2":{"properties":full(2,["gun2","tilt"],offset=G2),"partStates":tag("gun_<gun>.png")},"hull":{"properties":full(3,["tilt"]),"partStates":tag("frigate.png<hurt>")},"hulllit":{"properties":full(4,["tilt"]),"partStates":tag("frigatelit.png")},"gun":{"properties":full(5,["gun","tilt"],offset=G),"partStates":tag("gun_<gun>.png")},
      "shield":{"properties":full(9,["tilt"]),"partStates":{"shield":{k:{"properties":{"image":"shield.png:<frame>"}} for k in("hit","hold")}}}}
    for i,(g,o) in enumerate((("gun",G),("gun2",G2)),1): parts["flash%d"%i]={"properties":full(7,[g,"tilt"],offset=[o[0]+13.4,o[1]]),"partStates":{"flash%d"%i:{"fire":{"properties":{"image":"flash_<gun>.png:<frame>"}}}}}
    bs=lambda:{"beam":{"on":{"properties":{"image":"beam.png:<frame><cut>"}},"wide":{"properties":{"image":"beamwide.png:<frame><cut>"}}}}
    for i in range(1,5): parts["beam%d"%i]={"properties":full(6,["gun","tilt"],offset=[G[0]+5.5+32*i-16,G[1]]),"partStates":bs()}
    parts["beamtip"]={"properties":full(6,["beamtip","gun","tilt"],offset=[G[0]+5.5,G[1]]),"partStates":bs()}
    loop=lambda n,c:{"frames":n,"cycle":c,"mode":"loop"}; end=lambda n,c,t="off":{"frames":n,"cycle":c,"mode":"transition","transition":t}
    A={"animatedParts":{"stateTypes":{"body":{"default":"idle","states":{"idle":{}}},"engine":{"default":"off","states":{"off":{},"on":loop(4,.2)}},"beam":{"default":"off","states":{"off":{},"on":loop(4,.16),"wide":loop(4,.12)}},"shield":{"default":"off","states":{"off":{},"hit":end(4,.32),"hold":loop(2,.3)}},"flash1":{"default":"off","states":{"off":{},"fire":end(4,.12)}},"flash2":{"default":"off","states":{"off":{},"fire":end(4,.12)}}},"parts":parts},
      "globalTagDefaults":{"hurt":"","gun":"pulse"},"partTagDefaults":{k:{"cut":""} for k in("beam1","beam2","beam3","beam4","beamtip")},"transformationGroups":{**{k:{"interpolated":True} for k in("tilt","gun","gun2","flame")},"beamtip":{"interpolated":False}},
      "particleEmitters":{"smoke":{"active":False,"emissionRate":18,"transformationGroups":["tilt"],"offsetRegion":[-18,-4,14,4],"particles":[{"particle":"burningvehiclesmokefront"}]},"fire":{"active":False,"emissionRate":14,"transformationGroups":["tilt"],"offsetRegion":[-18,-4,14,4],"particles":[{"particle":"burningvehicleflamesfront"}]},"trail":{"active":False,"emissionRate":80,"transformationGroups":["tilt"],"offsetRegion":[-28,-3,-22,3],"particles":[{"particle":"boosterblue"}]}},
      "lights":{"engine":{"active":False,"position":[-24,0],"transformationGroups":["tilt"],"color":[70,150,200]},"bow":{"active":True,"position":[20,0],"transformationGroups":["tilt"],"color":[120,130,140]}},
      "sounds":{"pulse":["/sfx/gun/plasma_ar1.ogg","/sfx/gun/plasma_ar2.ogg","/sfx/gun/plasma_ar3.ogg"],"plasma":["/sfx/gun/omnicannon_shot3.ogg"],"arc":["/sfx/gun/plasma_mp1.ogg","/sfx/gun/plasma_mp2.ogg"],"lance":["/sfx/tech/mech_jetpack_loop2.ogg"],"torpedo":["/sfx/gun/omnicannon_shot2.ogg"],"switch":["/sfx/interface/ship_confirm2.ogg"],"missile":["/sfx/gun/omnicannon_shot1.ogg","/sfx/gun/omnicannon_shot2.ogg"],
        "dash":["/sfx/tech/mech_jetpack_thrust1.ogg","/sfx/tech/mech_jetpack_thrust2.ogg"],"shieldhit":["/sfx/melee/shield_block_ice.ogg"],"shieldbreak":["/sfx/melee/shield_break_ice.ogg"],"alarm":["/sfx/interface/mech_energy_low.ogg"],"hurt":["/sfx/tech/hoverbike_crash1.ogg","/sfx/tech/hoverbike_crash2.ogg"],"ability":["/sfx/interface/ship_confirm2.ogg"],"explode":["/sfx/tech/mech_explosion.ogg"],"engine":["/sfx/tech/mech_jetpack_loop2.ogg"]}}
    dump(A,out,V+"frigate.animation")
    dump({"name":"sflfrigate","script":"frigate.lua","animation":"frigate.animation","boundBox":[-28,-9,28,9],"slaveControlTimeout":.5,"slaveControlHeartbeat":.05,"receiveExtraControls":True,"canBeHit":True,"persistent":False,
      "movementSettings":{"collisionPoly":[[-24,-4],[-24,4],[-17,5.4],[10,4.2],[26,.2],[26,-1.4],[8,-5.5],[-17,-5]],"mass":10,"gravityEnabled":False,"airFriction":0,"bounceFactor":.4,"stopOnFirstBounce":False,"ignorePlatformCollision":True,"maxMovementPerStep":.8},
      "loungePositions":{"seat":{"part":"seat","partAnchor":"seatPosition","orientation":"sit","cameraFocus":True,"exitBottomOffset":[0,0],"statusEffects":["sflpilot"]}},
      "shieldDelay":3.5,"force":900,"dashSpeed":140,"dashTime":.28,"gunOffset":G,"gun2Offset":G2,"bowOffset":[25,-.8]},out,V+"frigate.vehicle")
    T=json.load(open(out+"/scripts/sfl/arms.config"))["order"]
    for k in T: save(icon(k),out,"/interface/sfl/arms/%s.png"%k)
if __name__=="__main__":
    import shutil; o="/tmp/armsout"; shutil.copytree("/home/user/story/src/scripts/sfl",o+"/scripts/sfl",dirs_exist_ok=True); run(o); bg=Image.new("RGBA",(1500,900),(14,15,30,255)); fr=Image.open(o+V+"frigate.png")
    y=0
    for i,k in enumerate(("pulse","plasma","lance","arc")):
        x0,y0=40+(i%2)*720,30+(i//2)*230; g=Image.open(o+V+"gun_%s.png"%k); bg.alpha_composite(g,(x0+220+12-68,y0+75+51-24)); bg.alpha_composite(fr,(x0,y0)); bg.alpha_composite(g,(x0+220+76-68,y0+75-29-24)); bg.alpha_composite(Image.open(o+V+"flash_%s.png"%k).crop((0,0,96,64)),(x0+220+76+60,y0+75-29-32))
    E=Image.open(o+V+"engine.png").crop((0,0,112,72)); bg.alpha_composite(E,(40+220-234-56,30+75+3-36)); sh=Image.open(o+V+"shield.png").crop((0,0,520,220)); bg.alpha_composite(sh,(720,480)); bg.alpha_composite(fr,(760,515))
    for i,k in enumerate(("pulse","plasma","lance","arc","swarm","nova","hull","shield","engine")): bg.alpha_composite(Image.open(o+"/interface/sfl/arms/%s.png"%k).resize((64,64),0),(20+i*72,500))
    for i,k in enumerate(("missile","missile2","redmissile","bolt2","redbolt")): bg.alpha_composite(Image.open(o+P+k+".png"),(20,590+i*28))
    bg.save("/tmp/arms.png")
