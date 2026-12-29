import sys; part=sys.argv[1]; sys.path.insert(0,"/home/user/tools"); sys.argv=["x","3"]
from scalestest import *
def seq(n,ts,t0):
    for t in ts: time.sleep(max(0,t0+t-time.time())); shot("c8_%s_%02d"%(n,int(t*10)))
if part=="hall":
    world("sflscales",""); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_scales') return 1"); time.sleep(2); lua("camera.setPixelRatio(1) return 1"); x("mousemove",706,528,"click",1); time.sleep(.5); x("mousemove",631,496,"click",1); time.sleep(.4); x("mousemove",900,640)
    go(214,42,2.5); shot("c8_hall"); setf("bt_sat"); t=time.time(); seq("dark",(1.5,2.6,4,5.3,7.5),t); time.sleep(3); print(bt())
if part=="run":
    go(214,42,1.5)
    for n,on,off in(("same",(),()),("cup",("bt_cup",),()),("both",("bt_card","bt_cup"),()),("card",("bt_card",),("bt_cup",)),("power",("bt_unplug",),("bt_card",))):
        setf(*on); [send("{unflag={'%s'}}"%f) for f in off]; time.sleep(1.2); shot("c8_%s_set"%n); ev("run"); t=time.time(); seq(n,(2.5,5,8.2),t); time.sleep(1.5); print(n,arm(),[f for f in bt() if f.startswith("bt_v")],flush=True)
if part=="gate2":                                            # 少一样都不算查清
    print("前",[f for f in bt()],"two" in state()["fired"]); setf("bt_s_kettle"); time.sleep(2); print("看过壶、试过席签，没取半扣：bt_two",bool(flags().get("bt_two"))); setf("bt_button"); time.sleep(1.5); print("取了半扣：bt_two",bool(flags().get("bt_two")))
