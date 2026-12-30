import json,os
import chars,npcs,props,story,dialogs,k17,ark,chapter1,big,vision
from PIL import Image
def run(out,world,dump):
    dump([{"op":"add","path":"/genericScriptContexts/sflcore","value":"/scripts/sfl/core.lua"}],out,"/player.config.patch")
    dump({"name":"sflwreckspace","friendlyName":"wreck","airless":False,"parallax":"/parallax/sfl/wreck.parallax","spawnProfile":{"groups":[],"monsterParameters":{}},"statusEffects":[],"hueShiftOptions":[0]},out,"/biomes/space/sflwreckspace.biome")
    dump({"name":"sflfleetspace","friendlyName":"fleet","airless":False,"parallax":"/parallax/sfl/fleet.parallax","spawnProfile":{"groups":[],"monsterParameters":{}},"statusEffects":[],"hueShiftOptions":[0]},out,"/biomes/space/sflfleetspace.biome")
    dump({"name":"sflfleetcalm","friendlyName":"space","airless":False,"parallax":"/parallax/space/space.parallax","spawnProfile":{"groups":[],"monsterParameters":{}},"statusEffects":[],"hueShiftOptions":[0]},out,"/biomes/space/sflfleetcalm.biome")
    dump({"name":"sflpilot","defaultDuration":1,"effectConfig":{},"scripts":["/scripts/sfl/pilot.lua"],"scriptDelta":0,"blockingStat":""},out,"/stats/effects/sfl/sflpilot.statuseffect")
    open(out+"/scripts/sfl/pilot.lua","w").write('function init()\n  effect.addStatModifierGroup({{stat = "invulnerable", amount = 1}, {stat = "breathProtection", amount = 1}, {stat = "biomeradiationImmunity", amount = 1}, {stat = "biomecoldImmunity", amount = 1}, {stat = "biomeheatImmunity", amount = 1}})\n  effect.setParentDirectives("?multiply=ffffff00")\nend\nfunction update(dt) end\nfunction uninit() end\n')

    P="/interface/sfl/portraits/"; os.makedirs(out+P,exist_ok=True)
    sp={}
    TINT={"raider":(120,36,34),"redsoldier":(120,36,34),"vilga":(120,36,34),"sande":(120,100,60),"sandman":(120,100,60)}
    for k,c in chars.C.items():
        chars.portrait(c,TINT.get(k,(40,92,120))).save(out+P+k+".png"); sp[k]={"name":c["name"],"title":c.get("title",""),"portrait":P+k+".png"}
    st=Image.open(chars.V+"/interface/chatbubbles/static.png").convert("RGBA"); st.crop((0,0,66,68)).save(out+P+"static.png")
    sp["unknown"]={"name":"无法识别的信号","portrait":P+"static.png"}; sp["enemy"]={"name":"赤环通讯","portrait":P+"redsoldier.png"}
    em=Image.open(out+P+"static.png").copy(); from PIL import ImageDraw as ID; e=ID.Draw(em); e.rectangle([3,4,62,63],fill=(14,20,34,255))
    for x,y in((12,14),(50,20),(20,50),(44,52),(30,10),(54,40)): e.point((x,y),fill=(150,170,210,255))
    e.polygon([(33,14),(37,30),(53,34),(37,38),(33,54),(29,38),(13,34),(29,30)],fill=(120,190,220,255)); e.polygon([(33,24),(35,32),(43,34),(35,36),(33,44),(31,36),(23,34),(31,32)],fill=(236,248,255,255)); em.save(out+P+"none.png")
    sp["none"]={"name":"旁白","portrait":P+"none.png"}
    sp["dropship"]={"name":"空降船领航","portrait":P+"allysoldier.png"}; sp["echo"]={"name":"？？？","portrait":P+"static.png"}
    SN={"human":"人类","hylotl":"鲛人","floran":"叶族","glitch":"电子人","avian":"翼族","apex":"猿族","novakid":"星之子","fenerox":"耳廓狐","shadow":"影裔","skath":"绘世者","fupeglaci":"羊蹄人","thelusian":"蚁族","fukirhos":"鼠人","radien":"艾肯","fumantizi":"甲虫族","nightar":"夜族","elduukhar":"厄休安龙人","slimeperson":"黏液","veluu":"灵猫族","juux":"法瑞图","avali":"羽族","neki":"Neki","lamia":"蛇人","saturn":"萨杜恩人","saturn2":"Thaumoth"}
    import chap; chap.texts(); ids=chap.quests(out,dump); story.quests(out,dump); story.chapter1(out,dump,ids[0] if ids else None)
    ORDER=["sfl2_p1","sfl2_p2","sfl2_p3","sfl2_c1","sfl2_c2","sfl2_c3","sfl2_c4","sfl2_c5"]+ids
    dump({"openings":dialogs.OPEN,"vanilla":{k:True for k in("human","hylotl","floran","glitch","avian","apex","novakid")},"questLast":{i:json.load(open(out+"/quests/sfl/%s.questtemplate"%i))["scriptConfig"]["stages"][-1]["flag"] for i in ORDER},"questOrder":ORDER,"worldQuest":{"sflloaf":"sfl2_loaf","sflscales":"sfl2_scales","sflscalesout":"sfl2_scales","sflsupper":"sfl2_supper"},"battles":["sflbelt","sflorbit"]+chap.R.battles,"startAfter":["human_mission1","shiprepair"],"battleViewWidth":215,"speciesNames":SN,"speakers":sp,
      "copilots":{"wrench":{"name":"扳手","ability":"紧急抢修"},"hawk":{"name":"霍克","ability":"聚焦护盾"},"yiluo":{"name":"伊洛","ability":"弱点扫描"},"siya":{"name":"嘶牙","ability":"跳帮破坏"},"yeduo":{"name":"叶铎","ability":"导弹齐射"},"saimi":{"name":"赛弥","ability":"弹道预见"}},
      "abilityLines":{"wrench":"焊好了。大概。","hawk":"护盾全部转到前面，压过去！","yiluo":"找到了，装甲接缝在发亮的地方。","siya":"嘶牙上去咬一口！马上回来！","yeduo":"全部发射管，放。","saimi":"慢一点……我看见它们要落在哪里了。"}},out,"/scripts/sfl/story.config")

    DL={**dialogs.all_dialogs(),**dialogs.morning(),**dialogs.chapter1()}; chap.finish_dialogs(DL)
    dump(DL,out,"/scripts/sfl/dialogs.config")
    npcs.run(out,dump); props.run(out,dump); big.run(out,dump); vision.run(out,dump)
    from PIL import ImageDraw
    B=Image.new("RGBA",(420,150),(10,16,26,236)); d=ImageDraw.Draw(B)
    for y in range(0,150,3): d.line([0,y,420,y],fill=(14,22,34,236))
    d.rectangle([0,0,419,149],outline=(30,48,64,255)); d.rectangle([1,1,418,148],outline=(86,150,176,255)); d.rectangle([2,2,417,147],outline=(24,40,54,255)); d.line([86,8,86,141],fill=(46,80,98,255))
    for x,y in((1,1),(412,1),(1,142),(412,142)): d.rectangle([x,y,x+6,y+6],fill=(190,226,240,255))
    B.save(out+"/interface/sfl/dialogback.png")
    # the frigate in its cradle, and the holographic refit table
    import yard, fleet, arms_art
    f=Image.open(out+"/vehicles/sfl/frigate.png").convert("RGBA"); W,H=464,200; c=yard.Ship(W,H,arms_art.MIXED,8)
    for x in(96,216,336): c.plate([(x-26,199),(x-14,176),(x-8,130),(x+8,130),(x+14,176),(x+26,199)],4,"mid",bevel=5,h=6,seams=(18,14)); c.rect(x-22,124,44,12,9,"dark",c=4,bevel=3,h=4); c.bar(x-14,188,28,2,(120,226,255))
    c.rect(40,186,384,14,2,"dark",c=4,bevel=4,h=4,seams=(40,14)); q=c.render()[0]; q.alpha_composite(f,(12,4)); g=q.copy(); S=Image.new("RGBA",(W*2,H)); S.paste(q,(0,0)); S.paste(g,(W,0))
    S.save(out+"/objects/sfl/sflfrigatedock.png"); dump({"frameGrid":{"size":[W,H],"dimensions":[2,1],"names":[["idle","used"]]}},out,"/objects/sfl/sflfrigatedock.frames")
    dump({"objectName":"sflfrigatedock","rarity":"Common","printable":False,"category":"decorative","price":0,"description":"一艘还没死透的护卫舰。","shortdescription":"护卫舰","race":"generic","inventoryIcon":"sflblackbox_full.png:idle","unbreakable":True,"smashable":False,"interactive":False,
      "orientations":[{"image":"sflfrigatedock.png:idle","imagePosition":[0,0],"spaces":[[x,0] for x in range(58)],"anchors":["bottom"],"renderLayer":"Object"}]},out,"/objects/sfl/sflfrigatedock.object")
    import numpy as np
    c=yard.Ship(128,120,arms_art.MIXED,9); c.plate([(14,119),(24,100),(40,92),(88,92),(104,100),(114,119)],6,"hull",bevel=6,h=8,seams=(22,12)); c.rect(30,86,68,9,12,"mid",c=3,bevel=3,h=4); c.rect(24,104,80,4,14,"gold",bevel=1,h=2); c.bar(36,84,56,3,(120,226,255)); c.rect(52,96,24,8,12,"dark",c=2,bevel=2,h=3); c.bar(56,98,16,3,(255,205,110)); q=c.render()[0]
    h=np.array(f.resize((116,40),Image.BOX)).astype(float); l=h[...,:3].mean(-1,keepdims=True)/255; h[...,:3]=np.array((90,215,255))*(.35+l*.9); h[1::3,:,3]*=.55; h[...,3]=np.where(h[...,3]>90,h[...,3]*.85,0); cone=np.zeros((120,128,4)); y,x=np.mgrid[0:120,0:128]; k=(y>50)&(y<84)&(abs(x-64)<28+(84-y)*.8); cone[k]=(80,190,255,0); cone[...,3]=np.where(k,np.clip((y-46)*1.6,0,60),0)
    o=Image.fromarray(cone.astype("uint8")); o.alpha_composite(q); o.alpha_composite(Image.fromarray(h.clip(0,255).astype("uint8")),(6,16)); o.save(out+"/objects/sfl/sflarmory.png"); dump({"frameGrid":{"size":[128,120],"dimensions":[1,1],"names":[["idle"]]}},out,"/objects/sfl/sflarmory.frames")
    dump({"objectName":"sflarmory","rarity":"Common","printable":False,"category":"decorative","price":0,"description":"全息投影里是你的战舰。炮塔、导弹、装甲都可以在这里改装。","shortdescription":"战舰改装台","race":"generic","inventoryIcon":"sflblackbox_full.png:idle","unbreakable":True,"smashable":False,"interactive":True,"interactAction":"ScriptPane","interactData":"/interface/sfl/armory.config","lightColor":[60,120,150],
      "orientations":[{"image":"sflarmory.png:idle","imagePosition":[0,0],"spaces":[[x,y] for x in range(2,14) for y in range(8)],"anchors":["bottom"],"renderLayer":"Object"}]},out,"/objects/sfl/sflarmory.object")
    B=Image.new("RGBA",(440,270),(8,13,22,244)); d=ImageDraw.Draw(B)
    for y in range(0,270,18): d.line([0,y,440,y],fill=(13,22,34,244))
    for x in range(0,440,18): d.line([x,0,x,270],fill=(13,22,34,244))
    d.rectangle([0,0,439,269],outline=(24,40,54,255)); d.rectangle([1,1,438,268],outline=(206,160,66,255)); d.rectangle([3,3,436,266],outline=(46,82,100,255)); d.rectangle([4,4,435,23],fill=(20,34,48,255)); d.line([4,24,435,24],fill=(206,160,66,255)); d.line([174,30,174,262],fill=(46,82,100,255)); d.rectangle([176,30,432,82],fill=(12,20,32,255))
    d.line([420,8,430,18],fill=(230,120,100,255),width=2); d.line([430,8,420,18],fill=(230,120,100,255),width=2)
    B.save(out+"/interface/sfl/armoryback.png")
    import portalmap; portalmap.run(out)
    dump({"itemName":"sflcommunicator","price":0,"rarity":"Essential","category":"tool","inventoryIcon":"sflcommunicator.png","description":"接通晨星号的引导光束。使用后传送到晨星号。","shortdescription":"晨星号信标","maxStack":1,"tooltipKind":"base","twoHanded":False,"animation":"/items/sfl/communicator.animation","animationParts":{"item":"sflcommunicator.png"},"scripts":["/items/sfl/communicator.lua"],"scriptDelta":5},out,"/items/sfl/sflcommunicator.activeitem")
    q=Image.new("RGBA",(16,16)); e=ImageDraw.Draw(q); e.rectangle([3,2,12,13],fill=(98,106,122,255),outline=(20,20,28,255)); e.rectangle([5,4,10,8],fill=(110,230,255,255)); e.rectangle([7,10,8,11],fill=(255,200,90,255)); q.save(out+"/items/sfl/sflcommunicator.png")
    dump({"animatedParts":{"parts":{"item":{"properties":{"centered":True,"image":"<partImage>"}}}},"sounds":{"use":["/sfx/interface/ship_confirm1.ogg"]}},out,"/items/sfl/communicator.animation")
    open(out+"/items/sfl/communicator.lua","w").write('function init() activeItem.setHoldingItem(true) end\nfunction activate() animator.playSound("use") world.sendEntityMessage(activeItem.ownerEntityId(), "sfl_warp", "InstanceWorld:sflmorningstar") end\nfunction update(dt) end\n')
    def mission(id,w,label,again,speech):
        dump({"missionName":id,"icon":id+"icon.png","missionWorld":w,"speciesText":{"default":{"buttonText":label,"repeatButtonText":again,"selectSpeech":{"animation":"talk","text":speech,"speedModifier":1.0}}}},out,"/ai/%s.aimission"%id)
        Image.open(chars.V+"/ai/missionhuman1icon.png").save(out+"/ai/%sicon.png"%id)
    mission("sfl_k17","sflk17","残骸 K-17","重返残骸 K-17","求救信号的来源是一艘断裂的船。船体编号尚未启用。警告：信号的时间戳晚于当前时间，偏差三年。")
    # Frackin Universe replaces the ship computer and keeps its own mission list
    dump([{"op":"add","path":"/Data/missions/main/-","value":["/ai/sfl_k17.aimission","sfl2_p1"]}],out,"/zb/newSail/data.config.patch")
    import landmarks; landmarks.run(out,dump); import shops; shops.objects(out,dump); import decor; decor.run(out,dump); import kit; kit.run(out,dump); import access; access.files(out,dump)
    import anchors,town,tiles; anchors.NAME.clear(); anchors.ORI.clear(); town.dims.cache_clear(); [f.cache_clear() for f in(tiles.OBJS,tiles.obj) if hasattr(f,'cache_clear')]
    c=k17.build(out,dump)
    from battles import sky
    world("sflk17",[1290,340],340,sky((90,140,200),light=120),"/music/tranquility-base.ogg",c,62,threat=2,biome="sflwreckspace",light=[74,78,92],inst={"beamUpRule":"Anywhere"})
    import hub; hub.build(out,dump,world,sky)
    dump({"itemName":"sflurnkeepsake","price":0,"rarity":"Legendary","category":"other","inventoryIcon":"sflurn.png","description":"装过忆砂的陶罐碎片。贴近耳朵，能听见有人在喊别按下去。","shortdescription":"忆砂陶片","maxStack":1},out,"/items/sfl/sflurnkeepsake.item")
    Image.open(out+"/objects/sfl/sflurn_full.png").crop((24,0,48,40)).resize((12,20),0).crop((0,2,12,18)).save(out+"/items/sfl/sflurn.png")
    dp=chars.rj(chars.V+"/parallax/surface/desert.parallax"); L=[]
    for l in dp["layers"]:
        if l["kind"] in("deserttrees","deserttrees2","desertrare","divider/dirt"): continue
        if not l["kind"].startswith("clouds"): l["directives"]="?saturation=-82?brightness=14"
        else: continue
        L.append(l)
    dp["layers"]=L; dump(dp,out,"/parallax/sfl/chalk.parallax")
    dump({"name":"sflchalkland","friendlyName":"灰垩","airless":False,"mainBlock":"sflchalk","subBlocks":[],"parallax":"/parallax/sfl/chalk.parallax","spawnProfile":{"groups":[],"monsterParameters":{}},"statusEffects":[],"hueShiftOptions":[0],
      "ambientNoises":{"day":{"tracks":["/sfx/weather/sandstorm.ogg"]},"night":{"tracks":["/sfx/weather/sandstorm.ogg"]}}},out,"/biomes/surface/sflchalkland.biome")
    def daysky(top,hor,light,**k):
        z=sky(top,light=light,**k); z["skyType"]="atmospheric"; z["surfaceLevel"]=90; z["spaceLevel"]=4000; z["skyColoring"].update({t+"Colors":[list(top),list(hor)] for t in("morning","day","evening","night")}); return z
    c,lz=chapter1.huie(out)
    world("sflhuie",[2040,380],380,daysky((150,176,196),(236,226,204),235),"/music/desert-exploration1.ogg",c,80,threat=3,biome="sflchalkland",light=[110,108,100],surface=130,inst={"beamUpRule":"Anywhere"})
    c=chapter1.dig(out)
    world("sfldig",[950,470],470,sky((30,40,50),light=40),"/music/tranquility-base.ogg",c,80,threat=3,biome="sflchalkland",light=[70,72,84],inst={"beamUpRule":"Anywhere"})
    c=chapter1.front(out)
    world("sflfront",[1000,300],300,daysky((22,26,52),(96,84,110),130,planet={"pos":[.3,.7],"layers":[{"scale":.1,"image":"/celestial/system/gas_giant/gas_giant_base.png?hueshift=20?saturation=-50"},{"scale":.1,"image":"/celestial/system/gas_giant/shadows/3.png"}]}),"/music/desert-battle-2.ogg",c,80,threat=3,biome="sflchalkland",light=[96,96,112],surface=100,inst={"beamUpRule":"Anywhere"})
