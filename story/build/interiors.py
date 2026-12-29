"""What stands in a room. Every room gets one main piece, a few companions and one open spot; what the rooms next door, above, below
and in the same building already show is avoided. Codex's tables in docs/art/interiors come first: rooms.csv (three versions of every kind
of room), layouts.csv (where things stand and which floor stays free), samples.csv (rooms laid out cell by cell), accents.csv (one-off pieces)."""
import csv,os,functools
import numpy as np
import decor
TABLES="/home/user/starbound/docs/art/interiors/"
ROLE={}
for r,ks in dict(sleep="home homeblue homelunar homesand homecity keephome",berth="bunk cabin barracks",office="office redoffice control class scribe studio lab",
    eat="cafe noodle bar mess dining tea kitchen keepkitchen",shop="records grocer boutique spice cloth potion arms gadget florist pets",store="store cargo armory laundry",
    works="boilers pumps breakers hoist moulds smelting scrapbay seedbed irrigation coldstore radio magazine").items():
    for k in ks.split(): ROLE[k]=r
# pieces of the place's own set: heads may carry a room, the others only accompany
HEAD=dict(sleep="bed+lamp bed shelf+seat seat+table+seat cab+plant",berth="bed+crate bed+cab bed",office="desk+seat desk+seat+lamp seat+desk+shelf",eat="seat+table+seat seat+table shelf+seat",
    shop="shelf+shelf shelf+crate cab+shelf crate+cab",store="cratel+crate shelf+cratel cratel+cratel",works="cratel+crate crate",public="shelf+cab cab+plant div+seat+seat shelf+plant")
SIDE=dict(sleep="cab shelf plant crate div lamp seat+table",berth="cab shelf crate lamp seat cratel",office="shelf cab plant lamp div",eat="cab shelf plant div lamp crate",
    shop="shelf crate cab plant lamp cratel div",store="cratel crate shelf lamp cab",works="crate cratel lamp",public="shelf plant lamp div cab crate seat+seat")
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
def rows(name):
    p=TABLES+name+".csv"
    return list(csv.DictReader(open(p,encoding="utf-8-sig"))) if os.path.exists(p) else []
@functools.lru_cache(None)
def table(kind,place=None): return [r for r in rows("rooms") if r["kind"]==kind and (r.get("世界") or place or "")==(place or "")]
@functools.lru_cache(None)
def shape(name): return next(({k:int(v) if v.isdigit() else v for k,v in r.items()} for r in rows("layouts") if r["shape"]==name),None)
def named(q,place):
    """the group a table cell names, or nothing if this place may not borrow it"""
    from rooms2 import full
    from own import ok
    g=[full(n) for n in q.split("+")] if q else []
    return g if g and all(ok(n,place) for n in g) else None
