"""walk every district of the ark: in at the left gate, out at the right one, every person and terminal on the way"""
import sys,ark,walk; from concurrent.futures import ProcessPoolExecutor as P
def go(i):
    s=ark.ALL[i](); pl={k:tuple(v) for k,v in s.m.places.items()}; pl.update(gate_right=(995,ark.SPINE),tram=(300,ark.TRAM),gallery=(140,ark.SPINE+15),gallery3=(800,ark.SPINE+15)); 
    for (x,y),l in s.m.ents.items():
        for e in l:
            if e[0]=="npc": pl["%s@%d,%d"%(e[1]["typeName"],x,y)]=(x,y)
            if e[0]=="playerstart": pl["start"]=(x,y)
    import io,contextlib; b=io.StringIO()
    with contextlib.redirect_stdout(b): walk.check(s.m,(4,ark.SPINE),pl,s.name,lifts=s.lifts)
    return b.getvalue()
if __name__=="__main__":
    with P(3) as p:
        for t in p.map(go,[int(a) for a in sys.argv[1:]] or range(11)): print(t,end="",flush=True)
