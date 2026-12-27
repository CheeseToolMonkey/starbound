"""Weapon effects, painted from noise fields: explosions, shock rings, bolts, beams, lightning, muzzle flashes."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, map_coordinates
FIRE=[(38,30,44),(92,44,48),(176,58,34),(238,112,38),(255,190,84),(255,240,196),(255,255,255)]
BLUE=[(22,26,58),(30,52,120),(40,104,206),(74,180,248),(150,230,255),(222,250,255),(255,255,255)]
GOLD=[(48,34,30),(110,66,34),(196,120,40),(246,184,66),(255,226,130),(255,248,214),(255,255,255)]
VIOL=[(30,18,54),(70,30,120),(132,54,206),(190,96,255),(224,160,255),(246,220,255),(255,255,255)]
RED=[(40,14,24),(104,20,30),(186,34,34),(248,74,50),(255,140,96),(255,214,180),(255,255,255)]
def noise(shape,cell,rng):
    h,w=shape; g=rng.random((h//cell+3,w//cell+3)); y,x=np.mgrid[0:h,0:w]/cell; return map_coordinates(g,[y+.5,x+.5],order=1,mode="wrap")
def fbm(shape,cell,rng,o=4): return sum(noise(shape,max(2,cell>>i),rng)*.5**i for i in range(o))/sum(.5**i for i in range(o))
def paint(v,a,pal):
    """v 0..1 heat, a 0..1 cover -> hard-edged pixel shades with ordered dither"""
    h,w=v.shape; b=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47); d=np.tile(b,(h//4+1,w//4+1))[:h,:w]
    i=np.clip(np.round(np.clip(v,0,1)*(len(pal)-1)+d*.7),0,len(pal)-1).astype(int); o=np.zeros((h,w,4),np.uint8); o[...,:3]=np.array(pal)[i]; o[...,3]=np.where(a+d*.25>.5,255,np.where(a+d*.5>.3,120,0)); return o
def strip(fr): return Image.fromarray(np.concatenate(fr,1))
def boom(size,n,pal,seed=1,ring=True,sparks=26,smoke=True):
    rng=np.random.default_rng(seed); c=size/2; y,x=np.mgrid[0:size,0:size]; dx,dy=x-c+.5,y-c+.5; r=np.hypot(dx,dy)/c; th=np.arctan2(dy,dx); f1=fbm((size,size),size//5,rng); f2=fbm((size,size),size//9,rng); fr=[]; S=[(rng.uniform(0,2*np.pi),rng.uniform(.55,1),rng.uniform(1,2.6)) for _ in range(sparks)]
    for i in range(n):
        t=(i+.35)/n; g=1-(1-t)**2.6; rad=.12+.62*g; e=r/rad+(f1-.5)*1.5*(.4+t)+(f2-.5)*.9; heat=np.clip(1.25-e*.75-t*1.15+(f2-.5)*.5,0,1)
        hole=np.clip((t-.42)*2.6,0,1)*(1.15-r/rad*.4)+(f2-.5)*1.2*t; a=np.clip(1.35-e,0,1)*(1 if smoke or t<.5 else 1-t); a=np.where(hole>.62,0,a*(1-np.clip((t-.72)/.28,0,1)*.9)); o=paint(heat,np.clip(a*1.6,0,1),pal)
        if ring and t<.72:
            R=.1+.88*(1-(1-t)**2); w=.055*(1-t)+.012; k=np.abs(r-R)<w; q=paint(np.where(k,1-t*.9,0),k*(1-t*.6),pal); m=q[...,3]>0; o[m]=q[m]
        for a0,sp,sz in S:
            d=sp*(1-(1-t)**2)*.97; X,Y=int(c+np.cos(a0)*d*c),int(c+np.sin(a0)*d*c); z=max(1,min(4,int(sz*(1-t)*1.6*size/128)))
            if t<.85: o[max(0,Y-z):Y+z,max(0,X-z):X+z]=(*pal[-1-int(t*3)],255)
        if i==0: k=r<.3+f1*.1; o[k]=(255,255,255,255)
        fr.append(o)
    return strip(fr)
def ringfx(size,n,pal,seed=3):
    """implosion, flash, double shock ring"""
    rng=np.random.default_rng(seed); c=size/2; y,x=np.mgrid[0:size,0:size]; r=np.hypot(x-c+.5,y-c+.5)/c; th=np.arctan2(y-c,x-c); f=fbm((size,size),size//7,rng); fr=[]
    for i in range(n):
        t=i/(n-1); o=np.zeros((size,size,4),np.uint8)
        if t<.3: q=t/.3; k=np.abs(r-(.8-.72*q)-(f-.5)*.12); v=np.clip(1-k/.1,0,1); o=paint(v,v,pal); core=r<.05+.1*q; o[core]=(255,255,255,255)
        else:
            q=(t-.3)/.7; g=1-(1-q)**2.4; v=np.clip(1.5-r/(.08+.5*g)+(f-.5)*1.3-q*1.1,0,1); o=paint(v,np.clip(v*2.4,0,1),pal)
            for R,w in((.14+.84*g,.05),(.1+.55*g,.03)):
                k=np.clip(1-np.abs(r-R+(f-.5)*.04)/(w*(1.15-q)),0,1); p=paint(np.clip(k*(1.2-q*.8),0,1),k*(1.2-q),pal); m=p[...,3]>0; o[m]=p[m]
            sp=(np.abs(((th*6/np.pi+f*.6)%1)-.5)<.05*(1-q))&(r<.95*g)&(r>.2*g); o[sp]=(*pal[-2],255)
        fr.append(o)
    return strip(fr)
def bolt(w,h,pal,n=4,seed=1,head=.7,wob=.25):
    """energy bolt flying right, with a streaming tail"""
    rng=np.random.default_rng(seed); fr=[]; y,x=np.mgrid[0:h,0:w]; X=x/w; Y=(y-(h-1)/2)/(h/2)
    for i in range(n):
        f=fbm((h,w*2),max(4,h//2),rng)[:,i*w//n:i*w//n+w]; body=np.where(X<head,(X/head)**1.3,np.sqrt(np.clip(1-((X-head)/(1-head))**2,0,1))); v=body*.9-np.abs(Y)*(.9 if True else 0)+(f-.5)*wob*(1.3-X); fr.append(paint(np.clip(v*1.45,0,1),np.clip(v*3.4,0,1),pal))
    return strip(fr)
def beam(w,h,pal,n=4,seed=2):
    """tileable beam body, n frames"""
    fr=[]; y,x=np.mgrid[0:h,0:w]; Y=np.abs(y-(h-1)/2)/(h/2)
    for i in range(n):
        p=2*np.pi*(x/w); a=.10*np.sin(p*2+i*2*np.pi/n)+.07*np.sin(p*5-i*4*np.pi/n)+.05*np.sin(p*9+i*6*np.pi/n); s1=np.abs((y-(h-1)/2)/(h/2)-.62*np.sin(p*2+i*2*np.pi/n))<.09; s2=np.abs((y-(h-1)/2)/(h/2)+.62*np.sin(p*2+i*2*np.pi/n+1))<.07; v=np.clip(1.12-Y*(1.5+a*3),0,1); v=np.maximum(v,(s1|s2)*.62); fr.append(paint(v,np.clip(v*2.2,0,1),pal))
    return strip(fr)
def arc(w,h,pal,n=4,seed=7):
    """lightning from the left end to the right end"""
    rng=np.random.default_rng(seed); fr=[]
    for i in range(n):
        d=np.full((h,w),99.); y=np.arange(h)[:,None]; P=np.zeros(w)
        def line(a,b,ya,yb,j,s):
            xs=np.arange(a,b); k=max(2,(b-a)//9); K=np.linspace(0,1,k+1); v=np.interp(np.linspace(0,1,len(xs)),K,np.r_[0,rng.uniform(-1,1,k-1)*j,0]); q=ya+(yb-ya)*np.linspace(0,1,len(xs))+v; D=np.abs(y-q[None]); slope=np.abs(np.gradient(q))[None] if len(q)>1 else 0; d[:,a:b]=np.minimum(d[:,a:b],D/np.sqrt(1+slope**2)*s); return q
        m=line(0,w,h/2,h/2,h*.36,1)
        for _ in range(4): a=int(rng.integers(w//8,w*3//4)); b=min(w-1,a+int(rng.integers(w//9,w//4))); line(a,b,m[a],np.clip(m[a]+rng.uniform(-h*.4,h*.4),2,h-3),h*.1,1.9)
        v=np.clip(1.15-d/(h*.09),0,1); fr.append(paint(v,np.clip(v*2,0,1),pal))
    return strip(fr)
def flash(w,h,pal,n=4,seed=5):
    rng=np.random.default_rng(seed); y,x=np.mgrid[0:h,0:w]; X=x/w; Y=(y-(h-1)/2)/(h/2); fr=[]
    for i in range(n):
        t=i/n; f=fbm((h,w),h//4,rng); L=.45+.5*np.sin(np.pi*min(1,t+.3)); v=(1-t)*1.35-np.abs(Y)*(1.1+X*2.6)-X/L*.75+(f-.5)*.7; st=np.maximum(np.clip(1-np.abs(Y)*14,0,1)*np.clip(1-X/.95,0,1),np.clip(1-np.abs(np.abs(Y)-X*.8)*9,0,1)*np.clip(1-X/.6,0,1))*(1-t); v=np.maximum(v,st); fr.append(paint(np.clip(v,0,1),np.clip(v*2.4,0,1),pal))
    return strip(fr)
def glowball(s,pal,n=4,seed=9):
    rng=np.random.default_rng(seed); y,x=np.mgrid[0:s,0:s]; c=(s-1)/2; r=np.hypot(x-c,y-c)/(s/2); th=np.arctan2(y-c,x-c); fr=[]
    for i in range(n): f=fbm((s,s),max(3,s//4),rng); v=1.25-r*1.35+(f-.5)*.7+.12*np.sin(th*5+i*np.pi*2/n+r*8); fr.append(paint(np.clip(v,0,1),np.clip(v*2.6,0,1),pal))
    return strip(fr)
if __name__=="__main__":
    L=[boom(192,10,FIRE),boom(192,10,BLUE,4),ringfx(192,10,VIOL),strip([np.array(bolt(64,18,BLUE)),np.array(bolt(64,18,GOLD,seed=3)),np.array(bolt(64,18,RED,seed=4))]),beam(256,40,BLUE,4),arc(256,48,VIOL,4),flash(96,64,BLUE),glowball(40,VIOL),glowball(40,GOLD)]
    W=1920; H=sum(i.height+6 for i in L); bg=Image.new("RGBA",(W,H),(14,15,30,255)); y=0
    for i in L: bg.alpha_composite(i.crop((0,0,min(W,i.width),i.height)),(0,y)); y+=i.height+6
    bg.save("/tmp/fx.png")
