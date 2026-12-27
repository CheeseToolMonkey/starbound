"""Every ship of the mod."""
import numpy as np
from yard import Ship
ALLY=dict(hull=(196,190,178),dark=(74,78,92),mid=(128,130,138),gold=(206,160,66),pipe=(98,92,88))
RED=dict(hull=(92,88,98),dark=(44,44,54),mid=(66,64,74),gold=(168,38,34),pipe=(112,84,72))
CY=(120,226,255); WARM=(255,224,156); RD=(255,96,70); OR=(255,176,96)
def frigate(seed=3):
    W,H=440,150; s=Ship(W,H,ALLY,seed); cy=78
    # engine block and spine
    s.plate([(44,54),(150,46),(250,52),(300,62),(300,96),(240,104),(120,108),(44,102)],0,"dark",bevel=6,h=6,seams=(22,12)); s.greeble(s.mask([(60,58),(290,64),(290,94),(60,100)]),1,"pipe",46)
    for y,r in((58,13),(98,13),(78,17)): s.engine(44,y,r,8 if r>13 else 4,"mid",CY)
    s.pipes(96,196,92,3,7,"pipe")
    # upper and lower armour, long prow split by a gun slot
    s.plate([(74,40),(196,30),(262,38),(330,58),(330,68),(150,66),(74,64)],12,"hull",bevel=5,h=6,seams=(34,13))
    s.plate([(262,44),(350,60),(428,76),(432,80),(336,78),(262,74)],15,"hull",bevel=5,h=7,seams=(30,12))
    s.plate([(236,88),(330,86),(424,84),(380,94),(300,108),(210,116),(150,112),(170,98)],12,"hull",bevel=5,h=6,seams=(34,12))
    s.plate([(330,79),(424,79),(424,84),(330,86)],4,"dark",bevel=2,h=2); s.rect(296,78,128,6,8,"mid",bevel=3,h=4); s.bar(300,80,112,1,CY)
    # bridge tower, fins, ventral pod
    s.plate([(150,34),(168,14),(214,12),(236,26),(250,40),(150,42)],17,"hull",bevel=4,h=6,seams=(26,11)); s.plate([(176,20),(212,18),(228,27),(178,27)],20,"dark",bevel=2,h=3); s.light(s.mask([(181,21),(211,19),(223,25),(182,25)]),CY)
    s.plate([(60,44),(28,8),(52,6),(116,40)],9,"hull",bevel=4,h=5,seams=(40,12)); s.plate([(36,12),(52,8),(66,18),(46,20)],13,"gold",bevel=2,h=2)
    s.plate([(66,104),(34,138),(56,140),(126,108)],9,"hull",bevel=4,h=5,seams=(40,12)); s.plate([(42,134),(56,138),(70,128),(52,126)],13,"gold",bevel=2,h=2)
    s.plate([(168,110),(196,128),(262,126),(286,108)],16,"mid",bevel=5,h=6,seams=(22,10)); s.windows(196,266,118,step=6,rows=1)
    # gold keel line, crest, lights
    s.plate([(84,52),(206,46),(262,50),(262,54),(206,51),(84,57)],19,"gold",bevel=1.5,h=2); s.plate([(268,64),(410,78),(410,80),(268,68)],19,"gold",bevel=1,h=1)
    s.windows(120,250,60,step=6); s.windows(178,232,34,step=5,rows=1); s.windows(240,330,98,step=7,on=.7)
    for x in(96,120,144): s.rect(x,70,16,16,10,"mid",c=4,bevel=3,h=3); s.light(s.mask([(x+5,75),(x+11,75),(x+11,81),(x+5,81)]),CY)
    s.rect(206,4,2,10,14,"mid",bevel=1,h=1); s.rect(200,0,1,14,14,"mid",bevel=1,h=1)
    return s.render()
