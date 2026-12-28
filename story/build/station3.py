"""试打小样 三号站货闸（第七章）：一间房、一台炮、一扇闸、两层路。只在独立分支里，不接任务，不改主线。
尺寸照 docs/art/07-gate/gate.webp（42×19 格），规则照 docs/story/controls.md。图都是占位图，成品由 Codex 画。"""
import json
from chap import *
from ms import *
from pix import *
from props import prop, SPACES
WORLD="sflstation"; W,H,Y,X0=500,240,96,226                  # Y 地面，X0 房间左墙内侧
A=lambda x:X0+x                                            # 图纸坐标 -> 地图坐标
FRAME=(A(28.6),Y,A(33),Y+5)                                # 炮弹落进这块地方，就算打在闸上
NEST=(26,34,9); BOX=(28.3,6.9); GUN=(13.5,12)              # 狙击台、锁箱中心、炮心
CORNER=lambda p,x,y,w,h,col: [p.line(q,col,5) for q in([(x,y+6),(x,y),(x+6,y)],[(x+w-6,y),(x+w,y),(x+w,y+6)],[(x+w,y+h-6),(x+w,y+h),(x+w-6,y+h)],[(x+6,y+h),(x,y+h),(x,y+h-6)])]
def slab(p,x,y,w,h,u):
    """闸板和废板共用的料子：横肋钢板，中间一个方框记号。打穿以后框里是个洞"""
    p.box(x,y,w,h,"steel",c=2,bevel=2)
    for q in range(y+6,y+h-5,9): p.box(x+3,q,w-6,6,"iron",c=1,bevel=1.5)
@prop("sflgdoor",5,17)
def _(p,u):
    if u: p.box(0,0,40,14,"steel",c=2,bevel=2); [p.box(x,2,8,8,"brass",c=1,bevel=1) for x in(4,16,28)]; return      # 升起后只剩顶上一截
    slab(p,2,0,36,136,u); [p.poly([(x,2),(x+5,2),(x+1,8),(x-4,8)],"brass",bevel=1) for x in(8,18,28)]
    p.box(4,103,32,28,"black",c=1,bevel=1); CORNER(p,6,105,27,23,"red"); p.glow([(6,105),(33,105)],"red",halo=False)       # 和废板上同形同高的记号
@prop("sflgplate",4,5,("background",))
def _(p,u):
    slab(p,1,3,30,37,u); p.box(4,8,24,28,"black",c=1,bevel=1)
    if u: p.poly([(7,12),(14,10),(24,13),(25,24),(22,33),(12,32),(6,25)],"black",bevel=1); p.glow([(7,12),(14,10),(24,13),(25,24),(22,33),(12,32),(6,25),(7,12)],"gold",halo=False)
    else: CORNER(p,6,10,20,23,"red"); p.glow([(6,10),(26,10)],"red",halo=False)
SPACES["sflgramp"]=[[x,0] for x in range(6)]      # 只占踏板那一行
@prop("sflgramp",6,12,("background",))
def _(p,u):
    """检修踏板：平时收在顶上，炮坏了就落到 4 格高"""
    y=88 if u else 4
    for x in(6,41): p.line([(x,0),(x,y)],"iron",5)
    p.box(0,y,48,8,"steel",c=1,bevel=2); [p.box(x,y+2,6,3,"brass",bevel=1) for x in(4,38)]; p.glow([(20,y+4),(28,y+4)],"cyan" if u else "red",halo=False)
