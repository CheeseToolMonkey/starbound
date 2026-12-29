"""试玩支线 多出来的一份夜饭：一只空饭盒，两条下去的路，一台会认错货的安全机。独立的地图、标记（sp_）和任务，不改主线。
剧本出自 docs/story/after-shift.md。物件都是占位图，名字和尺寸列在 docs/art/README.md，由 Codex 重画。"""
import json, os
from chap import *
from ms import *
from pix import *
from props import prop, feet, screen, SPACES
WORLD="sflsupper"; W,H=460,190
Y,L=120,96; F=L+8                                          # 夜市和船坞的街面；船底的旧轨；旧隔舱
HA,HB=128,264                                              # 两个舱盖的左边：回收口、绞盘房
LA,LB=139,397                                              # 捷径的两头：夜市、旧隔舱
CART=(152,200); C0,C1=296,404; DOOR2=382                   # 检修机的两块挡板；旧隔舱；半开的门
BG=("background",)
# ---------------------------------------------------------------- 占位图
def lunch(p,x,y,lid=True): p.box(x,y+4,14,9,"steel",c=2,bevel=2); p.box(x+1,y+3,12,3,"iron",bevel=1); p.limb([(x+3,y+3),(x+4,y),(x+10,y),(x+11,y+3)],[.8]*4,"brass",n=5) if lid else None
@prop("sflsptray",5,5)
def _(p,u):
    """回收托盘。空盒先摆在上面，送走以后只剩托盘和亮着的箭头"""
    feet(p,4,34,32,"iron"); p.box(17,20,6,15,"iron",bevel=1.5); p.box(2,17,36,4,"copper",c=1,bevel=1.5); p.glow([(27,24),(33,24)],"green" if u else "gold",halo=False)
    if not u: lunch(p,11,4); p.limb([(21,2),(31,0)],[.8,.8],"wood")
@prop("sflsphatch",8,1,BG)
def _(p,u):
    p.box(0,0,64,8,"iron" if u else "steel",c=1,bevel=2); [p.box(x,2,5,4,"black" if u else "brass",bevel=1) for x in range(5,60,10)]; p.glow([(2,1),(61,1)],"green" if u else "red",halo=False)
@prop("sflspbumper",3,5)
def _(p,u): p.box(8,2,8,38,"iron",bevel=2); p.box(2,8,20,22,"brass",c=2,bevel=3); [p.poly([(4,y),(20,y-6),(20,y-2),(4,y+4)],"black",bevel=1) for y in(17,26)]
@prop("sflspwreck",6,5)
def _(p,u):
    """检修机倒下以后就是台阶。没倒之前这里只有一摊油"""
    if not u: p.box(6,37,34,3,"black",c=1,bevel=1); return
    p.poly([(2,39),(2,14),(8,8),(42,8),(46,14),(46,39)],"copper",bevel=4); p.box(0,8,48,5,"iron",c=1,bevel=2); p.box(12,18,16,14,"black",c=2,bevel=2); [p.ball(x,36,4,"iron") for x in(9,38)]; p.line([(33,17),(40,28)],"black",5)
@prop("sflspladder",3,8)
def _(p,u):
    if not u: p.box(1,0,22,5,"steel",c=1,bevel=1.5); p.glow([(8,2),(15,2)],"red",halo=False); return
    [p.box(x,0,3,64,"steel",bevel=1.5) for x in(2,19)]; [p.box(2,y,20,3,"brass",bevel=1) for y in(0,16,32,48)]
@prop("sflsplever",4,5)
def _(p,u): feet(p,3,34,26,"iron"); p.box(6,12,20,23,"iron",c=2,bevel=3); [p.box(9+i*6,15,3,14,"black",bevel=1) for i in range(3)]; p.limb([(16,22),(24 if u else 9,3)],[1.4,1.4],"steel"); p.ball(24 if u else 9,3,3,"gold" if u else "red")
@prop("sflspreader",6,8,BG)
def _(p,u): screen(p,2,2,44,34,"red" if not u else "cyan",((26,0),(18,2),(30,0),(12,2)),"iron"); p.box(18,36,12,14,"iron",bevel=2); p.box(10,48,28,8,"steel",c=2,bevel=2); p.glow([(14,57),(34,57)],"red",w=2,on=False)
@prop("sflspcrate",8,18,BG)
def _(p,u):
    """悬着的货柜。索断了就砸到地上"""
    y=100 if u else 44; [p.line([(x,0),(x,y if not u else 24)],"iron",5) for x in(20,43)]; p.box(2,y,60,42,"red",c=2,bevel=3); [p.box(x,y+4,3,34,"iron",bevel=1) for x in range(8,58,9)]; p.box(24,y+15,16,10,"ivory",c=1,bevel=1); p.line([(27,y+20),(37,y+20)],"night",2)
@prop("sflspwinch",6,6)
def _(p,u): feet(p,3,42,42,"iron"); [p.poly([(x,43),(x+3,12),(x+8,12),(x+11,43)],"steel",bevel=2) for x in(4,33)]; p.box(8,17,32,15,"copper",c=2,bevel=3); [p.box(x,15,3,19,"iron",bevel=1) for x in(12,20,28,35)]; p.limb([(6,25),(1,14)],[1.4,1.4],"steel"); p.ball(1,13,2.6,"red")
@prop("sflspmonitor",6,6)
def _(p,u): feet(p,8,42,32,"iron"); p.box(20,28,8,15,"iron",bevel=2); screen(p,1,2,46,28,"cyan",((14,0),(14,14),(14,28)),"steel"); p.glow([(34,18),(38,26)],"gold",halo=False)
@prop("sflsprod",3,2)
def _(p,u):
    if not u: p.limb([(1,14),(9,12),(16,13),(23,6)],[1.1]*4,"copper")
@prop("sflsplock",4,6)
def _(p,u): p.box(3,4,26,40,"iron",c=3,bevel=3); p.box(8,11,16,20,"black",c=2,bevel=2); p.poly([(13,15),(19,15),(18,21),(21,28),(11,28),(14,21)],"night" if u else "gold",bevel=1); p.poly([(20,30),(24,27),(24,34)],"black",bevel=0); p.glow([(12,39),(20,39)],"green" if u else "red",halo=False)
@prop("sflspslot",5,5)
def _(p,u):
    """入口脚边的回收槽。上面放着那只挂了工牌的饭盒"""
    feet(p,4,34,32,"iron"); p.box(4,20,32,15,"copper",c=2,bevel=3); p.box(9,24,22,7,"black",c=1,bevel=1)
    if not u: lunch(p,12,6); p.box(24,12,7,5,"ivory",c=1,bevel=1); p.glow([(26,14),(29,14)],"cyan",halo=False)
