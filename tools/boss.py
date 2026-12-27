"""boss.py slot key...: goes to each chapter boss's own arena, spawns it, forces every attack once, takes pictures, kills it."""
import sys,os,time,json,glob,subprocess
os.environ["SBI"]=sys.argv[1]; sys.path.insert(0,"/home/user/tools")
from kill import lua,go,world
sys.path.insert(0,"/home/user/story/build"); import bosses
K=sys.argv[2:]; A={}
for f in glob.glob("/home/user/story/out/StarforgedLegacy/scripts/sfl/scene_*.config"):
    def w(o):
        if isinstance(o,dict):
            if str(o.get("type","")).startswith("sfltitan_"): A[o["type"][9:]]=(os.path.basename(f)[6:-7],o["at"],o["params"]["arena"])
            [w(v) for v in o.values()]
        elif isinstance(o,list): [w(v) for v in o]
    w(json.load(open(f)))
def shot(n): subprocess.run(["import","-window","root","-crop","900x560+190+60","+repage","/tmp/p_%s.png"%n],env=dict(os.environ,DISPLAY=":%d"%(9+int(sys.argv[1]))))
old=None
for k in K:
    W,at,ar=A[k]
    if W!=old: world(W,",".join("v_c%d"%i for i in range(1,13))); old=W
    go(at[0]-8,at[1]-6,2.5); P=json.loads(lua("return sb.printJson(mcontroller.position())")); os.system("rm -f /tmp/p_%s_*.png"%k)
    lua("world.spawnMonster('sfltitan_%s',{%f,%f},{level=1,persistent=false,arena={%f,%f}}) return 1"%(k,at[0]+4,at[1],*ar)); time.sleep(2)
    lua("BID=nil for _,i in ipairs(world.monsterQuery(mcontroller.position(),150)) do if world.entityTypeName(i)=='sfltitan_%s' then BID=i end end return tostring(BID)"%k); shot("%s_0"%k); mv=[]; X=[]
    for a in bosses.SPEC[k]["attacks"]:
        if a["move"] in mv: continue
        mv.append(a["move"]); lua("world.sendEntityMessage(BID,'sfl_try','%s') return 1"%a["move"]); time.sleep(1.3); shot("%s_%s"%(k,a["move"])); time.sleep(.7); q=lua("return world.entityPosition(BID)[1]"); X.append(q[:6])
    lua("BP=world.sendEntityMessage(BID,'sfl_titan') return 1"); time.sleep(.3); r=lua("return sb.printJson(BP:result())")[:120]
    lua("world.sendEntityMessage(BID,'sfl_break') return 1"); time.sleep(1.2); shot("%s_die"%k); time.sleep(2.2); print(k,W,"player",P,r,"boss x",X,"alive after death:",lua("return world.entityExists(BID)")[:30],flush=True)
