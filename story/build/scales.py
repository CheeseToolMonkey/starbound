"""试玩样板 天平站：第八章的投毒案。一间能重复操作的宴会厅，独立的地图、标记（bt_）和任务，不改现有主线。
剧本出自 docs/story/08.md。物件和四席画面都是占位图，名字和尺寸列在 docs/art/README.md，由 Codex 重画。"""
import json, math, os
from PIL import ImageDraw
from chap import *
from ms import *
from pix import *
from props import prop, feet, SPACES
WORLD="sflscales"
PLAIN=["sfld_c8_plant2","sfld_c8_cab","wflowerpot"]        # 不发光的陈设：熄灯时宴会厅要真的黑。方块摆件和方椅远看像缺贴图，不用
W,H,Y=540,130,40
# ---------------------------------------------------------------- 占位图
def stand(p,w): p.box(w/2-2,18,4,18,"iron",bevel=1.5); p.box(1,16,w-2,4,"brass",c=1,bevel=1.5); p.box(w/2-6,35,12,5,"iron",c=2,bevel=2)
def cupart(p,x): p.poly([(x-4,7),(x+4,7),(x+3,16),(x-3,16)],"ivory",bevel=1.5); p.limb([(x+4,9),(x+7,11),(x+4,14)],[.8,.8,.8],"ivory",n=4)
def cardart(p,x,y): p.box(x-5,y,11,9,"night",c=1,bevel=1); p.glow([(x-3,y+3),(x+3,y+3)],"gold",halo=False); p.glow([(x-3,y+6),(x+1,y+6)],"cyan",halo=False)
@prop("sfltseat",4,5)
def _(p,u): p.box(3,0,5,38,"wood",bevel=1.5); p.box(3,18,25,5,"red",c=1,bevel=2); p.box(24,22,4,18,"wood",bevel=1.5); p.poly([(4,2),(12,4),(12,16),(4,17)],"red",bevel=2)
@prop("sfltempty",5,6)
def _(p,u):
    p.box(3,6,5,40,"wood",bevel=1.5); p.box(3,26,28,5,"cloth",c=1,bevel=2); p.box(27,30,4,18,"wood",bevel=1.5); p.poly([(20,18),(26,18),(25,25),(21,25)],"steel",bevel=1.5)
    if u: cardart(p,14,8)
@prop("sfltcard",3,5)
def _(p,u):
    stand(p,24)
    if not u: cardart(p,11,6)
@prop("sfltcup",3,5)
def _(p,u):
    stand(p,24)
    if not u: cupart(p,11)
@prop("sfltcupb",3,5)
def _(p,u):
    stand(p,24)
    if u: cupart(p,11)
@prop("sfltkettle",4,5)
def _(p,u): stand(p,32); p.ball(15,9,7,"steel",ry=6); p.poly([(21,9),(29,3),(30,5),(23,12)],"steel",bevel=1.5); p.limb([(9,5),(15,0),(21,5)],[1,1,1],"brass",n=6); p.glow([(12,7),(14,6)],"white",halo=False)
@prop("sfltlever",4,8)
def _(p,u):
    p.box(2,4,28,58,"iron",c=3,bevel=3); p.box(7,12,18,30,"black",c=1,bevel=1); a=.7 if u else -.7; q=rot([(14,30),(14,10),(18,10),(18,30)],a,(16,28)); p.poly(q,"steel",bevel=1); t=rot([(16,9)],a,(16,28))[0]; p.ball(t[0],t[1],3.4,"red"); [p.box(8,y,4,2,"brass",bevel=.5) for y in range(14,40,5)]; p.glow([(10,50),(22,50)],"gold",halo=False)
@prop("sfltscreen",5,10)
def _(p,u):
    for i,x in enumerate((0,13,26)): p.box(x,2+i%2*2,14,74,"wood",bevel=2); p.box(x+2,6+i%2*2,10,64,"cloth",c=1,bevel=1.5); p.line([(x+4,20),(x+9,30),(x+5,44),(x+9,60)],"gold",4)
@prop("sfltbattery",4,4)
def _(p,u):
    p.box(1,8,30,24,"iron",c=2,bevel=2.5); p.box(5,12,22,11,"black",bevel=1)
    if not u: [p.glow([(x+1,15),(x+3,15),(x+3,19),(x+1,19)],"green",w=2) for x in(7,13,19)]; p.glow([(7,28),(25,28)],"green",w=2)
    else: p.box(18,0,10,8,"steel",c=1,bevel=1.5); p.glow([(7,28),(9,28)],"red",halo=False)
@prop("sfltkey",4,5)
def _(p,u): p.poly([(5,39),(8,18),(23,18),(26,39)],"iron",bevel=3); p.poly([(2,18),(6,9),(25,9),(29,18)],"steel",bevel=2.5); p.ball(15.5,11,5,"brass",ry=3); p.ball(15.5,9,3.5,"teal",ry=2.4); p.glow([(10,26),(21,26)],"cyan",halo=False)
@prop("sfltmic",4,6)
def _(p,u): p.box(14,14,4,30,"brass",bevel=1.5); p.box(7,43,18,5,"iron",c=2,bevel=2); p.poly(ngon(15.5,9,8,14),"iron",bevel=2.5); [p.line([(10,y),(21,y)],"steel",2) for y in(5,9,13)]; p.box(10,27,12,8,"red",c=2,bevel=2); p.glow([(14,31),(18,31)],"red",halo=False)
@prop("sflttest",2,5)
def _(p,u): p.box(6,14,4,22,"brass",bevel=1); p.box(3,35,10,5,"iron",c=1,bevel=1.5); p.ball(7.5,8,6,"night"); None if u else p.glow([(6,8),(9,8)],"green",w=3)
@prop("sflttlamp",7,4,("background",))
def _(p,u):
    p.box(26,0,4,14,"brass",bevel=1.5); p.box(4,13,48,5,"brass",c=2,bevel=2)
    for x in(8,20,32,44): p.poly([(x-3,18),(x+7,18),(x+5,27),(x-1,27)],"ivory",bevel=1.5); None if u else p.glow([(x,24),(x+4,24)],"gold",w=2)
@prop("sfltsconce",2,3,("background",))
def _(p,u): p.box(6,8,4,14,"brass",bevel=1.5); p.poly([(3,2),(13,2),(11,10),(5,10)],"ivory",bevel=1.5); None if u else p.glow([(6,6),(10,6)],"gold",w=2)
SPACES["sfltfloor"]=[[0,0]]          # 桌上东西挨得紧，空出来的只有一格
@prop("sfltfloor",2,1)
def _(p,u): p.box(1,5,14,3,"iron",bevel=1); p.glow([(5,5),(10,5)],"gold",halo=False) if u else None      # 应急地灯：平时不亮，厅灯灭了才亮
def drape(n,mat,sign):
    @prop(n,6,12,("background",))
    def _(p,u):
        p.box(0,0,48,5,"brass",c=2,bevel=2); p.poly([(4,5),(44,5),(44,78),(24,92),(4,78)],mat,bevel=3); [p.line([(x,8),(x,76)],mat,1) for x in(14,33)]; p.line([(7,9),(7,76),(24,88),(41,76),(41,9)],"gold",4); sign(p)
