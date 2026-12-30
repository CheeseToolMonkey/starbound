"""Draws maps with the real block textures, the way the engine picks block pieces. Used to judge maps without starting the game."""
import json,re,os,glob,functools,random
import numpy as np
from PIL import Image
ROOTS=["/home/user/story/out/StarforgedLegacy","/home/user/arc","/home/user/osb/fupak","/home/user/osb/run/assets/packed"]
def find(p):
    for r in ROOTS:
        if os.path.exists(r+p): return r+p
def J(f):
    s=open(f,encoding="utf-8-sig").read()
    try: return json.loads(s)
    except Exception: pass
    out=[];i=0;q=False
    while i<len(s):
        c=s[i]
        if q:
            out.append("\\n" if c=="\n" else "\\t" if c=="\t" else c)
            if c=="\\": i+=1; out.append(s[i])
            elif c=='"': q=False
        elif c=='"': q=True; out.append(c)
        elif s[i:i+2]=="//":
            while i<len(s) and s[i]!="\n": i+=1
            continue
        elif s[i:i+2]=="/*": i=s.index("*/",i)+2; continue
        else: out.append(c)
        i+=1
    return json.loads(re.sub(r",(\s*[}\]])",r"\1","".join(out)),strict=False)
def index(ext,key):
    d={}
    for r in reversed(ROOTS):
        for base in(("tiles",) if ext=="material" else ("tiles",) if ext=="matmod" else ("objects",)):
            for f in glob.glob(f"{r}/{base}/**/*.{ext}",recursive=True):
                m=re.search(r'"%s"\s*:\s*"([^"]+)"'%key,open(f,encoding="utf-8",errors="ignore").read())
                if m: d[m[1]]=(f,r)
    return d
@functools.lru_cache(None)
def MATS(): return index("material","materialName")
@functools.lru_cache(None)
def OBJS(): return index("object","objectName")
def rel(base,root,p):
    p=p.split("?")[0]
    if p.startswith("/"): return find(p)
    f=os.path.join(os.path.dirname(base),p); return f if os.path.exists(f) else find(os.path.dirname(base)[len(root):]+"/"+p)
@functools.lru_cache(None)
def img(f): return np.array(Image.open(f).convert("RGBA"))
class Mat:
    def __init__(s,name):
        f,r=MATS()[name]; c=J(f); s.name=name; rp=c["renderParameters"]; s.tex=rel(f,r,rp["texture"]); s.var=max(1,rp.get("variants",1)); s.z=rp.get("zLevel",0)
        s.occ=rp.get("occludesBelow",True); s.t=J(rel(f,r,c["renderTemplate"])); s.platform=c.get("collisionKind","block")=="platform"; s.kind=c.get("collisionKind","block")
        pts=set()
        def walk(ms):
            for m in ms:
                for q in m.get("matchAllPoints",[])+m.get("matchAnyPoints",[]): pts.add((q[0][0],q[0][1]))
                walk(m.get("subMatches",[]))
        for _,ms in s.t["matches"]: walk(ms)
        s.pts=sorted(pts); s.cache={}
    def pieces(s,same,shadow,nonempty):
        key=(same,shadow,nonempty)
        if key in s.cache: return s.cache[key]
        eq=dict(zip(s.pts,same)); sh=dict(zip(s.pts,shadow)); ne=dict(zip(s.pts,nonempty)); out=[]
        def rule(rn,p):
            r=s.t["rules"].get(rn); 
            if not r: return False
            v=[]
            for e in r.get("entries",[]):
                t=e["type"]; x=eq[p] if t=="EqualsSelf" else sh[p] if t=="Shadows" else ne[p] if t in("Connects","PropertyEquals") else False
                v.append(x!=bool(e.get("inverse")))
            return any(v) if r.get("join")=="any" else all(v)
        def run(ms):
            hit=False
            for m in ms:
                if not all(rule(q[1],tuple(q[0])) for q in m.get("matchAllPoints",[])): continue
                a=m.get("matchAnyPoints",[])
                if a and not any(rule(q[1],tuple(q[0])) for q in a): continue
                sub=run(m.get("subMatches",[])); out.extend(m.get("pieces",[])); hit=True
                if m.get("haltOnMatch") or (m.get("haltOnSubMatch") and sub): break
            return hit
        for _,ms in s.t["matches"]: run(ms)
        s.cache[key]=out; return out
@functools.lru_cache(None)
def mat(n):
    return Mat(n) if n in MATS() else None
