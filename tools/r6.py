import sys; sys.path.insert(0,"/tmp"); from kill import *
src=open("/tmp/r.py").read(); exec(src[src.index("boot="):src.index("boot(); print")])
boot(); lua("local d=player.getProperty('sfl') or {} d.started=true d.rev=nil d.flags={p_enter=true} player.setProperty('sfl',d) return 1"); time.sleep(9); print(lua(Q)[:200],flush=True); shot("full")
