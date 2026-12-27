import sys; sys.path.insert(0,"/tmp"); from kill import *
boot=lambda:subprocess.run(["bash","/home/user/tools/boot.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
Q="local r={} for _,q in ipairs(player.questIds and player.questIds() or {}) do if q:find('sfl') then r[#r+1]=q..':'..tostring(player.questState(q)) end end return table.concat(r,' ')..' | '..sb.printJson(player.getProperty('sfl'))"
x=lambda *a: subprocess.run(S+["x",*a])
boot(); print(lua(Q)); lua("local d=player.getProperty('sfl') d.started=true d.rev=nil d.flags={p_enter=true,p_engine=true,p_cell=true,p_wrench=true,p_box=true,p_boss=true,p_launch=true,p_belt=true} player.setProperty('sfl',d) return 1")
boot(); time.sleep(7); shot("r1"); print(lua(Q)); 
for _ in range(2): x("mousemove","640","560","click","1"); time.sleep(1.2)
shot("r2")
