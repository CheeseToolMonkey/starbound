import os,json
import numpy as np
from PIL import Image,ImageDraw
import chars
def npctypes(out,dump):
    D="/npcs/sfl/"
    def outfit(c): return {s:[{"name":n,"parameters":{"colorIndex":i}}] for s,(n,i) in c["wear"].items()}
    for k,c in chars.C.items():
        if k in("raider",): continue
        idn,_,_=chars.identity(c)
        dump({"type":"sfl"+k,"baseType":"base","persistent":True,"damageTeamType":"ghostly","damageTeam":0,"npcname":c["name"],"nametagColor":[255,210,120],"identity":idn,"dropPools":[],
          "scripts":["/npcs/sfl/story.lua"],"initialScriptDelta":3,"scriptConfig":{"mode":"stand"},"items":{"override":[[0,[outfit(c)]]]},
          "statusControllerSettings":{"stats":{"invulnerable":{"baseValue":1.0},"breathProtection":{"baseValue":1.0},"biomeradiationImmunity":{"baseValue":1.0},"biomecoldImmunity":{"baseValue":1.0},"biomeheatImmunity":{"baseValue":1.0}}}},out,D+"sfl"+k+".npctype")
    R=outfit(chars.C["redsoldier"]); A=outfit(chars.C["allysoldier"]); S=outfit(chars.C["sandman"])
    L={"default":{"default":["……"]}}
    def soldier(t,base,name,wear,weapons,hp,sp,team,lines,**k):
        w=dict(wear); w["primary"]=weapons
        dump({"type":t,"baseType":base,"scripts":["/npcs/bmain.lua","/npcs/sfl/advance.lua","/scripts/sfl/scale.lua"],"persistent":False,"npcname":name,"dropPools":k.get("drop",[]),"nametagColor":k.get("tag",[255,120,100]),"levelVariance":[0,0],
          "scriptConfig":{"behavior":k.get("behavior","hostileguard" if base=="hostile" else "guard"),"questGenerator":{"pools":[],"enableParticipation":False},"dialog":{x:{"default":{"default":lines}} for x in("attack","reattack")}|{x:{"default":{"default":["……"]}} for x in("killedTarget","lostTarget","outOfSight","cheerOn","cantReach")}},
          "items":{"override":[[0,[w]]]},"statusControllerSettings":{"stats":{"maxHealth":{"baseValue":hp},"powerMultiplier":{"baseValue":sp},"breathProtection":{"baseValue":1.0}}}},out,D+t+".npctype")
    RL=["以光环之名！","目标确认，开火！","别让他靠近黑匣子！","包抄左侧！","你不该在这里！"]
    soldier("sflredrifle","hostile","赤环步枪手",R,["npcassaultrifle","npcmachinepistol"],62,.55,2,RL,drop=["sflsoldier"])
    soldier("sflredblade","hostile","赤环突击兵",R,["npcbroadsword","npcshortsword"],85,.6,2,RL,drop=["sflsoldier"])
    soldier("sflredsniper","hostile","赤环狙击手",R,["npcsniperrifle"],50,.6,2,["别动。"],drop=["sflsoldier"])
    soldier("sflredheavy","hostile","赤环重装兵",R,["npcshotgun","npcrocketlauncher"],140,.55,2,RL,drop=["sflsoldier"])
    AL=["为了同盟！","守住这条线！","他们又上来了！","装弹，掩护我！"]
    soldier("sflallyrifle","friendlyguard","同盟步枪手",A,["npcassaultrifle"],160,.8,1,AL,tag=[120,200,255])
    soldier("sflsandguard","friendlyguard","砂民守卫",S,["npcspear","npcbow"],150,.8,1,["沙子记得你们！","井不会给你们一滴水！"],tag=[240,210,140])
    dump({"sflsoldier":[[0,{"pool":[{"weight":.6,"pool":"money"},{"weight":.25,"item":"bandage"},{"weight":.15,"item":["salve",1]}],"poolRounds":[[.45,0],[.55,1]]}]]},out,"/treasure/sfl.treasurepools")
