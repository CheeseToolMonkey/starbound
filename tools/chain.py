"""chain.py [runs] -- plays the whole story on paper: talks, uses things, walks into scenes, warps; several random players. Reports the first quest step nobody can finish."""
import json,glob,os,sys,random,collections
R="/home/user/story/out/StarforgedLegacy/"; J=lambda p:json.load(open(R+p)); D=J("scripts/sfl/dialogs.config")
Q={}
for f in glob.glob(R+"quests/sfl/sfl2_*.questtemplate"): q=json.load(open(f)); Q[q["id"]]=q["scriptConfig"]
order=[]; k="sfl2_p1"
while k: order.append(k); k=Q[k].get("next")
print("quests in the chain:",len(order),"left out:",sorted(set(Q)-set(order)))
iw=J("instance_worlds.config.patch"); dw=J("dungeon_worlds.config.patch"); s=json.dumps(dw)
def worlds():
    W=collections.defaultdict(lambda:dict(obj=[],npc=[],ev=[],bat=None)); P=[]
    for d in (iw if isinstance(iw[0],dict) else sum(iw,[])):
        n=d["path"].strip("/"); v=json.dumps(d["value"]); P.append((n,d["value"]))
    return W,P
W,P=worlds(); dwd={d["path"].strip("/"):d["value"] for d in (dw if isinstance(dw[0],dict) else sum(dw,[]))}
def walk(o,f):
    if isinstance(o,list):
        if len(o)>=2 and o[0] in("object","npc","stagehand"): f(o)
        for x in o: walk(x,f)
    elif isinstance(o,dict):
        for x in o.values(): walk(x,f)
files={os.path.basename(f)[:-8]:f for f in glob.glob(R+"dungeons/sfl/*/*.dungeon")}
for w,v in P:
    t=json.dumps(v)+json.dumps(dwd.get(v.get("dungeonWorld",w),{})); c=[n for n in files if '"%s"'%json.load(open(files[n]))["metadata"]["name"] in t]
    for n in c:
        def f(b,w=w):
            if b[0]=="object" and len(b)>2 and "sfl" in b[2].get("parameters",{}): W[w]["obj"].append((b[2]["parameters"].get("uniqueId"),b[2]["parameters"]["sfl"]))
            if b[0]=="npc": q=b[1].get("parameters",{}).get("scriptConfig",{}); W[w]["npc"].append((q.get("uid"),q["dialogId"])) if "dialogId" in q else None
            if b[0]=="stagehand":
                p=json.dumps(b)
                for g in glob.glob(R+"scripts/sfl/scene_*.config"):
                    if os.path.basename(g) in p: W[w]["ev"]=json.load(open(g))["events"]
                for g in glob.glob(R+"scripts/sfl/battle_*.config"):
                    if os.path.basename(g) in p: W[w]["bat"]=json.load(open(g))
        walk(json.load(open(files[n]))["tiles"],f)
BEHIND={"dig_exit":["c1_urn"],"dig_urn":["c1_steles"],"k17_box":["p_wrench"],"k17_launch":["p_box"]}   # things behind doors that open with a flag
hub=[w for w in W if w.startswith("sflms") or w=="sflmorningstar"]
ok=lambda e,F:all(f in F for f in e.get("flags",[])) and not any(f in F for f in e.get("no",[]))
def talks(d,F,lim=60):
    """every way through a dialogue: (flags set, warp, title)"""
    out=[]; d0=D.get(d)
    if not d0: return [("MISSING "+d,)]
    e=next((e for e in d0["entries"] if ok(e,F)),None)
    if not e: return out
    st=[(e["node"],frozenset(),())]; seen=set()
    while st and len(out)<lim:
        n,S,path=st.pop()
        if (n,S) in seen: continue
        seen.add((n,S)); N=d0["nodes"].get(n)
        if N is None: out.append(("NONODE %s/%s"%(d,n),)); continue
        S=S|set(N.get("set",[])); G=F|S; op=[o for o in N.get("options",[]) if ok(o,G)]
        if N.get("options") and not op and not N.get("to"): out.append(("NOOPTION %s/%s"%(d,n),))
        if not op and N.get("to"): op=[{"to":N["to"]}]
        if not op: out.append((S,None,d))
        for o in op:
            T=S|set(o.get("set",[]))
            if o.get("warp"): out.append((T,o["warp"],d))
            elif o.get("to"): st.append((o["to"],T,path+(n,)))
            else: out.append((T,None,d))
    return out
