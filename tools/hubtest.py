"""portal screen, a gate, and the quest compass, by hand"""
import os,sys; os.environ["SBI"]=sys.argv[1]; sys.path.insert(0,"/home/user/tools"); from kill import *; import sb
F="p_enter,p_engine,p_cell,p_wrench,p_box,p_boss,p_hold,p_launch,p_belt"
world("sflmorningstar",F); lua("player.setProperty('sfl',(function() local d=player.getProperty('sfl') d.started=true d.rev=2 return d end)()) player.startQuest({questId='sfl2_p3',templateId='sfl2_p3',parameters={}}) return 1"); time.sleep(2)
sb.x("mousemove",706,529,"click",1); time.sleep(2)
q="local m=world.sendEntityMessage(player.id(),'sfl_compass') return player.worldId()..' '..sb.printJson({player.hasQuest('sfl2_p3')})"; print(lua(q))
use("ark_portal",3); shot("portal1"); sb.x("mousemove",1000,430,"click",1); time.sleep(6); print(lua("return player.worldId()")); shot("portal2")
