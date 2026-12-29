"""试玩样板 最后一炉：第五章的时间循环，一条手工搭的街。独立的地图、标记（lo_）和任务，不改现有主线。
剧本出自 docs/story/outline.md 第五章。这里的物件图是占位图，名字和尺寸列在 docs/art/README.md，由 Codex 重画。"""
import math, json
import numpy as np
from chap import *
from ms import *
from pix import *
from arch import polymask
from props import prop, feet, SPACES
from c05 import CASTLE
WORLD="sflloaf"
# ---------------------------------------------------------------- 占位图
@prop("sflloafladder",4,9)
def _(p,u):
    for x in(6,23):
        p.box(x,0,4,26,"wood",bevel=1.5); p.box(x,50,4,22,"wood",bevel=1.5)
        if not u: p.poly([(x,26),(x+3,26),(x+2,31),(x+1,28)],"wood",bevel=1); p.poly([(x,50),(x+1,46),(x+3,50)],"wood",bevel=1)
    for y in(8,20,60): p.box(3,y,26,3,"wood",bevel=1)
    if u:                               # the bench on end as new rails, its seat as the missing rungs
        for x in(4,25): p.box(x,22,3,34,"copper",bevel=1)
        p.box(0,8,32,5,"wood",c=1,bevel=1.5,base=4); p.box(0,40,32,6,"wood",c=1,bevel=1.5,base=4); p.rivets([(5,42),(26,42),(5,10),(26,10)],"steel")
    else: p.poly([(2,43),(9,46),(9,48),(2,46)],"wood",bevel=1)
@prop("sflloafbench",6,2)
def _(p,u):
    if u: [p.ball(x,13,2.6,"copper",ry=1.8) for x in(12,20)]; return
    p.box(1,5,46,4,"wood",bevel=1.5,base=4); [p.box(x,9,4,7,"wood",bevel=1.5) for x in(5,39)]; [p.ball(x,3,3.4,"copper",ry=2.4) for x in(10,18,26,34)]
@prop("sflloafwinch",6,6)
def _(p,u):
    feet(p,3,42,42,"wood"); [p.poly([(x,43),(x+3,12),(x+8,12),(x+11,43)],"wood",bevel=2) for x in(4,33)]; p.box(8,18,32,14,"iron",c=2,bevel=3); [p.box(x,16,3,18,"brass",c=1,bevel=1) for x in(10,22,35)]
    p.poly(ngon(6,25,9,14),"wood",bevel=1.5); p.cut(ngon(6,25,6,12)); [p.limb([(6,25),(6+9*math.cos(a),25+9*math.sin(a))],[1,1],"brass",n=3) for a in(.3,2.4,4.5)]
    x=30 if u else 16; p.limb([(x,18),(x,2)],[1.3,1.3],"steel",rings=5); p.gem([(x-3,3),(x,0),(x+3,3),(x,6)],"gold" if u else "red"); p.glow([(41,38),(44,38)],"gold" if u else "red",halo=False)
@prop("sflloafgate",3,10)
def _(p,u):
    if u: p.box(0,0,24,7,"iron",c=1,bevel=2); [p.poly([(x,6),(x+4,6),(x+2,11)],"steel",bevel=1) for x in(1,10,19)]; return
    [p.box(x,0,4,76,"iron",bevel=1.5) for x in(1,10,19)]; [p.poly([(x,74),(x+4,74),(x+2,80)],"steel",bevel=1) for x in(1,10,19)]
    [p.box(0,y,24,5,"steel",bevel=1.5) for y in(4,20,36,52,66)]; p.rivets([(x,y+2) for x in(3,12,21) for y in(4,20,36,52,66)],"gold"); p.box(4,34,16,10,"brass",c=2,bevel=2)
SPACES["sflloafshaft"]=[[x,y] for x in range(1,6) for y in(0,1)]      # 两段轴在门闸后面接上，闸占的那三格让出来
@prop("sflloafshaft",8,2,("background",))
def _(p,u):
    """国王手里的钥匙、门闩和吊篮，接的是同一根杆"""
    [p.box(x,1,4,14,"iron",c=1,bevel=1.5) for x in(4,56)]; p.box(0,5,64,6,"steel" if not u else "brass",bevel=2.5)
    for x in range(11,55,9): q=[(x+(4 if u else 0),5),(x+3+(4 if u else 0),5),(x+3+(0 if u else 4),11),(x+(0 if u else 4),11)]; p.poly(q,"gold" if u else "iron",bevel=1)
    if u: p.glow([(12,8),(52,8)],"gold",w=2)
@prop("sflloaflatch",5,4,("background",))
def _(p,u):
    p.box(1,2,38,28,"iron",c=3,bevel=3); p.box(5,8,30,15,"black",c=1,bevel=1); x=5 if u else 15; p.box(x,11,20,9,"brass",c=1,bevel=2); p.box(31,9,5,13,"steel",bevel=1.5); p.glow([(x+5,15),(x+14,15)],"gold" if u else "red",w=2)
@prop("sflloafkey",4,6,("background",))
def _(p,u):
    """一扇亮着的小窗，窗纸上映着钥匙。钥匙转了，就是有人要开门"""
    p.box(1,1,30,46,"wood",c=2,bevel=2.5); p.box(5,5,22,38,"ivory",bevel=1); p.glow([(8,9),(24,9)],"gold",w=2); c=(16,24); a=math.pi/2 if u else 0
    p.poly(rot([(15,18),(18,18),(18,38),(15,38)],a,c),"night",bevel=0); [p.poly(rot([(18,y),(22,y),(22,y+3),(18,y+3)],a,c),"night",bevel=0) for y in(30,35)]; q=rot([(16.5,14)],a,c)[0]; p.ball(q[0],q[1],5.5,"night")
@prop("sflloafbell",5,7)
def _(p,u):
    [p.box(x,4,4,52,"wood",bevel=1.5) for x in(1,35)]; p.box(0,2,40,6,"wood",c=1,bevel=2); p.limb([(20,8),(20,13)],[1.5,1.5],"iron"); p.poly([(15,12),(25,12),(29,28),(33,37),(7,37),(11,28)],"gold",bevel=3.5,grad=1); p.line([(11,30),(29,30)],"brass",2); p.ball(20,39,3,"iron"); p.limb([(20,40),(26,54)],[.8,.8],"bone",n=5)
@prop("sflloafreel",4,5)
def _(p,u):
    feet(p,2,33,28,"iron"); p.box(5,6,5,30,"iron",bevel=2); p.box(22,6,5,30,"iron",bevel=2); p.poly(ngon(16,18,11,18),"brass",bevel=2.5); p.poly(ngon(16,18,7,16),"night",bevel=1.5)
    a=.9 if u else 0; [p.glow([(16,18),(16+6*math.cos(a+k*2.09),18+6*math.sin(a+k*2.09))],"violet",halo=False) for k in range(3)]
    if not u: p.glow([(16,7),(16,0)],"violet")
@prop("sflloafcannon",10,8)
def _(p,u):
    q=lambda P:rot(P,-.75 if u else -.12,(34,40)); p.poly(q([(14,28),(70,31),(74,28),(77,28),(77,46),(74,46),(70,43),(14,48),(8,38)]),"prec",bevel=4,grad=1); [p.poly(q([(x,27),(x+4,27),(x+4,48),(x,48)]),"gold",bevel=1.5) for x in(20,38,56)]; p.glow(q([(24,38),(66,38)]),"cyan" if not u else "fire",w=2)
    p.poly([(16,60),(24,40),(46,40),(54,60)],"wood",bevel=3); [(p.poly(ngon(x,54,9,16),"wood",bevel=2),p.poly(ngon(x,54,5,12),"iron",bevel=1.5),p.ball(x,54,2,"gold")) for x in(20,50)]
@prop("sflloafclock",16,16,("background",))
def _(p,u):
    p.poly(ngon(63.5,63.5,62,40),"stone",bevel=5); p.poly(ngon(63.5,63.5,54,36),"gold",bevel=3); p.poly(ngon(63.5,63.5,49,36),"ivory",bevel=2)
    for k in range(12): a=k*math.pi/6; p.poly(rot([(62,18),(65,18),(65,27 if k%3 else 31),(62,27 if k%3 else 31)],a,(63.5,63.5)),"night" if k%3 else "red",bevel=1)
    p.poly(rot([(61,63),(63.5,28),(66,63)],-.25,(63.5,63.5)),"night",bevel=1); p.poly(rot([(60,63),(63.5,38),(67,63)],1.9,(63.5,63.5)),"night",bevel=1); p.ball(63.5,63.5,5,"gold"); p.glow([(63,20),(63,20)],"violet")
@prop("sflloafoven",9,9)
def _(p,u):
    p.poly([(2,71),(2,34),(12,18),(24,12),(48,12),(60,18),(69,34),(69,71)],"red",bevel=4)
    for y in range(24,70,8): [p.line([(x+(4 if y%16 else 0),y),(x+5+(4 if y%16 else 0),y)],"red",1) for x in range(8,62,10)]
    p.box(28,0,16,14,"red",c=2,bevel=3); p.poly([(16,62),(16,44),(24,34),(48,34),(56,44),(56,62)],"black",bevel=2); [p.glow([(x,58),(x+3,50),(x+6,58)],"fire",w=2) for x in(22,32,42)]; p.box(12,62,48,5,"iron",bevel=1.5); [p.ball(x,60,3.4,"copper",ry=2.3) for x in(26,36,46)]
