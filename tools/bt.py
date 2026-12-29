"""bt.py slot world:level:phases ... -- the test pilot flies every phase of a ship battle; prints how long each took. The client must be running."""
import sys,os,time,json; os.environ["SBI"]=sys.argv[1]; sys.path.insert(0,"/home/user/tools"); from kill import *
I=sys.argv[1]; lim=float(os.environ.get("LIM","75"))
for a in sys.argv[2:]:
    w,lv,phs=a.split(":"); lv=int(lv)
    lua(("AUTO=nil player.setProperty('sfl',{started=true,rev=2,zoomChecked=true,copilot='wrench',flags={p_enter=true,p_launch=true,p_belt=true,p_done=true,c1_brief=true"+os.environ.get('FL','')+"},arms={levels={pulse=%d,plasma=%d,swarm=%d,nova=%d,hull=%d,shield=%d,engine=%d},salvage=0,main='pulse'}}) player.warp('InstanceWorld:%s','beam') return 1")%((lv,)*7+(w,)))
    t=time.time()
    while time.time()-t<60 and w not in lua("return player.worldId()"): time.sleep(.4)
    print(w,"loaded %.0f s"%(time.time()-t),flush=True); time.sleep(4)
    for ph in phs.split(","):
        lua("AUTO='kill' world.sendEntityMessage('sfl_director','sfl_skip',%s) return 1"%ph); t=time.time(); fr=set(); n=0; r=""; ok=False
        while time.time()-t<lim:
            time.sleep(.6); r=lua("local h=world.sendEntityMessage(player.id(),'sfl_hudget'):result() or {} local s=h.ship or {hull=-1,shield=-1} local b=world.sendEntityMessage('sfl_director','sfl_battle') local q=OB and OB:result() or {} OB=b local f=world.getProperty('sfl_frigate') local me=f and world.entityExists(f) and world.entityPosition(f) WAY=nil if me then local bd for _,v in ipairs(q.ships or {}) do local d=world.magnitude({v[2],v[3]},me) if not bd or d<bd then bd=d WAY={v[2],v[3]} end end end return string.format('%s|%s|%.0f|%.0f|%s|%s',tostring(world.getProperty('sfl_frigate')),tostring(q.phase),s.hull,s.shield,tostring(q.alive),tostring(q.done))"); p=r.split("|")
            if p[0].isdigit(): fr.add(p[0])
            n+=1
            if n==20: shot("b%s_%s"%(w,ph))
            if n>3 and len(p)>5 and (p[1].isdigit() and int(p[1])>int(ph) or p[5]=="true"): ok=True; break
        print("  ",w,"lv",lv,"phase",ph,"done" if ok else "NOT DONE","%.0f s"%(time.time()-t),"ships",len(fr),r,flush=True)
    lua("AUTO=nil return 1")
    if ok and r.endswith("true"):
        t=time.time()
        while time.time()-t<25 and w in lua("return player.worldId()"): time.sleep(.5)
        print("  ",w,"exit to",lua("return player.worldId()"),"%.0f s"%(time.time()-t),flush=True); time.sleep(6)
