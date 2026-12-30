"""Grid maps -> Starbound image dungeons. y grows upwards; (0,0) is the bottom-left cell."""
import json, os
import numpy as np
from PIL import Image
PLACES={}   # world -> {unique id: [x,y]}, for the quest compass
class Map:
    def __init__(s,w,h):
        s.places={}
        s.w,s.h=w,h; s.mats=[None]; s.fg=np.zeros((h,w),np.uint16); s.bg=np.zeros((h,w),np.uint16)
        s.liq=np.zeros((h,w),np.uint8); s.liqs=[None]; s.ents={}; s.names={}; s.wires=[]; s.far=[]
    # --- tiles
    def mid(s,m):
        if m is None: return 0
        m=tuple(m) if isinstance(m,(list,tuple)) else (m,)
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def _clip(s,x0,y0,x1,y1): return max(0,x0),max(0,y0),min(s.w,x1),min(s.h,y1)
    def rect(s,x,y,w,h,m,layer="fg"):
        x0,y0,x1,y1=s._clip(int(x),int(y),int(x+w),int(y+h))
        if x1>x0 and y1>y0: getattr(s,layer)[y0:y1,x0:x1]=s.mid(m)
    def both(s,x,y,w,h,m,b=None): s.rect(x,y,w,h,m); s.rect(x,y,w,h,b or m,"bg")
    def air(s,x,y,w,h,bg="keep"):
        s.rect(x,y,w,h,None)
        if bg!="keep": s.rect(x,y,w,h,bg,"bg")
    def set(s,x,y,m,layer="fg"):
        x,y=int(x),int(y)
        if 0<=x<s.w and 0<=y<s.h: getattr(s,layer)[y,x]=s.mid(m)
    def mask(s,k,m,layer="fg"): getattr(s,layer)[k]=s.mid(m)
    def room(s,x,y,w,h,wall,back,t=1):
        """outer box with walls of thickness t and a back wall"""
        s.rect(x,y,w,h,wall); s.rect(x,y,w,h,back,"bg"); s.rect(x+t,y+t,w-2*t,h-2*t,None)
    def liquid(s,x,y,w,h,l):
        if l not in s.liqs: s.liqs.append(l)
        x0,y0,x1,y1=s._clip(x,y,x+w,y+h); s.liq[y0:y1,x0:x1]=s.liqs.index(l)
    def solid(s,x,y): return 0<=x<s.w and 0<=y<s.h and s.fg[int(y),int(x)]!=0
    def floor(s,x,y):
        """first free cell above ground at or below y"""
        y=int(y)
        while y>0 and not s.solid(x,y-1): y-=1
        while s.solid(x,y): y+=1
        return y
    # --- entities
    def ent(s,x,y,brush,name=None):
        s.ents.setdefault((int(x),int(y)),[]).append(brush)
        if name: s.names[name]=(int(x),int(y))
    def obj(s,x,y,name,d="left",label=None,**p):
        o={"direction":d}
        if p: o["parameters"]=p
        if "uniqueId" in p: s.places[p["uniqueId"]]=[x,y+1]
        s.ent(x,y,["object",name,o],label)
    def npc(s,x,y,species,typ,label=None,**p):
        b={"kind":"npc","species":species,"typeName":typ,"seed":p.pop("seed","stable")}
        if p: b["parameters"]=p
        if p.get("scriptConfig",{}).get("uid"): s.places[p["scriptConfig"]["uid"]]=[x,y]
        s.ent(x,y,["npc",b],label)
    def monster(s,x,y,typ,label=None,**p): s.ent(x,y,["npc",{"kind":"monster","typeName":typ,"seed":"stable","parameters":p}],label)
    def stage(s,x,y,typ,label=None,**p): s.ent(x,y,["stagehand",{"type":typ,"parameters":p}],label)
    def start(s,x,y): s.ent(x,y,["playerstart"],"start")
    def wire(s,g,pts):
        for (x,y) in pts: s.ent(x,y,["wire",{"group":g,"local":True}])
    # --- output
    def clear_far(s):
        """街后面的方块假楼只用来排布东西，存盘前拆掉，露出整幅远景（scenery.py、kit.py）。挂在上面的招牌和布景各留一块带边框的底板。"""
        if not s.far: return
        import anchors
        gone=np.zeros(s.bg.shape,bool)
        for y,x,free,c,_ in s.far: gone[y:y+free.shape[0],x:x+free.shape[1]]|=free&(s.bg[y:y+free.shape[0],x:x+free.shape[1]]==c)
        rib,dark=s.far[0][4]; s.bg[gone]=0; keep=0
        for (x,y),l in s.ents.items():
            for e in l:
                if e[0]!="object" or e[1].startswith("sfllight"): continue
                O=anchors.orient(e[1])
                if not O or not all("background" in o[0] for o in O): continue
                q=O[0][1]; X=[x+i for i,_ in q]; Y=[y+j for _,j in q]; b=(slice(max(0,min(Y)-1),max(Y)+2),slice(max(0,min(X)-1),max(X)+2)); g=gone[b]
                if not gone[slice(min(Y),max(Y)+1),slice(min(X),max(X)+1)].any(): continue
                edge=np.ones(g.shape,bool); edge[1:-1,1:-1]=False; z=s.bg[b]; free=g&(z==0); z[free&edge]=s.mid(rib); z[free&~edge]=s.mid(dark); keep+=1
        print("  far walls cleared",int(gone.sum()),"cells,",keep,"boards kept")
        if getattr(s,"sweep",0): import access; print("  specks at the seam",access.specks(s,s.sweep))
    def save(s,out,path,name,protected=True,extra=None):
        PLACES[name]=s.places; s.clear_far()
        d=out+path; os.makedirs(d,exist_ok=True)
        # one picture for everything: the engine walks through every picture several times, so four pictures load four times as long
        bg=s.bg
        if protected:    # nobody sees the back wall deep inside solid mass, and every painted cell costs loading time
            k=s.fg>0
            for i,m in enumerate(s.mats):
                if m and "latform" in m[0]: k&=s.fg!=i
            for ax in(0,1):
                q=k.copy()
                for r in(1,2,3): q&=np.roll(k,r,ax)&np.roll(k,-r,ax)
                k=q
            bg=np.where(k,0,s.bg)
        liq=s.liq if len(s.liqs)>1 else np.zeros_like(s.fg); key=bg.astype(np.int64)*4096+s.fg.astype(np.int64)*8+liq.astype(np.int64); ent=np.zeros((s.h,s.w),np.int64)
        for n,(x,y) in enumerate(s.ents): ent[y,x]=n+1
        key=key+(ent<<32); u,inv=np.unique(key,return_inverse=True); inv=inv.reshape(key.shape); E=list(s.ents.values()); tiles=[]; pal=np.zeros((len(u),4),np.uint8)
        for n,k in enumerate(u.tolist()):
            e,k=k>>32,k&0xffffffff; b,f,l=k//4096,(k%4096)//8,k%8; br=[]
            if b: br.append(["back",*s.mats[b]])
            if f: br.append(["front",*s.mats[f]])
            if l: br.append(["liquid",s.liqs[l]])
            if e: br+=E[e-1]
            c=[(n+1)&255,((n+1)>>8)&255,(n+1)>>16,255] if br else [255,0,255,255]; pal[n]=c; tiles.append({"value":c,"brush":br} if br else {"value":c,"comment":"empty"})
        Image.fromarray(pal[inv][::-1],"RGBA").save(d+"/"+name+".png"); files=[name+".png"]
        for q in("back","front","liquid","things"):
            if os.path.exists(d+"/%s_%s.png"%(name,q)): os.remove(d+"/%s_%s.png"%(name,q))
        ys,xs=np.nonzero(key); cc=len(xs); cx,cy=(int(xs.sum())//cc,int(ys.sum())//cc) if cc else (s.w//2,s.h//2)
        g={"metadata":{"name":name,"species":"generic","rules":[],"anchor":[name],"maxRadius":1000000,"maxParts":10,"protected":protected},
           "tiles":tiles,"parts":[{"name":name,"rules":[["maxSpawnCount",[1]]],"def":["image",files]}]}
        if extra: g["metadata"].update(extra)
        json.dump(g,open(d+"/"+name+".dungeon","w"),ensure_ascii=False)
        s.center=(cx,cy); return (0,s.h)  # base height = map height keeps world and map coordinates equal
    def preview(s,fn,scale=1,colors=None):
        rng=np.random.default_rng(3); pal=rng.integers(70,230,(len(s.mats),3)); pal[0]=(16,18,34)
        for i,m in enumerate(s.mats):
            if m and colors and m[0] in colors: pal[i]=colors[m[0]]
        img=(pal[s.bg]*.4).astype(np.uint8); k=s.fg>0; img[k]=pal[s.fg][k]
        img[(s.liq>0)&~k]=(40,90,200)
        for (x,y) in s.ents: img[y,x]=(255,255,0)
        im=Image.fromarray(img[::-1].astype("uint8")); 
        if scale!=1: im=im.resize((int(im.width*scale),int(im.height*scale)),Image.NEAREST if scale>1 else Image.BOX)
        im.save(fn)
