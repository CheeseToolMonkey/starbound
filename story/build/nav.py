"""Where each kind of ship can fly: open space that the player's frigate can also reach."""
import json
import numpy as np
from collections import deque
STEP=4
# half extents (cells) that must be free around the centre, with some room to spare
BOX={"fighter":(9,8),"mine":(4,4),"gunboat":(19,9),"destroyer":(49,20),"platform":(37,34)}
FRIGATE=(27,8)
def blocked(solid,hx,hy):
    """cells where a box of these half extents would touch something solid or leave the map"""
    h,w=solid.shape; p=np.ones((h+2*hy,w+2*hx),np.int32); p[hy:hy+h,hx:hx+w]=solid
    s=np.pad(p.cumsum(0).cumsum(1),((1,0),(1,0))); a,b=2*hy+1,2*hx+1
    return (s[a:,b:]-s[:-a,b:]-s[a:,:-b]+s[:-a,:-b])>0
def reach(free,start):
    seen=np.zeros_like(free); x,y=start; assert free[y,x],"frigate start is blocked"
    seen[y,x]=True; q=deque([(x,y)]); h,w=free.shape
    while q:
        x,y=q.popleft()
        for i,j in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=i<w and 0<=j<h and free[j,i] and not seen[j,i]: seen[j,i]=True; q.append((i,j))
    return seen
def build(m,battle,path):
    solid=m.fg!=0; r=reach(~blocked(solid,*FRIGATE),battle["start"]); out={}
    for k,(hx,hy) in BOX.items():
        ok=(r&~blocked(solid,hx,hy))[STEP//2::STEP,STEP//2::STEP]
        out[k]=["".join("1" if v else "0" for v in row) for row in ok]
    hx=lambda r:"".join("%x"%int(r[i:i+4].ljust(4,"0")[::-1],2) for i in range(0,len(r),4))   # four cells a digit, lowest bit first
    json.dump({"step":STEP,"classes":{k:{"w":len(v[0]),"rows":[hx(r) for r in v]} for k,v in out.items()}},open(path,"w"),separators=(",",":"))
    for i,p in enumerate(battle["phases"]):
        for at in [p.get("start")]+[p["until"].get("at")]:
            if at and not r[at[1],at[0]]: print("phase",i,"point not reachable",at)
    return r,out
