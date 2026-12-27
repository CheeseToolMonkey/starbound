import sys,os,tempfile,io,contextlib; sys.path.insert(0,"/home/user/tools")
from concurrent.futures import ProcessPoolExecutor as P
def go(n):
    import chapter1,walk,tiles,anchors
    b=io.StringIO()
    with contextlib.redirect_stdout(b):
        s=getattr(chapter1,n)(None); m=s.m; anchors.check(m,n,prune=True); st=[k for k,v in m.ents.items() if ["playerstart"] in v][0]
        pl={k:tuple(v) for k,v in m.places.items() if "gate" not in k}; pl.update(s.goals)
        walk.check(m,st,pl,n,lifts=s.lifts)
    ob=[(x,y,e[1]) for (x,y),l in m.ents.items() for e in l if e[0]=="object"]
    A={"huie":[(60,100,1040,290),(1000,100,1980,290)],"dig":[(0,90,950,440)],"front":[(60,70,940,250)]}[n]
    for i,a in enumerate(A): tiles.draw(m.bg,m.fg,[q[0] if q else None for q in m.mats],ob,a,(170,176,190) if n!="dig" else (16,18,34),.25,"/tmp/c_%s%d.png"%(n,i))
    return b.getvalue()
if __name__=="__main__":
    with P(3) as p:
        for t in p.map(go,sys.argv[1:] or ("huie","dig","front")): print(t,end="")
