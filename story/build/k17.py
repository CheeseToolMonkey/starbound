"""Prologue, wreck K-17: a snapped liner of the ark's own fleet. Coordinates are map cells, y upwards."""
import json, numpy as np
from maplib import Map
from arch import Arch, WRECK
from ark import Dist, A, X, M_, G, size
OLD=dict(WRECK,wall="aurea_tile16",panel="aurea_tile15",dark="aurea_tile3",plat="arcana_platform_auricPlatform",lamp="arcana_misc_machineryLight_1",sconce="sflsconce",chand="sflchandelier")
RED=dict(OLD,wall="exousia_tile1",panel="exousia_tile17",dark="exousia_tile21")
class Site(Dist):
    """a map of its own size with the ark's tools but without the ark's decks"""
    def __init__(s,w,h,style,seed): s.i,s.name=99,"site"; Arch.__init__(s,Map(w,h),style); s.rng=np.random.default_rng(seed); s.lifts=[]; s.free=[]
    def hullmass(s,pts,mat="exousia_tile21",trim="aurea_tile1",t=5):
        """plated ship body with a bright shell"""
        from arch import polymask
        k=polymask(s.m,pts); e=k.copy()
        for _ in range(t): e=e&np.roll(e,1,0)&np.roll(e,-1,0)&np.roll(e,1,1)&np.roll(e,-1,1)
        s.fill(k,trim); s.fill(e,mat); X_=np.arange(s.m.w)[None]; Y_=np.arange(s.m.h)[:,None]; s.fill(e&((X_%34<2)|((Y_+0*X_)%18<1)),"exousia_tile17"); s.fill(e&(Y_%18>13)&(X_%34>22),"exousia_tile22")
    def rip(s,x0,x1,y0,y1,d,depth=12):
        """ragged end of the hull: d=1 the ship lies to the left of the hole, -1 to the right"""
        from wreck import noise
        n=noise(s.m.h,4,7,s.rng)[:,0]*depth+noise(s.m.h,4,2,s.rng)[:,0]*depth*.4
        for y in range(y0,y1):
            a=int(n[y])
            if d>0: s.m.fg[y,x0+a:x1]=0; s.m.bg[y,x0+a+5:x1]=0
            else: s.m.fg[y,x0:x1-a]=0; s.m.bg[y,x0:max(x0,x1-a-5)]=0
