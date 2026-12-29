"""Story objects, painted here so that they match each other. Every sheet has an idle and a used frame."""
import json,os
from PIL import Image,ImageDraw
from pix import *
P={}
SPACES={}   # 图比占的格子大的物件：只占列出来的格子，图照画
def prop(name,w,h,anchors=("bottom",)):
    def f(fn): P[name]=(w,h,fn,anchors); return fn
    return f
# each painter gets (p, u): p = pix.Pix of w x h blocks, u = the used frame
def screen(p,x,y,w,h,col,rows=(),frame="iron"):
    """bent glass with text lines"""
    p.box(x,y,w,h,frame,c=2,bevel=2); p.box(x+2,y+2,w-4,h-4,"black",bevel=1,base=1); g=GLOW[col]
    for i,(l,v) in enumerate(rows): q=[(x+4+v,y+4+i*3),(x+4+v+l,y+4+i*3)]; p.glow(q,col,halo=False)
def feet(p,x,y,w,mat="iron"): p.poly([(x,y+5),(x+4,y),(x+w-5,y),(x+w-1,y+5)],mat,bevel=2)
@prop("sflblackbox",3,3)
def _(p,u):
    p.box(0,16,24,8,"iron",c=2,bevel=2); [p.box(x,14,4,10,"steel",c=1,bevel=2) for x in(1,19)]; p.gem([(11,18),(14,18),(14,20),(11,20)],"green" if u else "red")
    if u: p.poly([(5,15),(18,15),(16,17),(7,17)],"black",bevel=1); return
    p.poly([(4,15),(4,6),(7,3),(17,3),(20,6),(20,15)],"copper",bevel=3,grad=1); p.box(4,8,17,5,"black",bevel=1); p.glow([(6,10),(10,10)],"red",halo=False); p.gem([(14,10),(16,9),(18,10),(16,12)],"gold"); p.limb([(8,4),(9,1),(15,1),(16,4)],[1.4,1.4,1.4,1.4],"steel")
@prop("sflconsole",4,4)
def _(p,u):
    c="green" if u else "cyan"; p.poly([(6,31),(8,18),(23,18),(25,31)],"iron",bevel=3); p.poly([(0,20),(4,14),(27,14),(31,20),(29,23),(2,23)],"steel",bevel=2.5); [p.gem([(x,17),(x+1,16),(x+2,17),(x+1,18)],q) for x,q in((6,"red"),(10,c),(14,c),(18,"gold"),(23,c))]
    screen(p,3,0,26,14,c,((13,0),(8,2),(15,0),)); p.line([(4,1),(27,1)],"gold",5); p.box(12,24,8,5,"black",bevel=1); p.glow([(14,26),(17,26)],c,halo=False)
@prop("sflterminal",3,4)
def _(p,u):
    c="blue" if u else "gold"; feet(p,3,26,18); p.poly([(8,27),(7,15),(16,15),(15,27)],"iron",bevel=2.5); p.box(9,18,5,6,"brass",c=1,bevel=1.5); p.poly([(1,15),(1,4),(4,0),(19,0),(22,4),(22,15)],"iron",bevel=3); p.box(3,3,18,11,"black",bevel=1); [p.glow([(5,y),(5+l,y)],c,halo=False) for y,l in((5,9),(8,12),(11,6))]; p.gem([(18,11),(19,10),(20,11),(19,12)],"green" if u else "red"); p.limb([(19,1),(21,-2)],[1.2,1],"steel",n=4)
@prop("sflpad",2,1)
def _(p,u): p.poly([(0,7),(2,3),(13,3),(15,7)],"iron",bevel=2); p.glow([(4,5),(11,5)],"blue" if u else "cyan",halo=False)
@prop("sflsocket",4,5)
def _(p,u):
    p.poly([(1,39),(1,6),(6,0),(25,0),(30,6),(30,39)],"steel",bevel=4,grad=1); p.box(5,4,22,30,"iron",c=3,bevel=3); p.box(9,7,14,24,"black",c=2,bevel=2); [p.box(x,y,4,5,"brass",bevel=1.5) for x in(7,21) for y in(9,24)]
    if u: p.gem([(15.5,8),(20,13),(20,25),(15.5,30),(11,25),(11,13)],"cyan"); p.line([(12,18),(19,18)],"brass",4)
    else: [p.line([(x,28),(x,30)],"brass",5) for x in(13,16,19)]
    p.glow([(8,36),(23,36)],"green" if u else "red",halo=False); p.rivets([(3,8),(27,8),(3,34),(27,34)],"steel")
