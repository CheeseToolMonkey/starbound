import subprocess,sys,time,os
S=["python3","/home/user/tools/sb.py"]
def lua(c): return subprocess.run(S+["lua",c],capture_output=True,text=True).stdout.strip()
def go(name,x,y):
    lua(f"mcontroller.setPosition({{{x},{y}}}) mcontroller.setVelocity({{0,0}}) return 1"); time.sleep(3.2); subprocess.run(S+["shot",f"/tmp/t_{name}.png"])
P=[a.split(",") for a in sys.argv[1:]]
for n,x,y in P: go(n,float(x),float(y))
fs=[f"/tmp/t_{p[0]}.png" for p in P]; subprocess.run(["montage",*fs,"-tile","2x","-geometry","960x540+4+4","/tmp/tour.png"])