def fighter():
    s=Ship(136,56,RED,5)
    s.plate([(20,20),(80,17),(80,38),(20,36)],0,"dark",bevel=4,h=4,seams=(14,8)); s.engine(20,28,7,4,"mid",OR)
    s.plate([(30,16),(74,12),(130,27),(132,29),(84,32),(34,30)],10,"hull",bevel=4,h=5,seams=(20,9))
    s.plate([(34,30),(4,46),(20,49),(78,36),(96,31)],14,"hull",bevel=3,h=4,seams=(18,9)); s.plate([(12,43),(20,45),(56,35),(46,33)],17,"gold",bevel=1.5,h=2)
    s.plate([(28,16),(12,4),(26,4),(52,14)],7,"hull",bevel=2,h=3); s.plate([(70,14),(86,15),(100,20),(74,20)],14,"dark",bevel=2,h=2); s.light(s.mask([(76,15),(86,16),(94,19),(78,19)]),RD)
    s.rect(82,37,40,4,12,"mid",bevel=2,h=2); s.bar(118,38,4,2,RD); return s.render()
def gunboat():
    """axe-headed gunboat"""
    s=Ship(280,116,RED,7)
    s.plate([(28,44),(190,36),(190,82),(28,76)],0,"dark",bevel=5,h=5,seams=(20,10)); s.greeble(s.mask([(40,48),(180,44),(180,74),(40,72)]),1,"pipe",30); s.pipes(60,186,68,2,5,"pipe")
    for y in(50,70): s.engine(28,y,12,6,"mid",OR)
    s.plate([(48,30),(96,22),(196,26),(196,50),(48,50)],12,"hull",bevel=5,h=6,seams=(26,11)); s.plate([(56,74),(196,72),(196,92),(120,98),(66,88)],12,"hull",bevel=5,h=6,seams=(26,11))
    s.plate([(180,24),(214,8),(262,30),(274,58),(262,88),(214,110),(180,94),(196,60)],16,"hull",bevel=7,h=8,seams=(22,14)); s.plate([(214,16),(256,34),(266,58),(256,84),(214,102),(238,58)],20,"gold",bevel=3,h=3); s.rect(226,54,46,8,24,"dark",bevel=3,h=3); s.bar(232,57,40,2,RD)
    s.plate([(78,24),(90,6),(130,4),(146,24)],16,"hull",bevel=4,h=5,seams=(20,8)); s.light(s.mask([(98,9),(128,8),(134,14),(98,14)]),RD); s.turret(166,28,13,12,"mid"); s.turret(140,96,12,12,"mid",up=False); s.windows(64,186,40,step=6,on=.6,col=OR); s.windows(76,180,84,step=6,on=.5,col=OR)
    s.plate([(56,30),(18,14),(42,12),(88,26)],8,"hull",bevel=3,h=4); s.plate([(62,86),(22,106),(46,108),(100,92)],8,"hull",bevel=3,h=4); return s.render()
def destroyer():
    """hammerhead destroyer with an open gun deck"""
    W,H=760,290; s=Ship(W,H,RED,9)
    s.plate([(60,100),(620,100),(620,186),(60,186)],0,"dark",bevel=8,h=8,seams=(30,15)); s.greeble(s.mask([(80,106),(600,106),(600,182),(80,182)]),1,"pipe",150,size=(6,26)); s.pipes(110,560,160,4,7,"pipe",gap=6)
    for y in(108,142,176): s.engine(60,y,20,8,"mid",OR)
    for i in range(6): x=104+i*82; s.rect(x,92,16,102,12,"mid",c=5,bevel=4,h=5)
    s.plate([(92,60),(240,52),(560,62),(610,84),(610,118),(92,112)],18,"hull",bevel=9,h=9,seams=(46,17)); s.plate([(110,178),(610,170),(610,206),(520,226),(240,236),(124,222)],18,"hull",bevel=9,h=9,seams=(46,17))
    s.plate([(570,54),(640,22),(700,50),(740,110),(744,146),(740,182),(700,240),(640,268),(570,234),(612,146)],24,"hull",bevel=13,h=13,seams=(34,18)); s.plate([(640,38),(692,62),(726,116),(728,146),(726,176),(692,228),(640,252),(690,146)],30,"gold",bevel=4,h=4)
    s.rect(610,126,138,40,30,"dark",c=8,bevel=5,h=6); s.rect(630,138,120,16,34,"mid",c=4,bevel=5,h=6); s.bar(640,144,106,4,RD)
    s.plate([(170,58),(190,30),(330,26),(372,58)],24,"hull",bevel=6,h=7,seams=(30,12)); s.plate([(200,32),(214,8),(292,6),(320,30)],28,"hull",bevel=5,h=6,seams=(24,10)); s.light(s.mask([(222,12),(290,10),(300,18),(220,18)]),RD); s.windows(192,350,42,step=6,rows=2,gap=6,col=OR,on=.65)
    for x in(236,258,276): s.rect(x,0,2,10,16,"mid",bevel=1,h=1)
    for x in(420,492): s.turret(x,66,22,20,"mid",guns=2)
    for x in(210,310,410,500): s.turret(x,232 if x<300 else 226,20,20,"mid",up=False)
    s.rect(100,82,500,5,28,"gold",bevel=2,h=2); s.rect(120,206,470,5,28,"gold",bevel=2,h=2); s.windows(110,560,96,step=7,col=OR,on=.6,rows=1); s.windows(130,560,190,step=7,col=OR,on=.5,rows=1)
    s.plate([(100,66),(30,24),(74,18),(200,56)],10,"hull",bevel=6,h=7,seams=(40,14)); s.plate([(120,218),(40,268),(88,274),(230,232)],10,"hull",bevel=6,h=7,seams=(40,14)); s.plate([(40,27),(74,22),(104,37),(70,42)],14,"gold",bevel=2,h=2); s.plate([(50,264),(88,269),(114,256),(80,250)],14,"gold",bevel=2,h=2)
    return s.render()
