"""多出来的一份夜饭 试打脚本：python3 supper.py <场景…>  场景：low（船底）dock（绞盘房）line（送空盒）path（拆拖爪）home（回访）"""
import sys; A=sys.argv[1:]; sys.argv=["x","3"]; sys.path.insert(0,"/home/user/tools")
from scalestest import *
def sp(): return sorted(f for f,v in flags().items() if v and f.startswith("sp_"))
MON="local r={} for _,i in ipairs(world.monsterQuery(mcontroller.position(),120)) do local n=world.entityTypeName(i) if n:find('^sflsp') then local p,h=world.entityPosition(i),world.entityHealth(i) r[#r+1]=n:sub(4)..'@'..string.format('%.1f,%.1f',p[1],p[2])..' '..math.floor(h[1])..'/'..math.floor(h[2]) end end return table.concat(r,' | ')"
def mon(): return lua(MON).strip('"')
HP=12      # 测试角色装备好，机关血量按它放大了约 12 倍，伤害也跟着放大
def hurt(t,p=60): p*=HP; return lua("for _,i in ipairs(world.monsterQuery(mcontroller.position(),120)) do if world.entityTypeName(i)=='sfl%s' then world.spawnProjectile('smallregularexplosion',world.entityPosition(i),player.id(),{0,0},false,{power=%s,damageRepeatGroup='t'..math.random(1e9)}) return 1 end end return 0"%(t,p))
def ask(t,m): lua("for _,i in ipairs(world.monsterQuery(mcontroller.position(),120)) do if world.entityTypeName(i)=='sfl%s' then QP=world.sendEntityMessage(i,'%s') end end return 1"%(t,m)); time.sleep(.2); r=lua("return QP and QP:finished() and sb.printJson(QP:result()) or 'null'"); return json.loads(r) if r[:1]=="{" else {}
def wait(t,m,mode,secs=14):
    e=time.time()+secs
    while time.time()<e:
        q=ask(t,m)
        if q.get("mode")==mode: return True
    return False
def where_(): return lua("local p=mcontroller.position() return string.format('%.1f,%.1f',p[1],p[2])").strip('"')
def quiet(): x("key","Escape"); time.sleep(.3)
def fresh(*on):
    ev("restart"); time.sleep(3); setf(*on); time.sleep(.8)
def pics(n,x_,y_,z): lua("camera.setPixelRatio(%s) return 1"%z); go(x_,y_,1.2); shot(n)
for n in A:
    t0=time.time(); print("==",n,flush=True)
    if n=="in": world("sflsupper",""); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_supper') return 1"); time.sleep(3); quiet(); print(sp(),where_())
    if n=="look":
        for k,(a,b) in dict(a=(84,126),b=(125,122),c=(180,126),d=(240,130),e=(176,102),f=(226,108),g=(268,110),h=(340,112)).items(): pics("sp_"+k,a,b,2)
    if n=="low":
        fresh(); go(108,122); setf("sp_stick","sp_sent"); time.sleep(4.6); shot("sp_sent"); go(131,99,2); print("low",state()["fired"].get("low")); go(164,99,2.5); print(mon())
        print("open",wait("spcart","sfl_cart","open")); b=mon(); hurt("spcart",60); time.sleep(.4); print(" open hit",b,"->",mon()); shot("sp_cart"); print("rest",wait("spcart","sfl_cart","rest")); b=mon(); hurt("spcart",60); time.sleep(.4); print(" shut hit",b,"->",mon())
        hurt("spjoint",400); time.sleep(2); print("joint out",sp(),mon()); go(207,102,1); print("on wreck",where_()); go(216,107,1); print("ledge",where_()); go(236,106,3.4); shot("sp_read"); print(sp())
    if n=="dock":
        fresh("sp_stick","sp_sent"); go(210,122,2); print(mon()); hurt("sppin",400); time.sleep(.5); print("pin shut",mon()); shot("sp_dock"); ev("pull"); time.sleep(1.6); shot("sp_pull"); hurt("sppin",400); time.sleep(1.2); print("winch",sp())
        fresh("sp_stick","sp_sent"); go(210,122,2); hurt("sprope",1) ; print(mon()); lua("for _,i in ipairs(world.monsterQuery({256,137},6)) do world.spawnProjectile('smallregularexplosion',world.entityPosition(i),player.id(),{0,0},false,{power=4800}) end return 1"); time.sleep(1.5); print("rope",sp(),mon()); shot("sp_rope"); go(268,122,2); print("fell to",where_()); x("keydown","s"); time.sleep(2.5); x("keyup","s"); print("down",where_()); go(272,106,3); print(sp())
    if n in("line","path","card"):
        fresh("sp_stick","sp_sent","sp_hatch","sp_read","sp_open",*(["bt_end"] if n=="card" else [])); go(284,106,2); shot("sp_gate_"+n); go(310,106,2.5); print(mon()); shot("sp_fight_"+n)
        if n=="path":
            for c in("spclawl","spclawr"):
                for k in range(12):
                    if c not in mon(): break
                    lua("return 1"); go(322 if c[-1]=="l" else 358,106,.2)
                    if wait(c,"sfl_claw","down"): shot("sp_down") if k==0 else None; hurt(c,140); time.sleep(.3); print("  ",mon()); time.sleep(2)
        else:
            ev("card" if n=="card" else "bait"); time.sleep(2.4); shot("sp_bait_"+n); print(mon(),ask("spclawl","sfl_claw")); b="sp_busy" in sp()
            if n=="line": time.sleep(8); print("let go",sp(),ask("spclawl","sfl_claw"),mon()); ev("bait"); time.sleep(2)
            hurt("sppin",400)
        time.sleep(2.6); shot("sp_won_"+n); print(sp(),mon()); go(376,106,1.2); print("tong",where("sp_tong")); shot("sp_tong_"+n)
    if n=="home":
        setf("sp_met"); ev("home"); time.sleep(3.5); print(where_(),where("sp_tong"),sp()); go(96,122,1.5); shot("sp_home")
        use("sp_alu"); time.sleep(1)
        lua("world.sendEntityMessage(player.id(),'sfl_dialog','sp_alu') return 1"); time.sleep(1.2); shot("sp_sign"); quiet()
    print("   %.0f s"%(time.time()-t0),flush=True)
