"""Pixel painter for bosses, machines and props: faceted plates, hue-shifted seven-step ramps, coloured outlines, inlaid light. No noise, no blur, no soft edges.
Shade steps: 0 outline .. 3 body .. 6 glint. Everything is drawn in whole pixels; symmetry repeats a shape before it is lit, so every copy catches the light on its own side."""
import math, numpy as np
from PIL import Image, ImageDraw
def hexc(h): return tuple(int(h[i:i+2],16) for i in(0,2,4))
def R(s): return [hexc(q) for q in s.split()]
RAMP={ # outline, deep, shadow, body, light, edge, glint
 "steel":R("14141f 242839 3a4258 59647c 8390a4 b4bfc9 eef2ee"),"iron":R("100f18 1c1c2b 2b2d40 42455a 626678 8b8f9a c4c6c4"),"gold":R("2a1420 54261f 8a4a24 c07f30 e6b34a f8dd80 fffbd8"),
 "brass":R("1f1320 3a2229 5e3a2f 87603e b48b52 d9ba78 f7ebbe"),"red":R("1f0a18 420f22 701a28 a32b2b cf4b35 ec8052 ffd19a"),"crimson":R("16060f 2c0a18 4c1020 751b28 a22c2f d1503f f49a72"),
 "bone":R("231a24 453540 6f5b5c 9c8a7c c4b69e e4dbc2 fffbee"),"stone":R("17171f 2b2d38 454955 666b74 8c9194 b3b6b0 dfdfd2"),"sand":R("2a1a1c 503530 7d5a44 a8835c cbab7c e6cfa2 fff3d2"),
 "teal":R("081420 0e2636 14414f 1e6670 339092 6cbfb4 c4f0de"),"prec":R("0b101c 151f33 22334b 335068 4e7688 7fa5aa c6ddd2"),"violet":R("140a24 28123f 451f63 6b358a 9859b2 c78bd6 f3cdf4"),
 "night":R("08070f 100f1d 1a1a2e 272941 3a3d58 565b78 8d93ab"),"leaf":R("0a1a18 10312a 1b4d35 307140 579748 95c055 dfe98c"),"moss":R("0f1a1a 1c2f2b 2f4a3a 4a6a48 71905a a2b878 dce0aa"),
 "flesh":R("2a0d1c 551a30 8a2d44 bd4c59 de7d78 f3b1a0 ffe6d2"),"cloth":R("190c18 341626 57222f 80343a a5514a c67c66 ecbb9a"),"ivory":R("29232e 4e4652 7d7480 aca3a4 d2cbc4 ece8dc ffffff"),
 "blue":R("0a0d24 131d45 1e3470 2f559e 4b84c4 82b8e0 d8f2fa"),"wood":R("1c0f16 361d20 57312a 7c4b36 a06b48 c49468 ebcb9c"),"copper":R("1c0e1a 3c1a22 692e2a 9a4d34 c67747 e6ab72 ffe5bc"),"black":R("050409 0b0a13 12111d 1b1b2b 28293d 3d4058 666b88")}
GLOW={"gold":R("a8621c f0b43c ffe48a ffffe6"),"cyan":R("17697c 35c0cc 9af2ea f4ffff"),"red":R("8c1a24 f0402e ff9a5c fff0d0"),"violet":R("5a2390 a650e6 dc9cff fff0ff"),"green":R("1d6a34 56c84a b8f27a fbffe0"),
 "fire":R("a33014 f4781e ffc64a fffbd0"),"white":R("7c86a8 c0cce4 eef4ff ffffff"),"blue":R("1c3f9c 3c86ee 96ccff f4fcff"),"pink":R("8a2058 e44a92 ff9cc4 fff0f8")}
