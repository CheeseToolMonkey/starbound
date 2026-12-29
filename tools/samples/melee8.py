import sys; sys.argv=["x","3"]; sys.path.insert(0,"/home/user/tools")
from scalestest import *
world("sflscales",""); lua("world.sendEntityMessage(player.id(),'sfl_quest','sfl2_scales') return 1"); time.sleep(1); ev("restart"); time.sleep(1.5); setf("bt_sat","bt_dark","bt_accuse","bt_right"); time.sleep(1); go(380,42,1); time.sleep(4)
I="for _,i in ipairs(world.monsterQuery(mcontroller.position(),200)) do if world.entityTypeName(i)=='sfltitan_yeduo' then local p=world.entityPosition(i) return math.floor(p[1])..','..math.floor(p[2])..','..math.floor(world.entityHealth(i)[1]) end end return 'none'"
OLD=lua("return sb.printJson(player.actionBarSlotLink(2,'primary'))"); print('old',OLD); lua("player.setSwapSlotItem(nil) player.setActionBarSlotLink(2,'primary',{'mainBag',31}) player.setSelectedActionBarSlot(1) player.setSelectedActionBarSlot(2) return 1"); time.sleep(.5); print("hand",lua("return tostring(world.entityHandItem(player.id(),'primary'))"))
for k in range(5):
    a=lua(I).strip('"').split(','); go(int(a[0])-4,42.5,.25)
    if k>2: x("keydown","space"); time.sleep(.18)
    x("mousemove",660,330,"mousedown",1); time.sleep(.12); shot('b10s%d'%k); time.sleep(.6); x("mouseup",1); x("keyup","space") if k>2 else None
    shot('b10_%d'%k) if k in(0,3) else None
    print("跳" if k>2 else "站",a,"->",lua(I),flush=True)
lua("player.setActionBarSlotLink(2,'primary',sb.parseJson('%s')) return 1"%OLD)
