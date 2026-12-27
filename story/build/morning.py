"""晨星号, forward section: hangar, crew deck, star-map hall, bridge."""
import json,numpy as np
from maplib import Map
from rooms import Kit,mass
from battles import asteroid
def build(out):
    W,H=620,190; m=Map(W,H); rng=np.random.default_rng(4)
    PL=("techhull1","metallic","metallicbrick","precursordetail")
    mass(m,[(24,92),(120,104),(214,118),(230,136),(330,142),(440,138),(520,118),(596,84)],[(24,34),(90,22),(300,16),(440,24),(540,44),(596,74)],PL,rng,(0,0))
    A=Kit(m,"techhull1","outpostwall1","metallic","metallic","lunarbaseplatform","bunkerceilinglight1","techhull1")
    P=Kit(m,"techhull1","precursorwall","precursorpillar","precursorfloor","lunarbaseplatform","futurelight","precursorpanel")
    # hangar, open to space on the left
    A.room(30,40,170,42,ribs=20,lights=18,low=17); m.air(16,40,16,38,None); m.rect(14,38,18,2,"metallic"); m.rect(16,40,54,36,None,"bg")
    for x in(70,): m.rect(x,40,2,42,"metallic","bg")
    m.start(118,41); A.sprop(112,40,"sflbeacon","ms_beacon",interactive=False)
    m.obj(34,40,"sflfrigatedock"); A.sprop(82,40,"sflcontrol","ms_launch",reuse=True,dialog="ms_launch")
    for x,y,w in((130,49,18),(158,49,26),(142,58,34)): m.rect(x,y,w,1,"lunarbaseplatform")
    A.steps(134,40,49,4); A.steps(174,40,49,4); A.steps(160,49,58,4)
    A.row(40,[(92,"miningsupplies"),(100,"metalbarrel1"),(103,"metalbarrel2b"),(130,"mechassemblystation"),(140,"bunkercrate"),(146,"lunarbasecrate"),(156,"bunkerdisplay1"),(166,"scorchedcitycrate"),(180,"bunkerserver"),(190,"gunchest")]); A.row(50,[(132,"box1"),(140,"box2"),(160,"techchest"),(170,"metalbarrel2")]); A.put(148,59,"antenna")
    A.person(88,40,"wrench",uid="sfl_wrench",dialogId="wrench_ms"); m.obj(150,70,"flaghuman") if False else None
    A.person(150,40,"allysoldier",dialogId="crew1",mode="wander",wanderRange=10); A.person(172,50,"allysoldier",dialogId="crew2",mode="wander",wanderRange=5)
    A.door(202,40)
    # lift shaft
    A.room(206,40,16,86,ribs=80,lights=40,light=False,low=30)
    for i in range(12): m.rect(206+(i%2)*8,43+i*4,8,1,"lunarbaseplatform")
    for y in range(48,120,14): m.obj(213,y,"outpostlamp")
    m.air(222,40,4,6); A.door(224,40); m.air(222,90,4,7); m.rect(206,89,16,1,"lunarbaseplatform")
    # crew deck: mess, player cabin, sealed hatch
    A.room(228,40,70,16,ribs=14,lights=12); A.row(40,[(232,"oven1"),(236,"fridge"),(240,"vendingmachine"),(246,"tier4table"),(243,"tier4chair"),(252,"tier4chair"),(258,"tier4table"),(255,"tier4chair"),(264,"tier4chair"),(272,"jukebox"),(280,"bunkerbookcase"),(286,"bunkertable1")])
    A.person(238,40,"siya",uid="sfl_siya",dialogId="siya_ms"); A.person(262,40,"allysoldier",dialogId="crew3",mode="wander",wanderRange=8); A.put(290,45,"bunkerposter2")
    A.door(300,40); A.room(302,40,46,16,ribs=14,lights=14,low=0); A.row(40,[(306,"tier4bed"),(314,"tier4light"),(318,"techchest"),(322,"techchest2"),(327,"humantechstation") if False else (328,"bunkerdesk"),(336,"bunkerbookcase")])
    m.rect(326,46,14,7,None,"bg"); A.sprop(342,40,"sflpad","ms_diary",reuse=True,dialog="ms_diary")
    A.sprop(350,40,"sflgate","ms_sealed1",gate=True); m.air(348,40,4,7); A.sprop(345,40,"sflterminal","ms_sealterm",reuse=True,dialog="ms_sealed")
    A.room(354,40,60,16,ribs=14,lights=14); A.row(40,[(360,"bunkercrate"),(370,"metalbarrel2b"),(380,"lunarbasecrate")])
    # star-map hall
    P.room(228,90,86,34,ribs=17,lights=14,low=0); m.rect(242,100,58,20,None,"bg")
    for x in(242,256,270,284,299): m.rect(x,100,1,20,"precursorpillar","bg")
    m.rect(262,90,18,1,"precursorfloor"); m.rect(258,90,26,1,"precursorfloor"); P.sprop(265,91,"sflholotable","ms_table",reuse=True,dialog="ms_table")
    for x in(231,238,290,297): m.obj(x,94,"futurelight")
    P.row(90,[(232,"bunkerserver"),(238,"datastation"),(298,"bunkerconsole2"),(306,"bunkerserver")])
    P.person(252,90,"yiluo",uid="sfl_yiluo",dialogId="yiluo_ms"); P.person(290,90,"saimi",uid="sfl_saimi",dialogId="saimi_ms")
    A.door(316,90)
    # bridge
    A.room(318,90,140,30,ribs=18,lights=16); m.rect(392,94,64,24,None,"bg")
    for x in(392,408,424,440,455): m.rect(x,94,1,24,"techhull1","bg")
    m.rect(392,94,64,1,"metallic","bg"); m.rect(392,117,64,1,"metallic","bg")
    m.rect(372,90,40,3,"metallic"); m.rect(369,90,3,1,"metallic"); m.rect(370,91,2,1,"metallic"); m.rect(412,90,3,2,"metallic")
    A.row(90,[(324,"bunkerconsole1"),(332,"bunkerdisplay2"),(343,"bunkerconsole4"),(352,"bunkerserver"),(358,"bunkerserver"),(420,"bunkerconsole2"),(428,"bunkerconsole3"),(434,"bunkerdisplay1"),(442,"datastation")]); A.row(93,[(392,"humancaptainschair"),(402,"bunkerconsole4")])
    for x in(328,346,366,418,436): m.obj(x,96,"outpostlamp") if x<392 else None
    A.person(386,93,"hawk",uid="sfl_hawk",dialogId="hawk_ms"); A.person(362,90,"yeduo",uid="sfl_yeduo",dialogId="yeduo_ms"); A.person(426,90,"allysoldier",dialogId="crew4")
    A.sprop(376,93,"sflterminal","ms_log",reuse=True,dialog="ms_log")
    m.stage(118,46,"sflscene","director",scene="/scripts/sfl/scene_morning.config",cell=[118,46])
    c=m.save(out,"/dungeons/sfl/morning","sflmorningstar",protected=True); m.preview("/tmp/morning.png",2)
    ev=[{"id":"cp","act":[{"checkpoint":[118,41]}]},
        {"id":"first","when":{"flags":["p_belt"],"no":["p_dock"]},"act":[{"flag":"p_dock"},{"delay":1.5,"radio":[["none","晨星号。全长十一公里。你的船穿过机库大门的时候，灯一盏一盏亮起来，亮了很久。"],["hawk","欢迎登船。从升降井上来，舰桥在最前面。你不会迷路的，这艘船会带着你走。"]]}]},
        {"id":"back","when":{"flags":["c1_vision"],"no":["c1_done"]},"act":[{"delay":1.5,"radio":[["hawk","到舰桥来。把你看见的，一样一样告诉我。"]]}]}]
    json.dump({"events":ev},open(out+"/scripts/sfl/scene_morning.config","w"),ensure_ascii=False,indent=1); return c
