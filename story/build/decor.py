"""Furniture that belongs to one place only. Every district and every chapter has a set of its own: materials, a motif, and its own way to build a bed, a lamp, a shelf.
Big one-off pieces come from sig_ark.py (districts) and sig_war.py (chapters)."""
import math, json, os, numpy as np
from PIL import Image
from pix import *
# ---- motifs: a sign of the place, drawn into flags, pictures, cabinet doors
def m_gear(p,x,y,r,a,g): p.poly([(x+(r if i%4<2 else r*.72)*math.cos(i*math.pi/16),y+(r if i%4<2 else r*.72)*math.sin(i*math.pi/16)) for i in range(32)],a,bevel=1.5,sym=None); p.gem(ngon(x,y,r*.36,8),g,sym=None)
def m_anchor(p,x,y,r,a,g): p.line([(x,y-r*.6),(x,y+r)],a,5,None); p.line([(x+1,y-r*.6),(x+1,y+r)],a,3,None); p.line([(x-r*.5,y-r*.2),(x+r*.5,y-r*.2)],a,5,None); p.line([(x-r,y+r*.3),(x-r*.6,y+r*.8),(x,y+r),(x+r*.6,y+r*.8),(x+r,y+r*.3)],a,5,None); p.gem(ngon(x,y-r*.8,max(1.5,r*.25),6),g,sym=None)
def m_hammer(p,x,y,r,a,g): p.poly(rot([(x-1,y-r*.3),(x+1.5,y-r*.3),(x+1.5,y+r),(x-1,y+r)],.6,(x,y)),"wood",bevel=1,sym=None); p.poly(rot([(x-r*.8,y-r),(x+r*.8,y-r),(x+r*.8,y-r*.25),(x-r*.8,y-r*.25)],.6,(x,y)),a,bevel=1.5,sym=None); p.glow([(x-r*.8,y+r*.7),(x-r*.4,y+r*.7)],g,halo=False,sym=None)
def m_house(p,x,y,r,a,g): p.poly([(x-r,y),(x,y-r),(x+r,y),(x+r*.7,y),(x+r*.7,y+r*.9),(x-r*.7,y+r*.9),(x-r*.7,y)],a,bevel=1.5,sym=None); p.gem([(x-r*.25,y),(x+r*.25,y),(x+r*.25,y+r*.5),(x-r*.25,y+r*.5)],g,sym=None)
def m_fish(p,x,y,r,a,g): p.glow([(x-r,y),(x-r*.3,y-r*.6),(x+r*.4,y-r*.4),(x+r,y+r*.4)],g,halo=False,sym=None); p.glow([(x-r,y),(x-r*.3,y+r*.6),(x+r*.4,y+r*.4),(x+r,y-r*.4)],g,halo=False,sym=None); p.glow([(x-r*.5,y-1)],g,sym=None)
def m_seven(p,x,y,r,a,g): [p.poly(rot([(x,y-r),(x+r*.24,y-r*.6),(x,y-r*.25),(x-r*.24,y-r*.6)],i*6.283/7,(x,y)),k,bevel=1,sym=None) for i,k in enumerate(("teal","leaf","steel","sand","red","violet","ivory"))]; p.gem(ngon(x,y,max(1.2,r*.2),6),g,sym=None)
def m_leaf(p,x,y,r,a,g): p.poly([(x,y-r),(x+r*.7,y-r*.2),(x+r*.5,y+r*.5),(x,y+r),(x-r*.5,y+r*.5),(x-r*.7,y-r*.2)],a,bevel=1.5,split=1,sym=None); p.line([(x,y-r*.7),(x,y+r)],a,1,None); [p.line([(x,y+k*r),(x+d*r*.4,y+k*r-r*.3)],a,1,None) for k in(0,.4) for d in(-1,1)]
def m_bell(p,x,y,r,a,g): p.poly([(x-r*.3,y-r*.8),(x+r*.3,y-r*.8),(x+r*.5,y+r*.1),(x+r*.9,y+r*.6),(x-r*.9,y+r*.6),(x-r*.5,y+r*.1)],a,bevel=1.5,sym=None); p.gem(ngon(x,y+r*.85,max(1.2,r*.2),6),g,sym=None)
def m_wheat(p,x,y,r,a,g): p.line([(x,y-r),(x,y+r)],a,3,None); [p.poly([(x,y+k),(x+d*r*.5,y+k-r*.45),(x+d*r*.15,y+k-r*.5)],a,bevel=1,sym=None,base=4) for k in np.arange(-r*.4,r*.8,max(3,r*.38)) for d in(-1,1)]
def m_atom(p,x,y,r,a,g): [p.line([(x+math.cos(t)*r*math.cos(q)-math.sin(t)*r*.35*math.sin(q),y+math.cos(t)*r*math.sin(q)+math.sin(t)*r*.35*math.cos(q)) for t in np.linspace(0,6.3,26)],a,5,None) for q in(.5,1.57,2.64)]; p.gem(ngon(x,y,max(1.3,r*.24),6),g,sym=None)
def m_eye(p,x,y,r,a,g): p.poly([(x-r,y),(x-r*.4,y-r*.6),(x+r*.4,y-r*.6),(x+r,y),(x+r*.4,y+r*.6),(x-r*.4,y+r*.6)],a,bevel=1.5,sym=None); p.gem(ngon(x,y,r*.38,8),g,sym=None); p.cut([(x,y)],None) if 0 else None
def m_star(p,x,y,r,a,g): p.poly([(x+(r if i%2==0 else r*.35)*(1 if i%4==0 else .66)*math.sin(i*math.pi/4) if i%2==0 else x+r*.24*math.sin(i*math.pi/4),y-(r if i%4==0 else r*.6)*math.cos(i*math.pi/4) if i%2==0 else y-r*.24*math.cos(i*math.pi/4)) for i in range(8)],a,bevel=1.2,split=1,sym=None); p.gem(ngon(x,y,max(1.2,r*.2),6),g,sym=None)
def m_skull(p,x,y,r,a,g): p.poly([(x-r*.7,y-r*.7),(x+r*.7,y-r*.7),(x+r*.9,y),(x+r*.5,y+r*.4),(x+r*.5,y+r),(x-r*.5,y+r),(x-r*.5,y+r*.4),(x-r*.9,y)],"bone",bevel=1.5,sym=None); [p.gem(ngon(x+d*r*.4,y,max(1,r*.2),5),g,sym=None) for d in(-1,1)]
def m_crystal(p,x,y,r,a,g): [p.gem([(x+q*r,y-h*r),(x+q*r+r*.25,y-h*r*.4),(x+q*r+r*.12,y+r*.8),(x+q*r-r*.12,y+r*.8),(x+q*r-r*.25,y-h*r*.4)],g,sym=None,rim="night") for q,h in((-.55,.4),(.55,.55),(0,1))]
def m_shell(p,x,y,r,a,g): p.poly([(x-r*.25,y+r*.8)]+[(x+r*math.cos(t),y+r*.2-r*math.sin(t)) for t in np.linspace(3.3,-.2,9)]+[(x+r*.25,y+r*.8)],a,bevel=1.5,sym=None); [p.line([(x,y+r*.7),(x+r*.8*math.cos(t),y+r*.2-r*.8*math.sin(t))],a,1,None) for t in(.6,1.1,1.57,2.04,2.54)]
def m_puppet(p,x,y,r,a,g): p.line([(x-r,y-r*.6),(x+r,y-r*.6)],a,5,None); p.line([(x-r,y-r*.6+1),(x+r,y-r*.6+1)],a,2,None); [p.line([(x+q*r,y-r*.5),(x+q*r*.6,y+r*.4)],"ivory",5,None,on=False) for q in(-.9,0,.9)]; p.poly([(x-r*.5,y+r),(x-r*.6,y+r*.2),(x-r*.25,y+r*.5),(x,y+r*.1),(x+r*.25,y+r*.5),(x+r*.6,y+r*.2),(x+r*.5,y+r)],"gold",bevel=1.2,sym=None)
def m_feather(p,x,y,r,a,g): [p.poly(rot([(x,y-r),(x+r*.24,y-r*.3),(x+r*.1,y+r*.9),(x-r*.1,y+r*.9),(x-r*.24,y-r*.3)],q,(x,y+r)),a,bevel=1.2,split=1,sym=None) for q in(-.55,.55,0)]
def m_smile(p,x,y,r,a,g): p.ball(x,y,r,a,sym=None); [p.glow([(x+d*r*.4,y-r*.35),(x+d*r*.4,y-r*.1)],g,halo=False,sym=None) for d in(-1,1)]; p.glow([(x-r*.6,y+r*.25),(x-r*.25,y+r*.55),(x+r*.25,y+r*.55),(x+r*.6,y+r*.25)],g,halo=False,sym=None)
def m_scale(p,x,y,r,a,g): p.line([(x,y-r),(x,y+r*.8)],a,5,None); p.line([(x-r,y-r*.6),(x+r,y-r*.6)],a,5,None); [p.poly([(x+d*r-r*.4,y+r*.1),(x+d*r+r*.4,y+r*.1),(x+d*r+r*.2,y+r*.4),(x+d*r-r*.2,y+r*.4)],a,bevel=1,sym=None) for d in(-.8,.8)]; p.gem(ngon(x,y-r*.8,max(1.2,r*.2),6),g,sym=None)
def m_heart(p,x,y,r,a,g): p.gem([(x,y+r),(x-r,y),(x-r,y-r*.5),(x-r*.5,y-r*.9),(x,y-r*.4),(x+r*.5,y-r*.9),(x+r,y-r*.5),(x+r,y)],g,rim=a,sym=None)
def m_dial(p,x,y,r,a,g): p.ball(x,y,r,a,sym=None); p.ball(x,y,r*.72,"night",sym=None); p.glow([(x,y-r*.55),(x,y),(x+r*.4,y+r*.2)],g,halo=False,sym=None)
def m_spear(p,x,y,r,a,g): [p.line(rot([(x,y-r),(x,y+r)],q,(x,y)),"wood",5,None) or p.poly(rot([(x,y-r*1.1),(x+r*.24,y-r*.6),(x-r*.24,y-r*.6)],q,(x,y)),a,bevel=1,sym=None) for q in(-.6,.6)]; p.gem(ngon(x,y,max(1.4,r*.25),6),g,sym=None)
def m_ring(p,x,y,r,a,g): p.ball(x,y,r,a,sym=None); p.ball(x,y,r*.66,"night",sym=None); p.gem([(x,y-r*.45),(x+r*.25,y),(x,y+r*.45),(x-r*.25,y)],g,sym=None)
def m_sun(p,x,y,r,a,g): [p.poly(rot([(x-r*.14,y-r*.6),(x,y-r),(x+r*.14,y-r*.6)],i*.785,(x,y)),a,bevel=1,sym=None) for i in range(8)]; p.gem(ngon(x,y,r*.5,8),g,rim=a,sym=None)
# ---- the pieces
def legs(p,S,x0,x1,y0,y1,w=4):
    k=S["legs"]; m=S["m"]
    if k=="post": [p.box(x,y0,w,y1-y0,m,bevel=1.5) for x in(x0,x1-w)]
    elif k=="cross": [p.poly([(a,y0),(a+3,y0),(b+3,y1),(b,y1)],m,bevel=1.2) for a,b in((x0,x1-4),(x1-4,x0))]
    elif k=="slab": p.poly([(x0+3,y0),(x1-4,y0),(x1-1,y1-1),(x0,y1-1)],m,bevel=2,base=2)
    elif k=="stem": c=(x0+x1)/2; p.box(c-3,y0,6,y1-y0,m,bevel=2); p.poly([(c-10,y1-1),(c-6,y1-5),(c+6,y1-5),(c+10,y1-1)],m,bevel=1.5)
    elif k=="claw": [p.limb([(x,y0),(x+d*3,(y0+y1)/2),(x-d*1,y1-2)],[2.6,1.8,2.4],m) for x,d in((x0+3,-1),(x1-4,1))]
    elif k=="hover": p.poly([(x0+6,y1-6),(x1-7,y1-6),(x1-12,y1-2),(x0+11,y1-2)],m,bevel=1.5); p.glow([(x0+9,y1-7),(x1-10,y1-7)],S["g"]); p.box((x0+x1)/2-2,y0,5,y1-y0-5,m,bevel=1.5,base=2)