def blit(C,src,px,py,mul=1.0):
    """px,py = left, top in canvas pixels"""
    h,w=src.shape[:2]; H,W=C.shape[:2]; x0,y0,x1,y1=max(0,px),max(0,py),min(W,px+w),min(H,py+h)
    if x1<=x0 or y1<=y0: return
    s=src[y0-py:y1-py,x0-px:x1-px]; a=s[...,3:4].astype(np.uint16); d=C[y0:y1,x0:x1]
    col=s[...,:3].astype(np.float32)*mul if mul!=1.0 else s[...,:3].astype(np.uint16)
    d[...,:3]=((col*a+d[...,:3]*(255-a))/255).astype(np.uint8)
def layer(C,ids,names,box,mul=1.0,shadow=None,hue=None):
    """ids[y,x] indexes names (0 = empty)"""
    x0,y0,x1,y1=box; H,W=ids.shape; rng=random.Random(5); todo={}
    ys,xs=np.nonzero(ids[y0:y1,x0:x1])
    for y,x in zip(ys+y0,xs+x0): todo.setdefault(int(ids[y,x]),[]).append((int(x),int(y)))
    solid=shadow if shadow is not None else np.zeros((H,W),bool)
    for i in sorted(todo,key=lambda i:((mat(names[i]) or type("q",(),{"z":0})).z)):
        M=mat(names[i])
        if not M: 
            for x,y in todo[i]: C[(y1-1-y)*8:(y1-y)*8,(x-x0)*8:(x+1-x0)*8,:3]=(255,0,255)
            continue
        T=img(M.tex) if M.tex else None
        for x,y in todo[i]:
            def at(dx,dy): 
                X,Y=x+dx,y+dy; return ids[Y,X] if 0<=X<W and 0<=Y<H else i
            nb=[at(*p) for p in M.pts]; sh=tuple(bool(solid[min(H-1,max(0,y+p[1])),min(W-1,max(0,x+p[0]))]) for p in M.pts)
            v=random.Random(x*7919+y*104729).randrange(M.var)
            for n,off in M.pieces(tuple(bool(q==i) for q in nb),sh,tuple(bool(q) for q in nb)):
                p=M.t["pieces"][n]; t=img(find(p["texture"])) if "texture" in p else T
                sx,sy=p["texturePosition"]; w,h=p["textureSize"]
                if "texture" not in p: vs=p.get("variantStride",[0,0]); sx+=vs[0]*v; sy+=vs[1]*v
                s=t[sy:sy+h,sx:sx+w]
                if s.shape[0]!=h or s.shape[1]!=w: continue
                blit(C,s,(x-x0)*8+off[0],(y1-y)*8-off[1]-h,mul)
@functools.lru_cache(None)
def obj(name):
    """(image, x offset px, y offset px, z) of an object's first orientation, or None"""
    if name not in OBJS(): return None
    f,r=OBJS()[name]
    try: c=J(f)
    except Exception: return None
    o=(c.get("orientations") or [{}])[0]; ims=[]; pos=o.get("imagePosition",[0,0])
    L=o.get("imageLayers") or [{"image":o.get("dualImage") or o.get("image") or o.get("leftImage") or o.get("rightImage")}]
    an=c.get("animation")
    if not L[0].get("image") and an:
        try:
            A=J(rel(f,r,an)); tags={**A.get("globalTagDefaults",{}),**(c.get("animationParts") or {})}; L=[]
            for pn,pp in A["animatedParts"]["parts"].items():
                ps=pp.get("partStates",{}); st=next(iter(ps.values()),None); q=(next(iter(st.values()),{}) if st else {}).get("properties",{}); im=q.get("image") or pp.get("properties",{}).get("image")
                if im: 
                    im=im.replace("<partImage>",(c.get("animationParts") or {}).get(pn,"")); L.append({"image":im,"off":q.get("offset") or pp.get("properties",{}).get("offset")})
            pos=c.get("animationPosition",o.get("animationPosition",pos))
        except Exception: return None
    for l in L:
        i=l.get("image")
        if not i: continue
        i=re.sub(r"<(frame|variant)>","1",i); i=re.sub(r"<color>","default",i); i=re.sub(r"<[^>]+>","",i); fn,_,fr=i.partition(":"); g=rel(f,r,fn); cr=re.search(r"\?crop=(\d+);(\d+);(\d+);(\d+)",fr); fr=fr.split("?")[0]
        if not g: continue
        a=img(g); ff=g[:-4]+".frames"; ff=ff if os.path.exists(ff) else os.path.dirname(g)+"/default.frames"
        if os.path.exists(ff):
            try:
                q=J(ff).get("frameGrid"); w,h=q["size"]; nx=q["dimensions"][0]; k=0; nm=q.get("names")
                if nm:
                    fl=[(y,x,v) for y,row in enumerate(nm) for x,v in enumerate(row)]; m=[z for z in fl if z[2]==fr] or [z for z in fl if z[2] and fr and str(z[2]).startswith(fr.split(".")[0])] or fl[:1]; Y,X=m[0][0],m[0][1]
                else: Y,X=0,0
                a=a[Y*h:(Y+1)*h,X*w:(X+1)*w]
            except Exception: pass
        if cr: c0,r0,c1,r1=map(int,cr.groups()); a=a[a.shape[0]-r1:a.shape[0]-r0,c0:c1]      # 大图按高度切开放，y 从底边算
        ims.append(a)
    if not ims: return None
    h=max(a.shape[0] for a in ims); w=max(a.shape[1] for a in ims); c2=np.zeros((h,w,4),np.uint8)
    for a in ims: k=a[...,3]>0; c2[h-a.shape[0]:,:a.shape[1]][k]=a[k]
    return c2,int(pos[0]),int(pos[1]),o.get("direction","left")
