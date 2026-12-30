"""Big painted centrepieces of the ark, light columns and the portal."""
import os, json, math
import numpy as np
from PIL import Image, ImageDraw
import yard, fx, fleet
from arms_art import MIXED
from fx import fbm
CY,WARM,GOLD=(120,226,255),(255,224,156),(255,205,110)
IV=dict(hull=(200,192,178),dark=(74,78,92),mid=(128,130,138),gold=(206,160,66),stone=(150,142,130),teal=(60,110,130),pipe=(98,92,88))
def grid(s,cx,cy): y,x=np.mgrid[0:s.h,0:s.w]; return np.hypot(x-cx,y-cy),np.arctan2(y-cy,x-cx),x,y
def reactor():
    """ring reactor, 60 x 64 cells"""
    s=yard.Ship(480,512,IV,41); d,a,x,y=grid(s,240,236)
    s.plate([(60,511),(100,440),(380,440),(420,511)],4,"dark",bevel=9,h=10,seams=(30,16)); s.plate([(110,470),(150,400),(330,400),(370,470)],14,"hull",bevel=10,h=12,seams=(34,16)); s.rect(130,452,220,8,22,"gold",bevel=2,h=3)
    s.plate((d<228)&(d>150),12,"hull",bevel=18,h=18,seams=(40,24)); s.plate((d<206)&(d>196),24,"gold",bevel=3,h=4); s.plate((d<170)&(d>150),20,"dark",bevel=5,h=6)
    for k in range(12): t=k*math.pi/6; c,n=math.cos(t),math.sin(t); p=lambda u,v:(240+c*u-n*v,236+n*u+c*v); s.plate([p(140,-17),p(236,-24),p(236,24),p(140,17)],28,"mid",bevel=6,h=8,seams=(18,14)); s.plate([p(176,-7),p(214,-7),p(214,7),p(176,7)],34,"gold",bevel=3,h=4); s.light(s.mask([p(186,-3),p(206,-3),p(206,3),p(186,3)]),CY)
    im=s.render()[0]; rng=np.random.default_rng(3); f=fbm((512,480),60,rng); v=np.clip(1.28-d/150+(f-.5)*.9+.10*np.sin(a*6+d/16),0,1); core=fx.paint(np.where(d<152,v,0),np.where(d<152,np.clip(v*2.2,0,1),0),fx.BLUE); o=Image.fromarray(core); o.alpha_composite(im); return o
def statue():
    """the founder, 34 x 60 cells: a cloaked figure holding a star"""
    s=yard.Ship(272,480,IV,42)
    s.plate([(30,479),(40,420),(232,420),(242,479)],6,"stone",bevel=8,h=9,seams=(34,16)); s.plate([(56,424),(66,392),(206,392),(216,424)],12,"stone",bevel=6,h=7,seams=(30,14)); s.rect(76,440,120,14,18,"gold",bevel=2,h=3)
    s.plate([(84,394),(70,300),(84,196),(110,140),(160,138),(188,196),(204,300),(190,394)],22,"stone",bevel=26,h=26); 
    for i,q in enumerate((98,118,140,160,178)): s.plate([(q,392),(q-6+i*2,270),(136+(q-136)*.4,160),(q+7,270),(q+9,392)],30+3*(i%2),"stone",bevel=5,h=6)
    s.plate([(106,150),(96,176),(136,206),(178,176),(166,150)],40,"stone",bevel=9,h=9); s.plate(grid(s,136,116)[0]<27,44,"stone",bevel=18,h=20); s.plate([(108,120),(110,84),(136,72),(162,84),(164,120),(152,98),(120,98)],50,"stone",bevel=7,h=9)
    s.plate([(178,196),(214,150),(222,96),(236,96),(234,160),(196,230)],38,"stone",bevel=8,h=10); s.plate([(92,196),(70,240),(112,268),(124,256),(94,236),(108,206)],42,"stone",bevel=7,h=9)
    d,a,x,y=grid(s,229,66); st=d<(17+15*np.abs(np.cos(a*2))**6); s.plate(st,46,"gold",bevel=5,h=6); s.light(d<9,(255,244,200)); return s.render()[0]
def globe():
    """holographic star globe over a dais, 44 x 48 cells"""
    s=yard.Ship(352,384,IV,43); s.plate([(20,383),(44,346),(308,346),(332,383)],6,"dark",bevel=7,h=8,seams=(30,12)); s.plate([(70,350),(96,322),(256,322),(282,350)],14,"hull",bevel=7,h=8,seams=(30,12)); s.rect(92,356,168,5,20,"gold",bevel=1,h=2); s.bar(110,324,132,4,CY); im=np.array(s.render()[0]); d,a,x,y=grid(s,176,164); R=140.; z=np.sqrt(np.clip(1-(d/R)**2,0,1)); X,Y=(x-176)/R,(y-164)/R; lon=np.arctan2(X,z+1e-6)+.5; lat=np.arcsin(np.clip(Y,-1,1)); o=np.zeros((384,352,4),np.uint8); g=((np.abs((lon/.349)%1-.5)>.465)|(np.abs((lat/.349)%1-.5)>.465))&(d<R); n=fbm((384,352),70,np.random.default_rng(7))
    o[d<R]=(30,90,130,70); o[(n>.55)&(d<R)]=(60,170,200,110); o[g]=(120,226,255,170); o[(d<R)&(d>R-2.5)]=(190,246,255,230); rng=np.random.default_rng(8)
    for _ in range(46): q,w=rng.uniform(0,6.28),R*rng.uniform(.1,.95)**.6; i,j=int(176+math.cos(q)*w),int(164+math.sin(q)*w); o[j-1:j+2,i-1:i+2]=(255,230,160,255)
    cone=(y>304)&(y<326)&(np.abs(x-176)<40+(326-y)*1.0); o[cone]=(90,200,240,60); I=Image.fromarray(o); I.alpha_composite(Image.fromarray(im)); return I
