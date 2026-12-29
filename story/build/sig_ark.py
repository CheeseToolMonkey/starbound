"""One-off pieces of the twelve districts. y grows downwards; u is the phase of the movement."""
import math
from decor import *
s_=lambda u,k=1,o=0: math.sin((u*k+o)*2*math.pi)
c_=lambda u,k=1,o=0: math.cos((u*k+o)*2*math.pi)
def rope(p,P,mat,v=4):
    """a thin line that hangs in the air"""
    p.line(spline(P,8) if len(P)>2 else P,mat,v,None,on=False)
def steam(p,x,y,u,h=20,n=3,w=3):
    for i in range(n): q=(u+i/n)%1; r=w*(.5+q); p.poly(ngon(x+3*s_(q,1,i/3),y-q*h,r,7),"ivory",bevel=1,line=False,sym=None,base=4 if q<.6 else 3)
def flame(p,x,y,h,w,u,m="red",col="fire"):
    k=1+.16*s_(u); d=w*.3*c_(u); p.poly([(x-w,y),(x-w*.7,y-h*.45*k),(x+d,y-h*k),(x+w*.7,y-h*.4*k),(x+w,y)],m,bevel=1.5,base=4,sym=None); p.gem([(x-w*.5,y),(x-w*.3,y-h*.3*k),(x+d*.6,y-h*.62*k),(x+w*.4,y-h*.28*k),(x+w*.5,y)],col,sym=None)
# ---- engine
@sig("engine","piston",11,11,n=6,light="fire",text="十二座反应堆的喘息都从这里走。它一停，整条船会安静得可怕。",cycle=1.4)
def _(p,u):
    d=10*s_(u); a=u*2*math.pi; p.box(0,76,88,12,"iron",bevel=3); p.poly([(8,76),(14,40),(34,40),(40,76)],"iron",bevel=3); p.box(12,8,26,34,"steel",c=3,bevel=3); [p.box(10,y,30,4,"copper",bevel=1.5) for y in(12,34)]; p.gem([(22,18),(27,18),(27,31),(22,31)],"fire",rim="iron"); m_x=64; p.ball(m_x,46,22,"copper"); p.ball(m_x,46,16,"black"); [p.limb([(m_x,46),(m_x+19*math.cos(a+i*1.257),46+19*math.sin(a+i*1.257))],[2.5,2.5],"copper") for i in range(5)]; hx,hy=m_x+13*math.cos(a),46+13*math.sin(a)
    p.limb([(26,50+d*.2),(hx,hy)],[3.4,3],"steel"); p.ball(hx,hy,4,"brass"); p.ball(m_x,46,6,"iron"); p.gem(ngon(m_x,46,3,8),"fire"); p.poly([(54,76),(60,60),(68,60),(74,76)],"iron",bevel=2); p.box(4,70,80,3,"copper",bevel=1)
