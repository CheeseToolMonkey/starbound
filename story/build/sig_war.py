"""One-off pieces of the chapters: four for every place the war has touched."""
from sig_ark import *
# ---- c1 huie: sand, ribs, thirst
@sig("c1","ribs",18,11,text="不知道是谁的骨头。沙民说，是星球自己的。")
def _(p,u):
    p.limb([(4,84),(50,76),(100,78),(142,86)],[5,7,7,4],"bone",rings=5); 
    for i,x in enumerate(range(18,136,20)): h=62-abs(i-2)*9; p.limb([(x,80),(x-9,80-h*.6),(x+4,80-h),(x+16,80-h-4)],[4,3.6,2.8,1.4],"bone",base=4-i%2)
    p.poly([(0,87),(16,80),(48,84),(88,79),(124,83),(143,87)],"sand",bevel=1.5)
@sig("c1","still",8,10,n=5,light="fire",text="取水架。一整夜，三滴。排队的人有四十个。",cycle=1.6)
def _(p,u):
    [p.limb([(32+d*4,18),(32+d*26,79)],[2,2.6],"wood") for d in(-1,1)]; p.poly([(8,14),(56,14),(36,38),(28,38)],"cloth",bevel=2.5); p.line([(10,16),(32,36)],"cloth",5); p.line([(54,16),(32,36)],"cloth",1); p.poly([(22,58),(42,58),(46,70),(40,78),(24,78),(18,70)],"copper",bevel=3); p.box(20,55,24,5,"copper",bevel=1.5); m_sun(p,32,68,5,"gold","fire"); y=39+int(u*17); p.gem([(32,y),(34,y+3),(32,y+5),(30,y+3)],"cyan"); [p.box(x,72,8,8,"sand",c=2,bevel=1.5) for x in(4,52)]
@sig("c1","turret",13,9,light="red",text="赤环的旧炮塔。沙子把它埋了一半，另一半还在瞄准。")
def _(p,u):
    R_=lambda P_: rot(P_,-.24,(50,50)); p.poly(R_([(12,70),(20,40),(34,28),(66,28),(82,42),(88,70)]),"iron",bevel=4,grad=1); p.poly(R_([(24,40),(36,32),(62,32),(72,42)]),"red",bevel=2.5); [p.box(*R_([(76,y)])[0],26,6,"iron",c=1,bevel=2) for y in(36,46)]; p.glow(R_([(38,48),(52,48)]),"red"); [p.line(R_([(x,54),(x+3,66)]),"iron",1) for x in(30,44,60)]; p.poly([(0,71),(18,58),(40,62),(70,54),(103,66),(103,71)],"sand",bevel=2); p.limb([(26,30),(20,14),(28,6)],[1.4,1.2,1],"steel")
@sig("c1","thumper",6,10,n=4,light="fire",text="敲沙桩。它敲的不是沙子，是下面那位的耐心。",cycle=1)
def _(p,u):
    y=[0,-8,-14,-6][int(u*4)%4]; [p.limb([(24,50),(24+d*20,79)],[2.4,2.8],"iron") for d in(-1,1)]; p.box(18,10,12,54,"copper",c=2,bevel=2.5); [p.box(16,q,16,4,"iron",bevel=1.5) for q in(16,34,52)]; p.box(20,60+y,8,14,"steel",bevel=2); p.poly([(14,72+y),(33,72+y),(36,79+y),(11,79+y)],"iron",bevel=2); p.gem(ngon(24,8,5,8),"fire" if y else "red",rim="copper")
# ---- c2: the deck of sleepers
@sig("c2","pods",13,12,"floor",n=5,light="violet",text="四〇七号到四〇九号。中间那位在笑。",cycle=3)
def _(p,u):
    p.box(0,82,104,14,"iron",bevel=3)
    for i in range(3): x=2+i*34; p.poly([(x,84),(x,16),(x+8,4),(x+24,4),(x+31,16),(x+31,84)],"iron",bevel=3.5); p.poly([(x+5,78),(x+5,19),(x+10,10),(x+22,10),(x+26,19),(x+26,78)],"teal",bevel=2,base=2); p.ball(x+15.5,30,5,"night",sym=None); p.poly([(x+9,38),(x+22,38),(x+23,62),(x+18,76),(x+13,76),(x+8,62)],"night",bevel=2); p.line([(x+22,14),(x+12,36)],"ivory",4); p.glow([(x+6,88),(x+6+int(18*(.4+.3*s_(u,1,i*.3))),88)],"violet" if i==1 else "cyan")
    [p.gem([(x,y-h),(x+4,y-h*.5),(x+2,y),(x-2,y),(x-4,y-h*.5)],"violet",rim="night") for x,y,h in((34,84,30),(39,84,18),(70,84,22),(100,84,34),(94,84,16))]
@sig("c2","cluster",11,10,n=4,light="violet",text="忆砂在黑暗里长了四十年，长成了这个样子。靠近一点，能听见有人在说梦话。",cycle=2.6)
def _(p,u):
    p.poly([(4,79),(16,66),(40,60),(70,64),(84,79)],"night",bevel=3); [p.gem(rot([(x,72-h),(x+w,72-h*.6),(x+w*.6,74),(x-w*.6,74),(x-w,72-h*.6)],a,(x,74)),c,rim="violet") for x,h,w,a,c in((20,34,5,-.55,"violet"),(68,38,5,.5,"violet"),(32,52,7,-.22,"violet"),(56,50,6,.24,"pink"),(44,68,8,0,"violet"),(12,20,4,-.8,"pink"),(76,22,4,.8,"violet"))]; [p.glow([(44+30*c_(u,1,q),40+24*s_(u,1,q))],"violet",on=False) for q in(0,.3,.6)]
@sig("c2","shrine",7,10,n=5,light="gold",text="守夜人的灯。底下压着一本名册，每个名字后面都打了四十年的勾。",cycle=.9)
def _(p,u):
    p.box(4,68,48,12,"iron",bevel=2.5); p.box(12,52,32,17,"teal",c=2,bevel=2.5); p.box(16,14,4,38,"iron",bevel=1.5); p.box(36,14,4,38,"iron",bevel=1.5); p.poly([(10,16),(28,2),(45,16)],"teal",bevel=2.5); p.box(19,20,18,28,"night",c=3,bevel=2,base=2); flame(p,28,46,18,6,u,"red","gold"); [p.box(20+i*2,58-i*3,14,4,m,bevel=1) for i,m in enumerate(("cloth","ivory"))]; [p.glow([(x,74),(x+3,74)],"violet",halo=False) for x in(10,22,34,44)]