@prop("sflloafstretcher",7,3)
def _(p,u):
    [p.box(x,17,3,7,"wood",bevel=1) for x in(6,46)]; p.box(0,13,56,3,"wood",bevel=1.5); p.box(5,10,44,4,"bone",bevel=1.5)
    if not u: p.poly([(12,10),(16,5),(40,4),(46,10)],"cloth",bevel=2); p.box(8,4,8,7,"steel",c=2,bevel=2); p.glow([(13,7),(14,7)],"red",halo=False); p.box(24,3,5,8,"ivory",bevel=1)
@prop("sflloafarmor",3,5)
def _(p,u):
    if not u: return
    p.box(10,28,4,12,"wood",bevel=1); p.box(2,20,20,3,"wood",bevel=1); p.poly([(3,18),(8,14),(15,14),(20,18),(18,31),(5,31)],"steel",bevel=3); p.poly([(7,12),(7,4),(11,1),(13,1),(17,4),(17,12)],"steel",bevel=2.5); p.box(8,6,8,2,"black",bevel=1); p.poly([(11,14),(13,14),(15,24),(9,24)],"red",bevel=1)
@prop("sflloafrack",9,7)
def _(p,u):
    [p.box(x,4,3,52,"wood",bevel=1.5) for x in(1,68)]
    for y in(16,32,48):
        p.box(0,y,72,4,"wood",bevel=1.5,base=4); [p.ball(x,y-3,4,"copper",ry=3) for x in range(9,66,9)]
    p.box(0,1,72,5,"red",c=1,bevel=1.5)
@prop("sflloafsack",5,4)
def _(p,u):
    for x,y,m_ in((2,8,"bone"),(20,6,"ivory"),(12,14,"bone")): p.poly([(x+2,31),(x,y+12),(x+3,y+5),(x+13,y+5),(x+16,y+12),(x+15,31)],m_,bevel=3); p.poly([(x+5,y+5),(x+3,y),(x+12,y),(x+11,y+5)],m_,bevel=1.5)
def basket(out,dump):
    """hoist basket: a vehicle people can stand on; the rope is stretched up to the beam"""
    D="/vehicles/sfl/"; S=Image.new("RGBA",(56*3,40))
    for i in range(3):
        p=Pix(56,40)
        p.limb([(4,24),(28,1),(51,24)],[1,1,1],"bone",n=8); p.box(2,22,52,3,"wood",bevel=1)
        if i==1: p.poly([(16,35),(14,20),(20,15),(26,18),(28,35)],"ivory",bevel=2.5); p.poly([(28,35),(27,22),(34,17),(41,22),(42,35)],"bone",bevel=2.5); p.limb([(18,17),(24,17)],[1,1],"cloth",n=3)
        if i==2: p.box(8,24,40,4,"bone",bevel=1.5); p.poly([(14,24),(18,18),(38,18),(44,24)],"cloth",bevel=2); p.box(10,17,8,7,"steel",c=2,bevel=2)
        [p.box(x,24,3,12,"wood",bevel=1) for x in(2,14,26,38,51)]; p.box(0,31,56,5,"wood",c=1,bevel=2,base=4); S.paste(p.im(),(i*56,0))
    os.makedirs(out+D,exist_ok=True); S.save(out+D+"basket.png"); dump({"frameGrid":{"size":[56,40],"dimensions":[3,1],"names":[["empty","flour","guard"]]}},out,D+"basket.frames")
    r=Image.new("RGBA",(3,240)); [r.putpixel((x,y),((58,40,34,255),(196,164,116,255) if y%6<3 else (150,116,78,255),(58,40,34,255))[x]) for x in range(3) for y in range(240)]; r.save(out+D+"basketrope.png")
    dump({"animatedParts":{"stateTypes":{"load":{"default":"empty","states":{q:{} for q in("empty","flour","guard")}}},"parts":{
      "body":{"properties":{"centered":True,"offset":[0,1.9],"zLevel":2},"partStates":{"load":{q:{"properties":{"image":D+"basket.png:"+q}} for q in("empty","flour","guard")}}},
      "rope":{"properties":{"centered":True,"offset":[0,19],"zLevel":1,"transformationGroups":["rope"],"image":D+"basketrope.png"}}}},
      "transformationGroups":{"rope":{"interpolated":True}},"sounds":{"chain":["/sfx/objects/wooden_elevator_loop1.ogg"],"stop":["/sfx/objects/wooden_elevator_hit.ogg"]}},out,D+"basket.animation")
    dump({"name":"sflbasket","boundBox":[-3.5,-.5,3.5,5],"slaveControlTimeout":2.0,"slaveControlHeartbeat":1.0,"canBeHit":False,"persistent":False,"script":D+"basket.lua","animation":D+"basket.animation","ropeLength":30,"beam":0,
      "movementSettings":{"collisionPoly":[[-3,0],[3,0],[3,1],[-3,1]],"mass":4,"gravityEnabled":False,"collisionEnabled":False,"ignorePlatformCollision":True,"physicsEffectCategories":[]},"loungePositions":{},
      "physicsCollisions":{"floor":{"collision":[[-3.4,-.5],[3.4,-.5],[3.4,0],[-3.4,0]],"collisionKind":"platform"}}},out,D+"basket.vehicle")
