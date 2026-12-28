import sys; sys.path.insert(0,"/home/user/tools"); r=sys.argv[2]; sys.argv=[sys.argv[0],"3","clean"]
from loaftest import *; import subprocess
def x(*a): subprocess.run(["xdotool",*map(str,a)],env=dict(os.environ,DISPLAY=":12"))
F=dict(axe=("lo_basket","lo_rb","lo_wounded"),none=(),ladder=("lo_ladder","lo_work"),basket=("lo_basket","lo_work"),both=("lo_ladder","lo_basket","lo_rb","lo_wounded"))[r]
t=time.time(); fresh(); lua("camera.setPixelRatio(1) return 1"); x("mousemove",631,496,"click",1); time.sleep(.4); x("mousemove",900,640); go(214,53,.5); shot("c5_%s_day"%r)
setf("lo_met",*F); time.sleep(.7); setf("lo_rung"); print("night",until("lo_night",5)); time.sleep(6); go(214,53,.5); shot("c5_%s_start"%r)
print("turn",until("lo_turn",60,True)); T0=time.time()
for i in range(12): shot("c5_%s_%02d"%(r,i)); print(i,round(time.time()-T0,1),people() if i%3==0 else "",flush=True); time.sleep(max(0,T0+(i+1)*1.7-time.time()))
print([k for k,v in flags().items() if v and k.startswith("lo_")],round(time.time()-t))
