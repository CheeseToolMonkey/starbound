"""Can every street, shaft and story place of a district be reached on foot, and is there a way back from everywhere?"""
import sys,io,contextlib; sys.path.insert(0,"/home/user/tools")
from concurrent.futures import ProcessPoolExecutor as P
def go(n):
    import ms,walk,anchors
    b=io.StringIO()
    with contextlib.redirect_stdout(b):
        s=ms.D[n](); ms.finish(s); Y=s.levels[0]; pl={k:tuple(v) for k,v in s.m.places.items() if "gate" not in k and "sealed" not in k}; pl.update(left=(16,Y),right=(s.W-18,Y))
        for i,(a,c,y,_) in enumerate(s.decks): pl["deck%d"%i]=((a+c)//2,y); pl["deck%da"%i]=(a+8,y); pl["deck%db"%i]=(c-10,y)
        for i,(x,y,w,h) in enumerate(list(s.houses)+list(getattr(s,"bays",[]))): pl["house%d"%i]=(x+w//2,y)
        for x,y,w,h in getattr(s,"houses_under",[]): pl["under%d"%x]=(x,y)
        walk.check(s.m,(16,Y),pl,n,lifts=s.lifts)
    return b.getvalue()
if __name__=="__main__":
    import ms
    with P(4) as p:
        for t in p.map(go,sys.argv[1:] or list(ms.D)): print(t,end="",flush=True)
