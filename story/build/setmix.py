"""Last pass over the painted sets of a finished district: shelves and pictures keep their place, some change their make, so that one floor
of a house does not show the same piece twice while another make of the same size is free."""
import zlib
import numpy as np
import anchors,decor
from town import dims
W,H=80,45
WHAT=dict(dock=("shelf","pic","pics"),homes=("shelf","cab","desk","div","pic","flag"))
# 纹样同出一路的几件，挨着摆会像一套批发货（Codex 的搭配建议）：左右 12 格内尽量只留一件
KIN=dict(homes=("cab","cab2","div"))
def kin(s,place):
    """[(x,y,name)] of these pieces, and how many pairs stand side by side"""
    N={"sfld_%s_%s"%(place,k) for k in KIN.get(place,())}; P=[(x,y,e[1]) for (x,y),b in s.m.ents.items() for e in b if e[0]=="object" and e[1] in N]
    return N,P,sum(abs(a[1]-b[1])<5 and abs(a[0]-b[0])<=12 for i,a in enumerate(P) for b in P[i+1:])
def box(n,x,y): a,b,c,d=dims(n); return x+a,y+b,x+c,y+d
def tidy(s,place):
    """what another make cannot cure: a wall clock right above the clock cabinet, and the last two cupboards of one make on one floor"""
    m=s.m; out=[]; own=getattr(s,"drawnat",[]); drawn=lambda x,y: any(a<=x<c and b<=y<d for a,b,c,d in own); name=lambda k:"sfld_%s_%s"%(place,k)
    E=lambda: [(x,y,e) for (x,y),l in sorted(m.ents.items()) for e in l if e[0]=="object" and not e[1].startswith("sfllight")]
    def free(n,x,y,but,gap=0):
        a,b,c,d=box(n,x,y)
        return not m.fg[b:d,a:c].any() and all(e is but or not(p<c+gap and r>a-gap and q<d and t>b) for X,Y,e in E() for p,q,r,t in [box(e[1],X,Y)])
    def far(n,x,y): return min([abs(x-X)+3*abs(y-Y) for X,Y,e in E() if e[1]==n]+[999])
    def swap(x,y,e,X,n): l=m.ents[(x,y)]; l.remove(e); l or m.ents.pop((x,y)); n and m.obj(X,y,n,"right")
    # 钟柜本身就是一座钟：正上方不再挂钟，换一幅小画挪到旁边的空墙，放不下就留空
    for x,y,e in E():
        if e[1]!=name("dial") or drawn(x,y): continue
        a,b,c,d=box(e[1],x,y)
        if not any(q[1]==name("cab1") and p0<c and p2>a and p3<=b+1 and b-p3<6 for X,Y,q in E() for p0,p1,p2,p3 in [box(q[1],X,Y)]): continue
        low=lambda n,X: any(p<X+3+1 and r>X-1 and b<=t<=b+1 for X_,Y_,q in E() for p,_,r,t in [box(q[1],X_,Y_)])       # 高家具的顶不能贴着画
        L=[(-far(n,X,y),abs(X-x),X,n) for n in (name("pics"),name("pics1"),name("pics2")) for X in range(x-9,x+10) if (m.bg[y:y+3,X:X+3]>0).all() and not m.fg[y-6:y,X:X+3].all(axis=0).any() and free(n,X,y,e,1) and not low(n,X) and abs(X-x)>2]
        w=min(L,default=None); swap(x,y,e,w and w[2],w and w[3]); out.append("clock %d,%d -> %s"%(x,y,w and "%s at %d"%(w[3],w[2])))
    # 三款柜子排不开的一层：把其中一件换成书桌，款式挑这一层没有的
    P=[(x,y,e) for x,y,e in E() if e[1] in [name("cab"+v) for v in("","1","2")]]
    for i,(x,y,e) in enumerate(P):
        for X,Y,f in P[i+1:]:
            if e[1]!=f[1] or abs(y-Y)>=5 or abs(x-X)>=44 or m.fg[y:y+3,min(x,X):max(x,X)+1].all(axis=0).any(): continue
            L=[(abs(u),-far(n,p,q),p,q,u,n,g) for p,q,g in((x,y,e),(X,Y,f)) if not drawn(p,q) and "parameters" not in g[2] for n in (name("desk"),name("desk1"),name("desk2")) for u in(0,-1,1,-2,2) if free(n,p+u,q,g) and (m.fg[q-1,box(n,p+u,q)[0]:box(n,p+u,q)[2]]>0).all() and not any(z[1]==n and abs(v-q)<5 and abs(o-p)<44 for o,v,z in E())]
            if L: _,_,p,q,u,n,g=min(L,key=lambda t:t[:6]); swap(p,q,g,p+u,n); out.append("cupboard %d,%d -> %s at %d"%(p,q,n,p+u))
            else: out.append("cupboards %d and %d stay"%(x,X))
    return "tidy "+", ".join(out)