@sig("c2","breach",12,9,n=4,light="cyan",text="舱壁破口。补过七次，第七次用的是一张餐桌。",cycle=.5)
def _(p,u):
    p.box(0,0,96,72,"iron",bevel=3); p.poly([(26,18),(38,10),(52,16),(66,8),(76,26),(70,44),(78,56),(58,62),(44,56),(28,60),(20,42),(30,32)],"black",bevel=2,base=1); p.poly([(30,24),(66,20),(70,34),(32,40)],"wood",bevel=2.5); [p.rivets([(x,y)],"iron") for x,y in((34,28),(64,24),(66,31),(36,36))]; p.poly([(36,44),(62,40),(64,52),(38,56)],"teal",bevel=2); [p.limb([(x,20),(x+4,34),(x-2,50)],[1.4,1.4,1.2],m) for x,m in((24,"copper"),(74,"red"))]; k=int(u*4); k in(0,2) and p.glow([(72,48),(76+k*3,52),(74,58),(82,62)],"cyan"); [p.glow([(x,66),(x+5,66)],"violet",halo=False) for x in(8,42,80)]
# ---- c3 under the sea
@sig("c3","shell",11,8,n=5,light="cyan",text="贴近耳朵，能听见陆地的声音。",cycle=3)
def _(p,u):
    k=2*s_(u); p.poly([(6,50),(20,44),(68,44),(82,50),(70,63),(18,63)],"teal",bevel=3); p.poly([(44,46)]+[(44+40*math.cos(t),40-(34+k)*math.sin(t)) for t in np.linspace(3.2,-.06,13)],"flesh",bevel=3.5,base=4); [p.line([(44,45),(44+36*math.cos(t),40-(30+k)*math.sin(t))],"flesh",1) for t in np.arange(.4,2.9,.38)]; p.gem(ngon(44,46,7,14),"cyan",rim="ivory"); p.poly([(8,51),(24,56),(64,56),(80,51),(68,62),(20,62)],"flesh",bevel=2)
@sig("c3","jelly",5,10,"top",n=6,light="cyan",text="水母灯。它自己选择了这份工作。",cycle=2.6)
def _(p,u):
    y=6+3*s_(u); w=15+2*s_(u,1,.25); rope(p,[(20,0),(20,y)],"ivory"); [rope(p,[(20+d*w*.7,y+20),(20+d*w*.6+3*s_(u,1,abs(d)),y+36),(20+d*w*.8-3*s_(u,1,abs(d)),y+52+abs(d)*6)],"blue",5) for d in(-1,-.5,0,.5,1)]; p.poly([(20-w,y+22)]+[(20+w*math.cos(t),y+20-18*math.sin(t)) for t in np.linspace(3.14,0,10)]+[(20+w,y+22),(20+w*.6,y+19),(20+w*.3,y+23),(20,y+19),(20-w*.3,y+23),(20-w*.6,y+19)],"blue",bevel=2.5,base=4); p.gem(ngon(20,y+12,5,10),"cyan"); [p.glow([(20+d,y+18)],"cyan",halo=False) for d in(-10,10)]
@sig("c3","pillar",7,13,text="海水泡过的书。字迹没有化开，因为写它的人哭过一遍了。")
def _(p,u):
    p.poly([(4,103),(10,94),(46,94),(52,103)],"teal",bevel=2.5); r=np.random.default_rng(7); y=94
    while y>10: h=int(r.integers(5,8)); w=int(r.integers(26,40)); y-=h; x=28-w/2+r.integers(-3,4); p.box(x,y,w,h,["blue","teal","crimson","brass","violet"][int(r.integers(5))],bevel=1.8); p.line([(x+w-3,y+1),(x+w-3,y+h-2)],"ivory",5)
    [p.limb([(x,y0),(x+d*6,y0-9),(x+d*4,y0-18)],[1.8,1.5,1],"flesh",base=4) for x,y0,d in((10,92,-1),(46,70,1),(8,50,-1))]; m_shell(p,28,8,7,"ivory","cyan")
@sig("c3","bell",9,12,n=5,light="cyan",text="潜水钟。里面还挂着一件湿的雨衣。",cycle=2)
def _(p,u):
    [rope(p,[(36+d*3,0),(36+d*3,10)],"brass") for d in(-1,1)]; p.poly([(24,12),(47,12),(60,30),(66,74),(5,74),(11,30)],"brass",bevel=4,grad=1); p.ball(36,42,13,"iron"); p.ball(36,42,10,"blue"); p.gem(ngon(36,42,6,12),"cyan"); [p.rivets([(36+12*math.cos(t),42+12*math.sin(t))],"brass") for t in np.arange(0,6.2,.785)]; p.box(2,72,68,6,"brass",bevel=2); [p.box(x,78,6,14,"iron",bevel=1.5) for x in(8,57)]; p.box(4,90,64,5,"iron",bevel=1.5); [p.poly(ngon(20+i*14+2*s_(u,1,i*.3),90-((u+i*.31)%1)*12,1.8,6),"blue",bevel=1,base=6,line=False) for i in range(3)]
# ---- c4 the hunt
@sig("c4","feast",18,8,light="green",text="给客人准备的席位。椅子下面有绳子。")
def _(p,u):
    [p.limb([(x,60),(x+3,46),(x-2,36)],[4,3,4],"wood") for x in(14,72,128)]; p.box(0,30,144,8,"wood",bevel=2.5); p.poly([(6,30),(138,30),(134,42),(120,38),(104,44),(86,38),(70,44),(52,38),(34,44),(18,38)],"flesh",bevel=2); p.limb([(46,28),(62,18),(84,18),(98,28)],[4,7,7,4],"cloth",base=4); [p.limb([(x,20),(x+d*4,10),(x+d*2,2)],[2,1.8,1.2],"bone") for x,d in((62,-1),(72,1),(82,1))]; [m_skull(p,x,22,7,"bone","green") for x in(20,122)]; [p.poly([(x-7,30),(x-8,25),(x+8,25),(x+7,30)],"wood",bevel=1.5) for x in(36,108)]; [p.ball(x+q,24,2.6,m) for x,m in((36,"red"),(108,"violet")) for q in(-3,1,4)]; [flame(p,x,14,8,3,.2) or p.box(x-1,14,3,16,"bone",bevel=1) for x in(8,136)]
