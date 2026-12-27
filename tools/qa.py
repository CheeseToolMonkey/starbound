"""qa.py slot world [shots]: plays a chapter map by script: walks into every trigger, checks that the enemies appear, that they can die, that flags get set, and that every story thing exists"""
import subprocess,sys,time,os,json
sl,w=sys.argv[1:3]; os.environ["SBI"]=sl; S=["python3","/home/user/tools/sb.py"]; O="/home/user/story/out/StarforgedLegacy"
def lua(c):
    r=subprocess.run(S+["lua",c],capture_output=True,text=True).stdout.strip()
    try: return json.loads(r)
    except Exception: return r
def shot(n): subprocess.run(S+["shot","/tmp/qa_%s_%s.png"%(w,n)]); F.append("/tmp/qa_%s_%s.png"%(w,n))
F=[]; q=O+"/scripts/sfl/scene_%s.config"; C=json.load(open(q%w if os.path.exists(q%w) else q%w[3:])); P=json.load(open(O+"/scripts/sfl/places.config"))[w]; miss=[]
def state(): lua("QAP=world.sendEntityMessage('sfl_scene','sfl_sceneState') return 1"); time.sleep(.3); return lua("return QAP:result()")
flag=lambda f: lua(f"world.sendEntityMessage(player.id(),'sfl_flag','{f}') return 1")
flags=lambda: lua("return (player.getProperty('sfl') or {}).flags or {}")
lua("status.setPersistentEffects('t',{{stat='invulnerable',amount=1}}) return 1"); lua(f"player.warp('InstanceWorld:{w}','beam') return 1"); t0=time.time()
while time.time()-t0<60 and w+":" not in str(lua("return player.worldId()")): time.sleep(.4)
print(w,"loaded in %.1f s"%(time.time()-t0)); time.sleep(4); shot("start")
def go(x,y): lua(f"mcontroller.setPosition({{{x},{y}}}) mcontroller.setVelocity({{0,0}}) return 1")
for u,(x,y) in P.items():
    go(x+1,y+2); time.sleep(.7)
    r=lua(f"local p=world.findUniqueEntity('{u}') return p:succeeded() and p:result() or false")
    if not r: time.sleep(1.2); r=lua(f"local p=world.findUniqueEntity('{u}') return p:succeeded() and p:result() or false")
    if not r: miss.append(u)
print("  things",len(P),"missing",miss)
KILL="for _,i in ipairs(world.entityQuery(mcontroller.position(),160,{includedTypes={'monster','npc'}})) do if world.entityDamageTeam(i) and world.entityDamageTeam(i).type=='enemy' then world.sendEntityMessage(i,'sfl_remove') world.sendEntityMessage(i,'applyStatusEffect','beamoutanddie') end end return 1"
E=[e for e in C["events"] if any("spawn" in a for a in e["act"])]
if len(sys.argv)>3: E=[e for e in E if e["id"] in sys.argv[3:]]
for e in E:
    q=e["when"]; [flag(f) for f in q.get("flags",[])]; time.sleep(.8)
    if "enter" in q: r=q["enter"]; X=(r[0]+r[2])/2; h=lua(f"local h=world.lineCollision({{{X},{r[1]+8}}},{{{X},{r[1]-8}}}) return h and h[2] or 0"); go(X,(h if isinstance(h,(int,float)) and h else r[1])+3)
    gs={a["group"] for a in e["act"] if "spawn" in a}; time.sleep(3+max([a.get("delay",0) for a in e["act"] if "spawn" in a]))
    s=state(); g={k:len((s.get("groups",{}).get(k) or {}).get("ids",[])) for k in gs} if isinstance(s,dict) else s
    if e["id"].startswith("boss"): time.sleep(3); shot(e["id"]); 
    elif len(F)<6: shot(e["id"])
    b=lua("local r={} for _,i in ipairs(world.entityQuery(mcontroller.position(),120,{includedTypes={'monster','npc'}})) do local h=world.entityHealth(i) if h and (world.entityDamageTeam(i) or {}).type=='enemy' then table.insert(r,(world.entityName(i) or '?')..' '..math.floor(h[1])) end end return r")
    fired=isinstance(s,dict) and e["id"] in s.get("fired",{}); print("  ",e["id"],"fired" if fired else "NOT FIRED",g,b if isinstance(b,list) else "",flush=True)
    for _ in range(3): lua(KILL); time.sleep(.6)
time.sleep(4); print("  flags",sorted(k for k in flags() if not k.startswith("see_"))[-14:])
subprocess.run(["montage",*F,"-tile","2x","-geometry","960x540+4+4","/tmp/qa_%s.png"%w])