def draw(bg,fg,names,objs,box,sky=(8,8,18),scale=1.0,fn=None):
    """bg, fg: id arrays with y up; objs: [(x,y,name)]"""
    x0,y0,x1,y1=box; C=np.zeros(((y1-y0)*8,(x1-x0)*8,3),np.uint8); C[:]=sky; 
    solid=np.zeros(fg.shape,bool); 
    for i,n in enumerate(names):
        if n and mat(n) and mat(n).kind not in("platform","none"): solid|=fg==i
    layer(C,bg,names,box,.55,solid)
    for x,y,n in objs:
        if not(x0-120<x<x1+20 and y0-70<y<y1+20): continue
        o=obj(n)
        if o: a,ox,oy,_=o; blit(C,a,(x-x0)*8+ox,(y1-y)*8-oy-a.shape[0])
    layer(C,fg,names,box)
    im=Image.fromarray(C)
    if scale!=1: im=im.resize((int(im.width*scale),int(im.height*scale)),Image.BOX)
    if fn: im.save(fn)
    return im
def tiled(f):
    """load a Tiled map: bg, fg, names, objs"""
    import sys; sys.path.insert(0,"/tmp"); import mats,base64,zlib,struct
    j=json.load(open(f)); sets=sorted([(t["firstgid"],mats.ts(t["source"],os.path.dirname(f)) if "source" in t else t) for t in j["tilesets"]],key=lambda a:-a[0]); W,H=j["width"],j["height"]; names=[None]; ids={}
    @functools.lru_cache(None)
    def prop(g):
        for fgid,d in sets:
            if g>=fgid: return (d or {}).get("tileproperties",{}).get(str(g-fgid),{})
        return {}
    out={"back":np.zeros((H,W),np.uint16),"front":np.zeros((H,W),np.uint16)}; objs=[]
    for L in j["layers"]:
        if "data" in L:
            d=L["data"]
            if isinstance(d,str): b=base64.b64decode(d); b=zlib.decompress(b) if L.get("compression") else b; d=struct.unpack("<%dI"%(len(b)//4),b)
            k="back" if L["name"].startswith("back") else "front"
            for n,g in enumerate(d):
                g&=0x1fffffff
                if g:
                    m=prop(g).get("material")
                    if m and not m.startswith("metamaterial"):
                        if m not in ids: ids[m]=len(names); names.append(m)
                        out[k][H-1-n//W,n%W]=ids[m]
        else:
            for o in L.get("objects",[]):
                g=o.get("gid",0)&0x1fffffff
                if g and "object" in prop(g): objs.append((round(o["x"]/8),H-round(o["y"]/8),prop(g)["object"]))
    return out["back"],out["front"],names,objs
if __name__=="__main__":
    import sys,time
    f,fn=sys.argv[1:3]; t=time.time(); b,g,n,o=tiled(f); box=tuple(map(int,sys.argv[3].split(","))) if len(sys.argv)>3 else None
    if not box: ys,xs=np.nonzero(b|g); box=(max(0,xs.min()-2),max(0,ys.min()-2),xs.max()+3,ys.max()+3)
    print(b.shape,box,n[:40]); im=draw(b,g,n,o,box,scale=float(sys.argv[4]) if len(sys.argv)>4 else 1,fn=fn); print(im.size,round(time.time()-t,1))
