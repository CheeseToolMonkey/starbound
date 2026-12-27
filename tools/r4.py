import sys; sys.path.insert(0,"/tmp"); from kill import *
src=open("/tmp/r.py").read(); exec(src[src.index("boot="):src.index("boot(); print")])
boot(); print("old quest",lua("return tostring(player.startQuest('sfl_p3'))..tostring(player.hasQuest('sfl_p3'))"),flush=True); time.sleep(4); print(lua(Q),flush=True)
lua("player.setProperty('sfl',nil) return 1"); time.sleep(1); boot(); time.sleep(10); print("fresh",lua(Q),flush=True); shot("f1")
print(lua("return sb.printJson({player.hasCompletedQuest('human_mission1'),player.hasCompletedQuest('shiprepair')})"))
