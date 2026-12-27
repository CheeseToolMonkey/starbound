import sys; sys.path.insert(0,"/tmp"); from kill import *
Z="return camera.pixelRatio()"
subprocess.run(["bash","/home/user/tools/boot.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print("on ship",lua(Z)); lua("camera.setPixelRatio(1.69) local d=player.getProperty('sfl') or {} d.zoom=nil d.zoomChecked=nil player.setProperty('sfl',d) return 1"); time.sleep(.5); print("broken like 0.2.0",lua(Z))
def w8(w):
    for _ in range(50):
        time.sleep(.3)
        if w in lua("return player.worldId()"): break
lua("player.setProperty('sfl',{started=true,rev=2,copilot='wrench',flags={p_enter=true,p_launch=true},arms={levels={pulse=1},salvage=0,main='pulse'}}) player.warp('InstanceWorld:sflbelt','beam') return 1"); w8("sflbelt"); print("entering battle",lua(Z)); time.sleep(6); print("flying",lua(Z))
lua("world.sendEntityMessage('sfl_director','sfl_skip',5) return 1")
ids=[]; t=time.time()
while time.time()-t<42:
    r=lua("local f=world.getProperty('sfl_frigate') if f then world.sendEntityMessage(f,'sfl_testset','shield',0) world.sendEntityMessage(f,'sfl_testset','hull',1) end return tostring(f)..' '..tostring(player.isLounging())..' '..camera.pixelRatio()")
    if not ids or ids[-1]!=r: ids.append(r); print(round(time.time()-t),r,flush=True)
    time.sleep(.4)
shot("z1"); print(lua("return sb.printJson({player.getProperty('sfl').zoom})"))
lua("player.stopLounging() player.warp('OwnShip') return 1"); w8("ClientShip"); time.sleep(4); print("back",lua(Z),lua("return sb.printJson({player.getProperty('sfl').zoom,player.getProperty('sfl').zoomChecked})")); shot("z2")
