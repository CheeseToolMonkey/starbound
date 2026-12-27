import sys; sys.path.insert(0,"/tmp"); from kill import *
subprocess.run(["bash","/home/user/tools/boot.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
lua("player.setProperty('sfl',{started=true,rev=2,zoomChecked=true,copilot='wrench',flags={p_enter=true,p_launch=true},arms={levels={pulse=1},salvage=0,main='pulse'}}) player.warp('InstanceWorld:sflbelt','beam') return 1")
for _ in range(50):
    time.sleep(.3)
    if "sflbelt" in lua("return player.worldId()"): break
time.sleep(4); lua("AUTO='kill' world.sendEntityMessage('sfl_director','sfl_skip',7) return 1"); t=time.time()
while time.time()-t<50:
    time.sleep(3); print(round(time.time()-t),lua("local f=world.getProperty('sfl_frigate') local p=world.entityPosition(f) or {0,0} local r=world.getProperty('sfl_guns_down')..' at '..math.floor(p[1])..','..math.floor(p[2]) for _,i in ipairs(world.entityQuery(p,400,{includedTypes={'monster'}})) do local h=world.entityHealth(i) or {} local q=world.entityPosition(i) r=r..' '..world.entityTypeName(i):sub(4)..':'..math.floor(h[1] or -1)..'@'..math.floor(q[1])..','..math.floor(q[2]) end return r"),flush=True)
shot("b7")
