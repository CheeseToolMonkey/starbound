import sys; sys.path.insert(0,"/home/user/tools"); sys.argv=["x","3"]
from scalestest import *
world("sflscales",""); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_scales') return 1"); time.sleep(1); ev("restart"); time.sleep(2); lua("camera.setPixelRatio(2) return 1"); x("mousemove",706,528,"click",1); time.sleep(.4); x("mousemove",631,496,"click",1); x("mousemove",900,640)
go(214,42,2); shot("b9_table"); lua("camera.setPixelRatio(1) return 1"); setf("bt_sat","bt_dark","bt_accuse","bt_right"); time.sleep(1); go(380,42,1); print("dome",until("bt_dome",8)); time.sleep(4.5); shot("b9_idle0"); time.sleep(1.2); shot("b9_idle1")
use("bt_post1",0); T=time.time()
for k in range(9): shot("b9_l%d"%k); print(k,round(time.time()-T,2),end=" ",flush=True)
print("hp",lua(BOSS))