def top(p,S,x,y,w,h=5,m=None):
    m=m or S["m"]; c=S["cap"]
    if c=="round": p.box(x,y,w,h,m,c=2,bevel=1.6)
    elif c=="trim": p.box(x,y,w,h,m,bevel=1.6); p.line([(x+1,y+1),(x+w-2,y+1)],S["a"],5); p.line([(x+1,y+2),(x+w-2,y+2)],S["a"],3)
    elif c=="horn": p.poly([(x,y+h-1),(x-0,y),(x+4,y+1),(x+w-5,y+1),(x+w-1,y),(x+w-1,y+h-1)],m,bevel=1.6)
    else: p.box(x,y,w,h,m,bevel=1.6)
def bed(p,S,u=0):
    m,a,s=S["m"],S["a"],S["s"]; W,H=p.w,p.h; k=S["bed"]
    if k=="pod":
        p.box(0,8,W,H-8,m,c=7,bevel=3); p.box(5,11,W-10,H-20,"night",c=5,bevel=1); p.poly([(8,H-10),(8,H-15),(W-9,H-15),(W-9,H-10)],s,bevel=2); p.box(9,H-19,10,6,"ivory",c=2,bevel=1.5); p.glow([(8,13),(W-9,13)],S["g"]); S["motif"](p,W-9,H-6,3.5,a,S["g"])
    elif k=="bunk":
        [p.box(x,0,4,H,m,bevel=1.5) for x in(0,W-4)]; [(p.box(2,y,W-4,4,m,bevel=1.5),p.poly([(4,y),(4,y-5),(W-5,y-5),(W-5,y)],s,bevel=2),p.box(5,y-8,9,5,"ivory",c=2,bevel=1.2)) for y in(H-8,H-22)]; [p.line([(W-10,y),(W-5,y)],a,5) for y in range(8,H-2,4)]
    elif k=="mat": p.box(0,H-6,W,6,m,bevel=1.5); p.poly([(3,H-6),(4,H-12),(W-5,H-12),(W-3,H-6)],s,bevel=2.5); p.box(4,H-15,11,6,"ivory",c=2,bevel=1.5); p.line([(18,H-10),(W-6,H-10)],a,5)
    elif k=="canopy":
        [p.box(x,3,3,H-3,m,bevel=1.2) for x in(1,W-4)]; p.poly([(0,6),(4,1),(W-5,1),(W-1,6),(W-1,9),(0,9)],s,bevel=2); [p.poly([(x,8),(x+8,8),(x+d*2+4,H-9),(x+1,H-6)],s,bevel=1.5,base=2) for x,d in((2,-1),(W-11,1))]; p.box(1,H-8,W-2,6,m,bevel=1.5); p.poly([(5,H-8),(6,H-14),(W-7,H-14),(W-6,H-8)],"ivory",bevel=2); S["motif"](p,W/2,6,3.5,a,S["g"])
    elif k=="hammock":
        [p.limb([(x,H-1),(x+d*1,H/2),(x,2)],[2.4,1.8,2.2],m) for x,d in((3,1),(W-4,-1))]; p.poly([(4,8),(W/2-8,H-8),(W/2+8,H-8),(W-5,8),(W-7,14),(W/2+9,H-3),(W/2-9,H-3),(6,14)],s,bevel=2); p.line([(8,13),(W/2-8,H-5),(W/2+8,H-5),(W-9,13)],a,5); p.box(10,9,10,6,"ivory",c=2,bevel=1.2)
    else:
        p.box(0,H-26,5,26,m,c=1,bevel=2); p.box(W-5,H-16,5,16,m,bevel=2); p.box(2,H-9,W-4,6,m,bevel=1.5); p.poly([(5,H-8),(5,H-14),(9,H-16),(W-8,H-16),(W-5,H-13),(W-5,H-8)],s,bevel=2.5); p.box(6,H-19,12,7,"ivory",c=2,bevel=1.5); p.line([(22,H-13),(W-7,H-13)],a,5); S["motif"](p,W-13,H-9,3,a,S["g"]) if W>50 else None
