"""晨星号 from stern to bow: eleven districts of 1000 cells on one map, one cell = one metre.
Levels shared by every district: tram deck (floor 76), the Spine (floor 118), everything above 172 belongs to the district."""
import json, sys, math, numpy as np
from maplib import Map, PLACES
from arch import Arch, ARK, PRE, octa, polymask
sys.path.insert(0,"/home/user/tools")
W,H=1000,352; TRAM,SPINE,ROOF=76,118,172
IND=dict(ARK,hull="exousia_tile17",hull2="exousia_tile19",joint="aurea_tile1",wall="exousia_tile1",panel="exousia_tile17",rib="exousia_tile15",line="horizon_tile1",trim="horizon_tile1",floor="exousia_tile2",dark="exousia_tile21",lamp="arcana_misc_machineryLight_1",plat="arcana_platform_exoslatePlatform")
ORI=dict(ARK,chand="sflchandelier_blue",sconce="sflsconce_blue",hull="orion_tile10",hull2="orion_tile7",joint="orion_tile2",wall="orion_tile2",panel="orion_tile4",rib="orion_tile7",line="orion_tile13",trim="orion_tile2",floor="orion_tile2",dark="orion_tile9",lamp="orion_light_8",accent="orion_tile13")
CATH=dict(ARK,wall="bleuark_tile4",panel="astral_tile5",rib="astral_tile8",line="bleuark_tile5",trim="astral_tile8",floor="astral_tile7",dark="bleuark_tile7",accent="astral_tile8",lamp="arcana_aurea_light_2")
CITY=dict(ARK,wall="exousia_tile2",panel="aurea_tile15",line="aurea_tile12",dark="orion_tile9")
def size(n):
    import tiles
    o=tiles.obj(n); return (o[0].shape[1]/8,o[0].shape[0]/8,o[1]/8,o[2]/8) if o else (2,2,0,0)
