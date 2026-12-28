"""Second pass over the prologue and chapter 1 maps: furnished decks, living quarters inside the hull, cellars under the camps."""
import types, numpy as np
from town import Town, dims
from ms import CREAM, RUST, TITAN, SAND, BARN, ROYAL, DARK, SLATE, BRICK
def kit(s,style=None,seed=77,place=None):
    """the district tools on a map that was made with the ark's tools; what already stands there is respected"""
    T=Town.__new__(Town); m=s.m; T.m=m; T.s=dict(CREAM,**(style or {})); T.name="dress"; T.place=place; T.W,T.H=m.w,m.h; T.rng=np.random.default_rng(seed); T.occ=np.zeros((m.h,m.w),bool); T.lifts=s.lifts; T.goals={}; T.houses=[]; T.people=0; T.decks=[]; T.stops=[]; T.levels=[0]
    for (x,y),l in m.ents.items():
        for e in l:
            if e[0]=="object" and not e[1].startswith(("sfllight","sfllift","sflcolossus","sflgreatbell","sfldread","sflfrigatedock","sflsiege")):
                a,b,c,d=dims(e[1]); T.occ[max(0,y+b):y+d,max(0,x+a):x+c]=True
                if "uniqueId" in e[2].get("parameters",{}): T.occ[max(0,y):y+6,max(0,x+a-1):x+c+1]=True
            elif e[0]=="npc": T.occ[max(0,y-3):y+2,max(0,x-2):x+3]=True
    return T
