"""wreck.py world secs phase:dirs ... -- sample enemy ships; reports any sitting inside a wreck. SBI picks the instance."""
import sys,time,json,subprocess,collections
sys.path.insert(0,"/home/user/tools"); from sb import lua,shot,I
w,secs=sys.argv[1],float(sys.argv[2])
subprocess.run(["bash","/home/user/tools/boot.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
lua(f"player.stopLounging() player.warp('InstanceWorld:{w}','beam') return 1")
for _ in range(60):
    time.sleep(.3)
    if f":{w}" in lua("return player.worldId()"): break
time.sleep(4)
for a in sys.argv[3:]:
    ph,dirs=a.split(":"); keys="{"+",".join(f"{d}=true" for d in dirs.split(",") if d)+"}"
    lua(f"world.sendEntityMessage('sfl_director','sfl_skip',{ph}) return 1"); t0=time.time(); seen=collections.Counter(); bad=collections.Counter(); run={}; worst=collections.Counter(); solid=0; ex=[]; sol=[]
    while time.time()-t0<secs:
        r=lua(f"local f=world.getProperty('sfl_frigate') if f then world.sendEntityMessage(f,'sfl_test',{keys}) world.sendEntityMessage(f,'sfl_heal',500) end local r=P and P:result() P=world.sendEntityMessage('sfl_director','sfl_battle') return r and sb.printJson(r) or '{{}}'")
        try: d=json.loads(r)
        except Exception: continue
        for i,(ty,x,y,ok,s) in enumerate(d.get("ships") or []):
            seen[ty]+=1
            if s: solid+=1; sol.append((round(time.time()-t0,1),ty,x,y))
            if ok: run[ty,i]=0
            else:
                bad[ty]+=1; run[ty,i]=run.get((ty,i),0)+1; worst[ty]=max(worst[ty],run[ty,i]); ex.append((ty,x,y))
        time.sleep(.15)
    n=sum(seen.values()); print(f"{w} phase {ph} [{dirs}] samples {dict(seen)} not clear {dict(bad)} longest run {dict(worst)} in solid {solid}",ex[-3:],sol[:9],flush=True); shot(f"/tmp/w{I or 0}-{ph}.png")
