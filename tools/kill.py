import subprocess,sys,time,json
S=["python3","/home/user/tools/sb.py"]
def lua(c): return subprocess.run(S+["lua",c],capture_output=True,text=True).stdout.strip()
K='''local n=0 for _,i in ipairs(world.entityQuery(mcontroller.position(),%d,{includedTypes={'npc','monster'}})) do local t=world.entityDamageTeam(i) if t and t.type=='enemy' then n=n+1 world.spawnProjectile('smallregularexplosion',world.entityPosition(i),player.id(),{0,0},false,{power=1e7,damageRepeatGroup='t'..i}) end end return n'''
def flags(): return json.loads(lua("return sb.printJson(player.getProperty('sfl').flags)"))
def fight(until,secs,r=220):
    t=time.time(); log=[]
    while time.time()-t<secs:
        n=lua(K%r); log.append(n)
        if flags().get(until): print(until,"after",round(time.time()-t),"s",log); return True
        time.sleep(2)
    print("NOT",until,log,flags()); return False
def go(x,y,w=1.5): lua("mcontroller.setPosition({%s,%s}) mcontroller.setVelocity({0,0}) return 1"%(x,y)); time.sleep(w)
def use(uid,w=1): r=lua("world.sendEntityMessage('%s','sfl_poke',player.id()) return 1"%uid); time.sleep(w); return r
def shot(n): subprocess.run(S+["shot","/tmp/p_%s.png"%n])
def world(w,flags):
    f=",".join("%s=true"%k for k in flags.split(",") if k); lua("player.setProperty('sfl',{started=false,copilot='wrench',flags={%s},arms={levels={pulse=1},salvage=300,main='pulse'}}) player.warp('InstanceWorld:%s','beam') return 1"%(f,w))
    for _ in range(50):
        time.sleep(.4)
        if ":%s:"%w in lua("return player.worldId()"): break
    time.sleep(3); lua("status.setPersistentEffects('t',{{stat='invulnerable',amount=1}}) return 1")
