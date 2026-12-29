"""Chapter 1, 灰垩: the sand sea, the Precursor well, the front line. Built with the ark's tools on maps of their own size."""
import json, numpy as np
import vignette
from maplib import Map
from arch import ARK, RING, PRE, polymask
from ark import A, X, M_, G as GI
from k17 import Site, OLD, RED
from wreck import noise
SAND,ROCK="sflchalk","moonrock"
OLDP=dict(PRE,wall="precursorwall",panel="precursorpanel",lamp="arcana_misc_machineryLight_1")
FORT=dict(RED,wall="exousia_tile1",lamp="arcana_misc_machineryLight_1")
def terrain(m,hx,rng,depth=9,bg=True):
    """hx: surface height for every column"""
    n=noise(m.h,m.w,9,rng); sid,rid=m.mid(SAND),m.mid(ROCK)
    for x in range(m.w):
        h=int(hx[x]); d=int(depth+n[h%m.h,x]*7); m.fg[0:h,x]=rid; m.fg[max(0,h-d):h,x]=sid
        if bg: m.bg[0:max(0,h-2),x]=rid; m.bg[max(0,h-d):max(0,h-2),x]=sid
def curve(W,pts): return np.interp(np.arange(W),*zip(*pts))
def dunes(W,rng,amp=5,cell=34):
    n=noise(1,W,cell,rng)[0]; k=noise(1,W,11,rng)[0]; return (n-.5)*amp*2+(k-.5)*2