@prop("sflspmeal",5,5)
def _(p,u):
    """出餐口的托架。第 0 帧搁着空碗，第 1 帧是热饭和汤气。只在留线结局、还没领的时候亮"""
    feet(p,4,34,32,"iron"); p.box(17,24,6,11,"iron",bevel=1.5); p.box(2,20,36,5,"wood",c=1,bevel=1.5)
    if not u: p.poly([(14,19),(17,13),(24,13),(27,19)],"ivory",bevel=2); return
    p.poly([(11,11),(29,11),(25,19),(15,19)],"ivory",bevel=2); p.glow([(13,11),(27,11)],"gold",w=2,halo=False); [p.limb([(x,8),(x+2,5),(x,2)],[.7]*3,"bone") for x in(16,23)]
@prop("sflspbrake",6,7,BG)
def _(p,u): p.box(2,2,44,52,"iron",c=3,bevel=3); p.box(9,8,30,40,"black",c=2,bevel=2); [p.poly([(9,y),(15,y+3),(9,y+6)],"steel",bevel=1) for y in(12,22,32)]; [p.poly([(39,y),(33,y+3),(39,y+6)],"steel",bevel=1) for y in(12,22,32)]
@prop("sflspgrid",3,10)
def _(p,u):
    if u: p.box(0,0,24,8,"steel",c=1,bevel=2); return
    [p.box(x,0,3,80,"steel",bevel=1) for x in(1,10,19)]; [p.box(0,y,24,4,"iron",bevel=1.5) for y in(0,25,50,76)]
@prop("sflspwindow",10,7,BG)
def _(p,u):
    """拆了拖爪是冷窗，留了线是暖窗"""
    p.box(1,1,78,52,"wood",c=2,bevel=3); p.box(6,6,68,38,"black",c=1,bevel=1); p.box(0,46,80,6,"copper",c=1,bevel=2)
    if u: [p.glow([(12,y),(66,y)],"gold",w=2,halo=False) for y in(12,20,28)]; p.poly([(32,42),(30,32),(50,32),(48,42)],"iron",bevel=2); p.limb([(48,34),(55,30)],[1.2,1],"iron")
@prop("sflspshelf",7,6)
def _(p,u):
    """拆掉拖爪以后，船坞窗口改成的工具架，旁边两张矮凳"""
    if not u: return
    [p.box(x,2,3,45,"wood",bevel=1.5) for x in(2,30)]; [p.box(0,y,35,4,"wood",c=1,bevel=1.5) for y in(12,28)]; p.limb([(8,10),(14,3)],[1.2,1.2],"steel"); p.box(20,5,9,7,"red",c=1,bevel=1.5); p.box(7,20,16,8,"iron",c=1,bevel=2); [(p.box(x,38,9,3,"wood",bevel=1),p.box(x+1,41,2,7,"wood",bevel=1),p.box(x+6,41,2,7,"wood",bevel=1)) for x in(37,47)]
def blank(p,u): """透明占位，画面由 docs/art/after-shift 的成品图盖上"""
for n_,w_,h_ in(("sflspport",16,6),("sflspdrum",12,6),("sflspreturn",7,5)): prop(n_,w_,h_,BG)(blank)
@prop("sflspmemo",3,3)
def _(p,u): lunch(p,5,10); p.limb([(9,12),(15,1)],[.8,.8],"wood"); p.limb([(12,12),(19,2)],[.8,.8],"wood")
def sheet(frames,w,h,fn):
    S=Image.new("RGBA",(w*len(frames),h))
    for i,k in enumerate(frames): p=Pix(w,h); fn(p,k); q=p.im(); q.alpha_composite(p.lit()); S.paste(q,(i*w,0))
    return S
