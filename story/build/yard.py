"""Paints ships from scratch: stacked armour plates with bevels -> height map -> light -> small palette. 8 px = 1 block, bow to the right."""
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
def ramp(base,n=9,cool=(18,22,44)):
    """dark cool shadow -> base -> warm light"""
    b=np.array(base,float); c=np.array(cool,float); out=[]
    for i in range(n):
        t=i/(n-1)
        out.append(c+(b-c)*(t/.62)**1.15 if t<.62 else b+(np.array([255,250,238])-b)*((t-.62)/.38)*.72)
    return np.array(out).clip(0,255)
class Ship:
    def __init__(s,w,h,mats,seed=1):
        """w, h in px; mats: name -> base colour"""
        s.w,s.h=w,h; s.oy=0; s.rng=np.random.default_rng(seed); s.z=np.full((h,w),-1e3); s.m=np.zeros((h,w),np.uint8); s.names=list(mats); s.ramps=[ramp(c) for c in mats.values()]
        s.lit=np.zeros((h,w,4),np.uint8); s.groove=np.zeros((h,w)); s.tone=np.zeros((h,w))
    def mask(s,pts):
        im=Image.new("L",(s.w,s.h)); ImageDraw.Draw(im).polygon([(round(x),round(y+s.oy)) for x,y in pts],fill=1); return np.array(im)>0
    def plate(s,pts,z,mat,bevel=5,h=5,seams=None,tone=0,cut=False):
        """a slab at height z whose rim falls off over `bevel` px; pts = polygon or mask. cut = carve into what is there. Works inside its bounding box only."""
        if isinstance(pts,np.ndarray):
            r,c=np.nonzero(pts.any(1))[0],np.nonzero(pts.any(0))[0]
            if not len(r): return
            y0,y1,x0,x1=r[0],r[-1]+1,c[0],c[-1]+1; k=pts[y0:y1,x0:x1]
        else:
            P=[(round(x),round(y+s.oy)) for x,y in pts]; xs,ys=zip(*P); x0,x1=max(0,min(xs)),min(s.w,max(xs)+1); y0,y1=max(0,min(ys)),min(s.h,max(ys)+1)
            if x1<=x0 or y1<=y0: return
            im=Image.new("L",(x1-x0,y1-y0)); ImageDraw.Draw(im).polygon([(x-x0,y-y0) for x,y in P],fill=1); k=np.array(im)>0
        W=(slice(y0,y1),slice(x0,x1)); d=edt(np.pad(k,1))[1:-1,1:-1]; t=np.clip(d/max(bevel,1),0,1); H=z-h*(1-t)**1.6
        top=k if cut else k&(H>=s.z[W])
        if not top.any(): return
        s.z[W][top]=H[top]; s.m[W][top]=s.names.index(mat); s.tone[W][top]=tone; s.groove[W][top]=0; s.lit[W][top]=0
        if seams: f=np.zeros((s.h,s.w),bool); f[W]=top; s.seams(f,(x0,y0,x1,y1),*seams)
    def rect(s,x,y,w,t,z,mat,c=0,**k):
        c=min(c,w/2,t/2); return s.plate([(x+c,y),(x+w-c-1,y),(x+w-1,y+c),(x+w-1,y+t-c-1),(x+w-c-1,y+t-1),(x+c,y+t-1),(x,y+t-c-1),(x,y+c)],z,mat,**k)
    def seams(s,k,box,cw,ch,jit=.5):
        """armour panel grid with staggered joints and slightly different panel tones"""
        bx0,y,bx1,y1=box
        while y<y1:
            r=int(ch*(1+s.rng.uniform(-.3,.3)*jit)); x=bx0-int(s.rng.integers(0,cw)); s._line(k,slice(y,y+1),slice(bx0,bx1),.8)
            while x<bx1:
                w=int(cw*(1+s.rng.uniform(-.5,.7)*jit)); a=slice(max(y,0),y+r); b=slice(max(x,0),max(x+w,0)); q=k[a,b]; s.tone[a,b][q]+=s.rng.choice([-.05,-.025,0,0,.02,.04]); s._line(k,a,slice(max(x,0),max(x+1,0)),.7)
                if w>14 and r>9 and s.rng.random()<.22: s.detail(k,x+3,y+3,w-6,r-6)
                x+=w
            y+=r
    def _line(s,k,a,b,v): q=k[a,b]; s.groove[a,b][q]=np.maximum(s.groove[a,b][q],v)
    def detail(s,k,x,y,w,h):
        x,y=max(x,0),max(y,0); t=s.rng.integers(0,4)
        if t==0:      # vent
            for j in range(y,y+h,3): s._line(k,slice(j,j+1),slice(x,x+w),1)
        elif t==1:    # rivets
            for i in range(x,x+w,4):
                for j in(y,y+h-1):
                    if j<s.h and i<s.w and k[j,i]: s.tone[j,i]+=.16
        elif t==2:    # inset hatch
            a,b=slice(y,y+min(h,8)),slice(x,x+min(w,10)); q=k[a,b]; s.tone[a,b][q]-=.09; s._line(k,slice(y,y+1),b,.9); s._line(k,a,slice(x,x+1),.9)
        else: s._line(k,slice(y,y+h),slice(x+w//2,x+w//2+1),1)
    def pipes(s,x0,x1,y,n,z,mat,gap=5,r=2):
        for i in range(n):
            s.rect(x0,y+i*gap,x1-x0,r*2,z,mat,bevel=r,h=r*2)
            for x in range(int(x0)+int(s.rng.integers(6,18)),int(x1)-6,int(s.rng.integers(18,34))): s.rect(x,y+i*gap-1,4,r*2+2,z+2,mat,bevel=2,h=2)
    def greeble(s,k,z,mat,n,size=(4,16),hz=(2,6)):
        """machinery scattered over mask k"""
        ys,xs=np.nonzero(k)
        for _ in range(n):
            i=int(s.rng.integers(len(ys))); w,h=int(s.rng.integers(*size)),int(s.rng.integers(3,max(4,size[1]//2))); x,y=xs[i]-w//2,ys[i]-h//2-s.oy; s.rect(x,y,w,h,z+s.rng.uniform(*hz),mat,bevel=1.5,h=2.5,tone=float(s.rng.uniform(-.06,.05)))
    def windows(s,x0,x1,y,col=(255,222,150),step=5,w=2,h=2,on=.8,rows=1,gap=5):
        for r in range(rows):
            for x in range(int(x0),int(x1),step):
                yy=int(y+s.oy+r*gap)
                if 0<=yy<s.h-h and 0<=x<s.w-w and s.z[yy:yy+h,x:x+w].min()>-900:
                    s.tone[yy:yy+h,x:x+w]-=.35
                    if s.rng.random()<on: s.lit[yy:yy+h,x:x+w]=(*col,255)
    def light(s,k,col): s.lit[k if isinstance(k,np.ndarray) else s.mask(k)]=(*col,255)
    def bar(s,x,y,w,h,col): y+=s.oy; s.lit[int(y):int(y+h),int(x):int(x+w)]=(*col,255)
    def turret(s,x,y,sz,z,mat,barrel=1,up=True,guns=2):
        """fixed gun house seen from the side"""
        d=-1 if up else 1; a=[(x-sz,y),(x+sz,y),(x+sz*.75,y+d*sz*.75),(x+sz*.1,y+d*sz),(x-sz*.7,y+d*sz*.85)]
        for g in range(guns): s.rect(x+sz*.5 if barrel>0 else x-sz*2.4,y+d*sz*(.42+.28*g)-1.5,sz*1.9,3,z-1,mat,bevel=1.5,h=2)
        s.plate(a,z+3,mat,bevel=3,h=4)
    def engine(s,x,y,r,z,mat,col=(90,200,255),L=None):
        """nozzle pointing left"""
        L=L or r*1.3; s.plate([(x-L*.45,y-r*1.05),(x+L,y-r*.72),(x+L,y+r*.72),(x-L*.45,y+r*1.05)],z,mat,bevel=max(3,r*.45),h=r*.5,seams=(9,99))
        s.rect(x-L*.5,y-r*1.12,max(4,r*.35),r*2.24,z+3,mat,bevel=2,h=3); s.light(s.mask([(x-L*.62,y-r*.86),(x-L*.45,y-r*.86),(x-L*.45,y+r*.86),(x-L*.62,y+r*.86)]),col)
    def render(s,outline=(12,13,20),light=(-.42,-.78,.55)):
        k=s.z>-900; z=np.where(k,s.z,np.where(k,0,s.z[k].min()-6)); zz=gf(z,.55); gy,gx=np.gradient(zz); L=np.array(light)/np.linalg.norm(light)
        n=np.dstack([-gx,-gy,np.full_like(gx,1.0)]); n/=np.linalg.norm(n,axis=2,keepdims=True); lam=(n*L).sum(2)
        ao=np.clip((gf(z,5)-z)/22,-.12,.34); H=np.linspace(.05,-.13,s.h)[:,None]
        # cast shadow from higher plates to the lower right
        sh=np.zeros_like(z)
        for i in range(1,9): q=np.roll(np.roll(zz,i,0),i//2,1)-i*1.1; sh=np.maximum(sh,np.clip(q-zz,0,4)/4)
        v=.30+.52*lam+H-ao-.16*sh+s.tone-.17*s.groove
        n=s.ramps[0].shape[0]; bay=np.array([[0,2],[3,1]])/4-.375; v=v*(n-1)+np.tile(bay,(s.h//2+1,s.w//2+1))[:s.h,:s.w]*.55; idx=np.clip(np.round(v),0,n-1).astype(int)
        R=np.array(s.ramps); o=np.zeros((s.h,s.w,4),np.uint8); o[...,:3]=R[s.m,idx]; o[...,3]=k*255
        edge=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1)); o[edge,:3]=outline
        l=s.lit.copy(); l[~k]=0; gl=np.dstack([gf(l[...,i].astype(float)*(l[...,3]>0),2.2) for i in range(3)]); o[...,:3]=np.where(k[...,None],np.clip(o[...,:3]+gl*.55,0,255),o[...,:3]).astype(np.uint8)
        q=l[...,3]>0; o[q]=l[q]; return Image.fromarray(o),Image.fromarray(l)
