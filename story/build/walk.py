"""Can a player without any movement tech walk the map? Body 2x4 cells, jump 5 cells high, one cell sideways per cell of height.
Every place must be reachable from the start, and from everywhere the player can stand it must be possible to go on."""
import numpy as np
from collections import deque
JUMP=5
def grids(m,plat=None):
    import tiles
    names=[q[0] if q else None for q in m.mats]; P=np.zeros(len(names),bool); S=np.zeros(len(names),bool)
    for i,n in enumerate(names):
        if not n: continue
        M=tiles.mat(n); k=M.kind if M else "block"; P[i]=k=="platform"; S[i]=k not in("platform","none")
    return S[m.fg],P[m.fg]
def free_body(S,w=2,h=4):
    """body whose lower left cell is x,y"""
    f=np.ones_like(S); H,W=S.shape
    for i in range(w):
        for j in range(h):
            q=np.ones_like(S); q[:H-j or None,:W-i or None]=~S[j:,i:]; f&=q
    return f
def explore(m,start,back=False,S=None,P=None,lifts=()):
    """lifts: (x, width, bottom, top, 1 for up); an upward one carries the body to any height inside it"""
    if S is None: S,P=grids(m)
    H,W=S.shape; F=free_body(S); sup=np.zeros_like(S); sup[1:,:-1]=(S|P)[:-1,:-1]|(S|P)[:-1,1:]; stand=F&sup
    # moves between standing cells; air state (x,y,rise left)
    def moves(x,y):
        out=set(); seen={}; q=deque([(x,y,JUMP)]); seen[(x,y)]=JUMP
        for d in(-1,1):        # walk, step up one, step off
            for dy in(0,1):
                a,b=x+d,y+dy
                if 0<=a<W-1 and b<H-4 and F[b,a] and (dy==0 or F[y+1,x]):
                    if stand[b,a]: out.add((a,b))
                    if dy==0 and not stand[b,a]: q.append((a,b,0)); seen[(a,b)]=max(seen.get((a,b),-1),0)
        if y>0 and F[y-1,x]: q.append((x,y-1,0)); seen[(x,y-1)]=0     # drop through a platform
        for lx,lw,l0,l1,ld in lifts:
            if ld>0 and lx-1<=x<lx+lw and l0<=y<l1:
                for b in range(y+1,l1+2):
                    if b>=H or not F[b,x]: break
                    if seen.get((x,b),-1)<2: seen[(x,b)]=2; q.append((x,b,2))
        while q:
            a,b,r=q.popleft()
            if r>0:
                for d in(0,-1,1):
                    c,e=a+d,b+1
                    if 0<=c<W-1 and e<H-4 and F[e,c] and (d==0 or F[b,c] or F[e,a]) and seen.get((c,e),-1)<r-1:
                        seen[(c,e)]=r-1; q.append((c,e,r-1))
            for d in(0,-1,1):
                c,e=a+d,b-1
                if stand[b,a] and (a,b)!=(x,y): out.add((a,b)); break
                if 0<=c<W-1 and e>=0 and F[e,c] and (d==0 or F[b,c] or F[e,a]) and (c,e) not in seen: seen[(c,e)]=0; q.append((c,e,0))
            if stand[b,a]: out.add((a,b))
        return out
    st=settle(stand,F,start); G={}; q=deque([st]); G[st]=None
    while q:
        n=q.popleft(); G[n]=moves(*n)
        for k in G[n]:
            if k not in G: G[k]=None; q.append(k)
    return st,G,stand,F
def settle(stand,F,p,r=8):
    x,y=int(p[0]),int(p[1]); H,W=stand.shape; best=None
    for dy in range(-r-6,r):
        for dx in range(-4,5):
            a,b=x+dx,y+dy
            if 0<=a<W and 0<=b<H and stand[b,a]:
                d=abs(dx)+abs(dy)*(1 if dy<=0 else 1.5)
                if best is None or d<best[0]: best=(d,(a,b))
    return best and best[1]
def check(m,start,places,name="",lifts=()):
    st,G,stand,F=explore(m,start,lifts=lifts); bad=0
    for k,p in places.items():
        near=[(abs(a-p[0])+abs(b-p[1]),(a,b)) for a in range(int(p[0])-6,int(p[0])+7) for b in range(int(p[1])-5,int(p[1])+4) if (a,b) in G]
        if not near: print(f"  {name}: cannot reach {k} {p}"); bad+=1; places[k]=None
        else: places[k]=min(near)[1]
    # strongly connected: from every reachable cell back to the start
    R={}; 
    for a,o in G.items():
        for b in o: R.setdefault(b,[]).append(a)
    ok={st}; q=deque([st])
    while q:
        n=q.popleft()
        for a in R.get(n,()):
            if a not in ok: ok.add(a); q.append(a)
    trap=[n for n in G if n not in ok]
    if trap:
        g=[]; 
        for x,y in sorted(trap):
            if not g or abs(x-g[-1][0])+abs(y-g[-1][1])>14: g.append((x,y))
        print(f"  {name}: {len(trap)} cells of no return near {g[:8]}")
    print(f"  {name}: {len(G)} standing cells, {len(places)-bad}/{len(places)} places reachable"); return G,trap,bad
