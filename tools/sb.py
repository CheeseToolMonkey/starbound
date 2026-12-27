"""usage: sb.py lua 'code' | shot out.png | start | stop | log [n] [pattern]"""
import sys,os,time,subprocess,signal,re
I=os.environ.get("SBI",""); D=":%d"%(9+int(I or 0)); C="/tmp/sbcmd"+I; O="/tmp/client%s.out"%I; PF="/tmp/client%s.pid"%I; os.makedirs(C,exist_ok=True)
R="/home/user/osb/run"; env=dict(os.environ,SBI=I,DISPLAY=D,LIBGL_ALWAYS_SOFTWARE="1",SDL_AUDIODRIVER="dummy",LD_LIBRARY_PATH="./")
def lua(code,to=20):
    for f in("in.lua","out.txt"):
        try: os.remove(C+"/"+f)
        except FileNotFoundError: pass
    open(C+"/in.tmp","w").write(code); os.rename(C+"/in.tmp",C+"/in.lua")
    e=time.time()+to
    while time.time()<e:
        if os.path.exists(C+"/out.txt"): return open(C+"/out.txt").read()
        if not alive(): return 'CLIENT DEAD'
        time.sleep(.05)
    return "TIMEOUT"
def x(*a): subprocess.run(["xdotool",*map(str,a)],env=env,check=False)
def shot(p): subprocess.run(["import","-window","root",p],env=env)
def alive():
    try: return "starbound" in open(f"/proc/{open(PF).read()}/cmdline").read()
    except Exception: return False
def start():
    if alive(): print("already"); return
    if subprocess.run(["pgrep","-f","Xvfb "+D+" "],capture_output=True).returncode: subprocess.Popen(["Xvfb",D,"-screen","0","1280x720x24"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True); time.sleep(1)
    p=subprocess.Popen(["./starbound"]+(["-bootconfig","sbinit%s.config"%I] if I else []),cwd=R+"/linux",env=env,stdout=open(O,"w"),stderr=subprocess.STDOUT,start_new_session=True)
    open(PF,"w").write(str(p.pid))
def stop():
    if alive(): os.kill(int(open(PF).read()),signal.SIGTERM)
    for _ in range(60):
        if not alive(): break
        time.sleep(.25)
def log(n=30,pat=None):
    L=open(O,errors="replace").read().splitlines()
    if pat: L=[l for l in L if re.search(pat,l)]
    print("\n".join(l[:300] for l in L[-n:]))
if __name__=="__main__":
    c=sys.argv[1]
    if c=="lua": print(lua(sys.argv[2]))
    elif c=="shot": shot(sys.argv[2])
    elif c=="start": start()
    elif c=="stop": stop()
    elif c=="log": log(int(sys.argv[2]) if len(sys.argv)>2 else 30, sys.argv[3] if len(sys.argv)>3 else None)
    elif c=="x": x(*sys.argv[2:])