# ---------------------------------------------------------------- 地图
W,H,G=548,150,50
MX0,MX1=186,232          # 护城河
WX0,WX1=236,262          # 城墙和钟楼
RP=G+20                   # 城墙步道
TX=262                   # 楼梯间左边
KING=(330,G+3)           # 御座
HOIST=177                # 吊篮在桥头的位置
def town_map():
    s=Level(WORLD,"最后一炉",W,H,CASTLE,707); m=s.m; s.levels=[G]
    s.land([(0,G+16),(40,G+6),(90,G),(W,G)],"dirt","cobblestone",amp=2); s.pad(120,W,G); s.mod="grass"
    st,sl,rib,win=CASTLE["street"],CASTLE["slab"],CASTLE["rib"],CASTLE["win"]; back,post,plat=CASTLE["back"],CASTLE["post"],CASTLE["plat"]; wood=WOOD["shell"]; wb=WOOD["back"]; wp=WOOD["plat"]; ws=WOOD["skirt"]; we=WOOD["edge"]; wr=WOOD["roof"]; pst=WOOD["post"]
    rng=s.rng
    m.rect(150,G-1,MX0-150,1,st); m.rect(WX0,G-1,W-WX0,1,st)
    # ---- 护城河和石桥
    m.air(MX0,G-20,MX1-MX0,20,None); m.rect(MX0,G-20,MX1-MX0,20,"cobblestone","bg"); m.liquid(MX0,G-20,MX1-MX0,12,"water")
    m.rect(MX0-3,G-1,MX1-MX0+8,1,st); m.rect(MX0-3,G-3,MX1-MX0+8,2,sl)
    for x in(MX0+13,MX0+30): m.rect(x,G-20,5,17,rib,"bg"); [m.rect(x-1-i,G-4-i//2,1,1,sl) or m.rect(x+5+i,G-4-i//2,1,1,sl) for i in range(3)]
    m.rect(MX0,G,MX1-MX0,1,CASTLE["fence"],"bg") if CASTLE.get("fence") else None
    # ---- 桥头营地
    s.poly([(150,G+11),(153,G+11),(166,G+7),(166,G+5),(150,G+8)],wr,fg=False); m.rect(151,G,1,9,pst,"bg"); m.rect(165,G,1,6,pst,"bg")
    s.thing("sflloafstretcher",156,G,"loaf_stretcher",track="lo_carried",interactive=False)
    for n_,x in(("medievalweaponrack",146),("medievalbucket",153),("medievaltorch",169)): s.put(n_,x,G)
    # ---- 城墙，下面是门洞，上面是钟楼
    m.rect(WX0,G-1,WX1-WX0,21,CASTLE["mass"]); m.rect(WX0,G-1,WX1-WX0,21,CASTLE["mass"],"bg"); m.air(WX0,G,WX1-WX0,10,rib); m.rect(WX0,G-1,WX1-WX0,1,st)
    for i in range(3): m.rect(WX0,G+9-i,3-i,1,CASTLE["mass"]); m.rect(WX1-3+i,G+9-i,3-i,1,CASTLE["mass"])
    m.rect(WX0-2,RP-3,2,2,sl); m.rect(WX0-1,RP-5,1,2,sl)
    m.rect(WX0,RP,WX1-WX0,13,rib,"bg"); m.rect(WX0-1,RP-1,WX1-WX0+1,1,st)
    m.rect(WX0-2,RP+13,WX1-WX0+4,2,sl); m.rect(WX0,RP+8,2,5,CASTLE["mass"]); m.rect(WX1-2,RP+8,2,5,CASTLE["mass"])
    T=RP+15; m.rect(WX0+1,T,WX1-WX0-2,24,CASTLE["mass"],"bg")
    for x in(WX0+1,WX1-4): m.rect(x,T,3,24,rib,"bg")
    m.rect(WX0-1,T+24,WX1-WX0+2,2,sl); s.poly([(WX0-3,T+26),(WX1+2,T+26),((WX0+WX1)//2,T+44),((WX0+WX1)//2-1,T+44)],CASTLE["roof"]); m.rect((WX0+WX1)//2-1,T+44,1,5,CASTLE["trim2"],"bg")
    s.m.obj((WX0+WX1)//2-8,T+4,"sflloafclock","right",sfl={"interactive":False}); s.block(WX0,T,26,26)
    # ---- 外墙检修梯：踏板是真的，缺口也是真的
    for y in(RP-9,RP-5,RP-1): m.rect(MX1,y,4,1,wp)
    for x in(MX1,MX1+3): m.rect(x,G+9,1,RP-G-9,pst,"bg")
    s.thing("sflloafladder",MX1,G,"loaf_ladder",reuse=True,track="lo_ladder",mat=[3,7],dialog="loaf_ladder")
    # ---- 吊篮的横梁
    m.rect(168,RP+16,WX0-168-1,2,pst); [m.rect(x,RP+15,1,1,pst) for x in range(172,WX0,9)]; s.beam(WX0,RP+13,WX0-26,RP+16,2,pst); s.beam(WX0,T+22,176,RP+18,1,pst)
    # ---- 门内的楼梯间
    m.rect(TX,G,9,RP-G+13,wb,"bg"); m.rect(TX+8,G+8,1,RP-G-3,wood); m.rect(TX,RP+13,10,1,wr); m.rect(TX-1,RP+14,8,1,wr)
    for i,y in enumerate(range(G+3,RP,4)): m.rect(TX,y,8,1,wp)
    m.rect(TX,RP-1,8,1,wp)
    s.thing("sflloafgate",WX0+11,G,"loaf_gate",gate=True,open=True)
    for n_,x,y,u in(("shaft",WX0+5,G+7,"shaft1"),("shaft",WX0+13,G+7,"shaft2"),("key",WX0+1,G+1,"key"),("latch",WX0+5,G+2,"latch")): s.m.obj(x,y,"sflloaf"+n_,"right",uniqueId="loaf_"+u,sfl={"uid":"loaf_"+u,"interactive":False})      # 钥匙影、传动杆、门闩：站在桥上就看得见
    s.thing("sflloafbell",WX0+5,RP,"loaf_bell",reuse=True,dialog="loaf_bell"); s.thing("sflloafreel",WX1-8,RP,"loaf_reel",need=["lo_crown","lo_ladder"],needTexts={"lo_crown":[["none","（一个线轮，嵌在钟的背面。紫色的线从缝里穿出去，看不见另一头拴着什么。）"]],"lo_ladder":[["none","（线轮在钟背后转。墙缝太窄，你的手伸不进去。要是有个小个子从外墙的梯子上来就好了。）"]]},usedText=[["none","（线轮还在倒转，等它停下。）"]],event="cut")
    s.thing("sflloafwinch",TX+11,G,"loaf_winch",reuse=True,track="lo_basket",dialog="loaf_winch")
    # ---- 广场：背后是不同人家的山墙，前面是集市
    def gable(x,w,h,mat,fr,rf,pane,rh,step=False):
        m.rect(x,G,w,h,mat,"bg"); [m.rect(q,G,1,h,fr,"bg") for q in range(x,x+w,max(5,w//3))]; m.rect(x+w-1,G,1,h,fr,"bg"); [m.rect(x,y,w,1,fr,"bg") for y in range(G+9,G+h,9)]
        if step: [m.rect(x+i*2,G+h+i*2,w-i*4,2,mat,"bg") for i in range(w//4)]
        else: s.poly([(x-2,G+h),(x+w+1,G+h),(x+w//2+1,G+h+rh),(x+w//2-1,G+h+rh)],rf,fg=False)
        for y in range(G+4 if h<20 else G+12,G+h-3,9):
            for q in range(x+3,x+w-5,max(6,w//3)): 
                if rng.random()<.8: m.rect(q-1,y-1,5,6,fr,"bg"); m.rect(q,y,3,4,pane,"bg"); m.rect(q+1,y,1,4,fr,"bg")
    C2,GL=CREAM,CASTLE["win"]
    gable(274,16,22,WOOD["back"],pst,WOOD["roof"],GL,13); gable(291,22,31,BRICK["shell"],BRICK["edge"],BRICK["roof"],GL,0,True); gable(346,17,26,CREAM["back"],CREAM["post"],CREAM["roof"],GL,14); gable(364,24,19,WOOD["skirt"],WOOD["shell"],SLATE["roof"],GL,10)
    # 御座：背后立着旗帜和一面高墙
    m.rect(314,G,31,34,back,"bg"); [m.rect(x,G,2,34,rib,"bg") for x in(314,328,343)]; m.rect(312,G+34,35,2,CASTLE["trim2"],"bg"); s.poly([(314,G+36),(344,G+36),(330,G+50),(329,G+50)],CASTLE["roof"],fg=False)
    for i in range(3): m.rect(320+i*2,G+i,21-i*4,1,st)
    for x in(318,338): s.pin("bannermedievallarge",x+1,G+16,force=True)
    s.mid("medievalarmorarmed",316,G); s.mid("medievalarmorarmed",345,G)
    for x,t in((296,"marketstall1"),(306,"marketstall3"),(356,"marketstall2")): s.put(t,x,G)
    s.thing("sflloafcannon",366,G,"loaf_cannon",need=["lo_crown","lo_basket"],needTexts={"lo_crown":[["smith","先驱者留下的礼炮。明晚宴会要响三声，今天别碰。"]],"lo_basket":[["smith","炮口压得太低，打不着它！要是绞盘的链子没接在门上就好了！"]]},usedText=[["smith","还在装弹！再撑一会儿！"]],event="cannon")
    # 横过街道的彩旗
    for a,b,h in((272,313,30),(346,396,27)):
        for x in range(a,b):
            y=G+h-int(5*math.sin((x-a)/(b-a)*math.pi)); m.set(x,y,pst,"bg")
            if (x-a)%4==1: m.rect(x,y-2,2,2,(wr,WOOD["trim2"],BL+"12")[(x//4)%3],"bg")
    # ---- 面包店：敞开的门面，屋檐伸到街上，烟囱穿过阁楼
    X=398; w=42; F2=G+13
    m.rect(X,G,w,26,wb,"bg"); m.rect(X,G,w,3,ws,"bg"); m.rect(X,G+3,w,1,we,"bg"); [m.rect(q,G,1,26,pst,"bg") for q in(X+14,X+27)]
    m.rect(X,G+8,2,18,wood); m.rect(X+w-2,G+8,2,18,wood); m.rect(X,F2-2,w,1,wood); m.rect(X,F2-1,w,1,WOOD["slab"]); m.rect(X-9,F2-2,9,1,wr); m.rect(X-11,F2-3,3,1,wr); [m.rect(q,G,1,F2-G-3,pst,"bg") for q in(X-9,)]
    m.rect(X+w-9,F2-2,7,2,None); m.rect(X+w-9,F2-1,7,1,wp); [m.rect(X+w-9,y,7,1,wp) for y in(G+3,G+7)]; m.rect(X+w-9,F2-2,7,1,wb,"bg")
    s.poly([(X-4,G+26),(X+w+3,G+26),(X+w-12,G+46),(X+12,G+46)],wr); s.poly([(X+3,G+26),(X+w-4,G+26),(X+w-15,G+43),(X+14,G+43)],None,bg=False); s.poly([(X+3,G+26),(X+w-4,G+26),(X+w-15,G+43),(X+14,G+43)],wb,fg=False); m.rect(X+2,G+26,w-4,1,None)
    m.rect(X+18,G+9,5,46,BRICK["shell"],"bg"); m.rect(X+17,G+46,7,9,BRICK["shell"]); m.rect(X+16,G+55,9,1,BRICK["edge"])
    for q in(X+5,X+30): m.rect(q-1,F2+4,7,6,we,"bg"); m.rect(q,F2+5,5,4,GL,"bg")
    s.block(X+w-10,G,9,16); s.thing("sflloafoven",X+16,G,"loaf_oven",interactive=False); s.thing("sflloafbench",X-8,G,"loaf_bench",track="lo_ladder",interactive=False)
    s.thing("sflloafrack",X+3,G,"loaf_rack",interactive=False); s.thing("sflloafsack",X+26,G,"loaf_sack",interactive=False)
    s.furnish(X+3,X+w-10,F2,11,"keephome"); s.thing("sflloafarmor",X-12,G,"loaf_armor",track="lo_dead",interactive=False)
    # ---- 铁匠铺：三面透风的大棚，锻炉在中间
    X=448; w=40
    m.rect(X,G,w,15,CASTLE["back"],"bg"); [m.rect(q,G,2,15,sl,"bg") for q in range(X,X+w,13)]; s.poly([(X-4,G+15),(X+w+4,G+20),(X+w+4,G+22),(X-4,G+17)],SLATE["roof"]); s.poly([(X,G+15),(X+w,G+15),(X+w,G+20)],CASTLE["back"],fg=False)
    m.rect(X+22,G+20,8,26,BRICK["back"],"bg"); m.rect(X+21,G+22,10,16,BRICK["shell"]); m.rect(X+20,G+38,12,2,BRICK["edge"]); s.oct(X+18,G+6,16,7,2,BRICK["shell"],fg=False)
    for n_,x in(("medievalfurnace",X+22),("medievalweaponrack",X+4),("medievalstock",X+31),("medievalbucket",X+18)): s.put(n_,x,G)
    s.log(X+12,G,"loaf_steles","loaf_steles","sflstele")
    # ---- 街尾：另一段城墙，街到这里为止
    m.rect(504,G,W-504,40,"cobblestone"); m.rect(504,G+38,W-504,2,CASTLE["mass"]); m.rect(504,G+12,W-504,1,CASTLE["mass"]); m.rect(500,G,4,34,rib,"bg"); [m.rect(q,G+40,4,3,CASTLE["mass"]) for q in range(504,W,8)]; m.rect(494,G,10,30,CASTLE["back"],"bg"); m.rect(490,G+30,14,2,CASTLE["trim2"],"bg")
    for x in(284,352,392,444,492): s.put("medievalstreetlamp",x,G,"left")      # 这盏灯朝左和朝右占的格子不同，尺寸表记的是朝左
    # 远处的塔楼：一座比一座旧，尖顶高低错开，只填还空着的背墙
    for x,w,h,rh,k in((272,9,40,12,0),(300,8,52,16,1),(318,12,58,0,2),(341,8,48,14,1),(362,10,42,13,0),(384,9,56,17,1),(440,11,44,0,2),(456,9,60,18,0),(478,10,50,14,1),(492,8,44,12,0)):
        far,edge,top=((E_+"21",E_+"22",BL+"7"),(CASTLE["skirt"],E_+"21",E_+"8"),(E_+"22",E_+"21",None))[k]; free=m.bg==0; L=[]
        q=np.zeros_like(free); q[G:G+h,x:x+w]=1; L.append((q,far)); q=np.zeros_like(free); q[G+h-3:G+h-1,x-1:x+w+1]=1; q[G:G+h,x]=1; L.append((q,edge))
        if rh: L.append((polymask(m,[(x-2,G+h),(x+w+1,G+h),(x+w//2,G+h+rh)]),top))
        else:
            q=np.zeros_like(free)
            for c in range(x-1,x+w,4): q[G+h:G+h+3,c:c+2]=1
            L.append((q,far))
        q=np.zeros_like(free); q[G+h-10:G+h-6,x+w//2-1:x+w//2+1]=1; L.append((q,GL))
        for a,b in L: m.bg[a&free]=m.mid(b)
    # 灯：夜里要看得清桥、梯子和每个人的脸
    for x,y in((160,G+6),(188,G+3),(206,G+3),(224,G+3),(233,RP+4),(249,G+6),(249,RP+7),(266,G+6),(266,RP+5),(290,G+8),(302,G+14),(330,G+10),(330,G+24),(352,G+14),(372,G+9),(394,G+7),(406,G+6),(430,G+6),(406,F2+7),(452,G+9),(470,G+9),(484,G+9),(498,G+9)): s.m.obj(x,y,"sfllight_fire" if x<240 or x in(406,470) else "sfllight_warm")
    s.log(496,G,"ark_home","loaf_home","sflbeacon"); m.start(446-52,G+1)
    return s

# ---------------------------------------------------------------- 对白。标记 lo_*：今天的改建、谁送饭、伤员、走到哪一步
PASS=["lo_night","lo_turn","lo_saved","lo_crown","lo_carried","lo_rung","lo_skip"]
NIGHT=PASS+["lo_boss","lo_girl","lo_dead"]
DAILY=["lo_work","lo_sub","lo_wounded","lo_hi"]
act_=lambda **k:["sfl_scene","sfl_act",k]
def texts():
    J=("smith","榫头")
    Reg.extra=getattr(Reg,"extra",[])+[("sfl2_loaf","试玩 · 最后一炉","^orange;这是第五章的试玩片段，和主线进度无关。^reset;\n\n一座电子人王国，每三天复位一次。第三夜，城门总会从里面打开。桥上有一个送面包的孩子。\n\n改一件街上的东西，让国王不必开门。","钟走过了十二下，或者没有。无论哪一种，都是你替他们拧的钥匙。",J,
      [st("在 ^orange;面包店^reset; 门口搭把手","lo_met","loaf_baker",via=["ms_launch"]),st("在街上看一看，然后敲响 ^orange;城头的钟^reset;，直达第三夜","lo_first","loaf_bell",via=["ms_launch"]),st("守住桥头，看清楚 ^orange;城门是怎么开的^reset;","lo_fell","loaf_gate",via=["ms_launch"]),
       st("改一件街上的东西，让送饭的人不走城门也能进城，再敲一次 ^orange;钟^reset;","lo_won","loaf_bell",uids=[["lo_work","loaf_ladder"]],via=["ms_launch"]),st("把 ^orange;无名王^reset; 从王冠手里救出来","lo_beat","loaf_king",via=["ms_launch"]),st("和 ^orange;无名王^reset; 说话，替他拧最后一次钥匙","lo_end","loaf_king",via=["ms_launch"])],1000)]
    unsub=act_(unflag=["lo_sub"])
    talk("loaf_baker","baker",[{"flags":["lo_four","lo_girl"],"node":"four"},{"flags":["lo_four"],"node":"fourdead"},{"flags":["lo_boss","lo_girl"],"node":"wgirl"},{"flags":["lo_boss"],"node":"wdead"},{"flags":["lo_night"],"node":"night"},{"flags":["lo_sub"],"node":"sub"},{"flags":["lo_hi"],"node":"day"},{"flags":["lo_loop","lo_rl"],"node":"againrl"},{"flags":["lo_loop"],"node":"again"},{"node":"first"}],
      first=n(["早啊。搭把手？明晚宫里来借凳子，今天先拿它晾面包。","（你们把长凳抬到店门口。面包还烫手。）","头一炉归街坊。最后一炉不卖，天黑叫小徒弟送去桥头。那几个守了一夜，也得吃饭吧？"],o("每晚都是他去？","each"),o("闻着真香。",set=["lo_met","lo_hi"])),
      each=n("他腿快。我女儿也在桥头站岗，她换上盔甲以前，刚替我揉完最后一盆面。",o("能不能别让孩子出城？","swap",set=["lo_met","lo_hi"]),o("闻着真香。",set=["lo_met","lo_hi"])),
      again=n(["早啊。搭把手？明晚宫里来借凳子。","（一模一样的话。一模一样的烫手。昨天夜里他在广场上喊到嗓子哑。）"],o("能不能别让孩子出城？","swap",set=["lo_hi"]),o("（把凳子抬到门口）",set=["lo_hi"])),
      againrl=n(["早啊。怪了，凳子不见了。我明明记得昨天还在门口。","（凳板还钉在外墙的梯子上。他抬头看了看，没有认出来。）"],o("能不能别让孩子出城？","swap",set=["lo_hi"]),o("（空着手帮他把面包端出来）",set=["lo_hi"])),
      day=n("最后一炉还要一会儿。凳子你要用就搬，记得还，宫里明晚来借。",o("能不能别让孩子出城？","swap"),o("回头见。")),
      swap=n("行啊。我去。桥头那几个守了一夜，也得吃饭吧？",o("那就你去。",set=["lo_sub"]),o("……还是让他去吧。",send=unsub)),
      sub=n("今晚我送。小徒弟看炉子。他高兴坏了，说可以偷吃边角。",o("还是让小徒弟去吧。",send=unsub),o("路上小心。")),
      night=n("别管我！看着桥！"),
      wgirl=n("她回来了。先去问陛下第四天征不征兵，说问完再回来揉面。我没敢过去。让我先在门口站一会儿。"),
      wdead=n(["桥头送回来一副盔甲。里面是空的。","尺寸是我给她量的。……她明早要是再推一次店门，我什么都不要了。"]),
      four=n(["第四天的面，得自己起种。以前每天早上，种都在盆里，我从来没想过它是哪儿来的。","（店里有人喊：爸，水多了。）"]),
      fourdead=n(["她揉的最后一盆面，我没舍得烤。今天早上它发过头了，塌了。","以前它从来不塌。……第四天，是吧。"]))
    talk("loaf_boy","bakerboy",[{"flags":["lo_four","lo_jar","lo_girl"],"node":"wait"},{"flags":["lo_four","lo_jar"],"node":"bye"},{"flags":["lo_four"],"no":["lo_girl"],"node":"stay"},{"flags":["lo_four"],"node":"four"},{"flags":["lo_boss","lo_sub"],"node":"wonsub"},{"flags":["lo_boss"],"node":"won"},{"flags":["lo_sub"],"node":"sub"},{"flags":["lo_loop"],"node":"again"},{"node":"a"}],
      a=n("我能一口气跑到桥头再跑回来！外墙那架检修梯要是没断，我还能从钟楼翻进来，都不用等开门。",o("断了多久了？","b"),o("跑慢点。")),
      b=n("榫头叔说下个月修。……下个月是什么时候？"),
      again=n("您怎么老看我？我脸上有面粉？",o("昨晚你跑得很快。","c"),o("有一点。")),
      c=n("昨晚？昨晚我睡觉呀。今天才是第一天。"),sub=n("今晚师父自己送！我看炉子！边角都归我！"),
      wonsub=n("我守着炉子，一直数到最后一盘。师父回来的时候，手上的面粉都蹭光了。"),
      won=n("陛下咬第一口的时候缩了一下。我还以为他嫌烫。他说，他头一回知道，面包出炉是烫的。"),
      stay=n("师父今天把盐放了两回。我得留下帮他看着点。",o("这罐给我？","s1"),o("那你呢？","s3")),
      s1=n("嗯。醒透了，往罐壁上画道线。明早比这儿高，就分一半出来。",o("分给谁？","s2")),s2=n("隔壁。船上总有隔壁吧。",o("（接过罐子）",set=["lo_jar"])),
      s3=n("我留下来帮师父开店。面种你带走，喂它的时候，记得留一小块。",o("我会留一小块。",set=["lo_jar"])),bye=n("罐盖别拧死。"),wait=n("等我收了围裙。"),
      four=n("船上的炉子有多大？",o("你要烤多少？","d")),d=n("先烤一个。等它凉了再掰开。我还没尝过凉的。",o("那就先烤一个。",set=["lo_jar"])))
    talk("loaf_girl","bakergirl",[{"flags":["lo_four"],"node":"four"},{"flags":["lo_boss"],"node":"won"},{"flags":["lo_night"],"node":"night"},{"flags":["lo_wounded"],"node":"ok"},{"flags":["lo_basket"],"node":"ask"},{"node":"a"}],
      a=n("昨晚影子伤了我们一个人。",o("怎么不趁开饭换班？","a2"),o("那个吊篮呢？","b"),o("你也是面包师？","c")),
      a2=n(["（她抬起担架前杠，朝门洞的折角偏了偏头。）","他躺着过不了那道弯，得等大门全开。大门只有陛下能开。你能叫里面的人把旧粮篮放下来吗？"],o("吊篮归谁管？","b"),o("我去问问。")),
      b=n("运粮的，早就不用了。链子还在，可是城里那头绞盘接的是门闩。要有人改接过来，它倒是能装下一副担架。"),
      c=n("看见我手上的面了？今天早上揉的。我爸以为我不知道，他每晚让徒弟多带一个，是给我的。"),
      ask=n("我听见绞盘响了。先把担架送进去，行吗？桥头只够等第一趟，等篮子再下来，伤员就过不来了。",o("送饭的怎么回去？","ask2"),o("今晚留给你们，先运伤员。","ok",set=["lo_wounded","lo_vow"]),o("今晚要用它接送饭的人。","no")),
      ask2=n("你问到点子上了。等到夜里影子攀上桥墩，我们抬着人，只够等第一趟。你能给他另找一条路，我就敢让伤员上来。",o("今晚留给你们，先运伤员。","ok",set=["lo_wounded","lo_vow"]),o("今晚要用它接送饭的人。","no")),
      no=n("好。听见铃，我让他们把担架放下。你去告诉送饭的，别在下面等我们。"),
      ok=n("那我们一收到面包就把担架抬上去。替我跟我爸说，面我醒上了，别放盐，我放过了。",o("还是先接送饭的人。","no",send=act_(unflag=["lo_wounded"])),o("我会转告。")),
      night=n("先看田里！面包等下再吃！"),won=n("陛下，第四天还征不征兵？……他说他不知道。那我先回去把面揉完。"),
      four=n("我守第一炉。他想去你那条船，就赶紧去。再晚我可要改主意了。"))
    talk("loaf_smith","smith",[{"flags":["lo_four"],"node":"four"},{"flags":["lo_boss","lo_rivet"],"no":["lo_end"],"node":"late2"},{"flags":["lo_boss"],"no":["lo_end"],"node":"late"},{"flags":["lo_night"],"node":"night"},{"flags":["lo_rivet"],"node":"know"},{"flags":["lo_loop"],"node":"rivet"},{"node":"a"}],
      a=n(["凳子，绞盘，梯子，什么坏了都来找我。……下个月修。","夹具全借给宫里搭戏台了，只剩这一副，一次夹得住一处。您想改哪儿，自己动手。"],o("外墙的梯子怎么断的？","b"),o("城门边那个绞盘？","c"),o("后墙上刻的是什么？","d")),
      b=n("差了两档，一人来高。要是有块结实的长木板钉上去，瘦一点的人就能从钟楼翻进来。"),
      c=n("现在接着门闩。挂钩一换，就能去拉桥头的吊篮。那样的话，陛下再拧钥匙，动的就不是门了。"),
      d=n("天数。每天早上一道。……不知道为什么，每天早上都只有我记得要刻。"),
      rivet=n(["靴子上有灰。您也记得昨晚，对吧？",["smith","扳手，手伸出来。这道凹痕是门夹的。门今早是新的，你的手怎么不是？"],["wrench","说明：我扶了一下。补充：门没有等我。"],["smith","别动。……这颗铆钉上还挂着半截皮带，你当年走的那天早上，自己缝上去的。"],"我想试试，把别的东西也铆在上面。明早它会不会还在？"],o("（收下铆钉）",set=["lo_rivet"])),
      know=n(["普通钉子撑到天亮。扳手那颗铆钉，能撑到明天早上。","只有一颗，只能用在一处。想换地方，去那边重新铆一次就行。剩下的那处，今天再用钉子。"],o("我怎么知道有没有用？","t"),o("明白了。")),
      t=n("去拉一次绞盘，看看是门闩动，还是吊篮动。我在吊篮里放了一袋面粉，比孩子沉。"),
      night=n("它们又上来了！桥头！"),
      late=n([["wrench","说明：我手上这道凹痕，是上一次的门夹的。门是新的，凹痕还在。"],["smith","因为你这颗铆钉不是这座城里的。……您看着。"],"（他拔出铆钉，把一条红布钉在钟框上，把指针往回拨了一格。桌上切开的面包合拢了。红布还在。）","要是您想让钟倒回去，先把它铆在一处。那一处明早还会在。"],o("（收下铆钉）","late2",set=["lo_rivet"]),o("我还没想好。")),
      late2=n("只有一颗，铆哪儿？",o("铆在梯子上。","ok1",flags=["lo_ladder"],no=["lo_rl"],set=["lo_rl"],send=act_(unflag=["lo_rb"])),o("铆在绞盘上。","ok1",flags=["lo_basket"],no=["lo_rb"],set=["lo_rb"],send=act_(unflag=["lo_rl"])),o("就这样。")),
      ok1=n("钉死了。现在去和陛下说吧，拨还是不拨，都来得及。"),
      four=n(["我今天早上没去刻墙。走到墙跟前，忘了要干什么。","好像也没什么不好。"],o("从第一天再来一遍。（重置试玩片段）","re"),o("早上好，榫头。")),
      re=n("（所有改建和选择都会清空，回到第一次看见这条街的早上。）",o("重置。",send=["sfl_scene","sfl_event","restart"]),o("算了。")))
    talk("loaf_wrench","wrench",[{"flags":["lo_four"],"node":"four"},{"flags":["lo_night"],"node":"night"},{"flags":["lo_ladder","lo_basket","lo_wounded"],"node":"full"},{"flags":["lo_ladder","lo_basket"],"node":"both"},{"flags":["lo_basket","lo_wounded"],"node":"short"},{"flags":["lo_ladder"],"node":"one"},{"flags":["lo_basket"],"node":"one"},{"flags":["lo_loop"],"node":"loop"},{"node":"a"}],
      a=n(["说明：这条街我走过九百九十九遍。第三夜，城门会从里面打开。我不知道是谁。","补充：钥匙只有一把。再补充：我一直不想说完这句话。"]),
      loop=n(["不要拦他。拦不住。我试过站在门后面，他说“借过”，说得很客气。","建议：给桥上的人另一条路。这样他就没有理由拧那把钥匙了。"]),
      one=n("评估：桥上那一位有路了。担架没有。……敲钟吧，或者再想一天。"),
      short=n("警告：吊篮装了担架，就装不下送饭的人。陛下拧完钥匙，会看见桥上还站着一个。他会去找斧子。"),
      both=n("两条路都通了。请去问问桥头那位守军，担架要不要先走。"),
      full=n("评估：所有人都有路。这句话我从来没有机会说。请让我再说一遍：所有人都有路。"),
      night=n("请先看桥。"),four=n("分析：石灰，面包屑，第四天的灰。样本数量：一。我想留着它。"))
    talk("loaf_king","king",[{"flags":["lo_four"],"node":"four"},{"flags":["lo_boss"],"node":"won"},{"flags":["lo_night"],"node":"night"},{"flags":["lo_loop"],"node":"again"},{"node":"a"}],
      a=n("欢迎，旅行者！今天是集市日，明天是宴会日，后天嘛，后天还没有安排！",o("城门的钥匙在谁手里？","b"),o("祝您集市愉快。")),
      b=n("在我手里，只有这一把。放心，城外要是还有我的人，我是不会锁门的。"),
      again=n(["欢迎，旅行者！今天是集市日，明天是……","您的靴子上有灰。我们的墙是新的，哪儿来的灰呢？"],o("昨晚您开了城门。","c"),o("路上沾的。")),
      c=n("我？开门？影子来的时候？……外面有人吗？",o("有一个孩子。","e"),o("……没有。")),e=n("那当然要开。"),
      night=n("把弩放低。外面还有人没回来。"),
      won=n(["……咳。我的王冠呢？","门没有开。这是我第一次看见第三夜过完。原来天是从那边亮的。"],o("您还好吗？","w1")),
      w1=n([["smith","陛下，钟还差一格到十二下。它走过去，就是第四天。拨回来，明早还是集市。"]],o("第四天会怎么样？","w2",flags=["lo_girl"]),o("第四天会怎么样？","w3",no=["lo_girl"])),
      w2=n([["bakergirl","陛下，第四天还征不征兵？"],"我不知道。我从来没有活到过那天。",["smith","我想试试老去。就试一次。"],"（他把钥匙放在你手里）您替我拧这一次吧。"],to="ask"),
      w3=n([["baker","桥头送回来一副盔甲，里面是空的。陛下，拨回去吧。我只要她明早再推一次店门。"],["smith","拨回去，今晚的事就没人记得了。……我想试试老去。"],"（他把钥匙放在你手里）他们两个都没有错。您替我拧这一次吧。"],to="ask"),
      ask=n("（钥匙很小，还是温的。）",o("让钟走过午夜。第四天。",set=["lo_end","lo_four"]),o("把指针拨回去。明早还是第一天。",set=["lo_end","lo_back"]),o("再想一想。")),
      four=n("第四天。早上好。……说完这句，下一句是什么？",o("随您高兴。")))
    back=lambda f:act_(unflag=f)
    talk("loaf_ladder","none",[{"flags":["lo_night"],"node":"n"},{"flags":["lo_ladder"],"node":"on"},{"flags":["lo_work"],"node":"busy"},{"node":"a"}],
      n=n("（没有时间了。）"),a=n("（中间断了两档。你踩上最下面的横档，手指还差半掌才够得到上面那截。面包店门口的凳板，正好能锯成两块。）",o("把长凳钉上去。","done",set=["lo_ladder","lo_work"]),o("先不动它。")),
      busy=n("（横档要夹着才钉得稳。榫头只有一副夹具，现在正夹在绞盘上。）",o("把夹具挪过来钉梯子。绞盘会接回门闩。","done",no=["lo_rb"],set=["lo_ladder"],send=back(["lo_basket","lo_wounded"])),o("绞盘上那颗铆钉要压到天亮才咬得住，夹具不能动。","busy2",flags=["lo_rb"]),o("先不动它。")),
      busy2=n("（那就明早再来。铆住的那一处，明天不用夹具。）"),
      done=n("（六颗钉子。你踩上去试了试，它吱了一声，没有动。普通钉子，能一直撑到复位。）",o("用扳手的铆钉铆死，留到明天。","rv",flags=["lo_rivet"],no=["lo_rl"],set=["lo_rl"],send=back(["lo_rb"])),o("好了。")),
      on=n("（长凳补上了断档。从这里能一直爬到钟楼的窗口。）",o("用扳手的铆钉铆死，留到明天。","rv",flags=["lo_rivet"],no=["lo_rl"],set=["lo_rl"],send=back(["lo_rb"])),o("拆下来，改主意。",send=back(["lo_ladder","lo_rl","lo_work"])),o("就这样。")),
      rv=n("（铆钉敲进去，半截皮带夹在木头缝里。明天早上，它应该还在。）"))
    talk("loaf_winch","none",[{"flags":["lo_night"],"node":"n"},{"flags":["lo_basket"],"node":"on"},{"flags":["lo_work"],"node":"busy"},{"node":"a"}],
      n=n("（国王的手按在绞盘上。）"),a=n("（左链绷着，尽头是城门的门闩。右链松垂着，一直通到桥头的吊篮。绞盘上只有一个挂钩。）",o("把挂钩换到吊篮那条链子上。","done",set=["lo_basket","lo_work"]),o("拉一次，看看什么会动。",send=["sfl_scene","sfl_event","test"]),o("先不动它。")),
      busy=n("（换挂钩要先夹住离合片。榫头只有一副夹具，现在正夹在梯子上。）",o("把夹具挪过来改绞盘。凳板会拆下来还给面包店。","done",no=["lo_rl"],set=["lo_basket"],send=back(["lo_ladder"])),o("梯子上那颗铆钉要压到天亮才咬得住，夹具不能动。","busy2",flags=["lo_rl"]),o("拉一次，看看什么会动。",send=["sfl_scene","sfl_event","test"]),o("算了。")),
      busy2=n("（那就明早再来。铆住的那一处，明天不用夹具。）"),
      done=n("（挂钩换好了。现在谁来转这个绞盘，动的都是吊篮，门闩纹丝不动。）",o("用扳手的铆钉铆死，留到明天。","rv",flags=["lo_rivet"],no=["lo_rb"],set=["lo_rb"],send=back(["lo_rl"])),o("拉一次，看看什么会动。",send=["sfl_scene","sfl_event","test"]),o("好了。")),
      on=n("（绞盘接着桥头的吊篮。）",o("拉一次，看看什么会动。",send=["sfl_scene","sfl_event","test"]),o("用扳手的铆钉铆死，留到明天。","rv",flags=["lo_rivet"],no=["lo_rb"],set=["lo_rb"],send=back(["lo_rl"])),o("换回门闩，改主意。",send=back(["lo_basket","lo_rb","lo_work","lo_wounded"])),o("就这样。")),
      rv=n("（铆钉敲进挂钩里，半截皮带垂在外面。明天早上，它应该还在。）"))
    talk("loaf_bell","none",[{"flags":["lo_four"],"node":"z"},{"flags":["lo_night"],"node":"n"},{"flags":["lo_met"],"node":"a"},{"node":"no"}],
      z=n("（钟绳换了新的。没有人急着拉它。）"),n=n("（它还在自己响。）"),no=n("（一口警钟。街上有人喊你搭把手，先去看看吧。）"),
      a=n("（敲响它，集市和宴会都会过去，直接到第三夜。）",o("敲钟，从守桥头打起。",set=["lo_rung"]),o("敲钟，直接到午夜。（打过的两批影子不用再打）",flags=["lo_loop"],set=["lo_skip","lo_rung"]),o("再逛一会儿。")))
    note("loaf_steles","（铁匠铺后墙，密密麻麻的刻痕，每十道一组。最后一组旁边是另一种更用力的笔迹：“^orange;第一千次。我走了。锤子给你。^reset;”）")
    Reg.dialogs["loaf_home"]=d("none",[{"node":"a"}],a=n("（撤离信标。这里的进度会保留，下次从第一天早上开始。）",o("返回晨星号",warp="InstanceWorld:sflmorningstar"),o("留下。")))
    for i,q in enumerate(("欢迎来到集市日！面包！刚刚出炉的面包！","我们的城墙从来没有倒过！","你有没有觉得，这句话我好像说过？","明天是宴会日，凳子都被宫里借走了，只好站着吃。","昨天晚上我梦见钟敲了十二下。真怪，电子人是不做梦的。","小徒弟？往桥上跑了。那孩子从来不走路。")): Reg.dialogs["loaf_f%d"%i]=one("citizen4",[q])
    link("sflmorningstar",WORLD,"ms_launch")
# ---------------------------------------------------------------- 场景
SHADE={"type":"sflloafshade","spawn":"npc","species":["human"]}
def scene(s):
    on=s.on; D=lambda t,**a:{"delay":t,**a}; rad=lambda *L:{"radio":[list(q) for q in L],"fresh":True}; HOME={"kingday":[KING[0],KING[1]+2]}
    F_=G+2                                               # 人物中心比脚底高两格半
    day=[["loaf_king",[330,G+5],-1],["loaf_smith",[454,F_],-1],["loaf_baker",[402,F_],-1],["loaf_boy",[408,F_],-1],["loaf_girl",[166,F_],-1],["loaf_guard",[160,F_],-1]]
    night=[["loaf_king",[286,F_],-1],["loaf_smith",[242,RP+2],-1],["loaf_baker",[296,F_],-1],["loaf_boy",[408,F_],-1],["loaf_girl",[172,F_],-1],["loaf_guard",[166,F_],-1]]
    hi=[HOIST,RP+1]; roof=[229,RP+1]; low=[HOIST,G+.03]         # 篮底刚好高出地面一点：人先站在上面，升起来才带得动
    up=lambda sp=9:{"carry":["basket",[hi,roof],sp]}; down=lambda sp=11:{"carry":["basket",[hi,low],sp]}; load=lambda q:{"group":"basket","order":"sfl_load","arg":q}
    rider=lambda u,f:{"path":[u,[[HOIST,G+2],[HOIST,RP+3],[229,RP+3],[244,RP+2]] if f else [[HOIST,G+2],[HOIST,RP+3],[229,RP+3],[246,RP+2]],9]}
    climb=lambda u:{"path":[u,[[233,F_],[233,RP+3],[238,RP+2],[250,RP+2]],7]}
    crowd=[{"spawn":"npc","type":"sflloaffolk","species":["glitch"],"group":"crowd","at":[x,G+3],"quiet":True,"params":{"scriptConfig":{"mode":"wander","wanderRange":w,"dialogId":"loaf_f%d"%i}}} for i,(x,w) in enumerate(((298,5),(308,6),(357,6),(380,7),(424,4),(476,7)))]
    morning=[{"clear":["shade","horde","boss","crowd"]},{"sky":.12},{"place":day},{"send":["loaf_gate","sfl_open",True]},load("empty"),{"carry":["basket",[low],60]}]+crowd
    keepday=[{"when":{"no":["lo_rl"]},"unflag":["lo_ladder"]},{"when":{"no":["lo_rb"]},"unflag":["lo_basket"]}]
    # 每次进图、每次复位都从第一天早上开始
    on("start",{},{"unflag":PASS+["lo_back"]},{"when":{"no":["lo_four"]},"unflag":["lo_boss","lo_girl","lo_dead"]},{"spawn":"vehicle","type":"sflbasket","group":"basket","at":low,"quiet":True,"params":{"beam":RP+16}},*[{"delay":1,**a} for a in morning])
    on("hello",{"no":["lo_met","lo_loop"]},D(1.5,**rad(["none","面包刚刚出炉。整条街都是香味。"],["baker","早啊！那边那位！搭把手？"])))
    # 第一天的送饭：关门、断梯，都让玩家先看一遍
    dd=lambda t,**a:D(t,when={"no":["lo_night","lo_loop"]},**a); past=[[345,F_],[341,G+6],[318,G+6],[314,F_]]
    on("d_run",{"flags":["lo_met"],"no":["lo_loop","lo_night","lo_rung"]},dd(1,objective="看看面包送到哪儿"),dd(1,path=["loaf_boy",[*past,[172,F_]],14]),dd(1,**rad(["baker","靠边那只别塞底下。底下的要压扁。"],["bakerboy","知道，顶上那只给守桥的。师父，你每次都多烤一个。"],["baker","她戴着铁手套，单手解不开绳。你把纸角给她留着。"])),dd(18.5,**rad(["bakergirl","还烫。谢了。……换岗了，关门！"])),dd(19.5,send=["loaf_gate","sfl_open",False]),
      dd(21,path=["loaf_boy",[[233,F_],[233,G+7],[233,F_],[233,G+8],[233,F_]],7]),dd(27,**rad(["bakerboy","就差两档！……算了，等他们换完岗。"])),dd(33,send=["loaf_gate","sfl_open",True]),dd(34,path=["loaf_boy",[*past[::-1],[408,F_]],14]),dd(34,objective="在街上看一看，准备好了就去敲钟"))
    ROD=["loaf_shaft1","loaf_shaft2"]; KEY=["loaf_key",*ROD]; turn=lambda t,on=True,**a:D(t,send=[KEY,"sfl_use" if on else "sfl_reset"],**a); bolt=lambda t,on=True,**a:D(t,send=["loaf_latch","sfl_use" if on else "sfl_reset"],**a); still=[turn(.9,False),bolt(.9,False)]
    # 拉绞盘
    on("test",{"flags":["lo_never"]},D(0,send=[ROD,"sfl_use"]),bolt(.4,when={"no":["lo_basket"]}),bolt(3.2,False),D(3.2,send=[ROD,"sfl_reset"]),{"when":{"no":["lo_basket"]},**rad(["smith","听见没有？动的是门闩。"])},{"when":{"no":["lo_basket"]},"send":["loaf_gate","sfl_open",False]},D(3,when={"no":["lo_basket","lo_night"]},send=["loaf_gate","sfl_open",True]),
      {"when":{"flags":["lo_basket"]},**load("flour")},{"when":{"flags":["lo_basket"]},**up()},{"when":{"flags":["lo_basket"]},**rad(["smith","面粉袋上去了！门闩没动。你看桥头！"])},D(12,when={"flags":["lo_basket"],"no":["lo_night"]},**down()),D(20,when={"no":["lo_night"]},**load("empty")))
    # 敲钟
    on("n_in",{"flags":["lo_rung"],"no":["lo_night"]},{"flag":"lo_night"},{"flag":"lo_first"},{"unflag":["lo_rung"]},{"cinematic":"/cinematics/sfl/loaf_night.cinematic"},D(.8,sky=.78),D(.8,clear=["crowd"]),D(.8,place=night),D(.8,**load("empty")),D(.8,**{"carry":["basket",[low],60]}),D(.8,send=["loaf_gate","sfl_open",False]),
      {"when":{"no":["lo_sub"]},"delay":.9,"place":[["loaf_boy",[218,F_],-1]]},{"when":{"flags":["lo_sub"]},"delay":.9,"place":[["loaf_baker",[218,F_],-1]]},
      *still,D(4.2,checkpoint=[250,RP+1]),D(4.2,when={"no":["lo_skip"]},objective="守住桥头"),D(4.2,when={"no":["lo_skip"]},**rad(["smith","影子上来了！从窗口下去，外墙有踏板！守住桥头！"])))
    G_=lambda g,x,c,d=0,**e:{**SHADE,"delay":d,"group":g,"at":[x,G+4],"count":c,"step":[5,0],"params":{"scriptConfig":{"advance":196}},"keep":True,**e}
    on("n_skip",{"after":["n_in",6],"flags":["lo_skip"]},{"send":["sfl_scene","sfl_event","n_turn"]})
    on("n_w1",{"after":["n_in",7],"no":["lo_skip"]},G_("shade",112,4),{"objective":"守住桥头：第一批影子"})
    on("n_w2",{"dead":"shade","after":["n_w1",4]},{"objective":"守住桥头：第二批影子"},rad(["bakergirl","还有！田埂后面！"]),G_("shade",108,3,1.5),G_("shade",116,2,1.5,type="sflloafice",species=["glitch"]),G_("shade",120,2,7))
    # 午夜。谁在桥上，路通不通，由白天的改建决定
    on("n_turn",{"dead":"shade","after":["n_w2",10]},{"flag":"lo_turn"},{"objective":"……"},{"shake":[2,.6]},rad(["none","（钟敲第十二下。田野尽头，黑暗整个站了起来。）"]),
      D(5.5,when={"no":["lo_sub","lo_ladder"]},**rad(["bakerboy","师父！我够不着梯子！"],["baker","踩凳子！……凳子呢？"])),D(5.5,when={"flags":["lo_sub"],"no":["lo_ladder"]},**rad(["baker","梯子断了一截！我够不着！"],["bakerboy","师父你踩凳子！……凳子让宫里借走了！"])))
    on("n_open",{"after":["n_turn",11],"no":["lo_ladder","lo_basket"]},rad(["none","（门外有人拍门。墙上那把钥匙的影子转了半圈，杆子跟着动了。）"],["king","把弩放低。我要开门。"]),turn(.4),bolt(1.8),D(3.5,send=["loaf_gate","sfl_open",True]),D(3.5,shake=[1.5,1]),D(4,**{**SHADE,"group":"horde","at":[190,G+4],"count":7,"step":[5,0],"params":{"scriptConfig":{"advance":330}}}),D(5.5,**rad(["wrench","是他。……原来是他。"])),D(11,flag="lo_back"))
    on("n_axe",{"after":["n_turn",11],"flags":["lo_basket","lo_wounded"],"no":["lo_ladder"]},turn(0),{"flag":"lo_carried"},load("guard"),D((HOIST-172)/9,**up()),rider("loaf_girl",True),{"when":{"no":["lo_sub"]},**rad(["bakergirl","接住前杠！还有人在下面！"],["king","孩子还在桥上。……钥匙拧不动门闩了？拿斧子来。"])},{"when":{"flags":["lo_sub"]},**rad(["bakergirl","接住前杠！还有人在下面！……爸？怎么是你？"],["king","面包师还在桥上。……钥匙拧不动门闩了？拿斧子来。"])},D(11,send=["loaf_gate","sfl_open",True]),D(11,shake=[2,1.4]),D(11.5,**{**SHADE,"group":"horde","at":[190,G+4],"count":7,"step":[5,0],"params":{"scriptConfig":{"advance":330}}}),D(17,flag="lo_back"))
    who=lambda f:[{"when":{"no":["lo_sub"]},**f("loaf_boy")},{"when":{"flags":["lo_sub"]},**f("loaf_baker")}]
    on("n_ladder",{"after":["n_turn",7],"flags":["lo_ladder"]},*who(climb),turn(2.5),turn(6,False),D(6,when={"no":["lo_sub"]},**rad(["none","（钟窗那边，纸包擦过石头。）"],["bakerboy","陛下！别开了！给您留了一个！"],["king","（钥匙停在锁里。）……还是热的。"])),D(6,when={"flags":["lo_sub"]},**rad(["baker","上来了！……少了一个。算了，记陛下账上。"],["king","（钥匙停在锁里。）记上。"])),D(8,flag="lo_saved"))
    on("n_both",{"after":["n_turn",8],"flags":["lo_ladder","lo_basket","lo_wounded"]},D(0,send=[ROD,"sfl_use"]),{"flag":"lo_carried"},load("guard"),D((HOIST-172)/9,**up()),rider("loaf_girl",True),{"flag":"lo_girl"},D(1,path=["loaf_guard",[[233,F_],[233,RP+3],[238,RP+2],[254,RP+2]],15]),D(3,**rad(["bakergirl","担架上去了！你也快走，走梯子！"])),D(9,**rad(["bakergirl","桥头没有人了！"])))
    on("n_basket",{"after":["n_turn",11],"flags":["lo_basket"],"no":["lo_ladder","lo_wounded"]},*who(lambda u:{"go":[u,[HOIST,G+2]]}),turn(4),D(4.5,**up()),*[{"delay":4.5,**a} for a in who(lambda u:rider(u,False))],*[D(5,when={k:["lo_sub"]},**rad([w,"先别开！您手里那把钥匙在拉我！"],["king","（第二次拧钥匙）门闩没有动。……这把钥匙，明天还是管面包的吗？"])) for k,w in(("no","bakerboy"),("flags","baker"))],D(14,flag="lo_saved"),D(15,**down()),
      D(17,**rad(["smith","吊篮又放下去了！外面的，站上去！"])))
    on("n_ride",{"enter":[HOIST-3,G,HOIST+3,G+5],"after":["n_basket",23]},D(.8,**up()))
    on("n_fetch",{"after":["n_basket",44],"no":["lo_boss"]},{"move":[250,RP+2],"from":[0,0,WX0-1,H]})
    # 复位。早上的话按铆钉在哪里区分：没拿到、拿到没铆、铆梯子、铆绞盘
    BK=["baker","早啊。搭把手？明晚宫里来借凳子。"]
    on("n_reset",{"flags":["lo_back"]},{"cinematic":"/cinematics/sfl/loaf_day.cinematic"},D(.8,unflag=NIGHT+DAILY+["lo_back"]),*[{"delay":.85,**a} for a in keepday+morning],*still,D(.9,move=[393,G+2]),D(.9,checkpoint=[393,G+2]),D(1,flag="lo_fell"),D(1,flag="lo_loop"),D(1,objective="第一天，早上"),
      *[D(4,when={"flags":a,"no":["lo_end",*b]},**rad(*L)) for a,b,L in(
        ([],["lo_rivet"],(BK,["wrench","说明：请看我的胳膊。这道凹痕，跟昨天那根门闩一样宽。请带我去找榫头。"])),
        (["lo_rivet"],["lo_rl","lo_rb"],(BK,["wrench","说明：您把铆钉带回来了。补充：它没有铆在哪一处，昨天钉的东西都还回去了。"])),
        (["lo_rl","lo_vow"],[],(["wrench","说明：凳板还在。补充：奇怪，店里又在找凳子。去桥上问问她，今天还要不要那趟吊篮。"],)),
        (["lo_rl"],["lo_vow"],(["wrench","说明：凳板还在梯子上。补充：今天的夹具空出来了，可以去改另一处。"],)),
        (["lo_rb"],[],(BK,["wrench","说明：挂钩还在，篮子是空的。她今天还没答应把人抬上去。"])))],
      *[D(4,when={"flags":["lo_end",*a],"no":b},**rad(["bakergirl",g],["none","（她推门进来，重新把双手埋进面盆。她不记得你。%s）"%t])) for a,b,g,t in((["lo_rl"],[],"爸，你怎么又把和面的凳子借出去了？","只有铆在梯子上的凳板，还在。"),(["lo_rb"],[],"爸，面我来揉。","只有铆住的那个挂钩，还在。"),([],["lo_rl","lo_rb"],"爸，面我来揉。","昨天钉的东西，一样也没有留下。"))],D(5,rearm=["n_reset"]))
    # 门没有开：王冠接管他的双手
    AR=[276,390]
    on("n_crown",{"flags":["lo_saved"],"no":["lo_boss"],"enter":[WX0-6,G,420,H]},{"flag":"lo_won"},{"flag":"lo_fell"},{"flag":"lo_crown"},{"checkpoint":[300,G+2]},rad(["king","门没有开。……门没有开？这里应该由我谢幕。这句台词是谁的？"],["wrench","王冠在动。那不是他。请把他打醒，用力适中。"]),D(3.5,shake=[1.5,1]),D(4,place=[["loaf_king",[330,5],1]]),D(4,when={"no":["lo_sub"]},place=[["loaf_baker",[404,F_],-1]]),D(4,objective="把无名王从王冠手里救出来"),
      D(4,spawn="monster",type="sfltitan_king",group="boss",at=[330,G+20],keep=True,params={"arena":AR}),D(9,when={"flags":["lo_ladder"],"no":["lo_sub"]},**rad(["bakerboy","线！钟背后有线！我够得着！你上来转轮子！"])),D(9,when={"flags":["lo_ladder","lo_sub"]},**rad(["baker","钟背后有几根紫线！我扯住了，你上来转轮子！"])),D(12,when={"flags":["lo_basket"]},**rad(["smith","绞盘空出来了！用它把礼炮掀起来！"])))
    on("cut",{"flags":["lo_never"]},{"group":"boss","order":"sfl_stagger","arg":{"time":4.5,"part":.13}},{"shake":[1,1]},rad(["wrench","线断了一股！趁现在！"]),D(18,send=["loaf_reel","sfl_reset"]))
    on("cannon",{"flags":["lo_never"]},{"projectile":{"type":"sflshell","at":[366,G+9],"dir":[-.45,1],"count":3,"jitter":[1,1],"params":{"speed":70,"timeToLive":.45}}},D(.45,**{"group":"boss","order":"sfl_stagger","arg":{"time":3.5,"part":.16}}),D(.45,shake=[1.5,1.6]),D(22,send=["loaf_cannon","sfl_reset"]))
    on("n_beat",{"dead":"boss","after":["n_crown",8]},{"flag":"lo_boss"},{"flag":"lo_beat"},{"unflag":["lo_crown"]},{"when":{"no":["lo_girl"]},"flag":"lo_dead"},{"shake":[3,1.2]},D(2.5,sky=.93),D(2.5,place=[["loaf_king",[322,F_],1],["loaf_smith",[312,F_],1],["loaf_boy",[332,F_],-1]]),D(2.5,when={"flags":["lo_girl"]},place=[["loaf_girl",[336,F_],-1]]),D(2.5,when={"no":["lo_girl"]},place=[["loaf_girl",[330,5],1],["loaf_baker",[338,F_],-1]]),D(2.5,when={"no":["lo_girl"]},place=[["loaf_guard",[396,F_],1]]),D(3,objective="和无名王说话"),D(3,**rad(["king","……咳。烫。这个面包，是烫的。"])))
    on("n_four",{"flags":["lo_four","lo_end","lo_night"]},{"unflag":PASS},{"cinematic":"/cinematics/sfl/loaf_four.cinematic"},D(.8,sky=.05),*[{"delay":.9,**a} for a in crowd],D(.9,send=["loaf_gate","sfl_open",True]),D(.9,place=[["loaf_king",[330,G+5],-1],["loaf_smith",[454,F_],-1],["loaf_baker",[402,F_],-1],["loaf_boy",[392,F_],-1]]),D(.9,when={"flags":["lo_girl"]},place=[["loaf_girl",[407,F_],-1],["loaf_boy",[397,F_],1]]),D(1,objective="第四天"),
      *[D(4,when=q,**rad(["smith","早上好，陛下。……这样就行。"],*L,["none","（试玩片段到这里结束。可以在街上走走，也可以找榫头从头再来一遍。）"])) for q,L in(({"flags":["lo_girl"]},(["bakergirl","爸，水多了。明天少放一勺。"],["baker","明天。……好，明天。"],["bakergirl","我守第一炉。你想去那条船，就赶紧去。再晚我可要改主意了。"],["bakerboy","船上的炉子有多大？"])),({"no":["lo_girl"]},(["bakerboy","师父今天把盐放了两回。我得留下帮他看着点。"],)))])
    on("restart",{"flags":["lo_never"]},{"unflag":NIGHT+DAILY+["lo_back","lo_four","lo_end","lo_rivet","lo_rl","lo_rb","lo_vow","lo_jar","lo_ladder","lo_basket","lo_loop","lo_met","lo_fell","lo_won","lo_beat"]},{"cinematic":"/cinematics/sfl/loaf_day.cinematic"},*[{"delay":.85,**a} for a in morning],D(.9,move=[393,G+2]),D(2,rearm=["n_*","d_*","hello"]))
    L=[e["id"] for e in s.ev if e["id"].startswith("n_") and e["id"]!="n_reset"]; next(e for e in s.ev if e["id"]=="n_reset")["act"].insert(1,D(.8,rearm=L))
    s.targets+=[{"when":{"flags":["lo_night"],"no":["lo_turn"]},"groups":["shade"],"at":[182,G+2]},{"when":{"flags":["lo_crown"]},"groups":["boss"],"at":[330,G+15]}]
def maps(out,dump,world,sky):
    basket(out,dump)
    for t,b,name,hp in(("sflloafshade","shadowGuardian","影卫",95),("sflloafice","ice_iceKnight","旧王朝骑士",110)):
        L=["钟响了。","开门。","天亮以前。"]
        dump({"type":t,"baseType":A+b,**kit(A+b),"scripts":["/npcs/bmain.lua","/npcs/sfl/advance.lua","/scripts/sfl/scale.lua"],"persistent":False,"npcname":name,"nametagColor":[255,120,100],"levelVariance":[0,0],"dropPools":["sflsoldier"],"damageTeamType":"enemy","damageTeam":2,
          "scriptConfig":{"questGenerator":{"pools":[],"enableParticipation":False},"dialog":{x:{q:{"default":L} for q in ["default"]+S7} for x in("attack","reattack","converse","greeting")}},"statusControllerSettings":{"stats":{"maxHealth":{"baseValue":hp},"powerMultiplier":{"baseValue":.45},"breathProtection":{"baseValue":1.0}}}},out,"/npcs/sfl/foes/%s.npctype"%t)
    wear=[[0,[{"chest":[{"name":"peasantchest","parameters":{"colorIndex":c}} for c in(1,3,5,8)],"legs":[{"name":"peasantlegs","parameters":{"colorIndex":c}} for c in(1,3,5,8)]}]]]
    dump({"type":"sflloaffolk","baseType":"base","npcname":"集市上的人","nametagColor":[200,190,170],"persistent":False,"damageTeamType":"ghostly","damageTeam":0,"dropPools":[],"scripts":["/npcs/sfl/story.lua"],"initialScriptDelta":3,"scriptConfig":{"mode":"wander"},"items":{"override":wear},"statusControllerSettings":{"stats":{"invulnerable":{"baseValue":1.0}}}},out,"/npcs/sfl/sflloaffolk.npctype")
    s=town_map(); m=s.m
    for c,x,u in(("king",330,"loaf_king"),("smith",454,"loaf_smith"),("baker",402,"loaf_baker"),("bakerboy",408,"loaf_boy"),("bakergirl",166,"loaf_girl"),("bridgeguard",160,"loaf_guard")): s.person(x,G+3 if c=="king" else G,c,uid=u,**({"dialogId":u} if c!="bridgeguard" else {}))
    s.person(398,G,"wrench",uid="loaf_wrench",dialogId="loaf_wrench",mode="follow"); m.air(322,3,16,6,None)       # 地下的小房间，暂时不在场的人待在这里
    scene(s)
    def day(top,light):
        z=sky(top,light=light); c=z["skyColoring"]; c.update(morningColors=[[150,150,190],[250,206,160]],dayColors=[[104,156,214],[246,226,188]],eveningColors=[[90,70,120],[230,140,96]],nightColors=[[8,8,26],[52,30,66]]); c.update(morningLightColor=[214,196,184],dayLightColor=[232,228,216],eveningLightColor=[160,120,120],nightLightColor=[92,92,132]); return z
    def reg(name,size,h,z,music,c,*a,**k):
        z["skyColoring"]=day((104,156,214),230)["skyColoring"]; world(name,size,h,z,music,c,*a,**k)
    p=out+"/scripts/sfl/scene_%s.config"%WORLD
    s.out(out,dump,reg,sky,"/parallax/surface/garden.parallax",230,((104,156,214),(246,226,188)),"/music/arctic-constellation1.ogg",ambient=.35,lights=None,surface=G+10,threat=4)
    q=json.load(open(p)) if os.path.exists(p) else None
    if q: q["keep"]=[[0,0,W-1,H-1]]; dump(q,out,"/scripts/sfl/scene_%s.config"%WORLD)
if __name__=="__main__":
    import sys, props; s=town_map(); s.sketch("/tmp/loaf_sk.png",(110,30,W,130),3,(120,160,210)); s.render("/tmp/loaf.png",(140,38,W,130),.5,(120,160,210)); s.walk() if "walk" in sys.argv else None
