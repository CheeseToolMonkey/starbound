import os,sys; os.environ["SBI"]=sys.argv[1]; sys.path.insert(0,"/home/user/tools"); from kill import *
F="p_enter,p_launch,p_belt,p_done,c1_brief,c1_orbit,c1_land,c1_report,c1_cross,c1_camp,c1_sande,c1_thump1,c1_thump2,c1_thump3,c1_lure,c1_dig,c1_steles,c1_guard,c1_urn,c1_front,c1_brief2"
world("sflfront",F); go(200,102); lua("world.sendEntityMessage(player.id(),'sfl_flag','c1_ready') return 1"); go(300,102); print(fight("c1_walker",150))