def seat(p,S,u=0):
    m,s=S["m"],S["s"]; W,H=p.w,p.h; k=S["seat"]
    if k=="stool": p.poly([(3,9),(W-4,9),(W-2,14),(1,14)],s,bevel=2); legs(p,S,3,W-3,14,H,3)
    elif k=="barrel": p.poly([(2,8),(W-3,8),(W-1,15),(W-3,H-1),(2,H-1),(0,15)],m,bevel=2); [p.line([(1,y),(W-2,y)],S["a"],4) for y in(11,H-5)]; p.poly([(2,8),(4,4),(W-5,4),(W-3,8)],s,bevel=2)
    elif k=="cushion": p.poly([(0,H-3),(2,H-9),(W-3,H-9),(W-1,H-3),(W-3,H-1),(2,H-1)],s,bevel=2.5); p.line([(3,H-6),(W-4,H-6)],S["a"],5)
    elif k=="crate": p.box(1,8,W-2,H-8,m,bevel=2); p.line([(2,12),(W-3,H-3)],m,1); p.line([(2,H-3),(W-3,12)],m,1); p.box(0,5,W,4,s,c=1,bevel=1.5)
    else:
        t=0 if k=="high" else 6; p.box(1,t,5,H-t-8,m,c=1,bevel=1.5); p.box(3,t+4,3,H-t-14,s,bevel=1); p.poly([(2,H-12),(W-2,H-12),(W-1,H-8),(2,H-8)],s,bevel=1.8); legs(p,S,1,W-1,H-8,H,3); k=="arm" and p.box(4,H-17,W-6,3,m,bevel=1); k=="high" and p.gem([(3,2),(5,4),(3,6),(1,4)],S["g"],rim=S["a"])
ITEMS={}
def item(k,p,x,y,S,r):
    """a small thing whose foot stands at x,y"""
    a=S["a"]; g=S["g"]; q=int(r.integers(3))
    if k=="book":
        w=0
        for i in range(int(r.integers(2,5))): h=int(r.integers(6,10)); p.box(x+w,y-h,3,h,["crimson","teal","brass","violet","moss","blue"][int(r.integers(6))],bevel=1); w+=3
    elif k=="jar": p.box(x,y-8,6,8,"steel",c=1,bevel=1); p.gem([(x+1,y-6),(x+5,y-6),(x+5,y-1),(x+1,y-1)],["green",g,"violet"][q]); p.line([(x+1,y-9),(x+4,y-9)],"wood",5,on=False)
    elif k=="tool": p.line([(x+2,y-1),(x+2,y-8)],"wood",4,on=False); p.box(x,y-10,6,3,"steel",bevel=1)
    elif k=="gear": m_gear(p,x+4,y-4,4,["brass","steel",a][q],g)
    elif k=="scroll": [p.box(x+i*0,y-3-i*3,8,3,"bone",c=1,bevel=1) for i in range(1+q)]
    elif k=="bread": p.poly([(x,y-1),(x+1,y-5),(x+4,y-6),(x+8,y-4),(x+8,y-1)],["wood","sand","copper"][q],bevel=1.5)
    elif k=="skull": m_skull(p,x+4,y-5,4,a,g)
    elif k=="cup": p.box(x,y-5,5,5,["ivory",a,"copper"][q],c=1,bevel=1); p.line([(x+6,y-4),(x+6,y-2)],"ivory",3,on=False)
    elif k=="plant": p.box(x+1,y-4,5,4,"copper",bevel=1); [p.line([(x+3,y-4),(x+3+d,y-9)],"leaf",4+(d>0),on=False) for d in(-3,0,3)]
    elif k=="screen": p.box(x,y-9,10,8,"iron",c=1,bevel=1); p.gem([(x+2,y-7),(x+8,y-7),(x+8,y-3),(x+2,y-3)],g)
    elif k=="vial": [ (p.gem([(x+i*4,y-5),(x+i*4+2,y-5),(x+i*4+2,y-1),(x+i*4,y-1)],["red","green","cyan"][(q+i)%3]),p.line([(x+i*4+1,y-8),(x+i*4+1,y-6)],"ivory",4,on=False)) for i in range(2)]
    elif k=="shell": m_shell(p,x+4,y-4,4,"ivory",g)
    elif k=="crystal": p.gem([(x+2,y-10),(x+5,y-6),(x+4,y-1),(x+1,y-1),(x,y-6)],g,rim="night")
    elif k=="ingot": [p.poly([(x+i*7,y-1),(x+1+i*7,y-4),(x+5+i*7,y-4),(x+6+i*7,y-1)],["gold","steel","copper"][q],bevel=1) for i in range(2)]; p.poly([(x+3,y-4),(x+4,y-7),(x+8,y-7),(x+9,y-4)],["gold","steel","copper"][q],bevel=1)
    elif k=="model": p.poly([(x,y-6),(x+4,y-8),(x+11,y-5),(x+4,y-3)],"ivory",bevel=1); p.line([(x+5,y-3),(x+5,y-1)],"steel",4,on=False)
    elif k=="medal": p.poly([(x+1,y-10),(x+5,y-10),(x+3,y-5)],"red",bevel=1); p.ball(x+3,y-3,2.5,"gold")
    elif k=="mask": p.poly([(x,y-9),(x+7,y-9),(x+6,y-2),(x+3,y),(x+1,y-2)],["ivory","gold",a][q],bevel=1.2); p.line([(x+1,y-6),(x+2,y-6)],"night",1); p.line([(x+5,y-6),(x+6,y-6)],"night",1)
    elif k=="candle": p.box(x+1,y-6,4,6,"ivory",bevel=1); p.glow([(x+3,y-9),(x+3,y-7)],"fire",on=False,halo=False)
def goods(p,S,x0,x1,y,seed):
    r=np.random.default_rng(seed); x=x0
    while x<x1-9: item(S["items"][int(r.integers(len(S["items"])))],p,x,y,S,r); x+=int(r.integers(9,14))