def transport():
    s=Ship(400,150,ALLY,11)
    s.plate([(40,50),(330,46),(350,70),(330,112),(40,112)],0,"dark",bevel=6,h=6,seams=(22,12)); s.greeble(s.mask([(50,56),(320,56),(320,106),(50,106)]),1,"pipe",50)
    for y in(58,82,106): s.engine(40,y,12,6,"mid",CY)
    for i in range(4): x=70+i*62; s.rect(x,44,56,60,12,"hull",c=9,bevel=6,h=7,seams=(26,16)); s.rect(x+10,58,36,30,15,"mid",c=6,bevel=4,h=-4 if i%2 else 4); s.windows(x+14,x+44,66,step=6,rows=2,gap=10)
    s.plate([(60,42),(110,24),(250,20),(300,30),(326,44)],16,"hull",bevel=5,h=6,seams=(30,11)); s.plate([(318,48),(352,44),(392,72),(388,88),(350,102),(318,100)],14,"hull",bevel=6,h=7,seams=(22,13)); s.light(s.mask([(352,54),(364,56),(380,70),(354,70)]),CY)
    s.rect(64,46,262,5,20,"gold",bevel=2,h=2); s.plate([(70,110),(320,108),(290,132),(110,134)],9,"mid",bevel=5,h=6,seams=(24,10))
    for x in(110,170,230,280): s.rect(x,130,14,12,6,"dark",c=3,bevel=3,h=3); s.bar(x+3,139,8,2,CY)
    return s.render()
def platform():
    s=Ship(560,520,RED,13); cx,cy=280,260
    def ring(r0,r1,z,mat,**k): y,x=np.mgrid[0:s.h,0:s.w]; d=np.hypot(x-cx,y-cy); s.plate((d<r1)&(d>=r0),z,mat,**k)
    for a in range(8):
        t=a*np.pi/4+np.pi/8; c,n=np.cos(t),np.sin(t); p=lambda u,v:(cx+c*u-n*v,cy+n*u+c*v); s.plate([p(60,-13),p(236,-8),p(236,8),p(60,13)],4,"mid",bevel=5,h=6,seams=(20,12))
    ring(168,214,10,"hull",bevel=9,h=9,seams=(34,16)); ring(186,194,18,"gold",bevel=2,h=2); ring(0,112,14,"hull",bevel=12,h=12,seams=(30,16)); ring(0,78,20,"dark",bevel=6,h=6); ring(62,72,24,"gold",bevel=2,h=2); ring(0,48,18,"mid",bevel=10,h=12)
    y,x=np.mgrid[0:s.h,0:s.w]; d=np.hypot(x-cx,y-cy); s.light(d<30,(255,150,80)); s.light(d<18,(255,232,190))
    for sx in(-1,1):
        for sy in(-1,1): x0,y0=cx+sx*150,cy+sy*150; s.rect(x0-34,y0-30,68,60,22,"hull",c=14,bevel=8,h=9,seams=(24,14)); s.rect(x0-(120 if True else 0),y0-9,96,7,17,"mid",bevel=3,h=4); s.rect(x0-120,y0+3,96,7,17,"mid",bevel=3,h=4); s.rect(x0-14,y0-14,28,28,27,"gold",c=9,bevel=4,h=4)
    s.greeble((d>120)&(d<166)&(s.z>-900),6,"pipe",30)
    for a in np.linspace(0,2*np.pi,56,endpoint=False): X,Y=int(cx+np.cos(a)*204),int(cy+np.sin(a)*204); s.lit[Y:Y+2,X:X+2]=(*OR,255)
    return s.render()
