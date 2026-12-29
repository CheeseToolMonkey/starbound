"""Who may use which borrowed furniture. A family belongs to at most two districts; everything else in a room comes from the district's own painted set."""
import re, decor
FAM=[("arcana_exousia_office","academy homes"),("arcana_exousia_science","academy"),("arcana_exousia_med","academy"),("arcana_exousia_tech","engine bridge"),("arcana_exousia_mil","dock bridge"),("arcana_exousia_heavy","dock forge"),("arcana_exousia","engine dock"),
 ("arcana_orion","academy dock"),("orion","academy dock"),("lunar","races market"),("misc","market homes"),("workshop","engine dock"),("runic","archive races"),("bleuark","archive cathedral"),("aurea","bridge"),("luye","farm market"),("steelblades","forge engine"),("monarch","bridge races"),("neonwave","market"),("astral","garden cathedral"),
 ("studio","homes academy"),("nether","archive market"),("archaic","cathedral archive"),("romantic","homes garden"),("havencrest","cathedral"),("scorpio","market"),("anarkyons","forge"),("catacomb","cathedral"),("horizon","archive"),("empress","bridge market"),("gaea","races garden"),("cyberpunk","market"),("springpalms","farm races"),
 ("gilten","bridge"),("syntek","dock"),("elysia","garden academy"),("hephaestus","forge"),("precursor","archive"),("solar","races"),("aeterna","garden"),("glade","garden cathedral"),("medieval","races"),("auto","forge engine")]
PLANTS=re.compile(r"arcana_exousia_props?_deco_(19|2\d)$")
def family(n):
    if PLANTS.search(n) or n in("arcana_orion_deco_4","orion_deco_4","orion_deco_7","orion_deco_8","orion_deco_10","orion_deco_11","orion_deco_12"): return "farm garden"
    for k,v in FAM:
        if k in n: return v
    return ""
def ok(n,place):
    """may this place use the thing? chapters may borrow anything, districts only what is theirs"""
    if n.startswith("sfl") or place not in decor.SET or place[0]=="c" and place[1:].isdigit(): return True
    f=family(n); return place in f.split() if f else True
SLEEP={"home","homeblue","homelunar","homesand","homecity","bunk","cabin","barracks","keephome"}
def pick(place,q,rng): return "sfld_%s_%s"%(place,q)+(str(["",1,2][int(rng.integers(3))]) if q in decor.MORE else "")
d=lambda place,*g: [["sfld_%s_%s"%(place,q) for q in s.split("+")] for s in g]
def room(kind,place,R,rng):
    """the furniture of one room: what the place owns, mixed with what it may borrow"""
    if place not in decor.SET: return R
    d=lambda place,*g: [[pick(place,q,rng) for q in s.split("+")] for s in g]
    q=lambda l: [g for g in l if all(ok(n,place) for n in g)]
    big=[g for g in d(place,"bed+lamp","seat+table+seat","cabl","shelf","plant","cab","crate","div","shelf+cratel","desk+seat")] if kind in SLEEP else d(place,"desk+seat","shelf","cab","seat+table+seat","cratel","plant","cabl","lamp","crate","div","shelf+shelf","desk+seat+lamp")
    k=list(rng.permutation(len(big)))[:7]; own=[big[i] for i in sorted(k)]; own=[big[0]]+[g for g in own if g!=big[0]]; b=q(R["floor"]); b=[b[i] for i in rng.permutation(len(b))[:6 if place[0]!="c" or not place[1:].isdigit() else 8]]
    small=[["sflx_%s_%s"%(place,n)] for n in SMALL.get(place,()) ]; extra=[small[int(rng.integers(len(small)))]] if small and rng.random()<.3 else []
    walls=q(R["wall"])[:4]+d(place,"pic","ledge","dial","flag","pics","sign","pic","ledge","pics"); return dict(floor=[x for p in zip(own,b) for x in p]+own[len(b):]+b[len(own):]+extra,wall=walls,top=q(R["top"]),lamp=q(R["lamp"])[:1]+d(place,"hang","hang"),win=R["win"])
SMALL=dict(engine=("coolant",),dock=("pump",),forge=("quench",),homes=("cat","piano","tent"),market=("claw","tank"),races=("floran",),garden=("bees",),cathedral=("candles",),farm=("coop",),academy=("helix","scanner"),archive=("reader",),bridge=("helm","trophies"),c1=("still",),c2=("shrine",),c3=("shell",),c4=("menu",),c5=("oven",),c6=("letters",),c7=("press","subject"),c8=("dove","treaty"),c9=("helmets",),c10=(),c11=("barricade",),c12=("stool","gardener"))
STREET=dict(engine="crate cratel plant lamp div",dock="crate cratel lamp plant div",forge="cratel crate plant lamp div",homes="seat+plant lamp crate div plant",market="desk lamp crate plant table+seat",races="plant desk lamp crate div",garden="plant lamp div seat+seat crate",cathedral="lamp plant div seat+seat crate",farm="crate cratel div plant lamp",academy="lamp seat+seat plant crate div",archive="plant lamp div crate cratel",bridge="lamp div plant crate seat+table+seat")
def street(items,place,rng):
    """things for a street: the allowed ones and the place's own"""
    if place not in decor.SET: return items
    from rooms2 import full
    return [g for g in items if all(ok(full(n),place) for n in g.split("+"))]+["+".join(pick(place,q,rng) for q in g.split("+")) for g in STREET.get(place,"lamp plant crate cratel div").split()*2]