@prop("sflcell",2,3)
def _(p,u):
    if u: return
    p.box(2,1,12,5,"steel",c=1,bevel=2); p.box(2,18,12,6,"steel",c=1,bevel=2); p.box(4,5,8,14,"black",bevel=1); p.gem([(7.5,5),(11,9),(11,15),(7.5,19),(4,15),(4,9)],"cyan"); p.line([(3,6),(3,17)],"brass",5); p.line([(12,6),(12,17)],"brass",3); p.limb([(5,1),(7.5,-1),(10,1)],[1,1,1],"iron",n=4)
@prop("sflgyro",3,3)
def _(p,u):
    if u: return
    p.poly(ngon(11.5,12,11.4,20),"brass",bevel=3); p.cut(ngon(11.5,12,7.6,18)); p.poly(rot(ngon(11.5,12,9.8,18,ry=3.4),.6,(11.5,12)),"steel",bevel=1.5); p.poly(rot(ngon(11.5,12,7,14,ry=1.6),.6,(11.5,12)),"black",bevel=1); p.ball(11.5,12,4.2,"gold"); p.gem(ngon(11.5,12,2.2,8),"gold"); [p.box(x,y,4,3,"gold",bevel=1) for x,y in((10,0),(10,21))]
@prop("sflcoupler",3,2)
def _(p,u):
    if u: return
    p.limb([(1,8),(22,8)],[3.5,3.5],"copper",rings=3); [p.box(x,1,6,14,"steel",c=2,bevel=2) for x in(3,15)]; p.box(9,4,6,9,"iron",bevel=2); p.gem([(12,5),(14,8),(12,11),(10,8)],"green")
@prop("sflrod",4,2)
def _(p,u):
    if u: return
    p.box(4,5,24,8,"black",bevel=1); p.glow([(6,9),(25,9)],"violet",w=3); [p.box(x,3,5,12,"steel",c=1,bevel=2) for x in(0,13,26)]; p.gem([(15,7),(17,9),(15,11),(13,9)],"violet")
@prop("sflgate",2,7)
def _(p,u):
    if u: p.box(0,0,16,6,"iron",c=1,bevel=2); p.glow([(4,2),(11,2)],"green",halo=False); return
    p.box(0,0,16,56,"steel",bevel=2)
    for y in range(3,53,10): p.box(2,y,12,8,"steel",c=2,bevel=2,base=4 if y%20<10 else 3)
    p.box(4,20,8,17,"iron",c=2,bevel=2); p.glow([(7,23),(7,33)],"red",w=2); p.line([(0,18),(15,18)],"gold",4); p.line([(0,38),(15,38)],"gold",4)
@prop("sflbiggate",3,12)
def _(p,u):
    if u: p.box(0,0,24,7,"iron",c=2,bevel=2); p.glow([(6,3),(17,3)],"green",halo=False); return
    p.box(0,0,24,96,"steel",bevel=3)
    for y in(3,17,69,83): p.box(3,y,18,12,"steel",c=3,bevel=2.5,base=4); p.rivets([(5,y+3),(17,y+8)],"steel")
    p.box(1,32,22,34,"iron",c=2,bevel=3); [p.poly([(x,33),(x+4,33),(x+1,37),(x-3,37)],"gold",bevel=1) for x in range(5,20,7)]; [p.poly([(x,61),(x+4,61),(x+1,65),(x-3,65)],"gold",bevel=1) for x in range(5,20,7)]; p.poly(ngon(11.5,49,8,16),"steel",bevel=2); p.gem([(11.5,44),(15,49),(11.5,54),(8,49)],"red",rim="iron")
@prop("sfllocker",3,5)
def _(p,u):
    p.box(0,0,24,40,"steel",c=2,bevel=2.5); feet(p,1,35,22,"iron")
    if u: p.box(3,3,9,31,"black",bevel=1); p.line([(4,12),(10,12)],"steel",3); p.poly([(5,14),(10,14),(10,25),(5,24)],"red",bevel=1.5); p.limb([(7,13),(7,10)],[.8,.8],"steel",n=3); p.poly([(1,3),(-2,5),(-2,34),(1,33)],"steel",bevel=1)
    else: p.box(2,3,10,31,"steel",c=1,bevel=2,base=4); [p.line([(4,y),(9,y)],"steel",1) for y in(7,9,11)]; p.gem([(9,20),(10,19),(11,20),(10,21)],"green")
    p.box(12,3,10,31,"steel",c=1,bevel=2,base=4); [p.line([(14,y),(19,y)],"steel",1) for y in(7,9,11)]; p.poly([(14,16),(19,16),(19,21),(16.5,24),(14,21)],"gold",bevel=1.5); p.line([(13,29),(20,29)],"red",4)