def dread():
    """赤冕: fortress ship, ringed by the crown it is named after. The big guns are separate monsters."""
    W,H=2240,1000; s=Ship(W,H,RED,21); s.oy=90
    s.plate([(150,330),(1900,330),(1960,460),(1900,600),(150,600)],0,"dark",bevel=14,h=12,seams=(60,26)); s.greeble(s.mask([(200,340),(1880,340),(1880,590),(200,590)]),1,"pipe",700,size=(8,44)); s.greeble(s.mask([(200,340),(1880,340),(1880,590),(200,590)]),6,"mid",260,size=(8,34))
    for y,n in((410,5),(520,5)): s.pipes(260,1840,y,n,12,"pipe",gap=8,r=3)
    for y,r in((350,40),(440,52),(536,44),(604,30)): s.engine(150,y,r,14,"mid",OR,L=r*1.7)
    # ribs
    for i in range(16): x=250+i*102; s.plate([(x,318),(x+34,318),(x+42,340),(x+42,592),(x+34,614),(x,614),(x-8,592),(x-8,340)],20,"mid",bevel=8,h=9,seams=(40,26)); s.rect(x+8,440,18,40,27,"gold",c=6,bevel=4,h=4)
    # upper hull in three steps, lower keel
    s.plate([(190,260),(420,236),(1500,240),(1780,300),(1830,372),(190,376)],30,"hull",bevel=16,h=15,seams=(84,24)); s.plate([(330,196),(1360,196),(1470,246),(300,246)],38,"hull",bevel=12,h=12,seams=(70,20))
    s.plate([(230,566),(1840,560),(1790,650),(1500,720),(500,730),(290,670)],30,"hull",bevel=16,h=15,seams=(84,24)); s.plate([(620,716),(1300,712),(1190,800),(760,806)],24,"hull",bevel=14,h=13,seams=(60,20))
    # hangar mouth in the keel
    s.plate([(780,600),(1160,600),(1190,626),(1160,664),(780,664),(750,626)],40,"gold",bevel=5,h=6); s.plate([(790,608),(1152,608),(1176,627),(1152,656),(790,656),(764,627)],30,"dark",bevel=4,h=-4,cut=True); s.windows(800,1150,614,step=14,w=8,h=2,col=OR,on=1); s.windows(800,1150,648,step=14,w=4,h=2,col=RD,on=1)
    # prow: split axe with a spinal gun
    s.plate([(1720,300),(1880,190),(2010,250),(2140,372),(2160,430),(1840,430),(1800,400)],44,"hull",bevel=22,h=20,seams=(60,26)); s.plate([(1790,520),(2160,500),(2130,590),(2000,706),(1880,756),(1730,650)],44,"hull",bevel=22,h=20,seams=(60,26))
    s.plate([(1888,212),(2000,262),(2118,378),(2134,414),(2060,400),(1960,310)],54,"gold",bevel=6,h=6); s.plate([(1886,734),(1996,690),(2110,582),(2130,520),(2056,540),(1960,640)],54,"gold",bevel=6,h=6)
    s.rect(1700,424,500,76,36,"mid",c=16,bevel=14,h=14,seams=(50,24)); 
    for i in range(7): s.rect(1750+i*58,416,20,92,44,"hull",c=8,bevel=5,h=6)
    s.rect(1730,450,480,24,46,"dark",bevel=5,h=-6); s.bar(1740,457,474,9,RD); s.bar(1740,460,474,3,(255,226,200))
    # crown: a tall ring standing on the hull
    y,x=np.mgrid[0:H,0:W]; y=y-90; d=np.hypot((x-900)/1.0,(y-420)/1.16)
    s.plate((d<384)&(d>322)&(y<330),50,"hull",bevel=16,h=15,seams=(56,26)); s.plate((d<362)&(d>346)&(y<318),58,"gold",bevel=4,h=4)
    for a in np.linspace(np.pi*1.12,np.pi*1.88,11):
        c,n=np.cos(a),np.sin(a)*1.16; X,Y=900+c*384,420+n*384; s.plate([(X-n*16,Y+c*16),(X+c*54,Y+n*50),(X+n*16,Y-c*16),(X-c*22,Y-n*22)],54,"gold",bevel=5,h=6)
    for i in range(90): a=np.pi*1.08+i*np.pi*.84/89; X,Y=int(900+np.cos(a)*334),int(420+np.sin(a)*334*1.16); s.lit[Y+90:Y+93,X:X+3]=(*OR,255)
    # command citadel under the crown
    s.plate([(640,200),(690,150),(1110,150),(1160,200)],48,"hull",bevel=10,h=11,seams=(44,18)); s.plate([(720,154),(760,104),(1040,104),(1080,154)],54,"hull",bevel=9,h=10,seams=(40,16)); s.plate([(800,108),(836,62),(964,62),(1000,108)],60,"hull",bevel=8,h=9,seams=(30,14)); s.light(s.mask([(842,72),(958,72),(974,88),(826,88)]),RD); s.plate([(886,64),(894,-40),(906,-40),(914,64)],52,"mid",bevel=4,h=5)
    for yy,a,b in((118,770,1030),(130,770,1030),(166,700,1100),(178,700,1100)): s.windows(a,b,yy,step=9,w=4,h=3,col=OR,on=.62)
    for yy,a,b in((212,350,1360),(222,350,1360),(268,240,1500),(280,240,1500),(292,240,1560),(344,220,1760),(356,220,1760),(600,300,740),(612,300,740),(600,1220,1760),(612,1220,1760),(680,420,1480),(692,420,1480)): s.windows(a,b,yy,step=11,w=4,h=3,col=OR,on=.5)
    s.rect(200,316,1590,10,46,"gold",bevel=3,h=4); s.rect(300,636,420,8,46,"gold",bevel=3,h=4); s.rect(1220,636,520,8,46,"gold",bevel=3,h=4)
    for sx,sy,q in((230,262,-1),(270,668,1)): s.plate([(sx,sy),(sx-190,sy+q*130),(sx-90,sy+q*146),(sx+240,sy+q*10)],22,"hull",bevel=12,h=12,seams=(70,22)); s.plate([(sx-180,sy+q*122),(sx-90,sy+q*136),(sx-20,sy+q*102),(sx-116,sy+q*88)],28,"gold",bevel=3,h=3)
    for x in(420,520,620): s.turret(x,198,20,40,"mid")
    for x in(1180,1270): s.turret(x,198,20,40,"mid")
    return s.render()
