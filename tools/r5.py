import sys; sys.path.insert(0,"/tmp"); from kill import *
src=open("/tmp/r.py").read(); exec(src[src.index("boot="):src.index("boot(); print")])
p="/home/user/story/out/StarforgedLegacy/scripts/sfl/story.config"; o=open(p).read(); c=json.loads(o); c["startAfter"]=["sfl_p3"]
time.sleep(35)
boot(); lua("player.startQuest('sfl_p3') player.setProperty('sfl',nil) return 1"); time.sleep(5)
open(p,"w").write(json.dumps(c,ensure_ascii=False))
try: boot()
finally: open(p,"w").write(o)
time.sleep(9); print("fresh",lua(Q),flush=True); shot("f1")
