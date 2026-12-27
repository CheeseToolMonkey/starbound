import sys; sys.path.insert(0,"/tmp"); from kill import *
import os
lv=int(sys.argv[1]); subprocess.run(["bash","/home/user/tools/boot.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
lua("player.setProperty('sfl',{started=true,rev=2,zoomChecked=true,copilot='hawk',flags={p_enter=true,p_launch=true},arms={levels={pulse=%d,plasma=%d,lance=%d,arc=%d,swarm=%d,nova=%d,hull=%d,shield=%d,engine=%d},salvage=0,main='pulse'}}) player.warp('InstanceWorld:sflbelt','beam') return 1"%((lv,)*9))
for _ in range(50):
    time.sleep(.3)
    if "sflbelt" in lua("return player.worldId()"): break
time.sleep(5)
def find():
    lua("world.sendEntityMessage('sfl_director','sfl_skip',6) return 1"); time.sleep(4)
    for _ in range(25):
        r=lua("local p=world.entityPosition(world.getProperty('sfl_frigate')) T=nil for _,i in ipairs(world.entityQuery(p,300,{includedTypes={'monster'}})) do if world.entityTypeName(i)=='sfldestroyer' then T=i end end return T and world.magnitude(world.entityPosition(T),p) or -1")
        try:
            if 0<float(r)<85: break
        except: pass
        lua("world.sendEntityMessage(world.getProperty('sfl_frigate'),'sfl_test',{right=true}) return 1"); time.sleep(.3)
    lua("world.sendEntityMessage(world.getProperty('sfl_frigate'),'sfl_test',{}) return 1")
find()
def hp():
    lua("HP=world.sendEntityMessage(T,'sfl_health') return 1"); r=lua("return HP and HP:result() and HP:result()[1] or -1")
    try: return float(r)
    except: return -1
for w in ["pulse","plasma","lance","arc","swarm"]:
    if hp()<9000: find()
    lua("world.sendEntityMessage(world.getProperty('sfl_frigate'),'sfl_testset','main','%s') return 1"%(w if w!="swarm" else "pulse")); a=hp(); t=time.time()
    while time.time()-t<5:
        lua("local f=world.getProperty('sfl_frigate') world.sendEntityMessage(f,'sfl_heal',900) world.sendEntityMessage(T,'sfl_stun',3) if world.entityExists(T) then world.sendEntityMessage(f,'sfl_test',{%s=true,aim=world.entityPosition(T)}) end return 1"%("altFire" if w=="swarm" else "primaryFire"))
        b=hp()
        if b<=0: break
    e=time.time()-t; lua("world.sendEntityMessage(world.getProperty('sfl_frigate'),'sfl_test',{}) return 1"); time.sleep(1)
    print("level",lv,w,"hp",a,"->",b,"in %.1f s"%e,"dps %.0f"%((a-max(b,0))/e),flush=True)
shot("dps%d"%lv)