class Long(Ship):
    """everything ahead of x = CUT moves L px towards the bow, so that plates crossing it stretch"""
    CUT,L=2660,0
    def fx(s,x): return x+s.L if x>s.CUT else x
    def plate(s,pts,*a,**k): return Ship.plate(s,pts if isinstance(pts,np.ndarray) else [(s.fx(x),y) for x,y in pts],*a,**k)
    def mask(s,pts): return Ship.mask(s,[(s.fx(x),y) for x,y in pts])
    def rect(s,x,y,w,t,z,mat,c=0,**k):
        a,b=s.fx(x),s.fx(x+w); L,s.L=s.L,0
        try: return Ship.rect(s,a,y,b-a,t,z,mat,c,**k)
        finally: s.L=L
    def windows(s,a,b,y,**k): L=s.L; a,b=s.fx(a),s.fx(b); s.L=0; Ship.windows(s,a,b,y,**k); s.L=L
    def turret(s,x,*a,**k): L=s.L; x=s.fx(x); s.L=0; Ship.turret(s,x,*a,**k); s.L=L
def morningstar(L=4400):
    """晨星号: city ark. Cathedral spines, garden domes, a halo at the stern. L = length of the inserted city districts in px."""
    W,H=4600+L,1190; s=Long(W,H,{**ALLY,"glass":(74,128,150),"leaf":(70,120,72)},31); s.oy=110; y,x=np.mgrid[0:H,0:W]; y=y-110
    s.L=L; s.plate([(330,560),(3900,540),(3980,620),(3900,720),(330,730)],0,"dark",bevel=16,h=14,seams=(70,28)); s.L=L; F=Ship.mask(s,[(360,570),(3880+L,560),(3880+L,710),(360,720)]); s.L=0; s.greeble(F,1,"pipe",900+L//5,size=(8,46)); s.greeble(F,6,"mid",500+L//9,size=(8,40)); s.pipes(420,3850+L,668,5,14,"pipe",gap=8,r=3)
    for yy,r in((540,44),(640,64),(744,44)): s.engine(330,yy,r,16,"mid",CY,L=r*1.9)
    for i in range(30+L//114): X=470+i*114; s.plate([(X,540),(X+40,540),(X+50,560),(X+50,724),(X+40,746),(X,746),(X-10,724),(X-10,560)],22,"mid",bevel=8,h=9,seams=(40,26)); s.rect(X+12,624,16,34,29,"gold",c=6,bevel=4,h=4)
    s.L=L; raw=lambda f:(setattr(s,"L",0),f(),setattr(s,"L",L))
    # long upper hull with stepped decks, sweeping prow
    s.plate([(420,470),(900,430),(3300,420),(3900,500),(4400,600),(4560,650),(3900,620),(420,600)],32,"hull",bevel=20,h=18,seams=(96,26)); s.plate([(620,380),(3050,366),(3300,428),(560,440)],42,"hull",bevel=14,h=14,seams=(80,22))
    s.plate([(460,700),(3900,680),(4560,652),(4300,740),(3700,850),(2900,900),(900,890),(540,800)],32,"hull",bevel=20,h=18,seams=(96,26)); s.plate([(1100,880),(2700,890),(2480,990),(1300,980)],26,"hull",bevel=16,h=15,seams=(70,22)); s.plate([(1500,972),(2260,980),(2140,1060),(1620,1056)],20,"mid",bevel=14,h=13,seams=(50,20))
    # garden domes
    s.L=0
    for X,r in((1240,150),(2560,150),(2910+L,104),*[(2560+L*q,r) for q,r in((.13,110),(.21,150),(.29,110),(.70,110),(.78,150),(.86,110),(1.0,130))]):
        d=np.hypot(x-X,(y-380)*1.05); top=(y<382); s.plate((d<r+16)&top,48,"gold",bevel=5,h=6); s.plate((d<r+6)&top,50,"glass",bevel=r*.7,h=16,cut=True); inn=(d<r-6)&(y>380-r*.42+12*np.sin(x/17)+7*np.sin(x/7.3))&top; s.plate(inn,49,"leaf",bevel=6,h=5,tone=.02,cut=True)
        for a in np.linspace(np.pi*1.08,np.pi*1.92,7): c,n=np.cos(a),np.sin(a); s.plate([(X-3,380),(X+c*r-3,380+n*r/1.05),(X+c*r+3,380+n*r/1.05),(X+3,380)],58,"hull",bevel=2,h=2)
        for q in(.55,.8): s.plate((np.abs(d-r*q)<2)&top,58,"hull",bevel=1,h=1)
        s.rect(X-r-24,376,2*r+48,14,60,"hull",c=5,bevel=5,h=5)
    # cathedral towers amidships
    T=((-366,190,64),(-256,268,76),(-136,350,92),(0,430,120),(144,350,92),(260,262,76),(366,180,64))
    for X,h,w in[(1986+x,h,w) for x,h,w in T]+[(2560+L*.5+x*1.15,h*1.0,w) for x,h,w in T]:
        yb=384; s.plate([(X-w/2,yb),(X-w/2,yb-h*.55),(X-w*.36,yb-h*.62),(X-w*.3,yb-h*.86),(X,yb-h),(X+w*.3,yb-h*.86),(X+w*.36,yb-h*.62),(X+w/2,yb-h*.55),(X+w/2,yb)],50+h/40,"hull",bevel=w*.2,h=13,seams=(26,17)); s.plate([(X-3,yb-h*.98),(X,yb-h-50),(X+3,yb-h*.98)],56,"gold",bevel=1,h=2)
        s.plate([(X-w*.13,yb-14),(X-w*.13,yb-h*.6),(X,yb-h*.72),(X+w*.13,yb-h*.6),(X+w*.13,yb-14)],48+h/40,"glass",bevel=3,h=-3,cut=True); s.rect(X-w*.5-3,yb-h*.5,w+6,6,66,"gold",bevel=2,h=3)
        for r in range(int(h*.5/11)): s.windows(X-w*.42,X-w*.16,yb-18-r*11,step=7,w=3,h=4,on=.75); s.windows(X+w*.2,X+w*.46,yb-18-r*11,step=7,w=3,h=4,on=.75)
        k=s.mask([(X-w*.08,yb-18),(X-w*.08,yb-h*.57),(X,yb-h*.66),(X+w*.08,yb-h*.57),(X+w*.08,yb-18)]); s.light(k&(y%9<7),(190,236,255))
    # bridge near the prow
    s.L=L
    s.plate([(3040,372),(3090,300),(3260,292),(3420,350),(3520,436),(3040,430)],54,"hull",bevel=14,h=14,seams=(50,20)); s.light(s.mask([(3130,318),(3256,310),(3380,356),(3420,382),(3130,340)]),CY); s.rect(3060,398,420,8,64,"gold",bevel=3,h=3)
    s.L=0
    # halo
    d=np.hypot((x-760),(y-430)/1.0); s.plate((d<300)&(d>246)&(y<470),24,"hull",bevel=14,h=13,seams=(50,24)); s.plate((d<280)&(d>268)&(y<470),32,"gold",bevel=4,h=4)
    for a in np.linspace(np.pi*1.05,np.pi*1.95,26): X,Y=int(760+np.cos(a)*256),int(430+np.sin(a)*256); s.lit[Y+109:Y+113,X-1:X+3]=(*CY,255)
    # hangar mouths
    for X in(860,1080,*[2700+q*230 for q in range((L+440)//230)]): s.plate([(X,770),(X+170,770),(X+184,786),(X+170,824),(X,824),(X-14,786)],44,"gold",bevel=4,h=5); s.plate([(X+6,776),(X+164,776),(X+174,788),(X+164,818),(X+6,818),(X-4,788)],34,"dark",bevel=4,h=-4,cut=True); s.windows(X+10,X+160,781,step=12,w=7,h=2,col=CY,on=1)
    s.L=L
    for yy,a,b in((398,640,3000),(410,640,3000),(450,900,3300),(462,900,3300),(474,900,3400),(520,520,3860),(532,520,3860),(580,520,4000),(710,560,3900),(722,560,3900),(842,900,3600),(854,900,3500),(910,1160,2620),(922,1160,2620),(934,1180,2600),(1000,1540,2220),(1012,1560,2200)): s.windows(a,b,yy,step=10,w=3,h=3,on=.6)
    s.plate([(430,492),(900,446),(3300,440),(3900,520),(4480,632),(4480,640),(3900,532),(3300,452),(900,458),(430,504)],50,"gold",bevel=3,h=4); s.plate([(560,806),(900,874),(2900,884),(3700,836),(3700,842),(2900,892),(900,882),(560,816)],50,"gold",bevel=2,h=3)
    s.L=0
    for X in(1000,1420,2760,2760+L*.36,2760+L*.64,2760+L,3480+L): s.turret(X,438 if X>3300+L else 374,24,48,"mid")
    for X in(1000,1200,*[2820+L*q for q in(0,.2,.4,.6,.8,1)],3040+L,3260+L): s.turret(X,892 if X<3000+L else 880,24,36,"mid",up=False)
    return s.render()
def cached(name):
    """painted ship, kept on disk until yard.py or fleet.py changes"""
    import hashlib, os
    from PIL import Image
    d=os.path.dirname(os.path.abspath(__file__)); k=hashlib.md5(b"".join(open(d+"/"+f,"rb").read() for f in("yard.py","fleet.py"))).hexdigest()[:10]; b="/tmp/fleetcache/%s_%s_"%(name,k); os.makedirs("/tmp/fleetcache",exist_ok=True)
    if not os.path.exists(b+"1.png"):
        for i,im in enumerate(globals()[name]()): im.save(b+"%d.png"%i)
    return tuple(Image.open(b+"%d.png"%i).convert("RGBA") for i in(0,1))
def ark_short(): return morningstar(0)
if __name__=="__main__":
    import sys
    from PIL import Image
    for n in sys.argv[1:]: im=globals()[n]()[0]; bg=Image.new("RGBA",im.size,(16,18,34,255)); bg.alpha_composite(im); bg.save("/tmp/s_%s.png"%n)