drape("sfltflag_ally","teal",lambda p:(p.poly(ngon(24,38,12,4),"ivory",bevel=2),p.box(21,52,6,14,"ivory",bevel=1.5)))
drape("sfltflag_guild","violet",lambda p:(p.ball(24,38,12,"gold"),p.poly(ngon(24,38,6,6),"violet",bevel=1.5)))
drape("sfltflag_sand","sand",lambda p:p.poly([(24,24),(34,42),(30,54),(18,54),(14,42)],"teal",bevel=3))
drape("sfltflag_church","ivory",lambda p:(p.poly([(24,22),(32,38),(24,58),(16,38)],"gold",bevel=2.5),p.ball(24,38,4,"night")))
drape("sfltflag_red","red",lambda p:(p.ball(24,40,13,"gold"),p.ball(24,40,9,"red")))
@prop("sfltstain",6,1)
def _(p,u):
    if u: p.poly([(2,7),(8,4),(20,5),(34,3),(45,7)],"teal",bevel=1); p.glow([(12,6),(30,6)],"cyan",halo=False)
@prop("sfltpost",5,12)
def _(p,u):
    p.box(4,0,32,8,"gold",c=2,bevel=2.5); p.box(9,8,22,78,"stone",bevel=4); p.box(4,86,32,10,"gold",c=2,bevel=2.5); [p.line([(x,12),(x,82)],"stone",1) for x in(15,24)]; p.box(12,50,16,12,"iron",c=1,bevel=1.5)
    if u: cardart(p,19,51); [p.ball(x,y,3.5,"black") for x,y in((15,30),(25,38),(19,22))]
@prop("sfltbeam",12,6)
def _(p,u):
    if u: p.poly([(0,40),(88,8),(95,18),(6,47)],"iron",bevel=4); p.line([(8,41),(88,13)],"gold",5); [p.poly([(x,47),(x+4,38),(x+12,40),(x+15,47)],"stone",bevel=2) for x in(4,60,76)]
def arm(out,dump):
    """斟酒臂：吊在天花板导轨上，跟着席签走。off 收起，on 通电，pour 出水"""
    D="/vehicles/sfl/"; w,h=56,128; S=Image.new("RGBA",(w*3,h)); L=Image.new("RGBA",(w*3,h))
    for i in range(3):
        p=Pix(w,h); p.box(8,0,40,9,"brass",c=3,bevel=2.5); p.box(23,8,10,30,"steel",bevel=2.5); p.ball(28,40,8,"brass"); p.box(24,44,8,22,"steel",bevel=2); p.poly([(17,64),(39,64),(34,80),(22,80)],"iron",bevel=2.5); p.ball(28,71,4,"black")
        if i: p.glow([(27,71),(29,71)],"red",w=2); p.glow([(14,4),(42,4)],"green",halo=False)
        if i==2: p.glow([(28,82),(28,125)],"cyan",w=3,on=False); [p.glow([(28+d,120),(28+d*2,126)],"cyan",on=False) for d in(-6,6)]      # 水柱在机身外面，要 on=False 才画得出来
        S.paste(p.im(),(i*w,0)); L.paste(p.lit(),(i*w,0))
    os.makedirs(out+D,exist_ok=True); fr={"frameGrid":{"size":[w,h],"dimensions":[3,1],"names":[["off","on","pour"]]}}
    for n,q in(("arm",S),("armlit",L)): q.save(out+D+"table%s.png"%n); dump(fr,out,D+"table%s.frames"%n)
    st=("off","on","pour"); part=lambda n,**k:{"properties":{"centered":True,"offset":[0,-8],**k},"partStates":{"load":{q:{"properties":{"image":D+"table%s.png:"%n+q}} for q in st}}}
    dump({"animatedParts":{"stateTypes":{"load":{"default":"off","states":{q:{} for q in st}}},"parts":{"body":part("arm",zLevel=2),"lit":part("armlit",zLevel=3,fullbright=True)}},"lights":{"lamp":{"active":False,"position":[0,-10],"color":[120,54,36]},"water":{"active":False,"position":[0,-14],"color":[110,190,205]}},"sounds":{"move":["/sfx/objects/wooden_elevator_loop1.ogg"],"pour":["/sfx/tools/watergun_loop1.ogg"] if False else ["/sfx/objects/wooden_elevator_hit.ogg"]}},out,D+"tablearm.animation")
    dump({"name":"sfltablearm","boundBox":[-3.5,-16,3.5,1],"slaveControlTimeout":2.0,"slaveControlHeartbeat":1.0,"canBeHit":False,"persistent":False,"script":D+"tablearm.lua","animation":D+"tablearm.animation",
      "movementSettings":{"collisionPoly":[[-1,-1],[1,-1],[1,0],[-1,0]],"mass":4,"gravityEnabled":False,"collisionEnabled":False,"physicsEffectCategories":[]},"loungePositions":{},"physicsCollisions":{}},out,D+"tablearm.vehicle")
# ---------------------------------------------------------------- 四席画面：同一间屋子，每个座位只看得见一部分
SW,SH=420,150
LEVER,SCREEN,EMPTY,GUILD,SANDE,KETTLE,ARM,PRIEST,VILGA,CART,LAMP=34,64,88,120,172,196,226,276,336,312,404
def hall(slot):
    """一秒一格：1 拉闸，2 餐臂醒来，3 出水，4 闸推回去、扣子崩断"""
    im=Image.new("RGB",(SW,SH),(20,26,44)); d=ImageDraw.Draw(im); R=d.rectangle; F=120
    for x in range(0,SW): v=x/SW; d.line([x,0,x,F],fill=(int(18+50*v**3),int(24+34*v**3),int(42+10*v)))
    [R([x,0,x+5,F],fill=(28,34,54)) for x in range(20,SW,58)]; R([0,F,SW,SH],fill=(12,14,24)); d.line([0,F,SW,F],fill=(90,80,70))
    ink=(8,10,18); rim=(196,128,74)
    def man(x,face=1,arm=None,hat=0):
        d.ellipse([x-6,62,x+6,75],fill=ink); d.polygon([(x-10,F),(x-9,80),(x-4,75),(x+4,75),(x+9,80),(x+10,F)],fill=ink); d.line([x+6,64,x+7,72],fill=rim); d.line([x+10,82,x+11,F-2],fill=rim)
        if hat: d.polygon([(x-7,64),(x,50),(x+7,64)],fill=ink)
        if arm: d.line([x+(8 if arm[0]>x else -8),84,*arm],fill=ink,width=5)
    # 配电龛、闸、屏风、空椅
    R([8,34,56,F],fill=(34,38,54)); R([24,56,44,96],fill=(60,66,84)); R([28,60,40,92],fill=ink); a=(34,88) if slot in(1,2,3) else (34,64); d.line([34,78,*a],fill=(190,196,210),width=3); d.ellipse([a[0]-4,a[1]-4,a[0]+4,a[1]+4],fill=(200,60,50))
    if slot in(1,4):
        y=a[1]; d.polygon([(62,y+16),(44,y+2),(38,y-4),(35,y+4),(42,y+12),(60,y+30)],fill=(70,86,120)); d.line([58,y+14,47,y+5],fill=(120,140,180))
        for k in range(3): q=(56-k*5,y+18-k*5); R([q[0],q[1],q[0]+3,q[1]+3],fill=(236,200,110)) if not(slot==4 and k==2) else R([q[0]-6,q[1]+8,q[0]-5,q[1]+11],fill=(236,200,110))
    for i in range(3): R([SCREEN-6+i*6,30+i%2*3,SCREEN-1+i*6,F],fill=(64,46,40),outline=(100,74,54))
    R([EMPTY-6,70,EMPTY-3,F],fill=(70,44,40)); R([EMPTY-6,94,EMPTY+10,97],fill=(96,56,48)); R([EMPTY+7,97,EMPTY+9,F],fill=(70,44,40))
    # 桌子
    R([150,96,356,100],fill=(84,68,60)); [R([x,100,x+4,F],fill=(52,42,40)) for x in(156,346)]
    lit=slot in(2,3); R([ARM-14,104,ARM+14,114],fill=(40,44,54)); [R([ARM-11+k*8,106,ARM-6+k*8,111],fill=(110,240,150) if lit else (44,60,56)) for k in range(3)]
    man(GUILD); man(SANDE); man(PRIEST,arm=(PRIEST-20,40) if slot in(1,2) else (PRIEST-20,84),hat=1); man(VILGA)
    if slot in(1,2): x=PRIEST-20; d.line([x,40,x,48],fill=rim); d.polygon([(x,46),(x+5,52),(x,60),(x-5,52)],fill=ink,outline=(246,190,110))
    if slot>=3: d.line([PRIEST-16,88,PRIEST-13,96],fill=(150,220,120)); d.line([PRIEST-24,84,PRIEST-27,92],fill=rim)
    # 餐臂：第二格从正中转过祭司的袖子，第三格停在涸泉席前
    x={1:ARM,2:PRIEST-28,3:SANDE+14,4:ARM}[slot]; R([150,14,356,17],fill=(96,82,60)); R([x-7,14,x+7,20],fill=(140,116,70)); d.line([x,20,x,52 if slot in(2,3) else 34],fill=(160,168,184),width=4); y=52 if slot in(2,3) else 34; d.polygon([(x-6,y),(x+6,y),(x+3,y+9),(x-3,y+9)],fill=(70,76,92))
    if slot in(2,3): R([x-1,y+3,x+1,y+5],fill=(255,80,60))
    if slot==3: d.line([x,y+10,x,95],fill=(150,230,110),width=2)
    R([SANDE+10,88,SANDE+18,95],fill=(200,196,184) if slot<3 else (120,150,90))
    d.ellipse([KETTLE-7,82,KETTLE+7,96],fill=(150,160,180)); d.line([KETTLE+6,88,KETTLE+13,82],fill=(150,160,180),width=3); d.ellipse([KETTLE-4,85,KETTLE,89],fill=(236,240,250))
    R([CART-12,66,CART+8,F],fill=(58,62,78),outline=(96,102,122)); R([CART-12,84,CART+8,86],fill=(96,102,122))
    R([LAMP-4,40,LAMP+12,F],fill=(30,30,40)); d.ellipse([LAMP-5,26,LAMP+7,38],fill=(255,176,84)); R([230,4,234,7],fill=(250,220,140) if slot==4 else (40,40,50))
    return im