@prop("sflholotable",12,8)
def _(p,u):
    p.poly([(12,63),(20,48),(75,48),(83,63)],"iron",bevel=4); p.poly([(2,46),(8,38),(87,38),(93,46),(87,52),(8,52)],"steel",bevel=3); p.line([(9,40),(86,40)],"gold",5); p.glow([(14,46),(81,46)],"cyan",w=2); [p.gem([(x,56),(x+2,54),(x+4,56),(x+2,58)],q) for x,q in((30,"red"),(40,"gold"),(50,"cyan"),(60,"green"))]
    for r,ry,c in((30,13,"blue"),(20,8.5,"cyan")): Q=ngon(47.5,20,r,40,ry=ry); p.glow(Q+[Q[0]],c,halo=False,on=False)
    p.glow([(47,37),(47,30)],"cyan",halo=False,on=False); p.gem(ngon(47.5,20,5,12),"gold")
    for a,r,k in((.5,30,"green"),(2.3,30,"red"),(3.9,20,"cyan"),(5.3,30,"pink"),(1.2,20,"white")): x,y=47.5+math.cos(a)*r,20+math.sin(a)*r*.43; p.gem([(x-2,y),(x,y-2),(x+2,y),(x,y+2)],k)
@prop("sflbeacon",3,6)
def _(p,u):
    c="cyan" if u else "red"; feet(p,1,40,22); p.box(4,34,16,8,"steel",c=2,bevel=2); p.poly([(9,35),(10,14),(13,14),(14,35)],"steel",bevel=1.5); [p.poly([(4,35),(9,24),(9,28),(7,35)],"iron",bevel=1),p.poly([(19,35),(14,24),(14,28),(16,35)],"iron",bevel=1)]; p.poly(ngon(11.5,8,8,16),"iron",bevel=2); p.gem([(11.5,1),(17,8),(11.5,15),(6,8)],c); p.glow([(7,38),(16,38)],c,halo=False); p.gem([(3,14),(5,12),(5,17)],c); p.gem([(20,14),(18,12),(18,17)],c)
@prop("sflurn",3,5)
def _(p,u):
    p.poly([(6,39),(4,32),(1,20),(3,12),(8,8),(15,8),(20,12),(22,20),(19,32),(17,39)],"prec",bevel=4,grad=1); p.box(6,4,12,5,"gold",c=1,bevel=2); p.line([(2,17),(21,17)],"gold",5); p.line([(4,31),(19,31)],"gold",5); p.glow([(5,24),(8,21),(11,24),(14,21),(18,24)],"cyan",halo=False); p.box(6,36,12,4,"gold",bevel=1.5); p.limb([(3,13),(-1,17),(2,23)],[1.5,1.5,1.2],"gold",n=5); p.limb([(20,13),(24,17),(21,23)],[1.5,1.5,1.2],"gold",n=5)
    if not u: p.ball(11.5,3,4,"ivory"); p.gem([(11.5,0),(13,2),(11.5,4),(10,2)],"white")
@prop("sflstele",5,8)
def _(p,u):
    c="cyan" if u else "blue"; p.poly([(2,63),(5,56),(34,56),(37,63)],"gold",bevel=2); p.poly([(5,57),(7,12),(14,2),(25,2),(32,12),(34,57)],"prec",bevel=4,grad=1); p.poly([(10,53),(11,15),(16,8),(23,8),(28,15),(29,53)],"night",bevel=2); p.poly([(19.5,-1),(24,4),(19.5,10),(15,4)],"gold",bevel=2,split=1)
    for i,y in enumerate(range(16,52,5)): x=13; L=[(4,3,5),(6,6),(3,5,3),(7,4),(4,6),(5,2,4),(6,5),(4,7)][i]; [p.glow([(x+sum(L[:j])+j*2,y),(x+sum(L[:j])+j*2+q-1,y)],c,halo=False) for j,q in enumerate(L)] if u or i%2==0 else [p.line([(x+sum(L[:j])+j*2,y),(x+sum(L[:j])+j*2+q-1,y)],"prec",3) for j,q in enumerate(L)]
    [p.gem([(x,34),(x+1,31),(x+2,34),(x+1,37)],c) for x in(6,31)]; p.line([(8,20),(9,28)],"prec",1); p.line([(31,42),(30,50)],"prec",1)
