"""晨星号: every district is a world of its own."""
import sys, math, numpy as np
from town import Town, ST, full, E_
O_,AU,RO,LU,BL,AS,RU,HO,WO,HA,MO,NE=["%s_tile"%q for q in("orion","aurea","romantic","lunar","bleuark","astral","runic","horizon","workshop","havencrest","monarch","steelblades")]
P_="arcana_platform_"
# ---- how houses are built
CREAM=ST(shell=RO+"1",back=AU+"16",skirt=AU+"15",edge=AU+"12",post=RO+"2",slab=RO+"3",trim2=AU+"1",roof="hephaestus_tile3",frame=RO+"4",win="exousia_tile28",plat=P_+"stonePlatform",mass=E_+"21",street=AU+"10",inset=E_+"17",dark=AU+"6",rib=E_+"15",fence=E_+"25")
BRICK=dict(CREAM,shell="hephaestus_tile2",back=RO+"1",skirt="hephaestus_tile6",edge=RO+"4",post="hephaestus_tile1",slab="hephaestus_tile3",roof=E_+"8",trim2=RO+"4",frame="hephaestus_tile5")
SLATE=dict(CREAM,shell="monarch_tile5",back="monarch_tile6",skirt="monarch_tile9",edge="monarch_tile3",post="monarch_tile7",slab="monarch_tile6",roof=BL+"7",trim2="monarch_tile9",frame="monarch_tile8")
WOOD=dict(CREAM,shell=LU+"9",back="studio_tile1",skirt="studio_tile2",edge=LU+"10",post=LU+"8",slab="studio_tile7",roof=LU+"11",trim2=LU+"17",frame=LU+"10",plat=P_+"kuromatsuPlatform")
WHITE=dict(CREAM,shell=O_+"10",back=O_+"7",skirt=O_+"5",edge=O_+"13",post=O_+"2",slab=O_+"2",roof=O_+"9",trim2=O_+"2",frame=O_+"9",win=O_+"13",plat=P_+"orionPlatform",street=O_+"2")
UNDER=dict(engine="engine work store cargo bunk foundry",dock="cargo store armory scrap work mess",forge="foundry scrap alchem store work cargo",homes="laundry store bunk cafe pets grocer",market="bar arcade cargo potion scrap records gadget",races="store cargo tea bar kitchen",farm="store green sealab cargo kitchen",academy="lab stacks server clinic store",bridge="barracks armory mess server bunk store")
def below(s):
    if s.name in UNDER: s.under(UNDER[s.name].split())
def finish(s,kind="warm"):
    import anchors
    below(s); s.link(); return anchors.check(s.m,s.name,prune=True)
def homes():
    W,H=1500,400; s=Town("homes",W,H,CREAM,31); S=s.s; m=s.m; Y0=46
    s.hull(Y0,372); s.levels=[Y0]; street=["mi:metroBench","or:deco_11","or:deco_12","mi:vendingMachine_1+mi:vendingMachine_4","xp:deco_27","xp:deco_28","mi:urbanTallPlant_1+mi:metroBench","xp:deco_22","gi:deco_2","ro:deco_5+ro:deco_5","mi:newsStand" if 0 else "au:storage_2","xo:light_1","ro:light_4","sp:deco_1"]
    pool=["home","homecity|kitchen","homeblue","studio","home|kitchen","homelunar","homesand","homecity","library","cafe","homecity|homecity","homeblue|kitchen"]
    ground=["cafe","grocer","florist","laundry","clinic","pets","boutique","noodle","class","records","office"]
    T1,T2=Y0+66,Y0+132
    for a,b,y in((14,470,T1),(1030,W-14,T1),(14,330,T2),(1170,W-14,T2),(560,940,T1)): s.terrace(a,b,y)
    s.shaft(478,Y0,T2,(T1,)); s.shaft(1000,Y0,T2,(T1,))
    st=[CREAM,BRICK,SLATE,WOOD,WHITE]; kw=dict(styles=st,props=street,fh=(10,11),roofs=("flat","gable","gable","flat"))
    s.street_rooms(20,470,Y0,ground+pool,floors=(4,6),**kw); s.street_rooms(1030,W-20,Y0,ground+pool,floors=(4,6),**kw); s.street_rooms(560,940,Y0,ground,floors=(2,4),**dict(kw,keep=((690,810),)))
    for a,b in((20,464),(1036,W-20)): s.street_rooms(a,b,T1,pool,floors=(3,6),**kw)
    s.street_rooms(20,326,T2,pool,floors=(4,7),**kw); s.street_rooms(1174,W-20,T2,pool,floors=(4,7),**kw)
    s.skyline(14,W-14,Y0,120,250,[E_+"21",AU+"6",E_+"17"],[E_+"28",E_+"28",AU+"12"],lit=.5)
    s.ends(Y0); return s

