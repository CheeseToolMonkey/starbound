import sys; part=sys.argv[1]; sys.path.insert(0,"/home/user/tools"); sys.argv=["x","3","clean"]
from loaftest import *; import subprocess
def x(*a): subprocess.run(["xdotool",*map(str,a)],env=dict(os.environ,DISPLAY=":12"))
def off(*f): [send("{unflag={'%s'}}"%q) for q in f]
if part=="reset":
    fresh(); lua("camera.setPixelRatio(1) return 1"); x("mousemove",631,496,"click",1); time.sleep(.4); x("mousemove",900,640); setf("lo_met"); time.sleep(2)
    for n,on,o in(("norivet",("lo_ladder",),()),("idle",("lo_rivet","lo_ladder"),()),("rl_vow",("lo_rivet","lo_ladder","lo_rl","lo_vow"),()),("rl",("lo_rivet","lo_ladder","lo_rl"),("lo_vow",)),("rb",("lo_rivet","lo_basket","lo_rb"),("lo_rl","lo_ladder"))):
        off(*o); time.sleep(.3); setf(*on); time.sleep(1); setf("lo_back"); T=time.time()
        for k,w in enumerate((6.5,11)): time.sleep(max(0,T+w-time.time())); shot("rs_%s_%d"%(n,k))
        time.sleep(2.5); print(n,sorted(k for k,v in flags().items() if v and k in("lo_ladder","lo_basket","lo_rl","lo_rb","lo_rivet","lo_vow","lo_loop")),flush=True)
if part=="four":
    for n,g in(("girl",1),("nogirl",0)):
        fresh(); setf("lo_met","lo_boss","lo_night",*(["lo_girl"] if g else ["lo_dead"])); time.sleep(1.5); setf("lo_end","lo_four"); T=time.time(); time.sleep(5); go(398,53,.3)
        for k,w in enumerate((8,12,16,20)): time.sleep(max(0,T+w-time.time())); shot("fo_%s_%d"%(n,k))
        print(n,people(),flush=True)