L=np.array((-.5,-.866))
def rot(p,a,c=(0,0)): s,k=math.sin(a),math.cos(a); return [(c[0]+(x-c[0])*k-(y-c[1])*s,c[1]+(x-c[0])*s+(y-c[1])*k) for x,y in p]
def ngon(cx,cy,r,n=20,a=0,ry=None): return [(cx+r*math.cos(a+i*2*math.pi/n),cy+(ry or r)*math.sin(a+i*2*math.pi/n)) for i in range(n)]
def spline(P,n=10):
    P=[np.array(p,float) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
class Pix:
    def __init__(s,w,h,sym=None):
        """sym: None | 'x' (left-right mirror) | n (n-fold turn around the centre)"""
        s.w,s.h=w,h; s.c=np.zeros((h,w,4),np.uint8); s.l=np.zeros((h,w,4),np.uint8); s.sym=sym; s.cx,s.cy=w/2,h/2
    def copies(s,P,sym="_"):
        q=s.sym if sym=="_" else sym
        if q is None: return [P]
        if q=="x": return [[(s.w-1-x,y) for x,y in P],P]
        return [rot(P,i*2*math.pi/q,(s.cx-.5,s.cy-.5)) for i in range(q)]
    def mask(s,P):
        im=Image.new("L",(s.w,s.h)); ImageDraw.Draw(im).polygon([(round(x),round(y)) for x,y in P],fill=1); return np.array(im)>0
    # ---- solid shapes
    def poly(s,P,mat,bevel=3,base=3,sym="_",line=True,flat=False,grad=0,split=0):
        """faceted plate: every rim band is lit by the direction its own edge faces"""
        q=s.sym if sym=="_" else sym
        if q=="x" and not split:      # a half that ends on the middle line becomes one whole plate
            c=[abs(x-s.cx)<=1.6 for x,_ in P]; n=len(P)
            for i in range(n):
                if c[i-1] and c[i]: H=P[i:]+P[:i]; P=H+[(s.w-1-x,y) for x,y in H[::-1]]; sym=None; break
        for Q in s.copies(P,sym): s._poly(Q,mat,bevel,base,line,flat,grad,split)
    def _poly(s,P,mat,bevel,base,line,flat,grad,split=0):
        k=s.mask(P)
        if not k.any(): return
        ys,xs=np.nonzero(k); A=np.array(P,float); B=np.roll(A,-1,0); keep=np.hypot(*(B-A).T)>.01; A,B=A[keep],B[keep]; D=B-A; ln=np.hypot(D[:,0],D[:,1]); area=(A[:,0]*B[:,1]-B[:,0]*A[:,1]).sum()
        N=np.stack([D[:,1],-D[:,0]],1)/ln[:,None]*(1 if area>0 else -1); p=np.stack([xs,ys],1).astype(float)
        t=np.clip(((p[:,None]-A)*D).sum(2)/ln**2,0,1); d=np.hypot(*np.moveaxis(p[:,None]-(A+t[...,None]*D),2,0)); i=d.argmin(1); dm=d[np.arange(len(i)),i]; lam=(N@L)[i]
        v=np.full(len(i),float(base))
        if grad: v+=np.where((ys-ys.min())/max(1,np.ptp(ys))<.45,grad,0)
        if split: v+=np.where(xs+(ys-ys.mean())*.2<xs.mean(),split,0)     # a ridge down the middle: one side lit, the other not
        if not flat:
            e=dm<bevel; v[e]=base+np.where(lam[e]>.62,2,np.where(lam[e]>.12,1,np.where(lam[e]>-.45,-1,-2))); g=(dm<1.2)&(lam>.5)&(bevel>1); v[g]=base+2.2
        a=np.array(RAMP[mat]); v=np.clip(np.round(v),1,6).astype(int); s.c[ys,xs,:3]=a[v]; s.c[ys,xs,3]=255; s.l[ys,xs]=0
        if line: q=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1)); s.c[q,:3]=a[0]
    def box(s,x,y,w,h,mat,c=0,**k): c=min(c,w//2,h//2); w-=1; h-=1; s.poly([(x+c,y),(x+w-c,y),(x+w,y+c),(x+w,y+h-c),(x+w-c,y+h),(x+c,y+h),(x,y+h-c),(x,y+c)] if c else [(x,y),(x+w,y),(x+w,y+h),(x,y+h)],mat,**k)
    def ball(s,x,y,r,mat,ry=None,sym="_"):
        """sphere in clean bands of colour"""
        for (cx,cy),*_ in s.copies([(x,y)],sym):
            Y,X=np.mgrid[0:s.h,0:s.w]; u,v=(X-cx)/r,(Y-cy)/(ry or r); d=u*u+v*v; k=d<=1.02
            q=(-u*.5-v*.75+np.sqrt(np.clip(1-d,0,1))*.55); i=np.digitize(q,[-.42,-.02,.36,.68,.93])+1; a=np.array(RAMP[mat]); s.c[k,:3]=a[i[k]]; s.c[k,3]=255; s.l[k]=0
            e=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1)); s.c[e,:3]=a[0]
    def limb(s,P,W,mat,sym="_",n=10,base=3,rings=0,ring=None):
        """horn, tail, cable, vine, sleeve: a curve with changing width, lit across its section"""
        for Q in s.copies(P,sym):
            far=max(math.dist(a,b) for a,b in zip(Q,Q[1:])); k_=n if rings else max(n,int(far/1.4)); C=np.array(spline(Q,k_) if len(Q)>2 else [np.array(Q[0])*(1-t)+np.array(Q[1])*t for t in np.linspace(0,1,k_*2)],float); w=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,len(W)),W); T=np.gradient(C,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); N[N@L<0]*=-1
            Y,X=np.mgrid[0:s.h,0:s.w]; m=w.max()+2; x0,x1=int(max(0,C[:,0].min()-m)),int(min(s.w,C[:,0].max()+m+1)); y0,y1=int(max(0,C[:,1].min()-m)),int(min(s.h,C[:,1].max()+m+1))
            if x1<=x0 or y1<=y0: continue
            p=np.stack([X[y0:y1,x0:x1],Y[y0:y1,x0:x1]],-1).reshape(-1,1,2).astype(float); d=np.hypot(*np.moveaxis(p-C,2,0)); r=d/np.maximum(w,.6); i=r.argmin(1); j=np.arange(len(i)); k=r[j,i]<=1; side=((p[:,0]-C[i])*N[i]).sum(1)/np.maximum(w[i],.6)
            v=base+np.select([side>.62,side>.12,side>-.42],[2,1,0],-1).astype(float)
            if rings: v-=((i//rings)%2)*1.0
            a=np.array(RAMP[mat]); v=np.clip(v,1,6).astype(int); K=k.reshape(y1-y0,x1-x0); V=v.reshape(K.shape); c=s.c[y0:y1,x0:x1]; c[K,:3]=a[V[K]]; c[K,3]=255; s.l[y0:y1,x0:x1][K]=0
            F=np.pad(K,1); e=K&~(F[:-2,1:-1]&F[2:,1:-1]&F[1:-1,:-2]&F[1:-1,2:]); c[e,:3]=a[0]
    # ---- lines and light
    def _pts(s,P):
        im=Image.new("L",(s.w,s.h)); d=ImageDraw.Draw(im)
        if len(P)==1: d.point([(round(P[0][0]),round(P[0][1]))],fill=1)
        else: d.line([(round(x),round(y)) for x,y in P],fill=1)
        return np.array(im)>0
    def line(s,P,mat,v=5,sym="_",on=True):
        """one-pixel line in a shade of the ramp; on = only over what is already painted"""
        for Q in s.copies(P,sym): k=s._pts(Q); k&=(s.c[...,3]>0) if on else True; s.c[k,:3]=RAMP[mat][v]; s.c[k,3]=255; s.l[k]=0
    def groove(s,P,mat,sym="_"):
        s.line([(x,y+1) for x,y in P],mat,4,sym); s.line(P,mat,1,sym)
    def glow(s,P,col,w=1,sym="_",halo=True,on=True):
        """inlaid light: bright core, coloured rim, dark bed"""
        for Q in s.copies(P,sym):
            g=GLOW[col]; k=s._pts(Q)
            for _ in range(w-1): k|=np.roll(k,1,0)|np.roll(k,1,1)
            solid=(s.c[...,3]>0) if on else np.ones_like(k); d=k|np.roll(k,1,0)|np.roll(k,-1,0)|np.roll(k,1,1)|np.roll(k,-1,1)
            if halo: q=d&~k&solid&(s.l[...,3]==0); s.c[q,:3]=g[0]; 
            q=k&solid; s.c[q]=s.l[q]=(*g[2],255)
            if len(Q)>1:
                m=np.array(Q,float); c=m.mean(0); e=np.hypot(*(m-c).T).max(); Y,X=np.nonzero(q); f=np.hypot(X-c[0],Y-c[1])<e*.45; s.c[Y[f],X[f]]=s.l[Y[f],X[f]]=(*g[3],255); f=np.hypot(X-c[0],Y-c[1])>e*.8; s.c[Y[f],X[f]]=s.l[Y[f],X[f]]=(*g[1],255)
    def gem(s,P,col,sym="_",rim=None):
        """cut stone that shines: dark rim, two facets, white heart"""
        for Q in s.copies(P,sym):
            g=GLOW[col]; k=s.mask(Q)
            if not k.any(): continue
            if rim: d=k|np.roll(k,1,0)|np.roll(k,-1,0)|np.roll(k,1,1)|np.roll(k,-1,1); s.c[d,:3]=RAMP[rim][0]; s.c[d,3]=255
            ys,xs=np.nonzero(k); cx,cy=xs.mean(),ys.mean(); r=np.maximum(1,np.array([np.ptp(xs)+1,np.ptp(ys)+1])/2); u,v=(xs-cx)/r[0],(ys-cy)/r[1]; t=np.abs(u)+np.abs(v) if len(Q)<=6 else np.hypot(u,v)
            i=np.where(t<.36,3,np.where((u*.5+v*.86<-.1)&(t<.86),2,np.where(t<.62,2,np.where(t<1.02,1,0)))); s.c[ys,xs,:3]=s.l[ys,xs,:3]=np.array(g)[i]; s.c[ys,xs,3]=s.l[ys,xs,3]=255
    def rivets(s,P,mat,sym="_"):
        for p in P: s.line([p],mat,5,sym); s.line([(p[0]+1,p[1]+1)],mat,1,sym)
    def stamp(s,q,x,y,flip=False):
        """paste another painting"""
        c,l=(q.c[:,::-1],q.l[:,::-1]) if flip else (q.c,q.l); h,w=c.shape[:2]; x,y=int(x),int(y); a,b=max(0,-x),max(0,-y); c,l=c[b:,a:],l[b:,a:]; x,y=max(x,0),max(y,0); h,w=min(c.shape[0],s.h-y),min(c.shape[1],s.w-x); c,l=c[:h,:w],l[:h,:w]; k=c[...,3]>0; s.c[y:y+h,x:x+w][k]=c[k]; s.l[y:y+h,x:x+w][k]=l[k]
    def cut(s,P,sym="_"):
        for Q in s.copies(P,sym): k=s.mask(Q); s.c[k]=0; s.l[k]=0
    def rim(s,mat):
        """closes the silhouette with the darkest colour of a ramp, one pixel outside"""
        k=s.c[...,3]>0; F=np.pad(k,1); d=(F[:-2,1:-1]|F[2:,1:-1]|F[1:-1,:-2]|F[1:-1,2:])&~k; s.c[d,:3]=RAMP[mat][0]; s.c[d,3]=255; return s
    def im(s): return Image.fromarray(s.c)
    def lit(s): return Image.fromarray(s.l)
def pulse(s,n=4,depth=.35):
    """frames whose light swells and sinks: (body, light) pairs"""
    o=[]
    for i in range(n):
        f=1-depth*(.5-.5*math.cos(2*math.pi*i/n)); l=s.l.copy(); l[...,:3]=(l[...,:3]*f).astype(np.uint8); c=s.c.copy(); k=l[...,3]>0; c[k]=l[k]; o.append((Image.fromarray(c),Image.fromarray(l)))
    return o
def sheet(L,bg=(66,72,88),k=4,cols=6,p="/tmp/pix.png"):
    """contact sheet to look at"""
    x=y=6; m=0; W=1500; P=[]
    for i in L:
        q=i.resize((i.width*k,i.height*k),0)
        if x+q.width>W-6: x=6; y+=m+8; m=0
        P.append((q,x,y)); x+=q.width+8; m=max(m,q.height)
    S=Image.new("RGBA",(W,y+m+6),(*bg,255)); [S.alpha_composite(q,(a,b)) for q,a,b in P if a+q.width<=W]; S.save(p)