@sig("c4","pitcher",9,13,n=6,light="green",text="捕虫草。它对虫子不感兴趣。",cycle=2.4)
def _(p,u):
    k=3*s_(u); p.limb([(36,103),(24,96),(22,82)],[4,4,3.6],"moss"); p.poly([(18,50),(54,50),(60,74),(52,96),(36,102),(22,96),(12,74)],"moss",bevel=4); [p.line([(x,54),(x-2+(x-36)*.2,92)],"flesh",4) for x in(24,36,48)]; p.poly([(12,48),(22,42),(52,42),(60,48),(52,55),(20,55)],"flesh",bevel=2.5); p.poly([(20,48),(28,45),(46,45),(53,48),(46,51),(27,51)],"black",bevel=1); p.gem([(26,49),(47,49),(42,51),(31,51)],"green"); p.poly([(18,42+k*.3),(8,24+k),(24,6+k),(48,4+k),(62,20+k),(54,38+k*.3)],"leaf",bevel=3.5,split=1); [p.poly([(x,40+k*.4),(x+4,40+k*.4),(x+2,47+k*.4)],"bone",bevel=1) for x in range(20,52,7)]; [p.limb([(36+d*20,90),(36+d*32,80),(36+d*30,66)],[2.4,2,1.2],"moss") for d in(-1,1)]
@sig("c4","cage",6,11,"top",n=5,light="green",text="里面是空的。门是从里面打开的。",cycle=3.2)
def _(p,u):
    a=.12*s_(u); R_=lambda P_: rot(P_,a,(24,0)); p.limb(R_([(24,0),(22,14),(24,28)]),[1.8,1.6,1.8],"moss"); p.poly(R_([(8,36),(18,28),(30,28),(40,36)]),"wood",bevel=2); [p.limb(R_([(24+d*.9,34),(24+d*1.2,54),(24+d*.8,72)]),[1.6,1.6,1.6],"wood") for d in(-18,-9,0,9,18)]; p.limb(R_([(4,52),(24,55),(44,52)]),[1.8,1.8,1.8],"wood"); p.poly(R_([(8,70),(40,70),(34,78),(14,78)]),"wood",bevel=2); p.glow(R_([(20,66),(20,67)]),"green",on=False); p.glow(R_([(28,66),(28,67)]),"green",on=False); p.poly(R_([(40,72),(43,79),(40,86),(37,79)]),"leaf",bevel=1.5)
@sig("c4","menu",9,9,text="今日菜单。第三行被划掉了，写着“他很有礼貌，下次吧”。")
def _(p,u):
    [p.limb([(x,71),(x+1,30),(x-1,4)],[3,2.6,2.6],"wood",rings=8) for x in(8,63)]; p.poly([(2,10),(69,8),(70,50),(1,52)],"wood",bevel=3); p.poly([(7,15),(64,13),(65,46),(6,48)],"bone",bevel=1.5,base=4); m_skull(p,16,24,6,"bone","green"); r=np.random.default_rng(3); [p.line([(27,y),(27+int(r.integers(18,34)),y)],"crimson",3) for y in(19,25,31,37,43)]; p.line([(26,31),(60,30)],"night",1); p.line([(26,32),(60,31)],"night",1); m_leaf(p,16,39,6,"leaf","green"); [p.poly([(x,8),(x-7,2),(x+2,-1),(x+8,5)],"leaf",bevel=1.5) for x in(10,58)]
# ---- c5 the kingdom on strings
@sig("c5","knight",6,12,"top",n=6,light="violet",text="第一千具盔甲。线断了，它自己接上的。",cycle=2.8)
def _(p,u):
    a=.1*s_(u); R_=lambda P_: rot(P_,a,(24,0)); [rope(p,R_([(x0,0),(x1,y)]),"violet",6) for x0,x1,y in((10,7,50),(24,24,34),(38,41,50))]; p.box(6,0,36,4,"wood",bevel=1.5); p.poly(R_([(18,34),(30,34),(32,46),(24,50),(16,46)]),"steel",bevel=2.5); p.glow(R_([(20,42),(28,42)]),"gold"); p.poly(R_([(24,35),(20,26),(26,22),(32,28)]),"crimson",bevel=1.5); p.poly(R_([(14,50),(34,50),(36,60),(30,72),(18,72),(12,60)]),"steel",bevel=2.5); p.poly(R_([(20,52),(28,52),(28,70),(20,70)]),"crimson",bevel=1.2); q=3*s_(u,1,.2); [p.limb(R_([(24+d*12,52),(24+d*17,50-q*d),(24+d*17,60+q*d)]),[2.6,2.4,2.2],"steel") for d in(-1,1)]; [p.limb(R_([(24+d*4,72),(24+d*5+q*d,82),(24+d*4,93)]),[2.8,2.5,2.8],"steel") for d in(-1,1)]
@sig("c5","oven",11,11,n=5,light="fire",text="面包师的炉子。每天烤一千个，最后一天多烤了一个。",cycle=.8)
def _(p,u):
    p.poly([(2,87),(2,40),(16,18),(70,18),(85,40),(85,87)],"stone",bevel=4); p.box(32,0,22,22,"stone",bevel=2.5); p.box(28,0,30,6,"crimson",bevel=2); p.poly([(18,74),(18,48),(28,36),(59,36),(69,48),(69,74)],"black",bevel=3,base=2); flame(p,34,73,18,8,u); flame(p,52,73,22,9,(u+.5)%1); p.box(12,74,64,6,"iron",bevel=2); [p.poly([(x,74),(x+1,69),(x+6,67),(x+11,70),(x+11,74)],"copper",bevel=1.5) for x in(22,38,54)]; m_puppet(p,43,28,6,"gold","gold"); [p.line([(x,y),(x+7,y)],"stone",1) for x,y in((6,54),(8,66),(72,56),(74,68),(20,28),(60,26))]
@sig("c5","throne",11,14,light="gold",text="王座。扶手被握出了两个凹痕，坐垫却是新的。")
def _(p,u):
    p.box(0,98,88,14,"stone",bevel=3); p.box(8,88,72,11,"crimson",bevel=2.5); p.poly([(18,90),(16,34),(28,14),(43,4),(59,14),(71,34),(69,90)],"stone",bevel=4); p.poly([(26,72),(25,38),(34,24),(43,18),(53,24),(62,38),(61,72)],"crimson",bevel=2.5); [p.gem([(x,y-6),(x+4,y),(x,y+6),(x-4,y)],"gold",rim="gold") for x,y in((16,30),(71,30),(43.5,6))]; m_puppet(p,43,42,10,"gold","gold"); p.box(22,70,43,9,"crimson",c=2,bevel=2.5); [p.box(x,60,10,30,"stone",c=2,bevel=2.5) for x in(12,66)]; [p.ball(x,60,5,"gold") for x in(16.5,70.5)]; p.line([(9,90),(78,90)],"gold",5)