S=lambda t,g,at,n=1,**k:{"spawn":"npc","type":t,"group":g,"at":at,"count":n,"species":["human","human","apex"],**k}
M=lambda t,g,at,n=1,**k:{"spawn":"monster","type":t,"group":g,"at":at,"count":n,**k}
def seal(m,x,y): m.both(x,y-3,8,14,"precursorsloped")
def colonnade(s,x0,x1,y,h,step=26,w=6):
    """free-standing pillars behind the scene, some of them broken"""
    for i,x in enumerate(range(x0,x1,step)):
        q=int(h*(1 if s.rng.random()<.6 else s.rng.uniform(.3,.7))); s.m.rect(x,y-8,w,q+8,"precursorsloped","bg"); s.m.rect(x+w//2-1,y-8,2,q+8,"slopedshinygold","bg"); s.oct(x-3,y+q-3,w+6,5,2,"precursordetail",fg=False) if q>h*.9 else None; s.oct(x-3,y-3,w+6,6,2,"precursordetail",fg=False)
def rings(s,cx,cy,r,parts,t=8):
    """broken ring that sticks out of the sand"""
    for a in parts: s.ring(cx,cy,r,r+t,"precursorsloped",a=a); s.ring(cx,cy,r+t//2-1,r+t//2+1,"slopedshinygold",a=a); s.ring(cx,cy,r-3,r,"precursordetail",a=a)
def decks(s,y,rows,spans,d0=None):
    """balconies, 15 cells apart, with flights at their inner ends; spans: (x0,x1,side) side=1 stairs at the right end"""
    for r in range(1,rows+1):
        yy=y+r*15
        for a,b,e in spans:
            s.m.rect(a,yy-1,b-a,1,s.s["plat"]); s.m.rect(a,yy-2,b-a,1,s.s["rib"],"bg")
            s.stairs(b-3,yy-15,14,-1,2) if e>0 else s.stairs(a+3,yy-15,14,1,2)
def huie(out):
    W,H=2040,380; s=Site(W,H,OLD,71); m=s.m; rng=np.random.default_rng(71)
    base=curve(W,[(0,230),(40,176),(86,130),(280,130),(340,140),(470,128),(560,130),(810,130),(860,126),(920,132),(1010,130),(1310,130),(1360,136),(1450,126),(1560,130),(1640,134),(1760,140),(1960,144),(2000,184),(2040,240)])
    d=dunes(W,rng); d[86:280]*=.1; d[480:810]*=.2; d[1010:1310]*=.2; d[1560:1960]*=.25; hx=np.round(base+d); terrain(m,hx,rng); G=lambda x:int(hx[int(x)])
    def flat(x0,x1,y=None):
        y=y or int(np.median(hx[x0:x1])); m.fg[y:y+40,x0:x1]=0; m.bg[y-1:y+40,x0:x1]=0; m.rect(x0,y-10,x1-x0,10,SAND); hx[x0:x1]=y; return y
    # landing ground: the frigate stands behind the camp
    y=flat(92,276); lz=y; m.start(108,y+1); s.place("sflfrigatedock",160,y)
    s.row(y,[(100,"antenna"),(118,"lunarbasecrate"),(198,"tent1"),(210,"miningsupplies"),(219,"bunkercrate"),(236,"tent2"),(248,"floodlights"),(262,A+"storage_11"),(272,"tanktrap")])
    s.person(228,y,"colonel",uid="sfl_colonel",dialogId="colonel_huie"); s.person(206,y,"allysoldier",dialogId="huie_s1",mode="wander"); s.person(244,y,"allysoldier",dialogId="huie_s2",mode="wander"); s.place("sflbeacon",255,y,uid="huie_beacon",reuse=True,dialog="huie_leave")
    # half of a Precursor ring, taller than the ship that brought you
    rings(s,392,G(392)-14,86,[(8,58),(66,128),(136,174)],10); rings(s,392,G(392)-14,58,[(20,96),(112,160)],5); colonnade(s,322,470,G(392)-4,34,28)
    # the dreadnought that fell in the first war
    y=flat(486,812); w1=y; s.s=dict(RED); s.hullmass([(500,y-16),(520,y-22),(770,y-20),(812,y+6),(868,y+36),(874,y+46),(806,y+56),(740,y+66),(640,y+74),(560,y+60),(496,y+44)]); s.hullmass([(596,y+60),(610,y+96),(650,y+104),(676,y+92),(700,y+60)])
    s.hall(520,y,262,46,t=4,c=9,pitch=44,bays="tpw",lamps=False,skirt=0); s.rip(484,524,y,y+80,-1,9); m.air(480,y,42,10); m.air(780,y,44,10); m.rect(480,y-1,344,1,"exousia_tile2")
    for a,q in((548,60),(720,68),(770,62)): s.oct(a-9,y+q-4,18,9,3,"exousia_tile17"); s.beam(a+4,y+q+2,a+34,y+q+12,3,"exousia_tile15",True)
    decks(s,y,2,[(522,620,1),(690,780,-1)]); m.rect(620,y+14,70,1,s.s["plat"]); m.rect(620,y+13,70,1,s.s["rib"],"bg")
    s.row(y,[(540,X+"props_deco_4"),(566,X+"engineering_crate_2"),(640,"orion_console_4"),(668,X+"engineering_crate_2"),(730,A+"storage_9"),(760,X+"props_deco_4")]); s.row(y+15,[(546,"orion_console_4"),(580,X+"engineering_crate_2"),(740,"orion_console_4")])
    s.place("sflterminal",655,y+15,uid="huie_log1",reuse=True,dialog="huie_log1"); s.glow(526,y+8,780,y+42,"fire",26)
    # stele and a giant without a face
    y=flat(850,906); yst=y; colonnade(s,846,908,y,58,24,7); s.place("sflstele",878,y,uid="huie_stele",reuse=True,dialog="huie_stele"); s.place("sflcolossus",958,G(958)-24)
    # the rock of the sand people: a buried temple with a well
    cy=flat(1010,1316); s.s=dict(OLDP); k=polymask(m,[(1022,cy-12),(1036,cy+20),(1052,cy+64),(1090,cy+104),(1150,cy+118),(1210,cy+110),(1262,cy+72),(1286,cy+26),(1300,cy-12)]); n=noise(H,W,12,rng); e=k&~(np.roll(k,-7,0)&k); s.fill(k,ROCK); s.fill(e&(n>.25),SAND)
    s.hall(1064,cy,196,82,t=5,c=18,pitch=49,bays="p",lamps=False,skirt=0); m.rect(1008,cy-2,300,2,"sandstoneblock")
    for a,b in((1012,1066),(1258,1312)): m.air(a,cy,b-a,10); k=np.zeros((H,W),bool); k[cy:cy+10,a:b]=1; s.fill(k&(m.bg>0),"sandstoneblock",fg=False)
    rings(s,1162,cy+40,34,[(0,360)],6); s.ring(1162,cy+40,0,31,"precursorwall"); s.beam(1162,cy+46,1162,cy+82,9,"precursorpipe")
    decks(s,cy,2,[(1066,1138,1),(1186,1258,-1)])
    s.row(cy,[(1078,"tent1red"),(1092,"talljar1"),(1098,"bigjar1"),(1112,"tribaltable"),(1120,"oillanterntall"),(1196,"midjar1"),(1204,"burningcoals"),(1222,"tent2yellow"),(1240,"tribalbed2"),(1252,"oillanterntall")]); s.row(cy+15,[(1076,"tent2yellow"),(1094,"smalljar1"),(1102,"tribalbed2"),(1206,"tent1red"),(1222,"bigjar1"),(1240,"tribaltable")]); s.row(cy+30,[(1080,"tribalbed2"),(1096,"talljar1"),(1214,"tent1red"),(1236,"midjar1")])
    for x,yy in((1090,cy+22),(1113,cy+7),(1212,cy+22),(1236,cy+7)): m.obj(x,yy,"decorativewallrug1")
    for x in(1138,1186): m.obj(x,cy+40,"avianbanner1")
    for x in range(1070,1258,17): m.obj(x,cy+6,"crystaltorch")
    s.glow(1070,cy+10,1256,cy+76,"warm",22); s.place("sflwell",1162,cy,uid="huie_well",reuse=True,dialog="huie_well"); s.person(1174,cy,"sande",uid="sfl_sande",dialogId="sande"); s.person(1104,cy,"sandman",dialogId="sandman1",mode="wander",wanderRange=6); s.person(1212,cy,"sandman",dialogId="sandman2",mode="wander",wanderRange=6); s.person(1232,cy,"yiluo",uid="sfl_yiluo",dialogId="yiluo_camp"); s.person(1088,cy+15,"sandman",dialogId="sandman2",mode="wander",wanderRange=8); s.person(1224,cy+30,"sandman",dialogId="sandman1",mode="wander",wanderRange=8)
    # thumper field under the ribs of something that was never a ship
    tx=(1372,1448,1524)
    for x in range(1350,1560,34): r=62+int(18*np.sin((x-1350)/210*np.pi)); s.ring(x,G(x)-6,r,r+6,"precursorsloped",a=(8,96)); s.ring(x,G(x)-6,r+2,r+4,"precursordetail",a=(8,96))
    for i,x in enumerate(tx): yy=flat(x-3,x+7); s.place("sflthumper",x+1,yy,uid="huie_thump%d"%(i+1),need=["c1_sande"],flag="c1_thump%d"%(i+1),doneFlag="c1_thump%d"%(i+1),needText=[["none","一根埋了一半的敲沙桩。旁边的脚印绕了一个很大的弯。"]],radio=[["none","桩子开始敲打沙地。一下，一下，像心跳。远处有什么东西停下来听了听。"]])
    # siege battery
    y3=flat(1580,1720); s.s=dict(FORT)
    for a,h in((1584,44),(1632,58),(1690,50)): s.oct(a,y3-6,26,h,5,"exousia_tile17",fg=False); s.oct(a+3,y3-3,20,h-6,4,"exousia_tile21",fg=False); s.oct(a+7,y3+h-22,12,8,2,"exousia_tile23",fg=False); s.oct(a-3,y3+h-10,32,6,2,"exousia_tile15",fg=False)
    m.rect(1580,y3-4,140,22,"exousia_tile21","bg"); m.rect(1580,y3+16,140,2,"exousia_tile17","bg"); m.rect(1580,y3+18,140,1,"exousia_tile23","bg"); m.rect(1580,y3-1,140,1,"exousia_tile2")
    s.place("sflsiege",1628,y3); s.place("sflsiege",1706,y3)
    s.row(y3,[(1583,"tanktrap"),(1604,"explosivebarrel"),(1664,"bunkercrate"),(1672,"metalbarrel1"),(1716,"flagapex")])
    # the gate of the well
    y4=flat(1762,1948); m.rect(1758,y4-2,194,2,"precursorfloor2")
    s.place("sflcolossus",1790,y4-16); s.place("sflcolossus",1920,y4-16)
    s.poly([(1806,y4-4),(1816,y4+108),(1842,y4+108),(1838,y4-4)],"precursorsloped",fg=False); s.poly([(1872,y4-4),(1868,y4+108),(1894,y4+108),(1904,y4-4)],"precursorsloped",fg=False); s.oct(1808,y4+66,94,18,5,"precursordetail",fg=False); s.oct(1802,y4+100,106,10,4,"precursordetail",fg=False)
    for a in(1822,1886): m.rect(a,y4,3,100,"slopedshinygold","bg")
    rings(s,1855,y4+30,28,[(0,360)],7); s.ring(1855,y4+30,0,25,"precursorwall"); m.rect(1838,y4,34,30,"precursorwall","bg"); m.rect(1843,y4,24,30,"precursorpanel","bg"); m.rect(1812,y4+74,86,2,"slopedshinygold","bg"); rings(s,1855,y4+92,12,[(0,360)],4)
    s.glow(1812,y4+8,1900,y4+100,"cool",20); s.row(y4,[(1770,"miningsupplies"),(1810,"floodlights"),(1900,"floodlights"),(1936,"lunarbasecrate")])
    s.place("sflstele",1855,y4,uid="huie_dig",reuse=True,need=["c1_lure"],dialog="huie_dig",needText=[["none","石门前面是赤环的炮兵阵地，还有三门正在转动的炮塔。得先想办法让它们闭嘴。"]])
    import dress; dress.huie(s,lz,w1,cy,y3,130)
    m.stage(110,lz+6,"sflscene","director",scene="/scripts/sfl/scene_huie.config",cell=[110,lz+6]); HU.update(lz=lz); s.goals={"east":(1940,y4+1)}
    if out is None: return s
    ready(s,out)
    vignette.run(m,"sflhuie",None,s); c=m.save(out,"/dungeons/sfl/huie","sflhuie",protected=True); g=G; y1=w1
    ev=[{"id":"cp","when":{"no":["c1_camp"]},"act":[{"checkpoint":[108,lz+1]}]},{"id":"cp2","when":{"flags":["c1_camp"]},"act":[{"checkpoint":[1072,cy+1]}]},
     *__import__("vision").opening("sflhuie")[1],{"id":"land","when":{"no":["c1_land"],"flags":["v_c1"]},"act":[{"flag":"c1_land"},{"delay":1,"radio":[["none","灰垩。白沙一直铺到天边，风一停，就安静得能听见自己的血在流。"],["colonel","活着落地的，到我这里来报到。"]]},{"delay":3,"spawn":"vehicle","type":"hoverbikekhaki","group":"bike","at":[284,g(284)+4],"quiet":True}]},
     {"id":"bike","when":{"flags":["c1_land"]},"act":[{"delay":2,"spawn":"vehicle","type":"hoverbikegreen","group":"bike2","at":[292,g(292)+4],"quiet":True}]},
     {"id":"sq1","when":{"enter":[330,60,380,370],"no":["c1_camp"]},"act":[S("sflredrifle","s1",[430,g(430)+4],2,step=[7,2]),M("sfldrone","s1",[420,g(420)+16],2,step=[10,3],quiet=True)]},
     {"id":"sq2","when":{"enter":[482,60,520,370],"no":["c1_camp"]},"act":[S("sflredblade","s2",[600,y1+3]),S("sflredrifle","s2",[640,y1+3],2,step=[6,1]),S("sflredsniper","s2",[655,y1+18])]},
     {"id":"cross","when":{"enter":[826,60,846,370]},"act":[{"flag":"c1_cross"},{"shake":[4,1]},{"radio":[["none","沙海在抖。远处一座山站了起来，转了个方向，又躺下去。"],["wrench","更正：不是山。赤环的“犁”，自动挖掘机，长四十米。它靠震动找石头，也靠震动找人。骑车的时候请骑得轻一点。"]]}]},
     {"id":"sq3","when":{"enter":[920,60,945,370],"no":["c1_camp"]},"act":[M("sfldrone","s3",[970,g(970)+16],3,step=[7,2],quiet=True),S("sflredrifle","s3",[990,g(990)+4],2,step=[6,1])]},
     {"id":"camp","when":{"enter":[1050,cy-2,1090,cy+14],"no":["c1_camp"]},"act":[{"flag":"c1_camp"},{"checkpoint":[1072,cy+1]},{"radio":[["sande","外乡人，把脚步放轻。井在睡觉。"]]}]},
     {"id":"plow","when":{"flags":["c1_sande"],"no":["c1_lure"]},"act":[M("sflplow","plow",[1338,g(1338)+10],keep=True,quiet=True)]},
     {"id":"field","when":{"enter":[1316,60,1346,370],"flags":["c1_sande"],"no":["c1_lure"]},"act":[{"checkpoint":[1306,cy+1]},{"radio":[["yiluo","三根敲沙桩，从左到右。敲响一根，“犁”就会朝它过来。"],["yiluo","最后一根的后面就是他们的炮兵阵地。请……请千万不要站在它前面。"]]},S("sflredrifle","f1",[1430,g(1430)+4],2,step=[8,1])]},
     {"id":"t1","when":{"flags":["c1_thump1"],"no":["c1_lure"]},"act":[{"group":"plow","order":"sfl_goto","arg":1372},{"shake":[3,.8]}]},
     {"id":"t2","when":{"flags":["c1_thump2"],"no":["c1_lure"]},"act":[{"group":"plow","order":"sfl_goto","arg":1448},{"shake":[3,.8]},S("sflredblade","f2",[1500,g(1500)+4],2,step=[6,1])]},
     {"id":"t3","when":{"flags":["c1_thump1","c1_thump2","c1_thump3"],"no":["c1_lure"]},"act":[{"group":"plow","order":"sfl_goto","arg":1712},{"shake":[6,1.4]},{"radio":[["none","三根桩子一起敲响。整片沙海朝炮兵阵地倾斜过去。"],["enemy","那东西怎么朝这边来了？……开火！不对，别开火！别跺脚！"]]},{"prop":["sfl_plow_run",True]}]},
     {"id":"guns","when":{"flags":["c1_sande"],"enter":[1290,60,1960,370],"no":["c1_lure"]},"act":[M("sflturret","guns",[1596,y3+2],3,step=[28,0],quiet=True,keep=True)]},
     {"id":"lured","when":{"dead":"guns","no":["c1_lure"]},"act":[{"flag":"c1_lure"},{"shake":[5,1.6]},{"checkpoint":[1590,y3+1]},{"delay":2,"radio":[["colonel","炮声停了。……你对他们的炮兵做了什么？"],["none","挖掘机翻倒在阵地中央，履带还在转，像一只四脚朝天的甲虫。"],["yiluo","石门就在前面。我把翻译好的门文传给你了，站到石碑前面就好。"]]}]}]
    json.dump({"events":ev,"targets":[{"when":{"flags":["c1_thump1","c1_thump2","c1_thump3"],"no":["c1_lure"]},"at":[1640,y3+3]}]},open(out+"/scripts/sfl/scene_huie.config","w"),ensure_ascii=False,indent=1); return c,lz
HU={}
def ready(s,out):
    import anchors,landmarks,gen_ships
    anchors.check(s.m,"",quiet=False,prune=True)
    if s.lifts: landmarks.run(out,gen_ships.dump,{(d,b-a) for _,_,a,b,d in s.lifts})
def dig(out):
    W,H=950,470; s=Site(W,H,FORT,8); m=s.m; rng=np.random.default_rng(8); m.fg[:]=m.mid(ROCK); m.bg[:]=m.mid(ROCK); n=noise(H,W,16,rng); s.fill(n>.66,"exousia_tile22"); 
    # head of the shaft, held by the Red Ring
    s.hall(24,390,110,28,t=4,c=6,pitch=27,bays="pt",lamps=False,skirt=0); m.start(38,391); s.row(390,[(30,"miningsupplies"),(50,"orion_console_4"),(66,"lunarbasecrate"),(104,"metalbarrel1"),(118,X+"engineering_crate_2")]); s.place("sflterminal",84,390,uid="dig_log1",reuse=True,dialog="dig_log1"); s.glow(30,396,130,412,"fire",24)
    s.s=dict(OLDP); s.shaft(140,280,390); m.both(162,387,8,14,"exousia_tile17"); m.both(130,277,8,14,"precursorsloped"); m.rect(134,389,8,1,"exousia_tile2")
    # first gallery: a hall made for something taller
    s.hall(168,280,250,122,t=6,c=22,pitch=50,bays="p",lamps=False,skirt=0); m.air(160,280,10,8); m.rect(162,279,8,1,"precursorfloor2")
    s.place("sflcolossus_clean",293,280); decks(s,280,3,[(170,238,1),(348,416,-1)]); m.rect(238,280+44,110,1,s.s["plat"]); m.rect(238,280+43,110,1,s.s["rib"],"bg")
    for x in(205,381): rings(s,x,280+82,16,[(0,360)],5)
    s.place("sflstele",246,280,uid="dig_stele1",flag="c1_stele1",doneFlag="c1_stele1",dialog="dig_stele1"); s.place("sflstele",293,325,uid="dig_stele2",flag="c1_stele2",doneFlag="c1_stele2",dialog="dig_stele2"); s.glow(174,288,414,396,"cool",26)
    # second shaft and the lower gallery, where somebody set up camp
    s.shaft(430,160,280); m.air(414,280,12,8); m.rect(414,279,12,1,"precursorfloor2"); seal(m,452,280)
    s.hall(180,160,240,66,t=6,c=14,pitch=48,bays="p",lamps=False,skirt=0); m.air(416,160,10,8); m.rect(416,159,12,1,"precursorfloor2"); decks(s,160,2,[(260,330,1),(352,418,-1)])
    s.place("sflstele",196,160,uid="dig_stele3",flag="c1_stele3",doneFlag="c1_stele3",dialog="dig_stele3"); s.row(160,[(222,"lunarbasebunk"),(236,"orion_console_4"),(274,"bunkercrate"),(298,"bunkerserver"),(340,"floodlights"),(390,"lunarbasecrate")]); s.place("sflterminal",252,160,uid="dig_log2",reuse=True,dialog="dig_log2"); rings(s,214,196,18,[(0,360)],5); s.glow(186,168,416,220,"fire",24)
    # the chamber of the bell
    F=110; s.hall(474,F,326,196,t=8,c=40,pitch=81,bays="n",lamps=False,skirt=0); C=637
    rings(s,C,F+90,84,[(0,360)],8); rings(s,C,F+90,64,[(20,70),(110,160),(200,250),(290,340)],5); 
    for x in(484,548,722,786): m.rect(x-4,F,9,196,"precursorsloped","bg"); m.rect(x,F,1,196,"slopedshinygold","bg"); s.oct(x-8,F+60,17,8,2,"precursordetail",fg=False); s.oct(x-8,F+128,17,8,2,"precursordetail",fg=False)
    s.place("sflcolossus_clean",532,F); s.place("sflcolossus_clean",742,F)
    m.rect(474,F,44,50,"precursorfloor2")
    for i in range(50): m.rect(518+i,F,1,50-i,"precursorfloor2")
    m.air(452,160,26,10); m.rect(452,159,26,1,"precursorfloor2"); k=(slice(160,170),slice(458,474)); m.bg[k]=m.mid("precursorwall"); m.both(456,170,12,6,"precursorsloped"); m.both(458,152,16,7,"precursorsloped"); s.place("sflgate",463,160,uid="dig_gate",gate=True,doneFlag="c1_steles")
    s.place("sflgreatbell",C,F+34)
    for i in range(4): m.rect(C-22+i*3,F+i,44-i*6,1,"precursorfloor2")
    s.place("sflurn",C,F+4,uid="dig_urn",need=["c1_guard"],flag="c1_urn",doneFlag="c1_urn",dialog="dig_urn",needText=[["none","陶罐四周的地面刚刚亮了一下。有什么东西不希望你碰它。"]])
    for a,e in((584,1),(664,-1)): s.slab(a,F+15,26); s.stairs(a-26,F,14,1,2) if e>0 else s.stairs(a+51,F,14,-1,2)
    for a in(700,760): s.slab(a,F+15,26) if a==760 else None
    s.glow(484,F+10,796,F+190,"cool",28)
    # the way out: a column of light three hundred metres high
    s.shaft(818,F,390); m.air(796,F,18,8); m.rect(796,F-1,20,1,"precursorfloor2"); m.bg[F:F+8,800:812]=m.mid("precursorwall"); s.place("sflgate",807,F,uid="dig_gate2",gate=True,doneFlag="c1_urn"); seal(m,840,F); m.both(806,387,12,14,"exousia_tile17"); m.air(818,390,2,8)
    s.s=dict(FORT); s.hall(852,390,70,28,t=4,c=6,pitch=23,bays="tp",lamps=False,skirt=0); m.air(838,390,16,8); m.rect(838,389,16,1,"exousia_tile2"); s.place("sflbeacon",886,390,uid="dig_exit",reuse=True,warp="InstanceWorld:sflfront"); s.row(390,[(862,"miningsupplies"),(910,"floodlights")]); s.glow(858,396,918,412,"cool",22)
    import dress; dress.dig(s)
    m.stage(38,395,"sflscene","director",scene="/scripts/sfl/scene_dig.config",cell=[38,395]); s.goals={}
    if out is None: return s
    ready(s,out)
    vignette.run(m,"sfldig",None,s); c=m.save(out,"/dungeons/sfl/dig","sfldig",protected=True)
    ev=[{"id":"cp","act":[{"checkpoint":[38,391]}]},{"id":"in","when":{"no":["c1_dig"]},"act":[{"flag":"c1_dig"},{"delay":1,"radio":[["yiluo","我这边只能听见你的脚步声，和……不对，那不是回声。"],["none","井壁不是石头。它是温的。"]]}]},
     {"id":"g1","when":{"enter":[164,276,186,300]},"act":[{"checkpoint":[172,281]},S("sflredrifle","g1",[250,283],2,step=[8,0]),S("sflredblade","g1",[330,283])]},
     {"id":"g2","when":{"enter":[424,156,452,176]},"act":[{"checkpoint":[428,161]},S("sflredheavy","g2",[290,163]),S("sflredrifle","g2",[310,163],2,step=[8,0])]},
     {"id":"steles","when":{"flags":["c1_stele1","c1_stele2","c1_stele3"]},"act":[{"flag":"c1_steles"},{"send":["dig_gate","sfl_open",True]},{"shake":[3,1]},{"radio":[["yiluo","三块碑连起来是一句话：“记得我们的人，请从这边走。”"],["yiluo","最下面那扇门开了。你听，它是自己打开的。"]]}]},
     {"id":"chamber","when":{"enter":[474,154,512,180]},"act":[{"checkpoint":[482,161]},{"radio":[["none","钟悬在半空，没有绳子，没有架子。它比你的船还大，正在轻轻地呼吸。"]]}]},
     {"id":"guard","when":{"enter":[566,106,720,140],"no":["c1_guard"]},"act":[{"radio":[["none","地面上的纹路一格一格亮起来。守钟的东西醒了。"]]},M("sflsentinel","sent",[600,132],delay=1.5),M("sflsentinel","sent",[680,132],delay=2.5),M("sflsentinel","sent",[637,150],delay=7)]},
     {"id":"calm","when":{"dead":"sent","no":["c1_guard"]},"act":[{"flag":"c1_guard"},{"checkpoint":[574,111]},{"delay":1,"radio":[["yiluo","它们停下来了。不是坏了，是……让开了。罐子在台子上。"]]}]},
     {"id":"alarm","when":{"flags":["c1_urn"]},"act":[{"send":["dig_gate2","sfl_open",True]},{"delay":3,"shake":[5,1.5]},{"delay":4,"radio":[["colonel","前线呼叫！赤环全线压过来了，还有一台步行机。我们撑不到天亮！"],["none","远处的钟壁上，第一道纹路亮了起来。只亮了一半。"]]},S("sflredrifle","al",[700,113],2,step=[8,0],delay=3),S("sflredheavy","al",[760,113],delay=6),{"flag":"c1_front"}]},
     {"id":"lift","when":{"flags":["c1_urn"],"enter":[812,106,846,124]},"act":[{"checkpoint":[822,111]}]}]
    json.dump({"events":ev,"targets":[{"when":{"flags":["c1_steles"],"no":["c1_guard"]},"groups":["sent"]}]},open(out+"/scripts/sfl/scene_dig.config","w"),ensure_ascii=False,indent=1); return c
def front(out):
    W,H=1000,300; s=Site(W,H,OLD,19); m=s.m; rng=np.random.default_rng(19); D=160; F=100
    dn=dunes(W,rng,2.4); hx=np.round(curve(W,[(0,190),(40,140),(84,100),(400,100),(460,99),(580,101),(700,104),(860,110),(920,150),(1000,230)])+dn); hx[84:330]=F; terrain(m,hx,rng,depth=20); G=lambda x:int(hx[int(x)])
    # the line fort: a hall under battlements
    s.s=dict(ARK); s.poly([(108,F-10),(108,F+40),(122,F+62),(236,F+62),(252,F+40),(252,F-10)],"exousia_tile17",fg=False)
    s.hall(124,F,118,34,t=6,c=8,pitch=39,bays="wpw",lamps=True,skirt=0); s.door(244,F,6,8); s.hang("sflchandelier",183,F+34); 
    for a in range(120,248,16): m.both(a,F+40,8,5,"aurea_tile1")
    for a,h in((128,46),(214,60)): s.oct(a,F+45,22,h,5,"exousia_tile17",fg=False); s.oct(a+3,F+48,16,h-6,4,"aurea_tile13",fg=False); s.oct(a-3,F+39+h,28,7,2,"aurea_tile1",fg=False); s.oct(a+6,F+h+18,10,12,2,"slopedglasspanel",fg=False)
    decks(s,F,1,[(126,170,1)]); m.start(136,F+1); s.row(F,[(150,A+"deco_8"),(162,A+"storage_9"),(196,"sflglobe") if 0 else (196,A+"mission_2"),(230,"lunarbasecrate")]); s.row(F+15,[(132,"bunkerserver"),(146,"orion_console_4")]); s.person(208,F,"colonel",uid="sfl_colonel",dialogId="colonel_front"); s.glow(130,F+8,238,F+30,"warm",24)
    for x in(110,250): s.place(A+"deco_14",x,F+16) if x==110 else None
    # trenches, with a step at each end
    for x0,x1 in((288,304),(316,332)):
        m.air(x0,F-4,x1-x0,8); m.rect(x0-3,F,3,2,SAND); m.rect(x1,F,3,2,SAND); [m.rect(q,F-2,3,1,"arcana_platform_exoslatePlatform") for q in(x0,x1-3)]; [m.rect(q,F,3,1,"arcana_platform_exoslatePlatform") for q in(x0,x1-3)]
    s.place("sfllocker",264,F,uid="front_box",give=[{"name":"sflchalk","count":200},{"name":"platform","count":60},{"name":"torch","count":20},{"name":"bandage","count":8},{"name":"sflsandbag","count":12}],radio=[["none","军需柜：沙土、平台、火把、绷带，还有十二个沙袋。"]])
    s.place("sflreadyboard",274,F,uid="front_ready",need=["c1_brief2"],flag="c1_ready",doneFlag="c1_ready",needText=[["colonel","先到指挥所来找我。"]],radio=[["colonel","全体就位！天要黑了。"]])
    s.row(F,[(308,"floodlights"),(311,"barbedwire")]); [s.place("tanktrap",x,G(x)) for x in(356,424,540,600)]
    # what the plain is remembered for
    rings(s,640,G(640)-20,104,[(12,70),(80,120),(134,168)],12); rings(s,640,G(640)-20,74,[(30,150)],6); colonnade(s,440,560,G(500)-3,40,30); s.place("sflcolossus_broken",800,G(800)-26)
    y=G(730); s.s=dict(RED); s.hullmass([(690,y-14),(700,y+30),(742,y+48),(780,y+20),(786,y-14)]); m.fg[y:y+60,684:792]=0; s.rip(684,720,y,y+60,-1,9); s.glow(704,y+8,784,y+44,"fire",22)
    import dress; dress.front(s,F,hx)
    m.stage(136,F+6,"sflscene","director",scene="/scripts/sfl/scene_front.config",cell=[136,F+6]); s.goals={"east":(850,G(850)+1),"roof":(140,F+16)}
    if out is None: return s
    ready(s,out)
    vignette.run(m,"sflfront",None,s); c=m.save(out,"/dungeons/sfl/front","sflfront",protected=False)
    E=lambda t,g,x,n=1,**k:S(t,g,[x,G(x)+4],n,step=[7,1],keep=True,params={"scriptConfig":{"advance":314}},**k)
    ev=[{"id":"cp","act":[{"checkpoint":[136,F+1]}]},{"id":"in","when":{"no":["c1_walker"]},"act":[{"flag":"c1_front"},{"delay":1,"radio":[["colonel","你回来了！进来说话，把那个罐子收好。"]]},{"spawn":"npc","type":"sflallyrifle","group":"ally","at":[290,F],"count":3,"step":[12,0],"species":["human","glitch","apex"],"quiet":True,"keep":True}]},
     {"id":"w1","when":{"flags":["c1_ready"],"no":["c1_walker"]},"act":[{"objective":"守住战壕：第一波"},{"radio":[["none","天黑得很快。白沙开始发光，像有人在地下点灯。"]]},E("sflredrifle","w1",490,3,delay=6),E("sflredblade","w1",520,2,delay=10),M("sfldrone","w1",[390,F+28],3,step=[8,2],delay=16,keep=True),E("sflredrifle","w1",510,3,delay=22)]},
     {"id":"w2","when":{"after":["w1",24],"dead":"w1","left":1,"no":["c1_walker"]},"act":[{"objective":"守住战壕：第二波"},{"radio":[["colonel","他们退了……不对，是在让路。炮击！低头！"]]},{"projectile":{"type":"sflshell","at":[310,F+80],"count":5,"jitter":[34,14],"dir":[0.1,-1]},"delay":3},{"projectile":{"type":"sflshell","at":[300,F+80],"count":6,"jitter":[34,14],"dir":[0.1,-1]},"delay":6},E("sflredheavy","w2",500,2,delay=8),E("sflredblade","w2",520,3,delay=10),E("sflredsniper","w2",490,2,delay=12),E("sflredrifle","w2",515,3,delay=22),M("sfldrone","w2",[390,F+28],3,step=[8,2],delay=24,keep=True),{"spawn":"npc","type":"sflsandguard","group":"ally","at":[256,F+3],"count":3,"step":[4,0],"species":"avian","delay":20,"quiet":True},{"delay":21,"radio":[["sande","井让我们来的。它说今晚不该由外乡人独自站着。"]]}]},
     {"id":"boss","when":{"after":["w2",26],"dead":"w2","left":1,"no":["c1_walker"]},"act":[{"objective":"击毁攻城步行机“破门者”"},{"shake":[4,1.4]},{"radio":[["none","地面一下一下地跳。沙丘后面升起一盏红灯，然后是第二盏。"],["enemy","“破门者”就位。元帅说了，伤员一律抬走，剩下的推平。"],["wrench","结构分析：先打腿。没有腿的步行机，学名叫“椅子”。"]]},M("sflwalker","walker",[470,G(470)+16],delay=5,quiet=True,keep=True)]},
     {"id":"boss_help1","when":{"flags":["never"]},"act":[E("sflredrifle","wh",490,2)]},
     {"id":"boss_help2","when":{"flags":["never"]},"act":[M("sfldrone","wh",[420,F+26],3,step=[8,2]),{"radio":[["wrench","腿部：缺席。驾驶舱：露出来了。现在打那盏红灯。"]]}]},
     {"id":"won","when":{"dead":"walker","no":["c1_walker"]},"act":[{"flag":"c1_walker"},{"money":900},{"group":"wh","order":"sfl_remove"},{"delay":2,"radio":[["colonel","……停了。全停了。你听见没有？天亮了。"],["none","怀里的陶罐裂了一道缝。白色的细沙从缝里飘出来，朝着你的脸。"]]},{"delay":13,"fade":"ash"}]},
     {"id":"vision","when":{"unfired":"won","flags":["c1_walker"],"no":["c1_vision"],"after":["cp",4]},"act":[{"delay":16,"fade":"ash"}]},
     {"id":"home","when":{"flags":["c1_vision"]},"act":[{"delay":1,"radio":[["yiluo","你……你刚才站着不动，整整三分钟。你在哭，你知道吗？"],["hawk","我是霍克。把人带回来，马上。"]]},{"delay":12,"warp":"InstanceWorld:sflmorningstar"}]}]
    json.dump({"events":ev,"targets":[{"when":{"flags":["c1_ready"],"no":["c1_walker"]},"groups":["walker","w2","w1"],"at":[350,G(350)+3]}]},open(out+"/scripts/sfl/scene_front.config","w"),ensure_ascii=False,indent=1); return c
