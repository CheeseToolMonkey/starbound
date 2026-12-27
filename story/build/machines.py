"""Chapter 1 machines and K-17 drones, painted with pix.py. Sizes match the scripts in src/monsters/sfl."""
from pix import *
def plates(p,x,y,w,h,mat,step=18,vents=(),**k):
    p.box(x,y,w,h,mat,c=3,bevel=3,**k)
    for i in range(x+step,x+w-6,step): p.line([(i,y+4),(i,y+h-5)],mat,1); p.line([(i+1,y+4),(i+1,y+h-5)],mat,4)
    p.rivets([(i,j) for i in range(x+5,x+w-5,step) for j in(y+5,y+h-6)],mat)
    for i in vents: [p.line([(x+i,j),(x+i+9,j)],mat,1) for j in range(y+8,y+h-8,3)]
def stripes(p,x,y,w,h,step=8):
    p.box(x,y,w,h,"gold",bevel=1)
    for i in range(x+2,x+w-4,step): p.poly([(i+3,y+1),(i+7,y+1),(i+3,y+h-2),(i,y+h-2)],"black",line=False,flat=True,base=1)
def wheel(p,x,y,r,mat="iron"):
    p.ball(x,y,r,mat); p.poly(ngon(x,y,r-4,16),"black",bevel=1,base=1); 
    for a in range(6): p.line([(x,y),(x+(r-4)*math.cos(a*math.pi/3),y+(r-4)*math.sin(a*math.pi/3))],mat,4)
    p.ball(x,y,r*.36,"brass")
def window(p,x,y,w,h,col="gold",n=1):
    p.box(x,y,w,h,"black",bevel=1); s=(w-2)/n
    for i in range(n): a=x+1+int(i*s); p.gem([(a,y+1),(a+s-2,y+1),(a+s-2,y+h-2),(a,y+h-2)],col)