def K17():
    W,H=1290,340; s=Site(W,H,OLD,17); m=s.m; S=s.s; y=90; B=216
    # body: stern half with the liner deck, bow half with reactor, bridge tower and hangar
    s.hullmass([(40,72),(70,62),(372,58),(384,70),(384,150),(350,160),(120,156),(52,124)])
    s.hullmass([(428,58),(470,50),(880,46),(1230,58),(1262,84),(1262,150),(1230,190),(1010,196),(930,200),(925,300),(890,310),(690,310),(672,290),(668,214),(470,210),(428,190)])
    # A torn airlock
    s.hall(66,y,66,20,t=4,c=4,pitch=22,bays="wp",lamps=True,skirt=0); s.row(y,[(98,A+"storage_9"),(106,A+"storage_6"),(114,X+"props_deco_4"),(126,A+"storage_3")]); s.place("sflterminal",90,y,uid="k17_log1",reuse=True,dialog="k17_log1")
    # B the promenade: three decks of a ship that carried people
    s.hall(142,y,222,52,t=5,c=8,pitch=37,bays="w",lamps=False,skirt=0); s.door(133,y,7,8)
    for i in range(1,6): s.place(A+"deco_14" if i%2 else A+"deco_17",142+i*37,y+30)
    for x in(160,198,272,346): s.hang("sflchandelier",x,y+52)
    for r in(1,2):
        yy=y+r*15
        for a,b in((142,222),(262,364)): s.m.rect(a,yy-1,b-a,1,S["plat"]); s.m.rect(a,yy-2,b-a,1,S["rib"],"bg")
        s.stairs(222-3,yy-15,14,-1,2) if r==1 else s.stairs(265,yy-15,14,1,2)
        s.stairs(265,yy-15,14,1,2) if r==1 else s.stairs(219,yy-15,14,-1,2)
    s.row(y,[(152,A+"chair_2"),(166,A+"deco_20"),(180,G+"deco_2"),(234,"orion_deco_12"),(250,A+"chair_2"),(300,A+"table_2"),(306,A+"chair_1"),(320,A+"npc_4") if 0 else (320,A+"storage_9"),(334,G+"deco_2"),(350,A+"deco_20")])
    s.row(y+15,[(150,A+"bed_1"),(162,A+"storage_10"),(172,A+"bed_1"),(300,A+"bed_1"),(312,A+"storage_10"),(330,A+"bed_1"),(342,A+"storage_9")]); s.row(y+30,[(152,A+"table_2"),(172,A+"storage_9"),(300,A+"deco_8"),(322,A+"mission_2"),(346,A+"storage_6")])
    s.place("sflpad",186,y+15,uid="k17_log2",reuse=True,dialog="k17_log2"); s.place("sflterminal",286,y,uid="k17_log3",reuse=True,dialog="k17_log3")
    # C the break: a spine truss still holds both halves
    m.rect(364,y,30,14,None); m.rect(360,y,30,12,S["dark"],"bg"); s.rip(370,436,64,158,1); m.air(420,y,16,14)
    # D reactor cathedral
    s.s=dict(OLD); S=s.s; s.hall(462,y,190,104,t=6,c=16,pitch=38,bays="tp",lamps=False,skirt=0); m.air(440,y,24,14); m.rect(440,y,24,14,S["dark"],"bg"); s.rip(424,452,64,196,-1,14); m.air(362,82,92,8); m.air(366,90,90,40)
    m.both(360,76,96,5,"exousia_tile17"); m.rect(360,81,96,1,"aurea_tile4"); m.both(452,76,12,14,"exousia_tile17")
    for x in range(364,446,12): s.beam(x,76,x+6,66,3,"exousia_tile15"); s.beam(x+12,76,x+6,66,3,"exousia_tile15")
    m.rect(362,62,86,3,"exousia_tile17","bg")
    m.rect(450,y-1,16,1,S["floor"])
    s.stairs(443,82,8,1,1); s.stairs(371,82,8,-1,1); m.rect(356,y-1,8,1,OLD["floor"])
    s.ring(557,y+44,46,54,S["rib"]); s.ring(557,y+44,44,46,S["accent"]); s.place("precursormatrix",557,y); s.beam(557,y+30,557,y+104,9,S["rib"]); s.beam(553,y+30,553,y+104,1,S["line"])
    for r in(1,2,3):
        yy=y+r*15
        for a,b in((462,530),(586,652)): s.m.rect(a,yy-1,b-a,1,S["plat"]); s.m.rect(a,yy-2,b-a,1,S["rib"],"bg")
        s.stairs(527,yy-15,14,-1,2); s.stairs(589,yy-15,14,1,2)
    m.rect(530,y+44,56,1,S["plat"]); m.rect(530,y+43,56,1,S["rib"],"bg")
    for x in(480,520,594,634): s.hang("sflchandelier",x,y+104)
    s.place("sflsocket",512,y,uid="k17_socket",need=["p_cell"],flag="p_wrench",doneFlag="p_wrench",needText=[["none","修理架的电池槽是空的。那台电子人的手指上写着一行小字：备用电池，上面第二层走廊。"]],dialog="wrench_wake")
    s.person(506,y,"wrench",uid="sfl_wrench",dialogId="wrench_k17"); s.place("sflcell",470,y+30,uid="k17_cell",flag="p_cell",doneFlag="p_cell",vanish=True,radio=[["none","电池还有百分之三的电。对某些人来说，这已经够了。"]])
    s.row(y,[(470,X+"props_deco_4"),(490,A+"crafting_1"),(600,A+"crafting_2"),(618,A+"crafting_3"),(630,X+"engineering_crate_2")]); s.row(y+15,[(476,A+"deco_8"),(500,X+"engineering_crate_2"),(620,A+"deco_8"),(640,A+"storage_3")]); s.row(y+30,[(490,A+"storage_3"),(604,A+"mission_2"),(630,A+"deco_8")]); s.row(y+45,[(500,"orion_console_4"),(558,A+"deco_8"),(620,"orion_console_4")])
    # E light shaft to the command deck
    s.s=dict(OLD); S=s.s; s.shaft(676,y,B); m.air(650,y,22,8); m.rect(650,y,22,8,S["dark"],"bg"); m.rect(650,y-1,24,1,S["floor"]); s.place("sflgate",660,y,uid="k17_gate1",gate=True,doneFlag="p_wrench")
    # F bridge with the flagship in the window
    s.hall(708,B,186,80,t=7,c=16,pitch=62,bays="n",lamps=False,skirt=0,low=5); s.shaft(676,y,B); m.air(698,B,14,8); m.rect(698,B,14,8,S["dark"],"bg"); m.rect(698,B-1,14,1,S["floor"])
    s.oct(762,B+9,126,60,12,S["rib"],fg=False); s.oct(765,B+12,120,54,10,None,fg=False)
    for x in(795,825,855): m.rect(x-1,B+9,3,60,S["rib"],"bg")
    m.obj(768,B+22,"sfldreadview"); [m.rect(790+i*3,B+i,70-i*6,1,S["hull"] if i<4 else S["trim"]) for i in range(5)]
    s.row(B,[(720,A+"mission_2"),(730,A+"deco_8"),(742,A+"deco_8"),(754,A+"storage_9"),(774,A+"deco_8"),(782,"orion_console_4"),(872,"orion_console_4"),(882,A+"mission_2")]); s.row(B+5,[(824,A+"chair_1")])
    s.place("sflterminal",812,B+5,uid="k17_log4",reuse=True,dialog="k17_log4"); s.place("sflblackbox",836,B+5,uid="k17_box",need=["p_wrench"],flag="p_box",doneFlag="p_box",dialog="blackbox")
    for x in(738,): s.hang("sflchandelier",x,B+80); s.place(A+"deco_17",722,B+34); s.place(A+"deco_14",752,B+34)
    # G shaft down to the hangar
    s.shaft(908,y,B); m.air(890,B,20,8); m.rect(890,B,20,8,S["dark"],"bg"); m.rect(890,B-1,20,1,S["floor"]); s.place("sflgate",899,B,uid="k17_gate2",gate=True,doneFlag="p_box")
    # H the great hangar, open to space
    s.s["glass"]=None; s.hall(954,y,286,84,t=7,c=14,pitch=57,bays="w",lamps=False,skirt=0); s.shaft(908,y,B); m.air(930,y,28,8); m.rect(930,y,28,8,S["dark"],"bg"); m.rect(930,y-1,28,1,S["floor"])
    m.both(930,B-3,8,14,S["hull"]); m.both(666,B-3,8,14,S["hull"])
    for i in range(1,5): s.place(A+"deco_17",954+i*57,y+34)
    for x in(970,1012,1068,1125,1182,1226): s.hang("sflchandelier",x,y+84)
    for a,b in((1010,1080),(1112,1156)): s.slab(a,y+15,b-a)
    s.stairs(1002-18,y,15,1,2) if 0 else None; s.stairs(1010-28,y,14,1,2); s.stairs(1156+28,y,14,-1,2)
    s.place("sflfrigatedock",1206,y) if 0 else s.place("sflfrigatedock",1100,y); s.place("sflcontrol",1064,y,uid="k17_launch",reuse=True,need=["p_boss","p_hold"],dialog="frigate_launch",needText=[["wrench","点火序列还没走完。先把他们挡在外面，等我喊。"]])
    s.row(y,[(964,A+"storage_11"),(984,M_+"tallOutpostCrate"),(1030,A+"storage_12"),(1046,M_+"largeOutpostCrate"),(1146,A+"storage_6"),(1160,A+"storage_11"),(1184,M_+"yellowScaffold"),(1200,A+"crafting_2"),(1222,A+"storage_12")]); s.row(y+16,[(1030,A+"storage_6"),(1050,A+"deco_7"),(1130,A+"storage_3")])
    # light
    for x0,y0,x1,y1,k,st in((70,y+10,360,y+48,"warm",26),(470,y+12,650,y+96,"fire",24),(712,B+10,890,B+74,"cool",28),(960,y+10,1236,y+78,"cool",30)): s.glow(x0,y0,x1,y1,k,st)
    m.start(80,y+1)
    # wreckage around
    from battles import asteroid
    for i in range(34):
        x=int(s.rng.integers(10,W-30)); yy=int(s.rng.choice([s.rng.integers(8,34),s.rng.integers(214,H-14)]))
        if not m.fg[max(0,yy-8):yy+9,max(0,x-10):x+11].any(): asteroid(m,x,yy,int(s.rng.integers(3,7)),"moonrock",s.rng)
    import dress; dress.k17(s)
    m.stage(82,y+6,"sflscene","director",scene="/scripts/sfl/scene_k17.config",cell=[82,y+6]); return s
