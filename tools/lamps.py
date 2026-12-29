"""How often does one screen (80x45 cells) or one room show the same hanging lamp or box?
python3 lamps.py <root with tools/ and story/> dock market homes
Reads the finished maps in story/out, so build.py has to run first; only the list of rooms comes from the generators.
The screen is a true sliding window: its left edge runs over the x of every piece and, independently, its lower edge over the y of every piece.
A piece counts when its anchor cell lies in the window [left,left+80) x [bottom,bottom+45)."""
import sys,io,json,contextlib,collections; R=sys.argv[1]; sys.path[:0]=[R+"/tools",R+"/story/build"]
import numpy as np
from PIL import Image
W,H=80,45
LOOK=dict(dock=dict(cratel1="crate1",cratel2="crate2"),market=dict(cratel1="crate1"))        # 尺寸不同、画面相同的箱子算一款
def objects(w):
    """[(name,x,y)] of a built map"""
    p=R+"/story/out/StarforgedLegacy/dungeons/sfl/"+w+"/"+w; T={}
    for t in json.load(open(p+".dungeon"))["tiles"]:
        o=[b[1] for b in t.get("brush",[]) if b[0]=="object"]
        if o: v=t["value"]; T[v[0]|v[1]<<8|v[2]<<16]=o
    a=np.asarray(Image.open(p+".png").convert("RGBA")).astype(np.int64); k=(a[...,0]|a[...,1]<<8|a[...,2]<<16)[::-1]; ys,xs=np.nonzero(np.isin(k,list(T)))
    return [(n,int(x),int(y)) for y,x in zip(ys,xs) for n in T[int(k[y,x])]]
def peak(P):
    """(most pieces in one window, left edge, lower edge)"""
    if not P: return (0,0,0)
    P=np.array(P); x,y=P[:,0],P[:,1]; X,Y=np.unique(x),np.unique(y)
    n=((x>=X[:,None])&(x<X[:,None]+W)).astype(int)@((y>=Y[:,None])&(y<Y[:,None]+H)).astype(int).T
    i,j=np.unravel_index(n.argmax(),n.shape); return int(n[i,j]),int(X[i]),int(Y[j])
if __name__=="__main__":
    with contextlib.redirect_stdout(io.StringIO()): import ms,hub,lampmix
    for n in sys.argv[2:]:
        with contextlib.redirect_stdout(io.StringIO()): s=ms.D[n](); ms.finish(s)
        L=s.rooms.L; E=objects(hub.WORLD[n]); print("==",n,"rooms",len(L))
        lamps={r["lamp"][0] for r in L if r["lamp"]}|{"sfld_%s_hang%s"%(n,v) for v in("",1,2)}|set(lampmix.MORE.get(n,"").split()); A=[q for q in E if q[0] in lamps]
        # 同一道天花板下的灯，所有款式都算，楼上的不算
        under=lambda r: collections.Counter(k for k,x,y in A if r["x0"]<=x<r["x1"] and r["y"]+2<=y<=r["y"]+r["h"]+1); M=[(max(c.values()),r) for r in L for c in [under(r)] if c]
        print("  rooms with a make twice under one ceiling",[(r["kind"],r["x0"],r["y"],m) for m,r in M if m>1],"rooms without a lamp",len(L)-len(M))
        # 同款灯连着三层：每层高 5 到 14 格，左右错开不超过 16 格
        up=lambda q: [p for p in A if p[0]==q[0] and 5<=p[2]-q[2]<=14 and abs(p[1]-q[1])<=16]; print("  one make in three storeys above each other",sum(1 for q in A for p in up(q) for r in up(p)))
        P=collections.defaultdict(list); B=collections.defaultdict(list)
        for k,x,y in A: P[k].append((x,y))
        for k,x,y in E:
            if k.startswith("sfld_"+n+"_crate"): q=k.split("_")[-1]; B[LOOK.get(n,{}).get(q,q)].append((x,y))
        for t,D in(("lamps",P),("boxes",B)):
            top=sorted(((*peak(q),k,len(q)) for k,q in D.items()),reverse=True); print("  %s %d, one look on one screen (n, left, bottom, look, total):"%(t,sum(map(len,D.values()))),*top[:5]); print("    all looks together",peak([p for q in D.values() for p in q]))