def art(out,dump):
    """夹具是载具；检修机、拖爪和能打断的机关是怪物"""
    import big; D="/vehicles/sfl/"; w,h=48,56; A=Image.new("RGBA",(w*2,h)); B_=Image.new("RGBA",(w*2,h)); st=("off","on")
    for i in(0,1):
        p=Pix(w,h); p.box(6,0,36,8,"steel",c=2,bevel=2.5); p.box(20,7,8,14,"iron",bevel=2); [p.limb([(24,20),(24+s*13,26),(24+s*9,36)],[2,1.8,1.4],"steel") for s in(-1,1)]
        if i: lunch(p,17,33); p.glow([(12,4),(36,4)],"green",halo=False)
        A.paste(p.im(),(i*w,0)); B_.paste(p.lit(),(i*w,0))
    os.makedirs(out+D,exist_ok=True); fr={"frameGrid":{"size":[w,h],"dimensions":[2,1],"names":[list(st)]}}
    for n_,q in(("spclamp",A),("spclamplit",B_)): q.save(out+D+n_+".png"); dump(fr,out,D+n_+".frames")
    part=lambda n_,**k:{"properties":{"centered":True,"offset":[0,-3.5],**k},"partStates":{"load":{q:{"properties":{"image":D+n_+".png:"+q}} for q in st}}}
    dump({"animatedParts":{"stateTypes":{"load":{"default":"off","states":{q:{} for q in st}}},"parts":{"body":part("spclamp",zLevel=2),"lit":part("spclamplit",zLevel=3,fullbright=True)}},"lights":{"lamp":{"active":False,"position":[0,-1],"color":[60,120,70]},"water":{"active":False,"position":[0,0],"color":[0,0,0]}},"sounds":{"move":["/sfx/objects/wooden_elevator_loop1.ogg"],"pour":["/sfx/interface/clickon_success.ogg"]}},out,D+"spclamp.animation")
    dump({"name":"sflspclamp","boundBox":[-3,-7,3,1],"slaveControlTimeout":2.0,"slaveControlHeartbeat":1.0,"canBeHit":False,"persistent":False,"script":D+"tablearm.lua","animation":D+"spclamp.animation",
      "movementSettings":{"collisionPoly":[[-1,-1],[1,-1],[1,0],[-1,0]],"mass":4,"gravityEnabled":False,"collisionEnabled":False,"physicsEffectCategories":[]},"loungePositions":{},"physicsCollisions":{}},out,D+"spclamp.vehicle")
    snd=lambda **k:{a:[b] for a,b in k.items()}; os.makedirs(out+"/monsters/sfl",exist_ok=True)
    def cart(p,k):                     # 面朝左画
        x=3 if k=="wind" else 0
        p.poly([(6+x,46),(4+x,24),(12+x,14),(56+x,14),(66,22),(66,46)],"copper",bevel=4); p.poly([(1+x,46),(1+x,28),(9+x,24),(9+x,46)],"steel",bevel=2); p.box(18+x,4,22,11,"iron",c=2,bevel=2.5); p.glow([(21+x,9),(27+x,9)],"red" if k in("wind","dash") else "gold",w=2); [(p.ball(q,48,6.5,"iron"),p.ball(q,48,2.5,"brass")) for q in(16,36,56)]
        if k=="open": p.box(30,22,26,18,"black",c=2,bevel=2); p.glow([(34,27),(52,27)],"fire",w=2); p.glow([(34,34),(46,34)],"fire")
        else: p.box(30+x,22,26,18,"steel",c=2,bevel=2.5); p.limb([(38+x,36),(48+x,27)],[1.6,1.6],"red")
    big.beast(out,dump,"spcart","检修机",sheet(("idle","wind","dash","open"),72,56,cart),300,"spcart.lua",frames=["idle","wind","dash","open"],states={k:k for k in("idle","wind","dash","open")},sounds=snd(wind="/sfx/interface/clickon_error.ogg",bump="/sfx/melee/shield_block_metal_perfect.ogg"),touch={"poly":[[-4.2,-3],[4.2,-3],[4.2,2],[-4.2,2]],"damage":16,"teamType":"enemy","damageSourceKind":"default","statusEffects":[],"knockback":12},cfg={"zone":[-20,20],"boss":False})
    f=out+"/monsters/sfl/spcart.monstertype"
    if os.path.exists(f): q=json.load(open(f)); q["reversed"]=True; dump(q,out,"/monsters/sfl/spcart.monstertype")
    def claw(p,k):
        p.box(14,0,28,10,"steel",c=2,bevel=3); p.box(23,9,10,16,"iron",bevel=2); p.ball(28,28,9,"brass"); d=16 if k!="shut" else 9
        for s in(-1,1): p.limb([(28+s*5,32),(28+s*d,40),(28+s*(d-3),54)],[3.4,3,1.8],"steel"); p.ball(28+s*d,40,3.4,"iron") if k!="open" else p.glow([(28+s*d,39),(28+s*d,42)],"fire",w=4)
        p.glow([(26,28),(30,28)],"red" if k!="open" else "fire",w=3)
    for n_,t in(("spclawl","左拖爪"),("spclawr","右拖爪")): big.beast(out,dump,n_,t,sheet(("idle","shut","open"),56,56,claw),380,"spclaw.lua",frames=["idle","shut","open"],states={k:k for k in("idle","shut","open")},sounds=snd(lock="/sfx/interface/clickon_error.ogg",slam="/sfx/melee/shield_block_metal_perfect.ogg"),cfg={"zone":[-20,20,-16],"animationScripts":["/monsters/sfl/tagline.lua"],"boss":False})
    def rope(p,k): [p.limb([(12+(1 if y%8 else -1),y),(12+(-1 if y%8 else 1),y+4)],[1.4,1.4],"bone" if k!="crack" else "wood",n=3) for y in range(0,32,4)]; p.ball(12,16,6 if k!="crack" else 4,"brass"); p.glow([(10,16),(14,16)],"red" if k=="crack" else "gold",w=2)
    def joint(p,k): p.box(2,2,20,20,"iron",c=3,bevel=3); p.ball(12,12,7,"red"); p.glow([(8,12),(16,12)],"fire" if k=="crack" else "red",w=2)
    def pin(p,k): p.box(0,2,24,20,"iron",c=2,bevel=2.5); p.box(5,6,14,12,"steel" if k=="shut" else "ivory",c=1,bevel=2); (p.glow([(7,12),(17,12)],"gold",w=2) if k=="whole" else p.line([(8,6),(12,11),(10,14),(15,19)],"black",5) if k=="crack" else p.box(3,10,18,4,"iron",bevel=1))
    for n_,t,fn,h_,hp in(("sprope","悬索",rope,32,40),("spjoint","红接头",joint,24,60),("sppin","保险片",pin,24,70)): big.beast(out,dump,n_,t,sheet(("whole","crack","shut"),24,h_,fn),hp,"sptarget.lua",frames=["whole","crack","shut"],states={k:k for k in("whole","crack","shut")},sounds={},cfg={"boss":False})