def plow():
    p=Pix(400,200)
    # exhausts, crane, tower
    for x,h in((40,52),(56,40),(72,58)): p.box(x,96-h,12,h+6,"copper",c=2,bevel=3); p.box(x-2,96-h-4,16,7,"iron",c=2,bevel=2); p.line([(x+2,96-h//2),(x+9,96-h//2)],"copper",1)
    p.poly([(96,60),(108,20),(116,20),(112,60)],"iron",bevel=2); p.poly([(108,14),(210,2),(214,9),(112,26)],"iron",bevel=2); [p.line([(114+i*16,24-i*2),(122+i*16,13-i*2),(130+i*16,22-i*2)],"iron",4) for i in range(6)]; p.line([(208,8),(208,38)],"steel",4); p.poly([(200,38),(216,38),(212,50),(204,50)],"steel",bevel=2)
    plates(p,30,72,150,34,"brass",20,(26,86)); p.poly([(104,74),(112,44),(170,40),(186,74)],"red",bevel=5,grad=1); window(p,122,52,40,11,"gold",4); p.line([(110,67),(180,66)],"red",5); p.box(134,30,18,12,"iron",c=2,bevel=2); p.gem([(140,33),(147,33),(147,38),(140,38)],"red")
    p.poly([(196,104),(200,52),(226,44),(256,58),(276,104)],"brass",bevel=6,grad=1); p.poly([(206,84),(208,58),(228,52),(248,64),(254,84)],"black",bevel=1); p.gem([(210,80),(212,61),(227,56),(227,80)],"gold"); p.gem([(231,80),(231,57),(245,66),(249,80)],"gold"); p.line([(200,90),(268,90)],"red",5)
    plates(p,18,98,280,40,"brass",22,(48,92,180)); stripes(p,22,128,272,8); p.box(60,104,54,18,"red",c=2,bevel=3); p.poly([(76,108),(87,104),(98,108),(94,118),(80,118)],"gold",bevel=2); [window(p,136+i*20,108,12,8,"gold" if i%3 else "fire") for i in range(5)]
    p.limb([(8,116),(-2,104),(14,92),(34,98)],[5,5,5,5],"copper",rings=5)
    # tracks
    p.poly([(14,166),(20,146),(40,136),(292,136),(312,146),(318,166),(312,186),(292,197),(40,197),(20,186)],"black",bevel=5,base=2); p.poly([(28,166),(34,152),(48,146),(284,146),(300,152),(304,166),(300,180),(284,187),(48,187),(34,180)],"iron",bevel=4,base=2)
    for x in range(36,298,11): p.box(x,135,8,5,"iron",bevel=1); p.box(x,193,8,5,"iron",bevel=1)
    for x,y in((18,150),(14,164),(18,178),(308,150),(312,164),(308,178)): p.box(x-3,y-3,6,7,"iron",bevel=1)
    for x in range(52,296,40): wheel(p,x,167,17)
    p.box(40,162,248,7,"brass",c=2,bevel=2); [p.ball(x,165,4,"steel") for x in range(52,296,40)]
    # drill: ribbed cone with cutters
    p.box(292,78,22,98,"iron",c=4,bevel=4); stripes(p,296,84,12,86,9) if 0 else [p.box(296,84+i*18,14,10,"gold",bevel=2) for i in range(5)]
    p.poly([(312,64),(330,58),(397,122),(330,188),(312,182)],"steel",bevel=8)
    for i in range(6):
        t=i/6; x=318+i*12.5; a=62+(max(0,x-330))*.95; b=184-(max(0,x-330))*.97; p.limb([(x,a),(x+13-i,(a+b)/2),(x+3,b)],[3,3.6-i*.3,3],"iron",base=4)
        for q in range(max(2,6-i)): y=a+(b-a)*(q+.5)/max(2,6-i); X=x+(13-i)*(1-((y-(a+b)/2)/((b-a)/2+.1))**2); p.poly([(X,y-4),(X+8,y),(X,y+4)],"gold",bevel=1.5)
    p.gem([(386,117),(395,122),(386,127),(380,122)],"fire"); return p.rim("iron").im()
def turret():
    o=Image.new("RGBA",(192,56))
    for i in(0,1):
        p=Pix(96,56); m="red" if not i else "night"; p.poly([(24,54),(30,40),(66,40),(74,54)],"iron",bevel=3); p.rivets([(34,48),(62,48)],"iron"); p.box(36,34,26,8,"brass" if not i else "iron",c=2,bevel=2)
        if not i:
            for dy in(0,7): p.poly(rot([(34,16+dy),(4,16+dy),(4,21+dy),(34,21+dy)],.28,(38,20)),"steel",bevel=2); p.poly(rot([(2,14+dy),(9,14+dy),(9,23+dy),(2,23+dy)],.28,(38,20)),"iron",bevel=2)
            p.poly([(30,34),(28,18),(40,8),(58,8),(70,20),(68,34)],m,bevel=5,grad=1); p.gem([(38,17),(50,15),(50,21),(38,23)],"fire",rim="red"); p.line([(54,12),(64,20),(64,30)],m,5); p.box(56,24,10,8,"brass",c=2,bevel=2); p.limb([(62,10),(66,4),(64,1)],[1.5,1.2,1],"iron")
        else: p.poly(rot([(34,28),(6,26),(6,33),(34,35)],-.5,(38,30)),"iron",bevel=2); p.poly([(30,36),(26,26),(38,20),(48,26),(56,18),(70,30),(68,36)],m,bevel=3); p.gem([(46,24),(50,28),(46,32),(43,28)],"fire")
        o.paste(p.im(),(i*96,0))
    return o
def sentinel():
    o=Image.new("RGBA",(64*2,80))
    for i in(0,1):
        c="gold" if i else "cyan"; p=Pix(64,80,"x"); d=5 if i else 0
        p.poly([(18-d,26),(4-d,18),(0,40),(10-d,58),(18-d,46)],"prec",bevel=3); p.glow([(8-d*.6,26),(6-d*.6,42)],c); p.poly([(14-d,20),(8-d,4),(22-d,14)],"gold",bevel=2)
        p.poly([(32,4),(20,10),(14,28),(18,50),(26,64),(32,78)],"prec",bevel=5); p.poly([(32,8),(26,14),(24,24),(32,28)],"gold",bevel=2); p.poly([(32,24),(22,28),(19,38),(24,48),(32,50)],"black",bevel=1); p.gem([(32,26),(24,30),(21,38),(25,46),(32,49)],c); p.poly([(32,54),(26,56),(29,68),(32,72)],"gold",bevel=2,split=1)
        p.glow([(19,30),(17,40),(21,52)],c,halo=False); p.sym=None; p.ball(32,38,4,"night"); p.gem([(31,34),(33,38),(31,42),(30,38)],"white" if i else c); o.paste(p.im(),(i*64,0))
    return o
def walker_parts():
    B=Image.new("RGBA",(600,170)); m="iron"
    for i in(0,1):
        p=Pix(300,170)
        for x,h in((206,30),(222,22),(238,34)): p.box(x,50-h,10,h+4,"copper",c=2,bevel=2); p.box(x-2,48-h,14,5,"iron",c=1,bevel=2)
        # long gun
        p.box(6,84,76,12,"steel",c=2,bevel=3); [p.box(x,82,6,16,"iron",c=1,bevel=2) for x in(22,40,58)]; p.box(-2,80,14,20,"brass",c=3,bevel=3)
        p.box(24,103,44,7,"steel",bevel=2); p.box(20,101,8,11,"iron",c=2,bevel=2)
        # hull
        p.poly([(66,66),(90,56),(200,52),(262,58),(280,76),(284,104),(262,124),(90,126),(68,112)],m,bevel=8,grad=1); p.poly([(76,60),(98,34),(190,30),(214,54),(210,64),(82,70)],"red",bevel=5,grad=1); p.line([(82,64),(212,60)],"gold",5)
        for j in range(5): window(p,104+j*19,44,12,9,"gold" if j!=2 else "red")
        p.poly([(196,58),(262,62),(276,78),(278,102),(260,118),(200,116)],"red",bevel=6); p.poly([(216,72),(240,68),(256,84),(240,104),(216,100),(206,86)],"gold",bevel=4); p.poly(ngon(231,86,11,16),"red",bevel=2); p.poly([(231,78),(238,86),(231,94),(224,86)],"ivory",bevel=2)
        for x in range(96,196,24): p.box(x,78,20,22,m,c=3,bevel=2,base=4); p.rivets([(x+4,82),(x+15,82),(x+4,95),(x+15,95)],m)
        stripes(p,92,106,104,8); p.box(100,28,40,6,"iron",c=2,bevel=2); p.limb([(120,30),(116,12),(108,2)],[2,1.5,1],"iron"); p.gem(ngon(108,3,3,8),"red"); p.box(150,18,26,14,"iron",c=3,bevel=3); p.box(140,21,14,5,"steel",bevel=2)
        for x in(98,182): p.poly([(x,120),(x+34,120),(x+30,136),(x+4,136)],"brass",bevel=3); p.ball(x+17,132,9,m)
        # cockpit
        if i==0:
            p.poly([(18,84),(22,56),(44,44),(72,46),(78,84),(66,92),(28,92)],"red",bevel=6,grad=1); p.poly([(18,66),(24,58),(60,58),(60,70),(20,74)],"black",bevel=1); p.gem([(22,68),(26,61),(38,61),(36,69)],"gold"); p.gem([(40,69),(42,61),(56,61),(56,68)],"gold"); p.line([(26,54),(44,47),(70,49)],"red",6); p.poly([(20,78),(52,76),(48,90),(30,90)],"steel",bevel=3); [p.line([(x,80),(x+1,87)],"steel",1) for x in(28,34,40)]; p.poly([(40,46),(50,30),(60,46)],"gold",bevel=2,split=1)
        else:
            p.poly([(14,80),(18,54),(42,42),(72,46),(78,84),(66,94),(28,96)],"iron",bevel=4); p.poly([(20,78),(24,58),(44,50),(66,54),(68,80),(58,88),(32,88)],"black",bevel=1); p.gem(ngon(44,69,14,14),"red",rim="iron"); p.gem(ngon(44,69,6,10),"white"); [p.limb([a,b],[2,1.5],"copper") for a,b in(((24,60),(34,64)),((64,58),(54,63)),((26,84),(34,76)),((64,82),(54,75)))]; p.poly([(16,50),(26,30),(48,24),(44,42)],"red",bevel=3)
        B.paste(p.rim(m).im(),(i*300,0))
    K=Image.new("RGBA",(192,150))
    for i in(0,1):
        p=Pix(96,150); m="iron" if not i else "night"; r="red" if not i else "night"
        p.limb([(64,20),(56,44),(34,66)],[3,3,3],"copper"); p.poly([(40,8),(66,10),(62,34),(34,72),(12,64),(18,46)],m,bevel=5,grad=1); p.poly([(44,18),(58,20),(54,34),(34,56),(24,52),(28,42)],r,bevel=4)
        p.poly([(14,66),(34,60),(46,92),(54,134),(32,134),(20,96)],m,bevel=5,grad=1); p.poly([(22,80),(32,76),(40,100),(34,112),(27,100)],r,bevel=3); p.limb([(38,78),(50,100),(52,128)],[3,3,3],"steel"); [p.ball(x,y,q,k) for x,y,q,k in((53,13,14,m),(53,13,7,"brass" if not i else m),(23,68,15,m))]
        if i: p.poly(ngon(23,68,9,12),"black",bevel=1); p.line([(14,60),(32,76)],"night",5)
        else: p.poly(ngon(23,68,10,14),"brass",bevel=2); p.gem(ngon(23,68,6,12),"fire",rim="brass")
        p.poly([(10,149),(18,134),(34,126),(56,126),(72,134),(84,149)],m,bevel=4,grad=1); [p.poly([(x,149),(x+3,140),(x+9,140),(x+12,149)],"steel" if not i else m,bevel=2) for x in(12,30,50,68)]; p.box(30,128,30,6,"gold" if not i else m,c=2,bevel=2)
        K.paste(p.im(),(i*96,0))
    return B,K
def drone():
    o=Image.new("RGBA",(96,32))
    for i in(0,1):
        p=Pix(48,32); 
        for x in(8,39): p.box(x-1,7,3,7,"steel",bevel=1); p.box(x-(7 if i else 4),5,15 if i else 9,2,"steel" if i else "iron",bevel=1,line=False)
        p.limb([(8,14),(16,14)],[2,2],"iron"); p.limb([(39,14),(31,14)],[2,2],"iron"); p.poly([(14,10),(20,5),(29,5),(34,10),(34,18),(28,25),(20,25),(14,18)],"red",bevel=4,grad=1); p.line([(20,7),(28,7)],"gold",5)
        p.poly(ngon(26,15,6,14),"black",bevel=1); p.gem(ngon(26,15,4,12),"fire"); p.box(20,24,9,4,"iron",bevel=2); p.box(24,26,10,3,"steel",bevel=1); p.gem([(17,12),(19,14),(17,16),(15,14)],"red"); o.paste(p.rim("red").im(),(i*48,0))
    return o
def raider():
    """assault captain of the Red Ring: riveted plate, single visor, rocket pack. 80 x 80, feet at y 60"""
    F=[]; w=[(-6,6),(-3,4),(1,1),(5,-3),(6,-6),(4,-3),(0,0),(-4,5)]
    P=[dict(l=(-4,5))]+[dict(l=w[i],lift=((0,0,3,2,0,0,0,0)[i],(0,0,0,0,0,0,3,2)[i]),y=(0,1,0,-1)[i%4]) for i in range(8)]+[dict(l=(-7,3),lift=(8,3),y=-2,gun=-.2),dict(l=(-9,8),y=9),dict(l=(-7,6),gun=None,arm=(24,-2)),dict(l=(-9,9),y=3,gun=None,arm=(20,12))]
    for q in P:
        p=Pix(80,80); y=q.get("y",0); L=q.get("lift",(0,0)); c=37
        p.box(c-17,24+y,9,18,"iron",c=2,bevel=3); p.gem([(c-15,42+y),(c-11,42+y),(c-13,47+y)],"fire"); p.limb([(c-13,24+y),(c-15,18+y),(c-19,13+y)],[1.5,1.2,1],"iron")          # pack
        for i,m in((1,"night"),(0,"iron")):                     # legs
            x=c-2+i*3; f=x+q["l"][i]; g=60-L[i]; k=((x+f)/2+3,(44+y+g)/2); p.limb([(x,42+y),k,(f,g-5)],[4.5,4,3.5],m,n=6); p.poly([(f-4,g-1),(f-4,g-6),(f+3,g-6),(f+7,g-3),(f+7,g-1)],"red" if not i else "crimson",bevel=2); p.poly([(k[0]-3,k[1]-3),(k[0]+3,k[1]-3),(k[0]+3,k[1]+3),(k[0]-2,k[1]+4)],"red" if not i else "crimson",bevel=1.5)
        a=q.get("arm"); 
        if a: p.limb([(c+4,29+y),(c+4+a[0]*.5,31+y+a[1]*.3),(c+a[0],30+y+a[1])],[4,3.5,3],"night",n=6)
        p.poly([(c-8,24+y),(c+7,23+y),(c+10,32+y),(c+6,43+y),(c-7,43+y),(c-10,33+y)],"red",bevel=4,grad=1); p.box(c-8,41+y,16,4,"brass",bevel=1); p.gem([(c+4,28+y),(c+7,31+y),(c+4,35+y),(c+1,31+y)],"fire",rim="red"); p.line([(c-6,30+y),(c-7,38+y)],"red",1)
        p.poly([(c-7,20+y),(c-8,10+y),(c-3,4+y),(c+5,4+y),(c+10,10+y),(c+9,19+y),(c+3,23+y),(c-4,23+y)],"red",bevel=4,grad=1); p.poly([(c+1,11+y),(c+10,11+y),(c+10,15+y),(c+2,16+y)],"black",bevel=1); p.gem([(c+4,12+y),(c+9,12+y),(c+9,14+y),(c+4,14+y)],"cyan"); p.poly([(c-5,5+y),(c-9,-3+y),(c+1,1+y),(c+4,5+y)],"gold",bevel=2); p.box(c+2,18+y,8,4,"iron",bevel=1)
        g=q.get("gun",0)
        if g is not None:
            R=lambda P_: rot(P_,g,(c+2,32+y)); p.poly(R([(c+4,29+y),(c+26,29+y),(c+26,35+y),(c+4,35+y)]),"iron",bevel=2); p.poly(R([(c+26,30+y),(c+37,30+y),(c+37,33+y),(c+26,33+y)]),"steel",bevel=1); p.poly(R([(c+8,25+y),(c+18,25+y),(c+18,29+y),(c+8,29+y)]),"red",bevel=1.5); p.glow(R([(c+20,32+y),(c+25,32+y)]),"fire",halo=False); p.poly(R([(c+11,35+y),(c+16,35+y),(c+14,41+y),(c+10,41+y)]),"brass",bevel=1.5)
            p.limb([(c-3,29+y),(c+2,37+y),(c+11,35+y)],[4,3.5,3],"iron",n=6)
        else: p.limb([(c-3,29+y),(c+a[0]*.4,34+y+a[1]*.5),(c+a[0]*.8+2,31+y+a[1])],[4,3.5,3.5],"iron",n=6); p.ball(c+a[0]*.8+4,31+y+a[1],4,"red")
        p.poly([(c-10,24+y),(c-6,21+y),(c+3,23+y),(c+4,31+y),(c-4,34+y),(c-11,31+y)],"red",bevel=3,grad=1); p.line([(c-9,31+y),(c-4,33+y),(c+3,30+y)],"gold",5); p.poly([(c-8,22+y),(c-10,16+y),(c-3,21+y)],"steel",bevel=1.5)
        F.append(p.im())
    S=Image.new("RGBA",(80*len(F),80)); [S.paste(f,(i*80,0)) for i,f in enumerate(F)]; return S
def raidershield():
    S=Image.new("RGBA",(72,64))
    for i in(0,1):
        p=Pix(24,64); p.poly([(6,2),(16,6),(20,18),(20,46),(16,58),(6,62),(3,50),(3,14)],"red",bevel=4,grad=1); p.line([(7,5),(15,9),(17,19),(17,45),(14,55),(7,59)],"gold",5); p.poly([(8,22),(14,26),(14,38),(8,42),(5,32)],"iron",bevel=2); p.gem([(10,27),(12,32),(10,38),(8,32)],"fire" if not i else "red"); p.rivets([(8,12),(8,50)],"red")
        if i: [p.line(q,"red",0) for q in([(6,10),(12,18),(8,24),(15,30)],[(15,30),(18,36)],[(5,44),(11,48),(9,56)])]; p.cut([(20,14),(14,18),(20,24)]); p.cut([(14,60),(12,54),(18,50),(20,58)])
        S.paste(p.im(),(i*24,0))
    return S
if __name__=="__main__":
    B,L=walker_parts(); q=Image.new("RGBA",(300,240)); l=L.crop((0,0,96,150)); q.alpha_composite(l,(60,90)); q.alpha_composite(B.crop((0,0,300,170))); q.alpha_composite(l,(150,90)); sheet([plow(),q,B.crop((300,0,600,170)),L,turret(),sentinel(),drone(),raider().crop((0,0,560,80)),raider().crop((560,0,1040,80)),raidershield()],k=2,p="/tmp/mach.png")
