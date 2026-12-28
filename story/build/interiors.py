"""What stands in a room. Every room gets one main piece, a few companions and one open spot; what the rooms next door, above, below
and in the same building already show is avoided. rooms.csv (docs/art/interiors) may prescribe single kinds of room."""
import csv,os,functools
import numpy as np
import decor
TABLE=os.environ.get("SFL_ROOMS","/home/user/starbound/docs/art/interiors/rooms.csv")
ROLE={}
for r,ks in dict(sleep="home homeblue homelunar homesand homecity keephome",berth="bunk cabin barracks",office="office redoffice control class scribe studio lab",
    eat="cafe noodle bar mess dining tea kitchen keepkitchen",shop="records grocer boutique spice cloth potion arms gadget florist pets",store="store cargo armory laundry").items():
    for k in ks.split(): ROLE[k]=r
# pieces of the place's own set: heads may carry a room, the others only accompany
HEAD=dict(sleep="bed+lamp bed cabl+seat shelf+seat seat+table+seat cab+plant",berth="bed+crate bed+cab bed",office="desk+seat desk+seat+lamp seat+desk+shelf",eat="seat+table+seat seat+table cabl+seat",
    shop="shelf+shelf cabl+crate cab+shelf crate+cabl",store="cratel+crate shelf+cratel cratel+cratel",public="shelf+cab cabl+plant div+seat+seat cab+cabl")
SIDE=dict(sleep="cab cabl shelf plant crate div lamp seat+table",berth="cab shelf crate lamp seat cratel",office="shelf cab plant lamp cabl div",eat="cabl shelf plant div lamp crate",
    shop="shelf crate cab plant lamp cratel div",store="cratel crate shelf lamp cab",public="shelf plant lamp div cabl crate seat+seat")
ROWS={"class","mess","chapel","barracks","server","library","stacks","clinic","cargo"}       # here a repeated piece makes sense
LAYOUT=dict(store=("stock","left","right"),berth=("left","right","split"))
WALL="pic ledge pics dial flag sign".split()
def role(kind): return ROLE.get(kind,"public")
def width(g):
    from town import dims
    return sum(dims(n)[2]-dims(n)[0] for n in g)
def low(g,h):
    from town import dims,base
    return all(dims(n)[3]-base(n)<=h for n in g)
def own(place,q):
    """all versions of a group of the place's own pieces"""
    if place not in decor.SET: return []
    out=[]
    for v in range(3):
        g=["sfld_%s_%s%s"%(place,p,((v+i)%3 or "") if p in decor.MORE else "") for i,p in enumerate(q.split("+"))]
        if g not in out: out.append(g)
    return out
def sort_of(n): return n.rstrip("0123456789") if n.startswith("sfld_") else n
@functools.lru_cache(None)
def table(path):
    """rows of rooms.csv: kind -> [dict(world, layout, main, side, wall, lamp)]"""
    out={}
    if not os.path.exists(path): return out
    for r in csv.DictReader(open(path,encoding="utf-8-sig")):
        g=lambda c: [q.split("+") for q in (r.get(c) or "").split()]
        out.setdefault(r["房型"].strip(),[]).append(dict(world=(r.get("世界") or "").strip(),layout=(r.get("布局") or "").strip(),main=g("主物"),side=g("配角"),wall=g("墙面"),lamp=g("灯")))
    return out
def groups(l,place):
    from rooms2 import full
    out=[]
    for g in l:
        if any(n.startswith("own:") for n in g): out+=own(place,"+".join(n.split(":",1)[1] for n in g)) if all(n.startswith("own:") for n in g) else []
        else: out.append([full(n) for n in g])
    return out
