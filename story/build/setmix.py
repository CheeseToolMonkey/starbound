"""Last pass over the painted sets of a finished district: shelves and pictures keep their place, some change their make, so that one floor
of a house does not show the same piece twice while another make of the same size is free."""
import zlib
import numpy as np
import anchors
from town import dims
W,H=80,45
WHAT=dict(dock=("shelf","pic","pics"))
def mix(s,place):
    m=s.m; out=[]; rng=np.random.default_rng(zlib.crc32(("set"+place).encode()))
    for q in WHAT[place]:
        names=["sfld_%s_%s%s"%(place,q,v) for v in("",1,2)]; size={n:dims(n) for n in names}
        L=[(x,y,e) for (x,y),b in sorted(m.ents.items()) for e in b if e[0]=="object" and e[1] in names and "parameters" not in e[2]]; N=len(L); cur=[e[1] for _,_,e in L]; first=list(cur)
        # 只在占格完全一样的几款之间换
        opt=[[n for n in names if [(o[0],o[1]) for o in anchors.orient(n)]==[(o[0],o[1]) for o in anchors.orient(c)]] for c in cur]
        def shut(i,j):
            x0,x1=sorted((L[i][0],L[j][0])); y=min(L[i][1],L[j][1]); return m.fg[y:y+3,x0:x1+1].all(axis=0).any()
        room=[[j for j in range(N) if j!=i and abs(L[i][1]-L[j][1])<5 and abs(L[i][0]-L[j][0])<44 and not shut(i,j)] for i in range(N)]
        far=[[j for j in range(N) if j!=i and abs(L[i][1]-L[j][1])<H and abs(L[i][0]-L[j][0])<W] for i in range(N)]
        def cost(i,n): return sum((100 if abs(L[i][0]-L[j][0])<24 else 30) for j in room[i] if cur[j]==n)+sum(cur[j]==n for j in far[i])+(0 if n==first[i] else .5)
        pairs=lambda: sum(cur[i]==cur[j] for i in range(N) for j in room[i])//2
        a=pairs()
        for _ in range(30):
            moved=0
            for i in rng.permutation(N):
                n=min(opt[i],key=lambda n:(cost(i,n),n!=cur[i]))
                if cost(i,n)<cost(i,cur[i])-1e-9: cur[i]=n; moved=1
            if not moved: break
        for i,(x,y,e) in enumerate(L): e[1]=cur[i]
        out.append("%s %d: changed %d, twice on one floor %d -> %d"%(q,N,sum(a!=b for a,b in zip(cur,first)),a,pairs()))
    return "; ".join(out)