@sig("c5","catapult",14,10,text="投石车。昨天它投的是真的石头。今天也是。明天也是。")
def _(p,u):
    [(p.ball(x,66,12,"wood"),p.ball(x,66,8,"wood",ry=8),[p.line([(x-9*math.cos(t),66-9*math.sin(t)),(x+9*math.cos(t),66+9*math.sin(t))],"wood",1) for t in(0,.78,1.57,2.35)],p.ball(x,66,3,"iron")) for x in(24,86)]; p.box(8,52,94,8,"wood",bevel=2.5); [p.limb([(x,54),(56,20)],[3,2.6],"wood") for x in(38,74)]; p.limb([(98,58),(56,26),(18,4)],[3.4,3,2.4],"wood"); p.poly([(4,2),(26,2),(22,12),(10,13)],"iron",bevel=2); p.ball(15,1,7,"stone"); p.ball(56,24,4.5,"iron"); [rope(p,[(56,28),(x,52)],"sand") for x in(48,64)]; p.poly([(100,40),(108,34),(108,60),(100,60)],"crimson",bevel=2)
# ---- c6 the mountain of letters
@sig("c6","letters",13,8,text="寄给神的信。最下面那一封，邮票比这座庙还老。")
def _(p,u):
    r=np.random.default_rng(6)
    for i in range(46): t=r.uniform(0,1); x=52+r.normal(0,1)*24*(1-t*.7); y=60-t*46; q=[(x-8,y-5),(x+8,y-5),(x+8,y+5),(x-8,y+5)]; a=r.uniform(-.7,.7); p.poly(rot(q,a,(x,y)),["ivory","sand","bone"][i%3],bevel=1.3,base=4); p.line(rot([(x-7,y-4),(x,y+1),(x+7,y-4)],a,(x,y)),"bone",2); i%4==0 and p.gem(ngon(x,y+1,2,6),"red")
@sig("c6","kite",10,9,"wall",n=6,text="孩子的风筝。上面写着：请回信，很急。",cycle=2.4)
def _(p,u):
    a=.12*s_(u); R_=lambda P_: rot(P_,a,(44,26)); p.poly(R_([(44,0),(74,24),(44,56),(14,24)]),"blue",bevel=2.5); p.poly(R_([(44,0),(74,24),(44,24)]),"ivory",bevel=1.5); p.poly(R_([(14,24),(44,24),(44,56)]),"red",bevel=1.5); p.line(R_([(44,1),(44,55)]),"wood",5); p.line(R_([(15,24),(73,24)]),"wood",5); q=R_([(44,56)])[0]; T=[q,(q[0]-8+4*s_(u,1,.1),q[1]+8),(q[0]-18,q[1]+4+4*s_(u,1,.3)),(6,70)]; rope(p,T,"ivory"); [p.poly([(x-4,y-3),(x,y),(x-4,y+3),(x+4,y+3),(x,y),(x+4,y-3)],m,bevel=1) for (x,y),m in zip(T[1:3],("gold","red"))]
@sig("c6","disk",13,14,n=5,light="gold",text="日轮。翼族修了三百年，只为了让它看起来像在下面看它的人。",cycle=3)
def _(p,u):
    p.poly([(24,111),(34,92),(69,92),(79,111)],"sand",bevel=3); [p.poly(rot([(46,14),(52,2+2*s_(u,1,i%2*.5)),(58,14)],i*.5236,(52,46)),"gold",bevel=1.8,split=1) for i in range(12)]; p.ball(52,46,34,"sand"); p.ball(52,46,27,"gold"); [p.line([(52+27*math.cos(t),46+27*math.sin(t)),(52+33*math.cos(t),46+33*math.sin(t))],"sand",1) for t in np.arange(0,6.2,.3927)]; [p.gem([(52+d*11-6,42),(52+d*11,38),(52+d*11+6,42),(52+d*11,46)],"white" if u<.85 else "gold",rim="gold") for d in(-1,1)]; p.poly([(52,44),(56,56),(48,56)],"gold",bevel=1.5); p.line([(43,62),(61,62)],"gold",1); p.line([(44,63),(60,63)],"gold",5)
@sig("c6","winged",13,14,text="断翼的神像。右边那只翅膀是后来的人砍下来的，用来修桥。")
def _(p,u):
    p.box(28,96,48,16,"stone",bevel=3); [p.poly(rot([(48,52),(40,50-L_),(47,44-L_),(54,50)],a,(50,54)),"stone",bevel=2.5,split=1,base=4) for a,L_ in((-1.75,20),(-1.45,32),(-1.12,40),(-.78,44),(-.42,42))]; [p.poly(rot([(54,52),(51,50-L_),(58,46-L_),(61,50)],a,(56,54)),"stone",bevel=2.5,split=1) for a,L_ in((1.5,6),(.95,9),(.5,5))]; p.poly([(44,46),(62,46),(68,96),(36,96)],"stone",bevel=3.5,grad=1); [p.line([(x,60),(x+(x-53)*.3,94)],"stone",1) for x in(46,53,60)]; p.poly([(46,30),(53,24),(60,30),(60,42),(53,48),(46,42)],"stone",bevel=2.5); p.poly([(52,36),(62,40),(53,43)],"gold",bevel=1.5); p.glow([(50,34)],"white",halo=False); [p.limb([(53+d*8,52),(53+d*12,66),(53+d*2,72)],[3,2.8,2.6],"stone") for d in(-1,1)]; p.poly([(46,66),(60,66),(60,76),(46,76)],"ivory",bevel=1.5); p.line([(47,67),(53,72),(59,67)],"ivory",2)
# ---- c7 the city that smiles
@sig("c7","smile",18,11,n=5,light="red",text="微笑是市民的义务。请站直，它在数你的牙齿。",cycle=4)
def _(p,u):
    [p.box(x,60,8,28,"steel",bevel=2) for x in(20,115)]; p.box(0,0,144,64,"iron",c=5,bevel=4); p.box(6,6,132,52,"crimson",bevel=1,base=2,flat=True); k=int(u*5); [(p.poly([(72+d*30-14,24),(72+d*30-6,15),(72+d*30+6,15),(72+d*30+14,24),(72+d*30+6,29),(72+d*30-6,29)],"ivory",bevel=1.5,base=5),p.gem(ngon(72+d*30+(-4 if k==1 else 4 if k==3 else 0),22,5.5,10),"red",rim="night")) for d in(-1,1)]; p.poly([(34,36),(110,36),(100,50),(84,55),(60,55),(44,50)],"night",bevel=1.5); [p.box(40+i*8,37,8,7+(4-abs(i-3.5))*1.4,"ivory",bevel=1.3,base=5) for i in range(8)]; [p.glow([(8,8+i*5+k),(136,8+i*5+k)],"red",halo=False) if i==k*2 else None for i in range(10)]; [p.rivets([(x,3)],"iron") for x in range(8,140,16)]