# ---------------------------------------------------------------- 对白和任务
ALL=["sp_sent","sp_stick","sp_hatch","sp_cart","sp_ladder","sp_read","sp_rod","sp_open","sp_fight","sp_card","sp_busy","sp_hold","sp_free","sp_line","sp_path","sp_short","sp_met","sp_next","sp_end","sp_meal","sp_low"]
act_=lambda **k:["sfl_scene","sfl_act",k]; ev_=lambda i:["sfl_scene","sfl_event",i]
def texts():
    Reg.extra=getattr(Reg,"extra",[])+[("sfl2_supper","试玩 · 多出来的一份夜饭","^orange;这是一段支线的试玩片段，和主线进度无关。^reset;\n\n打烊以后，餐车又吐出一张加单。单子上的人早就登舰了，送回来的饭盒却还热着。\n\n跟着空盒走一趟，看看是谁在吃这份饭。","卡口通了。以后有人敲三下，这边会敲回去。",("alu","阿鹭"),
      [st("在餐车旁的 ^orange;托盘^reset; 上拿下筷子，把空盒放回去","sp_sent","sp_tray",via=["ms_launch"]),st("跟上空盒。钻 ^orange;回收口^reset; 从船底走，或者去右边的 ^orange;绞盘房^reset;，再打开旧隔舱的锁","sp_open","sp_lock",via=["ms_launch"]),
       st("让拖爪抓住 ^orange;别的东西^reset;，或者把它从底座上拆下来","sp_free","sp_slot",via=["ms_launch"]),st("和 ^orange;佟婶^reset; 说话","sp_met","sp_tong",via=["ms_launch"]),st("回夜市，找 ^orange;阿鹭^reset; 签收","sp_end","sp_alu",via=["ms_launch"])],800)]
    talk("sp_alu","alu",[{"flags":["sp_end"],"node":"z"},{"flags":["sp_next"],"node":"sign"},{"flags":["sp_free"],"node":"w"},{"flags":["sp_read"],"node":"r"},{"flags":["sp_sent"],"node":"s"},{"node":"a"}],
      a=n(["这名字又来了。前两晚我都补了汤。今天连筷子也削好送回来了。",["yiluo","把盒子翻过来。"],"底下怎么有个牙印？",["yiluo","夹具咬的。两排齿，朝外拔的那一下带了漆。"]],o("单子上的人是谁？","b"),o("我去看看托盘。")),
      b=n("佟婶，夜班焊工。屏幕上写着“已登舰”，三天了，可是没有人见过她。饭倒是一顿没剩。",o("我去看看托盘。")),
      s=n("饭从新轨送，空盒也该从新轨回来。谁在用这条旧轨？你从回收口钻下去，或者去绞盘房，都碰得到它。"),r=n("那就先把我名字划掉。里面的人还在喘气吗？"),w=n("三下。你听见了吗？她敲的是三下。"),
      sign=n(["（出餐屏上还是“已登舰”。阿鹭伸手关掉它，朝后墙敲了三下。停了半拍，里面也敲了三下。）","这回算我签收。"],o("（收下旧饭盒，上面插着一双筷子）",set=["sp_end"],no=["sp_memo"],claim=["sp_memo",[{"name":"sflspmemo","count":1}]]),o("（旧饭盒你已经带着了。你也朝后墙敲了三下）",set=["sp_end"],flags=["sp_memo"])),z=n("锅里留了一勺。不是多出来的，是给你的。"))
    talk("sp_tray","none",[{"flags":["sp_sent"],"node":"z"},{"node":"a"}],a=n("（铁饭盒是空的，保温层还热。提手上插着一根筷子，一头削尖了。托盘上方的导轨通向一扇焊死的舱门。）",o("取下筷子，把空盒放回托盘。",set=["sp_stick","sp_sent"]),o("先不动它。")),z=n("（托盘空了。箭头指着导轨那一头。）"))
    talk("sp_lever","none",[{"flags":["sp_ladder"],"node":"z"},{"flags":["sp_cart"],"node":"no2"},{"flags":["lo_end"],"node":"a"},{"node":"no"}],no=n("（三档离合杆，漆磨光了，看不出哪一档接的是什么。拨错了，整条轨道都会反着走。）"),no2=n("（机器已经倒了，杆子空转。）"),
      a=n("（三档离合杆。第一档，轴和门闩一起转。第二档，轴在转，门闩没动。第三档，全停。你在另一座城的门洞里见过同样的一根轴。）",o("拨到第二档。",set=["sp_ladder"]),o("拨到第一档。","b"),o("放着。")),b=n("（门闩弹了一下，又扣回去。检修机照样在跑。）",o("换一档。","a")),z=n("（夹头松开了，放下一截检修梯。）"))
    talk("sp_reader","none",[{"node":"a"}],a=n("（值班屏：“^orange;新乘客已登舰^reset;”。每有一只盒子经过，读头就扫一次盒底的工牌，人数就加一。）"))
    talk("sp_winch","none",[{"flags":["sp_hatch"],"node":"z"},{"flags":["sp_busy"],"node":"w"},{"node":"a"}],a=n("（回程夹具的绞盘。拉到头，夹具会撞上止挡，露出一条保险片，几秒后再合上。）",o("拉。",send=ev_("pull")),o("先不拉。")),w=n("（绞盘还绷着。先看止挡那边！）"),z=n("（夹具锁在高处，不会再下来。）"))
    talk("sp_monitor","none",[{"flags":["sp_hatch"],"node":"z"},{"flags":["c7_cams"],"node":"c"},{"node":"a"}],a=n("（画面里三只货柜的门都关着。最右边那只却在往下滴汤，柜门吊在半空。画面是倒着接的，三只柜子其实有两只是空的。）"),
      c=n("（你切到原始镜头，和货闸那次一样，真正的画面藏在第二路。门缝里伸出一只手，正往盒底系线。线的另一头通到这张台子底下，拴着一枚脱扣环。）",o("拉脱扣环。",set=["sp_hatch"]),o("先不拉。")),z=n("（画面里，最右边的柜子已经让开了。）"))
    talk("sp_rod","none",[{"flags":["sp_rod"],"node":"z"},{"node":"a"}],a=n("（一截焊条，头上弯了，像是有人拿它当钩子用过。）",o("带上。",set=["sp_rod"]),o("放着。")),z=n("（地上只剩一道锈印。）"))
    talk("sp_lock","tong",[{"flags":["sp_open"],"node":"z"},{"flags":["sp_stick"],"node":"a"},{"flags":["sp_rod"],"node":"b"},{"node":"no"}],no=n("（锁眼带一个豁口，里面还有第二道锁舌。得有个细长的东西才能顶到。门边的地上好像有什么。）",who="none"),
      a=n(["那根筷子一头削尖了。你看，能顶到门闩。",["alu","你每次都把它送回来，我还以为你不爱用木头的。"],"你拿尖头试试。正好够到门后那片簧。"],o("（用尖的那头顶）",set=["sp_open"])),b=n("外面有人？弯头朝上，往里再进一指。对，就是那片簧。",o("（用焊条顶）",set=["sp_open"])),z=n("（门开了。风还在往船底吹。）",who="none"))
    talk("sp_slot","none",[{"flags":["sp_free"],"node":"z"},{"flags":["sp_busy"],"node":"w"},{"node":"a"}],a=n("（回收槽。饭盒上夹着佟婶的工牌，头顶有一只空钩。安全机认的是牌子。）",o("把工牌饭盒挂上空钩。",send=ev_("bait")),o("把席签副本夹到止挡上。",send=ev_("card"),flags=["bt_end"]),o("先不送。")),w=n("（钩子已经动了。看右边墙上那根白色的销！）"),z=n("（槽里是空的。）"))
    talk("sp_tong","tong",[{"flags":["sp_end","sp_path"],"node":"zp"},{"flags":["sp_end"],"node":"z"},{"flags":["sp_next","sp_line"],"node":"nl"},{"flags":["sp_next"],"node":"np"},{"flags":["sp_met"],"node":"go"},{"flags":["sp_line"],"node":"l"},{"flags":["sp_path"],"node":"p"},{"node":"in"}],
      **{"in":n("别管我，看着上面！"),"l":n(["断电也能送？那别拆。先把读头给我卸了。","他们把旧走廊翻过来当船坞的底板，我在夹层里卸压，牌子留在饭盒上占位。饭盒先回了船，值班台就当我也回来了。",["alu","你敲管子了吧。每次出餐，排烟机一响，我只听见前三下。"]],o("回去吃饭。","go",set=["sp_met"])),
      "p":n(["（她从里面把货轨抬起来，扣成一段能踩的格栅，拿一截焊条横塞进卡扣。）","他们把旧走廊翻过来当船坞的底板，我在夹层里卸压，牌子留在饭盒上占位。饭盒先回了船，值班台认牌子不认人，就当我也回来了。",["alu","所以每送回一只空盒，屏上就多登一次舰，餐车就多吐一张单。"],"牌子我自己揣着了。这条轨往后只走人。",["alu","下回来吃饭，还从这儿钻？"],"下回我走正门。你这儿也算个门了。"],o("回去吃饭。","go",set=["sp_met","sp_short"])),
      "go":n("走，凉了就不好吃了。",o("一起回夜市。",send=ev_("home")),o("我再看看。")),"nl":n("线留着，读头拆了。谁还在外头干活，饭就能送到谁手上，不用先问他登没登舰。"),"np":n("看见墙边那截梯子没有？从这儿下去是船坞底下，从那头上来是夜市。三天前要是有这条路，我自己就走回来了。"),"zp":n("你看，这门槛才一掌高。往后我能自己走回来了。"),"z":n("手别往卡口里伸。筷子伸进去就行。")})
    talk("sp_window","alu",[{"flags":["sp_line","sp_next"],"no":["sp_meal"],"node":"a"},{"flags":["sp_line","sp_next"],"node":"b"},{"flags":["sp_path","sp_next"],"node":"p"},{"node":"z"}],a=n("出舱前先吃一口。碗放回托架上就行。",o("（接过热饭）",claim=["sp_meal",[{"name":"meatstew","count":1}]]),o("先放着。")),b=n("（空碗。佟婶拿筷子疏通着卡口。）",who="none"),p=n("（窗关着，不再自动送餐了。空碗搁在托架上，等人自己上门来盛。）",who="none"),z=n("（卷帘关着，托架上搁着一只空碗。）",who="none"))
    Reg.dialogs["sp_home"]=d("none",[{"node":"a"}],a=n("（回舰信标。）",o("返回晨星号",warp="InstanceWorld:sflmorningstar"),o("从头再来一遍。（清掉这段试玩的全部记录）",send=ev_("restart")),o("留下。")))
    link("sflmorningstar",WORLD,"ms_launch")