def cell(r,col,place):
    """groups of one of the table's Chinese columns: 'own:x' is the place's own piece, everything else a name as in rooms2.py"""
    import tiles
    out=[]
    for q in (r.get(col) or "").split():
        if q.startswith("own:"): out+=own(place,"+".join(n[4:] for n in q.split("+")))
        else:
            g=named(q,place)
            if g and all(n in tiles.OBJS() for n in g): out.append(g)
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
        bed=lambda g: any("bed" in n and "bedside" not in n for n in g)
        first=ro=="berth" or ro=="sleep" and not any(r["home"]==home and r["bed"] for r in s.L if home is not None)
        # a version of this kind of room that nobody near has yet; when all are taken the general rules below take over
        t=None; best_=9
        for q in table(kind,place):
            G=cell(q,"主物",place)+[named(q["primary"],place)]+own(place,q["local_primary"]); G=[g for g in G if g and fits(g)]
            if not G or not shape(q["shape"]): continue
            c=sum(w for w,r in N if r["row"]==q["variant"])+.4*sum(w for w,r in N if r["layout"]==q["shape"])+.05*s.use.get(q["variant"],0)+.3*rng.random()-(.6 if first and bed(G[0]) else 0)-(.25 if q.get("世界") else 0)
            if c<min(best_,1.2): t,best_,tg=q,c,G
        borrowed=[g for g in R["floor"] if all(ok(n,place) for n in g)]
        side=[(g,.12 if i<5 else 0) for i,g in enumerate(borrowed)]+[(g,-.05) for q in SIDE[ro].split() for g in own(place,q)]
        heads=[(g,.55 if i<2 else .3) for i,g in enumerate(borrowed) if (width(g)>=3 or i<2) and (i<6 or width(g)>=5)]+[(g,.35 if i==0 else .1) for i,q in enumerate(HEAD[ro].split()) for g in own(place,q)]
        if first: heads=[q for q in heads if bed(q[0])] or heads
        best=lambda L,wide=0: min(L,key=lambda q:s.cost(q[0],N)-q[1]+.35*rng.random()+wide*width(q[0]))[0]
        heads=[q for q in heads if fits(q[0])]; side=[q for q in side if fits(q[0])]
        if not heads and not side: main=None
        else: main=list(best(heads or side))
        if t: return s.arranged(t,tg,x0,x1,y,h,kind,R,place,rng,home,N,side,best,fill,bed)
        got=[main] if main else []; seen=set(main or ()); used=width(main) if main else 0; sets=int(bool(main) and len(main)>2)
        layouts=LAYOUT.get(ro,("left","right","centre","split")+(("rows","rows") if kind in ROWS else ()))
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
        return s.finish(dict(kind=kind,x0=x0,x1=x1,y=y,h=h,home=home,seq=out,lead=lead,layout=lay,main=main,bed=bool(main) and bed(main),row=None),R,place,rng,N,best)
    def arranged(s,t,G,x0,x1,y,h,kind,R,place,rng,home,N,side,best,fill,bed):
        """a room after Codex's table: main and second piece at the places of the layout, its open floor kept free, the rest filled with companions"""
        W=x1-x0; S=shape(t["shape"]); flip=any(r["layout"]==t["shape"] and not r["flip"] for w,r in N); pc=lambda v: W*((100-v) if flip else v)/100
        main=min(G,key=lambda g:s.cost(g,N)-(.5 if g is G[0] else 0)); lo,hi=sorted((pc(S["clear_from"]),pc(S["clear_to"]))); busy=[]
        if hi-lo>5: m=(lo+hi)/2; lo,hi=m-2.5,m+2.5
        def at(g,c):
            w=width(g); a=int(max(0,min(W-w,round(c-w/2))))
            for d in sorted(range(-W,W+1),key=abs):
                q=a+d
                if 0<=q<=W-w and all(q+w<=u or q>=v for u,v,_ in busy): busy.append((q,q+w,g)); return True
        at(main,pc(S["main_pct"])); seen=set(main)
        second=[g for g in cell(t,"配角",place)[:3]+[named(t["secondary"],place)]+own(place,t["local_secondary"]) if g and low(g,h) and not seen&set(g)]
        for g in second[:1]+sorted(second[1:],key=lambda g:s.cost(g,N)):
            if sum(width(q) for *_,q in busy)+width(g)<=W*.9 and at(g,pc(S["side_pct"])): seen|=set(g); break
        lo,hi=int(round(lo)),int(round(hi))
        while hi>lo and any(u<hi and v>lo for u,v,_ in busy):             # the open floor is what the two big pieces leave of it
            u,v,_=next(q for q in busy if q[0]<hi and q[1]>lo)
            if hi-v>=u-lo: lo=max(lo,v)
            else: hi=min(hi,u)
            if hi<=lo: break
        sets=len(main)>2
        while True:
            cuts=sorted([(u,v) for u,v,_ in busy]+([(lo,hi)] if hi>lo else [])); gaps=[]; p=0
            for u,v in cuts+[(W,W)]:
                if u-p>=2: gaps.append((p,u))
                p=max(p,v)
            if not gaps or sum(v-u for u,v,_ in busy)>=W*fill: break
            u,v=max(gaps,key=lambda q:q[1]-q[0]); L=[(g,a) for g,a in side if width(g)<=v-u and not seen&set(g) and not(len(g)>2 and sets)]
            if not L: break
            g=best(L,.03); w=width(g); sets|=len(g)>2; seen|=set(g); q=u if u>0 and rng.random()<.5 or v==W and rng.random()<.5 else v-w; busy.append((q,q+w,g))
        seq=[]; p=0
        for u,v,g in sorted(busy,key=lambda q:q[0]): seq+=[u-p,g]; p=v
        r=dict(kind=kind,x0=x0,x1=x1,y=y,h=h,home=home,seq=seq,lead=0,layout=t["shape"],main=main,bed=bed(main),row=t["variant"],flip=flip); s.use[t["variant"]]=s.use.get(t["variant"],0)+1
        return s.finish(r,R,place,rng,N,best,(cell(t,"墙面",place) or [None])[0] or named(t["wall"],place),named(t["lamp"],place),named(t["top"],place),S)
    def finish(s,r,R,place,rng,N,best,wall=None,lamp=None,top=None,S=None):
        """walls and light; what the table asks for goes first"""
        from own import ok
        W,h=r["x1"]-r["x0"],r["h"]
        walls=[(g,.15) for g in R["wall"] if all(ok(n,place) for n in g)]+[(g,0) for q in (("dial","sign") if role(r["kind"])=="works" else WALL) for g in own(place,q)]
        W_=[wall] if wall and low(wall,h) else own(place,S["wall_fallback"])[:1] if S else []
        hang=min(("one","even","side"),key=lambda l:sum(w for w,r in N if r["hang"]==l)+.6*rng.random())
        deco=min(("row","over","high","pair"),key=lambda l:sum(w for w,r in N if r["deco"]==l)+.6*rng.random())
        pool=[q for q in walls if low(q[0],h) and q[0] not in W_]
        while pool and len(W_)<max(1,W//7): g=best(pool); W_.append(g); pool=[q for q in pool if q[0]!=g]
        lamps=[(g,.1) for g in R["lamp"] if all(ok(n,place) for n in g)]+[(g,0) for g in own(place,"hang")]
        tops=[(g,0) for g in R["top"] if all(ok(n,place) for n in g)]
        return dict(r,flip=r.get("flip",False),wall=W_,lamp=lamp or (best(lamps) if lamps else None),top=top or (best(tops) if tops else None),hang=hang,deco=deco,things=set(),sorts=set())
    def keep(s,r,things):
        """what was really placed: [(name,x,y)]"""
        r["at"]=things; things=[q[0] for q in things]
        r["things"]=set(things); r["sorts"]={sort_of(n) for n in things if n.startswith("sfld_")}; r["floor"]=things; s.L.append(r)
        for n in r["things"]: s.use[n]=s.use.get(n,0)+1
# ---- Codex's sample rooms and one-off pieces
def world(s): return getattr(s,"world",None) or {"dock":"sflmorningstar"}.get(s.name,"sflms"+s.name)
def take(s,r,a,b):
    """clear the furniture standing between the columns a and b of a room"""
    from town import dims
    for q in list(r["at"]):
        n,X,Y=q; x0,y0,x1,y1=dims(n)
        if X+x0<b and X+x1>a:
            s.m.ents[X,Y]=[e for e in s.m.ents[X,Y] if e[0]!="object" or e[1]!=n]; s.occ[Y+y0:Y+y1,X+x0:X+x1]=False; r["at"].remove(q)
def spans(s,r):
    """the longest stretch of the room's floor that is neither stairs, door nor story"""
    from town import dims
    mine=np.zeros(s.W+1,bool)
    for n,X,Y in r["at"]: x0,_,x1,_=dims(n); mine[X+x0:X+x1]=True
    ok=[not s.m.fg[r["y"]:r["y"]+4,x].any() and s.m.fg[r["y"]-1,x]>0 and (mine[x] or not s.occ[r["y"]:r["y"]+4,x].any()) for x in range(r["x0"],r["x1"])]+[False]; best=(0,0); a=None
    for i,v in enumerate(ok):
        if v and a is None: a=i
        if not v and a is not None:
            if i-a>best[1]-best[0]: best=(a,i)
            a=None
    return r["x0"]+best[0],r["x0"]+best[1]
def feature(s):
    """put Codex's samples and one-off pieces into the rooms they are meant for; returns the names that found no room"""
    from town import dims
    L=getattr(getattr(s,"rooms",None),"L",[]); w=world(s); done=set(); lost=[]
    if not L: return []
    def near(slot,kind,need):
        R=[(r,spans(s,r)) for r in L if r["y"] and id(r) not in done]; R=[(r,q) for r,q in R if q[1]-q[0]>=need]; want=s.W*(int(slot)*2-1)/6; street=(getattr(s,"levels",None) or [0])[0]
        for test in(lambda r:r["kind"]==kind,lambda r:role(r["kind"])==role(kind),lambda r:role(r["kind"]) not in("sleep","berth")):
            C=[(abs((r["x0"]+r["x1"])/2-want)+abs(r["y"]-street)*4+(r["bed"] and role(kind)!="sleep")*400+abs(q[1]-q[0]-need)*6,i,r,q) for i,(r,q) in enumerate(R) if test(r)]
            yield from (c[2:] for c in sorted(C,key=lambda c:c[:2])[:60])
    kinds={r["world"]:r for r in rows("worlds")}.get(w); A=[r for r in rows("accents") if r["world"]==w and r["object"] not in getattr(s,"drawn",())]; samples={}
    for r in rows("samples"):
        if r["world"]==w: samples.setdefault(r["slot"],[]).append(r)
    for slot,l in samples.items():
        if any(r["object"] in getattr(s,"drawn",()) for r in l): continue          # already stands in a drawn house
        kind=kinds[("first","middle","last")[int(slot)-1]].rstrip("0123456789"); q=next(near(slot,kind,22),None)
        if not q: continue
        r,(a,b)=q; done.add(id(r)); take(s,r,r["x0"],r["x1"]); a+=(b-a-22)//2; got=[]
        for t in sorted(l,key=lambda t:t["anchor"]!="floor"):
            n=t["object"]; x=a+int(t["left"]); d=dims(n)
            if t["anchor"]=="floor":
                if s.put(n,x,r["y"],"right"): got.append((n,x-d[0],r["y"]))
            elif t["anchor"]=="wall": any(s.pin(n,x+d[2]/2+k,r["y"]+int(t["bottom"])-j) for j in range(0,5) for k in(0,2,-2,4,-4))
            else: c=x+d[2]//2; s.hang(n,x+d[2]/2,next((q for q in range(r["y"]+3,r["y"]+30) if s.m.fg[q,c]),r["y"]+int(t["bottom"])+3))
        r["at"]=got; A=[q for q in A if q["object"] not in {g[0] for g in got}]
    for t in A:
        n=t["object"]; d=dims(n)[2]
        def price(r,x):
            c=0
            for g,X,_ in r["at"]:
                x0,_,x1,_=dims(g); hit=X+x0<x+d and X+x1>x
                c+=hit*(9 if "bed" in g else 2 if (g in (r["main"] or ()))!=(t["layer"]=="main") else 1)*(x1-x0)
            return c
        for r,(a,b) in near(t["slot"],t["variant"].rstrip("0123456789"),d+2):
            x=min(range(a,b-d+1),key=lambda x:(price(r,x),abs(x+d/2-(a+b)/2))); take(s,r,x,x+d)
            if s.put(n,x,r["y"],"right"): r["at"].append((n,x,r["y"])); done.add(id(r)); break
        else: lost.append(n)
    return lost