@prop("sflgmark",5,1,("background",))
def _(p,u): p.box(0,5,40,3,"iron",bevel=1); [p.poly([(x,5),(x+4,5),(x+1,8),(x-3,8)],"brass",bevel=1) for x in range(4,40,8)]
def art(out,dump):
    """炮和锁箱是能挨打的怪物，炮管单独一层，跟着落点转"""
    import big, os; D=out+"/monsters/sfl/"; os.makedirs(D,exist_ok=True); snd=lambda **k:{a:[b] for a,b in k.items()}
    n=5; S=Image.new("RGBA",(56*n,56)); L=[]
    for i in range(n):          # idle, one, two, three, hot
        p=Pix(56,56); p.box(8,0,40,7,"steel",c=2,bevel=2); [p.box(x,6,5,16,"iron",bevel=1.5) for x in(12,39)]; p.ball(27.5,30,19,"iron"); p.ball(27.5,30,14,"steel"); p.ball(27.5,30,8,"black")
        [p.glow([(x,3),(x+5,3)],"red" if k<i else "blue",w=2,halo=False,on=k<i) for k,x in enumerate((15,25,35)) if k<i]
        if i: p.glow([(27,30),(29,30)],"red" if i<4 else "gold",w=1+i)
        q=p.im(); q.alpha_composite(p.lit()); S.paste(q,(i*56,0))
    p=Pix(40,16); p.box(0,3,30,10,"iron",c=2,bevel=2); p.box(26,1,12,14,"steel",c=2,bevel=2); p.line([(32,3),(32,13)],"red",5); barrel=p.im()
    names=["idle","one","two","three","hot"]
    big.beast(out,dump,"stationgun","三号站货闸炮",S,350,"stationgun.lua",frames=names,states={k:k for k in names},sounds=snd(tick="/sfx/interface/clickon_success.ogg",lock="/sfx/gun/laser_charge.ogg" if 0 else "/sfx/interface/clickon_error.ogg",fire="/sfx/gun/omnicannon_shot3.ogg"),col=[[-3,-3],[3,-3],[3,3],[-3,3]],cfg={"animationScripts":["/monsters/sfl/tagline.lua"],"boss":False})
    barrel.save(D+"stationbarrel.png"); f=D+"stationgun.animation"
    if not os.path.exists(f): return                          # 走路检查只要地图，不写文件
    a=json.load(open(f)); a["animatedParts"]["parts"]["barrel"]={"properties":{"image":"/monsters/sfl/stationbarrel.png","centered":True,"zLevel":1,"offset":[2.6,-.2],"transformationGroups":["aim","body"]}}; a["transformationGroups"]["aim"]={"interpolated":False}; dump(a,out,"/monsters/sfl/stationgun.animation")
    S=Image.new("RGBA",(72,24))             # sealed：炮还通着电，护板合着；whole：护板松开；crack：快坏了
    for i in(0,1,2):
        p=Pix(24,24); p.box(0,0,24,24,"steel",c=2,bevel=3); p.box(5,5,14,14,"black",c=1,bevel=1); p.glow([(9,11),(14,11),(14,13),(9,13)],"gold" if i==2 else "cyan",w=2) if i else [p.box(4,y,16,4,"iron",bevel=1.5) for y in(4,9,14)]; p.line([(3,3),(9,9),(6,15),(12,21)],"black",5) if i==2 else None
        q=p.im(); q.alpha_composite(p.lit()); S.paste(q,(i*24,0))
    big.beast(out,dump,"stationbox","闸锁",S,480,"stationbox.lua",frames=["sealed","whole","crack"],states={k:k for k in("sealed","whole","crack")},sounds=snd(hit="/sfx/objects/lunarbase_door_small_close.ogg" if 0 else "/sfx/interface/clickon_error.ogg"))
def texts():
    Reg.dialogs["gt_home"]=d("none",[{"node":"a"}],a=n("（撤离信标。）",o("返回晨星号",warp="InstanceWorld:sflmorningstar"),o("从头再打一遍。",send=["sfl_scene","sfl_event","restart"]),o("留下。")))
    note("gt_end","（货闸外面的站台。车还没来。牌子上写着：本站到此为止。）")
    link("sflmorningstar",WORLD,"ms_launch")
