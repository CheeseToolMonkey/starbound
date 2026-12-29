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
            if e[0]=="object" and (e[1] in ln or e[1].startswith("sfld_%s_hang"%n)): P[e[1]].append((x,y))
    inr=lambda r:[q for q in P[r["lamp"][0]] if r["x0"]<=q[0]<r["x1"] and r["y"]<=q[1]<=r["y"]+22] if r["lamp"] else []
    H=collections.Counter(len(inr(r)) for r in L); print("  same lamp per room",dict(sorted(H.items())))
    # 上一条只数房间表里那一款，还会把楼上的灯算进来。这一条只数同一道天花板下的灯，所有款式都算
    ln|={"sfld_%s_hang%s"%(n,v) for v in("",1,2)}; A=[(e[1],x,y) for (x,y),l in s.m.ents.items() for e in l if e[0]=="object" and e[1] in ln]
    under=lambda r: collections.Counter(k for k,x,y in A if r["x0"]<=x<r["x1"] and r["y"]+2<=y<=r["y"]+r["h"]+1); M=[(max(c.values()),sum(c.values()),r) for r in L for c in [under(r)] if c]
    print("  one ceiling: most lamps of one make",dict(sorted(collections.Counter(m for m,_,_ in M).items())),"lamps",dict(sorted(collections.Counter(k for _,k,_ in M).items())),"none",len(L)-len(M),[(r["kind"],r["x0"],r["y"]) for m,_,r in M if m>1][:6])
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
    # 箱子：同一屏里最多几只。look 把尺寸不同、画面相同的算成一款
    LOOK=dict(dock=dict(cratel1="crate1",cratel2="crate2"),market=dict(cratel1="crate1")).get(n,{}); B=collections.defaultdict(list)
    for (x,y),l in s.m.ents.items():
        for e in l:
            q=e[1].split("_")[-1] if e[0]=="object" and e[1].startswith("sfld_"+n+"_crate") else None
            if q: B[LOOK.get(q,q)].append((x,y))
    top=lambda q: max((sum(0<=a-x<80 and abs(b-y)<22 for a,b in q),x,y) for x,y in q) if q else 0
    print("  boxes",sum(map(len,B.values())),"worst screen per look",{k:(len(v),top(v)) for k,v in sorted(B.items())},"all",top([p for v in B.values() for p in v]))