# ---------------------------------------------------------------- 地图
def town_map():
    s=Level(WORLD,"多出来的一份夜饭",W,H,dict(PINK),911); m=s.m; s.levels=[Y,L,F]; R_=RUST; P_K=PINK; m.rect(0,0,W,H,P_K["mass"]); m.rect(0,0,W,H,P_K["mass"],"bg")
    def room(x0,x1,y,h,S,step=20):
        m.air(x0,y,x1-x0,h,S["back"]); m.rect(x0,y-1,x1-x0,1,S["street"]); m.rect(x0,y,x1-x0,2,S["skirt"],"bg"); m.rect(x0,y+2,x1-x0,1,S["edge"],"bg"); m.rect(x0-1,y+h,x1-x0+2,2,S["shell"]); m.rect(x0,y+h-1,x1-x0,1,S["trim2"],"bg")
        for x in range(x0+12,x1-4,step): m.rect(x,y+3,2,h-4,S["post"],"bg")
    # 上层：夜市的尽头，右边连着绞盘房。下层：船底的旧轨，走到头是旧隔舱
    room(20,150,Y,20,PINK); room(156,288,Y,26,R_,24); room(HA-4,CART[1]+14,L,12,R_); room(214,293,F,9,R_); room(C0,C1,F,22,dict(R_,back=E_+"12"),27)
    m.air(150,Y,6,8,R_["rib"]); m.rect(150,Y-1,6,1,R_["street"]); m.air(293,F,3,10,R_["rib"]); m.rect(293,F-1,3,1,R_["street"])
    m.rect(38,Y+7,84,1,PINK["edge"],"bg"); m.rect(100,Y+16,50,1,R_["trim2"],"bg"); m.rect(140,L+11,75,1,R_["trim2"],"bg"); m.rect(214,F+8,79,1,R_["trim2"],"bg"); m.rect(206,Y+22,78,1,R_["trim2"],"bg"); m.rect(C0,F+21,C1-C0,1,R_["trim2"],"bg")
    for x,w in((C0+6,20),(C0+33,20),(C0+60,18)):                      # 翻过来的旧走廊：墙上还留着一格格舱板，天花板当年是地面
        m.rect(x,F+4,w,13,R_["frame"],"bg"); m.rect(x+1,F+5,w-2,11,R_["skirt"],"bg"); m.rect(x+1,F+10,w-2,1,R_["edge"],"bg")
    m.rect(386,F+3,15,15,R_["frame"],"bg"); m.rect(387,F+4,13,13,None,"bg"); [m.rect(x,F+4,1,13,R_["post"],"bg") for x in(391,396)]      # 佟婶身后的破口
    # 两口竖井，都有踏板，下去了还能爬回来
    for x,b,n_ in((HA,L,5),(HB,F,3)):
        m.air(x-2,b,12,Y-2-b,R_["rib"]); m.air(x,Y-2,8,2,R_["rib"]); [m.rect(x,b+3+i*4,8,1,R_["plat"]) for i in range(n_)]
    # 旧隔舱里两层能站的格栅，斜着往上，够得着垂下来的接头
    for x,y,w in((316,3,7),(324,7,12),(346,7,12),(359,3,7)): m.rect(x,F+y,w,1,R_["plat"])
    m.start(46,Y+1); s.log(30,Y,"ark_home","sp_home","sflbeacon")
    s.mid("sflx_market_ramen",84,Y,force=True); s.block(74,Y,22,14); s.person(98,Y,"alu",uid="sp_alu",dialogId="sp_alu"); s.pin("sfld_market_pics2",114,Y+6,force=True)
    s.thing("sflsptray",105,Y,"sp_tray",reuse=True,track="sp_sent",dialog="sp_tray"); put=lambda name,x,y,uid,**k: m.obj(int(x),int(y),name,"right",uniqueId=uid,sfl={"uid":uid,"interactive":False,**k})
    put("sflsphatch",HA,Y-1,"sp_gate1",gate=True,step=True,doneFlag="sp_sent"); put("sflsphatch",HB,Y-1,"sp_gate2",gate=True,step=True,doneFlag="sp_hatch"); s.block(HA-2,Y,12,12); s.block(HB-2,Y,12,22)
    put("sflspwindow",54,Y+3,"sp_pane",track=["sp_line","sp_next"]); s.thing("sflspshelf",142,Y,"sp_shelf",track="sp_path",interactive=False); s.log(65,Y,"sp_window","sp_window","sflspmeal",track=["sp_line","sp_next"],trackNo=["sp_meal"])
    # 船底：两块挡板夹着检修机，尽头是一道 8 格高的坎
    put("sflspbumper",CART[0]-6,L,"sp_b1"); put("sflspbumper",CART[1]+2,L,"sp_b2")
    s.thing("sflsplever",141,L,"sp_lever",reuse=True,track="sp_ladder",dialog="sp_lever"); put("sflspwreck",205,L,"sp_wreck",track="sp_cart",mat=[3]); put("sflspladder",211,L,"sp_steps",track="sp_ladder",mat=[3,7])
    s.thing("sflspreader",236,F,"sp_reader",reuse=True,dialog="sp_reader")
    # 绞盘房
    s.thing("sflspmonitor",176,Y,"sp_monitor",reuse=True,dialog="sp_monitor"); s.thing("sflspwinch",200,Y,"sp_winch",reuse=True,dialog="sp_winch")
    for i,x in enumerate((218,232,252)): put("sflspcrate",x,Y,"sp_box%d"%i)
    s.block(216,Y,46,24)
    # 旧隔舱门外和里面
    s.thing("sflsprod",276,F,"sp_rodat",reuse=True,track="sp_rod",dialog="sp_rod"); s.thing("sflsplock",286,F,"sp_lock",reuse=True,track="sp_open",dialog="sp_lock"); put("sflloafgate",293,F,"sp_gate3",gate=True,doneFlag="sp_open")
    s.thing("sflspslot",300,F,"sp_slot",reuse=True,track="sp_hold",dialog="sp_slot"); put("sflspgrid",DOOR2,F,"sp_gate4",gate=True,doneFlag="sp_free"); put("sflspbrake",372,F+13,"sp_brake"); s.person(392,F,"tong",uid="sp_tong",dialogId="sp_tong")
    # 拆爪结局的捷径：佟婶把货轨扣成格栅，夜市和旧隔舱之间一步就到，两头都能走
    for x,y,uid,dx,dy in((LA,Y,"sp_up",LB-LA,F-Y),(LB,F,"sp_down",LA-LB,Y-F)): s.thing("sflspladder",x,y,uid,reuse=True,interactive=True,track="sp_short",need=["sp_short"],needText=[["none","（一截收着的梯子，卡扣锁死在墙里。）"]],move=[dx+1.5,dy+2.5])
    # 只挂在背墙上的三件：没有碰撞，也不能交互。后两件跟着捷径亮，灭的时候连环境光也不给
    hang=lambda name,x,y,**k: m.obj(x,y,name,"right",sfl={"interactive":False,"light":[0,0,0],**k}); hang("sflspport",64,Y+10); m.rect(397,F+9,3,5,R_["frame"],"bg")      # 破口那一角补三格宽的底板，不然牌子没有墙可挂
    for n_,x,y in(("sflspdrum",126,Y+8),("sflspreturn",396,F+9)): hang(n_,x,y,track="sp_short",usedLight=[80,80,80])
    s.block(C0,F,C1-C0,22); s.block(CART[0]-8,L,70,12); s.scatter(34,52,Y,["sfld_market_crate","sfld_market_plant","sfld_market_table+sfld_market_seat"],.8); s.block(20,Y,106,9); s.scatter(112,126,Y,["sfld_market_plant","sfld_market_crate"],.7); k,s.place=s.place,"dock"
    s.furnish(158,174,Y,14,"store"); s.mid("sflx_dock_suits",190,Y); s.mid("sflx_dock_pump",281,Y); s.scatter(207,216,Y,["sfld_dock_cratel","sfld_dock_crate"],.9); s.scatter(216,234,F,["sfld_dock_cratel","sfld_dock_plant"],.8); s.scatter(246,260,F,["sfld_dock_cab","sfld_dock_crate"],.9)
    for n_,x,y in(("sfld_dock_sign",164,Y+10),("sfld_dock_pic",184,Y+11),("sfld_dock_dial",206,Y+11),("sfld_dock_pics",228,F+5),("sfld_dock_dial",251,F+5),("sfld_dock_pics1",152,L+6),("sfld_dock_flag",172,L+6),("sfld_dock_ledge",281,F+5),("sfld_dock_sign1",120,Y+10)): s.pin(n_,x,y)
    s.place=k; s.block(156,Y,132,26); s.block(214,F,80,9)                       # 夜市的娃娃机和灯龙不进船坞
    for x,y,k in[(x,Y+12,"warm") for x in(30,52,94,112,140)]+[(x,Y+10,"cool") for x in(166,190,212,240,276)]+[(x,L+8,"cool") for x in(132,150,168,186,204)]+[(x,F+6,"warm") for x in(224,246,268,284)]+[(x,F+14,"cool") for x in(302,320,341,360,378)]+[(392,F+8,"warm"),(341,F+4,"warm")]: m.obj(int(x),int(y),"sfllight_"+k)
    base=s.walk
    def walk(quiet=False):
        """台阶、检修梯和舱盖是活动物件，走路检查按它们打开以后算"""
        k=list(s.lifts); s.lifts+=[(207,6,L,F+1,1)]; base(quiet); s.lifts[:]=k
    s.walk=walk
    return s