def pose_sheet(c,poses,tool=None):
    S=Image.new("RGBA",(64*len(poses),64))
    for i,(bf,af,extra) in enumerate(poses):
        f=chars.figure(c,bf,af)
        if bf==(8,0):
            hd=f.crop((0,0,43,24)); ys=[y for y in range(24) if hd.crop((0,y,43,y+1)).getbbox()]; body=f.crop((0,24,43,43)); f=Image.new("RGBA",(43,43)); f.paste(body,(0,24)); f.alpha_composite(hd,(0,8))
        q=Image.new("RGBA",(64,64)); q.alpha_composite(f,(10,14)); 
        if extra: extra(ImageDraw.Draw(q),q)
        S.paste(q,(i*64,0))
    return S
def raider(out,dump,V):
    D="/monsters/sfl/"; gun=chars.V+"/items/active/weapons/ranged/unrand/"
    def rifle(ang=0,x=30,y=33):
        def f(d,q):
            g=Image.new("RGBA",(30,12)); e=ImageDraw.Draw(g); e.rectangle([1,3,24,7],fill=(64,68,82,255),outline=(20,20,28,255)); e.rectangle([24,4,29,5],fill=(30,32,40,255)); e.rectangle([4,7,8,11],fill=(44,46,58,255),outline=(20,20,28,255)); e.rectangle([12,1,18,3],fill=(180,50,40,255)); e.rectangle([14,5,21,5],fill=(255,120,80,255)); q.alpha_composite(g.rotate(ang,expand=False),(x,y))
        return f
    P=[((1,0),(3,6),rifle())]+[((i,1),(3,6),rifle(0,30,33-(i%2))) for i in range(1,9)]+[((3,3),(3,6),rifle(-10,30,32)),((8,0),(8,6),rifle(0,30,41)),((5,3),(2,3),None),((4,0),(1,3),None)]
    # idle walk1-8 jump duck hook slam
    import machines; machines.raider().save(out+D+"raider.png")
    dump({"frameGrid":{"size":[80,80],"dimensions":[len(P),1],"names":[["idle"]+["walk.%d"%i for i in range(1,9)]+["jump","duck","hook","slam"]]}},out,D+"raider.frames")
    machines.raidershield().save(out+D+"raidershield.png"); dump({"frameGrid":{"size":[24,64],"dimensions":[3,1],"names":[["on","hurt","off"]]}},out,D+"raidershield.frames")
    part=lambda im,z,grp,**k:{"properties":{"centered":True,"zLevel":z,"transformationGroups":grp,**k}}
    st=lambda *n:{x:({"frames":8,"cycle":.62,"mode":"loop"} if x=="walk" else {}) for x in n}
    names=("idle","walk","jump","duck","hook","slam")
    dump({"animatedParts":{"stateTypes":{"body":{"default":"idle","states":st(*names)},"shield":{"default":"on","states":{"on":{},"hurt":{},"off":{}}}},
        "parts":{"body":{**part(0,0,["body"]),"partStates":{"body":{n:{"properties":{"image":"/monsters/sfl/raider.png:"+(n+".<frame>" if n=="walk" else n)+"<flash>"}} for n in names}}},
                 "shield":{**part(0,2,["body"],offset=[2.6,-.2]),"partStates":{"shield":{n:{"properties":{"image":"/monsters/sfl/raidershield.png:"+n+"<flash>"}} for n in("on","hurt","off")}}}}},
      "globalTagDefaults":{"flash":""},"transformationGroups":{"body":{"interpolated":True}},
      "particleEmitters":{"spark":{"emissionRate":60,"burstCount":10,"particles":[{"particle":{"type":"ember","size":1,"color":[255,200,120,255],"fade":.9,"initialVelocity":[0,3],"finalVelocity":[0,-20],"approach":[2,30],"timeToLive":.4,"variance":{"initialVelocity":[12,8],"position":[1,2]}}}]}},
      "sounds":{"fire":["/sfx/gun/ar2.ogg"],"hook":["/sfx/projectiles/throw_item.ogg"],"clang":["/sfx/melee/shield_block_metal.ogg"],"break":["/sfx/objects/vase_break_large1.ogg"],"slam":["/sfx/melee/swing_hammer.ogg"],"warn":["/sfx/interface/sniper_mark_start1.ogg"]}},out,D+"raider.animation")
    dump({"name":"sflraiderbody","category":"sflraider","type":"body","frames":{"body":"raider.png"}},out,D+"raiderbody.monsterpart"); dump({"type":"sflraider","categories":["sflraider"],"shortdescription":"赤环突击队长","description":"第七突击队的队长，抓钩和盾牌都舍不得放下。","parts":["body"],"animation":"raider.animation","dropPools":[],
      "baseParameters":{"healthLevelFunction":"sflflat","powerLevelFunction":"sflflat","scripts":["/monsters/sfl/raider.lua","/scripts/sfl/scale.lua"],"scriptDelta":1,"boss":True,
       "movementSettings":{"collisionPoly":[[-.75,-2],[-.35,-2.5],[.35,-2.5],[.75,-2],[.75,.65],[.35,1.22],[-.35,1.22],[-.75,.65]],"mass":3,"walkSpeed":6,"runSpeed":13,"jumpSpeed":44,"flySpeed":0,"airForce":60},
       "bodyMaterialKind":"organic","knockoutTime":1.2,"knockoutAnimationStates":{"body":"duck"},"knockoutEffect":"","deathParticles":"","knockoutTime":1,
       "metaBoundBox":[-1.5,-2.5,1.5,1.5],"scale":1,"touchDamage":{"poly":[[-1,-2],[1,-2],[1,1],[-1,1]],"damage":4,"teamType":"enemy","damageSourceKind":"slash","statusEffects":[],"knockback":10},
       "statusSettings":{"statusProperties":{"targetMaterialKind":"robotic"},"appliesEnvironmentStatusEffects":False,"appliesWeatherStatusEffects":False,"minimumLiquidStatusEffectPercentage":.1,"primaryScriptSources":["/stats/sfl/raider_primary.lua"],"primaryScriptDelta":1,
        "stats":{"maxHealth":{"baseValue":820},"protection":{"baseValue":0},"healthRegen":{"baseValue":0},"powerMultiplier":{"baseValue":1},"knockbackThreshold":{"baseValue":1000},"stunImmunity":{"baseValue":1}},
        "resources":{"stunned":{"deltaValue":-1,"initialValue":0},"health":{"maxStat":"maxHealth","deltaStat":"healthRegen","defaultPercentage":100}}},
       "mouthOffset":[0,0],"feetOffset":[0,-2.5],"capturable":False}},out,D+"raider.monstertype")
