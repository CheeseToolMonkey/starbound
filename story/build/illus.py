"""Story pictures, 480 x 270: stepped skies, hard-edged silhouettes in depth layers, the game's own ships and bosses as actors."""
import math,numpy as np
from PIL import Image,ImageDraw
from pix import *
import fleet,bosses
W,H=480,270
def pal(*h): return [hexc(q) for q in h]
def sky(cols,seed=1,stars=0):
    """ordered-dither bands from top to bottom"""
    n=len(cols)-1; y=np.linspace(0,n-.001,H)[:,None]*np.ones((1,W)); B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+.03; t=np.tile(B,(H//4+1,W//4+1))[:H,:W]; f=y%1; i=np.floor(y).astype(int)+((np.clip((f-.3)/.4,0,1))>t); a=np.zeros((H,W,4),np.uint8); a[...,:3]=np.array(cols)[np.clip(i,0,n)]; a[...,3]=255; im=Image.fromarray(a); d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    for _ in range(stars):
        x,y=int(r.integers(W)),int(r.integers(H)); c=[(120,130,170),(180,190,220),(255,250,235)][int(r.integers(3))]; d.point((x,y),fill=c)
        if r.random()<.08: d.line([(x-2,y),(x+2,y)],fill=c); d.line([(x,y-2),(x,y+2)],fill=c)
    return im
def disc(im,x,y,r,cols,shade=(-.5,-.6)):
    """planet or sun in clean bands"""
    Y,X=np.mgrid[0:H,0:W]; u,v=(X-x)/r,(Y-y)/r; k=u*u+v*v<=1; q=u*shade[0]+v*shade[1]+np.sqrt(np.clip(1-u*u-v*v,0,1))*.6; i=np.clip(((q+.6)/1.75*len(cols)).astype(int),0,len(cols)-1); a=np.array(im); a[k,:3]=np.array(cols)[i[k]]; return Image.fromarray(a)
def rings(im,x,y,rs,col,ry=1):
    d=ImageDraw.Draw(im); [d.ellipse([x-r,y-r*ry,x+r,y+r*ry],outline=col) for r in rs]; return im
def ridge(im,y,amp,col,seed,edge=None,rough=.55,step=1,jag=0):
    """a silhouette of land; edge = lit rim"""
    r=np.random.default_rng(seed); n=9; h=np.zeros(W); f=2.
    for o in range(6): p=r.uniform(-1,1,int(f)+3); h+=np.interp(np.linspace(0,f,W),np.arange(len(p)),p)*rough**o; f*=2
    h=(y+h*amp/1.6); h=(h//step*step).astype(int); d=ImageDraw.Draw(im)
    for x in range(W): d.line([(x,h[x]),(x,H)],fill=col); edge and d.line([(x,h[x]),(x,h[x]+(1 if x%3 else 2))],fill=edge)
    return h
def put(im,q,x,y,dark=0,tint=(10,10,24),flip=False,z=1):
    if flip: q=q.transpose(0)
    if z!=1: q=q.resize((int(q.width*z),int(q.height*z)),0)
    if dark: a=np.array(q).astype(float); a[...,:3]=a[...,:3]*(1-dark)+np.array(tint)*dark; q=Image.fromarray(a.astype("uint8"))
    c=Image.new("RGBA",(W,H)); c.paste(q,(int(x),int(y))); im.alpha_composite(c); return im
def beams(im,pts,col,a=60):
    c=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(c); [d.polygon(p,fill=(*col,a)) for p in pts]; im.alpha_composite(c); return im
def boss(k,t=0,cast=0,w=480,h=560,only=None):
    q=bosses.compose(k,t=t,cast=cast,W=w,H=h); return q.crop(q.getbbox())
def hero(s=1,col="0a0a14",rim=None,arm=None):
    """the player from behind"""
    p=Pix(22,40); c=hexc(col); d=Image.new("RGBA",(22,40)); q=ImageDraw.Draw(d); q.ellipse([6,0,15,10],fill=c); q.polygon([(6,10),(15,10),(18,20),(17,27),(5,27),(4,20)],fill=c); q.polygon([(5,26),(16,26),(17,39),(12,39),(11,30),(9,39),(4,39)],fill=c)
    if arm: q.line([(16,13),(16+arm[0],13+arm[1])],fill=c,width=4)
    if rim:
        a=np.array(d); k=a[...,3]>0; e=k&~np.roll(k,1,1); a[e]=(*hexc(rim),255); d=Image.fromarray(a)
    return d.resize((22*s,40*s),0)
def flames(im,P,cols=("1c3f9c","3c86ee","96ccff","f4fcff"),seed=1):
    d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    for x,y,h,w in P:
        for k,s in zip(cols,(1,.72,.45,.2)):
            n=6; L=[(x-w*s,y)]+[(x-w*s+2*w*s*i/n,y-h*s*(1-abs(i/n-.5)*1.4)*r.uniform(.55,1.2)) for i in range(1,n)]+[(x+w*s,y)]; d.polygon(L,fill=hexc(k))
    return im
def ship(n): return fleet.cached(n)[0]
def tower(d,x,y,w,h,col,lit,win=None,top=0,r=None):
    d.rectangle([x,y,x+w,y+h],fill=col); d.line([(x,y),(x,y+h)],fill=lit); d.line([(x,y),(x+w,y)],fill=lit)
    if win:
        for j in range(y+5,y+h-4,7):
            for i in range(x+4,x+w-3,6):
                if r.random()<.45: d.rectangle([i,j,i+2,j+2],fill=win[int(r.integers(len(win)))])
I={}
def pic(k):
    def f(fn): I[k]=fn; return fn
    return f
@pic("ark")
def _():
    im=sky(pal("06060f","0b0b1c","14122c","241b40","3a2450"),3,150); disc_=disc(im,410,60,44,pal("120f22","1f1a38","33284f","544070","86609a")); im=disc_
    a=fleet.cached("ark_short")[0]; q=a.resize((a.width//9,a.height//9),1); q=np.array(q); q[...,3]=(q[...,3]>120)*255; q=Image.fromarray(q).rotate(-7,expand=True,resample=0); put(im,q,-20,46,.25,(20,20,60)); r=np.random.default_rng(5)
    flames(im,[(30+i*22+int(r.integers(-6,6)),108+i*3+int(r.integers(-16,18)),int(r.integers(26,64)),int(r.integers(6,13))) for i in range(19)]); d=ImageDraw.Draw(im)
    for _ in range(90): x,y=int(r.integers(W)),int(r.integers(30,200)); d.point((x,y),fill=pal("3c86ee","96ccff","f4fcff")[int(r.integers(3))])
    return im
@pic("bridge")
def _():
    im=sky(pal("04040c","0a0c20","141a3a","26386a"),7,130); flames(im,[(60+i*48,206,90+18*(i%3),26) for i in range(9)],seed=4); p=Pix(W,H,"x")
    for x in(0,84,168): p.poly([(x,0),(x+12,0),(x+18,196),(x+4,196)] if x else [(0,0),(16,0),(26,196),(0,196)],"iron",bevel=3)
    p.poly([(0,0),(239,0),(239,18),(120,26),(0,34)],"iron",bevel=4); p.poly([(0,190),(239,184),(239,269),(0,269)],"night",bevel=4); p.poly([(120,184),(239,180),(239,206),(140,212)],"iron",bevel=3); p.line([(0,192),(239,186)],"blue",6); [p.glow([(x,200),(x+14,199)],"blue",halo=False) for x in(30,64,98)]; p.sym=None
    p.poly([(196,212),(204,150),(222,132),(258,132),(276,150),(284,212)],"iron",bevel=5); p.poly([(208,206),(214,156),(228,142),(252,142),(266,156),(272,206)],"night",bevel=3); im.alpha_composite(p.im())
    h=hero(1,"05050c","4b84c4").resize((44,80),0).rotate(64,expand=True,resample=0); put(im,h,250,202); put(im,hero(2,"05050c","4b84c4"),60,176); return im
@pic("hand")
def _():
    im=sky(pal("0a0810","1c141c","3a2a26","6b4a32","a87a44"),2,40); im=disc(im,240,120,70,pal("a87a44","c99a54","e8c878","fbeab0"),(0,0)); rings(im,240,150,range(80,250,34),(255,226,140),.45)
    for i in sorted(range(12),key=lambda i:math.sin(i/12*6.283)):
        a=i/12*6.283+.26; x,y=240+200*math.cos(a),150+88*math.sin(a); s=.75+.4*(math.sin(a)+1)/2; w=int(26*s); q=Pix(60,66); lit=i!=9; m="gold" if lit else "night"; q.poly([(22,6),(37,6),(42,30),(52,52),(7,52),(17,30)],m,bevel=6); q.poly([(5,50),(54,50),(54,56),(5,56)],m,bevel=2); q.ball(29,58,5,"ivory" if lit else "night"); q.line([(16,34),(43,34)],m,6); put(im,q.im(),x-30*s,y-33*s,0,z=s)
    put(im,hero(3,"0a0610","f8dd80",(5,-9)),206,122); ridge(im,252,5,hexc("0a0610"),3); return im
@pic("c1")
def _():
    im=sky(pal("26304a","4a5670","8a8c94","c8bfa8","e8dcc0"),4,30); im=disc(im,380,70,34,pal("8a8c94","b8b4a8","e8dcc0","fbf6e6")); ridge(im,170,26,hexc("a8a08e"),5,hexc("d8ceb4")); put(im,ship("dread"),-240,-40,.55,(138,140,148),z=.3) if 0 else None; put(im,ship("destroyer"),40,20,.5,(150,146,142),z=.5)
    ridge(im,196,18,hexc("cfc6ae"),9,hexc("f4ecd6")); import machines; put(im,machines.plow(),230,96,.25,(168,160,142),flip=True,z=.6); ridge(im,226,14,hexc("e6dec8"),12,hexc("fffaea")); put(im,hero(1,"1c1a22"),110,186); r=np.random.default_rng(3); d=ImageDraw.Draw(im); [d.line([(x,y),(x+int(r.integers(8,30)),y-1)],fill=hexc("f4ecd6")) for x,y in zip(r.integers(0,W,60),r.integers(150,260,60))]; return im
@pic("c2")
def _():
    im=sky(pal("0a0812","1c0e1e","341626","57222f"),2); p=Pix(W,H,"x")
    for d,(x,y,w,h) in enumerate(((186,60,34,112),(132,46,42,146),(62,26,54,190),(-26,0,74,246))):
        p.box(x,y,w,h,"iron",c=6,bevel=4); p.box(x+6,y+10,w-12,h-34,"black",c=5,bevel=2); c="violet" if d%2 else "cyan"; p.poly([(x+w/2,y+18),(x+w-10,y+30),(x+w-12,y+h-34),(x+12,y+h-34),(x+10,y+30)],"violet" if d%2 else "teal",bevel=3,base=2); p.ball(x+w/2,y+38,w*.13,"night"); p.poly([(x+w*.36,y+44),(x+w*.64,y+44),(x+w*.68,y+h-40),(x+w*.32,y+h-40)],"night",bevel=2); p.glow([(x+10,y+h-14),(x+w-10,y+h-14)],c,w=2)
        for j in range(3): bosses.shard(p,x+8+j*w*.36,y+h-20,18+d*7+j*5,6+d*2,-.35+j*.3) if d%2 else None
    im.alpha_composite(p.im()); beams(im,[[(240,60),(160,270),(320,270)]],(166,80,230),46); put(im,boss("watcher"),190,40,.1,z=1) ; d=ImageDraw.Draw(im); d.rectangle([0,250,W,H],fill=hexc("120810")); put(im,hero(1,"08040c","c78bd6"),232,222); return im
@pic("c3")
def _():
    im=sky(pal("5fb8c4","2f86a4","1c5a84","123a64","0a2040"),1); beams(im,[[(60+i*90,0),(90+i*90,0),(20+i*110,270),(-60+i*110,270)] for i in range(5)],(200,250,250),26); ridge(im,214,20,hexc("0f3050"),8)
    for x,y,r,s in((96,206,64,3),(392,214,74,4),(240,226,112,5)):
        d=ImageDraw.Draw(im); c=Image.new("RGBA",(W,H)); e=ImageDraw.Draw(c); e.pieslice([x-r,y-r,x+r,y+r],180,360,fill=(150,230,240,54)); im.alpha_composite(c); q=np.random.default_rng(s); n=int(r/13)
        for i in range(-n,n+1):
            w=12; h=int((r*r-(i*13)**2)**.5*q.uniform(.45,.82)) if abs(i*13)<r-6 else 0
            if h>8:
                X=x+i*13-6; tower(d,X,y-h,w,h,hexc("16405e"),hexc("3a8aa8"),pal("ffe48a","ffb45c","9af2ea"),r=q); d.polygon([(X-5,y-h),(X+w+5,y-h),(X+w+1,y-h-4),(X+1,y-h-4)],fill=hexc("a32b2b"))
        d.arc([x-r,y-r,x+r,y+r],180,360,fill=hexc("d8f2fa"),width=2); d.arc([x-r+6,y-r+6,x+r-6,y+r-6],200,240,fill=hexc("ffffff"),width=2); d.rectangle([x-r-6,y,x+r+6,y+7],fill=hexc("1e6670")); d.line([(x-r-6,y),(x+r+6,y)],fill=hexc("6cbfb4"))
    ridge(im,246,10,hexc("071528"),12,hexc("1e4a68")); d=ImageDraw.Draw(im); r=np.random.default_rng(6)
    for _ in range(46): x,y=int(r.integers(W)),int(r.integers(20,190)); d.polygon([(x,y),(x+5,y-2),(x+8,y),(x+5,y+2)],fill=hexc("0e3a5c")); d.line([(x-2,y-2),(x,y),(x-2,y+2)],fill=hexc("0e3a5c"))
    put(im,ship("frigate"),20,18,.45,(28,90,132),z=.4); return im
@pic("c4")
def _():
    im=sky(pal("0e2a24","1b4d35","3a7a48","7aae58","cfe08a"),1); im=disc(im,250,170,60,pal("95c055","c4d878","eaf0a8","fbffe0"),(0,0)); beams(im,[[(230+i*8,150),(236+i*8,150),(40+i*90,-10),(-20+i*90,-10)] for i in range(6)],(234,240,168),30); p=Pix(W,H)
    for x,w,m in((60,30,"moss"),(400,36,"moss"),(170,16,"leaf"),(330,18,"leaf")): p.limb([(x-w,280),(x,190),(x+w*.2,90),(x-w*.5,-12)],[w*.9,w*.55,w*.45,w*.7],m,base=2,rings=14)
    for P_ in([(60,120),(120,86),(190,92)],[(398,100),(340,60),(270,70)],[(60,60),(20,30),(-10,34)],[(404,150),(450,120),(490,124)]): p.limb(P_,[8,5,2],"moss",base=2)
    r=np.random.default_rng(4)
    for x,y in((120,82),(190,90),(338,58),(268,68),(30,30),(452,118),(230,20),(90,10),(380,8),(160,16),(310,14)):
        for _ in range(9): a=r.uniform(0,6.28); X,Y=x+r.integers(-34,34),y+r.integers(-14,16); p.poly(rot([(X-13,Y),(X,Y-6),(X+13,Y),(X,Y+6)],a*.3,(X,Y)),"leaf",bevel=2,base=int(r.integers(2,5)),split=1)
    im.alpha_composite(p.im()); ridge(im,232,10,hexc("0a1a18"),5,hexc("307140")); q=boss("gourmet"); put(im,q,150,62,.2,(10,42,30),z=.75); ridge(im,250,8,hexc("060f10"),8,hexc("1b4d35")); put(im,hero(1,"04080a","95c055"),86,212); return im
@pic("c5")
def _():
    im=sky(pal("1e2a5a","4a4a8a","a86a8a","ee9a6a","ffd890"),2,20); im=disc(im,110,150,34,pal("ee9a6a","ffc070","ffe8a0","fffbe0"),(0,0)); ridge(im,196,20,hexc("6a4a72"),3,hexc("c88a84")); p=Pix(W,H)
    for x,y,w,h in((210,120,34,120),(250,84,48,160),(306,56,40,190),(352,100,56,140),(414,130,30,110)):
        p.box(x,y,w,h,"stone",bevel=3); [p.box(i,y-7,7,9,"stone",bevel=1.5) for i in range(x-2,x+w-3,11)]; p.poly([(x-3,y-6),(x+w/2,y-30-w*.6),(x+w+2,y-6)],"crimson",bevel=3,split=1); p.gem([(x+w/2-3,y+26),(x+w/2,y+20),(x+w/2+3,y+26),(x+w/2+3,y+36),(x+w/2-3,y+36)],"gold",rim="stone"); p.line([(x+w/2,y-30-w*.6),(x+w/2,y-44-w*.6)],"stone",2,on=False); p.poly([(x+w/2,y-44-w*.6),(x+w/2+14,y-40-w*.6),(x+w/2,y-36-w*.6)],"gold",bevel=1.5)
    im.alpha_composite(p.im()); ridge(im,232,8,hexc("2a1c34"),7,hexc("8a5a5a")); d=ImageDraw.Draw(im); 
    for x in(227,274,326,380,429): d.line([(330+(x-330)*.5,0),(x,70 if x!=326 else 14)],fill=hexc("dc9cff"))
    q=Pix(150,60,"x"); q.box(6,24,138,11,"wood",c=3,bevel=3); q.box(68,2,14,54,"wood",c=3,bevel=3); q.gem([(74.5,20),(81,30),(74.5,39),(69,30)],"violet",rim="gold"); put(im,q.im(),256,-24); r=np.random.default_rng(1)
    for i in range(26): x=int(r.integers(0,200)); d.line([(x,238+i%9),(x+1,226+i%9)],fill=hexc("120c18")); d.rectangle([x-1,236+i%9,x+2,244+i%9],fill=hexc("120c18")); d.point((x,235+i%9),fill=hexc("f0402e"))
    ridge(im,252,5,hexc("0e0a14"),9); put(im,hero(1,"08060c","ffd890"),170,214); return im
@pic("c6")
def _():
    im=sky(pal("2a4a8a","5a86c0","a8c8e0","f0e0c8","ffd8a0"),3); q=boss("echo"); put(im,q,100,-34,.45,(240,214,180),z=1); p=Pix(W,H,"x")
    for i in range(6): y=116+i*24; w=36+i*34; m="sand" if i%2 else "bone"; p.poly([(239,y),(239-w,y),(239-w-7,y+25),(239,y+25)],m,bevel=4); p.line([(239-w,y+2),(239,y+2)],"gold",5); [p.box(int(239-w+10+j*20),y+8,9,15,"night",c=2,bevel=1) for j in range((w-20)//20)]
    p.poly([(239,112),(226,112),(196,262),(239,262)],"ivory",bevel=3); [p.line([(226-(y-112)*.2,y),(239,y)],"ivory",2) for y in range(118,262,6)]; im.alpha_composite(p.im()); c=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(c); r=np.random.default_rng(3)
    for x in range(-20,W+20,18): R=int(r.integers(12,26)); y=250+int(r.integers(-8,12))-(abs(x-240)>150)*24; d.ellipse([x-R,y-R*.7,x+R,y+R*.7],fill=(255,250,238,255)); d.ellipse([x-R+3,y-R*.7+6,x+R+3,y+R*.7+6],fill=(222,214,216,255))
    im.alpha_composite(c); put(im,hero(1,"1a1424","fffbe8"),229,206); d=ImageDraw.Draw(im); [d.line([(x,y),(x+4,y-3),(x+8,y)],fill=hexc("3a3050")) for x,y in((60,60),(84,72),(44,84),(400,50),(424,66),(380,80))]; return im
@pic("c7")
def _():
    im=sky(pal("0a0c18","141a30","2a2c48","5a3444","a83a34"),3); d=ImageDraw.Draw(im); r=np.random.default_rng(8)
    for x in range(0,W,26): h=int(r.integers(70,150)); tower(d,x,270-h,25,h,hexc("1a1c30"),hexc("34365a"),pal("cf4b35","5a3444"),r=r)
    beams(im,[[(70,270),(78,270),(190,-10),(120,-10)],[(410,270),(402,270),(350,-10),(280,-10)]],(255,154,92),50); p=Pix(300,190); p.box(0,0,300,190,"iron",c=8,bevel=6); p.box(10,10,280,170,"black",bevel=2); [p.rivets([(4,y),(294,y)],"iron") for y in range(12,184,16)]; put(im,p.im(),90,14); q=boss("speaker"); q=q.crop((40,50,q.width-40,214)).crop((0,0,250,164)); a=np.array(q).astype(float); a[1::3,:,:3]*=.55; put(im,Image.fromarray(a.astype("uint8")),118,28,.12,(120,20,20))
    d=ImageDraw.Draw(im)
    for x in range(0,W,40): h=int(r.integers(20,64)); tower(d,x,270-h,38,h,hexc("0c0c18"),hexc("28293d"),pal("ffe48a","cf4b35"),r=r)
    for i in range(34): x=i*14+int(r.integers(5)); d.ellipse([x,250,x+6,256],fill=hexc("050409")); d.rectangle([x-1,256,x+7,270],fill=hexc("050409"))
    put(im,hero(1,"050409","f0402e"),232,226); return im
@pic("c8")
def _():
    im=sky(pal("04060f","0a1024","14204a","2a3a74"),5,170); im=disc(im,240,330,150,pal("0a1024","1e3470","2f559e","4b84c4","82b8e0"),(0,-1)); p=Pix(W,H,"x"); p.poly([(239,20),(230,40),(226,190),(206,226),(239,232)],"brass",bevel=4); p.poly([(239,30),(120,52),(60,40),(50,48),(118,64),(239,48)],"gold",bevel=3); p.ball(239,40,14,"gold"); p.gem(ngon(239,40,7,14),"cyan",rim="gold"); p.poly([(239,2),(232,14),(239,28)],"gold",bevel=2)
    for x in(16,54,96): bosses.chain(p,(56,48),(x,140),"brass",6)
    p.poly([(4,140),(108,140),(98,164),(70,178),(42,178),(14,164)],"gold",bevel=5,grad=1); r=np.random.default_rng(2)
    for x in range(14,98,9): h=int(r.integers(14,40)); p.box(x,140-h,8,h,"ivory",bevel=1.5); [p.glow([(x+3,y),(x+4,y)],"gold",halo=False) for y in range(144-h,136,6)]
    p.poly([(22,140),(28,112),(56,98),(84,112),(90,140)],"teal",bevel=4,base=4) if 0 else None; im.alpha_composite(p.im()); put(im,ship("frigate"),180,196,z=.28); put(im,ship("destroyer"),330,186,.3,flip=True,z=.22); put(im,ship("gunboat"),8,196,.3,z=.4); return im
@pic("c9")
def _():
    im=sky(pal("120810","2c0a18","5a1420","a83018","f4781e"),2); d=ImageDraw.Draw(im); r=np.random.default_rng(6); p=Pix(W,H)
    for x,h,w in((10,150,26),(60,190,34),(390,180,30),(440,140,36)): p.box(x,270-h,w,h,"iron",c=3,bevel=4); p.box(x-3,266-h,w+6,8,"copper",bevel=2); [p.glow([(x+6,y),(x+w-7,y)],"fire",halo=False) for y in range(286-h,250,22)]
    p.limb([(100,-10),(120,40),(190,60)],[10,9,7],"iron",rings=6); p.limb([(400,-10),(370,30),(320,56)],[10,9,7],"iron",rings=6); p.poly([(182,50),(200,56),(196,80),(184,76)],"copper",bevel=2); p.poly([(312,48),(328,50),(322,76),(310,72)],"copper",bevel=2); im.alpha_composite(p.im()); put(im,ship("destroyer"),150,56,.3,(90,20,24),z=.28); put(im,boss("forge"),70,62,.05)
    for x in range(-10,W,34): y=246+int(r.integers(-3,4)); d.polygon([(x,270),(x+4,y),(x+16,y-3),(x+30,y+2),(x+36,270)],fill=hexc("ffc64a")); d.polygon([(x+6,270),(x+10,y+6),(x+24,y+6),(x+28,270)],fill=hexc("fffbd0"))
    p=Pix(W,H); p.box(150,236,180,9,"iron",bevel=2); im.alpha_composite(p.im()); put(im,hero(1,"08040a","ffc64a"),229,197); [d.point((int(r.integers(W)),int(r.integers(H))),fill=hexc("ffc64a")) for _ in range(120)]; return im
@pic("c10")
def _():
    im=sky(pal("04060e","08101f","0e2636","14414f"),4,60); q=boss("shadow",t=1.3); d_=q; put(im,d_,240-q.width//2,6,.08); p=Pix(W,H,"x")
    for i,(x,w,h) in enumerate(((150,34,44),(84,46,60),(2,60,82))): y=262-i*2; p.poly([(x,y),(x,y-h+12),(x+8,y-h),(x+w-8,y-h),(x+w,y-h+12),(x+w,y)],"prec",bevel=4,grad=1); p.poly([(x+8,y-8),(x+8,y-h+16),(x+w/2,y-h+8),(x+w-8,y-h+16),(x+w-8,y-8)],"night",bevel=2); p.glow([(x+w/2,y-h+16),(x+w/2,y-14)],"cyan"); p.glow([(x+w/2-6,y-h*.55),(x+w/2+6,y-h*.55)],"cyan",halo=False); [p.ball(x+w*.3+j*6,y-2,2.5,k) for j,k in enumerate(("red","ivory","red"))]
    im.alpha_composite(p.im()); d=ImageDraw.Draw(im); d.rectangle([0,256,W,H],fill=hexc("060a14")); [d.line([(0,y),(W,y)],fill=hexc("14414f")) for y in(256,262)]; put(im,hero(1,"02040a","9af2ea"),229,222); return im
@pic("c11")
def _():
    im=sky(pal("0a0612","240a1c","5a1424","a83a34","ee9a5c"),6,60); d=ImageDraw.Draw(im); r=np.random.default_rng(9)
    im=disc(im,240,96,86,pal("16060f","2c0a18","4c1020"),(0,0)); rings(im,240,96,(87,88,92,93,94,100),hexc("ffc64a")); put(im,ship("dread"),-200,-60,.35,(60,16,30),z=.36); 
    for n,x,y,z,f in(("destroyer",20,60,.24,0),("destroyer",350,40,.26,1),("gunboat",130,30,.32,0),("gunboat",300,104,.3,1),("frigate",60,120,.24,0),("frigate",390,120,.22,1),("transport",210,16,.22,1)): put(im,ship(n),x,y,.3,(60,16,30),flip=bool(f),z=z)
    d=ImageDraw.Draw(im); [(d.line([(a:=int(r.integers(W)),b:=int(r.integers(20,170))),(a+int(r.integers(-60,60)),b+int(r.integers(-16,16)))],fill=pal("ff9a5c","9af2ea","ffe48a")[int(r.integers(3))])) for _ in range(26)]
    for f in range(5): put(im,bosses.burst(80,seed=f+3)[1+f%3],int(r.integers(20,400)),int(r.integers(10,110)))
    p=Pix(W,H)
    for x,h in((60,140),(228,180),(400,150)): p.poly([(x-22,269),(x-10,269-h),(x+10,269-h),(x+22,269)],"iron",bevel=4,split=1); p.poly([(x-16,271-h),(x,240-h),(x+16,271-h)],"gold",bevel=3,split=1); p.gem([(x,246-h+6),(x+6,262-h),(x,272-h+4),(x-6,262-h)],"fire",rim="gold"); [p.box(x-13-i*2,280-h+i*34,27+i*4,7,"steel",bevel=2) for i in range(4)]
    im.alpha_composite(p.im()); ridge(im,254,6,hexc("0a0610"),4,hexc("a83a34")); put(im,hero(1,"060309","ee9a5c"),140,218); return im
@pic("c12")
def _():
    im=sky(pal("06060f","0f0d1e","1e1a34","3a3054","7a5a6a","d8b080"),5,80); put(im,boss("heng"),240-boss("heng").width//2,-26,.12,(30,26,52)); d=ImageDraw.Draw(im); r=np.random.default_rng(12)
    for lay,(c,l,hh) in enumerate((("2a2444","4a3e6a",(60,110)),("171428","332a4c",(24,60)))):
        for x in range(-6,W,30+lay*14):
            if lay==0 and 190<x<270: continue
            h=int(r.integers(*hh))*(1 if abs(x-230)>70 else .6); h=int(h); tower(d,x,270-h,28+lay*12,h,hexc(c),hexc(l),pal("ffe48a","f0b43c","fffbd8"),r=r)
    d.polygon([(214,270),(236,196),(246,196),(268,270)],fill=hexc("d8b080")); d.polygon([(226,270),(239,196),(243,196),(256,270)],fill=hexc("fbeab0")); put(im,hero(1,"0a0812","fffbd8"),230,214); return im
@pic("dawn")
def _():
    im=sky(pal("141a3a","2a3a74","6a6a9a","e09a7a","ffd890"),6,70); im=disc(im,240,210,60,pal("ffc070","ffd890","fff0b8","fffdf0"),(0,0)); beams(im,[[(240,210),(240+math.cos(a)*400,210+math.sin(a)*400),(240+math.cos(a+.07)*400,210+math.sin(a+.07)*400)] for a in np.linspace(3.2,6.2,11)],(255,240,184),40)
    a=fleet.cached("ark_short")[0]; q=a.resize((a.width//10,a.height//10),1); q=np.array(q); q[...,3]=(q[...,3]>120)*255; put(im,Image.fromarray(q),10,40,.1,(60,50,90)); [put(im,ship(n),x,y,.15,(60,50,90),z=z) for n,x,y,z in(("frigate",60,150,.2),("destroyer",330,150,.16),("gunboat",150,176,.2))]; ridge(im,238,12,hexc("2a2444"),3,hexc("e09a7a")); ridge(im,254,5,hexc("120e20"),7); [put(im,hero(1,"0a0812","ffd890"),x,218+dy) for x,dy in((180,4),(206,0),(232,2),(258,0),(284,4))]; return im
@pic("end_dark")
def _():
    im=sky(pal("04040a","0a0a16","14121f","241c22","3a2a22"),21,220); d=ImageDraw.Draw(im); r=np.random.default_rng(4); p=Pix(W,H)
    for i in range(13):
        a=i/13*6.283+.1; k=1+.16*(i%4==0)+.1*(i%5==2); x,y=240+118*k*math.cos(a),112+104*k*math.sin(a); L=[(-15,-10),(13,-12),(17,8),(-11,12)]; p.poly(rot([(x+u,y+v) for u,v in L],a+1.57+.2*(i%3),(x,y)),"iron" if i%3 else "steel",bevel=4); i%3 or p.glow([(x-3,y),(x+4,y)],"gold",halo=False)
    im.alpha_composite(p.im()); d=ImageDraw.Draw(im)
    for _ in range(900):
        x=int(r.normal(240,46+0)); y=int(r.integers(20,262)); w=abs(x-240)<14+y*.42
        if w: d.line([(x,y),(x,y+int(r.integers(1,5)))],fill=pal("a87a44","e8c878","6b4a32")[int(r.integers(3))])
    ridge(im,238,14,hexc("6b4a32"),4,hexc("e8c878")); ridge(im,252,6,hexc("241812"),8,hexc("a87a44")); put(im,hero(1,"08060a","e8c878"),190,212); put(im,hero(1,"08060a","e8c878"),268,214); return im
@pic("end_home")
def _():
    im=sky(pal("070a1e","12204a","2a4a8a","6a9ac8","c8ecf0"),9,120); im=disc(im,330,112,78,pal("6cbfe0","a8e4f4","e0fafc","ffffff"),(0,0)); beams(im,[[(330,112),(330+math.cos(a)*420,112+math.sin(a)*420),(330+math.cos(a+.08)*420,112+math.sin(a+.08)*420)] for a in np.linspace(0,6.28,17)],(210,250,255),34); p=Pix(W,H)
    for i in range(24): a=i/24*6.283; b=a+.235; p.poly([(330+R*math.cos(q),112+R*math.sin(q)) for R,q in((80,a),(98,a),(98,b),(80,b))],"steel" if i%2 else "gold",bevel=3)
    im.alpha_composite(p.im()); d=ImageDraw.Draw(im)
    for k in range(5):
        for j in range(9-k): x=292-k*0-j*(34+k*3); y=112+(k-2)*22+(k-2)*j*2.4; z=.045+j*.013; put(im,ship("frigate" if (j+k)%3 else "transport"),x-j*4,y-6,.18,(90,140,190),z=z)
    ridge(im,246,8,hexc("0c1430"),4,hexc("4a7ab0")); [put(im,hero(1,"060a1a","c8ecf0"),x,212) for x in(60,84,112)]; return im
@pic("end_crown")
def _():
    im=sky(pal("080204","1c060a","3a0c14","6a1a1c"),8,30); q=boss("heng"); put(im,q,240-q.width//2,-90,.55,(70,14,20),z=1); p=Pix(W,H,"x"); p.poly([(239,96),(214,104),(206,140),(200,232),(239,232)],"obsid" if "obsid" in RAMP else "black",bevel=5,base=2); p.poly([(239,72),(228,96),(239,112)],"gold",bevel=3); p.poly([(206,168),(184,172),(184,184),(204,186)],"black",bevel=3,base=3); p.glow([(210,118),(207,160)],"red"); 
    for i,y in enumerate((232,242,252)): p.poly([(239,y),(196-i*26,y),(186-i*26,y+11),(239,y+11)],"black",bevel=3,base=3); p.line([(196-i*26,y+1),(239,y+1)],"gold",5)
    p.sym=None
    for x in range(12,180,28):
        for X in(x,479-x): h=70+x*.5; p.box(X-6,232-h,13,h,"black",c=3,bevel=3,base=2); p.glow([(X,240-h),(X,216)],"red",halo=False)
    im.alpha_composite(p.im()); d=ImageDraw.Draw(im); d.rectangle([0,263,W,H],fill=hexc("0a0204")); h=hero(1,"060103","f0402e"); put(im,h.resize((33,60),0).crop((0,0,33,46)),223,142); d=ImageDraw.Draw(im); d.rectangle([220,184,259,198],fill=hexc("060103")); d.rectangle([222,198,230,226],fill=hexc("060103")); d.rectangle([249,198,257,226],fill=hexc("060103")); [d.rectangle([x,155,x+2,156],fill=hexc("ffb0a0")) for x in(236,242)]; return im
@pic("end_name")
def _():
    im=sky(pal("06060f","101026","1e1c3c","38304c"),12,170); r=np.random.default_rng(16); d=ImageDraw.Draw(im)
    for lay,(c,l,hh) in enumerate((("1c1834","342c54",(70,140)),("110f22","28234a",(36,90)))):
        for x in range(-6,W,34+lay*12):
            h=int(r.integers(*hh)); tower(d,x,236-h,32+lay*10,h,hexc(c),hexc(l),None); n=.5*(1-x/W)**1.5
            for j in range(236-h+6,230,8):
                for i in range(x+4,x+28,6):
                    if r.random()<n: d.rectangle([i,j,i+2,j+3],fill=hexc("ffe48a"))
    d.rectangle([0,234,W,H],fill=hexc("0a0916")); d.line([(0,234),(W,234)],fill=hexc("38304c")); c=Image.new("RGBA",(W,H)); e=ImageDraw.Draw(c); e.polygon([(330,-4),(350,-4),(412,248),(268,248)],fill=(255,236,170,44)); e.ellipse([266,238,414,258],fill=(255,236,170,60)); im.alpha_composite(c); p=Pix(W,H); p.box(318,226,46,6,"wood",bevel=2); [p.box(x,232,5,18,"wood",bevel=1.5) for x in(322,355)]
    p.poly([(322,226),(326,214),(352,212),(362,226),(364,244),(354,238),(346,246),(340,230)],"night",bevel=3,base=3); p.line([(326,215),(352,213)],"gold",5); im.alpha_composite(p.im()); put(im,hero(1,"05050c","ffe48a"),212,206); [put(im,hero(1,"05050c","6a5f8c"),x,206+x%3) for x in(36,62,92,120,150)]; return im
def save(out):
    import os; P="/interface/sfl/vision/"; os.makedirs(out+P,exist_ok=True); [fn().convert("RGBA").save(out+P+k+".png") for k,fn in I.items()]; return P
if __name__=="__main__":
    import sys; K=sys.argv[1:] or list(I); sheet([I[k]() for k in K],k=1 if len(K)>4 else 2,p="/tmp/illus.png")