SEE={"guild":[(GUILD-2,0,SW,103)],"sande":[(SANDE-4,0,SW,103)],"priest":[(206,0,PRIEST+16,103)],"vilga":[(206,0,300,SH),(300,98,SW,SH),(322,0,SW,SH)]}
def seat_art(out):
    P="/interface/sfl/seats/"; os.makedirs(out+P,exist_ok=True); B={i:hall(i) for i in(1,2,3,4)}
    for k,L in SEE.items():
        for i,b in B.items():
            im=Image.blend(b,Image.new("RGB",b.size,(4,5,10)),.95); d=ImageDraw.Draw(im)
            for a in L: im.paste(b.crop(a),a[:2])
            x=dict(guild=GUILD,sande=SANDE,priest=PRIEST,vilga=VILGA)[k]; d.polygon([(x-4,46),(x+4,46),(x,53)],fill=(120,226,255)); im.save(out+P+"%s_%d.png"%(k,i))
    for a,(cx,cy) in {1:(PRIEST-20,52),2:(SCREEN,60),3:(38,82)}.items():      # 壶身上的倒影，左右相反
        for i,b in B.items():
            q=b.crop((cx-24,cy-24,cx+24,cy+24)).transpose(Image.FLIP_LEFT_RIGHT).resize((72,72),0); m=Image.new("L",(72,72)); ImageDraw.Draw(m).ellipse([1,1,70,70],fill=255); o=Image.new("RGBA",(76,76)); e=ImageDraw.Draw(o); e.ellipse([0,0,75,75],fill=(200,208,224,255)); o.paste(q,(2,2),m); o.save(out+P+"kettle%d_%d.png"%(a,i))
    f=Image.new("RGBA",(SW+16,236),(10,16,26,250)); d=ImageDraw.Draw(f); d.rectangle([0,0,SW+15,235],outline=(206,160,66,255)); d.rectangle([2,2,SW+13,233],outline=(46,82,100,255)); f.save(out+P+"frame.png")
def pane(k):
    P="/interface/sfl/seats/"
    return {"gui":{"panefeature":{"type":"panefeature","anchor":"center","offset":[0,0],"positionLocked":False},"background":{"type":"background","fileHeader":"","fileBody":P+"frame.png","fileFooter":""},"canvas":{"type":"canvas","rect":[0,0,SW+16,236],"zlevel":2,"captureMouseEvents":True,"captureKeyboardEvents":False}},
      "canvasClickCallbacks":{"canvas":"click"},"dismissable":True,"scripts":["/interface/sfl/seat.lua"],"scriptDelta":1,"scriptWidgetCallbacks":[],"seat":k,"art":P,"seats":[["guild","奥蕾"],["sande","涸泉"],["priest","夷则"],["vilga","维尔嘉"]],
      "say":{"guild":["吊坠和灯心重叠了。响声从左边来，她的眼睛一直看着右边。","吊坠还举着。没有人碰杯子。","手垂下来了。应急灯还亮着。","灯亮了。左边从头到尾隔着一架屏风。"],
             "priest":["有人在远处拉闸。壶挡住了那一边。","一只喷口从袖子上方转过去。","先是手腕一烫，接着才听见金属落桌。祷绳断了，液滴是从上面落下来的。","灯亮了。"],
             "vilga":["灯全灭了。上菜车挡住了杯子。","上菜车在震。把头低一点，能听见电机声。桌子底下，三格绿灯自己亮了。","绿灯还亮着。有东西在头顶转。","大厅来电，绿灯灭了。"],
             "sande":["你背对着配电龛。面前只有一把银壶。","你听见头顶有东西转过来。","水落在你的席签前面。杯底在冒烟。","灯亮了。身后有个很轻的东西掉在地上。"]},
      "kettle":{"0":"（壶拿开了。眼前只剩桌布，刚才的影子也没有了。）","1":["（壶上映着一只吊坠。）","（壶上映着一只吊坠。）","（壶上只有应急灯。）","（壶上只有应急灯。）"],"2":["（壶上映着屏风的边。）"]*4,"3":["（手背上的光跟着壶把走。闸已经压到底，袖口有一排方扣。看不见脸。）","（闸拉到了底。手已经不在画面里。）","（闸拉到了底。）","（齿槽响了一下。那只手把闸推了回去，最靠手背的扣子缺了一半。）"]}}
