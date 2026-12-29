"""Last pass over the hanging lamps of a finished district: every lamp keeps its place, some change their make, so that no make hangs in three
storeys above each other and no 80x45 screen shows one make too often. A make may only follow a lamp it is not darker than."""
import re,json,functools,zlib
import numpy as np
import anchors,tiles
from town import dims,topc
W,H,GOAL=80,45,4
# 借来的吊灯：都是这个区的房间表里本来就在用的
MORE=dict(dock="arcana_exousia_engineering_light_2 arcana_exousia_engineering_light_3 arcana_exousia_engineering_light_5 workshop_light_1 workshop_light_2",
 market="arcana_neonwave_light_1 arcana_lunar_light_5 arcana_nether_light_3 arcana_nether_light_4 empress_light_1 arcana_cyberpunk_light_1 arcana_cyberpunk_light_2",
 homes="arcana_romantic_light_2 arcana_romantic_light_3 arcana_studio_light_4")
OWN=lambda place: ["sfld_%s_hang%s"%(place,v) for v in("",1,2)]
@functools.lru_cache(None)
def glow(n):
    if n.startswith("sfld_"): import decor; return decor.GCOL[decor.SET[n.split("_")[1]]["g"]]
    t=open(tiles.OBJS()[n][0]).read(); m=re.search(r'"lightColor"\s*:\s*\[([^\]]*)\]',t); return tuple(int(v) for v in m[1].split(",")[:3])