def table(p,S,u=0): W,H=p.w,p.h; legs(p,S,3,W-3,H-14,H); top(p,S,0,H-17,W,5); goods(p,S,4,W-2,H-17,S["seed"]+1)
def desk(p,S,u=0):
    W,H=p.w,p.h; m,a,g=S["m"],S["a"],S["g"]; p.box(1,H-15,W-2,15,m,c=1,bevel=2); [p.box(x,H-11,9,4,m,bevel=1,base=4) for x in(4,W-14)]; [p.box(x,H-6,9,4,m,bevel=1,base=4) for x in(4,W-14)]; S["motif"](p,W/2,H-7,4.5,a,g); top(p,S,0,H-18,W,5); k=S["desk"]
    if k=="screen": p.box(8,3,W-16,H-24,m,c=3,bevel=2); p.box(11,6,W-22,H-30,"black",bevel=1); [p.glow([(13,8+i*3),(13+[10,16,7,13][i%4]*(W-26)//18,8+i*3)],g,halo=False) for i in range((H-34)//3+1)]; p.box(W/2-2,H-22,4,4,m,bevel=1)
    elif k=="gauge": [ (p.ball(x,H-26,6,a),p.ball(x,H-26,4,"ivory"),p.line([(x,H-26),(x+2,H-29)],"red",3)) for x in(9,W/2,W-10)]; p.limb([(4,H-18),(4,8),(12,4),(W-10,4)],[2,2,2,2],m); [p.box(x-1,H-20,3,3,m,bevel=1) for x in(9,W/2,W-10)]
    elif k=="write": p.poly([(8,H-18),(10,H-22),(W/2-1,H-20),(W/2-1,H-18)],"ivory",bevel=1); p.poly([(W-9,H-18),(W-11,H-22),(W/2,H-20),(W/2,H-18)],"ivory",bevel=1); p.line([(W-6,H-19),(W-3,H-28)],"ivory",6,on=False); p.box(3,H-26,5,8,S["a"],c=1,bevel=1); p.glow([(5,H-29),(5,H-27)],"fire",on=False)
    elif k=="shop": p.poly([(0,4),(3,0),(W-4,0),(W-1,4),(W-1,9),(0,9)],S["s"],bevel=2); [p.poly([(x,4),(x+5,4),(x+5,10),(x+2.5,12),(x,10)],S["s"] if i%2 else "ivory",bevel=1) for i,x in enumerate(range(0,W-5,6))]; [p.box(x,8,2,H-26,m,bevel=1) for x in(1,W-3)]; goods(p,S,5,W-3,H-18,S["seed"]+7)
    elif k=="anvil": p.poly([(6,H-28),(W-8,H-28),(W-2,H-30),(W-10,H-23),(W/2+5,H-21),(W/2+8,H-18),(W/2-9,H-18),(W/2-6,H-21),(10,H-24)],"steel",bevel=2); p.glow([(14,H-29),(W-18,H-29)],"fire")
    elif k=="scope": p.limb([(W/2,H-18),(W/2+2,H-24),(W/2-4,H-32)],[4,3,3],a); p.poly(rot([(W/2-11,H-36),(W/2+2,H-36),(W/2+2,H-31),(W/2-11,H-31)],.7,(W/2,H-32)),m,bevel=1.5); goods(p,S,3,12,H-18,3); goods(p,S,W-13,W-2,H-18,4)
    elif k=="altar": S["motif"](p,W/2,H-28,8,a,g); [(p.box(x,H-24,4,6,"ivory",bevel=1),p.glow([(x+2,H-28),(x+2,H-26)],"fire",on=False)) for x in(5,12,W-16,W-9)]
def cabinet(p,S,u=0):
    W,H=p.w,p.h; m,a,g=S["m"],S["a"],S["g"]; k=S["cab"]
    if k=="locker": p.box(0,0,W,H,m,bevel=2.5); n=max(2,W//14); w=(W-4)//n; [(p.box(2+i*w,3,w-1,H-7,m,bevel=1.5,base=4 if i%2 else 3),[p.line([(5+i*w,y),(w-2+i*w,y)],m,1) for y in(7,9,11)],p.glow([(w-2+i*w,H/2)],g if i%3 else "red",halo=False)) for i in range(n)]
    elif k=="arch": p.poly([(1,H-1),(1,10),(6,3),(W/2,0),(W-7,3),(W-2,10),(W-2,H-1)],m,bevel=3); p.poly([(5,H-6),(5,13),(9,7),(W/2-1,5),(W/2-1,H-6)],m,bevel=1.5,base=2); p.poly([(W-6,H-6),(W-6,13),(W-10,7),(W/2+1,5),(W/2+1,H-6)],m,bevel=1.5,base=2); S["motif"](p,W/2,H*.42,6,a,g); p.box(0,H-5,W,5,m,bevel=1.5)
    elif k=="drawers": p.box(1,2,W-2,H-4,m,bevel=2.5); n=(H-8)//9; [(p.box(4,5+i*9,W-8,8,m,bevel=1.5,base=4),p.box(W/2-3,8+i*9,6,2,a,bevel=1)) for i in range(n)]; top(p,S,0,0,W,4); [p.box(x,H-3,4,3,m) for x in(2,W-6)]
    elif k=="chest": p.poly([(1,H-1),(1,H*.45),(5,H*.2),(W-6,H*.2),(W-2,H*.45),(W-2,H-1)],m,bevel=2.5); [p.box(x,H*.2,5,H*.8,a,bevel=1.2) for x in(5,W-10)]; p.line([(1,H*.5),(W-2,H*.5)],a,5); p.line([(1,H*.5+1),(W-2,H*.5+1)],m,0); p.gem(ngon(W/2,H*.55,3.5,8),g,rim=a)
    elif k=="server": p.box(0,0,W,H,m,c=2,bevel=2.5); [(p.box(4,4+i*7,W-8,6,"night",bevel=1),[p.glow([(7+j*4,7+i*7)],["cyan",g,"green"][(i*3+j)%3],halo=False) for j in range((W-14)//4) if (i*5+j*3)%4]) for i in range((H-8)//7)]
    elif k=="glass": p.box(0,0,W,H,m,c=1,bevel=2.5); p.box(4,4,W-8,H-13,"night",bevel=1,base=2); [ (p.line([(4,y),(W-5,y)],a,4),goods(p,S,6,W-6,y,S["seed"]+y)) for y in range(16,H-9,13)]; p.line([(W-9,6),(W-14,13)],"ivory",5); [p.box(x,H-8,W/2-5,6,m,bevel=1,base=4) for x in(4,W/2+1)]
def shelf(p,S,u=0):
    W,H=p.w,p.h; m=S["m"]; [p.box(x,0,4,H,m,bevel=1.5) for x in(0,W-4)]; p.box(4,2,W-8,H-3,m,bevel=1,base=1,flat=True); n=max(2,H//14)
    for i in range(n): y=H-2-i*(H-4)//n; goods(p,S,5,W-4,y,S["seed"]+i*5); top(p,S,2,y,W-4,3)
    top(p,S,0,0,W,5); S["motif"](p,W/2,4,4,S["a"],S["g"])
def plant(p,S,u=0):
    W,H=p.w,p.h; m,a,g=S["m"],S["a"],S["g"]; k=S["plant"]; c=W/2
    if k=="tank": p.box(3,2,W-6,H-4,"steel",c=5,bevel=3); [p.box(1,y,W-2,4,a,bevel=1.5) for y in(6,H-10)]; p.gem([(c-3,14),(c+2,14),(c+2,H-13),(c-3,H-13)],g,rim="iron"); p.box(c-4,0,8,4,a,bevel=1.5)
    elif k=="bonsai": p.box(2,H-7,W-4,7,a,c=1,bevel=2); p.limb([(c-2,H-7),(c+4,H-14),(c-3,H-20)],[3,2,1.5],"wood"); [p.poly(ngon(x,y,r,8,ry=r*.6),"leaf",bevel=2) for x,y,r in((c-5,H-21,6),(c+5,H-16,5),(c+1,H-26,6))]
    elif k=="fern": p.poly([(c-6,H-9),(c+6,H-9),(c+4,H-1),(c-4,H-1)],a,bevel=2); [p.limb([(c,H-9),(c+d*4,H-18-abs(d)),(c+d*9,H-14+abs(d)*2)],[1.6,1.6,.8],"leaf") for d in(-1,1,-.5,.5)]; [p.line([(c+d*k_,H-14-k_),(c+d*k_+d*3,H-11-k_)],"leaf",5,on=False) for d in(-1,1) for k_ in(3,6)]; p.limb([(c,H-9),(c,H-22)],[1.6,1],"leaf")
    elif k=="flower": p.box(c-5,H-9,10,9,a,c=1,bevel=2); [(p.line([(c,H-9),(x,y)],"moss",4,on=False),[p.poly(rot([(x,y-4),(x+1.6,y-2),(x,y),(x-1.6,y-2)],i*1.257,(x,y)),col,bevel=1) for i in range(5)],p.glow([(x,y)],"gold",halo=False)) for x,y,col in((c-6,H-19,"flesh"),(c+6,H-17,"violet"),(c,H-25,"ivory"))]
    elif k=="cactus": p.box(c-6,H-8,12,8,a,bevel=2); p.limb([(c,H-8),(c,4)],[4,3.5],"moss"); [p.limb([(c,H-14),(c+d*7,H-15),(c+d*7,H-22)],[2,2,2],"moss") for d in(-1,1)]; p.gem(ngon(c,4,2.4,6),"pink")
    elif k=="coral": [p.limb([(c,H-1),(c+d*4,H*.6),(c+d*9,H*.25+abs(d)*4)],[3,2.4,1.4],"flesh",base=4) for d in(-1,-.3,.5,1)]; [p.glow([(c+d*9,H*.25+abs(d)*4)],g) for d in(-1,-.3,.5,1)]; p.poly([(c-8,H-1),(c-5,H-5),(c+5,H-5),(c+8,H-1)],m,bevel=1.5)
    elif k=="mushroom": [(p.limb([(x,H-1),(x+1,y+3)],[2.4,1.8],"bone"),p.poly([(x-r,y+4),(x-r*.6,y-r*.3),(x,y-r*.6),(x+r*.6,y-r*.3),(x+r,y+4)],S["s"],bevel=2),[p.glow([(x+q,y+1)],g,halo=False) for q in(-3,1,4)]) for x,y,r in((c-5,H-13,6),(c+4,H-21,8))]
    elif k=="crystal": m_crystal(p,c,H*.45,W*.42,a,g); p.poly([(1,H-1),(4,H-6),(W-5,H-5),(W-2,H-1)],m,bevel=2)
    elif k=="urn": p.poly([(c-4,4),(c+4,4),(c+3,8),(c+9,H*.5),(c+4,H-2),(c-4,H-2),(c-9,H*.5),(c-3,8)],a,bevel=3); p.box(c-6,1,12,4,a,bevel=1.5); p.line([(c-8,H*.5-3),(c+8,H*.5-3)],"gold",5); S["motif"](p,c,H*.55+2,4,"gold",g)
    elif k=="brazier": legs(p,S,3,W-3,H*.5,H,3); p.poly([(1,H*.4),(W-2,H*.4),(W-6,H*.58),(5,H*.58)],m,bevel=2); [p.poly([(c-r,H*.4),(c-r*.5,H*.4-h*.5),(c+o,H*.4-h),(c+r*.6,H*.4-h*.4),(c+r,H*.4)],"red",flat=True,line=False,base=b) for r,h,b,o in((8,13,3,1),(6,10,4,-1),(3,6,6,0))]; p.glow([(c-1,H*.4-4),(c+1,H*.4-2)],"fire")
def lamp(p,S,u=0):
    W,H=p.w,p.h; m,a,g=S["m"],S["a"],S["g"]; k=S["lamp"]; c=W/2
    if k=="post": p.box(c-2,10,4,H-12,m,bevel=1.5); p.poly([(c-6,H-1),(c-3,H-6),(c+3,H-6),(c+6,H-1)],m,bevel=1.5); p.box(c-6,2,12,13,a,c=2,bevel=1.5); p.gem([(c-3,5),(c+2,5),(c+2,11),(c-3,11)],g); p.poly([(c-7,3),(c,-1),(c+7,3)],a,bevel=1)
    elif k=="tube": p.box(c-4,H-7,8,7,m,bevel=2); p.box(c-4,0,8,5,m,bevel=2); [p.gem([(c-2,y),(c+1,y),(c+1,y+9),(c-2,y+9)],g,rim=m) for y in range(6,H-16,12)]
    elif k=="hook": p.limb([(c-3,H-1),(c-3,10),(c,3),(c+5,4)],[2.4,1.8,1.5,1.2],m); p.poly([(c-8,H-1),(c-5,H-5),(c-1,H-5),(c+2,H-1)],m,bevel=1.5); p.box(c+1,8,7,9,a,c=1,bevel=1.2); p.gem([(c+3,10),(c+6,10),(c+6,14),(c+3,14)],g); p.line([(c+5,4),(c+5,8)],m,4,on=False)
    elif k=="tree": p.box(c-1,8,3,H-10,m,bevel=1); p.poly([(c-6,H-1),(c-3,H-5),(c+3,H-5),(c+6,H-1)],m,bevel=1.5); [(p.limb([(c,y+8),(c+d*4,y+7),(c+d*6,y+2)],[1.4,1.3,1],m),p.box(c+d*6-1,y-3,3,5,"ivory",bevel=1),p.glow([(c+d*6,y-6),(c+d*6,y-5)],"fire",on=False)) for y in(12,24) for d in(-1,1)]; p.glow([(c,3),(c,6)],"fire",on=False)
    elif k=="orb": p.box(c-1.5,14,3,H-17,m,bevel=1); p.poly([(c-6,H-1),(c-2,H-6),(c+2,H-6),(c+6,H-1)],m,bevel=1.5); p.gem(ngon(c,8,6.5,14),g,rim=a); p.poly([(c-6,12),(c-3,17),(c+3,17),(c+6,12),(c,15)],a,bevel=1)
    elif k=="spire": p.poly([(c-6,H-1),(c-2,6),(c+1,6),(c+5,H-1)],m,bevel=2,split=1); p.gem([(c-.5,0),(c+2,6),(c-.5,14),(c-3,6)],g,rim=a); [p.glow([(c-2,y),(c+1,y)],g,halo=False) for y in range(20,H-4,8)]
    elif k=="stalk": p.limb([(c-2,H-1),(c+2,H*.6),(c-2,H*.3),(c+3,8)],[2.6,2,1.6,1.4],"moss"); [p.poly([(c,y),(c+d*6,y-4),(c+d*7,y-1)],"leaf",bevel=1) for y,d in((H*.75,1),(H*.55,-1),(H*.4,1))]; p.gem([(c+3,1),(c+7,6),(c+3,12),(c-1,6)],g,rim="leaf")
def banner(p,S,u=0):
    W,H=p.w,p.h; s,a,g=S["s"],S["a"],S["g"]; k=S["flag"]; p.box(0,0,W,4,S["m"],bevel=1.5); c=W/2
    P={"point":[(2,4),(W-3,4),(W-3,H-9),(c,H-1),(2,H-9)],"fork":[(2,4),(W-3,4),(W-3,H-1),(c,H-9),(2,H-1)],"flat":[(2,4),(W-3,4),(W-3,H-2),(2,H-2)],"tail":[(2,4),(W-3,4),(W-3,H-14),(c+4,H-10),(c+4,H-1),(c-4,H-1),(c-4,H-10),(2,H-14)]}[k]
    p.poly(P,s,bevel=1.5); p.line([(4,6),(4,H-14)],a,5); p.line([(W-5,6),(W-5,H-14)],a,5); p.line([(4,H-13),(W-5,H-13)],a,4); S["motif"](p,c,H*.4,W*.3,a,g)
def picture(p,S,u=0):
    W,H=p.w,p.h; m,a,g=S["m"],S["a"],S["g"]; p.box(0,0,W,H,a,c=1,bevel=2.5); r=np.random.default_rng(S["seed"]); pal=[("night","violet"),("blue","teal"),("crimson","sand"),("moss","leaf")][S["seed"]%4]
    p.box(4,4,W-8,H-8,pal[0],bevel=1,flat=True,base=3); p.ball(W*.68,H*.36,H*.16,"gold"); [p.poly([(4,H-5),(4,H*q),(W*.3,H*(q-.14)),(W*.55,H*(q+.05)),(W*.8,H*(q-.1)),(W-5,H*(q+.04)),(W-5,H-5)],pal[1],line=False,flat=True,base=b) for q,b in((.6,2),(.74,1))]; S["motif"](p,W*.33,H*.58,H*.2,a,g)
def clockw(p,S,u=0):
    W=p.w; c=W/2; m,a,g=S["m"],S["a"],S["g"]; k=S["dial"]
    if k=="clock": p.ball(c,c,c-1,a); p.ball(c,c,c-4,"ivory"); p.line([(c,c-6),(c,c),(c+4,c+2)],"night",1); [p.line([(c+(c-5)*math.sin(t),c-(c-5)*math.cos(t))],"red",3) for t in np.arange(0,6.2,1.571)]
    elif k=="valve": p.ball(c,c,c-1,a); p.cut(ngon(c-.5,c-.5,c-5,16)); [p.limb([(c,c),(c+(c-4)*math.cos(t),c+(c-4)*math.sin(t))],[1.6,1.6],a) for t in np.arange(.5,6.5,1.257)]; p.ball(c,c,3.5,m); p.gem(ngon(c,c,1.8,6),g)
    elif k=="wreath": [p.poly(rot([(c,1),(c+3,5),(c,9),(c-3,5)],i*.4488,(c,c)),"leaf",bevel=1,split=1,base=3+i%2) for i in range(14)]; p.glow([(c,2)],"red"); S["motif"](p,c,c,c*.38,a,g)
    elif k=="mask": p.poly([(3,2),(W-4,2),(W-2,c),(c+5,W-3),(c-5,W-3),(1,c)],a,bevel=3); [p.gem([(c+d*5-3,c-3),(c+d*5+3,c-3),(c+d*5,c+1)],g) for d in(-1,1)]; p.line([(c-4,W-8),(c+4,W-8)],a,0)
    elif k=="window": p.ball(c,c,c-1,m); p.ball(c,c,c-4,"blue"); p.line([(c,4),(c,W-5)],m,4); p.line([(4,c),(W-5,c)],m,4); p.glow([(c-5,c-6),(c-3,c-6)],"white",halo=False); p.glow([(c+4,c+3)],"white",halo=False)
    elif k=="gem": p.poly(ngon(c-.5,c-.5,c-1,6),m,bevel=3); p.gem(ngon(c-.5,c-.5,c*.55,6),g,rim=a)
def wallshelf(p,S,u=0):
    W,H=p.w,p.h; goods(p,S,3,W-2,H-6,S["seed"]+21); top(p,S,0,H-6,W,4); [p.poly([(x,H-2),(x+4,H-2),(x+(0 if x<W/2 else 4),H+2)],S["m"],bevel=1) for x in(4,W-9)]
def signw(p,S,u=0):
    W,H=p.w,p.h; m,a,g=S["m"],S["a"],S["g"]; p.box(0,3,W,H-6,m,c=3,bevel=2); p.box(3,6,W-6,H-12,"black",c=1,bevel=1); S["motif"](p,10,H/2,5.5,a,g); r=np.random.default_rng(S["seed"]); x=19
    while x<W-7: w=5; [p.glow([(x,y),(x+w-1,y)] if r.random()<.6 else [(x+w//2,y),(x+w//2,y+2)],g,halo=False) for y in range(8,H-7,3)]; x+=8
    [p.box(x,0,2,4,m) for x in(6,W-8)]
def hlamp(p,S,u=0):
    W,H=p.w,p.h; m,a,g=S["m"],S["a"],S["g"]; c=W/2; k=S["hang"]; p.line([(c-.5,0),(c-.5,H*.4)],m,4,on=False)
    if k=="bowl": p.poly([(c-3,H*.35),(c+2,H*.35),(W-2,H*.75),(1,H*.75)],m,bevel=2); p.gem([(3,H*.76),(W-4,H*.76),(W-8,H*.9),(7,H*.9)],g)
    elif k=="paper": p.poly([(c-6,H*.3),(c+5,H*.3),(W-3,H*.5),(W-3,H*.75),(c+5,H*.95),(c-6,H*.95),(2,H*.75),(2,H*.5)],S["s"],bevel=2,base=4); p.box(c-5,H*.26,10,3,m,bevel=1); p.gem(ngon(c,H*.63,4.5,8),g); p.line([(c,H*.95),(c,H-1)],a,5,on=False)
    elif k=="cage": p.box(c-7,H*.3,14,3,m,bevel=1); p.gem(ngon(c,H*.62,5,10),g); [p.line([(c+d,H*.33),(c+d*1.2,H*.9)],m,4,on=False) for d in(-6,-2,2,6)]; p.box(c-8,H*.88,16,3,m,bevel=1)
    elif k=="chand": p.poly([(1,H*.62),(W-2,H*.62),(c+4,H*.8),(c-4,H*.8)],a,bevel=1.5); [(p.box(x-1,H*.42,3,6,"ivory",bevel=1),p.glow([(x,H*.33),(x,H*.38)],"fire",on=False)) for x in(3,c,W-4)]; p.gem([(c,H*.8),(c+2,H*.88),(c,H-1),(c-2,H*.88)],g)
    elif k=="strip": p.box(0,H*.4,W,6,m,c=1,bevel=1.5); p.glow([(2,H*.4+6),(W-3,H*.4+6)],g,w=2,on=False)
    elif k=="vine": [p.limb([(x,0),(x+d*3,H*.4),(x-d*2,H*e)],[1.4,1.2,.8],"moss") for x,d,e in((5,1,.7),(c+1,-1,.95),(W-6,1,.6))]; [p.gem([(x,y-3),(x+3,y+1),(x,y+5),(x-3,y+1)],g,rim="leaf") for x,y in((4,H*.68),(c+2,H*.84),(W-7,H*.58))]
    elif k=="crystal": p.poly([(c-6,H*.3),(c+5,H*.3),(c+3,H*.45),(c-4,H*.45)],m,bevel=1.5); [p.gem([(c+q-2,H*.45),(c+q+2,H*.45),(c+q,H*e)],g,rim="night") for q,e in((-5,.7),(5,.78),(0,.98))]
def crate(p,S,u=0):
    W,H=p.w,p.h; m,a=S["m"],S["a"]; k=S["crate"]
    if k=="box": p.box(0,2,W,H-2,m,bevel=2.5); [p.line([(3,y),(W-4,y)],m,1) for y in range(8,H-3,6)]; [p.box(x,2,4,H-2,a,bevel=1.2) for x in(2,W-6)]; S["motif"](p,W/2,H/2+1,min(6,H*.3),a,S["g"])
    elif k=="sack": [p.poly([(x,H-1),(x-1,H-8),(x+4,H-h),(x+3,H-h-3),(x+9,H-h-3),(x+8,H-h),(x+13,H-8),(x+12,H-1)],S["s"],bevel=2.5) for x,h in((1,13),(W-15,11),(W/2-7,16))]
    elif k=="barrel": [(p.poly([(x+1,y),(x+11,y),(x+13,y+7),(x+11,y+14),(x+1,y+14),(x-1,y+7)],m,bevel=2),[p.line([(x,y+q),(x+12,y+q)],a,4) for q in(3,11)]) for x,y in((1,H-15),(W-15,H-15))]
    elif k=="canister": [(p.box(x,H-h,8,h,a if i%2 else "steel",c=2,bevel=2),p.glow([(x+3,H-h+5),(x+3,H-5)],S["g"],halo=False)) for i,(x,h) in enumerate(((0,18),(9,15),(18,19),(W-7,14)) if W>30 else ((0,18),(9,15),(W-7,19)))]
    elif k=="basket": p.poly([(1,H*.45),(W-2,H*.45),(W-5,H-1),(4,H-1)],"sand",bevel=2); [p.line([(3,y),(W-4,y)],"sand",1) for y in range(int(H*.6),H-2,4)]; goods(p,S,3,W-2,H*.45+1,S["seed"]+31)
    elif k=="books": r=np.random.default_rng(S["seed"]); y=H
    if k=="books":
        while y>5: w=int(r.integers(W*.55,W*.95)); h=int(r.integers(4,6)); y-=h; p.box(int(r.integers(0,W-w)),y,w,h,["crimson","teal","violet","brass","blue"][int(r.integers(5))],bevel=1.3); 
def screenp(p,S,u=0):
    W,H=p.w,p.h; m,a,s,g=S["m"],S["a"],S["s"],S["g"]; k=S["div"]
    if k=="fold": [p.poly([(x,2+j%2*2),(x+W/3-1,4-j%2*2),(x+W/3-1,H-1),(x,H-1)],s,bevel=2,base=4-j%2) for j,x in enumerate((0,W/3,2*W/3))]; [S["motif"](p,W*(j+.5)/3,H*(.4+.2*(j%2)),W*.11,a,g) for j in range(3)]
    elif k=="rail": [p.box(x,6,3,H-6,m,bevel=1) for x in range(1,W-2,(W-5)//4)]; top(p,S,0,4,W,4); p.box(0,H-8,W,3,m,bevel=1); [p.gem(ngon(x+1,3,2,6),g) for x in(1,W-4)]
    elif k=="pipes": [p.limb([(x,H-1),(x,H*q),(x+4,H*q-5),(x+9,H*q-5),(x+9,H-1)],[2.6]*5,mm,n=5) for x,q,mm in((3,.5,m),(W-15,.35,a),(W/2-6,.6,"steel"))]; [p.box(x,H-12,8,4,a,bevel=1.2) for x in(0,W/2-9,W-18)]
    elif k=="rack": [p.box(x,2,3,H-2,m,bevel=1.2) for x in(0,W-3)]; [p.box(0,y,W,3,m,bevel=1) for y in(2,H-8)]; [(p.poly([(x,5),(x+7,5),(x+8,H*.6),(x-1,H*.6)],[s,a,"night"][i%3],bevel=1.5),p.line([(x+3,3),(x+3,5)],"steel",5)) for i,x in enumerate(range(5,W-11,10))]
    elif k=="hedge": [p.poly(ngon(x,H-8-j%2*5,8,9,a=j),"leaf",bevel=2.5,base=2+j%2) for j,x in enumerate(range(6,W-3,7))]; [p.glow([(x,H-10-x%7)],g,halo=False) for x in range(5,W-4,6)]; p.box(0,H-6,W,6,m,bevel=1.5)
    elif k=="stones": [p.poly([(x,H-1),(x+1,H-h),(x+4,H-h-3),(x+8,H-h),(x+9,H-1)],m,bevel=2) for x,h in((0,14),(10,20),(20,12),(W-11,18))]; [p.glow([(x+4,H-h+1),(x+4,H-h+6)],g) for x,h in((10,20),(W-11,18))]
# name: painter, cells w, cells h, anchor, kind
PIECES={"bed":(bed,6,4,"floor"),"seat":(seat,2,3,"floor"),"table":(table,5,4,"floor"),"desk":(desk,5,5,"floor"),"cab":(cabinet,4,5,"floor"),"cabl":(cabinet,6,4,"floor"),"shelf":(shelf,5,7,"floor"),"plant":(plant,3,4,"floor"),"lamp":(lamp,2,6,"floor"),"crate":(crate,3,3,"floor"),"cratel":(crate,5,3,"floor"),"div":(screenp,5,4,"floor"),
 "flag":(banner,3,6,"wall"),"pic":(picture,5,3,"wall"),"pics":(picture,3,3,"wall"),"dial":(clockw,3,3,"wall"),"ledge":(wallshelf,5,3,"wall"),"sign":(signw,6,3,"wall"),"hang":(hlamp,3,3,"top")}
def S_(m,a,s,g,motif,legs,cap,bed,seat,desk,cab,plant,lamp,flag,dial,hang,crate,div,items): return dict(m=m,a=a,s=s,g=g,motif=motif,legs=legs,cap=cap,bed=bed,seat=seat,desk=desk,cab=cab,plant=plant,lamp=lamp,flag=flag,dial=dial,hang=hang,crate=crate,div=div,items=items.split())
SET=dict(
 engine=S_("iron","copper","cloth","fire",m_gear,"post","trim","bunk","crate","gauge","locker","tank","tube","flat","valve","cage","canister","pipes","gear tool cup jar"),
 dock=S_("steel","gold","blue","cyan",m_anchor,"cross","plain","bunk","stool","screen","locker","cactus","post","fork","window","strip","box","rack","model tool cup screen"),
 forge=S_("black","brass","crimson","fire",m_hammer,"slab","plain","mat","barrel","anvil","chest","brazier","hook","tail","mask","bowl","barrel","rack","ingot tool gear"),
 homes=S_("wood","brass","cloth","gold",m_house,"claw","round","frame","arm","write","drawers","flower","post","flat","clock","bowl","basket","fold","cup book plant bread"),
 market=S_("night","violet","flesh","pink",m_fish,"stem","round","hammock","stool","shop","glass","bonsai","tube","fork","mask","paper","basket","fold","jar bread mask cup vial"),
 races=S_("stone","copper","moss","blue",m_seven,"stem","trim","mat","cushion","shop","chest","urn","hook","tail","wreath","paper","sack","stones","mask shell cup skull bread"),
 garden=S_("moss","sand","leaf","green",m_leaf,"claw","horn","canopy","arm","write","arch","fern","stalk","point","wreath","vine","basket","hedge","plant jar cup shell"),
 cathedral=S_("ivory","gold","blue","gold",m_bell,"slab","trim","canopy","high","altar","arch","urn","tree","point","window","chand","books","rail","candle book scroll"),
 farm=S_("sand","leaf","sand","gold",m_wheat,"cross","plain","hammock","barrel","shop","glass","mushroom","stalk","fork","wreath","cage","sack","hedge","bread jar plant tool"),
 academy=S_("ivory","teal","teal","cyan",m_atom,"hover","round","pod","stool","scope","server","bonsai","orb","flat","clock","strip","books","fold","vial book screen skull"),
 archive=S_("violet","prec","night","violet",m_eye,"hover","horn","pod","cushion","write","arch","crystal","spire","tail","gem","crystal","books","stones","scroll book crystal"),
 bridge=S_("blue","gold","red","gold",m_star,"post","trim","frame","high","screen","server","urn","orb","point","clock","chand","box","rail","medal model book screen"),
 c1=S_("sand","red","cloth","fire",m_sun,"cross","plain","mat","cushion","shop","chest","cactus","hook","fork","mask","cage","sack","stones","jar cup tool skull"),
 c2=S_("iron","teal","night","violet",m_crystal,"hover","plain","pod","crate","screen","server","crystal","tube","flat","gem","strip","canister","pipes","crystal vial screen"),
 c3=S_("teal","ivory","blue","cyan",m_shell,"claw","round","canopy","cushion","write","arch","coral","orb","tail","window","paper","books","fold","shell book scroll cup"),
 c4=S_("wood","leaf","flesh","green",m_skull,"claw","horn","hammock","stool","shop","chest","mushroom","stalk","fork","mask","vine","basket","hedge","skull bread jar"),
 c5=S_("stone","crimson","crimson","gold",m_puppet,"slab","trim","canopy","high","altar","arch","brazier","tree","point","clock","chand","barrel","rail","bread cup candle medal"),
 c6=S_("sand","blue","ivory","white",m_feather,"slab","horn","mat","cushion","altar","arch","urn","hook","point","gem","bowl","basket","rail","scroll candle mask"),
 c7=S_("steel","copper","red","red",m_smile,"post","plain","bunk","stool","screen","locker","tank","tube","flat","window","strip","box","rack","screen vial book"),
 c8=S_("night","ivory","violet","blue",m_scale,"hover","trim","frame","high","scope","glass","urn","orb","fork","gem","chand","box","rail","medal mask cup scroll"),
 c9=S_("copper","red","black","fire",m_heart,"slab","plain","bunk","barrel","anvil","locker","tank","post","tail","valve","cage","canister","pipes","ingot gear tool"),
 c10=S_("prec","ivory","night","cyan",m_dial,"slab","horn","pod","high","altar","chest","crystal","spire","tail","clock","crystal","books","stones","candle skull scroll"),
 c11=S_("moss","brass","moss","red",m_spear,"cross","plain","bunk","crate","gauge","locker","brazier","post","fork","valve","cage","box","rack","tool medal cup"),
 c12=S_("ivory","brass","night","white",m_ring,"stem","round","frame","arm","write","drawers","flower","orb","flat","clock","strip","basket","fold","cup book plant mask"))
for i,k in enumerate(SET): SET[k]["seed"]=i*17+3
ALT=dict(engine=("screen write","drawers server","brazier cactus","post hook","barrel box","rack rail"),dock=("gauge write","server drawers","tank fern","tube orb","barrel canister","rail pipes"),forge=("gauge shop","locker drawers","tank urn","post tree","box sack","pipes rail"),homes=("shop screen","arch glass","bonsai fern","orb hook","books sack","rail rack"),market=("screen write","chest drawers","mushroom urn","hook post","barrel sack","rack rail"),races=("write altar","arch drawers","bonsai flower","post stalk","basket barrel","fold rack"),
 garden=("shop altar","chest drawers","flower mushroom","hook post","sack barrel","rail stones"),cathedral=("write scope","chest glass","flower brazier","post spire","box basket","fold stones"),farm=("write scope","chest drawers","flower fern","post hook","barrel basket","rail rack"),academy=("screen write","locker glass","fern tank","tube post","box canister","rail pipes"),archive=("scope altar","chest glass","mushroom urn","orb tree","box barrel","fold rail"),bridge=("write scope","glass drawers","bonsai fern","tree post","books barrel","fold rack"),
 c1=("anvil write","drawers locker","urn crystal","post tree","barrel basket","fold rack"),c2=("gauge write","locker drawers","tank mushroom","spire post","box barrel","stones rail"),c3=("altar scope","chest glass","crystal urn","stalk hook","basket sack","rail stones"),c4=("altar write","drawers glass","fern flower","hook spire","barrel sack","stones fold"),c5=("write shop","chest drawers","flower urn","post hook","sack box","fold rack"),c6=("write scope","chest drawers","brazier cactus","tree spire","sack books","stones fold"),
 c7=("gauge write","server drawers","crystal cactus","post orb","canister barrel","pipes rail"),c8=("write altar","server arch","crystal bonsai","spire tree","books canister","fold stones"),c9=("gauge screen","chest server","brazier urn","tube hook","barrel box","rack rail"),c10=("write scope","arch glass","urn mushroom","orb tree","box basket","fold rail"),c11=("screen write","chest drawers","tank cactus","hook tube","sack barrel","pipes stones"),c12=("shop screen","glass arch","bonsai mushroom","post tree","books box","rail stones"))   # desk, cab, plant, lamp, crate, div
MORE="table desk cab cabl shelf plant lamp crate cratel div pic pics ledge sign hang".split()
# 每个地方三款吊灯：第一款是原来的，后两款换外形不换料子。占位图，成品由 Codex 画
HANG=dict(bowl="paper cage",paper="bowl crystal",cage="bowl strip",strip="cage bowl",chand="bowl crystal",vine="paper crystal",crystal="chand cage")
GCOL={"fire":(150,84,36),"cyan":(50,120,140),"gold":(140,104,50),"pink":(140,50,96),"blue":(50,86,150),"green":(70,130,56),"violet":(104,50,150),"white":(120,124,140),"red":(140,40,36)}
WORD={"bed":"床","seat":"座位","table":"桌子","desk":"工作台","cab":"柜子","cabl":"长柜","shelf":"架子","plant":"摆设","lamp":"灯","crate":"箱子","cratel":"货箱","div":"隔断","flag":"旗","pic":"画","pics":"小画","dial":"挂饰","ledge":"搁板","sign":"招牌","hang":"吊灯"}
NOTE=dict(engine="每一颗螺丝都拧到底，再退半圈。让它喘气。",dock="漆是上个月补的，花纹是二十年前画的。",forge="自己打的，自己用，坏了自己骂。",homes="搬过三次家，每次都差点扔掉。",market="砍过价的。左边那条腿是赠品。",races="七个人一起做的，吵了七天。",garden="上面的叶子不是画的，是自己长出来的。",cathedral="擦得很亮，因为有人每天都来擦。",farm="闻起来像上午。",academy="有人在底下刻了公式，还算错了。",archive="你看它的时候，它也在看你。",bridge="钉死在甲板上。上一次没有钉，它飞了出去。",
 c1="沙子从缝里漏出来，漏了三百年。",c2="上面结着一层紫色的霜，摸起来是暖的。",c3="泡过海水，又晾干，字还在。",c4="看上去能吃。请不要吃。",c5="背面有一根很细的线，往上看不到头。",c6="摆得很正，对着太阳出来的方向。",c7="编号朝外，笑脸朝里。",c8="四条腿一样长。为了这个，开了三次会。",c9="碰一下，手心里会有心跳。",c10="灰尘落在上面的样子，像是还没有落下来。",c11="上面有人用刺刀刻了：“明天见。”",c12="一点灰都没有。可是没有人来擦过。")
SIG={}
def sig(place,name,w,h,kind="floor",n=1,light=None,text="",cycle=1.2):
    """register a big piece that exists in one place only; the painter gets the phase 0..1 of its movement"""
    def f(fn): SIG["sflx_%s_%s"%(place,name)]=dict(place=place,fn=fn,w=w,h=h,kind=kind,n=n,light=light,text=text,cycle=cycle); return fn
    return f
def write(out,dump,n,frames,w,h,kind,light,name,text,cycle=1.2,**k):
    D="/objects/sfl/set/"; a=Image.new("RGBA",(w*8*len(frames),h*8)); b=a.copy(); lit=False
    for i,q in enumerate(frames): x,y=q.im(),q.lit(); a.paste(x,(i*w*8,0)); b.paste(y,(i*w*8,0)); lit|=bool(y.getbbox())
    a.save(out+D+n+".png"); N=len(frames); fr={"frameGrid":{"size":[w*8,h*8],"dimensions":[N,1],"names":[[str(i) for i in range(N)]]},"aliases":{"default":"0"}}; dump(fr,out,D+n+".frames")
    t=":<frame>" if N>1 else ":0"; L=[{"image":n+".png"+t}]
    lit=k.pop("lit",lit)
    if lit: b.save(out+D+n+"_lit.png"); dump(fr,out,D+n+"_lit.frames"); L.append({"image":n+"_lit.png"+t,"fullbright":True})
    an={"floor":"bottom","roof":"bottom","wall":"background","top":"top"}[kind]; sp=[[x,y] for x in range(w) for y in range(h)]
    dump({"objectName":n,"rarity":"Common","printable":False,"category":"decorative","price":0,"description":text,"shortdescription":name,"race":"generic","inventoryIcon":n+".png:0","unbreakable":True,"smashable":False,**({"lightColor":list(light),"lightPosition":[w//2,h//2]} if light else {}),
      "orientations":[{"imageLayers":L,"imagePosition":[0,0],**({"frames":N,"animationCycle":cycle} if N>1 else {}),"spaces":sp,"anchors":[an],"renderLayer":"Object-%d"%(4 if kind=="wall" else 3 if w>=7 else 2)}],**k},out,D+n+".object")
def paint(key,pc,v=0):
    f,w,h,kind=PIECES[pc]; p=Pix(w*8,h*8); S=dict(SET[key])
    if v: S["seed"]+=v*53+v; S.update({k:q.split()[v-1] for k,q in zip(("desk","cab","plant","lamp","crate","div"),ALT[key])}); S["hang"]=HANG[S["hang"]].split()[v-1]
    f(p,S); return p
def run(out,dump):
    import sig_ark, sig_war
    os.makedirs(out+"/objects/sfl/set",exist_ok=True); import hub; T={d[0]:d[1] for d in hub.D}; T.update({k:v for k,v in zip(["c%d"%i for i in range(1,13)],("灰垩","方舟深层","潮下城","青冠丛林","第一千零一个王国","断翼圣山","大猿都市","天平站","铸星工坊","环墓","天喉星门","终律号"))})
    import interiors; own={r["object"]:r for r in interiors.rows("accents")}      # the long cabinets became Codex's one-off pieces, each with its own name and glow
    for key,S in SET.items():
        for pc,(f,w,h,kind) in PIECES.items():
            k={}
            if pc=="seat": k=dict(objectType="loungeable",sitFlipDirection=False,sitPosition=[8,14 if S["seat"]!="cushion" else 8],sitOrientation="sit",sitAngle=0)
            if pc=="bed": k=dict(objectType="loungeable",sitFlipDirection=False,sitPosition=[24,18],sitOrientation="lay",sitAngle=0,sitStatusEffects=["bed1"])
            lum=GCOL[S["g"]] if pc in("lamp","hang") else tuple(v//3 for v in GCOL[S["g"]]) if pc in("sign","desk") else None
            for v in range(3 if pc in MORE else 1):
                n="sfld_%s_%s%s"%(key,pc,v or ""); a=own.get(n); glow=a and a["has_lit"]=="1"
                write(out,dump,n,[paint(key,pc,v)],w,h,kind,tuple(c//2 for c in GCOL[S["g"]]) if glow else lum,a["name"] if a else T[key]+"的"+WORD[pc],NOTE[key],**k,**(dict(lit=glow) if a else {}))
    # 鱼缸旁的鱼食摊：占地和夜市柜台一样，单独一件，画面由 Codex 的成品图覆盖
    write(out,dump,"sfld_market_feed",[paint("market","desk")],5,5,"floor",tuple(v//3 for v in GCOL[SET["market"]["g"]]),"鱼食摊","三只料罐，一把量勺。招牌上写着：别喂手指。",lit=True)
    import teahouse; teahouse.run(out,dump)
    for n,q in SIG.items(): write(out,dump,n,frames(q),q["w"],q["h"],q["kind"],q["light"] and (GCOL.get(q["light"]) or q["light"]),T[q["place"]],q["text"],q["cycle"],**(dict(lit=True) if q["place"]=="dock" else {}))      # 船坞的大件都带亮层，没有光的先给空白
def frames(q):
    o=[]
    for i in range(q["n"]): p=Pix(q["w"]*8,q["h"]*8); q["fn"](p,i/q["n"]); o.append(p)
    return o
if __name__=="__main__":
    import sys
    a=sys.argv[1:]
    if a and a[0]=="sig":
        import sig_ark, sig_war; import decor as D; L=[]
        for n,q in D.SIG.items():
            if len(a)<2 or q["place"] in a[1:]: L+=[p.im() for p in frames(q)[:(2 if q["n"]>1 and len(a)>2 else 1)]]
        sheet(L,k=2,p="/tmp/sig.png")
    else: sheet([paint(k,pc).im() for k in (a or SET) for v in(0,1,2) for pc in (PIECES if not v else MORE)],k=2,p="/tmp/decor.png")