STREET=["mi:metroBench","mi:vendingMachine_1+mi:vendingMachine_4","xp:deco_27","or:deco_4","au:storage_2","xo:light_1"]
DARK=dict(CREAM,shell=E_+"17",back=E_+"12",skirt=E_+"8",edge=O_+"13",post=E_+"15",slab=E_+"13",roof=E_+"8",trim2=E_+"15",frame=E_+"10",win=O_+"13",plat=P_+"exoslatePlatform",street=E_+"2")
PINK=dict(DARK,edge=O_+"14",win=O_+"14",shell=HO+"8",back=HO+"5",post=HO+"9",slab=HO+"12")
GOLDY=dict(CREAM,shell=AU+"1",back=AU+"13",skirt=AU+"15",edge=AU+"4",post=E_+"15",slab=AU+"10",trim2=AU+"11",roof=AU+"9",frame=AU+"6",win=E_+"28",plat=P_+"auricPlatform")
RUST=dict(CREAM,shell=NE+"6",back=NE+"1",skirt=NE+"4",edge=NE+"5",post=NE+"3",slab=NE+"3",trim2=NE+"7",roof=NE+"2",frame=NE+"7",win=WO+"13",plat=P_+"verrostinPlatform",mass=E_+"21",street=NE+"3",inset=NE+"4",dark=E_+"8",rib=NE+"3",line=WO+"13")
TITAN=dict(RUST,shell=WO+"8",back=WO+"6",skirt=WO+"10",edge=WO+"13",post=WO+"3",slab=WO+"3",trim2=WO+"1",roof=WO+"5",frame=WO+"2",street=WO+"10",inset=WO+"2",rib=WO+"6",plat=P_+"exoslatePlatform")
EMBER=dict(RUST,shell="hephaestus_tile5",back="hephaestus_tile2",skirt="hephaestus_tile6",edge=WO+"13",post="hephaestus_tile3",slab="hephaestus_tile4",trim2="hephaestus_tile3",frame="hephaestus_tile3",plat=P_+"netherPlatform",roof="hephaestus_tile1")
SEA=dict(CREAM,shell=BL+"5",back=BL+"4",skirt=BL+"7",edge=BL+"8",post=BL+"3",slab=BL+"2",trim2=BL+"8",roof=BL+"6",frame=BL+"8",win=BL+"12",plat=P_+"atlantisPlatform",mass=BL+"1",street=BL+"3",inset=BL+"6",dark=BL+"7",rib=BL+"7",line=BL+"8")
SAND=dict(CREAM,shell=AS+"13",back=AS+"12",skirt=AS+"5",edge=AS+"8",post=AS+"4",slab=AS+"3",trim2=AS+"8",roof=AS+"9",frame=AS+"7",win=AS+"11",plat=P_+"astralPlatform",street=AS+"3")
HOLY=dict(CREAM,shell=HA+"2",back=HA+"1",skirt=HA+"6",edge=HA+"4",post=HA+"7",slab=HA+"3",trim2=HA+"9",roof=BL+"6",frame=HA+"5",win=AS+"11",plat=P_+"sacredPlatform",mass=MO+"5",street=HA+"9",inset=MO+"6",dark=BL+"7",rib=MO+"7",line=AS+"8")
LEAF=dict(WHITE,shell="elysia_tile4",back="elysia_tile3",skirt="elysia_tile1",edge="elysia_tile2",post=O_+"2",slab="elysia_tile4",trim2="elysia_tile2",roof="elysia_tile2")
BARN=dict(CREAM,shell="studio_tile7",back="studio_tile1",skirt="studio_tile2",edge="studio_tile6",post="studio_tile8",slab="studio_tile2",roof="hephaestus_tile3",trim2="studio_tile2",frame="studio_tile5",plat=P_+"magiwoodPlatform")
ROYAL=dict(CREAM,shell=MO+"8",back=MO+"5",skirt=MO+"4",edge=MO+"3",post=MO+"7",slab=MO+"9",trim2=MO+"10",roof=BL+"7",frame=MO+"10",win=BL+"12",plat=P_+"stonePlatform")
OBSID=dict(DARK,shell=HO+"11",back=HO+"4",skirt=HO+"2",edge=HO+"10",post=HO+"7",slab=HO+"3",trim2=HO+"7",roof=HO+"9",frame=HO+"6",win=HO+"10",plat=P_+"necroiumPlatform",street=HO+"3",mass=HO+"8",inset=HO+"13",dark=HO+"4",rib=HO+"9",line=HO+"10")
APEXY=dict(DARK,shell="exousia_tile16",back=E_+"9",skirt=E_+"11",edge=E_+"20",post=E_+"15",slab=E_+"3",roof=E_+"7",trim2=E_+"20",frame=E_+"10",win=E_+"28")
AZTEC=dict(SAND,shell="aztec",back=AS+"12",skirt=AS+"5",edge="solar_tile2",post="aztec",slab="solar_tile3",trim2="solar_tile2",roof="solar_tile4",frame=AS+"7",win=AS+"14")
FLORA=dict(CREAM,shell="gaea_tile1",back="gaea_tile2",skirt="gaea_tile4",edge="gaea_tile2",post="polar_tile4",slab="gaea_tile3",trim2="polar_tile4",roof="polar_tile4",frame="gaea_tile3",win="elysia_tile2",plat=P_+"robustaPlatform")
def cliff(s,x0,x1,y,h): s.m.both(x0,y,x1-x0,h,s.s["mass"])
def market():
    W,H=1600,400; s=Town("market",W,H,DARK,41); m=s.m; Y=46; s.hull(Y,372,ribs=160); s.levels=[Y]
    neon=["mi:neonSign_1","mi:neonSign_4","or:walldeco_7","mi:neonSign_3","or:walldeco_4","mi:neonSign_6","or:walldeco_9","or:walldeco_5","mi:neonSign_5","or:walldeco_8","mi:tallSign_1","or:walldeco_6","mi:neonSign_7"]
    T=[Y+58,Y+112,Y+168]; 
    for y,sp in zip(T,(((14,640),(940,W-14)),((14,520),(1060,W-14)),((14,360),(1220,W-14)))): [s.terrace(a,b,y,7) for a,b in sp]
    s.shaft(536,Y,T[1],(T[0],)); s.shaft(1036-22,Y,T[1],(T[0],)); s.shaft(366,T[1],T[2],()); s.shaft(1194,T[1],T[2],())
    shops=["cafe","bar","noodle","records","grocer","boutique","spice","cloth","potion","arms","gadget","florist","arcade","tea","pets","studio"]; up=["homecity","arcade","bar","records","homelunar","store","office","kitchen|homecity","noodle","gadget"]
    st=[DARK,PINK,WOOD,SAND,PINK,DARK]; kw=dict(styles=st,fh=(9,11),widths=(24,46),gap=(7,14),props=["lu:deco_9","as:deco_3","as:deco_4","ru:deco_11","ru:deco_12","mi:vendingMachine_2","mi:vendingMachine_3","mi:cafeVendor","lu:chair_3","lu:light_3","cy:deco_1","cy:deco_2","nt:stall_1","st:deco_6","gi:deco_3"],roofs=("flat","flat","pagoda","step"))
    s.street_rooms(20,530,Y,shops,floors=(3,5),**kw); s.street_rooms(1042,W-20,Y,shops,floors=(3,5),**kw)
    s.street_rooms(20,530,T[0],shops+up,floors=(3,5),**kw); s.street_rooms(1042,W-20,T[0],shops+up,floors=(3,5),**kw)
    s.street_rooms(20,360,T[1],up,floors=(3,5),**kw); s.street_rooms(394,520,T[1],up,floors=(3,7),**kw); s.street_rooms(1064,1190,T[1],up,floors=(3,7),**kw); s.street_rooms(1222,W-20,T[1],up,floors=(3,5),**kw)
    s.street_rooms(20,358,T[2],up+shops,floors=(3,8),**kw); s.street_rooms(1222,W-20,T[2],up+shops,floors=(3,8),**kw)
    s.person(700,Y,'siya',uid='sfl_siya',dialogId='siya_ms'); s.block(610,Y,380,76); s.avoid=[(608,992)]
    # 夜市中段，照 Codex 的剖面手工搭：主路 46，艇顶和桥 90，修理台 68
    wood=dict(s.s,plat=P_+"kuromatsuPlatform",edge=LU+"8"); old=s.s; s.s=wood
    s.flight(616,Y,44,1); s.bridge(660,754,90,False)
    for a,b,y in((754,768,89),(768,782,88),(782,794,87),(794,806,86),(806,818,87),(818,832,88),(832,846,89)): m.rect(a,y-1,b-a,1,wood["plat"])
    s.bridge(846,940,90,False); s.bridge(850,963,68,False); s.flight(983,Y,44,-1)
    s.s=old; m.rect(640,T[0]-1,300,1,old["plat"]); s.bridge(520,1060,T[1])
    for x in(660,752,848,938): m.rect(x,91,1,12,E_+"15","bg")            # 吊着桥面的细柱
    for k in range(6): s.mid(["mi:flyingCar_1","mi:flyingVan_1","mi:flyingCarBetter_1","mi:flyingCar_3","mi:flyingCar_5"][k%5],600+k*72,Y+[142,186,210,160,128,200][k],force=True)
    for a,b in((14,628),(972,W-14)): s.skyline(a,b,Y,170,300,[E_+"22",O_+"9",E_+"18",HO+"6"],[O_+"13",O_+"14",E_+"28",O_+"14"],lit=.45)   # 中段留空，看得见远处的船壳城
    for x,y0 in((560,T[0]+20),(1030,T[0]+24)): s.pin("mi:tallSign_1",x,y0)
    s.ends(Y); return s
