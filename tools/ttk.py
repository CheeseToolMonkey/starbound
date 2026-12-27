import sys; sys.path.insert(0,"/tmp"); from kill import *
import os
I=os.environ["SBI"]; w,phs=sys.argv[1],sys.argv[2].split(","); lim=float(sys.argv[3]); lv=int(sys.argv[4])
subprocess.run(["bash","/home/user/tools/boot.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
lua("player.setProperty('sfl',{started=true,rev=2,zoomChecked=true,copilot='wrench',flags={p_enter=true,p_launch=true,p_belt=true,p_done=true,c1_brief=true},arms={levels={pulse=%d,plasma=%d,swarm=%d,nova=%d,hull=%d,shield=%d,engine=%d},salvage=0,main='pulse'}}) player.warp('InstanceWorld:%s','beam') return 1"%((lv,)*7+(w,)))
for _ in range(50):
    time.sleep(.3)
    if w in lua("return player.worldId()"): break
time.sleep(4)
for ph in phs:
    lua("AUTO='kill' world.sendEntityMessage('sfl_director','sfl_skip',%s) return 1"%ph); t=time.time(); fr=set(); r="";n=0
    while time.time()-t<lim:
        time.sleep(.5); r=lua("local h=world.sendEntityMessage(player.id(),'sfl_hudget'):result() or {} local s=h.ship or {hull=-1,shield=-1} local b=world.sendEntityMessage('sfl_director','sfl_battle') B=b return string.format('%s|%s|%.0f|%.0f',tostring(world.getProperty('sfl_frigate')),tostring((OB and OB:result() or {}).phase),s.hull,s.shield),(function() OB=b end)()")
        p=r.split("|"); 
        if p[0].isdigit(): fr.add(p[0])
        n+=1
        if n==16: shot("k%s_%s"%(I,ph))
        if len(p)>1 and p[1].isdigit() and int(p[1])>int(ph): break
    print(w,"level",lv,"phase",ph,"took %.0f s"%(time.time()-t),"ships used",len(fr),"end",r,flush=True)