# 大件旁边配的小件：左边、右边，隔开的格数。都不挡路，人从前面走过去
COMPANY=dict(sflx_market_tank=((5,"seat table"),(1,"feed")))       # 鱼缸：一把椅子，靠餐车一侧放得下就配一张拉面桌；鱼食摊贴着缸，和后面的娃娃机留出缝
DINE=dict(sitPosition=[-5,18],sitFlipDirection=True)               # 有桌子的那把椅子：脚踩平地面，脸朝桌子，比椅子中线靠桌 3 像素。翻向后引擎把横坐标也翻过去，所以写负数
def company(s,place,n,x,y,w):
    from town import dims
    for left,(gap,L) in zip((True,False),COMPANY[n]):
        X=x-gap if left else x+w+gap; seat=None
        for q in L.split():
            q="sfld_%s_%s"%(place,q); d=dims(q)[2]-dims(q)[0]; X-=d if left else 0
            if X>8 and X+d<s.W-8 and (s.m.fg[y-1,X:X+d]>0).all() and s.put(q,X,y,"right" if left else "left"):
                if q.endswith("_seat"): seat=s.last
                elif q.endswith("_table") and seat: [b[2].setdefault("parameters",{}).update(DINE) for b in s.m.ents[seat[1:]] if b[1]==seat[0]]
            X+=-1 if left else d+1
ONCE={"engine","dock","forge","market","races","garden","cathedral","farm","academy","archive","bridge"}
def signatures(s,place,ys=None):
    """the big one-off pieces: on every deck where the street leaves room, against the back wall, from the ceiling"""
    import numpy as np
    from town import dims
    m=s.m; r=s.rng; got={}
    P=[(n,q) for n,q in decor.SIG.items() if q["place"]==place and q["kind"]!="roof"]      # 屋顶设备只由 roofs.py 摆
    ys=ys or sorted({y for _,_,y,_ in getattr(s,"decks",[])}|set(getattr(s,"levels",[]))|{h[1] for h in s.houses})
    for n,q in sorted(P,key=lambda t:-t[1]["w"]):
        want=2 if q["w"]>=13 else 3 if q["w"]>=9 else 4; L=[]
        for y in ys:
            if q["kind"]=="floor":
                for x in range(16,s.W-q["w"]-16,3):
                    if not s.occ[y:y+q["h"],x:x+q["w"]].any() and not m.fg[y:y+q["h"]+1,x-1:x+q["w"]+1].any() and (m.fg[y-1,x:x+q["w"]]>0).all(): L.append((x,y))
            elif q["kind"]=="wall":
                for yy in range(y+7,y+15,3):
                    for x in range(16,s.W-q["w"]-16,5):
                        b=(slice(yy-1,yy+q["h"]+1),slice(x-1,x+q["w"]+1))
                        if not s.occ[b].any() and not m.fg[b].any() and (m.bg[b]>0).all(): L.append((x,yy))
            else:
                for x in range(16,s.W-q["w"]-16,5):
                    for yy in range(y+10,min(s.H-2,y+70)):
                        if m.fg[yy,x:x+q["w"]].all():
                            b=(slice(yy-q["h"]-1,yy),slice(x,x+q["w"]))
                            if not s.occ[b].any() and not m.fg[b].any(): L.append((x,yy-q["h"]))
                            break
                        if m.fg[yy,x:x+q["w"]].any(): break
        C=[(x+q["w"]//2,y) for (x,y),l in m.ents.items() for e in l if e[0]=="object" and e[1]==n] if place in ONCE else []       # 按职能搭好的城区已经给它们留了位置，这里只补缺的
        want=1 if place in ONCE else want
        for i in r.permutation(len(L)):
            x,y=L[i]
            if len(C)>=want: break
            if all(abs(x-a)>90 or abs(y-b)>40 for a,b in C) and not s.occ[y:y+q["h"],x:x+q["w"]].any(): m.obj(x,y,n,"right"); s.occ[y:y+q["h"],x:x+q["w"]]=True; C.append((x,y)); n in COMPANY and company(s,place,n,x,y,q["w"])
        got[n]=len(C)
    return got