def races():
    """seven peoples, seven ways to build a street"""
    W,H=1700,400; s=Town("races",W,H,CREAM,43); m=s.m; Y=46; s.hull(Y,372,ribs=170); s.levels=[Y]; T=Y+92; T2=Y+176
    B=[("hylotl",WOOD,["homelunar","noodle","tea","dojo","homelunar|homelunar"],("pagoda",),["lu:deco_4","lu:deco_3","lu:light_3","lu:deco_14","lu:chair_4","lu:deco_1"]),
       ("floran",FLORA,["ruin","green","florist","homesand"],("dome","step"),["ga:deco_6","ga:deco_4","ga:light_2","xp:deco_28","xp:deco_27","ga:deco_5","bush" if 0 else "or:deco_11"]),
       ("glitch",ROYAL,["noble","dining","armory","library","noble|chapel"],("step","gable"),["mo:deco_7","mo:deco_8","mo:deco_6","ca:light_6","mo:deco_10","mo:chair_3"]),
       ("avian",AZTEC,["homesand","spice","palace","stacks"],("step",),["so:pot_1","so:pot_2","so:deco_2","so:deco_3" if 0 else "so:deco_4","ru:light_7","ru:deco_13"]),
       ("apex",APEXY,["redoffice","lab","barracks","homecity","redwork"],("flat",),["xp:deco_7","xo:light_1","xp:deco_25","xh:deco_4","xp:deco_9"]),
       ("novakid",BARN,["bar","home","records","store","arms"],("gable",),["sp:light_1","sp:deco_1","sp:deco_2","mo:deco_7","sp:storage_1","sp:deco_7"]),
       ("human",WHITE,["bunk","cafe","gadget","control","cabin"],("flat","dome"),["or:deco_11","or:deco_6","or:light_3","mi:metroBench","or:deco_18"])]
    n=len(B); span=(W-40)//n
    for i,(nm,st,pool,roofs,props) in enumerate(B):
        a=20+i*span; b=a+span-12; kw=dict(styles=[st],roofs=roofs,props=props,widths=(28,50),gap=(8,14),fh=(10,12)); hi=i%2
        kw["keep"]=((b-60,b-26),); y=T if not hi else T+22; dk=dict(st,mass=st["shell"],inset=st["back"],street=st["slab"]); s.terrace(a,b,y,8,dk); s.terrace(a+24,b-24,y+78,8,dk)
        s.street_rooms(a+4,b-4,Y,pool,floors=(4,7) if hi else (3,5),**kw); s.street_rooms(a+4,b-30,y,pool,floors=(3,5),**kw); s.scatter(b-28,b-4,y,props,1)
        yy=y+78; s.street_rooms(a+30,b-30,yy,pool,floors=(3,6),**kw); s.shaft(b-54,Y,yy,(y,))
    for i in range(n-1): s.bridge(20+(i+1)*span-12,20+(i+1)*span,T,False)
    s.skyline(14,W-14,Y,150,280,[E_+"21",AU+"6",O_+"9"],[E_+"28",AS+"14",O_+"13"],lit=.4); s.ends(Y); return s

def engine():
    W,H=1500,420; s=Town("engine",W,H,RUST,51); m=s.m; Y=46; s.hull(Y,392,ribs=150); s.levels=[Y]; T1,T2,T3=Y+76,Y+160,Y+240
    for a,b in((14,300),(1200,W-14)): s.terrace(a,b,T1); s.terrace(a,b,T2); s.terrace(a,b,T3)
    s.terrace(370,1130,T1,10); s.terrace(480,1020,T2+14,10)
    kw=dict(styles=[RUST,TITAN,TITAN],fh=(10,12),widths=(34,58),props=["wo:deco_18","sb:deco_6","wo:deco_17","sb:storage_10","xp:deco_8","wo:container_12","wo:deco_9","mi:yellowScaffold"],roofs=("flat","step"),gap=(8,14))
    P=["engine","control","work","store","bunk|mess","foundry","server|control","engine|work","chapel","barracks|barracks"]
    for a,b in((20,300),(1204,W-20)):
        for y in(Y,T1,T2,T3): s.street_rooms(a,b,y,P,floors=(4,6) if y<T3 else (3,6),**kw)
    s.shaft(316,Y,T3,(T1,T2)); s.shaft(1164,Y,T3,(T1,T2)); s.bridge(341,370,T1); s.bridge(1130,1161,T1); s.bridge(341,480,T2,False); s.bridge(1020,1161,T2,False); s.flight(465,T2,14,1); s.flight(1034,T2,14,-1)
    # nine hearts on three gantries
    for y,xs in((Y,(430,560,750,940,1070)),(T1,(470,610,890,1030)),(T2+14,(560,750,940))):
        for x in xs:
            for q in(-34,30): m.rect(x+q,y,4,74,NE+"3","bg"); m.rect(x+q+1,y,1,74,WO+"13","bg")
            s.ring(x,y+35,34,44,NE+"7"); s.ring(x,y+35,36,38,WO+"13"); s.beam(x,y+66,x,y+84,9,NE+"4"); s.mid("sflreactor",x,y,force=True)
        s.scatter(xs[0]-52,xs[-1]+52,y,["wo:console_2","wo:deco_3","sb:deco_6","wo:deco_2","xt:console_1","wo:deco_16","wo:deco_6","sb:storage_8"],.8,(6,14))
    for x in range(400,1120,24): m.rect(x,T2+90,8,H-T2-100,NE+"4","bg"); m.rect(x+3,T2+90,2,H-T2-100,WO+"13" if x%48 else HO+"10","bg")
    s.skyline(14,W-14,Y,150,330,[NE+"4",WO+"6",E_+"21"],[WO+"13",WO+"13",E_+"28"],lit=.3); s.ends(Y); return s