def mix(s,place):
    m=s.m; out=[]; side=kin(s,place)[2]; rng=np.random.default_rng(zlib.crc32(("set"+place).encode()))
    for q in WHAT[place]:
        names=["sfld_%s_%s%s"%(place,q,v) for v in(("",1,2) if q in decor.MORE else ("",))]
        L=[(x,y,e) for (x,y),b in sorted(m.ents.items()) for e in b if e[0]=="object" and e[1] in names and "parameters" not in e[2]]; N=len(L); cur=[e[1] for _,_,e in L]; first=list(cur)
        # 只在占格完全一样的几款之间换
        opt=[[n for n in names if [(o[0],o[1]) for o in anchors.orient(n)]==[(o[0],o[1]) for o in anchors.orient(c)]] for c in cur]
        # 照图摆好的房子（换班前的茶居、剖面样板）里的家具不动，别的家具避开它们
        for i,(x,y,_) in enumerate(L):
            if any(a<=x<c and b<=y<d for a,b,c,d in getattr(s,"drawnat",[])): opt[i]=[cur[i]]
        def shut(i,j):
            x0,x1=sorted((L[i][0],L[j][0])); y=min(L[i][1],L[j][1]); return m.fg[y:y+3,x0:x1+1].all(axis=0).any()
        room=[[j for j in range(N) if j!=i and abs(L[i][1]-L[j][1])<5 and abs(L[i][0]-L[j][0])<44 and not shut(i,j)] for i in range(N)]
        far=[[j for j in range(N) if j!=i and abs(L[i][1]-L[j][1])<H and abs(L[i][0]-L[j][0])<W] for i in range(N)]
        over=[[j for j in range(N) if 5<=abs(L[i][1]-L[j][1])<=14 and abs(L[i][0]-L[j][0])<=20] if place=="homes" else [] for i in range(N)]      # 楼上楼下正对着的
        N_,P_,_=kin(s,place); mine={(x,y) for x,y,_ in L}; by=[[(x,y) for x,y,_ in P_ if (x,y) not in mine and abs(y-L[i][1])<5 and abs(x-L[i][0])<=12] for i in range(N)]; row=[[j for j in range(N) if j!=i and abs(L[j][1]-L[i][1])<5 and abs(L[j][0]-L[i][0])<=12] for i in range(N)]
        def cost(i,n): return (8*(len(by[i])+sum(cur[j] in N_ for j in row[i])) if n in N_ else 0)+6*sum(cur[j]==n for j in over[i])+sum((100 if abs(L[i][0]-L[j][0])<24 else 30) for j in room[i] if cur[j]==n)+sum(cur[j]==n for j in far[i])+(0 if n==first[i] else .5)
        pairs=lambda: sum(cur[i]==cur[j] for i in range(N) for j in room[i])//2
        a=pairs()
        for _ in range(30):
            moved=0
            for i in rng.permutation(N):
                n=min(opt[i],key=lambda n:(cost(i,n),n!=cur[i]))
                if cost(i,n)<cost(i,cur[i])-1e-9: cur[i]=n; moved=1
            if not moved: break
        for i,(x,y,e) in enumerate(L): e[1]=cur[i]
        out.append("%s %d (%d drawn): changed %d, twice on one floor %d -> %d"%(q,N,sum(len(o)==1 for o in opt),sum(a!=b for a,b in zip(cur,first)),a,pairs()))
    if place in KIN: out.append("kin side by side %d -> %d"%(side,kin(s,place)[2]))
    return "; ".join(out)