@sig("c7","eyes",6,13,n=6,light="red",text="六只眼睛。其中一只是假的，这样你就不知道哪一只最不真。",cycle=3)
def _(p,u):
    p.box(21,14,6,86,"steel",bevel=2); p.box(12,96,24,8,"steel",bevel=2); 
    for i,(y,d) in enumerate(((10,0),(26,-1),(26,1),(46,-1),(46,1),(66,1))): x=24+d*13; t=2.4*s_(u,1,i*.17); d and p.box(min(24,x),y-1,abs(x-24),3,"steel",bevel=1); p.ball(x,y,8 if d==0 else 7,"iron"); p.ball(x+t*.6,y,5,"ivory"); p.gem(ngon(x+t,y,2.6,8),"red")
    p.box(15,78,18,12,"red",bevel=2); p.glow([(18,84),(30,84)],"white",halo=False)
@sig("c7","press",11,8,light="fire",text="地下报纸的印刷机。油墨是用鞋油做的，标题是用胆子做的。")
def _(p,u):
    p.box(4,50,80,14,"iron",bevel=3); [p.box(x,8,8,44,"iron",bevel=2.5) for x in(10,68)]; p.box(6,2,74,9,"copper",c=2,bevel=2.5); [(p.ball(43,y,r,"steel"),p.ball(43,y,3,"copper")) for y,r in((20,9),(37,8))]; p.poly([(14,29),(43,27),(74,30),(74,33),(43,30),(14,32)],"ivory",bevel=1,base=5); p.poly([(72,28),(87,38),(87,60),(80,60),(80,40)],"ivory",bevel=1.5); [p.line([(82,y),(85,y+1)],"night",2) for y in range(42,58,3)]; p.limb([(14,16),(4,22),(3,34)],[1.8,1.8,2.4],"copper"); [p.box(22+i*13,55,10,5,"ivory",bevel=1) for i in range(4)]; p.glow([(24,6),(62,6)],"red")
@sig("c7","subject",7,10,n=6,light="green",text="十九层，三号样本。标签上写着“自愿”，字迹有五种。",cycle=2.6)
def _(p,u):
    p.box(2,66,52,14,"steel",bevel=3); p.box(2,0,52,11,"steel",c=3,bevel=3); p.box(6,10,44,58,"moss",bevel=2,base=2,flat=True); y=2*s_(u); p.poly([(20,30+y),(35,30+y),(38,46+y),(33,58+y),(22,58+y),(17,46+y)],"night",bevel=2); p.ball(28,24+y,7,"night"); [p.limb([(28+d*8,32+y),(28+d*14,42+y),(28+d*11,50+y)],[2.4,2.2,2],"night") for d in(-1,1)]; rope(p,[(28,18+y),(24,14),(28,10)],"copper"); [p.poly(ngon(12+(i*11)%34,64-((u+i*.19)%1)*50,1.6,6),"leaf",bevel=1,base=6,line=False) for i in range(5)]; p.line([(12,14),(12,60)],"ivory",5); [p.box(x,10,3,58,"steel",bevel=1) for x in(4,49)]; p.box(16,69,24,8,"ivory",bevel=1.5); p.line([(19,72),(36,72)],"red",3); p.glow([(44,72),(47,72)],"green" if u<.5 else "red",halo=False)
# ---- c8 the station of balance
@sig("c8","scales",16,14,n=6,light="blue",text="天平。每天早上校准一次，用的是同一根羽毛。",cycle=4)
def _(p,u):
    a=.09*s_(u); p.poly([(40,111),(48,98),(79,98),(87,111)],"night",bevel=3); p.poly([(58,98),(61,20),(66,20),(69,98)],"ivory",bevel=2.5,split=1); L_=rot([(10,24)],a,(64,22))[0]; Q_=rot([(117,24)],a,(64,22))[0]; p.poly(rot([(8,24),(40,20),(64,14),(88,20),(119,24),(88,25),(64,24),(40,25)],a,(64,22)),"ivory",bevel=2); p.ball(64,20,7,"violet"); p.gem(ngon(64,20,4,10),"blue",rim="ivory")
    for (x,y),k in((L_,0),(Q_,1)):
        [rope(p,[(x,y),(x+d*17+(3 if k==0 else -3),y+38)],"ivory",5) for d in(-1,1)]; x+=3 if k==0 else -3; p.poly([(x-20,y+38),(x+20,y+38),(x+12,y+47),(x-12,y+47)],"ivory",bevel=2.5); [m_star(p,x+q,y+32,5,"gold","gold") for q in(-9,3,11)] if k else p.poly(rot([(x-12,y+36),(x,y+28),(x+14,y+34),(x,y+38)],0,(x,y)),"blue",bevel=2,base=5,split=1)
@sig("c8","treaty",16,8,light="blue",text="条约。一共四十页，三十九页在说明第一页不算数。")
def _(p,u):
    [p.poly([(x,63),(x+6,40),(x+12,40),(x+18,63)],"night",bevel=2.5) for x in(16,92)]; p.poly([(2,34),(125,34),(118,43),(9,43)],"night",bevel=2.5); p.box(0,29,128,7,"ivory",c=2,bevel=2.5); p.poly([(40,29),(44,22),(84,22),(88,29)],"ivory",bevel=1.5,base=5); [p.line([(46,y),(80,y)],"night",3) for y in(24,26)]; [(p.box(x,20,5,9,"violet",c=1,bevel=1.5),p.line([(x+2,20),(x+7,6)],"ivory",6,on=False)) for x in(28,98)]; [p.gem(ngon(x,27,3,8),c,rim="night") for x,c in((92,"red"),(36,"gold"))]; [p.poly([(x,29),(x-5,14),(x+7,14),(x+4,29)],m,bevel=1.5) for x,m in((10,"red"),(116,"teal"))]