def drone(out,dump):
    import machines; D="/monsters/sfl/"; machines.drone().save(out+D+"drone.png"); dump({"frameGrid":{"size":[48,32],"dimensions":[2,1],"names":[["1","2"]]}},out,D+"drone.frames")
    dump({"animatedParts":{"stateTypes":{"body":{"default":"fly","states":{"fly":{"frames":2,"cycle":.16,"mode":"loop"}}}},"parts":{"body":{"properties":{"centered":True,"fullbright":True,"transformationGroups":["body"]},"partStates":{"body":{"fly":{"properties":{"image":"/monsters/sfl/drone.png:<frame><flash>"}}}}}}},
      "globalTagDefaults":{"flash":""},"transformationGroups":{"body":{"interpolated":True}},"sounds":{"fire":["/sfx/gun/plasma_ar1.ogg"]}},out,D+"drone.animation")
    dump({"name":"sfldronebody","category":"sfldrone","type":"body","frames":{"body":"drone.png"}},out,D+"dronebody.monsterpart"); dump({"type":"sfldrone","categories":["sfldrone"],"shortdescription":"保安无人机","description":"没人告诉它，这艘船已经沉了。","parts":["body"],"animation":"drone.animation","dropPools":[],
      "baseParameters":{"healthLevelFunction":"sflflat","powerLevelFunction":"sflflat","scripts":["/monsters/sfl/drone.lua","/scripts/sfl/scale.lua"],"scriptDelta":3,"movementSettings":{"gravityEnabled":False,"collisionPoly":[[-.8,-.8],[.8,-.8],[.8,.8],[-.8,.8]],"mass":1,"flySpeed":9,"airForce":30},
       "bodyMaterialKind":"robotic","knockoutTime":.1,"knockoutAnimationStates":{},"knockoutEffect":"","deathParticles":"","metaBoundBox":[-1.5,-1.5,1.5,1.5],"scale":1,"touchDamage":{"poly":[],"damage":0,"teamType":"enemy","damageSourceKind":"default","statusEffects":[]},
       "statusSettings":{"statusProperties":{"targetMaterialKind":"robotic"},"appliesEnvironmentStatusEffects":False,"appliesWeatherStatusEffects":False,"minimumLiquidStatusEffectPercentage":.1,"primaryScriptSources":["/stats/sfl/ship_primary.lua"],"primaryScriptDelta":1,
        "stats":{"maxHealth":{"baseValue":38},"protection":{"baseValue":0},"healthRegen":{"baseValue":0},"powerMultiplier":{"baseValue":1}},"resources":{"stunned":{"deltaValue":-1,"initialValue":0},"health":{"maxStat":"maxHealth","deltaStat":"healthRegen","defaultPercentage":100}}},
       "mouthOffset":[0,0],"feetOffset":[0,-1],"capturable":False}},out,D+"drone.monstertype")
    os.makedirs(out+"/projectiles/sfl",exist_ok=True); Q="/projectiles/sfl/"
    def shot(n,size,col,core,**k):
        w,h=size; q=Image.new("RGBA",(w,h)); e=ImageDraw.Draw(q); e.ellipse([0,0,w-1,h-1],fill=col+(255,)); e.ellipse([w//4,h//4,w-1-w//5,h-1-h//4],fill=core+(255,)); q.save(out+Q+n+".png"); dump({"frameGrid":{"size":[w,h],"dimensions":[1,1],"names":[["0"]]}},out,Q+n+".frames")
        dump({"projectileName":n,"image":n+".png","animationCycle":1,"frameNumber":1,"physics":"bullet","speed":45,"power":6,"timeToLive":3,"lightColor":list(col),"fullbright":True,"damageKind":"plasma","damagePoly":[[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],"emitters":[],"actionOnReap":[{"action":"sound","options":["/sfx/gun/impact_plasma.ogg"]}],**k},out,Q+n+".projectile")
    shot("sflfootbolt",(14,5),(230,60,40),(255,220,180))
    shot("sflhook",(12,8),(130,136,150),(210,214,224),speed=75,power=3,timeToLive=.55,damageKind="default",fullbright=False,scripts=["/projectiles/sfl/hook.lua"],scriptDelta=1)
    shot("sflgrenade",(9,9),(150,50,40),(250,160,80),physics="grenade",speed=28,power=0,timeToLive=1.5,bounces=3,damageKind="default",actionOnReap=[{"action":"projectile","type":"sflfootboom","inheritDamageFactor":1,"config":{"power":16}}])
    import bosses; bosses.bursts(out,dump)
    A=Image.new("RGBA",(4*32,48)); e=ImageDraw.Draw(A)
    for i in range(4):
        x=i*32; w=[10,7,4,2][i]; e.rectangle([x+16-w,0,x+15+w,47],fill=(120,220,255,[200,170,120,70][i])); e.rectangle([x+16-w//2,0,x+15+w//2,47],fill=(235,252,255,[230,200,140,80][i]))
    A.save(out+Q+"sflarrive.png"); dump({"frameGrid":{"size":[32,48],"dimensions":[4,1],"names":[["0","1","2","3"]]}},out,Q+"sflarrive.frames")
    dump({"projectileName":"sflarrive","image":"sflarrive.png","animationCycle":.4,"frameNumber":4,"physics":"laser","speed":0,"power":0,"timeToLive":.4,"lightColor":[120,200,255],"fullbright":True,"damageType":"NoDamage","periodicActions":[{"time":0,"repeat":False,"action":"sound","options":["/sfx/interface/ship_confirm1.ogg"]}]},out,Q+"sflarrive.projectile")
def run(out,dump):
    npctypes(out,dump); raider(out,dump,chars.V); drone(out,dump); import bosses; bosses.run(out,dump)
