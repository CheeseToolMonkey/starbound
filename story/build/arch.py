"""Architecture on the cell grid: layered hulls, chamfered bays, collars, trusses, stairs. y grows upwards.
A style names the blocks: hull (bright shell), joint (collars), outer (dark plating behind the shell), wall / panel / rib (back wall), trim, plat, pipe, glass, lamp."""
import numpy as np, sys
from PIL import Image,ImageDraw
from maplib import Map
sys.path.insert(0,"/home/user/tools")
ARK=dict(hull="aurea_tile1",hull2="aurea_tile10",joint="exousia_tile19",joint2="exousia_tile10",outer="aurea_tile13",outer2="aurea_tile3",wall="aurea_tile16",panel="aurea_tile15",rib="exousia_tile15",trim="aurea_tile11",line="aurea_tile4",plat="arcana_platform_auricPlatform",pipe="orion_tile3",glass="slopedglasspanel",floor="aurea_tile10",lamp="arcana_aurea_light_2",dark="aurea_tile6",accent="aurea_tile12")
WRECK=dict(ARK,hull="aurea_tile1",hull2="slopedrustypanel",joint="exousia_tile17",joint2="exousia_tile10",outer="exousia_tile21",outer2="exousia_tile22",wall="aurea_tile13",panel="exousia_tile12",rib="exousia_tile17",trim="aurea_tile11",lamp="arcana_misc_machineryLight_1",dark="exousia_tile22",plat="arcana_platform_exoslatePlatform")
RING=dict(hull="exousia_tile17",hull2="exousia_tile16",joint="exousia_tile15",joint2="exousia_tile10",outer="exousia_tile22",outer2="exousia_tile18",wall="exousia_tile21",panel="exousia_tile8",rib="exousia_tile9",trim="exousia_tile3",line="exousia_tile23",plat="arcana_platform_exoslatePlatform",pipe="orion_tile3",glass="slopedglasspanel",floor="exousia_tile2",lamp="arcana_exousia_ship_light_1",dark="exousia_tile18",accent="exousia_tile20")
PRE=dict(hull="precursorsloped",hull2="precursordetail",joint="precursordetail",joint2="precursorpillar",outer="exousia_tile18",outer2="exousia_tile22",wall="precursorpanel",panel="precursorwall",rib="precursorpipe",trim="precursorfloor",line="precursorgirder",plat="arcana_platform_arkPlatform",pipe="precursorpipe",glass="precursorglasswall",floor="precursorfloor2",lamp="precursorlightstrip",dark="precursorwall",accent="slopedshinygold")
def polymask(m,pts):
    P=[(round(x),round(y)) for x,y in pts]; x0,x1=min(p[0] for p in P),max(p[0] for p in P)+1; y0,y1=min(p[1] for p in P),max(p[1] for p in P)+1
    k=np.zeros((m.h,m.w),bool); im=Image.new("L",(x1-x0,y1-y0)); ImageDraw.Draw(im).polygon([(x-x0,y-y0) for x,y in P],fill=1); return stamp(k,np.array(im)>0,x0,y0)
def stamp(k,a,x,y):
    """set the part of the small mask `a` that lies inside k"""
    H,W=k.shape; h,w=a.shape; X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1>X0 and Y1>Y0: k[Y0:Y1,X0:X1]=a[Y0-y:Y1-y,X0-x:X1-x]
    return k
def octa(m,x,y,w,h,c=0,ct=None,cb=None):
    """cells x..x+w-1, y..y+h-1 with cut corners; ct, cb = cuts at the top and at the bottom"""
    x,y,w,h=int(x),int(y),int(w),int(h); k=np.zeros((m.h,m.w),bool)
    if w<1 or h<1: return k
    ct=c if ct is None else ct; cb=c if cb is None else cb; Y,X=np.mgrid[0:h,0:w]; dx=np.minimum(X,w-1-X); return stamp(k,(dx+Y>=cb)&(dx+(h-1-Y)>=ct),x,y)
