import sys; sys.path.insert(0,"/tmp"); from kill import *
src=open("/tmp/r.py").read(); exec(src[src.index("Q="):src.index("boot(); print")])
x("mousemove","433","601","click","1"); time.sleep(1.5); shot("r3")
x("mousemove","470",sys.argv[1],"click","1"); time.sleep(3); shot("r4"); x("key","Escape"); time.sleep(12); print(lua(Q)); shot("r5")