def build(out,dump):
    import anchors, landmarks, ark
    s=K17(); m=s.m; anchors.check(m,"K-17",prune=True); landmarks.run(out,dump,{(d,b-a) for _,_,a,b,d in s.lifts})
    import vignette; vignette.run(m,"sflk17",None,s)
    c=m.save(out,"/dungeons/sfl/k17","sflk17",protected=True); y,B=90,216
    N=lambda t,g,at,n=1,**k:{"spawn":"npc","type":t,"group":g,"at":at,"count":n,"species":["human","human","apex"],**k}
    D=lambda g,at,n=1,**k:{"spawn":"monster","type":"sfldrone","group":g,"at":at,"count":n,"quiet":True,**k}
    ev=[
     {"id":"arrive","when":{"no":["p_enter"]},"act":[{"flag":"p_enter"},{"checkpoint":[80,y+1]},{"delay":1,"radio":[["none","残骸 K-17。船体断成两截，还有空气，还有重力，还有灯。"],["none","求救信号从船的深处传来，一遍又一遍，用的是你自己的声音。"]]}]},
     {"id":"cp0","act":[{"checkpoint":[80,y+1]}]},
     {"id":"deck","when":{"enter":[146,y-2,364,y+50]},"act":[{"radio":[["none","客舱大厅。吊灯还亮着，椅子还摆成等人来坐的样子。"]]},D("d1",[230,y+22],2,step=[14,1]),D("d1",[320,y+40])]},
     {"id":"gap","when":{"enter":[356,64,440,y+20]},"act":[{"checkpoint":[362,y+1]},{"radio":[["none","船从这里断开。脚下只剩一根龙骨，两边都是星星。"]]},D("d2",[404,y+24],2,step=[12,-6])]},
     {"id":"engine","when":{"enter":[466,y-2,500,y+14]},"act":[{"flag":"p_engine"},{"checkpoint":[472,y+1]},{"radio":[["none","反应堆大厅。炉心还在慢慢地跳。旁边有一座修理架，架子上靠着一台关机的电子人。"]]},D("d3",[540,y+50],2,step=[30,4]),D("d3",[620,y+40],2,step=[-22,0])]},
     {"id":"awake","when":{"flags":["p_wrench"]},"act":[{"checkpoint":[520,y+1]},{"send":["k17_gate1","sfl_open",True]},{"delay":1,"send":["sfl_wrench","sfl_mode","follow"]}]},
     {"id":"bridge","when":{"enter":[700,B-2,730,B+14]},"act":[{"checkpoint":[704,B+1]},{"radio":[["wrench","舰桥。提示：黑匣子在舰长椅旁边。补充：舰长不在。"],["wrench","窗外那个东西叫“赤冕”号。它在看别的地方。请不要做任何会让它看过来的事。"]]}]},
     {"id":"box","when":{"flags":["p_box"]},"act":[{"checkpoint":[826,B+6]},{"delay":7,"shake":[2.5,1.2]},{"delay":7.5,"radio":[["enemy","第七突击队，登船。黑匣子要完整，活口随意。"],["wrench","坏消息：对接钳，三组。好消息：去机库的门开了。"]]},{"delay":9,"send":["k17_gate2","sfl_open",True]},
        N("sflredrifle","w1",[750,B+3],2,step=[6,0],delay=9),N("sflredblade","w1",[736,B+3],1,delay=12)]},
     {"id":"hangar","when":{"flags":["p_box"],"enter":[934,y-2,972,y+14],"no":["p_boss"]},"act":[{"checkpoint":[946,y+1]},{"radio":[["wrench","机库。中间那艘是我们的。它看起来不能飞，因为它确实不能飞。"]]},N("sflredrifle","w3",[1040,y+3],2,step=[10,0],quiet=True),N("sflredblade","w3",[1000,y+3],1,quiet=True),N("sflredsniper","w3",[1040,y+18],1,quiet=True)]},
     {"id":"boss","when":{"dead":"w3","enter":[970,y-2,1236,y+60],"no":["p_boss"]},"act":[{"radio":[["raider","都退下。这个人我来。"],["raider","你知道你怀里抱着什么吗？你抱着的是我们所有人的讣告。"]]},{"delay":2.5,"spawn":"monster","type":"sflraider","group":"boss","at":[1140,y+4]}]},
     {"id":"boss_help1","when":{"flags":["never"]},"act":[N("sflredrifle","help",[990,y+3]),N("sflredrifle","help",[1170,y+3])]},
     {"id":"boss_help2","when":{"flags":["never"]},"act":[N("sflredblade","help",[990,y+3]),N("sflredblade","help",[1170,y+3])]},
     {"id":"won","when":{"dead":"boss","no":["p_boss"]},"act":[{"flag":"p_boss"},{"money":400},{"checkpoint":[1056,y+1]},{"group":"help","order":"sfl_remove"},{"delay":1.5,"radio":[["wrench","突击队长：停机。永久性的。"],["wrench","这艘护卫舰能飞，只是忘了怎么飞。我需要一点时间提醒它。他们还有三艘登陆艇，所以这点时间要你去要。"]]}]},
     {"id":"hold1","when":{"flags":["p_boss"],"no":["p_hold"],"enter":[950,y-2,1240,y+84]},"act":[{"delay":9,"radio":[["wrench","主机预热，第一段。"],["enemy","机库还有人。第二队，从左边进。"]]},N("sflredrifle","h1",[1000,y+3],2,step=[8,0],delay=10),N("sflredblade","h1",[984,y+3],2,step=[8,0],delay=13)]},
     {"id":"hold2","when":{"dead":"h1","after":["hold1",14]},"act":[{"shake":[1.5,1]},{"radio":[["wrench","第二段。它在咳嗽，这是好事，死船不咳嗽。"],["enemy","换另一边！"]]},N("sflredrifle","h2",[1176,y+3],2,step=[8,0],delay=3),N("sflredsniper","h2",[1136,y+18],1,delay=5),N("sflredheavy","h2",[1000,y+3],1,delay=8)]},
     {"id":"hold3","when":{"dead":"h2","after":["hold2",10]},"act":[{"shake":[2.5,1.6]},{"radio":[["wrench","第三段。最后一段。他们的驱逐舰转过来了，我建议你不要回头看。"]]},N("sflredblade","h3",[990,y+3],2,step=[8,0],delay=3),N("sflredrifle","h3",[1176,y+3],2,step=[8,0],delay=4),N("sflredheavy","h3",[1040,y+18],1,delay=7),D("h3",[1100,y+60],2,step=[16,3],delay=8)]},
     {"id":"held","when":{"dead":"h3","after":["hold3",9]},"act":[{"flag":"p_hold"},{"money":300},{"checkpoint":[1056,y+1]},{"radio":[["wrench","点着了。它想起来了。上船，现在，马上，请。"]]}]}]
    dump({"events":ev,"targets":[{"when":{"flags":["p_box"],"no":["p_boss"]},"groups":["boss"]},{"when":{"flags":["p_boss"],"no":["p_hold"]},"groups":["h3","h2","h1"],"at":[1064,y+2]}]},out,"/scripts/sfl/scene_k17.config"); return c
if __name__=="__main__":
    import sys; sys.path.insert(0,"/home/user/tools"); import tiles,anchors,walk
    s=K17(); m=s.m; anchors.check(m,"K-17",prune=True); ob=[(x,y,e[1]) for (x,y),l in m.ents.items() for e in l if e[0]=="object"]; tiles.draw(m.bg,m.fg,[q[0] if q else None for q in m.mats],ob,(20,40,1280,330),(16,18,34),.2,"/tmp/k17.png")
    for k,v in list(m.places.items()):
        if "gate" in k: del m.places[k]
    # the locked doors count as open here
    walk.check(m,(80,91),{k:tuple(v) for k,v in m.places.items()},"K-17",lifts=s.lifts)
