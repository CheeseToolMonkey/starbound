"""Chapter 1 machines: the plow, turrets, bell sentinels, the siege walker; plus the chalk tile and shells."""
import json,os
import numpy as np
from PIL import Image,ImageDraw
from art import hull,shrink
V="/home/user/osb/run/assets/packed"; OL=(20,16,22,255)
def beast(out,dump,n,name,img,hp,script,frames=None,states=None,sounds=None,col=None,touch=None,bar="Default",cfg=None,emit=None,lit=None):
    D="/monsters/sfl/"; w,h=img.width/8,img.height/8
    if frames:
        dump({"frameGrid":{"size":[img.width//len(frames),img.height],"dimensions":[len(frames),1],"names":[frames]}},out,D+n+".frames"); w/=len(frames)
    img.save(out+D+n+".png")
    st=states or {"idle":None}
    ps={s:{"properties":{"image":D+n+".png"+(":"+f if f else "")}} for s,f in st.items()}
    dump({"globalTagDefaults":{"flash":""},"animatedParts":{"stateTypes":{"body":{"default":list(st)[0],"states":{s:{} for s in st}}},"parts":{"body":{"properties":{"centered":True,"zLevel":0,"transformationGroups":["body"],**({"fullbright":True} if lit else {})},"partStates":{"body":ps}}}},
      "transformationGroups":{"body":{"interpolated":True}},"particleEmitters":emit or {},"sounds":sounds or {}},out,D+n+".animation")
    dump({"name":"sfl"+n+"body","category":"sfl"+n,"type":"body","frames":{"body":n+".png"}},out,D+n+"body.monsterpart")
    s=lambda v:{"baseValue":v}; c=col or [[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]]
    dump({"type":"sfl"+n,"shortdescription":name,"description":name,"categories":["sfl"+n],"parts":["body"],"animation":n+".animation","dropPools":[],"reversed":n in("walker","walkerleg","turret"),"baseParameters":{"scripts":["/monsters/sfl/"+script,"/scripts/sfl/scale.lua"],"scriptDelta":2,"bar":bar,**(cfg or {}),
      "metaBoundBox":[-w/2,-h/2,w/2,h/2],"scale":1.0,"bodyMaterialKind":"robotic","knockoutTime":.05,"knockoutEffect":"","deathParticles":"","knockoutAnimationStates":{},"healthLevelFunction":"sflflat","powerLevelFunction":"sflflat",
      "movementSettings":{"collisionPoly":c,"mass":50,"gravityEnabled":False,"collisionEnabled":False,"flySpeed":20,"airForce":200},"touchDamage":touch or {"poly":[],"damage":0,"teamType":"enemy","damageSourceKind":"default","statusEffects":[]},
      "statusSettings":{"statusProperties":{"targetMaterialKind":"robotic"},"appliesEnvironmentStatusEffects":False,"appliesWeatherStatusEffects":False,"minimumLiquidStatusEffectPercentage":1,"primaryScriptSources":["/stats/sfl/ship_primary.lua"],"primaryScriptDelta":2,
        "stats":{"maxHealth":s(hp),"protection":s(0),"healthRegen":s(0),"powerMultiplier":s(1)},"resources":{"stunned":{"deltaValue":-1,"initialValue":0},"health":{"maxStat":"maxHealth","deltaStat":"healthRegen","defaultPercentage":100}}},
      "mouthOffset":[0,0],"feetOffset":[0,-h/2],"capturable":False}},out,D+n+".monstertype")
def plates(d,x,y,w,h,c,step=16):
    d.rectangle([x,y,x+w-1,y+h-1],fill=c+(255,),outline=OL)
    hi=tuple(min(255,int(v*1.3)) for v in c)+(255,); lo=tuple(int(v*.68) for v in c)+(255,)
    d.line([x+1,y+1,x+w-2,y+1],fill=hi); d.line([x+1,y+h-2,x+w-2,y+h-2],fill=lo)
    for i in range(x+step,x+w-3,step): d.line([i,y+2,i,y+h-3],fill=lo); d.line([i+1,y+2,i+1,y+h-3],fill=hi)
    for i in range(x+4,x+w-4,step): d.point((i,y+4),fill=hi); d.point((i,y+h-5),fill=lo)
def plow():
    I=Image.new("RGBA",(400,200)); d=ImageDraw.Draw(I)
    b=shrink(hull("apex/apexT8",(150,120,70),(190,90,40),seed=3)[0],.62); I.alpha_composite(b.resize((int(b.width*min(1,300/b.width)),int(b.height*min(1,300/b.width))),0),(10,20))
    plates(d,30,96,270,40,(150,118,66)); plates(d,60,70,90,28,(122,98,60)); plates(d,170,58,60,40,(136,106,62)); d.rectangle([178,64,222,80],fill=(255,170,80,255),outline=OL)
    # tracks
    d.rounded_rectangle([14,136,316,196],28,fill=(44,42,50,255),outline=OL,width=3); d.rounded_rectangle([26,146,304,186],20,fill=(70,66,74,255),outline=OL,width=2)
    for x in range(40,300,38): d.ellipse([x,150,x+30,182],fill=(104,98,104,255),outline=OL,width=2); d.ellipse([x+10,160,x+20,172],fill=(50,46,54,255))
    for x in range(20,310,10): d.line([x,137,x+4,141],fill=(90,86,94,255)); d.line([x,192,x+4,195],fill=(90,86,94,255))
    # drill
    d.polygon([(300,70),(330,60),(396,122),(330,186),(300,176)],fill=(118,114,124,255),outline=OL)
    for i in range(6):
        x=306+i*14; t=int(62+max(0,(x-330))*.92); u=int(184-max(0,(x-330))*.96); d.line([x,t,x+12,u],fill=(190,186,196,255),width=3); d.line([x+4,t,x+16,u],fill=(66,62,72,255),width=2)
    for y in range(74,130,14): d.line([292,y,302,y+7],fill=(230,180,50,255),width=3)
    return I
def turret():
    I=Image.new("RGBA",(192,56))
    for i in(0,1):
        d=ImageDraw.Draw(I); x=i*96; plates(d,x+26,34,44,21,(110,60,56)); d.ellipse([x+28,14,x+68,44],fill=(140,66,56,255) if not i else (60,50,54,255),outline=OL,width=2)
        if not i: d.polygon([(x+30,26),(x+2,12),(x+4,6),(x+36,18)],fill=(84,80,92,255),outline=OL); d.ellipse([x+42,22,x+52,32],fill=(255,150,80,255))
        else: d.polygon([(x+30,34),(x+4,48),(x+8,53),(x+38,40)],fill=(60,56,64,255),outline=OL)
    return I
def sentinel():
    I=Image.new("RGBA",(48*2,56))
    for i in(0,1):
        d=ImageDraw.Draw(I); x=i*48; d.polygon([(x+24,2),(x+42,20),(x+36,46),(x+24,54),(x+12,46),(x+6,20)],fill=(44,50,60,255),outline=OL); d.polygon([(x+24,8),(x+36,22),(x+24,46),(x+12,22)],fill=(66,76,88,255),outline=(28,34,44,255)); c=(255,214,60,255) if i else (110,230,220,255); d.ellipse([x+17,18,x+30,31],fill=c); d.ellipse([x+21,22,x+26,27],fill=(255,255,240,255)); d.line([x+10,24,x+3,34],fill=c,width=2); d.line([x+38,24,x+45,34],fill=c,width=2); d.line([x+24,36,x+24,48],fill=c)
    return I
def walker_parts():
    B=Image.new("RGBA",(300*2,170)); src=shrink(hull("apex/apexT5",(120,104,108),(190,44,36),seed=9)[0],.62); s=min(1,250/src.width); src=src.resize((int(src.width*s),int(src.height*s)),0)
    for i in(0,1):
        q=Image.new("RGBA",(300,170)); d=ImageDraw.Draw(q); q.alpha_composite(src,(24,34)); plates(d,40,78,200,44,(118,98,102)); plates(d,60,56,150,26,(140,60,54)); plates(d,190,44,64,58,(104,90,96))
        d.rectangle([4,86,70,96],fill=(70,64,72,255),outline=OL); d.rectangle([0,82,14,100],fill=(92,84,92,255),outline=OL)
        d.rectangle([24,104,64,109],fill=(60,54,62,255),outline=OL)
        if i==0: plates(d,18,50,42,34,(150,60,52)); d.rectangle([24,60,52,64],fill=(255,190,90,255))
        else: d.rectangle([18,50,60,84],fill=(30,20,24,255),outline=OL); d.ellipse([26,54,54,80],fill=(230,60,40,255),outline=(255,200,160,255)); d.ellipse([34,61,45,72],fill=(255,240,200,255))
        for x in range(80,200,20): d.rectangle([x,64,x+8,70],fill=(255,200,110,255) if (x//20)%3 else (50,40,44,255))
        d.rectangle([100,120,130,134],fill=(74,66,74,255),outline=OL); d.rectangle([180,120,210,134],fill=(74,66,74,255),outline=OL)
        B.paste(q,(i*300,0))
    L=Image.new("RGBA",(96*2,150))
    for i in(0,1):
        q=Image.new("RGBA",(96,150)); d=ImageDraw.Draw(q); c=(112,96,102) if not i else (64,54,60)
        d.polygon([(38,4),(66,4),(30,74),(12,66)],fill=c+(255,),outline=OL); d.polygon([(12,60),(34,60),(52,132),(34,134)],fill=tuple(int(v*.85) for v in c)+(255,),outline=OL); d.ellipse([8,54,38,82],fill=(150,60,50,255) if not i else (70,40,40,255),outline=OL,width=2); d.ellipse([17,63,29,74],fill=(255,190,100,255) if not i else (30,24,28,255)); d.ellipse([36,0,70,24],fill=(80,72,80,255),outline=OL,width=2)
        d.polygon([(18,148),(74,148),(64,132),(28,132)],fill=(80,72,80,255),outline=OL); L.paste(q,(i*96,0))
    return B,L
def run(out,dump):
    from machines import plow,turret,sentinel,walker_parts
    snd=lambda **k:{a:([b] if isinstance(b,str) else b) for a,b in k.items()}
    beast(out,dump,"plow","赤环挖掘机“犁”",plow(),9000,"plow.lua",sounds=snd(engine="/sfx/objects/drillmachine.ogg",roar="/sfx/tech/mech_servo_step3.ogg"),touch={"poly":[[13,-12],[24,-3],[24,0],[13,9]],"damage":45,"teamType":"enemy","damageSourceKind":"default","statusEffects":[],"knockback":60},bar="None",cfg={"boss":False})
    beast(out,dump,"turret","赤环火炮",turret(),900,"turret.lua",frames=["on","off"],states={"on":"on","off":"off"},sounds=snd(fire="/sfx/gun/omnicannon_shot3.ogg"))
    beast(out,dump,"sentinel","守钟者",sentinel(),330,"sentinel.lua",frames=["calm","angry"],states={"calm":"calm","angry":"angry"},sounds=snd(fire="/sfx/gun/plasma_ar2.ogg",hum="/sfx/objects/birdgong2_ring.ogg"),lit=True)
    B,L=walker_parts()
    beast(out,dump,"walker","攻城步行机“破门者”",B,1500,"walker.lua",frames=["shut","open"],states={"shut":"shut","open":"open"},sounds=snd(cannon="/sfx/gun/omnicannon_shot3.ogg",mg="/sfx/gun/ar2.ogg",crash="/sfx/objects/rock_crumble2.ogg",step=["/sfx/tech/mech_step2.ogg","/sfx/tech/mech_step3.ogg"]),bar="Special",col=[[-14,-5],[14,-5],[14,6],[-14,6]],cfg={"boss":True})
    beast(out,dump,"walkerleg","破门者的腿",L,520,"walkerleg.lua",frames=["on","off"],states={"on":"on","off":"off"},col=[[-4,-9],[4,-9],[4,8],[-4,8]])
    Q="/projectiles/sfl/"; q=Image.new("RGBA",(20,14)); d=ImageDraw.Draw(q); d.ellipse([0,1,19,12],fill=(90,60,50,255),outline=OL); d.ellipse([10,3,18,10],fill=(255,170,90,255)); q.save(out+Q+"sflshell.png"); dump({"frameGrid":{"size":[20,14],"dimensions":[1,1],"names":[["0"]]}},out,Q+"sflshell.frames")
    dump({"projectileName":"sflshell","image":"sflshell.png","animationCycle":1,"frameNumber":1,"physics":"grenade","movementSettings":{"stickyCollision":True,"gravityMultiplier":.55},"bounces":0,"speed":45,"power":0,"timeToLive":8,"lightColor":[180,90,40],"damageKind":"default","damagePoly":[[-9,-5],[9,-5],[9,5],[-9,5]],"damageTeam":{"type":"enemy","team":2},
      "actionOnReap":[{"action":"projectile","type":"sflfootboom","inheritDamageFactor":0,"config":{"power":26,"damageTeam":{"type":"enemy","team":2}}},{"action":"explosion","foregroundRadius":3,"backgroundRadius":0,"explosiveDamageAmount":6,"delaySteps":1}]},out,Q+"sflshell.projectile")
    w=Image.new("RGBA",(16,56)); d=ImageDraw.Draw(w); d.polygon([(15,28),(2,54),(6,28),(2,1)],fill=(255,214,120,220)); d.line([14,28,5,50],fill=(255,255,230,255)); d.line([14,28,5,5],fill=(255,255,230,255)); w.save(out+Q+"sflwave.png"); dump({"frameGrid":{"size":[16,56],"dimensions":[1,1],"names":[["0"]]}},out,Q+"sflwave.frames")
    dump({"projectileName":"sflwave","image":"sflwave.png","animationCycle":1,"frameNumber":1,"physics":"laser","speed":26,"power":14,"timeToLive":1.6,"piercing":True,"fullbright":True,"lightColor":[180,150,70],"damageKind":"default","damagePoly":[[-6,-26],[7,0],[-6,26]],"knockback":20,"damageRepeatTimeout":1},out,Q+"sflwave.projectile")
    # chalk sand: vanilla moondust shapes, bleached
    a=np.array(Image.open(V+"/tiles/materials/moondust.png").convert("RGBA")).astype(float); l=a[...,:3].mean(-1,keepdims=True); top=l[a[...,3]>0].max(); a[...,:3]=np.array([232,228,214])*(.42+.62*(l/top)); T="/tiles/sfl/"; os.makedirs(out+T,exist_ok=True)
    im=Image.fromarray(a.clip(0,255).astype("uint8"),"RGBA"); im.save(out+T+"sflchalk.png"); os.makedirs(out+"/items/sfl",exist_ok=True); im.crop((0,8,16,24)).save(out+"/items/sfl/sflchalkicon.png")
    dump({"materialId":63417,"materialName":"sflchalk","particleColor":[226,222,208,255],"itemDrop":"sflchalk","description":"灰垩的白沙，踩上去像踩在旧书页上。","shortdescription":"灰垩沙","footstepSound":"/sfx/blocks/footstep_sand.ogg","health":1,"category":"materials","renderTemplate":"/tiles/classicmaterialtemplate.config","renderParameters":{"texture":"sflchalk.png","variants":5,"lightTransparent":False,"occludesBelow":True,"multiColored":True,"zLevel":1771}},out,T+"sflchalk.material")
    dump({"itemName":"sflchalk","price":0,"category":"block","rarity":"Common","inventoryIcon":"sflchalkicon.png","description":"灰垩的白沙，踩上去像踩在旧书页上。","shortdescription":"灰垩沙","materialId":63417},out,"/items/sfl/sflchalk.matitem")
    # sandbags and the bell
    b=Image.new("RGBA",(24,16)); d=ImageDraw.Draw(b)
    for x,y in((0,8),(12,8),(6,1)): d.rounded_rectangle([x,y,x+11,y+7],3,fill=(196,186,160,255),outline=(60,54,46,255)); d.line([x+3,y+3,x+8,y+3],fill=(150,140,116,255))
    b.save(out+"/objects/sfl/sflsandbag.png")
    dump({"objectName":"sflsandbag","rarity":"Common","category":"decorative","price":5,"description":"沙袋。能挡子弹，挡不住炮弹。","shortdescription":"沙袋","race":"generic","inventoryIcon":"sflsandbag.png","health":25,"orientations":[{"image":"sflsandbag.png","imagePosition":[0,0],"spaces":[[x,y] for x in range(3) for y in range(2)],"anchors":["bottom"],"collision":"solid"}]},out,"/objects/sfl/sflsandbag.object")
    g=Image.new("RGBA",(240,250)); d=ImageDraw.Draw(g); d.polygon([(84,16),(156,16),(186,120),(214,220),(26,220),(54,120)],fill=(52,58,68,255),outline=OL); d.polygon([(92,22),(112,22),(84,214),(40,214),(66,122)],fill=(78,88,100,255)); d.rectangle([16,214,224,234],fill=(66,74,86,255),outline=OL); d.rectangle([100,2,140,18],fill=(66,74,86,255),outline=OL)
    for y,c in((60,(255,214,60)),(130,(255,214,60)),(196,(255,214,60))): 
        k=int((y-16)*.29); 
        for x in range(92-k,150+k,14): d.rectangle([x,y,x+7,y+4],fill=c+(255,)); d.rectangle([x+2,y+7,x+4,y+10],fill=(150,120,30,255))
    d.ellipse([106,216,134,246],fill=(110,230,220,255),outline=OL,width=2); g.save(out+"/objects/sfl/sflbell.png")
    dump({"objectName":"sflbell","rarity":"Common","printable":False,"category":"decorative","price":0,"description":"它没有绳子，也没有钟锤。","shortdescription":"先驱者的钟","race":"generic","inventoryIcon":"sflsandbag.png","unbreakable":True,"smashable":False,"lightColor":[120,110,60],"orientations":[{"image":"sflbell.png","imagePosition":[0,0],"spaces":[[x,0] for x in range(30)],"anchors":["background"],"renderLayer":"Object"}]},out,"/objects/sfl/sflbell.object")
if __name__=="__main__":
    S=Image.new("RGBA",(1240,620),(90,94,110,255)); B,L=walker_parts(); S.alpha_composite(plow(),(4,4)); S.alpha_composite(B,(420,4)); S.alpha_composite(L,(420,200)); S.alpha_composite(turret(),(640,200)); S.alpha_composite(sentinel(),(860,200)); S.alpha_composite(L.crop((0,0,96,150)),(100,400)); S.alpha_composite(L.crop((0,0,96,150)),(190,400)); S.alpha_composite(B.crop((0,0,300,170)),(20,280)); S.save("/tmp/big.png")