def dim(new,old): a,b=glow(new),glow(old); return sum(a)<.95*sum(b) or max(a)<.95*max(b)
def mix(s,place):
    m=s.m; names=OWN(place)+MORE[place].split(); own=set(OWN(place)); rng=np.random.default_rng(zlib.crc32(place.encode())); used={}; L=[]
    for (x,y),b in sorted(m.ents.items()):
        for e in b:
            if e[0]!="object": continue
            if e[1] in names and "parameters" not in e[2]: L.append((x,y,e))
            else:
                for i,j in (anchors.orient(e[1]) or [(0,[(0,0)])])[0][1]: used[(x+i,y+j)]=1
                if not e[1].startswith("sfllight"):
                    a,b_,c,d=dims(e[1]); used.update({(x+i,y+j):1 for i in range(a,c) for j in range(b_,d)})
    def box(n,x,y): a,b,c,d=dims(n); return {(x+i,y+j) for i in range(a,c) for j in range(b,d)}
    # every lamp: what else could hang from the same hook
    mine=[box(e[1],x,y) for x,y,e in L]; lamp={c:i for i,b in enumerate(mine) for c in b}; opt=[]; pos=[]
    for i,(x,y,e) in enumerate(L):
        o=e[1]; a,b,c,d=dims(o); top=y+topc(o); q={o:(x,y)}
        for n in names:
            if n==o or dim(n,o): continue
            a1,b1,c1,d1=dims(n); X=round(x+(a+c)/2-(a1+c1)/2); Y=top-topc(n)
            for t in(0,-1,1):
                B=box(n,X+t,Y)
                if any(k in used or lamp.get(k,i)!=i for k in B) or any(m.fg[k[1],k[0]] for k in B) or (X+t,Y)!=(x,y) and (X+t,Y) in m.ents: continue
                if any(anchors.support(m,X+t,Y,r) is None for r in anchors.orient(n)): q[n]=(X+t,Y); break
        opt.append(q); pos.append((x+(a+c)/2,top))
    # lamps that would overlap a neighbour's widest choice keep out of its way
    N=len(L); P=np.array(pos); cur=[e[1] for _,_,e in L]; first=list(cur); mk={n:k for k,n in enumerate(names)}
    def wall(i,j): x0,x1=sorted((int(P[i,0]),int(P[j,0]))); y=int(min(P[i,1],P[j,1]))-1; return m.fg[y-2:y+1,x0:x1+1].any()
    room=[[j for j in range(N) if j!=i and abs(P[i,1]-P[j,1])<2 and abs(P[i,0]-P[j,0])<44 and not wall(i,j)] for i in range(N)]
    # 同一层楼，中间只有柱头、没有到顶到地的墙：看上去还是一间
    def shut(i,j): x0,x1=sorted((int(P[i,0]),int(P[j,0]))); y=int(min(P[i,1],P[j,1])); return m.fg[y-7:y-3,x0:x1+1].all(axis=0).any()
    hall=[[j for j in range(N) if j!=i and j not in room[i] and abs(P[i,1]-P[j,1])<2 and abs(P[i,0]-P[j,0])<44 and not shut(i,j)] for i in range(N)]
    up=[[j for j in range(N) if 5<=P[j,1]-P[i,1]<=14 and abs(P[j,0]-P[i,0])<=16] for i in range(N)]; down=[[j for j in range(N) if i in up[j]] for i in range(N)]
    A=np.array([(x,y) for x,y,_ in L]); X,Y=np.unique(A[:,0]),np.unique(A[:,1])
    see=[np.flatnonzero(((X<=x)&(x<X+W))[:,None]&((Y<=y)&(y<Y+H))[None,:]) for x,y in A]; C=np.zeros((len(names),len(X)*len(Y)),int)
    for i in range(N): C[mk[cur[i]],see[i]]+=1
    f=lambda n: np.where(n>GOAL,(n-GOAL)**2,0)*40.+.0002*n*n
    def tri(i,n):
        same=lambda l: [j for j in l if cur[j]==n]; u,d=same(up[i]),same(down[i])
        return sum(cur[k]==n for j in u for k in up[j])+sum(cur[k]==n for j in d for k in down[j])+len(u)*len(d)
    def near(i,n): return sum(cur[j]==n and abs(P[i,0]-P[j,0])<=6 for j in up[i]+down[i])
    def alone(i,n): return 400*tri(i,n)+4*near(i,n)+(0 if n==first[i] else 1 if n in own else 7)+sum(600 if abs(P[i,0]-P[j,0])<28 else 150 for j in hall[i] if cur[j]==n)+(10**6 if any(cur[j]==n for j in room[i]) else 0)
    for turn in range(40):
        moved=0
        for i in rng.permutation(N):
            a=cur[i]; ca=C[mk[a],see[i]]; out=(f(ca-1)-f(ca)).sum(); base=alone(i,a); best=(-1e-6,None)
            for n in opt[i]:
                if n==a: continue
                cb=C[mk[n],see[i]]; g=out+(f(cb+1)-f(cb)).sum()+alone(i,n)-base
                if g<best[0]: best=(g,n)
            n=best[1]
            if n: C[mk[a],see[i]]-=1; C[mk[n],see[i]]+=1; cur[i]=n; moved+=1
        if not moved: break
    # hang them; two neighbours may both have become wider
    taken=set(); k=0
    for i,(x,y,e) in enumerate(L):
        if cur[i]!=first[i]: b=m.ents[(x,y)]; b.remove(e); b or m.ents.pop((x,y))
    for i in sorted(range(N),key=lambda i:cur[i]!=first[i]):
        x,y,e=L[i]; n=cur[i]
        if n==first[i]: taken|=mine[i]; continue
        q=opt[i][n]
        if box(n,*q)&taken or q in m.ents: n=first[i]; q=(x,y)
        else: k+=1
        cur[i]=n; m.ents.setdefault(q,[]).append(["object",n,*e[2:]]); taken|=box(n,*q)
    T=sum(tri(i,cur[i])>0 for i in range(N)); same=sum(any(cur[j]==cur[i] for j in room[i]) for i in range(N))
    return "lamps %d changed %d (%d borrowed), in triples %d, twice in a room %d, on one open floor %d, worst screen %d"%(N,k,sum(cur[i]!=first[i] and cur[i] not in own for i in range(N)),T,same,sum(cur[j]==cur[i] for i in range(N) for j in hall[i])//2,max(int(C[c].max()) for c in range(len(names))))