@prop("sflwell",5,5)
def _(p,u):
    for x in range(1,37,8): p.box(x,24,9,8,"sand",c=1,bevel=2)
    for x in range(-3,38,8): p.box(x,31,9,9,"sand",c=1,bevel=2,base=3)
    p.box(0,20,40,6,"sand",c=2,bevel=2,base=4); p.glow([(8,22),(31,22)],"cyan",w=2); p.box(3,5,4,17,"wood",bevel=1.5); p.box(33,5,4,17,"wood",bevel=1.5); p.poly([(-1,7),(6,0),(33,0),(40,7)],"red",bevel=2.5); p.line([(2,6),(37,6)],"gold",5); p.limb([(20,7),(20,14)],[.8,.8],"bone",n=4); p.poly([(16,13),(23,13),(22,19),(17,19)],"copper",bevel=1.5); p.ball(33,8,2.5,"brass")
@prop("sflthumper",4,7)
def _(p,u):
    c="green" if u else "fire"; p.poly([(2,55),(6,44),(25,44),(29,55)],"iron",bevel=3); [p.limb([(16,38),(x,47),(x-(3 if x<16 else -3),55)],[2,1.8,1.6],"steel",n=6) for x in(4,27)]; p.box(8,18,16,28,"brass",c=3,bevel=3); [p.box(x,20,3,24,"iron",bevel=1) for x in(6,23)]; p.box(12,4 if not u else 10,8,16,"steel",bevel=2); p.box(8,0 if not u else 6,16,6,"red",c=2,bevel=2); [p.gem([(12,y),(19,y),(19,y+1),(12,y+1)],c) for y in(24,29,34)]; p.gem(ngon(15.5,41,2.4,8),c); p.box(3,52,26,4,"gold",bevel=1)
@prop("sfldetonator",3,4)
def _(p,u):
    y=6 if u else 0; p.box(10,y+3,4,14-y,"steel",bevel=1.5); p.box(3,y,18,5,"wood",c=2,bevel=2); p.box(1,14,22,18,"red",c=2,bevel=3); p.box(4,18,15,8,"black",c=1,bevel=1); p.glow([(6,20),(12,20)],"green" if u else "gold",halo=False); p.gem([(16,20),(17,22),(16,24),(15,22)],"red"); p.line([(2,29),(21,29)],"gold",5); p.rivets([(3,16),(19,16)],"red"); p.limb([(22,24),(25,28),(22,31)],[1,1,1],"copper",n=4)
@prop("sflreadyboard",5,4)
def _(p,u):
    c="green" if u else "gold"; p.box(0,0,40,28,"wood",c=2,bevel=2.5); p.box(3,3,34,22,"night",bevel=1); p.poly([(8,31),(12,26),(15,26),(12,31)],"wood",bevel=1); p.poly([(31,31),(27,26),(24,26),(27,31)],"wood",bevel=1)
    for y,l in((7,14),(11,17),(15,12),(19,15)): p.gem([(5,y),(6,y-1),(7,y),(6,y+1)],c); p.glow([(10,y),(10+l,y)],"white" if y%8!=3 else c,halo=False)
    p.poly([(29,7),(35,7),(35,14),(32,18),(29,14)],"red",bevel=1.5); p.gem([(32,9),(33,11),(32,13),(31,11)],c); p.rivets([(1,1),(37,1),(1,25),(37,25)],"wood")
