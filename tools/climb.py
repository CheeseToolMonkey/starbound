import sys,os,time,json; os.environ["SBI"]="3"; sys.path.insert(0,"/home/user/tools"); from kill import *
E=dict(os.environ,DISPLAY=":12"); k=lambda *a: subprocess.run(["xdotool",*a],env=E)
for w,l in (("sflmshomes",[("H3",60.5,"a",12),("H3b",25,"d",0),("H1",160.5,"a",0),("H2",95.5,"a",0)]),("sflmsmarket",[("M3",26,"d",0),("M2",86,"d",0),("M2b",86.5,"a",0),("M1",121.5,"d",0)])):
    lua("player.warp('InstanceWorld:%s','beam') return 1"%w)
    for _ in range(40):
        time.sleep(.3)
        if ":%s:"%w in lua("return player.worldId()"): break
    time.sleep(2)
    for n,x,key,_ in l:
        y=48.5 if n!="H3b" else 58.5
        go(x,y,.6); a=lua("return mcontroller.position()"); k("keydown",key); time.sleep(1.6); k("keyup",key); time.sleep(.3); print(n,a,"->",lua("return mcontroller.position()"),flush=True)
