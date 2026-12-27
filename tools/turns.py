import sys; sys.path.insert(0,"/tmp"); from kill import *
import os,re,collections
I=os.environ["SBI"]; w,phs,secs=sys.argv[1],sys.argv[2].split(","),float(sys.argv[3])
subprocess.run(["bash","/home/user/tools/boot.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
world(w,"p_enter,p_launch,p_belt,p_done"); 
for ph in phs:
    lua("world.sendEntityMessage('sfl_director','sfl_skip',%s) return 1"%ph); t0=time.time(); k=0
    while time.time()-t0<secs:
        d=(sys.argv[4].split(",") if len(sys.argv)>4 else ["right","left","up","down"])[int((time.time()-t0)/4)%4]
        lua("local f=world.getProperty('sfl_frigate') if f then world.sendEntityMessage(f,'sfl_test',{%s=true}) world.sendEntityMessage(f,'sfl_heal',900) end return 1"%d); time.sleep(.4)
        if int((time.time()-t0)/6)>k: k+=1; shot("t%s_%s_%d"%(I,ph,k))
r={}
for l in open("/tmp/client%s.out"%I,errors="ignore"):
    m=re.search(r"TURN (\w+) (-?\d+) ([\d.]+) (\d+) (\d+)",l)
    if m: r[m[1],m[2]]=(float(m[3]),int(m[4]),int(m[5]))
a=collections.defaultdict(lambda:[0,0,0,0])
for (t,_),v in r.items():
    a[t][0]+=1
    for i in range(3): a[t][i+1]+=v[i]
for t,(n,s,c,q) in sorted(a.items()): print(I,w,t,"ships",n,"ship-seconds %.0f"%s,"turns/min %.1f"%(c*60/max(1,s)),"within 1s of last",q)
subprocess.run("grep -aE 'rror|xception' /tmp/client%s.out | grep -iE 'sfl|lua' | head -5"%I,shell=True)