@sig("engine","gauges",10,8,"wall",n=6,light="fire",text="第七个指针永远指着红区。值班员说那是它的性格。",cycle=2)
def _(p,u):
    p.box(0,0,80,64,"iron",c=6,bevel=3); 
    for i,(x,y,r) in enumerate(((20,21,15),(56,18,12),(18,48,10),(42,46,12),(66,45,9))):
        p.ball(x,y,r,"copper"); p.ball(x,y,r-3,"ivory"); t=2.4+(1.2+.5*i%2)+.5*s_(u,1+i%2,i*.2); [p.line([(x+(r-4)*math.cos(q),y+(r-4)*math.sin(q)),(x+(r-6)*math.cos(q),y+(r-6)*math.sin(q))],"red" if q>5 else "night",3) for q in np.arange(2.6,6.9,.5)]; p.line([(x,y),(x+(r-5)*math.cos(t+1),y+(r-5)*math.sin(t+1))],"red",3); p.ball(x,y,2,"brass")
    [p.glow([(x,59),(x+4,59)],"fire" if (int(u*6)+x//12)%3 else "red",halo=False) for x in range(8,74,12)]
@sig("engine","altar",9,9,n=5,light="fire",text="先鞠躬，再看仪表。",cycle=.7)
def _(p,u):
    p.box(0,62,72,10,"iron",bevel=2.5); p.box(8,48,56,15,"iron",c=2,bevel=3); m_gear(p,36,55,6,"copper","fire"); p.poly([(18,48),(24,38),(48,38),(54,48)],"copper",bevel=2.5); [p.box(x,10,7,40,"iron",bevel=2) for x in(4,61)]; [p.gem([(x+3,2),(x+6,8),(x+3,14),(x,8)],"fire",rim="copper") for x in(4,61)]; p.poly([(10,14),(36,3),(61,14),(61,20),(36,9),(10,20)],"copper",bevel=2); flame(p,36,38,24,10,u); [p.glow([(x,68),(x+5,68)],"fire",halo=False) for x in(12,32,54)]
@sig("engine","coolant",6,11,n=6,light="cyan",text="冷却液。喝起来像薄荷，这是第一个试过的人留下的话。",cycle=1.8)
def _(p,u):
    p.box(3,78,42,10,"iron",bevel=2.5); p.box(3,0,42,10,"iron",c=3,bevel=2.5); p.box(8,8,32,72,"steel",bevel=2,base=2); p.gem([(12,14),(35,14),(35,76),(12,76)],"cyan"); [p.poly(ngon(12+5+(i*7)%16+1.5*s_(u,2,i*.3),76-((u+i*.17)%1)*60,1.5+i%3,8),"blue",bevel=1,base=6) for i in range(7)]; p.box(6,40,36,5,"copper",bevel=1.5); [p.box(x,8,3,72,"steel",bevel=1) for x in(8,37)]; p.limb([(39,20),(44,24),(44,80)],[2.4,2.4,2.4],"copper")
# ---- dock
# 屋顶设备：没有碰撞，底图和亮层先留空白，画面由 Codex 的成品图覆盖；只由 roofs.py 摆在屋顶上
for k_,t_ in dict(radar="接收天线。每天夜里对着第十五号泊位转一次，没有人给它排过这个班。",cooler="双扇散热机。左边那扇快半拍，机修工说它在赶时间。",tug="牵引臂。座舱里有一只坐垫，形状已经和上一任驾驶员一样了。").items(): sig("dock",k_,18,6,"roof",text=t_)(lambda p,u:None)
@sig("dock","crane",16,10,"top",n=1,text="三号吊车。昨晚自己动过一下。")
def _(p,u):
    p.box(0,0,128,7,"steel",bevel=2); [p.line([(x,2),(x+4,5)],"gold",5) for x in range(4,122,8)]; p.box(40,5,40,14,"gold",c=3,bevel=3); m_anchor(p,60,12,5,"ivory","cyan"); [p.line([(x,18),(x,48)],"steel",4,on=False) for x in(50,51,69,70)]; p.box(44,46,32,10,"steel",c=2,bevel=2.5); p.limb([(60,56),(60,62),(68,70),(60,78),(51,72)],[3,3,3,2.4,1.4],"gold"); p.box(96,5,20,18,"steel",c=2,bevel=2); p.gem([(100,9),(112,9),(112,16),(100,16)],"cyan")
@sig("dock","nozzle",11,8,text="护卫舰的备用喷口。里面住着一窝机械虫，请勿点火。")
def _(p,u):
    p.box(6,56,76,8,"gold",bevel=2); [p.poly([(x,57),(x+5,38),(x+11,38),(x+16,57)],"steel",bevel=2) for x in(14,56)]; p.poly([(2,4),(30,14),(30,42),(2,54)],"iron",bevel=3); p.poly([(5,10),(24,17),(24,39),(5,48)],"black",bevel=2); [p.line([(8+i*5,12+i*2),(8+i*5,46-i*2)],"iron",4) for i in range(4)]; p.box(30,10,26,36,"steel",c=3,bevel=3); [p.box(x,8,5,40,"gold",bevel=1.5) for x in(34,48)]; p.poly([(56,14),(74,20),(84,20),(84,36),(74,36),(56,42)],"steel",bevel=3); p.limb([(40,8),(48,2),(66,4),(70,20)],[2,2,2,2],"copper"); p.glow([(60,28),(70,28)],"cyan")
@sig("dock","berths",13,7,"wall",n=4,light="cyan",text="十五个泊位，十四艘船。第十五行每天照样更新：未归。",cycle=3)
def _(p,u):
    p.box(0,4,104,52,"steel",c=4,bevel=3); p.box(5,9,94,42,"black",c=2,bevel=1); [p.box(x,0,4,6,"gold",bevel=1) for x in(12,88)]
    for i in range(9):
        x,y=9+(i%3)*31,13+(i//3)*13; on=(i+int(u*4))%5!=0; p.poly([(x,y+4),(x+7,y+1),(x+15,y+4),(x+7,y+7)],"gold" if on else "night",bevel=1); p.glow([(x+18,y+2),(x+24,y+2)],"cyan" if on else "red",halo=False); p.glow([(x+18,y+5),(x+18+3*(i%3),y+5)],"cyan" if on else "red",halo=False)
@sig("dock","pump",6,9,n=4,light="cyan",text="氦三，每升八像素。抽烟的人请去隔壁星系。",cycle=.8)
def _(p,u):
    p.box(4,62,40,10,"gold",bevel=2); p.box(6,8,30,56,"steel",c=4,bevel=3); p.box(10,13,22,16,"black",c=1,bevel=1); [p.glow([(12,16+i*4),(12+[14,9,17][(i+int(u*4))%3],16+i*4)],"cyan",halo=False) for i in range(3)]; m_anchor(p,21,42,8,"gold","cyan"); p.limb([(36,20),(45,24),(43,46),(38,54),(36,40)],[1.8]*5,"black",base=4); p.box(33,34,7,10,"red",bevel=1.5); p.glow([(12,58),(12+int(18*u),58)],"cyan"); p.gem(ngon(21,4,4,8),"cyan" if u<.5 else "red",rim="gold")
@sig("dock","suits",9,8,text="出舱服。左起第三件里有人，正在午睡。")
def _(p,u):
    p.box(0,0,72,64,"steel",c=2,bevel=2.5,base=2); p.box(3,56,66,6,"gold",bevel=1.5)
    for i,m in enumerate(("ivory","gold","blue")): x=13+i*23; p.box(x-9,5,19,50,"night",bevel=1); p.poly([(x-7,24),(x+7,24),(x+8,40),(x+5,53),(x+1,53),(x,42),(x-1,53),(x-5,53),(x-8,40)],m,bevel=2); p.ball(x,16,8,m); p.poly([(x-5,14),(x+5,14),(x+4,20),(x-4,20)],"blue",bevel=1); p.glow([(x-3,15),(x,15)],"cyan",halo=False); p.box(x-3,29,7,6,"red" if i==1 else "gold",bevel=1); i==2 and p.glow([(x-2,18),(x+2,18)],"white",halo=False)
# ---- forge
@sig("forge","ingots",14,6,n=6,light="fire",text="铁锭一块接一块走过去。有一块上面写着“别”。",cycle=1)
def _(p,u):
    [p.box(x,30,6,18,"black",bevel=2) for x in(6,52,98)]; p.box(0,24,112,9,"black",c=4,bevel=2); [(p.ball(5+i*14.5,28,3.5,"brass"),p.line([(5+i*14.5-2*c_(u),28-2*s_(u)),(5+i*14.5+2*c_(u),28+2*s_(u))],"brass",1)) for i in range(8)]
    for i in range(5): x=(i*24+u*24)%112-6; p.poly([(x,24),(x+3,16),(x+13,16),(x+16,24)],"red",bevel=2,base=5); p.glow([(x+4,18),(x+12,18)],"fire"); p.glow([(x+2,22),(x+13,22)],"fire",halo=False)
    p.box(0,4,12,22,"black",c=2,bevel=2); p.box(100,2,12,24,"black",c=2,bevel=2); p.glow([(5,9),(5,20)],"fire",w=2); p.glow([(106,8),(106,20)],"fire")
@sig("forge","hammer",9,13,n=6,light="fire",text="一百吨。敲核桃的时候，它也只用一百吨。",cycle=1.1)
def _(p,u):
    y=[0,-14,-26,-30,-20,0][int(u*6)%6]; p.box(0,92,72,12,"black",bevel=3); [p.box(x,6,10,88,"iron",bevel=2.5) for x in(3,59)]; p.box(0,0,72,14,"brass",c=3,bevel=3); m_hammer(p,36,7,5,"steel","fire"); [p.line([(x,18+i*8),(x+5,18+i*8)],"brass",5) for x in(6,61) for i in range(9)]; p.box(32,12,8,46+y,"steel",bevel=2); p.box(17,54+y,38,22,"iron",c=3,bevel=3); p.glow([(24,65+y),(47,65+y)],"fire"); p.poly([(20,92),(24,84),(48,84),(52,92)],"iron",bevel=2); p.poly([(26,84),(28,79),(44,79),(46,84)],"red",bevel=1.5,base=5); p.glow([(29,81),(43,81)],"fire",w=2); y==0 and [p.glow([(36+d*(18+i*4),80-i*5)],"fire",on=False) for d in(-1,1) for i in range(4)]
@sig("forge","bell",9,9,text="造了十一年的钟。每次敲都像锅。")
def _(p,u):
    [p.box(x,4,7,68,"wood",bevel=2) for x in(2,63)]; p.box(0,0,72,8,"wood",bevel=2); [p.line([(x,8),(x,16)],"steel",4,on=False) for x in(31,40)]; p.poly([(28,14),(44,14),(50,34),(54,48),(62,58),(10,58),(18,48),(22,34)],"brass",bevel=4,grad=1); [p.line([(a,y),(b,y)],"brass",1) for a,b,y in((22,50,34),(18,54,48))]; m_hammer(p,36,40,6,"steel","fire"); p.limb([(46,24),(42,33),(47,41),(43,50)],[1,1.2,1.2,.8],"black"); p.ball(36,61,5,"iron"); p.poly([(4,71),(12,65),(20,71)],"black",bevel=1.5)
@sig("forge","quench",9,6,n=5,light="fire",text="淬火槽。水是凉的，直到它不凉。",cycle=1.6)
def _(p,u):
    steam(p,28,26,u,24,4,4); steam(p,48,24,(u+.4)%1,22,3,3); p.poly([(2,26),(69,26),(64,47),(7,47)],"black",bevel=3); [p.box(x,25,5,22,"brass",bevel=1.5) for x in(12,54)]; p.box(5,24,62,5,"blue",bevel=1,base=5); p.poly(rot([(30,4),(35,4),(35,32),(30,32)],.35,(33,28)),"red",bevel=1.5,base=5); p.glow([(38,14),(35,24)],"fire")
# ---- homes
@sig("homes","laundry",15,6,"wall",n=6,text="离真空只有两米，晒得很干。",cycle=2.4)
def _(p,u):
    rope(p,[(0,3),(60,9),(119,3)],"ivory"); r=np.random.default_rng(4)
    for i,(k,m) in enumerate((("shirt","cloth"),("sheet","ivory"),("sock","red"),("dress","teal"),("shirt","gold"),("sock","blue"),("towel","moss"))):
        x=8+i*16; y=6+4*math.sin(x/119*3.14); d=2.4*s_(u,1,i*.13)
        if k=="shirt": p.poly([(x-7,y+2),(x-2,y),(x+3,y),(x+8,y+2),(x+7+d*.3,y+9),(x+4,y+8),(x+4+d,y+20),(x-3+d,y+20),(x-3,y+8),(x-6,y+9)],m,bevel=2)
        elif k=="sheet" or k=="towel": h=30 if k=="sheet" else 22; p.poly([(x-7,y),(x+7,y),(x+8+d,y+h),(x+d,y+h-2),(x-7+d,y+h)],m,bevel=2); p.line([(x-6+d*.8,y+h-6),(x+6+d*.8,y+h-6)],m,1)
        elif k=="dress": p.poly([(x-3,y),(x+4,y),(x+3,y+9),(x+9+d,y+28),(x-8+d,y+28),(x-2,y+9)],m,bevel=2); p.line([(x-2,y+10),(x+3,y+10)],"gold",5)
        else: [p.poly([(q,y),(q+4,y),(q+4+d*.5,y+9),(q+8+d*.5,y+12),(q+6+d*.5,y+14),(q+d*.5,y+12)],m,bevel=1.2) for q in(x-6,x+2)]
@sig("homes","cat",5,9,n=6,text="军官编制。请先敬礼。",cycle=1.8)
def _(p,u):
    p.box(3,66,34,6,"wood",bevel=2); p.box(16,14,7,54,"sand",bevel=1.5); [p.line([(16,y),(22,y+2)],"sand",1) for y in range(18,64,4)]; p.box(2,42,22,5,"cloth",bevel=1.5); p.box(18,24,21,5,"cloth",bevel=1.5); p.box(6,14,28,5,"cloth",bevel=1.5); p.box(23,50,15,16,"wood",c=4,bevel=2); p.ball(31,58,4.5,"night")
    d=4*s_(u); p.limb([(29,12),(35,12+d*.4),(36,5+d),(33,2+d)],[1.8,1.6,1.4,1.2],"black",base=4); p.poly([(11,14),(12,6),(18,4),(28,6),(31,14)],"black",bevel=2,base=4); p.ball(13,5,4.6,"black"); p.poly([(9,3),(9,-1),(12,1)],"black",bevel=1); p.poly([(14,1),(17,-1),(17,3)],"black",bevel=1); u<.84 and [p.glow([(x,5)],"green",halo=False) for x in(11,14)]; p.box(8,8,12,2,"red",bevel=1); p.glow([(12,10)],"gold",on=False)
@sig("homes","piano",9,7,text="走音的琴。整栋楼的人都会弹同一首歌的前八个小节。")
def _(p,u):
    p.box(2,4,68,34,"wood",c=2,bevel=3); p.box(0,0,72,6,"wood",bevel=2); p.box(8,10,24,18,"cloth",bevel=1); p.box(40,10,24,18,"cloth",bevel=1); m_house(p,36,18,5,"gold","gold"); p.box(0,36,72,7,"wood",bevel=1.5); p.box(4,34,64,5,"ivory",bevel=1,base=5); [p.line([(x,34),(x,36)],"night",1) for x in range(7,66,3) if (x//3)%7 not in(2,6)]; [p.box(x,42,6,14,"wood",bevel=1.5) for x in(2,64)]; p.box(24,30,24,5,"ivory",bevel=1); [(p.box(x,-4+0,3,1,"ivory"),p.glow([(x+1,1)],"fire",on=False)) for x in(12,58)]; p.line([(34,43),(34,54)],"brass",5,on=False); p.line([(38,43),(38,54)],"brass",5,on=False); p.box(3,53,66,3,"wood",bevel=1)
@sig("homes","tent",9,7,light="gold",text="里面是灰垩星。不许大人登陆。")
def _(p,u):
    p.poly([(36,4),(70,54),(2,54)],"cloth",bevel=3,split=1); [p.line([(36,6),(36+d,52)],"cloth",1) for d in(-22,22)]; p.poly([(36,16),(48,54),(24,54)],"gold",bevel=1,base=4); p.gem([(36,22),(44,53),(28,53)],"gold"); p.poly([(28,53),(29,46),(33,43),(37,46),(38,53)],"night",bevel=1); p.line([(36,4),(36,0)],"wood",5,on=False); p.poly([(36,0),(46,2),(36,5)],"red",bevel=1); [p.poly([(12+i*8,40-i*9),(17+i*8,40-i*9),(14+i*8,46-i*9)],m,bevel=1) for i,m in enumerate(("teal","gold","blue"))]
# ---- market
@sig("market","ramen",14,10,n=6,light="pink",text="叶族风味拉面。试吃免费，后悔收费。",cycle=1.6)
def _(p,u):
    steam(p,30,38,u,26,4,3); steam(p,42,38,(u+.5)%1,24,3,3); p.poly([(2,14),(10,2),(101,2),(109,14),(109,20),(2,20)],"flesh",bevel=3); [p.poly([(x,18),(x+9,18),(x+9,25),(x+4.5,29),(x,25)],"flesh" if i%2 else "ivory",bevel=1.5) for i,x in enumerate(range(3,104,9))]; [p.box(x,20,3,50,"violet",bevel=1) for x in(6,102)]; p.box(4,46,104,22,"night",bevel=3); top(p,SET["market"],0,43,112,6,"violet"); m_fish(p,24,58,8,"violet","pink"); [p.glow([(44+i*11,54),(52+i*11,54)],"pink") or p.glow([(48+i*11,51),(48+i*11,62)],"pink") for i in range(5)]; [p.poly([(x,43),(x-2,37),(x+12,37),(x+10,43)],"ivory",bevel=1.5) for x in(66,82)]; p.poly([(24,43),(22,33),(50,33),(48,43)],"steel",bevel=2); p.box(21,32,30,3,"steel",bevel=1); [(p.ball(x,74,6,"brass"),p.ball(x,74,2,"night")) for x in(20,92)]; d=1.5*s_(u); [(p.line([(x,20),(x+d,26)],"steel",4,on=False),p.gem(ngon(x+d,31,4.5,8),"fire" if x%2 else "pink",rim="night")) for x in(14,97)]
@sig("market","tank",7,10,n=6,light="cyan",text="会发光的鱼。买一条，它会在梦里告诉你另一条的价钱。",cycle=2.4)
def _(p,u):
    p.box(0,68,56,12,"night",bevel=2.5); p.box(0,0,56,9,"night",c=2,bevel=2.5); p.box(3,8,50,62,"blue",bevel=2,base=2); [p.poly([(x+2*s_(u,1,y/60),y),(x+3+2*s_(u,1,y/60),y),(x+3,y+12),(x,y+12)],"leaf",bevel=1,line=False) for x in(10,42) for y in range(34,66,12)]
    for i,(y,m,g) in enumerate(((20,"flesh","pink"),(33,"gold","gold"),(46,"violet","violet"),(58,"teal","cyan"))): t=(u+i*.27)%1; d=1 if t<.5 else -1; x=12+32*(t*2 if t<.5 else 2-t*2); p.poly([(x+d*6,y),(x,y-4),(x-d*5,y),(x-d*9,y-3),(x-d*9,y+4),(x-d*5,y+1),(x,y+4)],m,bevel=1.5,base=4); p.glow([(x-d*2,y),(x+d*2,y)],g)
    [p.box(x,8,3,62,"violet",bevel=1) for x in(1,52)]; p.glow([(8,5),(47,5)],"pink"); m_fish(p,28,75,5,"violet","pink")
@sig("market","dragon",18,7,"wall",n=4,light="pink",text="霓虹龙。尾巴上坏了一节，老板说那是隐身的部分。",cycle=.9)
def _(p,u):
    P=spline([(134,30),(116,14),(98,38),(78,18),(58,40),(38,18),(22,26)],8); n=len(P)
    for i in range(n-1):
        if 14<i<19: continue
        c=("pink","violet","blue","cyan")[(i//4+int(u*4))%4]; w=7*min(1,i/14+.25); a,b=P[i],P[i+1]; t=math.atan2(b[1]-a[1],b[0]-a[0]); nx,ny=-math.sin(t)*w*.5,math.cos(t)*w*.5; p.glow([(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny)],c,w=2,on=False,halo=False); p.glow([(a[0]-nx,a[1]-ny),(b[0]-nx,b[1]-ny)],c,w=2,on=False,halo=False); i%5==2 and i>18 and p.glow([(a[0]-nx,a[1]-ny),(a[0]-nx*2.4+3,a[1]-abs(ny)*2.6)],"gold",w=2,on=False,halo=False)
    p.glow([(24,18),(14,16),(6,22),(3,28),(12,29),(5,34),(14,37),(24,33)],"pink",w=2,on=False,halo=False); p.gem(ngon(16,22,2.2,6),"gold"); p.glow([(22,17),(30,8),(28,4)],"gold",w=2,on=False,halo=False); p.glow([(5,25),(0,18)],"cyan",w=2,on=False,halo=False); [p.glow([(x,y),(x-3,y+8),(x+3,y+11)],"gold",w=2,on=False,halo=False) for x,y in((62,42),(98,40))]
@sig("market","claw",6,10,n=6,light="pink",text="抓娃娃机。里面有一只娃娃，眼睛是真的。",cycle=2.6)
def _(p,u):
    x=24+10*s_(u); y=22+10*max(0,s_(u,1,.75)); p.box(0,52,48,28,"violet",c=2,bevel=3); p.box(2,0,44,54,"night",c=3,bevel=3); p.box(6,12,36,38,"blue",bevel=1,base=1,flat=True); p.glow([(9,6),(38,6)],"pink"); p.line([(x,12),(x,y)],"steel",5); [p.limb([(x,y),(x+d*5,y+4),(x+d*3,y+10)],[1.4,1.3,1],"steel") for d in(-1,1)]; [p.ball(a,b,4,m) for a,b,m in((11,46,"flesh"),(20,47,"gold"),(29,46,"teal"),(37,47,"leaf"),(15,40,"violet"),(33,40,"red"))]; [p.glow([(q,40)],"white",halo=False) for q in(32,34)]; p.box(6,56,16,14,"black",bevel=1.5); p.ball(32,58,3,"red"); p.box(30,60,5,4,"night",bevel=1); m_fish(p,34,72,5,"violet","pink")
@sig("market","string",16,4,"top",n=4,light="pink",text="一串灯笼，每天晚上由同一个人点亮。没有人见过那个人。",cycle=2)
def _(p,u):
    rope(p,[(0,1),(32,9),(64,3),(96,9),(127,1)],"wood",5); 
    for i,(x,y) in enumerate(((14,6),(32,10),(50,7),(78,7),(96,10),(114,6))): d=1.6*s_(u,1,i*.2); m=("flesh","gold","violet")[i%3]; p.poly([(x-3,y+1),(x+3,y+1),(x+6+d,y+6),(x+5+d,y+12),(x+2+d,y+15),(x-2+d,y+15),(x-5+d,y+12),(x-6+d,y+6)],m,bevel=1.5,base=4); p.gem(ngon(x+d,y+8,3,8),("pink","gold","violet")[i%3]); p.line([(x+d,y+15),(x+d*1.6,y+19)],"gold",5,on=False)
# ---- races: one monument for each people
@sig("races","hylotl",11,8,n=6,light="cyan",text="鲛人的水池。水声调得很轻，怕吵到邻居。",cycle=1.4)
def _(p,u):
    p.poly([(2,46),(85,46),(78,63),(9,63)],"stone",bevel=3); p.box(6,42,76,6,"blue",bevel=1,base=5); p.limb([(20,44),(18,26),(28,12),(44,16)],[4,3.6,3.4,3],"leaf",rings=6); [p.poly(ngon(45+q*13,18+q*q*24+((u+k*.25)%.25)*9,1.7,6),"blue",bevel=1,base=6,line=False) for k,q in enumerate(np.linspace(.05,1,7))]; [p.poly([(x+4*s_(u),40),(x-7+4*s_(u),36),(x-13+4*s_(u),40),(x-7+4*s_(u),43)],m,bevel=1.5,base=4) for x,m in((44,"red"),(72,"gold"))]; [p.poly(ngon(x,43,5,8,ry=2),"leaf",bevel=1) for x in(30,56)]; p.glow([(56,40)],"pink",on=False); m_shell(p,43,55,5,"ivory","cyan")
@sig("races","floran",6,12,light="green",text="叶族的骨柱。最上面那颗是假的，下面那些不要问。")
def _(p,u):
    p.poly([(10,95),(14,84),(34,84),(38,95)],"moss",bevel=2.5); p.limb([(24,86),(22,60),(26,34),(24,8)],[5,4.4,4,3.4],"wood",rings=8); [m_skull(p,24+d,y,r,"bone","green") for y,r,d in((74,9,-1),(54,8,2),(36,7,-1),(18,8,0))]; [p.limb([(24+d*6,y),(24+d*15,y-4),(24+d*19,y-13)],[2.4,1.8,1],"bone") for y,d in((66,1),(66,-1),(44,1),(44,-1))]; [p.poly(rot([(24,0),(28,8),(24,14),(20,8)],q,(24,16)),"leaf",bevel=1.5,split=1) for q in(-1.1,-.5,.5,1.1,0)]; [p.poly([(x,y),(x+3,y+6),(x,y+12),(x-3,y+6)],"flesh",bevel=1) for x,y in((8,56),(41,58),(6,34),(42,34))]
@sig("races","glitch",7,12,n=4,light="gold",text="整点的时候，骑士会举剑。它总是晚四秒，出于礼貌。",cycle=2)
def _(p,u):
    p.box(2,84,52,12,"stone",bevel=3); p.box(8,22,40,64,"stone",c=2,bevel=3); p.poly([(4,24),(28,0),(51,24)],"crimson",bevel=3,split=1); p.ball(28,36,13,"brass"); p.ball(28,36,10,"ivory"); t=u*6.28; p.line([(28,36),(28+7*math.sin(t),36-7*math.cos(t))],"night",1); p.line([(28,36),(32,38)],"red",3); p.box(17,54,22,32,"night",c=6,bevel=1.5); p.poly([(23,84),(22,68),(34,68),(33,84)],"steel",bevel=2); p.box(23,58,10,10,"steel",c=2,bevel=1.5); p.glow([(25,62),(30,62)],"gold"); a=-.9*max(0,s_(u)); p.poly(rot([(35,72),(37,72),(37,54),(36,51),(35,54)],a,(36,72)),"ivory",bevel=1); p.poly([(26,58),(28,53),(31,58)],"red",bevel=1)
@sig("races","avian",11,9,n=5,light="fire",text="翼族的日坛。火不许灭，灭了要重新吵一次要不要信神。",cycle=.8)
def _(p,u):
    for i in range(4): p.box(i*8,60-i*10,88-i*16,12,"sand",bevel=2.5); [p.box(x,63-i*10,5,5,"teal" if (x//10+i)%2 else "red",bevel=1) for x in range(i*8+6,82-i*8,10)]
    p.poly([(32,30),(55,30),(52,22),(35,22)],"gold",bevel=2); flame(p,44,22,20,8,u); [p.poly([(44+d*14,30),(44+d*20,8),(44+d*26,4),(44+d*24,30)],"sand",bevel=2) or m_feather(p,44+d*21,17,6,"teal","fire") for d in(-1,1)]
@sig("races","apex",9,9,n=4,light="cyan",text="猿族的公告屏。上面写着“今日无事”，已经写了六年。",cycle=2)
def _(p,u):
    [p.box(x,40,6,32,"steel",bevel=2) for x in(12,54)]; p.box(4,66,64,6,"steel",bevel=2); p.box(0,0,72,46,"iron",c=4,bevel=3); p.box(5,5,62,36,"black",bevel=1); p.ball(20,23,10,"copper"); p.poly([(13,22),(27,22),(25,31),(15,31)],"sand",bevel=1.5); [p.glow([(x,20),(x+2,20)],"cyan",halo=False) for x in(15,22)]; p.line([(16,27),(24,27)],"night",1); [p.glow([(36,12+i*6),(36+[24,16,26,10][(i+int(u*4))%4],12+i*6)],"cyan" if i!=int(u*4) else "white",halo=False) for i in range(4)]; p.glow([(7,8+int(u*30)),(64,8+int(u*30))],"blue",halo=False)
@sig("races","novakid",7,11,n=6,light="violet",text="一只装满星光的瓶子。酒保说，那是上一任酒保。",cycle=2)
def _(p,u):
    p.box(4,76,48,12,"wood",bevel=3); [p.box(x,72,6,6,"brass",bevel=1.5) for x in(8,42)]; p.poly([(20,10),(35,10),(35,24),(48,40),(48,74),(7,74),(7,40),(20,24)],"violet",bevel=3,base=2); p.gem([(22,28),(33,28),(43,43),(43,70),(12,70),(12,43)],("violet","pink")[0]); [p.poly(ngon(28+(12-i)*c_(u,1,i*.21)*.9,54+i*1.6*s_(u,1,i*.21),1.8,6),"gold",bevel=1,base=6,line=False) for i in range(9)]; p.gem(ngon(28,54,6+1.4*s_(u),10),"white"); p.box(18,4,20,8,"brass",c=2,bevel=2); p.box(14,80,28,5,"brass",bevel=1)
@sig("races","human",8,11,text="地球。按真实比例缩小，按真实记忆放大。")
def _(p,u):
    p.box(6,78,52,10,"stone",bevel=3); p.poly([(20,78),(26,62),(38,62),(44,78)],"brass",bevel=2.5); p.ball(32,34,26,"blue"); [p.poly(P_,"leaf",bevel=2) for P_ in([(16,18),(28,12),(32,18),(26,26),(28,34),(20,34),(13,27)],[(38,24),(50,22),(56,32),(50,44),(42,46),(38,36)],[(24,42),(34,42),(36,52),(28,56),(22,50)])]; p.poly(ngon(32,34,30,28)[2:14]+ngon(32,34,28,28)[2:14][::-1],"brass",bevel=1); p.glow([(24,20),(27,18)],"white",halo=False); p.box(16,81,32,5,"brass",bevel=1)
# ---- garden
@sig("garden","fountain",15,11,n=6,light="cyan",text="许愿喷泉。池底的硬币来自四十种已经作废的货币。",cycle=1)
def _(p,u):
    p.poly([(2,72),(117,72),(108,87),(11,87)],"sand",bevel=3); p.box(6,68,108,6,"blue",bevel=1,base=5); p.poly([(52,70),(56,44),(63,44),(67,70)],"sand",bevel=2.5); p.poly([(32,40),(87,40),(74,50),(45,50)],"sand",bevel=3); p.box(36,38,48,4,"blue",bevel=1,base=5); p.poly([(56,38),(57,24),(62,24),(63,38)],"sand",bevel=2); m_leaf(p,59.5,16,12,"leaf","green")
    for d in(-1,1):
        for k in range(9): q=(k/9+u/9)%1; p.poly(ngon(59.5+d*(4+18*q),10-14*q*(1-q)*2+30*q*q,1.6,6),"blue",bevel=1,base=6,line=False); p.poly(ngon(59.5+d*(28+16*q),42+28*q*q,1.8,6),"blue",bevel=1,base=6,line=False)
    [p.glow([(x,85)],"gold",halo=False) for x in(30,52,71,96)]
@sig("garden","bees",7,8,n=6,light="gold",text="蜜蜂。它们以为自己还在地面上，方向感一直很好。",cycle=1.2)
def _(p,u):
    [p.box(x,52,5,12,"wood",bevel=1.5) for x in(6,45)]; [p.box(4+i%2,16+i*12,48-i%2*2,12,("sand","ivory","sand")[i],bevel=2.5) for i in range(3)]; p.poly([(0,17),(6,8),(49,8),(55,17)],"leaf",bevel=2.5); p.ball(28,45,4,"night"); m_leaf(p,28,28,5,"moss","gold"); [ (p.glow([(28+26*c_(u,1,i*.17)*(.5+.1*i),30+18*s_(u,2,i*.23))],"gold",on=False),) for i in range(6)]
@sig("garden","swing",9,11,"floor",n=6,text="秋千。风从哪里来，没有人说得清。",cycle=2.2)
def _(p,u):
    a=.32*s_(u); [p.limb([(x,87),(x+d*3,44),(x+d*9,8)],[3.4,3,2.6],"wood",rings=9) for x,d in((6,1),(65,-1))]; p.limb([(10,8),(36,3),(61,8)],[3,3,3],"wood",rings=9); P=[(28,8),(29,8),(43,8),(44,8)]; Q=rot([(26,66),(46,66),(46,70),(26,70)],a,(36,6)); [p.line([(x,8),(Q[i][0]+(1 if i==0 else -1),Q[i][1])],"moss",5,on=False) for x,i in((28,0),(44,1))]; p.poly(Q,"wood",bevel=1.5,base=4); [p.poly(ngon(x,y,5,7),"leaf",bevel=1.5,base=2+x%3) for x,y in((12,8),(20,4),(30,3),(44,2),(54,5),(62,10),(6,16))]; [p.glow([(x,y)],"pink") for x,y in((16,6),(38,2),(58,8))]
@sig("garden","bloom",10,12,n=5,light="pink",text="它十一年开一次。上一次开的时候，船上还没有你。",cycle=3)
def _(p,u):
    k=1+.06*s_(u); p.limb([(40,95),(44,70),(37,46)],[5,4,3.4],"moss",rings=7); [p.poly([(41,82),(41+d*18,66),(41+d*36,70),(41+d*22,82)],"leaf",bevel=2.5,split=1) for d in(-1,1)]; [p.poly(rot([(39,32-30*k),(47,32-14),(43,32),(35,32),(31,32-14)],q,(39,34)),m,bevel=3,split=1) for q,m in((-1.9,"violet"),(1.9,"violet"),(-1.25,"flesh"),(1.25,"flesh"),(-.62,"violet"),(.62,"violet"),(0,"flesh"))]; p.ball(39,35,8,"gold"); p.gem(ngon(39,35,5,10),"gold"); [p.glow([(39+d,35-10-6*((u+i*.3)%1)*2)],"gold",on=False) for i,d in enumerate((-8,0,7))]
# ---- cathedral
@sig("cathedral","names",16,11,"wall",n=6,light="gold",text="三万一千零四个名字。留着空白的那几行，是还在等的人自己要求的。",cycle=3.6)
def _(p,u):
    for i in range(4):
        x=i*32; p.poly([(x+2,87),(x+2,18),(x+8,8),(x+16,2),(x+23,8),(x+29,18),(x+29,87)],"ivory",bevel=3); p.poly([(x+6,83),(x+6,20),(x+16,9),(x+25,20),(x+25,83)],"blue",bevel=1.5,base=2); r=np.random.default_rng(i+3)
        for y in range(24,80,4):
            if r.random()<.14: continue
            w=int(r.integers(7,16)); lit=(y//4+i*3+int(u*6))%6==0; (p.glow([(x+16-w//2,y),(x+16+w//2,y)],"gold",halo=False) if lit else p.line([(x+16-w//2,y),(x+16+w//2,y)],"ivory",3))
        m_bell(p,x+15.5,17,3,"gold","gold")
@sig("cathedral","candles",11,7,n=4,light="gold",text="每点一支，请说一个名字。说不出口，也可以只点灯。",cycle=.7)
def _(p,u):
    for j,(y,n) in enumerate(((44,9),(32,7),(20,5))): w=n*9+3; x0=44-w/2; p.box(x0,y,w,4,"gold",bevel=1.5); [(p.box(x0+3+i*9,y-8+(i*j)%3,4,8-(i*j)%3,"ivory",bevel=1),p.gem([(x0+5+i*9,y-14+(i*j)%3-(int(u*4)+i)%2),(x0+7+i*9,y-10+(i*j)%3),(x0+5+i*9,y-8+(i*j)%3),(x0+3+i*9,y-10+(i*j)%3)],"fire") if (i*3+j)%7 else None) for i in range(n)]
    [p.poly([(44+d*8,46),(44+d*11,46),(44+d*20,55),(44+d*14,55)],"gold",bevel=1.5) for d in(-1,1)]; p.box(42,20,4,30,"gold",bevel=1); p.box(24,52,40,4,"gold",bevel=1.5)
@sig("cathedral","organ",17,16,light="gold",text="管风琴。最低的那根管子吹出来的声音，人是听不见的，船听得见。")
def _(p,u):
    p.box(0,92,136,36,"ivory",c=3,bevel=3); 
    for i in range(15): x=6+i*8.4; h=34+46*abs(math.cos((i-7)/7*1.5)); h=88-abs(i-7)*7 if i%2==0 else 80-abs(i-7)*7; p.box(x,94-h,7,h,"gold",bevel=2); p.poly([(x+1,94-20),(x+3,94-27),(x+5,94-20)],"night",bevel=1); p.gem(ngon(x+3,94-h-1,2,6),"gold")
    p.poly([(0,94),(0,52),(6,44),(6,94)],"ivory",bevel=2); p.poly([(135,94),(135,52),(129,44),(129,94)],"ivory",bevel=2); p.box(0,88,136,8,"ivory",bevel=2.5); p.box(34,100,68,9,"night",bevel=1.5); [(p.box(37,y,62,3,"ivory",bevel=1,base=5),[p.line([(x,y),(x,y+1)],"night",1) for x in range(40,97,3)]) for y in(101,105)]; m_bell(p,68,118,7,"gold","gold"); [m_star(p,x,110,7,"gold","gold") for x in(16,119)]; p.box(48,122,40,4,"wood",bevel=1.5)
@sig("cathedral","booth",7,11,text="告解亭。里面没有神父，只有一只耳朵形状的贝壳。")
def _(p,u):
    p.poly([(0,87),(0,24),(28,2),(55,24),(55,87)],"wood",bevel=3); p.poly([(6,83),(6,30),(26,30),(26,83)],"blue",bevel=2.5,grad=1); [p.line([(x,32),(x-1+x%3,80)],"blue",1) for x in(11,16,21)]; p.box(31,30,19,53,"wood",bevel=2,base=2); [p.line([(33,y),(47,y)],"wood",5) for y in range(34,58,4)]; [p.line([(x,33),(x,57)],"wood",5) for x in range(34,48,4)]; m_bell(p,28,17,6,"gold","gold"); p.box(0,84,56,4,"gold",bevel=1.5)
@sig("cathedral","censer",5,10,"top",n=6,light="gold",text="香炉。荡一下是一个人的一生。",cycle=3)
def _(p,u):
    a=.22*s_(u); R_=lambda P_: rot(P_,a,(20,0)); [p.line(R_([(20+d,0),(20+d*3,42)]),"gold",5,on=False) for d in(-2,0,2)]; p.poly(R_([(12,42),(28,42),(33,52),(27,62),(13,62),(7,52)]),"gold",bevel=2.5); p.gem(R_([(16,50),(24,50),(24,55),(16,55)]),"fire"); p.poly(R_([(14,42),(20,34),(26,42)]),"gold",bevel=1.5); p.poly(R_([(18,62),(22,62),(20,68)]),"gold",bevel=1); q=R_([(20,72)])[0]; steam(p,q[0],q[1]+4,u,1,2,2)
# ---- farm
@sig("farm","tractor",13,8,text="拖拉机。它参加过一次战争，因为当时没有别的东西能开。")
def _(p,u):
    p.box(36,18,50,22,"leaf",c=3,bevel=3); p.poly([(20,40),(22,4),(50,4),(54,40)],"leaf",bevel=3); p.poly([(26,24),(27,9),(45,9),(48,24)],"blue",bevel=1.5,base=4); p.box(16,0,40,6,"leaf",c=2,bevel=2); p.limb([(74,18),(74,4)],[2.4,2.4],"steel"); p.box(80,22,10,14,"sand",bevel=1.5); p.glow([(84,26),(84,31)],"gold",w=2); [(p.ball(x,y,r,"night"),p.ball(x,y,r*.62,"sand"),[p.limb([(x,y),(x+r*.6*math.cos(t),y+r*.6*math.sin(t))],[1.4,1.4],"leaf") for t in np.arange(.3,6.5,1.047)],p.ball(x,y,r*.2,"brass")) for x,y,r in((26,42,21),(80,49,14))]; p.box(44,36,24,8,"steel",bevel=2); m_wheat(p,60,28,8,"gold","gold")
@sig("farm","windpump",11,16,n=6,text="没有风也会转。它转起来，才有风。",cycle=2)
def _(p,u):
    [p.limb([(44+d*6,44),(44+d*22,127)],[2.2,3],"wood") for d in(-1,1)]; [(p.line([(44-w,y),(44+w,y)],"wood",4,on=False),p.line([(44-w,y+1),(44+w,y+1)],"wood",2,on=False),p.line([(44-w,y),(44+w*1.2,y+20)],"wood",3,on=False)) for y,w in((62,9),(82,13),(102,17))]; p.box(41,44,5,84,"steel",bevel=1.5); p.poly([(44,38),(76,34),(86,26),(86,50),(76,44),(44,42)],"red",bevel=2); a=u*2*math.pi/10*2.5; [p.poly(rot([(42,40-6),(39,40-34),(49,40-34),(46,40-6)],a+i*2*math.pi/10,(44,40)),"steel" if i%2 else "ivory",bevel=1.5) for i in range(10)]; p.ball(44,40,6,"brass"); p.poly([(26,120),(62,120),(58,127),(30,127)],"sand",bevel=2); p.box(30,118,28,4,"blue",bevel=1,base=5)
@sig("farm","scarecrow",7,11,n=1,text="稻草人。昨天它站在另一块田里。没有人承认。")
def _(p,u):
    p.box(26,20,4,68,"wood",bevel=1.5); p.box(4,32,48,4,"wood",bevel=1.5); p.poly([(10,28),(46,28),(54,40),(46,42),(42,38),(44,66),(12,66),(14,38),(9,42),(1,40)],"cloth",bevel=2.5); [p.line([(x,28),(x,64)],"cloth",5) for x in(20,34)]; [p.line([(14,y),(42,y)],"cloth",1) for y in(44,54)]; [p.line([(x,y),(x+d*4,y+6)],"sand",5,on=False) for x,y,d in((2,40,-1),(4,42,0),(53,40,1),(50,42,0),(16,66,-1),(28,66,0),(40,66,1))]; p.ball(28,17,10,"sand"); p.poly([(8,12),(20,8),(22,-2),(36,1),(36,8),(48,12)],"wood",bevel=2); [p.line([(x-1,15),(x+1,17)],"night",1) or p.line([(x+1,15),(x-1,17)],"night",1) for x in(24,32)]; p.line([(22,21),(25,23),(31,23),(34,21)],"night",1); p.poly([(44,28),(46,22),(51,23),(53,27),(49,29)],"black",bevel=1.2,base=4); p.glow([(50,25)],"red",halo=False)
@sig("farm","coop",11,8,n=4,text="鸡舍。鸡蛋上有编号，方便以后道歉。",cycle=1.6)
def _(p,u):
    [p.box(x,50,5,14,"wood",bevel=1.5) for x in(8,74)]; p.box(4,18,80,34,"red",bevel=3); [p.line([(x,20),(x,50)],"red",1) for x in range(12,82,8)]; p.poly([(0,20),(14,2),(73,2),(87,20)],"wood",bevel=3); p.box(12,28,22,22,"night",c=5,bevel=1.5); [p.box(44+i*13,34,11,14,"sand",bevel=1.5) for i in range(3)]; k=int(u*4); [(p.poly([(x-5,y),(x-6,y-6),(x-2,y-5),(x+3,y-9+(2 if (k+j)%4==0 else 0)),(x+5,y-5),(x+4,y)],m,bevel=1.5),p.glow([(x+3,y-7+(2 if (k+j)%4==0 else 0))],"red",halo=False)) for j,(x,y,m) in enumerate(((22,50,"ivory"),(50,42,"copper"),(76,42,"ivory")))]; p.ball(62,44,2.6,"ivory"); p.poly([(20,50),(28,50),(12,63),(4,63)],"wood",bevel=1.5)
@sig("farm","sunflowers",9,9,text="向日葵。它们朝着灯，灯朝着它们。")
def _(p,u):
    for i,(x,h,r) in enumerate(((10,44,8),(26,60,10),(44,50,9),(61,58,9))): y=72-h; p.limb([(x,71),(x+(-1)**i*2,y+h*.5),(x,y)],[2,1.8,1.6],"moss"); [p.poly([(x,y+h*q),(x+d*10,y+h*q-6),(x+d*7,y+h*q+2)],"leaf",bevel=1.5) for q,d in((.45,1),(.65,-1))]; [p.poly(rot([(x,y-r-4),(x+3,y-r+1),(x,y-3),(x-3,y-r+1)],j*.524,(x,y)),"gold",bevel=1.2,base=4) for j in range(12)]; p.ball(x,y,r*.55,"wood")
    p.box(0,66,72,6,"wood",bevel=2)
# ---- academy
@sig("academy","board",14,8,"wall",light="cyan",text="黑板。最后一行后面写着“显然”。没有人觉得显然。")
def _(p,u):
    p.box(0,0,112,62,"wood",bevel=3); p.box(5,5,102,48,"moss",bevel=1,base=2,flat=True); p.box(5,53,102,5,"wood",bevel=1.5); L_=lambda P_,v=5: p.line(P_,"ivory",v); [L_([(12+20*math.cos(t),24+(9 if k else 14)*math.sin(t)) for t in np.linspace(0,6.3,24)],4) for k in(0,1)]; p.ball(14,24,3,"gold"); p.ball(32,24,2,"teal"); r=np.random.default_rng(5)
    for y in(12,20,28,38,46):
        x=44
        while x<98-(y%7)*4: q=int(r.integers(5)); (L_([(x,y-3),(x,y+2)]) if q==0 else L_([(x,y),(x+4,y)]) if q==1 else (L_([(x,y-2),(x+3,y+2)]),L_([(x+3,y-2),(x,y+2)])) if q==2 else L_([(x+3,y-3),(x,y-3),(x+2,y),(x,y+2),(x+3,y+2)]) if q==3 else L_([(x,y+2),(x+2,y-3),(x+4,y+2)])); x+=int(r.integers(6,9))
    [p.glow([(x,y)],"cyan") for x,y in((20,44),(28,40),(34,46),(42,42))]; L_([(20,44),(28,40),(34,46),(42,42)],3)
@sig("academy","orrery",12,12,n=8,light="gold",text="行星仪。第六颗星上个月被拿掉了。学生们还在给它留座位。",cycle=4)
def _(p,u):
    p.poly([(28,95),(36,84),(59,84),(67,95)],"brass",bevel=2.5); p.limb([(48,86),(48,46)],[3,2.6],"brass"); O=[(16,5,"copper",3,0),(27,9,"teal",4,.3),(38,13,"blue",5,.62),(46,16,"ivory",4,.12)]
    f=lambda t,rx,ry: (47.5+rx*math.cos(t),40+ry*math.sin(t)-rx*.12*math.cos(t))
    [p.line([f(t,rx,ry) for t in np.linspace(3.14,6.29,20)],"brass",4,on=False) for rx,ry,*_ in O]
    B_=[(f((u*s+o)*2*math.pi,rx,ry),m,r,math.sin((u*s+o)*2*math.pi)) for (rx,ry,m,r,o),s in zip(O,(2,1,1,1))]; [p.ball(*q,r,m) for q,m,r,k in B_ if k<0]; p.gem(ngon(47.5,40,9,14),"gold",rim="brass"); [p.line([f(t,rx,ry) for t in np.linspace(0,3.14,20)],"brass",5,on=False) for rx,ry,*_ in O]; [p.ball(*q,r,m) for q,m,r,k in B_ if k>=0]
@sig("academy","scanner",13,8,n=6,light="cyan",text="医学扫描床。它说你很健康，然后又扫了一遍。",cycle=2)
def _(p,u):
    p.box(4,44,96,12,"ivory",c=4,bevel=3); p.poly([(20,55),(28,55),(34,63),(14,63)],"teal",bevel=2); p.poly([(76,55),(84,55),(90,63),(70,63)],"teal",bevel=2); p.box(10,40,80,6,"teal",c=2,bevel=2); p.box(12,36,14,6,"ivory",c=2,bevel=1.5); x=28+40*(.5+.5*s_(u)); p.poly([(x-10,48),(x-10,18),(x-4,8),(x+9,8),(x+15,18),(x+15,48),(x+8,48),(x+8,22),(x+4,15),(x+1,15),(x-3,22),(x-3,48)],"ivory",bevel=2.5); p.glow([(x+2,17),(x+2,38)],"cyan",on=False); p.box(94,0,10,46,"ivory",bevel=2); p.box(82,0,22,18,"iron",c=1,bevel=1.5); p.glow([(84,9),(88,9),(90,4),(93,14),(95,9),(101,9)],"green",halo=False)
@sig("academy","helix",5,11,n=6,light="cyan",text="一段来自冷冻舱的记录。它比人类多一圈，没有人知道是谁加的。",cycle=1.8)
def _(p,u):
    p.box(3,78,34,10,"ivory",bevel=2.5); p.box(3,0,34,8,"ivory",bevel=2.5); p.box(6,8,3,72,"teal",bevel=1); p.box(31,8,3,72,"teal",bevel=1)
    for y in range(11,78,3): a=y*.14+u*2*math.pi; x0,x1=20+8*math.cos(a),20-8*math.cos(a); (y-11)%6==0 and p.line([(x0,y),(x1,y)],"teal",5,on=False); [p.glow([(x,y),(x+1,y)],c,on=False,halo=False) for x,c in((x0,"cyan"),(x1,"pink"))]
@sig("academy","telescope",13,11,text="大望远镜。它一直对着同一个方向。那边什么都没有，所以才要看着。")
def _(p,u):
    p.poly([(24,87),(34,58),(58,58),(68,87)],"ivory",bevel=3); p.box(18,80,56,8,"teal",bevel=2); p.ball(46,56,12,"teal"); R_=lambda P_: rot(P_,-.5,(46,52)); p.poly(R_([(6,46),(26,44),(26,60),(6,58)]),"brass",bevel=2.5); p.poly(R_([(24,42),(74,38),(74,66),(24,62)]),"ivory",bevel=3); p.poly(R_([(72,35),(94,33),(94,71),(72,69)]),"teal",bevel=3); [p.line(R_([(x,41),(x,63)]),"teal",3) for x in(36,58)]; p.gem(R_([(94,37),(97,52),(94,67)]),"cyan"); p.gem(ngon(46,56,5,10),"cyan",rim="ivory")
# ---- archive
@sig("archive","flying",10,11,n=6,light="violet",text="书在找自己的位置。请不要帮忙。",cycle=2.6)
def _(p,u):
    p.poly([(20,87),(28,78),(52,78),(60,87)],"violet",bevel=2.5); p.gem([(40,68),(45,75),(40,82),(35,75)],"violet",rim="prec")
    for i in range(6):
        a=(u+i/6)*2*math.pi; x,y=40+28*math.cos(a),38+22*math.sin(a)*.8-i%2*6; f=3+4*abs(s_(u,2,i*.3)); m=("crimson","teal","violet","blue","moss","brass")[i]; p.poly([(x-9,y-f),(x,y),(x+9,y-f),(x+9,y+5-f),(x,y+6),(x-9,y+5-f)],m,bevel=1.5); p.poly([(x-7,y-f-1),(x,y-1),(x+7,y-f-1),(x+7,y+1-f),(x,y+2),(x-7,y+1-f)],"ivory",bevel=1,base=5); p.glow([(x,y-3)],"violet",on=False)
@sig("archive","eyedoor",12,14,n=8,light="violet",text="从来没有打开过的门。有时候里面有人敲，敲得很有礼貌。",cycle=6)
def _(p,u):
    p.poly([(2,111),(2,34),(20,8),(48,0),(75,8),(93,34),(93,111)],"prec",bevel=5); p.poly([(12,111),(12,38),(26,18),(48,11),(69,18),(83,38),(83,111)],"violet",bevel=3,base=2); p.line([(47,12),(47,110)],"violet",0); p.line([(48,12),(48,110)],"violet",5); [p.glow([(48+d*24,70),(48+d*24,96),(48+d*14,104)],"violet") for d in(-1,1)]; [p.ball(48+d*30,64,3,"prec") for d in(-1,1)]
    o=[1,1,1,1,1,.45,.08,.5][int(u*8)]; x=[0,0,5,5,-5,0,0,0][int(u*8)]; p.poly([(20,44),(34,44-13),(61,44-13),(75,44),(61,57),(34,57)],"prec",bevel=3); p.poly([(26,44),(37,44-9*o),(58,44-9*o),(69,44),(58,44+9*o),(37,44+9*o)],"ivory",bevel=1.5,base=5); o>.4 and (p.gem(ngon(48+x,44,7.5*min(1,o+.3),14,ry=8*o),"violet"),p.poly([(48+x-1,44-6*o),(48+x+1,44-6*o),(48+x+1,44+6*o),(48+x-1,44+6*o)],"black",flat=True,line=False)); [p.gem([(x_,y-4),(x_+3,y),(x_,y+4),(x_-3,y)],"cyan",rim="prec") for x_,y in((8,40),(87,40),(48,5))]
@sig("archive","reader",8,9,n=6,light="violet",text="把手放上去，它会念出你明天忘记的事。",cycle=2)
def _(p,u):
    p.poly([(12,71),(20,46),(43,46),(51,71)],"violet",bevel=3); p.poly([(8,46),(14,40),(49,40),(55,46),(49,50),(14,50)],"prec",bevel=2.5); y=24+2*s_(u); p.gem([(31.5,y-16),(39,y-4),(35,y+9),(28,y+9),(24,y-4)],"violet",rim="night"); [p.gem([(31.5+21*c_(u,1,q),y+6*s_(u,1,q)-3),(34+21*c_(u,1,q),y+6*s_(u,1,q)),(31.5+21*c_(u,1,q),y+6*s_(u,1,q)+3),(29+21*c_(u,1,q),y+6*s_(u,1,q))],"cyan") for q in(0,.333,.667)]; [p.glow([(20+i*7,58+i%2*4),(24+i*7,58+i%2*4)],"violet",halo=False) for i in range(4)]
@sig("archive","ladder",15,14,light="violet",text="最上面一层的书，要用来生的手才拿得到。")
def _(p,u):
    p.box(0,0,120,112,"violet",bevel=3); p.box(4,6,112,102,"night",bevel=1,base=1,flat=True); S=SET["archive"]
    for j in range(7):
        y=20+j*15; r=np.random.default_rng(j+90); x=6
        while x<110: item(["book","book","book","scroll","crystal","book"][int(r.integers(6))],p,x,y,S,r); x+=int(r.integers(9,14))
        p.box(3,y,114,3,"prec",bevel=1)
    [p.box(x,2,4,110,"prec",bevel=1.5) for x in(38,78)]; p.box(0,0,120,6,"prec",bevel=2); m_eye(p,60,4,6,"prec","violet"); [p.limb([(x,111),(x+16,3)],[2,2],"brass") for x in(84,95)]; [p.line([(85+i*1.6,104-i*11),(95+i*1.6,104-i*11)],"brass",5) for i in range(10)]
# ---- bridge
@sig("bridge","helm",10,9,light="gold",text="舵轮。早就不接在任何东西上了，但没有人敢松手。")
def _(p,u):
    p.poly([(22,71),(30,48),(49,48),(57,71)],"blue",bevel=3); p.box(16,64,48,8,"gold",bevel=2); p.ball(40,30,25,"wood"); p.cut(ngon(39.5,29.5,18,30)); [p.limb([(40+5*math.cos(t),30+5*math.sin(t)),(40+30*math.cos(t),30+30*math.sin(t))],[2.4,2],"wood") for t in np.arange(.39,6.6,.785)]; [p.ball(40+29*math.cos(t),30+29*math.sin(t),2.6,"gold") for t in np.arange(.39,6.6,.785)]; p.ball(40,30,8,"gold"); m_star(p,40,30,6,"blue","gold"); [p.line([(40+24*math.cos(t),30+24*math.sin(t)) for t in np.linspace(a,a+.5,6)],"gold",5) for a in np.arange(.55,6.4,.785)]
@sig("bridge","table",17,9,n=6,light="blue",text="战况桌。小船是真的比例，恐惧不是。",cycle=2.4)
def _(p,u):
    p.poly([(4,44),(131,44),(120,56),(15,56)],"blue",bevel=3); [p.poly([(x,56),(x+14,56),(x+10,71),(x+4,71)],"blue",bevel=2) for x in(20,102)]; p.box(0,40,136,6,"gold",c=2,bevel=2); p.poly([(12,40),(24,6),(111,6),(123,40)],"blue",flat=True,line=False,base=1); [p.glow([(18+i*1.6,34-i*7),(117-i*1.6,34-i*7)],"blue",halo=False) for i in range(4)]; [p.glow([(28+i*20,38),(36+i*16,7)],"blue",halo=False) for i in range(5)]
    [p.poly([(x+4*s_(u,1,.1),y),(x+8+4*s_(u,1,.1),y-3),(x+17+4*s_(u,1,.1),y),(x+8+4*s_(u,1,.1),y+3)],"ivory",bevel=1.2) for x,y in((26,20),(32,30),(40,14))]; [p.poly([(x-3*s_(u),y),(x-8-3*s_(u),y-3),(x-15-3*s_(u),y),(x-8-3*s_(u),y+3)],"red",bevel=1.2,base=4) for x,y in((110,18),(104,29),(96,12),(114,34))]; q=(u*3)%1; p.glow([(54+q*24,22),(60+q*24,21)],"gold",halo=False); u>.6 and p.gem(ngon(84,20,4,6),"fire")
@sig("bridge","lost",12,11,"wall",text="四十面旗，属于四十颗已经不存在的星球。每天早上照样升一遍。")
def _(p,u):
    p.box(0,0,96,6,"gold",bevel=2); 
    for i in range(10):
        x,y=3+(i%5)*18,8+(i//5)*40; m,a=[("red","gold"),("teal","ivory"),("violet","gold"),("moss","sand"),("blue","ivory"),("crimson","ivory"),("sand","red"),("night","gold"),("leaf","ivory"),("copper","blue")][i]; p.poly([(x,y),(x+16,y),(x+16,y+30),(x+8,y+37),(x,y+30)],m,bevel=2); [m_star,m_leaf,m_shell,m_sun,m_dial,m_heart,m_feather,m_eye,m_wheat,m_gear][i](p,x+7.5,y+15,5,a,"gold")
@sig("bridge","radar",10,10,"wall",n=8,light="green",text="左边那个光点一直不动。它在那里二十年了，没有人舍得把它擦掉。",cycle=3)
def _(p,u):
    p.box(0,0,80,80,"iron",c=10,bevel=4); p.ball(39.5,39.5,33,"gold"); p.ball(39.5,39.5,30,"night"); a=u*2*math.pi; [p.line([(39.5+r*math.cos(t),39.5+r*math.sin(t)) for t in np.linspace(0,6.29,40)],"leaf",3) for r in(10,20,28)]; p.line([(11,39),(68,39)],"leaf",2); p.line([(39,11),(39,68)],"leaf",2); [p.glow([(39.5,39.5),(39.5+28*math.cos(a-i*.07),39.5+28*math.sin(a-i*.07))],"green",halo=False) for i in(2,1,0)]; [p.gem(ngon(39.5+r*math.cos(t),39.5+r*math.sin(t),2.4,6),c) for r,t,c in((20,3.1,"gold"),(16,5.2,"red"),(24,.9,"green")) if c=="gold" or ((a-t)%6.283)<3]
@sig("bridge","trophies",11,8,light="gold",text="军功柜。最大的那枚奖章发给了厨师。")
def _(p,u):
    p.box(0,0,88,64,"blue",c=2,bevel=3); p.box(5,6,78,50,"night",bevel=1,base=2,flat=True); [p.box(4,y,80,3,"gold",bevel=1) for y in(30,55)]; [(p.poly([(x-5,y-14),(x+5,y-14),(x+3,y-6),(x-3,y-6)],m,bevel=2),p.box(x-1,y-6,3,4,m,bevel=1),p.box(x-4,y-3,9,3,m,bevel=1),[p.line([(x+d*5,y-13),(x+d*8,y-11),(x+d*4,y-8)],m,5,on=False) for d in(-1,1)]) for x,y,m in((16,30,"gold"),(70,30,"steel"),(44,55,"copper"))]; [(p.poly([(x-4,y-18),(x+4,y-18),(x,y-9)],r,bevel=1),p.ball(x,y-6,4.5,"gold")) for x,y,r in((34,29,"red"),(52,29,"blue"),(16,54,"moss"),(72,54,"red"))]; p.box(0,0,88,5,"gold",bevel=1.5); p.line([(12,9),(8,20)],"ivory",5); p.box(0,58,88,6,"gold",bevel=2)
