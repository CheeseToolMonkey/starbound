"""What stands on the roofs of the dock, and what breaks its long beams. Runs over the finished map and never touches a cell one walks through:
the three machines (sflx_dock_radar, _cooler, _tug) have no collision, joints swap a solid block for a solid block, brackets are back wall only."""
import numpy as np
from town import dims,ROOFTOP
from rooms2 import full
W,H=18,6
KINDS=["sflx_dock_radar","sflx_dock_cooler","sflx_dock_tug"]
NEAR=(150,75)          # 横竖都在这个范围里算邻居
def box(e,x,y): a,b,c,d=dims(e[1]); return x+a,y+b,x+c,y+d
def spots(s):
    """[(rank,x,y,loose things that make room)]: the top of every stepped roof first, then flat roofs, pushed to the side away from the stairs"""
    m=s.m; B=[(box(e,x,y),e,x,y) for (x,y),l in m.ents.items() for e in l if e[0]=="object" and not e[1].startswith("sfllight")]; soft={full(n) for n in ROOFTOP}; o=[]
    P=[(x,y) for (x,y),l in m.ents.items() for e in l if e[0] in("npc","playerstart","stagehand")]
    def fits(x,y,edge):
        if not(m.fg[y-1,x:x+W]>0).all() or m.fg[y:y+H+2,x-edge:x+W+edge].any(): return None
        if any(x-2<=a<x+W+2 and y-1<=b<y+H for a,b in P): return None
        hit=[(e,a,b) for (x0,y0,x1,y1),e,a,b in B if x0<x+W+1 and x1>x-1 and y0<y+H and y1>y]
        return hit if all(e[1] in soft and "parameters" not in e[2] for e,_,_ in hit) else None
    for kind,x,t,w,up,zx,zw in s.tops:
        if kind=="step" and w-22>=W: q=x+11+(w-22-W)//2; h=fits(q,t+9,0); h is None or o.append((0,q,t+9,h))
        if kind=="flat" and w>=36:
            L=[q for q in(x+3,x+w-W-3) if not up or q+W+4<=zx or q>=zx+zw+4]      # 楼梯口两边留四格
            for q in L:
                h=fits(q,t,1)
                if h is not None: o.append((1,q,t,h)); break
    return o
def place(s,most=16):
    m=s.m; C=[]
    for r,x,y,h in sorted(spots(s),key=lambda q:q[0]):
        if r and (len(C)>=most or any(abs(x-a)<NEAR[0]*.6 and abs(y-b)<NEAR[1]*.6 for a,b,_ in C)): continue       # 平顶只补空档，不是每家都摆
        for e,a,b in h: l=m.ents[(a,b)]; l.remove(e); l or m.ents.pop((a,b))
        C.append((x,y,r))
    # 相邻的不同款，三款用得差不多多
    cur=[None]*len(C); order=sorted(range(len(C)),key=lambda i:C[i][:2])
    near=[[j for j in range(len(C)) if j!=i and abs(C[i][0]-C[j][0])<NEAR[0] and abs(C[i][1]-C[j][1])<NEAR[1]] for i in range(len(C))]
    cost=lambda i,k: 10*sum(cur[j]==k for j in near[i])+sum(cur[j]==k for j in range(len(C)) if j!=i)
    for turn in range(8):
        for n,i in enumerate(order): cur[i]=min(KINDS,key=lambda k:(cost(i,k),k!=cur[i],(KINDS.index(k)+n)%3))
    for (x,y,_),k in zip(C,cur): m.obj(x,y,k,"right"); s.occ[y:y+H,x:x+W]=True
    twice=sum(cur[i]==cur[j] for i in range(len(C)) for j in near[i])//2
    return "roof machines %d (stepped %d), %s, same kind as a neighbour %d"%(len(C),sum(not r for *_,r in C),[cur.count(k) for k in KINDS],twice),list(zip(C,cur))
def joints(s):
    """a few seams, never two above each other, in the beams of the towers, and brackets outside under every other beam"""
    m=s.m; rng=np.random.default_rng(1730); n=b=0
    def seam(c,y,h,mt):
        k=m.fg[y:y+h,c-1:c+2]
        if not k.all() or len(set(k[0]))>1: return 0
        for q in range(h): m.set(c,y+q,mt)
        return 1
    for (kind,x,t,w,up,zx,zw),(S,beams,y0) in zip(s.tops,s.beams):
        last=[]
        def pick(a,b):
            L=[c for c in range(a+4,b-4) if all(abs(c-q)>5 for q in last[-2:])]; return int(L[int(rng.integers(len(L)))]) if L else None
        if kind=="step":
            for i in range(3):
                a,e=x+3+i*4,x+w-3-i*4
                for _ in range(2 if e-a>34 else 1):
                    c=pick(a,e)
                    if c: n+=seam(c,t+i*3,2,S["trim2"]); last.append(c)
        for i,y in enumerate(beams):
            c=pick(x+2,x+w-2) if (i+len(last))%2 else None
            if c: n+=seam(c,y,1,S["trim2"]); last.append(c)
            for side,q in((0,x-1),(1,x+w)):
                if (i+side)%2 or y<y0+9: continue
                d=-1 if not side else 1
                if any(m.fg[y-3:y+2,q+d*j].any() for j in range(3)): continue        # 只在空着的外墙边
                for j in range(3): m.rect(q+d*j,y-2+j,1,3-j+(0 if j else 1),S["post"],"bg"); m.rect(q+d*j,y+1,1,1,S["trim2"],"bg")
                b+=1
    return "seams %d, brackets %d"%(n,b)
def finish(s):
    a=joints(s); t,L=place(s); return a+"; "+t,L
