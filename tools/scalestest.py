"""scalestest.py slot scenario...: plays the sample "scales" by script. Scenarios: enter panes tests accuse boss vilga restart"""
import os,sys,time,json
os.environ["SBI"]=sys.argv[1]; sys.path.insert(0,"/home/user/tools")
from kill import lua,go,use,world,shot,flags,K
from loaftest import setf,send,where,until,state
import subprocess
def x(*a): subprocess.run(["xdotool",*map(str,a)],env=dict(os.environ,DISPLAY=":%d"%(9+int(sys.argv[1]))))
def bt(): return sorted(f for f,v in flags().items() if v and f.startswith("bt_"))
def pos(): return lua("local p=mcontroller.position() return math.floor(p[1])..','..math.floor(p[2])").strip('"')
def ev(i): lua("world.sendEntityMessage('sfl_scene','sfl_event','%s') return 1"%i)
def arm(): return lua("local r={} for _,i in ipairs(world.entityQuery(mcontroller.position(),120,{includedTypes={'vehicle'}})) do local p=world.entityPosition(i) r[#r+1]=math.floor(p[1])..','..math.floor(p[2]) end return table.concat(r,' ')")
def run(name,on=(),off=()):
    setf(*on); [send("{unflag={'%s'}}"%f) for f in off]; time.sleep(1); ev("run"); time.sleep(3); a=arm(); time.sleep(1.8); shot("t_"+name); time.sleep(3.4); print("  run",name,"arm",a,[f for f in bt() if f.startswith("bt_v") or f=="bt_busy" or f=="bt_two"],flush=True)
BOSS="for _,i in ipairs(world.monsterQuery(mcontroller.position(),200)) do if world.entityTypeName(i)=='sfltitan_yeduo' then BP=world.sendEntityMessage(i,'sfl_titan') return math.floor(world.entityHealth(i)[1]) end end return -1"
for n in sys.argv[2:]:
    t0=time.time(); print("==",n,flush=True)
    if n=="enter":
        world("sflscales",""); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_scales') return 1"); time.sleep(3); lua("camera.setPixelRatio(1) return 1"); x('mousemove',706,528,'click',1); time.sleep(1); shot('t_enter'); print(state()["fired"],bt(),arm(),{u:where("bt_"+u) for u in("rosa","guild","sande","priest","vilga","mic","exit")})
        go(226,42,1); time.sleep(2); shot("t_hall0"); x("key","Escape"); setf("bt_sat"); time.sleep(3.7); print("dark arm",arm()); shot("t_dark"); time.sleep(4); print(bt()); shot("t_after")
    if n=="panes":
        for k,cl in(("guild",()),("sande",((344,8),(344,8))),("priest",((72,8),)),("vilga",((72,8),))):
            lua("local c=root.assetJson('/interface/sfl/vision.config') local v=c['seat_%s'] player.interact('ScriptPane',v) return 1"%k); time.sleep(1.2); shot("t_p0_"+k); print(k,bt()[-3:],flush=True)
            x("key","Escape"); time.sleep(.5)
    if n=="tests":
        go(222,42,1); run("same"); run("cup",("bt_cup",)); run("power",("bt_unplug",),("bt_cup",)); go(170,42,1); setf("bt_s_kettle"); run("card",("bt_card",),("bt_unplug",)); time.sleep(3); print(bt())
    if n in("accuse","red","guild","church"): setf("bt_accuse",*(["bt_right"] if n=="accuse" else ["bt_lost_"+n])); time.sleep(6); go(345,42,1); shot("t_gate"); print(bt())
    if n=="boss":
        go(380,42,1); print("dome",until("bt_dome",8)); time.sleep(5); shot("t_boss0"); print("hp",lua(BOSS))
        use("bt_post1",.8); time.sleep(1.2); shot("t_lure"); time.sleep(2.2); print("hp after 1",lua(BOSS),lua("return sb.printJson(BP:result())"),bt()[-2:]); time.sleep(4)
        use("bt_post2",.8); time.sleep(3.4); shot("t_lure2"); print("hp after 2",lua(BOSS)); print("beaten",until("bt_boss",45,True)); time.sleep(4); go(424,42,1); shot("t_beam"); print(where("bt_vilga"),where("bt_beam"))
    if n=="vilga": setf("bt_vilga","bt_saved"); time.sleep(5); go(505,42,1); shot("t_exit"); print(where("bt_vilga"))
    if n=="restart": ev("restart"); time.sleep(5); print(bt(),pos(),state()["fired"],where("bt_vilga")); shot("t_restart")
    print("   %.0f s"%(time.time()-t0),lua("return player.worldId()"),flush=True)
