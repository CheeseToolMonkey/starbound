"""The story's own bosses. Every boss is a rig of painted parts: name, painting, pivot (px in the painting), place (px from the body's centre, up is minus), depth, motion.
Motions are played by src/monsters/sfl/titan.lua: spin (turns/s), sway (rad, Hz, phase), bob (px, Hz, phase), orbit (px radius, turns/s, phase), cast (angle while attacking), push (px while attacking)."""
import math
from pix import *
B={}
def boss(k):
    def f(fn): B[k]=fn; return fn
    return f
def P_(name,p,at=(0,0),z=0,pivot=None,**m): return dict(name=name,p=p,at=at,z=z,pivot=pivot or (p.w/2,p.h/2),m=m)
def folds(p,L,mat,v=1,sym="_"):
    for a in L: p.line([(x+1,y) for x,y in a],mat,v+3,sym); p.line(a,mat,v,sym)
def shard(p,x,y,h,w,a,col="violet",mat="violet"):
    """a crystal growing from x,y"""
    q=[(x-w/2,y),(x-w*.42,y-h*.7),(x+w*.05,y-h),(x+w*.5,y-h*.62),(x+w/2,y)]; p.poly(rot(q,a,(x,y)),mat,bevel=max(1.5,w*.3),split=2,base=3); p.glow(rot([(x+w*.05,y-h*.86),(x+w*.02,y-h*.2)],a,(x,y)),col,halo=False)
def hood(p,x,y,s,mat,trim=None,eyes="red",sp=5):
    """cowl with nobody inside"""
    p.poly([(x-s*.95,y+s*.95),(x-s,y),(x-s*.7,y-s*.75),(x-s*.1,y-s*1.12),(x+s*.6,y-s*.8),(x+s,y),(x+s*.95,y+s*.95)],mat,bevel=s*.22); p.poly([(x-s*.56,y+s*.9),(x-s*.62,y+s*.05),(x-s*.3,y-s*.52),(x+s*.3,y-s*.52),(x+s*.62,y+s*.05),(x+s*.56,y+s*.9)],"black",bevel=1,base=1)
    if trim: p.line([(x-s*.6,y+s*.9),(x-s*.66,y+s*.05),(x-s*.32,y-s*.58),(x+s*.32,y-s*.58),(x+s*.66,y+s*.05),(x+s*.6,y+s*.9)],trim,5)
    for q in(-1,1): p.gem([(x+q*sp-3,y+1),(x+q*sp,y-1),(x+q*sp+3,y+1),(x+q*sp,y+3)],eyes)
def chain(p,a,b,mat,step=5):
    n=max(2,int(math.dist(a,b)/step))
    for i in range(n+1): x,y=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n; (p.box(int(x)-1,int(y)-2,3,5,mat,bevel=1) if i%2 else p.box(int(x)-2,int(y)-1,5,3,mat,bevel=1))