@sig("c8","seats",20,11,light="blue",text="四把椅子，四个高度。量过以后又全部锯成一样高，然后有人垫了书。")
def _(p,u):
    p.box(0,80,160,8,"night",bevel=2.5)
    for i,(m,a,g,f) in enumerate((("stone","gold","gold",m_puppet),("sand","blue","white",m_feather),("steel","copper","red",m_smile),("teal","ivory","cyan",m_shell))): x=4+i*39; p.poly([(x+4,80),(x+3,22),(x+17,4),(x+31,22),(x+30,80)],m,bevel=3.5); p.poly([(x+9,54),(x+9,26),(x+17,15),(x+25,26),(x+25,54)],a,bevel=2); f(p,x+17,32,6,m,g); p.box(x+2,54,31,8,a,c=2,bevel=2.5); [p.box(q,44,6,36,m,bevel=2) for q in(x,x+29)]; [p.gem(ngon(q+3,43,2.6,8),g,rim=m) for q in(x,x+29)]
    [p.box(136+i,78-i*3,18-i*2,3,k,bevel=1) for i,k in enumerate(("red","blue","brass"))]
@sig("c8","dove",9,9,n=6,light="violet",text="和平之门的模型。灯一直在闪，因为没有人签维修单。",cycle=3)
def _(p,u):
    p.poly([(14,71),(22,60),(49,60),(57,71)],"night",bevel=2.5); p.ball(35.5,32,30,"ivory"); p.cut(ngon(35,31.5,22,34)); [p.gem(ngon(35+26*math.cos(t),31.5+26*math.sin(t),2.6,8),"blue" if (i+int(u*6))%3 else "violet",rim="night") for i,t in enumerate(np.arange(0,6.2,.5236))]; y=32+3*s_(u); f=8*s_(u,2); p.poly([(20,y),(34,y-4),(48,y-2),(56,y-6),(50,y+3),(36,y+6)],"ivory",bevel=2,base=5); p.poly([(32,y-2),(26,y-10-f*.5),(40,y-12-f),(43,y-2)],"ivory",bevel=1.5,base=4)
# ---- c9 the foundry that beats
@sig("c9","pump",13,14,n=6,light="fire",text="副心。主心跳一下，它跳三下，因为紧张。",cycle=1)
def _(p,u):
    k=1+.08*max(0,s_(u))+.05*max(0,s_(u,2)); C_=lambda P_: [(52+(x-52)*k,58+(y-58)*k) for x,y in P_]; p.box(6,98,92,14,"iron",bevel=3); [p.limb(L_,[5,5,5],m,rings=7) for L_,m in(([(38,34),(24,20),(20,-2)],"copper"),([(60,30),(66,14),(62,-2)],"red"),([(74,40),(92,36),(96,98)],"copper"),([(30,66),(12,72),(12,98)],"copper"))]; p.poly(C_([(52,96),(26,70),(20,48),(30,32),(44,30),(52,38),(62,28),(78,32),(86,48),(78,70)]),"red",bevel=5); p.poly(C_([(52,82),(36,64),(34,50),(44,42),(52,50),(62,42),(72,50),(68,64)]),"black",bevel=2); p.gem(C_([(52,76),(40,62),(39,52),(45,47),(52,55),(61,47),(67,52),(65,62)]),"fire"); [p.line(C_([(x,42),(x,80)]),"iron",5) for x in(45,59)]; p.line(C_([(34,60),(70,60)]),"iron",5)
@sig("c9","arm",13,13,n=6,light="fire",text="焊接臂。它给每一艘船都焊了一个别人找不到的签名。",cycle=1.2)
def _(p,u):
    a=.18*s_(u); p.poly([(8,103),(14,84),(46,84),(52,103)],"iron",bevel=3); p.ball(30,82,9,"copper"); E_=rot([(44,34)],a,(30,82))[0]; p.limb([(30,82),E_],[6,5],"red"); p.ball(*E_,7,"copper"); H_=(E_[0]+34,E_[1]+20+6*s_(u,1,.2)); p.limb([E_,H_],[4.6,3.6],"copper"); p.ball(*H_,4.6,"iron"); p.poly([(H_[0]-3,H_[1]+3),(H_[0]+4,H_[1]+3),(H_[0]+1,H_[1]+17)],"steel",bevel=1.5); T_=(H_[0]+1,H_[1]+18); int(u*6)%2==0 and ([p.glow([T_,(T_[0]+d*8,T_[1]+4-abs(d)*5)],"fire",on=False,halo=False) for d in(-1.2,-.5,.5,1.2)],p.gem(ngon(*T_,3,8),"white")); p.box(62,86,40,8,"steel",bevel=2.5); p.glow([(70,87),(90,87)],"fire"); [p.box(x,94,6,10,"iron",bevel=1.5) for x in(66,92)]
@sig("c9","hull",19,12,light="fire",text="还没有名字的船。工人们管它叫“下一艘”。")
def _(p,u):
    p.box(0,86,152,10,"iron",bevel=3); [p.box(x,20,6,68,"iron",bevel=2) for x in(4,142)]; p.box(0,14,152,7,"copper",bevel=2); p.limb([(8,56),(76,62),(144,54)],[4,5,4],"copper"); [p.limb([(x,60),(x-3,40+abs(x-76)*.1),(x+3,24+abs(x-76)*.14)],[3,2.6,2],"steel",base=4) for x in range(22,138,14)]; [p.limb([(x,62),(x-2,74),(x+4,82-abs(x-76)*.12)],[3,2.6,2],"steel") for x in range(22,138,14)]; p.poly([(14,48),(62,36),(62,60),(14,58)],"red",bevel=3); p.poly([(60,36),(90,36),(90,46),(60,46)],"iron",bevel=2); m_heart(p,38,49,7,"iron","fire"); [rope(p,[(x,21),(x,34)],"steel") for x in(50,100)]; p.glow([(92,46),(92,60)],"fire")
@sig("c9","helmets",15,6,n=6,light="fire",text="头盔一顶接一顶走过去，在等各自的头。",cycle=1)
def _(p,u):
    [p.box(x,34,6,14,"iron",bevel=2) for x in(8,57,106)]; p.box(0,28,120,8,"copper",c=3,bevel=2.5); [p.ball(6+i*15.4,32,3,"iron") for i in range(8)]
    for i in range(5): x=(i*26+u*26)%130-10; p.poly([(x,28),(x,16),(x+5,9),(x+13,9),(x+18,16),(x+18,28)],"red" if i%2 else "iron",bevel=2.5); p.poly([(x+4,17),(x+14,17),(x+13,22),(x+5,22)],"black",bevel=1); p.glow([(x+6,19),(x+12,19)],"fire",halo=False); p.poly([(x+8,9),(x+9,3),(x+11,9)],"copper",bevel=1)
