"""How alike are neighbouring rooms? python3 alike.py : per district and chapter map, repeated pairs / all pairs for main piece, walls, lamps"""
import sys,io,contextlib; sys.path[:0]=["/home/user/tools","/home/user/story/build"]
from interiors import sort_of
def pairs(L):
    """left-right neighbours on one level and rooms right above each other"""
    for i,a in enumerate(L):
        for b in L[:i]:
            dx=max(a["x0"],b["x0"])-min(a["x1"],b["x1"]); dy=abs(a["y"]-b["y"])
            if dy<=1 and dx<=16 or dx<0 and 5<dy<=20: yield a,b
def count(L):
    o=[0]*7; seen=[(tuple(map(sort_of,r["main"] or ())),{sort_of(n) for n in r.get("walls",())},sort_of(r["lamp"][0]) if r["lamp"] else None) for r in L]; ix={id(r):s for r,s in zip(L,seen)}
    for a,b in pairs(L): A,B=ix[id(a)],ix[id(b)]; o[0]+=1; o[1]+=A[0]==B[0]!=(); o[2]+=bool(A[1]&B[1]); o[3]+=A[2]==B[2]!=None
    return o
if __name__=="__main__":
    import ms; T=[0]*4
    for n in ms.D:
        with contextlib.redirect_stdout(io.StringIO()): s=ms.D[n](); ms.finish(s)
        o=count(s.rooms.L); print("%-10s rooms %d pairs %d: main %d, any wall piece %d, lamp %d"%(n,len(s.rooms.L),*o[:4])); T=[a+b for a,b in zip(T,o)]
    print("all",T)
    sys.argv=["x"]; import walkch
    for s in walkch.L:
        if getattr(s,"rooms",None): o=count(s.rooms.L); print("%-10s rooms %d pairs %d: main %d, any wall piece %d, lamp %d"%(s.world,len(s.rooms.L),*o[:4]))