@boss("watcher")
def _():
    """守夜人: a night watchman whose coat has filled with crystal; the dial behind him runs without a clock"""
    h=Pix(152,152,12); h.poly([(71,3),(75.5,0),(80,3),(79,17),(72,17)],"brass",bevel=2); h.sym=None; h.poly(ngon(75.5,75.5,64,40),"brass",bevel=3); h.poly(ngon(75.5,75.5,57,40),"night",bevel=2); h.cut(ngon(75.5,75.5,43,36)); 
    for i in range(48): a=i*math.pi/24; r=54 if i%4 else 51; h.line([(75.5+56*math.cos(a),75.5+56*math.sin(a)),(75.5+r*math.cos(a),75.5+r*math.sin(a))],"brass",5)
    h.sym=12; h.gem([(75.5,20),(78,24),(75.5,29),(73,24)],"violet"); h.sym=None; h.line(ngon(75.5,75.5,43.5,36)+[(119,75.5)],"brass",5)
    n=Pix(12,64); n.poly([(5.5,0),(9,8),(7,52),(4,52),(2,8)],"brass",bevel=2,split=1); n.gem([(5.5,4),(8,10),(5.5,18),(3,10)],"violet")
    b=Pix(112,150); m="night"
    b.poly([(38,30),(24,52),(14,92),(6,138),(20,146),(32,138),(44,149),(56,140),(68,149),(82,138),(94,146),(106,136),(96,92),(88,52),(74,30)],m,bevel=5); folds(b,[[(40,60),(32,100),(26,138)],[(50,70),(46,110),(45,144)],[(64,70),(66,110),(68,144)],[(76,58),(82,100),(88,138)]],m)
    b.poly([(48,54),(64,54),(74,140),(66,146),(56,138),(46,146),(38,140)],"cloth",bevel=3); folds(b,[[(52,60),(48,140)],[(61,60),(66,140)]],"cloth"); b.line([(48,56),(38,140)],"brass",4); b.line([(64,56),(74,140)],"brass",4)
    b.poly([(22,48),(34,28),(56,22),(78,28),(90,48),(80,62),(56,54),(32,62)],"cloth",bevel=4); b.line([(24,49),(33,60),(56,52),(79,60),(88,49)],"brass",5)
    for x in range(30,86,9): b.rivets([(x,48-abs(x-56)//6+4)],"brass")
    b.box(38,82,37,9,"brass",c=2,bevel=2); b.gem([(56,82),(61,86),(56,90),(51,86)],"violet",rim="brass"); chain(b,(44,90),(40,112),"brass"); b.ball(40,118,6,"brass"); b.ball(40,118,3,"ivory")
    hood(b,56,24,18,m,"brass","violet",6)
    b.limb([(26,46),(12,66),(10,88)],[9,8,10],m); b.poly([(1,86),(20,84),(24,98),(12,104),(0,99)],"cloth",bevel=2)
    for x,y,hh,w,a in((14,98,34,12,-2.6),(6,94,26,9,-2.1),(22,96,22,8,3.0),(14,60,30,11,-.9),(24,46,40,13,-.55),(36,34,26,9,-.3),(8,76,20,8,-1.4)): shard(b,x,y,hh,w,a)
    b.limb([(86,46),(98,62),(100,78)],[9,8,7],m); b.box(94,74,13,8,"brass",c=2,bevel=2); b.box(96,81,9,8,"ivory",c=2,bevel=2)
    for x,y,hh,w,a in((44,146,16,7,-.2),(34,138,12,5,-.6)): shard(b,x,y,hh,w,a)
    s=Pix(44,190); s.box(20,10,5,176,"wood",bevel=2); 
    for y in(40,84,128,170): s.box(18,y,9,5,"brass",c=1,bevel=2)
    s.limb([(22,14),(26,2),(38,4),(38,16)],[3,3,2,2],"brass"); chain(s,(37,16),(37,24),"brass",4); s.poly([(30,30),(37,23),(43,30)],"brass",bevel=2); s.box(30,30,14,20,"brass",bevel=2); s.gem([(33,33),(40,33),(40,46),(33,46)],"violet",rim="black"); s.poly([(29,50),(43,50),(40,55),(33,55)],"brass",bevel=2)
    return [P_("halo",h,(0,-30),-3,spin=.03),P_("hand1",n,(0,-30),-2.5,(5.5,58),spin=.25),P_("hand2",n,(0,-30),-2.6,(5.5,58),spin=-.06),P_("staff",s,(46,14),-1,(22,78),sway=(.05,.3,0),cast=-.45),P_("body",b,(0,4),0,bob=(2,.4,0))]
@boss("librarian")
def _():
    """档案守卫: an open book with an eye, four bookmark blades"""
    r=Pix(150,150,10); r.poly([(66,2),(84,2),(82,22),(68,22)],"ivory",bevel=1.5); r.line([(70,7),(80,7)],"wood",2); r.line([(70,11),(78,11)],"wood",2); r.line([(70,15),(80,15)],"wood",2); r.sym=None; r.line(ngon(74.5,74.5,60,40)+[(134.5,74.5)],"gold",5,on=False)
    b=Pix(176,128,"x")
    b.poly([(88,18),(60,8),(20,10),(4,20),(2,92),(20,86),(58,90),(88,108)],"red",bevel=4); b.poly([(4,20),(20,10),(26,22),(10,32)],"gold",bevel=2); b.poly([(2,92),(18,86),(22,74),(4,78)],"gold",bevel=2)
    for i,m in((0,"wood"),(1,"bone"),(2,"ivory")): b.poly([(88,20+i),(62,8-i*2+4),(26-i*-2,10+4-i),(14+i*3,18),(12+i*3,82-i*2),(28,80-i*2),(60,84-i*2),(88,100-i*3)],m,bevel=2)
    for j,y in enumerate(range(24,74,6)): b.line([(26,y),(26+[40,34,44,30,42,38,28,44,36][j]*.62,y+2)],"wood",3)
    b.poly([(80,14),(88,10),(88,112),(80,106)],"red",bevel=3); b.line([(82,18),(82,104)],"gold",5); b.gem([(32,60),(38,52),(44,60),(38,68)],"cyan",rim="gold"); b.line([(30,60),(38,49),(46,60),(38,71),(30,60)],"gold",5)
    b.limb([(80,112),(60,120),(48,112)],[4,3,1],"red"); b.limb([(24,8),(10,0),(2,8)],[4,3,1],"gold"); b.sym=None
    b.poly([(44,56),(60,34),(88,26),(116,34),(132,56),(116,78),(88,86),(60,78)],"gold",bevel=5); b.poly([(52,56),(64,41),(88,34),(112,41),(124,56),(112,71),(88,78),(64,71)],"black",bevel=2); b.poly([(56,56),(68,44),(88,38),(108,44),(120,56),(108,68),(88,74),(68,68)],"ivory",bevel=3); b.ball(88,56,17,"teal"); b.line(ngon(88,56,13,24)+[(101,56)],"teal",5); b.gem([(88,42),(92,56),(88,70),(84,56)],"gold")
    for x in(60,74,88,102,116): b.poly([(x-3,34-abs(-6+abs(x-88)//5)),(x+3,34-abs(-6+abs(x-88)//5)),(x,18+abs(x-88)//4)],"gold",bevel=1.5)
    s=Pix(26,120); s.poly([(13,0),(20,14),(18,84),(8,84),(6,14)],"ivory",bevel=3,split=1); 
    for y in range(20,78,7): s.line([(11,y),(15,y)],"red",3)
    s.poly([(0,84),(26,84),(22,92),(4,92)],"gold",bevel=2); s.gem([(13,83),(17,88),(13,93),(9,88)],"cyan",rim="gold"); s.box(10,92,7,16,"red",bevel=2); s.limb([(13,108),(8,114),(12,119)],[3,2,1],"red"); s.limb([(13,108),(18,113),(17,119)],[3,2,1],"red")
    return [P_("ring",r,(0,0),-3,spin=.05),P_("body",b,(0,0),0,bob=(3,.35,0))]+[P_("blade%d"%i,s,(0,0),-1 if i%2 else 1,(13,60),orbit=(104,.08,i/4),bob=(2,.5,i/4)) for i in range(4)]
@boss("gourmet")
def _():
    """猎主: a flytrap host with a napkin, a fork and a knife"""
    h=Pix(184,150,"x"); lo=Pix(184,96,"x")
    for a,w in(([(92,60),(52,50),(26,20),(6,26)],[9,7,5,1]),([(92,70),(40,76),(14,62),(2,74)],[8,6,4,1])): h.limb(a,w,"leaf")
    for x,y,a in((20,24,-1.1),(34,40,-.6),(12,64,-1.8)): h.poly(rot([(x,y),(x-7,y-12),(x,y-28),(x+7,y-12)],a,(x,y)),"leaf",bevel=3,split=1)
    h.poly([(92,14),(64,16),(38,34),(26,62),(28,92),(44,98),(92,92)],"moss",bevel=9,grad=1); h.poly([(92,92),(44,98),(34,88),(48,78),(92,76)],"flesh",bevel=5)
    for i,x in enumerate((38,48,58,68,78,88)): h.poly([(x-4,86),(x+4,86),(x+1,108-abs(x-60)//5)],"ivory",bevel=2)
    h.poly([(48,52),(58,42),(74,46),(78,58),(66,66),(52,62)],"black",bevel=1); h.gem([(52,56),(62,46),(74,56),(62,62)],"gold"); h.line([(62,47),(62,61)],"black",1); h.poly([(42,48),(56,36),(80,46),(80,52),(58,43),(46,54)],"moss",bevel=2,base=4)
    for x,y,q in((40,72,4),(54,76,3),(70,72,4),(82,34,5),(56,26,3),(36,56,3)): h.ball(x,y,q,"flesh")
    h.sym=None;
    c=Pix(80,44); c.poly([(10,38),(4,16),(16,4),(32,8),(40,0),(50,8),(66,4),(76,16),(70,38)],"ivory",bevel=6); folds(c,[[(22,12),(24,32)],[(40,8),(40,32)],[(58,12),(56,32)]],"ivory",2); c.box(8,32,65,11,"ivory",c=2,bevel=3); c.line([(10,37),(70,37)],"red",4)
    lo.poly([(92,24),(40,18),(28,30),(40,58),(66,74),(92,78)],"moss",bevel=9); lo.poly([(92,34),(48,28),(38,20),(50,14),(92,18)],"flesh",bevel=4)
    for x in(44,54,64,74,84): lo.poly([(x-4,26),(x+4,26),(x,6+abs(x-64)//4)],"ivory",bevel=2)
    lo.sym=None; lo.limb([(92,26),(100,40),(118,50),(122,64)],[9,10,8,4],"flesh"); 
    n=Pix(120,96,"x"); n.poly([(60,4),(26,10),(10,30),(22,60),(40,78),(60,94)],"ivory",bevel=4); folds(n,[[(36,14),(30,50)],[(48,12),(46,70)]],"ivory",2)
    for x,y in((26,28),(38,46),(50,24),(50,64),(34,62)): n.poly([(x-3,y),(x,y-3),(x+3,y),(x,y+3)],"red",bevel=1)
    n.line([(14,30),(25,58),(42,76),(60,91)],"red",4); n.sym=None; n.poly([(60,2),(40,-4),(32,8),(40,18),(60,10),(80,18),(88,8),(80,-4)],"red",bevel=3); n.box(54,2,13,11,"red",c=3,bevel=3)
    def arm(tool):
        a=Pix(76,150); a.limb([(12,8),(40,20),(54,46),(40,70)],[9,8,7,7],"leaf",rings=6)
        for x,y,q in((30,14,-.6),(54,40,1.2)): a.poly(rot([(x,y),(x-5,y-8),(x,y-20),(x+5,y-8)],q,(x,y)),"leaf",bevel=2,split=1)
        a.box(36,66,9,34,"wood",c=2,bevel=2); a.box(34,98,13,6,"gold",c=2,bevel=2)
        if tool=="fork":
            a.poly([(37,102),(44,102),(54,122),(54,149),(50,149),(48,126),(43,126),(43,149),(38,149),(38,126),(33,126),(31,149),(27,149),(27,122)],"steel",bevel=2)
        else: a.poly([(35,103),(50,103),(56,120),(54,140),(42,149),(36,130)],"steel",bevel=4,split=1); a.limb([(50,118),(54,130),(48,142)],[2,3,1],"flesh")
        a.limb([(40,70),(30,76),(36,84),(48,80)],[5,5,4,3],"leaf"); return a
    st=Pix(130,110,"x"); st.limb([(66,2),(60,40),(66,80),(62,108)],[16,18,20,24],"leaf",rings=9)
    for a,w in(([(64,70),(34,80),(14,104)],[8,6,3]),([(64,90),(44,96),(34,108)],[7,6,4])): st.limb(a,w,"leaf")
    st.poly([(64,46),(40,38),(20,52),(12,70),(34,64),(60,62)],"leaf",bevel=4,split=1)
    return [P_("stem",st,(0,96),-3,sway=(.03,.25,0)),P_("lower",lo,(0,28),-1,(92,10),bob=(2,.6,0),push=(0,16)),P_("bib",n,(0,74),-.5,(60,4),sway=(.05,.4,0)),P_("body",h,(0,-14),0,bob=(2,.3,0),push=(0,-8)),P_("hat",c,(0,-72),1,(40,40),sway=(.05,.5,.2)),P_("fork",arm("fork"),(-52,12),-2,(12,8),sway=(.12,.3,0),cast=.9,flip=True),P_("knife",arm("knife"),(52,12),-2,(12,8),sway=(.12,.3,.5),cast=-.9)]
@boss("king")
def _():
    """无名王: an empty suit of royal armour that hangs on strings"""
    m="iron"; b=Pix(132,176,"x")
    b.poly([(66,40),(44,44),(26,70),(12,120),(4,166),(16,158),(24,174),(36,160),(46,172),(56,158),(66,168)],"crimson",bevel=5); folds(b,[[(36,70),(24,120),(20,160)],[(48,90),(42,130),(40,162)]],"crimson")
    b.poly([(66,96),(46,92),(38,112),(46,132),(60,144),(66,146)],m,bevel=4,grad=1); 
    for y in(104,116,128): b.line([(44,y-2),(66,y+4)],"gold",4)
    b.poly([(66,34),(44,38),(34,56),(40,84),(52,98),(66,102)],m,bevel=6,grad=1); b.line([(46,42),(40,56),(45,82),(55,94),(66,97)],"gold",5); b.poly([(66,46),(52,52),(50,66),(60,80),(66,82)],"gold",bevel=3); b.gem([(66,54),(58,62),(66,74)],"red",rim="gold")
    b.poly([(38,30),(18,36),(6,52),(10,70),(30,68),(44,54),(48,36)],m,bevel=5,grad=1); b.line([(38,33),(20,39),(10,53),(13,66),(30,64),(41,52)],"gold",5); b.poly([(16,38),(4,24),(8,46)],"gold",bevel=2); b.poly([(28,31),(20,14),(36,29)],"gold",bevel=2)
    b.box(54,96,24,8,"gold",c=2,bevel=2)
    b.poly([(66,2),(48,8),(44,28),(52,44),(66,50)],m,bevel=4,grad=1); b.poly([(66,20),(52,18),(52,26),(62,30),(66,30)],"black",bevel=1,base=1); b.gem([(54,21),(61,23),(59,26),(54,24)],"red"); b.line([(66,32),(66,48)],"gold",5)
    for x in(56,61): b.line([(x,34),(x,42)],m,1)
    c=Pix(56,34,"x"); c.poly([(28,30),(6,30),(2,8),(12,18),(16,2),(22,16),(28,0)],"gold",bevel=3); c.box(5,24,46,8,"gold",c=2,bevel=2); c.gem([(28,10),(24,16),(28,22)],"red",rim="gold"); c.gem([(14,20),(11,23),(14,26),(17,23)],"cyan"); c.ball(2,8,2.5,"gold"); c.ball(16,3,2.5,"gold")
    def arm(sw):
        a=Pix(70,190 if sw else 110); a.limb([(20,8),(24,32),(22,52)],[9,8,7],m); a.box(12,44,20,24,m,c=4,bevel=3); a.line([(13,48),(30,48)],"gold",5); a.line([(13,63),(30,63)],"gold",5); a.poly([(12,66),(31,66),(34,80),(24,86),(12,82)],m,bevel=3)
        if sw:
            a.box(18,64,8,30,"cloth",bevel=2); a.poly([(2,92),(42,92),(46,86),(46,100),(26,102),(18,102),(-2,100),(-2,86)],"gold",bevel=3); a.gem([(22,90),(28,97),(22,104),(16,97)],"red",rim="gold"); a.poly([(12,102),(33,102),(32,166),(22,189),(12,166)],"steel",bevel=4,split=1); a.glow([(22,108),(22,172)],"red"); a.poly([(12,66),(31,66),(33,76),(12,78)],m,bevel=3); pass
        else:
            for i in range(4): a.limb([(14+i*5,80),(12+i*6,90),(14+i*6,99)],[3,2.5,1],m)
        return a
    s=Pix(150,60,"x"); s.box(20,24,110,9,"wood",c=3,bevel=3); s.box(70,4,10,52,"wood",c=3,bevel=3); s.poly([(10,28),(20,20),(20,36)],"gold",bevel=2); s.box(34,22,6,13,"gold",bevel=2); s.gem([(75,20),(80,28),(75,36),(70,28)],"violet",rim="gold")
    t=Pix(150,210,"x"); t.glow([(74,0),(74,150)],"violet",halo=False,on=False); t.glow([(37,0),(40,190)],"violet",halo=False,on=False); t.glow([(16,0),(4,200)],"violet",halo=False,on=False)
    return [P_("strings",t,(0,-170),-4,(75,0),sway=(.03,.3,0)),P_("cross",s,(0,-168),-3,sway=(.12,.3,.1)),P_("armb",arm(0),(-52,-34),-1,(20,8),sway=(.14,.35,.3),cast=1.2,flip=True),P_("body",b,(0,0),0,sway=(.03,.3,0),bob=(3,.4,0)),P_("crown",c,(0,-84),1,(28,30),bob=(3,.4,.1),sway=(.05,.5,0)),P_("sword",arm(1),(52,-34),2,(20,8),sway=(.1,.35,0),cast=-1.7)]
@boss("echo")
def _():
    """克鲁艾克斯的回声: a winged stone face before a sun, its voice runs on two tape reels"""
    r=Pix(232,232,16); r.poly([(109,34),(122,34),(119,6),(115.5,0),(112,6)],"gold",bevel=2,split=1); r.sym=8; r.poly([(104,40),(127,40),(122,22),(115.5,14),(109,22)],"brass",bevel=3); r.gem([(115.5,20),(119,28),(115.5,36),(112,28)],"gold",rim="brass"); r.sym=None
    r.poly(ngon(115.5,115.5,82,48),"gold",bevel=4); r.poly(ngon(115.5,115.5,72,48),"stone",bevel=3); r.sym=24; r.poly([(112,46),(119,46),(118,56),(113,56)],"gold",bevel=1); r.sym=None; r.poly(ngon(115.5,115.5,58,40),"gold",bevel=2); r.cut(ngon(115.5,115.5,53,40))
    def wing():
        w=Pix(170,180)
        for i,(a,n) in enumerate(((-.98,142),(-.78,138),(-.56,132),(-.32,122),(-.06,108),(.22,92),(.5,74))):
            f=[(0,-8),(n*.7,-9),(n-8,-6),(n,2),(n-14,8),(n*.6,8),(0,7)]; m="stone" if i%2 else "bone"; w.poly([(24+x,126+y) for x,y in rot(f,a)],m,bevel=3); w.line([(24+x,126+y) for x,y in rot([(20,0),(n-14,1)],a)],m,1); w.line([(24+x,126+y) for x,y in rot([(20,1),(n-14,2)],a)],m,5); w.poly([(24+x,126+y) for x,y in rot([(n-20,-7),(n-8,-6),(n,2),(n-14,8),(n-22,7)],a)],"gold",bevel=2)
        for i,(a,n) in enumerate(((-.8,72),(-.48,66),(-.14,58),(.24,48))): w.poly([(22+x,128+y) for x,y in rot([(0,-9),(n-8,-8),(n,0),(n-8,8),(0,8)],a)],"gold",bevel=3)
        w.ball(22,128,15,"stone"); w.ball(22,128,7,"gold"); return w
    f=Pix(120,150,"x"); f.poly([(60,6),(30,16),(16,44),(20,84),(36,118),(60,142)],"stone",bevel=8,grad=1); f.poly([(60,0),(50,18),(54,54),(60,60)],"gold",bevel=3); f.poly([(44,20),(24,2),(30,30)],"gold",bevel=2); f.poly([(32,28),(8,14),(20,44)],"gold",bevel=2); f.poly([(22,46),(2,38),(16,64)],"gold",bevel=2)
    f.poly([(26,58),(50,64),(52,74),(34,76),(26,68)],"black",bevel=1); f.gem([(30,64),(42,62),(49,70),(38,73)],"gold"); f.poly([(22,50),(52,58),(54,66),(24,57)],"gold",bevel=2)
    f.poly([(60,62),(50,82),(52,98),(60,120)],"brass",bevel=4,split=1); f.line([(50,97),(58,100)],"brass",0); f.glow([(28,84),(36,104),(48,122)],"gold"); f.glow([(36,82),(42,98),(50,110)],"gold")
    f.sym=None; f.line([(40,20),(46,32),(42,44)],"stone",1); f.line([(84,108),(76,116),(80,126)],"stone",1); f.gem([(59.5,20),(64,28),(59.5,38),(55,28)],"cyan",rim="gold")
    e=Pix(52,52,3); e.poly(ngon(25.5,25.5,25,28),"brass",bevel=3); e.poly(ngon(25.5,25.5,20,28),"wood",bevel=2); 
    for q in(12,14,16,18): e.line(ngon(25.5,25.5,q,28,ry=q),"wood",2,sym=None)
    e.poly([(19,8),(32,8),(29,17),(22,17)],"brass",bevel=1.5); e.sym=None; e.ball(25.5,25.5,7,"gold"); e.gem(ngon(25.5,25.5,3,8),"cyan")
    return [P_("sun",r,(0,-10),-4,spin=.02),P_("wingl",wing(),(-34,2),-2,(22,128),sway=(.09,.28,0),cast=-.25,flip=True),P_("wingr",wing(),(34,2),-2,(22,128),sway=(.09,.28,.5),cast=.25),P_("reell",e,(-46,74),-1,spin=.3),P_("reelr",e,(46,74),-1,spin=.3),P_("face",f,(0,4),0,bob=(3,.28,0))]
@boss("speaker")
def _():
    """零号: a wall of loudspeakers behind the great ape's smile"""
    b=Pix(200,170,"x"); b.poly([(100,8),(52,12),(30,30),(22,70),(26,120),(48,150),(100,158)],"iron",bevel=7,grad=1); b.poly([(100,18),(58,20),(42,34),(38,62),(46,78),(100,80)],"copper",bevel=4)
    def horn(x,y,r):
        b.poly(ngon(x,y,r,18),"brass",bevel=3); b.poly(ngon(x,y,r-4,18),"black",bevel=2,base=2); b.ball(x,y,r*.42,"iron"); [b.line(ngon(x,y,q,18)+[(x+q,y)],"iron",3) for q in range(int(r*.55),int(r)-4,3)]
    horn(20,44,19); horn(14,88,15); horn(28,124,17); horn(56,150,14)
    b.poly([(100,30),(64,30),(48,40),(48,60),(62,68),(100,66)],"black",bevel=1); b.gem([(56,50),(68,40),(84,44),(88,56),(74,60)],"red"); b.poly([(66,46),(76,46),(76,55),(66,55)],"black",bevel=1); b.gem([(69,48),(73,48),(73,53),(69,53)],"white"); b.poly([(46,34),(70,28),(92,40),(90,46),(68,36),(48,43)],"copper",bevel=2,base=4)
    b.poly([(100,60),(86,64),(84,74),(100,78)],"copper",bevel=2); b.gem([(90,70),(95,68),(95,74)],"red")
    b.poly([(100,86),(56,82),(40,88),(48,112),(68,128),(100,132)],"black",bevel=1); 
    for i,x in enumerate(range(48,100,9)): t=[86,85,86,88,89,90][i]; b.poly([(x,t),(x+8,t),(x+8,t+12),(x,t+12)],"ivory",bevel=2); u=[102,110,115,118,119,120][i]; b.poly([(x+1,u-4),(x+8,u-3),(x+8,u+8),(x+1,u+7 if i else u+2)],"ivory",bevel=2)
    b.line([(40,88),(56,82),(98,86)],"red",5); b.line([(41,90),(49,112),(68,128),(98,132)],"red",5); b.rivets([(36,28),(30,60),(34,104),(60,142),(84,150)],"iron")
    b.sym=None; b.box(80,136,40,14,"iron",c=2,bevel=2); [b.glow([(84+i*4,147),(84+i*4,147-[4,8,6,10,7,9,5,8,3][i])],"green",halo=False) for i in range(9)]
    j=Pix(120,60,"x"); j.limb([(60,58),(60,40)],[8,8],"iron",n=6); j.box(48,34,24,8,"brass",c=2,bevel=2); j.limb([(50,38),(34,30),(30,12)],[3,3,2],"iron"); j.gem(ngon(30,9,4,10),"red",rim="iron"); j.limb([(59,34),(59,8)],[2.5,2],"iron",n=6); j.gem(ngon(59.5,7,5,10),"red",rim="iron")
    def arm():
        a=Pix(110,130); a.limb([(10,10),(44,14),(66,40),(58,76)],[8,7,7,8],"iron",rings=4); a.poly([(38,72),(80,72),(86,86),(80,104),(40,104),(34,86)],"copper",bevel=4)
        for i in range(4): a.poly([(36+i*12,100),(47+i*12,100),(47+i*12,118),(43+i*12,126),(38+i*12,118)],"copper",bevel=2.5)
        a.limb([(82,82),(96,88),(94,104)],[6,6,4],"copper"); a.box(42,64,34,9,"brass",c=2,bevel=2); a.rivets([(48,84),(70,84)],"copper"); a.gem([(59,82),(65,89),(59,96),(53,89)],"red",rim="copper"); return a
    c=Pix(160,90,"x")
    for x,q in((30,"iron"),(44,"red"),(60,"iron"),(72,"copper")): c.limb([(x,4),(x-8+x%7,34),(x+6,62),(x-4,88)],[5,5,4,2],q,rings=5)
    return [P_("cables",c,(0,70),-3,(80,4),sway=(.05,.3,0)),P_("mast",j,(0,-76),-2,(60,58),sway=(.04,.8,0)),P_("handl",arm(),(-74,24),-1,(10,10),sway=(.12,.4,0),cast=.8,flip=True),P_("body",b,(0,0),0,bob=(2,1.2,0)),P_("handr",arm(),(74,24),1,(10,10),sway=(.12,.4,.5),cast=-.8)]
@boss("forge")
def _():
    """铸炉之心: a beating furnace heart torn out of its wall, every pipe an arm"""
    b=Pix(180,190)
    for a,w,m in(([(70,46),(60,20),(40,14),(32,0)],[13,12,11,11],"copper"),([(104,40),(106,16),(124,8),(126,0)],[14,12,12,12],"iron"),([(126,60),(146,44),(150,20)],[10,9,9],"copper")): b.limb(a,w,m,rings=7)
    for x,y in((31,3),(125,3),(150,20)): b.box(x-14,y-3 if y>4 else 0,29,9,"brass",c=2,bevel=2)
    b.poly([(90,40),(60,34),(34,48),(20,78),(26,112),(52,148),(88,180),(124,152),(152,114),(158,78),(144,50),(116,36)],"iron",bevel=9,grad=1)
    b.poly([(88,58),(64,52),(46,66),(42,92),(56,120),(86,150),(116,122),(134,92),(130,66),(110,54)],"copper",bevel=5); b.poly([(88,68),(68,62),(56,74),(54,92),(66,114),(86,136),(108,114),(122,92),(120,74),(108,64)],"black",bevel=2)
    b.gem([(88,76),(72,70),(62,82),(62,94),(72,110),(86,126),(102,110),(114,94),(112,80),(104,72)],"fire")
    for x0,y0,x1,y1 in((88,60,86,148),(48,88,130,88),(56,68,116,122),(120,68,58,120)): b.limb([(x0,y0),(x1,y1)],[3,3],"iron",base=3)
    b.ball(88,92,12,"brass"); b.gem(ngon(88,92,6,12),"fire",rim="brass")
    for L in([(30,70),(40,60)],[(26,92),(36,112),(50,132)],[(150,72),(140,58)],[(152,96),(142,116),(126,136)],[(64,152),(86,170),(104,158)]): b.glow(L,"fire",w=2)
    for x,y in((40,52),(28,84),(40,122),(68,158),(108,160),(138,126),(150,92),(140,56)): b.ball(x,y,3,"brass")
    b.box(30,96,16,18,"brass",c=3,bevel=2); b.ball(38,105,6,"ivory"); b.line([(38,105),(41,101)],"red",4); b.box(128,96,16,18,"brass",c=3,bevel=2); b.ball(136,105,6,"ivory"); b.line([(136,105),(132,104)],"red",4)
    def arm(k):
        a=Pix(120,150); a.limb([(12,10),(50,8),(80,34),(74,70)],[11,10,9,9],"copper" if k else "iron",rings=8); a.box(60,60,28,11,"brass",c=3,bevel=3); 
        if k: a.poly([(56,70),(92,70),(104,96),(98,140),(84,118),(64,118),(50,140),(44,96)],"iron",bevel=5); a.glow([(74,76),(74,108)],"fire",w=2); [a.poly([(x,112),(x+10,112),(x+5,130)],"steel",bevel=2) for x in(60,78)]; a.rivets([(56,92),(92,92)],"iron")
        else: a.poly([(52,70),(96,70),(104,84),(104,118),(94,132),(54,132),(44,118),(44,84)],"steel",bevel=6,grad=1); a.line([(46,100),(102,100)],"steel",1); a.box(56,78,36,14,"red",c=2,bevel=2); a.line([(58,132),(90,132)],"steel",6); a.glow([(48,124),(100,124)],"fire")
        a.ball(12,10,10,"brass"); return a
    v=Pix(120,80,"x"); 
    for x,q in((34,"copper"),(46,"iron"),(57,"copper")): v.limb([(x,2),(x-6,24),(x+3,46),(x-8,74)],[6,5,4,2],q,rings=6)
    v.glow([(28,60),(30,70)],"fire",w=2)
    return [P_("tubes",v,(0,68),-2,(60,4),sway=(.06,.4,0)),P_("claw",arm(1),(-54,-14),-1,(12,10),sway=(.12,.35,0),cast=.7,flip=True),P_("heart",b,(0,0),0,beat=(.045,1.1),bob=(2,.3,0)),P_("hammer",arm(0),(54,-14),1,(12,10),sway=(.12,.35,.5),cast=-.9)]
@boss("shadow")
def _():
    """衡律之影: your own shape cut out of the night, before a dial that runs backwards"""
    d=Pix(228,228,12); d.poly([(108,2),(119,2),(122,24),(113.5,34),(105,24)],"prec",bevel=3); d.gem([(113.5,8),(117,17),(113.5,26),(110,17)],"cyan",rim="prec"); d.sym=None; d.poly(ngon(113.5,113.5,92,56),"prec",bevel=5); d.poly(ngon(113.5,113.5,82,56),"night",bevel=3); d.poly(ngon(113.5,113.5,62,48),"gold",bevel=2); d.poly(ngon(113.5,113.5,59,48),"night",bevel=2); d.cut(ngon(113.5,113.5,48,44)); d.line(ngon(113.5,113.5,48.5,44)+[(162,113.5)],"gold",5)
    d.sym=60; d.line([(113.5,34),(113.5,39)],"gold",4); d.sym=12; d.glow([(113.5,36),(113.5,46)],"cyan"); d.sym=4; d.poly([(113.5,30),(119,40),(113.5,52),(108,40)],"gold",bevel=2,split=1)
    def hand(n,w):
        h=Pix(24,n+30); c=11.5; h.poly([(c,0),(c+w,16),(c+3,n),(c-3,n),(c-w,16)],"gold",bevel=2,split=1); h.poly([(c,n*.35),(c+w,n*.35+9),(c,n*.35+18),(c-w,n*.35+9)],"prec",bevel=2); h.gem([(c,n*.35+4),(c+3,n*.35+9),(c,n*.35+14),(c-3,n*.35+9)],"cyan"); h.ball(c,n+8,8,"gold"); h.ball(c,n+8,4,"night"); return h
    b=Pix(96,150); m="night"; b.limb([(40,40),(18,60),(8,96),(2,124)],[10,12,9,1],m); b.limb([(56,40),(80,64),(88,100),(94,128)],[10,12,8,1],m); b.limb([(48,40),(44,90),(34,146)],[14,15,1],m); b.limb([(50,40),(56,96),(64,142)],[14,14,1],m)
    b.poly([(30,42),(48,34),(66,42),(68,62),(58,88),(38,88),(28,62)],"night",bevel=4); b.ball(48,22,18,"night"); b.poly([(34,16),(48,2),(62,16),(60,8),(70,2),(64,20),(32,20),(26,2),(36,8)],"night",bevel=2)
    b.gem([(38,20),(45,22),(43,27),(37,25)],"cyan"); b.gem([(58,20),(51,22),(53,27),(59,25)],"cyan"); b.glow([(48,46),(48,82)],"cyan"); b.glow([(48,54),(38,48),(33,58)],"cyan"); b.glow([(48,54),(58,48),(63,58)],"cyan"); b.glow([(48,68),(40,64)],"cyan"); b.glow([(48,68),(56,64)],"cyan"); b.line([(22,64),(12,96),(6,116)],"blue",4); b.line([(76,68),(84,100)],"blue",4)
    def arm(sw):
        a=Pix(60,170 if sw else 90); a.limb([(18,8),(24,34),(20,60)],[8,7,6],"night"); a.glow([(20,14),(25,34),(21,54)],"cyan")
        if sw: a.poly([(6,66),(36,66),(40,72),(2,72)],"gold",bevel=2); a.box(18,58,7,12,"night",bevel=2); a.poly([(14,73),(29,73),(32,100),(27,140),(21,168),(16,140),(11,100)],"prec",bevel=4,split=2); a.glow([(21,78),(21,150)],"cyan")
        else: [a.limb([(16+i*4,58),(12+i*6,72),(16+i*6,84)],[3,2.5,.6],"night") for i in range(3)]
        return a
    return [P_("dial",d,(0,0),-4,spin=-.03),P_("handa",hand(84,7),(0,0),-3,(11.5,92),spin=-.2),P_("handb",hand(56,8),(0,0),-2.9,(11.5,64),spin=-.045),P_("arml",arm(0),(-20,-26),-1,(18,8),sway=(.15,.4,0),cast=1.4,flip=True),P_("body",b,(0,4),0,bob=(3,.35,0)),P_("armr",arm(1),(20,-26),1,(18,8),sway=(.12,.4,.4),cast=-1.8)]
@boss("lastknight")
def _():
    """终律骑士: armour with a fire inside instead of a man"""
    m="steel"; b=Pix(140,180,"x")
    for P,W in(([(70,60),(44,20),(48,-6)],[16,10,1]),([(70,70),(30,40),(20,10)],[14,9,1]),([(70,110),(40,150),(46,178)],[18,12,1]),([(70,120),(66,150),(70,176)],[14,10,1])): b.limb(P,W,"red",base=4)
    for P,W in(([(70,60),(50,30),(56,8)],[10,6,1]),([(70,110),(48,144),(52,166)],[11,7,1])): b.limb(P,W,"gold",base=4)
    b.poly([(70,42),(46,42),(34,60),(38,84),(52,100),(70,104)],m,bevel=6,grad=1); b.poly([(70,58),(56,54),(46,64),(50,80),(62,92),(70,94)],"black",bevel=1); b.gem([(70,60),(58,58),(50,66),(54,80),(64,90),(70,92)],"fire"); 
    for y in(64,74,84): b.poly([(70,y),(48,y-6),(48,y-3),(70,y+4)],m,bevel=1.5)
    b.poly([(70,104),(50,100),(38,118),(30,150),(44,144),(50,160),(60,146),(70,164)],m,bevel=4,grad=1); b.line([(50,104),(38,146)],"gold",5); b.line([(62,106),(60,144)],m,1); b.glow([(54,112),(48,140)],"fire")
    b.poly([(44,38),(22,34),(4,48),(2,70),(22,78),(42,62)],m,bevel=6,grad=1); b.poly([(24,34),(10,8),(38,34)],m,bevel=3,split=1); b.poly([(8,46),(-6,24),(18,38)],m,bevel=2); b.line([(42,41),(23,37),(7,50),(5,68),(22,75),(40,60)],"gold",5); b.gem([(22,48),(30,56),(22,66),(14,56)],"fire",rim="gold")
    b.poly([(70,2),(54,8),(46,24),(50,42),(62,52),(70,54)],m,bevel=5,grad=1); b.poly([(70,24),(52,20),(54,27),(66,32),(70,32)],"black",bevel=1); b.gem([(55,22),(66,28),(58,28)],"fire"); b.poly([(70,-2),(62,6),(66,24),(70,28)],"gold",bevel=2); b.poly([(52,12),(32,-4),(28,14),(46,24)],m,bevel=3); [b.line([(x,38),(x+1,46)],m,1) for x in(58,63)]
    c=Pix(150,150,"x"); c.poly([(75,4),(46,6),(30,34),(12,90),(4,142),(18,132),(28,148),(40,130),(54,146),(66,130),(75,140)],"crimson",bevel=5); folds(c,[[(48,20),(30,80),(20,128)],[(60,20),(50,80),(42,128)]],"crimson"); c.poly([(75,60),(62,74),(75,92)],"gold",bevel=2); c.line([(58,100),(75,112)],"gold",5); c.line([(56,54),(75,46)],"gold",5)
    def arm(sw):
        a=Pix(80,230 if sw else 120); a.limb([(24,8),(30,34),(26,56)],[10,9,8],m); a.poly([(12,40),(26,34),(42,42),(40,68),(14,68)],m,bevel=4,grad=1); a.line([(14,44),(26,38),(40,45)],"gold",5); a.glow([(27,46),(27,62)],"fire"); a.poly([(14,68),(38,68),(40,82),(28,90),(16,84)],m,bevel=3)
        if sw: a.box(23,62,8,38,"cloth",bevel=2); a.poly([(26,96),(0,88),(6,104),(20,110),(34,110),(48,104),(54,88)],"gold",bevel=3); a.poly([(12,108),(41,108),(46,130),(40,196),(27,228),(14,196),(8,130)],m,bevel=5); a.poly([(22,112),(32,112),(33,190),(27,206),(21,190)],"black",bevel=1); a.glow([(27,114),(27,200)],"fire",w=3); a.gem([(27,94),(33,101),(27,108),(21,101)],"fire",rim="gold"); a.poly([(14,68),(38,68),(40,79),(16,79)],m,bevel=3)
        else: [a.limb([(17+i*6,86),(16+i*7,98),(19+i*6,110)],[3.5,3,1],m) for i in range(4)]
        return a
    return [P_("cape",c,(0,-34),-3,(75,4),sway=(.06,.35,0)),P_("gaunt",arm(0),(-56,-36),-1,(24,8),sway=(.12,.4,.4),cast=1.3,flip=True),P_("body",b,(0,0),0,bob=(3,.45,0)),P_("sword",arm(1),(56,-36),2,(24,8),sway=(.1,.4,0),cast=-2.1)]
@boss("heng")
def _():
    """衡律: the scales themselves. A golden giant without a face, a ring of names, two pans"""
    r=Pix(300,300,24); r.poly([(146,2),(153,2),(155,18),(149.5,26),(144,18)],"gold",bevel=2); r.sym=None; r.poly(ngon(149.5,149.5,128,72),"ivory",bevel=4); r.poly(ngon(149.5,149.5,118,72),"gold",bevel=2); r.poly(ngon(149.5,149.5,115,72),"night",bevel=2); r.poly(ngon(149.5,149.5,102,64),"gold",bevel=2); r.cut(ngon(149.5,149.5,98,64)); r.sym=36; r.glow([(149.5,39),(149.5,44)],"gold",halo=False); r.glow([(147,41),(152,41)],"gold",halo=False); r.sym=4; r.poly([(149.5,8),(160,28),(149.5,52),(139,28)],"gold",bevel=3,split=1); r.gem([(149.5,18),(154,28),(149.5,40),(145,28)],"cyan",rim="gold")
    s=Pix(230,230,16); s.poly([(111,4),(118,4),(121,30),(114.5,40),(108,30)],"ivory",bevel=2,split=1); s.sym=8; s.poly([(114.5,0),(121,14),(114.5,34),(108,14)],"gold",bevel=2,split=1); s.sym=None; s.poly(ngon(114.5,114.5,82,48),"gold",bevel=3); s.cut(ngon(114.5,114.5,75,48))
    b=Pix(150,240,"x"); m="ivory"
    b.poly([(75,96),(50,90),(40,130),(26,190),(20,236),(36,226),(48,238),(60,224),(75,238)],m,bevel=5); folds(b,[[(52,104),(44,160),(38,222)],[(62,104),(60,170),(58,220)]],m,2); b.poly([(75,96),(64,96),(62,170),(58,228),(75,214)],"night",bevel=3); [b.glow([(75,y),(67,y+5)],"gold",halo=False) for y in range(112,206,12)]; b.line([(63,98),(61,170),(58,226)],"gold",5)
    b.poly([(75,46),(46,48),(36,66),(44,90),(58,102),(75,104)],m,bevel=6,grad=1); b.poly([(75,50),(58,54),(52,68),(62,84),(75,88)],"gold",bevel=3); b.gem([(75,56),(64,68),(75,82)],"cyan",rim="gold"); b.box(48,94,54,8,"gold",c=2,bevel=2)
    b.poly([(44,44),(24,40),(8,54),(10,72),(30,74),(46,62)],"gold",bevel=5,grad=1); b.poly([(26,42),(8,22),(34,38)],"gold",bevel=2,split=1); b.poly([(12,54),(-4,42),(12,66)],"gold",bevel=2); b.line([(42,48),(26,44),(13,56)],"gold",6)
    b.poly([(75,2),(58,8),(52,24),(56,42),(68,52),(75,54)],m,bevel=6,grad=1); b.poly([(75,-2),(70,8),(70,44),(75,50)],"gold",bevel=2); b.line([(56,24),(68,26)],m,1); b.line([(56,25),(68,27)],"gold",5); b.poly([(56,12),(40,0),(50,24)],"gold",bevel=2); b.poly([(62,6),(54,-10),(68,4)],"gold",bevel=2)
    f=Pix(260,70,"x"); f.poly([(130,24),(60,28),(20,20),(6,8),(2,16),(16,30),(58,38),(130,38)],"gold",bevel=3); f.ball(130,31,13,"gold"); f.gem(ngon(129.5,31,6,12),"cyan",rim="gold"); f.gem([(70,30),(76,33),(70,36),(64,33)],"cyan"); f.poly([(129.5,0),(138,14),(129.5,22),(121,14)],"gold",bevel=2,split=1); f.limb([(8,16),(2,24),(12,30)],[2.5,2.5,1.5],"gold")
    def pan(dark):
        p=Pix(90,120,"x"); chain(p,(44,4),(10,74),"gold"); chain(p,(44,4),(44,70),"gold") ; p.ball(44.5,5,4,"gold"); k="night" if dark else "ivory"; p.poly([(45,72),(2,72),(8,88),(24,100),(45,104)],"gold",bevel=4,grad=1); p.line([(4,76),(45,76)],"gold",6); p.gem([(45,82),(37,88),(45,96)],"red" if dark else "cyan",rim="gold")
        if dark: p.sym=None; [p.poly(rot([(x-5,74),(x-4,56+j*3),(x+1,48+j*3),(x+5,56),(x+5,74)],(x-45)*.012,(x,74)),"night",bevel=2) for j,x in enumerate((24,36,48,60,70))]; p.line([(6,73),(83,73)],"gold",5)
        else: p.sym=None; [p.ball(x,68-h,5,"ivory") for x,h in((26,0),(36,2),(46,0),(56,2),(66,0),(32,8),(42,10),(52,9),(60,8),(46,17))]; p.line([(6,73),(83,73)],"gold",5)
        return p
    def arm():
        a=Pix(70,120); a.limb([(12,10),(30,30),(46,22),(56,4)],[8,8,7,6],m); a.poly([(40,26),(52,8),(66,14),(56,32)],"gold",bevel=3); return a
    return [P_("ring",r,(0,-20),-6,spin=.012),P_("sun",s,(0,-60),-5,spin=-.03),P_("arml",arm(),(-34,-58),-1,(12,10),sway=(.06,.25,0),cast=-.5,flip=True),P_("armr",arm(),(34,-58),-1,(12,10),sway=(.06,.25,.5),cast=.5),P_("body",b,(0,0),0,bob=(3,.25,0)),P_("beam",f,(0,-96),-2,(130,31),sway=(.09,.2,0),cast=.22),P_("panl",pan(0),(-124,-108),1,(44,4),hang=(-124,"beam",22)),P_("panr",pan(1),(124,-108),1,(44,4),hang=(124,"beam",22))]
@boss("general")
def _():
    """将军: the author of the war, a chair with twelve arms and a pen for each"""
    b=Pix(170,190,"x"); b.poly([(85,10),(50,20),(34,54),(30,110),(44,150),(85,164)],"wood",bevel=6,grad=1); b.poly([(85,24),(58,32),(48,60),(46,112),(85,126)],"crimson",bevel=4); [b.gem([(x,y-2),(x+2,y),(x,y+2),(x-2,y)],"gold") if 0 else b.rivets([(x,y)],"gold") for x,y in((62,46),(76,46),(56,66),(70,66),(62,86),(76,86))]
    b.line([(50,22),(36,55),(32,110),(45,147),(85,161)],"gold",5); b.poly([(85,-2),(66,6),(50,20),(60,28),(85,20)],"gold",bevel=3); b.gem([(85,2),(76,10),(85,18)],"red",rim="gold"); b.poly([(52,20),(36,4),(34,34),(44,40)],"gold",bevel=3); b.poly([(34,96),(14,92),(8,106),(16,116),(38,112)],"wood",bevel=4); b.ball(12,102,7,"gold")
    b.poly([(85,128),(52,122),(36,150),(28,184),(48,176),(60,188),(74,176),(85,188)],"night",bevel=4); folds(b,[[(58,130),(48,172)],[(72,132),(70,174)]],"night")
    b.poly([(85,74),(64,72),(52,86),(54,116),(66,132),(85,134)],"red",bevel=4,grad=1); b.poly([(85,76),(78,76),(78,132),(85,132)],"ivory",bevel=1.5); b.line([(66,76),(76,84),(76,130)],"gold",5); [b.rivets([(72,y)],"gold") for y in(92,102,112,122)]; b.poly([(68,70),(48,72),(42,86),(56,92),(68,82)],"gold",bevel=3); [b.line([(x,90),(x-1,97)],"gold",4) for x in range(44,58,3)]
    b.sym=None; [b.box(56+i*7,96,5,3,["blue","red","leaf"][i],bevel=1) for i in range(3)]; [b.ball(58+i*7,103,2.5,"gold") for i in range(3)]; b.sym="x"
    b.poly([(85,40),(72,42),(68,56),(74,70),(85,74)],"bone",bevel=4,grad=1); b.gem([(76,56),(82,54),(81,59),(77,60)],"red"); b.line([(80,66),(85,67)],"bone",1); b.poly([(85,62),(74,66),(66,64),(74,70),(85,68)],"ivory",bevel=1.5); b.poly([(85,28),(66,34),(62,42),(74,46),(85,46)],"night",bevel=3); b.line([(64,42),(85,45)],"gold",5); b.gem([(85,32),(80,37),(85,42)],"gold")
    def arm(L,A,w):
        a=Pix(130,90); a.limb([(10,44),(44,20),(74,30)],[5,5,4],"iron",rings=5); a.limb([(74,30),(92,44),(104,62)],[4,4,3],"brass",rings=5); a.ball(74,30,6,"gold"); a.ball(10,44,7,"gold")
        if w=="pen": a.poly([(98,54),(112,52),(116,74),(110,88),(102,76)],"gold",bevel=2,split=1); a.line([(109,64),(110,84)],"black",1); a.gem([(106,54),(110,58),(106,62),(102,58)],"red")
        else: a.box(94,56,24,14,"wood",c=2,bevel=2); a.box(90,68,32,14,"red",c=3,bevel=3); a.glow([(94,80),(118,80)],"red")
        return a
    o=[P_("body",b,(0,0),0,bob=(2,.3,0))]
    for i in range(3):
        for q in(-1,1): o.append(P_("arm%d%s"%(i,"lr"[q>0]),arm(0,0,"pen" if (i+(q>0))%2 else "stamp"),(q*40,-34+i*36),-1-i*.1,(10,44),sway=(.16,.3+.07*i,i*.3+(q>0)*.5),rest=[-.75,-.1,.5][i]*q,cast=q*(.7-.25*i),flip=q<0))
    g=Pix(200,200,"x"); 
    for i,(x,y) in enumerate(((20,60),(44,30),(76,12),(16,100))): g.poly(rot([(x-13,y-18),(x+13,y-18),(x+13,y+18),(x-13,y+18)],-.5+i*.17,(x,y)),"ivory",bevel=2); [g.line(rot([(x-9,y+d),(x+9-(d%3)*3,y+d)],-.5+i*.17,(x,y)),"wood",3) for d in(-12,-8,-4,0,4,8)]; g.line(rot([(x-9,y+13),(x-2,y+13)],-.5+i*.17,(x,y)),"red",4)
    return [P_("papers",g,(0,-20),-4,sway=(.06,.2,0),bob=(4,.25,0))]+o
@boss("yeduo")
def _():
    """叶铎: a priest whose god has stopped, burning from the hands up"""
    h=Pix(140,140,8); h.poly([(63,2),(76,2),(73,24),(66,24)],"brass",bevel=2); h.sym=16; h.poly([(69.5,14),(73,22),(69.5,32),(66,22)],"gold",bevel=2,split=1); h.sym=None; h.poly(ngon(69.5,69.5,48,40),"gold",bevel=3); h.cut(ngon(69.5,69.5,42,40)); h.sym=8; h.glow([(69.5,24),(69.5,27)],"fire")
    b=Pix(120,170,"x"); m="bone"
    b.poly([(60,60),(38,58),(28,100),(12,150),(8,166),(24,158),(34,169),(46,157),(60,168)],m,bevel=5); folds(b,[[(42,70),(32,120),(24,154)],[(52,72),(48,120),(44,154)]],m); b.poly([(60,60),(50,60),(48,120),(44,162),(60,152)],"red",bevel=3); b.line([(51,62),(49,120),(45,158)],"gold",5); [b.glow([(60,y),(53,y+4)],"gold",halo=False) for y in(84,100,116,132)]
    b.poly([(60,38),(40,40),(32,56),(38,82),(52,94),(60,96)],"prec",bevel=5,grad=1); b.line([(42,43),(35,57),(41,80),(53,91),(60,93)],"gold",5); b.poly([(60,48),(46,52),(48,70),(60,80)],"gold",bevel=2); b.gem([(60,52),(51,60),(60,74)],"cyan",rim="gold"); b.glow([(42,60),(44,76)],"cyan")
    b.poly([(42,36),(24,30),(6,42),(0,64),(14,76),(34,68),(44,52)],"prec",bevel=6,grad=1); b.line([(41,39),(25,34),(10,45),(4,63),(15,72),(32,65)],"gold",5); b.gem([(22,42),(30,51),(22,62),(14,51)],"cyan",rim="gold"); b.poly([(16,36),(4,14),(28,32)],"gold",bevel=2,split=1); b.poly([(44,90),(34,106),(42,124),(56,112),(60,96)],"prec",bevel=3); b.glow([(48,96),(44,114)],"cyan")
    hood(b,60,24,19,m,"gold","fire",6) if 0 else None
    b.sym=None; b.poly([(60,2),(46,-2),(36,16),(38,38),(50,48),(70,48),(82,38),(84,16),(74,-2)],m,bevel=5); b.poly([(47,12),(60,6),(73,12),(75,34),(60,48),(45,34)],"prec",bevel=4); b.gem([(49,24),(57,26),(55,30),(50,28)],"cyan"); b.gem([(71,24),(63,26),(65,30),(70,28)],"cyan"); b.poly([(60,16),(63,30),(60,46),(57,30)],"gold",bevel=1.5); b.glow([(50,33),(54,41)],"cyan"); b.glow([(70,33),(66,41)],"cyan"); b.poly([(60,-2),(66,8),(60,18),(54,8)],"gold",bevel=2,split=1)
    def arm():
        a=Pix(90,130); a.limb([(14,10),(24,34),(40,48)],[10,12,14],"prec"); a.poly([(28,38),(56,40),(50,66),(24,62)],"prec",bevel=3); a.line([(26,59),(49,63)],"gold",5); a.limb([(40,60),(46,76)],[6,5],"prec"); [a.limb([(42+i*4,76),(40+i*6,88),(44+i*5,96)],[2.5,2,1],"prec") for i in range(3)]
        for P,W,k in(([(46,84),(60,100),(50,124)],[9,8,1],"teal"),([(46,84),(34,104),(40,120)],[8,6,1],"teal"),([(46,84),(50,100),(46,116)],[6,5,1],"blue"),([(47,86),(48,96),(47,106)],[3,3,1],"ivory")): a.limb(P,W,k,base=4)
        return a
    return [P_("halo",h,(0,-62),-3,spin=.04),P_("arml",arm(),(-30,-32),1,(14,10),sway=(.12,.4,0),cast=1.1,flip=True),P_("body",b,(0,0),0,bob=(3,.4,0)),P_("armr",arm(),(30,-32),1,(14,10),sway=(.12,.4,.5),cast=-1.1)]
def compose(k,frame=0,t=0,cast=0,W=360,H=420):
    S=Image.new("RGBA",(W,H)); 
    for q in sorted(B[k](),key=lambda q:q["z"]):
        m=q["m"]; a=m.get("rest",0)+(m["spin"]*t*2*math.pi if "spin" in m else 0)+cast*m.get("cast",0); x,y=q["at"]; w=q["p"]; i=w.im(); px,py=q["pivot"]
        if m.get("flip"): i=i.transpose(0); px=w.w-px
        if "orbit" in m: r,sp,ph=m["orbit"]; u=(ph+sp*t)*2*math.pi; x+=r*math.cos(u); y+=r*math.sin(u)*.55
        if "push" in m: x+=m["push"][0]*cast; y+=m["push"][1]*cast
        d=int(max(w.w,w.h)*1.5)*2; c=Image.new("RGBA",(d,d)); c.paste(i,(round(d/2-px),round(d/2-py))); c=c.rotate(-math.degrees(a),0); S.alpha_composite(c.crop((0,0,d,d)),(0,0)) if 0 else S.paste(c,(round(W/2+x-d/2),round(H/2+y-d/2)),c)
    return S
# ---- shots: everything points right
def bolt(w,h,f):
    p=Pix(w,h); f(p); return p
def crescent(w,h,mat,col):
    p=Pix(w,h); c=h/2-.5; k=[(w-2+0*0,c)]; O=[(w*.98-(1-math.cos(a))*w*.86,c+math.sin(a)*(c-1)) for a in np.linspace(-1.5,1.5,17)]; I=[(w*.62-(1-math.cos(a))*w*.5,c+math.sin(a)*(c-2)) for a in np.linspace(1.4,-1.4,15)]; p.poly(O+I,mat,bevel=3,base=4); p.glow([(w*.88-(1-math.cos(a))*w*.76,c+math.sin(a)*(c-4)) for a in np.linspace(-1.3,1.3,15)],col,w=2,halo=False); return p
def sh_blade(p,w,h,mat,col,hilt="gold"):
    c=h//2; p.poly([(w-1,c),(w-10,1),(16,2),(16,h-3),(w-10,h-2)],mat,bevel=2.5,split=0); p.line([(17,c),(w-4,c)],mat,6); p.poly([(12,0),(17,0),(17,h-1),(12,h-1)],hilt,bevel=1); p.box(1,c-1,12,4,"red",bevel=1); p.gem([(14,c-2),(16,c),(14,c+2),(12,c)],col)
def sh_shard(p,w,h,mat,col): c=(h-1)/2; p.poly([(w-1,c),(w*.62,0),(4,h*.2),(0,c),(4,h*.8),(w*.62,h-1)],mat,bevel=2,base=4); p.glow([(5,c),(w-6,c)],col,halo=False)
def sh_feather(p,w,h,mat,col): c=h//2; p.poly([(w-1,c),(w*.75,1),(8,2),(0,c-1),(6,c),(0,c+2),(8,h-2),(w*.75,h-2)],mat,bevel=2,base=4); p.line([(4,c),(w-3,c)],"gold",5); [p.line([(x,c),(x-4,2)],mat,2) or p.line([(x,c),(x-4,h-3)],mat,1) for x in range(12,int(w*.8),6)]; p.gem([(w-8,c),(w-5,c-2),(w-1,c),(w-5,c+2)],col)
def sh_dot(p,w,h,col): c=(w-1)/2; p.gem([(0,c),(c,0),(w-1,c),(c,h-1)],col)
def sh_flame(p,w,h,mat,col): c=h/2; p.limb([(w*.72,c),(w*.4,c-1),(w*.18,c+2),(0,c)],[h*.42,h*.36,h*.2,.6],mat,base=4); p.gem(ngon(w*.72,c,h*.27,12),col)
def sh_page(p,w,h): p.poly([(0,2),(w-3,0),(w-1,h-3),(2,h-1)],"ivory",bevel=1.5,base=4); [p.line([(4,y),(w-6-(y%3)*2,y)],"wood",3) for y in range(3,h-4,3)]; p.gem([(w-6,h-6),(w-4,h-4),(w-6,h-2),(w-8,h-4)],"red")
def sh_pen(p,w,h): c=h//2; p.box(0,c-3,w-18,7,"black",c=2,bevel=2); p.box(w-22,c-4,6,9,"gold",bevel=1.5); p.poly([(w-17,c-4),(w-8,c-3),(w-1,c),(w-8,c+3),(w-17,c+4)],"gold",bevel=1.5); p.line([(w-10,c),(w-2,c)],"gold",1); p.gem([(4,c),(6,c-1),(8,c),(6,c+1)],"red")
def sh_stamp(p,w,h): c=h//2; p.ball(6,c,5,"wood"); p.box(8,c-3,w-20,7,"wood",bevel=2); p.box(w-14,1,8,h-2,"wood",c=2,bevel=2); p.box(w-7,2,7,h-4,"red",bevel=2); p.glow([(w-1,4),(w-1,h-5)],"red",halo=False)
def sh_wave(p,w,h,col): c=h/2-.5; [p.glow([(w-3-k*5-(1-math.cos(a))*w*.7,c+math.sin(a)*(c-1-k*4)) for a in np.linspace(-1.2,1.2,15)],col,w=2 if k==0 else 1,halo=False,on=False) for k in range(3)]
def sh_ingot(p,w,h): p.poly([(0,3),(w-5,0),(w-1,h//2),(w-5,h-1),(0,h-4)],"copper",bevel=2); p.poly([(6,4),(w-8,3),(w-5,h//2),(w-8,h-4),(6,h-5)],"red",bevel=2,base=5); p.glow([(8,h//2),(w-7,h//2)],"fire",w=2,halo=False)
def sh_coin(p,w,h): c=(w-1)/2; p.poly(ngon(c,c,c,20),"gold",bevel=2.5); p.poly(ngon(c,c,c-4,16),"night",bevel=1); p.gem([(c,3),(c+3,c),(c,h-4),(c-3,c)],"gold"); p.glow([(5,c),(w-6,c)],"gold",halo=False)
def sh_fork(p,w,h): c=h//2; p.box(0,c-2,w-20,5,"wood",bevel=1.5); p.poly([(w-21,c-3),(w-14,1),(w-1,1),(w-1,3),(w-12,4),(w-12,c-1),(w-1,c-1),(w-1,c+1),(w-12,c+1),(w-12,h-5),(w-1,h-4),(w-1,h-2),(w-14,h-2),(w-21,c+3)],"steel",bevel=1.2,base=4)
def sh_hand(p,w,h): c=h//2; p.poly([(w-1,c),(w-12,1),(w-16,c),(w-12,h-2)],"gold",bevel=2); p.poly([(w-14,c-2),(w-14,c+2),(8,c+3),(8,c-3)],"prec",bevel=1.5,base=4); p.ball(6,c,5,"gold"); p.glow([(10,c),(w-6,c)],"cyan",halo=False)
SH={"shard":(38,14,lambda p,w,h:sh_shard(p,w,h,"violet","violet")),"vdot":(13,13,lambda p,w,h:sh_dot(p,w,h,"violet")),"page":(26,20,sh_page),"cdot":(11,11,lambda p,w,h:sh_dot(p,w,h,"cyan")),"bookblade":(72,15,lambda p,w,h:sh_blade(p,w,h,"ivory","cyan")),
 "fork":(56,17,sh_fork),"seed":(17,17,lambda p,w,h:(p.ball(8,8,8,"flesh"),p.gem([(5,8),(8,5),(11,8),(8,11)],"gold"))),"tooth":(20,11,lambda p,w,h:p.poly([(0,1),(w-1,5),(0,9)],"ivory",bevel=2,base=4)),"kingblade":(72,15,lambda p,w,h:sh_blade(p,w,h,"steel","red")),"rdot":(13,13,lambda p,w,h:sh_dot(p,w,h,"red")),"slash":(24,60,lambda p,w,h:p.stamp(crescent(w,h,"crimson","red"),0,0)),
 "feather":(50,15,lambda p,w,h:sh_feather(p,w,h,"bone","gold")),"gdot":(13,13,lambda p,w,h:sh_dot(p,w,h,"gold")),"sound":(26,48,lambda p,w,h:sh_wave(p,w,h,"red")),"word":(18,9,lambda p,w,h:(p.box(0,0,w,h,"iron",c=2,bevel=1.5),p.glow([(3,4),(w-4,4)],"red",w=2,halo=False))),
 "ember":(24,16,lambda p,w,h:sh_flame(p,w,h,"red","fire")),"ingot":(34,15,sh_ingot),"fdot":(13,13,lambda p,w,h:sh_dot(p,w,h,"fire")),"hand":(56,15,sh_hand),"fireslash":(28,68,lambda p,w,h:p.stamp(crescent(w,h,"red","fire"),0,0)),"coin":(23,23,sh_coin),"pen":(50,13,sh_pen),"stamp":(34,26,sh_stamp),"ink":(16,11,lambda p,w,h:sh_flame(p,w,h,"night","red")),
 "tealslash":(26,60,lambda p,w,h:p.stamp(crescent(w,h,"teal","cyan"),0,0)),"tealflame":(26,16,lambda p,w,h:sh_flame(p,w,h,"teal","cyan")),"knightblade":(84,19,lambda p,w,h:sh_blade(p,w,h,"steel","fire"))}
SHCOL={"shard":"violet","vdot":"violet","page":"white","cdot":"cyan","bookblade":"cyan","fork":"white","seed":"gold","tooth":"white","kingblade":"red","rdot":"red","slash":"red","feather":"gold","gdot":"gold","sound":"red","word":"red","ember":"fire","ingot":"fire","fdot":"fire","hand":"cyan","fireslash":"fire","coin":"gold","pen":"gold","stamp":"red","ink":"red","tealslash":"cyan","tealflame":"cyan","knightblade":"fire"}
def burst(w,n=8,seed=3):
    """explosion in clean steps: white star, fire petals, then curling smoke"""
    rng=np.random.default_rng(seed); F=[]; c=w/2; P=[(rng.uniform(0,2*math.pi),rng.uniform(.35,1),rng.uniform(.6,1.15)) for _ in range(13)]
    for i in range(n):
        t=i/(n-1); p=Pix(w,w); R=c*.9
        for a,q,k in P:
            d=R*q*(t**.55)*.72; r=R*.36*k*(math.sin(min(1,t*1.5+.25)*math.pi*.62))*(1-max(0,t-.55)*1.7); x,y=c+d*math.cos(a),c+d*math.sin(a)-t*t*w*.06
            if r<1.5: continue
            p.ball(x,y,r,"night" if t>.62 else "iron" if t>.42 else "red")
        if t<.75:
            for a,q,k in P: d=R*q*(t**.55)*.6; r=R*.27*k*(1-t*1.25); x,y=c+d*math.cos(a+.2),c+d*math.sin(a+.2); r>1.5 and p.gem(ngon(x,y,r,12),"fire")
        if t<.34:
            r=R*(.55+t*1.2); p.gem([(c+(r if j%2==0 else r*.36)*math.cos(j*math.pi/8+.2),c+(r if j%2==0 else r*.36)*math.sin(j*math.pi/8+.2)) for j in range(16)],"gold"); p.gem(ngon(c,c,r*.34,14),"white")
        for a,q,k in P[:9]: d=R*(.35+.65*t)*k*.95; x,y=c+d*math.cos(a+1),c+d*math.sin(a+1); s=max(0,3-3.4*t); s>.8 and p.gem([(x-s,y),(x,y-s),(x+s,y),(x,y+s)],"fire")
        F.append(p.im())
    return F
def bursts(out,dump):
    Q="/projectiles/sfl/"
    for n,w,kw in(("sflburst",80,dict(snd="grenade1")),("sflburstbig",176,dict(snd="grenadeblast2")),("sflfootboom",80,dict(snd="grenade1",power=16,damagePoly=[[-24,-8],[-12,-24],[12,-24],[24,-8],[24,8],[12,24],[-12,24],[-24,8]],damageRepeatTimeout=1,piercing=True,knockback=25,damageKind="default"))):
        F=burst(w); S=Image.new("RGBA",(w*len(F),w)); [S.paste(f,(i*w,0)) for i,f in enumerate(F)]; S.save(out+Q+n+".png"); dump({"frameGrid":{"size":[w,w],"dimensions":[len(F),1],"names":[[str(i) for i in range(len(F))]]}},out,Q+n+".frames"); snd=kw.pop("snd")
        dump({"projectileName":n,"image":n+".png","animationCycle":.55,"frameNumber":len(F),"physics":"laser","speed":0,"power":0,"timeToLive":.54,"lightColor":[255,160,80],"fullbright":True,**({} if "power" in kw else {"damageType":"NoDamage"}),**kw,"periodicActions":[{"time":0,"repeat":False,"action":"sound","options":["/sfx/gun/%s.ogg"%snd]}]},out,Q+n+".projectile")
def shots(out,dump):
    Q="/projectiles/sfl/"; done=set()
    def put(n,F,**k):
        w,h=F[0].size; S=Image.new("RGBA",(w*len(F),h)); [S.paste(f,(i*w,0)) for i,f in enumerate(F)]; S.save(out+Q+n+".png"); dump({"frameGrid":{"size":[w,h],"dimensions":[len(F),1],"names":[[str(i) for i in range(len(F))]]}},out,Q+n+".frames")
        dump({"projectileName":n,"image":n+".png","frameNumber":len(F),"animationCycle":.5,"physics":"laser","fullbright":True,"damageKind":"plasma","speed":0,"power":0,"timeToLive":1,**k},out,Q+n+".projectile")
    for n,(w,h,f) in SH.items():
        p=Pix(w,h); f(p,w,h); g=GLOW[SHCOL[n]]; a,b=w/2*.86,h/2*.72
        tr=lambda sz,t,v:{"type":"textured","image":"/projectiles/sfl/sflspark_%s.png"%SHCOL[n],"size":sz,"fade":.9,"destructionAction":"shrink","destructionTime":t,"timeToLive":t*.3,"layer":"back","fullbright":True,"initialVelocity":[0,0],"variance":{"position":[.4,.4],"initialVelocity":[v,v],"rotation":180}}
        put("sfls_"+n,[p.im()],physics="bullet",speed=30,power=9,timeToLive=3,lightColor=[int(c*.55) for c in g[1]],damagePoly=[[-a,-b],[a,-b],[a,b],[-a,b]],
          periodicActions=[{"time":.05,"action":"particle","specification":tr(.7,.35,1)}],actionOnReap=[{"action":"loop","count":7,"body":[{"action":"particle","specification":tr(1,.4,7)}]}],hydrophobic=True)
    for c,g in GLOW.items():
        q=Image.new("RGBA",(7,7)); d=ImageDraw.Draw(q); d.polygon([(3,0),(6,3),(3,6),(0,3)],fill=(*g[1],255)); d.polygon([(3,2),(4,3),(3,4),(2,3)],fill=(*g[3],255)); q.save(out+Q+"sflspark_%s.png"%c)
    for c in sorted({v["shots"]["col"] for v in SPEC.values()}):
        g=GLOW[c]; lt=[int(x*.6) for x in g[1]]
        F=[]          # column of light with a carved foot
        for i,(o,m,k) in enumerate(((3,1,0),(9,5,2),(16,10,5),(15,9,4),(11,5,1),(5,1,0))):
            p=Image.new("RGBA",(48,208)); d=ImageDraw.Draw(p)
            for w,cc in((o,g[0]),(int(o*.78),g[1]),(m,g[2]),(k,g[3])):
                if w: d.polygon([(24-w,207),(24-w,26+(16-o)*3),(24,2+(16-o)*3),(23+w,26+(16-o)*3),(23+w,207)],fill=(*cc,255))
            for y in range(30+i*6,200,34): d.polygon([(24-o-5,y+8),(24-o,y),(24-o,y+16)],fill=(*g[2],255)); d.polygon([(23+o+5,y+8),(23+o,y),(23+o,y+16)],fill=(*g[2],255))
            d.polygon([(24-o-8,207),(24-o,190),(23+o,190),(23+o+8,207)],fill=(*g[1],255)); d.polygon([(24-o,207),(24-o//2,196),(23+o//2,196),(23+o,207)],fill=(*g[3],255)); F.append(p)
        put("sflpillar_"+c,F,animationCycle=.5,timeToLive=.5,power=14,lightColor=lt,piercing=True,damageRepeatTimeout=2,damagePoly=[[-13,-104],[13,-104],[13,90],[-13,90]],periodicActions=[{"time":0,"repeat":False,"action":"sound","options":["/sfx/projectiles/blast_small_fire%d.ogg"%i for i in(1,2,3)]}])
        F=[]
        for i in range(7):
            p=Image.new("RGBA",(160,160)); d=ImageDraw.Draw(p); r=12+i*10; w=[8,8,7,6,4,3,1][i]; d.ellipse([80-r,80-r,79+r,79+r],outline=(*g[1],255),width=w); d.ellipse([80-r+1,80-r+1,79+r-1,79+r-1],outline=(*g[2],255),width=max(1,w-3)); d.ellipse([80-r+2,80-r+2,79+r-2,79+r-2],outline=(*g[3],255),width=max(1,w-6)); 
            for a in range(12): x,y=80+(r+4+i)*math.cos(a*math.pi/6),80+(r+4+i)*math.sin(a*math.pi/6); s=max(1,5-i//2); d.polygon([(x-s,y),(x,y-s),(x+s,y),(x,y+s)],fill=(*g[2],255))
            F.append(p)
        put("sflring_"+c,F,animationCycle=.45,timeToLive=.45,lightColor=lt,damageType="NoDamage")
        F=[]
        for i in range(5):
            p=Image.new("RGBA",(96,96)); d=ImageDraw.Draw(p); r=40-i*7; k=(g[2],g[1],g[1],g[0],g[0])[i]
            for a in range(8): b=a*math.pi/4+i*.12; x,y=48+r*math.cos(b),48+r*math.sin(b); d.polygon([(x,y),(48+r*.42*math.cos(b+.39),48+r*.42*math.sin(b+.39)),(48+r*.2*math.cos(b),48+r*.2*math.sin(b)),(48+r*.42*math.cos(b-.39),48+r*.42*math.sin(b-.39))],outline=(*k,255))
            F.append(p)
        put("sflghost_"+c,F,animationCycle=.4,timeToLive=.4,damageType="NoDamage",lightColor=lt)
        F=[]
        for i in range(4):
            p=Image.new("RGBA",(32,18)); d=ImageDraw.Draw(p); u=abs(2-i)*2; d.polygon([(6,2+u//2),(26,2+u//2),(16,12+u//2)],fill=(*g[1],255)); d.polygon([(11,4+u//2),(21,4+u//2),(16,9+u//2)],fill=(*g[3],255)); d.line([(1,16),(30,16)],fill=(*g[2],255)); F.append(p)
        put("sflmark_"+c,F,animationCycle=.4,damageType="NoDamage",lightColor=lt)
        F=[]
        for i in range(3):
            p=Image.new("RGBA",(288,7)); d=ImageDraw.Draw(p); [d.polygon([(x+i*4,0),(x+9+i*4,3),(x+i*4,6),(x+4+i*4,3)],fill=(*g[2 if x%24 else 3],255)) for x in range(0,276,12)]; F.append(p)
        put("sflaim_"+c,F,animationCycle=.18,damageType="NoDamage")
        F=[]
        for i in range(4):
            p=Image.new("RGBA",(8,16)); d=ImageDraw.Draw(p); d.polygon([(4,i*2),(6-i//2,8),(4,15-i),(2+i//2,8)],fill=(*g[2-(i>2)],255)); F.append(p)
        put("sflmote_"+c,F,animationCycle=.6,timeToLive=.6,speed=9,damageType="NoDamage",lightColor=lt)
        F=[]
        for i in range(4):
            p=Image.new("RGBA",(56,48)); d=ImageDraw.Draw(p); q=[(4,47),(12,30-i%2*4),(8,18+i),(24,24),(28,4+i*2),(40,20),(50,14+i%3*3),(55,47)]; d.polygon(q,fill=(*g[0],255)); d.polygon([(x*.8+7,y*.78+10.5) for x,y in q],fill=(*g[1],255)); d.polygon([(x*.58+17,y*.55+21) for x,y in q],fill=(*g[2],255)); d.polygon([(x*.3+32,y*.3+33) for x,y in q],fill=(*g[3],255)); F.append(p)
        put("sflsurge_"+c,F,animationCycle=.2,timeToLive=1.7,speed=30,power=13,piercing=True,lightColor=lt,damageRepeatTimeout=1,damagePoly=[[-18,-24],[24,-24],[20,8],[-10,8]],knockback=20,flippable=True)
    F=[]
    for i in range(4):
        p=Image.new("RGBA",(32,208)); d=ImageDraw.Draw(p)
        for y in range(-8+i*4,208,16): d.polygon([(16,y),(19,y+4),(16,y+8),(13,y+4)],fill=(255,236,190,230))
        d.line([(6,207),(6,196)],fill=(255,210,130,255)); d.line([(25,207),(25,196)],fill=(255,210,130,255)); d.line([(6,207),(25,207)],fill=(255,240,200,255)); F.append(p)
    put("sflpillarwarn",F,animationCycle=.2,damageType="NoDamage")
M=lambda m,phase=1,**k:{"move":m,"phase":phase,**k}
N="/sfx/npc/boss/"
SPEC={ # name shown, health, half size of the hit box in blocks, shots, attacks, sounds
 "watcher":dict(title="守夜人",hp=1500,box=(4,8),hover=12,speed=11,shots=dict(main="shard",small="vdot",big="shard",lob="shard",col="violet"),attacks=[M("fan",n=4),M("clock"),M("pillars",n=4),M("rain",2),M("spiral",2),M("clock",3,every=.045)],snd=("crystalboss_spawncharge","crystalboss_pain1","crystalboss_death")),
 "librarian":dict(title="档案守卫",hp=1300,box=(8,6),hover=13,speed=13,shots=dict(main="page",small="cdot",big="bookblade",col="cyan"),attacks=[M("throw",part="blade",shot="sfls_bookblade"),M("fan",n=6,gap=.2,speed=26),M("rain",hole=1),M("sweep",2),M("spiral",2,shot="sfls_page",arms=2),M("close",3)],snd=("cultistboss_beamwindup","cultistboss_blink","guardian_death_explosion")),
 "gourmet":dict(title="猎主",hp=1500,box=(9,8),hover=11,speed=9,shots=dict(main="fork",small="tooth",big="fork",lob="seed",col="green"),attacks=[M("lob"),M("fan",n=2,rounds=3,gap=.24,speed=40),M("inhale",shot="sfls_tooth"),M("pillars",n=5),M("rain",2),M("slam",2)],snd=("dragonboss_roar","dragonboss_fireball1","dragonboss_death")),
 "king":dict(title="无名王",hp=1700,box=(5,9),hover=10,speed=14,shots=dict(main="slash",small="rdot",big="kingblade",lob="rdot",col="red"),attacks=[M("fan",n=1,gap=.3,rounds=3,every=.5,speed=38,power=12),M("dash",n=2,trail=True),M("rain"),M("slam",2),M("halves",2),M("clock",3,shot="sfls_kingblade")],snd=("guardian_delayedshot_charge1","cultistboss_blink","guardian_death_explosion")),
 "echo":dict(title="克鲁艾克斯的回声",hp=1800,box=(7,8),hover=14,speed=12,shots=dict(main="feather",small="gdot",big="feather",col="gold"),attacks=[M("fan",n=7,gap=.15,rounds=2),M("ring"),M("sweep",beams=2),M("pillars",2,sweep=True,n=7,every=.16),M("rain",2),M("close",3)],snd=("dragonboss_roar_reverb","dragonboss_flap1","dragonboss_death")),
 "speaker":dict(title="零号",hp=1900,box=(9,9),hover=13,speed=10,shots=dict(main="sound",small="word",big="word",lob="rdot",col="red"),attacks=[M("ring",shot="sfls_word",n=26,hole=4),M("fan",n=2,gap=.34,rounds=3,speed=24,power=11),M("slam",n=1),M("sweep",2,beams=2,**{"from":[0,3]}),M("spiral",2,arms=3),M("call",2,type="sfldrone",n=2),M("halves",3)],snd=("apeboss_glitch1","apeboss_stage1_attack1","apeboss_death")),
 "yeduo":dict(title="叶铎（先驱者战甲）",hp=1600,box=(5,8),hover=11,speed=15,shots=dict(main="tealslash",small="cdot",big="tealflame",lob="tealflame",col="cyan"),attacks=[M("fan",n=1,gap=.32,rounds=3,speed=34,power=11),M("dash",n=2,trail=True),M("ring",shot="sfls_tealflame"),M("pillars",2),M("blink",2),M("spiral",3)],snd=("guardian_delayedshot_charge1","cultistboss_sphere_attack","guardian_death_explosion")),
 "forge":dict(title="铸炉之心",hp=2300,box=(8,9),hover=13,speed=9,shots=dict(main="ember",small="fdot",big="ingot",lob="ingot",col="fire"),attacks=[M("slam",n=2),M("lob",n=7),M("ring",n=24),M("rain",2,step=5),M("call",2,type="sfldrone",n=3),M("pillars",2,sweep=True,n=8,every=.2),M("spiral",3,arms=4)],snd=("dragonboss_blockbuster_start","dragonboss_fireball3","dragonboss_explosion")),
 "shadow":dict(title="衡律之影",hp=2400,box=(5,8),hover=9,speed=16,shots=dict(main="hand",small="cdot",big="hand",col="cyan"),attacks=[M("blink"),M("clock",every=.05),M("dash",n=2,trail=True),M("close",2),M("sweep",2,beams=3),M("spiral",3,arms=4,step=-.2)],snd=("cultistboss_recharge","cultistboss_blink","crystalboss_death")),
 "lastknight":dict(title="终律骑士",hp=2500,box=(6,9),hover=9,speed=15,shots=dict(main="fireslash",small="fdot",big="knightblade",lob="ember",col="fire"),attacks=[M("slam",n=2,speed=36),M("dash",n=2,trail=True,speed=70),M("fan",n=1,gap=.34,rounds=3,speed=40,power=13),M("rain",2,step=5),M("pillars",2,sweep=True,n=9,every=.14),M("ring",3,shot="sfls_ember")],snd=("guardian_floorhazard_fire","dragonboss_fireball5","guardian_death_explosion")),
 "heng":dict(title="衡律",hp=3000,box=(8,12),hover=17,speed=10,shots=dict(main="coin",small="gdot",big="coin",col="gold"),attacks=[M("halves"),M("ring",n=26),M("clock",n=16,r=17),M("close",2),M("sweep",2,beams=4,power=7),M("spiral",2,arms=5),M("rain",3,step=4)],snd=("cultistboss_sphere_transform","cultistboss_sphere_attack","guardian_death_explosion")),
 "general":dict(title="将军",hp=2800,box=(8,10),hover=13,speed=13,shots=dict(main="pen",small="ink",big="stamp",lob="ink",col="red"),attacks=[M("fan",n=5,gap=.12,rounds=3,speed=42),M("rain",step=5.4,power=14),M("spiral",shot="sfls_page",arms=3),M("clock",2,shot="sfls_pen"),M("pillars",2,sweep=True,n=9,every=.14),M("halves",3),M("lob",3,n=9)],snd=("dragonboss_alarmbells","apeboss_missile","apeboss_death")),
}
def run(out,dump):
    import os; D="/monsters/sfl/"; shots(out,dump); s=lambda v:{"baseValue":v}
    for k,sp in SPEC.items():
        rig=B[k](); parts={}; T={"all":{"interpolated":True}}; conf=[]; n="titan_"+k
        for q in rig:
            p,m=q["p"],dict(q["m"]); px,py=q["pivot"]; F=pulse(p); w,h=p.w,p.h; flip=m.pop("flip",False)
            if flip: px=w-px
            lit=bool(p.l[...,3].any())
            for t,i in(("",0),("_l",1)):
                if i and not lit: continue
                S=Image.new("RGBA",(w*(4 if i else 1),h)); [S.paste(F[j][i].transpose(0) if flip else F[j][i],(j*w,0)) for j in range(4 if i else 1)]; S.save(out+D+n+"_"+q["name"]+t+".png")
                dump({"frameGrid":{"size":[w,h],"dimensions":[4 if i else 1,1],"names":[["1","2","3","4"][:4 if i else 1]]}},out,D+n+"_"+q["name"]+t+".frames"); im=D+n+"_"+q["name"]+t+".png:"
                pr={"centered":True,"zLevel":q["z"]*10+i*.5,"offset":[(w/2-px)/8,(py-h/2)/8],"transformationGroups":[q["name"],"all"],"fullbright":True}
                parts[q["name"]+t]={"properties":pr,"partStates":{"glow":{x:{"properties":{"image":im+("<frame>" if i else "1")}} for x in("idle","warn")}}}
            T[q["name"]]={"interpolated":True}
            for a in("bob","orbit"): 
                if a in m: m[a]=[m[a][0]/8,*m[a][1:]]
            if "push" in m: m["push"]=[m["push"][0]/8,-m["push"][1]/8]
            if "hang" in m: m["hang"]=[m["hang"][0]/8,m["hang"][1],m["hang"][2]/8]
            if "rest" in m: m["rest"]=-m["rest"]
            conf.append({"name":q["name"],"at":[q["at"][0]/8,-q["at"][1]/8],"m":m})
        a,b,c=sp["snd"]; f=lambda x:[N+x+".ogg"]
        dump({"globalTagDefaults":{},"animatedParts":{"stateTypes":{"glow":{"default":"idle","states":{"idle":{"frames":4,"cycle":1.3,"mode":"loop"},"warn":{"frames":4,"cycle":.24,"mode":"loop"}}}},"parts":parts},"transformationGroups":T,"particleEmitters":{},"lights":{"core":{"active":True,"position":[0,0],"color":[int(70+x*.35) for x in GLOW[sp["shots"]["col"]][2]]}},
          "sounds":{"warn":f(a),"fire":f(b),"break":f(c),"burst":["/sfx/projectiles/blast_small1.ogg","/sfx/projectiles/blast_small2.ogg"],"tick":["/sfx/gun/plasma_ar1.ogg"],"dash":f("cultistboss_blink"),"slam":["/sfx/objects/rock_crumble2.ogg"]}},out,D+n+".animation")
        dump({"name":"sfl"+n+"body","category":"sfl"+n,"type":"body","frames":{q["name"]:n+"_"+q["name"]+".png" for q in rig}},out,D+n+"body.monsterpart"); x,y=sp["box"]; box=[[-x*.6,-y],[x*.6,-y],[x,-y*.4],[x,y*.5],[x*.5,y],[-x*.5,y],[-x,y*.5],[-x,-y*.4]]; sh={a:("sfls_"+b if a!="col" else b) for a,b in sp["shots"].items()}
        dump({"type":"sfl"+n,"shortdescription":sp["title"],"description":sp["title"],"categories":["sfl"+n],"parts":["body"],"animation":n+".animation","dropPools":[],"baseParameters":{"scripts":["/monsters/sfl/titan.lua","/scripts/sfl/scale.lua"],"scriptDelta":1,"boss":True,**({"animationScripts":["/monsters/sfl/tagline.lua"]} if n=="titan_yeduo" else {}),"rig":conf,"attacks":sp["attacks"],"shots":sh,"hover":sp["hover"],"speed":sp["speed"],
          "metaBoundBox":[-26,-26,26,28],"scale":1.0,"bodyMaterialKind":"robotic","knockoutTime":.05,"knockoutEffect":"","deathParticles":"","knockoutAnimationStates":{},"healthLevelFunction":"sflflat","powerLevelFunction":"sflflat",
          "movementSettings":{"collisionPoly":box,"mass":50,"gravityEnabled":False,"collisionEnabled":False,"flySpeed":20,"airForce":200},"touchDamage":{"poly":box,"damage":15,"teamType":"enemy","damageSourceKind":"default","statusEffects":[],"knockback":25},
          "statusSettings":{"statusProperties":{"targetMaterialKind":"robotic"},"appliesEnvironmentStatusEffects":False,"appliesWeatherStatusEffects":False,"minimumLiquidStatusEffectPercentage":1,"primaryScriptSources":["/stats/sfl/raider_primary.lua"],"primaryScriptDelta":1,
            "stats":{"maxHealth":s(sp["hp"]),"protection":s(0),"healthRegen":s(0),"powerMultiplier":s(1),"knockbackThreshold":s(1000),"stunImmunity":s(1)},"resources":{"stunned":{"deltaValue":-1,"initialValue":0},"health":{"maxStat":"maxHealth","deltaStat":"healthRegen","defaultPercentage":100}}},
          "mouthOffset":[0,0],"feetOffset":[0,-y],"capturable":False}},out,D+n+".monstertype")
if __name__=="__main__":
    import sys
    if sys.argv[1:]==["shots"]:
        L=[]
        for n,(w,h,f) in SH.items(): p=Pix(w,h); f(p,w,h); L.append(p.im())
        sheet(L,k=4,p="/tmp/shots.png"); sys.exit()
    if sys.argv[1:]==["burst"]: sheet(burst(80)+burst(176)[1::2],k=2,p="/tmp/burst.png"); sys.exit()
    K=sys.argv[1:] or list(B); sheet([compose(k) for k in K],k=2,p="/tmp/bosses.png")