def panes(out): seat_art(out); return {"seat_"+k:pane(k) for k in SEE}
# ---------------------------------------------------------------- 对白和任务
ALL=["bt_sat","bt_dark","bt_card","bt_cup","bt_unplug","bt_busy","bt_v_card","bt_v_cup","bt_v_dark","bt_v_power","bt_s_guild","bt_s_kettle","bt_s_priest","bt_s_vilga","bt_two","bt_button","bt_match","bt_say_r","bt_say_v","bt_say_g","bt_say_p","bt_seal","bt_letter","bt_retract","bt_accuse","bt_right","bt_lost_red","bt_lost_guild","bt_lost_church","bt_dome","bt_l1","bt_boss","bt_vilga","bt_saved","bt_sword","bt_out"]
act_=lambda **k:["sfl_scene","sfl_act",k]; ev_=lambda i:["sfl_scene","sfl_event",i]
def texts():
    Reg.extra=getattr(Reg,"extra",[])+[("sfl2_scales","试玩 · 天平站","^orange;这是第八章的试玩片段，和主线进度无关。^reset;\n\n四方代表坐到了同一张桌子上。七点整，灯灭了四秒。\n\n弄清楚谁碰了灯，谁碰了水。这是两件事。","护航队有没有来齐，都是你在桌边决定的。",("sande","涸泉"),
      [st("到 ^orange;圆桌^reset; 入席","bt_sat","bt_mic",via=["ms_launch"]),st("坐到涸泉的位子上看壶里的倒影，去 ^orange;总闸^reset; 的齿槽里取证，再换席签试一次 ^orange;供餐机^reset;","bt_two",uids=[["bt_s_kettle","bt_seat_sande"],["bt_button","bt_lever"],["bt_v_card","bt_key"]],via=["ms_launch"]),st("按下 ^orange;公放键^reset;，说出是谁拉了闸","bt_accuse","bt_mic",via=["ms_launch"]),
       st("穿过东门，去 ^orange;穹顶^reset; 关掉广播","bt_boss","bt_post2",via=["ms_launch"]),st("看看 ^orange;横梁^reset; 底下的人","bt_vilga","bt_beam",via=["ms_launch"]),st("乘护卫舰带代表 ^orange;突围^reset;","bt_end","bt_exit",via=["ms_launch"])],1000)]
    WHO=(("维尔嘉。","v"),("奥蕾。","g"),("夷则。","p"))       # 点了名要把对白读完，bt_accuse 才亮，广播才开始
    talk("bt_mic","none",[{"flags":["bt_accuse"],"node":"z"},{"flags":["bt_say_r"],"node":"r1"},{"flags":["bt_say_v"],"node":"v1"},{"flags":["bt_say_g"],"node":"g1"},{"flags":["bt_say_p"],"node":"p1"},{"flags":["bt_two"],"node":"a"},{"flags":["bt_s_kettle"],"no":["bt_button"],"node":"no2"},{"flags":["bt_dark"],"node":"no"},{"flags":["bt_sat"],"node":"w"},{"node":"f"}],
      f=n(["（涸泉拧开自己带来的水，把杯沿朝下，示意侍者先别斟。罗莎替你拉开椅子，袖口的方扣磕到了杯沿。奥蕾把表链从扶手上解下来，维尔嘉拿磁扣压住摊开的星图。夷则绕紧了腕上的祷绳。）",["sande","四份命令，都说先开火的人能活。诸位带的都是原件？"],["guild","我的领航船已经离港。过了外圈，我就叫不回来了。"],["colonel","等一等。医院的线还通着。你们听得见吗？"],"（耳机里一声短咳。吸气以前，有两下轻响。）"],o("（抬头看灯）",set=["bt_sat"])),
      w=n("（灯灭着。）"),
      no=n("（公放键。按下去说出的名字，全站都会听见，被点名的使团会立刻叫走自己的护航舰。现在你还说不清那四秒里发生了什么。）"),
      no2=n("（公放键。壶里映出过一只拉闸的手，可是光凭倒影，谁都可以不认。先去闸槽里看看，有没有东西能摆到桌上。）"),
      a=n(["（公放键。按下去说出的名字，全站都会听见，被点名的使团会立刻叫走自己的护航舰。）",["sande","换个问法。谁关了灯？"]],o("罗莎·简。","r"),*[o(t,k,no=["bt_match"]) for t,k in WHO],*[o(t,"c"+k,flags=["bt_match"]) for t,k in WHO],o("再查一查。")),
      **{"c"+k:n("（蓝线还穿在罗莎袖口的半颗扣子上。仍要把另一个人的名字送上公放吗？）",o("仍要指认："+t,k),o("回去再想想。","a")) for t,k in WHO},
      r=n([["colonel","……我没碰过她的杯子。"],"（这不是否认。）"],o("按下公放键：罗莎拉了闸。","r1",set=["bt_say_r"]),o("先不按。","a")),
      r1=n([["colonel","我只要她活到第九天。就四秒，换她等到手术。那头还通着，你听。"]],o("请护士说一声“苹果”。","r2"),o("请护士说一声“下雨”。","r2"),o("请护士报今天的日期。","r2")),
      r2=n(["（同一声咳嗽。吸气以前的两下轻响，连间隔都一样。）",["colonel","再问一次。"],"（两下轻响。她自己摘掉了耳机。）",["colonel","她咳了这么久，怎么连一次身都没翻过？"]],o("（话筒上的灯亮了）",set=["bt_accuse","bt_right"])),
      v=n([["vilga","我的扣子是磁的，压在餐巾上，一颗没少。你数。"]],o("按下公放键：维尔嘉拉了闸。","v1",set=["bt_say_v","bt_lost_red"]),o("先不按。","a")),
      v1=n([["vilga","近防舰撤回。……你会想念它们的。"],["colonel","不是她！是我！你看我的袖子！"]],o("（护航队少了一支）",set=["bt_accuse"])),
      g=n([["guild","我袖子上是表链。你见过表链崩掉半颗方扣吗？"]],o("按下公放键：奥蕾拉了闸。","g1",set=["bt_say_g","bt_lost_guild"]),o("先不按。","a")),
      g1=n([["guild","引航舰返航，账单寄给他。出港的路，请你自己认。"],["colonel","不是她。是我关的灯。"]],o("（护航队少了一支）",set=["bt_accuse"])),
      p=n([["priest","我举过手，孩子。我的手上只有绳子。"]],o("按下公放键：夷则拉了闸。","p1",set=["bt_say_p","bt_lost_church"]),o("先不按。","a")),
      p1=n([["priest","屏障舰已经走了。教团的人听见名字就走，这是我教的。"],["colonel","够了。是我。"]],o("（护航队少了一支）",set=["bt_accuse"])),
      z=n("（公放键按下去以后，没有再弹起来。）"))
    for k,x in(("guild","（奥蕾的椅子，正对着东门上的应急灯。左边立着一架屏风。）"),("sande","（涸泉的椅子，背对着配电龛。面前摆着一把擦得很亮的银壶。）"),("priest","（夷则的椅子。椅背上搭着一截烧断的祷绳。）"),("vilga","（维尔嘉的椅子，贴着上菜车。从这里弯腰能看见桌子底下。）")):
        talk("bt_seat_"+k,"none",[{"node":"a"}],a=n(x,o("坐下，重看那四秒。",vision="seat_"+k),o("先不坐。")))
    talk("bt_key","none",[{"flags":["bt_busy"],"node":"b"},{"node":"a"}],b=n("（餐臂还在动。）"),a=n("（供餐机。腐蚀液已经排干净，清水已换好。关掉厅灯，走完一趟自动回位。）",o("关灯，试餐。",send=ev_("run")),o("先不试。")))
    talk("bt_card","none",[{"flags":["bt_busy"],"node":"b"},{"flags":["bt_card"],"node":"on"},{"node":"a"}],b=n("（餐臂还在动。）"),a=n("（一张电子席签：“涸泉，忌口：无”。背面有一道磨亮的夹痕。旁边是杯垫，罗莎的椅背上也有同样宽的夹子。）",o("拿起来，夹到罗莎的空椅子上。",set=["bt_card"]),o("放着。")),on=n("（席签夹在空椅子上。椅子上一个人也没有。）",o("拿回涸泉席前。",send=act_(unflag=["bt_card"])),o("就这样。")))
    talk("bt_cup","none",[{"flags":["bt_busy"],"node":"b"},{"flags":["bt_cup"],"node":"on"},{"node":"a"}],b=n("（餐臂还在动。）"),a=n("（涸泉的杯子，底上烧穿了一个洞。）",o("把杯子挪到桌子另一头。",set=["bt_cup"]),o("放着。")),on=n("（杯子在桌子的另一头。）",o("放回原处。",send=act_(unflag=["bt_cup"])),o("就这样。")))
    talk("bt_battery","none",[{"flags":["bt_busy"],"node":"b"},{"flags":["bt_unplug"],"node":"on"},{"node":"a"}],b=n("（餐臂还在动。）"),a=n("（桌子底下的备用电池，一根线通向供餐机。大厅停电时，它自己会亮。）",o("拔掉。",set=["bt_unplug"]),o("放着。")),on=n("（电池槽敞着。）",o("插回去。",send=act_(unflag=["bt_unplug"])),o("就这样。")))
    talk("bt_lever","none",[{"flags":["bt_button"],"node":"z"},{"flags":["bt_s_kettle"],"node":"b"},{"node":"a"}],a=n("（大厅的总闸。齿槽里黑乎乎的，看不出名堂。坐在谁的位子上能看见它？）"),b=n("（齿槽里卡着半颗方扣，断口是新的。）",o("（拨出来收好）",set=["bt_button"])),z=n("（齿槽空了，只摸到一道新划痕。）"))
    talk("bt_rosa","colonel",[{"flags":["bt_accuse"],"node":"z"},{"flags":["bt_match"],"node":"m"},{"flags":["bt_button"],"node":"b"},{"flags":["bt_dark"],"node":"d"},{"node":"a"}],a=n("你坐中间。……离涸泉远一点，好吗？"),d=n(["我一直在这儿。……离那把闸很近，是的。","这说明不了什么。对吧？"]),
      b=n("你手里拿的是什么？",o("请把袖子往外翻一点。","c")),c=n(["扣子掉了？",["none","（断面拼起来，里面露出一小段蓝线。）"],"袖口长了一截。她替我收过一次边。"],o("我只问闸。杯子是另一件事。",set=["bt_match"])),m=n("你想说就说吧。我自己没有力气按那个键。"),z=n("让医生接我妻子的线。求你们，别接转发台。"))
    talk("bt_guild","guild",[{"flags":["bt_retract"],"node":"z"},{"flags":["bt_s_guild"],"node":"b"},{"flags":["bt_dark"],"node":"a"},{"node":"q"}],q=n("七点开席。我七点零五分就要走。"),a=n("我看见他关灯。他举着手，然后就是闸响。清清楚楚。",o("我去你的位子上坐一下。")),b=n("怎么样？清清楚楚吧？",o("你看得见他的手。看得见闸吗？","c")),c=n(["……屏风挡着。","把我的证词改一下。手我看见了，闸我只听见了。"],o("记下了。",set=["bt_retract"])),z=n("改口不收费，仅此一次。"))
    talk("bt_sande","sande",[{"flags":["bt_two"],"node":"z"},{"flags":["bt_s_kettle"],"no":["bt_button"],"node":"h"},{"flags":["bt_v_card"],"no":["bt_s_kettle"],"node":"k"},{"flags":["bt_s_kettle"],"node":"w"},{"flags":["bt_dark"],"node":"a"},{"node":"q"}],q=n("坐。水我自己带了。"),a=n(["四秒里有两件事。有人碰了灯，有人碰了水。别把它们当成一件。","我背后就是那把闸。可惜我背后没有眼睛，面前只有这把壶。"]),h=n("壶里照出了一只手。影子不能摆到桌上。去闸那边看看，它拉得那么急，总会留下点什么。"),k=n("水认的是牌子，不认人。那么灯呢？去我的位子上坐坐，转一转那把壶。"),w=n("灯有人碰过了。水呢？那台机器还在，管子里装的是我的水，你随便试。"),z=n("够了。去按那个键吧。想清楚叫谁的名字。"))
    talk("bt_priest","priest",[{"flags":["bt_seal"],"node":"s"},{"flags":["bt_dark"],"node":"a"},{"node":"q"}],q=n("开席前请洗手。"),a=n("我举手是为了祷告。绳子断了，我以为是神的意思。后来我闻到了焦味。（他把绳头递过来，焦痕只在朝上的那一面。）"),s=n(["（你在餐巾上借他的印章压了一下。花纹是反的。后厨那枚蜡封，花纹却是正的。）","真印压出来总是反的。那枚是照着照片刻的。"]))
    talk("bt_vilga","vilga",[{"flags":["bt_lost_red"],"node":"r"},{"flags":["bt_dark"],"node":"a"},{"node":"q"}],q=n("我坐这里，能看见所有的门。"),a=n("我看见桌子底下亮了三格绿灯。大厅停着电，哪儿来的灯？没有人问我，所以我没说。"),r=n("数过了吗？一颗没少。"))
    note("bt_seal","（后厨的托盘底下，压着一枚教团蜡封。花纹是正的，和印章本身同一个方向。）"); Reg.dialogs["bt_seal"]["nodes"]["a"]["set"]=["bt_seal"]
    note("bt_letter","（壁炉里没烧完的信：“^orange;……她撑不过第九天。七点整，请让灯熄灭四秒。请不要悲伤。^reset;”信里写着罗莎妻子的乳名。）"); Reg.dialogs["bt_letter"]["nodes"]["a"]["set"]=["bt_letter"]
    talk("bt_beam","vilga",[{"flags":["bt_vilga"],"node":"z"},{"flags":["bt_boss"],"node":"a"},{"node":"no"}],no=n("（头顶的横梁在响。暂时还没有掉下来。）",who="none"),a=n(["（横梁压住了元帅的腿。她把佩剑递过来，剑柄朝外。）","空气还能撑五分钟。拿着它，十一艘船认得这把剑。我嘛，没有几艘认得。"],o("把横梁撑起来。","s",no=["bt_lost_red"]),o("把横梁撑起来。","s2",flags=["bt_lost_red"]),o("收下佩剑，先走。","k"),o("再看看。")),
      s=n(["你疯了。……再高一点。好。","（她爬出来，没有捡那把剑。）走，我来开路。"],o("走！",set=["bt_vilga","bt_saved"])),s2=n(["你疯了。……再高一点。好。","你在会上说的那句话，他们都听见了。你刚才把我拉出来这件事，只有我看见了。","（她爬出来，没有捡那把剑。）走，我来开路。"],o("走！",set=["bt_vilga","bt_saved"])),k=n(["拔剑前按两下护手。让他们听见，是我准你走的。","去吧。"],o("（接过佩剑）",set=["bt_vilga","bt_sword"])),z=n("（漏气的声音越来越尖。）",who="none"))
    D=copilot("a","sflscalesout","（伊洛递来从供餐机上拆下的瞄准头。外壳里面印着铸炉的铅封。）泊位外有东西在等。"); D["ago"]["options"][0]["set"]=["bt_out"]
    talk("bt_exit","none",[{"flags":["bt_vilga"],"node":"a"},{"node":"no"}],no=n("（护卫舰停在泊位上。还有人没有上船。）"),**D)
    Reg.dialogs["bt_home"]=d("none",[{"node":"a"}],a=n("（撤离信标。查到的东西会保留。）",o("返回晨星号",warp="InstanceWorld:sflmorningstar"),o("整案重开。（清掉这段试玩的全部记录）",send=ev_("restart")),o("留下。")))
    link("sflmorningstar",WORLD,"ms_launch"); link(WORLD,"sflscalesout","bt_exit"); Reg.battles+=["sflscalesout"]
