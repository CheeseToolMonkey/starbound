"""Dense districts: terraces, furnished houses, streets with things on them, distant skylines. y grows upwards; a floor at y means feet stand in cell y."""
import sys, re, math, functools, numpy as np
sys.path.insert(0,"/home/user/tools")
from maplib import Map
from arch import Arch, ARK, octa, polymask, stamp
from rooms2 import K, full
import tiles, anchors
@functools.lru_cache(None)
def dims(n):
    """cells an object covers, relative to its position: (x0,y0,x1,y1), end exclusive"""
    o=anchors.orient(n); sp=o[0][1] if o else [(0,0)]; x0=min(a for a,_ in sp); x1=max(a for a,_ in sp)+1; y0=min(b for _,b in sp); y1=max(b for _,b in sp)+1
    q=tiles.obj(n)
    if q:
        h,w=q[0].shape[:2]; a=np.argwhere(q[0][...,3]>40)
        if len(a): (r0,c0),(r1,c1)=a.min(0),a.max(0); x0=min(x0,(q[1]+c0)//8); x1=max(x1,-(-(q[1]+c1+1)//8)); y1=max(y1,-(-(q[2]+h-r0)//8)); y0=min(y0,(q[2]+h-r1)//8 if (q[2]+h-r1)//8<-1 else y0)
    return int(x0),int(y0),int(x1),int(y1)
def base(n):
    if n.startswith("sfl"): return 0
    o=anchors.orient(n); return min(b for _,b in o[0][1]) if o else 0
BOX=re.compile(r"sfld_(\w+?)_(cratel|crate)([12]?)")
# 尺寸不同、画面相同的箱子算同一款：船坞和夜市的滚筒、气瓶
LOOK={"sfld_dock_cratel1":"sfld_dock_crate1","sfld_dock_cratel2":"sfld_dock_crate2","sfld_market_cratel1":"sfld_market_crate1"}
def look(n): return LOOK.get(n,n)
ROOM_=44        # a hall wider than this is furnished as several bays
def topc(n): o=anchors.orient(n); return max(b for _,b in o[0][1])+1 if o else 1
PLACES="engine dock forge homes market races garden cathedral farm academy archive bridge".split()
def ST(**k): return dict(ARK,**k)
E_="exousia_tile"
@functools.lru_cache(None)
def mean(n):
    q=tiles.mat(n)
    if not q or not q.tex: return (120,120,130)
    a=tiles.img(q.tex); a=a[-min(a.shape[0],40):,:16] if a.shape[0]>16 else a; k=a[...,3]>128; return tuple(a[k][:,:3].mean(0)) if k.any() else (120,120,130)
@functools.lru_cache(None)
def small(n,z):
    from PIL import Image
    o=tiles.obj(n)
    if not o: return None
    i=Image.fromarray(o[0]); return i.resize((max(1,round(i.width*z/8)),max(1,round(i.height*z/8))),Image.BOX),o[1],o[2]
TRAIT=dict(engine=("pipe","vent","wide"),dock=("chain","grid","round"),forge=("arch","slit","slit"),homes=("vee","square","square"),market=("cable","strip","wide"),races=("step","mixed","mixed"),garden=("vine","arch","arch"),cathedral=("gothic","lancet","lancet"),farm=("planter","band","cross"),academy=("fin","round","round"),archive=("fang","spark","diamond"),bridge=("truss","wide","tall"),
 c1=("vine","slit","slit"),c2=("pipe","vent","round"),c3=("arch","round","round"),c4=("vine","mixed","arch"),c5=("gothic","lancet","lancet"),c6=("step","arch","arch"),c7=("vee","strip","tall"),c8=("fin","diamond","diamond"),c9=("pipe","slit","wide"),c10=("fang","spark","lancet"),c11=("truss","grid","slit"),c12=("fin","wide","tall"))   # braces under a deck, far windows, house windows
PANE=dict(square=(4,3,["####","####","####"]),wide=(7,2,["#######","#######"]),round=(4,4,[".##.","####","####",".##."]),slit=(2,4,["##"]*4),lancet=(3,5,[".#.","###","###","###","###"]),arch=(5,4,[".###.","#####","#####","#####"]),cross=(5,4,["##.##","##.##",".....","##.##"]),diamond=(5,5,["..#..",".###.","#####",".###.","..#.."]),tall=(3,5,["###"]*5))
FAR=dict(square=(4,4,["##","##"]),vent=(9,3,["#######"]),grid=(3,3,["#"]),slit=(4,7,["#"]*5),strip=(6,30,["#"]*26),lancet=(6,9,[".#.","###","###","###","###","###"]),arch=(6,6,[".##.","####","####"]),band=(20,6,["#"*17]*2),round=(6,6,[".##.","####","####",".##."]),spark=(7,7,["#"]),wide=(12,5,["#"*9]*2),diamond=(7,7,["..#..",".###.","..#.."]))
def m_near(s,x,w,y):
    return bool((s.m.fg[y:y+14,max(0,x-9):x-1]!=0).any() or (s.m.fg[y:y+14,x+w+1:x+w+9]!=0).any())
class Town(Arch):
    place=None      # key of the furniture set in decor.py
    def __init__(s,name,W,H,style,seed):
        super().__init__(Map(W,H),style); s.place=name if name in PLACES else None; s.name,s.W,s.H=name,W,H; s.rng=np.random.default_rng(seed); s.occ=np.zeros((H,W),bool); s.lifts=[]; s.goals={}; s.houses=[]; s.people=0; s.decks=[]; s.stops=[]
    # ---- things
    def fits(s,n,X,Y,fg=True):
        x0,y0,x1,y1=dims(n); a,b,c,d=X+x0,Y+y0,X+x1,Y+y1
        if a<1 or b<1 or c>=s.W-1 or d>=s.H-1: return False
        return not s.occ[b:d,a:c].any() and not (fg and s.m.fg[b:d,a:c].any())
    def _set(s,n,X,Y,d,k):
        x0,y0,x1,y1=dims(n); a,b=(X+(x0+x1)//2-3,X+(x0+x1)//2+3) if n.startswith("sfltree") else (X+x0,X+x1); s.occ[Y+y0:Y+y1,a:b]=True; s.m.obj(X,Y,n,d,**k); return x1-x0
    def put(s,n,x,y,d="right",uid=None,force=False,**p):
        """object whose left edge is x, standing on the floor y. 0 = does not fit"""
        n=full(n); x0,_,x1,_=dims(n); X,Y=int(x)-x0,int(y)-base(n); k={}
        if p: k["sfl"]=p
        if uid: k["uniqueId"]=uid
        if not (force or uid):
            if not s.fits(n,X,Y): return 0
            q=s.fresh(n,int(x),int(y))
            if q!=n:
                if not q: return 0
                n=q; x0,_,x1,_=dims(n); X,Y=int(x)-x0,int(y)-base(n)
                if not s.fits(n,X,Y): return 0
        s.__dict__.setdefault("stood",[]).append((look(n),int(x),int(y))); s.last=(n,X,Y)
        return s._set(n,X,Y,d,k)
    def fresh(s,n,x,y):
        """the district's own boxes: the main piece of a room stays, a companion that would be the third of its look on one screen
        becomes another make, then a plant of the district, and otherwise stays away"""
        m=BOX.fullmatch(n)
        if not m or m[1]!=s.place: return n
        near=[k for k,a,b in s.__dict__.setdefault("stood",[]) if abs(a-x)<80 and abs(b-y)<44]; seen=lambda q: near.count(look(q))
        makes=sorted(("sfld_%s_%s%s"%(m[1],m[2],v) for v in("",1,2)),key=lambda q:(seen(q),q!=n))
        if s.__dict__.get("main_"): return n if seen(n)<2 else makes[0]
        if seen(n)<1: return n
        if seen(makes[0])<2: return makes[0]
        q=min(("sfld_%s_plant%s"%(m[1],v) for v in("",1,2)),key=seen); return q if seen(q)<2 else None
    def mid(s,n,cx,y,*a,**k): n=full(n); x0,_,x1,_=dims(n); return s.put(n,round(cx-(x1-x0)/2),y,*a,**k)
    def hang(s,n,cx,ceil,force=False):
        """ceil = first solid row above"""
        n=full(n); x0,_,x1,_=dims(n); X,Y=round(cx-(x1-x0)/2)-x0,int(ceil)-topc(n)
        if force or s.fits(n,X,Y): return s._set(n,X,Y,"right",{})
        return 0
    def swap(s,n,a,b):
        """a fixed place in a drawn house: the lamp hanging there is the make seen least on this screen"""
        if s.place and re.fullmatch("sfld_%s_hang[12]?"%s.place,n):
            hung=s.__dict__.setdefault("hung",[]); c=b+3; seen=lambda q: sum(m==q and abs(x-a)<80 and abs(y-c)<44 for m,x,y in hung)
            n=min((q for q in ("sfld_%s_hang%s"%(s.place,v) for v in("",1,2)) if dims(q)==dims(n)),key=lambda q:(sum(m==q and abs(x-a)<ROOM_ and abs(y-c)<2 for m,x,y in hung),seen(q),q!=n)); hung.append((n,a+1,c))
        elif BOX.fullmatch(n): s.__dict__.setdefault("stood",[]).append((look(n),int(a),int(b)))
        return n,a-dims(n)[0],b-min(0,dims(n)[1])
    def lamp(s,n,cx,ceil,j=0,span=None):
        """n = the room's own lamp. Further hooks, and rooms that already see n on the same screen, take another make of this place.
        One room never shows a make twice: a hook without a free make moves a little, and if that does not help it stays empty"""
        import interiors
        hung=s.__dict__.setdefault("hung",[]); L=[n]+[g[0] for g in interiors.own(s.place,"hang") if g[0]!=n]
        seen=lambda q: sum(m==q and abs(x-cx)<80 and abs(y-ceil)<44 for m,x,y in hung)
        lo,hi=span or (cx-ROOM_,cx+ROOM_); lo,hi=(lo-12,hi+12) if hi-lo<13 else (lo,hi)       # 楼梯旁的小隔间和大间看得见彼此
        room=[m for m,x,y in hung if lo<=x<hi and abs(x-cx)<ROOM_ and abs(y-ceil)<2]
        if room and min(map(seen,L))>=4: return 0       # 这一屏每款都挂够了，副灯不挂
        for q in sorted([q for q in L if q not in room],key=lambda q:seen(q)+(0 if q==n and not j else .5)):
            for d in(0,1,-1,2,-2,3,-3):
                w=s.hang(q,cx+d,ceil)
                if w: hung.append((q,cx+d,ceil)); return w
        return 0
    def pin(s,n,cx,y,force=False):
        """on the back wall, lower edge at y"""
        n=full(n); x0,y0,x1,_=dims(n); X,Y=round(cx-(x1-x0)/2)-x0,int(y)-min(y0,0)
        if force or (s.fits(n,X,Y) and s.m.bg[Y+max(y0,0):Y+topc(n),X+x0:X+x1].all()): return s._set(n,X,Y,"right",{})
        return 0
    def block(s,x,y,w,h): s.occ[max(0,int(y)):int(y+h),max(0,int(x)):int(x+w)]=True
    def pick(s,l): return l[int(s.rng.integers(len(l)))]
    # ---- rooms
    def furnish(s,x0,x1,y,h,kind,gap=(0,2),full_=1.0,home=None,ceil=None,span=None):
        """fill the room x0..x1-1, floor y, h free cells; interiors.py decides what stands where. A long hall becomes several different bays"""
        import interiors
        x0,x1,y=int(x0),int(x1),int(y)
        if x1-x0>44:
            n=max(2,round((x1-x0)/32)); e=[x0+(x1-x0)*i//n for i in range(n+1)]
            for a,b in zip(e,e[1:]): s.furnish(a,b,y,h,kind,gap,full_,home,ceil,(x0,x1))
            return
        if not hasattr(s,"rooms"): s.rooms=interiors.Rooms(s.name)
        rng=np.random.default_rng([x0,y,sum(map(ord,s.name+kind))]); high=ceil; ceil=y+h; free=[not s.occ[y:y+2,x].any() and not s.m.fg[y:y+2,x].any() for x in range(x0,x1)]+[False]; runs=[]; a=None
        for i,v in enumerate(free):
            if v and a is None: a=i
            if not v and a is not None: runs.append((x0+a,x0+i)); a=None
        got=[]
        for k,(a,b) in enumerate(sorted(runs,key=lambda r:r[0]-r[1])):
            if b-a<3: continue
            r=s.rooms.plan(a,b,y,h,kind,K[kind],s.place,rng,home,.96*full_-.05*gap[0])
            if k: r["seq"]=[g for g in r["seq"] if isinstance(g,list)][:max(1,(b-a)//8)]; r["lead"]=0
            else: room=r
            x=a+r["lead"]
            for g in r["seq"]:
                if not isinstance(g,list): x+=g; continue
                for i,n in enumerate(g):
                    w=dims(n)[2]-dims(n)[0]
                    s.main_=g==r.get("main")
                    for d in range(3):
                        if x+d+w<=b and s.put(n,x+d,y,"left" if i==len(g)-1 and i else "right"): got.append(s.last); x+=d+w; break
                    s.main_=False
        if not runs or max(b-a for a,b in runs)<3: return
        r=room; W=x1-x0; roof=high or next((c for c in range(ceil,min(ceil+3,s.H)) if s.m.fg[c,x0+W//2]),ceil)      # some callers give a height one row short
        if r["lamp"]:
            n=r["lamp"][0]; k=max(1,round(W/13))
            at=[x0+W*(i+.5)/k for i in range(k)] if r["hang"]=="even" or k>2 else [x0+W*.5] if r["hang"]=="one" and W<18 else [x0+W*.3] if r["hang"]=="side" and W<18 else [x0+W*.22,x0+W*.78] if r["hang"]=="one" else [x0+W*.3,x0+W*.55]
            span=span or (x0,x1)
            if not any([s.lamp(n,q,roof,j,span) for j,q in enumerate(at)]): any(s.lamp(n,q,roof,0,span) for q in range(x0+2,x1-2,2))
        if r["top"]: s.hang(r["top"][0],rng.integers(x0+3,max(x0+4,x1-3)),roof)
        L=[g[0] for g in r["wall"]]; step=W/max(1,len(L)); w_=[]
        for i,n in enumerate(L):
            hh=dims(n)[3]-min(0,dims(n)[1]); lo,hi=y+3,ceil-hh; q=dict(row=x0+step*(i+.5),over=x0+W*(.3+.5*i/max(1,len(L))),high=x0+step*(i+.5),pair=x0+W*(.2 if i%2 else .8)+(i//2)*4*(1 if i%2 else -1))[r["deco"]]
            ys=range(hi,lo-1,-1) if r["deco"]=="high" else sorted(range(lo,hi+1),key=lambda v:abs(v-(lo+hi)//2-(i%2 if r["deco"]=="over" else 0)))
            if any(s.pin(n,q+d,yy) for d in(0,-2,2,-4,4) if x0+1<q+d<x1-1 for yy in ys): w_.append(n)
        s.rooms.keep(r,got); r["walls"]=w_
    def panels(s,x0,x1,f,fh,S):
        """the back wall of one room: seven ways to line it, never the one next door, above or below"""
        m=s.m; w=x1-x0; top=f+fh-2; rng=np.random.default_rng([x0,f,77])
        if w<8: return
        L=s.__dict__.setdefault("lined",[]); near=[v for a,b,y,v in L if a<x1+30 and b>x0-30 and abs(y-f)<=fh*1.6]; n=[near.count(v)+.5*rng.random() for v in range(7)]; v=n.index(min(n)); L.append((x0,x1,f,v))
        r=lambda x,y,w_,h_,k: m.rect(x,y,min(w_,x1-x),h_,S[k],"bg") if x<x1 else None
        r(x0,f,w,fh-2,"back")
        if v==0: r(x0,f,w,2,"skirt"); r(x0,f+2,w,1,"edge"); [r(q,f,1,fh-2,"post") for q in range(x0+w%10//2,x1,10)]
        elif v==1: r(x0,f,w,4,"skirt"); r(x0,f+4,w,1,"edge")
        elif v==2: r(x0,f,w,1,"edge"); [r(q,f,1,fh-2,"post") for c in range(x0+3,x1-2,12) for q in(c,c+2)]; r(x0,top-1,w,1,"skirt")
        elif v==3: r(x0,f,w,1,"skirt"); r(x0,top-2,w,1,"edge"); r(x0,top-1,w,1,"skirt")
        elif v==4: a=max(2,w//5); r(x0,f,a,fh-2,"skirt"); r(x1-a,f,a,fh-2,"skirt"); r(x0+a,f,1,fh-2,"edge"); r(x1-a-1,f,1,fh-2,"edge")
        elif v==5: [r(q,f,2,fh-2,"skirt") for q in range(x0+1,x1-1,5)]; r(x0,f,w,1,"edge")
        else: r(x0,f,w,3,"skirt"); [r(q,f,1,3,"edge") for q in range(x0,x1,4)]; r(x0,f+3,w,1,"edge"); [r(q,f+4,1,fh-6,"post") for q in(x0,x1-1)]
    def house(s,x,y,w,kinds,fh=10,st=None,roof="flat",sign=None,side=None,doors=(1,1),stairs=True,up=False,win="glass"):
        """kinds: one entry per storey from below, 'a|b' puts two rooms next to each other. Returns the height of the roof floor."""
        S=dict(s.s,**(st or {})); m=s.m; n=len(kinds); rng=s.rng; hh=n*fh; side=side if side is not None else int(rng.integers(2)); zw=fh+1
        m.rect(x,y,w,hh,S["back"],"bg"); m.rect(x,y,2,hh+0,S["shell"]); m.rect(x+w-2,y,2,hh,S["shell"]); m.rect(x,y,2,hh,S["shell"],"bg"); m.rect(x+w-2,y,2,hh,S["shell"],"bg")
        zx=x+w-2-zw if side else x+2
        for k in range(n):
            f=y+k*fh; m.rect(x+2,f,w-4,2,S["skirt"],"bg"); m.rect(x+2,f+2,w-4,1,S["edge"],"bg")
            for q in range(x+2+((w-4)%10)//2,x+w-2,10): m.rect(q,f,1,fh-1,S["post"],"bg")
            m.rect(x,f+fh-2,w,2,S["shell"]); m.rect(x,f+fh-2,w,2,S["shell"],"bg"); m.rect(x+2,f+fh-1,w-4,1,S["slab"])
        m.rect(x+2,y-1,w-4,1,S["slab"])
        if stairs:
            for k in range(n if up else n-1):
                f=y+k*fh; d=1 if (k+side)%2 else -1
                m.rect(zx,f+fh-2,zw,2,None); m.rect(zx,f+fh-2,zw,2,S["back"],"bg"); m.rect(zx,f+fh-1,zw,1,S["plat"]); s.block(zx,f,zw,fh)
                for i in range(fh-1): q=zx+1+i if d>0 else zx+zw-2-i; m.rect(q,f+i,1,1,S["plat"]); m.rect(q,f+i-1,1,1,S["edge"],"bg") if i else None
        for q,o in((x-1,doors[0]),(x+w-2,doors[1])):
            if o: m.rect(q,y,3,6,None); m.rect(q+(1 if q<x else 0),y,2,6,S["skirt"],"bg"); s.block(q-1,y,5,7)
        for k,kd in enumerate(kinds):
            f=y+k*fh; a,b=x+3,x+w-3
            if stairs and (k<n-1 or up): a,b=(a,zx) if side else (zx+zw,b)
            parts=kd.split("|"); e=[a+(b-a)*i//len(parts) for i in range(len(parts)+1)]
            for i,p in enumerate(parts):
                p,q0,q1=p.strip(),e[i],e[i+1]
                if not p: continue
                if i: m.rect(q0-1,f+6,2,fh-8,S["shell"]); m.rect(q0-1,f,2,fh-2,S["shell"],"bg"); q0+=1; s.block(q0-2,f,2,2)
                s.panels(q0,q1-(1 if i<len(parts)-1 else 0),f,fh,S)
                if K[p]["win"] and win and q1-q0>9:
                    nm=TRAIT.get(s.place,("","","square"))[2]; nm=["square","arch","slit","round","diamond","lancet","tall"][int(rng.integers(7))] if nm=="mixed" else nm; pw,ph,pat=PANE[nm]
                    for c in range(q0+pw//2+2,q1-pw//2-2,max(9,pw+5)):
                        if rng.random()<.6:
                            o=f+4; g=[row for row in pat][:fh-6]; H_=len(g)
                            for j,row in enumerate(g):
                                for i_,ch in enumerate(row):
                                    if ch=="#":
                                        X_,Y_=c-pw//2+i_,o+H_-1-j; m.rect(X_-1,Y_,3,1,S["frame"],"bg"); m.rect(X_,Y_-1,1,3,S["frame"],"bg")
                            for j,row in enumerate(g): [m.rect(c-pw//2+i_,o+H_-1-j,1,1,S["win"],"bg") for i_,ch in enumerate(row) if ch=="#"]
                s.furnish(q0,q1-(1 if i<len(parts)-1 else 0),f,fh-2,p,home=(x,y))
        t=y+hh; s.houses.append((x,y,w,hh)); s.roof(x,t,w,roof,S,up,zx,zw,[y+k*fh+fh-2 for k in range(n)])
        if sign: s.sign(x+w//2,y,sign)
        return t
    def roof(s,x,t,w,kind,S,up,zx,zw,beams=()):
        m=s.m; s.__dict__.setdefault("tops",[]).append((kind,x,t,w,up,zx,zw)); s.__dict__.setdefault("beams",[]).append((S,list(beams),s.houses[-1][1]))
        if kind=="flat":
            m.rect(x-1,t-2,1,2,S["trim2"]); m.rect(x+w,t-2,1,2,S["trim2"]); m.rect(x-1,t-3,1,1,S["trim2"],"bg"); m.rect(x-1,t,1,2,S["trim2"]) if not up else None; m.rect(x+w,t,1,2,S["trim2"]) if not up else None
            if not up or S.get("rooftop"): s.scatter(x+1,x+w-1,t,S.get("rooftop") or ROOFTOP,.75)
        elif kind=="gable":
            h=max(4,w//4); s.poly([(x-3,t),(x+w+2,t),(x+w//2+1,t+h),(x+w//2-1,t+h)],S["roof"]); s.poly([(x+3,t),(x+w-4,t),(x+w//2,t+h-3)],None,bg=False); s.poly([(x+3,t),(x+w-4,t),(x+w//2,t+h-3)],S["back"],fg=False); m.rect(x-3,t-1,w+6,1,S["trim2"]) if not up else None
        elif kind=="pagoda":
            for i,(o,h) in enumerate(((5,1),(4,1),(2,1),(0,1),(-3,1),(-6,1),(-9,1))):
                if w+2*o>4: m.rect(x-o,t+i,w+2*o,h,S["roof"]); m.rect(x-o,t+i,w+2*o,h,S["roof"],"bg")
            m.rect(x-6,t+1,2,1,S["trim2"]); m.rect(x+w+4,t+1,2,1,S["trim2"]); m.rect(x-7,t+2,1,1,S["trim2"]); m.rect(x+w+6,t+2,1,1,S["trim2"]); c=w-18
            if c>6: m.rect(x+9,t+7,c,1,S["trim2"]); m.rect(x+8,t+8,2,1,S["trim2"]); m.rect(x+w-10,t+8,2,1,S["trim2"])
        elif kind=="dome":
            r=w/2; Y,X=np.mgrid[0:int(r*.7)+1,0:w]; d=((X-r+.5)/r)**2+(Y/(r*.7))**2; s.fill(stamp(np.zeros((m.h,m.w),bool),d<1,x,t),S["roof"]); s.fill(stamp(np.zeros((m.h,m.w),bool),((X-r+.5)/(r-2))**2+(Y/(r*.7-2))**2<1,x,t),None,bg=False); s.fill(stamp(np.zeros((m.h,m.w),bool),((X-r+.5)/(r-2))**2+(Y/(r*.7-2))**2<1,x,t),S["back"],fg=False); m.rect(x+w//2-1,t+int(r*.7),2,4,S["trim2"])
        elif kind=="step":
            for i in range(3): m.both(x+3+i*4,t+i*3,w-6-i*8,3,S["shell"]) if w-6-i*8>4 else None; m.rect(x+3+i*4,t+i*3+2,w-6-i*8,1,S["trim2"]) if w-6-i*8>4 else None
    def sign(s,cx,y,n,dy=8): return s.pin(n,cx,y+dy)
    # ---- outside
    def scatter(s,x0,x1,y,items,dens=.8,gap=(1,4)):
        """things along a street or a roof; items: names, a+b = keep together"""
        import own; items=own.street(items,s.place,s.rng); x=int(x0)+int(s.rng.integers(0,3)); t=0; last=None
        while x<x1-1 and t<400:
            t+=1; g=s.pick(items)
            if g==last and len(items)>3: continue
            G=[full(q) for q in g.split("+")]; w=sum(dims(n)[2]-dims(n)[0] for n in G)
            if x+w>x1: x+=1; continue
            if s.rng.random()>dens: x+=int(s.rng.integers(2,7)); continue
            ok=0
            for i,n in enumerate(G): ok+=bool(s.put(n,x,y,"left" if i and i==len(G)-1 else "right")); x+=dims(n)[2]-dims(n)[0] if ok else 1
            if ok: x+=int(s.rng.integers(gap[0],gap[1]+1)); last=g
    def lamps(s,x0,x1,y,n,step=26):
        for x in range(int(x0)+step//2,int(x1),step):
            for d in(0,2,-2,4,-4,6,-6):
                if s.mid(n,x+d,y): break
    def terrace(s,x0,x1,y,th=8,S=None,under=True):
        """street level: a slab with a trimmed edge, girders and lights below"""
        s.decks.append((x0,x1,y,th)); S=dict(s.s,**(S or {})); m=s.m; m.rect(x0,y-th,x1-x0,th,S["mass"]); m.rect(x0,y-th,x1-x0,th,S["mass"],"bg"); m.rect(x0,y-1,x1-x0,1,S["street"]); m.rect(x0,y-2,x1-x0,1,S["trim2"]); m.rect(x0,y-th,x1-x0,1,S["trim2"])
        for q in range(x0+4,x1-6,12): m.rect(q,y-th+2,6,max(1,th-5),S["inset"])
        if under:
            s.braces(x0,x1,y-th)
    def braces(s,x0,x1,t):
        """what holds a deck up: every place has its own answer; only ever on the back wall"""
        m=s.m; S=s.s; k=TRAIT.get(s.place,("vee",))[0]; R=S["rib"]; L=S.get("line",R); r=s.rng; v=lambda x,h,w=1,mt=R: m.rect(x,t-h,w,h,mt,"bg")
        if k=="vee":
            for q in range(x0+10,x1-10,34): s.beam(q,t,q+8,t-9,2,R); s.beam(q+16,t,q+8,t-9,2,R); m.rect(q+7,t-11,3,3,R,"bg")
        elif k=="pipe":
            for i,(o,mt) in enumerate(((3,R),(7,L))): m.rect(x0,t-o-1,x1-x0,2,mt,"bg")
            for q in range(x0+8,x1-8,22): h=int(r.integers(9,20)); v(q,h,3); v(q+1,h,1,L); m.rect(q-1,t-h,5,2,R,"bg")
        elif k=="chain":
            for q in range(x0+8,x1-8,18):
                h=int(r.integers(8,24)); [m.rect(q,t-i-2,1 if i%4 else 2,2,L if i%4 else R,"bg") for i in range(0,h,2)]; m.rect(q-1,t-h-3,4,2,R,"bg"); m.rect(q+2,t-h-5,1,3,R,"bg")
        elif k in("arch","gothic"):
            w=26 if k=="arch" else 20
            for q in range(x0+4,x1-w-2,w+4):
                for i in range(w): u=abs((i+.5)/w*2-1); h=int((1-(1-u*u)**.5)*13)+2 if k=="arch" else int(u**.75*17)+2; m.rect(q+i,t-h,1,h,R,"bg"); m.rect(q+i,t-h,1,1,L,"bg")
                k=="gothic" and m.rect(q+w,t-19,4,19,R,"bg")
        elif k=="cable":
            for q in range(x0+4,x1-30,26):
                for d,mt in((5,R),(9,L),(13,R)):
                    for i in range(28): h=int(d*(1-((i-14)/14.)**2))+1; m.rect(q+i,t-h-1,1,1 if mt==L else 2,mt,"bg")
        elif k=="step":
            for q in range(x0+8,x1-24,36): [m.rect(q+i*3,t-i*3-3,22-i*6,3,R if i%2==0 else L,"bg") for i in range(4)]
        elif k=="vine":
            for q in range(x0+4,x1-4,5):
                h=int(r.integers(4,20)); o=int(r.integers(-1,2)); [m.rect(q+(o if i>h//2 else 0),t-i-1,1,1,R,"bg") for i in range(h)]; m.rect(q-1,t-h-1,3,2,L if q%3 else R,"bg")
        elif k=="planter":
            for q in range(x0+10,x1-26,30): [v(q+d,11,1,R) for d in(0,17)]; m.rect(q-1,t-14,20,3,R,"bg"); [m.rect(q+j,t-11,1,int(r.integers(1,5)),L,"bg") for j in range(1,17,2)]
        elif k=="fin":
            for q in range(x0+8,x1-8,16): [m.rect(q+i,t-11+i,1,11-i,R,"bg") for i in range(9)]; m.rect(q,t-13,1,13,L,"bg")
        elif k=="fang":
            for q in range(x0+6,x1-14,15): h=int(r.integers(9,24)); [m.rect(q+int(5*i/h),t-i-1,max(1,10-int(10*i/h)),1,R,"bg") for i in range(h)]; m.rect(q+4,t-h+3,1,max(1,h-6),L,"bg")
        elif k=="truss":
            m.rect(x0,t-12,x1-x0,2,R,"bg"); [(s.beam(q,t,q+12,t-11,2,R),s.beam(q+12,t,q,t-11,2,R),v(q-1,12,2,L)) for q in range(x0+4,x1-14,14)]
    def pillars(s,x0,x1,y0,y1,step=60,w=5):
        S=s.s
        for x in range(x0,x1,step): s.m.rect(x-w//2,y0,w,y1-y0,S["rib"],"bg"); s.m.rect(x,y0,1,y1-y0,S["line"],"bg"); s.poly([(x-9,y1),(x+9,y1),(x+w//2,y1-9),(x-w//2,y1-9)],S["rib"],fg=False); s.poly([(x-6,y0),(x+6,y0),(x+w//2,y0+4),(x-w//2,y0+4)],S["rib"],fg=False)
    def skyline(s,x0,x1,y0,hmin,hmax,mats,wins,wmin=14,wmax=34,lit=.55,gap=(0,6),top=None):
        """blocks of flats far behind the street, with lit windows; they only touch free back wall"""
        m=s.m; x=int(x0); rng=s.rng; ids=[m.mid(q) for q in mats]; W=[m.mid(q) for q in wins]; k=0
        while x<x1:
            w=int(rng.integers(wmin,wmax)); h=int(rng.integers(hmin,hmax)); w=min(w,x1-x); a=ids[k%len(ids)]; k+=1; cell=np.zeros((h,w),int); cell[:]=a; step=int(rng.integers(0,3))
            if step and w>12: c=w//5; cell[h-h//5:,:c]=0; cell[h-h//5:,w-c:]=0
            nm=TRAIT.get(s.place,("","square"))[1]; nm=["square","arch","slit","round","diamond","grid"][k%6] if nm=="mixed" else nm; px,py,pat=FAR[nm]; gl=np.array([[ch=="#" for ch in row] for row in pat[::-1]]); gh,gw=gl.shape; lt=lit*{"grid":.7,"spark":.45,"strip":.6}.get(nm,1)
            for r in range(3,h-gh-1,py):
                for q in range(2,w-gw,px):
                    if cell[r,q] and cell[min(h-1,r+gh),min(w-1,q+gw)] and rng.random()<lt: cell[r:r+gh,q:q+gw][gl]=W[int(rng.integers(len(W)))]
            y1=min(m.h,y0+h); sub=m.bg[y0:y1,x:x+w]; c=cell[:y1-y0]; free=(sub==0)&(c>0); sub[free]=c[free]; m.far.append((y0,x,free,c,(s.s["rib"],s.s["dark"]))); x+=w+int(rng.integers(*gap)) if gap[1]>gap[0] else w
    def billboard(s,cx,y,w,h,names,frame=None,mat=None):
        """framed panel on the back wall with signs on it"""
        S=s.s; s.oct(round(cx-w/2)-1,y-1,w+2,h+2,1,frame or S["rib"],fg=False); s.m.rect(round(cx-w/2),y,w,h,mat or S["dark"],"bg"); n=len(names)
        for i,q in enumerate(names): s.pin(q,cx-w/2+w*(i+.5)/n,y+1)
    def awning(s,x,y,w,a,b):
        for i in range(w): s.m.rect(x+i,y,1,2,a if (i//2)%2 else b); 
    def bridge(s,x0,x1,y,rail=True):
        """thin walkway; can be jumped through"""
        S=s.s; s.m.rect(x0,y-1,x1-x0,1,S["plat"]); s.m.rect(x0,y-2,x1-x0,1,S["rib"],"bg")
        if rail: s.m.rect(x0,y,x1-x0,1,S["fence"],"bg") if S.get("fence") else None
    def flight(s,x,y,n,d=1,run=1):
        """wide outdoor stairs, n cells up"""
        for i in range(n): q=x+i*run*d-(run-1 if d<0 else 0); s.m.rect(q,y+i,run,1,s.s["plat"]); s.block(q,y+i,run,1); s.m.rect(q,y+i-1,run,1,s.s["edge"],"bg") if i else None
        s.block(min(x,x+n*run*d),y,n*run,5)
    def lift(s,x,y0,y1,d=1):
        h=y1-y0+2; s.m.obj(x,y0,"sfllift_%s_%d"%("up" if d>0 else "dn",h)); s.lifts.append((x,6,y0,y0+h,d))
    def shaft(s,x,y0,y1,stops=(),w=22,case=True):
        """pair of light columns: up at x+3, down at x+13. Open on both sides at y0, y1 and at every stop."""
        S=s.s; m=s.m; h=y1-y0+10; s.occ[y0-2:y1+12,x-3:x+w+3]=True
        if case: s.oct(x-3,y0-2,w+6,h+5,2,S["shell"]); 
        m.air(x,y0,w,h,S["dark"]); m.rect(x,y0-1,w,1,S["street"])
        for q in(x+3,x+13): m.rect(q-1,y0,1,h,S["line"],"bg"); m.rect(q+6,y0,1,h,S["line"],"bg")
        for y in range(y0+8,y1+6,16): m.obj(x+11,y,"sfllight_cool")
        s.lift(x+3,y0,y1); s.lift(x+13,y0,y1,-1)
        for yy in {y0,y1,*stops}:
            s.stops+=[(x-4,yy,-1),(x+w+3,yy,1)] if case else []
            m.air(x-3,yy,3,7,S["dark"]); m.air(x+w,yy,3,7,S["dark"]); m.rect(x-3,yy-1,3,1,S["street"]); m.rect(x+w,yy-1,3,1,S["street"])
            if yy!=y0:
                m.rect(x,yy-1,w,1,S["street"]); m.rect(x+3,yy-1,6,1,S["plat"]); m.rect(x+13,yy-1,6,1,S["plat"])
    def clear(s,x0,y0,w,h):
        """take the decoration out of a rectangle; story things and lifts stay"""
        for (x,y),l in list(s.m.ents.items()):
            if not(x0-60<x<x0+w+60 and y0-60<y<y0+h+60): continue
            for e in list(l):
                if e[0]=="object" and "uniqueId" not in e[2].get("parameters",{}) and not e[1].startswith("sfllift"):
                    a,b,c,d=dims(e[1])
                    if x+a<x0+w and x+c>x0 and y+b<y0+h and y+d>y0: l.remove(e)
            if not l: del s.m.ents[(x,y)]
    def link(s,reach=190):
        """walkways from every shaft door to the nearest street at that height"""
        for x,w,y0,y1,d in s.lifts: s.clear(x-1,y0,w+2,4)
        m=s.m; pl={i for i,q in enumerate(m.mats) if q and "latform" in q[0]}
        for x,y,d in s.stops:
            q=x; 
            while 15<q<s.W-15 and abs(q-x)<reach and m.fg[y-1,q]==0: q+=d
            if q==x or not(15<q<s.W-15) or abs(q-x)>=reach: continue
            a,b=min(x,q-d),max(x,q-d)+1; s.bridge(a,b,y); 
            for k in range(a,b): 
                for j in range(4):
                    if m.fg[y+j,k] and int(m.fg[y+j,k]) not in pl: m.fg[y+j,k]=0
        s.plug()
    def plug(s):
        """the narrow slots above the end gates, behind the wall: solid, so that nobody falls in and stays there"""
        m=s.m; y0=s.levels[0]+17
        for a,b,w in((14,20,20),(s.W-22,s.W-14,s.W-23)):
            y=y0
            while y<m.h-10 and m.fg[y,w]>0 and not m.fg[y+3,a:b].all(): y+=1
            if y-y0>10: q=m.fg[y0:y,a:b]; q[q==0]=m.fg[y0+8,w]
    def glow(s,x0,y0,x1,y1,kind="warm",step=22):
        for j,y in enumerate(range(int(y0),int(y1),step)):
            for x in range(int(x0)+(step//2 if j%2 else 0),int(x1),step):
                if not s.m.fg[y,x] and (x,y) not in s.m.ents: s.m.obj(x,y,"sfllight_"+kind)
    def hull(s,y0,y1,bulge=26,ribs=150):
        """the ship around the district: thick shell above and below, great ribs behind everything"""
        S=s.s; m=s.m; W=s.W; X=np.arange(W); top=y1-np.round(bulge*(2*(X%ribs)/ribs-1)**4).astype(int)
        for x in range(W): m.rect(x,top[x],1,s.H-top[x],S["mass"]); m.rect(x,top[x],1,s.H-top[x],S["mass"],"bg"); m.rect(x,top[x],1,3,S["shell"]); m.rect(x,top[x]+3,1,1,S["trim2"])
        m.rect(0,0,W,y0,S["mass"]); m.rect(0,0,W,y0,S["mass"],"bg"); m.rect(0,y0-1,W,1,S["street"]); m.rect(0,y0-2,W,1,S["trim2"])
        for x in range(0,W+1,ribs): m.rect(x-5,y0,11,y1-y0,S["rib"],"bg"); m.rect(x-1,y0,3,y1-y0,S["line"],"bg"); s.collar(x,y1-bulge,17,12)
        for x in range(ribs//2,W,ribs): s.collar(x,y1+6,15,10)
        for y in range(0,y0-9,9):
            for x in range(-4+(y%2)*8,W,16): m.rect(x+2,y+2,12,6,S["inset"])
    def under(s,kinds,style=None,seed=5):
        """the service deck below the main street: rooms side by side, pipes, stairs down from the street"""
        S=style or s.s; m=s.m; Y=s.levels[0]; f=Y-17; h=11; W=s.W; rng=np.random.default_rng(seed)
        if f<6 or m.bg[0,0]<0: return
        m.air(16,f,W-32,h,S["dark"]); m.rect(16,f-1,W-32,1,S["street"]); m.rect(16,f-2,W-32,1,S["trim2"]); s.occ[f:f+h,16:W-16]=False
        m.rect(16,Y-6,W-32,5,S["mass"]); m.rect(16,Y-6,W-32,1,S["trim2"]); m.rect(16,Y-3,W-32,1,S["inset"])
        x=18; k=int(rng.integers(len(kinds))); st=[]
        busy=[(l[0]-14,l[0]+20) for l in s.lifts if l[2]<=Y+2]+[(p[0]-8,p[0]+8) for p in s.m.places.values() if abs(p[1]-Y)<8]+[(a-1,a+c+1) for a,b,c,_ in s.houses if b==Y]+list(getattr(s,"avoid",[]))
        for want in(W*.14,W*.38,W*.62,W*.86):
            q=[a for a in range(24,W-34) if not any(a<v and a+8>u for u,v in busy) and not m.fg[Y:Y+8,a-1:a+9].any() and (m.fg[Y-1,a:a+8]>0).all()]
            if q:
                a=min(q,key=lambda v:abs(v-want))
                if not st or min(abs(a-b) for b in st)>60: st.append(a)
        for a in st:
            for n in list(m.ents):
                if a-1<=n[0]<a+9 and Y-1<=n[1]<Y+6: m.ents[n]=[e for e in m.ents[n] if e[0]!="object" or "uniqueId" in e[2].get("parameters",{})]
            m.air(a,f,8,Y-f,S["dark"])
            for y in range(Y-1,f,-4): m.rect(a,y,8,1,S["plat"])
            s.occ[f:Y+5,a-1:a+9]=True
        while x<W-34:
            w=int(rng.integers(26,46)); w=min(w,W-18-x)
            mt=S["back"] if k%2 else S["skirt"]; m.rect(x,f,w,h,mt,"bg"); m.rect(x-1,f,1,h,S["post"],"bg"); m.rect(x-2,f,1,h,S["frame"],"bg"); m.rect(x,f+h-1,w,1,S["edge"],"bg")
            s.furnish(x+1,x+w-3,f,h-1,kinds[k%len(kinds)],gap=(0,3)); s.glow(x+w//2,f+7,x+w//2+1,f+8,"warm" if k%3 else "cool"); k+=1; x+=w
        s.under_stairs=st
        s.houses_under=[(a+12,f,20,1) for a in range(60,W-80,190)]
    def ends(s,y,h=30):
        """bulkheads left and right with a gate; the gate objects lead to the neighbouring districts"""
        S=s.s; m=s.m
        for a in(0,s.W-14): m.rect(a,0,14,s.H,S["mass"]); m.rect(a,0,14,s.H,S["mass"],"bg"); m.rect(a+(13 if a==0 else 0),0,1,s.H,S["trim2"]); s.occ[:,a:a+14]=True
        for x in(4,s.W-14): m.air(x,y,10,12,S["dark"]); m.rect(x,y-1,10,1,S["street"])
        for x in(14,s.W-18): s.oct(x-(3 if x>14 else 0),y+12,7,6,2,S["shell"])
    def street_rooms(s,x0,x1,y,pool,styles,widths=(26,44),floors=(2,5),gap=(8,16),props=None,lamp=None,roofs=("flat",),keep=(),fh=(9,11),signs=(),up=.4,wins=True):
        """houses side by side from x0 to x1; keep = spans that stay free"""
        x=x0; k=0; draw=None; order=list(s.rng.permutation(len(pool)))
        def busy(a,b): return next((q for q in keep if a<q[1] and b>q[0]),None)
        while x<x1-widths[0]:
            w=int(s.rng.integers(*widths)); b=busy(x-1,x+w+1)
            if b:
                if b[0]-x>=widths[0]+3: w=b[0]-x-3
                else:
                    if props and b[0]-x>4: s.scatter(x,b[0],y,props)
                    x=b[1]+2; continue
            if x+w>x1: w=x1-x
            if w<widths[0]-4: break
            if draw is None: draw=s.sections(); last=[]; crg=np.random.default_rng([int(x0),y,5]); used=s.__dict__.setdefault("built",{})
            room=min([q for q in(b[0]-2 if b else x1,x1) if q>=x]+[next((q[0]-2 for q in sorted(keep) if q[0]>x),x1)])-x; lim=min([d[2]-d[3] for d in s.decks if d[2]>y and d[0]<x+44 and d[1]>x-2]+[s.H-30])
            fit=[(d,v) for d in draw for v in(False,True) if d["width"]+(9 if d.get("outside") else 0)<=room and not(d.get("outside") and used.get((d["id"],v))) and y+d["height"]+8<=lim and (d["id"],v) not in last and d["id"]!=(last[-1][0] if last else None)]
            if fit and (used and crg.random()<.6 or not used):
                d,v=min(fit,key=lambda q:(used.get((q[0]["id"],q[1]),0)+.8*crg.random())); first=not any(i==d["id"] for i,_ in used); used[d["id"],v]=used.get((d["id"],v),0)+1; last=(last+[(d["id"],v)])[-3:]
                w=d["width"]; rf=s.pick([r for r in roofs if y+d["height"]+2+dict(gable=max(4,w//4)+1,dome=int(w*.35)+5,pagoda=10,step=10,flat=6)[r]<=lim] or ["flat"]); kd=[pool[order[(k+i)%len(order)]] for i in range(4)]; k+=len(d["decks"])+1
                if m_near(s,x,w,y+d["height"]): rf="flat"                               # eaves against a lift shaft would trap whoever lands there
                if d.get("outside"): x+=6 if v else 2                                 # the balcony
                s.section(x,y,d,kd,styles[k%len(styles)],rf,v,first); g=int(s.rng.integers(*gap))
                if props and not d.get("outside"): s.scatter(x+w+2,min(x1,x+w+g-1),y,props,.95,(0,2))
                x+=w+g+(6 if d.get("outside") and not v else 0); continue
            n=int(s.rng.integers(*floors)); f=int(s.rng.integers(*fh)); kd=[]; rf=s.pick(list(roofs)); rh=dict(gable=max(4,w//4)+1,dome=int(w*.35)+5,pagoda=10,step=10,flat=6)[rf]
            top=min([d[2]-d[3] for d in s.decks if d[2]>y and d[0]<x+w+2 and d[1]>x-2]+[s.H-30])
            while n>1 and y+n*f+rh>top: n-=1
            if y+n*f+rh>top: rf="flat"
            for i in range(n):
                q=pool[order[k%len(order)]]; k+=1; kd.append(q if w<44 or "|" in q else q+"|"+pool[order[k%len(order)]].split("|")[0])
            st=styles[k%len(styles)]; s.house(x,y,w,kd,f,st,rf,up=s.rng.random()<up)
            g=int(s.rng.integers(*gap)); 
            if props: s.scatter(x+w+2,min(x1,x+w+g-1),y,props,.95,(0,2))
            if signs and g>7: pass
            x+=w+g
    def section(s,x,y,d,kinds,st,roof,flip=False,own=False):
        """a house after one of Codex's cross-sections (docs/art/interiors/sections.json): halls over two floors, half landings, attics.
        flip mirrors it; own=True places the drawn furniture, otherwise every level is furnished like any other room"""
        S=dict(s.s,**(st or {})); m=s.m; w,H=d["width"],d["height"]; hh=H+2; t=y+hh
        fx=lambda a,b:(x+w-b,x+w-a) if flip else (x+a,x+b)                       # a span of columns
        out=d.get("outside")                                                     # drawn whole: eaves, balcony and every piece have their place
        if out: import teahouse; S=teahouse.style(S); own=True
        m.rect(x,y,w,hh,S["back"],"bg"); m.rect(x+2,y,w-4,H,None)
        for a in(x,x+w-2): m.rect(a,y,2,hh,S["shell"]); m.rect(a,y,2,hh,S["shell"],"bg")
        m.rect(x,y+H,w,2,S["shell"]); m.rect(x,y+H,w,2,S["shell"],"bg"); m.rect(x+2,y+H+1,w-4,1,S["slab"]); m.rect(x+2,y-1,w-4,1,S["slab"])
        zones=[]; cuts=sorted(fx(a,b) for a,b,_,_ in d["walls"]); q=x+2
        for a,b in cuts+[(x+w-2,x+w-2)]: zones.append((q,a,0)); q=b
        zones+=[(*fx(a,b),h) for a,b,h in d["decks"]]
        if out: zones=[(*fx(q[1],q[2]),q[3]) for q in d["rooms"]]
        for a,b,h in zones: s.panels(a,b,y+h,11,S)
        for a,b,h in((*fx(a,b),h) for a,b,h in d["decks"]):
            m.rect(a,y+h-1,b-a,1,S["slab"]); m.rect(a,y+h-2,b-a,1,S["edge"],"bg")
        for a,b,lo,hi in d["walls"]: a,b=fx(a,b); m.rect(a,y+lo,b-a,hi-lo,S["shell"]); m.rect(a,y,b-a,lo,S["shell"],"bg"); s.block(a-1,y,b-a+2,7)
        for a,b,lo,hi in d["doors"]:
            a,b=fx(a,b)
            if a==x: a-=1
            if b==x+w: b+=1
            m.rect(a,y+lo,b-a,hi-lo,None); m.rect(max(a,x),y+lo,min(b,x+w)-max(a,x),hi-lo,S["skirt"],"bg"); s.block(a-1,y+lo,b-a+2,hi-lo+1)
        for x0,y0,x1,y1 in d["stairs"]:
            n=y1-y0; g=1 if x1>x0 else -1
            for i in range(n):
                c=x0+i if g>0 else x0-1-i; c,_=fx(c,c+1); m.rect(c,y+y0+i,1,1,S["plat"]); i and m.rect(c,y+y0+i-1,1,1,S["edge"],"bg"); s.block(c,y+y0+i,1,6)
            c=x1 if g>0 else x1-2; s.block(fx(c,c+2)[0],y+y1,2,5)                    # room to step off at the top
            c=x0-2 if g>0 else x0; s.block(fx(c,c+2)[0],y+y0,2,5)
        for a,b,ww,wh in d["windows"]:                                              # open to the painted backdrop, with bars
            a,_=fx(a,a+ww); m.rect(a-1,y+b-1,ww+2,wh+2,S["frame"],"bg"); m.rect(a,y+b,ww,wh,None,"bg"); [m.rect(c,y+b,1,wh,S["frame"],"bg") for c in range(a+5,a+ww-2,6)]; m.rect(a,y+b+wh//2,ww,1,S["frame"],"bg") if wh>7 else None
        if out: teahouse.finish(s,x,y,d,S,fx,flip,lambda n,a,b,q:s._set(*s.swap(n,a,b),"left" if flip and q["anchor"]=="floor" else "right",{}))
        def ceiling(c,f): return next((r for r in range(f+2,t) if m.fg[r,c]),t-2)
        things=[]
        if own:
            for a,h,n in d["objects"]: a,_=fx(a,a+dims(n)[2]-dims(n)[0]); s.put(n,a,y+h,"left" if flip else "right",force=bool(out)) and things.append((n,a-dims(n)[0],y+h))
        for i,(a,b,h) in enumerate(zones):
            f=y+h; c=min(ceiling(c,f) for c in range(a+1,b-1)); top=ceiling((a+b)//2,f)
            [s.m.obj(q,min(f+7,ceiling(q,f)-1),"sfllight_warm") for q in range(a+5,b-3,10) if ceiling(q,f)-f>12 or ceiling(q,f)!=ceiling(q+1,f)]    # the lamps under a high ceiling do not reach the floor, and there are none under stairs
            if out: s.m.obj((a+b)//2,min(f+7,ceiling((a+b)//2,f)-1),"sfllight_warm")
            elif own:
                for j,q in enumerate(range(a+4,b-3,11)): s.lamp("sfld_%s_hang"%s.place,q,ceiling(q,f),j,(a,b)); 
            else: s.furnish(a+1,b-1,f,min(c-f,10),kinds[i%len(kinds)].split("|")[0],home=(x,y),ceil=top)
        if own and things: s.drawn=getattr(s,"drawn",set())|{n for n,_,_ in things if "cabl" in n}
        s.houses.append((x,y,w,hh)); out or s.roof(x,t,w,roof,S,False,x,x); own and s.__dict__.setdefault("drawnat",[]).append((x-9,y,x+w+9,y+hh))
    def sections(s):
        """the cross-sections drawn for this district"""
        import json,os
        p="/home/user/starbound/docs/art/interiors/sections.json"; k=dict(homes="H",market="M").get(s.place)
        L=[d for d in json.load(open(p,encoding="utf-8")) if d["id"][0]==k] if k and os.path.exists(p) else []
        import teahouse; new={d["id"]:d for d in teahouse.house()}; return [new.get(d["id"],d) for d in L]
    # ---- people
    def person(s,x,y,char,**sc):
        import chars; s.m.npc(int(x),int(y)+3,chars.C[char]["species"],"sfl"+char,scriptConfig=sc)
    def folk(s,x,y,typ,species="human",**p): s.m.npc(int(x),int(y)+3,species,typ,**({"scriptConfig":p} if p else {})); s.people+=1
    def crowd(s,types,n,seed=None):
        """n people spread over the floors of the houses and the streets"""
        spots=[]
        for x,y,w,h in s.houses: spots+= [(x+w//2+int(s.rng.integers(-6,7)),y)]
        for i in range(n):
            t,sp=types[i%len(types)]
            if i<len(spots) and i%2: x,y=spots[int(s.rng.integers(len(spots)))]
            else: x=int(s.rng.integers(30,s.W-30)); y=s.pick(s.levels)
            if not s.m.fg[y:y+4,x:x+2].any() and s.m.fg[y-1,x]: s.folk(x,y,t,s.pick(sp))
    # ---- output
    def sketch(s,fn,box=None,z=2,sky=(20,24,44)):
        """quick overview: z pixels per cell, every block in its mean colour"""
        from PIL import Image
        m=s.m; x0,y0,x1,y1=box or (0,0,m.w,m.h); col=np.array([mean(q[0]) if q else sky for q in m.mats],float); f=m.fg[y0:y1,x0:x1]; b=m.bg[y0:y1,x0:x1]
        a=np.where((f>0)[...,None],col[f],np.where((b>0)[...,None],col[b]*.55,np.array(sky,float))); im=Image.fromarray(a[::-1].clip(0,255).astype("uint8")).resize(((x1-x0)*z,(y1-y0)*z),Image.NEAREST).convert("RGBA")
        for (x,y),l in m.ents.items():
            for e in l:
                if e[0]=="npc" and x0<=x<x1 and y0<=y<y1: im.paste((255,240,90,255),((x-x0)*z,(y1-y-1)*z,(x-x0+1)*z,(y1-y+3)*z))
                if e[0]!="object" or not(x0<=x<x1 and y0<=y<y1): continue
                o=small(e[1],z)
                if o:
                    px,py=round((x-x0+o[1]/8)*z),round((y1-y-o[2]/8)*z-o[0].height); c=o[0].crop((max(0,-px),max(0,-py),o[0].width,o[0].height)); 
                    if px<im.width and py<im.height and c.width and c.height: im.alpha_composite(c,(max(0,px),max(0,py)))
        im.convert("RGB").save(fn)
    def render(s,fn,box=None,scale=.25,sky=(20,24,44)):
        m=s.m; ob=[(x,y,e[1]) for (x,y),l in m.ents.items() for e in l if e[0]=="object"]; return tiles.draw(m.bg,m.fg,[q[0] if q else None for q in m.mats],ob,box or (0,0,m.w,m.h),sky,scale,fn)
ROOFTOP=["xh:deco_4","xh:deco_3","xh:deco_6","wo:deco_18","xp:deco_7","or:deco_4","wo:container_10","wo:deco_2","xp:deco_9","au:storage_13"]
