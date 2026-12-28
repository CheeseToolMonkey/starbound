"""How often does one screen (80x45 cells) show the same hanging lamp? python3 lamps.py <root with tools/ and story/> dock market homes"""
import sys,io,contextlib,collections; R=sys.argv[1]; sys.path[:0]=[R+"/tools",R+"/story/build"]
import ms
from interiors import sort_of
for n in sys.argv[2:]:
    with contextlib.redirect_stdout(io.StringIO()): s=ms.D[n](); ms.finish(s)
    L=s.rooms.L; print("==",n,"rooms",len(L)); ln={r["lamp"][0] for r in L if r["lamp"]}
    P=collections.defaultdict(list)
    for (x,y),l in s.m.ents.items():
        for e in l:
            if e[0]=="object" and e[1] in ln: P[e[1]].append((x,y))
    inr=lambda r:[q for q in P[r["lamp"][0]] if r["x0"]<=q[0]<r["x1"] and r["y"]<=q[1]<=r["y"]+22] if r["lamp"] else []
    H=collections.Counter(len(inr(r)) for r in L); print("  same lamp per room",dict(sorted(H.items())))
    # 一屏 80x45 格里，同一款灯最多几盏
    W=[]
    for k,q in P.items():
        for (x,y) in q: W.append((sum(0<=a-x<80 and abs(b-y)<22 for a,b in q),k,x,y))
    W.sort(reverse=True); seen=set(); out=[]
    for w in W:
        if (w[1],w[2]//80,w[3]//40) in seen: continue
        seen.add((w[1],w[2]//80,w[3]//40)); out.append(w)
    print("  lamps",sum(map(len,P.values())),"kinds",len(P),"worst screens",out[:6])
    print("  wide",[(r["x1"]-r["x0"],r.get("kind"),r["lamp"][0],len(inr(r)),r["x0"],r["y"]) for r in sorted(L,key=lambda r:-len(inr(r)))[:6] if r["lamp"]])