def rooms(T,x0,x1,y,h,kinds,**k):
    """one deck, split evenly between the kinds of room"""
    n=len(kinds); e=[x0+(x1-x0)*i//n for i in range(n+1)]
    for i,q in enumerate(kinds): T.furnish(e[i],e[i+1]-1,y,h,q,**k)
def port(s,x,yy,w=22,right=True,left=False,run=8):
    """an extra landing in a shaft made by Site.shaft"""
    S=s.s; m=s.m; m.rect(x,yy-1,w,1,S["floor"]); m.rect(x+3,yy-1,6,1,S["plat"]); m.rect(x+13,yy-1,6,1,S["plat"])
    for on,a in((right,x+w),(left,x-run)):
        if on: m.air(a,yy,run,8,S["dark"]); m.rect(a,yy-1,run,1,S["floor"])
def quarter(s,T,x0,x1,y,h,pool,styles,trim,floors=(2,4),fh=(10,12),props=(),light="warm",widths=(30,46),gap=(7,13)):
    """a street with houses inside solid hull or rock"""
    m=s.m; S=T.s; m.air(x0,y,x1-x0,h,S["dark"]); m.rect(x0,y-1,x1-x0,1,S["street"]); m.rect(x0,y-2,x1-x0,1,trim); m.rect(x0,y+h,x1-x0,1,trim)
    for x in range(x0+20,x1-8,44): m.rect(x,y,4,h,S["rib"],"bg"); T.poly([(x-7,y+h),(x+11,y+h),(x+4,y+h-7),(x,y+h-7)],S["rib"],fg=False)
    m.rect(x0,y+h-3,x1-x0,1,S["line"],"bg") if "line" in S else None
    T.decks=[(x0,x1,y+h+4,4)]; T.street_rooms(x0+3,x1-3,y,pool,styles,widths=widths,floors=floors,gap=gap,fh=fh,props=list(props) or None,roofs=("flat",),up=.3)
    T.glow(x0+6,y+8,x1-4,y+h-3,light,20); T.decks=[]
def cellar(s,T,x0,x1,y,h,kinds,stairs,style,seed=3,light="warm"):
    """rooms side by side below the floor y (the floor cell row is y-1); stairs = left cells of the hatches"""
    m=s.m; S=dict(T.s,**style); f=y-6-h; rng=np.random.default_rng(seed); m.both(x0-3,f-4,x1-x0+6,h+8,S["mass"]); m.rect(x0-3,f-4,x1-x0+6,1,S["trim2"]); m.air(x0,f,x1-x0,h,S["back"]); m.rect(x0,f-1,x1-x0,1,S["street"]); m.rect(x0,f+h,x1-x0,1,S["trim2"]); T.occ[f:f+h,x0:x1]=False
    for a in stairs:
        T.clear(a-1,y-1,10,3); m.air(a,f,8,y-f,S["dark"]); T.occ[f:y+4,a-1:a+9]=True
        for q in range(y-1,f,-4): m.rect(a,q,8,1,S["plat"])
    x=x0; k=0
    while x<x1-14:
        w=min(int(rng.integers(26,44)),x1-x); w=x1-x if x1-x-w<16 else w
        m.rect(x,f,w,h,S["back"] if k%2 else S["skirt"],"bg"); m.rect(x,f,w,2,S["skirt"],"bg"); m.rect(x,f+2,w,1,S["edge"],"bg"); m.rect(x,f,1,h,S["post"],"bg"); m.rect(x+1,f,1,h,S["frame"],"bg")
        T.furnish(x+2,x+w-1,f,h,kinds[k%len(kinds)],gap=(0,3)); T.glow(x+w//2,f+7,x+w//2+1,f+8,light); k+=1; x+=w
    for a in stairs: m.rect(a,f,8,y-f-1,S["dark"],"bg")
    return f
def box(s,T,x,y,uid,items,text):
    """a locker with supplies, once per character"""
    T.clear(x-3,y,8,5); s.place("sfllocker",x,y,uid=uid,give=[{"name":n,"count":c} for n,c in items],radio=[["none",text]])
def log(s,T,x,y,uid): T.clear(x-3,y,7,6); s.place("sflterminal",x,y,uid=uid,reuse=True,dialog=uid)
def features(T,world):
    """the one-off pieces Codex drew for this map"""
    import interiors; T.world=world; [print("  no room for",n) for n in interiors.feature(T)]
CARGO=["sb:storage_10","mi:tallOutpostCrate","mi:largeOutpostCrate","wo:container_12","xp:deco_8","wo:deco_17"]
def k17(s):
    y,B=90,216; HO,LI=106,154
    port(s,676,HO); port(s,676,LI); T=kit(s,RUST,17)
    # inside the bow half, between the two shafts: a street of crew houses and the lower hold
    quarter(s,T,706,892,LI,46,["cabin","kitchen","bunk|clinic","laundry","class","records","cabin|office","mess","chapel"],[CREAM,ROYAL,RUST,CREAM,SLATE],"aurea_tile1",floors=(2,5),props=["gi:deco_2","mi:metroBench","au:deco_20","or:deco_11"])
    quarter(s,T,706,892,HO,36,["cargo","store","work","scrap","engine","server","cargo|green"],[RUST,TITAN],"aurea_tile1",floors=(2,4),props=CARGO)
    s.lifts and T.block(676,y,22,B-y+10)
    rooms(T,70,130,y,20,["cargo","control"]); 
    rooms(T,143,220,y,13,["cafe","records"]); rooms(T,266,362,y,13,["bar","boutique","florist"]); rooms(T,143,220,y+15,13,["cabin","cabin","office"]); rooms(T,266,362,y+15,13,["cabin","studio","cabin"]); rooms(T,143,220,y+30,22,["library","noble"]); rooms(T,266,362,y+30,22,["class","dining","records"])
    rooms(T,464,528,y,13,["engine","work"]); rooms(T,590,650,y,13,["foundry"]); rooms(T,464,528,y+15,13,["server","control"]); rooms(T,590,650,y+15,13,["work","store"]); rooms(T,464,528,y+30,13,["lab"]); rooms(T,590,650,y+30,13,["engine"]); rooms(T,464,528,y+45,20,["control"]); rooms(T,590,650,y+45,20,["server"])
    rooms(T,710,762,B,24,["control","office"]); T.scatter(764,890,B,["orion_console_4","au:deco_8","au:chair_1"],.4)
    rooms(T,1012,1078,y+16,20,["cargo"]); rooms(T,1114,1154,y+16,20,["work"]); T.scatter(956,1090,y,CARGO,.55); T.scatter(1130,1238,y,CARGO,.55)
    log(s,T,884,LI,"k17_crew"); log(s,T,712,HO,"k17_hold")
    box(s,T,884,HO,"k17_box1",[("sflsandbag",4),("bandage",8),("salve",3),("money",300)],"货舱最里面的柜子：绷带、药膏，还有某个水手没来得及带走的工资。")
def huie(s,lz,w1,cy,y3,yb):
    T=kit(s,SAND,71,'c1')
    # camp of the expedition, with a dugout below
    T.clear(192,lz,34,30); T.house(192,lz,32,["mess|store","bunk","control"],11,TITAN,"flat"); cellar(s,T,96,268,lz,13,["bunk","clinic","mess","armory","cargo","office"],(98,250),TITAN); T.scatter(94,190,lz,["mi:tallOutpostCrate","sb:storage_10","floodlights","wo:deco_17"],.35)
    # the fallen dreadnought: crew decks as they were left, and the bilge
    rooms(T,524,618,w1,13,["redwork","armory","engine"]); rooms(T,694,778,w1,13,["redoffice","mess"]); rooms(T,524,616,w1+15,13,["bunk","redoffice","bunk"]); rooms(T,694,778,w1+15,13,["bunk","control"]); rooms(T,524,616,w1+30,14,["server","clinic"]); rooms(T,694,778,w1+30,14,["bunk","store"])
    cellar(s,T,530,776,w1,13,["scrap","bunk","engine","cargo","redwork","armory","clinic"],(560,752),RUST,light="fire")
    # the sand people: three furnished galleries and the houses under the well
    rooms(T,1068,1136,cy,13,["homesand","spice"]); rooms(T,1188,1256,cy,13,["tea","homesand"]); rooms(T,1068,1136,cy+15,13,["homesand","cloth"]); rooms(T,1188,1256,cy+15,13,["library","homesand"]); rooms(T,1068,1136,cy+30,20,["chapel","library"]); rooms(T,1188,1256,cy+30,20,["scribe","potion"])
    f=cellar(s,T,1040,1290,cy,14,["homesand","spice","kitchen","homesand","library","tea","cloth","homesand"],(1072,1246),SAND); log(s,T,1160,f,"huie_cellar")
    for i,x in enumerate((1100,1130,1200,1226)): s.person(x,f,"sandman",dialogId="sandman%d"%(1+i%2),mode="wander",wanderRange=6)
    # under the battery
    cellar(s,T,1586,1716,y3,13,["redwork","armory","bunk","redoffice"],(1594,1690),DARK,light="fire")
    T.skyline(284,486,min(int(v) for v in (yb,))-14,18,46,["sandstoneblock","moonrock"],["precursorpanel"],10,24,.12,(8,40)); T.skyline(908,1008,yb-14,20,44,["sandstoneblock","moonrock"],["precursorpanel"],10,22,.12,(6,26))
    features(T,"sflhuie")
def dig(s):
    T=kit(s,DARK,8); rooms(T,28,132,390,20,["redwork","bunk","redoffice"])
    # the ring's barracks half way down the first shaft
    port(s,140,330,right=False,left=True); quarter(s,T,22,132,330,40,["bunk","redwork","mess","redoffice","armory","clinic"],[DARK,RUST],"exousia_tile17",floors=(2,4),props=CARGO,light="fire")
    for r in range(4): h=13 if r<3 else 30; rooms(T,172,236,280+15*r,h,[["ruin","precursor"],["crypt"],["library"],["precursor"]][r]); rooms(T,350,416,280+15*r,h,[["precursor"],["ruin","library"],["crypt"],["scribe"]][r])
    rooms(T,184,258,160,30,["bunk","mess"]); 
    for r in range(3): h=13 if r<2 else 24; rooms(T,264,328,160+15*r,h,[["redwork"],["redoffice","lab"],["library"]][r]); rooms(T,354,416,160+15*r,h,[["armory"],["bunk"],["lab"]][r])
    # the sealed library beside the last shaft
    port(s,818,240); T.s=dict(T.s,dark="precursorpanel",street="precursorfloor2",rib="precursorsloped",line="slopedshinygold"); quarter(s,T,848,934,240,52,["library","precursor","crypt","scribe","ruin"],[dict(DARK,shell="precursorsloped",back="precursorwall",skirt="precursorpanel",edge="slopedshinygold",post="precursordetail",slab="precursorfloor2",trim2="precursordetail")],"slopedshinygold",floors=(3,5),widths=(30,38),light="cool")
    T.block(140,280,22,130); log(s,T,30,330,"dig_barrack"); log(s,T,928,240,"dig_vault"); box(s,T,126,390,"dig_box",[("bandage",8),("salve",3),("torch",20)],"赤环的补给柜。最上面压着一张纸条：“给下来的人。上来的人不用。”")
    features(T,"sfldig")
def front(s,F,hx):
    T=kit(s,CREAM,19,'c1'); rooms(T,126,172,F,13,["mess"]); rooms(T,172,238,F,30,["control","armory"]); rooms(T,126,168,F+15,17,["office"])
    f=cellar(s,T,122,280,F,14,["bunk","clinic","mess","armory","store","kitchen"],(140,268),TITAN); log(s,T,200,f,"front_mess")
    for x,c in((170,"huie_s1"),(222,"huie_s2")): s.person(x,f,"allysoldier",dialogId=c,mode="wander",wanderRange=6)
    T.skyline(338,900,F-8,16,58,["exousia_tile17","moonrock","exousia_tile21"],["sulphurbrick" if 0 else "aurea_tile11"],12,30,.06,(6,44))
    features(T,"sflfront")