class Dist(Arch):
    def __init__(s,i,name,style,seed):
        s.i,s.name=i,name; super().__init__(Map(W,H),style); s.rng=np.random.default_rng(seed); s.lifts=[]; s.free=[]
        s.body()
    # --- shared parts
    def body(s):
        """solid hull with a plated look where it shows"""
        m=s.m; S=s.s; m.rect(0,44,W,ROOF-44,"exousia_tile21"); m.rect(0,44,W,ROOF-44,"exousia_tile22","bg")
        for x in range(0,W,40): m.rect(x,44,3,ROOF-44,"exousia_tile17")
        for y in(58,108,164): m.rect(0,y,W,2,"exousia_tile17")
        m.rect(0,ROOF-5,W,5,S["hull"]); m.rect(0,ROOF-6,W,1,S["trim"]); m.rect(0,44,W,5,S["hull"]); m.rect(0,49,W,1,S["trim"])
        for x in range(20,W,50): s.collar(x,ROOF-2,11,8); s.collar(x,46,11,8)
        for x in range(0,W,25): s.oct(x+3,38,18,6,2,"exousia_tile17"); s.oct(x+9,33,6,5,1,"exousia_tile19")
    def place(s,n,cx,y,d="right",uid=None,**p):
        """object standing at y (or hanging with its lower edge at y), centred on cx"""
        w,h,ox,oy=size(n); k={}
        if p: k["sfl"]=p
        if uid: k["uniqueId"]=uid
        s.m.obj(round(cx-w/2-ox),round(y-oy) if oy<0 else y,n,d,**k)
    def glow(s,x0,y0,x1,y1,kind="warm",step=22):
        """fill a great hall with even light"""
        for j,y in enumerate(range(y0,y1,step)):
            for x in range(x0+(step//2 if j%2 else 0),x1,step):
                if not s.m.solid(x,y) and s.m.bg[y,x] and (x,y) not in s.m.ents: s.m.obj(x,y,"sfllight_"+kind)
    def hang(s,n,cx,ceil): w,h,_,_=size(n); s.m.obj(round(cx-w/2),round(ceil-h),n)
    def facade(s,x0,x1,y,h,k0=0,step=22,signs=(),lit="aurea_tile4",doors=("arcana_misc_decorativeDoor_1","arcana_misc_decorativeDoor_3","arcana_misc_decorativeDoor_2","arcana_misc_decorativeDoor_4")):
        """row of house fronts on the back wall: door, window with light behind it, sign"""
        S=s.s
        for k,x in enumerate(range(x0,x1-step+1,step)):
            q=k+k0; s.m.rect(x,y,step-2,h-2,S["panel"] if q%2 else S["wall"],"bg"); s.m.rect(x+step-2,y,2,h,S["rib"],"bg"); s.m.rect(x,y+h-3,step-2,1,S["line"],"bg")
            s.oct(x+9,y+3,10,h-8,1,S["rib"],fg=False); s.m.rect(x+10,y+4,8,h-10,S["dark"],"bg"); s.place("sflwin2" if lit=="orion_tile13" else "sflwin1",x+14,y+4) if (q*7)%5<3 else None
            s.place(doors[q%len(doors)],x+4,y)
            if signs: s.place(signs[q%len(signs)],x+13,y+h-3)
    def row(s,y,items,x0=0):
        for x,n in items: s.place(n,x0+x,y)
    def person(s,x,y,char,**sc):
        import chars; s.m.npc(x,y+3,chars.C[char]["species"],"sfl"+char,scriptConfig=sc)
    def crowd(s,x0,x1,y,n):
        """townspeople who walk about; their line depends on the district"""
        for k in range(n): x=int(x0+(x1-x0)*(k+.5)/n+s.rng.integers(-3,4)); s.person(x,y,"citizen%d"%(1+(s.i*3+k)%8),dialogId="ark_%d_%d"%(s.i,k%3),mode="wander",wanderRange=int(s.rng.integers(5,12)))
    def lift(s,x,y0,y1,d=1):
        """light column 6 cells wide; d=1 carries up, -1 lets down gently. The shaft must already be open."""
        h=y1-y0+2; s.m.obj(x,y0,"sfllift_%s_%d"%("up" if d>0 else "dn",h)); s.lifts.append((x,6,y0,y0+h,d)); LIFTS.add((d,h))
    def shaft(s,x,y0,y1,w=22):
        """twin light columns in their own shaft from floor y0 to floor y1; opens left and right at both ends"""
        S=s.s; h=y1-y0+12; s.oct(x-4,y0-3,w+8,h+7,3,S["hull"]); s.m.air(x,y0,w,h,S["wall"]); s.m.rect(x,y0-1,w,1,S["floor"])
        for y in range(y0+4,y1+8,8): s.m.rect(x,y,w,1,S["rib"],"bg")
        for q in(x+3,x+13): s.m.rect(q-1,y0,8,h,S["dark"],"bg")
        for y in range(y0+6,y1+6,18): s.m.obj(x+11,y,"sfllight_cool")
        s.lift(x+3,y0,y1); s.lift(x+13,y0,y1,-1)
        for yy in(y0,y1):
            s.m.air(x-6,yy,6,8,S["dark"]); s.m.air(x+w,yy,6,8,S["dark"]); s.m.rect(x-6,yy-1,6,1,S["floor"]); s.m.rect(x+w,yy-1,6,1,S["floor"])
        s.m.rect(x+9,y1-1,4,1,S["floor"]); s.m.rect(x,y1-1,3,1,S["floor"]); s.m.rect(x+w-3,y1-1,3,1,S["floor"])
        s.m.rect(x+3,y1-1,6,1,S["plat"]); s.m.rect(x+13,y1-1,6,1,S["plat"])
    def spine(s,style=None,pitch=50,banner="arcana_aurea_deco_14",gallery=True):
        """the avenue that runs through the whole ship: 40 high, piers with arches, windows above a gallery"""
        S=dict(s.s,**(style or {})); m=s.m; y,h=SPINE,40; m.air(0,y,W,h,S["wall"]); m.rect(0,y-1,W,1,S["floor"]); m.rect(0,y-4,W,3,S["hull"]); m.rect(0,y+h,W,4,S["hull"]); m.rect(0,y,W,3,S["panel"],"bg"); m.rect(0,y+3,W,1,S["line"],"bg"); m.rect(0,y+h-3,W,1,S["pipe"],"bg"); m.rect(0,y+h-5,W,1,S["pipe"],"bg")
        for i in range(W//pitch):
            a=i*pitch; c=a+pitch//2
            s.window(a+9,y+17,pitch-18,15,5,bars=3)
            s.oct(a+10,y+5,pitch-20,8,2,S["panel"],fg=False); s.oct(a+12,y+6,pitch-24,6,2,S["dark"],fg=False)
            for q in(a,):    # pier
                m.rect(q-4,y,9,h,S["rib"],"bg"); m.rect(q-2,y,5,h,S["joint"],"bg"); m.rect(q,y,1,h,S["accent"],"bg"); s.poly([(q-12,y+h),(q+13,y+h),(q+5,y+h-10),(q-4,y+h-10)],S["rib"],fg=False); s.poly([(q-7,y),(q+8,y),(q+5,y+4),(q-4,y+4)],S["rib"],fg=False)
                s.oct(q-6,y+h-3,13,5,2,S["hull"])
            if banner and i%2: s.place(banner,a+3,y+22)
            s.hang(S.get("chand","sflchandelier"),c,y+h); s.place(S.get("sconce","sflsconce"),a+1,y+7)
        if gallery:
            for a,b in GALLERY: s.slab(a,y+14,b-a); [s.stairs(q-(28 if d>0 else -27),y+2,12,d) for q,d in((a,1),(b,-1))]; m.rect(a,y+15,b-a,1,"exousia_tile25","bg")
    def tram(s):
        """tram deck under the Spine"""
        S=s.s; m=s.m; y,h=TRAM,22; m.air(0,y,W,h,"exousia_tile12"); m.rect(0,y-1,W,1,"exousia_tile2"); m.rect(0,y-4,W,3,"exousia_tile17"); m.rect(0,y+h,W,3,"exousia_tile17"); m.rect(0,y,W,3,"horizon_tile2","bg"); m.rect(0,y+3,W,1,"horizon_tile1","bg"); m.rect(0,y+h-3,W,1,"orion_tile3","bg"); m.rect(0,y+h-5,W,1,"orion_tile3","bg")
        for x in range(0,W,25):
            m.rect(x-1,y,3,h,"exousia_tile15","bg"); s.poly([(x-6,y+h),(x+8,y+h),(x+2,y+h-6),(x,y+h-6)],"exousia_tile15",fg=False); s.place("arcana_misc_machineryLight_1",x+12,y+h-1); s.oct(x+7,y+7,12,8,2,"exousia_tile18",fg=False)
    def station(s,x,title):
        """portal plaza on the Spine with the tram stop below; x = middle"""
        S=s.s; m=s.m; y=SPINE; m.rect(x-26,y,52,34,S["wall"],"bg"); s.ring(x,y+17,20,25,S["rib"]); s.ring(x,y+17,18,20,S["accent"]); s.ring(x,y+17,0,18,S["dark"]); m.rect(x-22,y,44,1,S["trim"],"bg")
        s.place("sflportal",x,y,uid="ark_portal_%d"%s.i,reuse=True,portal=s.i); s.row(y,[(-30,"arcana_aurea_deco_20"),(30,"arcana_aurea_deco_20")],x); s.free.append((x-34,x+34))
        s.shaft(x+48,TRAM,SPINE); t=TRAM; s.free.append((x+40,x+78))
        s.row(t,[(-68,"arcana_misc_metroTrainBack"),(-44,"arcana_misc_metroTrainMid"),(-20,"arcana_misc_metroTrainFront"),(2,"arcana_misc_metroBench"),(12,"arcana_misc_metroBench"),(22,"arcana_misc_vendingMachine_1"),(28,"arcana_misc_vendingMachine_3")],x); s.place("arcana_misc_metroSign",x+6,t+10)
    def benches(s,x0,x1,y,items,step=22):
        k=0
        for x in range(x0,x1,step):
            if any(a<x<b for a,b in s.free): continue
            s.place(items[k%len(items)],x,y); k+=1
    def gate(s,x):
        """bulkhead frame between two districts"""
        S=s.s; y=SPINE; k=octa(s.m,x-9,y+22,18,18,0); s.fill(k,S["joint"]); s.m.rect(x-7,y+20,14,2,S["trim"]); s.m.rect(x-7,y,14,22,S["dark"],"bg"); s.m.rect(x-9,y,2,22,S["joint"],"bg"); s.m.rect(x+7,y,2,22,S["joint"],"bg")
    def ground(s,x0,x1,y,mat="dirt",mod="grass"):
        s.m.rect(x0,y-1,x1-x0,1,(mat,mod)); s.m.rect(x0,y-5,x1-x0,4,mat); s.m.rect(x0,y-5,x1-x0,5,mat,"bg")
GALLERY=((60,225),(330,420),(670,930)); UP1,UP2=266,600; LIFTS=set()
NAMES=["引擎圣堂","船坞","铸造坊","居住区","市集","穹顶花园","名字大教堂","农业舱","学院与医疗舱","档案馆","舰桥"]; OFF,WW=132,11264; PORTX=500
def paste(M,m,ox):
    ids=np.array([M.mid(q) for q in m.mats],np.uint16); M.fg[:,ox:ox+m.w]=ids[m.fg]; M.bg[:,ox:ox+m.w]=ids[m.bg]
    for (x,y),b in m.ents.items(): M.ents.setdefault((x+ox,y),[]).extend(b)
    for l in m.liqs[1:]:
        if l not in M.liqs: M.liqs.append(l)
    if len(m.liqs)>1: q=np.array([M.liqs.index(l) if l else 0 for l in m.liqs],np.uint8); M.liq[:,ox:ox+m.w]=q[m.liq]
    M.places.update({k:[v[0]+ox,v[1]] for k,v in m.places.items()})

A="arcana_aurea_"; X="arcana_exousia_"; M_="arcana_misc_"; G="arcana_gilten_"
def furnish(s,x0,x1,y,items,step): s.benches(x0,x1,y,items,step)
def base(i,style,seed,**k):
    s=Dist(i,NAMES[i],style,seed); s.spine(**k); s.tram(); s.free+=[(UP1-10,UP1+32),(UP2-10,UP2+32),(462,582)]; return s
LIGHT={0:("cool",300),2:("fire",284),3:("warm",290),4:("cool",280),5:("day",200),6:("warm",318),7:("leaf",280),8:("day",264),9:("warm",294),1:("warm",200),10:("warm",222)}
def light(s):
    k,top=LIGHT[s.i]; s.glow(96,196,910,top,k); s.glow(12,SPINE+12,990,SPINE+38,"cool" if s.i in(0,7,8) else "warm",24); s.glow(20,TRAM+9,990,TRAM+12,"warm",40)
    if s.i==10: s.glow(430,258,660,325,"warm")
def close(s,up=184,ups=(UP1,UP2),y0=SPINE):
    for x in ups: s.shaft(x,y0,up)
    s.station(500,s.name); s.gate(0); s.gate(W); return s
AV=[[X+"props_deco_4",A+"storage_3",A+"crafting_1"],[A+"storage_12",A+"storage_6",M_+"metroBench",A+"storage_3"]]
def d_engine():
    s=base(0,IND,1,banner=None); s.s.update(chand="sflchandelier_blue"); y=184; s.hall(90,y,820,122,t=7,c=10,pitch=82,bays="p",lamps=False)
    for i,x in enumerate((172,391,500,740,850)):
        s.ring(x,y+30,36,46,s.s["rib"]); s.ring(x,y+30,34,36,s.s["accent"]); s.beam(x,y+76,x,y+122,8,s.s["rib"]); s.beam(x-3,y+76,x-3,y+122,1,s.s["line"]); s.beam(x-30,y+122,x-24,y+58,5,s.s["rib"]); s.beam(x+30,y+122,x+24,y+58,5,s.s["rib"]); s.place("sflreactor",x,y)
    for x in(131,215,340,445,555,665,795): s.hang("sflchandelier_blue",x,y+122)
    s.row(y,[(112,A+"mission_2"),(232,X+"props_deco_5"),(322,"orion_console_4"),(338,A+"deco_8"),(446,A+"deco_8"),(554,"orion_console_4"),(660,X+"props_deco_4"),(680,A+"storage_3"),(795,A+"deco_8"),(898,A+"mission_2")]); s.crowd(110,890,y,4)
    furnish(s,20,985,SPINE,[X+"props_deco_4",A+"storage_3",X+"engineering_crate_2","orion_storage_11",A+"crafting_1",M_+"yellowScaffold"],34); s.crowd(60,440,SPINE,3); s.crowd(640,950,SPINE,2); return close(s)
def d_dock():
    s=base(1,ARK,2); s.s["glass"]=None; y=184; s.hall(60,y,880,104,t=7,c=12,pitch=88,bays="w",lamps=False); s.s["glass"]="slopedglasspanel"
    for x in range(104,940,88): s.hang("sflchandelier",x+44 if x<896 else x-20,y+104) if x<880 else None
    s.m.rect(64,y-1,872,1,"aurea_tile4"); s.place("sflfrigatedock",376,y); s.place("sflfrigatedock",160,y); s.place("sflfrigatedock",720,y); s.place("sflfrigatedock",850,y)
    s.place("sflarmory",462,y,uid="ms_armory"); s.place("sflcontrol",434,y,uid="ms_launch",reuse=True,dialog="ms_launch"); s.person(446,y,"wrench",uid="sfl_wrench",dialogId="wrench_ms"); s.place("sflbeacon",482,y,uid="ms_beacon",interactive=False); s.m.start(490,y+1)
    s.row(y,[(90,A+"storage_11"),(108,A+"storage_12"),(208,M_+"yellowScaffold"),(228,A+"crafting_2"),(246,A+"crafting_1"),(320,A+"storage_6"),(328,M_+"tallOutpostCrate"),(334,M_+"largeOutpostCrate"),(516,A+"mission_2"),(530,A+"storage_9"),(538,A+"storage_10"),(552,A+"chair_2"),(566,A+"deco_8"),(584,A+"storage_11"),(660,A+"crafting_2"),(676,A+"crafting_3"),(764,M_+"yellowScaffold"),(784,A+"storage_12"),(804,A+"storage_11"),(906,A+"storage_6"),(916,A+"storage_6")])
    s.place(A+"storage_12",92,y+6) if 0 else None
    for x,yy,n in((230,y+62,M_+"flyingVan_1"),(330,y+76,"orion_model_2"),(560,y+58,"orion_model_2"),(640,y+80,M_+"flyingVan_3"),(800,y+66,"orion_model_2")): s.place(n,x,yy)
    for q in(148,236,324,412,500,588,676,764,852): s.place(A+"deco_14",q,y+34)
    s.slab(500,y+16,84); s.stairs(488,y+4,12,1,1); s.row(y+17,[(510,A+"deco_7"),(520,A+"wp_1") if 0 else (520,A+"deco_6"),(540,A+"table_2"),(536,A+"chair_1"),(560,A+"storage_5"),(574,A+"deco_7")])
    s.person(330,y,"allysoldier",dialogId="crew1",mode="wander",wanderRange=10); s.person(546,y+17,"allysoldier",dialogId="crew2",mode="wander",wanderRange=5); s.crowd(640,900,y,3)
    furnish(s,20,985,SPINE,[A+"deco_20",A+"chair_2",G+"deco_2",A+"storage_12",A+"storage_3"],30); s.crowd(60,440,SPINE,2); s.crowd(640,950,SPINE,2); return close(s)
def d_forge():
    s=base(2,IND,3,banner=None); y=184; s.hall(90,y,820,104,t=7,c=10,pitch=82,bays="pt",lamps=False)
    for i,x in enumerate((180,400,500,740,850)):
        s.oct(x-34,y+2,68,58,8,s.s["rib"],fg=False); s.oct(x-31,y+5,62,52,7,s.s["dark"],fg=False); s.place("sflcrucible",x,y); s.beam(x-20,y+52,x-20,y+104,5,s.s["rib"]); s.beam(x+20,y+52,x+20,y+104,5,s.s["rib"])
    s.m.rect(94,y+58,812,4,"exousia_tile9","bg"); s.m.rect(94,y+60,812,1,"horizon_tile1","bg")
    for x in(128,235,340,450,555,680,795,890): s.hang("sflchandelier",x,y+104)
    s.row(y,[(112,A+"crafting_3"),(122,X+"crafting_3"),(228,A+"crafting_2"),(244,A+"crafting_3"),(326,"precursorsmelter"),(344,X+"engineering_crate_2"),(450,A+"crafting_1"),(552,A+"crafting_2"),(570,X+"props_deco_4"),(652,"precursorsmelter"),(668,X+"props_deco_5"),(690,X+"engineering_crate_2"),(795,A+"crafting_3"),(806,X+"crafting_2"),(896,A+"crafting_3")]); s.crowd(110,890,y,5)
    furnish(s,20,985,SPINE,[X+"props_deco_5",X+"engineering_crate_2",A+"crafting_3",M_+"largeOutpostCrate",A+"storage_3",M_+"steelShelf_1"],32); s.crowd(60,440,SPINE,2); s.crowd(640,950,SPINE,2); return close(s)
def tiers(s,x0,x1,y,h,rows,signs,gapx=((UP1-12,UP1+34),(UP2-12,UP2+34)),lit="aurea_tile4"):
    """atrium with balconies: house fronts on every level, balconies left and right, stairs between them"""
    S=s.s; mid=(x0+x1)//2
    for r in range(rows):
        yy=y+r*16
        if r==0:
            s.facade(x0+2,x1-2,yy,14,0,signs=signs,lit=lit); continue
        for a,b in((x0,x0+290),(x1-290,x1)):
            s.facade(a+2,b-2,yy,14,r*3,signs=signs if r%2 else (),lit=lit); s.m.rect(a,yy-1,b-a,1,S["plat"]); s.m.rect(a,yy-2,b-a,1,S["rib"],"bg"); s.m.rect(a,yy,b-a,2,S["glass"],"bg")
        s.stairs(x0+288,yy-16,15,-1,2); s.stairs(x1-289,yy-16,15,1,2)
def d_homes():
    s=base(3,CITY,4,banner="arcana_aurea_deco_17"); y=184; s.hall(80,y,840,112,t=6,c=12,pitch=60,bays="w",lamps=False,low=2); s.s["lamp"]="arcana_aurea_light_2"
    tiers(s,80,920,y,112,6,(),lit="aurea_tile4")
    for x in(440,500,560): s.hang("sflchandelier",x,y+112)
    for r in range(6):
        for x in((100,140,186,230,300,344,660,700,744,790,830,880) if r else (110,170,240,320,370,420,470,530,580,650,720,790)): s.place(["arcana_misc_urbanTallPlant","orion_deco_7",G+"deco_2",X+"props_deco_29","arcana_misc_tablePlant_1","orion_deco_4"][(r*5+x)%6],x+7,y+r*16) if not(r and 368<x<632) else None
        s.crowd(100,360,y+r*16,1); s.crowd(640,900,y+r*16,1) if r%2 else None
    s.place("sfltree2",440,y); s.place("sfltree3",546,y); s.row(y,[(490,M_+"metroBench"),(514,"orion_deco_10")])
    # the player's own cabin, right behind the tree
    x=840; s.m.rect(x-3,y,2,14,s.s["hull"]); s.m.rect(x-3,y,2,7,None); s.m.rect(x-3,y+13,83,2,s.s["hull"]); s.m.rect(x-1,y,78,13,s.s["wall"],"bg"); s.window(x+22,y+5,30,6,2,bars=2); s.m.ents={k:v for k,v in s.m.ents.items() if not(x-6<=k[0]<x+80 and y<=k[1]<y+14)}
    s.row(y,[(x+8,A+"bed_1"),(x+18,A+"storage_10"),(x+28,A+"table_2"),(x+24,A+"chair_1"),(x+44,A+"storage_9"),(x+52,A+"wp_4") if 0 else (x+52,A+"deco_20"),(x+62,G+"deco_2")]); s.place("sflpad",x+34,y,uid="ms_diary",reuse=True,dialog="ms_diary"); s.place(A+"light_2",x+16,y+12); s.place(A+"light_2",x+46,y+12)
    furnish(s,20,985,SPINE,[M_+"metroBench","orion_deco_10",M_+"vendingMachine_1",X+"props_deco_28",M_+"urbanTallPlant",M_+"vendingMachine_4"],26); s.crowd(60,440,SPINE,3); s.crowd(640,950,SPINE,3); return close(s)
NEON=["arcana_misc_neonSign_1","arcana_misc_neonSign_4","orion_walldeco_7","arcana_misc_neonSign_3","orion_walldeco_4","arcana_misc_neonSign_6","orion_walldeco_9","arcana_misc_blueNeonSign","arcana_misc_neonSign_5","orion_walldeco_8"]
def d_market():
    s=base(4,CITY,5,banner="arcana_aurea_deco_17"); y=184; s.s.update(wall="exousia_tile12",panel="exousia_tile15",line="orion_tile13"); s.hall(80,y,840,100,t=6,c=12,pitch=60,bays="p",lamps=False,low=2); tiers(s,80,920,y,100,4,NEON,lit="orion_tile13")
    for x in(440,500,560): s.hang("sflchandelier_blue",x,y+100)
    for i,x in enumerate(range(376,626,18)):
        hh=int(30+s.rng.integers(0,44)); s.m.rect(x,y+14,16,hh,["exousia_tile22","orion_tile9","exousia_tile18"][i%3],"bg"); s.m.rect(x+1,y+14+hh,14,1,"orion_tile13" if i%2 else "orion_tile14","bg")
        for q in range(3,hh-2,4):
            for w in(3,7,11):
                if s.rng.random()<.55: s.m.rect(x+w,y+14+q,2,2,"orion_tile13" if s.rng.random()<.7 else "aurea_tile4","bg")
    for i,x in enumerate(range(104,900,40)):
        if any(a<x<b for a,b in((UP1-12,UP1+34),(UP2-12,UP2+34))): continue
        s.place([G+"deco_3",M_+"cafeVendor",G+"deco_3",A+"npc_4",G+"deco_3",A+"store_1","arcana_astral_vendor_1"][i%7],x,y); s.place([M_+"floorSign",M_+"urbanTallPlant_1",M_+"vendingMachine_2",M_+"sailCrate"][i%4],x+13,y)
    for k,(x,yy) in enumerate(((410,60),(470,78),(530,66),(590,84),(450,46),(556,50))): s.place([M_+"flyingCar_%d"%(k+1),M_+"flyingVan_1",M_+"flyingCarBetter_1"][k%3] if k<5 else M_+"flyingCarBetter",x,y+yy)
    s.oct(436,y+24,128,20,3,s.s["rib"],fg=False); s.oct(438,y+26,124,16,3,s.s["dark"],fg=False); s.place("arcana_misc_neonSign_2",500,y+32); s.place("orion_walldeco_10",464,y+31); s.place("orion_walldeco_11",538,y+31)
    s.person(429,y,"siya",uid="sfl_siya",dialogId="siya_ms"); s.person(390,y,"allysoldier",dialogId="crew3",mode="wander",wanderRange=8)
    for r in range(4): s.crowd(110,360,y+r*16,2); s.crowd(650,890,y+r*16,2)
    furnish(s,20,985,SPINE,[G+"deco_3",M_+"vendingMachine_3",M_+"metroBench",M_+"cafeVendor",M_+"vendingMachine_2",G+"deco_3"],24); s.crowd(60,440,SPINE,4); s.crowd(640,950,SPINE,4); return close(s)
def d_garden():
    s=base(5,ARK,6); m=s.m; S=s.s; y=184; Y_,X_=np.mgrid[0:H,0:W]; e=lambda a,b:((X_-500)/a)**2+((Y_-(y-4))/b)**2; up=Y_>=y-12
    s.fill((e(424,156)<1)&up,S["hull"]); s.fill((e(420,152)<1)&(e(414,146)>=1)&up,S["trim"]); k=(e(412,144)<1)&up; m.mask(k,None); m.mask(k,S["glass"],"bg")
    for t in range(-5,6):   # ribs of the dome
        r=412*math.sin(t*math.pi/12); f=np.abs(X_-(500+r*np.sqrt(np.clip(1-((Y_-(y-4))/146)**2,0,1))))<2.2; m.mask(k&f,S["rib"],"bg")
    for q in(40,78,112): m.mask(k&(np.abs(Y_-(y+q))<1.6),S["rib"],"bg")
    h=np.zeros(W,int); xs=np.arange(W); hh=y+3*np.sin(xs/37.)+2.2*np.sin(xs/17.+1); hh=np.where((xs>UP1-14)&(xs<UP1+36)|(xs>UP2-14)&(xs<UP2+36),y,hh); 
    for _ in range(12): hh=(np.roll(hh,1)+hh+np.roll(hh,-1))/3
    h=np.round(hh).astype(int); pond=(xs>700)&(xs<790); h=np.where((xs>UP1-10)&(xs<UP1+32)|(xs>UP2-10)&(xs<UP2+32),y,h)
    m.rect(76,ROOF,848,y-12-ROOF+1,S["hull"]); m.rect(84,y-12,832,9,S["hull"]) if 0 else None
    for q in range(80,920):
        if m.fg[y-6,q] and m.fg[y+4,q]: continue
        g=h[q]; m.rect(q,y-12,1,g-y+12,"dirt"); m.rect(q,y-12,1,g-y+12,"dirt","bg"); m.set(q,g-1,("dirt","grass"))
    p=np.arange(700,790); d=np.round(6*np.sin((p-700)/90*math.pi)).astype(int)
    for q,z in zip(p,d): m.rect(q,y-1-z,1,z+8,None); m.set(q,y-2-z,("sand",)); m.liquid(q,y-1-z,1,z,"water")
    s.m.rect(700,y-1,90,1,S["plat"])
    fl=lambda x:int(h[int(x)-6:int(x)+7].min())
    def tree(n,x,w):
        a=int(h[x-w//4:x+w//4+1].min()); q0,q1=x-w//2,x+w//2
        for q in range(x-w//4-1,x+w//4+2): m.rect(q,a,1,9,None); m.set(q,a-1,("dirt","grass"))
        s.place(n,x,a)
    tree("sfltree1",430,50)
    for x,n,w in((130,"sfltree2",25),(162,"sfltree3",21),(204,"sfltree2",25),(240,"sfltree3",21),(330,"sfltree2",25),(366,"sfltree3",21),(500,"sfltree3",21),(546,"sfltree2",25),(580,"sfltree3",21),(664,"sfltree2",25),(686,"sfltree3",21),(812,"sfltree1",50),(858,"sfltree3",21)): tree(n,x,w)
    def flat(n,x):
        w=int(size(n)[0])+2; a=int(h[x-w//2:x+w//2+1].min())
        for q in range(x-w//2,x+w//2+1): m.rect(q,a,1,6,None); m.set(q,a-1,("dirt","grass"))
        s.place(n,x,a)
    for x,n in((184,"arcana_aurea_chair_2"),(394,"arcana_aurea_chair_2"),(468,"arcana_aurea_chair_2"),(524,"arcana_aurea_deco_20"),(152,"arcana_exousia_props_deco_19"),(222,"arcana_exousia_props_deco_20"),(350,"arcana_exousia_props_deco_19"),(482,"arcana_exousia_props_deco_21"),(562,"arcana_exousia_props_deco_19"),(650,"arcana_exousia_props_deco_20"),(836,"arcana_exousia_props_deco_21")): flat(n,x)
    for x,z in((122,24),(160,44),(205,34),(250,58),(300,30),(330,72),(372,40),(400,66),(470,48),(500,90),(520,34),(560,62),(592,40),(645,70),(664,32),(700,54),(745,26),(745,64),(800,52),(850,38),(878,22)): s.place("sflorb",x,y+z)
    for x in(140,300,420,540,660,850): s.person(x,int(h[x]),"citizen%d"%(1+x%8),dialogId="ark_5_%d"%(x//60%3),mode="wander",wanderRange=8)
    furnish(s,20,985,SPINE,["orion_deco_10","orion_deco_11",A+"chair_2","orion_deco_12",G+"deco_2",X+"props_deco_28"],24); s.crowd(60,440,SPINE,3); s.crowd(640,950,SPINE,3); return close(s)
def d_cathedral():
    s=base(6,CATH,7); S=s.s; y=184; x0,w,h=150,700,140; s.hall(x0,y,w,h,t=8,c=26,pitch=70,bays="n",lamps=False,low=5)
    for i in range(10):
        c=x0+35+i*70
        if i in(4,5): continue
        s.oct(c-20,y+14,40,92,18,S["rib"],fg=False,cb=0) if 0 else s.oct(c-20,y+14,40,92,0,S["rib"],fg=False,ct=18); s.oct(c-17,y+17,34,86,0,S["panel"],fg=False,ct=16)
        for j,dy in((0,20),(1,56)): s.place("sflglass%d"%(1+(i+j)%2),c-9,y+dy); s.place("sflglass%d"%(2-(i+j)%2),c+9,y+dy)
    for i in range(1,10): q=x0+i*70; s.m.rect(q-3,y,7,h-22,S["rib"],"bg"); s.m.rect(q-1,y,3,h-22,S["accent"],"bg"); s.poly([(q-24,y+h),(q+25,y+h),(q+4,y+h-34),(q-3,y+h-34)],S["rib"],fg=False); s.place("sflsconce",q,y+16) if 0<i<10 else None
    s.ring(500,y+92,24,30,S["accent"]); s.place("sflrose",500,y+72); s.oct(482,y,36,3,2,S["trim"]); s.oct(478,y,44,2,1,S["trim"]); s.m.rect(470,y,60,1,S["trim"]); s.place("sflstatue",500,y+3)
    for i in range(10): s.hang("sflchandelier",x0+35+i*70,y+h) if i not in(4,5) else None
    for i,x in enumerate(list(range(200,466,14))+list(range(540,806,14))):
        if any(a-6<x<b+6 for a,b in((UP1-10,UP1+32),(UP2-10,UP2+32))): continue
        s.place("arcana_astral_chair_1" if i%4 else "arcana_astral_deco_11",x,y,"right" if x<500 else "left")
    s.crowd(200,460,y,3); s.crowd(640,800,y,2); s.place("sflterminal",460,y,uid="ms_names",reuse=True,dialog="ms_names")
    furnish(s,20,985,SPINE,["arcana_astral_chair_1","arcana_astral_deco_10",A+"deco_20","arcana_astral_deco_4","arcana_astral_chair_3"],26); s.crowd(60,440,SPINE,2); s.crowd(640,950,SPINE,2); return close(s)
def d_farm():
    s=base(7,ORI,8,banner=None); S=s.s; y=184; s.hall(80,y,840,100,t=6,c=12,pitch=60,bays="w",lamps=False)
    for r in range(1,5):
        for a,b in((90,372),(630,910)):
            yy=y+r*16; s.m.rect(a,yy-1,b-a,1,S["plat"]); s.m.rect(a,yy-3,b-a,2,S["rib"],"bg"); s.stairs(b-3 if a<500 else a+2,yy-16,15,-1 if a<500 else 1,2)
    crops=["orion_deco_10","orion_deco_7","orion_deco_10","orion_deco_8","orion_deco_4",X+"props_deco_25","orion_deco_10",X+"props_deco_29"]
    for r in range(5):
        for k,x in enumerate(list(range(98,366,12))+list(range(638,906,12))):
            if r==0 and any(a<x<b for a,b in((UP1-14,UP1+36),(UP2-14,UP2+40))): continue
            s.place(crops[(k*3+r)%8],x,y+r*16)
        for x in list(range(110,366,26))+list(range(650,906,26)): s.place("orion_light_%d"%(7 if (x//26+r)%3 else 8),x,y+r*16+12)
        s.crowd(110,350,y+r*16,1); s.crowd(650,890,y+r*16,1)
    m=s.m; m.both(398,y-11,204,10,S["hull"]); m.rect(404,y-7,192,6,None); m.rect(404,y-7,192,6,S["dark"],"bg"); m.liquid(404,y-7,192,6,"water"); m.rect(404,y-1,192,1,S["plat"]); m.rect(404,y-4,6,1,S["plat"]); m.rect(590,y-4,6,1,S["plat"])
    for x in(420,460,500,540,580): s.place("sfltree2" if x in(460,540) else "orion_deco_11",x,y) if 0 else None; 
    for x in(430,500,570): s.hang("sflchandelier_blue",x,y+100)
    for x in(420,445,500,555,580): s.place("orion_deco_18",x,y+24)
    furnish(s,20,985,SPINE,["orion_deco_10","orion_storage_11","orion_deco_11","orion_storage_7","orion_deco_7","orion_storage_9"],24); s.crowd(60,440,SPINE,2); s.crowd(640,950,SPINE,2); return close(s)
def d_academy():
    s=base(8,ORI,9,banner=None); S=s.s; y=184; s.hall(70,y,400,86,t=6,c=12,pitch=50,bays="wp",lamps=False); s.hall(530,y,400,86,t=6,c=12,pitch=50,bays="pw",lamps=False); s.m.air(464,y,72,9,S["dark"]); s.m.rect(464,y+9,72,4,S["hull"]); s.m.rect(464,y-5,72,5,S["hull"]); s.m.rect(464,y-1,72,1,S["floor"])
    for r in(1,2,3): yy=y+r*16; s.m.rect(76,yy-1,130,1,S["plat"]); s.m.rect(76,yy-3,130,2,S["rib"],"bg"); s.stairs(203,yy-16,15,-1,2); [s.place(["orion_bookcase_2","orion_bookcase_3","arcana_astral_bookcase_1","orion_bookcase_1"][(x//7+r)%4],x,yy) for x in range(82,200,7)]
    s.row(y,[(x,["orion_bookcase_2","orion_bookcase_3"][x//7%2]) for x in range(82,200,7)]+[(218,"orion_console_4"),(232,"arcana_astral_telescope_1"),(330,"orion_table_5"),(326,"orion_chair_1"),(344,"orion_table_5"),(340,"orion_chair_1"),(358,"orion_table_5"),(354,"orion_chair_1"),(372,"orion_table_5"),(368,"orion_chair_1"),(400,"sflglobe"),(428,"orion_model_4"),(436,"orion_server_2"),(442,"orion_server_2"),(448,"orion_server_2")])
    s.place("orion_poster_3",398,y+20) if 0 else None; s.oct(330,y+18,60,28,4,"orion_tile13",fg=False); s.oct(332,y+20,56,24,3,S["dark"],fg=False); s.place(M_+"mapHologram",352,y+28); s.place(M_+"mapHologram",368,y+28)
    med=[X+"medical_bed_1",X+"medical_storage_2",X+"medical_bed_1",X+"medical_deco_1",X+"science_crate_2",X+"science_storage_3"]
    for r in range(4):
        yy=y+r*16
        if r: s.m.rect(700,yy-1,226,1,S["plat"]); s.m.rect(700,yy-3,226,2,S["rib"],"bg"); s.stairs(702,yy-16,15,1,2)
        for k,x in enumerate(range(712,920,14)): s.place(med[(k+r)%6],x,yy)
        for x in range(716,920,30): s.place(X+"science_light_2",x,yy+12) if 0 else None
        s.crowd(100,190,yy,1); s.crowd(720,900,yy,2)
    s.row(y,[(544,X+"science_chair_1"),(552,X+"science_chair_1"),(560,X+"science_table_1"),(576,X+"science_storage_3"),(640,X+"medical_deco_1"),(656,"orion_teleporter_1")])
    for x in(120,220,320,420,580,680,780,880): s.hang("sflchandelier_blue",x,y+86)
    furnish(s,20,985,SPINE,["orion_chair_3","orion_deco_10","orion_wireddeco_8","orion_deco_11","orion_chair_2","orion_bookcase_2"],26); s.crowd(60,440,SPINE,3); s.crowd(640,950,SPINE,3); return close(s)
def d_archive():
    s=base(9,PRE,10,banner=None); S=s.s; y=184; s.hall(90,y,820,116,t=7,c=14,pitch=82,bays="p",lamps=False,collars=True,low=4); s.window(350,y+34,300,60,16,bars=5); 
    for x in range(131,900,82): s.hang("sflchandelier",x,y+116) if not 360<x<640 else None
    s.ring(500,y+34,34,38,S["accent"]); s.place("sflglobe",500,y); s.place("precursormatrix",190,y); s.place("precursormainframe",232,y+30) if 0 else None
    s.row(y,[(118,"precursorobelisk"),(130,"precursorpillar1"),(224,"precursormonitorhuge"),(242,"precursorobeliskdual"),(320,"precursormonitorhuge"),(340,"precursorcomputer"),(346,"precursorchair"),(372,"precursorobelisk"),(396,"precursorpillar2"),(410,"precursorcrystal2"),(432,"precursorpillar2"),(566,"precursorpillar2"),(574,"precursorcrystal2"),(588,"precursorpillar2"),(648,"precursorobeliskdual"),(664,"precursormonitorhuge"),(686,"precursortable"),(700,"precursorcomputer"),(720,"precursorobelisk"),(740,"precursorpillar1")])
    s.place("sflholotable",462,y,uid="ms_table",reuse=True,dialog="ms_table"); s.person(448,y,"yiluo",uid="sfl_yiluo",dialogId="yiluo_ms"); s.person(536,y,"saimi",uid="sfl_saimi",dialogId="saimi_ms")
    # sealed room
    x=770; s.m.rect(x-4,y,8,60,S["hull"]); s.m.rect(x-4,y,8,60,S["hull2"],"bg"); s.m.rect(x+4,y+30,136,4,S["hull"]); s.m.rect(x+4,y,136,30,S["dark"],"bg"); s.m.air(x-4,y,8,7); s.place("sflgate",x,y,uid="ms_sealed1",gate=True); s.place("sflterminal",x-9,y,uid="ms_sealterm",reuse=True,dialog="ms_sealed"); s.ring(840,y+14,10,13,S["accent"]); s.row(y,[(796,"precursorobelisk"),(840,"precursorteleporter"),(884,"precursorobelisk"),(816,"precursorcrystal3"),(864,"precursorcrystal2")])
    s.crowd(300,420,y,1); s.crowd(640,740,y,2); furnish(s,20,985,SPINE,["precursorobelisk","precursortable","precursorcrystal2","precursormonitorhuge","precursorcrate","precursorpillar1"],30); s.crowd(60,440,SPINE,2); s.crowd(640,950,SPINE,1); return close(s)
def d_bridge():
    s=base(10,ARK,11); S=s.s; y=184; y2=248; s.hall(90,y,440,42,t=6,c=8,pitch=55,bays="wp",lamps=False)
    for x in range(117,530,55): s.hang("sflchandelier",x,y+42)
    s.row(y,[(110,A+"mission_2"),(128,A+"deco_8"),(140,A+"chair_1"),(150,A+"deco_8"),(180,A+"storage_9"),(188,A+"storage_10"),(196,A+"storage_9"),(216,A+"table_2"),(212,A+"chair_1"),(222,A+"chair_1"),(330,A+"deco_8"),(342,A+"deco_8"),(354,A+"deco_8"),(380,"orion_deco_3"),(404,A+"mission_2"),(420,A+"mission_2"),(450,A+"deco_20"),(470,A+"chair_2"),(486,G+"deco_2"),(506,A+"storage_6")]); s.crowd(120,500,y,4)
    s.hall(420,y2,520,84,t=8,c=18,pitch=130,bays="n",lamps=False,low=5); g=S["glass"]
    s.oct(660,y2+8,276,72,14,S["rib"],fg=False); s.oct(663,y2+11,270,66,12,None,fg=False)
    for x in range(708,930,45): s.m.rect(x-2,y2+8,4,72,S["rib"],"bg"); s.m.rect(x-1,y2+8,1,72,S["accent"],"bg")
    s.m.rect(660,y2+44,276,3,S["rib"],"bg"); s.oct(440,y2+14,110,50,8,S["panel"],fg=False); s.oct(446,y2+18,98,42,6,S["dark"],fg=False); s.oct(560,y2+14,60,50,8,S["panel"],fg=False) if 0 else None
    for i,k in enumerate((452,476,500,524)): s.place(A+"deco_17" if i%2 else A+"deco_14",k+3,y2+36)
    # command dais
    for i in range(6): s.m.rect(700+i*3,y2+i,92-i*6,1,S["hull"] if i<5 else S["trim"]); 
    t=y2+6; s.place("sflterminal",728,t,uid="ms_log",reuse=True,dialog="ms_log"); s.place(A+"chair_1",746,t); s.person(752,t,"hawk",uid="sfl_hawk",dialogId="hawk_ms"); s.place(A+"deco_8",762,t); s.person(680,y2,"yeduo",uid="sfl_yeduo",dialogId="yeduo_ms"); s.person(826,y2,"allysoldier",dialogId="crew4")
    s.row(y2,[(440,A+"mission_2"),(452,A+"deco_8"),(464,A+"deco_8"),(490,A+"deco_8"),(500,A+"mission_2"),(552,"sflglobe"),(582,A+"deco_20"),(642,A+"deco_20"),(658,"orion_console_4"),(810,"orion_console_4"),(838,A+"deco_8"),(850,A+"chair_1"),(860,A+"deco_8"),(880,"orion_console_4"),(900,"orion_model_2"),(918,A+"mission_2")]); s.crowd(450,540,y2,2); s.crowd(820,900,y2,2)
    for x in(485,680,810,930-12): s.hang("sflchandelier",x,y2+84)
    furnish(s,20,985,SPINE,[A+"deco_20",A+"chair_2",G+"deco_2",A+"storage_9",A+"deco_20",G+"deco_2"],28); s.crowd(60,440,SPINE,2); s.crowd(640,950,SPINE,2)
    s.shaft(UP1,SPINE,y); s.shaft(UP2,SPINE,y2); s.station(500,s.name); s.gate(0); s.gate(W); return s
ALL=(d_engine,d_dock,d_forge,d_homes,d_market,d_garden,d_cathedral,d_farm,d_academy,d_archive,d_bridge)
TITLES=[("引擎圣堂","五座反应堆，每十一秒跳一次。",0),("船坞","护卫舰、改装台，和你的船。",1),("铸造坊","船壳上每一块补丁都是这里浇的。",2),("居住区","十万人睡在这里。你的舱房也在。",3),("市集","嘶牙的厨房在招牌下面，闻着味道走。",4),("穹顶花园","两棵树比任何人都老。",5),("名字大教堂","没有回来的人，名字都在玻璃上。",6),("农业舱","五层田，一层水，永远是上午。",7),("学院与医疗舱","左边治无知，右边治别的。",8),("档案馆","星图厅。伊洛和赛弥在这里。",9),("舰桥","霍克舰长在最前面的窗边。",10)]
def build(out,dump):
    """all districts on one map; world coordinates equal map coordinates"""
    import anchors, landmarks
    M=Map(WW,H)
    for i,f in enumerate(ALL):
        s=f(); light(s); bad=anchors.check(s.m,s.name,prune=True,quiet=True); paste(M,s.m,OFF+i*1000)
        for q in bad: print("  ark",s.name,*q)
    # stern: engine bells, bow: ram
    E=Arch(M,IND); 
    for y,r in((84,26),(150,34),(222,30)): E.poly([(OFF,y-r*.55),(OFF,y+r*.55),(44,y+r),(38,y+r),(38,y-r),(44,y-r)],"exousia_tile17"); E.poly([(60,y-r*.8),(60,y+r*.8),(66,y+r*.76),(66,y-r*.76)],"aurea_tile4"); E.m.rect(30,int(y-r),9,int(2*r),"aurea_tile1")
    M.both(OFF-14,44,14,220,"exousia_tile17"); M.rect(OFF-2,SPINE-1,2,44,"exousia_tile19"); x=OFF+11000
    E.poly([(x,44),(x+30,56),(x+118,128),(x+118,140),(x+30,190),(x,200)],"aurea_tile1"); E.poly([(x,120),(x+112,131),(x+112,137),(x,150)],"exousia_tile19"); M.both(x,200,12,8,"aurea_tile1")
    bad=anchors.check(M,"ark",prune=True); st=[k for k,v in M.ents.items() if ["playerstart"] in v][0]
    M.stage(st[0],st[1]+8,"sflscene","director",scene="/scripts/sfl/scene_morning.config",cell=[st[0],st[1]+8])
    c=M.save(out,"/dungeons/sfl/morning","sflmorningstar",protected=True)
    landmarks.run(out,dump,LIFTS)
    dump({"stations":[{"name":n,"text":t,"uid":"ark_portal_%d"%k,"at":[OFF+k*1000+PORTX+2,SPINE+3]} for n,t,k in TITLES],"length":WW},out,"/interface/sfl/stations.config")
    ev=[{"id":"cp","act":[{"checkpoint":list(st)}]},
        {"id":"first","when":{"flags":["p_belt"],"no":["p_dock"]},"act":[{"flag":"p_dock"},{"delay":1.5,"radio":[["none","晨星号。从船尾到船头，十一公里。你的船穿过船坞大门的时候，灯一盏一盏亮起来，一直亮到看不见的地方。"],["hawk","欢迎登船。舰桥在最前面，离你九公里。乘光柱下到大道上，走进蓝色的传送门，选“舰桥”。"],["wrench","也可以走过去。上一个这么干的人，路上结了婚。"]]}]},
        {"id":"back","when":{"flags":["c1_vision"],"no":["c1_done"]},"act":[{"delay":1.5,"radio":[["hawk","到舰桥来。把你看见的，一样一样告诉我。"]]}]}]
    LINE=["引擎圣堂。五座反应堆排成一列，像五颗轮流跳动的心脏。","","铸造坊。铁水从二十层楼高的地方落下来，没有人抬头看。","居住区。窗户一格一格亮着，每一格里都有人在吵架、做饭、睡觉。","市集。二十三种语言在讨价还价，用的是同一种表情。","穹顶花园。玻璃外面是真空，玻璃里面在刮风。没有人说得清风是从哪里来的。","名字大教堂。每死一个人，玻璃上就多一小块颜色。","农业舱。空气是甜的。这艘船有一半的力气花在让这里保持上午。","学院与医疗舱。走廊尽头有个孩子在背星座的名字，背错了一个，那颗星已经不在了。","档案馆。墙壁不是人类造的，灯也不是。它们只是同意留在船上。","舰桥。窗户比你见过的大多数教堂都高。"]
    for k,t in enumerate(LINE):
        if t: a=OFF+k*1000; ev.append({"id":"see_%d"%k,"when":{"enter":[a+60,60,a+940,350]},"act":[{"delay":.5,"radio":[["none",t]]}]})
    dump({"events":ev},out,"/scripts/sfl/scene_morning.config"); return c,M
if __name__=="__main__":
    import tiles,anchors,landmarks,gen_ships,time; from concurrent.futures import ProcessPoolExecutor as P
    pick=[int(a) for a in sys.argv[1:]] or range(11)
    def go(i):
        s=ALL[i](); b=anchors.check(s.m,s.name,prune=True); m=s.m; ob=[(x,y,e[1]) for (x,y),l in m.ents.items() for e in l if e[0]=="object"]; tiles.draw(m.bg,m.fg,[q[0] if q else None for q in m.mats],ob,(0,64,1000,344),(24,30,60),.25,"/tmp/d%d.png"%i); return i
    with P(3) as p: list(p.map(go,pick))