# ---- c10 the ring of tombs
@sig("c10","slab",9,12,light="cyan",text="碑文：他会在这里停下来，读完这一行。")
def _(p,u):
    p.box(0,84,72,12,"prec",bevel=3); p.poly([(8,86),(8,22),(20,6),(36,0),(51,6),(63,22),(63,86)],"prec",bevel=4,grad=1); p.poly([(16,80),(16,28),(26,16),(36,12),(46,16),(55,28),(55,80)],"night",bevel=2.5); m_dial(p,36,30,9,"ivory","cyan"); r=np.random.default_rng(9); [p.glow([(36-w,y),(36+w,y)],"cyan",halo=False) for y,w in((46,12),(51,9),(56,14),(61,7),(66,11))]; [(p.line([(x,84),(x+d*3,74)],"moss",5,on=False),p.ball(x+d*3,73,3,m)) for x,d,m in((8,-1,"ivory"),(14,1,"red"),(60,-1,"ivory"),(66,1,"violet"))]
@sig("c10","hourglass",9,14,n=6,light="cyan",text="沙子往上走。不要替它着急。",cycle=2)
def _(p,u):
    p.box(4,0,64,9,"prec",c=2,bevel=3); p.box(4,102,64,10,"prec",c=2,bevel=3); [p.limb([(36+d*28,9),(36+d*24,56),(36+d*28,102)],[2.8,2.2,2.8],"ivory") for d in(-1,1)]; p.poly([(16,10),(55,10),(52,32),(38,54),(38,58),(52,80),(55,101),(16,101),(19,80),(33,58),(33,54),(19,32)],"night",bevel=2.5); p.gem([(20,12),(51,12),(49,24),(36,32),(22,24)],"cyan"); p.gem([(18,99),(53,99),(46,90),(36,84),(26,90)],"cyan"); [p.glow([(36,80-((u+i/6)%1)*46)],"cyan",halo=False) for i in range(6)]; p.line([(22,16),(24,34)],"ivory",5)
@sig("c10","dial",15,15,"wall",n=8,light="cyan",text="断掉的表盘。缺的那一块，是今天。",cycle=8)
def _(p,u):
    p.ball(59.5,59.5,57,"prec"); p.ball(59.5,59.5,49,"night"); p.cut([(59,59),(104,18),(124,40),(124,70),(108,72)]); [p.poly(rot([(57,14),(62,14),(62,24),(57,24)],i*.5236,(59.5,59.5)),"ivory",bevel=1.5) for i in range(12) if i not in(2,3)]; a=u*2*math.pi; [p.line([(59.5+r*math.cos(t),59.5+r*math.sin(t)) for t in np.linspace(.35,5.6,40)],"prec",5) for r in(22,38)]; p.poly(rot([(57,60),(59.5,24),(62,60),(59.5,68)],-a,(59.5,59.5)),"ivory",bevel=1.5,split=1); p.poly(rot([(58,60),(59.5,36),(61,60)],-a*2+1,(59.5,59.5)),"brass",bevel=1.2); p.gem(ngon(59.5,59.5,6,12),"cyan",rim="ivory"); [p.poly([(x,y),(x+7,y-3),(x+9,y+5),(x+2,y+8)],"prec",bevel=1.8) for x,y in((104,34),(110,52),(98,24))]
@sig("c10","mourner",9,13,light="cyan",text="送葬者。它哭的是一个还没有出生的人。")
def _(p,u):
    p.box(8,92,56,12,"prec",bevel=3); p.poly([(36,8),(48,16),(52,36),(60,92),(12,92),(20,36),(24,16)],"prec",bevel=4,grad=1); p.poly([(36,14),(44,20),(45,32),(36,40),(27,32),(28,20)],"night",bevel=2); [p.glow([(36+d*4,26),(36+d*4,33)],"cyan") for d in(-1,1)]; [p.limb([(36+d*16,46),(36+d*18,58),(36+d*3,60)],[4.6,4.6,3],"prec",base=4) for d in(-1,1)]; p.gem([(36,54),(41,60),(36,68),(31,60)],"cyan",rim="ivory"); [p.line([(36+d,70),(36+d*2.2,90)],"prec",1) for d in(-8,-3,3,8)]
# ---- c11 the night of ten thousand ships
@sig("c11","flak",15,11,light="red",text="四联装高射炮。炮身上画着四只鸭子，已经划掉三只。")
def _(p,u):
    p.poly([(16,87),(28,70),(78,70),(92,87)],"moss",bevel=3); p.ball(54,64,14,"iron"); p.poly([(34,72),(36,40),(52,32),(70,40),(72,72)],"moss",bevel=3.5); [(p.limb([(58,56-i*8),(92,30-i*8),(116,12-i*8)],[3.2,2.6,2.2],"iron"),p.box(110,6-i*8,9,8,"iron",c=1,bevel=1.5)) for i in(1,0)]; p.box(38,46,22,14,"moss",bevel=2); m_spear(p,49,53,6,"brass","red"); [p.box(18-i*3,56+i*7,16,6,"brass",c=2,bevel=1.5) for i in range(3)]; p.poly([(20,34),(34,34),(34,66),(20,58)],"iron",bevel=2.5); p.glow([(24,42),(30,42)],"red"); [p.poly([(x,80),(x+4,77),(x+7,80),(x+4,83)],"ivory",bevel=1) for x in(38,50,62)]
@sig("c11","barricade",15,7,text="沙袋、铁轨、一张床垫。今天晚上，这就是边境。")
def _(p,u):
    [p.limb([(x-12,54),(x+12,8)],[3,3],"iron") or p.limb([(x+12,54),(x-12,8)],[3,3],"iron") for x in(20,100)]; r=np.random.default_rng(2)
    for j in range(4):
        for i in range(8-j): x=10+j*6+i*13; y=48-j*9; p.poly([(x-7,y+6),(x-8,y+1),(x-5,y-3),(x+5,y-3),(x+8,y+1),(x+7,y+6)],["sand","moss","sand"][int(r.integers(3))],bevel=2)
    p.line([(74,20),(74,0)],"wood",5,on=False); p.line([(75,20),(75,0)],"wood",3,on=False); p.poly([(76,0),(96,3),(88,8),(96,13),(76,13)],"red",bevel=1.5)