class Rooms:
    """remembers the rooms of one map"""
    def __init__(s,name): s.name=name; s.L=[]; s.use={}
    def near(s,x0,x1,y,home):
        for r in s.L:
            dx=max(0,max(x0,r["x0"])-min(x1,r["x1"])); dy=abs(y-r["y"])
            w=1. if home is not None and r["home"]==home else 1. if dx<34 and dy<16 else .5 if dx<80 and dy<40 else 0
            if w: yield w,r
    def cost(s,g,N):
        """how familiar is this group to somebody who has just seen the rooms around?"""
        c=0.
        for n in g:
            c+=.07*s.use.get(n,0)
            for w,r in N: c+=w*(1. if n in r["things"] else .3 if sort_of(n) in r["sorts"] else 0)
        return c/len(g)
    def plan(s,x0,x1,y,h,kind,R,place,rng,home=None,fill=.96):
        """-> dict(seq: groups and numbers (= empty cells) from left to right, wall, lamp, top, layout, main)"""
        from own import ok
        W=x1-x0; ro=role(kind); N=list(s.near(x0,x1,y,home)); fits=lambda g: width(g)<=W and low(g,h)
        T=[t for t in table(TABLE).get(kind,()) if t["world"] in("",place or "",s.name)]; T=[t for t in T if t["world"]] or T
        t=min(T,key=lambda t:sum(w for w,r in N if r["row"]==id(t))+.01*rng.random()) if T else None
        borrowed=[g for g in R["floor"] if all(ok(n,place) for n in g)]
        side=[(g,.12 if i<5 else 0) for i,g in enumerate(borrowed)]+[(g,-.05) for q in SIDE[ro].split() for g in own(place,q)]
        heads=[(g,.55 if i<2 else .3) for i,g in enumerate(borrowed) if (width(g)>=3 or i<2) and (i<6 or width(g)>=5)]+[(g,.35 if i==0 else .1) for i,q in enumerate(HEAD[ro].split()) for g in own(place,q)]
        bed=lambda g: any("bed" in n and "bedside" not in n for n in g)
        if ro in("sleep","berth") and (ro=="berth" or not any(r["home"]==home and r["bed"] for r in s.L if home is not None)): heads=[q for q in heads if bed(q[0])] or heads
        if t:
            if t["main"]: heads=[(g,0) for g in groups(t["main"],place)]
            if t["side"]: side=[(g,.8) for g in groups(t["side"],place)]+[(g,b-.3) for g,b in side]     # the table first, then the usual things until the room is full
        best=lambda L,wide=0: min(L,key=lambda q:s.cost(q[0],N)-q[1]+.35*rng.random()+wide*width(q[0]))[0]
        heads=[q for q in heads if fits(q[0])]; side=[q for q in side if fits(q[0])]
        if not heads and not side: main=None
        else: main=list(best(heads or side))
        got=[main] if main else []; seen=set(main or ()); used=width(main) if main else 0; sets=int(bool(main) and len(main)>2)
        layouts=(t and t["layout"] and (t["layout"],)) or LAYOUT.get(ro,("left","right","centre","split")+(("rows","rows") if kind in ROWS else ()))
        lay=min(layouts,key=lambda l:sum(w for w,r in N if r["layout"]==l)+.5*rng.random())
        if main and lay=="rows":
            k=min(3,int(W*.6)//max(1,width(main)+1)); got=[main]*max(1,k); used=len(got)*width(main)
        spot=0 if lay=="stock" else int(rng.integers(2,5)) if W>=16 else 1 if W>=10 else 0
        rest=[]
        while side:
            side=[(g,a) for g,a in side if not seen&set(g) and used+width(g)<=W*fill-spot+.5 and not(len(g)>2 and sets)]
            if not side: break
            g=best(side,.05); rest.append(g); seen|=set(g); used+=width(g); sets+=len(g)>2
        rest.sort(key=lambda g:-width(g)); half=len(rest)//2
        if lay=="left": seq=got+rest[:half]+[spot]+rest[half:]
        elif lay=="right": seq=rest[half:]+[spot]+rest[:half]+got
        elif lay=="centre": seq=rest[1::2]+[(spot+1)//2]+got+[spot//2]+rest[::2]
        elif lay=="split": seq=got+rest[1::2]+[spot]+rest[2::2]+rest[:1]
        elif lay=="rows": seq=rest[1::2]+got[:1]+[q for g in got[1:] for q in(1,g)]+[max(0,spot-2)]+rest[::2]
        else: seq=sorted(got+rest,key=lambda g:-width(g)) if rng.random()<.5 else sorted(got+rest,key=width)
        slack=W-used-sum(q for q in seq if not isinstance(q,list)); out=[]; n=sum(isinstance(q,list) for q in seq)
        for q in seq:
            if isinstance(q,list) and out and isinstance(out[-1],list) and slack>0 and rng.random()<.4: k=1; out.append(k); slack-=k
            out.append(q)
        for i,q in enumerate(out):
            if not isinstance(q,list) and q>=2 and slack>0: k=min(slack,3); out[i]+=k; slack-=k
        lead=max(0,slack)//2 if lay in("centre","rows") else max(0,slack) if lay=="right" else 0
        walls=[(g,.15) for g in R["wall"] if all(ok(n,place) for n in g)]+[(g,0) for q in WALL for g in own(place,q)]
        if t and t["wall"]: walls=[(g,0) for g in groups(t["wall"],place)]
        hang=min(("one","even","side"),key=lambda l:sum(w for w,r in N if r["hang"]==l)+.6*rng.random())
        deco=min(("row","over","high","pair"),key=lambda l:sum(w for w,r in N if r["deco"]==l)+.6*rng.random())
        W_=[]; pool=[q for q in walls if low(q[0],h)]
        while pool and len(W_)<max(1,W//7): g=best(pool); W_.append(g); pool=[q for q in pool if q[0]!=g]
        lamps=[(g,.1) for g in R["lamp"] if all(ok(n,place) for n in g)]+[(g,0) for g in own(place,"hang")]
        if t and t["lamp"]: lamps=[(g,0) for g in groups(t["lamp"],place)]
        tops=[(g,0) for g in R["top"] if all(ok(n,place) for n in g)]
        return dict(kind=kind,x0=x0,x1=x1,y=y,h=h,home=home,seq=out,lead=lead,wall=W_,lamp=best(lamps) if lamps else None,top=best(tops) if tops else None,layout=lay,hang=hang,deco=deco,main=main,bed=bool(main) and bed(main),row=id(t) if t else None,things=set(),sorts=set())
    def keep(s,r,things):
        """what was really placed"""
        r["things"]=set(things); r["sorts"]={sort_of(n) for n in things if n.startswith("sfld_")}; r["floor"]=things; s.L.append(r)
        for n in r["things"]: s.use[n]=s.use.get(n,0)+1