def acts(w,F,fired):
    """(flags, warp, what) of everything a player can do in this map right now"""
    A=[]; X=W[w]
    for u,p in X["obj"]:
        if not all(f in F for f in p.get("need",[])+BEHIND.get(u,[])) or p.get("gate"): continue
        S={p["flag"]} if p.get("flag") else set()
        if p.get("doneFlag") and p["doneFlag"] in F and not p.get("reuse"): continue
        if p.get("dialog"): A+=[(set(t[0])|S,t[1],"%s:%s"%(u,p["dialog"])) if len(t)>1 else t for t in talks(p["dialog"],F|S)]
        elif S or p.get("warp"): A.append((S,p.get("warp"),u))
    for u,d in X["npc"]: A+=[(set(t[0]),t[1],"%s:%s"%(u,d)) if len(t)>1 else t for t in talks(d,F)]
    for e in X["ev"]:
        c=e.get("when",{})
        if e["id"] in fired[w] or not ok(c,F) or c.get("after") and c["after"][0] not in fired[w] or c.get("unfired") in fired[w]: continue
        if "dead" in c and not any(a.get("group")==c["dead"] for x in X["ev"] if x["id"] in fired[w] for a in x["act"]): continue
        S={a["flag"] for a in e["act"] if a.get("flag")}|{"c1_vision" if a["fade"]=="ash" else "v_"+a["fade"] for a in e["act"] if a.get("fade")}; wp=[a["warp"] for a in e["act"] if a.get("warp")]; dl=[a["dialog"] for a in e["act"] if a.get("dialog")]
        if dl:
            for t in talks(dl[0],F|S): A.append((set(t[0])|S,(wp or [t[1]])[0],"event "+e["id"],e["id"]) if len(t)>1 else t)
        else: A.append((S,wp[0] if wp else None,"event "+e["id"],e["id"]))
    b=X["bat"]
    if b: A.append(({b["flag"]} if b.get("flag") else set(),b.get("exit"),"battle"))
    if w in hub: A+=[(set(),"InstanceWorld:"+h,"portal") for h in hub if h!=w]
    return A
def play(seed):
    r=random.Random(seed); F=set(); w="sflk17"; fired=collections.defaultdict(set); log=[]; bad=set()
    def do(a):
        nonlocal w
        F.update(a[0]); 
        if len(a)>3: fired[w].add(a[3])
        if a[1] and "InstanceWorld:" in a[1]: w=a[1].split(":")[1].split("=")[0]; fired[w]=set()
    for q in order:
        if Q[q].get("startFlag"): F.add(Q[q]["startFlag"])
        L=Q[q]["stages"]
        for i,s in enumerate(L):
            n=0; vis=collections.Counter()
            while not any(x["flag"] in F for x in L[i:]):
                n+=1
                # look for the nearest map where something new can be done
                par={w:None}; line=[w]; best=None; F0=set(F); cand=[]
                while line and best is None:
                    c=line.pop(0); A=acts(c,F0,fired if c==w else collections.defaultdict(set)); r.shuffle(A)
                    for a in A:
                        if len(a)==1: bad.add(a[0]); continue
                        if set(a[0])&{x["flag"] for x in L[i:]}: best=(c,a); break
                        if set(a[0])-F0 or (len(a)>3 and c==w): cand.append((c,a))
                    for a in A:
                        if len(a)>1 and a[1] and "InstanceWorld:" in a[1]:
                            t=a[1].split(":")[1].split("=")[0]
                            if t not in par: par[t]=(c,a); line.append(t)
                if best is None:
                    if not cand or n>400: return ("STUCK",q,i,s["flag"],"in",w,len(F)),bad,F
                    here=[x for x in cand if x[0]==w]; best=r.choice(here or cand)
                c=best[0]; way=[]; t=c
                while par[t]: way.append(par[t][1]); t=par[t][0]
                for a in reversed(way): do(a)
                if w!=c: return ("LOST",w,c,q),bad,F
                do(best[1]); vis[w]+=1
    return ("finished",sorted(f for f in F if f.startswith(("end_","ep_","t_"))),w),bad,F
if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 40; C=collections.Counter(); B=set(); U=set()
    for i in range(n): a,b,F=play(i); C[str(a)]+=1; B|=b; U|=F
    for k,v in C.most_common(12): print(v,k)
    print("dialog problems:",sorted(B)[:20]); allf={x["flag"] for q in Q.values() for x in q["stages"]}; print("stage flags never set:",sorted(allf-U))
