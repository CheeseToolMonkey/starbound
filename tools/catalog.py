"""List a mod's furniture by set: name, size in cells, where it hangs, what it is."""
import sys,json,re; sys.path.insert(0,"/home/user/tools")
import tiles,functools
from collections import defaultdict
@functools.lru_cache(None)
def info(n):
    f,r=tiles.OBJS()[n]; c=tiles.J(f); o=(c.get("orientations") or [{}])[0]; a=o.get("anchors") or []; q=tiles.obj(n)
    if not q: return None
    k="F" if "bottom" in a else "C" if "top" in a else "W" if ("background" in a or "left" in a or "right" in a) else "F" if o.get("fgAnchors") else "W" if o.get("bgAnchors") else "?"
    return dict(w=round(q[0].shape[1]/8,1),h=round(q[0].shape[0]/8,1),ox=q[1]/8,oy=q[2]/8,k=k,cat=c.get("category",""),desc=re.sub(r"\^[^;]*;","",c.get("shortdescription","")),tags=c.get("colonyTags",[]),light=bool(c.get("lightColor") or c.get("lightColors")),it=c.get("interactAction") or c.get("objectType",""),dir=f)
if __name__=="__main__":
    S=defaultdict(list)
    for n in tiles.OBJS():
        m=re.match(r"(?:arcana_)?(.+?)_([A-Za-z]+)_(\d+)$",n)
        if m: S[m[1]].append((m[2],int(m[3]),n))
    if len(sys.argv)==1: print({k:len(v) for k,v in S.items()})
    for s in sys.argv[1:]:
        print("##",s); L=defaultdict(list)
        for k,i,n in sorted(S[s]):
            q=info(n)
            if q: L[k].append("%d%s%gx%g%s %s"%(i,q["k"],q["w"],q["h"],"*" if q["light"] else "",q["desc"][:22]))
        for k in L: print(" "+k+": "+"; ".join(L[k]))