# ---------------------------------------------------------------- 地图
RAIL=Y+17; XC,XE,X0=207,152,230                        # 席签原位、空椅、餐臂平时停的地方
FLOOR=[146,170,194,209,220,233,252,270,290]                 # 应急地灯：配电龛到桌子两头，再到东门
LAMPS=[(178,"l1"),(200,"l2"),(222,"l3"),(244,"l4"),(266,"l5"),(288,"l6")]
D0,D1=366,496                                             # 穹顶大厅
def hall_map():
    s=Level(WORLD,"天平站",W,H,dict(GOLDY),818); m=s.m; s.levels=[Y]; S=s.s; m.rect(0,0,W,H,S["mass"]); m.rect(0,0,W,H,S["mass"],"bg"); sh,bk,rb,tr=S["shell"],S["back"],S["rib"],S["trim2"]
    def room(x0,x1,h,back=bk):
        m.air(x0,Y,x1-x0,h,back); m.rect(x0,Y-1,x1-x0,1,S["street"]); m.rect(x0,Y,x1-x0,2,S["skirt"],"bg"); m.rect(x0,Y+2,x1-x0,1,S["edge"],"bg"); m.rect(x0-1,Y+h,x1-x0+2,2,sh); m.rect(x0,Y+h-1,x1-x0,1,tr,"bg")
        for x in range(x0+10,x1-6,22): m.rect(x,Y+3,3,h-4,rb,"bg")
    room(18,74,16); room(80,132,14,CREAM["back"]); room(136,300,24); room(306,350,14,WOOD["back"]); room(D0-10,D1+34,20); m.air(D0,Y,D1-D0,48,bk); m.rect(D0-2,Y+48,D1-D0+4,2,sh); [m.rect(x,Y+3,4,45,rb,"bg") for x in range(D0+8,D1,38)]
    for x0,x1 in((74,80),(132,136),(300,306),(350,D0-10)): m.air(x0,Y,x1-x0,13 if x0==350 else 8,rb); m.rect(x0,Y-1,x1-x0,1,S["street"])
    # 窗：宴会厅和穹顶直接看见星空
    for x in(169,191,213,235,257,279): m.rect(x+1,Y+10,14,10,S["frame"],"bg"); m.rect(x+2,Y+11,12,8,None,"bg")
    for x in range(D0+14,D1-20,38): m.rect(x,Y+14,28,28,S["frame"],"bg"); m.rect(x+1,Y+15,26,26,None,"bg"); [m.rect(x+q,Y+15,1,26,S["frame"],"bg") for q in(9,18)]
    m.rect(136,Y+3,24,20,E_+"21","bg"); m.rect(160,Y,1,22,S["post"],"bg")                              # 配电龛更暗
    m.rect(168,RAIL+1,124,1,tr,"bg"); m.rect(160,Y,140,3,"studio_tile2","bg"); m.rect(166,Y-1,128,1,"hephaestus_tile5")
    m.rect(196,Y+2,58,1,"hephaestus_tile5","bg"); m.rect(197,Y+1,56,1,WOOD["edge"],"bg"); [m.rect(x,Y,1,1,WOOD["post"],"bg") for x in range(198,253,9)]
    for x,k in((162,"ally"),(184,"guild"),(206,"sand"),(250,"church"),(272,"red")): s.m.obj(x,Y+8,"sfltflag_"+k)
    N=dict(need=["bt_dark"],needText=[["none","（还没开席，先入座吧。）"]])
    P=lambda name,x,uid,dlg=None,**k: s.thing(name,x,Y,uid,reuse=True,**({"dialog":dlg} if dlg else {"interactive":False}),**k)
    m.start(40,Y+1); s.log(24,Y,"ark_home","bt_home","sflbeacon"); s.scatter(50,72,Y,PLAIN,.6)
    s.log(98,Y,"bt_seal","bt_seal","sflstele",need=["bt_dark"],needText=N["needText"]); s.furnish(104,131,Y,14,"kitchen"); s.furnish(81,96,Y,14,"store")
    P("sfltlever",140,"bt_lever","bt_lever",**N); P("sfltempty",XE-2,"bt_empty","bt_card",track="bt_card",**N); P("sfltstain",XE+4,"bt_stainb",track="bt_v_card"); P("sfltscreen",163,"bt_screen")
    for k,x in(("guild",174),("sande",197),("priest",256),("vilga",278)): P("sfltseat",x,"bt_seat_"+k,"bt_seat_"+k,**N)
    P("sfltcard",XC-1,"bt_cardat","bt_card",track="bt_card",**N); P("sfltcup",XC+3,"bt_cupat","bt_cup",track="bt_cup",**N); P("sfltstain",XC+7,"bt_staina",track="bt_dark"); P("sfltkettle",XC+14,"bt_kettle"); P("sflttest",XC+19,"bt_test"); P("sfltkey",229,"bt_key","bt_key",**N); P("sfltmic",235,"bt_mic","bt_mic"); P("sfltbattery",241,"bt_battery","bt_battery",track="bt_unplug",**N); P("sfltcupb",247,"bt_cupb","bt_cup",track="bt_cup",**N)
    for c,x,u in(("colonel",170,"bt_rosa"),("guild",180,"bt_guild"),("sande",202,"bt_sande"),("priest",262,"bt_priest"),("vilga",284,"bt_vilga")): s.person(x,Y,c,uid=u,dialogId=u)
    for x,u in LAMPS: s.m.obj(x-3,Y+20,"sflttlamp","right",uniqueId="bt_"+u,sfl={"uid":"bt_"+u,"interactive":False,"light":[190,164,120],"usedLight":[0,0,0]}); s.m.obj(x,Y+7,"sfltsconce","right",uniqueId="bt_w"+u,sfl={"uid":"bt_w"+u,"interactive":False,"light":[176,150,110],"usedLight":[0,0,0]})     # 壁灯照桌面和人，跟着厅灯一起灭
    k,s.place=s.place,None                                                                             # 只放 PLAIN：本章自己的隔断和落地灯会发光
    for a,b in((184,196),(264,276),(284,298)): s.scatter(a,b,Y,PLAIN,.7)
    s.place=k
    for i,x in enumerate(FLOOR): s.m.obj(x,Y,"sfltfloor","right",uniqueId="bt_f%d"%i,sfl={"uid":"bt_f%d"%i,"interactive":False,"light":[0,0,0],"usedLight":[92,62,26]})
    s.block(136,Y,164,24)                                                                               # 天平一类会发光的摆设不进宴会厅，熄灯时要真的黑
    s.log(326,Y,"bt_letter","bt_letter","sflstele",need=["bt_dark"],needText=N["needText"]); s.furnish(332,349,Y,14,"library"); s.furnish(307,323,Y,14,"noble")
    s.thing("sflloafgate",352,Y,"bt_gate",gate=True,doneFlag="bt_accuse")
    for i,x in enumerate((D0+22,D1-34)): s.thing("sfltpost",x,Y,"bt_post%d"%(i+1),need=["bt_dome"],needText=[["none","（立柱上有一排夹菜单用的夹子。）"]],usedText=[["none","（立柱裂了。等它稳住再用。）"]],event="bait%d"%(i+1))
    P("sfltbeam",D0+60,"bt_beam","bt_beam",track="bt_boss"); s.thing("sflhatch",D1+16,Y,"bt_exit",reuse=True,dialog="bt_exit")
    for x,y,k in[(x,Y+8,"warm") for x in(26,44,62,86,104,122,312,328,344,D1+8,D1+22)]+[(x,Y+h,"cool") for x in range(D0+6,D1,20) for h in(8,28)]+[(296,Y+9,"fire")]: s.m.obj(x,y,"sfllight_"+k)
    return s
