"""Interior building blocks shared by the hand-made maps."""
import json,random
OBJ=json.load(open("/home/user/story/build/objects.json"))
class Kit:
    """hull = outer walls, back = back wall, rib = pillars behind, trim = floor edge, plat = platform"""
    def __init__(s,m,hull,back,rib,trim,plat,light,panel=None): s.m,s.hull,s.back,s.rib,s.trim,s.plat,s.light,s.panel=m,hull,back,rib,trim,plat,light,panel or back
    def room(s,x,y,w,h,ribs=12,lights=14,t=2,back=None,light=None,low=0):
        """free inner space x..x+w, y..y+h; walls are added around it unless something is already there"""
        m=s.m; m.rect(x-t,y-t,w+2*t,h+2*t,s.hull); m.rect(x-t,y-t,w+2*t,h+2*t,back or s.back,"bg"); m.air(x,y,w,h)
        m.rect(x,y-1,w,1,s.trim)
        for i in range(x+ribs//2,x+w-2,ribs): m.rect(i,y,2,h,s.rib,"bg")
        m.rect(x,y+max(3,h//3),w,1,s.rib,"bg")
        if h>8:
            for i in range(x+2,x+w-4,ribs):
                m.rect(i+1,y+max(3,h//3)+2,min(ribs-6,6),2,s.panel,"bg")
        if low:
            for i in range(x+5,x+w-3,low): m.obj(i,y+5,"outpostlamp")
        if light is not False:
            for i in range(x+lights//2,x+w-2,lights): m.obj(i,y+h-1,light or s.light)
    def hole(s,x,y,w,h): s.m.air(x,y,w,h)
    def door(s,x,y,h=5,name="electricdoor"): s.m.air(x-2,y,4,h); s.m.rect(x-2,y+h,4,1,s.hull); s.m.obj(x,y,name)
    def steps(s,x,y0,y1,w=5,gap=4):
        """zigzag of small platforms from floor y0 up to the ledge at y1"""
        i,y=0,y0+gap-1
        while y<y1-1: s.m.rect(x+(i%2)*w,y,w,1,s.plat); y+=gap; i+=1
    def plats(s,x,y,w,n,step): 
        for i in range(n): s.m.rect(x,y+i*step,w,1,s.plat)
    def put(s,x,y,name,**k):
        o=OBJ.get(name); dx=0
        if isinstance(o,list): dx=-o[2][0]
        s.m.obj(x+dx,y,name,**k)
    def row(s,y,items):
        for x,n in items: s.put(x,y,n)
    def sprop(s,x,y,name,uid=None,**p):
        k={"sfl":p}
        if uid: k["uniqueId"]=uid
        s.m.obj(x,y,name,**k)
    def person(s,x,y,char,**sc):
        import chars
        c=chars.C[char]; s.m.npc(x,y+3,c["species"],"sfl"+char,scriptConfig=sc)

def mass(m,pts_top,pts_bot,mats,rng,torn=(0,0),seed=0):
    """solid ship body between two outlines [(x,y)..]; mats = plate, seam, dark, stripe. torn = ragged depth at the left and right end"""
    import numpy as np
    from wreck import noise
    x0,x1=pts_top[0][0],pts_top[-1][0]; X=np.arange(x0,x1); t=np.interp(X,*zip(*pts_top)); b=np.interp(X,*zip(*pts_bot)); n=noise(m.h,x1-x0,6,rng); n2=noise(m.h,x1-x0,14,rng)
    ids=[m.mid(q) for q in mats]
    for i,x in enumerate(X):
        lo,hi=int(b[i]),int(t[i]); ys=np.arange(max(0,lo),min(m.h,hi)); 
        if not len(ys): continue
        row=np.full(len(ys),ids[0]); row[(ys%9==0)|((x+(ys//9%2)*8)%16==0)]=ids[1]; row[n2[ys,i]>.72]=ids[2]; row[(hi-ys)==4]=ids[3]
        k=np.ones(len(ys),bool)
        for d,w in((x-x0,torn[0]),(x1-x,torn[1])):
            if w: k&=d>n[ys,i]*w
        if 0<=x<m.w: m.fg[ys[k],x]=row[k]; m.bg[ys[k],x]=ids[2]
