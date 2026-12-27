import json,re
import numpy as np
from PIL import Image
from art import SRC
def grid(name):
    """1 = hull, 2 = interior, 0 = outside; rows from the bottom up. Uses the ship art so that fins and engines are solid too."""
    im=Image.open(SRC+name+".png").convert("RGBA"); b=np.array(Image.open(SRC+name+"blocks.png").convert("RGBA"))
    st=json.loads(re.sub(r"//.*","",open(SRC+name+".structure").read())); ox,oy=st["backgroundOverlays"][0]["position"]
    red=(b[...,:3]==[255,0,0]).all(-1); wh=(b[...,:3]==[255,255,255]).all(-1); inn=~red&~wh
    H,W=inn.shape; a=np.array(im)[...,3]>120
    h,w=a.shape[0]//8,a.shape[1]//8
    art=a[:h*8,:w*8].reshape(h,8,w,8).mean((1,3))>.45; art=art[::-1]
    g=art.astype(np.uint8); inn=inn[::-1]; x0,y0=-ox,-oy
    for y in range(H):
        for x in range(W):
            if inn[y,x]:
                X,Y=int(round(x+x0)),int(round(y+y0))
                if 0<=X<w and 0<=Y<h: g[Y,X]=2
    return g
def noise(h,w,cell,rng):
    gy,gx=h//cell+2,w//cell+2; n=rng.uniform(0,1,(gy,gx)); y=np.arange(h)/cell; x=np.arange(w)/cell
    y0=y.astype(int); x0=x.astype(int); fy=(y-y0)[:,None]; fx=(x-x0)[None,:]; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx)
    return (n[y0][:,x0]*(1-fy)*(1-fx)+n[y0+1][:,x0]*fy*(1-fx)+n[y0][:,x0+1]*(1-fy)*fx+n[y0+1][:,x0+1]*fy*fx)
def stamp(m,x,y,name,mats,flip=False,damage=.0,seed=0,cut=None,hollow=True,rot=False):
    """draws a derelict into map m; mats=(hull, back, trim). returns interior mask rows for furnishing"""
    g=grid(name); rng=np.random.default_rng(seed)
    if flip: g=g[:,::-1]
    if rot: g=np.rot90(g)
    h,w=g.shape; n=noise(h,w,9,rng)*.6+noise(h,w,4,rng)*.4
    if cut: 
        c0,c1=cut; keep=np.zeros_like(g,bool); edge=(noise(h,w,5,rng)*8-4)
        X=np.arange(w)[None,:]; keep[(X>c0+edge)&(X<c1+edge)]=True; g=np.where(keep,g,0)
    hole=n<damage
    for Y in range(h):
        for X in range(w):
            v=g[Y,X]
            if not v: continue
            px,py=x+X,y+Y
            if not(0<=px<m.w and 0<=py<m.h): continue
            inner=v==2 and hollow
            if not (hole[Y,X] and n[Y,X]<damage*.72): m.set(px,py,mats[1] if inner else mats[0],"bg")
            if not inner and not hole[Y,X]: m.set(px,py,mats[2] if (Y%7==0 and v==1) else mats[0])
    return g
