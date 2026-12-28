"""station3 试打脚本：python3 s3.py <场景…>"""
import sys; A=sys.argv[1:]; sys.argv=["x","3"]; sys.path.insert(0,"/home/user/tools")
from scalestest import *
X0,Y=226,96
def gt(): return sorted(f for f,v in flags().items() if v and f.startswith("gt_"))
MON="local r={} for _,i in ipairs(world.entityQuery(mcontroller.position(),90,{includedTypes={'npc','monster'}})) do local t=world.entityDamageTeam(i) if t and t.type=='enemy' then local p,h=world.entityPosition(i),world.entityHealth(i) r[#r+1]=(world.entityTypeName(i) or '?')..'@'..string.format('%.1f,%.1f',p[1]-226,p[2]-96)..' hp'..math.floor(h[1])..'/'..math.floor(h[2]) end end return table.concat(r,' | ')"
def mon(): return lua(MON).strip('"')
def gun(): return lua("for _,i in ipairs(world.monsterQuery(mcontroller.position(),90)) do if world.entityTypeName(i)=='sflstationgun' then local o=GP and GP:finished() and GP:result() GP=world.sendEntityMessage(i,'sfl_gun') return o and sb.printJson(o) or 'null' end end return 'none'")
def rel(): return lua("local p=mcontroller.position() return string.format('%.1f,%.1f',p[1]-226,p[2]-96)").strip('"')
def fresh(): ev("restart"); time.sleep(2.2)
def enter(x=4,w=.3): go(X0+x,Y+2.5,w)

def hp(): return int(float(lua("return math.floor(status.resource('health'))")))
def inv(on): lua("status.setPersistentEffects('t',{%s}) status.setResourcePercentage('health',1) return 1"%("{stat='invulnerable',amount=1}" if on else ""))
def G():
    g=gun()
    return json.loads(g) if g[:1]=="{" else {}
def lock(n=1,t=9):
    e=time.time()+t
    while time.time()<e:
        q=G()
        if q.get("mode")=="lock" and q.get("shots")==n: return q
_f=fresh
def fresh(): _f(); lua("GP=nil return 1")

def fire(tx,ty,sec,done):
    lua("camera.setPixelRatio(2) return 1"); x("mousemove",640+int(tx*16),360-int(ty*16)); t0=time.time(); x("mousedown",1)
    while time.time()-t0<sec and not done(): time.sleep(.2)
    x("mouseup",1); return round(time.time()-t0,1)
has=lambda f:(lambda:f in gt()); T=sys.argv
def boxhp(): return [q for q in mon().split(" | ") if "box" in q or "gun" in q]
import sys
for n in A:
    print("==",n,flush=True)
    if n=="ranged":            # 平时的武器，站在门口
        fresh(); inv(1); enter(4); a=boxhp(); t=fire(24.5,4,6,has("gt_open")); print("门口直接打锁箱",t,"秒",gt(),a,boxhp())
        fresh(); inv(1); enter(4); a=boxhp(); t=fire(9.5,9.5,14,has("gt_gun")); print("门口打炮",t,"秒",gt(),a,boxhp()); time.sleep(.6); shot("s3_gunout"); t=fire(24.5,4,8,has("gt_open")); print("再打锁箱",t,"秒",gt(),boxhp()); shot("s3_boxopen")
    if n=="climb":             # 炮坏以后，用真按键从地面爬到中台右端
        fresh(); inv(1); enter(6,.5); lua("for _,i in ipairs(world.monsterQuery(mcontroller.position(),90)) do if world.entityTypeName(i)=='sflstationgun' then world.sendEntityMessage(i,'applyStatusEffect','x') world.spawnProjectile('smallregularexplosion',world.entityPosition(i),player.id(),{0,0},false,{power=1e7,damageRepeatGroup='q'}) end end return 1"); time.sleep(1.5); print(gt(),mon()); shot("s3_ramp")
        go(X0+12.5,Y+2.5,.3); P=[rel()]
        x("keydown","d"); x("keydown","space"); time.sleep(.32); x("keyup","space"); time.sleep(.12); x("keyup","d"); time.sleep(.7); P.append(rel())
        x("keydown","space"); x("keydown","d"); time.sleep(.42); x("keyup","space"); time.sleep(.1); x("keyup","d"); time.sleep(.7); P.append(rel()); shot("s3_climbed"); print("爬",P)
    if n=="cancel":            # 锁定以后锁箱先破，排队的那炮要取消
        fresh(); inv(1); enter(24,.2); lock(1); lua("for _,i in ipairs(world.monsterQuery(mcontroller.position(),90)) do if world.entityTypeName(i)=='sflstationbox' then for k=1,3 do world.spawnProjectile('smallregularexplosion',world.entityPosition(i),player.id(),{0,0},false,{power=1e8,damageRepeatGroup='q'..k}) end end end return 1"); time.sleep(1.4); G(); time.sleep(.2); print(gt(),G(),mon())
    if n=="both":              # 炮弹落闸和锁箱破在同一刻
        fresh(); inv(1); enter(30.8,.2); lua("world.sendEntityMessage('sfl_scene','sfl_mark','hit') for _,i in ipairs(world.monsterQuery(mcontroller.position(),90)) do if world.entityTypeName(i)=='sflstationbox' then for k=1,3 do world.spawnProjectile('smallregularexplosion',world.entityPosition(i),player.id(),{0,0},false,{power=1e8,damageRepeatGroup='q'..k}) end end end return 1"); time.sleep(1); print(gt(),mon(),[k for k in state()["fired"] if k.startswith("by")])
    if n=="miss":              # 连躲两轮再上闸
        fresh(); inv(1); enter(18,.2); 
        for k in(1,2): lock(k); go(X0+(8 if k==1 else 18),Y+2.5,1.3); print("躲",k,gt(),G())
        go(X0+30.8,Y+2.5,.2); lock(3,6); x("keydown","a"); time.sleep(.7); x("keyup","a"); time.sleep(.8); print("第三炮",gt(),rel())
    if n=="again":             # 开门、出门、回城、再进来
        print(gt()); go(X0+46,Y+2.5,1); print("outside",rel()); shot("s3_out"); world("sflstation","gt_open,gt_shot"); time.sleep(1); go(X0+20,Y+2.5,1.2); print("重进",gt(),mon()); x("keydown","d"); time.sleep(1.6); x("keyup","d"); print("走过货闸",rel()); shot("s3_again")