@sig("c11","wreck",19,10,n=4,light="fire",text="一小块驱逐舰。大的那块掉在山后面。",cycle=.8)
def _(p,u):
    p.poly([(6,79),(14,40),(38,22),(70,30),(92,14),(124,26),(146,60),(150,79)],"iron",bevel=4,grad=1); p.poly([(44,40),(80,40),(96,28),(118,36),(128,60),(60,62)],"black",bevel=2.5); [p.line([(50+i*13,40),(56+i*13,61)],"iron",4) for i in range(6)]; p.poly([(16,46),(36,30),(40,48),(22,62)],"red",bevel=2.5); [p.limb([(x,30),(x+4,16),(x-3,8)],[1.6,1.4,1],"copper") for x in(76,104)]; flame(p,72,62,20,8,u); flame(p,106,60,26,9,(u+.4)%1); [p.gem(ngon(x,66,2.4,8),"red" if (x//10+int(u*4))%2 else "fire",rim="night") for x in range(24,140,14)]
@sig("c11","mast",7,16,n=4,light="red",text="通讯桅杆。整晚都在重复同一句：还在。还在。还在。",cycle=1.6)
def _(p,u):
    [p.limb([(28+d*4,20),(28+d*18,127)],[1.8,2.8],"iron") for d in(-1,1)]; [(p.line([(28-w,y),(28+w,y)],"iron",5,on=False),p.line([(28-w,y+1),(28+w,y+1)],"iron",2,on=False),p.line([(28-w*(1),y),(28+w*1.2,y+18)],"iron",4,on=False)) for y,w in((36,6),(56,9),(76,12),(96,14),(114,17))]; p.box(26,4,4,20,"iron",bevel=1.5); p.poly([(30,28),(46,18),(50,30),(42,42),(30,38)],"steel",bevel=2.5); p.line([(40,30),(50,24)],"brass",5,on=False); p.gem(ngon(28,3,3.4,8),"red" if u<.5 else "fire",rim="iron"); k=int(u*4); k<3 and [p.line([(28+(8+k*5)*math.cos(t),3+(8+k*5)*math.sin(t)) for t in np.linspace(a,a+.9,6)],"red",5,on=False) for a in(-.45,2.69)]; p.box(10,108,36,14,"moss",bevel=2.5); p.glow([(14,115),(14+k*7,115)],"red")
# ---- c12 the city that waits
@sig("c12","stool",8,10,light="white",text="一张小板凳，一盏灯，一本画着一个人的图画书。")
def _(p,u):
    p.box(44,8,4,70,"brass",bevel=1.5); p.poly([(38,79),(42,74),(50,74),(54,79)],"brass",bevel=1.5); p.poly([(34,14),(40,2),(53,2),(59,14)],"ivory",bevel=2.5); p.gem([(38,14),(55,14),(52,18),(41,18)],"gold"); p.box(6,58,28,6,"wood",c=1,bevel=2); [p.poly([(x,64),(x+4,64),(x+4+d*2,79),(x+d*2,79)],"wood",bevel=1.5) for x,d in((9,-1),(27,1))]; p.poly([(12,58),(12,53),(20,55),(28,53),(28,58)],"ivory",bevel=1.2,base=5); p.line([(15,55),(18,56)],"red",4); p.line([(22,56),(25,55)],"blue",4)
@sig("c12","swings",14,11,n=6,light="white",text="没有人。可是右边那一只在动。",cycle=2)
def _(p,u):
    [(p.limb([(x-7,87),(x,6)],[2.6,2.2],"ivory"),p.limb([(x+7,87),(x,6)],[2.6,2.2],"ivory")) for x in(10,101)]; p.box(6,3,100,6,"brass",c=2,bevel=2)
    for x,a in((38,0),(74,.42*s_(u))): Q=rot([(x-9,64),(x+9,64),(x+9,68),(x-9,68)],a,(x,8)); [rope(p,[(x+d*7,8),((Q[0] if d<0 else Q[1])[0],(Q[0] if d<0 else Q[1])[1])],"brass",5) for d in(-1,1)]; p.poly(Q,"red" if x>50 else "blue",bevel=1.5)
    p.ball(56,81,6,"red"); p.line([(52,79),(60,83)],"ivory",6)
@sig("c12","gardener",7,8,n=4,light="white",text="园丁机器人。花早就谢了，它给花盆里的牌子浇水：“玫瑰，请等一等。”",cycle=1.4)
def _(p,u):
    k=int(u*4); p.poly([(8,63),(12,54),(30,54),(34,63)],"brass",bevel=2); p.box(10,32,22,24,"ivory",c=4,bevel=3); p.box(9,14,24,17,"ivory",c=4,bevel=3); p.box(12,18,18,9,"black",c=2,bevel=1); [p.glow([(x,22),(x+2,22)] if k<3 else [(x,23)],"white",halo=False) for x in(15,24)]; p.line([(21,14),(21,8)],"brass",5,on=False); p.glow([(21,7)],"gold",on=False); p.limb([(32,38),(40,36),(44,32)],[2.4,2.2,2],"brass"); p.poly([(40,26),(50,26),(49,36),(41,36)],"teal",bevel=2); p.poly([(49,30),(55,24),(55,28),(50,34)],"teal",bevel=1); [p.gem([(54,30+((k*6+i*8)%24)),(55,33+((k*6+i*8)%24)),(54,34+((k*6+i*8)%24)),(53,33+((k*6+i*8)%24))],"cyan") for i in range(3)]; p.box(44,54,12,10,"copper",bevel=2); p.box(47,44,8,6,"ivory",bevel=1); p.line([(50,50),(50,54)],"wood",5,on=False); m_ring(p,21,43,5,"brass","white")
@sig("c12","orrery",16,16,n=8,light="gold",text="衡律的计算环。每一颗珠子是一个活着的人。它在找一种所有珠子都不会掉下来的转法。",cycle=5)
def _(p,u):
    p.poly([(44,127),(52,110),(75,110),(83,127)],"ivory",bevel=3); p.box(60,96,8,16,"brass",bevel=2); a=u*2*math.pi
    for r,s,m,n in((56,1,"brass",9),(42,-1,"ivory",7),(28,1,"brass",5)): p.ball(63.5,58,r,m); p.cut(ngon(63,57.5,r-5,44)); [p.gem(ngon(63.5+(r-2.5)*math.cos(s*a/n+i*2*math.pi/n),58+(r-2.5)*math.sin(s*a/n+i*2*math.pi/n),3,8),("gold","white","cyan")[(i+r)%3],rim="night") for i in range(n)]
    p.poly(rot([(63.5,40),(70,58),(63.5,76),(57,58)],0,(63.5,58)),"gold",bevel=2,split=1); p.gem([(63.5,48),(68,58),(63.5,68),(59,58)],"white",rim="brass")