def scene(s):
    on=s.on; D=lambda t,**a:{"delay":t,**a}; rad=lambda *L:{"radio":[list(q) for q in L],"fresh":True}; AT=lambda x:[x,RAIL]
    lamps=[["bt_"+u for _,u in LAMPS]+["bt_w"+u for _,u in LAMPS]+["bt_f%d"%i for i in range(len(FLOOR))]+["bt_test"]]; off={"send":[lamps[0],"sfl_use"]}; lit={"send":[lamps[0],"sfl_reset"]}; load=lambda q:{"group":"arm","order":"sfl_load","arg":q}; go=lambda x,v=26:{"carry":["arm",[AT(x)],v]}
    on("start",{},{"unflag":["bt_busy","bt_card","bt_cup","bt_unplug","bt_l1"]},{"when":{"flags":["bt_out"]},"unflag":ALL})
    on("hello",{"no":["bt_sat"]},D(1.5,**rad(["sande","就等你了。圆桌在前面，空着的那把椅子是你的。"])))
    on("near",{"enter":[222,Y,250,Y+8],"no":["bt_sat"]},{"dialog":"bt_mic"})
    # 离得远的时候餐臂会随地图一起卸载，走近了再放一台
    s.spawners.append({"when":{"enter":[110,Y,330,Y+12]},"every":1,"max":1,"act":{"spawn":"vehicle","type":"sfltablearm","group":"arm","at":AT(X0),"quiet":True}})
    # 开席后的四秒
    on("dark",{"flags":["bt_sat"],"no":["bt_dark"]},{"objective":"……"},D(.8,**off),D(.8,shake=[.4,.5]),D(1,**load("on")),D(1.3,**go(XC)),D(2.6,**load("pour")),D(4.2,**load("on")),D(4.8,**lit),D(4.8,**load("off")),D(5,**go(X0)),D(4.8,flag="bt_dark"),D(5.4,**rad(["sande","……都别碰桌上的水。"],["guild","夷则一抬手，东门那盏灯就黑了。我看着它灭的。"],["priest","我没离开过座位。"],["guild","我也没说你站起来了。"],["sande","谁愿意坐到她那儿，替她看一眼？"])),D(6,objective="四秒里，谁碰了灯，谁碰了水？"))
    # 试餐：席签在哪里，水就落在哪里；没有电池就什么都不动
    yes={"no":["bt_unplug"]}; card={"flags":["bt_card"],"no":["bt_unplug"]}; home={"no":["bt_unplug","bt_card"]}; w=lambda t,q,a:D(t,when=q,**a)
    on("run",{"flags":["bt_never"]},{"flag":"bt_busy"},off,w(.4,yes,load("on")),w(.6,card,go(XE)),w(.6,home,go(XC)),w(4,yes,load("pour")),w(5.6,yes,load("on")),
      w(5.6,card,{"flag":"bt_v_card"}),w(5.6,{"flags":["bt_cup"],"no":["bt_unplug","bt_card"]},{"flag":"bt_v_cup"}),w(5.6,yes,{"flag":"bt_v_dark"}),w(4,{"flags":["bt_unplug"]},{"flag":"bt_v_power"}),
      D(6.2,**lit),D(6.2,**load("off")),D(6.4,**go(X0)),D(7,unflag=["bt_busy"]),
      w(6.4,{"flags":["bt_card"],"no":["bt_unplug","bt_cup"]},rad(["none","（杯还在这儿。空椅的坐垫湿了。椅子上一个人也没有。）"])),w(6.4,{"flags":["bt_card","bt_cup"],"no":["bt_unplug"]},rad(["none","（杯在桌尾，水在椅子上。两处隔着整张桌。水是跟着席签去的。）"])),w(6.4,{"flags":["bt_cup"],"no":["bt_unplug","bt_card"]},rad(["none","（杯口是干的。老地方的水沿着桌缝滴下去了，席签还在那儿。）"])),w(6.4,{"no":["bt_cup","bt_unplug","bt_card"]},rad(["none","（又是这块桌布先湿。厅灯灭着，电机还在转。）"])),w(6.4,{"flags":["bt_unplug"]},rad(["none","（只听见厅灯的继电器响了一下。喷口没下来。）"])))
    on("two",{"flags":["bt_v_card","bt_s_kettle","bt_button"],"no":["bt_two"]},{"flag":"bt_two"},D(5,**rad(["sande","碰灯的有手，手上掉了半颗扣子。碰水的没有手。这是两件事。够了，去按那个键，说是谁拉了闸。"])),D(5,objective="按下公放键，说出是谁拉了闸"))
    on("voice",{"flags":["bt_accuse"],"no":["bt_boss"]},{"shake":[1.5,.8]},D(1.5,**rad(["heng","我是衡律。将军，曾经。灯是罗莎关的，她要一张手术床。水是我倒的，我要让一台断电后仍会送餐的机器，替我选中一个人。诸位的交战守则里，有一条是写给餐车的吗？"],["yeduo","广播室在穹顶上面。我去关掉它。"],["yeduo","……这身盔甲，不是我在动。"])),D(3,objective="去穹顶，关掉广播"),D(1.5,when={"flags":["bt_lost_red"]},radio=[["hawk","赤环的近防舰离港了！"]]),D(1.5,when={"flags":["bt_lost_guild"]},radio=[["hawk","领航会的引航舰离港了！"]]),D(1.5,when={"flags":["bt_lost_church"]},radio=[["hawk","教团的屏障舰离港了！"]]))
    on("bossin",{"enter":[D0+8,Y,D1,Y+30],"flags":["bt_accuse"],"no":["bt_boss"]},{"flag":"bt_dome"},{"unflag":["bt_l1"]},{"objective":"让叶铎停下来"},{"checkpoint":[D0-4,Y+1]},rad(["yeduo","躲开！它在认你胸口的席签！和那台斟酒机一样！"]),D(3,**B("sfltitan_yeduo","boss",[D0+66,Y+16],params={"tagline":True,"arena":[D0+2,D1-2],"statusSettings":{"stats":{"maxHealth":{"baseValue":1500}}}})),D(9,**rad(["wrench","建议：把席签夹到柱子上。枪认牌子，不认人。"])))
    for i,x in enumerate((D0+22,D1-34)):
        k="bait%d"%(i+1); on(k,{"flags":["bt_never"]},{"lure":["boss",[x+2,Y+6],3.4]},D(2.8,shake=[1,1.2]),D(2.8,when={"no":["bt_l1"]},**{"group":"boss","order":"sfl_stagger","arg":{"time":3.5,"part":.4}}),D(2.8,when={"flags":["bt_l1"]},**{"group":"boss","order":"sfl_break"}),D(2.8,when={"no":["bt_l1"]},**rad(["yeduo","左肩能动了！再来一次！"])),D(3.4,flag="bt_l1"),D(12,send=["bt_post%d"%(i+1),"sfl_reset"]))
    on("bosswin",{"dead":"boss","after":["bossin",8],"no":["bt_boss"]},{"flag":"bt_boss"},{"shake":[3,1.4]},D(1.5,place=[["bt_vilga",[D0+63,Y+2],-1]]),D(2,**rad(["yeduo","……它停了。谢谢你没有瞄准我。"],["hawk","站体在散架！所有人去泊位！等等，元帅呢？"])),D(2,objective="看看横梁底下的人"))
    on("saved",{"flags":["bt_saved"]},{"go":["bt_vilga",[D1+10,Y+2]]},{"objective":"乘护卫舰突围"}); on("sword",{"flags":["bt_sword"]},{"objective":"乘护卫舰突围"})
    on("restart",{"flags":["bt_never"]},{"unflag":ALL},{"clear":["boss"]},lit,load("off"),go(X0,60),{"send":[["bt_post1","bt_post2"],"sfl_reset"]},{"send":["bt_gate","sfl_open",False]},{"place":[["bt_vilga",[284,Y+2],-1]]},{"move":[40,Y+2]},{"checkpoint":[40,Y+1]},D(1.5,rearm=["hello","near","dark","two","voice","boss*","saved","sword"]))
    s.targets.append({"when":{"flags":["bt_dome"],"no":["bt_boss"]},"groups":["boss"],"at":[D0+66,Y+6]})
