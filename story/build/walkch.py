"""Walk check of the chapter maps: python3 walkch.py [world ...]"""
import sys,io,contextlib,os; sys.path.insert(0,"/home/user/tools")
from concurrent.futures import ProcessPoolExecutor as P
def go(i):
    b=io.StringIO()
    with contextlib.redirect_stdout(b):
        try: L[i].walk()
        except Exception as e: print(L[i].world,"error",repr(e))
    return b.getvalue()
import chap,battles
os.makedirs("/tmp/wout/scripts/sfl",exist_ok=True)
with contextlib.redirect_stdout(io.StringIO()):
    chap.texts(); battles.arena=lambda *a,**k:(0,0)
    want=sys.argv[1:]
    chap.Level.preview=None
    chap.maps("/tmp/wout",lambda *a,**k:None,lambda *a,**k:None,battles.sky)
L=[s for s in chap.R.built if not want or s.world in want]
if __name__=="__main__":
    with P(4) as p:
        for t in p.map(go,range(len(L))): print(t,end="")
    if want and "-s" in os.environ.get("SK","-s"):
        for s in L[:3]: s.sketch("/tmp/sk_%s.png"%s.world)