def dock():
    W,H=1700,420; s=Town("dock",W,H,GOLDY,52); m=s.m; Y=46; s.hull(Y,392,ribs=170); s.levels=[Y]; T1,T2,T3=Y+70,Y+140,Y+214
    for y in(T1,T2,T3): s.terrace(14,330,y); s.terrace(1330,W-14,y)
    s.terrace(470,1190,T1+6,10); s.terrace(560,1100,T2+16,10)
    kw=dict(fh=(10,12),widths=(32,58),roofs=("flat","flat","step"),gap=(8,14),props=["au:storage_3","au:storage_13","au:deco_7","xh:storage_5","wo:container_15","au:deco_4","or:storage_7","mi:largeOutpostCrate"])
    A=["cabin|mess","control","store|store","bunk|bunk","office|office","armory","cafe|mess","gadget|store","clinic"]; B=["work|store","cargo","engine|work","cargo","foundry|work","server|control","cargo"]
    for y in(Y,T1,T2,T3): s.street_rooms(20,328,y,A,styles=[GOLDY,WHITE],floors=(3,5),**kw); s.street_rooms(1334,W-20,y,B,styles=[GOLDY,TITAN],floors=(3,5),**kw)
    s.shaft(346,Y,T3,(T1,T2)); s.shaft(1292,Y,T3,(T1,T2)); s.bridge(371,470,T1,False); s.flight(464,T1,6,1); s.bridge(1190,1289,T1,False); s.flight(1195,T1,6,-1); s.bridge(371,560,T2,False); s.flight(545,T2,16,1); s.bridge(1100,1289,T2,False); s.flight(1115,T2,16,-1)
    # berths: ships in cradles, cranes behind them
    k=0
    for y,xs in((Y,(440,540,1100)),(T1+6,(520,640,790,900,1030,1130)),(T2+16,(620,760,900,1040))):
        for x in xs:
            for q in(-34,30): m.rect(x+q,y,4,54,E_+"15","bg"); m.rect(x+q+1,y,1,54,AU+"4","bg")
            m.rect(x-42,y+54,84,4,E_+"17","bg"); m.rect(x-42,y+56,84,1,AU+"12","bg"); m.rect(x-3,y+34,5,20,E_+"10","bg")
            s.mid("sflfrigatedock",x,y,force=True); s.block(x-29,y,58,25); k+=1
    s.scatter(476,1186,T1+6,["au:storage_3","wo:container_4","au:crafting_1" if 0 else "au:storage_9","or:model_2" if 0 else "au:deco_8","wo:deco_16","xh:storage_4"],.9,(1,5)); s.scatter(566,1096,T2+16,["au:storage_3","wo:container_4","au:storage_9","au:deco_8","wo:deco_16"],.9,(1,5))
    # your berth
    c=770; s.mid("sflfrigatedock",c,Y,force=True); s.block(c-30,Y,60,25); s.mid("sflcontrol",c+40,Y,uid="ms_launch",reuse=True,dialog="ms_launch"); s.person(c+50,Y,"wrench",uid="sfl_wrench",dialogId="wrench_ms"); s.mid("sflarmory",c+66,Y,uid="ms_armory"); m.start(c+90,Y+1); s.mid("sflbeacon",c+98,Y,uid="ms_beacon",interactive=False); s.block(c+30,Y,74,16)
    s.scatter(590,720,Y,["au:deco_20","au:mission_2","au:chair_2","gi:deco_2","au:storage_9"],.9,(2,6)); s.scatter(964,1028,Y,["au:deco_20","au:chair_2","gi:deco_2","au:store_1","au:storage_12"],.9,(2,6))
    # 十五号空泊位：只有托架、黄鸭灯和一位清扫员。右边是医疗登舰坡道，画在背景里，前面照常走路
    s.block(720,Y,156,60); s.block(872,Y,76,60); s.person(905,Y,"sweeper",uid="dock_sweeper",dialogId="dock_sweeper")
    s.poly([(1160,Y),(1262,Y),(1262,Y+30),(1250,Y+30)],AU+"13",fg=False); s.beam(1160,Y,1250,Y+30,2,AU+"4"); m.rect(1250,Y+30,30,2,AU+"4","bg")
    for x in range(1180,1250,18): m.rect(x,Y,2,(x-1160)//3,E_+"15","bg")
    for x,y in((480,Y+44),(680,Y+48),(860,Y+42),(980,Y+52)): s.pin(["mi:flyingVan_1","mi:flyingVan_2","mi:flyingCar_1"][x%3],x,y,force=True)
    s.skyline(14,470,Y,150,330,[AU+"13",AU+"6",E_+"17"],[E_+"28",O_+"13"],lit=.35); s.skyline(1190,W-14,Y,150,330,[AU+"13",AU+"6",E_+"17"],[E_+"28",O_+"13"],lit=.35); s.ends(Y); return s
def forge():
    W,H=1500,420; s=Town("forge",W,H,EMBER,53); m=s.m; Y=46; s.hull(Y,392,ribs=150); s.levels=[Y]; T1,T2,T3=Y+72,Y+148,Y+226
    for y in(T1,T2,T3): s.terrace(14,360,y); s.terrace(1140,W-14,y)
    s.terrace(440,1060,T1+8,12); s.terrace(520,980,T2+20,12)
    kw=dict(styles=[EMBER,RUST,BRICK,TITAN],fh=(11,14),widths=(38,64),roofs=("flat","step","gable"),gap=(8,14),props=["sb:storage_10","sb:storage_5","wo:deco_11","wo:deco_12","he:deco_3","he:deco_1","ho:deco_7","auto:foundry_1","sb:canister_1","an:deco_1"])
    P=["foundry","work","scrap","foundry|store","alchem","work|armory","bar|mess","bunk|homecity","foundry","engine"]
    for y in(Y,T1,T2,T3): s.street_rooms(20,356,y,P,floors=(3,5),**kw); s.street_rooms(1144,W-20,y,P,floors=(3,5),**kw)
    s.shaft(376,Y,T3,(T1,T2)); s.shaft(1102,Y,T3,(T1,T2)); s.bridge(401,440,T1,False); s.flight(432,T1,8,1); s.bridge(1060,1099,T1,False); s.flight(1067,T1,8,-1); s.bridge(401,520,T2,False); s.flight(500,T2,20,1); s.bridge(980,1099,T2,False); s.flight(999,T2,20,-1)
    for y,xs in((Y,(470,560,650,750,850,940,1030)),(T1+8,(500,620,750,880,1000)),(T2+20,(600,750,900))):
        for x in xs:
            m.rect(x-24,y+58,4,24,NE+"7","bg"); m.rect(x+20,y+58,4,24,NE+"7","bg"); s.oct(x-26,y+1,52,60,6,NE+"4",fg=False); s.oct(x-24,y+3,48,56,5,E_+"8",fg=False); s.mid("sflcrucible",x,y,force=True)
        s.scatter(xs[0]-28,xs[-1]+28,y,["ho:deco_7","wo:deco_12","sb:storage_9","he:deco_1","wo:deco_16","sb:storage_7","xe:crate_2"],.8,(2,8)); m.rect(xs[0]-28,y+62,xs[-1]-xs[0]+56,3,NE+"7","bg"); m.rect(xs[0]-28,y+63,xs[-1]-xs[0]+56,1,WO+"13","bg")
    for x in range(470,1040,46): m.rect(x,T2+92,12,H-T2-100,"hephaestus_tile6","bg"); m.rect(x+5,T2+92,2,H-T2-100,WO+"13","bg")
    s.skyline(14,W-14,Y,170,330,["hephaestus_tile6",NE+"4",E_+"8"],[WO+"13",WO+"13","exousia_tile20"],lit=.35); s.ends(Y); return s

def soil(s,x0,x1,y,depth,amp=0,mat="dirt",mod="grass",seed=1,dead=()):
    """uneven ground; returns the surface height of every column"""
    m=s.m; xs=np.arange(s.W); hh=y+amp*np.sin(xs/31.+seed)+amp*.6*np.sin(xs/13.+seed*2)
    for a,b in dead: hh=np.where((xs>=a)&(xs<b),y,hh)
    for _ in range(10): hh=(np.roll(hh,1)+hh+np.roll(hh,-1))/3
    h=np.round(hh).astype(int)
    for a,b in dead: h[a:b]=y
    for x in range(x0,x1): m.rect(x,y-depth,1,h[x]-y+depth,mat); m.rect(x,y-depth,1,h[x]-y+depth,mat,"bg"); m.set(x,h[x]-1,(mat,mod)); m.rect(x,h[x],1,1,None) 
    return h
def plant(s,n,cx,h,flat=True):
    """a thing on uneven ground: the ground under it is levelled first"""
    from town import dims
    n=full(n); x0,_,x1,_=dims(n); w=min(x1-x0,14); a=int(h[cx-w//2-1:cx+w//2+2].min())
    if s.occ[a:a+6,cx-w//2:cx+w//2].any(): return
    for q in range(cx-w//2-1,cx+w//2+2):
        if h[q]>a: s.m.rect(q,a,1,h[q]-a,None); s.m.set(q,a-1,("dirt","grass")); h[q]=a
    return s.mid(n,cx,a,force=(x1-x0)>14)
def bigtree(s,cx,y,h,leaf,trunk,seed):
    """a tree of blocks on the back wall; it never stands in the way"""
    m=s.m; r=np.random.default_rng(seed); X=np.arange(m.w)[None,:]; Y_=np.arange(m.h)[:,None]; lean=r.uniform(-.18,.18); w0=h*.07; new=np.zeros_like(m.bg)
    for j in range(int(h*.8)): t=j/(h*.8); c=cx+lean*j+math.sin(t*4+seed)*h*.03; w=w0*(1.25-t)+max(0,.12-t)*h*.5; a,b=int(c-w),int(c+w)+1; new[y+j,max(0,a):b]=m.mid(trunk)
    for k in range(15): q=r.uniform(0,6.28); d=r.uniform(.1,1); ex=cx+lean*h*.7+math.cos(q)*d*h*.36; ey=y+h*.74+math.sin(q)*d*h*.2; R=h*r.uniform(.09,.17); new[((X-ex)**2+((Y_-ey)*1.35)**2+18*np.sin(X*.7+k)*np.cos(Y_*.6))<R*R]=m.mid(leaf[k%len(leaf)])
    k=(new>0)&((m.bg==0)|np.isin(m.bg,[m.mid(q) for q in(MO+"7",AS+"8")]))&(np.arange(m.h)[:,None]<m.h-20); m.bg[k]=new[k]
PINKS=[LU+"14",LU+"16"]; GREENS=["jadeMorass_tile2","evoaquatic_tile1"]; GOLDS=["goldenForest_tile2","solarized_tile3"]; TEALS=["glowtear_tile2","arcaneForest_tile1"]
def garden():
    W,H=1600,420; s=Town("garden",W,H,HOLY,61); m=s.m; Y=70; s.levels=[Y]; S=s.s
    # glass dome over the whole length
    m.rect(0,0,W,Y-10,S["mass"]); m.rect(0,0,W,Y-10,S["mass"],"bg"); X=np.arange(W); r=np.clip(1-((X-W/2)/(W/2+40))**2,0,1)**.5; top=(Y+90+ (H-Y-110)*r).astype(int)
    for x in range(W): m.rect(x,top[x],1,H-top[x],S["mass"]); m.rect(x,top[x],1,H-top[x],S["mass"],"bg"); m.rect(x,top[x],1,4,S["shell"]); m.rect(x,top[x]+4,1,1,AS+"8")
    for x in range(0,W+1,80):
        for y in range(Y,int(top[min(W-1,x)]),1): q=int(x+(x-W/2)*-.10*((y-Y)/300)); m.rect(q-2,y,4,1,MO+"7","bg"); m.rect(q,y,1,1,AS+"8","bg")
    for y in(Y+70,Y+140,Y+210,Y+280): [m.rect(x,y,1,3,MO+"7","bg") for x in range(W) if y<top[x]]
    pond=[(560,700),(1010,1090)]; h=soil(s,14,W-14,Y,12,2.4,dead=[(14,40),(W-40,W-14),(360,392),(1206,1238)]+[(a-3,b+3) for a,b in pond])
    for a,b in pond:
        for x in range(a,b): z=int(round(8*math.sin((x-a)/(b-a)*math.pi)))+1; m.rect(x,Y-1-z,1,z+1,None); m.set(x,Y-2-z,("sand",)); m.liquid(x,Y-1-z,1,z,"water")
        m.rect(a,Y-1,b-a,1,P_+"magiwoodPlatform"); s.block(a-2,Y,b-a+4,3)
    # floating gardens, reached by two shafts
    isl=[(300,560,Y+76),(1040,1300,Y+76),(120,340,Y+150),(1260,1480,Y+150),(640,960,Y+128),(420,620,Y+206),(980,1180,Y+206)]; IH=[]
    for a,b,y in isl:
        c=(a+b)/2; 
        for x in range(a,b): d=int(8+16*(1-((x-c)/((b-a)/2))**2)); m.both(x,y-d,1,d,"dirt"); m.set(x,y-d,(BL+"1",)); m.set(x,y-1,("dirt","grass"))
        IH.append(y)
    s.shaft(364,Y,Y+206,(Y+76,Y+150)); s.shaft(1210,Y,Y+206,(Y+76,Y+150)); s.bridge(340,361,Y+150,False); s.bridge(1235,1260,Y+150,False); s.bridge(389,420,Y+206,False); s.bridge(1180,1207,Y+206,False)
    s.bridge(560,640,Y+76,False); s.flight(588,Y+76,52,1); s.bridge(960,1040,Y+76,False); s.flight(1011,Y+76,52,-1)
    kw=dict(styles=[HOLY,BARN,WOOD,LEAF],fh=(10,11),widths=(28,42),roofs=("pagoda","gable","dome","gable"),gap=(20,34),up=0); G=["tea","florist","green","cafe","chapel","library","homesand","studio","dojo","home"]
    pr=["or:deco_11","or:deco_12","lu:deco_4","xp:deco_28","xp:deco_27","ha:deco_7","ha:chair_3","as:deco_10","gl:deco_1","xp:deco_29","ae:deco_2","sp:light_2"]
    # one very old tree, and the pavilions around it
    for a,b,y in isl: s.occ[y-26:y,a:b]=True; s.street_rooms(a+8,b-8,y,G,floors=(1,4),props=pr,keep=((358,394),(1204,1240)) if y==Y+76 else (),**kw) if (a,b)!=(640,960) else None
    c=800; y=Y+128; s.put("sfltree1",c-26,y,force=True); s.put("sfltree2",c-90,y,force=True); s.put("sfltree3",c+62,y,force=True); s.scatter(645,955,y,pr,.8,(1,5))
    for a,b in((60,350),(410,550),(710,1000),(1100,1200),(1250,1540)):
        x=a+20
        while x<b-10:
            n=s.pick(["sfltree2","sfltree3","or:deco_11","or:deco_12","sfltree1","lu:deco_4","ha:deco_6","xp:deco_28","HOUSE","HOUSE","ae:pillar_5"]) 
            if n=="HOUSE" and x+38<b:
                w=int(s.rng.integers(28,38)); yy=int(h[x-3:x+w+3].min())
                for q in range(x-3,x+w+3): m.rect(q,yy,1,8,None); m.set(q,yy-1,("dirt","grass")); h[q]=yy
                s.house(x,yy,w,[s.pick(G) for _ in range(int(s.rng.integers(1,4)))],10,s.pick([HOLY,BARN,WOOD]),s.pick(["pagoda","gable","dome"])); x+=w+14; continue
            if n=="HOUSE": n="sfltree3"
            w=14 if not n.startswith("sfltree") else (40 if n[-1]=="1" else 18); plant(s,n,x+w//2,h); x+=w+int(s.rng.integers(0,6))
        for x in range(a+4,b-4,9): plant(s,s.pick(["xp:deco_19","xp:deco_20","xp:deco_21","xp:deco_27","or:deco_4","ae:deco_1","ha:chair_3","sp:deco_2","gl:deco_3","xp:deco_26"]),x,h)
    for k,x in enumerate(range(50,W-40,62)): bigtree(s,x+int(s.rng.integers(-14,14)),Y-3,int(s.rng.integers(52,112)),[GREENS,PINKS,GREENS,GOLDS,GREENS,TEALS][k%6],["studio_tile8","arcana_tile8",LU+"8"][k%3],k+1)
    for k,(a,b,y) in enumerate(isl): [bigtree(s,int(a+(b-a)*f),y-2,int(q),[PINKS,GOLDS,GREENS,TEALS][(k+j)%4],"studio_tile8",40+k*3+j) for j,(f,q) in enumerate(((.2,46),(.5,58),(.8,40)))]
    for x in range(16,W-17):    # a step on every ledge that is too high for a jump
        d=int(h[x+1]-h[x]); lo,q,up=(x,-1,h[x]) if d>0 else (x+1,1,h[x+1])
        if abs(d)>2 and not any(a-2<x<b+2 for a,b in pond): [m.set(lo+q*j,up+abs(d)//2,(P_+"magiwoodPlatform",)) for j in range(3) if not m.fg[up+abs(d)//2,lo+q*j]]
    for k in range(70): x=int(s.rng.integers(40,W-40)); y=int(s.rng.integers(Y+20,Y+290)); (y<top[x]-8 and not s.occ[y-3:y+6,x-3:x+6].any()) and s.put("sflorb",x,y)
    s.ends(Y); return s
def cathedral():
    W,H=1500,440; s=Town("cathedral",W,H,HOLY,62); m=s.m; Y=110; S=s.s; s.hull(Y,412,ribs=150); s.levels=[Y,30]
    # crypt under the nave: two long galleries
    C=30; m.rect(60,C,1380,60,None); m.rect(60,C,1380,60,E_+"22","bg"); m.rect(60,C-1,1380,1,HA+"9"); s.pillars(90,1430,C,C+60,60,7); T=C+30
    for a,b in((60,420),(560,940),(1080,1440)): m.rect(a,T-3,b-a,3,MO+"5"); m.rect(a,T-1,b-a,1,HA+"9")
    for a,b in((66,416),(566,934),(1086,1434)):
        for y,hh in((C,24),(T,27)):
            for x in range(a,b-40,46): s.furnish(x,x+42,y,hh if hh<26 else 22,["crypt","scribe","crypt","stacks","crypt"][(x//46+y)%5],gap=(1,3))
    for x,d in((424,1),(556,-1),(944,1),(1076,-1)): s.flight(x+(6 if d>0 else -6),C,30,d); m.rect(min(x,x+36*d),T-1,6,1,S["plat"]) if 0 else None
    for a,b in((420,456),(526,560),(940,976),(1046,1080)): s.bridge(a,b,T,False)
    s.shaft(480,C,Y,()); s.shaft(998,C,Y,())
    # the nave
    x0,w,h=430,640,236; s.hall(x0,Y,w,h,t=10,c=40,pitch=80,bays="n",lamps=False,low=5); s.occ[Y+h-30:Y+h+12,x0:x0+w]=True
    for q in(x0-10,x0+w): m.rect(q,Y,10,14,None); m.rect(q,Y,10,14,S["dark"],"bg"); m.rect(q,Y-1,10,1,S["street"])
    for i in range(8):
        c=x0+40+i*80
        if i in(3,4): continue
        for yy,hh in((Y+14,86),(Y+112,86)):
            s.oct(c-24,yy,48,hh,0,S["rib"],fg=False,ct=20); s.oct(c-20,yy+3,40,hh-6,0,BL+"7",fg=False,ct=18)
            for j in(0,1): s.mid("sflglass%d"%(1+(i+j)%2),c-10,yy+4+j*36,force=True); s.mid("sflglass%d"%(2-(i+j)%2),c+10,yy+4+j*36,force=True)
    for i in range(1,8): q=x0+i*80; m.rect(q-4,Y,9,h-30,S["rib"],"bg"); m.rect(q-1,Y,3,h-30,AS+"8","bg"); s.poly([(q-30,Y+h),(q+31,Y+h),(q+5,Y+h-44),(q-4,Y+h-44)],S["rib"],fg=False)
    s.ring(750,Y+176,26,34,AS+"8"); s.mid("sflrose",750,Y+156,force=True)
    for q in(690,810): s.ring(q,Y+120,20,26,AS+"8"); s.mid("sflrose",q,Y+100,force=True)
    for i in range(4): m.rect(712+i*4,Y+i,76-i*8,1,HA+"9")
    s.mid("sflstatue",750,Y+4,force=True); s.mid("sflterminal",704,Y,uid="ms_names",reuse=True,dialog="ms_names"); s.hang("mo:deco_9",650,Y+h-2); 
    for i in range(8): s.hang("sflchandelier",x0+40+i*80,Y+h-(0 if 0<i<7 else 34),force=True) if i not in(3,4) else None
    s.scatter(446,696,Y,["ha:chair_3","ha:chair_3","as:chair_1","ha:chair_3","gl:deco_2"],1,(1,2)); s.scatter(806,1056,Y,["ha:chair_3","ha:chair_3","as:chair_1","ha:chair_3","gl:deco_2"],1,(1,2))
    for a,b,d in((432,560,1),(940,1068,-1)):
        for k in range(1,4): s.bridge(a,b,Y+k*44); s.scatter(a+22 if d>0 else a+2,b-2 if d>0 else b-22,Y+k*44,["ha:storage_2","ha:bookcase_1","gl:deco_2","ha:table_3+ha:chair_2","ar:light_2","ha:deco_3"],.9,(1,4))
    s.shaft(446,Y,Y+132,(Y+44,Y+88),case=False); s.shaft(1032,Y,Y+132,(Y+44,Y+88),case=False)
    # monks' quarters left and right
    kw=dict(styles=[HOLY,ROYAL,SEA,HOLY],fh=(10,13),widths=(34,56),roofs=("gable","dome","gable"),gap=(9,16),props=["ha:deco_1","ha:chair_3","or:deco_11","mo:deco_6","ae:deco_3","ae:pillar_4","gl:deco_2","ha:pillar_1","ha:deco_7"]); G=["scribe","chapel","library","bunk","scribe|chapel","stacks","kitchen","dining","studio","homeblue"]
    T1,T2=Y+84,Y+168
    for a,b in((14,370),(1130,W-14)): s.terrace(a,b,T1); s.terrace(a,b,T2) ; s.street_rooms(a+6,b-4,Y,G,floors=(3,6),**kw); s.street_rooms(a+6,b-4,T1,G,floors=(3,6),**kw); s.street_rooms(a+6,b-4,T2,G,floors=(3,8),**kw)
    s.shaft(388,Y,T2,(T1,)); s.shaft(1090,Y,T2,(T1,))
    s.skyline(14,W-14,Y,140,270,[MO+"5",BL+"7",E_+"21"],[AS+"11",E_+"28"],lit=.35); s.ends(Y); return s
def farm():
    W,H=1500,400; s=Town("farm",W,H,LEAF,63); m=s.m; Y=54; S=s.s; s.hull(Y-8,372,ribs=150); s.levels=[Y]
    crops=["wheat","corn","or:deco_10","or:deco_7","or:deco_8","ly:deco_3","or:deco_4","xp:deco_25","ly:deco_2","xp:deco_29","as:deco_9"]; crops=crops[2:]
    h=soil(s,14,W-14,Y,8,1,seed=3,dead=[(330,372),(1130,1172)])
    kw=dict(styles=[BARN,LEAF,BARN,CREAM],fh=(10,12),widths=(32,52),roofs=("gable","gable","dome"),gap=(16,30),up=0,props=["sp:storage_1","mo:deco_7","mo:deco_8","sp:deco_7","or:deco_10","ly:storage_1","ly:storage_9"]); G=["green","kitchen","store","home","grocer","tea","green|store","pets","homecity","cafe"]
    def level(a,b,y):
        g=y>Y; 
        if g: s.terrace(a,b,y,9); m.rect(a+2,y-4,b-a-4,4,"dirt"); m.rect(a+2,y-1,b-a-4,1,("dirt","grass"))
        s.street_rooms(a+6,min(b-4,a+130),y,G,floors=(2,4),**kw); x=a+134
        while x<b-8:
            n=s.pick(crops); k=int(s.rng.integers(3,7))
            for _ in range(k):
                w=s.put(n,x,y); x+=max(2,w)
                if x>b-8: break
            x+=2
        for x in range(a+140,b-10,26):
            if g or 1: q=y+30; m.rect(x-3,q+1,12,1,S["rib"]); s.hang("or:light_8",x+3,q+1)
    for x in range(14,W-14): m.fg[Y:Y+4,x]=0; m.set(x,Y-1,("dirt","grass"))
    ys=[Y,Y+62,Y+124,Y+186]
    for y in ys: level(14,322,y); level(1180,W-14,y) if 0 else None
    for y in ys: level(1180,W-14,y)
    s.shaft(335,Y,ys[3],ys[1:3]); s.shaft(1142,Y,ys[3],ys[1:3])
    # hanging fields over the fish pond
    for a,b,y in((400,720,Y+70),(780,1100,Y+70),(470,1030,Y+140)): level(a,b,y)
    for a,b,y in((360,400,ys[1]),(1100,1139,ys[1]),(360,470,ys[2]),(1030,1139,ys[2])): s.bridge(a,b,y,False)
    s.flight(393,ys[1],8,1); s.flight(1106,ys[1],8,-1); s.flight(454,ys[2],16,1); s.flight(1045,ys[2],16,-1); s.bridge(720,780,Y+70)
    for x in range(520,980): z=int(round(20*min(1,min(x-520,979-x)/26)))+1; m.rect(x,Y-1-z,1,z+1,None); m.rect(x,Y-1-z,1,z,"dirt","bg"); m.set(x,Y-2-z,("sand",)); m.liquid(x,Y-1-z,1,z,"water")
    m.rect(520,Y-1,460,1,P_+"magiwoodPlatform"); s.scatter(400,1100,Y,["sp:light_2","sp:storage_1","mo:deco_7","or:deco_11","or:deco_12","ly:storage_2","sp:deco_1","mi:metroBench"],.7,(4,14))
    for x in(560,700,820,930): s.house(x,Y,30,[s.pick(["kitchen","tea","cafe","store"])],10,BARN,"gable")
    for x in range(75,W-60,75): m.rect(x-14,330,28,3,O_+"10"); m.rect(x-12,329,24,1,E_+"28"); [m.obj(x+q,328,"sfllight_day") for q in(-8,0,8)]; s.beam(x,333,x,370,3,O_+"7")
    s.skyline(14,W-14,Y,90,200,["elysia_tile3",O_+"5","elysia_tile1"],[O_+"13",E_+"28"],lit=.4); s.ends(Y); return s

def academy():
    W,H=1600,420; s=Town("academy",W,H,WHITE,64); m=s.m; Y=46; S=s.s; s.s.update(mass=E_+"19",inset=O_+"10",rib=O_+"7",line=O_+"13",trim2=O_+"2"); s.hull(Y,392,ribs=160); s.levels=[Y]; T1,T2,T3=Y+70,Y+140,Y+212
    kw=dict(fh=(10,12),widths=(34,60),gap=(8,16),props=["or:deco_11","or:deco_12","mi:metroBench","or:light_3","or:deco_18","or:deco_4","or:chair_2","or:deco_5"])
    A=["class|class","library","lab","class","server|control","bunk|bunk","cafe","studio","stacks","lab|lab","library|office"]; B=["clinic|clinic","clinic","lab","office|clinic","clinic|lab","cafe","green","bunk|bunk","clinic","sealab"]
    for y in(T1,T2,T3): s.terrace(14,430,y); s.terrace(1170,W-14,y)
    for y in(Y,T1,T2,T3): s.street_rooms(20,426,y,A,styles=[WHITE,WHITE,SEA],roofs=("flat","dome","step"),floors=(4,6),**kw); s.street_rooms(1174,W-20,y,B,styles=[LEAF,WHITE],roofs=("flat","flat","dome"),floors=(4,6),**kw)
    s.shaft(446,Y,T3,(T1,T2)); s.shaft(1132,Y,T3,(T1,T2))
    # the great library tower on the left of the quad, the ward tower on the right, the observatory between them
    for x,st,K1,rf in((520,SEA,["library|library","stacks|stacks","library|scribe","stacks|library","library|class","stacks|stacks","library|office","library|library","stacks|class"],"dome"),(1000,LEAF,["clinic|clinic|clinic","office|lab|clinic","clinic|clinic|clinic","lab|clinic|lab","clinic|green|clinic","clinic|clinic|office","lab|lab|clinic","clinic|mess|clinic","bunk|bunk|clinic"],"dome")): s.house(x,Y,92,K1,13,st,rf,up=0)
    s.terrace(650,960,Y+88,10); y=Y+88
    s.house(676,y,52,["class|class","lab|lab","control|control"],12,WHITE,"dome"); s.house(884,y,52,["sealab|sealab","lab|class","server|server"],12,WHITE,"dome")
    r=46; c=806; s.ring(c,y+60,r,r+6,O_+"10"); s.ring(c,y+60,r+2,r+3,O_+"13"); s.ring(c,y+60,0,r,O_+"9"); [s.pin("mi:mapHologram",c+q,y+70+(q%7)*3) for q in(-24,-8,8,24)]; s.mid("sflglobe",c,y,force=True)
    for q in(-44,30): m.rect(c+q,y,6,24,O_+"7","bg"); 
    s.scatter(735,880,y,["as:telescope_1","or:console_1","or:chair_2","or:server_2","or:model_2","or:console_4"],.9,(1,4))
    s.shaft(628,Y,y,()); s.shaft(964,Y,y,()) if 0 else None; s.bridge(610,625,y,False) if 0 else None
    # the quad
    s.mid("sflstatue",806,Y,force=True); s.scatter(660,960,Y,["or:deco_11","or:deco_12","xp:deco_28","mi:metroBench","or:light_3","xp:deco_27","or:deco_5","or:chair_2","or:deco_3"],.95,(1,5))
    for x in(700,900): s.billboard(x,Y+30,60,34,["mi:mapHologram","or:wireddeco_8","mi:mapHologram","or:poster_3"],O_+"7",O_+"9")
    s.skyline(14,W-14,Y,170,310,[O_+"5",O_+"9",E_+"17"],[O_+"13",O_+"13","elysia_tile2"],lit=.4); s.ends(Y); return s
def archive():
    W,H=1600,430; s=Town("archive",W,H,OBSID,65); m=s.m; Y=96; S=s.s; s.hull(Y,402,ribs=160); s.levels=[Y]; T1,T2,T3=Y+78,Y+156,Y+228
    kw=dict(fh=(11,13),widths=(40,70),gap=(8,14),props=["precursorobelisk","precursorcrystal2","ho:deco_4","bl:deco_7","bl:deco_8","bl:deco_9","ho:deco_3","precursorpillar1","ho:canister_2","ab:light_3","ar:light_5"])
    P=["precursor","stacks|stacks","sealab","library","precursor|precursor","stacks","scribe|stacks","sealab|library","server|control","library|library"]
    for y in(T1,T2,T3): s.terrace(14,440,y); s.terrace(1160,W-14,y)
    for y in(Y,T1,T2,T3): s.street_rooms(20,436,y,P,styles=[OBSID,SEA,OBSID,SAND],roofs=("step","flat","dome"),floors=(4,6),**kw); s.street_rooms(1164,W-20,y,P,styles=[SEA,OBSID],roofs=("step","flat"),floors=(4,6),**kw)
    s.shaft(456,Y,T3,(T1,T2)); s.shaft(1122,Y,T3,(T1,T2))
    # shelf towers around the star map
    for x in(500,1010): s.house(x,Y,90,["stacks|stacks","library|stacks","stacks|stacks","stacks|library","stacks|stacks","library|library","stacks|stacks","stacks|precursor","stacks|stacks","library|stacks"],14,SEA,"step",up=0)
    c=800; R=92; cy=Y+128
    for r0,r1,mt in((R,R+10,"precursorsloped"),(R+4,R+6,"slopedshinygold"),(R-8,R-4,HO+"10"),(56,60,"precursordetail"),(0,56,HO+"6"),(30,33,BL+"12")): s.ring(c,cy,r0,r1,mt)
    for a in range(12): t=a*math.pi/6; s.beam(c+58*math.cos(t),cy+58*math.sin(t),c+R*math.cos(t),cy+R*math.sin(t),4,"precursorpipe")
    for k in range(40): t=s.rng.uniform(0,6.28); q=s.rng.uniform(4,52); s.put("sflorb",int(c+q*math.cos(t)),int(cy+q*math.sin(t)))
    for q in(-1,1):
        for x in(620,660,700): m.rect(c+q*(x-c)-3,Y,7,250-(x-620),"precursorsloped","bg"); m.rect(c+q*(x-c),Y,1,250-(x-620),"slopedshinygold","bg")
    for i in range(6): m.rect(726+i*4,Y+i,148-i*8,1,HO+"3")
    y=Y+6; s.mid("sflglobe",c,y,force=True); s.mid("sflholotable",c-36,y,uid="ms_table",reuse=True,dialog="ms_table"); s.person(c-46,y,"yiluo",uid="sfl_yiluo",dialogId="yiluo_ms"); s.person(c+34,y,"saimi",uid="sfl_saimi",dialogId="saimi_ms"); s.person(c+50,y,"envoy",uid="sfl_envoy",dialogId="envoy")
    s.scatter(604,722,Y,["precursorobelisk","precursorcomputer","precursormonitorhuge","precursorcrystal2","precursorchair","ho:switch_1","ho:wireddeco_1"],.95,(1,4)); s.scatter(880,1000,Y,["precursorobelisk","precursormonitorhuge","precursorcrystal2","precursortable","ho:deco_4","ho:wireddeco_1"],.95,(1,4))
    # sealed room under the star map, behind a gate
    m.rect(560,34,470,44,None); m.rect(560,34,470,44,"precursorwall","bg"); m.rect(560,33,470,1,"precursorfloor2"); s.pillars(590,1030,34,78,55,7); s.shaft(612,34,Y,()); 
    m.both(676,41,8,37,"precursorsloped"); m.rect(676,34,8,7,None); m.rect(676,34,8,7,HO+"4","bg"); s.block(670,34,20,8); s.mid("sflgate",680,34,uid="ms_sealed1",gate=True); s.mid("sflterminal",662,34,uid="ms_sealterm",reuse=True,dialog="ms_sealed")
    s.ring(850,56,14,20,"slopedshinygold"); s.mid("precursorteleporter",850,34,force=True); s.scatter(690,1020,34,["precursorobelisk","precursorcrystal3","precursorcrystal2","ho:deco_6","precursorcrate","precursormonitorhuge","ho:deco_3","au7x" if 0 else "ho:storage_8"],.95,(2,6))
    s.skyline(14,W-14,Y,160,300,[HO+"4",BL+"7",HO+"9"],[HO+"10",BL+"12",HO+"10"],lit=.35); s.ends(Y); return s
def bridge():
    W,H=1500,430; s=Town("bridge",W,H,GOLDY,66); m=s.m; Y=46; S=s.s; s.hull(Y,402,ribs=150); s.levels=[Y]; T1,T2,T3=Y+72,Y+144,Y+216
    kw=dict(fh=(11,13),widths=(36,60),gap=(8,14),props=["au:deco_20","au:deco_5","gi:deco_2","au:chair_2","au:deco_1","mo:deco_6","au:storage_9","au:mission_2"])
    P=["cabin|cabin","office|control","noble","dining|kitchen","armory","control|server","barracks|barracks","mess|cafe","library","noble|noble","clinic|office","dojo"]
    for y in(T1,T2,T3): s.terrace(14,500,y)
    for y in(Y,T1,T2,T3): s.street_rooms(20,496,y,P,styles=[GOLDY,ROYAL,GOLDY,WHITE],roofs=("flat","step","dome"),floors=(4,6),**kw)
    s.shaft(516,Y,T3,(T1,T2,Y+116)); 
    # hall of flags, then the bridge itself on top of the bow
    x0,w,h=560,300,96; s.hall(x0,Y,w,h,t=8,c=18,pitch=50,bays="p",lamps=False,skirt=0); s.occ[Y+h-14:Y+h+9,x0:x0+w]=True
    for q in(x0-8,x0+w): m.air(q,Y,8,12,S["dark"]); m.rect(q,Y-1,8,1,S["street"])
    for i in range(6): s.mid("au:deco_14" if i%2 else "au:deco_17",x0+25+i*50,Y+40,force=True); s.hang("sflchandelier",x0+25+i*50,Y+h,force=True)
    for i in range(1,6): s.mid(["mo:deco_12","xp:deco_31","au:deco_14","or:poster_4","mo:deco_13"][i-1],x0+i*50,Y+52,force=True)
    s.scatter(x0+4,x0+w-4,Y,["au:deco_8+au:chair_1","au:mission_2","au:deco_20","au:storage_9","or:console_4","or:model_2","or:deco_3","au:deco_1","gl:deco_2"],.95,(2,5))
    B=Y+h+20; s.terrace(541,1476,B,12); bx,bw,bh=600,860,176; s.hall(bx,B,bw,bh,t=10,c=36,pitch=215,bays="n",lamps=False,low=5,skirt=0); s.occ[B+bh-30:B+bh+10,bx:bx+bw]=True
    m.air(bx-10,B,10,12,S["dark"]); m.rect(bx-10,B-1,10,1,S["street"]); s.bridge(541,592,B,False)
    s.oct(800,B+14,640,146,30,S["rib"],fg=False); s.oct(806,B+20,628,134,27,None,fg=False)
    for x in range(884,1434,78): m.rect(x-3,B+14,6,146,S["rib"],"bg"); m.rect(x-1,B+14,2,146,AU+"4","bg")
    for y in(B+64,B+112): m.rect(806,y,628,4,S["rib"],"bg"); m.rect(806,y+1,628,1,AU+"4","bg")
    s.oct(622,B+24,150,120,14,S["panel"],fg=False); s.oct(630,B+32,134,104,10,S["dark"],fg=False)
    for i in range(3):
        for j in range(3): s.pin(["or:wireddeco_8","mi:mapHologram","or:poster_3"][(i+j)%3],656+i*40,B+42+j*30)
    for lv,(a,b) in enumerate(((610,790),(610,760))): yy=B+44*(lv+1); s.bridge(a,b,yy); s.scatter(a+14,b-2,yy,["au:deco_8+au:chair_1","or:server_2","xt:console_1","wo:console_2","au:storage_9","or:deco_14"],.95,(1,3)); s.flight(b-4 if lv==0 else a+4,yy-44,44,-1 if lv==0 else 1)
    for i in range(10): m.rect(1060+i*5,B+i,200-i*10,1,AU+"1" if i<9 else AU+"10")
    t=B+10; s.block(1108,t,104,10); s.mid("sflterminal",1132,t,uid="ms_log",reuse=True,dialog="ms_log"); s.mid("au:chair_1",1150,t,force=True); s.person(1160,t,"hawk",uid="sfl_hawk",dialogId="hawk_ms"); s.mid("au:deco_8",1174,t,force=True); [s.mid(q,x,t,force=True) for x,q in((1115,"or:console_4"),(1123,"au:chair_1"),(1187,"or:model_2"),(1198,"xt:console_1"),(1207,"au:deco_7"))]; s.person(1120,t,"citizen1",dialogId="crew4"); s.person(1194,t,"allysoldier",dialogId="crew4"); s.glow(1108,t+7,1214,t+22,"cool",13)
    s.person(1040,B,"yeduo",uid="sfl_yeduo",dialogId="yeduo_ms"); s.person(1290,B,"allysoldier",dialogId="crew4")
    s.scatter(800,1050,B,["au:deco_8+au:chair_1","or:console_4","au:deco_8+au:chair_1","xt:console_1","or:model_2","au:deco_7","wo:console_2"],1,(1,4)); s.scatter(1270,1450,B,["au:deco_8+au:chair_1","or:console_4","au:deco_8+au:chair_1","xt:console_1","au:deco_20","wo:console_2"],1,(1,4)); s.scatter(630,790,B,["au:mission_2","or:server_2","au:deco_8+au:chair_1","au:storage_9","au:deco_20"],1,(1,3))
    for x in(660,1096,1250): s.hang("sflchandelier",x,B+bh,force=True)
    # under the bridge: the keel hangars seen from the hall of flags
    s.street_rooms(890,1476,Y,P,styles=[GOLDY,TITAN],roofs=("flat",),floors=(5,7),**kw)
    s.skyline(14,560,Y,160,310,[AU+"13",AU+"6",E_+"17"],[E_+"28",E_+"28",AU+"12"],lit=.4); s.skyline(860,W-14,Y,80,110,[AU+"13",AU+"6"],[E_+"28"],lit=.4); s.ends(Y); return s
D=dict(engine=engine,dock=dock,forge=forge,homes=homes,market=market,races=races,garden=garden,cathedral=cathedral,farm=farm,academy=academy,archive=archive,bridge=bridge)
if __name__=="__main__":
    import time
    for n in sys.argv[1:]:
        t=time.time(); s=D[n](); finish(s); s.sketch("/tmp/ms_%s.png"%n); print(n,round(time.time()-t,1),len(s.m.ents))
