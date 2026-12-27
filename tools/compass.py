"""every quest step must point somewhere: from the command deck, the way to its target exists"""
import json,glob
R="/home/user/story/out/StarforgedLegacy/"; J=lambda p:json.load(open(R+p)); P=J("scripts/sfl/places.config"); L=J("scripts/sfl/links.config")
def reach(a):
    seen={a}; q=[a]
    while q:
        for l in L.get(q.pop(0),[]):
            if l[0] not in seen: seen.add(l[0]); q.append(l[0])
    return seen
H=reach("sflmorningstar"); n=0
for f in sorted(glob.glob(R+"quests/sfl/sfl2_*.questtemplate")):
    q=json.load(open(f))
    for s in q["scriptConfig"]["stages"]:
        n+=1; u=[s["uid"]] if s.get("uid") else []; u+=[x[1] for x in s.get("uids",[])]; v=s.get("via",[])
        if s.get("computer"): continue
        for x in u:
            w=[k for k in P if x in P[k]]
            if not w: print(q["id"],s["flag"],"target not on any map:",x)
            elif not set(w)&H: print(q["id"],s["flag"],x,"no way from the ship to",w)
        if not u and not v: print(q["id"],s["flag"],"has no target")
        if v and not any(x in P["sflmorningstar"] for x in v): print("   note",q["id"],s["flag"],"via",v)
print(n,"steps checked; worlds not linked:",sorted(set(P)-H))