def flight(out,world,sky):
    import battles; from c02 import space,g; L=208; red,guild,church=({"flags":["bt_lost_"+k]} for k in("red","guild","church")); not_=lambda q:{"no":q["flags"]}
    gate=[L-72,L,L+72]; real=gate[2]
    def gates(m):
        """站体外壳上的三个出口。只有最上面那个是通的，另外两个往里一点就是墙"""
        m.both(1896,0,26,H2,E_+"21"); m.both(1896,0,2,H2,AU+"6"); m.both(1920,0,2,H2,AU+"6")
        for y in gate:
            m.air(1896,y-22,26,44,None); m.rect(1908,y-22,2,44,E_+"15","bg"); [m.both(1894,y+q,30,2,E_+"15") for q in(-24,22)]
            if y!=real: m.both(1914,y-22,8,44,E_+"8")
    H2=416
    c=battles.arena(out,"scalesout",88,[(560,-30,"dread",dict(cut=(0,.5),scale=.8,red=True)),(2500,-30,"destroyer",dict(cut=(.2,1),scale=1.6))],"bt_end","InstanceWorld:sflmorningstar","返回晨星号",[
      {"objective":"离开正在解体的天平站","until":{"type":"reach","at":[420,L],"within":14},"alts":[
        {"when":{"no":["bt_lost_red","bt_lost_guild","bt_lost_church"]},"radio":[["hawk","三方都回了应答。谁先带路？"]]},{"when":red,"radio":[["hawk","近防频道空了。第一轮得自己拦。"]]},{"when":guild,"radio":[["hawk","航标停在外圈。出港的路得自己认。"]]},
        {"when":not_(church),"barrier":16,"radio":[["priest","屏障舰在你前面。第一轮归我们挡，请直接飞过去。"]],"spawn":[g("gunboat",2,at=[760,L],jitter=[20,30],delay=1)]},
        {"when":church,"radio":[["hawk","护盾没有接力。第一轮齐射冲你们来了，按住 Shift 举盾，贴着残骸走，等它过去！"]],"spawn":[g("gunboat",4,at=[720,L],jitter=[30,40],delay=.5),g("fighter",4,delay=1)]}]},
      {"objective":"甩掉牵制弹和拦截机","start":[560,L],"until":{"type":"kill"},"spawn":[g("fighter",7,delay=2),g("gunboat",2,delay=9)],"alts":[
        {"when":not_(red),"radio":[["vilga","近防舰就位。牵制弹归我的人打，你专心对付飞机。"]]},
        {"when":red,"radio":[["hawk","近防舰走了。那些圆的会追着你跑，自己打掉！"]],"spawn":[g("mine",12,ahead=120,spread=50,delay=1),g("mine",8,ahead=120,spread=50,delay=10,side=-1)]}]},
      {"objective":"前面有三个出口","start":[1100,L],"alts":[
        {"when":not_(guild),"objective":"跟着引航舰，从最上面的出口出去","radio":[["guild","看见那盏绿灯了吗？我的船在最上面的出口等你。另外两个是画出来的。"]],"until":{"type":"reach","at":[1900,real],"within":12,"band":26,"wrong":[["guild","那是画的！最上面那个！"]]}},
        {"when":guild,"objective":"三个出口，只有一个是真的。看拖船从哪里过去","radio":[["hawk","三个出口，两个是全息投影。引航舰走了。拖船要出港，看看它的尾焰往哪边去。"]],}],
       "until":{"type":"reach","at":[1900,real],"within":12,"band":26,"blind":L,"wrong":[["wrench","评估：我们刚刚撞上了一张画。画的后面是墙。请换一个。"]]},
       "spawn":[{"type":"sfltransport","count":1,"friendly":True,"at":[1240,L],"delay":3,"path":[[1500,L+20],[1700,real],[2100,real]],"params":{"facing":1,"pathSpeed":34}},g("fighter",5,delay=6)]},
      {"objective":"坚持到晨星号抵达","keep":True,"start":[1980,L],"radio":[["hawk","还有三十秒。抓紧点什么。"]],"spawn":[g("fighter",7,delay=2),g("gunboat",3,delay=12),g("morningstar",1,delay=20,near=[-760,66],nearGoal=[40,66],friendly=True,params={"invulnerable":True,"facing":1,"cruiseSpeed":150})],"until":{"type":"time","time":34},"alts":[
        {"when":{"flags":["bt_saved"]},"radio":[["vilga","这里是维尔嘉。赤环各舰，听我的，掩护那艘小船。"]]},{"when":{"flags":["bt_sword"]},"radio":[["enemy","……那把剑在你们船上？十一艘，跟上。不为别的，为那把剑。"]]}]}],
      [["hawk","晨星号，全炮门，开火。各位代表，欢迎登船。"],["yiluo","瞄准头上是铸炉的铅封。它认的是那块牌，哪怕椅子上没有人。"],["none","（铸炉每天收多少张这样的牌？）"]],
      build=gates)
    space(world,sky,"scalesout",c,(200,160,90))
def maps(out,dump,world,sky):
    arm(out,dump); s=hall_map(); scene(s)
    s.out(out,dump,world,sky,"/parallax/surface/asteroidfield.parallax",30,((20,20,50),(90,70,40)),"/music/at-the-restaurant.ogg",ambient=.5,lights=None)
    flight(out,world,sky)
if __name__=="__main__":
    import sys, props; s=hall_map(); s.sketch("/tmp/scales_sk.png",(0,30,W,100),3); s.walk()
    L=[hall(i) for i in(1,2,3,4)]; o=Image.new("RGB",(SW*2,SH*2)); [o.paste(q,(i%2*SW,i//2*SH)) for i,q in enumerate(L)]; o.save("/tmp/hall.png")