class Arch:
    def __init__(s,m,st): s.m=m; s.s=dict(st)
    def fill(s,k,mat,fg=True,bg=True):
        if fg: s.m.mask(k,mat)
        if bg: s.m.mask(k,mat,"bg")
    def oct(s,x,y,w,h,c,mat,fg=True,bg=True,**k): s.fill(octa(s.m,x,y,w,h,c,**k),mat,fg,bg)
    def poly(s,pts,mat,fg=True,bg=True): s.fill(polymask(s.m,pts),mat,fg,bg)
    def beam(s,x0,y0,x1,y1,t,mat,fg=False,bg=True):
        L=np.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/L*t/2,(x1-x0)/L*t/2; s.poly([(x0+nx,y0+ny),(x1+nx,y1+ny),(x1-nx,y1-ny),(x0-nx,y0-ny)],mat,fg,bg)
    def ring(s,cx,cy,r0,r1,mat,fg=False,bg=True,a=None):
        R=int(r1)+2; x0,y0=int(cx)-R,int(cy)-R; Y,X=np.mgrid[y0:y0+2*R,x0:x0+2*R]; d=np.hypot(X-cx,Y-cy); k=(d<r1)&(d>=r0)
        if a: t=np.degrees(np.arctan2(Y-cy,X-cx))%360; k&=(t>=a[0])&(t<=a[1]) if a[0]<=a[1] else (t>=a[0])|(t<=a[1])
        s.fill(stamp(np.zeros((s.m.h,s.m.w),bool),k,x0,y0),mat,fg,bg)
    def window(s,x,y,w,h,c=3,mat=None,bars=0,cross=False):
        """framed opening to the outside in the back wall"""
        S=s.s; s.oct(x-2,y-2,w+4,h+4,c+1,mat or S["rib"],fg=False); s.oct(x-1,y-1,w+2,h+2,c,S["dark"],fg=False); s.oct(x,y,w,h,c,S["glass"],fg=False)
        for i in range(1,bars+1): s.m.rect(x+round(w*i/(bars+1))-1,y,2,h,mat or S["rib"],"bg")
        if cross: s.beam(x,y,x+w,y+h,3,S["rib"]); s.beam(x,y+h,x+w,y,3,S["rib"])
    def collar(s,x,y,w=9,h=6,up=True):
        """clamp around the shell"""
        S=s.s; s.oct(x-w//2,y-h//2,w,h,2,S["joint"]); s.m.rect(x-1,y-h//2+1,3,h-2,S["joint2"]); s.m.rect(x-1,y-h//2+1,3,h-2,S["joint2"],"bg")
    def hall(s,x,y,w,h,t=4,c=4,pitch=16,bays="wpw",low=3,lamps=True,collars=True,shell=None,pipes=True,skirt=6):
        """room with free space x..x+w-1, y..y+h-1. bays: what stands between the ribs, repeated: w window, p panel, t truss window, n nothing"""
        S=s.s; m=s.m; hull=shell or S["hull"]
        if skirt:
            k=octa(m,x-t-2,y-t-skirt,w+2*t+4,h+2*t+2*skirt,c+4)&(m.bg==0)&(m.fg==0); s.fill(k,S["outer"],fg=False)
            k=octa(m,x-t-4,y-t-2,w+2*t+8,h+2*t+4,c+4)&(m.bg==0)&(m.fg==0); s.fill(k,S["outer2"],fg=False)
        s.oct(x-t,y-t,w+2*t,h+2*t,c+1,hull,cb=min(c+1,t+1)); s.oct(x-t+1,y-t+1,w+2*t-2,h+2*t-2,c,S["hull2"],cb=min(c,t)) if t>4 else None
        s.fill(octa(m,x,y,w,h,ct=c,cb=0),None,bg=False); s.fill(octa(m,x-1,y-1,w+2,h+2,ct=c,cb=0),S["wall"],fg=False)
        n=max(1,round(w/pitch)); p=w/n; xs=[round(x+i*p) for i in range(n+1)]
        m.rect(x,y,w,low,S["panel"],"bg"); m.rect(x,y+low,w,1,S["line"],"bg")
        if pipes: m.rect(x,y+h-2,w,1,S["pipe"],"bg"); m.rect(x,y+h-4,w,1,S["pipe"],"bg") if h>12 else None
        for i in range(n):
            a,b=xs[i]+3,xs[i+1]-3; k=bays[i%len(bays)]; ww=b-a-2; wh=h-low-9
            if k in"wt" and wh>=4 and ww>=5: s.window(a+1,y+low+4,ww,wh,min(4,ww//3,wh//3),cross=k=="t")
            elif k=="p" and h>9: s.oct(a+1,y+low+3,ww,h-low-8,3,S["panel"],fg=False); s.oct(a+3,y+low+5,ww-4,h-low-12,2,S["dark"],fg=False) if ww>8 and h-low-12>2 else None
        for i,q in enumerate(xs):
            if 0<i<n:
                m.rect(q-1,y,3,h,S["rib"],"bg"); s.poly([(q-5,y+h),(q+5,y+h),(q+1,y+h-5),(q-1,y+h-5)],S["rib"],fg=False); s.poly([(q-3,y),(q+3,y),(q+1,y+3),(q-1,y+3)],S["rib"],fg=False)
                if collars: s.collar(q,y+h+t//2,9,t+3); s.collar(q,y-t//2-1,9,t+1)
        m.rect(x,y-1,w,1,S["floor"])
        if lamps:
            for i in range(n):
                q=(xs[i]+xs[i+1])//2-1
                if not s.m.solid(q,y+h-1) and s.m.solid(q,y+h): m.obj(q,y+h-1,S["lamp"])
        return xs
    def door(s,x,y,w=8,h=7,frame=True):
        """opening through a wall, with a frame. x = left cell"""
        if frame: s.oct(x-1,y-2,w+2,h+5,2,s.s["joint"])
        s.m.air(x-3,y,w+6,h); s.m.rect(x-1,y,w+2,h,s.s["dark"],"bg"); s.m.rect(x-1,y-1,w+2,1,s.s["floor"])
    def slab(s,x,y,w,ends=True):
        """balcony: two cells of floor, walkable from below and from above"""
        s.m.rect(x,y,w,1,s.s["plat"]); s.m.rect(x,y-1,w,1,s.s["rib"],"bg")
        if ends:
            for q in range(x+3,x+w-3,12): s.beam(q,y-1,q+3,y-5,2,s.s["rib"])
    def stairs(s,x,y,n,d=1,run=2,mat=None):
        """flight of platforms: every step is one cell up and `run` cells along; x,y = first step, ends n cells higher"""
        for i in range(n):
            q=x+i*run*d-(run-1 if d<0 else 0); s.m.rect(q,y+i,run,1,mat or s.s["plat"]); s.m.rect(q,y+i-2,run,1,s.s["trim"],"bg")
        return x+n*run*d
    def tower(s,x,y,w,h,t=4,c=4,run=2,top=True,flight=None):
        """stairwell with switchback flights; free space x..x+w-1, y..y+h-1; returns landing heights"""
        s.hall(x,y,w,h,t=t,c=c,pitch=999,bays="n",lamps=False,collars=False,pipes=False)
        for q in range(y+8,y+h-6,14): s.window(x+w//2-3,q,6,6,2)
        n=(w-10)//run; q=y; d=1; L=[y]
        while q+1<y+h-6:
            k=min(n,y+h-6-q) if not flight else min(flight,n); s.stairs(x+4 if d>0 else x+w-5,q,k,d,run); q+=k
            s.m.rect(x if d<0 else x+4+k*run-1,q-1,5 if d<0 else w-3-k*run,1,s.s["plat"]); 
            if d<0: s.m.rect(x,q-1,max(4,x+w-5-k*run-x+1),1,s.s["plat"])
            L.append(q); d=-d
        return L
    def rubble(s,rng,x0,x1,y0,y1,n,mats,r=(1,4),fg=True,bg=True):
        for _ in range(n):
            x,y,q=int(rng.integers(x0,x1)),int(rng.integers(y0,y1)),int(rng.integers(*r)); s.oct(x,y,q*2+int(rng.integers(0,4)),q+1,1,mats[int(rng.integers(len(mats)))],fg,bg)
    def tear(s,rng,x,y0,y1,d=1,depth=8,bgextra=4):
        """rip the hull open along the column x: everything on the side d of the ragged line goes"""
        from wreck import noise
        a=noise(s.m.h,4,7,rng)[:,0]*depth+noise(s.m.h,4,2,rng)[:,0]*depth*.4
        for y in range(y0,y1):
            e=int(x+d*a[y])
            for lay,q in((s.m.fg,0),(s.m.bg,bgextra)):
                if d>0: lay[y,e+q:e+q+40]=np.where(np.arange(e+q,min(s.m.w,e+q+40))<x+60,0,lay[y,e+q:e+q+40])
                else: lay[y,max(0,e-q-40):max(0,e-q)]=0