def scene(s):
    on=s.on; D=lambda t,**a:{"delay":t,**a}; rad=lambda *q:{"radio":[list(i) for i in q],"fresh":True}; never={"flags":["sp_never"]}
    go=lambda g,pts,v=14:{"carry":[g,[list(p) for p in pts],v]}; load=lambda g,q:{"group":g,"order":"sfl_load","arg":q}; hit=lambda t,g,at,**p:{"spawn":"monster","type":"sfl"+t,"group":g,"at":list(at),"quiet":True,"keep":True,"params":p}; send=lambda u,m_,*a:{"send":[u,m_,*a]}
    TRAY=[108,Y+13]; near=lambda r,g,at,**w: s.spawners.append({"when":{"enter":r,**w},"every":1,"max":1,"act":{"spawn":"vehicle","type":"sflspclamp","group":g,"at":list(at),"quiet":True}})
    near([20,Y,156,Y+18],"clamp",TRAY); near([HA-4,L,292,F+10],"low",[142,L+11]); near([158,Y,288,Y+24],"back",[268,Y+21])
    on("start",{},{"unflag":["sp_busy","sp_hold","sp_fight","sp_lout","sp_rout","sp_card"]},{"when":{"flags":["sp_next"]},"place":[["sp_tong",[116,Y+2],-1]]},{"when":{"flags":["sp_open"],"no":["sp_next"]},"checkpoint":[280,F+1]},{"when":{"flags":["sp_open"],"no":["sp_next"]},"move":[280,F+2]})
    on("hello",{"no":["sp_sent"]},D(1.5,**rad(["alu","收摊了。……怎么又吐一张单子？"])),D(1.5,objective="看看餐车旁的托盘"))
    # 空盒先走一趟，门外没有走廊
    on("sent",{"flags":["sp_sent"],"no":["sp_open"]},load("clamp","on"),D(.6,**go("clamp",[(120,Y+15),(147,Y+15)])),D(3.4,**load("clamp","off")),D(3.6,**rad(["none","（夹具绕过人群，把盒子送进一扇焊死的舱门。脚下的回收口亮了。）"],["alu","饭从新轨送，空盒也该从新轨回来。谁在用这条旧轨？"])),D(4,**go("clamp",[TRAY])),D(3.6,objective="钻进回收口，或者去右边的绞盘房"))
    # 从船底走：打停检修机、打断接头，或者拨离合杆
    low={"enter":[HA-4,L,CART[1]+12,L+10]}
    on("low",{**low,"no":["sp_open"]},{"checkpoint":[HA+3,L+1]},load("low","on"),D(1,**go("low",[(200,L+11)],20)),D(4,**load("low","off")),D(1.2,**rad(["yiluo","第一个夹头的齿是新的，第二个缺一颗。和盒底那个豁口对得上。"])))
    on("cart",{"enter":[CART[0]-10,L,CART[1]+12,L+10],"no":["sp_cart","sp_ladder"]},hit("spcart","cart",(176,L+3),zone=[CART[0]+4.5-176,CART[1]-4.5-176]),hit("spjoint","joint",(188,L+9)),{"objective":"绕过检修机，爬上右边的坎"},D(.8,**rad(["wrench","建议：它撞上挡板会停三秒，侧板那时候开着。或者打头顶那个红接头。"])))
    on("jointout",{"dead":"joint","after":["cart",1],"no":["sp_cart"]},{"group":"cart","order":"sfl_drop"},{"shake":[.4,.6]})
    on("cartout",{"dead":"cart","after":["cart",1],"no":["sp_cart"]},{"flag":"sp_cart"},{"clear":["joint"]},{"shake":[.6,.8]},{"objective":"踩着检修机爬上去"},rad(["none","（链条垂下来，机器滑到坎边，正好当台阶。）"]))
    on("ladder",{"flags":["sp_ladder"],"no":["sp_cart"]},{"clear":["cart","joint"]},{"objective":"从检修梯上去"},rad(["none","（夹头松开，放下一截检修梯。检修机退回了侧轨。）"]))
    first=[["yiluo","别再试了。再走一圈，值班台又得给空盒多留一份氧。"],["alu","那就先把我名字划掉。里面的人还在喘气吗？"]]
    on("read1",{"enter":[230,F,250,F+8],"no":["sp_read"]},{"flag":"sp_read"},{"flag":"sp_low"},{"checkpoint":[232,F+1]},load("low","on"),go("low",[(226,F+8),(262,F+8)],16),D(1.6,send=["sp_reader","sfl_use"]),D(1.8,**rad(["none","（盒子经过读头。值班屏闪了一下：“新乘客已登舰”。上面的餐车跟着吐出一张餐票。）"],*first)),D(3,objective="打开旧隔舱的锁"))
    # 从船坞走：悬索、绞盘、录像，都能让回程夹具让开
    on("dock",{"enter":[160,Y,284,Y+22],"flags":["sp_sent"],"no":["sp_hatch"]},hit("sprope","ropel",(236,Y+17)),hit("sprope","roper",(256,Y+17)),hit("sppin","pinb",(268,Y+3),shut=True),{"objective":"让回程夹具让开，露出最右边货柜下面的舱口"},D(.8,**rad(["wrench","最右边那根索在晃。绞盘也还能拉。两个都行。"])))
    on("left",{"dead":"ropel","after":["dock",1],"no":["sp_hatch"]},send("sp_box1","sfl_use"),{"shake":[.5,.8]},rad(["none","（空柜子砸下来，挡住了半边高台。汤不是从这只里滴出来的。地上的绞盘还能用。）"]))
    on("right",{"dead":"roper","after":["dock",1],"no":["sp_hatch"]},{"flag":"sp_hatch"},send("sp_box2","sfl_use"),{"shake":[.7,1.1]})
    on("pull",never,{"flag":"sp_busy"},go("back",[(268,Y+12)],16),D(.8,group="pinb",order="sfl_unseal",arg=5),D(.8,shake=[.3,.5]),D(.8,**rad(["none","（夹具撞在止挡上，保险片露出来了！）"])),D(5.8,**go("back",[(268,Y+21)],16)),D(6,unflag=["sp_busy"]),D(6.2,rearm=["pull"]))
    on("pinb",{"dead":"pinb","after":["dock",1],"no":["sp_hatch"]},{"flag":"sp_hatch"},{"shake":[.4,.6]})
    on("hatch",{"flags":["sp_hatch"],"no":["sp_open"]},{"clear":["ropel","roper","pinb"]},go("back",[(268,Y+21)],16),{"objective":"从舱口下去"},rad(["none","（夹具卡在高处，脚下的舱口弹开了。）"]))
    on("read2",{"enter":[HB-2,F,290,F+8],"no":["sp_read"]},{"flag":"sp_read"},{"checkpoint":[270,F+1]},load("low","on"),D(1.2,send=["sp_reader","sfl_use"]),D(.8,**rad(["none","（读头还朝着柜门内侧。阿鹭把自己的工牌夹到空盒上，让它走了一趟。出餐屏立刻报她已经离舰。）"],["alu","我人还没走呢。"],["yiluo","回执从闸口发。它认你那张卡，没等你过门。卡再回来，餐车还会替你加一餐。"])),D(3,objective="打开旧隔舱的锁"))
    # 旧隔舱：先看见人，再开打
    on("open",{"flags":["sp_open"],"no":["sp_free"]},{"checkpoint":[280,F+1]},{"shake":[1.2,.6]},D(.4,**rad(["none","（空气冲出来，粉尘都往船底飘。门后的维修架朝破口滑过去，撞在止挡上，停住了。）"])),D(1,objective="进去看看"))
    on("fight",{"enter":[306,F,370,F+16],"flags":["sp_open"],"no":["sp_free"]},{"flag":"sp_fight"},hit("spclawl","clawl",(322,F+19),zone=[-14,18,-16],wait=1.2),hit("spclawr","clawr",(358,F+19),zone=[-18,14,-16],wait=2.6),hit("sppin","pin",(375,F+3),shut=True),{"objective":"让拖爪抓住别的东西"},rad(["tong","别过来！它把我和架子算成一件货，超限！"],["wrench","建议一：它认工牌，入口脚边的回收槽里就有一张。建议二：等它砸到地上，打亮着的接头。"]))
    s.ev[-1]["act"].append({"when":{"flags":["bt_end"]},"delay":9,**rad(["yiluo","止挡上那三条刻纹，和斟酒机上的一样。你手里的席签副本，它也认。"])})
    hook=[312,F+11]
    lure=lambda t:[{"when":{"no":["sp_lout"]},"lure":["clawl",hook,t]},{"when":{"flags":["sp_lout"]},"lure":["clawr",hook,t]}]      # 左爪已经拆了，就换右爪去抓
    on("bait",{**never},{"flag":"sp_busy"},{"flag":"sp_hold"},*lure(9),D(1.4,**rad(["none","（瞄线从维修架挪到空钩上，钩口合拢。右边墙上露出一根白色的回卷销！）"])),D(1.4,group="pin",order="sfl_unseal",arg=7),D(1.4,objective="打断右边墙上的白色回卷销"),
      D(8.6,when={"no":["sp_free"]},group="clawl",order="sfl_release"),D(8.6,when={"no":["sp_free"]},group="clawr",order="sfl_release"),D(8.6,when={"no":["sp_free"]},**rad(["none","（钩子松了。托盘把饭盒送回脚边。）"])),D(8.8,unflag=["sp_busy","sp_hold"]),D(9,rearm=["bait"]))
    on("card",{**never},{"flag":"sp_busy"},{"flag":"sp_card"},*lure(9),{"group":"pin","order":"sfl_unseal"},rad(["yiluo","它盯着席签不放了。你的两只手都空着，去打那根销。"]),{"objective":"打断右边墙上的白色回卷销"})
    on("line",{"dead":"pin","after":["fight",1],"no":["sp_free"],"unfired":"both"},{"flag":"sp_free"},{"flag":"sp_line"},{"lure":["clawl",hook,-1]},{"lure":["clawr",[375,F+16],-2]},{"shake":[1,1.2]},rad(["none","（拖爪卷回去，拉开了半扇门。另一只被一起拖进制动槽，卡死了。）"]),{"objective":"和佟婶说话"})
    on("path",{"dead":"clawl","after":["fight",1],"no":["sp_free","sp_line"]},{"flag":"sp_lout"},rad(["wrench","左边哑了。右边那只照旧，等它下来。"]))
    on("pathr",{"dead":"clawr","after":["fight",1],"no":["sp_free","sp_line"]},{"flag":"sp_rout"},rad(["wrench","右边哑了。左边那只照旧，等它下来。"]))
    on("both",{"flags":["sp_lout","sp_rout"],"no":["sp_free"],"unfired":"line"},{"flag":"sp_free"},{"flag":"sp_path"},{"clear":["pin"]},{"shake":[1.2,1.4]},rad(["none","（两只拖爪都躺在地上。门后面传来三声敲击，比前几天都清楚。）"]),{"objective":"和佟婶说话"})
    # 隔天
    on("home",{**never},{"flag":"sp_next"},{"place":[["sp_tong",[116,Y+2],-1]]},{"move":[90,Y+2]},{"checkpoint":[90,Y+1]},{"clear":["clawl","clawr","pin"]},D(1.4,**rad(["none","（第二天，打烊以后。）"])),D(1.4,objective="找阿鹭签收"))
    on("restart",{**never},{"unflag":ALL+["sp_lout","sp_rout"]},{"clear":["cart","joint","ropel","roper","pinb","clawl","clawr","pin"]},*[send("sp_gate%d"%i,"sfl_reset") for i in(1,2,3,4)],*[send("sp_gate%d"%i,"sfl_open",False) for i in(1,2,3,4)],send(["sp_box1","sp_box2","sp_reader"],"sfl_reset"),{"place":[["sp_tong",[392,F+2],-1]]},{"move":[46,Y+2]},{"checkpoint":[46,Y+1]},
      D(1.5,rearm=["hello","sent","low","cart*","jointout","ladder","read*","dock","left","right","pull","pinb","hatch","open","fight","bait","card","line","path*","both","home"]))
    T=lambda w,at,**k: s.targets.append({"when":w,"at":list(at),**k})
    T({"flags":["sp_free"],"no":["sp_met"]},(392,F+2)); T({"flags":["sp_fight","sp_hold"],"no":["sp_free"]},(375,F+3)); T({"flags":["sp_open"],"no":["sp_free"]},(320,F+2)); T({"flags":["sp_read"],"no":["sp_open"]},(288,F+2))
def maps(out,dump,world,sky):
    art(out,dump); s=town_map(); scene(s)
    s.out(out,dump,world,sky,"/parallax/surface/asteroidfield.parallax",40,((24,18,46),(110,60,90)),"/music/at-the-restaurant.ogg",ambient=.55,lights=None)
if __name__=="__main__": s=town_map(); s.sketch("/tmp/supper_sk.png",(0,80,W,160),3); s.walk()