def tree(w,h,seed,leaf=((24,52,44),(34,84,58),(58,122,66),(104,166,82),(168,206,110)),lights=True):
    """a broad tree with a bent trunk; sizes in px"""
    rng=np.random.default_rng(seed); y,x=np.mgrid[0:h,0:w]; o=np.zeros((h,w,4),np.uint8); cx=w/2
    for k in range(5):
        b=rng.uniform(-1,1)*w*.30 if k else 0; top=h*(.36+.12*rng.random()); n0=w*(.055 if not k else .03); yy=np.arange(int(top),h); t=(yy-top)/(h-top); mid=cx+b*(1-t)**1.6+np.sin(t*5+seed+k)*w*.012; wd=n0*(.35+t*.65)+np.clip(t-.86,0,1)*w*.45
        for j,c,q in zip(yy,mid,wd): a,e=int(c-q),int(c+q); u=np.arange(a,e+1); sh=(u-a)/max(1,e-a); col=np.where(sh[:,None]<.3,(124,92,70),np.where(sh[:,None]<.7,(92,66,56),(58,42,44))); ok=(u>=0)&(u<w); o[j,u[ok],:3]=col[ok]; o[j,u[ok],3]=255
    f=fbm((h,w),max(8,w//14),rng); L=np.zeros((h,w)); cov=np.zeros((h,w),bool)
    for k in range(26):
        q=rng.uniform(0,6.28); r=rng.uniform(0,.36)**.8; ex,ey=cx+math.cos(q)*r*w*.8,h*.31+math.sin(q)*r*h*.55; R=w*rng.uniform(.10,.145); d=np.hypot(x-ex,(y-ey)*1.25)/R+(f-.5)*1.1; m=d<1; l=np.clip(.62-(y-ey)/R*.34-(x-ex)/R*.18+(f-.5)*1.0,0,1); up=m; L[up]=np.where(cov[up],np.maximum(L[up]*.72,l[up]),l[up]); cov|=m
    P=np.array(leaf); i=np.clip((L*len(P)+np.tile(np.array([[0,.4],[.6,.2]])-.3,(h//2+1,w//2+1))[:h,:w]*.7).astype(int),0,len(P)-1); o[cov,:3]=P[i][cov]; o[cov,3]=255; e=cov&~(np.roll(cov,1,0)&np.roll(cov,-1,0)&np.roll(cov,1,1)&np.roll(cov,-1,1)); o[e,:3]=(16,34,36)
    if lights:
        for _ in range(w//9): i,j=int(rng.integers(4,w-4)),int(rng.integers(4,int(h*.6))); o[j:j+2,i:i+2]=(255,232,150,255) if cov[j,i] else o[j:j+2,i:i+2]
    return Image.fromarray(o)
def portal(Z=2):
    """gate ring 28 x 30 cells"""
    s=yard.Ship(112*Z,120*Z,IV,44); P=lambda pts:[(x*Z,y*Z) for x,y in pts]; s.plate(P([(6,120),(18,102),(94,102),(106,120)]),6,"dark",bevel=8,h=9,seams=(30,14)); s.rect(20*Z,106*Z,72*Z,4*Z,12,"gold",bevel=2,h=3); d,a,x,y=grid(s,56*Z,54*Z); d=d/Z; s.plate((d<52)&(d>37),12,"hull",bevel=12,h=14,seams=(28,16)); s.plate((d<47)&(d>43),20,"gold",bevel=3,h=4)
    for k in range(8): t=k*math.pi/4+math.pi/8; c,n=math.cos(t),math.sin(t); p=lambda u,v:((56+c*u-n*v)*Z,(54+n*u+c*v)*Z); s.plate([p(34,-6),p(54,-7),p(54,7),p(34,6)],20,"mid",bevel=5,h=7,seams=(16,12)); s.light(s.mask([p(42,-2),p(48,-2),p(48,2),p(42,2)]),CY)
    im=s.render()[0]; f=[]
    for i in range(4): t=i*math.pi/2; n=fbm((120*Z,112*Z),22*Z,np.random.default_rng(i)); v=.35+.5*(.5+.5*np.sin(a*3+d/5-t))+(n-.5)*.5; q=Image.fromarray(fx.paint(np.where(d<38,v*(.6+d/90),0),np.where(d<38,1.,0),fx.BLUE)); q.alpha_composite(im); f.append(np.array(q))
    return fx.strip(f)
def lamp(col,big=True):
    """hanging ring chandelier (16 x 12 cells) or wall sconce (4 x 7)"""
    if big:
        s=yard.Ship(128,96,IV,45); s.rect(62,0,4,40,4,"dark",bevel=1,h=2); [s.plate([(64,34),(64+q,66),(64+q-3*np.sign(q),66),(63,40)],5,"gold",bevel=1,h=2) for q in(-52,52,-20,20)]; s.rect(6,64,116,9,12,"gold",c=3,bevel=3,h=4); s.rect(12,73,104,5,10,"dark",c=2,bevel=2,h=3); s.plate([(52,26),(76,26),(70,40),(58,40)],14,"hull",bevel=3,h=4)
        for i in range(7): s.rect(14+i*15,76,10,12,9,"hull",c=3,bevel=2,h=3); s.bar(16+i*15,79,6,7,col)
    else:
        s=yard.Ship(32,56,IV,46); s.plate([(10,55),(6,40),(6,14),(16,2),(26,14),(26,40),(22,55)],6,"gold",bevel=4,h=5); s.light(s.mask([(11,40),(11,16),(16,9),(21,16),(21,40)]),col); s.rect(8,42,16,6,12,"dark",bevel=2,h=3)
    return s.render()[0]
def rose(w=320,h=320,seed=4,shape="rose"):
    """stained glass lit from behind"""
    y,x=np.mgrid[0:h,0:w]; cx,cy=w/2-.5,(h/2-.5 if shape=="rose" else w/2-.5); d=np.hypot(x-cx,y-cy); a=np.arctan2(y-cy,x-cx); R=w/2; o=np.zeros((h,w,4),np.uint8); rng=np.random.default_rng(seed)
    P=np.array([(214,78,70),(238,170,70),(70,130,200),(60,170,170),(130,80,170),(250,220,140),(40,70,140)],float)
    if shape=="rose":
        ring=(d/R*5).astype(int).clip(0,4); n=np.array([1,12,12,24,24])[ring]; sec=((a/(2*math.pi)%1)*n+.5*(ring%2)); k=sec.astype(int)%n; e=np.minimum(sec%1,1-sec%1)*2*math.pi*np.maximum(d,1)/n; lead=((e<2.2)&(ring>0))|(np.abs((d/R*5)%1-.5)>.47); inside=d<R-8; c=rng.integers(0,7,(5,24))[ring,k]; c=np.where((ring==1)|(ring==3),np.where(k%2,1,5),c); c=np.where(ring==0,5,c)
    else:
        inside=((d<R-6)&(y<cy))|((y>=cy)&(np.abs(x-cx)<R-6)&(y<h-6)); gx,gy=((x-6)//14).astype(int),((y+((x//14)%2)*9)//18).astype(int); lead=((x-6)%14<2)|((y+((x//14)%2)*9)%18<2); c=np.random.default_rng(seed).integers(0,7,(99,99))[gy.clip(0,98),gx.clip(0,98)]; f=np.hypot((x-cx)*1.3,y-h*.42); c=np.where(f<w*.26,1,c); c=np.where((np.abs(x-cx)<w*.17)&(y>h*.42)&(y<h*.8),2+(gy%2)*4,c); c=np.where(f<w*.13,5,c)
    g=.72+.5*fbm((h,w),18,rng)-.12+.2*(1-np.abs(y-cy*.7)/h); col=P[c]*g[...,None]; o[...,:3]=col.clip(0,255); o[lead,:3]=(26,24,34); fr=~inside&((d<R) if shape=="rose" else (((d<R)&(y<cy))|((y>=cy)))); o[fr,:3]=(150,128,88); o[(inside|fr),3]=255; er=fr&(np.roll(fr,1,0)==0); o[er&(o[...,3]>0),:3]=(214,190,130); return Image.fromarray(o)
def orb():
    """floating lantern, 5 x 5 cells"""
    y,x=np.mgrid[0:40,0:40]; d=np.hypot(x-19.5,y-19.5); o=np.zeros((40,40,4),np.uint8); g=np.clip(1-d/20,0,1); o[...,:3]=(255,214,140); o[...,3]=(g**1.5*110).astype(np.uint8); o[d<8]=(255,236,186,255); o[d<5]=(255,252,236,255); r=np.abs(np.hypot((x-19.5)*.42,y-19.5)-6)<.9; o[r&(d<14)]=(176,132,60,255); o[(np.abs(x-19.5)<1.2)&(np.abs(d-10)<2)]=(176,132,60,255); return Image.fromarray(o)
def litwin(col,seed):
    """a lit window with a curtain and somebody's things on the sill, 8 x 5 cells"""
    rng=np.random.default_rng(seed); o=np.zeros((40,64,4),np.uint8); o[...,3]=255; o[...,:3]=(44,40,46); y,x=np.mgrid[0:40,0:64]; f=np.clip(1.08-np.hypot(x-32,y-12)/70,0,1); k=(x>2)&(x<61)&(y>2)&(y<37); o[k,:3]=(np.array(col)*f[...,None])[k]; c=k&((x<12+3*np.sin(y/3.))|(x>51-2*np.sin(y/4.))); o[c,:3]=(np.array(col)*.62*np.array((1,.8,.75)))
    for q in range(3): i=int(rng.integers(16,46)); h=int(rng.integers(4,10)); o[37-h:37,i:i+int(rng.integers(3,7)),:3]=(70,54,60)
    o[:,31:33,:3]=(60,56,64); return Image.fromarray(o)
def dreadview():
    """the enemy flagship far outside a window, 112 x 40 cells"""
    import fleet; a=fleet.cached("dread")[0]; a=a.crop(a.getbbox()); w=896; h=round(a.height*w/a.width); a=np.array(a.resize((w,h),Image.BOX)).astype(float); a[...,:3]=a[...,:3]*.62+np.array((26,20,34)); return Image.fromarray(a.clip(0,255).astype("uint8"))
def crucible():
    """ladle pouring white-hot metal into a mould, 46 x 58 cells"""
    s=yard.Ship(368,464,IV,47)
    for x in(16,320): s.plate([(x,463),(x+4,40),(x+28,40),(x+32,463)],6,"dark",bevel=6,h=8,seams=(24,20)); s.rect(x+10,60,12,390,14,"gold",bevel=2,h=3) if x==16 else None
    s.rect(8,20,352,30,16,"mid",c=6,bevel=6,h=8,seams=(34,14)); s.rect(20,30,328,5,24,"gold",bevel=1,h=2); s.rect(120,48,10,70,12,"dark",bevel=2,h=3); s.rect(238,48,10,70,12,"dark",bevel=2,h=3)
    s.plate([(84,110),(284,110),(262,236),(226,262),(142,262),(106,236)],22,"dark",bevel=16,h=18,seams=(38,22)); s.rect(76,100,216,18,30,"hull",c=5,bevel=5,h=6,seams=(30,18)); s.rect(96,176,176,12,30,"gold",bevel=3,h=4); s.plate([(84,410),(284,410),(300,463),(68,463)],20,"hull",bevel=9,h=10,seams=(34,18)); s.rect(104,416,160,8,26,"dark",bevel=2,h=3)
    im=s.render()[0]; y,x=np.mgrid[0:464,0:368]; n=fbm((464,368),20,np.random.default_rng(5)); w=9+3*np.sin(y/16)+n*4; v=np.where((y>250)&(y<420)&(np.abs(x-184)<w),1.1-np.abs(x-184)/w*.45,0); p=((x-184)/78.)**2+((y-420)/9.)**2; v=np.maximum(v,np.where(p<1,1.05-p*.4,0)); q=((x-184)/90.)**2+((y-102)/7.)**2; v=np.maximum(v,np.where((q<1)&(y<104),1-q*.4,0)); im.alpha_composite(Image.fromarray(fx.paint(v,np.where(v>0,1.,0),fx.FIRE))); rng=np.random.default_rng(6); o=np.array(im)
    for _ in range(70): t=rng.uniform(0,3.14); r=rng.uniform(14,80); i,j=int(184+math.cos(t)*r),int(418-math.sin(t)*r*.8); o[j:j+2,i:i+2]=(255,int(rng.uniform(150,240)),90,255)
    return Image.fromarray(o)
FORGE=(("sflgantry","磁吊一松手，半艘驱逐舰就落进料斗。",(120,130,150)),("sflarcvat","三根电极，一池钢水。响起来的时候整层楼的灯都暗一下。",(255,176,96)),("sflhydropress","它压过装甲板，也压过一枚戒指。力气是一样的。",(150,110,70)),
 ("sflrollmill","钢板进去的时候有手掌厚，出来的时候能映出人脸。",(220,120,60)),("sflcoolbath","先是一声长长的嘶，然后是白雾，然后才是钢板。",(120,170,200)),("sflplatescan","蓝光走过一遍，才算是晨星号的一部分。",(90,160,240)))
VOYAGE=(("sflvoyage1","《远航录》之一，故土。老船员路过，总会放慢一步。",(120,140,150)),("sflvoyage2","《远航录》之二，升空。据说那一夜全船没有人睡。",(170,130,90)),("sflvoyage3","《远航录》之三，编队。出发的时候，船比现在多。",(100,130,170)),
 ("sflvoyage4","《远航录》之四，风暴。带孩子来看的人，讲到这一幅会停一停。",(120,110,160)),("sflvoyage5","《远航录》之五，修补。船工们最喜欢这一幅。",(170,130,90)),("sflvoyage6","《远航录》之六，晨星。画到这里为止，路还没有。",(170,150,110)))
# 十二个城区主街上各一件近景大件，和住宅里的六件小物：占位登记在这里，成品图在 docs/art/deck-details
STREETS=(("sflstreet01","泵响着，这一段路就是暖的。",(110,150,180)),("sflstreet02","换下来的，或者正要装回去的。问过三个人，答案都不一样。",(160,150,130)),("sflstreet03","尺寸是人的尺寸，重量不是。",(190,130,80)),
 ("sflstreet04","这条街的人，衣服上都有同一个人的针脚。",(190,150,120)),("sflstreet05","队伍排到哪里，香味就到哪里。",(210,140,80)),("sflstreet06","七族街唯一不分口音的地方。",(190,150,130)),
 ("sflstreet07","鱼不知道自己在船上。",(120,160,150)),("sflstreet08","每艘没有回来的船，都有人替它点灯。",(200,160,100)),("sflstreet09","今年的蜜比去年的淡。花换了一批。",(190,170,110)),
 ("sflstreet10","水是从一颗已经没有海的星球上带来的。",(110,170,200)),("sflstreet11","修书的人说，纸比人记性好，但也更怕潮。",(190,150,100)),("sflstreet12","全舰队的早安都从这里转一遍。",(120,160,200)))
TENANTS=(("sfltenant1","比主人先醒。",(150,190,130)),("sfltenant2","每一只都走得很准，只是不在同一个时区。",(190,160,110)),("sfltenant3","裂的那一只，主人自己留着用。",(190,140,100)),
 ("sfltenant4","房客是它，不是人。",(190,160,130)),("sfltenant5","还没画完。住户说，已经画了六年。",(180,170,150)),("sfltenant6","整层楼的人都会哼它的第一首歌。",(200,150,100)))
GREAT=(("sflgreatkiln",(896,1344),"炉门一开，整条街的影子都往后退一步。它从开船那天起就没有凉过。",(210,130,70)),("sflheartcore",(896,1408),"十二座环堆只是替它点火的。它每跳一下，全船的灯就亮一分。",(90,160,210)))      # 两座巨构：一张整图，按高度切三段放，走到哪一层都在镜头范围里
GLOW=(("sflkilnglow",(230,130,60),{"type":"ember","size":1.2,"color":[255,176,90,255],"fade":.7,"initialVelocity":[0,3],"finalVelocity":[0,1],"approach":[1,2],"timeToLive":1.6,"layer":"middle"},{"position":[5,1],"initialVelocity":[3,2.5],"timeToLive":.6},7,1.6),
 ("sflcoreglow",(80,160,220),{"type":"ember","size":1.1,"color":[150,226,255,220],"fade":.8,"initialVelocity":[0,2.2],"finalVelocity":[0,3.4],"approach":[1,1],"timeToLive":2.6,"layer":"middle"},{"position":[9,3],"initialVelocity":[.6,.8],"timeToLive":.8},5,2.4))
def slices(h): return [(i*(h//8)//3,(i+1)*(h//8)//3) for i in range(3)]
def blank(): return Image.new("RGBA",(256,208),(255,255,255,0))      # 空白占位，32 x 26 格；成品图在 docs/art 里，构建时盖上
def column(h,up):
    """light column 6 cells wide, h cells high, 4 frames"""
    W,Hh=48,h*8; y,x=np.mgrid[0:Hh,0:W]; r=np.abs(x-23.5)/24; f=[]; col=np.array((110,220,255) if up else (255,190,110)); base=yard.Ship(48,14,IV,5); base.plate([(2,13),(8,3),(40,3),(46,13)],5,"mid",bevel=3,h=4); base.rect(12,1,24,4,9,"gold",bevel=1,h=1); base.bar(16,2,16,2,tuple(int(c) for c in col)); b=base.render()[0]
    for i in range(4):
        q=((y+(i*8 if up else -i*8))%32); ch=np.abs(q-(8+r*14))<1.6; a=np.where(r<.9,26+34*(1-r),0)+np.where((r>.84)&(r<.92),110,0)+np.where(ch&(r<.8),90,0); a=a*np.clip(y/60,0,1); o=np.zeros((Hh,W,4),np.uint8); o[...,:3]=col; o[...,3]=a.clip(0,255); I=Image.fromarray(o); I.alpha_composite(b,(0,Hh-14)); f.append(np.array(I))
    return fx.strip(f)
PR=dict(hull=(108,118,128),dark=(40,50,62),mid=(74,88,102),gold=(214,168,70),stone=(126,130,130),teal=(48,104,116),pipe=(60,72,84),sand=(196,188,168))
RD=dict(hull=(124,52,46),dark=(48,44,52),mid=(92,90,98),gold=(214,150,70),stone=(110,104,100),teal=(120,60,50),pipe=(70,66,72))
def runes(s,pts,n,z,w,col=(120,236,226),seed=1):
    """lit signs along a line"""
    r=np.random.default_rng(seed)
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        for t in np.linspace(.04,.96,n):
            x,y=x0+(x1-x0)*t,y0+(y1-y0)*t; k=int(r.integers(0,4)); s.bar(int(x-w/2),int(y-w/2),w,3,col); s.bar(int(x-1),int(y-w/2),3,w,col) if k!=1 else None; s.bar(int(x-w/2),int(y+w/2-3),w if k%2 else w//2,3,col) if k else None
def greatbell():
    """the bell that hangs without a rope, 92 x 104 cells"""
    W,H=736,832; s=yard.Ship(W,H,PR,61); c=W/2; d,a,x,y=grid(s,c,96)
    s.plate((d<92)&(d>58),4,"gold",bevel=9,h=10); s.plate((d<84)&(d>74),10,"dark",bevel=3,h=4)
    half=lambda yy:np.interp(yy,[150,190,240,330,460,590,690,760,800],[60,118,156,182,206,238,286,346,356]); b=(np.abs(x-c)<half(y))&(y>150)&(y<800); s.plate(b,10,"hull",bevel=46,h=40,seams=(74,46))
    for i in range(-5,6):
        t=lambda yy:c+i*half(yy)/6.1; pts=[(t(q),q) for q in range(200,770,30)]; w=2+3*(i%2); s.plate([(px-w,q) for px,q in pts]+[(px+w,q) for px,q in pts[::-1]],44,"mid" if i%2 else "gold",bevel=2,h=3)
    for y0,h0,k in((186,14,"gold"),(300,26,"dark"),(330,6,"gold"),(486,34,"dark"),(524,6,"gold"),(664,40,"dark"),(708,8,"gold"),(770,30,"gold")): s.plate(b&(y>=y0)&(y<y0+h0)&(np.abs(x-c)<half(y)-2),50,k,bevel=4,h=6)
    for q,w,n in((313,14,17),(503,18,19),(684,20,25)):
        r=half(q)-16; runes(s,[(c-r,q),(c+r,q)],n,56,w,seed=q)
    for q in(400,600): e=np.hypot((x-c),(y-q)); s.plate((e<44)&(e>30),54,"gold",bevel=4,h=6); s.light(e<17,(150,250,236)); s.plate((e<30)&(e>22),54,"dark",bevel=3,h=4)
    s.light((np.hypot((x-c)/300,(y-800)/10)<1)&(y>796),(120,236,226)); return s.render()[0]
def colossus(sand=True,broken=False):
    """seated giant without a face, buried to the waist, 100 x 116 cells"""
    W,H=800,928; s=yard.Ship(W,H,PR,62); c=400
    s.plate([(60,927),(96,700),(150,600),(650,600),(704,700),(740,927)],4,"stone",bevel=26,h=24,seams=(90,60))
    s.plate([(120,640),(86,420),(150,300),(270,256),(530,256),(650,300),(714,420),(680,640),(560,760),(240,760)],16,"stone",bevel=44,h=40,seams=(110,64))
    for q in(-1,1):
        X=lambda v:c+q*v; s.plate([(X(196),270),(X(330),300),(X(366),420),(X(352),640),(X(300),800),(X(230),800),(X(262),620),(X(256),440)],34,"stone",bevel=30,h=30,seams=(60,70)); s.plate([(X(238),790),(X(316),790),(X(322),880),(X(280),927),(X(220),900)],44,"stone",bevel=18,h=18)
        for j in range(4): s.plate([(X(226+j*22),860),(X(242+j*22),860),(X(240+j*22),927),(X(228+j*22),927)],50,"stone",bevel=6,h=7)
        s.plate([(X(200),262),(X(330),286),(X(350),340),(X(210),320)],52,"gold",bevel=6,h=7); s.plate([(X(118),330),(X(138),330),(X(176),620),(X(158),620)],52,"gold",bevel=3,h=4)
    s.plate([(330,300),(470,300),(456,210),(344,210)],30,"dark",bevel=12,h=12)
    if not broken: s.plate([(300,240),(286,130),(320,46),(400,14),(480,46),(514,130),(500,240),(440,286),(360,286)],52,"stone",bevel=34,h=34); s.plate([(326,226),(316,136),(340,74),(400,50),(460,74),(484,136),(474,226),(430,262),(370,262)],70,"dark",bevel=10,h=8)
    if not broken: s.plate([(388,70),(412,70),(418,240),(382,240)],78,"gold",bevel=4,h=5); s.light(s.mask([(397,90),(403,90),(405,226),(395,226)]),(140,246,232))
    d,a,x,y=grid(s,c,470); s.plate((d<92)&(d>68),58,"gold",bevel=7,h=8); s.plate((d<68)&(d>56),58,"dark",bevel=4,h=5); s.light(d<26,(140,246,232) if not broken else (60,90,96)); runes(s,[(300,600),(500,600)],7,60,20,seed=4); runes(s,[(270,690),(530,690)],9,60,20,seed=5)
    im=s.render()[0]; o=np.array(im); f=fbm((H,W),46,np.random.default_rng(9)); y,x=np.mgrid[0:H,0:W]
    if broken: cut=(y<250+60*(f-.5)*2+(x-300)*.12)|((x>610)&(y<560+(f-.5)*160)); o[cut]=0
    if not sand: return Image.fromarray(o)
    k=(o[...,3]>0)&(f*1.0+(y/H-.62)*1.5>.62); g=fbm((H,W),9,np.random.default_rng(10)); o[k,:3]=(np.array((206,198,178))*(.72+.36*g[...,None]))[k].clip(0,255); return Image.fromarray(o)
def siege():
    """siege gun of the Red Ring, 84 x 46 cells, points left"""
    s=yard.Ship(672,368,RD,63); s.plate([(250,367),(280,300),(620,300),(660,367)],4,"dark",bevel=8,h=10,seams=(34,18))
    for i in range(6): d=grid(s,300+i*62,338)[0]; s.plate(d<28,12,"mid",bevel=8,h=9); s.plate(d<11,20,"gold",bevel=3,h=4)
    s.plate([(330,304),(350,190),(420,150),(560,150),(610,200),(620,304)],16,"hull",bevel=14,h=16,seams=(44,26)); s.plate([(8,52),(20,28),(470,150),(520,210),(480,250),(420,240)],26,"dark",bevel=16,h=18,seams=(60,30))
    for t in(.12,.3,.48,.66): x,y=20+t*440,44+t*150; s.plate([(x-12,y-26-t*26),(x+14,y-20-t*26),(x+6,y+34+t*30),(x-20,y+26+t*30)],34,"mid",bevel=5,h=7)
    s.plate([(0,40),(20,16),(46,24),(26,72),(2,64)],38,"gold",bevel=5,h=6); s.rect(400,196,150,60,40,"hull",c=12,bevel=9,h=10,seams=(30,20)); s.rect(420,214,40,16,48,"dark",bevel=2,h=3); s.bar(424,218,32,8,(255,90,60)); s.bar(500,218,8,8,(255,90,60)); s.bar(520,218,8,8,(255,170,80)); s.rect(340,286,270,10,40,"gold",bevel=2,h=3); return s.render()[0]
BIG=("sfldreadview","sflgreatbell","sflcolossus","sflcolossus_clean","sflcolossus_broken","sflsiege")
def save(im,out,p): os.makedirs(os.path.dirname(out+p),exist_ok=True); im.save(out+p)
def run(out,dump,lifts=None):
    """first call without lifts: everything whose size the maps need; second call: the light columns the maps asked for"""
    D="/objects/sfl/"
    base=lambda n,desc,**k:{"objectName":n,"rarity":"Common","printable":False,"category":"decorative","price":0,"description":desc,"shortdescription":"晨星号","race":"generic","inventoryIcon":"sflblackbox_full.png:idle","unbreakable":True,"smashable":False,**k}
    for n,f,desc,li in() if lifts else (("sflgreatbell",greatbell,"它比你的船还大。它在呼吸。",(110,190,190)),("sflcolossus",colossus,"有人把脸从这尊像上取走了，取得很仔细。",(70,120,120)),("sflcolossus_clean",lambda:colossus(False),"它坐在这里等，膝盖上的灰有一掌厚。",(90,150,150)),("sflcolossus_broken",lambda:colossus(True,True),"头不见了。一条手臂也不见了。它还坐着。",(20,30,30)),("sflsiege",siege,"赤环的攻城炮。炮管还是热的。",(120,50,40)),("sflreactor",reactor,"晨星号的心跳。它每十一秒亮一次。",(70,130,170)),("sflstatue",statue,"第一任舰长。没有人知道雕像的脸为什么是空的。",(60,50,30)),("sflglobe",globe,"整张星图。红色的地方每天都在变大。",(60,120,140)),("sfltree1",lambda:tree(400,420,3),"这棵树比晨星号上任何一个活人都老。",(60,60,30)),("sfltree2",lambda:tree(200,210,8),"花园里的树。",(0,0,0)),("sflchandelier",lambda:lamp(WARM),"",(255,226,178)),("sflchandelier_blue",lambda:lamp(CY),"",(150,220,255)),("sflsconce",lambda:lamp(WARM,False),"",(210,176,120)),("sflsconce_blue",lambda:lamp(CY,False),"",(110,180,215)),("sflorb",orb,"花园里的灯。它们自己决定停在哪里。",(230,196,130)),("sflwin1",lambda:litwin((255,212,132),1),"有人在家。",(92,70,34)),("sflwin2",lambda:litwin((150,222,255),2),"有人还没睡。",(34,66,86)),("sfldreadview",dreadview,"赤环旗舰“赤冕”号。",(0,0,0)),("sflrose",rose,"四万七千个名字，每一个都是一小块玻璃。",(190,150,110)),("sflglass1",lambda:rose(112,256,11,"lancet"),"离港的那一天。",(130,100,90)),("sflglass2",lambda:rose(112,256,12,"lancet"),"回声响起的那一天。",(90,110,140)),("sflcrucible",crucible,"晨星号自己补自己的船壳。",(255,150,70)),("sfltree3",lambda:tree(170,200,12,((60,30,50),(120,50,80),(190,90,120),(230,140,160),(255,206,214))),"花园里的樱树。",(0,0,0))):
        im=f(); w,h=im.width//8,-(-im.height//8); save(im,out,D+n+".png"); dump({"frameGrid":{"size":list(im.size),"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
        dump(base(n,desc,lightColor=list(li),lightPosition=[w//2,h//2],orientations=[{"imageLayers":[{"image":n+".png:default","fullbright":n[:7] in("sflscon","sflrose","sflglas","sflorb","sflwin1","sflwin2","sflchan","sflreac","sflcruc","sflglob")}],"imagePosition":[0,0],"spaces":[[w//2,h-1]] if "chand" in n else [[w//2,h*3//4]] if n in BIG[1:] else [[w//2,h//2]] if n[:7] in("sflscon","sflrose","sflglas","sflorb","sflwin1","sflwin2") else [[x,0] for x in range(w//4,w-w//4)],"anchors":[] if n in BIG else ["top"] if "chand" in n else ["background"] if n[:7] in("sflscon","sflrose","sflglas","sflorb","sflwin1","sflwin2") else ["bottom"],"renderLayer":"Object-8" if n in BIG else "Object-5","metaBoundBox":[0,0,w,h]}]),out,D+n+".object")
    for n,desc,li in() if lifts else FORGE:       # 铸造坊的六台机器：不挡路，底边落地
        save(blank(),out,D+n+".png"); dump({"frameGrid":{"size":[256,208],"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
        dump(base(n,desc,lightColor=list(li),lightPosition=[16,8],orientations=[{"imageLayers":[{"image":n+".png:default","fullbright":True}],"imagePosition":[0,0],"spaces":[[x,0] for x in range(8,24)],"anchors":["bottom"],"renderLayer":"Object-5","metaBoundBox":[0,0,32,26]}]),out,D+n+".object")
    if not lifts:                                 # 学院方庭的折射望远镜：占位和舰长像一样，34 x 60 格，不挡路
        n="sflrefractor"; save(Image.new("RGBA",(272,480),(255,255,255,0)),out,D+n+".png"); dump({"frameGrid":{"size":[272,480],"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
        dump(base(n,"目镜里还留着那颗星最后一次上课时的位置。",lightColor=[90,130,160],lightPosition=[17,30],orientations=[{"imageLayers":[{"image":n+".png:default","fullbright":True}],"imagePosition":[0,0],"spaces":[[x,0] for x in range(8,26)],"anchors":["bottom"],"renderLayer":"Object-5","metaBoundBox":[0,0,34,60]}]),out,D+n+".object")
    for n,desc,li in() if lifts else VOYAGE:      # 舰桥旗帜厅的六幅壁画：挂在后墙上，不挡路
        save(Image.new("RGBA",(256,448),(255,255,255,0)),out,D+n+".png"); dump({"frameGrid":{"size":[256,448],"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
        dump(base(n,desc,lightColor=list(li),lightPosition=[16,28],orientations=[{"imageLayers":[{"image":n+".png:default","fullbright":True}],"imagePosition":[0,0],"spaces":[[16,28]],"anchors":["background"],"renderLayer":"Object-5","metaBoundBox":[0,0,32,56]}]),out,D+n+".object")
    for n,(w,h),desc,li in () if lifts else GREAT:      # 都不挡路；上面两段不靠墙不靠地
        save(Image.new("RGBA",(w,h),(255,255,255,0)),out,D+n+".png"); dump({"frameGrid":{"size":[w,h],"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
        for i,(a,b) in enumerate(slices(h)):
            dump(base(n+("_%d"%(i+1) if i else ""),desc,lightColor=[int(v*.6) for v in li],lightPosition=[w//16,(b-a)//2],orientations=[{"imageLayers":[{"image":n+".png:default?crop=0;%d;%d;%d"%(a*8,w,b*8),"fullbright":True}],"imagePosition":[0,0],"spaces":[[w//16,(b-a)//2]] if i else [[x,0] for x in range(w//32,w*3//32)],"anchors":[] if i else ["bottom"],"renderLayer":"Platform-1","metaBoundBox":[0,0,w//8,b-a]}]),out,D+n+("_%d"%(i+1) if i else "")+".object")
    for n,li,pa,va,rate,per in () if lifts else GLOW:     # 炉火和堆芯的呼吸：一盏忽明忽暗的灯，带几点火星，没有图
        save(Image.new("RGBA",(8,8),(255,255,255,0)),out,D+n+".png"); dump({"frameGrid":{"size":[8,8],"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
        dump(base(n,"",lightColor=list(li),flickerPeriod=per,flickerMinIntensity=.55,flickerMaxIntensity=1,flickerPeriodVariance=.3,flickerIntensityVariance=.1,orientations=[{"image":n+".png:default","imagePosition":[0,0],"spaces":[[0,0]],"anchors":[],"renderLayer":"Object-4","particleEmitter":{"emissionRate":rate,"emissionVariance":.4,"particle":pa,"particleVariance":va}}]),out,D+n+".object")
    for (w,h),l in () if lifts else (((192,144),STREETS),((80,64),TENANTS)):      # 都不挡路，单帧全亮，脚踩地面
        for n,desc,li in l:
            save(Image.new("RGBA",(w,h),(255,255,255,0)),out,D+n+".png"); dump({"frameGrid":{"size":[w,h],"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
            dump(base(n,desc,lightColor=list(li),lightPosition=[w//16,h//16],orientations=[{"imageLayers":[{"image":n+".png:default","fullbright":True}],"imagePosition":[0,0],"spaces":[[x,0] for x in range(w//8)],"anchors":["bottom"],"renderLayer":"Object-5","metaBoundBox":[0,0,w//8,h//8]}]),out,D+n+".object")
    for n,li in() if lifts else (("sfllight_warm",(236,208,164)),("sfllight_cool",(150,196,236)),("sfllight_fire",(255,164,92)),("sfllight_leaf",(214,176,240)),("sfllight_day",(240,238,220))):   # light without a lamp, for the depth of the great halls
        save(Image.new("RGBA",(8,8),(255,255,255,0)),out,D+n+".png"); dump({"frameGrid":{"size":[8,8],"dimensions":[1,1],"names":[["default"]]}},out,D+n+".frames")
        dump(base(n,"",lightColor=list(li),orientations=[{"image":n+".png:default","imagePosition":[0,0],"spaces":[[0,0]],"anchors":[],"renderLayer":"Object-9"}]),out,D+n+".object")
    if not lifts: portalfiles(out,dump,D,base)
    for d,h in sorted(lifts or ()): column_files(out,dump,D,base,d,h)
def portalfiles(out,dump,D,base):
    # 八帧一横排，成品图在 docs/art/dock-masterworks；这里的旧画法只有四帧，放两遍占位
    q=portal(); p=Image.new("RGBA",(1792,240)); p.paste(q,(0,0)); p.paste(q,(896,0)); save(p,out,D+"sflportal.png"); dump({"frameGrid":{"size":[224,240],"dimensions":[8,1],"names":[["idle.%d"%i for i in range(1,9)]]},"aliases":{"used.%d"%i:"idle.%d"%i for i in range(1,9)}},out,D+"sflportal.frames")
    dump({"animatedParts":{"stateTypes":{"prop":{"default":"idle","states":{k:{"frames":8,"cycle":1.25,"mode":"loop"} for k in("idle","used")}}},"parts":{"prop":{"properties":{"zLevel":0,"centered":False,"fullbright":True},"partStates":{"prop":{k:{"properties":{"image":"/objects/sfl/sflportal.png:idle.<frame>"}} for k in("idle","used")}}}}},"sounds":{"use":["/sfx/interface/ship_confirm1.ogg"]}},out,D+"portal.animation")
    dump(base("sflportal","晨星号的城区传送门。选一个城区，走进去就到。",interactive=True,lightColor=[150,190,250],lightPosition=[14,15],orientations=[{"image":"sflportal.png:idle.1","imagePosition":[0,0],"spaces":[[x,y] for x in range(4,24) for y in range(26)],"anchors":["bottom"],"renderLayer":"Object"}],animation="portal.animation",animationPosition=[0,0],scripts=["/objects/sfl/portal.lua"],scriptDelta=10),out,D+"sflportal.object")
def column_files(out,dump,D,base,d,h):
    if 1:
        n="sfllift_%s_%d"%("up" if d>0 else "dn",h); c=column(h,d>0); save(c,out,D+n+".png"); dump({"frameGrid":{"size":[48,h*8],"dimensions":[4,1],"names":[["1","2","3","4"]]}},out,D+n+".frames")
        dump({"animatedParts":{"stateTypes":{"b":{"default":"on","states":{"on":{"frames":4,"cycle":.4,"mode":"loop"}}}},"parts":{"b":{"properties":{"zLevel":0,"centered":False,"fullbright":True},"partStates":{"b":{"on":{"properties":{"image":"/objects/sfl/%s.png:<frame>"%n}}}}}}}},out,D+n+".animation")
        dump(base(n,"升降光柱。"+("走进去就会往上升。" if d>0 else "走进去会慢慢落下去。"),objectType="physics",interactive=False,lightColor=[50,110,130] if d>0 else [120,80,40],orientations=[{"image":n+".png:1","imagePosition":[0,0],"spaces":[[x,0] for x in range(6)],"anchors":["bottom"],"renderLayer":"Object+3","metaBoundBox":[0,0,6,h]}],animation=n+".animation",animationPosition=[0,0],
          physicsForces={"beam":{"type":"DirectionalForceRegion","rectRegion":[0,0,6,h],"yTargetVelocity":26 if d>0 else -22,"controlForce":1400}}),out,D+n+".object")
if __name__=="__main__":
    L=[colossus(False),colossus(),colossus(True,True)]; bg=Image.new("RGBA",(sum(i.width+10 for i in L),930),(150,160,175,255)); x=0
    for i in L: bg.alpha_composite(i,(x,930-i.height)); x+=i.width+10
    bg.save("/tmp/lm.png")
