"""Would the game accept every object of a map? Uses the object files: name, anchors, overlap. Hanging lamps that lost their ceiling are taken out quietly."""
import sys, re, json, os
sys.path.insert(0,"/home/user/tools"); import tiles
NAME={}
def real(n):
    """file record of an object by its true objectName"""
    if not NAME:
        for f,r in tiles.OBJS().values():
            m=re.search(r'"objectName"\s*:\s*"([^"]+)"',open(f,encoding="utf8",errors="replace").read()); NAME[m.group(1) if m else f]=(f,r)
    return NAME.get(n)
ORI={}
def orient(n):
    if n not in ORI:
        r=real(n); L=[]
        if r:
            c=tiles.J(r[0]); o=tiles.obj(os.path.basename(r[0])[:-7])
            for q in c.get("orientations") or [{}]:
                an=q.get("anchors",[]); sp=q.get("spaces"); p=q.get("imagePosition",[0,0])
                if q.get("spaceScan") and o is not None:
                    im=o[0]; h,w=im.shape[:2]; sp=[]
                    x0,y0=p[0]//8,p[1]//8
                    for j in range((h+7)//8):
                        for i in range((w+7)//8):
                            a=im[max(0,h-8*(j+1)):h-8*j,8*i:8*i+8,3]
                            if a.size and (a>0).mean()>=q["spaceScan"]: sp.append((int(x0+i),int(y0+j)))
                sp=[tuple(s) for s in sp or [(0,0)]]; L.append((tuple(an) if isinstance(an,list) else (an,),sp,q.get("fgAnchors"),q.get("bgAnchors"),q.get("direction")))
        ORI[n]=L
    return ORI[n]
def support(m,x,y,o):
    an,sp,fa,ba,_=o; fg=m.fg; bg=m.bg; H,W=fg.shape
    ok=lambda a,b,l: 0<=a<W and 0<=b<H and l[b,a]!=0
    ys=min(s[1] for s in sp); yt=max(s[1] for s in sp); xs=min(s[0] for s in sp); xt=max(s[0] for s in sp)
    for a in an:
        if a=="bottom" and not all(ok(x+i,y+j-1,fg) for i,j in sp if j==ys): return "no floor"
        if a=="top" and not all(ok(x+i,y+j+1,fg) for i,j in sp if j==yt): return "no ceiling"
        if a=="left" and not all(ok(x+i-1,y+j,fg) for i,j in sp if i==xs): return "no left wall"
        if a=="right" and not all(ok(x+i+1,y+j,fg) for i,j in sp if i==xt): return "no right wall"
        if a=="background" and not all(ok(x+i,y+j,bg) for i,j in sp): return "no back wall"
    for i,j in sp:
        if ok(x+i,y+j,fg): return "inside blocks"
    return None
def check(m,name="",quiet=False,prune=False):
    """prune: decoration that does not fit is dropped; only things of the story are reported"""
    bad=[]; cut=0; used={}; dropped=[]
    # lifts and things of the story claim their place before the decoration does
    first=lambda e:e[0]=="object" and (e[1].startswith("sfllift") or "parameters" in e[2])
    for turn in(True,False):
      for (x,y),b in sorted(m.ents.items()):
        for e in [q for q in b if first(q)==turn]:
            if e[0]!="object": continue
            n=e[1]; L=orient(n)
            if not L:
                if not n.startswith("sfllift"): bad.append((n,x,y,"unknown object"))
                continue
            why=None
            for o in L:
                why=support(m,x,y,o)
                if why is None: break
            if why in("no ceiling","inside blocks") and "ight" in n: b.remove(e); cut+=1; continue
            if why:
                if prune and "parameters" not in e[2]: b.remove(e); cut+=1; dropped.append(n)
                else: bad.append((n,x,y,why))
                continue
            for i,j in o[1]:
                q=(x+i,y+j)
                if q in used and used[q]!=(n,x,y):
                    k=used[q]
                    if not turn and ("ight" in n or prune): b.remove(e); cut+=1; dropped.append(n)
                    else: bad.append((n,x,y,"overlaps %s at %d,%d"%k))
                    break
            else:
                for i,j in o[1]: used[(x+i,y+j)]=(n,x,y)
    # the game keeps only the last of two objects that share a cell: the thing of the story stays, or the one that was there first
    for (x,y),b in m.ents.items():
        o=sorted([e for e in b if e[0]=="object"],key=lambda e:"parameters" not in e[2])
        for e in o[1:]:
            if "parameters" in e[2]: bad.append((e[1],x,y,"shares its cell with "+o[0][1]))
            elif prune: b.remove(e); cut+=1; dropped.append(e[1])
    for k in [k for k,b in m.ents.items() if not b]: del m.ents[k]
    M=[q[0] for q in m.mats if q and q[0] not in tiles.MATS() and not q[0].startswith("sfl")]
    if not quiet:
        for q in bad: print("  ",name,*q)
        if M: print("  ",name,"unknown blocks",M)
        print("  ",name,f"{len(bad)} objects would be refused, {cut} left out: "+" ".join(sorted(set(dropped))))
    return bad