@prop("sflcontrol",5,5)
def _(p,u):
    c="green" if u else "fire"; p.poly([(2,39),(6,20),(33,20),(37,39)],"iron",bevel=3.5); p.box(11,24,18,12,"black",c=2,bevel=2); [p.glow([(13,27+i*3),(13+l,27+i*3)],c,halo=False) for i,l in enumerate((9,12,6))]; p.poly([(0,20),(4,11),(35,11),(39,20),(36,23),(3,23)],"steel",bevel=3); p.line([(5,13),(34,13)],"gold",5)
    [p.gem([(x,17),(x+1.5,15.5),(x+3,17),(x+1.5,18.5)],q) for x,q in((6,"red"),(10,c),(26,c),(30,"cyan"))]; a=.5 if u else -.5; q=rot([(18,14),(18,3),(21,3),(21,14)],a,(19.5,14)); p.poly(q,"steel",bevel=1); t=rot([(19.5,3)],a,(19.5,14))[0]; p.ball(t[0],t[1],3,"red"); p.box(15,13,9,4,"brass",c=1,bevel=1.5)
@prop("sflhatch",10,12)
def _(p,u):
    p.box(0,0,80,96,"steel",c=6,bevel=4); p.box(6,8,68,88,"iron",c=4,bevel=4); p.box(10,12,60,84,"black",bevel=1); p.box(20,1,40,7,"brass",c=2,bevel=2); p.glow([(26,4),(53,4)],"gold",w=2)
    p.sym="x"; p.box(11,13,29,83,"steel",bevel=3); [p.poly([(14,y),(37,y),(37,y+16),(30,y+20),(14,y+20)],"steel",bevel=3,base=4) for y in(16,72)]; p.poly([(14,40),(26,40),(26,68),(14,68)],"iron",bevel=2.5); [p.line([(17,y),(23,y)],"iron",1) for y in range(45,65,4)]; p.poly([(14,92),(37,92),(37,95),(14,95)],"gold",bevel=1); p.glow([(3,16),(3,88)],"cyan",halo=False); p.rivets([(8,14),(8,50),(8,88),(16,18),(16,74)],"iron"); p.line([(27,22),(35,22)],"red",4); p.line([(27,25),(35,25)],"red",4)
    p.sym=None; p.poly(ngon(39.5,54,17,24),"iron",bevel=3); p.poly(ngon(39.5,54,12,24),"brass",bevel=2.5); p.gem(ngon(39.5,54,8,20),"cyan",rim="iron"); [p.box(39.5+15*math.cos(q)-2,54+15*math.sin(q)-2,5,5,"gold",c=1,bevel=1.5) for q in(.785,2.356,3.927,5.498)]; p.line([(39,12),(39,36)],"steel",0); p.line([(39,72),(39,95)],"steel",0)
def run(out,dump):
    D="/objects/sfl/"; os.makedirs(out+D,exist_ok=True)
    for n,(w,h,fn,an) in P.items():
        a=Image.new("RGBA",(w*16,h*8)); b=Image.new("RGBA",(w*16,h*8))
        for i in(0,1):
            q=Pix(w*8,h*8); fn(q,bool(i)); x,y=q.im(),q.lit(); a.paste(x,(i*w*8,0)); b.paste(y,(i*w*8,0))
        a.save(out+D+n+".png"); b.save(out+D+n+"_lit.png"); m=a.copy(); m.alpha_composite(b); m.save(out+D+n+"_full.png")
        for s in("","_lit","_full"): dump({"frameGrid":{"size":[w*8,h*8],"dimensions":[2,1],"names":[["idle","used"]]}},out,D+n+s+".frames")
        dump({"objectName":n,"rarity":"Common","printable":False,"category":"decorative","price":0,"description":"……","shortdescription":"剧情物件","race":"generic","inventoryIcon":n+"_full.png:idle","unbreakable":True,"smashable":False,
          "interactive":True,"lightColor":[70,120,140] if n=="sflhatch" else [0,0,0] if n.startswith("sflt") and n!="sflthumper" else [80,80,80],   # 闪烁周期写 0 会让它发白光
          "orientations":[{"image":n+"_full.png:idle","imagePosition":[0,0],"spaces":SPACES.get(n) or [[x,y] for x in range(w) for y in range(h)],"anchors":list(an),"renderLayer":"Object-3" if n=="sflhatch" else "Object+2"}],
          "animation":"/objects/sfl/prop.animation","animationParts":{"prop":D+n+".png","lit":D+n+"_lit.png"},"animationPosition":[0,0],"scripts":["/objects/sfl/prop.lua"],"scriptDelta":5},out,D+n+".object")
if __name__=="__main__":
    L=[]
    for n,(w,h,fn,an) in P.items():
        for i in(0,1): q=Pix(w*8,h*8); fn(q,bool(i)); L.append(q.im())
    sheet(L,k=3,p="/tmp/props.png")