def room():
    s=Level(WORLD,"三号站",W,H,dict(APEXY),733); m=s.m; s.levels=[Y]; S=s.s; m.rect(0,0,W,H,S["mass"]); m.rect(0,0,W,H,S["mass"],"bg"); E=E_; plat=S["plat"]
    def air(x0,x1,h,bk): m.air(x0,Y,x1-x0,h,bk); m.rect(x0,Y-1,x1-x0,1,S["street"]); m.rect(x0-1,Y+h,x1-x0+2,2,S["shell"]); m.rect(x0,Y+h-1,x1-x0,1,S["trim2"],"bg"); m.rect(x0,Y,x1-x0,2,S["skirt"],"bg")
    air(X0-50,X0-4,12,S["back"]); air(X0-4,X0,7,S["rib"]); air(A(38),A(76),12,S["back"]); air(X0,A(38),17,S["back"])
    for x in(1,24): m.rect(A(x),Y+4,11,11,S["frame"],"bg"); m.rect(A(x)+1,Y+5,9,9,None,"bg")              # 两扇窗，看见外面的城
    m.rect(X0,Y+3,42,1,S["edge"],"bg"); m.rect(A(38),Y+3,38,1,S["edge"],"bg")
    # 两层落脚处：残台高 4，中台高 7，狙击台高 9。平台都能从下面穿上去，再往下穿
    m.rect(A(6),Y+3,6,1,plat); m.rect(A(10),Y+6,8,1,plat); m.rect(A(21),Y+6,5,1,plat); m.rect(A(NEST[0]),Y+8,7,1,plat)
    m.rect(A(1),Y,5,3,S["mass"]); m.rect(A(2),Y+3,3,2,S["mass"])                                         # 货箱
    m.start(X0-40,Y+1); s.log(X0-46,Y,"ark_home","gt_home","sflbeacon"); s.log(A(66),Y,"gt_end","gt_end","sflstele")
    put=lambda name,x,y,uid,**k: m.obj(int(x),y,name,"right",uniqueId=uid,sfl={"uid":uid,"interactive":False,**k})
    put("sflgdoor",A(33),Y,"gt_door",gate=True,doneFlag="gt_open"); put("sflgplate",A(21),Y,"gt_plate"); put("sflgmark",A(28),Y,"gt_mark"); put("sflgramp",A(15),Y+3,"gt_ramp",track="gt_gun",mat=[0])
    for x,y,k in[(x,Y+8,"cool") for x in(X0-42,X0-24,X0-10)]+[(A(x),Y+15,"cool") for x in(3,20,30)]+[(A(9),Y+9,"warm"),(A(24),Y+4,"warm"),(A(45),Y+8,"cool"),(A(62),Y+8,"cool")]: m.obj(int(x),y,"sfllight_"+k)
    s.block(X0,Y,42,17); return s
def scene(s):
    on=s.on; D=lambda t,**k:{"delay":t,**k}; no={"no":["gt_open"]}; hush={"group":"gun","order":"sfl_hush"}
    ALL=["gt_open","gt_gun","gt_shot"]
    on("start",{},{"when":no,"unflag":["gt_gun"]})
    # 走进房门才摆人；第一炮打废板，不瞄玩家
    on("in",{"enter":[X0-3,Y,A(37),Y+17],**no},{"spawn":"monster","type":"sflstationgun","group":"gun","at":[A(13),Y+12],"quiet":True},{"spawn":"monster","type":"sflstationbox","group":"box","at":[A(28),Y+6],"quiet":True},F("minis","nest",[A(30),Y+11],quiet=True),{"checkpoint":[X0-8,Y+1]},D(.6,group="gun",order="sfl_demo",arg=[A(23)-X0-13.5,2.6-12.5]),{"objective":"打开货闸"})
    on("pierced",{"after":["mark_plate",0]},{"send":["gt_plate","sfl_use"]},{"shake":[.4,.6]})
    # 三种开法，只算一次：先到的把 gt_open 亮起来，后面的条件就不成立了
    on("byshot",{"after":["mark_hit",0],**no},{"flag":"gt_open"},{"flag":"gt_shot"},{"send":["gt_door","sfl_open",True]},hush,{"shake":[1.2,1.6]},{"projectile":{"type":"sflburstbig","at":[A(35),Y+8]}},{"projectile":{"type":"sflburst","at":[A(30),Y+10]}},{"clear":["nest"]},{"objective":"穿过货闸"})
    on("bybox",{"dead":"box","after":["in",2],**no},{"flag":"gt_open"},{"send":["gt_door","sfl_open",True]},hush,{"shake":[.5,.7]},{"objective":"穿过货闸"})
    on("gunout",{"dead":"gun","after":["in",2],"no":["gt_gun"]},{"flag":"gt_gun"},{"group":"box","order":"sfl_unseal"},{"shake":[.6,.8]})
    on("out",{"enter":[A(40),Y,A(60),Y+10],"flags":["gt_open"]},{"clear":["nest"]},{"objective":"到站了"})
    on("restart",{"flags":["gt_never"]},{"unflag":ALL},{"clear":["gun","box","nest"]},{"send":["gt_door","sfl_reset"]},{"send":["gt_door","sfl_open",False]},{"send":["gt_plate","sfl_reset"]},{"move":[X0-38,Y+2]},{"checkpoint":[X0-40,Y+1]},D(1.5,rearm=["in","pierced","mark_*","byshot","bybox","gunout","out"]))
    s.targets.append({"when":{"flags":["gt_open"]},"at":[A(48),Y+2]}); s.targets.append({"when":no,"at":[A(30),Y+2]})
def maps(out,dump,world,sky):
    art(out,dump); s=room(); scene(s)
    s.out(out,dump,world,sky,"/parallax/surface/scorchedcity.parallax",150,((50,20,30),(170,60,50)),"/music/Six-Umbrellas-Metropolis.ogg",ambient=.6,lights=None,surface=100)
