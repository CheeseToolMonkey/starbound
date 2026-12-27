import sys; sys.path.insert(0,"/tmp"); from kill import *
src=open("/tmp/r.py").read(); exec(src[src.index("boot="):src.index("boot(); print")])
for k,y in(("keep","601"),("new","580")):
    boot(); lua("local d=player.getProperty('sfl') d.started=true d.rev=nil d.flags={p_enter=true,p_engine=true,p_cell=true,p_wrench=true,p_box=true,p_boss=true,p_launch=true,p_belt=true} player.setProperty('sfl',d) return 1"); time.sleep(.5)
    boot(); time.sleep(7); x("mousemove","433","601","click","1"); time.sleep(1.5); x("mousemove","470",y,"click","1"); time.sleep(4); shot("r_"+k); print(k,lua(Q),flush=True)
