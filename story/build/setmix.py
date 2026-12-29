"""Last pass over the painted sets of a finished district: shelves and pictures keep their place, some change their make, so that one floor
of a house does not show the same piece twice while another make of the same size is free."""
import zlib
import numpy as np
import anchors,decor
W,H=80,45
WHAT=dict(dock=("shelf","pic","pics"),homes=("shelf","cab","desk","div","pic","flag"))
# 纹样同出一路的几件，挨着摆会像一套批发货（Codex 的搭配建议）：左右 12 格内尽量只留一件
KIN=dict(homes=("cab","cab2","div"))
def kin(s,place):
    """[(x,y,name)] of these pieces, and how many pairs stand side by side"""
    N={"sfld_%s_%s"%(place,k) for k in KIN.get(place,())}; P=[(x,y,e[1]) for (x,y),b in s.m.ents.items() for e in b if e[0]=="object" and e[1] in N]
    return N,P,sum(abs(a[1]-b[1])<5 and abs(a[0]-b[0])<=12 for i,a in enumerate(P) for b in P[i+1:])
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
