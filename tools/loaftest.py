"""loaftest.py slot scenario...: plays the sample "last loaf" by script. Scenarios: none ladder basket both short sub"""
import os,sys,time,json
os.environ["SBI"]=sys.argv[1]; sys.path.insert(0,"/home/user/tools")
from kill import lua,go,use,world,shot,flags,K
def state():
    lua("Q=world.sendEntityMessage('sfl_scene','sfl_sceneState') return 1"); time.sleep(.25); return json.loads(lua("return sb.printJson(Q:result())"))
def send(k): lua("world.sendEntityMessage('sfl_scene','sfl_act',%s) return 1"%k)
def setf(*f):
    for q in f: lua("world.sendEntityMessage(player.id(),'sfl_flag','%s') return 1"%q)
def where(u): return lua("local p=world.findUniqueEntity('%s') local r=p:succeeded() and p:result() return r and (math.floor(r[1])..','..math.floor(r[2])) or 'none'"%u).strip('"')
def until(f,secs,kill=False):
    t=time.time()
    while time.time()-t<secs:
        q=flags()
        if q.get(f): return round(time.time()-t,1)
        if kill: lua(K%260)
        time.sleep(.5)
    return "NO "+f
PEOPLE=("king","smith","baker","boy","girl","guard","wrench")
def people(): return {u:where("loaf_"+u) for u in PEOPLE}
def fresh():
    """清掉上一个场景的标记，重新进世界，免得各条路线互相影响"""
    lua("local d=player.getProperty('sfl') or {} for k in pairs(d.flags or {}) do if k:sub(1,3)=='lo_' then d.flags[k]=nil end end player.setProperty('sfl',d) player.warp('OwnShip','beam') return 1"); time.sleep(6)
    world("sflloaf",""); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_loaf') return 1"); time.sleep(3); print("  fresh",sorted(k for k,v in flags().items() if v),state())
def night(name,*f,shots=()):
    if "clean" in sys.argv: fresh()
    setf("lo_met",*f); time.sleep(.7); setf("lo_rung"); print(name,"night",until("lo_night",5)); time.sleep(6); shot(name+"_night"); print("  ",people())
    go(200,53,.5); print("   midnight after",until("lo_turn",60,True))
if __name__=="__main__":
    if "enter" in sys.argv: world("sflloaf",""); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_loaf') return 1"); time.sleep(2); lua("camera.setPixelRatio(1) return 1"); import subprocess; subprocess.run(["xdotool","mousemove","640","534","click","1"],env=dict(os.environ,DISPLAY=":%d"%(9+int(sys.argv[1])))); time.sleep(.5); shot("enter"+sys.argv[1]); print(people(),lua("return world.timeOfDay()")); print(state()["fired"])
    for n in sys.argv[2:]:
        if n=="none": night("none"); time.sleep(12); shot("none_open"); print("   reset after",until("lo_loop",30)); time.sleep(6); shot("none_day"); print("  ",people(),sorted(k for k,v in flags().items() if v),lua("return world.timeOfDay()"))
        if n in("ladder","basket","sub","both"):
            night(n,*{"ladder":("lo_ladder","lo_work"),"basket":("lo_basket","lo_work"),"sub":("lo_ladder","lo_work","lo_sub"),"both":("lo_ladder","lo_basket","lo_rb","lo_wounded")}[n])
            for i in range(3): time.sleep(3.6); shot("%s_%d"%(n,i)); print("  ",people(),flush=True)
            print("   saved",until("lo_saved",25))
            go(300,54,3); print("   crown",until("lo_crown",10)); time.sleep(8); shot(n+"_boss"); print("  ",people())
            hp="for _,i in ipairs(world.monsterQuery(mcontroller.position(),150)) do if world.entityTypeName(i)=='sfltitan_king' then BP=world.sendEntityMessage(i,'sfl_titan') return 1 end end return 0"
            def hpq(): r=lua(hp); time.sleep(.3); return r+lua("return sb.printJson(BP:result())")[:90]
            print("   boss",hpq()); use("loaf_reel",1.2); print("   reel",hpq()); use("loaf_cannon",2); shot(n+"_cannon"); print("   cannon",hpq())
            time.sleep(1); print("   beaten",until("lo_boss",40,True)); time.sleep(8); go(320,54,2); shot(n+"_after"); print("  ",people(),sorted(k for k,v in flags().items() if v))
            setf("lo_end",*(("lo_four",) if n=="both" else ("lo_back",))); time.sleep(9); shot(n+"_end"); print("  ",people(),sorted(k for k,v in flags().items() if v),lua("return world.timeOfDay()"),lua("return tostring(player.hasCompletedQuest('sfl2_loaf'))"))
        if n=="short": night("short","lo_basket","lo_work","lo_wounded"); time.sleep(9); shot("short_a"); print("  ",people()); print("   reset",until("lo_never",22)); print(sorted(k for k,v in flags().items() if v),people())
